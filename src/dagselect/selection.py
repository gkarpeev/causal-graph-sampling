"""Rules that pick one graph from a set of sampled or visited graphs.

``states`` is an array (T, K) of masks, for example the pooled states of
several chains after their burn-in. The rules need no scorer: a loss, when
one is needed, is passed as a callable.
"""

from dataclasses import dataclass

import numpy as np


def _masks(states):
    """``states`` as an array (T, K) of masks with T >= 1: every rule needs
    a graph to choose, and a sample emptied by its burn-in has none."""
    states = np.asarray(states, dtype=bool)
    if states.ndim != 2 or len(states) == 0:
        raise ValueError(
            f"Expected a non-empty array of masks, not one of shape "
            f"{states.shape}"
        )
    return states


def _rows(states):
    return [tuple(row) for row in _masks(states).tolist()]


def _finite(losses, count):
    """One finite loss per graph: NaN compares false with every number, so
    a minimum taken over it is arbitrary."""
    losses = np.asarray(losses, dtype=float)
    if losses.shape != (count,):
        raise ValueError("One loss per graph")
    bad = np.flatnonzero(~np.isfinite(losses))
    if len(bad):
        raise ValueError(
            f"The loss of graph {bad[0]} of {count} is {losses[bad[0]]}"
        )
    return losses


def lowest_loss(masks, losses):
    """Graph of smallest loss among the visited ones; the first of equals."""
    rows = _rows(masks)
    losses = _finite(losses, len(rows))
    index = int(np.argmin(losses))
    return rows[index], float(losses[index])


def graph_counts(states):
    """Number of times each graph occurs, in the order of first occurrence."""
    counts = {}
    for row in _rows(states):
        counts[row] = counts.get(row, 0) + 1
    return counts


def most_frequent(states):
    """Mode of the sample and its share; the earliest of equally frequent
    graphs wins."""
    counts = graph_counts(states)
    graph = max(counts, key=counts.get)
    return graph, counts[graph] / sum(counts.values())


def median_probability_graph(space, states):
    """Edges present in more than half of the sample (Barbieri & Berger,
    2004) and whether that graph is acyclic: the edge frequencies of a
    sample of DAGs can still form a cycle."""
    frequency = _masks(states).mean(axis=0)
    if frequency.shape != (space.size,):
        raise ValueError(f"A mask has {space.size} entries")
    graph = tuple((frequency > 0.5).tolist())
    return graph, bool(space.is_acyclic(graph))


def shortlist(states, loss, size):
    """The ``size`` most frequent graphs, then the one with the smallest
    ``loss`` (the loss without the prior term); ties go to the more
    frequent graph."""
    if size < 1:
        raise ValueError("The shortlist needs at least one graph")
    counts = graph_counts(states)
    # sorted() is stable, so equally frequent graphs keep their order of
    # first occurrence.
    frequent = sorted(counts, key=counts.get, reverse=True)[:size]
    values = _finite([loss(graph) for graph in frequent], len(frequent))
    return frequent[int(np.argmin(values))]


@dataclass(frozen=True)
class Diversity:
    """How many members of a population are different graphs, and how far
    apart its members are on average."""

    distinct: int
    mean_distance: float


def population_diversity(population):
    """Distinct graphs and the mean Hamming distance between masks over all
    pairs of members (copies included; 0 for a single member).

    ``population`` is an array (P, K) of masks: a generation of a genetic
    algorithm, ``PopulationHistory.states[t]``, or the states of parallel
    chains at one step. The distance counts the candidate edges on which
    two masks differ, so a reversed edge counts twice here, unlike the SHD.
    """
    masks = _masks(population)
    size = len(masks)
    distinct = len({row.tobytes() for row in np.packbits(masks, axis=1)})
    if size == 1:
        return Diversity(distinct, 0.0)
    # An edge present in c of the P members separates c (P - c) pairs.
    present = masks.sum(axis=0)
    separated = float(np.sum(present * (size - present)))
    return Diversity(distinct, separated / (size * (size - 1) / 2))
