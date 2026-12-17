"""Experiment on the lumped-element family: chains of 1-3 bodies whose
sensors form a linear SCM with mediators (``lumped``).

Collection. System ``index`` has ``index // BLOCK + 1`` bodies; within a
body count an even position reads the equations mechanically and an odd
one electrically. ``experiment.stream`` with the family ``"lumped"`` gives
every random number: STRUCTURE the layout and parameters, SAMPLES the rows,
SCORING the resampling weights of every scorer and STARTS the random
restarts of the reference search.

Conditions, all on the same rows. One dataset per system holds a noise
regime on every non-root node, place known (A); B hides its targets; C
keeps only the regimes on the net forces, an external random force on
each body; D hides those. The masks "layered" and "all" share the rows.

Part ``exact`` (one body, every DAG enumerated): for every criterion,
condition and mask the measures of ``experiment_criteria.exact_summary``,
the exact edge marginals, and the sampler check of experiment 2 against
the charged table, so that its target is the criterion's own J (by
default for the criteria with the stability term).

Part ``criteria`` (two and three bodies): a fixed reference search per
dataset, criterion, condition and mask, and the measures of the graph it
selects against the truth; next to it the exact minimum by
``exact.exact_minimisers`` where ``ExactRule`` takes it, and whether the
search reached it.

Part ``prior`` (hypothesis H4): two-fold cross-fitting over the systems of
one body count. The training fold gives the probability of an edge by its
type, (layer of the parent, layer of the child); ``EdgeProbabilityPrior``
then applies it on the test fold, mask "all". The selected graph is the
exact minimiser where ``ExactRule`` takes it (one body: every DAG
enumerated), else the graph of the reference search.

Exact or search. The exact minimum needs the local score of every node
and set of its candidate parents, from 115 on one body to 31 million on
three bodies in mask "all", and a local score costs about 30 us, 0.45 ms
with a noise variance per regime and 2-3 ms with the stability term.
``ExactRule`` decides in one place, for all systems of a body count and
mask at once, so that a row of a table is exact or searched as a whole.
A criterion's loss is a sum of local scores plus a charge per edge (the
doubled price, the learnt prior), so its exact minimum is that of a local
table with the charges added (``ScoreTable.charged``); a search never sees
a graph below it, and a task that finds one stops with an error.
"""

from dataclasses import dataclass, field, replace
from functools import lru_cache, partial
from typing import ClassVar

import numpy as np

from .data import hide_targets
from .exact import exact_minimisers
from .experiment import (
    COMMON_SOURCES,
    FAMILIES,
    SAMPLES,
    SCORING,
    STARTS,
    STRUCTURE,
    Failure,
    Family,
    TaskResult,
    attempt,
    dataset_digest,
    failure_records,
    run_tasks,
    stack,
    stream,
)
from .experiment_criteria import (
    CRITERIA,
    EDGE_PRICE,
    NO_PRIOR,
    Criterion,
    exact_summary,
    priced,
    scorer_or_refusal,
)
from .experiment_metrics import (
    TIE_TOLERANCE,
    dag_rows,
    enumerated_dags,
    graph_losses,
    incoming_edges,
    mean_structure_scores,
    minimisers,
    parent_codes,
    structure_scores,
    tied,
)
from .experiment_sampling import (
    MEASURES as SAMPLER_MEASURES,
)
from .experiment_sampling import (
    ExactTarget,
    Sampler,
    SamplingConfig,
    checkpoint_measures,
    run_sampler,
)
from .graphs import EdgeSpace, random_dag
from .lumped import (
    ALL,
    ELECTRICAL,
    LAYERED,
    MECHANICAL,
    NET,
    SPRING,
    STATE,
    describe_layout,
    lumped_dataset,
    random_lumped,
)
from .moves import neighbours
from .priors import EdgeProbabilityPrior, SparsityPrior, penalised
from .scoring import POOLED, REGIME, ScoreOptions
from .search import greedy_search

FAMILY = "lumped"
# Code 1 is the family "random"; experiment_equations seeds its family
# with code 2 outside the registry.
FAMILY_CODE = 3
# E1 and E2 use 20261210, E3 20261211, its tuning and the equations
# 20261212.
SEED = 20261213
# Index of position p among the systems with b bodies: BLOCK (b - 1) + p,
# so that the sizes of the groups do not move each other's seeds.
BLOCK = 1000
LAYER_COUNT = 4
# The fingerprint of every part: the files this module imports, at any depth.
SOURCES = COMMON_SOURCES + (
    "dagselect/exact.py",
    "dagselect/experiment_criteria.py",
    "dagselect/experiment_lumped.py",
    "dagselect/experiment_proposals.py",
    "dagselect/experiment_sampling.py",
    "dagselect/lumped.py",
    "dagselect/moves.py",
    "dagselect/priors.py",
    "dagselect/scoring.py",
    "dagselect/search.py",
    "dagselect/selection.py",
    "dagselect/stability.py",
)


def _built_per_system(*arguments):
    raise TypeError(
        "Lumped systems differ in size: build their datasets with "
        "experiment_lumped.condition_datasets, not build_dataset"
    )


def _register_family():
    """Put the family into ``experiment.FAMILIES``, where ``stream`` looks
    up its code; its datasets are not built through ``Family``, whose
    ``space`` assumes one node count per condition."""
    family = FAMILIES.setdefault(
        FAMILY, Family(FAMILY_CODE, _built_per_system, _built_per_system)
    )
    codes = [member.code for member in FAMILIES.values()]
    if family.code != FAMILY_CODE or len(set(codes)) != len(codes):
        raise ValueError(f"The seed code of {FAMILY!r} is not its own")


_register_family()


@dataclass(frozen=True)
class Collection:
    """Which systems there are and how their rows are drawn."""

    seed: int = SEED
    systems: tuple = ((1, 100), (2, 60), (3, 30))
    observational: int = 300
    interventional: int = 100
    alpha: float = 1.0
    noise_share: float = 0.1

    def __post_init__(self):
        for bodies, count in self.systems:
            if not (1 <= bodies <= 9 and 0 <= count <= BLOCK):
                raise ValueError(f"Cannot hold {count} systems of {bodies}")

    def indices(self, bodies=None):
        return [
            BLOCK * (group - 1) + position
            for group, count in self.systems
            if bodies is None or group == bodies
            for position in range(count)
        ]


def bodies_of(index):
    return index // BLOCK + 1


def reading_of(index):
    return MECHANICAL if index % BLOCK % 2 == 0 else ELECTRICAL


def fold_of(index):
    """Cross-fitting fold: pairs of positions alternate, so that both
    readings are in each fold."""
    return index % BLOCK // 2 % 2


def lumped_system(collection, index):
    return random_lumped(
        bodies_of(index),
        stream(collection.seed, FAMILY, index, STRUCTURE),
        domain=reading_of(index),
    )


EVERY = "every non-root node"
NETS = "net forces"


