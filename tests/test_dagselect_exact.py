"""The exact minimum by dynamic programming against the enumeration.

Every test scores all DAGs of a small space with ``graphs.all_dags`` and
the same table of local scores, so the minimum and the full set of
graphs within the tolerance are known independently of the recursion.
Integer tables tie many graphs, which a listing that loses or repeats a
DAG cannot pass.
"""

from itertools import combinations

import numpy as np
import pytest

from dagselect import exact
from dagselect.exact import (
    MAX_CANDIDATE_PARENTS,
    MAX_NODES,
    exact_minimisers,
)
from dagselect.graphs import EdgeSpace, all_dags, is_acyclic


def _candidate_parents(space, node):
    return sorted(parent for parent, child in space.edges if child == node)


def _table(space, draw):
    """``draw()`` for every node and set of its candidate parents."""
    table = {}
    for node in range(space.node_count):
        candidates = _candidate_parents(space, node)
        for size in range(len(candidates) + 1):
            for parents in combinations(candidates, size):
                table[node, parents] = float(draw())
    return table


def _local(table):
    return lambda node, parents: table[node, parents]


def _enumerated(space, table):
    """All DAGs in the order of ``all_dags`` and their losses."""
    dags = all_dags(space)
    losses = np.array(
        [
            sum(
                table[node, parents]
                for node, parents in enumerate(space.parent_sets(mask))
            )
            for mask in dags
        ]
    )
    return dags, losses


def _within(losses, tolerance):
    least = losses.min()
    return losses - least <= tolerance * max(1.0, abs(least))


def _random_space(rng, nodes, probability):
    admissible = rng.random((nodes, nodes)) < probability
    return EdgeSpace.from_admissible(admissible & ~np.eye(nodes, dtype=bool))


def full_space(nodes):
    return EdgeSpace.from_admissible(~np.eye(nodes, dtype=bool))


def _check(space, table, tolerance=1e-9, limit=1024):
    found = exact_minimisers(space, _local(table), tolerance, limit)
    dags, losses = _enumerated(space, table)
    assert found.loss == pytest.approx(losses.min(), rel=1e-12, abs=1e-12)
    # Rows in the order of the enumeration, each DAG once.
    np.testing.assert_array_equal(
        found.masks, dags[_within(losses, tolerance)]
    )
    return found


@pytest.mark.parametrize("nodes", [3, 4, 5])
@pytest.mark.parametrize("probability", [0.5, 0.8, 1.0])
def test_matches_the_enumeration_on_random_tables(nodes, probability):
    rng = np.random.default_rng([nodes, int(10 * probability)])
    for _ in range(3):
        space = _random_space(rng, nodes, probability)
        table = _table(space, lambda: rng.normal(0.0, 10.0))
        found = _check(space, table)
        assert len(found.masks) == 1


@pytest.mark.parametrize("nodes", [3, 4, 5])
def test_lists_every_tied_minimiser_of_integer_tables(nodes):
    rng = np.random.default_rng(nodes)
    sizes = []
    for _ in range(4):
        space = _random_space(rng, nodes, 0.9)
        table = _table(space, lambda: rng.integers(-2, 2))
        sizes.append(len(_check(space, table).masks))
    assert max(sizes) > 1
    # Every DAG ties when every local score is the same.
    space = _random_space(rng, 3, 1.0)
    found = _check(space, _table(space, lambda: 0.0), limit=25)
    assert len(found.masks) == 25
    assert np.all(is_acyclic(space.adjacency(found.masks)))


def test_the_tolerance_is_inclusive_and_relative_to_the_minimum():
    rng = np.random.default_rng(11)
    space = _random_space(rng, 4, 1.0)
    # Local scores 0, 1 or 2 and no parents free: the empty graph has J 0,
    # and a tolerance of 1 keeps every graph of J 1.
    table = _table(space, lambda: rng.integers(0, 3))
    for node in range(space.node_count):
        table[node, ()] = 0.0
    found = _check(space, table, tolerance=1.0, limit=10_000)
    dags, losses = _enumerated(space, table)
    assert set(losses[_within(losses, 1.0)]) == {0.0, 1.0}
    # Every local score less 500: J - min is unchanged, and the tolerance
    # scales with |min| = 2000.
    shifted = {key: value - 500.0 for key, value in table.items()}
    again = _check(space, shifted, tolerance=1.5 / 2000, limit=10_000)
    np.testing.assert_array_equal(again.masks, found.masks)


