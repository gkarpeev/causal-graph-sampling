"""Established causal discovery methods on the datasets of the experiments.

Each method runs through a maintained public implementation, imported
inside the function that calls it, so that ``dagselect`` imports without
these packages:

* PC with the Fisher z test (Spirtes, Glymour and Scheines 2000), from
  ``causal-learn``;
* GES with the Gaussian BIC score (Chickering 2002), from ``ges``;
* GIES with the interventional Gaussian BIC score (Hauser and Bühlmann
  2012), from ``gies``;
* IGSP (Wang et al. 2017) and UT-IGSP (Squires, Wang and Uhler 2020),
  from ``graphical_model_learning`` with the tests of
  ``conditional_independence``;
* GnIES (Gamella, Taeb, Heinze-Deml and Bühlmann 2022), from ``gnies``,
  as published, choosing the set of intervened variables, and with every
  variable declared intervened, where only its search over graphs runs;
* linear NOTEARS (Zheng et al. 2018), the authors' reference code
  ``notears.linear.notears_linear``.

Graphs follow ``graphs``: ``A[j, i]`` is True for the edge j -> i. A
partially directed graph (PDAG) holds an undirected edge j - i as the pair
A[j, i] = A[i, j] = True.

Equivalence classes. A family of target sets, one per regime with the
empty set of regime 0 first, defines which DAGs no data of these regimes
can tell apart (Hauser and Bühlmann 2012, Theorem 10); the empty family
``((),)`` gives Markov equivalence. ``essential_graph`` is the union of
the DAGs of a class: an edge is directed when it has this direction in
every member. Each method is judged in its own notion of equivalence
(``Method.notion``):

* ``MARKOV`` for methods that see the rows without their regimes;
* ``REGIME_TARGETS``, one target set per regime, for GIES and IGSP, which
  are given the targets, and for UT-IGSP, which estimates them;
* ``VARIABLE_TARGETS`` for GnIES: the DAGs with the same skeleton, the
  same v-structures and the same parents of every intervened variable
  (Gamella et al. 2022, Definition 3.1), which is the family of the
  single-variable sets; with every variable declared intervened, the
  class is one DAG.

Measures (``MEASURES``) of one output against the true DAG:
``exact``, the answer of the method (the class it stands for under its
own notion and targets; for NOTEARS, which has no notion of equivalence,
its DAG) has no undirected edge and equals the truth, the one rule of
exact recovery for every method; ``answer_hamming``, the structural
Hamming distance between that answer and the truth, 0 exactly when
``exact``; ``exact_representative``, the returned graph as it is has no
undirected edge and equals the truth, which differs from ``exact`` only
for a method that returns one DAG of a larger class (IGSP, UT-IGSP);
``valid``, the returned graph is the essential graph of some DAG, so that
it stands for a class at all (PC can return a graph that is not);
``in_class``, the truth belongs to the returned class, the class being
defined by the targets the method used (given or estimated);
``class_match``, the returned class equals the class of the truth under
the true targets (the two agree unless the method estimates the targets
or declares targets of its own);
``class_hamming``, the structural Hamming distance between the essential
graphs of these two classes, zero exactly when they match; ``dag_hamming``
between DAGs, for methods that return a DAG; precision and recall of the
skeleton, and of the directed edges of the answer, an edge undirected in
the answer counting as no direction whichever member of the class was
returned; and, for methods that estimate the targets, precision and
recall of the set of intervened variables.

Experiment. ``BaselinesConfig`` names datasets exactly as experiments 1
and 3 build them (``experiment.build_dataset`` with the same seed, family
and conditions); ``baselines_task`` runs every baseline that is entitled
to the data of one dataset and stores its graph and measures. A method
that raises or exceeds the time limit is counted with the cause; a view
of the data that a method is not entitled to is skipped with the reason.
``baselines_families`` runs the same baselines on the datasets of other
families through ``run_columns``.
"""

import json
import random
import signal
import time
from contextlib import contextmanager
from dataclasses import dataclass, replace
from functools import partial
from importlib import metadata
from itertools import product
from typing import ClassVar

import numpy as np

from .data import UNKNOWN
from .experiment import (
    STRUCTURE,
    Failure,
    TaskResult,
    attempt,
    build_dataset,
    dataset_digest,
    failure_records,
    run_tasks,
    stack,
    stream,
)
from .experiment_metrics import tied
from .graphs import (
    hamming_distance,
    is_acyclic,
    orientation_scores,
    skeleton_scores,
)
from .scm import random_scm

OBSERVATIONAL_FAMILY = ((),)
MARKOV = "Markov"
REGIME_TARGETS = "targets of each regime"
VARIABLE_TARGETS = "intervened variables"
NOTIONS = (MARKOV, REGIME_TARGETS, VARIABLE_TARGETS)

# Views of a dataset: what a method is given. A method that estimates the
# targets gets the regimes without them on every dataset, known or hidden;
# a hidden condition has the rows of the known one, so it sees the same.
REGIME_ZERO = "regime 0"
ALL_ROWS = "all rows"
REGIME_ZERO_RAW = "regime 0, raw scale"
ALL_ROWS_RAW = "all rows, raw scale"
KNOWN_TARGETS = "known targets"
TARGETS_WITHHELD = "regimes, targets withheld"
MATRIX_VIEWS = (REGIME_ZERO, ALL_ROWS, REGIME_ZERO_RAW, ALL_ROWS_RAW)
REGIME_VIEWS = (KNOWN_TARGETS, TARGETS_WITHHELD)
RAW_VIEWS = (REGIME_ZERO_RAW, ALL_ROWS_RAW)

# A purpose of ``experiment.stream`` that the experiments do not use: the
# seeds of the randomised methods of one dataset.
METHOD_STREAM = 101
# Datasets for choosing a threshold or a penalty: a seed that no
# experiment evaluates on.
TUNING_SEED = 20261230
TUNING_DATASETS = 30

MEASURES = (
    "exact",
    "exact_representative",
    "answer_hamming",
    "valid",
    "in_class",
    "class_match",
    "class_hamming",
    "dag_hamming",
    "skeleton_precision",
    "skeleton_recall",
    "orientation_precision",
    "orientation_recall",
    "target_precision",
    "target_recall",
    "targets_exact",
    "edges",
    "undirected",
    "rows",
    "seconds",
)


