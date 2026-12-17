"""The exact distribution by dynamic programming against the enumeration.

Every test that compares numbers scores all DAGs of a space with
``graphs.all_dags`` and the same table of local scores, and sums exp(-J)
in logarithms, so ln Z and the edge probabilities are known independently
of the recursion. The tables put several thousand units of J between the
graphs, as the criteria do on real data, and near ties at the top, so
that the edge probabilities are neither all 0 nor all 1.
"""

import math

import numpy as np
import pytest
from scipy.special import logsumexp

from dagselect import exact_posterior
from dagselect.exact_posterior import MAX_NODES, exact_distribution
from dagselect.experiment_metrics import (
    full_space,
    incoming_edges,
    parent_codes,
)
from dagselect.graphs import EdgeSpace, all_dags

# DAGs on n labelled nodes, n = 0..10 (OEIS A003024).
DAG_COUNTS = (
    1,
    1,
    3,
    25,
    543,
    29281,
    3781503,
    1138779265,
    783702329343,
    1213442454842881,
    4175098976430598143,
)


def _local(space, table):
    """``local`` reading ``table[node, code]``, the code of a parent set
    over the candidate edges into the node, in the order of the space."""
    places = [
        {int(parent): bit for bit, parent in enumerate(space.edge_parents[e])}
        for e in incoming_edges(space)
    ]

    def local(node, parents):
        return table[node, sum(1 << places[node][p] for p in parents)]

    return local


def _enumerated(space, table):
    """ln Z, the edge probabilities and the loss of every DAG."""
    dags = all_dags(space)
    codes = parent_codes(space, dags)
    losses = table[np.arange(space.node_count), codes].sum(axis=1)
    log_partition = logsumexp(-losses)
    return log_partition, np.exp(-losses - log_partition) @ dags, losses


def _wide_table(rng, space):
    """Local scores whose DAGs span thousands of units of J: an offset of
    each node in the thousands, which every DAG pays once, a spread of a
    few units, and a large extra on a third of the parent sets."""
    width = 1 << max(len(edges) for edges in incoming_edges(space))
    table = rng.uniform(-3000, 3000, (space.node_count, 1))
    table = table + rng.uniform(0, 4, (space.node_count, width))
    costly = rng.random(table.shape) < 0.35
    return table + np.where(costly, rng.uniform(200, 3000, table.shape), 0)


def _random_space(rng, nodes, probability, without_parents=0):
    """Candidate edges drawn with ``probability``; the first
    ``without_parents`` nodes may have no parent."""
    admissible = rng.random((nodes, nodes)) < probability
    admissible &= ~np.eye(nodes, dtype=bool)
    admissible[:, :without_parents] = False
    return EdgeSpace.from_admissible(admissible)


def _check(space, table):
    found = exact_distribution(space, _local(space, table))
    log_partition, probabilities, losses = _enumerated(space, table)
    assert found.log_partition == pytest.approx(log_partition, abs=1e-10)
    np.testing.assert_allclose(
        found.edge_probabilities, probabilities, rtol=0, atol=1e-11
    )
    return found, probabilities, losses


@pytest.mark.parametrize("nodes", [3, 4, 5])
def test_matches_the_enumeration_on_tables_spanning_thousands(nodes):
    rng = np.random.default_rng(nodes)
    space = full_space(nodes)
    spans, middling = [], 0
    for _ in range(4):
        _, probabilities, losses = _check(space, _wide_table(rng, space))
        spans.append(losses.max() - losses.min())
        middling += np.sum((probabilities > 0.05) & (probabilities < 0.95))
    # The premises of the test: wide losses, and edges that are uncertain.
    assert min(spans) > 400 * nodes
    assert middling >= nodes


@pytest.mark.parametrize("seed", range(6))
def test_matches_the_enumeration_on_restricted_candidates(seed):
    """Forbidden edges, and nodes that can have no parent: a node's
    alpha must sum only over its own candidate parent sets."""
    rng = np.random.default_rng(100 + seed)
    nodes = 5 + seed % 3
    space = _random_space(rng, nodes, 0.55, without_parents=1 + seed % 2)
    assert space.size <= 22
    assert any(len(edges) == 0 for edges in incoming_edges(space))
    _check(space, _wide_table(rng, space))


def test_ties_of_integer_tables_and_of_an_empty_score():
    rng = np.random.default_rng(7)
    space = full_space(5)
    table = rng.integers(0, 3, (5, 16)).astype(float)
    _, _, losses = _check(space, table)
    assert np.sum(losses == losses.min()) > 1
    # Without any score every DAG weighs the same: Z counts the DAGs, and
    # on a complete space every edge has the same probability.
    found, probabilities, _ = _check(space, np.zeros((5, 16)))
    assert np.ptp(probabilities) < 1e-15
    assert found.log_partition == pytest.approx(math.log(DAG_COUNTS[5]))


