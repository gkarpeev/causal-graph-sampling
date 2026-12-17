"""Graph utilities: candidate edges, cycles, enumeration and distances."""

import networkx as nx
import numpy as np
import pytest

from dagselect import (
    EdgeSpace,
    all_dags,
    ancestors,
    descendants,
    exact_match,
    hamming_distance,
    is_acyclic,
    notears_h,
    orientation_scores,
    random_dag,
    reachability,
    repair_cycles,
    skeleton_scores,
    topological_order,
)
from graphmh import all_masks, mask_index


def full_space(count):
    return EdgeSpace.from_admissible(~np.eye(count, dtype=bool))


def random_adjacency(generator, count, density, loops=False):
    adjacency = generator.random((count, count)) < density
    if not loops:
        np.fill_diagonal(adjacency, False)
    return adjacency


def as_networkx(adjacency):
    graph = nx.DiGraph()
    graph.add_nodes_from(range(len(adjacency)))
    graph.add_edges_from(map(tuple, np.argwhere(adjacency).tolist()))
    return graph


@pytest.mark.parametrize(
    ("count", "expected"), [(1, 1), (2, 3), (3, 25), (4, 543), (5, 29281)]
)
def test_number_of_dags_on_labelled_nodes(count, expected):
    # OEIS A003024: labelled acyclic digraphs.
    assert len(all_dags(full_space(count))) == expected


def test_enumeration_is_the_acyclic_part_of_all_masks_in_order():
    generator = np.random.default_rng(3)
    for _ in range(4):
        admissible = random_adjacency(generator, 4, 0.7)
        space = EdgeSpace.from_admissible(admissible)
        dags = all_dags(space)
        expected = [
            mask
            for mask in all_masks(space.size)
            if nx.is_directed_acyclic_graph(as_networkx(space.adjacency(mask)))
        ]
        assert [tuple(row) for row in dags.tolist()] == expected
        codes = mask_index(dags)
        assert np.all(np.diff(codes) > 0)


def test_acyclicity_agrees_with_networkx_on_random_graphs():
    generator = np.random.default_rng(11)
    graphs, answers = [], []
    for count in range(1, 8):
        for density in (0.1, 0.25, 0.4, 0.7):
            for _ in range(40):
                adjacency = random_adjacency(
                    generator, count, density, loops=count == 3
                )
                expected = nx.is_directed_acyclic_graph(as_networkx(adjacency))
                assert is_acyclic(adjacency) == expected
                if count == 6:
                    graphs.append(adjacency)
                    answers.append(expected)
    assert 0 < sum(answers) < len(answers)
    np.testing.assert_array_equal(is_acyclic(np.array(graphs)), answers)


def test_topological_order_puts_every_parent_first():
    generator = np.random.default_rng(5)
    space = full_space(6)
    for _ in range(50):
        adjacency = space.adjacency(random_dag(space, generator, 0.5))
        order = topological_order(adjacency)
        rank = np.argsort(order)
        parents, children = np.nonzero(adjacency)
        assert np.all(rank[parents] < rank[children])
    with pytest.raises(ValueError, match="cycle"):
        topological_order(np.array([[0, 1], [1, 0]], dtype=bool))


def test_reachability_agrees_with_networkx():
    generator = np.random.default_rng(8)
    for _ in range(60):
        adjacency = random_adjacency(generator, 6, 0.25)
        graph = as_networkx(adjacency)
        reach = reachability(adjacency)
        for node in range(6):
            assert set(descendants(adjacency, node)) == (
                nx.descendants(graph, node)
                | ({node} if reach[node, node] else set())
            )
            expected = nx.ancestors(graph, node)
            if reach[node, node]:
                expected |= {node}
            assert set(ancestors(adjacency, node)) == expected


def test_notears_h_is_zero_exactly_for_dags():
    two_cycle = np.array([[0, 1], [1, 0]], dtype=bool)
    # tr(exp(A)) = 2 cosh(1) for the swap matrix.
    assert notears_h(two_cycle) == pytest.approx(2 * np.cosh(1) - 2)
    generator = np.random.default_rng(2)
    for _ in range(100):
        adjacency = random_adjacency(generator, 5, 0.3)
        value = notears_h(adjacency)
        if is_acyclic(adjacency):
            assert value == pytest.approx(0.0, abs=1e-12)
        else:
            assert value > 0.5


def test_hamming_distance_counts_a_reversed_edge_once():
    truth = np.zeros((3, 3), dtype=bool)
    truth[0, 1] = truth[1, 2] = True
    reversed_edge = truth.copy()
    reversed_edge[0, 1], reversed_edge[1, 0] = False, True
    missing = truth.copy()
    missing[1, 2] = False
    extra = truth.copy()
    extra[0, 2] = True
    assert hamming_distance(truth, truth) == 0
    assert hamming_distance(reversed_edge, truth) == 1
    assert hamming_distance(missing, truth) == 1
    assert hamming_distance(extra, truth) == 1
    mixed = reversed_edge & ~np.eye(3, dtype=bool)
    mixed[1, 2], mixed[2, 0] = False, True
    assert hamming_distance(mixed, truth) == 3
    assert hamming_distance(truth, mixed) == 3


