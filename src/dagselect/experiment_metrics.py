"""Measures shared by the experiments.

``tied`` is the one rule that decides when two losses are equal. Graphs
that the data cannot tell apart, such as Markov-equivalent DAGs under an
observational score, have mathematically equal losses that differ in the
last digits, because their local scores are summed in another order;
genuine differences between graphs are many orders of magnitude larger
than the tolerance.

The exact loss of every graph is a sum of local scores (``local_table``,
``graph_losses``), the decomposition ``DagScorer.loss`` uses; a test
checks the two against each other on every DAG.

Calibration pools (probability, outcome) pairs, such as the edge
marginals of many datasets with the truth indicators of their edges, in
ten bins of equal width. The paired tests are the exact McNemar test for
binary outcomes and the Wilcoxon signed-rank test for numbers.

A method that evaluated a set of distinct graphs estimates pi from their
losses alone (``weighted_edges``); the mass of pi on that set
(``covered``) is the accuracy of the estimate.
"""

from dataclasses import dataclass
from functools import lru_cache

import numpy as np
from scipy.linalg import expm
from scipy.special import logsumexp
from scipy.stats import binomtest, wilcoxon

from graphmh import mask_index

from .graphs import (
    EdgeSpace,
    all_dags,
    exact_match,
    hamming_distance,
    orientation_scores,
    skeleton_scores,
)

# Relative tolerance of a tie: |a - b| <= TIE_TOLERANCE * max(1, |b|).
TIE_TOLERANCE = 1e-9
CALIBRATION_BINS = 10
# Graphs per block when every directed graph on the candidate edges is
# scored: 2^20 graphs at once would take several hundred megabytes.
BLOCK = 1 << 16


def tied(values, reference):
    """True where a loss equals ``reference`` up to rounding."""
    values = np.asarray(values, dtype=float)
    reference = float(reference)
    return np.abs(values - reference) <= TIE_TOLERANCE * max(
        1.0, abs(reference)
    )


def minimisers(losses):
    """Mask of the graphs whose loss ties the smallest one."""
    losses = np.asarray(losses, dtype=float)
    return tied(losses, losses.min())


def full_space(node_count):
    """Every ordered pair of distinct nodes is a candidate edge."""
    return EdgeSpace.from_admissible(~np.eye(node_count, dtype=bool))


@lru_cache(maxsize=4)
def enumerated_dags(space):
    """``all_dags(space)``, enumerated once per process and read-only."""
    dags = all_dags(space)
    dags.setflags(write=False)
    return dags


def dag_rows(dags, masks):
    """Row of each mask in ``dags`` (an ``all_dags`` list, which is
    sorted by ``mask_index``); an error if a mask is not one of them."""
    codes = mask_index(dags)
    wanted = mask_index(np.atleast_2d(np.asarray(masks, dtype=bool)))
    rows = np.minimum(np.searchsorted(codes, wanted), len(codes) - 1)
    if not np.array_equal(codes[rows], wanted):
        raise ValueError("A graph is not among the listed DAGs")
    return rows


def incoming_edges(space):
    """Positions of the candidate edges into each node, in space order."""
    return [
        np.flatnonzero(space.edge_children == node)
        for node in range(space.node_count)
    ]


def parent_codes(space, masks):
    """Code of the parent set of every node in every mask, (N, n): bit b
    is set when the b-th candidate edge into the node is present."""
    masks = np.atleast_2d(np.asarray(masks, dtype=bool))
    codes = np.zeros((len(masks), space.node_count), dtype=np.int64)
    for node, edges in enumerate(incoming_edges(space)):
        codes[:, node] = masks[:, edges] @ (1 << np.arange(len(edges)))
    return codes


def local_table(scorer):
    """``local(i, S).total`` for every node i (rows) and every set S of
    its candidate parents (columns, by the code of S); NaN pads the rows
    of nodes with fewer candidate parents than others."""
    space = scorer.space
    edges = incoming_edges(space)
    table = np.full(
        (space.node_count, 1 << max(len(into) for into in edges)), np.nan
    )
    for node, into in enumerate(edges):
        parents = space.edge_parents[into]
        for code in range(1 << len(into)):
            chosen = tuple(
                int(parent)
                for bit, parent in enumerate(parents)
                if code >> bit & 1
            )
            table[node, code] = scorer.local(node, chosen).total
    return table


