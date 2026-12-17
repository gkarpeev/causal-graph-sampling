"""Experiment 1: criteria compared without search.

Five nodes have 29 281 DAGs, few enough to score every one, so each
criterion is known exactly on each dataset: its minimisers, the rank of
the true graph, and pi(G) ~ exp(-J(G)) with its edge marginals. No
sampler enters, so a difference between two criteria is a difference of
the criteria alone.

A criterion is a score (``ScoreOptions``) plus a sparsity prior gamma |G|.
Two ablations ask whether the stability term is only an extra price per
edge: gamma equal to the price ln(m_i)/2 that the score already charges,
averaged over the nodes that can have parents (``mean_edge_price``,
``EDGE_PRICE``), which doubles the price; and
gamma fitted in each condition so that the minimisers have on average as
many edges as under a stability criterion (``FITTED``). The fitted gamma
needs the minimisers of all datasets of a condition, so it is found after
the tasks, from the local scores that every task stores.

Every other prior is a multiple a of that mean price gamma_0: a = 0
without a prior, a = 1 for ``EDGE_PRICE``, any a > -1 for
``SCALED_PRICE``, so that an edge costs 1 + a times what the score
charges. ``priced`` is the one place where a criterion becomes a loss
J(G) + a gamma_0 |G|, as a local table, the loss of a graph or the losses
of many; experiments 1 and 4 read their losses from there. A fitted gamma
is known only after experiment 1 has seen every dataset of a condition,
so ``priced`` refuses it.

The scores are the observational and the pooled profile likelihood and,
named "regime", the pooled likelihood with a noise variance per regime
(``ScoreOptions(noise=REGIME, data=POOLED)``), which needs no place of a
noise intervention: added noise moves only the variance of its target.

The scores fit each node with one intercept that the regimes share. A
criterion with ``OWN_SHIFT`` reads instead every regime centred by its own
mean (``criterion_dataset``), which gives each regime an intercept of its
own: the regime likelihood is then the one that GnIES maximises when every
variable is declared intervened (Gamella et al. 2022), so that the exact
minimum of that score can be set against GnIES's greedy search over the
same score. The shared intercept of the centred rows is zero, and no score
prices an intercept.

Criteria with the same options and the same rows share one scorer within
a task, and every scorer of a dataset draws its resampling weights from
the same stream, so criteria that differ only in lambda see the same
instability values.

A search or a sampler counts its work on a scorer of its own
(``fresh_score``); its priced loss is that of ``priced`` read from that
scorer (``PricedScore.on``).
"""

from dataclasses import dataclass, field, replace
from functools import partial
from typing import ClassVar

import numpy as np

from graphmh import gibbs_distribution