def test_a_node_without_candidate_parents():
    # Node 0 has no candidate parent, node 3 neither a parent nor a child;
    # the edges are listed out of order, so parents must be sorted.
    space = EdgeSpace(4, ((2, 1), (0, 1), (1, 2), (0, 2)))
    rng = np.random.default_rng(3)
    for draw in (lambda: rng.normal(), lambda: rng.integers(0, 2)):
        table = _table(space, draw)
        _check(space, table)
    single = EdgeSpace(1, ())
    found = exact_minimisers(single, lambda node, parents: 2.5)
    assert found.loss == 2.5 and found.masks.shape == (1, 0)
    assert found.local_evaluations == 1


# The recursion as it was before the nodes without candidate parents left
# the subsets: every node takes a place, and F(V) is the minimum.


def _old_least_losses(best, parents):
    count = len(parents)
    subsets = np.arange(1 << count, dtype=np.int64)
    sizes = np.zeros(1 << count, dtype=np.int64)
    for node in range(count):
        sizes += (subsets >> node) & 1
    least = np.full(1 << count, np.inf)
    least[0] = 0.0
    for size in range(1, count + 1):
        layer = subsets[sizes == size]
        for node in range(count):
            within = layer[(layer >> node) & 1 == 1]
            rest = within ^ (1 << node)
            found = least[rest] + best[node][exact._codes(rest, parents[node])]
            least[within] = np.minimum(least[within], found)
    return least


def _old_code(nodes, candidates):
    return sum(
        1 << bit for bit, node in enumerate(candidates) if nodes >> node & 1
    )


def _old_parent_codes(tables, best, least, parents, slack, limit):
    count = len(parents)
    children = [0] * count
    for node, candidates in enumerate(parents):
        for parent in candidates:
            children[parent] |= 1 << node
    found, chosen = [], [0] * count

    def descend(nodes, owing, slack):
        if not nodes:
            found.append(tuple(chosen))
            assert len(found) <= limit
            return
        target = least[nodes]
        for node in range(count):
            bit = 1 << node
            if not nodes & bit or owing & bit:
                continue
            rest = nodes ^ bit
            code = _old_code(rest, parents[node])
            if (best[node][code] + least[rest]) - target > slack:
                continue
            above = nodes & ~((bit << 1) - 1)
            subset = code
            while True:
                gap = (tables[node][subset] + least[rest]) - target
                if gap <= slack:
                    members = sum(
                        1 << parent
                        for b, parent in enumerate(parents[node])
                        if subset >> b & 1
                    )
                    debt = (owing | above) & ~members
                    if all(
                        children[other] & rest
                        for other in range(count)
                        if debt >> other & 1
                    ):
                        chosen[node] = subset
                        descend(rest, debt, slack - gap)
                if subset == 0:
                    break
                subset = (subset - 1) & code

    descend(len(least) - 1, 0, slack)
    return found


def _over_every_node(space, local, tolerance=1e-9, limit=1024):
    into, parents = exact._candidates(space)
    tables = exact._local_scores(local, parents)
    best = [exact._subset_minima(table) for table in tables]
    least = _old_least_losses(best, parents)
    loss = float(least[-1])
    slack = tolerance * max(1.0, abs(loss))
    found = _old_parent_codes(tables, best, least, parents, slack, limit)
    return loss, exact._masks(found, into, space.size)


def _space_with_free_nodes(rng, nodes, free, probability):
    """Random candidates, none into the first ``free`` nodes of a random
    order of the nodes."""
    admissible = rng.random((nodes, nodes)) < probability
    admissible[:, rng.permutation(nodes)[:free]] = False
    return EdgeSpace.from_admissible(admissible & ~np.eye(nodes, dtype=bool))


