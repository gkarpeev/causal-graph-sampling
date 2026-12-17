"""Locally balanced and informed proposals, the bounded proposal cache, the
Tracker and graph indices beyond 63 edges."""

import numpy as np
import pytest

import graphmh
from dagselect import (
    DagProposal,
    DagScorer,
    EdgeSpace,
    LocallyBalancedProposal,
    MoveWeights,
    ScoreOptions,
    Tracker,
    all_dags,
    informed_move_weights,
    make_dataset,
    mh_search,
    neighbours,
    population_mh_search,
    random_scm,
    state_frequencies,
)
from dagselect.moves import DELETION, REVERSAL
from graphmh import gibbs_distribution, mask_index, total_variation


def full_space(count):
    return EdgeSpace.from_admissible(~np.eye(count, dtype=bool))


def table_loss(graphs, values):
    """Loss defined by a table over the given graphs only."""
    lookup = {tuple(row): value for row, value in zip(graphs.tolist(), values)}
    return lambda mask: lookup[tuple(bool(v) for v in mask)]


def random_table(count, seed):
    space = full_space(count)
    dags = all_dags(space)
    losses = 1.5 * np.random.default_rng(seed).normal(size=len(dags))
    return space, dags, losses, table_loss(dags, losses)


def balance(space, loss, mask, temperature):
    """Weights exp(-(loss(G') - loss(G)) / (2 T)) of the neighbours G' of G
    and their sum Z(G), straight from the definition."""
    here = loss(mask)
    weights = {
        move.graph: np.exp(-(loss(move.graph) - here) / (2 * temperature))
        for move in neighbours(space, mask)
    }
    return weights, sum(weights.values())


@pytest.mark.parametrize("temperature", [1.0, 2.5])
def test_locally_balanced_proposal_follows_its_definition(temperature):
    space, dags, _, loss = random_table(3, seed=1)
    proposal = LocallyBalancedProposal(space, loss, temperature)

    def tempered(mask):
        return loss(mask) / temperature

    for row in dags[::4].tolist():
        mask = tuple(row)
        weights, total = balance(space, loss, mask, temperature)
        moves = proposal.distribution(mask)
        assert set(moves) == set(weights)
        for graph, weight in weights.items():
            assert moves[graph] == pytest.approx(weight / total, rel=1e-12)
            # Acceptance min(1, Z(G) / Z(G')).
            _, back = balance(space, loss, graph, temperature)
            ratio = graphmh.log_acceptance_ratio(
                tempered, proposal, mask, graph
            )
            assert ratio == pytest.approx(np.log(total / back), abs=1e-12)


@pytest.mark.parametrize("count", [3, 4])
def test_locally_balanced_chain_satisfies_detailed_balance(count):
    space, dags, losses, loss = random_table(count, seed=10 + count)
    temperature = 1.5
    proposal = LocallyBalancedProposal(space, loss, temperature)
    matrix = graphmh.transition_matrix(
        lambda mask: loss(mask) / temperature, proposal, space.size, dags
    )
    target = gibbs_distribution(losses / temperature)
    flow = target[:, None] * matrix
    assert matrix.min() >= -1e-15
    np.testing.assert_allclose(matrix.sum(axis=1), 1.0)
    np.testing.assert_allclose(flow, flow.T, rtol=1e-12, atol=1e-18)
    np.testing.assert_allclose(target @ matrix, target, rtol=1e-12)
    assert np.all(np.linalg.matrix_power(matrix, 2 * space.size) > 0)
    # q depends on the losses, so it is far from symmetric.
    forward = proposal.distribution(tuple(dags[0]))
    ratios = [
        proposal.distribution(graph)[tuple(dags[0])] / value
        for graph, value in forward.items()
    ]
    assert max(ratios) > 2 * min(ratios)


def test_long_locally_balanced_chain_reproduces_the_exact_distribution():
    space, dags, losses, loss = random_table(3, seed=21)
    tracker = Tracker(loss)
    proposal = LocallyBalancedProposal(space, tracker)
    starts = [space.empty(), tuple(dags[-1])]
    result = mh_search(
        space, tracker, proposal, starts, 20000, np.random.default_rng(5)
    )
    states = np.concatenate([chain.states for chain in result.chains])
    frequencies = state_frequencies(states, dags)
    assert total_variation(frequencies, gibbs_distribution(losses)) < 0.03
    for chain in result.chains:
        assert 0 < chain.acceptance_rate < 1


def test_shared_tracker_counts_what_the_balanced_proposal_evaluates():
    dataset = make_dataset(
        random_scm(4, 0.5, np.random.default_rng(3)),
        np.random.default_rng(4),
        observational=100,
        interventional=50,
    )
    scorer = DagScorer(dataset, ScoreOptions(), np.random.default_rng(5))
    space = dataset.space
    seen = []

    def loss(mask):
        seen.append(tuple(mask))
        return scorer.loss(mask)

    tracker = Tracker(loss, lambda: scorer.computation_count)
    proposal = LocallyBalancedProposal(space, tracker)
    rng = np.random.default_rng(6)
    result = mh_search(space, tracker, proposal, [space.empty()], 30, rng)
    trace = result.trace
    # Every graph the loss saw is in the trace once, in the order seen.
    assert [tuple(row) for row in trace.masks.tolist()] == seen
    assert trace.fits[-1] == scorer.computation_count
    visited = {tuple(row) for row in result.chains[0].states.tolist()}
    assert trace.evaluations > 4 * len(visited)
    with pytest.raises(ValueError, match="give fit_count to the Tracker"):
        mh_search(
            space, tracker, proposal, [space.empty()], 1, rng, fit_count=len
        )