@dataclass(frozen=True)
class LumpedCondition:
    """Targets of the noise regimes, and whether a method sees them."""

    name: str
    targets: str = EVERY
    hidden: bool = False

    def __post_init__(self):
        if self.targets not in (EVERY, NETS):
            raise ValueError(f"Unknown targets {self.targets!r}")


CONDITIONS = (
    LumpedCondition("A: every node, known"),
    LumpedCondition("B: every node, hidden", hidden=True),
    LumpedCondition("C: net forces, known", NETS),
    LumpedCondition("D: net forces, hidden", NETS, hidden=True),
)
MASKS = (LAYERED, ALL)


def condition_datasets(collection, index, conditions=CONDITIONS):
    """The system and one dataset per condition (mask "all"), all on the
    rows of one simulation."""
    system = lumped_system(collection, index)
    base = lumped_dataset(
        system,
        stream(collection.seed, FAMILY, index, SAMPLES),
        observational=collection.observational,
        interventional=collection.interventional,
        alpha=collection.alpha,
        noise_share=collection.noise_share,
        standardise=True,
        admissible=ALL,
    )
    nets = set(np.flatnonzero(system.layers == NET).tolist())
    on_nets = tuple(
        regime for regime in base.regimes[1:] if set(regime.targets) <= nets
    )
    if len(on_nets) != len(nets):
        raise ValueError("Every net force needs its own regime")
    datasets = {}
    for condition in conditions:
        dataset = base
        if condition.targets == NETS:
            dataset = replace(base, regimes=base.regimes[:1] + on_nets)
        datasets[condition.name] = (
            hide_targets(dataset) if condition.hidden else dataset
        )
    return system, datasets


def mask_space(system, mask):
    return EdgeSpace.from_admissible(system.admissible(mask))


# One coefficient vector for all regimes of a node's fit and a noise
# variance per regime: the likelihood needs no place of a noise regime.
BY_REGIME = ScoreOptions(noise=REGIME, data=POOLED)
REGIME_CRITERIA = (
    Criterion("pooled, variance by regime", BY_REGIME),
    Criterion(
        "pooled, variance by regime + γ=ln(m)/2",
        BY_REGIME,
        sparsity=EDGE_PRICE,
    ),
    Criterion(
        "pooled, variance by regime + W λ=1",
        replace(BY_REGIME, stability_weight=1.0),
    ),
)


def criteria_named(*names):
    found = {
        criterion.name: criterion for criterion in CRITERIA + REGIME_CRITERIA
    }
    return tuple(found[name] for name in names)


CRITERION_NAMES = (
    "observational",
    "observational + W λ=1",
    "pooled",
    "pooled + γ=ln(m)/2",
    "pooled + W λ=1",
) + tuple(criterion.name for criterion in REGIME_CRITERIA)


def edge_price(criterion, scorer):
    """The charge per edge of the criterion's sparsity prior: 0, or for
    the doubled price gamma_0 of ``experiment_criteria.priced``, which
    holds the definition (the score's own price ln(m_i)/2 averaged over
    the nodes that can have parents; state and drive cannot). Without a
    price the scorer is not asked, so that the fits a search counts on a
    fresh scorer are those of its own work."""
    if criterion.sparsity not in (NO_PRIOR, EDGE_PRICE):
        raise ValueError(f"{criterion.name} is not part of this experiment")
    if criterion.sparsity == NO_PRIOR:
        return 0.0
    return priced(criterion, scorer).weight


def _subspace_loss(scorer, space, mask):
    adjacency = space.adjacency(np.asarray(mask, dtype=bool))
    return scorer.loss(scorer.space.mask(adjacency))


def criterion_loss(criterion, scorer, space, prior=None):
    """J(G) of a criterion over the masks of ``space``, whose candidate
    edges are among those of the scorer's own space: local scores do not
    depend on the mask, so one scorer serves both masks."""
    price = edge_price(criterion, scorer)
    score = (
        scorer.loss
        if space == scorer.space
        else partial(_subspace_loss, scorer, space)
    )
    priors = [SparsityPrior(price)] if price else []
    if prior is not None:
        priors.append(prior)
    return penalised(score, *priors) if priors else score


def prior_odds(prior):
    """-ln p(G) of an ``EdgeProbabilityPrior`` as ln((1 - p_e) / p_e) for
    each present edge e plus a constant, -sum_e ln(1 - p_e), the penalty
    of the empty graph.

    The odds are taken as the difference of the two logarithms the prior
    itself sums, ln(1 - p) - ln(p), not as the logarithm of the ratio:
    (1 - p) / p overflows for p below about 5.6e-309, which the prior
    accepts, and an infinite charge times an absent edge is NaN. So they
    are finite for every probability in (0, 1) and charge a graph what the
    prior charges it. Odds that are not finite would come from a
    probability outside (0, 1): such a prior is refused."""
    probabilities = np.asarray(prior.probabilities, dtype=float)
    with np.errstate(divide="ignore", invalid="ignore"):
        absent = np.log1p(-probabilities)
        odds = absent - np.log(probabilities)
    constant = -float(np.sum(absent))
    if not (np.isfinite(odds).all() and np.isfinite(constant)):
        raise ValueError(
            "Edge probabilities without finite odds: "
            f"{probabilities[~np.isfinite(odds)].tolist()}"
        )
    return odds, constant


def edge_charges(criterion, scorer, space, prior=None):
    """``criterion_loss`` as the score plus a charge per present edge:
    (charges[j, i] for the edge j -> i of ``space``, constant), so that
    J(G) = sum_i (local(i, pa(i)) + sum_{j in pa(i)} charges[j, i]) +
    constant. The prior is one over the edges of ``space``."""
    per_edge = np.full(space.size, edge_price(criterion, scorer))
    constant = 0.0
    if prior is not None:
        if prior.probabilities.shape != (space.size,):
            raise ValueError("The prior is not one over these edges")
        odds, constant = prior_odds(prior)
        per_edge += odds
    charges = np.zeros((space.node_count, space.node_count))
    charges[space.edge_parents, space.edge_children] = per_edge
    return charges, constant