# ---------------------------------------------------------------------
# Equivalence classes


def target_family(targets):
    """A family of target sets as sorted tuples; the empty set of the
    observational regime must be in it, which makes the family
    conservative (every variable is unperturbed somewhere)."""
    family = tuple(
        tuple(sorted(int(node) for node in found)) for found in targets
    )
    if () not in family:
        raise ValueError("A target family needs the empty set of regime 0")
    return family


def class_family(notion, targets):
    """The target family of a notion of equivalence, given the target
    sets of the experiments (regimes 1, 2, ...), known or estimated."""
    if notion == MARKOV:
        return OBSERVATIONAL_FAMILY
    if notion == REGIME_TARGETS:
        return target_family(((),) + tuple(targets))
    if notion == VARIABLE_TARGETS:
        intervened = sorted({int(node) for found in targets for node in found})
        return target_family(((),) + tuple((node,) for node in intervened))
    raise ValueError(f"Unknown notion of equivalence {notion!r}")


def _square(graph):
    graph = np.array(graph, dtype=bool)
    if graph.ndim != 2 or graph.shape[0] != graph.shape[1]:
        raise ValueError("Expected one square adjacency matrix")
    if np.any(np.diag(graph)):
        raise ValueError("A graph here has no self-loops")
    return graph


def strongly_protected(graph, family):
    """Arrows a -> b of a PDAG that are strongly protected (Hauser and
    Bühlmann 2012, Definition 14): some target set holds exactly one of
    a and b, or the arrow is in one of four induced configurations:
    (a) c -> a -> b, c and b apart; (b) a -> b <- c, a and c apart;
    (c) a -> c -> b; (d) a - c1 -> b, a - c2 -> b, c1 and c2 apart."""
    graph = _square(graph)
    count = len(graph)
    arrow = graph & ~graph.T
    line = graph & graph.T
    apart = ~(graph | graph.T) & ~np.eye(count, dtype=bool)
    arrows, gaps = arrow.astype(np.int64), apart.astype(np.int64)
    protected = (
        (arrows.T @ gaps > 0)  # (a): sum over c of [c -> a][c, b apart]
        | (gaps.T @ arrows > 0)  # (b): sum over c of [c, a apart][c -> b]
        | (arrows @ arrows > 0)  # (c): sum over c of [a -> c][c -> b]
    )
    for a, b in zip(*np.nonzero(arrow & ~protected)):
        middle = np.flatnonzero(line[a] & arrow[:, b])
        protected[a, b] = bool(apart[np.ix_(middle, middle)].any())  # (d)
    for found in family:
        inside = np.zeros(count, dtype=bool)
        inside[list(found)] = True
        protected |= inside[:, None] != inside[None, :]
    return protected & arrow


def essential_graph(dag, family=OBSERVATIONAL_FAMILY):
    """Essential graph of the class of a DAG under a target family: the
    union of the DAGs of the class. With ``((),)`` it is the CPDAG.

    Algorithm 1 of Hauser and Bühlmann (2012): every arrow that is not
    strongly protected becomes undirected, all at once, until every
    arrow left is protected.
    """
    graph = _square(dag)
    if not is_acyclic(graph):
        raise ValueError("An essential graph is defined for a DAG")
    family = target_family(family)
    if any(not 0 <= node < len(graph) for found in family for node in found):
        raise ValueError("A target is not a node of the graph")
    while True:
        arrow = graph & ~graph.T
        loose = arrow & ~strongly_protected(graph, family)
        if not loose.any():
            return graph
        graph = graph | loose.T


def undirected_part(graph):
    graph = _square(graph)
    return graph & graph.T


def directed_part(graph):
    graph = _square(graph)
    return graph & ~graph.T


def consistent_extension(graph):
    """A DAG with the adjacencies and the v-structures of a PDAG that
    keeps its arrows, or None when there is none (Dor and Tarsi 1992).

    Repeatedly take a node with no arrow out to the nodes left whose
    undirected neighbours are adjacent to all its other neighbours,
    direct its undirected edges into it and set it aside.
    """
    graph = _square(graph)
    dag = graph & ~graph.T
    left = np.ones(len(graph), dtype=bool)
    while left.any():
        among = graph & left[:, None] & left[None, :]
        found = [n for n in np.flatnonzero(left) if _removable(n, among)]
        if not found:
            return None
        node = found[0]
        dag[among[node] & among[:, node], node] = True
        left[node] = False
    return dag


def _removable(node, among):
    """No arrow leaves the node, and each undirected neighbour is adjacent
    to every other neighbour, so directing the lines into the node makes
    no new v-structure."""
    adjacent = among | among.T
    if (among[node] & ~among[:, node]).any():
        return False
    for other in np.flatnonzero(among[node] & among[:, node]):
        rest = adjacent[node].copy()
        rest[other] = False
        if (rest & ~adjacent[other]).any():
            return False
    return True


# ---------------------------------------------------------------------
# Views of a dataset


@dataclass(frozen=True)
class Source:
    """Where a dataset comes from: enough to rebuild it, to find its scale
    before standardisation and the targets that a hidden condition hides."""

    family: str
    seed: int
    index: int
    condition: object


def observational_rows(dataset):
    """Regime 0 alone: the data of a method for observational data."""
    return dataset.regimes[0].samples


def pooled_rows(dataset):
    """Every row of every regime, the regimes forgotten."""
    return np.concatenate([regime.samples for regime in dataset.regimes])


def regime_samples(dataset):
    """The samples of every regime, regime 0 first."""
    return [regime.samples for regime in dataset.regimes]


def raw_scale(dataset, source):
    """Standard deviation of every variable in regime 0 before the factory
    standardised the dataset.

    ``scm.make_dataset`` divides the rows by these deviations sd and keeps
    the noise deviations s / sd, so sd = s / kept, with s from the SCM
    that the family "random" draws from the structure stream. The rebuilt
    SCM must give the stored graph and weights back, or the factory has
    changed and this view is refused loudly.
    """
    if source.family != "random":
        raise ValueError("The raw scale is known only for the random family")
    condition = source.condition
    scm = random_scm(
        condition.nodes,
        condition.edge_probability,
        stream(source.seed, source.family, source.index, STRUCTURE),
    )
    scale = scm.noise_std / dataset.noise_std
    weights = scm.weights * scale[:, None] / scale[None, :]
    if not (
        np.array_equal(scm.adjacency, dataset.true_adjacency)
        and np.allclose(weights, dataset.true_weights, rtol=1e-12, atol=0)
    ):
        raise ValueError("The rebuilt SCM is not the SCM of the dataset")
    return scale