def test_precision_and_recall_of_skeleton_and_orientation():
    truth = np.zeros((3, 3), dtype=bool)
    truth[0, 1] = truth[1, 2] = True
    estimate = np.zeros((3, 3), dtype=bool)
    estimate[1, 0] = estimate[1, 2] = estimate[0, 2] = True
    assert skeleton_scores(estimate, truth) == pytest.approx((2 / 3, 1.0))
    assert orientation_scores(estimate, truth) == pytest.approx((1 / 3, 0.5))
    empty = np.zeros((3, 3), dtype=bool)
    assert skeleton_scores(empty, truth) == (1.0, 0.0)
    assert orientation_scores(truth, empty) == (0.0, 1.0)
    assert exact_match(truth, truth.copy())
    assert not exact_match(estimate, truth)


def test_edge_space_order_conversions_and_validation():
    admissible = np.array([[0, 1, 1], [1, 0, 0], [0, 1, 0]], dtype=bool)
    space = EdgeSpace.from_admissible(admissible)
    assert space.edges == ((0, 1), (0, 2), (1, 0), (2, 1))
    np.testing.assert_array_equal(space.reverse, [2, -1, 0, -1])
    mask = (True, False, False, True)
    adjacency = space.adjacency(mask)
    assert space.mask(adjacency) == mask
    assert space.parent_sets(mask) == ((), (0, 2), ())
    stack = space.adjacency(np.array([mask, space.empty()]))
    assert stack.shape == (2, 3, 3) and not stack[1].any()
    with pytest.raises(ValueError, match="not candidates"):
        space.mask(np.eye(3, k=-2, dtype=bool))
    with pytest.raises(ValueError, match="Self-loop"):
        EdgeSpace(2, ((0, 0),))
    with pytest.raises(ValueError, match="distinct"):
        EdgeSpace(2, ((0, 1), (0, 1)))
    with pytest.raises(ValueError, match="out of range"):
        EdgeSpace(2, ((0, 2),))


def test_random_dag_stays_acyclic_and_inside_the_candidates():
    generator = np.random.default_rng(4)
    admissible = random_adjacency(generator, 6, 0.6)
    space = EdgeSpace.from_admissible(admissible)
    for _ in range(100):
        assert space.is_acyclic(random_dag(space, generator, 0.6))
    assert not any(random_dag(space, generator, 0.0))
    full = full_space(5)
    assert sum(random_dag(full, generator, 1.0)) == 10
    with pytest.raises(ValueError, match="probability"):
        random_dag(space, generator, 1.5)


def test_enumeration_refuses_spaces_too_large_to_list():
    with pytest.raises(ValueError, match="too many"):
        all_dags(full_space(6))


def test_repair_deletes_random_edges_on_cycles_until_acyclic():
    generator = np.random.default_rng(0)
    for _ in range(200):
        adjacency = random_adjacency(generator, 6, 0.4)
        space = full_space(6)
        mask = np.array(space.mask(adjacency))
        repaired = np.array(repair_cycles(space, mask, generator))
        assert space.is_acyclic(repaired)
        assert np.all(repaired <= mask)
        # An edge between two strongly connected components is on no
        # cycle, before or after any deletion, so it stays.
        component = {}
        for label, nodes in enumerate(
            nx.strongly_connected_components(as_networkx(adjacency))
        ):
            component.update(dict.fromkeys(nodes, label))
        for edge, (parent, child) in enumerate(space.edges):
            if mask[edge] and component[parent] != component[child]:
                assert repaired[edge]


def test_repair_draws_uniformly_among_the_edges_of_the_cycles_left():
    space = full_space(4)
    index = space.index
    # Two 2-cycles that share node 1: one edge must go from each.
    adjacency = np.zeros((4, 4), dtype=bool)
    for parent, child in ((0, 1), (1, 0), (1, 2), (2, 1), (2, 3)):
        adjacency[parent, child] = True
    pairs = {}
    generator = np.random.default_rng(1)
    for _ in range(4000):
        repaired = repair_cycles(space, space.mask(adjacency), generator)
        deleted = tuple(
            edge
            for edge in ((0, 1), (1, 0), (1, 2), (2, 1), (2, 3))
            if not repaired[index[edge]]
        )
        pairs[deleted] = pairs.get(deleted, 0) + 1
    assert set(pairs) == {
        ((0, 1), (1, 2)),
        ((0, 1), (2, 1)),
        ((1, 0), (1, 2)),
        ((1, 0), (2, 1)),
    }
    for count in pairs.values():
        assert abs(count / 4000 - 0.25) < 0.03
    # Same seed, same repair; an acyclic graph is kept and draws nothing.
    first = repair_cycles(
        space, space.mask(adjacency), np.random.default_rng(7)
    )
    again = repair_cycles(
        space, space.mask(adjacency), np.random.default_rng(7)
    )
    assert first == again
    dag = random_dag(space, generator, 0.6)
    state = generator.bit_generator.state
    assert repair_cycles(space, dag, generator) == dag
    assert generator.bit_generator.state == state
    with pytest.raises(ValueError, match="entries"):
        repair_cycles(space, (True,) * 3, generator)
