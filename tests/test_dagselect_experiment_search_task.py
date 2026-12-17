"""Experiment 3 against the exact landscape: the measures of one method
on hand-made traces, the run of one method, and the task on small
datasets checked against the enumeration of every DAG."""

from dataclasses import replace
from functools import partial
from types import SimpleNamespace

import numpy as np
import pytest
from scipy.special import logsumexp

from dagselect import experiment_search, experiment_search_task
from dagselect import search as core
from dagselect.experiment import (
    FAMILIES,
    SCORING,
    SEARCH,
    STARTS,
    build_dataset,
    stream,
)
from dagselect.experiment_criteria import CRITERIA, PRICED, fresh_score, priced
from dagselect.experiment_metrics import (
    dag_rows,
    enumerated_dags,
    full_space,
    graph_losses,
    median_graph,
)
from dagselect.experiment_search import (
    GA_DIFFUSION,
    GREEDY,
    MEASURES,
    MH_UNIFORM,
    POPULATION_MH,
    SEED,
    Search,
    Setting,
    _Chains,
    _Greedy,
    chain_slots,
    method_values,
    run_search,
    search_condition,
    search_config,
    starts,
    uniform_pick,
)
from dagselect.experiment_search_task import (
    check_losses,
    run_search_experiment,
    search_task,
    search_tasks,
)
from dagselect.graphs import hamming_distance, random_dag
from dagselect.moves import neighbours
from dagselect.scoring import DagScorer
from dagselect.search import Tracker

NAMED = {criterion.name: criterion for criterion in CRITERIA}


def _hand_made(seed=3, nodes=4):
    """A loss for every DAG on ``nodes`` nodes from a random local table,
    and the exact landscape of that loss computed by enumeration."""
    config = search_config(
        nodes,
        4,
        datasets=1,
        checkpoints=2,
        methods=(MH_UNIFORM, POPULATION_MH, GREEDY),
    )
    space = FAMILIES[config.family].space(config.condition)
    dags = enumerated_dags(space)
    rng = np.random.default_rng(seed)
    table = rng.uniform(0.0, 4.0, size=(nodes, 1 << (nodes - 1)))
    losses = graph_losses(table, space, dags)
    pi = np.exp(-(losses - losses.min()))
    pi /= pi.sum()
    best = int(np.argmin(losses))
    landscape = SimpleNamespace(
        minimum=float(losses.min()),
        log_relative=float(logsumexp(-(losses - losses.min()))),
        edge_probabilities=pi @ dags,
        truth=dags[best],
        losses=lambda masks: graph_losses(table, space, masks),
    )
    return config, dags, losses, pi, landscape


def _search(masks, losses, samples=None, chains=None, final=None):
    masks = np.asarray(masks, dtype=bool)
    return Search(
        masks=masks,
        losses=np.asarray(losses, dtype=float),
        computations=3 * np.arange(1, len(masks) + 1),
        populations=[None, None],
        stagnation=[None, None],
        elapsed=[None, None],
        samples=samples,
        chains=chains,
        final=masks[-1:] if final is None else final,
        evaluations=len(masks),
        proposals=10,
        work={"computations": 12, "fits": 12, "instability_fits": 0},
        seconds=0.1,
        cyclic_share=np.nan,
    )


def _measures(values):
    return dict(zip(MEASURES, values["measures"], strict=True))


def test_the_first_hit_and_the_final_choice_on_a_hand_made_trace():
    config, dags, losses, _, landscape = _hand_made()
    best = int(np.argmin(losses))
    order = np.argsort(losses)
    # Two worse graphs, the minimiser, then a graph between them.
    rows = [order[-1], order[-2], best, order[5]]
    values = method_values(
        _search(dags[rows], losses[rows]), config, landscape, "test"
    )
    found = _measures(values)
    assert found["hit_evaluations"] == 3
    assert found["hit_computations"] == 9
    assert found["chosen_loss"] == losses[best]
    assert found["exact"] == 1.0 and found["hamming"] == 0.0
    np.testing.assert_array_equal(
        values["best"], [losses[rows[1]], losses[best]]
    )
    # A trace without the minimiser is censored at B + 1.
    missed = method_values(
        _search(dags[rows[:2]], losses[rows[:2]]), config, landscape, "test"
    )
    assert _measures(missed)["hit_evaluations"] == config.budget + 1
    # Only greedy search counts the climbs it finished.
    assert np.isnan(found["finished_climbs"])
    climbed = replace(_search(dags[rows], losses[rows]), climbs=2)
    values = method_values(climbed, config, landscape, "test")
    assert _measures(values)["finished_climbs"] == 2


