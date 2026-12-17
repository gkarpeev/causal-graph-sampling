"""Family IV, part 5: the shift of each regime in the regime likelihood
with the targets hidden.

The criterion "regime, hidden" of parts 1 and 4 fits each node with one
intercept that the regimes share and a noise variance per regime
(``experiment_chambers._REGIME`` on the subsample with its targets
hidden). GnIES with every variable declared intervened maximises the
same likelihood with an intercept per regime (Gamella et al. 2022): the
score read from rows where every regime is centred by its own mean
(``experiment_criteria.centred_by_regime``, the shift ``OWN_SHIFT``).
Part 5 sets the two shifts side by side on the same subsamples, and gives
the exact minimum of the second, against which the tables of the
baselines set the greedy search of GnIES over it.

A part per cell of ``price_cells`` (``run_shifts``), on the evaluation
subsamples of part 1: the same seed and indices, hence the same digests.
For each subsample and each shift of ``SHIFTS``:

* the local score of every node and every set of its candidate parents
  as the scorer charges it, the price c = 1, in the layout of
  ``experiment_metrics.local_table``, and gamma, the mean over the nodes
  of the price ln(m_i)/2 of an edge (``edge_prices``), so that the loss
  J + (c - 1) gamma |G| of any DAG at any price follows from the stored
  part without the data (``priced_losses``);
* at every factor c of ``PRICE_FACTORS``, the exact minimisers of that
  loss, found and measured as part 4 finds and measures them
  (``experiment_chambers.criterion_values``): ``EXACT_MEASURES`` and the
  first minimiser.

Both scorers draw their resampling weights from the stream of part 1
(``experiment_chambers.scorer_of``), so the shared half is the criterion
"regime, hidden" of part 4 number for number, which the tables check. The
own-shift scorer must read rows centred in every regime: built from other
rows it would give another loss under the name of this one, so a scorer
whose rows are not those of its shift is an error (``check_scorer``).

To describe the data, the part also keeps the mean and the standard
deviation (n - 1 in the denominator) of every variable in every regime of
the subsample with the targets known, in the units of the subsample:
``chambers.chambers_dataset`` scales every regime by regime 0, whose rows
have mean 0 and standard deviation 1.
"""

from dataclasses import dataclass
from functools import partial
from typing import ClassVar

import numpy as np

from .chambers import PARAMETERS, experiment_target, regime_targets
from .data import hide_targets
from .experiment import (
    SCORING,
    Failure,
    TaskResult,
    attempt,
    dataset_digest,
    failure_records,
    run_tasks,
    stack,
    stream,
)
from .experiment_chambers import (
    _REGIME,
    COLOURS,
    DECLARED_FACTOR,
    DEFAULT_FACTOR,
    EXACT_MEASURES,
    FAMILY,
    MAIN,
    MINIMISER_LIMIT,
    PRICE_FACTORS,
    SEED,
    SOURCES,
    Cell,
    Likelihood,
    _dataset,
    _record,
    check_data,
    criterion_values,
    data_digest,
    data_directory,
    scorer_of,
)
from .experiment_criteria import (
    OWN_SHIFT,
    SHARED_SHIFT,
    SHIFTS,
    _check_rows,
    centred_by_regime,
)
from .experiment_criteria import Criterion as RowsCriterion
from .experiment_metrics import edge_prices, graph_losses, local_table
from .scoring import DagScorer

# The likelihood of part 4 that part 5 takes under both shifts.
LIKELIHOOD = Likelihood("regime", _REGIME, hidden=True)
# The own shift as experiment 1 names it, so that its check of the rows,
# ``experiment_criteria._check_rows``, stays the one rule of a centred
# regime.
OWN_ROWS = RowsCriterion(
    f"{LIKELIHOOD.name}, own shift", _REGIME, shift=OWN_SHIFT
)
# The kinds of experiment of the cells: on a colour, which sets the colour
# from outside, and on a parameter of a listed sensor, which changes the
# mechanism of that sensor.
COLOUR = "colour"
SENSOR_PARAMETER = "sensor parameter"
KINDS = (COLOUR, SENSOR_PARAMETER)
SHIFT_SOURCES = SOURCES + ("dagselect/experiment_chambers_shift.py",)


def experiment_kind(name):
    """``COLOUR`` or ``SENSOR_PARAMETER`` for an experiment of a cell."""
    variable, _ = experiment_target(name)
    if variable in COLOURS:
        return COLOUR
    if variable in PARAMETERS:
        return SENSOR_PARAMETER
    raise ValueError(f"{name} acts neither on a colour nor on a parameter")


