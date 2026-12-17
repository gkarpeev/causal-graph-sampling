"""Moves, samplers, genetic algorithms, greedy search and selection rules.

Most checks use hand-written losses over DAGs: the search layer needs only
candidate edges and a loss, which is also what the last tests fix.
"""

import ast
from pathlib import Path

import numpy as np
import pytest

import graphmh
from dagselect import (
    AcyclicityPrior,
    DagProposal,
    DagScorer,
    EdgeSpace,
    MoveWeights,
    ScoreOptions,
    Tracker,
    all_dags,
    bipartite_admissible,
    crossover_log_ratio,
    crossover_transition_matrix,
    effect_tests,
    exhaustive_search,
    genetic_crossover_search,
    genetic_diffusion_search,
    graph_counts,
    greedy_search,
    informed_move_weights,
    lowest_loss,
    make_dataset,
    median_probability_graph,
    mh_search,
    most_frequent,
    neighbours,
    penalised,
    population_mh_search,
    random_dag,
    random_scm,
    shortlist,
    state_frequencies,
    swap_parents,
)
from dagselect.moves import ADDITION, DELETION, REVERSAL
from graphmh import gibbs_distribution, mask_index, total_variation

SOURCE = Path(__file__).resolve().parents[1] / "src" / "dagselect"


def full_space(count):
    return EdgeSpace.from_admissible(~np.eye(count, dtype=bool))


def table_loss(graphs, values):
    """Loss defined by a table over the given graphs only."""
    lookup = {tuple(row): value for row, value in zip(graphs.tolist(), values)}
    return lambda mask: lookup[tuple(bool(v) for v in mask)]


def random_problem(count, seed):
    """Random losses over the DAGs and a non-uniform informed proposal."""
    space = full_space(count)
    dags = all_dags(space)
    generator = np.random.default_rng(seed)
    losses = 1.5 * generator.normal(size=len(dags))
    instability = generator.uniform(size=(1 << space.size, space.size))
    effects = generator.random((count, count)) < 0.4
    weights = informed_move_weights(
        space,
        instability=lambda mask: instability[mask_index(mask)],
        effects=effects,
        floor=0.1,
        boost=2.0,
    )
    return space, dags, losses, DagProposal(space, weights)


def hidden_target_loss(space, target, seed):
    """Hamming distance in the mask to a hidden DAG plus small fixed noise:
    a landscape with one known minimum."""
    generator = np.random.default_rng(seed)
    jitter = generator.uniform(0, 0.4, size=1 << space.size)
    target = np.array(target)

    def loss(mask):
        mask = np.array(mask, dtype=bool)
        return float(np.sum(mask != target)) + jitter[mask_index(mask)]

    return loss


def test_neighbours_are_the_acyclic_graphs_one_move_away():
    space = full_space(4)
    dags = all_dags(space)
    for row in dags:
        mask = tuple(row.tolist())
        moves = neighbours(space, mask)
        graphs = [move.graph for move in moves]
        assert len(set(graphs)) == len(graphs)
        assert np.all(space.is_acyclic(np.array(graphs)))
        changed = dags ^ row
        distance = changed.sum(axis=1)
        expected = {tuple(g) for g in dags[distance == 1].tolist()}
        for candidate in dags[distance == 2]:
            off, on = np.flatnonzero(candidate != row)
            if row[off] and space.reverse[off] == on:
                expected.add(tuple(candidate.tolist()))
            elif row[on] and space.reverse[on] == off:
                expected.add(tuple(candidate.tolist()))
        assert set(graphs) == expected
        for move in moves:
            if move.kind == REVERSAL:
                assert mask[move.edge] and move.graph[space.reverse[move.edge]]
            else:
                assert move.kind == (DELETION if mask[move.edge] else ADDITION)
    with pytest.raises(ValueError, match="acyclic"):
        neighbours(space, (True,) * space.size)


@pytest.mark.parametrize("count", [3, 4])
def test_dag_proposal_is_a_distribution_with_symmetric_support(count):
    _, dags, _, proposal = random_problem(count, seed=count)
    for row in dags.tolist():
        mask = tuple(row)
        moves = proposal.distribution(mask)
        assert sum(moves.values()) == pytest.approx(1.0)
        assert all(value > 0 for value in moves.values())
        for candidate in moves:
            assert mask in proposal.distribution(candidate)


