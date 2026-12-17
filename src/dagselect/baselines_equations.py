"""SINDy on the equations of laboratory 4, the standard method of the field.

SINDy (Brunton, Proctor and Kutz 2016) regresses the time derivative on a
library of terms by sequentially thresholded least squares (STLSQ): fit,
set every coefficient of magnitude below the threshold to zero, refit on
the terms left, until the set of terms stops changing. It runs here as
``pysindy.optimizers.STLSQ``, the published implementation, which adds a
ridge penalty of weight ``alpha`` to every step (the original method has
none: alpha = 0) and refits the terms kept by least squares at the end.

STLSQ sees exactly what the criteria see. Every sample of the collection
with a true graph is rebuilt as ``experiment_equations_criteria`` rebuilds
it (``experiment_equations.rebuild``, which checks the available edges and
the true graph against the stored ones), and each child gets the weak-form
rows of the scorer: its target and the columns of its available terms
(``eqgraph.weakform.rows``). The answer for a child is the set of terms
with a nonzero coefficient; the graph is the union over the children.
Both parts store the digest of those rows (``rows_digest``), and the
pairing with the criteria (``paired_samples``) refuses a sample that both
parts rebuilt from different rows, a row held twice, a sample under
another base, and a sample marked as rebuilt without a digest.

A fit fails on an exception; on a warning, unless it is a notice about the
interface of a package (``INTERFACE_NOTICES``, kept, counted, in the
record of the part as a remark) or the message by which STLSQ says that
the threshold removed every term (``EVERY_TERM_REMOVED``, an answer); on
a coefficient that is not finite; and on a support that disagrees with
the refit (``stlsq_terms``). The graph of a sample fails when the fit of
one of its children fails; the remarks on the fits of the other children
are kept all the same.

The threshold is compared with the coefficients, so what it removes
depends on the scale of the columns. Two scalings (``SCALINGS``): the
columns as they are, as in the original method, which thresholds the
coefficients of the library as it is (and so does pysindy by default);
and every column of the regression scaled to unit norm, the target with
the terms, so that the threshold is a share of the target's norm in every
sample. Scaling the target by c multiplies every coefficient by c, ridge
step included, so it changes only the unit of the threshold; scaling the
terms alone (PDE-FIND, Rudy et al. 2017; ``normalize_columns`` in pysindy)
leaves the threshold in the units of the target, which differ by orders of
magnitude between samples.

Every point of ``GRID`` runs on every sample in both scalings; the
published defaults (``DEFAULT``) are a point of the grid. The tuned
setting of the samples of a model is chosen on the samples of all other
models (``leave_one_model_out``), never on its own, by the rule of every
tuned setting of the paper (``baselines.best_setting``); a model for
which no setting gave a fit on those samples has no tuned setting.
"""

import warnings
from collections import Counter
from dataclasses import dataclass, field
from functools import partial
from importlib import metadata
from itertools import product
from typing import ClassVar

import numpy as np

from eqgraph.collection import make_samples
from eqgraph.config import DEFAULT_CONFIG as LAB4

from .baselines import best_setting
from .experiment import (
    Failure,
    TaskResult,
    attempt,
    failure_records,
    run_tasks,
    stack,
)
from .experiment_equations import (
    CANDIDATES,
    COLLECTION,
    pinned,
    read_collection,
    rebuild,
    rows_digest,
)
from .experiment_equations_criteria import CriteriaConfig, base_tasks

AS_THEY_ARE = "columns as they are"
UNIT_NORM = "unit-norm columns"
SCALINGS = (AS_THEY_ARE, UNIT_NORM)
# The defaults of pysindy's STLSQ (a test reads them from the package).
DEFAULT = (("threshold", 0.1), ("alpha", 0.05))
# Thresholds 1, 2, 5 per decade around the default 0.1. Ridge weights: none,
# as in the original method, which refits by least squares, a tenth of the
# default, and the default. Weights above it were never chosen, and a grid
# from 0.005 up put every choice at its lower end: the weak-form columns of
# many samples have norms of 0.01 to 0.1, so even a small ridge weight
# outweighs their Gram matrix and shrinks every coefficient below the
# threshold when the columns are used as they are.
GRID = (
    ("threshold", (0.002, 0.005, 0.01, 0.02, 0.05, 0.1, 0.2, 0.5, 1.0, 2.0)),
    ("alpha", (0.0, 0.005, 0.05)),
)
# Distributions whose code fits the regressions: STLSQ, and the ridge and
# least-squares solvers it calls.
PACKAGES = ("pysindy", "scikit-learn")
# Warnings about the interface of a package, never about the numbers of a
# fit: they leave the fit usable and are kept as remarks.
INTERFACE_NOTICES = (
    DeprecationWarning,
    PendingDeprecationWarning,
    FutureWarning,
)
# The UserWarning by which STLSQ says that the threshold removed every term
# of a child, formatted with the threshold of the fit, word for word as
# pysindy 2.1.0 writes it (``STLSQ._reduce``). It is an answer, the empty
# set of terms, which the graph records: neither a failure nor a remark.
# Only the whole message is taken for it: one that begins alike and goes
# on to another complaint is a warning like any other.
EVERY_TERM_REMOVED = (
    "Sparsity parameter is too big ({}) and eliminated all coefficients"
)
# The chosen column of a model for which no setting of the grid gave a fit
# on a sample of the other models. Negative, so that it can never be a
# column; ``tuned`` and the tables test for it, since numpy would read it
# as the last column.
NO_SETTING = -1


