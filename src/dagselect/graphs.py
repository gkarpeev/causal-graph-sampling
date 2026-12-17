"""Directed graphs over numbered nodes: candidate edges, cycles, distances.

Convention: ``adjacency[j, i]`` is True when the graph has the edge j -> i
(row = parent, column = child). Functions that take an adjacency matrix
also take a stack of them, shape (..., n, n), and answer for every graph.

The samplers see a graph as a mask over a fixed list of candidate edges
(``EdgeSpace``), which is the representation of ``graphmh``.
"""

from dataclasses import dataclass
from functools import cached_property

import numpy as np
from scipy.linalg import expm

# Enumeration tests all 2^K masks of the candidate edges in chunks of this
# size; beyond 2^24 masks it would take minutes and gigabytes.
ENUMERATION_CHUNK = 1 << 16
MAX_ENUMERATED_EDGES = 24


def source_layers(adjacency):
    """Round in which each node is removed when sources are peeled off.

    Round 0 removes the nodes without parents, round k the nodes whose
    parents were all removed before. A node on a cycle, or below one, is
    never removed and gets the value n. This is the only place that decides
    whether a graph has a cycle.
    """
    adjacency = np.asarray(adjacency, dtype=bool)
    count = adjacency.shape[-1]
    if adjacency.shape[-2] != count:
        raise ValueError("An adjacency matrix must be square")
    layers = np.full(adjacency.shape[:-1], count)
    remaining = np.ones(adjacency.shape[:-1], dtype=bool)
    for layer in range(count):
        has_parent = np.any(adjacency & remaining[..., :, None], axis=-2)
        sources = remaining & ~has_parent
        if not sources.any():
            break
        layers[sources] = layer
        remaining &= ~sources
    return layers


def is_acyclic(adjacency):
    """True for a DAG; an array of answers for a stack of graphs."""
    adjacency = np.asarray(adjacency, dtype=bool)
    answer = np.all(source_layers(adjacency) < adjacency.shape[-1], axis=-1)
    return bool(answer) if answer.ndim == 0 else answer


def topological_order(adjacency):
    """Nodes sorted so that every edge points forward; ties by index."""
    layers = source_layers(adjacency)
    if layers.ndim != 1:
        raise ValueError("Expected one adjacency matrix")
    if np.any(layers == len(layers)):
        raise ValueError("The graph has a cycle")
    return np.argsort(layers, kind="stable")


def reachability(adjacency):
    """R[a, b] is True when a directed path of length >= 1 leads a to b."""
    reach = np.array(adjacency, dtype=bool)
    if reach.ndim != 2 or reach.shape[0] != reach.shape[1]:
        raise ValueError("Expected one square adjacency matrix")
    for middle in range(len(reach)):
        reach |= reach[:, middle : middle + 1] & reach[middle : middle + 1, :]
    return reach


def ancestors(adjacency, node):
    """Nodes with a directed path to ``node``."""
    return tuple(np.flatnonzero(reachability(adjacency)[:, node]).tolist())


def descendants(adjacency, node):
    """Nodes reached by a directed path from ``node``."""
    return tuple(np.flatnonzero(reachability(adjacency)[node]).tolist())


def notears_h(adjacency):
    """h(G) = tr(exp(A)) - n: zero exactly for acyclic graphs.

    tr(A^k) counts closed walks of length k, so h is a weighted count of
    cycles (Zheng et al., 2018, with A in place of W * W).
    """
    matrix = np.asarray(adjacency, dtype=float)
    if matrix.ndim != 2 or matrix.shape[0] != matrix.shape[1]:
        raise ValueError("Expected one square adjacency matrix")
    return float(np.trace(expm(matrix)) - len(matrix))


@dataclass(frozen=True)
class EdgeSpace:
    """Candidate directed edges over ``node_count`` nodes, in a fixed order.

    A graph is a mask: ``mask[e]`` says whether ``edges[e] = (parent,
    child)`` is present.
    """

    node_count: int
    edges: tuple

    def __post_init__(self):
        edges = tuple(
            (int(parent), int(child)) for parent, child in self.edges
        )
        object.__setattr__(self, "edges", edges)
        if self.node_count < 1:
            raise ValueError("A graph needs at least one node")
        for parent, child in edges:
            if not (
                0 <= parent < self.node_count and 0 <= child < self.node_count
            ):
                raise ValueError(f"Edge {parent} -> {child} is out of range")
            if parent == child:
                raise ValueError(
                    f"Self-loop {parent} -> {child} is not allowed"
                )
        if len(set(edges)) != len(edges):
            raise ValueError("Candidate edges must be distinct")

    @classmethod
    def from_admissible(cls, admissible):
        """Admissible pairs in row-major order: by parent, then child."""
        admissible = np.asarray(admissible, dtype=bool)
        if admissible.ndim != 2 or admissible.shape[0] != admissible.shape[1]:
            raise ValueError("The admissible matrix must be square")
        edges = tuple(map(tuple, np.argwhere(admissible).tolist()))
        return cls(admissible.shape[0], edges)

    @property
    def size(self):
        return len(self.edges)

    @cached_property
    def edge_parents(self):
        return np.array([parent for parent, _ in self.edges], dtype=int)

    @cached_property
    def edge_children(self):
        return np.array([child for _, child in self.edges], dtype=int)

    @cached_property
    def index(self):
        """Position of each (parent, child) pair in ``edges``."""
        return {edge: position for position, edge in enumerate(self.edges)}

    @cached_property
    def reverse(self):
        """Position of (child, parent) for every edge; -1 if absent."""
        return np.array(
            [
                self.index.get((child, parent), -1)
                for parent, child in self.edges
            ],
            dtype=int,
        )

    def empty(self):
        return (False,) * self.size

    def adjacency(self, masks):
        """Adjacency matrix of a mask, or a stack of them for an array."""
        masks = np.asarray(masks, dtype=bool)
        if masks.shape[-1:] != (self.size,):
            raise ValueError(f"A mask has {self.size} entries")
        shape = masks.shape[:-1] + (self.node_count, self.node_count)
        adjacency = np.zeros(shape, dtype=bool)
        adjacency[..., self.edge_parents, self.edge_children] = masks
        return adjacency

    def mask(self, adjacency):
        """Mask of an adjacency matrix whose edges are all candidates."""
        adjacency = np.asarray(adjacency, dtype=bool)
        if adjacency.shape != (self.node_count, self.node_count):
            raise ValueError("The adjacency matrix does not fit the space")
        mask = adjacency[self.edge_parents, self.edge_children]
        if mask.sum() != adjacency.sum():
            raise ValueError("The graph has edges that are not candidates")
        return tuple(mask.tolist())

    def is_acyclic(self, masks):
        return is_acyclic(self.adjacency(masks))

    def parent_sets(self, mask):
        """Parents of every node as sorted tuples."""
        if len(mask) != self.size:
            raise ValueError(f"A mask has {self.size} entries")
        sets = [[] for _ in range(self.node_count)]
        for (parent, child), present in zip(self.edges, mask):
            if present:
                sets[child].append(parent)
        return tuple(tuple(sorted(parents)) for parents in sets)