@pytest.mark.parametrize("count", [3, 4])
def test_dag_chain_satisfies_detailed_balance(count):
    space, dags, losses, proposal = random_problem(count, seed=10 + count)
    loss = table_loss(dags, losses)
    matrix = graphmh.transition_matrix(loss, proposal, space.size, dags)
    target = gibbs_distribution(losses)
    flow = target[:, None] * matrix
    # A row whose moves are all accepted has 1 - sum = 0 up to rounding.
    assert matrix.min() >= -1e-15
    np.testing.assert_allclose(matrix.sum(axis=1), 1.0)
    np.testing.assert_allclose(flow, flow.T, atol=1e-15)
    np.testing.assert_allclose(target @ matrix, target, atol=1e-14)
    # A strictly positive power: irreducible and aperiodic over the DAGs.
    assert np.all(np.linalg.matrix_power(matrix, 2 * space.size) > 0)
    # The proposal is far from symmetric, so the Hastings correction matters.
    forward = proposal.distribution(tuple(dags[0]))
    ratios = [
        proposal.distribution(graph)[tuple(dags[0])] / value
        for graph, value in forward.items()
    ]
    assert max(ratios) > 1.5 * min(ratios)


def test_long_dag_chain_reproduces_the_exact_distribution():
    space, dags, losses, proposal = random_problem(3, seed=21)
    loss = table_loss(dags, losses)
    starts = [space.empty(), tuple(dags[-1])]
    result = mh_search(
        space, loss, proposal, starts, 30000, np.random.default_rng(5)
    )
    states = np.concatenate([chain.states for chain in result.chains])
    frequencies = state_frequencies(states, dags)
    assert total_variation(frequencies, gibbs_distribution(losses)) < 0.03
    for chain in result.chains:
        np.testing.assert_array_equal(
            chain.losses, [loss(state) for state in chain.states]
        )
        assert 0 < chain.acceptance_rate < 1


def test_tempered_chain_targets_the_flattened_distribution():
    space, dags, losses, proposal = random_problem(3, seed=22)
    loss = table_loss(dags, losses)
    result = mh_search(
        space,
        loss,
        proposal,
        [space.empty()],
        40000,
        np.random.default_rng(6),
        temperature=3.0,
    )
    frequencies = state_frequencies(result.chains[0].states, dags)
    tempered = gibbs_distribution(losses / 3.0)
    assert total_variation(frequencies, tempered) < 0.03
    assert total_variation(tempered, gibbs_distribution(losses)) > 0.1
    exact = exhaustive_search(space, loss, temperature=3.0, dags=dags)
    np.testing.assert_allclose(exact.probabilities, tempered)


def test_proposal_memoises_the_distribution_of_each_graph():
    space = full_space(3)
    calls = []

    def weights(mask):
        calls.append(mask)
        return MoveWeights(*(np.ones(space.size),) * 3)

    proposal = DagProposal(space, weights)
    mask = space.empty()
    first = proposal.distribution(mask)
    assert proposal.distribution(list(mask)) is first
    assert calls == [mask]
    with pytest.raises(ValueError, match="positive"):
        DagProposal(
            space, lambda m: MoveWeights(*(np.zeros(space.size),) * 3)
        ).distribution(mask)


def test_informed_weights_follow_instability_and_effects():
    space = full_space(3)
    mask = space.mask(np.array([[0, 1, 0], [0, 0, 0], [0, 1, 0]], bool))
    effects = np.zeros((3, 3), dtype=bool)
    effects[0, 2] = True
    instability = np.linspace(0.0, 1.0, space.size)
    weights = informed_move_weights(
        space, lambda m: instability, effects, floor=0.1, boost=3.0
    )(mask)
    present = np.array(mask)
    np.testing.assert_allclose(
        weights.deletion[present], 0.1 + instability[present]
    )
    np.testing.assert_array_equal(weights.deletion[~present], 1.0)
    np.testing.assert_array_equal(weights.reversal, weights.deletion)
    np.testing.assert_array_equal(
        weights.addition, np.where(np.arange(space.size) == 1, 4.0, 1.0)
    )
    distribution = DagProposal(
        space,
        informed_move_weights(space, lambda m: instability, effects, 0.1, 3.0),
    ).distribution(mask)
    added = space.mask(np.array([[0, 1, 1], [0, 0, 0], [0, 1, 0]], bool))
    other = space.mask(np.array([[0, 1, 0], [0, 0, 0], [1, 1, 0]], bool))
    assert distribution[added] == pytest.approx(4 * distribution[other])