def test_searches_refuse_a_balanced_proposal_with_another_loss():
    """One step from the empty graph on three nodes makes the proposal
    score both neighbourhoods: the empty graph with its 6 one-edge
    neighbours, then the 4 graphs that add an edge to the proposed one.
    The trace holds these 11 only when the proposal and the search share
    one Tracker; any other wiring is refused before the first step."""
    space, _, _, loss = random_table(3, seed=1)
    seen = set()

    def counted(mask):
        seen.add(tuple(bool(value) for value in mask))
        return loss(mask)

    tracker = Tracker(counted)
    shared = mh_search(
        space,
        tracker,
        LocallyBalancedProposal(space, tracker),
        [space.empty()],
        1,
        np.random.default_rng(0),
    )
    assert len(seen) == shared.trace.evaluations == 1 + 6 + 4
    rng = np.random.default_rng(0)
    for proposal_loss, search_loss in (
        (counted, counted),
        (counted, tracker),
        (Tracker(counted), counted),
        (Tracker(counted), Tracker(counted)),
    ):
        proposal = LocallyBalancedProposal(space, proposal_loss)
        with pytest.raises(ValueError, match="not through the Tracker"):
            mh_search(space, search_loss, proposal, [space.empty()], 1, rng)
        with pytest.raises(ValueError, match="not through the Tracker"):
            population_mh_search(
                space, search_loss, proposal, [space.empty()] * 2, 1, rng
            )


def test_far_worse_neighbours_keep_a_positive_probability():
    space = full_space(2)
    losses = {(False, False): 0.0, (True, False): 1e4, (False, True): 1.0}
    proposal = LocallyBalancedProposal(space, lambda mask: losses[mask])
    moves = proposal.distribution((False, False))
    assert moves[(True, False)] > 0
    assert moves[(False, True)] == pytest.approx(1.0)
    with pytest.raises(ValueError, match="temperature"):
        LocallyBalancedProposal(space, len, temperature=0.0)


def test_reversal_weight_is_separate_from_the_deletion_weight():
    space = full_space(3)
    mask = space.mask(np.array([[0, 1, 0], [0, 0, 0], [0, 1, 0]], bool))
    instability = np.linspace(0.0, 1.0, space.size)
    common = informed_move_weights(space, lambda m: instability)(mask)
    np.testing.assert_array_equal(common.reversal, common.deletion)
    separate = informed_move_weights(
        space, lambda m: instability, reversal_weight=0.25
    )
    weights = separate(mask)
    np.testing.assert_array_equal(weights.deletion, common.deletion)
    np.testing.assert_array_equal(weights.reversal, 0.25)
    moves = DagProposal(space, separate).distribution(mask)
    by_kind = {}
    for move in neighbours(space, mask):
        by_kind[move.kind, move.edge] = moves[move.graph]
    for edge in np.flatnonzero(mask):
        assert by_kind[REVERSAL, edge] / by_kind[DELETION, edge] == (
            pytest.approx(0.25 / (0.1 + instability[edge]))
        )
    for wrong in (0.0, -1.0, np.inf, np.nan):
        with pytest.raises(ValueError, match="reversal weight"):
            informed_move_weights(space, reversal_weight=wrong)


def test_bounded_cache_forgets_the_least_recently_used_graph():
    space = full_space(3)
    calls = []

    def weights(mask):
        calls.append(mask)
        return MoveWeights(*(np.ones(space.size),) * 3)

    a, b, c = (tuple(row) for row in all_dags(space)[:3].tolist())
    proposal = DagProposal(space, weights, cache_size=2)
    for mask in (a, b, a, c, a, b):
        proposal.distribution(mask)
    # c pushed out b, the graph used least recently, and kept a.
    assert calls == [a, b, c, b]
    with pytest.raises(ValueError, match="at least one"):
        DagProposal(space, cache_size=0)


@pytest.mark.parametrize("balanced", [False, True])
def test_cache_size_changes_no_chain(balanced):
    space, dags, losses, loss = random_table(4, seed=30)
    table = np.random.default_rng(31).uniform(size=(1 << space.size, 12))
    states = []
    for cache_size in (None, 1, 3):
        tracker = Tracker(loss)
        if balanced:
            proposal = LocallyBalancedProposal(
                space, tracker, cache_size=cache_size
            )
        else:
            proposal = DagProposal(
                space,
                informed_move_weights(
                    space, lambda m: table[mask_index(m)], reversal_weight=2.0
                ),
                cache_size=cache_size,
            )
        result = mh_search(
            space,
            tracker,
            proposal,
            [space.empty()],
            600,
            np.random.default_rng(7),
        )
        states.append(result.chains[0].states)
    np.testing.assert_array_equal(states[0], states[1])
    np.testing.assert_array_equal(states[0], states[2])
    assert len({tuple(row) for row in states[0].tolist()}) > 20


