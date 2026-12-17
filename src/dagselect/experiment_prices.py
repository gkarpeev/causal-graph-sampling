"""Experiment 4: the price of an edge, with exact minima at 5, 8 and 10 nodes.

Experiment 1 found on five nodes that the stability term W acts as an
extra price per edge. Here the price is varied on its own. A criterion
is a score plus the prior a gamma_0 |G|, gamma_0 the score's own price of
an edge averaged over the nodes that can have a parent
(``experiment_criteria.mean_edge_price``), so that an edge costs c = 1 + a
times what the score charges: c = 1 is the plain score and c = 2 the
doubled price of experiment 1. Each score is also taken with W
(lambda = 1) at c = 1, with the options of experiment 1.

The regime score with every regime centred by its own mean
(``PRICED_ONLY``, "regime, own shift" of experiment 1) runs at every
multiplier but never with W, which experiment 1 does not define for it.
With every variable declared intervened GnIES searches this score, up to
a constant, wherever every regime enters the fit of every node (noise
interventions, or targets hidden); its exact minimum here is set against
GnIES's greedy search at the same prices (scripts/run_q1_baselines.py).

The minimisers are exact at every size: the dynamic programme of
``exact.exact_minimisers`` over the local scores of one scorer per dataset,
score options and rows (``experiment_criteria.criterion_dataset``). The
scorer keeps every local score it computed, so each
further price only reruns the programme. On five nodes this repeats the
enumeration of experiment 1 on purpose: on the conditions both have, the
two must agree on every dataset (``experiment_prices_tables.agreement``).
From the same local scores the distribution pi(G) ~ exp(-J(G)) over the
DAGs is exact too (``exact_posterior``, through
``experiment_exact.exact_of``): ln Z_rel, pi of the generating graph and
the probability of every candidate edge, for every criterion at every
size. They show whether pi is calibrated where the minimiser is the truth
only by chance, on the edges the data cannot orient.

Datasets: on five nodes those of experiment 1 (its seed, its conditions
with known targets and each of them with the targets hidden); on more
nodes those of experiment 3 (its seed and conditions), with noise and with
do interventions, targets known and hidden. Every scorer draws its
resampling weights from the scoring stream of the dataset's own seed, as
in the experiment the datasets come from, so W has the same values there
and here.

The multiplier c* recommended for a score is chosen on the datasets on
which the literature baselines were tuned: ``TUNING_SEED``, the
known-target condition of the size and the same rows with hidden targets,
the grid of their BIC penalty (``TUNING_MULTIPLIERS``) and their rule. The
choice reads stored arrays only and is made with the tables.

Measures of one criterion on one dataset: the number of minimisers,
counted exactly, and the number listed (all of them up to the limit of
``exact.exact_minimisers``, the first ones listed beyond it), whether the
truth is one of them, the means over the listed minimisers of the
structural Hamming distance, the edge count and the skeleton and
orientation precision and recall, the minimum, the loss of the truth,
gamma_0 and the local scores the programme read, ln Z_rel and pi of the
truth with its logarithm (pi underflows to 0 for a truth more than about
745 above the minimum). Of the first minimiser, in the order of
``graphs.all_dags``: its mask, the error of the coefficients the score
fits to it (``coefficient_error``) and the conditioning of its parent
sets (``condition_number``). The edge probabilities of pi are stored
whole.
"""

from dataclasses import dataclass, replace
from functools import partial
from typing import ClassVar

import numpy as np