def test_all_directed_graphs_with_a_soft_acyclicity_prior():
    space = full_space(3)
    masks = graphmh.all_masks(space.size)
    generator = np.random.default_rng(3)
    base = 0.5 * generator.normal(size=len(masks))

    def score(mask):
        return base[mask_index(mask)]

    cyclic = ~space.is_acyclic(np.array(masks))
    shares = []
    for weight in (0.0, 4.0):
        loss = penalised(score, AcyclicityPrior(space, weight))
        target = gibbs_distribution([loss(mask) for mask in masks])
        shares.append(target[cyclic].sum())
        proposal = graphmh.Proposal(swap_probability=0.3)
        matrix = graphmh.transition_matrix(loss, proposal, space.size)
        flow = target[:, None] * matrix
        np.testing.assert_allclose(flow, flow.T, atol=1e-15)
    assert shares[1] < 0.05 * shares[0]
    loss = penalised(score, AcyclicityPrior(space, 4.0))
    result = mh_search(
        space,
        loss,
        graphmh.Proposal(swap_probability=0.3),
        [(True,) * space.size],
        200,
        np.random.default_rng(0),
    )
    assert result.chains[0].states.shape == (201, space.size)


def test_swap_parents_exchanges_whole_parent_sets():
    space = full_space(3)
    first = space.mask(np.array([[0, 1, 1], [0, 0, 0], [0, 0, 0]], bool))
    second = space.mask(np.array([[0, 0, 0], [0, 0, 1], [0, 0, 0]], bool))
    children = swap_parents(space, first, second, [False, False, True])
    assert space.parent_sets(children[0]) == ((), (0,), (1,))
    assert space.parent_sets(children[1]) == ((), (), (0,))
    assert swap_parents(space, first, second, [True] * 3) == (second, first)
    assert swap_parents(space, first, second, [False] * 3) == (first, second)
    loss = table_loss(all_dags(space), np.zeros(25))
    assert crossover_log_ratio(space, loss, first, second, *children) == 0.0
    # 1 -> 2 in one graph and 2 -> 1 in the other: giving node 1 the parent
    # set of the other graph closes the cycle 1 -> 2 -> 1.
    forward = space.mask(np.array([[0, 0, 0], [0, 0, 1], [0, 0, 0]], bool))
    backward = space.mask(np.array([[0, 0, 0], [0, 0, 0], [0, 1, 0]], bool))
    closing = swap_parents(space, forward, backward, [False, True, False])
    assert not space.is_acyclic(closing[0])
    ratio = crossover_log_ratio(space, loss, forward, backward, *closing)
    assert ratio == -np.inf


def test_crossover_kernel_satisfies_detailed_balance():
    """Population of two over the 25 DAGs on three nodes; the losses are
    random over graphs, not a sum over nodes, so the ratio is not 1."""
    space = full_space(3)
    dags = all_dags(space)
    losses = 1.5 * np.random.default_rng(4).normal(size=len(dags))
    loss = table_loss(dags, losses)
    matrix = crossover_transition_matrix(space, loss, dags, temperature=1.3)
    single = gibbs_distribution(losses / 1.3)
    target = np.outer(single, single).ravel()
    flow = target[:, None] * matrix
    assert matrix.min() >= 0
    np.testing.assert_allclose(matrix.sum(axis=1), 1.0)
    np.testing.assert_allclose(flow, flow.T, atol=1e-15)
    np.testing.assert_allclose(target @ matrix, target, atol=1e-15)
    off_diagonal = matrix[~np.eye(len(matrix), dtype=bool)]
    proposal_share = 1 / 8  # one node set of the 8 on three nodes
    assert np.any((off_diagonal > 0) & (off_diagonal < proposal_share - 1e-9))