def experiment_targets(cell):
    """The targets of every experiment of ``cell``, positions among its
    variables, as the do regime of ``chambers.chambers_dataset`` names
    them."""
    return [regime_targets(name, cell.variables) for name in cell.experiments]


@dataclass(frozen=True)
class ShiftConfig:
    """Part 5 on one cell: both shifts of ``LIKELIHOOD`` at every total
    price of ``factors``, on the first ``subsamples`` evaluation
    subsamples of ``cell`` (all of them when None). ``data_sha256`` and
    ``minimiser_limit`` as in ``experiment_chambers.CriteriaConfig``."""

    cell: Cell = MAIN
    data_sha256: str = ""
    subsamples: int | None = None
    factors: tuple = PRICE_FACTORS
    minimiser_limit: int = MINIMISER_LIMIT
    sources: ClassVar[tuple] = SHIFT_SOURCES

    def __post_init__(self):
        factors = list(self.factors)
        if factors != sorted(set(factors)):
            raise ValueError(f"The factors {factors} must increase")
        # The tables pair the two shifts at plain BIC and at the price
        # declared in advance.
        if not {DEFAULT_FACTOR, DECLARED_FACTOR} <= set(factors):
            raise ValueError(
                f"The factors must hold {DEFAULT_FACTOR:g} and "
                f"{DECLARED_FACTOR:g}"
            )
        available = self.cell.subsamples
        if self.subsamples is not None and not (
            1 <= self.subsamples <= available
        ):
            raise ValueError(f"There are {available} subsamples to take")

    @property
    def seed(self):
        """The seed of the evaluation subsamples of parts 1 and 4."""
        return SEED

    @property
    def count(self):
        if self.subsamples is None:
            return self.cell.subsamples
        return self.subsamples

    @property
    def criteria(self):
        """The columns of part 4 that the shared shift repeats, one per
        factor."""
        return tuple(LIKELIHOOD.at(factor) for factor in self.factors)


def shift_config(cell, data=None, **settings):
    """``ShiftConfig`` pinned to the files of the data directory."""
    digest = data_digest(data_directory(data))
    return ShiftConfig(cell=cell, data_sha256=digest, **settings)


def shift_part(cell):
    """The name under which part 5 on ``cell`` is stored and read."""
    return f"chambers_shift_{cell.key}"


def shift_rows(dataset, shift):
    """The rows that the scorer of ``shift`` reads, from a subsample with
    the targets known: the subsample with its targets hidden, as part 4
    reads it for ``LIKELIHOOD``, and for the own shift every regime of it
    centred by its own mean."""
    if shift not in SHIFTS:
        raise ValueError(f"{shift!r} is not one of {SHIFTS}")
    seen = hide_targets(dataset)
    return centred_by_regime(seen) if shift == OWN_SHIFT else seen


def shift_scorer(dataset, shift, seed, index):
    """The scorer of ``LIKELIHOOD`` under ``shift`` on subsample ``index``,
    with the resampling weights of part 1; for the shared shift, the
    scorer of part 4 itself."""
    if shift == SHARED_SHIFT:
        return scorer_of(dataset, LIKELIHOOD.at(DEFAULT_FACTOR), seed, index)
    return DagScorer(
        shift_rows(dataset, shift),
        LIKELIHOOD.options,
        stream(seed, FAMILY, index, SCORING),
    )


def check_scorer(scorer, shift, dataset):
    """``scorer`` must score ``LIKELIHOOD`` on the rows of ``shift``
    drawn from ``dataset``. A scorer of the own shift on rows that are not
    centred in every regime would fit the shared intercept and give the
    other loss under this name; any other rows, such as another subsample
    or the targets shown, would give a third."""
    if scorer.options != LIKELIHOOD.options:
        raise ValueError(
            f"The scorer of the {shift} shift has the options {scorer.options}"
        )
    if shift == OWN_SHIFT:
        _check_rows(OWN_ROWS, scorer.dataset)
    expected = dataset_digest(shift_rows(dataset, shift))
    if dataset_digest(scorer.dataset) != expected:
        raise ValueError(
            f"The scorer of the {shift} shift reads other rows than that "
            "shift of the subsample"
        )


def local_scores(scorer):
    """The local score of every node and set of candidate parents at
    c = 1 (``local_table``) and gamma, the price of an edge that
    ``experiment_chambers.added_price`` multiplies."""
    return local_table(scorer), float(edge_prices(scorer).mean())


