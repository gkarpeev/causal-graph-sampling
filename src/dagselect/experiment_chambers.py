"""Family IV: real sensor data of the light tunnel of the causal chambers.

The variables are the brightness of the red, green and blue LEDs of the
light source and the sensors that they drive: the current drawn and one
light sensor of each of two positions (ir_1, ir_2), or both sensors of
each position (ir_1, vis_1, ir_2, vis_2). The published graph has an
edge from every colour to every sensor and no other edge
(``chambers.true_adjacency``). Every ordered pair of variables is a
candidate edge.

A cell is a list of variables, a set of regimes and the rows of a
subsample: ``observational`` rows of the reference form regime 0, and
each experiment of the set gives a ``"do"`` regime of ``interventional``
rows (``chambers.chambers_dataset``). The set holds the six experiments
on the colours, and in most cells also every experiment on a parameter of
a listed sensor (oversampling rate, reference voltage, diode size,
exposure time), which changes the mechanism of that sensor. Subsample
``index`` draws its rows from ``experiment.stream`` with the family
``"chambers"``, its index and the purpose SAMPLES, whatever the cell:
cells with the same numbers of rows share the rows of regime 0 and of the
experiments they list in the same places, so the colours-only cell is the
main cell without its parameter regimes. The subsamples of a cell are
drawn from one recording, so they overlap and are not independent.

Part 1 (``run_criteria``, a part per cell). Every criterion of
``CRITERIA`` gets its exact minimum over all DAGs and every DAG that ties
it (``exact.exact_minimisers``), and the minimisers are measured against
the published graph; structural measures are means over the minimisers,
as in experiment 1. A criterion is a score (``ScoreOptions``), the
targets known or hidden (``data.hide_targets``) and, for "+ 2γ", the
price gamma |G| added, gamma the mean of ln(m_i)/2 over the nodes, the
price the score already charges for an edge (as
``experiment_criteria.EDGE_PRICE``). Criteria with the same options and
targets share one scorer, and every scorer of a subsample draws its
resampling weights from the same stream.

Part 2 (``run_search``, the first subsamples of the main cell). The
methods of a ``SearchPlan`` run under its criterion as in the second
version of experiment 3 (``experiment_search``): every search call gets
``max_evaluations`` = B, a method stops at B distinct graphs or at ``cap``
times B proposals, every method draws from the same stream. The reference
is the exact minimum, computed as in part 1; every loss a search sees is
checked against the local scores of that computation. The final choice of
a method is the graph of the lowest loss within B, and it selects the
published graph only when the evaluated graphs that tie that loss are one
graph and that graph is the published one (``choice_measures``), as the
exact minimum counts only when it is unique.

Part 4 (``run_prices``, two parts per cell of ``PRICE_CELLS``): the price
of an edge as a factor. Every likelihood of ``PRICE_LIKELIHOODS``, those
of the criteria of part 1, is taken at the total price c gamma per edge
for every c of ``PRICE_FACTORS``, the grid of the literature baselines
(``baselines_families``): c = 1 is the score as it is, plain BIC, and
c = 2 its "+ 2γ" criterion. Apart from the
prices, each likelihood also runs with the stability term W at c = 1.
The columns run as the criteria of part 1, so the price columns of one
likelihood share its scorer and its local scores, and each price is one
more pass of the dynamic programme over them. The evaluation part takes
the subsamples of part 1; the tuning part takes ``TUNING_SUBSAMPLES``
subsamples drawn from ``TUNING_SEED``, on which the tables choose the
price of every method by one rule.

The data directory enters through the manifest that
``scripts/fetch_q1_chambers.py`` wrote: a configuration pins the sha256 of
its list of file hashes (``data_digest``), and ``chambers.read_experiments``
checks every file against that list, so a part is tied to the exact files
without storing where they lie.
"""

import hashlib
import json
import os
import time
from collections.abc import Mapping
from dataclasses import dataclass, field, replace
from functools import lru_cache, partial
from pathlib import Path
from typing import ClassVar

import numpy as np