@pytest.mark.parametrize("free", [0, 1, 3])
def test_free_nodes_out_of_the_subsets_change_no_result(free):
    """Against the recursion over every node, on spaces up to 8 nodes:
    the same minimisers in the same order; without free nodes the same
    minimum to the last bit, with them up to the order of a sum."""
    rng = np.random.default_rng([17, free])
    tied = []
    # Integer scores tie graphs; a wider range on more nodes keeps the ties
    # within the limit.
    for nodes, spread in ((4, 2), (6, 6), (8, 30)):
        for probability in (0.5, 1.0):
            for draw in (
                lambda: rng.normal(0.0, 10.0),
                lambda: rng.integers(-spread, spread),
            ):
                space = _space_with_free_nodes(rng, nodes, free, probability)
                table = _table(space, draw)
                found = exact_minimisers(space, _local(table), limit=4096)
                loss, masks = _over_every_node(
                    space, _local(table), limit=4096
                )
                np.testing.assert_array_equal(found.masks, masks)
                if free:
                    assert found.loss == pytest.approx(loss, rel=1e-13)
                else:
                    assert found.loss == loss
                tied.append(len(masks))
    assert max(tied) > 1


def test_local_is_called_once_per_parent_set_with_sorted_parents():
    space = EdgeSpace(4, ((3, 0), (1, 0), (2, 0), (0, 1), (3, 1), (2, 3)))
    rng = np.random.default_rng(5)
    table = _table(space, lambda: rng.normal())
    calls = []

    def local(node, parents):
        calls.append((node, parents))
        return table[node, parents]

    found = exact_minimisers(space, local)
    assert sorted(calls) == sorted(table)
    assert len(calls) == len(table) == found.local_evaluations
    assert found.local_evaluations == 2**3 + 2**2 + 1 + 2**1


def test_more_minimisers_than_the_limit_is_an_error():
    space = _random_space(np.random.default_rng(0), 3, 1.0)
    table = _table(space, lambda: 1.0)
    with pytest.raises(ValueError, match="More than 24 DAGs"):
        exact_minimisers(space, _local(table), limit=24)
    assert len(exact_minimisers(space, _local(table), limit=25).masks) == 25


def _priced_by_node(offsets, price=10.0):
    """local(i, S) = offsets[i] + price |S|: every edge costs ``price``, so
    the empty graph is the only minimiser, at the sum of the offsets."""
    return lambda node, parents: offsets[node] + price * len(parents)


@pytest.mark.parametrize(
    ("offsets", "tolerance"),
    [((0.1, 0.1, 0.1, 0.3), 0.0), ((0.2, 1e8, -1e8), 1e-9)],
)
def test_a_minimum_summed_in_another_order_keeps_its_minimiser(
    offsets, tolerance
):
    """F(V) of the first table is 0.6 by one order of the sum and
    0.6000000000000001 by the order of the listing; the offsets of the
    second cancel, so their rounding, near 1e-8, exceeds the tolerance of
    a total of 0.2."""
    space = full_space(len(offsets))
    found = exact_minimisers(space, _priced_by_node(offsets), tolerance)
    assert found.loss == pytest.approx(sum(offsets), abs=1e-7)
    np.testing.assert_array_equal(found.masks, np.zeros((1, space.size)))
    assert found.count == 1 and found.complete


def test_cancelling_offsets_never_lose_the_minimiser():
    """Offsets of up to 1e8 with a total near 0.2 and every edge priced
    above 0.5: the empty graph is the only minimiser of every table."""
    rng = np.random.default_rng(4)
    for _ in range(300):
        nodes = int(rng.integers(3, 6))
        offsets = rng.normal(0.0, 10.0 ** rng.integers(4, 9), nodes)
        offsets[-1] = 0.2 - offsets[:-1].sum()
        prices = rng.uniform(0.5, 3.0, nodes)
        space = full_space(nodes)
        found = exact_minimisers(
            space,
            lambda node, parents, o=offsets, p=prices: (
                o[node] + p[node] * len(parents)
            ),
        )
        np.testing.assert_array_equal(found.masks, np.zeros((1, space.size)))
        assert found.count == 1


def test_a_minimum_without_a_minimiser_is_an_error(monkeypatch):
    """Without the margin for rounding, the listing of the first table
    above finds nothing at its own minimum, and that must not pass as a
    result without minimisers."""
    monkeypatch.setattr(exact, "ROUNDING", 0)
    space = full_space(4)
    with pytest.raises(ArithmeticError, match="No DAG lies at the least"):
        exact_minimisers(space, _priced_by_node((0.1, 0.1, 0.1, 0.3)), 0.0)


