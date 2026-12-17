"""``max_evaluations``: every search stops at the first request for a graph
beyond the budget, and up to there it is the run without a budget."""

import bisect

import numpy as np
import pytest

from dagselect import (
    DagProposal,
    EdgeSpace,
    LocallyBalancedProposal,
    Tracker,
    all_dags,
    genetic_crossover_search,
    genetic_diffusion_search,
    greedy_search,
    lowest_loss,
    median_probability_graph,
    mh_search,
    most_frequent,
    population_mh_search,
    random_dag,
    shortlist,
)


def full_space(count):
    return EdgeSpace.from_admissible(~np.eye(count, dtype=bool))


SPACE = full_space(4)
DAGS = all_dags(SPACE)
VALUES = 1.5 * np.random.default_rng(0).normal(size=len(DAGS))
TABLE = {tuple(row): value for row, value in zip(DAGS.tolist(), VALUES)}


def loss(mask):
    return TABLE[tuple(bool(v) for v in mask)]


STARTS = [SPACE.empty()] + [
    random_dag(SPACE, np.random.default_rng(seed), 0.4) for seed in (1, 2)
]


# Steps of the samplers, generations of the genetic algorithms and
# restarts of greedy search.
LENGTHS = {
    "mh": 300,
    "population mh": 400,
    "crossover": 30,
    "diffusion": 30,
    "greedy": 6,
}


def run(kind, max_evaluations=None, starts=STARTS, tracker=None, length=None):
    """One search of each kind on the 543 DAGs of four nodes."""
    length = LENGTHS[kind] if length is None else length
    rng = np.random.default_rng(5)
    given = loss if tracker is None else tracker
    if kind == "mh":
        return mh_search(
            SPACE,
            given,
            DagProposal(SPACE),
            starts,
            length,
            rng,
            max_evaluations=max_evaluations,
        )
    if kind == "population mh":
        return population_mh_search(
            SPACE,
            given,
            DagProposal(SPACE),
            DAGS[:4],
            length,
            rng,
            crossover_probability=0.3,
            max_evaluations=max_evaluations,
        )
    if kind == "crossover":
        return genetic_crossover_search(
            SPACE, given, 8, 1, length, rng, max_evaluations=max_evaluations
        )
    if kind == "diffusion":
        return genetic_diffusion_search(
            SPACE, given, 4, 10, length, rng, max_evaluations=max_evaluations
        )
    return greedy_search(
        SPACE, given, restarts=length, rng=rng, max_evaluations=max_evaluations
    )


KINDS = ["mh", "population mh", "crossover", "diffusion", "greedy"]


def assert_same(first, second):
    """Every array of two results, compared exactly."""
    for name in ("masks", "losses", "fits"):
        a, b = getattr(first.trace, name), getattr(second.trace, name)
        assert (a is None) == (b is None)
        if a is not None:
            np.testing.assert_array_equal(a, b)
    np.testing.assert_array_equal(first.population, second.population)
    np.testing.assert_array_equal(
        first.population_losses, second.population_losses
    )
    assert len(first.chains) == len(second.chains)
    for a, b in zip(first.chains, second.chains):
        for name in ("states", "losses", "proposed", "accepted", "log_ratio"):
            np.testing.assert_array_equal(getattr(a, name), getattr(b, name))
    assert type(first.history) is type(second.history)
    if first.history is not None:
        for name in vars(first.history):
            a, b = getattr(first.history, name), getattr(second.history, name)
            if isinstance(a, tuple):
                assert len(a) == len(b)
                for part, other in zip(a, b):
                    np.testing.assert_array_equal(part, other)
            else:
                np.testing.assert_array_equal(a, b)
    if first.generation_best is not None:
        np.testing.assert_array_equal(
            first.generation_best, second.generation_best
        )
    assert first.cyclic_candidates == second.cyclic_candidates
    assert first.empty_generations == second.empty_generations


@pytest.mark.parametrize("kind", KINDS)
def test_a_budget_that_is_never_exceeded_changes_nothing(kind):
    free = run(kind)
    evaluations = free.trace.evaluations
    exact = run(kind, max_evaluations=evaluations)
    assert_same(free, exact)
    assert not free.budget_exhausted and not exact.budget_exhausted
    assert run(kind, max_evaluations=10**9).trace.evaluations == evaluations


@pytest.mark.parametrize("kind", KINDS)
def test_a_stopped_search_is_a_prefix_of_the_free_run(kind):
    free = run(kind)
    budget = free.trace.evaluations // 2
    stopped = run(kind, max_evaluations=budget)
    assert stopped.budget_exhausted
    assert stopped.trace.evaluations == budget
    np.testing.assert_array_equal(
        stopped.trace.masks, free.trace.masks[:budget]
    )
    np.testing.assert_array_equal(
        stopped.trace.losses, free.trace.losses[:budget]
    )
    np.testing.assert_array_equal(
        stopped.population_losses,
        [loss(mask) for mask in stopped.population.tolist()],
    )
    if kind in ("population mh", "crossover", "diffusion"):
        # The first t steps or generations of a run are those of every
        # longer run, so the count of scored graphs grows with t, and the
        # stopped run completes the last t whose run stays in the budget.
        done = (
            bisect.bisect_right(
                range(LENGTHS[kind] + 1),
                budget,
                key=lambda t: run(kind, length=t).trace.evaluations,
            )
            - 1
        )
        assert 0 < done < LENGTHS[kind]
    if kind == "population mh":
        assert len(stopped.history.moves) == done
        for name in ("states", "losses"):
            np.testing.assert_array_equal(
                getattr(stopped.history, name),
                getattr(free.history, name)[: done + 1],
            )
        np.testing.assert_array_equal(
            stopped.population, stopped.history.states[-1]
        )
    if kind in ("crossover", "diffusion"):
        assert stopped.history.generations == done
        for masks, other in zip(stopped.history.masks, free.history.masks):
            np.testing.assert_array_equal(masks, other)
        np.testing.assert_array_equal(
            stopped.generation_best, free.generation_best[: done + 1]
        )
        np.testing.assert_array_equal(
            stopped.population, stopped.history.masks[-1]
        )
        assert stopped.cyclic_candidates <= free.cyclic_candidates
    if kind == "greedy":
        count = len(stopped.population)
        # Completed descents end where the free run's do; the last one
        # stopped on the way down to the free run's minimum.
        np.testing.assert_array_equal(
            stopped.population[:-1], free.population[: count - 1]
        )
        assert (
            loss(stopped.population[-1]) >= free.population_losses[count - 1]
        )