def true_targets(dataset, source):
    """The target set of every experiment. A hidden condition has the rows
    of the same condition with the targets shown (``experiment``), so its
    targets are read there, after checking that the rows agree."""
    if not source.condition.hidden:
        if any(regime.kind == UNKNOWN for regime in dataset.interventional):
            raise ValueError("The targets of this dataset are unknown")
        return tuple(regime.targets for regime in dataset.interventional)
    shown = build_dataset(
        source.family,
        source.seed,
        source.index,
        replace(source.condition, hidden=False),
    )
    if len(shown.regimes) != len(dataset.regimes) or not all(
        np.array_equal(known.samples, hidden.samples)
        for known, hidden in zip(shown.regimes, dataset.regimes)
    ):
        raise ValueError("The hidden condition does not have the known rows")
    return tuple(regime.targets for regime in shown.interventional)


def view_refusal(view, dataset, source):
    """Why a method may not see the dataset in this view, or ''."""
    if view not in MATRIX_VIEWS + REGIME_VIEWS:
        raise ValueError(f"Unknown view {view!r}")
    experiments = dataset.interventional
    if view in REGIME_VIEWS and not experiments:
        return "the dataset has no experiment"
    if view == KNOWN_TARGETS and any(
        regime.kind == UNKNOWN for regime in experiments
    ):
        return "the targets are hidden"
    if view in RAW_VIEWS and source.family != "random":
        return "the raw scale is known only for the random family"
    return ""


def view_input(view, dataset, source):
    """Positional inputs of a method: the matrix of rows for a matrix view,
    the samples of the regimes (and their targets when known) otherwise.

    The raw scale multiplies the standardised rows by sd: the raw rows
    minus the mean of regime 0, the same shift for every regime, which a
    method that centres its data does not see.
    """
    if view == REGIME_ZERO:
        return (observational_rows(dataset),)
    if view == ALL_ROWS:
        return (pooled_rows(dataset),)
    if view == REGIME_ZERO_RAW:
        return (observational_rows(dataset) * raw_scale(dataset, source),)
    if view == ALL_ROWS_RAW:
        return (pooled_rows(dataset) * raw_scale(dataset, source),)
    if view == KNOWN_TARGETS:
        targets = tuple(regime.targets for regime in dataset.interventional)
        return (regime_samples(dataset), targets)
    if view == TARGETS_WITHHELD:
        return (regime_samples(dataset),)
    raise ValueError(f"Unknown view {view!r}")


# ---------------------------------------------------------------------
# Conversions of the packages' outputs


def from_causallearn(endpoints):
    """causal-learn's endpoint matrix as a PDAG: ``endpoints[j, i] = 1``
    and ``endpoints[i, j] = -1`` is i -> j, -1 at both ends is i - j, and
    0 at both ends is no edge. Any other mark is an error."""
    endpoints = np.asarray(endpoints)
    tail, head = endpoints == -1, endpoints == 1
    directed = tail & head.T
    undirected = tail & tail.T
    empty = (endpoints == 0) & (endpoints.T == 0)
    off = ~np.eye(len(endpoints), dtype=bool)
    if not np.all((directed | directed.T | undirected | empty)[off]):
        raise ValueError("PC returned an edge neither directed nor undirected")
    return directed | undirected


def from_adjacency(matrix):
    """A 0/1 matrix with ``matrix[i, j] = 1`` for i -> j (both 1 for
    i - j), the format of ``ges``, ``gies`` and ``gnies``."""
    matrix = np.asarray(matrix)
    if not np.all((matrix == 0) | (matrix == 1)):
        raise ValueError("Expected a 0/1 adjacency matrix")
    return _square(matrix == 1)


def from_arcs(arcs, count):
    """A DAG of ``graphical_models`` (arcs (i, j) for i -> j)."""
    graph = np.zeros((count, count), dtype=bool)
    for parent, child in arcs:
        graph[int(parent), int(child)] = True
    if not is_acyclic(graph):
        raise ValueError("The returned graph has a cycle")
    return graph


# ---------------------------------------------------------------------
# Methods. Each returns (graph, targets): the targets are the sets of the
# experiments that define the returned class, () for Markov equivalence.


def bic_weight(rows, penalty):
    """Price of a parameter in log-likelihood units: ``penalty`` times
    ln(N)/2, the BIC price, with N the rows the score sees."""
    if not penalty > 0:
        raise ValueError("The penalty must be positive")
    return penalty * 0.5 * np.log(rows)


def run_pc(samples, alpha):
    """PC with the Fisher z test at level ``alpha``; causal-learn's
    defaults otherwise: stable skeleton, colliders from the separating
    sets with priority to existing colliders, then Meek's rules."""
    from causallearn.search.ConstraintBased.PC import pc

    found = pc(
        samples,
        alpha=alpha,
        indep_test="fisherz",
        stable=True,
        uc_rule=0,
        uc_priority=2,
        show_progress=False,
    )
    return from_causallearn(found.G.graph), ()


def run_ges(samples, penalty):
    """GES (forward, backward and turning phases, once, as ``ges.fit_bic``)
    with the Gaussian likelihood and ``penalty`` times the BIC price."""
    import ges
    from ges.scores.gauss_obs_l0_pen import GaussObsL0Pen

    score = GaussObsL0Pen(samples, lmbda=bic_weight(len(samples), penalty))
    estimate, _ = ges.fit(score)
    return from_adjacency(estimate), ()


def run_gies(regimes, targets, penalty):
    """GIES with the interventional Gaussian likelihood (each regime
    centred on its own mean) and ``penalty`` times the BIC price, ln(N)/2
    with N the rows of all regimes; forward, backward and turning phases
    repeated until none changes the graph, as ``gies.fit_bic``."""
    import gies
    from gies.scores.gauss_int_l0_pen import GaussIntL0Pen

    family = [[]] + [list(found) for found in targets]
    rows = sum(len(samples) for samples in regimes)
    score = GaussIntL0Pen(
        list(regimes), family, lmbda=bic_weight(rows, penalty)
    )
    estimate, _ = gies.fit(score)
    return from_adjacency(estimate), tuple(targets)


