"""Established methods on the datasets of a family other than "random".

``baselines`` rebuilds the datasets of experiments 1 and 3 from a seed and
a condition. Another family builds its datasets in its own module, often
from files, so a part here takes them from a design: a frozen description
of the datasets, which the fingerprint records, that builds dataset
``index`` from the data directory. The directory is given at run time and
never stored; a design pins its files by a digest and checks it.

A design has

* ``family``, its name in ``experiment.FAMILIES``, whose code seeds the
  randomised methods as in ``baselines`` (``METHOD_STREAM``);
* ``seed``, from which its datasets are drawn;
* ``indices``, the numbers of its datasets;
* ``nodes`` and ``regimes``, the most variables and regimes a dataset of
  the design has: they fix the shapes of the arrays before any dataset is
  built, and a smaller dataset fills their first rows and columns;
* ``dataset(index, data)``, dataset ``index`` with its targets shown.

``run_family`` runs every baseline of ``FamilyConfig.baselines`` on each
dataset and stores its graph and the measures of ``baselines.MEASURES``,
as ``baselines.baselines_task`` does for the random family. With
``hidden`` the methods see the regimes without their targets
(``data.hide_targets``), and the measures use the targets that the design
shows. The raw scale is known only for the random family, so its views
are refused.

Family IV (``ChambersDesign``): the subsamples of one cell of the light
tunnel (``experiment_chambers``), with known targets. The stored parts of
the paper's criteria hold the digest of every subsample, and
``paired_rows`` pairs them with the datasets of a part here. On the cells
of ``PRICE_CELLS`` the methods with a BIC price also run at the multiples
``PRICE_FACTORS`` of it (``price_curve_baselines``), the grid of the
paper's criteria in part 4 of ``experiment_chambers``: on the subsamples
of the cell, and on its tuning subsamples (``chambers_design`` with
``tuning``), where the tables choose the price of each method by the rule
of the criteria (``experiment_chambers_tables.choose_factor``).
"""

from dataclasses import dataclass
from functools import partial
from typing import ClassVar

import numpy as np

from .baselines import (
    GRID_POINT,
    MEASURES,
    METHOD_STREAM,
    RAW_VIEWS,
    UNTUNED_VIEWS,
    BaselinesConfig,
    Source,
    baseline,
    bic_priced,
    run_columns,
)
from .data import UNKNOWN, hide_targets
from .experiment import (
    Failure,
    TaskResult,
    attempt,
    dataset_digest,
    failure_records,
    run_tasks,
    stack,
    stream,
)
from .experiment_chambers import FAMILY as CHAMBERS
from .experiment_chambers import (
    PRICE_FACTORS,
    Cell,
    check_data,
    data_digest,
    data_directory,
    subsample_dataset,
)
from .experiment_chambers import SEED as CHAMBERS_SEED
from .experiment_chambers import SOURCES as CHAMBERS_SOURCES
from .experiment_chambers import TUNING_SEED as CHAMBERS_TUNING_SEED

# ---------------------------------------------------------------------
# Designs


@dataclass(frozen=True)
class ChambersDesign:
    """The subsamples of ``cell`` of family IV, drawn from ``seed`` out of
    the files whose list of hashes has the sha256 ``data_sha256``
    (``experiment_chambers.data_digest``)."""

    cell: Cell
    data_sha256: str
    seed: int = CHAMBERS_SEED
    family: ClassVar[str] = CHAMBERS

    @property
    def indices(self):
        return tuple(range(self.cell.subsamples))

    @property
    def nodes(self):
        return len(self.cell.variables)

    @property
    def regimes(self):
        return 1 + len(self.cell.experiments)

    def dataset(self, index, data):
        directory = data_directory(data)
        check_data(directory, self.data_sha256)
        return subsample_dataset(self.cell, index, directory, self.seed)


def chambers_design(cell, data=None, tuning=False):
    """The design of ``cell`` pinned to the files of the data directory
    (``data``, or the one that ``experiment_chambers.ENVIRONMENT`` names);
    with ``tuning``, its tuning subsamples, of which a part takes the
    first ``experiment_chambers.TUNING_SUBSAMPLES``."""
    digest = data_digest(data_directory(data))
    if tuning:
        return ChambersDesign(cell, digest, CHAMBERS_TUNING_SEED)
    return ChambersDesign(cell, digest)