def edge_prices(scorer):
    """ln(m_i)/2 of every node: what the score charges for one parent."""
    prices = np.zeros(scorer.space.node_count)
    for node, into in enumerate(incoming_edges(scorer.space)):
        if len(into):
            parent = int(scorer.space.edge_parents[into[0]])
            prices[node] = scorer.local(node, (parent,)).complexity
    return prices


def graph_losses(table, space, masks):
    """Sum of the local scores of the parent sets of each mask."""
    codes = parent_codes(space, masks)
    return table[np.arange(space.node_count), codes].sum(axis=1)


def code_masks(codes, size):
    """Masks of the graphs numbered as in ``graphmh.all_masks``."""
    shifts = np.arange(size - 1, -1, -1)
    return ((np.asarray(codes)[:, None] >> shifts) & 1).astype(bool)


def every_graph_losses(table, space):
    """Sum of local scores of every directed graph, cycles included, in
    the order of ``graphmh.all_masks``."""
    count = 1 << space.size
    losses = np.empty(count)
    for start in range(0, count, BLOCK):
        codes = np.arange(start, min(start + BLOCK, count))
        losses[codes] = graph_losses(
            table, space, code_masks(codes, space.size)
        )
    return losses


@lru_cache(maxsize=2)
def every_graph_acyclicity(space):
    """h(G) = tr(exp(A)) - n of every directed graph, in the order of
    ``graphmh.all_masks``; zero for DAGs (``priors.AcyclicityPrior``)."""
    count = 1 << space.size
    values = np.empty(count)
    for start in range(0, count, BLOCK):
        codes = np.arange(start, min(start + BLOCK, count))
        adjacency = space.adjacency(code_masks(codes, space.size))
        values[codes] = (
            np.trace(expm(adjacency.astype(float)), axis1=-2, axis2=-1)
            - space.node_count
        )
    values.setflags(write=False)
    return values


def structure_scores(space, mask, truth):
    """A graph against the true one: exact match, structural Hamming
    distance, precision and recall of the skeleton and of directed edges."""
    estimate = space.adjacency(np.asarray(mask, dtype=bool))
    true = space.adjacency(np.asarray(truth, dtype=bool))
    skeleton = skeleton_scores(estimate, true)
    orientation = orientation_scores(estimate, true)
    return {
        "exact": float(exact_match(estimate, true)),
        "hamming": float(hamming_distance(estimate, true)),
        "skeleton_precision": skeleton[0],
        "skeleton_recall": skeleton[1],
        "orientation_precision": orientation[0],
        "orientation_recall": orientation[1],
    }


def mean_structure_scores(space, masks, truth):
    """``structure_scores`` averaged over several graphs, such as the
    tied minimisers of a criterion."""
    scores = [structure_scores(space, mask, truth) for mask in masks]
    return {
        name: float(np.mean([s[name] for s in scores])) for name in scores[0]
    }


def _check_distinct(masks):
    packed = np.ascontiguousarray(np.packbits(masks, axis=1))
    rows = packed.view(np.dtype((np.void, packed.shape[1]))).ravel()
    if len(np.unique(rows)) != len(rows):
        raise ValueError(
            "A graph is listed twice; each evaluated graph has one weight"
        )