def _row_at(space, dags, truth, distance):
    """The first of ``dags`` at the structural Hamming ``distance`` from
    ``truth``."""
    true = space.adjacency(truth)
    return next(
        row
        for row in range(len(dags))
        if hamming_distance(space.adjacency(dags[row]), true) == distance
    )


def test_a_tie_for_the_final_choice_is_scored_as_a_uniform_pick():
    """The truth and another graph tie the lowest loss. The final choice,
    the first of them in the order of the trace, is the truth in one
    order and not in the other; a uniform pick between them is the truth
    with 1/2 in both orders, at the mean of their distances to it."""
    config, dags, losses, _, landscape = _hand_made()
    space = FAMILIES[config.family].space(config.condition)
    best = int(np.argmin(losses))
    other = _row_at(space, dags, landscape.truth, 2)
    level = landscape.minimum + 1.0
    found = [
        _measures(
            method_values(
                _search(dags[rows], [level, level]), config, landscape, "test"
            )
        )
        for rows in ([best, other], [other, best])
    ]
    assert [each["exact"] for each in found] == [1.0, 0.0]
    assert [each["hamming"] for each in found] == [0.0, 2.0]
    for each in found:
        assert each["chosen_ties"] == 2
        assert each["exact_pick"] == 0.5
        assert each["hamming_pick"] == 1.0


def test_a_pick_among_ties_without_the_truth_never_selects_it():
    """Two graphs at distances 1 and 3 from the truth tie the lowest loss
    up to rounding, and the truth was evaluated with a higher loss: the
    pick is never the truth and lies at 2 from it on average, while the
    final choice is the graph lower by the rounding error."""
    config, dags, losses, _, landscape = _hand_made()
    space = FAMILIES[config.family].space(config.condition)
    near = _row_at(space, dags, landscape.truth, 1)
    far = _row_at(space, dags, landscape.truth, 3)
    level = landscape.minimum + 1.0
    rows = [near, far, int(np.argmin(losses))]
    found = _measures(
        method_values(
            _search(dags[rows], [level, level - 1e-13, level + 1.0]),
            config,
            landscape,
            "test",
        )
    )
    assert (found["exact"], found["hamming"]) == (0.0, 3.0)
    assert found["chosen_ties"] == 2
    assert found["exact_pick"] == 0.0
    assert found["hamming_pick"] == 2.0


def test_a_single_graph_of_the_lowest_loss_is_the_pick():
    """Without a tie the pick is the final choice, whether that is the
    truth or not."""
    config, dags, losses, _, landscape = _hand_made()
    order = np.argsort(losses)
    outcomes = []
    for rows in (
        [order[-1], order[0], order[5]],
        [order[-1], order[-2], order[5]],
    ):
        found = _measures(
            method_values(
                _search(dags[rows], losses[rows]), config, landscape, "test"
            )
        )
        assert found["chosen_ties"] == 1
        assert found["exact_pick"] == found["exact"]
        assert found["hamming_pick"] == found["hamming"]
        outcomes.append((found["exact"], found["hamming"] > 0))
    # The premise: the final choice is the truth in the first trace only.
    assert outcomes == [(1.0, False), (0.0, True)]


def test_a_graph_listed_twice_counts_once_in_the_pick():
    config, dags, losses, _, landscape = _hand_made()
    space = FAMILIES[config.family].space(config.condition)
    other = _row_at(space, dags, landscape.truth, 2)
    rows = [other, other, int(np.argmin(losses))]
    found = uniform_pick(space, dags[rows], [1.0] * 3, landscape.truth)
    assert found == {
        "chosen_ties": 2.0,
        "exact_pick": 0.5,
        "hamming_pick": 1.0,
    }