def test_crossover_of_a_decomposable_loss_is_always_accepted():
    space = full_space(3)
    dags = all_dags(space)
    generator = np.random.default_rng(5)
    sets = [(), (0,), (1,), (2,), (0, 1), (0, 2), (1, 2)]
    tables = [
        {
            parents: generator.normal()
            for parents in sets
            if node not in parents
        }
        for node in range(3)
    ]

    def loss(mask):
        parent_sets = space.parent_sets(mask)
        return sum(tables[node][parent_sets[node]] for node in range(3))

    for first, second in zip(dags[:12], dags[::-2][:12]):
        for flags in ([True, False, False], [False, True, True]):
            children = swap_parents(space, first, second, flags)
            ratio = crossover_log_ratio(space, loss, first, second, *children)
            if np.isfinite(ratio):
                assert ratio == pytest.approx(0.0, abs=1e-12)


def test_population_mh_samples_the_product_target():
    """Half of the steps are crossovers and a mutation moves one of the two
    members, so each member makes a quarter of the MH steps of a chain."""
    space, dags, losses, proposal = random_problem(3, seed=23)
    loss = table_loss(dags, losses)
    steps = 100_000
    result = population_mh_search(
        space,
        loss,
        proposal,
        [space.empty(), tuple(dags[-1])],
        steps,
        np.random.default_rng(7),
        crossover_probability=0.5,
    )
    history = result.history
    assert history.states.shape == (steps + 1, 2, space.size)
    members = history.states.reshape(-1, space.size)
    assert np.all(space.is_acyclic(members))
    frequencies = state_frequencies(members, dags)
    assert total_variation(frequencies, gibbs_distribution(losses)) < 0.03
    crossovers = history.moves == "crossover"
    assert 0.48 < crossovers.mean() < 0.52
    assert 0 < history.accepted[crossovers].mean() < 1
    for step in range(0, steps + 1, 997):
        for member in range(2):
            assert history.losses[step, member] == loss(
                history.states[step, member]
            )
    np.testing.assert_array_equal(result.population, history.states[-1])


def test_population_mh_on_dags_refuses_a_proposal_of_a_cyclic_graph():
    """graphmh.Proposal flips any edge, so from 0 -> 1 it proposes the
    cycle 0 <-> 1, and under a flat loss MH accepts it. On all directed
    graphs that is a state like any other; on DAGs it must raise and name
    the proposal, even when a high loss of the cycle gets it rejected. A
    DagProposal over another space of three edges has no cycle there,
    while the mask of all three is 0 -> 1 -> 2 -> 0 in the space of the
    search."""
    space = full_space(2)

    def run(space, proposal, acyclic=True, loss=lambda mask: 0.0):
        return population_mh_search(
            space,
            loss,
            proposal,
            [space.empty(), space.empty()],
            50,
            np.random.default_rng(0),
            crossover_probability=0.0,
            acyclic=acyclic,
        )

    flips = graphmh.Proposal()
    states = run(space, flips, acyclic=False).history.states
    assert (True, True) in {tuple(row) for row in states[:, 0].tolist()}
    for loss in (lambda mask: 0.0, lambda mask: 1e6 * all(mask)):
        with pytest.raises(
            ValueError,
            match=r"The mutation proposal Proposal proposed the cyclic graph "
            r"\(True, True\) in a search on DAGs",
        ):
            run(space, flips, loss=loss)
    # Rejected every time, the cycle is never a state.
    rejected = run(space, flips, False, lambda mask: 1e6 * all(mask))
    assert not rejected.history.states.all(axis=2).any()
    forward = EdgeSpace(3, ((0, 1), (1, 2), (0, 2)))
    around = EdgeSpace(3, ((0, 1), (1, 2), (2, 0)))
    states = run(forward, DagProposal(forward)).history.states
    assert (True, True, True) in {tuple(row) for row in states[:, 0].tolist()}
    with pytest.raises(
        ValueError,
        match=r"proposal DagProposal proposed the cyclic graph "
        r"\(True, True, True\)",
    ):
        run(around, DagProposal(forward))


class Complement(DagProposal):
    """Proposes the complement of every graph: on two nodes the two-cycle
    from the empty graph."""

    def distribution(self, mask):
        return {tuple(not value for value in mask): 1.0}