# ---------------------------------------------------------------------
# The price curve of family IV

# On these data the paper's criteria recover the published graph more
# often as the price of an edge grows, well past twice the BIC price, and
# a comparison at the BIC price and twice it alone would credit the price
# to the criteria. Every view of family IV (``UNTUNED_VIEWS``) whose method
# has a BIC price therefore runs at every factor of PRICE_FACTORS, the
# grid of the criteria, on the cells of PRICE_CELLS. On the subsamples of
# a cell the points are grid points of a curve; a price is chosen only on
# the tuning subsamples.
PRICE_CURVE_VIEWS = tuple(
    (method, view) for method, view in UNTUNED_VIEWS if bic_priced(method)
)


def _price_point(method, view, factor):
    return method, view, (("penalty", factor),)


def _point(item):
    return item.method, item.view, tuple(item.settings)


def price_curve_baselines(present):
    """The points of the price curve that the baselines ``present`` do not
    run already (the default and twice the BIC price among them): every
    (method, view) of ``PRICE_CURVE_VIEWS`` at every factor of
    ``PRICE_FACTORS``, as grid points. A point is identified by method,
    view and settings, whatever its name and role."""
    run = {_point(item) for item in present}
    found = []
    for method, view in PRICE_CURVE_VIEWS:
        for factor in PRICE_FACTORS:
            point = _price_point(method, view, factor)
            if point not in run:
                found.append(baseline(*point, GRID_POINT))
    return tuple(found)


def price_curve_columns(baselines):
    """{(method, view): the column of each factor of ``PRICE_FACTORS``}
    in a part that runs ``baselines``; every point must be run exactly
    once."""
    columns = {}
    for column, item in enumerate(baselines):
        columns.setdefault(_point(item), []).append(column)
    found = {}
    for method, view in PRICE_CURVE_VIEWS:
        found[method, view] = []
        for factor in PRICE_FACTORS:
            where = columns.get(_price_point(method, view, factor), [])
            if len(where) != 1:
                raise ValueError(
                    f"{method} on the {view} at {factor:g}×BIC is run "
                    f"{len(where)} times, not once"
                )
            found[method, view].append(where[0])
    return found


def price_outcomes(arrays, config):
    """{(method, view): (right, distance, failed)} of every view of
    ``PRICE_CURVE_VIEWS`` in a part of family IV, one row per dataset and
    one column per factor of ``PRICE_FACTORS``: whether the returned class
    is the class of the published graph, the class Hamming distance, and
    whether the method failed."""

    def measure(name):
        return arrays["measures"][..., MEASURES.index(name)]

    found = {}
    for (method, view), columns in price_curve_columns(
        config.baselines
    ).items():
        if arrays["skipped"][:, columns].any():
            raise ValueError(f"{method} on the {view} was refused a dataset")
        failed = arrays["failed"][:, columns]
        right = measure("class_match")[:, columns] == 1
        # In every cell of family IV the class of the published graph is
        # the graph itself, so a class match is the published graph with
        # every edge directed: the answer by which the paper's criteria
        # are judged, and the one the tables compare.
        exact = measure("exact")[:, columns] == 1
        if not np.array_equal(right & ~failed, exact & ~failed):
            raise ValueError(
                f"{method} on the {view}: a class match that is not the "
                "published graph"
            )
        distance = measure("class_hamming")[:, columns]
        found[method, view] = (right, distance, failed)
    return found


# ---------------------------------------------------------------------
# A part


@dataclass(frozen=True)
class FamilyConfig:
    """The baselines on the first ``datasets`` datasets of ``design`` (all
    of them when None); with ``hidden`` the methods see the regimes
    without their targets. ``packages`` and ``time_limit`` as in
    ``baselines.BaselinesConfig``; ``sources`` is the import closure of
    this module, which the fingerprint hashes."""

    design: object
    baselines: tuple
    datasets: int | None = None
    hidden: bool = False
    packages: tuple = ()
    time_limit: float = 600.0
    sources: ClassVar[tuple] = tuple(
        sorted(
            set(BaselinesConfig.sources)
            | set(CHAMBERS_SOURCES)
            | {"dagselect/baselines_families.py"}
        )
    )

    def __post_init__(self):
        names = [item.name for item in self.baselines]
        if not names or len(set(names)) != len(names):
            raise ValueError("A part needs baselines with distinct names")
        raw = [item.name for item in self.baselines if item.view in RAW_VIEWS]
        if raw:
            raise ValueError(
                f"The raw scale is known only for the random family: {raw}"
            )
        available = len(self.design.indices)
        if self.datasets is not None and not 1 <= self.datasets <= available:
            raise ValueError(f"The design has {available} datasets")

    @property
    def indices(self):
        return self.design.indices[: self.datasets]