def test_the_mass_and_the_weights_are_pi_on_the_evaluated_graphs():
    config, dags, losses, pi, landscape = _hand_made()
    rows = [7, 100, 300, int(np.argmin(losses))]
    values = method_values(
        _search(dags[rows], losses[rows]), config, landscape, "test"
    )
    found = _measures(values)
    # Read at 2 and at 4 = B evaluations, the first entries of the trace.
    np.testing.assert_allclose(
        values["covered"], [pi[rows[:2]].sum(), pi[rows].sum()], rtol=1e-12
    )
    np.testing.assert_allclose(
        values["log_covered"],
        np.log([pi[rows[:2]].sum(), pi[rows].sum()]),
        rtol=1e-12,
    )
    assert found["covered"] == values["covered"][-1]
    assert found["log_covered"] == values["log_covered"][-1]
    weights = pi[rows] @ dags[rows] / pi[rows].sum()
    np.testing.assert_allclose(values["weighted_edges"], weights, rtol=1e-12)
    exact = landscape.edge_probabilities
    np.testing.assert_allclose(
        found["weights_max_error"], np.abs(weights - exact).max()
    )
    np.testing.assert_allclose(
        found["weights_mean_error"], np.abs(weights - exact).mean()
    )
    truth = landscape.truth
    np.testing.assert_allclose(
        found["weights_brier"], np.mean((weights - truth) ** 2)
    )
    assert found["weights_median_exact"] == float(
        np.array_equal(weights > 0.5, truth)
    )


def test_a_graph_outside_the_table_is_an_error_naming_the_dataset():
    """A loss below the minimum by more than ln Z_rel gives the graphs
    more than the whole mass of pi."""
    config, dags, losses, _, landscape = _hand_made()
    rows = [3, int(np.argmin(losses))]
    lowered = losses[rows] - [0.0, landscape.log_relative + 0.5]
    with pytest.raises(ValueError, match="dataset 7: the evaluated graphs"):
        method_values(
            _search(dags[rows], lowered), config, landscape, "dataset 7"
        )
    with pytest.raises(ValueError, match="dataset 7: the loss differs"):
        check_losses(landscape, _search(dags[rows], lowered), "dataset 7")
    # A difference within a tie is the same loss.
    check_losses(
        landscape,
        _search(dags[[3, 4]], losses[[3, 4]] * (1 + 1e-12)),
        "dataset 7",
    )


def test_the_graph_of_the_weighted_edges_takes_those_above_one_half():
    """Two graphs of equal loss, the truth and the truth with one edge
    more: that edge has weighted probability 1/2, which is not above 1/2,
    so the graph of the weighted edges is the truth; also when the larger
    graph is lower by a rounding error."""
    config, dags, losses, _, landscape = _hand_made()
    truth = landscape.truth
    larger = [
        row
        for row in range(len(dags))
        if dags[row].sum() == truth.sum() + 1 and np.all(dags[row] >= truth)
    ][0]
    masks = dags[[int(np.argmin(losses)), larger]]
    extra = dags[larger] & ~truth
    level = landscape.minimum + 1.0
    for lower in (0.0, 1e-13):
        values = method_values(
            _search(masks, [level, level - lower]), config, landscape, "test"
        )
        edges = values["weighted_edges"]
        np.testing.assert_allclose(edges[extra], 0.5, atol=1e-12)
        np.testing.assert_array_equal(edges[~extra], truth[~extra])
        assert _measures(values)["weights_median_exact"] == 1.0
    # The premise of the second case: rounding put the extra edge above 1/2.
    assert edges[extra][0] > 0.5


def test_a_cyclic_graph_in_a_trace_is_an_error():
    config, dags, losses, _, landscape = _hand_made()
    space = FAMILIES[config.family].space(config.condition)
    cycle = space.mask(np.roll(np.eye(4, dtype=bool), 1, axis=1))
    masks = np.array([dags[0], cycle])
    with pytest.raises(ValueError, match="cyclic"):
        method_values(
            _search(masks, landscape.losses(masks)), config, landscape, "x"
        )