from .data import DO
from .experiment import (
    COMMON_SOURCES,
    FAMILIES,
    SCORING,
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
from .experiment_criteria import (
    CRITERIA,
    NO_PRIOR,
    SCALED_PRICE,
    Criterion,
    criterion_dataset,
    priced,
    scorer_or_refusal,
)
from .experiment_exact import exact_of
from .experiment_metrics import mean_structure_scores

# Total prices of an edge, c times what the score charges.
MULTIPLIERS = (0.25, 0.5, 1.0, 1.5, 2.0, 2.5, 3.0, 4.0, 5.0, 7.0)
SCORES = ("observational", "pooled", "regime")
# Scores taken at every multiplier but not with W (module docstring).
PRICED_ONLY = ("regime, own shift",)
# The datasets and the grid on which the literature baselines were tuned:
# ``baselines.TUNING_SEED``, ``TUNING_DATASETS`` and ``PENALTIES``, the
# multipliers of their BIC penalty (a test checks that they agree).
TUNING_SEED = 20261230
TUNING_DATASETS = 30
TUNING_MULTIPLIERS = (0.25, 0.5, 1.0, 2.0, 4.0)
# The plain score: the default of the baselines' BIC.
DEFAULT_MULTIPLIER = 1.0
STRUCTURE = (
    "hamming",
    "skeleton_precision",
    "skeleton_recall",
    "orientation_precision",
    "orientation_recall",
)
MEASURES = (
    ("minimisers", "listed", "among", "edges")
    + STRUCTURE
    + (
        "minimum",
        "truth_loss",
        "gamma",
        "local_evaluations",
        "parameter_error",
        "condition_number",
        "log_relative",
        "truth_probability",
        "log_truth_probability",
    )
)


def _named(name):
    found = {criterion.name: criterion for criterion in CRITERIA}
    if name not in found:
        raise ValueError(f"Experiment 1 has no criterion {name!r}")
    return found[name]


def price_name(score, multiplier):
    return f"{score} ×{multiplier:g}"


def stability_name(score):
    return f"{score} + W λ=1"


def price_criterion(score, multiplier):
    """The score of experiment 1 named ``score``, on the rows it reads
    there, with an edge priced ``multiplier`` times what the score
    charges."""
    named = _named(score)
    return Criterion(
        price_name(score, multiplier),
        named.options,
        sparsity=SCALED_PRICE,
        added_price=multiplier - 1.0,
        shift=named.shift,
    )


@dataclass(frozen=True)
class PricesConfig:
    """Experiment 4 on graphs of one size: ``datasets`` datasets of
    ``seed`` in each condition; each of ``scores``, plain criteria of
    experiment 1, at each multiplier and, with ``stability``, with W at
    c = 1; then each of ``priced_only``, plain criteria of experiment 1
    too, at each multiplier. ``sources`` is what its fingerprint
    hashes."""

    seed: int
    conditions: tuple
    datasets: int
    family: str = "random"
    scores: tuple = SCORES
    multipliers: tuple = MULTIPLIERS
    stability: bool = True
    priced_only: tuple = PRICED_ONLY
    sources: ClassVar[tuple] = COMMON_SOURCES + (
        "dagselect/exact.py",
        "dagselect/exact_posterior.py",
        "dagselect/experiment_criteria.py",
        "dagselect/experiment_exact.py",
        "dagselect/experiment_prices.py",
        "dagselect/scoring.py",
        "dagselect/stability.py",
    )

    def __post_init__(self):
        if len({condition.nodes for condition in self.conditions}) != 1:
            raise ValueError("A part of experiment 4 has one size of graph")
        names = [condition.name for condition in self.conditions]
        if len(set(names)) != len(names):
            raise ValueError("Two conditions share a name")
        if len(set(self.multipliers)) != len(self.multipliers):
            raise ValueError("A multiplier is listed twice")
        listed = self.scores + self.priced_only
        if len(set(listed)) != len(listed):
            raise ValueError(f"A score is listed twice: {listed}")
        for score in listed:
            criterion = _named(score)
            # A price is added to the score alone: a criterion of
            # experiment 1 that has a prior or W already is no score.
            if criterion.sparsity != NO_PRIOR or (
                criterion.options.stability_weight != 0
            ):
                raise ValueError(f"{score} is not a plain score")
        for score in self.scores:
            criterion = _named(score)
            if self.stability:
                stable = _named(stability_name(score))
                if replace(stable.options, stability_weight=0.0) != (
                    criterion.options
                ):
                    raise ValueError(
                        f"{stable.name} is not {score} with the term W"
                    )
        # Building the criteria refuses a total price that is not positive
        # here, before any task.
        if not self.criteria:
            raise ValueError("Experiment 4 needs a criterion")

    @property
    def criteria(self):
        found = tuple(
            price_criterion(score, multiplier)
            for score in self.scores
            for multiplier in self.multipliers
        )
        if self.stability:
            found += tuple(
                _named(stability_name(score)) for score in self.scores
            )
        # Last, so that the columns of the other criteria keep their places.
        return found + tuple(
            price_criterion(score, multiplier)
            for score in self.priced_only
            for multiplier in self.multipliers
        )

    @property
    def stored_rows(self):
        """One row of a stored part per task."""
        return len(prices_tasks(self))


def design(condition):
    """What the datasets of a condition depend on: all but its names."""
    return replace(condition, name="", factor="")


def hidden_version(condition, named=()):
    """``condition`` with the targets hidden. Where ``named`` has a
    condition with that design, it is returned, so that a condition of an
    earlier experiment keeps its name."""
    hidden = replace(condition, hidden=True)
    for other in named:
        if design(other) == design(hidden):
            return other
    return replace(hidden, name=f"{condition.name}, hidden targets")


def hidden_pairs(conditions):
    """(known, hidden): the numbers of two conditions with the same rows,
    the targets known in the first and hidden in the second."""
    return [
        (known, hidden)
        for known, condition in enumerate(conditions)
        if not condition.hidden
        for hidden, other in enumerate(conditions)
        if design(other) == design(replace(condition, hidden=True))
    ]


def do_version(condition):
    """``condition`` with do interventions in place of added noise."""
    return replace(condition, name=f"{condition.name}, do", kind=DO)


def with_hidden(known, named=()):
    """The conditions ``known``, then each of them with hidden targets."""
    if any(condition.hidden for condition in known):
        raise ValueError("A condition with known targets hides them")
    return tuple(known) + tuple(
        hidden_version(condition, named) for condition in known
    )


def prices_config(seed, known, datasets, named=(), **settings):
    """Experiment 4 on the datasets of ``seed`` under the conditions
    ``known`` and under each of them with the targets hidden."""
    return PricesConfig(
        seed=seed,
        conditions=with_hidden(known, named),
        datasets=datasets,
        **settings,
    )


def prices_tuning_config(
    known, datasets=TUNING_DATASETS, named=(), **settings
):
    """The tuning datasets of the literature baselines for graphs of the
    size of ``known``, targets known and hidden, the multipliers of their
    grid, without W and without ``PRICED_ONLY``, whose prices are those of
    GnIES and are not chosen."""
    settings = {
        "multipliers": TUNING_MULTIPLIERS,
        "stability": False,
        "priced_only": (),
        **settings,
    }
    return prices_config(TUNING_SEED, (known,), datasets, named, **settings)


def coefficient_error(scorer, dataset, mask):
    """Root mean square difference, over the ordered pairs of distinct
    nodes, between the coefficients the score fits to the graph ``mask``
    and the generating ones, zero for an absent edge.

    The fit is the score's own, on the rows of each node's data regimes
    (``DagScorer.data_regimes``), weighted by regime under the regime
    score. The generating coefficients are ``Dataset.true_weights``, which
    ``scm.make_dataset`` gives in the units of the stored data: it
    rescales the weights of the SCM by the standard deviations of regime 0
    that it divided the data by.
    """
    if dataset.true_weights is None:
        raise ValueError("The dataset has no generating coefficients")
    count = dataset.node_count
    space = dataset.space
    fitted = np.zeros((count, count))
    weights = scorer.parts(mask).weights
    fitted[space.edge_parents, space.edge_children] = weights
    pairs = ~np.eye(count, dtype=bool)
    difference = (fitted - dataset.true_weights)[pairs]
    return float(np.sqrt(np.mean(difference**2)))


def condition_number(dataset, mask):
    """The largest condition number, over the nodes with parents in
    ``mask``, of the Gram matrix of the centred parents on regime 0: the
    covariance of the coefficient estimates is proportional to its
    inverse. Without any parent it is 1, the least any parent set has."""
    samples = dataset.regimes[0].samples
    centred = samples - samples.mean(axis=0)
    largest = 1.0
    for parents in dataset.space.parent_sets(mask):
        if parents:
            columns = centred[:, list(parents)]
            gram = columns.T @ columns
            largest = max(largest, float(np.linalg.cond(gram)))
    return largest


def exact_measures(criterion, scorer, dataset, digest):
    """The measures of the module docstring for one criterion on one
    dataset, and the first minimiser; ``digest`` is that of the rows the
    criterion reads (``experiment_criteria.criterion_dataset``)."""
    seen = dataset_digest(scorer.dataset)
    # The part stores one digest per dataset, so a scorer that saw other
    # data must fail here rather than pass unnoticed.
    if seen != digest:
        raise ValueError(f"The scorer saw dataset {seen}, not {digest}")
    score = priced(criterion, scorer)
    truth = dataset.true_mask
    # The loss of the whole graph as the scorer sums it; ``exact_of``
    # checks it against the programmes, which read local scores.
    truth_loss = score.loss(truth)
    found = exact_of(dataset.space, score.local, truth, truth_loss)
    first = found.minimisers[0]
    structure = mean_structure_scores(dataset.space, found.minimisers, truth)
    return {
        "minimisers": float(found.count),
        "listed": float(len(found.minimisers)),
        "among": float(found.truth_among),
        "edges": float(found.minimisers.sum(axis=1).mean()),
        **{name: structure[name] for name in STRUCTURE},
        "minimum": found.minimum,
        "truth_loss": truth_loss,
        "gamma": score.gamma,
        "local_evaluations": float(found.local_evaluations),
        "parameter_error": coefficient_error(scorer, dataset, first),
        "condition_number": condition_number(dataset, first),
        "log_relative": found.log_relative,
        "truth_probability": found.truth_probability,
        "log_truth_probability": found.log_truth_probability,
        "first": first,
        "edge_probabilities": found.edge_probabilities,
    }


def _layout(config, condition):
    """Arrays of one task, filled with "missing" until computed."""
    space = FAMILIES[config.family].space(condition)
    count = len(config.criteria)
    values = {
        "condition": -1,
        "index": -1,
        "digest": "",
        "true_mask": np.zeros(space.size, dtype=bool),
        "failed": np.zeros(count, dtype=bool),
        "skipped": np.zeros(count, dtype=bool),
        "first": np.zeros((count, space.size), dtype=bool),
        "edge_probabilities": np.full((count, space.size), np.nan),
    }
    values.update({name: np.full(count, np.nan) for name in MEASURES})
    return values


def prices_tasks(config):
    return [
        (condition, index)
        for condition in range(len(config.conditions))
        for index in range(config.datasets)
    ]


def prices_task(config, task):
    """Every criterion on one dataset of one condition."""
    condition_index, index = task
    condition = config.conditions[condition_index]
    values = _layout(config, condition)
    values.update(condition=condition_index, index=index)
    dataset, cause = attempt(
        build_dataset, config.family, config.seed, index, condition
    )
    if cause is not None:
        values["failed"][:] = True
        return TaskResult(task, values, [Failure(task, "dataset", cause)])
    values["true_mask"][:] = dataset.true_mask
    values["digest"] = dataset_digest(dataset)
    scorers, failures, refusals = {}, [], []
    for column, criterion in enumerate(config.criteria):
        key = criterion.options, criterion.shift
        if key not in scorers:
            seen = criterion_dataset(criterion, dataset)
            # The scoring stream of the dataset's seed, as in the
            # experiment the datasets come from.
            rng = stream(config.seed, config.family, index, SCORING)
            scorers[key] = (
                *scorer_or_refusal(seen, criterion.options, rng),
                dataset_digest(seen),
            )
        scorer, refusal, digest = scorers[key]
        if refusal is not None:
            values["skipped"][column] = True
            refusals.append(Failure(task, criterion.name, refusal))
            continue
        found, cause = attempt(
            exact_measures, criterion, scorer, dataset, digest
        )
        if cause is not None:
            values["failed"][column] = True
            failures.append(Failure(task, criterion.name, cause))
            continue
        for name, value in found.items():
            values[name][column] = value
    return TaskResult(task, values, failures, refusals)


def run_prices(config, workers, say=None):
    """All tasks of one part of experiment 4."""
    results = run_tasks(
        partial(prices_task, config), prices_tasks(config), workers, say
    )
    return stack(results), {
        "failures": failure_records(results),
        "refusals": failure_records(results, "refusals"),
    }