@dataclass(frozen=True, eq=False)
class ScoreTable:
    """A number for every node and set of its candidate parents in
    ``space``: one array per node, indexed by the code of the set (bit b
    for the b-th edge into the node, in the order of
    ``experiment_metrics.incoming_edges``). A space whose candidate edges
    are among these reads it too: mask "layered" reads the table of
    "all"."""

    space: EdgeSpace
    tables: tuple

    def __post_init__(self):
        bits = tuple(
            {
                int(parent): bit
                for bit, parent in enumerate(self.space.edge_parents[into])
            }
            for into in incoming_edges(self.space)
        )
        object.__setattr__(self, "bits", bits)

    def local(self, node, parents):
        """The entry of a parent set, the form ``exact_minimisers``
        reads; a parent outside the candidates is a KeyError."""
        bits = self.bits[node]
        return float(
            self.tables[node][sum(1 << bits[parent] for parent in parents)]
        )

    def charged(self, charges, constant=0.0):
        """Every entry plus charges[j, i] for each parent j of node i, and
        ``constant`` once in every graph: a DAG reads one entry of each
        node, so the constant goes onto every entry of node 0. The table
        then sums to the criterion's own J, the quantity on which a tie
        with its minimum is decided."""
        found = []
        for node, into in enumerate(incoming_edges(self.space)):
            extra = np.full(
                len(self.tables[node]), constant if node == 0 else 0.0
            )
            for bit, parent in enumerate(self.space.edge_parents[into]):
                # The codes with bit b set: the upper half of every block
                # of 2^(b + 1) codes.
                extra.reshape(-1, 2, 1 << bit)[:, 1] += charges[parent, node]
            found.append(self.tables[node] + extra)
        return ScoreTable(self.space, tuple(found))

    def loss(self, space, mask):
        """Sum over the nodes of the entries of a graph on ``space``."""
        adjacency = space.adjacency(np.asarray(mask, dtype=bool))
        codes = parent_codes(self.space, self.space.mask(adjacency))[0]
        return float(
            sum(table[code] for table, code in zip(self.tables, codes))
        )

    def padded(self):
        """The entries in the layout of ``experiment_metrics.local_table``,
        which experiment 2 reads: a row per node, a column per code, NaN
        past the codes of a node with fewer candidate parents."""
        found = np.full(
            (len(self.tables), max(len(table) for table in self.tables)),
            np.nan,
        )
        for node, table in enumerate(self.tables):
            found[node, : len(table)] = table
        return found


# A scorer keeps every local score it computed, about 1.1 KB without the
# stability term and 3 KB with it (measured on the largest two- and
# three-body systems). A table up to this size goes through the task's own
# scorer, which then holds it for the reference search; a larger one
# through fresh scorers on the same stream, which give the same numbers, a
# chunk each, so that a worker holds at most one chunk of a three-body
# table (up to 1.77 million local scores, 2 GB in one scorer).
TABLE_CHUNK = 1 << 18


def score_table(space, scorer, fresh):
    """local(i, S).total of every node and set of its candidate parents in
    ``space``: through ``scorer`` when the table has at most TABLE_CHUNK
    entries, else through a scorer from ``fresh()`` for each chunk."""
    edges = incoming_edges(space)
    large = sum(1 << len(into) for into in edges) > TABLE_CHUNK
    reader, count, tables = scorer, 0, []
    for node, into in enumerate(edges):
        parents = space.edge_parents[into].tolist()
        table = np.empty(1 << len(parents))
        for code in range(len(table)):
            if large and count % TABLE_CHUNK == 0:
                reader = fresh()
            chosen = tuple(
                parent for bit, parent in enumerate(parents) if code >> bit & 1
            )
            table[code] = reader.local(node, chosen).total
            count += 1
        tables.append(table)
    return ScoreTable(space, tuple(tables))


def table_size(system, mask):
    """Local scores in the table of a dataset of ``system`` on mask
    ``mask``: one per node and set of its candidate parents."""
    space = mask_space(system, mask)
    counts = np.bincount(space.edge_children, minlength=space.node_count)
    return int(sum(1 << int(count) for count in counts))


@lru_cache(maxsize=16)
def largest_tables(collection):
    """The largest ``table_size`` among the systems of each body count of
    a collection, by (bodies, mask)."""
    return {
        (bodies, mask): max(
            table_size(lumped_system(collection, index), mask)
            for index in collection.indices(bodies)
        )
        for bodies, count in collection.systems
        if count
        for mask in MASKS
    }


# Limits of ``ExactRule``, in local scores of the largest table of a group.
# Measured on 11 December over whole tables at full settings, other jobs
# sharing the machine (a local score in us): observational and pooled
# 26-31, a noise variance per regime 446-454, with the stability term
# 1720-2060 on two-body tables in mask "layered" (100 bootstrap resamples;
# up to 3200 for the larger parent sets of "all"). Without the stability
# term 2^21 takes two bodies in both masks (up to 163 845) and three bodies
# in mask "layered" (up to 1.77 million: about an hour on the largest
# system, nearly all of it the four tables with a variance per regime),
# not three bodies in "all" (up to 31 million). With it 2^15 takes two
# bodies in mask "layered" (up to 20 677: 12 tables, about 8 minutes on
# the largest system), not "all" (up to 163 845).
PLAIN_LIMIT = 1 << 21
STABLE_LIMIT = 1 << 15


@dataclass(frozen=True)
class ExactRule:
    """The one place that decides between the exact minimum and the
    reference search alone: the exact minimum for every system of a body
    count and mask when the largest local table among the systems of the
    collection with as many bodies has at most ``plain`` local scores, or
    ``stable`` for a score with the stability term. Deciding per group
    keeps every row of a table exact or searched as a whole."""

    plain: int = PLAIN_LIMIT
    stable: int = STABLE_LIMIT

    def applies(self, collection, bodies, mask, options):
        limit = self.stable if options.stability_weight > 0 else self.plain
        return largest_tables(collection)[bodies, mask] <= limit


# DAGs that may share an exact minimum: Markov-equivalent graphs that a
# mask holds tie under the observational score, though no minimum of one
# or two bodies computed on 11 December was shared. More of them fail the
# variant, loudly.
MINIMISER_LIMIT = 4096
# Measures of the exact minimisers, stored as "minimum_<name>": the least
# J, how many DAGs share it, whether the truth is one of them and whether
# it is the only one, the structure of the minimisers against the truth
# (means over them), J(truth) - the least J, and whether the reference
# search found a graph with the least J.
SHAPE_MEASURES = (
    "hamming",
    "skeleton_precision",
    "skeleton_recall",
    "orientation_precision",
    "orientation_recall",
)
MINIMUM_MEASURES = (
    ("loss", "minimisers", "among", "unique")
    + SHAPE_MEASURES
    + ("edges", "gap", "reached")
)