def package_versions():
    """(distribution, version) of every package in ``PACKAGES``."""
    return tuple((name, metadata.version(name)) for name in PACKAGES)


def describe(settings):
    """A setting as it reads in a table."""
    values = dict(settings)
    return f"threshold {values['threshold']:g}, α {values['alpha']:g}"


# ---------------------------------------------------------------------
# The method


# What a warning means for a fit (``warning_role``).
REMARK, ANSWER, UNUSABLE = "remark", "answer", "unusable"


def warning_role(item, threshold):
    """What the warning ``item`` (a ``warnings.WarningMessage`` given while
    STLSQ was made or fitted at ``threshold``) means for the fit: a
    ``REMARK`` for a notice about the interface of a package
    (``INTERFACE_NOTICES``), the ``ANSWER`` for the whole message by which
    STLSQ says that the threshold removed every term
    (``EVERY_TERM_REMOVED``), and ``UNUSABLE`` for any other warning.

    The text of a warning is not searched for its meaning: it is free
    text that a package may change, and phrases taken from it mislead both
    ways (a solver may call its coefficients unusable in words no list
    foresees, a harmless warning may name a singular matrix in passing).
    Only the two kinds above are known to leave the coefficients as good
    as without them."""
    if issubclass(item.category, INTERFACE_NOTICES):
        return REMARK
    removed = EVERY_TERM_REMOVED.format(threshold)
    if item.category is UserWarning and str(item.message) == removed:
        return ANSWER
    return UNUSABLE


def stlsq_terms(X, y, scaling, threshold, alpha):
    """The columns of ``X`` with a nonzero STLSQ coefficient in the
    regression of ``y`` on them, after the scaling ``scaling``, and the
    remarks on the fit, as "Class: message". The fit fails (RuntimeError)
    on any warning that ``warning_role`` finds ``UNUSABLE``, with the
    warning as "Class: message" in the cause, on a coefficient that is
    not finite, and on a support that disagrees with the refit."""
    from pysindy.optimizers import STLSQ

    X = np.asarray(X, dtype=float)
    y = np.asarray(y, dtype=float)
    if scaling == UNIT_NORM:
        norms = np.linalg.norm(X, axis=0)
        target = np.linalg.norm(y)
        if not (np.all(norms > 0) and target > 0):
            raise ValueError("A column of the regression is zero")
        X, y = X / norms, y / target
    elif scaling != AS_THEY_ARE:
        raise ValueError(f"Unknown scaling {scaling!r}")
    # The estimator is made where warnings are recorded, since a warning of
    # its constructor speaks of this fit. The import stays outside: a
    # warning on import comes once per process, and would be counted on
    # whichever fit a worker happened to run first.
    with warnings.catch_warnings(record=True) as caught:
        warnings.simplefilter("always")
        optimizer = STLSQ(threshold=threshold, alpha=alpha)
        optimizer.fit(X, y)
    notes = []
    for item in caught:
        text = f"{item.category.__name__}: {item.message}"
        role = warning_role(item, threshold)
        if role == UNUSABLE:
            raise RuntimeError(f"STLSQ fit unusable, {text}")
        if role == REMARK:
            notes.append(text)
    coefficients = optimizer.coef_[0]
    # Checked on the answer itself, whatever the warnings said.
    if not np.all(np.isfinite(coefficients)):
        raise RuntimeError("STLSQ gave a coefficient that is not finite")
    kept = coefficients != 0
    # The refit keeps the terms that the thresholding kept (``ind_``); a
    # refitted coefficient of exactly zero, or a nonzero one outside that
    # support, would make the two answers differ.
    if not np.array_equal(kept, optimizer.ind_[0]):
        raise RuntimeError(
            "The terms with a nonzero coefficient are not the support of "
            "the refit"
        )
    return kept, notes