def test_population_mh_refuses_a_cycle_before_the_tracker_sees_it():
    """A refused cycle must not stay in the Tracker: a later search that
    shares it would return it as its best graph, here at the lowest loss.
    A subclass of DagProposal can override ``distribution``, so it is
    checked like any other proposal."""
    space = full_space(2)
    for proposal in (graphmh.Proposal(), Complement(space)):
        tracker = Tracker(lambda mask: -10.0 * all(mask))
        with pytest.raises(
            ValueError,
            match=rf"The mutation proposal {type(proposal).__name__} "
            r"proposed the cyclic graph \(True, True\) in a search on DAGs",
        ):
            population_mh_search(
                space,
                tracker,
                proposal,
                [space.empty(), space.empty()],
                50,
                np.random.default_rng(0),
                crossover_probability=0.0,
            )
        assert np.all(space.is_acyclic(tracker.trace().masks))
        later = exhaustive_search(space, tracker)
        assert later.best == ((False, False), 0.0)


@pytest.mark.parametrize("algorithm", ["crossover", "diffusion"])
def test_genetic_algorithms_keep_dags_improve_and_reproduce(algorithm):
    space = full_space(4)
    target = random_dag(space, np.random.default_rng(1), 0.5)
    loss = hidden_target_loss(space, target, seed=2)
    effects = space.adjacency(target)

    def run(seed):
        if algorithm == "crossover":
            return genetic_crossover_search(
                space, loss, 12, 1, 30, np.random.default_rng(seed)
            )
        return genetic_diffusion_search(
            space,
            loss,
            6,
            24,
            30,
            np.random.default_rng(seed),
            edge_probabilities=np.full(space.size, 0.3),
            effects=effects,
        )

    result = run(8)
    again = run(8)
    np.testing.assert_array_equal(result.trace.masks, again.trace.masks)
    np.testing.assert_array_equal(result.trace.losses, again.trace.losses)
    assert np.all(space.is_acyclic(result.trace.masks))
    assert np.all(space.is_acyclic(result.population))
    assert np.all(np.diff(result.generation_best) <= 0)
    assert result.best[0] == target
    assert len({tuple(row) for row in result.population.tolist()}) == len(
        result.population
    )


def test_genetic_algorithms_find_the_minimiser_of_a_scored_task():
    scm = random_scm(4, 0.5, np.random.default_rng(0))
    dataset = make_dataset(
        scm, np.random.default_rng(100), observational=300, interventional=100
    )
    scorer = DagScorer(
        dataset, ScoreOptions(stability_weight=1.0), np.random.default_rng(7)
    )
    space = dataset.space
    exact = exhaustive_search(space, scorer.loss)
    first = genetic_crossover_search(
        space, scorer.loss, 16, 1, 40, np.random.default_rng(0)
    )
    second = genetic_diffusion_search(
        space,
        scorer.loss,
        8,
        32,
        40,
        np.random.default_rng(0),
        effects=effect_tests(dataset).significant,
    )
    for result in (first, second):
        assert result.best == exact.best
        assert result.trace.evaluations < len(exact.population) / 2


def test_greedy_search_stops_in_a_local_minimum():
    space = full_space(4)
    dags = all_dags(space)
    losses = np.random.default_rng(9).normal(size=len(dags))
    loss = table_loss(dags, losses)
    result = greedy_search(
        space, loss, restarts=5, rng=np.random.default_rng(1)
    )
    assert len(result.population) == 6
    for mask, value in zip(result.population, result.population_losses):
        others = [loss(move.graph) for move in neighbours(space, mask)]
        assert min(others) >= value
    assert result.best[1] == result.population_losses.min()
    target = random_dag(space, np.random.default_rng(2), 0.5)
    smooth = greedy_search(space, hidden_target_loss(space, target, seed=3))
    assert smooth.best[0] == target


def test_searches_refuse_an_empty_set_of_starts():
    space = full_space(3)
    loss = table_loss(all_dags(space), np.zeros(25))
    rng = np.random.default_rng(0)
    with pytest.raises(ValueError, match="starting graph"):
        mh_search(space, loss, DagProposal(space), [], 10, rng)
    with pytest.raises(ValueError, match="starting graph"):
        population_mh_search(space, loss, DagProposal(space), [], 10, rng, 0.0)
    with pytest.raises(ValueError, match="starting graph"):
        genetic_crossover_search(space, loss, 4, 1, 2, rng, starts=[])