def run_gnies(regimes, penalty):
    """GnIES with the package defaults: greedy addition, then removal, of
    targets; data centred in each regime, so that an intervention changes
    only noise variances; the modified GES with all three phases,
    iterated; ``penalty`` times the BIC price ln(N)/2, N all rows. It is
    never given targets and returns one set of intervened variables."""
    import gnies

    rows = sum(len(samples) for samples in regimes)
    _, estimate, intervened = gnies.fit(
        list(regimes),
        lmbda=bic_weight(rows, penalty),
        known_targets=set(),
        approach="greedy",
        center=True,
    )
    return from_adjacency(estimate), (tuple(sorted(intervened)),)


def run_gnies_every(regimes, penalty):
    """GnIES with every variable declared intervened, settings otherwise
    as ``run_gnies``. ``gnies.fit`` keeps ``known_targets`` in the set
    and its greedy search adds only variables outside the set and removes
    only those outside ``known_targets``; with all of them known it has
    nothing to try, and the modified GES runs for I = every variable
    alone. The likelihood is then the library's pooled score with a noise
    variance per regime on the rows centred in each regime, up to a
    constant, at a common optimum of the inner fit of the coefficients
    and the variances (``--score-check`` of scripts/run_q1_baselines.py),
    so this variant tells the search over graphs apart from the choice of
    the intervened variables. The package's inner fit, at most 10
    alternating steps from the pooled fit by default, may stop above that
    optimum, where the library's runs several starts to convergence: the
    variant searches the package's values, not the library's."""
    import gnies

    rows = sum(len(samples) for samples in regimes)
    every = set(range(regimes[0].shape[1]))
    _, estimate, intervened = gnies.fit(
        list(regimes),
        lmbda=bic_weight(rows, penalty),
        known_targets=every,
        approach="greedy",
        center=True,
    )
    if set(intervened) != every:
        raise RuntimeError(
            f"GnIES returned the targets {sorted(intervened)}, not the "
            "declared ones"
        )
    return from_adjacency(estimate), (tuple(sorted(every)),)


def run_notears(samples, l1, threshold, cut_cycles):
    """Linear NOTEARS of the authors' code: least squares with an L1
    penalty ``l1``, augmented Lagrangian with L-BFGS-B, and every weight
    below ``threshold`` in magnitude set to zero. Its loss uses
    ``samples @ W``, so ``W[j, i]`` is the weight of j -> i, the
    convention here.

    The Lagrangian stops when its penalty reaches its cap, and a cycle
    can then outlive the threshold. As the authors' code returns it, that
    is an error; with ``cut_cycles`` the weakest edges are dropped until
    the graph is acyclic, which is raising the threshold just enough.
    """
    from notears.linear import notears_linear

    weights = notears_linear(
        samples, lambda1=l1, loss_type="l2", w_threshold=threshold
    )
    if cut_cycles:
        weights = drop_weakest_until_acyclic(weights)
    graph = _square(weights != 0)
    if not is_acyclic(graph):
        raise ValueError(f"NOTEARS left a cycle at threshold {threshold}")
    return graph, ()


def drop_weakest_until_acyclic(weights):
    """The weights with the smallest magnitudes set to zero, one at a
    time, until the graph of the rest is acyclic."""
    weights = np.array(weights, dtype=float)
    while not is_acyclic(weights != 0):
        present = np.flatnonzero(weights)
        weights.flat[present[np.argmin(np.abs(weights.flat[present]))]] = 0
    return weights


def _testers(regimes, ci_level, invariance_level):
    """Partial-correlation tests on regime 0 and Gaussian invariance tests
    of every regime against regime 0; ``ci_level=None`` is 1/n, the level
    that ``partial_correlation_test`` uses when given none."""
    from conditional_independence import (
        MemoizedCI_Tester,
        MemoizedInvarianceTester,
        gauss_invariance_suffstat,
        gauss_invariance_test,
        partial_correlation_suffstat,
        partial_correlation_test,
    )

    observational = regimes[0]
    level = 1 / len(observational) if ci_level is None else ci_level
    ci = MemoizedCI_Tester(
        partial_correlation_test,
        partial_correlation_suffstat(observational),
        alpha=level,
    )
    invariance = MemoizedInvarianceTester(
        gauss_invariance_test,
        gauss_invariance_suffstat(observational, list(regimes[1:])),
        alpha=invariance_level,
    )
    return ci, invariance


def pooled_by_targets(experiments, targets):
    """The experiments with one target set pooled into one context, in the
    order in which the target sets first appear, the rows of a context in
    the order of the regimes: (contexts, their target sets)."""
    if len(experiments) != len(targets):
        raise ValueError("Give one target set per experiment")
    groups = {}
    for samples, found in zip(experiments, targets):
        key = tuple(sorted(int(node) for node in found))
        groups.setdefault(key, []).append(samples)
    contexts = [np.concatenate(group) for group in groups.values()]
    if sum(map(len, contexts)) != sum(map(len, experiments)):
        raise ValueError("Pooling the experiments lost rows")
    return contexts, tuple(groups)


def run_igsp(regimes, targets, ci_level, invariance_level, seed):
    """IGSP with known targets and the package defaults (depth 4, five
    runs from the minimum-degree order of the thresholded partial
    correlations). The package draws from Python's ``random``, which is
    seeded here so that a run can be repeated.

    The package looks an experiment up by its target set
    (``{frozenset(interventions): setting}`` in ``igsp``), so of several
    experiments with the same targets only the last would reach the
    invariance tests. They are pooled first (``pooled_by_targets``): every
    row enters the tests, one context per distinct target set."""
    import graphical_model_learning as gml

    contexts, distinct = pooled_by_targets(regimes[1:], targets)
    ci, invariance = _testers(
        [regimes[0], *contexts], ci_level, invariance_level
    )
    settings = [dict(interventions=list(found)) for found in distinct]
    count = regimes[0].shape[1]
    random.seed(seed)
    dag = gml.igsp(settings, set(range(count)), ci, invariance)
    return from_arcs(dag.arcs, count), distinct