def exact_outcome(criterion, scorer, table, space, truth, prior=None):
    """The exact minimisers of a criterion on ``space`` from the local
    table of its scorer, and J(truth) both from ``criterion_loss`` and
    from the charged table, which a task compares: the measures of
    MINIMUM_MEASURES but "gap" and "reached", and "truth_loss",
    "truth_table".

    The charged table sums to J(G) as ``criterion_loss`` gives it, the
    constant of the prior included, and a DAG ties the least J by the
    rule of ``experiment_metrics.tied``; a search reaches it by the same
    test (``against_minimum``). The tolerance is relative to |J|, so J
    without the constant would draw another line. The charges are those
    of ``space``, whose edges the prior is over, applied to the table by
    node and parent: a table wider than ``space`` (mask "layered" reads
    that of "all") holds entries with other parents, which no DAG of
    ``space`` reads.

    The enumerator proposes and ``tied`` decides: ``exact.exact_minimisers``
    lists the DAGs within ``TIE_TOLERANCE`` of its least J and allows a
    margin for the rounding of its sums besides, so it may list a DAG
    just above the line. The minimisers are the listed DAGs whose J,
    summed from the charged table in the one order of ``ScoreTable.loss``,
    ties the least such J; "loss" is that J, and every other measure
    reads that set. J(truth) is summed the same way, so the truth ties the
    least J exactly when it is one of them, unless the enumerator lost a
    DAG that ties: an error."""
    charges, constant = edge_charges(criterion, scorer, space, prior)
    charged = table.charged(charges, constant)
    found = exact_minimisers(
        space, charged.local, tolerance=TIE_TOLERANCE, limit=MINIMISER_LIMIT
    )
    losses = np.array([charged.loss(space, mask) for mask in found.masks])
    least = float(losses.min())
    masks = found.masks[tied(losses, least)]
    truth = np.asarray(truth, dtype=bool)
    truth_table = charged.loss(space, truth)
    among = bool(tied(truth_table, least))
    listed = bool((masks == truth).all(axis=1).any())
    if listed != among:
        raise ArithmeticError(
            f"J(truth) = {truth_table!r} {'ties' if among else 'is above'} "
            f"the least J {least!r}, but the truth is "
            f"{'' if listed else 'not '}among the minimisers listed"
        )
    scores = mean_structure_scores(space, masks, truth)
    return {
        "loss": least,
        "minimisers": float(len(masks)),
        "among": float(among),
        "unique": float(among and len(masks) == 1),
        **{name: scores[name] for name in SHAPE_MEASURES},
        "edges": float(masks.sum(axis=1).mean()),
        "truth_loss": float(
            criterion_loss(criterion, scorer, space, prior)(
                tuple(truth.tolist())
            )
        ),
        "truth_table": truth_table,
    }


def against_minimum(index, variant, outcome, searched=None):
    """The measures "gap" and "reached" of an exact outcome. J(truth) from
    the scorer and from the table must agree, and neither J(truth) nor the
    lowest loss ``searched`` of a search may lie below the least J: either
    means that the table and the scorer disagree or that the recursion
    missed a DAG, a defect, not a failure of the variant to count. The
    search reached the minimum when its loss ties it, the test that made
    the minimisers (``exact_outcome``)."""
    least = outcome["loss"]
    where = f"System {index}, {variant}"
    if not tied(outcome["truth_table"], outcome["truth_loss"]):
        raise RuntimeError(
            f"{where}: J(truth) = {outcome['truth_loss']!r} from the scorer "
            f"and {outcome['truth_table']!r} from the local table"
        )
    seen = [("J(truth)", outcome["truth_loss"])]
    if searched is not None:
        seen.append(("the search", searched))
    for what, loss in seen:
        if loss < least and not tied(loss, least):
            raise RuntimeError(
                f"{where}: {what} at J = {loss!r}, below the exact "
                f"minimum {least!r}"
            )
    return {
        "gap": outcome["truth_loss"] - least,
        "reached": (
            np.nan if searched is None else float(tied(searched, least))
        ),
    }


def strict_local_minimum(space, loss, graph):
    """No graph one move away has a lower or an equal loss."""
    value = loss(graph)
    around = np.array([loss(move.graph) for move in neighbours(space, graph)])
    return bool(np.all(around > value) and not tied(around, value).any())


def ordered_start(space, layers, rng, layered):
    """The DAG of every candidate edge that runs forward in a random order
    of the nodes: roots first, and layer by layer in the layered mask."""
    key = rng.random(len(layers)) + (layers if layered else layers > STATE)
    rank = np.argsort(np.argsort(key))
    forward = rank[space.edge_parents] < rank[space.edge_children]
    return tuple(forward.tolist())


def _at_lowest(losses):
    """Which of ``losses`` tie the lowest of them (``tied``)."""
    losses = np.asarray(losses, dtype=float)
    return tied(losses, losses.min())


def lowest_graphs(masks, losses):
    """The distinct graphs among ``masks`` whose loss ties the lowest of
    ``losses`` (``tied``): those a search that evaluated them cannot
    choose between."""
    masks = np.asarray(masks, dtype=bool)
    return np.unique(masks[_at_lowest(losses)], axis=0)


def first_lowest(masks, losses):
    """The first graph of ``masks``, in their order, whose loss ties the
    lowest of ``losses``: one of ``lowest_graphs`` of the same input, the
    graph whose structure a search reports when ``masks`` are in the order
    of its evaluation. Not the arg-min: of two graphs that tie, a later
    one may be lower by a rounding."""
    masks = np.asarray(masks, dtype=bool)
    return masks[int(np.flatnonzero(_at_lowest(losses))[0])]


def selects_truth(lowest, truth):
    """Whether a search selected the truth, the rule every part of the
    family reports: the truth is the only graph at the lowest loss among
    those it evaluated (``lowest_graphs``). With more than one there, the
    first it met is the order of its evaluation, not the criterion's
    choice."""
    truth = np.asarray(truth, dtype=bool)
    return len(lowest) == 1 and bool(np.array_equal(lowest[0], truth))


@dataclass(frozen=True, eq=False)
class Reference:
    """The graph the reference search selected, ``first_lowest`` over the
    graphs its descents evaluated in the order of evaluation, the descents
    one after another, and ``loss``, the lowest loss, which that graph
    ties; ``lowest``, every distinct graph the descents evaluated at that
    loss (``lowest_graphs``); ``evaluations``, the graphs each descent
    evaluated, summed over the descents, the restarts included, so that a
    graph two descents reached counts twice."""

    graph: tuple
    loss: float
    evaluations: int
    lowest: np.ndarray


def reference_search(config, index, space, mask, layers, loss):
    """Greedy descents from the empty graph, from ``config.ordered`` DAGs
    with every candidate edge along a random order, and from
    ``config.restarts`` sparse random DAGs: the same starts for every
    criterion of a dataset, never the truth. Additions alone cannot reach
    a parent pair that matters only together (q_i and q_j of a coupling
    spring when the bodies move alike); a descent from a full DAG keeps
    both."""
    rng = stream(config.collection.seed, FAMILY, index, STARTS)
    starts = [space.empty()]
    starts += [
        ordered_start(space, layers, rng, mask == LAYERED)
        for _ in range(config.ordered)
    ]
    starts += [
        random_dag(space, rng, config.start_probability)
        for _ in range(config.restarts)
    ]
    traces = [
        greedy_search(space, loss, start=start).trace for start in starts
    ]
    # Each descent has its own trace; a later descent that ends lower by a
    # rounding does not displace the graph an earlier one found.
    masks = np.concatenate([trace.masks for trace in traces])
    losses = np.concatenate([trace.losses for trace in traces])
    return Reference(
        tuple(first_lowest(masks, losses).tolist()),
        float(losses.min()),
        sum(trace.evaluations for trace in traces),
        lowest_graphs(masks, losses),
    )