def _layout(config):
    """Arrays of one task, "missing" until computed."""
    design, count = config.design, len(config.baselines)
    nodes = design.nodes
    return {
        "index": -1,
        "digest": "",
        "nodes": 0,
        "true_adjacency": np.zeros((nodes, nodes), dtype=bool),
        "true_targets": np.zeros((design.regimes, nodes), dtype=bool),
        "failed": np.zeros(count, dtype=bool),
        "skipped": np.zeros(count, dtype=bool),
        "measures": np.full((count, len(MEASURES)), np.nan),
        "graphs": np.zeros((count, nodes, nodes), dtype=bool),
        "targets": np.zeros((count, nodes), dtype=bool),
    }


def family_task(config, data, index):
    """Every baseline on dataset ``index`` of the design."""
    design = config.design
    task = (index,)
    values = _layout(config)
    values["index"] = index
    dataset, cause = attempt(design.dataset, index, data)
    if cause is not None:
        values["failed"][:] = True
        return TaskResult(task, values, [Failure(task, "dataset", cause)])
    # A design that breaks its promises is a bug, not a failure of a method.
    if dataset.true_adjacency is None:
        raise ValueError(f"Dataset {index} of the design has no true graph")
    if any(regime.kind == UNKNOWN for regime in dataset.interventional):
        raise ValueError(f"Dataset {index} of the design hides its targets")
    count = dataset.node_count
    if count > design.nodes or len(dataset.regimes) > design.regimes:
        raise ValueError(f"Dataset {index} is larger than its design allows")
    targets = tuple(regime.targets for regime in dataset.interventional)
    seen = hide_targets(dataset) if config.hidden else dataset
    values.update(digest=dataset_digest(seen), nodes=count)
    values["true_adjacency"][:count, :count] = dataset.true_adjacency
    for row, found in enumerate(targets, start=1):
        values["true_targets"][row, list(found)] = True
    # A seed per column, all drawn at once, as in ``baselines_task``.
    seeds = stream(design.seed, design.family, index, METHOD_STREAM).integers(
        2**32, size=len(config.baselines)
    )
    failures, refusals = run_columns(
        task,
        config.baselines,
        seen,
        Source(design.family, design.seed, index, None),
        seeds,
        config.time_limit,
        targets,
        values,
    )
    return TaskResult(task, values, failures, refusals)


def run_family(config, workers, say=None, data=None):
    """All datasets of one part; (arrays, record) for
    ``experiment.run_part``. ``data`` is the data directory of the
    design."""
    task = partial(family_task, config, data)
    results = run_tasks(task, list(config.indices), workers, say)
    return stack(results), {
        "failures": failure_records(results),
        "refusals": failure_records(results, "refusals"),
    }


def paired_rows(index, digest, stored_index, stored_digest):
    """For the datasets of a part (their numbers ``index`` and digests),
    the rows of another stored part with the same numbers. The digests
    must agree, so that both saw the same data; a dataset that could not
    be built has no digest and agrees with nothing."""
    where = {}
    for row, number in enumerate(np.asarray(stored_index).tolist()):
        if number in where:
            raise ValueError(f"The stored part holds dataset {number} twice")
        where[number] = row
    found = []
    for number, mine in zip(np.asarray(index).tolist(), digest):
        if number not in where:
            raise ValueError(f"The stored part has no dataset {number}")
        theirs = str(stored_digest[where[number]])
        if not str(mine) or str(mine) != theirs:
            raise ValueError(
                f"Dataset {number} differs from the stored part: digest "
                f"{str(mine)!r} against {theirs!r}"
            )
        found.append(where[number])
    return np.array(found, dtype=int)