def run_ut_igsp(regimes, ci_level, invariance_level, seed):
    """UT-IGSP without known targets and with the package defaults (as
    ``run_igsp``); returns the DAG and the estimated target set of every
    experiment."""
    import graphical_model_learning as gml

    ci, invariance = _testers(regimes, ci_level, invariance_level)
    settings = [dict(known_interventions=[]) for _ in regimes[1:]]
    count = regimes[0].shape[1]
    random.seed(seed)
    dag, estimated = gml.unknown_target_igsp(
        settings, set(range(count)), ci, invariance
    )
    found = tuple(tuple(sorted(int(n) for n in nodes)) for nodes in estimated)
    return from_arcs(dag.arcs, count), found


@dataclass(frozen=True)
class Method:
    """A method: its function, the label in tables, the views it takes,
    its notion of equivalence, whether it returns an essential graph
    (else a DAG), whether it estimates the targets, whether it needs a
    seed, and whether its answer is the class of what it returns (else
    the returned DAG itself; see ``output_scores``)."""

    run: object
    label: str
    views: tuple
    notion: str
    returns_class: bool
    estimates_targets: bool = False
    randomised: bool = False
    answers_class: bool = True


METHODS = {
    "pc": Method(run_pc, "PC", MATRIX_VIEWS, MARKOV, True),
    "ges": Method(run_ges, "GES", MATRIX_VIEWS, MARKOV, True),
    # NOTEARS has no notion of equivalence: its least squares pick one DAG,
    # which is its answer. The Markov class of that DAG serves only the
    # measures of classes.
    "notears": Method(
        run_notears,
        "NOTEARS",
        MATRIX_VIEWS,
        MARKOV,
        False,
        answers_class=False,
    ),
    "gies": Method(run_gies, "GIES", (KNOWN_TARGETS,), REGIME_TARGETS, True),
    "igsp": Method(
        run_igsp, "IGSP", (KNOWN_TARGETS,), REGIME_TARGETS, False, False, True
    ),
    "ut-igsp": Method(
        run_ut_igsp,
        "UT-IGSP",
        (TARGETS_WITHHELD,),
        REGIME_TARGETS,
        False,
        True,
        True,
    ),
    "gnies": Method(
        run_gnies,
        "GnIES",
        (TARGETS_WITHHELD,),
        VARIABLE_TARGETS,
        True,
        True,
    ),
    # Not given the targets either: it declares all variables intervened,
    # so it estimates nothing.
    "gnies-every": Method(
        run_gnies_every,
        "GnIES, all variables declared intervened",
        (TARGETS_WITHHELD,),
        VARIABLE_TARGETS,
        True,
    ),
}


# ---------------------------------------------------------------------
# One output against the truth


@dataclass(frozen=True, eq=False)
class Output:
    """What a method returned: the graph (an essential graph or a DAG,
    see ``Method``), the target sets that define its class, the rows it
    was given and the seconds it took."""

    method: str
    graph: np.ndarray
    targets: tuple
    rows: int
    seconds: float


def _set_scores(found, true):
    """Precision and recall of a set; 1 when nothing is to be found or
    nothing was found, as for edges in ``graphs``."""
    hits = len(found & true)
    precision = hits / len(found) if found else 1.0
    recall = hits / len(true) if true else 1.0
    return precision, recall


def output_scores(output, truth, targets):
    """``MEASURES`` of an output against the true DAG; ``targets`` are
    the true target sets of the experiments.

    The answer of a method is the class it stands for: the returned
    essential graph, or the class of the returned DAG under the method's
    notion and its own targets, given or estimated (a DAG of IGSP is one
    member of its class, and which member is arbitrary); for a method
    without a notion of equivalence (NOTEARS) the returned DAG. One rule
    of exact recovery for every method: the answer has no undirected edge
    and equals the truth, so ``exact`` holds exactly when
    ``answer_hamming``, the distance of the answer to the true DAG, is 0.
    The precision and recall of the directed edges are those of the
    answer too: an edge that is undirected in the class has no direction,
    whichever member the method returned.

    The other measures read what their names say. The returned graph as
    it is: ``exact_representative``, which credits a representative that
    happens to be the truth, and ``dag_hamming``. The returned class,
    which for NOTEARS is the Markov class of its DAG: ``valid``,
    ``in_class``, ``class_match``, ``class_hamming`` and ``undirected``.
    The skeleton and ``edges`` are the same for the returned graph and the
    answer, since a class and each of its members share one skeleton."""
    method = METHODS[output.method]
    graph, truth = _square(output.graph), _square(truth)
    own = class_family(method.notion, output.targets)
    true = class_family(method.notion, targets)
    returned = graph if method.returns_class else essential_graph(graph, own)
    answer = returned if method.answers_class else graph
    reference = essential_graph(truth, true)
    member = consistent_extension(returned)
    skeleton = skeleton_scores(graph, truth)
    orientation = orientation_scores(directed_part(answer), truth)
    scores = {
        "exact": not undirected_part(answer).any()
        and np.array_equal(answer, truth),
        "exact_representative": not undirected_part(graph).any()
        and np.array_equal(graph, truth),
        "answer_hamming": hamming_distance(answer, truth),
        "valid": member is not None
        and np.array_equal(essential_graph(member, own), returned),
        "in_class": np.array_equal(essential_graph(truth, own), returned),
        "class_match": np.array_equal(returned, reference),
        "class_hamming": hamming_distance(returned, reference),
        "dag_hamming": np.nan
        if method.returns_class
        else hamming_distance(graph, truth),
        "skeleton_precision": skeleton[0],
        "skeleton_recall": skeleton[1],
        "orientation_precision": orientation[0],
        "orientation_recall": orientation[1],
        "target_precision": np.nan,
        "target_recall": np.nan,
        "targets_exact": np.nan,
        "edges": np.triu(graph | graph.T, 1).sum(),
        "undirected": np.triu(undirected_part(returned), 1).sum(),
        "rows": output.rows,
        "seconds": output.seconds,
    }
    if method.estimates_targets:
        found = {node for nodes in output.targets for node in nodes}
        actual = {node for nodes in targets for node in nodes}
        precision, recall = _set_scores(found, actual)
        scores.update(
            target_precision=precision,
            target_recall=recall,
            targets_exact=found == actual,
        )
    return {name: float(scores[name]) for name in MEASURES}