# Measures of a selected graph, stored per criterion, condition and mask.
# "exact" is ``selects_truth``, "ties" the number of graphs at the lowest
# loss, "evaluations" the effort of the reference search summed over its
# descents, the restarts included, so that a graph two of them reached
# counts twice (``Reference``).
SELECTION_MEASURES = (
    "exact",
    "ties",
    "hamming",
    "skeleton_precision",
    "skeleton_recall",
    "orientation_precision",
    "orientation_recall",
    "edges",
    "strict_minimum",
    "gap",
    "search_failure",
    "evaluations",
)


def selection_measures(space, loss, truth, reference):
    """The graph a search selected against the truth: ``exact`` by
    ``selects_truth``, ``ties`` the graphs at its lowest loss, the other
    structure measures of ``Reference.graph``. ``gap`` is J(truth) - the
    lowest loss: positive when the criterion prefers the selected graph;
    ``search_failure`` says that the truth is better than every graph the
    search found."""
    graph, least = reference.graph, reference.loss
    truth_loss = loss(truth)
    scores = structure_scores(space, graph, truth)
    return {
        **{name: float(value) for name, value in scores.items()},
        "exact": float(selects_truth(reference.lowest, truth)),
        "ties": float(len(reference.lowest)),
        "edges": float(np.count_nonzero(graph)),
        "strict_minimum": float(strict_local_minimum(space, loss, truth)),
        "gap": truth_loss - least,
        "search_failure": float(
            truth_loss < least and not tied(least, truth_loss)
        ),
        "evaluations": float(reference.evaluations),
    }


def scorer_for(dataset, options, seed, index):
    """(scorer, None) or (None, the reason it refuses the options). Every
    scorer of a dataset draws the same resampling weights, as in
    experiment 1, so two scorers with the same options give the same
    local scores."""
    return scorer_or_refusal(
        dataset, options, stream(seed, FAMILY, index, SCORING)
    )


def _scorers(dataset, criteria, seed, index):
    """One scorer per set of options."""
    found = {}
    for criterion in criteria:
        if criterion.options not in found:
            found[criterion.options] = scorer_for(
                dataset, criterion.options, seed, index
            )
    return found


def fresh_scorer(dataset, options, seed, index):
    """A scorer of the dataset with these options, the same as every
    other on its stream; an error where the options are refused."""
    scorer, refusal = scorer_for(dataset, options, seed, index)
    if refusal is not None:
        raise RuntimeError(f"The scorer was refused: {refusal}")
    return scorer


class _Tables:
    """The local table of each set of options of one dataset, computed
    when a criterion first asks for it and then shared ("pooled + γ"
    reads the table of "pooled"), with the cause where it failed. The
    table covers mask "all" where the rule takes the exact minimum there,
    since mask "layered" reads it too."""

    def __init__(self, config, index, dataset, system):
        self.config, self.index = config, index
        self.dataset, self.system = dataset, system
        self.found = {}

    def get(self, scorer, options):
        if options not in self.found:
            config, bodies = self.config, bodies_of(self.index)
            taken = [
                mask
                for mask in (ALL, LAYERED)
                if config.exact.applies(
                    config.collection, bodies, mask, options
                )
            ]
            if not taken:
                raise ValueError(
                    f"No exact minimum on {bodies} bodies for {options}"
                )
            fresh = partial(
                fresh_scorer,
                self.dataset,
                options,
                config.collection.seed,
                self.index,
            )
            self.found[options] = attempt(
                score_table, mask_space(self.system, taken[0]), scorer, fresh
            )
        return self.found[options]


def identity(index):
    """The columns that name the system of a row, for every part of the
    family, the collection included: no part can store another number of
    bodies or reading than its index has."""
    return {
        "index": index,
        "bodies": bodies_of(index),
        "electrical": reading_of(index) == ELECTRICAL,
    }


def base_values(index, conditions):
    """Where every layout of a task starts: ``identity`` and one dataset
    digest per condition."""
    return {
        **identity(index),
        "digest": np.full(len(conditions), "", dtype="<U16"),
    }


def failed_dataset(task, values, cause):
    for name, value in values.items():
        if name in ("failed",) or name.endswith("_failed"):
            value[...] = True
    return TaskResult(task, values, [Failure(task, "dataset", cause)])


# ----------------------------------------------------------------- collection


@dataclass(frozen=True)
class CollectionConfig:
    """The table of the collection: layouts, parameters and sizes."""

    collection: Collection = field(default_factory=Collection)
    sources: ClassVar[tuple] = SOURCES


def system_record(system, index):
    """The parameters of a system; "layout" names its elements in its
    reading, "elements" (kind and bodies of each) and "driven" give the
    layout itself, which a mechanical and an electrical system can
    share."""
    candidates = {mask: int(system.admissible(mask).sum()) for mask in MASKS}
    return {
        "index": index,
        "bodies": system.body_count,
        "reading": system.domain,
        "layout": describe_layout(system),
        "elements": [
            [element.kind, *element.bodies]
            for element in system.layout.elements
        ],
        "driven": system.layout.driven,
        "masses": system.masses.tolist(),
        "coefficients": system.coefficients.tolist(),
        "time_step": system.time_step,
        "spacing": system.spacing,
        "decay_rate": system.decay_rate,
        "nodes": system.node_count,
        "true_edges": int(system.adjacency.sum()),
        "candidates": candidates,
    }


def run_collection(config, workers, say=None):
    """Systems only, no rows: cheap enough for this process."""
    indices = config.collection.indices()
    records = [
        system_record(lumped_system(config.collection, index), index)
        for index in indices
    ]
    named = [identity(index) for index in indices]
    arrays = {
        **{key: np.array([row[key] for row in named]) for key in named[0]},
        "nodes": np.array([r["nodes"] for r in records]),
        "true_edges": np.array([r["true_edges"] for r in records]),
        "candidates": np.array(
            [[r["candidates"][mask] for mask in MASKS] for r in records]
        ),
    }
    return arrays, {"failures": [], "systems": records, "masks": MASKS}


# ---------------------------------------------------------------- part exact


@dataclass(frozen=True)
class ExactConfig:
    """Part 1: one body, every DAG of both masks; the sampler check of
    each criterion of ``sampled`` reads the exact table of that
    criterion, so it must be one of ``criteria``."""

    collection: Collection = field(
        default_factory=lambda: Collection(systems=((1, 100),))
    )
    conditions: tuple = CONDITIONS
    criteria: tuple = criteria_named(*CRITERION_NAMES)
    sampled: tuple = criteria_named("observational + W λ=1", "pooled + W λ=1")
    chains: int = 4
    checkpoints: tuple = (500, 2000, 8000)
    sources: ClassVar[tuple] = SOURCES

    def __post_init__(self):
        missing = [c.name for c in self.sampled if c not in self.criteria]
        if missing:
            raise ValueError(f"Sampled without an exact table: {missing}")


EXACT_MEASURES = ("among", "minimisers", "p_truth", "edges", "hamming")
UNIFORM = Sampler("MH uniform")


def sampling_config(config):
    """The settings experiment 2 reads, for this family's seeds."""
    return SamplingConfig(
        seed=config.collection.seed,
        family=FAMILY,
        targets=config.sampled,
        samplers=(UNIFORM,),
        chains=config.chains,
        checkpoints=config.checkpoints,
    )