def sindy_graph(rows, scaling, threshold, alpha):
    """The graph of STLSQ on the weak-form ``rows`` of a sample
    ({child: ``eqgraph.weakform.Rows``}): the terms kept for each child,
    joined over the children, as a mask over the candidate edges, or None
    when the fit of a child failed; the warnings of the fits that stayed
    usable, as (child, warning); and the causes of the fits that failed,
    as (child, cause). Every child is fitted whatever the others gave, so
    that a failed fit does not take the warnings of the others with it."""
    graph = np.zeros(CANDIDATES, dtype=bool)
    notes, causes = [], []
    for child, part in rows.items():
        found, cause = attempt(
            stlsq_terms, part.X, part.y, scaling, threshold, alpha
        )
        if cause is not None:
            causes.append((child, cause))
            continue
        kept, remarks = found
        graph[np.asarray(part.edges, dtype=int)[kept]] = True
        notes += [(child, note) for note in remarks]
    return (None if causes else graph), notes, causes


# ---------------------------------------------------------------------
# A part


@dataclass(frozen=True)
class SindyConfig:
    """STLSQ at every point of ``grid`` and every scaling of ``scalings``
    on the samples of the collection with a true graph.
    ``collection_sha256`` pins the stored collection (``sindy_config``
    fills it in); ``bases`` and ``models`` take part of it for quick
    checks, as in ``CriteriaConfig``; ``packages`` records the versions of
    ``PACKAGES``, so that the fingerprint changes with them."""

    collection: str = COLLECTION
    collection_sha256: str = ""
    grid: tuple = GRID
    scalings: tuple = SCALINGS
    bases: int | None = None
    models: tuple = ()
    packages: tuple = ()
    sources: ClassVar[tuple] = CriteriaConfig.sources + (
        "dagselect/baselines.py",
        "dagselect/baselines_equations.py",
    )

    def __post_init__(self):
        if not set(self.scalings) <= set(SCALINGS) or not self.scalings:
            raise ValueError(f"Scalings are taken from {SCALINGS}")
        if len(set(self.scalings)) != len(self.scalings):
            raise ValueError("A scaling is given twice")
        if [name for name, _ in self.grid] != [name for name, _ in DEFAULT]:
            raise ValueError(
                "The grid sets the threshold and the ridge weight"
            )
        if DEFAULT not in self.settings:
            raise ValueError("The defaults must be a point of the grid")
        if len(set(self.settings)) != len(self.settings):
            raise ValueError("A point of the grid is given twice")
        if self.bases is not None and self.bases < 1:
            raise ValueError("Take at least one base sample per model")

    @property
    def settings(self):
        """Every point of the grid, the last parameter varying fastest."""
        names = [name for name, _ in self.grid]
        return tuple(
            tuple(zip(names, values))
            for values in product(*(values for _, values in self.grid))
        )


def sindy_config(**settings):
    return pinned(SindyConfig, **settings)


def _layout(config):
    shape = (len(config.scalings), len(config.settings))
    return {
        "row": -1,
        "kind": "",
        "model": "",
        "base": -1,
        "level": -1,
        "available": np.zeros(CANDIDATES, dtype=bool),
        "truth": np.zeros(CANDIDATES, dtype=bool),
        # Empty for a sample that could not be rebuilt.
        "rows_digest": "",
        "sample_failed": False,
        "failed": np.zeros(shape, dtype=bool),
        "graphs": np.zeros(shape + (CANDIDATES,), dtype=bool),
    }