def weighted_edges(masks, losses):
    """The probability of each edge estimated from distinct graphs and
    their losses J: sum_G w(G) a_e(G) / sum_G w(G), w(G) = exp(-(J(G) -
    min J)), over the graphs given.

    The estimate is pi renormalised on the set V of the graphs, pi(G) /
    pi(V) on V, and its total variation to pi is 1 - pi(V): it moves the
    mass 1 - pi(V) of the graphs outside V onto V. So the mass of pi on V
    (``covered``) is the accuracy of the estimate; for the probability p
    of any feature and its estimate q, pi(V) q <= p <= pi(V) q + 1 - pi(V)
    (J. Tian, R. He, L. Ram, "Bayesian model averaging using the k-best
    Bayesian network structures", UAI 2010, Proposition 1, eq. 18, stated
    there for the k best graphs; its proof holds for any set).

    J is the loss at T = 1 with the price of the criterion, whatever the
    temperature or the selection rule of the method that evaluated the
    graphs. A graph given twice would weigh twice, so it is an error.
    """
    masks = np.atleast_2d(np.asarray(masks, dtype=bool))
    losses = np.asarray(losses, dtype=float)
    if losses.shape != (len(masks),) or not len(losses):
        raise ValueError("Give one loss for each of at least one graph")
    if not np.all(np.isfinite(losses)):
        raise ValueError("Losses must be finite")
    _check_distinct(masks)
    weights = np.exp(-(losses - losses.min()))
    return weights @ masks / weights.sum()


def median_graph(edge_probabilities):
    """The graph of the edges whose probability is above 1/2.

    Two graphs that differ only in the orientation of an edge the data
    cannot orient have the same loss in exact arithmetic, so each
    orientation has probability 1/2. Their losses come from different
    regressions and may differ in the last digits; a strict comparison
    would then keep one orientation by a rounding error, so an edge must
    exceed 1/2 by more than a tie (``TIE_TOLERANCE``).
    """
    return np.asarray(edge_probabilities, dtype=float) > 0.5 + TIE_TOLERANCE


def log_mass(losses, minimum):
    """ln sum_G exp(-(J(G) - ``minimum``)) over distinct graphs with the
    losses J given; with the exact least loss as ``minimum`` it is the
    ln Z_rel of those graphs alone."""
    losses = np.asarray(losses, dtype=float)
    if not (losses.ndim == 1 and len(losses) and np.all(np.isfinite(losses))):
        raise ValueError("Give the finite losses of at least one graph")
    return float(logsumexp(-(losses - float(minimum))))


def log_covered(losses, minimum, log_relative, where):
    """ln pi(V), the logarithm of the mass of pi on the distinct graphs V
    with ``losses``: ``log_mass`` - ln Z_rel, with the exact least loss
    ``minimum`` and the exact ``log_relative`` = ln Z_rel.

    It is at most 0 and finite, as V is not empty: graphs more than about
    745 above the minimum have a mass that underflows to 0, its logarithm
    does not. A loss below the exact minimum by more than a tie
    (``tied``) would take it above 0 by more than that tie allows; then
    the graphs have a loss the exact table does not have, which is an
    error that names the dataset ``where``.
    """
    excess = log_mass(losses, minimum) - float(log_relative)
    if excess > TIE_TOLERANCE * max(1.0, abs(float(minimum))):
        raise ValueError(
            f"{where}: the evaluated graphs hold exp({excess!r}) times the "
            "mass of pi, more than all of it: a loss below the exact table"
        )
    return min(excess, 0.0)


@dataclass(frozen=True, eq=False)
class Calibration:
    """Reliability of probabilities against 0/1 outcomes.

    Bin b holds the probabilities in [b/B, (b+1)/B), the last bin also 1.
    ``mean_probability`` and ``frequency`` are NaN in empty bins.
    """

    counts: np.ndarray
    mean_probability: np.ndarray
    frequency: np.ndarray
    brier: float
    expected_error: float

    @property
    def size(self):
        return int(self.counts.sum())


def _probabilities(values):
    """Probabilities in [0, 1]; a sum of probabilities can exceed 1 by a
    rounding error, which is clipped, while anything more is an error, and
    so is NaN, which would otherwise fall in no bin."""
    values = np.asarray(values, dtype=float)
    if not np.all((values >= -TIE_TOLERANCE) & (values <= 1 + TIE_TOLERANCE)):
        raise ValueError("Probabilities must lie in [0, 1]")
    return np.clip(values, 0.0, 1.0)


def calibration_bins(probabilities, bins=CALIBRATION_BINS):
    """Bin of each probability; 1 falls in the last bin."""
    probabilities = _probabilities(probabilities)
    return np.minimum((probabilities * bins).astype(int), bins - 1)