def test_tracker_keys_masks_of_one_length_only():
    tracker = Tracker(lambda mask: float(sum(mask)))
    generator = np.random.default_rng(0)
    masks = generator.random((6, 13)) < 0.5
    for mask in masks:
        tracker(mask)
    np.testing.assert_array_equal(tracker.trace().masks, masks)
    # Thirteen entries and sixteen pack into the same two bytes.
    for wrong in (np.zeros(16, bool), np.zeros(12, bool), masks[:2]):
        with pytest.raises(ValueError, match="one row of 13 entries"):
            tracker(wrong)


def test_graphs_beyond_63_edges_have_no_index_but_are_counted():
    np.testing.assert_array_equal(
        mask_index(np.ones(63, bool)), np.iinfo(np.int64).max
    )
    with pytest.raises(ValueError, match="64-bit"):
        mask_index(np.zeros(64, bool))
    empty = np.zeros(90, bool)
    first, last = empty.copy(), empty.copy()
    first[0], last[-1] = True, True
    graphs = np.array([empty, first, last])
    states = np.array([first, last, first, first])
    np.testing.assert_allclose(
        state_frequencies(states, graphs), [0.0, 0.75, 0.25]
    )
    with pytest.raises(ValueError, match="distinct"):
        state_frequencies(states, np.array([first, first]))
    with pytest.raises(ValueError, match="not in the list"):
        state_frequencies(states, graphs[:2])


def reference_chain(loss, proposal, start, steps, rng):
    """The sampler as it was before it kept the distribution of its state:
    q built three times per step, by the step and by the ratio."""
    mask = tuple(bool(value) for value in start)
    states, losses = [mask], [float(loss(mask))]
    proposed, accepted, log_ratio = [], [], []
    for _ in range(steps):
        moves = proposal.distribution(mask)
        candidates = list(moves)
        candidate = candidates[
            rng.choice(len(candidates), p=list(moves.values()))
        ]
        ratio, taken = 0.0, False
        if candidate != mask:
            ratio = graphmh.log_acceptance_ratio(
                loss, proposal, mask, candidate
            )
            if np.log(rng.uniform()) < ratio:
                mask, taken = candidate, True
        proposed.append(candidate)
        accepted.append(taken)
        log_ratio.append(ratio)
        states.append(mask)
        losses.append(float(loss(mask)))
    return states, losses, proposed, accepted, log_ratio


class CountingProposal:
    def __init__(self, proposal):
        self.proposal, self.builds = proposal, 0

    def distribution(self, mask):
        self.builds += 1
        return self.proposal.distribution(mask)


def test_sampler_builds_each_distribution_once_and_keeps_its_chains():
    """Chains of the sampler equal, bit for bit, those of the earlier one,
    for a proposal over all graphs with swaps, an informed DAG proposal
    with a small cache and a locally balanced one on a Tracker."""
    space, dags, losses, loss = random_table(3, seed=40)
    table = np.random.default_rng(41).uniform(size=(1 << 6, 6))
    values = np.random.default_rng(42).normal(size=1 << 6)

    def any_graph(mask):
        return float(values[mask_index(mask)])

    cases = [
        (
            any_graph,
            lambda: graphmh.Proposal(
                flip_weights=lambda m: 0.5 + table[mask_index(m)],
                swap_probability=0.3,
            ),
        ),
        (
            loss,
            lambda: DagProposal(
                space,
                informed_move_weights(
                    space, lambda m: table[mask_index(m)], reversal_weight=2
                ),
                cache_size=2,
            ),
        ),
    ]
    for target, make in cases:
        for start in ((False,) * 6, tuple(dags[-1])):
            new = graphmh.metropolis_hastings(
                target, make(), start, 2000, np.random.default_rng(3)
            )
            old = reference_chain(
                target, make(), start, 2000, np.random.default_rng(3)
            )
            for name, expected in zip(
                ("states", "losses", "proposed", "accepted", "log_ratio"), old
            ):
                np.testing.assert_array_equal(getattr(new, name), expected)
    traces = []
    for sampler in (graphmh.metropolis_hastings, reference_chain):
        tracker = Tracker(loss)
        proposal = LocallyBalancedProposal(space, tracker)
        sampler(
            tracker, proposal, space.empty(), 500, np.random.default_rng(4)
        )
        traces.append(tracker.trace().masks)
    np.testing.assert_array_equal(*traces)
    counting = CountingProposal(cases[0][1]())
    chain = graphmh.metropolis_hastings(
        any_graph, counting, (False,) * 6, 1000, np.random.default_rng(5)
    )
    # One build for the start, then one per proposed move to another graph.
    moved = np.any(chain.proposed != chain.states[:-1], axis=1)
    assert counting.builds == 1 + moved.sum()