@pytest.mark.parametrize("nodes", range(1, 11))
def test_counts_the_dags_beyond_the_enumeration(nodes):
    found = exact_distribution(full_space(nodes), lambda node, parents: 0.0)
    assert found.log_partition == pytest.approx(
        math.log(DAG_COUNTS[nodes]), rel=1e-14, abs=1e-14
    )


def test_two_orientations_of_an_edge_never_hold_more_than_all_of_pi():
    """Nodes 2k and 2k + 1 gain 50 units when one is a parent of the
    other: each pair is linked in nearly every DAG of weight, in either
    orientation, so the two probabilities of a pair sum to nearly 1, and a
    sum that counted a DAG twice would pass it."""
    rng = np.random.default_rng(11)
    space = full_space(8)
    table = _wide_table(rng, space)
    local = _local(space, table)

    def paired(node, parents):
        return local(node, parents) - 50.0 * ((node ^ 1) in parents)

    found = exact_distribution(space, paired)
    probabilities = np.zeros((8, 8))
    probabilities[space.edge_parents, space.edge_children] = (
        found.edge_probabilities
    )
    both = probabilities + probabilities.T
    assert np.all(both <= 1 + 1e-12)
    assert np.all(found.edge_probabilities >= 0)
    pairs = both[np.arange(0, 8, 2), np.arange(1, 8, 2)]
    assert np.all(pairs > 1 - 1e-9)
    # Both orientations of a pair carry weight, or the test is idle.
    one_way = probabilities[np.arange(0, 8, 2), np.arange(1, 8, 2)]
    assert np.all((one_way > 0.01) & (one_way < 0.99))


def test_local_is_called_once_per_parent_set_with_sorted_parents():
    space = _random_space(np.random.default_rng(3), 5, 0.6, 1)
    calls = []

    def local(node, parents):
        calls.append((node, parents))
        return float(len(parents))

    exact_distribution(space, local)
    assert len(calls) == len(set(calls))
    assert all(list(parents) == sorted(parents) for _, parents in calls)
    expected = sum(1 << len(edges) for edges in incoming_edges(space))
    assert len(calls) == expected


def test_refuses_more_nodes_than_its_limit_before_scoring():
    def local(node, parents):
        raise AssertionError("scored a space beyond the limit")

    with pytest.raises(ValueError, match=f"at most {MAX_NODES} nodes"):
        exact_distribution(EdgeSpace(MAX_NODES + 1, ()), local)
    found = exact_distribution(EdgeSpace(MAX_NODES, ()), lambda n, p: 1.0)
    assert found.log_partition == pytest.approx(-MAX_NODES)
    assert found.edge_probabilities.shape == (0,)


def test_a_local_score_that_is_not_finite_is_an_error():
    space = full_space(3)
    with pytest.raises(ValueError, match="inf"):
        exact_distribution(space, lambda node, parents: np.inf)


def test_an_alternating_sum_below_its_largest_term_raises():
    """The range [1, |W|] of a sum relative to its largest term is how a
    wrong sign or a term that is no part of Z shows during a run."""
    terms = np.log([[0.5, 0.25, 0.25]])
    good = exact_posterior._alternating(terms, np.array([1.0, 1, -1]), 3)
    assert good == pytest.approx(math.log(0.5))
    with pytest.raises(ArithmeticError, match="outside"):
        exact_posterior._alternating(terms, np.array([1.0, -1, -1]), 3)
    with pytest.raises(ArithmeticError, match="outside"):
        exact_posterior._alternating(terms * 0, np.ones(3), 2)


def test_an_edge_probability_above_one_is_an_error(monkeypatch):
    """A sum over the DAGs with an edge cannot exceed the sum over all of
    them; beyond rounding the run stops, within rounding it is clipped."""
    real = exact_posterior._log_sums

    def inflated(excess):
        def sums(*args):
            found = real(*args)
            found[1, -1] = found[0, -1] + excess
            return found

        return sums

    space = full_space(3)
    monkeypatch.setattr(exact_posterior, "_log_sums", inflated(1e-12))
    found = exact_distribution(space, lambda node, parents: 0.0)
    assert found.edge_probabilities[0] == 1.0
    monkeypatch.setattr(exact_posterior, "_log_sums", inflated(1e-6))
    with pytest.raises(ArithmeticError, match="above 1"):
        exact_distribution(space, lambda node, parents: 0.0)