def exact_losses(criterion, scorer, dags):
    """The local table of the scorer charged as ``exact_outcome`` charges
    it (``edge_charges``), in the layout of ``ScoreTable.padded``, and J of
    every DAG of ``dags`` from that table: J as ``criterion_loss`` gives
    it, so that the target of the sampler check is the criterion's own.
    Every DAG is listed on one body only, whose table the scorer holds
    whole (far below ``TABLE_CHUNK``)."""
    space = scorer.space
    charges, constant = edge_charges(criterion, scorer, space)
    table = score_table(space, scorer, None).charged(charges, constant)
    padded = table.padded()
    return padded, graph_losses(padded, space, dags)


def _exact_layout(config, index, sizes):
    shape = (len(config.criteria), len(config.conditions), len(MASKS))
    sampled = (
        len(config.sampled),
        len(config.conditions),
        len(MASKS),
    )
    values = base_values(index, config.conditions)
    values.update(
        failed=np.zeros(shape, dtype=bool),
        skipped=np.zeros(shape, dtype=bool),
        **{name: np.full(shape, np.nan) for name in EXACT_MEASURES},
        sampler_failed=np.zeros(sampled, dtype=bool),
        sampler_skipped=np.zeros(sampled, dtype=bool),
        sampler=np.full(
            sampled + (len(config.checkpoints), len(SAMPLER_MEASURES)), np.nan
        ),
    )
    for mask, size in zip(MASKS, sizes, strict=True):
        values[f"truth_{mask}"] = np.zeros(size, dtype=bool)
        values[f"marginals_{mask}"] = np.full(shape[:2] + (size,), np.nan)
    return values


# A body is held by a wall spring and damped by a wall damper, so every
# one-body system has the same seven nodes and the same candidate edges.
ONE_BODY_EDGES = {LAYERED: 17, ALL: 24}


def exact_task(config, index):
    """Every criterion, condition and mask on one one-body system."""
    if bodies_of(index) != 1:
        raise ValueError("The exact panel takes one-body systems")
    task = (index,)
    values = _exact_layout(
        config, index, [ONE_BODY_EDGES[mask] for mask in MASKS]
    )
    built, cause = attempt(
        condition_datasets, config.collection, index, config.conditions
    )
    if cause is not None:
        return failed_dataset(task, values, cause)
    system, datasets = built
    failures, refusals = [], []
    for k, condition in enumerate(config.conditions):
        values["digest"][k] = dataset_digest(datasets[condition.name])
        for w, mask in enumerate(MASKS):
            dataset = replace(
                datasets[condition.name], admissible=system.admissible(mask)
            )
            if dataset.space.size != ONE_BODY_EDGES[mask]:
                raise ValueError("A one-body system has other candidates")
            dags = enumerated_dags(dataset.space)
            truth = int(dag_rows(dags, dataset.true_mask)[0])
            values[f"truth_{mask}"][:] = dataset.true_mask
            scorers = _scorers(
                dataset, config.criteria, config.collection.seed, index
            )
            tables = {}
            for c, criterion in enumerate(config.criteria):
                variant = f"{criterion.name} | {condition.name} | {mask}"
                scorer, refusal = scorers[criterion.options]
                if refusal is not None:
                    values["skipped"][c, k, w] = True
                    refusals.append(Failure(task, variant, refusal))
                    continue
                found, cause = attempt(
                    _exact_variant, criterion, scorer, dags, truth
                )
                if cause is not None:
                    values["failed"][c, k, w] = True
                    failures.append(Failure(task, variant, cause))
                    continue
                table, summary = found
                tables[criterion.name] = table
                for name in EXACT_MEASURES:
                    values[name][c, k, w] = summary[name]
                values[f"marginals_{mask}"][c, k] = summary["edge_marginals"]
            for s, criterion in enumerate(config.sampled):
                variant = (
                    f"sampler: {criterion.name} | {condition.name} | {mask}"
                )
                # A design the scorer refuses has no exact table to check
                # against: an exclusion, as for the criterion itself.
                _, refusal = scorers[criterion.options]
                if refusal is not None:
                    values["sampler_skipped"][s, k, w] = True
                    refusals.append(Failure(task, variant, refusal))
                    continue
                if criterion.name not in tables:
                    values["sampler_failed"][s, k, w] = True
                    failures.append(
                        Failure(task, variant, "its exact table failed")
                    )
                    continue
                found, cause = attempt(
                    _sampler_check,
                    config,
                    dataset,
                    criterion,
                    tables[criterion.name],
                    index,
                )
                if cause is not None:
                    values["sampler_failed"][s, k, w] = True
                    failures.append(Failure(task, variant, cause))
                    continue
                values["sampler"][s, k, w] = found
    return TaskResult(task, values, failures, refusals)


def _exact_variant(criterion, scorer, dags, truth):
    table, losses = exact_losses(criterion, scorer, dags)
    return table, exact_summary(losses, dags, truth, scorer.space)


def _sampler_check(config, dataset, criterion, table, index):
    """Uniform MH of experiment 2 against the exact distribution, at every
    checkpoint: the measures of ``experiment_sampling.MEASURES``. ``table``
    is the charged table of ``exact_losses``, so the target and the loss
    the sampler reads (``experiment_criteria.fresh_score``) are the same
    J, the price of an edge included."""
    sampling = sampling_config(config)
    exact = ExactTarget(dataset, table, sampling.acyclicity_weight)
    run, _ = run_sampler(UNIFORM, sampling, dataset, criterion, exact, index)
    own = exact.own_target(UNIFORM)
    return np.array(
        [
            checkpoint_measures(UNIFORM, sampling, exact, own, run, number)[0]
            for number in range(len(config.checkpoints))
        ],
        dtype=float,
    )


def run_exact(config, workers, say=None):
    results = run_tasks(
        partial(exact_task, config), config.collection.indices(1), workers, say
    )
    return stack(results), {
        "failures": failure_records(results),
        "refusals": failure_records(results, "refusals"),
        "sampler_measures": list(SAMPLER_MEASURES),
    }


# ------------------------------------------------------------- part criteria


@dataclass(frozen=True)
class SelectionConfig:
    """Part 2: two and three bodies, the graph of a reference search and,
    where ``exact`` takes it, the exact minimum."""

    collection: Collection = field(
        default_factory=lambda: Collection(systems=((2, 60), (3, 30)))
    )
    conditions: tuple = CONDITIONS
    criteria: tuple = criteria_named(*CRITERION_NAMES)
    ordered: int = 1
    restarts: int = 2
    start_probability: float = 0.1
    exact: ExactRule = ExactRule()
    sources: ClassVar[tuple] = SOURCES


def planned_minima(config, index, masks=MASKS):
    """criteria x masks: where ``config.exact`` takes the exact minimum
    on system ``index``."""
    return np.array(
        [
            [
                config.exact.applies(
                    config.collection, bodies_of(index), mask, c.options
                )
                for mask in masks
            ]
            for c in config.criteria
        ],
        dtype=bool,
    ).reshape(len(config.criteria), len(masks))