def test_the_count_goes_on_past_a_list_cut_at_the_limit():
    """Every DAG on five nodes ties under a flat score: 29281 of them, of
    which the first 1024 reached are listed; the default still refuses."""
    space = full_space(5)
    flat = exact_minimisers(space, lambda node, parents: 0.3, capped=True)
    assert flat.count == len(all_dags(space)) == 29281
    assert flat.masks.shape == (1024, space.size) and not flat.complete
    every = {tuple(row) for row in all_dags(space).tolist()}
    listed = {tuple(row) for row in flat.masks.tolist()}
    assert len(listed) == 1024 and listed <= every
    with pytest.raises(ValueError, match="More than 1024 DAGs"):
        exact_minimisers(space, lambda node, parents: 0.3)


@pytest.mark.parametrize("nodes", [3, 4, 5])
def test_the_count_of_integer_ties_against_the_enumeration(nodes):
    """Integer scores tie many DAGs: with a list cut at three, the count
    is the number of DAGs within the tolerance by enumeration, and the
    rows are three of them in the order of the enumeration."""
    rng = np.random.default_rng([nodes, 3])
    counts = []
    for _ in range(4):
        space = _random_space(rng, nodes, 0.9)
        table = _table(space, lambda: rng.integers(-2, 2))
        found = exact_minimisers(space, _local(table), limit=3, capped=True)
        dags, losses = _enumerated(space, table)
        within = dags[_within(losses, 1e-9)]
        assert found.count == len(within)
        assert len(found.masks) == min(3, len(within))
        rows = [
            np.flatnonzero((within == mask).all(axis=1))[0]
            for mask in found.masks
        ]
        assert rows == sorted(rows)
        counts.append(found.count)
    assert max(counts) > 3


def test_the_number_of_rows_is_the_count_unless_given():
    masks = np.zeros((2, 3), dtype=bool)
    assert exact.ExactMinimum(0.0, masks, 0).count == 2
    with pytest.raises(ValueError, match="more than the 1"):
        exact.ExactMinimum(0.0, masks, 0, count=1)


def test_refuses_spaces_beyond_its_size_before_scoring():
    calls = []

    def local(node, parents):
        calls.append(node)
        return 0.0

    # One node more with candidate parents than the subsets can hold.
    over = EdgeSpace(
        MAX_NODES + 2, tuple((0, child) for child in range(1, MAX_NODES + 2))
    )
    with pytest.raises(ValueError, match=f"more than {MAX_NODES} nodes"):
        exact_minimisers(over, local)
    wide = EdgeSpace(
        MAX_CANDIDATE_PARENTS + 2,
        tuple((p, 0) for p in range(1, MAX_CANDIDATE_PARENTS + 2)),
    )
    with pytest.raises(ValueError, match="too many parent sets"):
        exact_minimisers(wide, local)
    assert calls == []


def test_the_largest_space_allowed_runs_with_free_nodes_besides():
    # MAX_NODES nodes with candidate parents and two free nodes, which take
    # no place in the subsets; the last node has the most candidates.
    free = 2
    last = free + MAX_NODES - 1
    edges = [(f, child) for f in range(free) for child in range(free, last)]
    edges += [(p, last) for p in range(MAX_CANDIDATE_PARENTS)]
    largest = EdgeSpace(free + MAX_NODES, tuple(edges))
    found = exact_minimisers(largest, lambda node, parents: len(parents))
    assert found.loss == 0.0 and not found.masks.any()
    assert found.local_evaluations == (
        free + (MAX_NODES - 1) * 2**free + 2**MAX_CANDIDATE_PARENTS
    )


def test_a_local_score_that_is_not_finite_is_an_error():
    space = EdgeSpace(2, ((0, 1),))

    def local(node, parents):
        return np.nan if parents else 0.0

    with pytest.raises(ValueError, match=r"local\(1, \(0,\)\) = nan"):
        exact_minimisers(space, local)
    with pytest.raises(ValueError, match="tolerance"):
        exact_minimisers(space, lambda node, parents: 0.0, tolerance=-1.0)
    with pytest.raises(ValueError, match="limit"):
        exact_minimisers(space, lambda node, parents: 0.0, limit=0)