# ---------------------------------------------------------------------
# Running a baseline


@contextmanager
def time_limit(seconds):
    """Raise ``TimeoutError`` in this thread after ``seconds`` of wall
    time. Needs the main thread, which is where a task runs, both in this
    process and in a worker of ``experiment.run_tasks``.

    A package may catch every exception and go on; the block then ends
    without the error, and the result, computed past the limit, is
    refused here all the same.
    """
    expired = []

    def expire(signum, frame):
        expired.append(signum)
        raise TimeoutError(f"no result within {seconds:g} s")

    previous = signal.signal(signal.SIGALRM, expire)
    signal.setitimer(signal.ITIMER_REAL, seconds)
    try:
        yield
    finally:
        signal.setitimer(signal.ITIMER_REAL, 0)
        signal.signal(signal.SIGALRM, previous)
    if expired:
        raise TimeoutError(
            f"no result within {seconds:g} s; the method caught the alarm"
        )


# Where the settings of a baseline come from.
GRID_POINT = "grid point"
DEFAULT = "default"
TUNED = "tuned"
DEFAULT_IS_TUNED = "default = tuned"
DECLARED = "declared in advance"
ROLES = (GRID_POINT, DEFAULT, TUNED, DEFAULT_IS_TUNED, DECLARED)


@dataclass(frozen=True)
class Baseline:
    """A method on one view of the data with its settings, given as
    (name, value) pairs, and their ``role``: a point of a tuning grid,
    the published default, the setting chosen on the tuning datasets,
    the default when tuning chose it, or a second setting fixed before
    any result was seen."""

    name: str
    method: str
    view: str
    settings: tuple
    role: str

    def __post_init__(self):
        if self.method not in METHODS:
            raise ValueError(f"Unknown method {self.method!r}")
        if self.view not in METHODS[self.method].views:
            raise ValueError(f"{self.method} does not take the {self.view}")
        if self.role not in ROLES:
            raise ValueError(f"Unknown role {self.role!r}")


def run_baseline(baseline, dataset, source, seed, limit):
    """The ``Output`` of one baseline on one dataset."""
    method = METHODS[baseline.method]
    inputs = view_input(baseline.view, dataset, source)
    if baseline.view in MATRIX_VIEWS:
        rows = len(inputs[0])
    else:
        rows = sum(len(samples) for samples in inputs[0])
    settings = dict(baseline.settings)
    if method.randomised:
        settings["seed"] = seed
    with time_limit(limit):
        start = time.perf_counter()
        graph, targets = method.run(*inputs, **settings)
        seconds = time.perf_counter() - start
    return Output(baseline.method, graph, targets, rows, seconds)


# ---------------------------------------------------------------------
# Settings: defaults, grids for tuning and the baselines of a run

DEFAULTS = {
    "pc": (("alpha", 0.05),),
    "ges": (("penalty", 1.0),),
    "notears": (("l1", 0.1), ("threshold", 0.3), ("cut_cycles", False)),
    "gies": (("penalty", 1.0),),
    "igsp": (("ci_level", None), ("invariance_level", 0.05)),
    "ut-igsp": (("ci_level", None), ("invariance_level", 0.05)),
    "gnies": (("penalty", 1.0),),
    "gnies-every": (("penalty", 1.0),),
}
# The second setting of every method with a BIC price where nothing is
# tuned: the paper's criteria are also run with the price doubled.
DOUBLED_BIC = (("penalty", 2.0),)
LEVELS = (1e-5, 1e-4, 1e-3, 1e-2, 0.05)
PENALTIES = (0.25, 0.5, 1.0, 2.0, 4.0)
GRIDS = {
    "pc": {"alpha": (0.001, 0.01, 0.05, 0.1, 0.2)},
    "ges": {"penalty": PENALTIES},
    "notears": {
        "l1": (0.01, 0.03, 0.1, 0.3),
        "threshold": (0.1, 0.2, 0.3, 0.4, 0.5),
        "cut_cycles": (False, True),
    },
    "gies": {"penalty": PENALTIES},
    "igsp": {"ci_level": (None,) + LEVELS, "invariance_level": LEVELS},
    "ut-igsp": {"ci_level": (None,) + LEVELS, "invariance_level": LEVELS},
    "gnies": {"penalty": PENALTIES},
}
# The method and view of every baseline that is tuned.
TUNED_VIEWS = (
    ("pc", REGIME_ZERO),
    ("pc", ALL_ROWS),
    ("ges", REGIME_ZERO),
    ("ges", ALL_ROWS),
    ("notears", REGIME_ZERO),
    ("notears", ALL_ROWS),
    ("gies", KNOWN_TARGETS),
    ("igsp", KNOWN_TARGETS),
    ("ut-igsp", TARGETS_WITHHELD),
    ("gnies", TARGETS_WITHHELD),
)
# Never tuned, run as ``untuned_baselines``. NOTEARS on the raw scale only
# shows what standardising does. GnIES with every variable declared
# intervened is there to tell the search of GnIES over graphs from its
# choice of the intervened variables, at the same prices; a price tuned
# for it alone would blur the comparison.
FIXED_VIEWS = (
    ("notears", REGIME_ZERO_RAW),
    ("notears", ALL_ROWS_RAW),
    ("gnies-every", TARGETS_WITHHELD),
)
# Every method in the views of data on which nothing is tuned, such as
# the real data of family IV: the views that the random family evaluates
# (``TUNED_VIEWS`` and ``FIXED_VIEWS``) but the raw scale, which is known
# only for the random family, so that a method is compared on the same
# views in every family.
UNTUNED_VIEWS = (
    ("pc", REGIME_ZERO),
    ("pc", ALL_ROWS),
    ("ges", REGIME_ZERO),
    ("ges", ALL_ROWS),
    ("notears", REGIME_ZERO),
    ("notears", ALL_ROWS),
    ("gies", KNOWN_TARGETS),
    ("igsp", KNOWN_TARGETS),
    ("ut-igsp", TARGETS_WITHHELD),
    ("gnies", TARGETS_WITHHELD),
    ("gnies-every", TARGETS_WITHHELD),
)