def _selection_layout(config, index, shape):
    values = base_values(index, config.conditions)
    planned = planned_minima(config, index)
    values.update(
        nodes=-1,
        true_edges=-1,
        candidates=np.full(len(MASKS), -1),
        failed=np.zeros(shape, dtype=bool),
        skipped=np.zeros(shape, dtype=bool),
        **{name: np.full(shape, np.nan) for name in SELECTION_MEASURES},
        minimum_planned=np.repeat(planned[:, None], shape[1], axis=1),
        minimum_failed=np.zeros(shape, dtype=bool),
        **{
            f"minimum_{name}": np.full(shape, np.nan)
            for name in MINIMUM_MEASURES
        },
    )
    return values


def _minimum(tables, criterion, scorer, space, truth, prior=None):
    """``exact_outcome`` from the shared local table, or None and the
    cause, which is the table's own where the table failed."""
    table, cause = tables.get(scorer, criterion.options)
    if cause is not None:
        return None, cause
    return attempt(
        exact_outcome, criterion, scorer, table, space, truth, prior
    )


def selection_task(config, index):
    """Every criterion, condition and mask on one system of 2-3 bodies:
    the reference search everywhere and the exact minimum where the rule
    takes it, computed first, so that the search reads the local scores
    its table left in the scorer."""
    task = (index,)
    shape = (len(config.criteria), len(config.conditions), len(MASKS))
    values = _selection_layout(config, index, shape)
    planned = values["minimum_planned"]
    built, cause = attempt(
        condition_datasets, config.collection, index, config.conditions
    )
    if cause is not None:
        return failed_dataset(task, values, cause)
    system, datasets = built
    spaces = [mask_space(system, mask) for mask in MASKS]
    values.update(
        nodes=system.node_count,
        true_edges=int(system.adjacency.sum()),
        candidates=np.array([space.size for space in spaces]),
    )
    failures, refusals = [], []
    for k, condition in enumerate(config.conditions):
        dataset = datasets[condition.name]
        values["digest"][k] = dataset_digest(dataset)
        scorers = _scorers(
            dataset, config.criteria, config.collection.seed, index
        )
        tables = _Tables(config, index, dataset, system)
        for c, criterion in enumerate(config.criteria):
            scorer, refusal = scorers[criterion.options]
            for w, space in enumerate(spaces):
                at = (c, k, w)
                variant = f"{criterion.name} | {condition.name} | {MASKS[w]}"
                if refusal is not None:
                    values["skipped"][at] = True
                    refusals.append(Failure(task, variant, refusal))
                    continue
                truth = space.mask(system.adjacency)
                outcome = None
                if planned[at]:
                    outcome, cause = _minimum(
                        tables, criterion, scorer, space, truth
                    )
                    if cause is not None:
                        values["minimum_failed"][at] = True
                        failures.append(
                            Failure(task, f"exact minimum: {variant}", cause)
                        )
                found, cause = attempt(
                    _selection_variant,
                    config,
                    index,
                    criterion,
                    scorer,
                    (space, MASKS[w], system.layers),
                    truth,
                    None,
                )
                searched = None
                if cause is not None:
                    values["failed"][at] = True
                    failures.append(Failure(task, variant, cause))
                else:
                    reference, measures = found
                    searched = reference.loss
                    for name in SELECTION_MEASURES:
                        values[name][at] = measures[name]
                if outcome is not None:
                    outcome.update(
                        against_minimum(index, variant, outcome, searched)
                    )
                    for name in MINIMUM_MEASURES:
                        values[f"minimum_{name}"][at] = outcome[name]
    return TaskResult(task, values, failures, refusals)


def _selection_variant(config, index, criterion, scorer, where, truth, prior):
    """The reference search on one landscape: its best graph, and the
    measures of that graph against the truth."""
    space, mask, layers = where
    loss = criterion_loss(criterion, scorer, space, prior)
    reference = reference_search(config, index, space, mask, layers, loss)
    return reference, selection_measures(space, loss, truth, reference)


def heavy_first(indices):
    return sorted(indices, key=lambda index: -bodies_of(index))


def run_selection(config, workers, say=None):
    tasks = heavy_first(config.collection.indices())
    results = run_tasks(partial(selection_task, config), tasks, workers, say)
    results.sort(key=lambda result: result.task)
    return stack(results), {
        "failures": failure_records(results),
        "refusals": failure_records(results, "refusals"),
    }


# ---------------------------------------------------------------- part prior


def type_counts(system):
    """True and candidate edges of mask "all" by (layer of the parent,
    layer of the child)."""
    layers = system.layers
    parents, children = np.nonzero(system.admissible(ALL))
    candidates = np.zeros((LAYER_COUNT, LAYER_COUNT))
    present = np.zeros((LAYER_COUNT, LAYER_COUNT))
    np.add.at(candidates, (layers[parents], layers[children]), 1.0)
    np.add.at(
        present,
        (layers[parents], layers[children]),
        system.adjacency[parents, children],
    )
    return present, candidates


def training_indices(collection, index):
    """The other fold among the systems with as many bodies."""
    return [
        other
        for other in collection.indices(bodies_of(index))
        if fold_of(other) != fold_of(index)
    ]


def type_probabilities(collection, index):
    """P(edge | type) on the training fold, with 1/2 added to the counts
    of present and of absent edges."""
    present = np.zeros((LAYER_COUNT, LAYER_COUNT))
    candidates = np.zeros((LAYER_COUNT, LAYER_COUNT))
    for other in training_indices(collection, index):
        found, possible = type_counts(lumped_system(collection, other))
        present += found
        candidates += possible
    return (present + 0.5) / (candidates + 1.0)


def edge_prior(system, space, probabilities):
    layers = system.layers
    return EdgeProbabilityPrior(
        probabilities[layers[space.edge_parents], layers[space.edge_children]]
    )


def _roles(system):
    """Role and bodies of every node, for the fine type of an edge."""
    count = system.body_count
    roles = [("position", {i}) for i in range(count)]
    roles += [("velocity", {i}) for i in range(count)]
    roles.append(("drive", {system.layout.driven}))
    for element in system.layout.elements:
        kind = "spring" if element.kind == SPRING else "damper"
        place = "coupling" if element.is_coupling else "wall"
        roles.append((f"{kind} {place}", set(element.bodies)))
    roles += [("net", {i}) for i in range(count)]
    roles += [("acceleration", {i}) for i in range(count)]
    return roles


def fine_types(system):
    """(role of parent, role of child, whether they share a body) of
    every candidate edge of mask "all", with its presence in the truth."""
    roles = _roles(system)
    parents, children = np.nonzero(system.admissible(ALL))
    return [
        (
            (roles[p][0], roles[c][0], bool(roles[p][1] & roles[c][1])),
            bool(system.adjacency[p, c]),
        )
        for p, c in zip(parents, children, strict=True)
    ]