def test_exhaustive_search_gives_the_exact_target_and_marginals():
    space, dags, losses, _ = random_problem(3, seed=30)
    result = exhaustive_search(space, table_loss(dags, losses))
    target = gibbs_distribution(losses)
    np.testing.assert_allclose(result.probabilities, target)
    np.testing.assert_allclose(result.edge_probabilities, target @ dags)
    assert result.best == (tuple(dags[np.argmin(losses)]), losses.min())
    np.testing.assert_array_equal(result.trace.masks, dags)


def test_exhaustive_search_refuses_rows_that_are_not_distinct_dags():
    """pi_T is normalised over the rows given: under a flat loss the rows
    [empty, empty, 0 -> 1] gave 0 -> 1 the probability 1/3, not 1/2."""
    space = full_space(2)
    empty, edge, cycle = (False, False), (True, False), (True, True)

    def flat(mask):
        return 0.0

    result = exhaustive_search(space, flat, dags=[empty, edge])
    np.testing.assert_array_equal(result.edge_probabilities, [0.5, 0.0])
    with pytest.raises(ValueError, match="distinct: row 2 repeats row 0"):
        exhaustive_search(space, flat, dags=[empty, edge, empty])
    with pytest.raises(ValueError, match="Row 1 of the DAGs is cyclic"):
        exhaustive_search(space, flat, dags=[empty, cycle, edge])
    for wrong in ([empty + (False,)], empty):
        with pytest.raises(ValueError, match="rows of 2 entries"):
            exhaustive_search(space, flat, dags=wrong)
    with pytest.raises(ValueError, match="distinct: row 1 repeats row 0"):
        state_frequencies([empty], [edge, edge])
    # The share of each graph in no states at all was NaN.
    with pytest.raises(ValueError, match="The states are empty"):
        state_frequencies(np.zeros((0, 2), dtype=bool), [empty, edge])


def test_crossover_kernel_refuses_a_loss_that_is_not_finite():
    """min(0, NaN) is 0, so a NaN loss gave its crossover the probability
    of a sure move, and an infinite one passed for a cyclic child."""
    space = full_space(2)
    states = [(False, False), (True, False), (False, True)]
    for value in (np.nan, np.inf):
        table = dict(zip(states, (0.0, value, 0.0)))
        with pytest.raises(
            ValueError, match=r"Loss of graph \(True, False\) is not finite"
        ):
            crossover_transition_matrix(
                space, lambda mask: table[tuple(mask)], states
            )


def test_trace_records_first_evaluations_and_local_fits():
    dataset = make_dataset(
        random_scm(4, 0.5, np.random.default_rng(3)),
        np.random.default_rng(4),
        observational=100,
        interventional=50,
    )
    scorer = DagScorer(
        dataset, ScoreOptions(stability_weight=1.0), np.random.default_rng(5)
    )
    space = dataset.space
    scorer.loss(space.empty())
    result = greedy_search(
        space, scorer.loss, fit_count=lambda: scorer.fit_count
    )
    trace = result.trace
    assert len({tuple(row) for row in trace.masks.tolist()}) == len(
        trace.masks
    )
    np.testing.assert_array_equal(
        trace.losses, [scorer.loss(mask) for mask in trace.masks]
    )
    # The empty graph was scored before the search began.
    assert trace.fits[0] == 0
    assert np.all(np.diff(trace.fits) >= 0)
    assert trace.fits[-1] == scorer.fit_count - 4
    assert np.all(np.diff(trace.best_so_far()) <= 0)
    tracker = Tracker(lambda mask: np.nan)
    with pytest.raises(ValueError, match="not finite"):
        tracker(space.empty())