def all_dags(space):
    """Masks of all acyclic graphs on the candidate edges, an (N, K) array.

    Rows are ordered as binary numbers with the first edge as the highest
    bit (``graphmh.mask_index``), so the list is a sub-list of
    ``graphmh.all_masks``. Each of the 2^K masks goes through the one
    acyclicity test, in chunks.
    """
    size = space.size
    if size > MAX_ENUMERATED_EDGES:
        raise ValueError(
            f"{size} candidate edges: 2^{size} graphs are too many to test"
        )
    shifts = np.arange(size - 1, -1, -1)
    found = []
    for start in range(0, 1 << size, ENUMERATION_CHUNK):
        codes = np.arange(start, min(start + ENUMERATION_CHUNK, 1 << size))
        masks = ((codes[:, None] >> shifts) & 1).astype(bool)
        found.append(masks[space.is_acyclic(masks)])
    return np.concatenate(found)


def random_dag(space, rng, probability):
    """A random order of the nodes, then each candidate edge that goes
    forward in it independently with ``probability``."""
    if not 0 <= probability <= 1:
        raise ValueError("The edge probability must lie in [0, 1]")
    rank = np.empty(space.node_count, dtype=int)
    rank[rng.permutation(space.node_count)] = np.arange(space.node_count)
    forward = rank[space.edge_parents] < rank[space.edge_children]
    drawn = rng.random(space.size) < probability
    return tuple((forward & drawn).tolist())


def repair_cycles(space, mask, rng):
    """Delete edges of a graph until it is acyclic, each time one edge drawn
    uniformly at random from the present edges that lie on a directed
    cycle: the repair operator of Larrañaga et al. (1996).

    The result is a subgraph of ``mask``. An acyclic graph is returned
    unchanged and draws nothing from ``rng``.
    """
    graph = np.array(mask, dtype=bool)
    if graph.shape != (space.size,):
        raise ValueError(f"A mask has {space.size} entries")
    while True:
        reach = reachability(space.adjacency(graph))
        # The edge j -> i closes a cycle exactly when i reaches j.
        on_cycle = graph & reach[space.edge_children, space.edge_parents]
        if not on_cycle.any():
            return tuple(graph.tolist())
        graph[rng.choice(np.flatnonzero(on_cycle))] = False


def _pair(estimate, truth):
    estimate = np.asarray(estimate, dtype=bool)
    truth = np.asarray(truth, dtype=bool)
    if estimate.shape != truth.shape or estimate.ndim != 2:
        raise ValueError("Compare two adjacency matrices of the same size")
    if estimate.shape[0] != estimate.shape[1]:
        raise ValueError("An adjacency matrix must be square")
    return estimate, truth


def hamming_distance(estimate, truth):
    """Structural Hamming distance: node pairs whose edges differ.

    A missing, an extra and a reversed edge each count once, because the
    distance counts unordered pairs {a, b} on which the graphs disagree.
    """
    estimate, truth = _pair(estimate, truth)
    differs = (estimate != truth) | (estimate.T != truth.T)
    return int(np.triu(differs, 1).sum())


def _scores(hits, estimated, true):
    # With nothing estimated (or nothing to find) no error is possible, so
    # the vacuous precision (recall) is 1.
    precision = hits / estimated if estimated else 1.0
    recall = hits / true if true else 1.0
    return float(precision), float(recall)


def skeleton_scores(estimate, truth):
    """Precision and recall of adjacent pairs, direction ignored."""
    estimate, truth = _pair(estimate, truth)
    estimated = np.triu(estimate | estimate.T, 1)
    true = np.triu(truth | truth.T, 1)
    return _scores((estimated & true).sum(), estimated.sum(), true.sum())


def orientation_scores(estimate, truth):
    """Precision and recall of directed edges: an edge counts with its
    direction, so a reversed edge is both a false and a missed edge."""
    estimate, truth = _pair(estimate, truth)
    off_diagonal = ~np.eye(len(truth), dtype=bool)
    estimate, truth = estimate & off_diagonal, truth & off_diagonal
    return _scores((estimate & truth).sum(), estimate.sum(), truth.sum())


def exact_match(estimate, truth):
    estimate, truth = _pair(estimate, truth)
    return bool(np.array_equal(estimate, truth))