from .chambers import (
    CITATION,
    DATASET,
    MANIFEST,
    PARAMETERS,
    PREFIX,
    REFERENCE,
    STRENGTHS,
    TRUTH_SOURCE,
    chambers_dataset,
    experiment_target,
    informative_experiments,
    read_experiments,
)
from .data import hide_targets
from .effects import effect_tests
from .exact import exact_minimisers
from .experiment import (
    COMMON_SOURCES,
    FAMILIES,
    SAMPLES,
    SCORING,
    SEARCH,
    STARTS,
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
from .experiment_metrics import (
    TIE_TOLERANCE,
    edge_prices,
    full_space,
    mean_structure_scores,
    tied,
)
from .experiment_search import (
    GREEDY,
    MH_LOCALLY_BALANCED,
    MH_UNIFORM,
    POPULATION_MH,
    RUNNERS,
    SAMPLING_KINDS,
    SECOND_CAP,
    Setting,
    reaches,
    uniform_pick,
)
from .graphs import random_dag
from .scoring import POOLED, REGIME, DagScorer, ScoreOptions
from .search import Tracker
from .selection import population_diversity

FAMILY = "chambers"
# Code 1 is the family "random", 3 "lumped"; experiment_equations seeds
# its family with code 2 outside the registry.
FAMILY_CODE = 4
# The other experiments use 20261210 to 20261213.
SEED = 20261214
# The tuning subsamples of part 4 and of the baselines' prices: other
# draws of rows from the same recordings, not new recordings. They share
# rows with the subsamples of SEED but are never one of them.
TUNING_SEED = 20261215
TUNING_SUBSAMPLES = 30
ENVIRONMENT = "DAGSELECT_CHAMBERS_DIR"
# A score that cannot tell Markov-equivalent DAGs apart, such as the
# pooled score with hidden targets, ties every DAG of the class of its
# minimiser; a dense graph on eight nodes can have thousands.
MINIMISER_LIMIT = 1 << 16

COLOURS = ("red", "green", "blue")
COLOUR_EXPERIMENTS = tuple(
    f"{PREFIX}{colour}_{strength}"
    for colour in COLOURS
    for strength in STRENGTHS[colour]
)
ONE_CHANNEL = COLOURS + ("current", "ir_1", "ir_2")
BOTH_CHANNELS = COLOURS + ("current", "ir_1", "vis_1", "ir_2", "vis_2")
COLOURS_ONLY = "colours"
WITH_PARAMETERS = "colours and sensor parameters"
REGIME_SETS = (COLOURS_ONLY, WITH_PARAMETERS)


def _built_elsewhere(*arguments):
    raise TypeError(
        "A light-tunnel dataset needs the extracted files: build it with "
        "experiment_chambers.subsample_dataset, not build_dataset"
    )


def _register_family():
    """Put the family into ``experiment.FAMILIES``, where ``stream`` looks
    up its code."""
    family = FAMILIES.setdefault(
        FAMILY, Family(FAMILY_CODE, _built_elsewhere, _built_elsewhere)
    )
    codes = [member.code for member in FAMILIES.values()]
    if family.code != FAMILY_CODE or len(set(codes)) != len(codes):
        raise ValueError(f"The seed code of {FAMILY!r} is not its own")


_register_family()


@dataclass(frozen=True)
class Cell:
    """Variables, the set of regimes (``REGIME_SETS``), rows per regime
    and the number of subsamples; ``key`` names the part."""

    key: str
    variables: tuple
    regimes: str
    observational: int
    interventional: int
    subsamples: int

    def __post_init__(self):
        if self.regimes not in REGIME_SETS:
            raise ValueError(f"{self.regimes!r} is not one of {REGIME_SETS}")
        if not set(COLOURS) <= set(self.variables):
            raise ValueError("Every cell lists the three colours")
        if self.subsamples < 1:
            raise ValueError("A cell needs at least one subsample")

    @property
    def experiments(self):
        """The experiments that give the regimes: the colours, then the
        parameters of listed sensors in the order of ``EXPERIMENTS``."""
        if self.regimes == COLOURS_ONLY:
            return COLOUR_EXPERIMENTS
        return COLOUR_EXPERIMENTS + tuple(
            name
            for name in informative_experiments(self.variables)
            if experiment_target(name)[0] in PARAMETERS
        )

    @property
    def space(self):
        return full_space(len(self.variables))

    @property
    def label(self):
        return (
            f"{self.key}: {len(self.variables)} variables, {self.regimes} "
            f"({len(self.experiments)} regimes), "
            f"{self.observational}/{self.interventional} rows"
        )


MAIN = Cell("main", ONE_CHANNEL, WITH_PARAMETERS, 300, 100, 200)
CELLS = (
    MAIN,
    Cell("colours", ONE_CHANNEL, COLOURS_ONLY, 300, 100, 100),
    Cell("large", ONE_CHANNEL, WITH_PARAMETERS, 2000, 500, 100),
    Cell("channels", BOTH_CHANNELS, WITH_PARAMETERS, 300, 100, 100),
)
# The cells where every method also runs at several prices of an edge:
# the paper's criteria in part 4, the literature baselines in
# ``baselines_families``. Every cell, whatever the outcome at the first
# prices: a cell left out because nothing recovered its graph there would
# be a choice made on the results.
PRICE_CELLS = ("main", "colours", "large", "channels")
# Total prices of an edge in multiples of the BIC price ln(m)/2: a
# criterion takes c gamma per edge, a baseline c times its BIC penalty.
# One grid for both sides, so that neither has more prices to choose from.
PRICE_FACTORS = (1.0, 2.0, 3.0, 4.0, 5.0, 7.0, 9.0, 13.0)
# Plain BIC, which a choice of the price keeps unless the tuning
# subsamples prefer another, and twice it, the price that the paper
# declared in advance (the "+ 2γ" criteria, 2×BIC for the baselines).
DEFAULT_FACTOR, DECLARED_FACTOR = 1.0, 2.0


def price_cells():
    """The cells of ``PRICE_CELLS``, in its order."""
    found = {cell.key: cell for cell in CELLS}
    unknown = [key for key in PRICE_CELLS if key not in found]
    if unknown:
        raise ValueError(f"No such cells: {unknown}")
    return tuple(found[key] for key in PRICE_CELLS)


@dataclass(frozen=True)
class Criterion:
    """A score with the targets known or ``hidden``; ``doubled`` adds
    gamma |G|, gamma the mean over the nodes of the price ln(m_i)/2 that
    the score charges for an edge."""

    name: str
    options: ScoreOptions = field(default_factory=ScoreOptions)
    doubled: bool = False
    hidden: bool = False

    @property
    def factor(self):
        """The total price of an edge in units of gamma."""
        return 2.0 if self.doubled else 1.0


_POOLED = ScoreOptions(data=POOLED)
_POOLED_W = ScoreOptions(data=POOLED, stability_weight=1.0)
_REGIME = ScoreOptions(data=POOLED, noise=REGIME)
_REGIME_W = ScoreOptions(data=POOLED, noise=REGIME, stability_weight=1.0)
CRITERIA = (
    Criterion("observational"),
    Criterion("pooled", _POOLED),
    Criterion("pooled + 2γ", _POOLED, doubled=True),
    Criterion("pooled + W", _POOLED_W),
    Criterion("regime", _REGIME),
    Criterion("regime + 2γ", _REGIME, doubled=True),
    Criterion("regime + W", _REGIME_W),
    Criterion("pooled, hidden", _POOLED, hidden=True),
    Criterion("pooled + W, hidden", _POOLED_W, hidden=True),
    Criterion("regime, hidden", _REGIME, hidden=True),
    Criterion("regime + 2γ, hidden", _REGIME, doubled=True, hidden=True),
    Criterion("regime + W, hidden", _REGIME_W, hidden=True),
)
# The criteria of part 2.
SEARCH_CRITERIA = (CRITERIA[10], CRITERIA[3])


def criterion_named(name, criteria=CRITERIA):
    found = {criterion.name: criterion for criterion in criteria}
    if name not in found:
        raise ValueError(f"No criterion {name!r}")
    return found[name]


def _check_criteria(criteria):
    names = [criterion.name for criterion in criteria]
    if not names or len(set(names)) != len(names):
        raise ValueError(f"Criteria need distinct names: {names}")


@dataclass(frozen=True)
class PricedCriterion:
    """A criterion of part 4: a score with the targets known or
    ``hidden`` and the total price ``factor`` gamma of an edge, as
    ``Criterion.factor`` gives it for the criteria of part 1."""

    name: str
    options: ScoreOptions
    hidden: bool
    factor: float

    def __post_init__(self):
        # At a total price of zero or below every complete DAG would be a
        # minimiser.
        if not (np.isfinite(self.factor) and self.factor > 0):
            raise ValueError(f"{self.name}: the price of an edge is positive")


@dataclass(frozen=True)
class Likelihood:
    """A score of part 1 with the targets known or ``hidden``, which part
    4 takes at every price of an edge and with the stability term W."""

    score: str
    options: ScoreOptions
    hidden: bool = False

    def _named(self, label):
        return label + (", hidden" if self.hidden else "")

    @property
    def name(self):
        return self._named(self.score)

    def at(self, factor):
        """The criterion with the total price ``factor`` gamma per edge."""
        return PricedCriterion(
            self._named(f"{self.score} ×{factor:g}"),
            self.options,
            self.hidden,
            float(factor),
        )

    def with_stability(self):
        """The criterion with W, lambda = 1 as in part 1, at c = 1."""
        return PricedCriterion(
            self._named(f"{self.score} + W"),
            replace(self.options, stability_weight=1.0),
            self.hidden,
            1.0,
        )


# Every likelihood of the criteria of part 1, with the targets as each
# sees them: a likelihood that the tables show at one or two prices alone
# would be compared with the baselines at prices it could not choose.
PRICE_LIKELIHOODS = (
    Likelihood("observational", ScoreOptions()),
    Likelihood("pooled", _POOLED),
    Likelihood("regime", _REGIME),
    Likelihood("pooled", _POOLED, hidden=True),
    Likelihood("regime", _REGIME, hidden=True),
)


def price_criteria(likelihoods, factors):
    """The columns of part 4: each likelihood at every factor, then with
    W."""
    found = []
    for likelihood in likelihoods:
        found += [likelihood.at(factor) for factor in factors]
        found.append(likelihood.with_stability())
    return tuple(found)


def part_one_names(columns, criteria=CRITERIA):
    """For each column of part 4, the name of the criterion of part 1
    that is the same criterion (score, targets and price), or None."""
    found = []
    for column in columns:
        same = [
            criterion.name
            for criterion in criteria
            if (criterion.options, criterion.hidden, criterion.factor)
            == (column.options, column.hidden, column.factor)
        ]
        if len(same) > 1:
            raise ValueError(f"{column.name} is {same} of part 1 at once")
        found.append(same[0] if same else None)
    return found


# The fingerprint of every part: the files this module imports, at any
# depth (a test checks the list against the imports).
SOURCES = COMMON_SOURCES + (
    "dagselect/chambers.py",
    "dagselect/effects.py",
    "dagselect/exact.py",
    "dagselect/experiment_chambers.py",
    "dagselect/experiment_criteria.py",
    "dagselect/experiment_proposals.py",
    "dagselect/experiment_search.py",
    "dagselect/moves.py",
    "dagselect/scoring.py",
    "dagselect/search.py",
    "dagselect/selection.py",
    "dagselect/stability.py",
)


def data_directory(path=None):
    """The directory of the extracted files: ``path``, or else the one the
    environment variable ``ENVIRONMENT`` names."""
    found = path if path is not None else os.environ.get(ENVIRONMENT)
    if not found:
        raise ValueError(
            f"Name the directory of the extracted files or set {ENVIRONMENT}"
        )
    return Path(found)


def data_digest(directory):
    """sha256 of the file hashes listed by the manifest of ``directory``."""
    path = Path(directory) / MANIFEST
    if not path.is_file():
        raise FileNotFoundError(
            f"{path} is missing: fetch the data with "
            "scripts/fetch_q1_chambers.py"
        )
    manifest = json.loads(path.read_text(encoding="utf-8"))
    if manifest.get("dataset") != DATASET:
        raise ValueError(f"{path} describes {manifest.get('dataset')!r}")
    listed = json.dumps(manifest["files"], sort_keys=True).encode()
    return hashlib.sha256(listed).hexdigest()


def check_data(directory, expected):
    """The manifest of ``directory`` must list the files a configuration
    was pinned to."""
    found = data_digest(directory)
    if found != expected:
        raise ValueError(
            f"The files of {directory} are not those of the configuration: "
            f"listed files sha256 {found}, expected {expected}"
        )


@lru_cache(maxsize=4)
def _experiments(directory, names, digest):
    """The experiments ``names`` of the files, read and checked once per
    process: every task of a worker reuses them."""
    check_data(directory, digest)
    return read_experiments(directory, names)


def check_spread(dataset, experiments):
    """Every variable must vary within every regime. A constant one has
    no residual in a fit per regime, is skipped as a parent by the
    stability term and would change what a criterion means."""
    for regime, name in zip(dataset.regimes, (REFERENCE,) + experiments):
        spread = np.ptp(regime.samples, axis=0)
        constant = [dataset.names[k] for k in np.flatnonzero(spread == 0)]
        if constant:
            raise ValueError(
                f"{constant} are constant in the {regime.size} rows drawn "
                f"from {name}"
            )


def subsample_dataset(cell, index, source, seed=SEED):
    """Subsample ``index`` of ``cell`` with the targets known; ``source``
    is the directory of the extracted files or what
    ``chambers.read_experiments`` read from it (with the reference and
    every experiment of the cell)."""
    if not 0 <= index:
        raise ValueError("A subsample index is >= 0")
    experiments = cell.experiments
    if not isinstance(source, Mapping):
        directory = Path(source)
        source = _experiments(directory, experiments, data_digest(directory))
    dataset = chambers_dataset(
        source,
        cell.variables,
        experiments,
        stream(seed, FAMILY, index, SAMPLES),
        observational=cell.observational,
        interventional=cell.interventional,
    )
    check_spread(dataset, experiments)
    return dataset


def _dataset(config, directory, index):
    return subsample_dataset(
        config.cell,
        index,
        _experiments(directory, config.cell.experiments, config.data_sha256),
        config.seed,
    )


def scorer_of(dataset, criterion, seed, index):
    """The scorer of ``criterion`` on a subsample with the targets known;
    every scorer of the subsample gets the same resampling weights."""
    seen = hide_targets(dataset) if criterion.hidden else dataset
    return DagScorer(
        seen, criterion.options, stream(seed, FAMILY, index, SCORING)
    )


@dataclass(frozen=True, eq=False)
class ExactCriterion:
    """The exact minimum of one criterion on one subsample, every DAG
    within the tolerance of it (rows in the order of ``graphs.all_dags``),
    the price gamma added per edge, and the local scores with that price
    by (node, parents), from which the loss of any DAG follows."""

    minimum: float
    masks: np.ndarray
    price: float
    table: dict
    evaluations: int

    def losses(self, space, masks):
        return np.array(
            [
                sum(
                    self.table[node, parents]
                    for node, parents in enumerate(space.parent_sets(mask))
                )
                for mask in np.asarray(masks, dtype=bool).tolist()
            ]
        )

    def check(self, space, masks, losses):
        """The losses a search saw must be those of the local scores."""
        losses = np.asarray(losses, dtype=float)
        expected = self.losses(space, masks)
        wrong = [not tied(a, b) for a, b in zip(losses, expected)]
        if any(wrong):
            raise ValueError(
                f"A search loss differs from the local scores on "
                f"{sum(wrong)} graphs"
            )
        below = (losses < self.minimum) & ~tied(losses, self.minimum)
        if np.any(below):
            raise RuntimeError("A search found a loss below the exact minimum")


def added_price(scorer, factor):
    """What an edge costs beyond the price ln(m_i)/2 that the score
    already charges, when its total price is ``factor`` gamma."""
    return (factor - 1.0) * float(edge_prices(scorer).mean())


def exact_criterion(scorer, criterion, limit):
    """``exact.exact_minimisers`` of J + (c - 1) gamma |G| on the scorer's
    data, c = ``criterion.factor``: every price of parts 1 to 4 is added
    here."""
    price = added_price(scorer, criterion.factor)
    table = {}

    def local(node, parents):
        value = scorer.local(node, parents).total + price * len(parents)
        table[node, parents] = value
        return value

    found = exact_minimisers(scorer.space, local, TIE_TOLERANCE, limit)
    return ExactCriterion(
        minimum=found.loss,
        masks=found.masks,
        price=price,
        table=table,
        evaluations=found.local_evaluations,
    )


STRUCTURE = (
    "hamming",
    "skeleton_precision",
    "skeleton_recall",
    "orientation_precision",
    "orientation_recall",
)
EXACT_MEASURES = (
    "minimisers",
    "unique",
    "among",
    *STRUCTURE,
    "edges",
    "colours_right",
    "sensor_edges",
    "minimum",
    "truth_loss",
    "price",
    "local_evaluations",
)


def touches_colour(space, names):
    """Candidate edges with an end at a colour."""
    colours = [names.index(colour) for colour in COLOURS]
    return np.isin(space.edge_parents, colours) | np.isin(
        space.edge_children, colours
    )


def minimiser_measures(space, names, masks, truth):
    """The minimisers of one criterion against the published graph.
    ``unique``: the truth is the only minimiser; ``colours_right``: every
    edge with an end at a colour is as in the truth; ``sensor_edges``:
    edges between two sensors, of which the truth has none."""
    masks = np.asarray(masks, dtype=bool)
    truth = np.asarray(truth, dtype=bool)
    scores = mean_structure_scores(space, masks, truth)
    colour = touches_colour(space, names)
    return {
        "minimisers": float(len(masks)),
        "unique": float(len(masks) == 1 and np.array_equal(masks[0], truth)),
        "among": float(np.any(np.all(masks == truth, axis=1))),
        **{name: scores[name] for name in STRUCTURE},
        "edges": float(masks.sum(axis=1).mean()),
        "colours_right": float(
            np.mean(np.all(masks[:, colour] == truth[colour], axis=1))
        ),
        "sensor_edges": float(masks[:, ~colour].sum(axis=1).mean()),
    }


def criterion_values(scorer, criterion, dataset, limit):
    """The measures of one criterion on one subsample and its first
    minimiser."""
    exact = exact_criterion(scorer, criterion, limit)
    truth = np.array(dataset.true_mask)
    truth_loss = scorer.loss(tuple(truth)) + exact.price * truth.sum()
    found = minimiser_measures(scorer.space, dataset.names, exact.masks, truth)
    # The truth ties the minimum exactly when it is listed with it, and
    # nothing lies below the minimum.
    if bool(found["among"]) != bool(tied(truth_loss, exact.minimum)):
        raise RuntimeError("The listed minimisers disagree with J(truth)")
    if truth_loss < exact.minimum and not tied(truth_loss, exact.minimum):
        raise RuntimeError("The truth has a lower J than the exact minimum")
    found.update(
        minimum=exact.minimum,
        truth_loss=float(truth_loss),
        price=exact.price,
        local_evaluations=float(exact.evaluations),
    )
    return [found[name] for name in EXACT_MEASURES], exact.masks[0]


@dataclass(frozen=True)
class CriteriaConfig:
    """Part 1 on one cell: every criterion on the first ``subsamples``
    subsamples of ``cell`` (all of them when None). ``data_sha256`` pins
    the files (``data_digest``); ``minimiser_limit`` bounds the DAGs that
    may tie a minimum."""

    cell: Cell = MAIN
    data_sha256: str = ""
    seed: int = SEED
    subsamples: int | None = None
    criteria: tuple = CRITERIA
    minimiser_limit: int = MINIMISER_LIMIT
    sources: ClassVar[tuple] = SOURCES

    def __post_init__(self):
        _check_criteria(self.criteria)
        if self.subsamples is not None and not (
            1 <= self.subsamples <= self.cell.subsamples
        ):
            raise ValueError(f"{self.cell.key} has {self.cell.subsamples}")

    @property
    def count(self):
        if self.subsamples is None:
            return self.cell.subsamples
        return self.subsamples


def criteria_config(cell, data=None, **settings):
    """``CriteriaConfig`` pinned to the files of the data directory."""
    digest = data_digest(data_directory(data))
    return CriteriaConfig(cell=cell, data_sha256=digest, **settings)


def _criteria_layout(config):
    size, count = config.cell.space.size, len(config.criteria)
    return {
        "index": -1,
        "digest": "",
        "true_mask": np.zeros(size, dtype=bool),
        "failed": np.zeros(count, dtype=bool),
        "measures": np.full((count, len(EXACT_MEASURES)), np.nan),
        "first_minimiser": np.zeros((count, size), dtype=bool),
    }


def criteria_task(config, directory, index):
    """Every criterion on subsample ``index`` of the cell."""
    task = (config.cell.key, index)
    values = _criteria_layout(config)
    values["index"] = index
    dataset, cause = attempt(_dataset, config, directory, index)
    if cause is not None:
        values["failed"][:] = True
        return TaskResult(task, values, [Failure(task, "subsample", cause)])
    values["true_mask"][:] = dataset.true_mask
    values["digest"] = dataset_digest(dataset)
    scorers, failures = {}, []
    for number, criterion in enumerate(config.criteria):
        key = (criterion.options, criterion.hidden)
        if key not in scorers:
            scorers[key] = attempt(
                scorer_of, dataset, criterion, config.seed, index
            )
        scorer, cause = scorers[key]
        if cause is None:
            found, cause = attempt(
                criterion_values,
                scorer,
                criterion,
                dataset,
                config.minimiser_limit,
            )
        if cause is not None:
            values["failed"][number] = True
            failures.append(Failure(task, criterion.name, cause))
            continue
        values["measures"][number], values["first_minimiser"][number] = found
    return TaskResult(task, values, failures)


def _record(config):
    cell = config.cell
    return {
        "cell": cell.key,
        "label": cell.label,
        "variables": list(cell.variables),
        "experiments": list(cell.experiments),
        "edges": [list(edge) for edge in cell.space.edges],
        "data": {
            "dataset": DATASET,
            "citation": CITATION,
            "truth": TRUTH_SOURCE,
        },
    }


def run_criteria(config, workers, say=None, data=None):
    """Part 1 on the cell of ``config`` (part 4 with a ``PriceConfig``):
    arrays with a row per subsample and a record with the failures."""
    directory = data_directory(data)
    check_data(directory, config.data_sha256)
    task = partial(criteria_task, config, directory)
    results = run_tasks(task, list(range(config.count)), workers, say)
    record = {
        **_record(config),
        "failures": failure_records(results),
        "criteria": [criterion.name for criterion in config.criteria],
        "measures": list(EXACT_MEASURES),
    }
    return stack(results), record


@dataclass(frozen=True)
class PriceConfig:
    """Part 4 on one cell: every likelihood of ``likelihoods`` at every
    total price of ``factors`` and with W, on the first ``subsamples``
    subsamples of ``cell`` (all of them when None) or, with ``tuning``,
    of the ``TUNING_SUBSAMPLES`` tuning subsamples. ``data_sha256`` and
    ``minimiser_limit`` as in ``CriteriaConfig``."""

    cell: Cell = MAIN
    data_sha256: str = ""
    tuning: bool = False
    subsamples: int | None = None
    likelihoods: tuple = PRICE_LIKELIHOODS
    factors: tuple = PRICE_FACTORS
    minimiser_limit: int = MINIMISER_LIMIT
    sources: ClassVar[tuple] = SOURCES

    def __post_init__(self):
        factors = list(self.factors)
        if factors != sorted(set(factors)):
            raise ValueError(f"The factors {factors} must increase")
        # The tables set every price against plain BIC and the price
        # declared in advance, and a tie of the tuning keeps plain BIC.
        if not {DEFAULT_FACTOR, DECLARED_FACTOR} <= set(factors):
            raise ValueError(
                f"The factors must hold {DEFAULT_FACTOR:g} and "
                f"{DECLARED_FACTOR:g}"
            )
        _check_criteria(self.criteria)
        available = TUNING_SUBSAMPLES if self.tuning else self.cell.subsamples
        if self.subsamples is not None and not (
            1 <= self.subsamples <= available
        ):
            raise ValueError(f"There are {available} subsamples to take")

    @property
    def seed(self):
        return TUNING_SEED if self.tuning else SEED

    @property
    def count(self):
        if self.subsamples is not None:
            return self.subsamples
        return TUNING_SUBSAMPLES if self.tuning else self.cell.subsamples

    @property
    def criteria(self):
        return price_criteria(self.likelihoods, self.factors)


def price_config(cell, data=None, **settings):
    """``PriceConfig`` pinned to the files of the data directory."""
    digest = data_digest(data_directory(data))
    return PriceConfig(cell=cell, data_sha256=digest, **settings)


def run_prices(config, workers, say=None, data=None):
    """Part 4 on the cell of ``config``, run as part 1; the record also
    names, for each column, the criterion of part 1 that it repeats."""
    arrays, record = run_criteria(config, workers, say, data)
    record.update(
        tuning=config.tuning,
        seed=config.seed,
        likelihoods=[likelihood.name for likelihood in config.likelihoods],
        factors=list(config.factors),
        part_1=part_one_names(config.criteria),
    )
    return arrays, record


@dataclass(frozen=True)
class SearchPlan:
    """A criterion and the methods (``experiment_search.Method``) run
    under it."""

    criterion: Criterion
    methods: tuple


@dataclass(frozen=True)
class SearchConfig:
    """Part 2: the plans on the first ``subsamples`` subsamples of
    ``cell``. Every plan names the same methods in the same order; their
    settings may differ. B = ``budget`` distinct graphs per method, at
    most ``cap`` B proposals; the samplers drop the first ``burn_in`` of
    their states; random starts take each edge of a random order with
    ``start_probability``."""

    plans: tuple
    data_sha256: str = ""
    cell: Cell = MAIN
    seed: int = SEED
    subsamples: int = 100
    budget: int = 2048
    burn_in: float = 0.25
    start_probability: float = 0.5
    cap: int = SECOND_CAP
    minimiser_limit: int = MINIMISER_LIMIT
    sources: ClassVar[tuple] = SOURCES

    def __post_init__(self):
        if not self.plans:
            raise ValueError("Give at least one criterion with its methods")
        _check_criteria([plan.criterion for plan in self.plans])
        names = {tuple(m.name for m in plan.methods) for plan in self.plans}
        if len(names) != 1 or not next(iter(names)):
            raise ValueError("Every plan needs the same methods by name")
        if not 1 <= self.subsamples <= self.cell.subsamples:
            raise ValueError(f"{self.cell.key} has {self.cell.subsamples}")
        largest = max(m.members for p in self.plans for m in p.methods)
        if largest >= self.budget:
            raise ValueError(
                f"B = {self.budget} leaves no graph beyond the {largest} "
                "starting graphs of a population"
            )

    @property
    def methods(self):
        return [method.name for method in self.plans[0].methods]


def search_plans(tuned):
    """The plans of part 2: MH with the uniform and the locally balanced
    proposal, population MH, the two genetic algorithms and greedy search
    of the second version of experiment 3. ``tuned`` maps hidden targets
    (True, False) to the genetic algorithms tuned there for that target."""
    return tuple(
        SearchPlan(
            criterion,
            (MH_UNIFORM, MH_LOCALLY_BALANCED, POPULATION_MH)
            + tuple(tuned[criterion.hidden])
            + (GREEDY,),
        )
        for criterion in SEARCH_CRITERIA
    )


def search_config(plans, data=None, **settings):
    """``SearchConfig`` pinned to the files of the data directory."""
    digest = data_digest(data_directory(data))
    return SearchConfig(plans=plans, data_sha256=digest, **settings)


def starts(config, space, index):
    """The empty graph and random DAGs, as many as the largest method
    needs; every method takes the first ones it needs."""
    rng = stream(config.seed, FAMILY, index, STARTS)
    most = max(m.members for plan in config.plans for m in plan.methods)
    return [space.empty()] + [
        random_dag(space, rng, config.start_probability)
        for _ in range(most - 1)
    ]


SEARCH_MEASURES = (
    "evaluations",
    "capped",
    "proposals",
    "best_loss",
    "hit_evaluations",
    "hit_computations",
    "computations",
    "seconds",
    "exact",
    "hamming",
    "chosen_minimiser",
    "distinct",
    "kept",
    "chosen_ties",
)
REFERENCE_MEASURES = ("minimum", "minimisers", "unique", "truth_loss", "price")


def choice_measures(space, masks, losses, truth):
    """The final choice of a search, the graph of the lowest loss among
    the evaluated ``masks``, against the published graph ``truth``.

    When k distinct graphs tie that loss, by the tolerance of the exact
    minimum (``experiment_search.uniform_pick``), the loss cannot choose
    among them, and which comes first depends on the order in which they
    were evaluated. ``exact``: k = 1 and that graph is the published one,
    the strict rule by which a criterion is scored (``unique``: the
    minimum is unique and is the published graph); a uniform pick among
    the k graphs is the published one with chance 1 exactly then.
    ``hamming``: the mean structural Hamming distance of the k graphs to
    the published graph; ``chosen_ties``: k."""
    pick = uniform_pick(space, masks, losses, truth)
    return {
        "exact": float(pick["exact_pick"] == 1),
        "hamming": pick["hamming_pick"],
        "chosen_ties": pick["chosen_ties"],
    }


def run_method(
    method, criterion, seen, exact, effects, starting, config, index
):
    """One method under one criterion on one subsample (``seen``, with the
    targets as the criterion sees them), with a fresh scorer, until B
    distinct graphs or the cap; returns the measures, the chosen graph and
    the edge frequencies of the kept states and of the final population."""
    scorer = DagScorer(
        seen, criterion.options, stream(config.seed, FAMILY, index, SCORING)
    )
    price, budget = exact.price, config.budget

    def loss(mask):
        return scorer.loss(mask) + price * sum(mask)

    tracker = Tracker(loss, lambda: scorer.computation_count)
    runner = RUNNERS[method.kind](
        method,
        seen.space,
        tracker,
        stream(config.seed, FAMILY, index, SEARCH),
        starting,
        Setting(scorer, effects, config.start_probability, budget),
    )
    proposals, begin = 0, time.perf_counter()
    while tracker.evaluations < budget and proposals < config.cap * budget:
        made = runner.advance()
        # A round may end in its first step when the budget ends there;
        # any other round without a proposal would never end.
        if made == 0 and tracker.evaluations < budget:
            raise RuntimeError(f"{method.name} made no proposal in a round")
        proposals += made
    seconds = time.perf_counter() - begin
    trace = tracker.trace()
    if trace.evaluations > budget:
        raise RuntimeError(
            f"{method.name} evaluated {trace.evaluations} graphs with a "
            f"limit of {budget}"
        )
    exact.check(seen.space, trace.masks, trace.losses)
    hits = np.flatnonzero(reaches(trace.losses, exact.minimum))
    # The stored choice is the first graph of the lowest loss in the order
    # of evaluation; its measures (``choice_measures``) do not depend on
    # that order.
    chosen = int(np.argmin(trace.losses))
    choice = trace.masks[chosen]
    population = runner.population()
    sampled = method.kind in SAMPLING_KINDS
    samples = runner.samples(config.burn_in) if sampled else None
    measures = {
        "evaluations": trace.evaluations,
        "capped": float(trace.evaluations < budget),
        "proposals": proposals,
        "best_loss": float(trace.losses[chosen]),
        # Never reached within the budget: censored at B + 1.
        "hit_evaluations": hits[0] + 1 if len(hits) else budget + 1,
        "hit_computations": trace.fits[hits[0]] if len(hits) else np.nan,
        "computations": scorer.computation_count,
        "seconds": seconds,
        **choice_measures(
            seen.space, trace.masks, trace.losses, seen.true_mask
        ),
        "chosen_minimiser": float(
            reaches(trace.losses[chosen], exact.minimum)
        ),
        "distinct": population_diversity(population).distinct,
        "kept": len(samples) if sampled else np.nan,
    }
    found = {
        "measures": [float(measures[name]) for name in SEARCH_MEASURES],
        "choice": choice,
        "final_edges": population.mean(axis=0),
    }
    if sampled:
        found["sample_edges"] = samples.mean(axis=0)
    return found


def _search_layout(config):
    size = config.cell.space.size
    plans, methods = len(config.plans), len(config.methods)
    return {
        "index": -1,
        "digest": "",
        "true_mask": np.zeros(size, dtype=bool),
        "reference_failed": np.zeros(plans, dtype=bool),
        "reference": np.full((plans, len(REFERENCE_MEASURES)), np.nan),
        "reference_first": np.zeros((plans, size), dtype=bool),
        "failed": np.zeros((plans, methods), dtype=bool),
        "measures": np.full((plans, methods, len(SEARCH_MEASURES)), np.nan),
        "choice": np.zeros((plans, methods, size), dtype=bool),
        "sample_edges": np.full((plans, methods, size), np.nan),
        "final_edges": np.full((plans, methods, size), np.nan),
    }


def _reference(config, dataset, criterion, index):
    """The exact minimum of the plan's criterion, its measures and the
    effect tests on the data as the criterion sees them."""
    scorer = scorer_of(dataset, criterion, config.seed, index)
    exact = exact_criterion(scorer, criterion, config.minimiser_limit)
    truth = np.array(dataset.true_mask)
    found = {
        "minimum": exact.minimum,
        "minimisers": float(len(exact.masks)),
        "unique": float(
            len(exact.masks) == 1 and np.array_equal(exact.masks[0], truth)
        ),
        "truth_loss": float(exact.losses(scorer.space, [truth])[0]),
        "price": exact.price,
    }
    effects = effect_tests(scorer.dataset).significant
    return exact, [found[name] for name in REFERENCE_MEASURES], effects


def search_task(config, directory, index):
    """Every plan on subsample ``index``."""
    task = (config.cell.key, index)
    values = _search_layout(config)
    values["index"] = index
    dataset, cause = attempt(_dataset, config, directory, index)
    if cause is not None:
        values["reference_failed"][:] = True
        values["failed"][:] = True
        return TaskResult(task, values, [Failure(task, "subsample", cause)])
    values["true_mask"][:] = dataset.true_mask
    values["digest"] = dataset_digest(dataset)
    starting = starts(config, dataset.space, index)
    failures = []
    for number, plan in enumerate(config.plans):
        name = plan.criterion.name
        found, cause = attempt(
            _reference, config, dataset, plan.criterion, index
        )
        if cause is not None:
            values["reference_failed"][number] = True
            values["failed"][number] = True
            failures.append(Failure(task, f"exact, {name}", cause))
            continue
        exact, values["reference"][number], effects = found
        values["reference_first"][number] = exact.masks[0]
        seen = hide_targets(dataset) if plan.criterion.hidden else dataset
        for column, method in enumerate(plan.methods):
            found, cause = attempt(
                run_method,
                method,
                plan.criterion,
                seen,
                exact,
                effects,
                starting,
                config,
                index,
            )
            if cause is not None:
                values["failed"][number, column] = True
                failures.append(Failure(task, f"{method.name}, {name}", cause))
                continue
            for key, value in found.items():
                values[key][number, column] = value
    return TaskResult(task, values, failures)


def run_search(config, workers, say=None, data=None):
    """Part 2: arrays with a row per subsample and a record with the
    failures."""
    directory = data_directory(data)
    check_data(directory, config.data_sha256)
    task = partial(search_task, config, directory)
    results = run_tasks(task, list(range(config.subsamples)), workers, say)
    record = {
        **_record(config),
        "failures": failure_records(results),
        "criteria": [plan.criterion.name for plan in config.plans],
        "methods": config.methods,
        "measures": list(SEARCH_MEASURES),
        "reference_measures": list(REFERENCE_MEASURES),
    }
    return stack(results), record