def sample_values(config, task, made, cause):
    """The graph of every scaling and setting on one sample; ``made`` is
    ``make_samples`` of its base, or None with the ``cause`` of its
    failure. Returns the arrays, the failures (one per failed graph, with
    the cause of each child whose fit failed) and the warnings of the
    fits that stayed usable, both as ``Failure`` records."""
    values = _layout(config)
    values.update(
        row=task.row,
        kind=task.kind,
        model=task.model,
        base=task.key[2],
        level=task.level,
        available=task.available,
        truth=task.truth,
    )
    if cause is None:
        sample, cause = attempt(rebuild, task, made)
    if cause is not None:
        values["sample_failed"] = True
        values["failed"][:] = True
        return values, [Failure(task.label, "sample", cause)], []
    values["rows_digest"] = rows_digest(sample)
    rows = sample.scorer.rows
    failures, notes = [], []
    for number, scaling in enumerate(config.scalings):
        for column, settings in enumerate(config.settings):
            variant = f"STLSQ, {scaling}, {describe(settings)}"
            graph, warned, causes = sindy_graph(
                rows, scaling, **dict(settings)
            )
            notes += [
                Failure(task.label, f"{variant}, {child}_t", note)
                for child, note in warned
            ]
            if causes:
                values["failed"][number, column] = True
                cause = "; ".join(f"{child}_t: {why}" for child, why in causes)
                failures.append(Failure(task.label, variant, cause))
                continue
            values["graphs"][number, column] = graph
    return values, failures, notes


@dataclass
class SindyResult(TaskResult):
    """``TaskResult`` with ``warnings``: the warnings of the fits that
    stayed usable, as ``Failure`` records whose cause is the warning."""

    warnings: list = field(default_factory=list)


def sindy_task(config, tasks):
    """STLSQ on the samples of one base sample, which share its fields."""
    made, cause = attempt(make_samples, tasks[0].key, LAB4)
    found = [sample_values(config, task, made, cause) for task in tasks]
    values = {
        name: np.stack([np.asarray(item[0][name]) for item in found])
        for name in found[0][0]
    }
    return SindyResult(
        tasks[0].label,
        values,
        [failure for _, items, _ in found for failure in items],
        warnings=[note for _, _, items in found for note in items],
    )


def warning_summary(records):
    """The warnings of the fits that stayed usable (``failure_records`` of
    ``SindyResult.warnings``), one entry per distinct warning: its text,
    how many times fits gave it and where first. A dependency that warns
    on every fit would otherwise write one record per fit."""
    found = {}
    for item in records:
        entry = found.setdefault(
            item["cause"],
            {
                "warning": item["cause"],
                "count": 0,
                "first": {"task": item["task"], "variant": item["variant"]},
            },
        )
        entry["count"] += 1
    return list(found.values())


def run_sindy(config, workers, say=None):
    """Every sample of the collection with a true graph, one row each;
    (arrays, record) for ``experiment.run_part``. The record keeps the
    warnings of the fits that stayed usable (``warning_summary``)."""
    stored = read_collection(config)
    tasks = base_tasks(config, stored)
    results = run_tasks(partial(sindy_task, config), tasks, workers, say)
    arrays = {
        name: value.reshape(-1, *value.shape[2:])
        for name, value in stack(results).items()
    }
    record = {
        "failures": failure_records(results),
        "warnings": warning_summary(failure_records(results, "warnings")),
        "scalings": list(config.scalings),
        "settings": [describe(settings) for settings in config.settings],
    }
    return arrays, record


# ---------------------------------------------------------------------
# Outcomes and the tuned setting


def outcomes(graphs, failed, truth):
    """Exact recovery and the Hamming distance to the truth of graphs
    ``graphs`` (..., CANDIDATES) of samples whose true graphs are
    ``truth`` (samples, CANDIDATES), the sample axis first. A failure
    counts as a wrong graph at the largest distance, CANDIDATES, so that
    a setting cannot gain by failing."""
    shape = (len(truth),) + (1,) * (graphs.ndim - 2) + (CANDIDATES,)
    wrong = graphs != truth.reshape(shape)
    exact = ~wrong.any(axis=-1) & ~failed
    distance = np.where(failed, CANDIDATES, wrong.sum(axis=-1))
    return exact, distance


def leave_one_model_out(arrays, config):
    """(models, chosen): for every scaling and every model of the part,
    the column of ``config.settings`` chosen on the samples of all other
    models by ``baselines.best_setting``: among the settings that gave a
    fit on at least one of those samples, the largest share of exact
    graphs, then the smallest mean Hamming distance, then the default,
    then the first in the grid. Where no setting gave a fit the column is
    ``NO_SETTING``: settings that all failed tie, and the default would
    win the tie and be reported as tuned."""
    exact, distance = outcomes(
        arrays["graphs"], arrays["failed"], arrays["truth"]
    )
    failed = np.asarray(arrays["failed"], dtype=bool)
    model = np.asarray(arrays["model"])
    models = sorted(set(model.tolist()))
    chosen = np.full((len(config.scalings), len(models)), NO_SETTING)
    for number, held_out in enumerate(models):
        others = model != held_out
        if not others.any():
            raise ValueError("Tuning needs the samples of another model")
        for scaling in range(len(config.scalings)):
            ran = ~failed[others, scaling].all(axis=0)
            if not ran.any():
                continue
            setting = best_setting(
                exact[others, scaling].mean(axis=0),
                distance[others, scaling].mean(axis=0),
                config.settings,
                DEFAULT,
                ran=ran,
            )
            chosen[scaling, number] = config.settings.index(setting)
    return models, chosen