def describe(method, settings):
    """The settings as they read in a table."""
    values = dict(settings)
    if method == "pc":
        return f"α={values['alpha']:g}"
    if "penalty" in values:
        penalty = values["penalty"]
        return "BIC" if penalty == 1 else f"{penalty:g}×BIC"
    if method == "notears":
        cut = ", cycles cut" if values["cut_cycles"] else ""
        return f"λ1={values['l1']:g}, w={values['threshold']:g}{cut}"
    level = values["ci_level"]
    shown = "1/n" if level is None else f"{level:g}"
    return f"α={shown}, α_inv={values['invariance_level']:g}"


def baseline(method, view, settings, role):
    """A ``Baseline`` named after its method, view, settings and role."""
    name = f"{METHODS[method].label}, {view}, {describe(method, settings)}"
    if role != GRID_POINT:
        name += f" ({role})"
    return Baseline(name, method, view, tuple(settings), role)


def grid_baselines():
    """Every point of the grid of every tuned method and view."""
    found = []
    for method, view in TUNED_VIEWS:
        grid = GRIDS[method]
        for values in product(*grid.values()):
            settings = tuple(zip(grid, values))
            found.append(baseline(method, view, settings, GRID_POINT))
    return tuple(found)


def evaluated_baselines(chosen):
    """The default and the tuned settings of every tuned method and view,
    one baseline when they coincide, then the fixed ones; ``chosen`` maps
    (method, view) to the tuned settings."""
    found = []
    for method, view in TUNED_VIEWS:
        default = DEFAULTS[method]
        tuned = tuple(tuple(pair) for pair in chosen[method, view])
        if tuned == default:
            found.append(baseline(method, view, default, DEFAULT_IS_TUNED))
        else:
            found.append(baseline(method, view, default, DEFAULT))
            found.append(baseline(method, view, tuned, TUNED))
    return tuple(found) + untuned_baselines(FIXED_VIEWS)


def bic_priced(method):
    """Whether the setting of ``method`` is a multiple of the BIC price."""
    return "penalty" in dict(DEFAULTS[method])


def untuned_baselines(views):
    """Every (method, view) of ``views`` with the published default and,
    for a method with a BIC price, also with ``DOUBLED_BIC``, declared in
    advance."""
    found = []
    for method, view in views:
        found.append(baseline(method, view, DEFAULTS[method], DEFAULT))
        if bic_priced(method):
            found.append(baseline(method, view, DOUBLED_BIC, DECLARED))
    return tuple(found)


# ---------------------------------------------------------------------
# A part of the experiment

# Distributions whose code the methods run.
PACKAGES = (
    "causal-learn",
    "ges",
    "gies",
    "gnies",
    "graphical-model-learning",
    "conditional-independence",
    "graphical-models",
    "notears",
)


def package_versions():
    """(distribution, version) of every package in ``PACKAGES``; one
    installed from a repository carries its commit."""
    found = []
    for name in PACKAGES:
        distribution = metadata.distribution(name)
        version = distribution.version
        origin = json.loads(distribution.read_text("direct_url.json") or "{}")
        commit = origin.get("vcs_info", {}).get("commit_id")
        found.append((name, f"{version} @ {commit}" if commit else version))
    return tuple(found)


@dataclass(frozen=True)
class BaselinesConfig:
    """The baselines on ``datasets`` datasets of every condition, built by
    the experiment layer from ``seed`` and ``family`` as experiments 1 and
    3 build theirs. ``packages`` records the versions of the methods'
    packages, so that the fingerprint changes with them; ``time_limit`` is
    in seconds per method and dataset. ``sources`` is the import closure
    of this module, which the fingerprint hashes."""

    seed: int
    conditions: tuple
    baselines: tuple
    datasets: int
    family: str = "random"
    packages: tuple = ()
    time_limit: float = 600.0
    sources: ClassVar[tuple] = (
        "dagselect/baselines.py",
        "dagselect/data.py",
        "dagselect/experiment.py",
        "dagselect/experiment_metrics.py",
        "dagselect/graphs.py",
        "dagselect/scm.py",
    )

    def __post_init__(self):
        if len({condition.nodes for condition in self.conditions}) != 1:
            raise ValueError("The conditions of a part share the node count")
        names = [item.name for item in self.baselines]
        if len(set(names)) != len(names):
            raise ValueError("Baselines need distinct names")


def _layout(config):
    """Arrays of one task, "missing" until computed. A dataset of n nodes
    has at most n + 1 regimes in the random family."""
    nodes = config.conditions[0].nodes
    count = len(config.baselines)
    return {
        "condition": -1,
        "index": -1,
        "digest": "",
        "true_adjacency": np.zeros((nodes, nodes), dtype=bool),
        "true_targets": np.zeros((nodes + 1, nodes), dtype=bool),
        "failed": np.zeros(count, dtype=bool),
        "skipped": np.zeros(count, dtype=bool),
        "measures": np.full((count, len(MEASURES)), np.nan),
        "graphs": np.zeros((count, nodes, nodes), dtype=bool),
        "targets": np.zeros((count, nodes), dtype=bool),
    }


def _scored(item, dataset, source, seed, limit, targets):
    output = run_baseline(item, dataset, source, seed, limit)
    return output, output_scores(output, dataset.true_adjacency, targets)


def run_columns(
    task, baselines, dataset, source, seeds, limit, targets, values
):
    """Every baseline of ``baselines`` on the dataset of ``task``, one
    column each of the task's arrays ``values`` (``seeds`` holds a seed
    per column, ``targets`` the true target sets); (failures, refusals)
    with their causes. A dataset with fewer nodes than the arrays fills
    their first rows and columns."""
    count = dataset.node_count
    failures, refusals = [], []
    for column, item in enumerate(baselines):
        refusal = view_refusal(item.view, dataset, source)
        if refusal:
            values["skipped"][column] = True
            refusals.append(Failure(task, item.name, refusal))
            continue
        found, cause = attempt(
            _scored, item, dataset, source, int(seeds[column]), limit, targets
        )
        if cause is not None:
            values["failed"][column] = True
            failures.append(Failure(task, item.name, cause))
            continue
        output, scores = found
        values["measures"][column] = [scores[name] for name in MEASURES]
        values["graphs"][column, :count, :count] = output.graph
        for nodes in output.targets:
            values["targets"][column, list(nodes)] = True
    return failures, refusals