def test_the_three_estimates_and_the_chains_kept_apart():
    config, dags, losses, _, landscape = _hand_made()
    first, second = dags[[1, 2, 2, 5]], dags[[9, 9, 2]]
    chains = [first, None, second]
    samples = np.concatenate([first, second])
    final = dags[[2, 9]]
    rows = [1, 2, 5, 9]
    values = method_values(
        _search(dags[rows], losses[rows], samples, chains, final),
        config,
        landscape,
        "test",
    )
    found = _measures(values)
    exact, truth = landscape.edge_probabilities, landscape.truth
    for name, estimate in (
        ("frequencies", samples.mean(axis=0)),
        ("final", final.mean(axis=0)),
    ):
        gap = np.abs(estimate - exact)
        np.testing.assert_allclose(found[f"{name}_max_error"], gap.max())
        np.testing.assert_allclose(found[f"{name}_mean_error"], gap.mean())
        np.testing.assert_allclose(
            found[f"{name}_brier"], np.mean((estimate - truth) ** 2)
        )
    np.testing.assert_array_equal(values["sample_edges"], samples.mean(0))
    np.testing.assert_array_equal(values["final_edges"], final.mean(0))
    # One row per member of the largest sampler; a chain without a state
    # and the rows beyond the chains have no frequency, not 0.
    edges = values["chain_edges"]
    assert edges.shape == (chain_slots(config), dags.shape[1]) == (8, 12)
    np.testing.assert_array_equal(edges[0], first.mean(axis=0))
    np.testing.assert_array_equal(edges[2], second.mean(axis=0))
    assert np.isnan(edges[1]).all() and np.isnan(edges[3:]).all()
    gap = np.abs(first.mean(axis=0) - second.mean(axis=0)).max()
    assert found["chain_gap"] == gap > 0
    lone = method_values(
        _search(dags[rows], losses[rows], first, [first, None], final),
        config,
        landscape,
        "test",
    )
    assert np.isnan(_measures(lone)["chain_gap"])
    # An optimiser has neither frequencies nor chains.
    optimiser = _measures(
        method_values(_search(dags[rows], losses[rows]), config, landscape, "")
    )
    assert np.isnan(optimiser["frequencies_max_error"])
    assert np.isnan(optimiser["chain_gap"])


def test_the_burn_in_drops_the_first_states_of_each_chain():
    config = search_config(5, 64)
    space = FAMILIES[config.family].space(config.condition)
    setting = Setting(None, None, config.start_probability, None)
    runner = _Chains(
        MH_UNIFORM, space, None, None, starts(config, space, 0), setting
    )
    states = [np.full((8, space.size), number % 2 == 0) for number in range(4)]
    for number, chain in enumerate(states):
        chain[:, 0] = np.arange(8) >= 2 * (number + 1)
    runner.paths = [[chain[:3], chain[3:]] for chain in states[:3]] + [[]]
    kept = runner.chain_samples(0.25)
    for chain, found in zip(states[:3], kept[:3]):
        np.testing.assert_array_equal(found, chain[2:])
    assert kept[3] is None
    np.testing.assert_array_equal(
        runner.samples(0.25), np.concatenate([c[2:] for c in states[:3]])
    )


def _dataset(nodes=5, hidden=False, index=0):
    condition = search_condition(nodes, hidden)
    return build_dataset("random", SEED, index, condition)