def test_mh_ends_the_chain_that_reaches_the_budget_and_runs_no_later_one():
    # The third chain starts where the first did: it could run on graphs
    # already scored, but after the stop no chain runs.
    starts = [STARTS[0], STARTS[1], STARTS[0]]
    first = run("mh", starts=starts[:1]).trace.evaluations
    both = run("mh", starts=starts[:2]).trace.evaluations
    free = run("mh", starts=starts)
    budget = (first + both) // 2
    stopped = run("mh", max_evaluations=budget, starts=starts)
    assert len(stopped.chains) == 2
    whole, cut = stopped.chains
    np.testing.assert_array_equal(whole.states, free.chains[0].states)
    steps = len(cut.accepted)
    assert len(cut.states) == steps + 1 < 301
    for name in ("states", "losses"):
        np.testing.assert_array_equal(
            getattr(cut, name), getattr(free.chains[1], name)[: steps + 1]
        )
    # The dropped step proposed the first graph beyond the budget.
    np.testing.assert_array_equal(
        free.chains[1].proposed[steps], free.trace.masks[budget]
    )
    np.testing.assert_array_equal(
        stopped.population, [whole.states[-1], cut.states[-1]]
    )
    # Chains of different length pool into one sample for the rules.
    states = np.concatenate([chain.states for chain in stopped.chains])
    graph, share = most_frequent(states)
    assert 0 < share <= 1 and graph in TABLE
    # TABLE holds every DAG, so a graph is acyclic exactly when it is there.
    median, acyclic = median_probability_graph(SPACE, states)
    assert acyclic == (median in TABLE)
    assert shortlist(states, loss, 3) in TABLE
    best, value = lowest_loss(stopped.trace.masks, stopped.trace.losses)
    assert value == stopped.best[1] == min(stopped.trace.losses)


def test_the_budget_also_bounds_what_a_balanced_proposal_scores():
    def balanced(budget):
        tracker = Tracker(loss)
        proposal = LocallyBalancedProposal(SPACE, tracker)
        return mh_search(
            SPACE,
            tracker,
            proposal,
            STARTS[:1],
            200,
            np.random.default_rng(6),
            max_evaluations=budget,
        )

    free = balanced(None)
    stopped = balanced(free.trace.evaluations // 3)
    assert stopped.budget_exhausted
    assert stopped.trace.evaluations == free.trace.evaluations // 3
    cut = stopped.chains[0]
    np.testing.assert_array_equal(
        cut.states, free.chains[0].states[: len(cut.states)]
    )


def test_budget_is_checked_counted_from_the_tracker_and_released():
    for wrong in (0, -1, 2.5, "10"):
        with pytest.raises(ValueError, match="max_evaluations"):
            run("mh", max_evaluations=wrong)
    tracker = Tracker(loss)
    for mask in DAGS[:10].tolist():
        tracker(mask)
    # A Tracker given as the loss counts what it evaluated before.
    result = run("crossover", max_evaluations=25, tracker=tracker)
    assert result.budget_exhausted and tracker.evaluations == 25
    np.testing.assert_array_equal(result.trace.masks[:10], DAGS[:10])
    # Outside the search the Tracker evaluates new graphs again.
    seen = {tuple(row) for row in result.trace.masks.tolist()}
    tracker(next(row for row in DAGS.tolist() if tuple(row) not in seen))
    assert tracker.evaluations == 26
    # A budget that does not cover the start leaves nothing to return.
    for kind, message in (
        ("mh", "first chain"),
        ("population mh", "members"),
        ("crossover", "start"),
        ("diffusion", "start"),
        ("greedy", "first descent"),
    ):
        full = Tracker(loss)
        for mask in DAGS[-40:].tolist():
            full(mask)
        with pytest.raises(ValueError, match=message):
            run(kind, max_evaluations=40, tracker=full)


def test_greedy_keeps_the_graph_where_the_budget_stopped_a_descent():
    """The first r + 1 descents of a run with r restarts are those of every
    longer run, so their evaluation counts place the stop exactly."""

    def climb(restarts, budget=None):
        return greedy_search(
            SPACE,
            loss,
            restarts=restarts,
            rng=np.random.default_rng(5),
            max_evaluations=budget,
        )

    counts = [climb(restarts).trace.evaluations for restarts in range(7)]
    descent = next(d for d in range(1, 7) if counts[d] - counts[d - 1] > 2)
    budget = (counts[descent - 1] + counts[descent]) // 2
    free, stopped = climb(6), climb(6, budget)
    assert stopped.budget_exhausted
    assert len(stopped.population) == descent + 1
    np.testing.assert_array_equal(
        stopped.population[:descent], free.population[:descent]
    )
    last = tuple(stopped.population[-1].tolist())
    assert last in {tuple(row) for row in stopped.trace.masks.tolist()}
    assert loss(last) >= free.population_losses[descent]