def baselines_task(config, task):
    """Every baseline on one dataset: task = (condition, index)."""
    number, index = task
    condition = config.conditions[number]
    values = _layout(config)
    values.update(condition=number, index=index)
    source = Source(config.family, config.seed, index, condition)
    dataset, cause = attempt(
        build_dataset, config.family, config.seed, index, condition
    )
    targets = None
    if cause is None:
        targets, cause = attempt(true_targets, dataset, source)
    if cause is not None:
        values["failed"][:] = True
        return TaskResult(task, values, [Failure(task, "dataset", cause)])
    if len(dataset.regimes) > len(values["true_targets"]):
        raise ValueError("The dataset has more regimes than the layout")
    values["digest"] = dataset_digest(dataset)
    values["true_adjacency"][:] = dataset.true_adjacency
    for row, found in enumerate(targets, start=1):
        values["true_targets"][row, list(found)] = True
    # All seeds drawn at once, one per column: the seed of a baseline
    # depends on the dataset and its column, not on what ran or failed.
    seeds = stream(config.seed, config.family, index, METHOD_STREAM).integers(
        2**32, size=len(config.baselines)
    )
    failures, refusals = run_columns(
        task,
        config.baselines,
        dataset,
        source,
        seeds,
        config.time_limit,
        targets,
        values,
    )
    return TaskResult(task, values, failures, refusals)


def baselines_tasks(config):
    return [
        (number, index)
        for number in range(len(config.conditions))
        for index in range(config.datasets)
    ]


def run_baselines(config, workers, say=None):
    """All tasks of one part; (arrays, record) for ``experiment.run_part``."""
    results = run_tasks(
        partial(baselines_task, config), baselines_tasks(config), workers, say
    )
    return stack(results), {
        "failures": failure_records(results),
        "refusals": failure_records(results, "refusals"),
    }


# ---------------------------------------------------------------------
# Choosing the tuned settings


def best_setting(shares, distances, settings, default, *, ran):
    """The one rule by which a setting is tuned, for every established
    method and for the price of an edge of the paper's criteria.

    A setting is eligible when the method ran under it on at least one
    tuning dataset (``ran``, one flag per setting). A setting that failed
    on every dataset has no result to be chosen on: counted as misses at
    the largest distance it would tie with a setting that ran and missed
    as badly, and as the default it would win that tie. Among the eligible
    settings: the largest share of exact recoveries, then the smallest
    mean structural distance of the answer to the truth, then ``default``,
    then the first in ``settings``. Shares and distances are means over
    the same tuning datasets, one per setting, a failure counted as a miss
    at the largest distance; values within rounding of each other tie.
    With no eligible setting there is nothing to choose, an error (the
    callers raise it first, naming the method and the tuning part)."""
    shares = np.asarray(shares, dtype=float)
    distances = np.asarray(distances, dtype=float)
    ran = np.asarray(ran)
    settings = tuple(settings)
    if shares.shape != (len(settings),) or distances.shape != shares.shape:
        raise ValueError("Give one share and one distance per setting")
    if ran.shape != shares.shape or ran.dtype != bool:
        raise ValueError("Give one flag per setting: did the method run")
    if not (np.all(np.isfinite(shares)) and np.all(np.isfinite(distances))):
        raise ValueError("A share or a distance is missing")
    if default not in settings:
        raise ValueError(f"The default {default!r} is not on the grid")
    if not ran.any():
        raise ValueError("No setting ran on a tuning dataset")
    best = ran & tied(shares, shares[ran].max())
    best &= tied(distances, distances[best].min())
    if best[settings.index(default)]:
        return default
    return settings[int(np.flatnonzero(best)[0])]


def tuning_summary(arrays, config):
    """For every grid point, over the tuning datasets that its view is
    entitled to: the share of ``exact`` and the mean ``answer_hamming``,
    the measures of the headline comparison. A failure counts as a miss
    at the largest distance, n(n - 1) / 2, so that a setting cannot gain
    by failing."""
    nodes = config.conditions[0].nodes
    worst = nodes * (nodes - 1) / 2
    exact = arrays["measures"][..., MEASURES.index("exact")]
    distance = arrays["measures"][..., MEASURES.index("answer_hamming")]
    summary = []
    for column, item in enumerate(config.baselines):
        rows = np.flatnonzero(~arrays["skipped"][:, column])
        if not len(rows):
            raise ValueError(f"{item.name} ran on no tuning dataset")
        failed = arrays["failed"][rows, column]
        summary.append(
            {
                "name": item.name,
                "method": item.method,
                "view": item.view,
                "settings": item.settings,
                "datasets": len(rows),
                "failures": int(failed.sum()),
                "exact": float(
                    np.where(failed, 0.0, exact[rows, column]).mean()
                ),
                "answer_hamming": float(
                    np.where(failed, worst, distance[rows, column]).mean()
                ),
            }
        )
    return summary


def choose_settings(summary, part):
    """For every tuned (method, view), the settings that ``best_setting``
    takes from the ``tuning_summary`` of the tuning part named ``part``,
    among the settings under which the method ran on a tuning dataset.
    A method that failed on every dataset at every setting has no tuned
    setting, and falling back to the default would label the default as
    tuned: that is an error."""
    chosen = {}
    for method, view in TUNED_VIEWS:
        points = [
            point
            for point in summary
            if (point["method"], point["view"]) == (method, view)
        ]
        if not points:
            raise ValueError(f"No tuning record of {method} on the {view}")
        ran = [point["failures"] < point["datasets"] for point in points]
        if not any(ran):
            raise ValueError(
                f"{METHODS[method].label} on the {view} failed on every "
                f"dataset of the tuning part {part} at every setting"
            )
        settings = [tuple(map(tuple, point["settings"])) for point in points]
        chosen[method, view] = best_setting(
            [point["exact"] for point in points],
            [point["answer_hamming"] for point in points],
            settings,
            DEFAULTS[method],
            ran=ran,
        )
    return chosen