def test_a_run_keeps_the_samples_of_its_chains_after_the_burn_in():
    config = search_config(
        5,
        256,
        criterion=NAMED[PRICED[False]],
        burn_in=0.5,
    )
    for method in (MH_UNIFORM, POPULATION_MH):
        search, _ = run_search(method, config, _dataset(), 0, None)
        kept = [chain for chain in search.chains if chain is not None]
        assert len(kept) == method.members
        np.testing.assert_array_equal(search.samples, np.concatenate(kept))
        # Half of the states of each chain are dropped. A chain of MH
        # makes one proposal per state, so the chains together keep half
        # of the proposals, up to one state each; every member of
        # population MH holds a state at every step of the population.
        if method.kind == "mh":
            half = search.proposals // 2
            assert half <= len(search.samples) <= half + method.members
        else:
            steps = search.proposals
            assert len(search.samples) == method.members * (steps - steps // 2)


def test_the_cap_stops_a_method_that_keeps_returning():
    config = search_config(5, 256, criterion=NAMED[PRICED[False]], cap=1)
    search, _ = run_search(MH_UNIFORM, config, _dataset(), 0, None)
    # One round of four chains makes 64 proposals.
    assert config.budget <= search.proposals < config.budget + 64
    assert search.evaluations < config.budget


def test_every_method_starts_from_the_empty_graph():
    config = search_config(5, 32, criterion=NAMED[PRICED[False]])
    space = FAMILIES[config.family].space(config.condition)
    assert not np.any(next(starts(config, space, 0)))
    for method in (MH_UNIFORM, GREEDY):
        search, _ = run_search(method, config, _dataset(), 0, None)
        assert not search.masks[0].any()


def _climbs(monkeypatch):
    """The start of every climb of greedy search, as it is asked for, and
    whether the climb finished before the budget."""
    found, finished = [], []

    def recorded(space, loss, start, max_evaluations):
        found.append(np.array(start, dtype=bool))
        result = core.greedy_search(
            space, loss, start=start, max_evaluations=max_evaluations
        )
        finished.append(not result.budget_exhausted)
        return result

    monkeypatch.setattr(experiment_search, "greedy_search", recorded)
    return found, finished


def test_greedy_search_climbs_from_the_common_starts(monkeypatch):
    """The starts are the empty graph and the random DAGs of the stream
    STARTS, those of the other methods first; a climb takes one each."""
    config = search_config(5, 256, criterion=NAMED[PRICED[False]])
    space = FAMILIES[config.family].space(config.condition)
    rng = stream(config.seed, config.family, 0, STARTS)
    expected = [np.zeros(space.size, dtype=bool)] + [
        np.array(random_dag(space, rng, config.start_probability))
        for _ in range(40)
    ]
    common = starts(config, space, 0)
    for graph in expected:
        np.testing.assert_array_equal(next(common), graph)
    found, finished = _climbs(monkeypatch)
    search, _ = run_search(GREEDY, config, _dataset(), 0, None)
    assert 3 <= len(found) <= len(expected)
    np.testing.assert_array_equal(found, expected[: len(found)])
    assert search.climbs == sum(finished) >= 2
    # Past the starts given, a climb starts from a DAG of its own stream.
    found.clear()
    loss = Tracker(lambda mask: float(np.sum(mask)))
    rng = stream(config.seed, config.family, 0, SEARCH)
    runner = _Greedy(
        GREEDY, space, loss, rng, expected[:2], Setting(None, None, 0.5, None)
    )
    for _ in range(3):
        runner.advance()
    own = random_dag(space, stream(config.seed, config.family, 0, SEARCH), 0.5)
    np.testing.assert_array_equal(found, expected[:2] + [np.array(own)])


def _tracker(table, space):
    return Tracker(
        lambda mask: float(graph_losses(table, space, np.array(mask))[0])
    )


def _table_loss(seed, space):
    table = np.random.default_rng(seed).uniform(0.0, 4.0, size=(3, 4))
    return _tracker(table, space)


def test_a_climb_is_charged_the_moves_it_scanned(monkeypatch):
    """The climb scans every acyclic neighbour of each graph it stands
    on; counted from the scans themselves: on three nodes 6 + 6 + 6 + 5
    moves, not the 6 candidate edges."""
    space = full_space(3)
    scanned = []
    original = core.neighbours

    def counted(space, mask):
        found = original(space, mask)
        scanned.append(len(found))
        return found

    monkeypatch.setattr(core, "neighbours", counted)
    cases = [
        (_table_loss(seed, space), moves)
        for seed, moves in ((0, 23), (1, 12), (2, 18))
    ]
    # Whole-number local losses make neighbours tie: the climb moves to
    # the first of the lowest, as the search does, and scans 6 + 6 + 5
    # moves; a move to the last of them would take another path.
    tied = np.array([[3, 2, 2, 1], [1, 0, 0, 0], [0, 3, 2, 3]], dtype=float)
    cases.append((_tracker(tied, space), 17))
    for loss, moves in cases:
        scanned.clear()
        runner = _Greedy(
            GREEDY,
            space,
            loss,
            None,
            [space.empty()],
            Setting(None, None, 0.5, None),
        )
        assert runner.advance() == sum(scanned) == moves
        assert runner.finished == 1


def test_a_climb_the_budget_stops_leaves_no_minimum():
    """Three graphs are not enough for the first climb on three nodes: it
    stops when it asks for a fourth, the third neighbour of the empty
    graph, on a graph that need not be a local minimum, so the
    population is the lowest graph evaluated."""
    space = full_space(3)
    loss = _table_loss(0, space)
    runner = _Greedy(
        GREEDY, space, loss, None, [space.empty()], Setting(None, None, 0.5, 3)
    )
    assert runner.advance() == 3
    trace = loss.trace()
    assert trace.evaluations == 3 and runner.finished == 0
    np.testing.assert_array_equal(
        runner.population(), trace.masks[[np.argmin(trace.losses)]]
    )
    # A climb that finished ends on a local minimum; one stopped later,
    # from a DAG with neighbours not yet evaluated, does not join it.
    loss = _table_loss(0, space)
    runner = _Greedy(
        GREEDY,
        space,
        loss,
        None,
        [space.empty()],
        Setting(None, None, 0.5, None),
    )
    runner.advance()
    (minimum,) = runner.population()
    assert all(
        loss(move.graph) >= loss(minimum)
        for move in neighbours(space, minimum)
    )
    seen = {tuple(mask) for mask in loss.trace().masks.tolist()}
    fresh = next(
        dag
        for dag in enumerated_dags(space)
        if tuple(dag.tolist()) not in seen
        and any(move.graph not in seen for move in neighbours(space, dag))
    )
    runner.starts = iter([fresh])
    runner.limit = loss.evaluations + 1
    runner.advance()
    assert runner.finished == 1
    np.testing.assert_array_equal(runner.population(), [minimum])


def test_a_method_counts_only_its_own_work_on_the_priced_loss():
    dataset = _dataset()
    criterion = NAMED[PRICED[False]]
    scoring = partial(stream, SEED, "random", 0, SCORING)
    score = fresh_score(criterion, dataset, scoring)
    assert score.scorer.computation_count == 0
    reference = priced(
        criterion, DagScorer(dataset, criterion.options, scoring())
    )
    assert score.weight == reference.weight > 0
    dags = enumerated_dags(dataset.space)[::997]
    np.testing.assert_array_equal(score.losses(dags), reference.losses(dags))
    assert score.scorer.computation_count > 0


def test_a_price_is_read_only_from_a_scorer_of_its_dataset_and_options():
    dataset = _dataset()
    criterion = NAMED[PRICED[False]]
    score = priced(
        criterion,
        DagScorer(dataset, criterion.options, stream(SEED, "random", 0, 1)),
    )
    other_options = NAMED["pooled + W λ=1"].options
    with pytest.raises(ValueError, match="the scorer has options"):
        score.on(
            DagScorer(dataset, other_options, stream(SEED, "random", 0, 1))
        )
    other_data = DagScorer(
        _dataset(index=1), criterion.options, stream(SEED, "random", 1, 1)
    )
    with pytest.raises(ValueError, match="reads another dataset"):
        score.on(other_data)


# A dataset whose generating graph is not a minimiser of the pooled
# score with the targets hidden; three graphs tie for the minimum.
OFF_TRUTH = 1


@pytest.fixture(scope="module")
def short_task():
    """Two methods with a budget too small to reach the minimum, on a
    dataset of five nodes with the targets hidden, under the pooled score
    with the doubled price."""
    config = search_config(
        5,
        8,
        hidden=True,
        datasets=OFF_TRUTH + 1,
        checkpoints=2,
        criterion=NAMED[PRICED[False]],
        methods=(MH_UNIFORM, GREEDY),
    )
    return config, search_task(config, (OFF_TRUTH,))


def test_the_reference_is_the_exact_landscape_by_enumeration(short_task):
    config, result = short_task
    values = result.values
    assert result.failures == []
    dataset = build_dataset("random", SEED, OFF_TRUTH, config.condition)
    scorer = DagScorer(
        dataset,
        config.criterion.options,
        stream(SEED, "random", OFF_TRUTH, SCORING),
    )
    dags = enumerated_dags(dataset.space)
    losses = priced(config.criterion, scorer).losses(dags)
    least = losses.min()
    pi = np.exp(-(losses - least))
    pi /= pi.sum()
    truth = dag_rows(dags, dataset.true_mask)[0]
    np.testing.assert_allclose(values["reference"], least, rtol=1e-12)
    np.testing.assert_allclose(values["truth_loss"], losses[truth], rtol=1e-12)
    np.testing.assert_allclose(
        values["log_relative"], logsumexp(-(losses - least)), atol=1e-9
    )
    np.testing.assert_allclose(values["exact_edges"], pi @ dags, atol=1e-9)
    np.testing.assert_allclose(
        values["truth_probability"], pi[truth], atol=1e-9
    )
    np.testing.assert_allclose(
        values["log_truth_probability"],
        -(losses[truth] - least) - logsumexp(-(losses - least)),
        atol=1e-9,
    )
    tied = np.abs(losses - least) <= 1e-9 * abs(least)
    # The premise of the dataset: the truth is no minimiser, and several
    # graphs tie.
    assert not tied[truth] and tied.sum() == 3
    assert values["exact_minimisers"] == tied.sum()
    assert values["exact_unique"] == 0.0
    edges = pi @ dags
    np.testing.assert_allclose(
        values["pi_brier"], np.mean((edges - dataset.true_mask) ** 2)
    )
    assert values["pi_median_exact"] == float(
        np.array_equal(median_graph(edges), dataset.true_mask)
    )
    # Neither method reaches the minimum within 8 graphs: the reference is
    # not the best they found.
    best = values["measures"][:, MEASURES.index("best_loss")]
    assert np.all(best > values["reference"] + 1)
    hits = values["measures"][:, MEASURES.index("hit_evaluations")]
    assert np.all(hits == config.budget + 1)


# A dataset on which the observational score ties the generating graph
# with one other DAG: the same graph with one edge reversed, which keeps
# its skeleton and v-structures.
TIED_TRUTH = 5


def test_a_truth_among_tied_minimisers_is_not_the_unique_one():
    config = search_config(
        5,
        8,
        datasets=TIED_TRUTH + 1,
        checkpoints=2,
        criterion=NAMED["observational + γ=ln(m)/2"],
        methods=(GREEDY,),
    )
    result = search_task(config, (TIED_TRUTH,))
    assert result.failures == []
    dataset = build_dataset("random", SEED, TIED_TRUTH, config.condition)
    scorer = DagScorer(
        dataset,
        config.criterion.options,
        stream(SEED, "random", TIED_TRUTH, SCORING),
    )
    dags = enumerated_dags(dataset.space)
    losses = priced(config.criterion, scorer).losses(dags)
    least = losses.min()
    tied = np.abs(losses - least) <= 1e-9 * abs(least)
    truth = dag_rows(dags, dataset.true_mask)[0]
    # The premise of the dataset: the truth ties one other graph.
    assert tied[truth] and tied.sum() == 2
    assert result.values["exact_minimisers"] == tied.sum()
    assert result.values["exact_unique"] == 0.0


def test_the_graph_of_pi_above_one_half_leaves_out_a_rounding_error(
    monkeypatch,
):
    """pi with the truth's edges at 1 and one more edge at 1/2 plus a
    rounding error: the graph above 1/2 is the truth."""
    real = experiment_search_task.exact_landscape

    def nudged(criterion, scorer, truth):
        landscape = real(criterion, scorer, truth)
        edges = landscape.truth.astype(float)
        edges[np.flatnonzero(~landscape.truth)[0]] = 0.5 + 1e-13
        return replace(landscape, edge_probabilities=edges)

    monkeypatch.setattr(
        "dagselect.experiment_search_task.exact_landscape", nudged
    )
    config = search_config(5, 8, datasets=1, checkpoints=2, methods=(GREEDY,))
    assert search_task(config, (0,)).values["pi_median_exact"] == 1.0


def test_a_part_beyond_the_exact_limit_is_refused_before_its_datasets(
    monkeypatch,
):
    def never(*arguments):
        raise AssertionError("a dataset was built")

    monkeypatch.setattr(
        "dagselect.experiment_search_task.build_dataset", never
    )
    assert search_tasks(search_config(12, 64, datasets=2)) == [(0,), (1,)]
    with pytest.raises(ValueError, match="takes at most 12"):
        run_search_experiment(search_config(13, 64, datasets=2), 1)


def test_a_method_whose_loss_misses_the_price_fails_with_the_cause(
    monkeypatch,
):
    """The search reads the loss without the price while the reference
    has it: every loss differs from the table, and the method fails."""
    config = search_config(
        5,
        16,
        datasets=1,
        checkpoints=2,
        criterion=NAMED[PRICED[False]],
        methods=(GREEDY,),
    )

    def unpriced(criterion, dataset, scoring):
        score = fresh_score(criterion, dataset, scoring)
        return replace(score, weight=0.0)

    monkeypatch.setattr("dagselect.experiment_search.fresh_score", unpriced)
    result = search_task(config, (0,))
    (failure,) = result.failures
    assert failure.variant == "greedy, restarts"
    assert "the loss differs from the exact table" in failure.cause
    assert result.values["failed"].tolist() == [True]
    assert np.isnan(result.values["measures"]).all()


def test_the_brier_score_is_against_the_generating_graph():
    """The generating graph need not be the graph of the edges to which
    pi gives more than 1/2: every Brier score is against the former."""
    config, dags, losses, _, landscape = _hand_made()
    median = median_graph(landscape.edge_probabilities)
    other = next(
        row
        for row in range(len(dags))
        if dags[row].sum() == 2 and not np.array_equal(dags[row], median)
    )
    landscape.truth = dags[other]
    samples, final = dags[[1, 2, 2, 5]], dags[[2, 9]]
    rows = [1, 2, 5, 9]
    values = method_values(
        _search(dags[rows], losses[rows], samples, [samples], final),
        config,
        landscape,
        "test",
    )
    found = _measures(values)
    for name, estimate in (
        ("weights", values["weighted_edges"]),
        ("frequencies", samples.mean(axis=0)),
        ("final", final.mean(axis=0)),
    ):
        brier = np.mean((estimate - dags[other]) ** 2)
        assert brier != pytest.approx(np.mean((estimate - median) ** 2))
        np.testing.assert_allclose(found[f"{name}_brier"], brier)


def test_the_effect_tests_run_only_for_a_method_that_reads_them(
    monkeypatch,
):
    """Their failure fails the diffusion algorithm alone, and their time
    is stored apart from every method's."""

    def broken(dataset):
        raise FloatingPointError("effect tests")

    settings = {
        "datasets": 1,
        "checkpoints": 2,
        "criterion": NAMED[PRICED[False]],
    }
    config = search_config(5, 16, methods=(MH_UNIFORM, GREEDY), **settings)
    monkeypatch.setattr(experiment_search_task, "significant_effects", broken)
    result = search_task(config, (0,))
    assert result.failures == [] and np.isnan(result.values["effects_seconds"])
    config = search_config(
        5, 16, methods=(MH_UNIFORM, GA_DIFFUSION), **settings
    )
    result = search_task(config, (0,))
    assert result.values["failed"].tolist() == [False, True]
    (failure,) = result.failures
    assert failure.variant == "GA diffusion"
    assert "FloatingPointError: effect tests" in failure.cause
    assert result.values["effects_seconds"] >= 0