def test_selection_rules_on_a_hand_made_sample():
    space = full_space(3)
    a = space.mask(np.array([[0, 1, 0], [0, 0, 1], [0, 0, 0]], bool))
    b = space.mask(np.array([[0, 1, 0], [0, 0, 0], [0, 1, 0]], bool))
    c = space.mask(np.array([[0, 0, 0], [0, 0, 1], [1, 0, 0]], bool))
    sample = np.array([b, a, a, c, b, a, c, b, c])
    assert graph_counts(sample) == {b: 3, a: 3, c: 3}
    assert most_frequent(sample) == (b, 1 / 3)
    assert most_frequent(sample[1:]) == (a, 3 / 8)
    assert lowest_loss(sample, np.arange(9.0)[::-1]) == (c, 0.0)
    # In sample[1:] a and c occur three times and b twice.
    loss = {a: 2.0, b: 0.1, c: 0.5}.get
    assert shortlist(sample[1:], loss, size=1) == a
    assert shortlist(sample[1:], loss, size=2) == c
    assert shortlist(sample[1:], loss, size=3) == b
    # Edge frequencies: 0 -> 1 in 6/9, 1 -> 2 in 6/9, 2 -> 0 in 3/9 and
    # 2 -> 1 in 3/9: the median graph is 0 -> 1 -> 2, acyclic.
    graph, acyclic = median_probability_graph(space, sample)
    assert graph == a and acyclic
    cycle = [
        space.mask(np.array(m, bool))
        for m in (
            [[0, 1, 0], [0, 0, 1], [0, 0, 0]],
            [[0, 0, 0], [0, 0, 1], [1, 0, 0]],
            [[0, 1, 0], [0, 0, 0], [1, 0, 0]],
        )
    ]
    graph, acyclic = median_probability_graph(space, np.array(cycle))
    assert sum(graph) == 3 and not acyclic


def test_selection_rules_refuse_an_empty_sample_and_a_loss_not_finite():
    """A sample emptied by its burn-in gave the empty graph as its median
    graph, and a NaN loss came out as the lowest one."""
    space = full_space(3)
    a, b = (tuple(row) for row in all_dags(space)[[1, 2]].tolist())
    empty = np.zeros((0, space.size), dtype=bool)
    with pytest.raises(ValueError, match=r"masks, not one of shape \(0, 6\)"):
        median_probability_graph(space, empty)
    assert lowest_loss([a, b], [2.0, 1.0]) == (b, 1.0)
    assert shortlist([a, b], {a: 2.0, b: 1.0}.get, size=2) == b
    for value in (np.nan, np.inf, -np.inf):
        with pytest.raises(ValueError, match=f"graph 0 of 2 is {value}"):
            lowest_loss([a, b], [value, 1.0])
        with pytest.raises(ValueError, match=f"graph 0 of 2 is {value}"):
            shortlist([a, b], {a: value, b: 1.0}.get, size=2)


def test_search_code_does_not_import_the_scorer():
    for name in ("moves.py", "search.py", "selection.py"):
        tree = ast.parse((SOURCE / name).read_text())
        imported = set()
        for node in ast.walk(tree):
            if isinstance(node, ast.ImportFrom):
                imported.add(("." * node.level) + (node.module or ""))
            elif isinstance(node, ast.Import):
                imported.update(alias.name for alias in node.names)
        assert not {".scoring", ".data", ".effects", ".priors"} & imported
        assert not any(
            module.startswith(("emlab", "eqgraph", "dagselect.scoring"))
            for module in imported
        )


def test_search_runs_on_a_bipartite_edge_list_with_a_hand_written_loss():
    """Twelve term -> child edges into two children, as in laboratory 4,
    and a loss that is a sum over the children; no dataset, no scorer."""
    admissible = bipartite_admissible(8, sources=range(6), sinks=(6, 7))
    space = EdgeSpace.from_admissible(admissible)
    assert space.size == 12
    truth = np.zeros(12, dtype=bool)
    truth[[0, 3, 7]] = True
    price = np.where(space.edge_children == 6, 0.1, 0.2)

    def loss(mask):
        mask = np.array(mask, dtype=bool)
        return sum(
            float(np.sum(mask[into] != truth[into]) + price[into] @ mask[into])
            for into in (space.edge_children == 6, space.edge_children == 7)
        )

    dags = all_dags(space)
    assert len(dags) == 1 << 12
    proposal = DagProposal(space)
    chains = mh_search(
        space, loss, proposal, [space.empty()], 3000, np.random.default_rng(0)
    )
    assert chains.best[0] == tuple(truth.tolist())
    genetic = genetic_crossover_search(
        space, loss, 10, 1, 40, np.random.default_rng(1)
    )
    assert genetic.best[0] == tuple(truth.tolist())