def calibration(probabilities, outcomes, bins=CALIBRATION_BINS):
    """Reliability table, Brier score and expected calibration error
    (the mean |probability - frequency| over bins, weighted by size)."""
    probabilities = _probabilities(probabilities).ravel()
    outcomes = np.asarray(outcomes, dtype=float).ravel()
    if probabilities.shape != outcomes.shape or not len(outcomes):
        raise ValueError("Give one outcome for each probability")
    if not np.all((outcomes == 0) | (outcomes == 1)):
        raise ValueError("Outcomes must be 0 or 1")
    where = calibration_bins(probabilities, bins)
    counts = np.bincount(where, minlength=bins)
    with np.errstate(invalid="ignore", divide="ignore"):
        mean_probability = (
            np.bincount(where, probabilities, minlength=bins) / counts
        )
        frequency = np.bincount(where, outcomes, minlength=bins) / counts
    used = counts > 0
    expected_error = float(
        np.sum(counts[used] * np.abs(mean_probability[used] - frequency[used]))
        / counts.sum()
    )
    return Calibration(
        counts=counts,
        mean_probability=mean_probability,
        frequency=frequency,
        brier=float(np.mean((probabilities - outcomes) ** 2)),
        expected_error=expected_error,
    )


@dataclass(frozen=True)
class PairedCount:
    """McNemar test: ``first_only`` pairs where only the first variant
    succeeded, ``second_only`` the converse, and the exact p-value."""

    first_only: int
    second_only: int
    p_value: float


def mcnemar(first, second):
    """Exact two-sided McNemar test of paired successes: the binomial
    test of ``first_only`` among the discordant pairs at 1/2; p = 1
    when no pair is discordant."""
    first = np.asarray(first, dtype=bool)
    second = np.asarray(second, dtype=bool)
    if first.shape != second.shape or first.ndim != 1:
        raise ValueError("Compare two vectors of paired outcomes")
    first_only = int(np.sum(first & ~second))
    second_only = int(np.sum(~first & second))
    discordant = first_only + second_only
    p_value = (
        1.0
        if discordant == 0
        else float(binomtest(first_only, discordant, 0.5).pvalue)
    )
    return PairedCount(first_only, second_only, p_value)


@dataclass(frozen=True)
class SignedRank:
    """Wilcoxon signed-rank test of paired numbers: the statistic, the
    two-sided p-value, the number of pairs that differ and how p was
    found, ``EXACT`` or ``NORMAL`` (``NO_TEST`` when no pair differs)."""

    statistic: float
    p_value: float
    differing: int
    method: str


EXACT = "exact"
NORMAL = "normal approximation"
NO_TEST = "no pair differs"
# The most differing pairs whose exact distribution is used: SciPy's own
# limit for it, past which its normal approximation is accurate.
EXACT_PAIRS = 50


def signed_rank(first, second):
    """Two-sided Wilcoxon signed-rank test on the pairs that differ.

    The equal pairs are dropped before the test, as Wilcoxon did: given
    to SciPy they would change its choice of distribution (differences
    1, ..., 5 alone give p = 0.0625 exactly; with 95 zero differences
    beside them SciPy's normal approximation gives 0.043). The exact
    distribution of the statistic holds when no two absolute differences
    are equal, and is used up to ``EXACT_PAIRS`` pairs; otherwise the
    normal approximation with the correction for ties. p = 1 when every
    pair is equal.
    """
    first = np.asarray(first, dtype=float)
    second = np.asarray(second, dtype=float)
    if first.shape != second.shape or first.ndim != 1:
        raise ValueError("Compare two vectors of paired values")
    if not np.all(np.isfinite(first) & np.isfinite(second)):
        raise ValueError("Paired values must be finite")
    differences = (first - second)[first != second]
    if not len(differences):
        return SignedRank(0.0, 1.0, 0, NO_TEST)
    sizes = np.abs(differences)
    exact = len(differences) <= EXACT_PAIRS and len(np.unique(sizes)) == len(
        sizes
    )
    result = wilcoxon(differences, method="exact" if exact else "asymptotic")
    return SignedRank(
        float(result.statistic),
        float(result.pvalue),
        len(differences),
        EXACT if exact else NORMAL,
    )