def priced_losses(local, gamma, factor, space, masks):
    """J + (c - 1) gamma |G| of every DAG of ``masks`` at c = ``factor``,
    from the local scores at c = 1 in the layout of ``local_table`` and
    gamma, as part 5 stores them: the loss that
    ``experiment_chambers.exact_criterion`` minimises at that price, up to
    the order of its sums."""
    local = np.asarray(local, dtype=float)
    if not np.all(np.isfinite(local)):
        raise ValueError("A local score of the part is missing")
    if not np.isfinite(gamma):
        raise ValueError("The price of an edge of the part is missing")
    masks = np.atleast_2d(np.asarray(masks, dtype=bool))
    price = (factor - 1.0) * gamma
    return graph_losses(local, space, masks) + price * masks.sum(axis=1)


def regime_moments(dataset):
    """The mean and the standard deviation (n - 1) of every variable in
    every regime, (regimes x variables) each."""
    regimes = dataset.regimes
    return (
        np.array([regime.samples.mean(axis=0) for regime in regimes]),
        np.array([regime.samples.std(axis=0, ddof=1) for regime in regimes]),
    )


def _shift_layout(config):
    cell = config.cell
    size, nodes = cell.space.size, len(cell.variables)
    shifts, factors = len(SHIFTS), len(config.factors)
    regimes = 1 + len(cell.experiments)
    return {
        "index": -1,
        "digest": "",
        "true_mask": np.zeros(size, dtype=bool),
        "failed": np.zeros((shifts, factors), dtype=bool),
        "measures": np.full((shifts, factors, len(EXACT_MEASURES)), np.nan),
        "first_minimiser": np.zeros((shifts, factors, size), dtype=bool),
        # Every node of a cell has the other nodes as candidate parents.
        "local": np.full((shifts, nodes, 1 << (nodes - 1)), np.nan),
        "gamma": np.full(shifts, np.nan),
        "regime_mean": np.full((regimes, nodes), np.nan),
        "regime_std": np.full((regimes, nodes), np.nan),
    }


def shift_task(config, directory, index):
    """Both shifts on subsample ``index`` of the cell."""
    task = (config.cell.key, index)
    values = _shift_layout(config)
    values["index"] = index
    dataset, cause = attempt(_dataset, config, directory, index)
    if cause is not None:
        values["failed"][:] = True
        return TaskResult(task, values, [Failure(task, "subsample", cause)])
    # The record names the target of every regime from the cell; the
    # description of the data reads it there.
    found = [regime.targets for regime in dataset.interventional]
    if found != [tuple(t) for t in experiment_targets(config.cell)]:
        raise ValueError(f"Subsample {index} has other targets than its cell")
    values["true_mask"][:] = dataset.true_mask
    values["digest"] = dataset_digest(dataset)
    values["regime_mean"][:], values["regime_std"][:] = regime_moments(dataset)
    failures = []
    for number, shift in enumerate(SHIFTS):
        scorer, cause = attempt(
            shift_scorer, dataset, shift, config.seed, index
        )
        if cause is None:
            # A scorer of other rows is a fault of this code, not a
            # failure on the subsample: it stops the run.
            check_scorer(scorer, shift, dataset)
            found, cause = attempt(local_scores, scorer)
        if cause is not None:
            values["failed"][number] = True
            failures.append(Failure(task, f"{shift} shift", cause))
            continue
        values["local"][number], values["gamma"][number] = found
        for column, criterion in enumerate(config.criteria):
            found, cause = attempt(
                criterion_values,
                scorer,
                criterion,
                dataset,
                config.minimiser_limit,
            )
            if cause is not None:
                values["failed"][number, column] = True
                failures.append(
                    Failure(task, f"{criterion.name}, {shift} shift", cause)
                )
                continue
            (
                values["measures"][number, column],
                values["first_minimiser"][number, column],
            ) = found
    return TaskResult(task, values, failures)


def run_shifts(config, workers, say=None, data=None):
    """Part 5 on the cell of ``config``: arrays with a row per subsample
    and a record with the failures, the kind and the targets of every
    experiment and, per factor, the column of part 4 that the shared shift
    repeats."""
    directory = data_directory(data)
    check_data(directory, config.data_sha256)
    task = partial(shift_task, config, directory)
    results = run_tasks(task, list(range(config.count)), workers, say)
    cell = config.cell
    record = {
        **_record(config),
        "failures": failure_records(results),
        "seed": config.seed,
        "likelihood": LIKELIHOOD.name,
        "shifts": list(SHIFTS),
        "factors": list(config.factors),
        "criteria": [criterion.name for criterion in config.criteria],
        "measures": list(EXACT_MEASURES),
        "kinds": [experiment_kind(name) for name in cell.experiments],
        "targets": [
            [cell.variables[node] for node in found]
            for found in experiment_targets(cell)
        ],
    }
    return stack(results), record