def fine_prior_recovers(collection, index):
    """Whether the graph that a prior of the fine type alone prefers (the
    edges with probability above 1/2, no data) is the truth; a type
    unseen in training has 1/2 and counts as a miss."""
    present, total = {}, {}
    for other in training_indices(collection, index):
        for kind, edge in fine_types(lumped_system(collection, other)):
            present[kind] = present.get(kind, 0) + edge
            total[kind] = total.get(kind, 0) + 1
    for kind, edge in fine_types(lumped_system(collection, index)):
        probability = (present.get(kind, 0) + 0.5) / (total.get(kind, 0) + 1)
        if probability == 0.5 or (probability > 0.5) != edge:
            return False
    return True


@dataclass(frozen=True)
class PriorConfig:
    """Part 4: pooled scores with and without the learnt edge prior; the
    prior adds a charge per edge, so the loss stays a sum of local scores
    and ``exact`` decides as in part 2."""

    collection: Collection = field(default_factory=Collection)
    conditions: tuple = CONDITIONS
    criteria: tuple = criteria_named(
        "pooled",
        "pooled + W λ=1",
        "pooled, variance by regime",
        "pooled, variance by regime + γ=ln(m)/2",
        "pooled, variance by regime + W λ=1",
    )
    ordered: int = 1
    restarts: int = 2
    start_probability: float = 0.1
    exact: ExactRule = ExactRule()
    sources: ClassVar[tuple] = SOURCES


# Per criterion, condition and with or without the prior, of the selected
# graph: the exact minimiser where "minimum_planned" (its truth flag is
# "the truth is the only minimiser", its gap J(truth) - the minimum, never
# a search failure), else the graph of the reference search (its truth
# flag is ``selects_truth``).
PRIOR_MEASURES = ("exact", "hamming", "edges", "gap", "search_failure")
WITH_PRIOR = ("without prior", "with prior")


def prior_task(config, index):
    """Every criterion in every condition, mask "all", with and without
    the prior: the exact minimum where the rule takes it (one body: every
    DAG enumerated), else the graph of the reference search."""
    task = (index,)
    shape = (len(config.criteria), len(config.conditions), len(WITH_PRIOR))
    planned = planned_minima(config, index, (ALL,))[:, 0]
    values = base_values(index, config.conditions)
    values.update(
        failed=np.zeros(shape, dtype=bool),
        skipped=np.zeros(shape, dtype=bool),
        minimum_planned=np.broadcast_to(planned[:, None, None], shape).copy(),
        **{name: np.full(shape, np.nan) for name in PRIOR_MEASURES},
        probabilities=np.full((LAYER_COUNT, LAYER_COUNT), np.nan),
        # 1 or 0 once the system is built; a placeholder of False would
        # read as a miss.
        fine_prior_recovers=np.nan,
    )
    built, cause = attempt(
        condition_datasets, config.collection, index, config.conditions
    )
    if cause is not None:
        return failed_dataset(task, values, cause)
    system, datasets = built
    probabilities = type_probabilities(config.collection, index)
    values["probabilities"][:] = probabilities
    values["fine_prior_recovers"] = float(
        fine_prior_recovers(config.collection, index)
    )
    space = mask_space(system, ALL)
    prior = edge_prior(system, space, probabilities)
    truth = space.mask(system.adjacency)
    failures, refusals = [], []
    for k, condition in enumerate(config.conditions):
        dataset = datasets[condition.name]
        values["digest"][k] = dataset_digest(dataset)
        scorers = _scorers(
            dataset, config.criteria, config.collection.seed, index
        )
        tables = _Tables(config, index, dataset, system)
        for c, criterion in enumerate(config.criteria):
            scorer, refusal = scorers[criterion.options]
            for p, used in enumerate((None, prior)):
                variant = (
                    f"{criterion.name} | {condition.name} | {WITH_PRIOR[p]}"
                )
                if refusal is not None:
                    values["skipped"][c, k, p] = True
                    refusals.append(Failure(task, variant, refusal))
                    continue
                if not planned[c]:
                    found, cause = attempt(
                        _selection_variant,
                        config,
                        index,
                        criterion,
                        scorer,
                        (space, ALL, system.layers),
                        truth,
                        used,
                    )
                    found = None if found is None else found[1]
                elif system.body_count == 1:
                    found, cause = attempt(
                        _enumerated_with_prior, criterion, scorer, used, truth
                    )
                else:
                    found, cause = _minimum(
                        tables, criterion, scorer, space, truth, used
                    )
                    if found is not None:
                        found = _prior_measures(index, variant, found)
                if cause is not None:
                    values["failed"][c, k, p] = True
                    failures.append(Failure(task, variant, cause))
                    continue
                for name in PRIOR_MEASURES:
                    values[name][c, k, p] = found[name]
    return TaskResult(task, values, failures, refusals)


def _prior_measures(index, variant, outcome):
    """PRIOR_MEASURES of an exact outcome: the selected graph is the truth
    when it is the only minimiser, as for one body."""
    settled = against_minimum(index, variant, outcome)
    return {
        "exact": outcome["unique"],
        "hamming": outcome["hamming"],
        "edges": outcome["edges"],
        "gap": settled["gap"],
        "search_failure": 0.0,
    }


def enumerated_losses(criterion, scorer, dags, prior=None):
    """J of every DAG of ``dags`` plus -ln p(G) of the prior, its constant
    included: J as ``criterion_loss`` gives it, on which a tie is decided
    relative to |J|, as for the exact minimum of more bodies."""
    _, losses = exact_losses(criterion, scorer, dags)
    if prior is not None:
        odds, constant = prior_odds(prior)
        losses = losses + dags @ odds + constant
    return losses


def enumerated_measures(losses, dags, truth, space):
    """PRIOR_MEASURES from the loss of every DAG: the selected graph is
    the truth when it is the only minimiser."""
    row = int(dag_rows(dags, truth)[0])
    best = minimisers(losses)
    chosen = dags[best]
    hamming = np.mean(
        [structure_scores(space, graph, truth)["hamming"] for graph in chosen]
    )
    return {
        "exact": float(best[row] and best.sum() == 1),
        "hamming": float(hamming),
        "edges": float(chosen.sum(axis=1).mean()),
        "gap": float(losses[row] - losses.min()),
        "search_failure": 0.0,
    }


def _enumerated_with_prior(criterion, scorer, prior, truth):
    """The minimisers of J (+ the prior) over every DAG of the scorer's
    space."""
    dags = enumerated_dags(scorer.space)
    losses = enumerated_losses(criterion, scorer, dags, prior)
    return enumerated_measures(losses, dags, truth, scorer.space)


def run_prior(config, workers, say=None):
    tasks = heavy_first(config.collection.indices())
    results = run_tasks(partial(prior_task, config), tasks, workers, say)
    results.sort(key=lambda result: result.task)
    return stack(results), {
        "failures": failure_records(results),
        "refusals": failure_records(results, "refusals"),
    }