from .data import DO, NOISE
from .experiment import (
    COMMON_SOURCES,
    FAMILIES,
    SCORING,
    Condition,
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
from .experiment_metrics import (
    dag_rows,
    edge_prices,
    enumerated_dags,
    graph_losses,
    incoming_edges,
    local_table,
    log_mass,
    mean_structure_scores,
    minimisers,
)
from .graphs import EdgeSpace
from .scoring import (
    MAX,
    MINIBATCH,
    POOLED,
    REGIME,
    DagScorer,
    ScoreOptions,
)
from .stability import KL, KS, KS_TEST, STUDENTISED_KS, STUDENTISED_KS_TEST

# How a criterion's rows reach its scorer: as they are, every node with
# one intercept shared by the regimes, or with every regime centred by its
# own mean first, an intercept per regime.
SHARED_SHIFT = "shared"
OWN_SHIFT = "own"
SHIFTS = (SHARED_SHIFT, OWN_SHIFT)
# A mean of centred rows is zero up to rounding: at most this share of the
# largest magnitude in the regime.
CENTRED_TOLERANCE = 1e-9
NO_PRIOR = "none"
EDGE_PRICE = "edge price"
SCALED_PRICE = "scaled edge price"
FITTED = "fitted"
SPARSITIES = (NO_PRIOR, EDGE_PRICE, SCALED_PRICE, FITTED)
# Minibatches per regime for the raw Kolmogorov-Smirnov criteria: 10 rows
# per batch in a regime of 100, the base size of an interventional regime;
# the studentised ones cut batches of that many rows from every regime.
MINIBATCHES = 10
BATCH_ROWS = 10


@dataclass(frozen=True)
class Criterion:
    """A score and a sparsity prior gamma |G|: none, the score's own
    price of an edge (``EDGE_PRICE``), ``added_price`` times that price
    (``SCALED_PRICE``), or gamma fitted so that the mean edge count of
    the minimisers equals that under ``fitted_to``; ``shift`` says which
    rows the score reads (``criterion_dataset``)."""

    name: str
    options: ScoreOptions = field(default_factory=ScoreOptions)
    sparsity: str = NO_PRIOR
    fitted_to: str = ""
    added_price: float = 0.0
    shift: str = SHARED_SHIFT

    def __post_init__(self):
        if self.sparsity not in SPARSITIES:
            raise ValueError(f"{self.sparsity!r} is not one of {SPARSITIES}")
        if self.shift not in SHIFTS:
            raise ValueError(f"{self.shift!r} is not one of {SHIFTS}")
        if self.sparsity != SCALED_PRICE and self.added_price != 0:
            raise ValueError(
                f"{self.name}: only a scaled edge price takes an added price"
            )
        # At a total price of zero or below, every complete DAG would be a
        # minimiser, and under an observational score they all tie.
        if not (np.isfinite(self.added_price) and self.added_price > -1):
            raise ValueError(
                f"{self.name}: the total price of an edge, 1 + "
                f"{self.added_price} times the score's, must be positive"
            )


def centred_by_regime(dataset):
    """The dataset with the rows of every regime minus their own mean."""
    return replace(
        dataset,
        regimes=tuple(
            replace(regime, samples=regime.samples - regime.samples.mean(0))
            for regime in dataset.regimes
        ),
    )


def criterion_dataset(criterion, dataset):
    """The rows that the scorer of ``criterion`` reads: ``dataset`` as it
    is, or with every regime centred by its own mean (``OWN_SHIFT``)."""
    if criterion.shift == OWN_SHIFT:
        return centred_by_regime(dataset)
    return dataset


def _check_rows(criterion, dataset):
    """A criterion with its own shift per regime must be read from rows
    centred in every regime; the raw rows would give it the shared
    intercept and another loss."""
    if criterion.shift != OWN_SHIFT:
        return
    for number, regime in enumerate(dataset.regimes):
        samples = regime.samples
        largest = max(1.0, float(np.abs(samples).max()))
        if np.abs(samples.mean(axis=0)).max() > CENTRED_TOLERANCE * largest:
            raise ValueError(
                f"{criterion.name}: regime {number} of the scorer's rows is "
                "not centred by its own mean"
            )


def added_price(criterion):
    """a of the prior a gamma_0 |G|, gamma_0 the score's mean price of an
    edge; an error for a fitted gamma, which is no fixed multiple."""
    if criterion.sparsity == FITTED:
        raise ValueError(
            f"{criterion.name}: a fitted price is found from every dataset "
            "of a condition after the tasks of experiment 1, so it has no "
            "loss on one dataset"
        )
    if criterion.sparsity == SCALED_PRICE:
        return float(criterion.added_price)
    return 1.0 if criterion.sparsity == EDGE_PRICE else 0.0


def mean_edge_price(scorer):
    """gamma_0, the score's own price of an edge, ln(m_i)/2 of the child
    i (``edge_prices``), averaged over the nodes that have at least one
    candidate parent. A node without one can never pay for an edge, and
    counted with the price 0 it would lower the price of every other edge;
    on a space where every node can have parents this is the mean over
    every node. This is the one definition of the price of an edge."""
    open_nodes = [
        node
        for node, into in enumerate(incoming_edges(scorer.space))
        if len(into)
    ]
    if not open_nodes:
        raise ValueError("No node has a candidate parent: no edge to price")
    return float(edge_prices(scorer)[open_nodes].mean())


@dataclass(frozen=True, eq=False)
class PricedScore:
    """The loss of a criterion on the dataset of ``scorer``,
    J(G) + ``weight`` |G| with weight = a gamma_0 (``added_price``) and
    gamma_0 = ``gamma`` (``mean_edge_price``)."""

    criterion: Criterion
    scorer: DagScorer
    gamma: float
    weight: float

    def local(self, node, parents):
        """local(i, S) + weight |S|, the form ``exact.exact_minimisers``
        reads."""
        score = self.scorer.local(node, parents).total
        return score + self.weight * len(parents)

    def table(self):
        """``local`` for every node and set of its candidate parents, in
        the layout of ``experiment_metrics.local_table``."""
        table = local_table(self.scorer)
        # The column of a parent set is its code, one bit per parent.
        sizes = np.array([code.bit_count() for code in range(table.shape[1])])
        return table + self.weight * sizes

    def loss(self, mask):
        """The loss of one graph."""
        mask = np.asarray(mask, dtype=bool)
        return self.scorer.loss(mask) + self.weight * int(mask.sum())

    def losses(self, masks):
        """The loss of every graph in ``masks``. The local scores are summed
        before the price is added, the order the stored results of
        experiment 1 were computed in; a sum of ``table`` gives the same
        losses up to rounding."""
        masks = np.atleast_2d(np.asarray(masks, dtype=bool))
        table = local_table(self.scorer)
        found = graph_losses(table, self.scorer.space, masks)
        return found + self.weight * masks.sum(axis=1)

    def on(self, scorer):
        """The same loss read from ``scorer``, another scorer of the same
        dataset and options; the price found here carries over, since it
        depends on the sizes of the regimes alone."""
        if scorer.options != self.criterion.options:
            raise ValueError(
                f"{self.criterion.name}: the scorer has options "
                f"{scorer.options}"
            )
        if dataset_digest(scorer.dataset) != dataset_digest(
            self.scorer.dataset
        ):
            raise ValueError(
                f"{self.criterion.name}: the scorer reads another dataset"
            )
        return replace(self, scorer=scorer)


def priced(criterion, scorer):
    """``PricedScore`` of a criterion on the dataset its scorer reads; an
    error for a fitted gamma, for a scorer with other options and for one
    that reads rows other than ``criterion_dataset`` gives."""
    if scorer.options != criterion.options:
        raise ValueError(
            f"{criterion.name}: the scorer has options {scorer.options}"
        )
    _check_rows(criterion, scorer.dataset)
    multiple = added_price(criterion)
    gamma = mean_edge_price(scorer)
    return PricedScore(criterion, scorer, gamma, multiple * gamma)


def fresh_score(criterion, dataset, scoring):
    """The ``PricedScore`` of ``criterion`` on a new scorer of ``dataset``
    (its rows as ``criterion_dataset`` gives them) with the random
    generator ``scoring()``, for a search or a sampler whose work is what
    that scorer computes. The price needs a local score of every node,
    which is no work of the method, so it is found on a second scorer
    with the same generator."""
    seen = criterion_dataset(criterion, dataset)
    found = priced(criterion, DagScorer(seen, criterion.options, scoring()))
    return found.on(DagScorer(seen, criterion.options, scoring()))


def stable(weight, **options):
    """Options of a score with the stability term of weight lambda."""
    return ScoreOptions(stability_weight=weight, **options)


BATCHES = {"resampling": MINIBATCH, "resamples": MINIBATCHES}
# The studentised distances need batches of one size in every regime.
EQUAL_BATCHES = {"resampling": MINIBATCH, "batch_size": BATCH_ROWS}
# Shared coefficients and a noise variance per regime of the node's fit.
BY_REGIME = {"noise": REGIME, "data": POOLED}
CRITERIA = (
    Criterion("observational"),
    Criterion("observational + W λ=0.5", stable(0.5)),
    Criterion("observational + W λ=1", stable(1.0)),
    Criterion("observational + W λ=2", stable(2.0)),
    Criterion("observational + W λ=4", stable(4.0)),
    Criterion("observational + W max λ=1", stable(1.0, aggregate=MAX)),
    Criterion("observational + KS λ=1", stable(1.0, distance=KS, **BATCHES)),
    Criterion(
        "observational + KS test λ=1", stable(1.0, distance=KS_TEST, **BATCHES)
    ),
    Criterion(
        "observational + studentised KS λ=1",
        stable(1.0, distance=STUDENTISED_KS, **EQUAL_BATCHES),
    ),
    Criterion(
        "observational + studentised KS test λ=1",
        stable(1.0, distance=STUDENTISED_KS_TEST, **EQUAL_BATCHES),
    ),
    Criterion("observational + KL λ=1", stable(1.0, distance=KL)),
    Criterion("observational + γ=ln(m)/2", sparsity=EDGE_PRICE),
    Criterion(
        "observational + γ fitted",
        sparsity=FITTED,
        fitted_to="observational + W λ=1",
    ),
    Criterion("pooled", ScoreOptions(data=POOLED)),
    Criterion("pooled + W λ=1", stable(1.0, data=POOLED)),
    Criterion(
        "pooled + γ=ln(m)/2", ScoreOptions(data=POOLED), sparsity=EDGE_PRICE
    ),
    Criterion(
        "pooled + γ fitted",
        ScoreOptions(data=POOLED),
        sparsity=FITTED,
        fitted_to="pooled + W λ=1",
    ),
    Criterion("regime", ScoreOptions(**BY_REGIME)),
    Criterion("regime + W λ=1", stable(1.0, **BY_REGIME)),
    Criterion(
        "regime + γ=ln(m)/2", ScoreOptions(**BY_REGIME), sparsity=EDGE_PRICE
    ),
    Criterion(
        "regime + γ fitted",
        ScoreOptions(**BY_REGIME),
        sparsity=FITTED,
        fitted_to="regime + W λ=1",
    ),
    # The score that GnIES searches with every variable declared
    # intervened, at its BIC price of an edge and at twice it.
    Criterion("regime, own shift", ScoreOptions(**BY_REGIME), shift=OWN_SHIFT),
    Criterion(
        "regime, own shift + γ=ln(m)/2",
        ScoreOptions(**BY_REGIME),
        sparsity=EDGE_PRICE,
        shift=OWN_SHIFT,
    ),
)
# The criteria recommended without W, by whether the targets are hidden:
# the pooled score with the targets known, the regime score with them
# hidden, each with the price of an edge doubled.
PRICED = {False: "pooled + γ=ln(m)/2", True: "regime + γ=ln(m)/2"}
# One factor at a time around the base condition; the last two keep the
# base size and hide the targets from the method.
CONDITIONS = (
    Condition("base"),
    Condition("rows 100/33", "rows", observational=100, interventional=33),
    Condition("rows 1000/333", "rows", observational=1000, interventional=333),
    Condition("2 random targets", "targets", targets=2),
    Condition("1 random target", "targets", targets=1),
    Condition("α=0.5", "alpha", alpha=0.5),
    Condition("α=2", "alpha", alpha=2.0),
    Condition("do", "kind", kind=DO),
    Condition("noise, hidden targets", "hidden", kind=NOISE, hidden=True),
    Condition("do, hidden targets", "hidden", kind=DO, hidden=True),
)
SEED = 20261210


@dataclass(frozen=True)
class CriteriaConfig:
    """Experiment 1: ``datasets`` SCMs in each condition, every criterion
    on each of them. ``sources`` is what its fingerprint hashes."""

    seed: int = SEED
    family: str = "random"
    datasets: int = 200
    conditions: tuple = CONDITIONS
    criteria: tuple = CRITERIA
    sources: ClassVar[tuple] = COMMON_SOURCES + (
        "dagselect/experiment_criteria.py",
        "dagselect/scoring.py",
        "dagselect/stability.py",
    )

    @property
    def stored_rows(self):
        """One row of a stored part per task."""
        return len(criteria_tasks(self))


SUMMARY = (
    "among",
    "minimisers",
    "p_truth",
    "log_p_truth",
    "edges",
    "hamming",
)


def exact_summary(losses, dags, truth, space):
    """Measures of one criterion on one dataset from the loss of every
    DAG; ``truth`` is the row of the true graph in ``dags``.

    ``among``: the truth is a minimiser, ties counted by
    ``experiment_metrics.tied``; ``minimisers``: how many graphs share the
    minimum. The structural Hamming distance to the truth and the edge
    count are means over the minimisers. ``p_truth`` is pi of the truth,
    ``log_p_truth`` its logarithm, finite where pi underflows to 0, and
    ``edge_marginals`` are the edge marginals of pi.
    """
    best = minimisers(losses)
    chosen = dags[best]
    probabilities = gibbs_distribution(losses)
    lowest = float(np.min(losses))
    log_p_truth = -(losses[truth] - lowest) - log_mass(losses, lowest)
    distance = mean_structure_scores(space, chosen, dags[truth])["hamming"]
    return {
        "among": float(best[truth]),
        "minimisers": float(best.sum()),
        "p_truth": float(probabilities[truth]),
        "log_p_truth": float(log_p_truth),
        "edges": float(chosen.sum(axis=1).mean()),
        "hamming": distance,
        "edge_marginals": probabilities @ dags,
    }


# The stored part keeps what the tables read, each array in the smallest
# dtype that holds its values exactly; ``compact`` checks that it does.
# Flags and counts of minimisers are small integers or NaN, which float16
# holds exactly; means and probabilities need float64. The local tables
# serve only to fit gamma after the tasks and are not kept: they make up
# most of the size, and a run recomputes them in minutes.
STORED = {
    "condition": np.int8,
    "index": np.int16,
    "true_mask": np.bool_,
    "failed": np.bool_,
    "skipped": np.bool_,
    "digest": "<U16",
    "among": np.float16,
    "minimisers": np.float16,
    "p_truth": np.float64,
    "log_p_truth": np.float64,
    "edges": np.float64,
    "hamming": np.float64,
    "edge_marginals": np.float64,
}


def compact(arrays):
    """The ``STORED`` arrays of a run in their dtypes; an error if a cast
    would change a value."""
    found = {}
    for name, dtype in STORED.items():
        value = np.asarray(arrays[name])
        stored = value.astype(dtype)
        back = stored.astype(value.dtype)
        if value.dtype.kind == "f":
            same = np.array_equal(back, value, equal_nan=True)
        else:
            same = np.array_equal(back, value)
        if not same:
            raise ValueError(f"{name} does not fit {np.dtype(dtype)} exactly")
        found[name] = stored
    return found


def expanded(arrays):
    """Stored arrays as the tables read them: values in float64, and the
    two outcomes that follow from ``among`` and ``minimisers``. ``unique``:
    the truth is the only minimiser. ``random_pick``: the chance that a
    minimiser drawn at random is the truth, which is what an arg min that
    breaks ties by rounding achieves on average."""
    found = {
        name: value.astype(float) if value.dtype.kind == "f" else value
        for name, value in arrays.items()
    }
    among, count = found["among"], found["minimisers"]
    found["unique"] = np.where(
        np.isnan(among), np.nan, (among == 1) & (count == 1)
    )
    found["random_pick"] = among / count
    return found


def scorer_or_refusal(dataset, options, rng):
    """The scorer, or None and the reason when it refuses the options.

    The constructor of ``DagScorer`` checks only whether the options fit
    the design of the dataset (regime sizes against minibatches, known
    noise, interventional data); it computes nothing that could fail on
    the values. A refusal there means the criterion is not defined for
    this design, and the variant is skipped with the reason. Any error
    later, while scoring, is a failure.
    """
    try:
        return DagScorer(dataset, options, rng), None
    except ValueError as refusal:
        return None, str(refusal)


def _layout(config, condition):
    """Arrays of one task, filled with "missing" until computed; the
    local tables and the candidate edges are kept for fitting gamma."""
    space = FAMILIES[config.family].space(condition)
    count = len(config.criteria)
    width = 1 << max(len(edges) for edges in incoming_edges(space))
    nodes = space.node_count
    values = {
        "condition": -1,
        "index": -1,
        "true_mask": np.zeros(space.size, dtype=bool),
        "admissible": np.zeros((nodes, nodes), dtype=bool),
        "failed": np.zeros(count, dtype=bool),
        "skipped": np.zeros(count, dtype=bool),
        "digest": "",
        "edge_marginals": np.full((count, space.size), np.nan),
        "local_table": np.full((count, nodes, width), np.nan),
    }
    values.update({name: np.full(count, np.nan) for name in SUMMARY})
    return values


def _scorer_parts(scorer):
    """Local table and data digest of one scorer. The scorer keeps the
    local scores, so every criterion of its options reads them from here
    on, and a score that cannot be computed fails all of them at once."""
    return local_table(scorer), dataset_digest(scorer.dataset)


def _evaluate(criterion, scorer, parts, dags, truth, digest):
    table, seen = parts
    # The part stores one digest per dataset, so a scorer that saw other
    # data must fail here rather than pass unnoticed; ``digest`` is that of
    # the criterion's rows (``criterion_dataset``).
    if seen != digest:
        raise ValueError(f"The scorer saw dataset {seen}, not {digest}")
    found = {"local_table": table}
    if criterion.sparsity == FITTED:
        return found
    losses = priced(criterion, scorer).losses(dags)
    found.update(exact_summary(losses, dags, truth, scorer.space))
    return found


def criteria_tasks(config):
    return [
        (condition, index)
        for condition in range(len(config.conditions))
        for index in range(config.datasets)
    ]


def criteria_task(config, task):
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
    values["admissible"][:] = dataset.admissible
    values["digest"] = dataset_digest(dataset)
    dags = enumerated_dags(dataset.space)
    truth = int(dag_rows(dags, dataset.true_mask)[0])
    scored, failures, refusals = {}, [], []
    for column, criterion in enumerate(config.criteria):
        key = criterion.options, criterion.shift
        if key not in scored:
            seen = criterion_dataset(criterion, dataset)
            # Every scorer of the dataset gets the same resampling weights.
            rng = stream(config.seed, config.family, index, SCORING)
            scored[key] = (
                *_scored(seen, criterion.options, rng),
                dataset_digest(seen),
            )
        scorer, parts, refusal, cause, digest = scored[key]
        if refusal is not None:
            values["skipped"][column] = True
            refusals.append(Failure(task, criterion.name, refusal))
            continue
        if cause is None:
            found, cause = attempt(
                _evaluate,
                criterion,
                scorer,
                parts,
                dags,
                truth,
                digest,
            )
        if cause is not None:
            values["failed"][column] = True
            failures.append(Failure(task, criterion.name, cause))
            continue
        for name, value in found.items():
            values[name][column] = value
    return TaskResult(task, values, failures, refusals)


def _scored(dataset, options, rng):
    """(scorer, parts, refusal, failure) of one set of options; the parts
    are there, or else the refusal or the failure."""
    scorer, refusal = scorer_or_refusal(dataset, options, rng)
    if refusal is not None:
        return None, None, refusal, None
    parts, cause = attempt(_scorer_parts, scorer)
    return scorer, parts, None, cause


def edge_profile(losses, edges, most):
    """Smallest loss among graphs with k edges, k = 0..most (inf where
    no graph has k edges)."""
    profile = np.full(most + 1, np.inf)
    np.minimum.at(profile, edges, losses)
    return profile


def _edge_counts(profiles, weight):
    return np.argmin(profiles + weight * np.arange(profiles.shape[1]), 1)


def fitted_weight(profiles, target):
    """gamma >= 0 at which the minimisers of loss + gamma |G| have on
    average the edge count closest to ``target`` (the smallest such
    gamma), and that mean.

    ``profiles[d, k]`` is the smallest loss among graphs with k edges in
    dataset d. The edge count of a minimiser falls with gamma in steps,
    at the breakpoints (L_k - L_k') / (k' - k); gamma is taken at 0, in
    the middle between two breakpoints or beyond the last, never at one,
    where two edge counts would tie. A mean that only a breakpoint
    attains is therefore never returned: with losses [1, 0] at 0 and 1
    edges and the target 0.5, gamma 0 (1 edge) and gamma 2 (no edge) are
    equally near, and the smaller, 0, is returned with the mean 1. The
    mean counts the fewest edges among the minimisers of each dataset,
    which is their mean edge count unless minimisers with other edge
    counts tie at gamma; ``fill_fitted`` records the mean as the tables
    count it.
    """
    profiles = np.asarray(profiles, dtype=float)
    counts = np.arange(profiles.shape[1])
    gaps = counts[None, :] - counts[:, None]
    with np.errstate(invalid="ignore", divide="ignore"):
        steps = (profiles[:, :, None] - profiles[:, None, :]) / gaps
    steps = np.unique(steps[np.isfinite(steps) & (steps > 0)])
    if steps.size:
        middles = (steps[:-1] + steps[1:]) / 2
        candidates = np.concatenate([[0.0], middles, [steps[-1] + 1.0]])
    else:
        candidates = np.array([0.0])
    means = np.array(
        [_edge_counts(profiles, weight).mean() for weight in candidates]
    )
    best = int(np.argmin(np.abs(means - target)))
    return float(candidates[best]), float(means[best])


def fill_fitted(config, arrays):
    """Summaries of the ``FITTED`` criteria, in place.

    In each condition gamma is fitted, on the datasets where both
    criteria have local scores, to the mean edge count of the reference
    criterion on the same datasets, and then applied to every dataset
    where the criterion has them. Returns what was fitted and the
    failures: a condition where no dataset has both cannot be fitted, and
    its datasets are marked failed.
    """
    names = [criterion.name for criterion in config.criteria]
    fitted, failures = [], []
    for column, criterion in enumerate(config.criteria):
        if criterion.sparsity != FITTED:
            continue
        reference = names.index(criterion.fitted_to)
        for number, condition in enumerate(config.conditions):
            rows = np.flatnonzero(arrays["condition"] == number)
            rows = rows[~arrays["failed"][rows, column]]
            usable = ~arrays["failed"][rows, reference]
            usable &= ~arrays["skipped"][rows, reference]
            if not usable.any():
                arrays["failed"][rows, column] = True
                cause = f"no dataset has values of {criterion.fitted_to}"
                failures += [
                    {
                        "task": [number, int(arrays["index"][row])],
                        "variant": criterion.name,
                        "cause": cause,
                    }
                    for row in rows
                ]
                continue
            target = float(arrays["edges"][rows[usable], reference].mean())
            fitted.append(
                _fill_condition(arrays, rows, rows[usable], column, target)
                | {"criterion": criterion.name, "condition": condition.name}
            )
    return fitted, failures


def _fill_condition(arrays, rows, fit, column, target):
    """gamma fitted on the rows ``fit`` and the summaries of every row of
    ``rows`` under it. The achieved mean edge count is that of the
    summaries on the rows of the fit, as the tables count it: over all
    tied minimisers."""
    space = EdgeSpace.from_admissible(arrays["admissible"][rows[0]])
    dags = enumerated_dags(space)
    edges = dags.sum(axis=1)
    losses = {
        row: graph_losses(arrays["local_table"][row, column], space, dags)
        for row in rows
    }
    profiles = [edge_profile(losses[row], edges, space.size) for row in fit]
    weight, _ = fitted_weight(profiles, target)
    for row in rows:
        truth = int(dag_rows(dags, arrays["true_mask"][row])[0])
        found = exact_summary(losses[row] + weight * edges, dags, truth, space)
        for name, value in found.items():
            arrays[name][row, column] = value
    return {
        "weight": weight,
        "target_edges": target,
        "achieved_edges": float(arrays["edges"][fit, column].mean()),
        "datasets": int(len(rows)),
        "fitted_on": int(len(fit)),
    }


def run_criteria(config, workers, say=None):
    """All tasks of experiment 1, then the fitted criteria; returns the
    arrays to store (``compact``) and the record."""
    results = run_tasks(
        partial(criteria_task, config), criteria_tasks(config), workers, say
    )
    arrays = stack(results)
    fitted, failures = fill_fitted(config, arrays)
    return compact(arrays), {
        "failures": failure_records(results) + failures,
        "refusals": failure_records(results, "refusals"),
        "fitted": fitted,
    }