def tuned(arrays, models, chosen):
    """(graphs, failed) of each scaling on every sample at the setting
    chosen for the sample's model: shapes (samples, scalings, ...). Where
    the model has no tuned setting (``NO_SETTING``) the sample is a failed
    run with an empty graph, as a failed fit is stored."""
    where = {name: number for number, name in enumerate(models)}
    columns = chosen[:, [where[name] for name in arrays["model"].tolist()]].T
    missing = columns == NO_SETTING
    samples = np.arange(len(columns))[:, None]
    scalings = np.arange(chosen.shape[0])[None, :]
    # The sentinel reads the last column; both values read there are
    # replaced below.
    graphs = arrays["graphs"][samples, scalings, columns]
    graphs[missing] = False
    return graphs, arrays["failed"][samples, scalings, columns] | missing


def edge_scores(graphs, truth):
    """Precision and recall of the edges of each graph against the truth,
    1 when nothing was found or nothing is to be found, as in
    ``baselines``."""
    hits = (graphs & truth).sum(axis=-1)
    found = graphs.sum(axis=-1)
    true = truth.sum(axis=-1)
    precision = np.where(found > 0, hits / np.maximum(found, 1), 1.0)
    recall = np.where(true > 0, hits / np.maximum(true, 1), 1.0)
    return precision, recall


def paired_samples(arrays, stored):
    """For the samples of a part, the rows of a stored part of the
    criteria on the same collection rows. Each part must hold a row once;
    the available edges, the true graphs and the base samples must
    agree, a base being the unit of the paired tests; a sample marked as
    rebuilt must have the digest of its weak-form rows, and the digests
    must agree wherever both parts rebuilt the sample: the same row
    number with other rows would pair answers to different data. Which
    samples are compared is read from the stored success of both
    rebuilds, never from the digests themselves: a sample that either
    part could not rebuild is out of every row of the tables and cannot
    stop the pairing, whatever it holds, and one that both rebuilt is
    compared even where a digest is empty."""
    for part, values in (("part", arrays), ("stored part", stored)):
        rows = np.asarray(values["row"]).tolist()
        twice = [row for row, count in Counter(rows).items() if count > 1]
        if twice:
            raise ValueError(f"The {part} holds row {twice[0]} twice")
    where = {
        row: number
        for number, row in enumerate(np.asarray(stored["row"]).tolist())
    }
    found = []
    for row in np.asarray(arrays["row"]).tolist():
        if row not in where:
            raise ValueError(f"The stored part has no row {row}")
        found.append(where[row])
    found = np.array(found, dtype=int)
    for name in ("available", "truth", "model", "kind", "level", "base"):
        if not np.array_equal(arrays[name], stored[name][found]):
            raise ValueError(f"The stored part has other {name} values")
    for part, values, rows in (
        ("part", arrays, np.arange(len(found))),
        ("stored part", stored, found),
    ):
        blank = ~np.asarray(values["sample_failed"], dtype=bool)[rows] & (
            np.asarray(values["rows_digest"])[rows] == ""
        )
        if blank.any():
            row = np.asarray(values["row"])[rows][blank][0]
            raise ValueError(
                f"The {part} marks row {row} as rebuilt but holds no digest "
                "of its rows"
            )
    mine = np.asarray(arrays["rows_digest"])
    theirs = np.asarray(stored["rows_digest"])[found]
    rebuilt = (
        ~np.asarray(arrays["sample_failed"], dtype=bool)
        & ~np.asarray(stored["sample_failed"], dtype=bool)[found]
    )
    other = np.flatnonzero(rebuilt & (mine != theirs))
    if len(other):
        first = other[0]
        raise ValueError(
            "Other weak-form rows than in the stored part: "
            f"{len(other)} of {len(mine)} samples, the first at row "
            f"{arrays['row'][first]} ({arrays['model'][first]}, base "
            f"{arrays['base'][first]}, level {arrays['level'][first]}): "
            f"digest {mine[first]} against {theirs[first]}"
        )
    return found
