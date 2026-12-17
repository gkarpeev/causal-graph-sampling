"""Real sensor data with a known causal graph: the light tunnel of the
causal chambers.

J. L. Gamella, J. Peters, P. Bühlmann, "Causal chambers as a real-world
physical testbed for AI methodology", Nature Machine Intelligence 7(1),
107-118 (2025), doi:10.1038/s42256-024-00964-x; dataset
``lt_interventions_standard_v1``, licence CC BY 4.0.

The tunnel has a light source (brightness of its red, green and blue
LEDs), two polarisers at set angles pol_1 and pol_2, six small LEDs l_jk
and sensors: the current drawn by the source, the measured angles of the
polarisers and three pairs of infrared and visible light sensors ir_j,
vis_j (the third pair behind both polarisers). The other variables are
parameters of the sensors (oversampling rate, reference voltage, diode
size, exposure time). In the published graph (``TRUE_CHILDREN``) every
manipulable variable is a root and every sensor a sink: the graph is
bipartite, without mediators.

One CSV file per experiment, 46 columns: the 38 chamber variables and
eight columns of bookkeeping. In ``uniform_reference`` (10 000 rows) every
actuator is drawn uniformly and the sensor parameters are fixed; each of
the 58 other experiments (1000 rows) shifts the distribution of one
manipulable variable, named in the file name ``uniform_<variable>_
<strength>``, and draws everything else as the reference does. The files
call the oversampling rates of the angle sensors ``osr_angle_1`` and
``osr_angle_2`` where the dataset page writes ``osr_1`` and ``osr_2``.
The column ``intervention`` marks a measurement taken right after the
chamber variables were set (paper, Methods); here every measurement
follows a new setting, so it is 1 on every row and cannot name the
target. The name is checked against the columns whose distribution moved
instead (``check_experiment``).

Regimes for a list of variables (``chambers_dataset``). An experiment on
a listed variable sets it from outside: a ``"do"`` regime with that
target. An experiment on an unlisted variable, such as the exposure time
t_ir_1 of the listed sensor ir_1, changes the mechanism of the listed
children of that variable. For the score this means that the regime must
not enter their fits and tells nothing about the edges into them, which
is exactly how ``scoring`` treats the targets of a ``"do"`` regime, so it
becomes a ``"do"`` regime with those children as targets. A kind of its
own for a changed mechanism would name it better and act on the score in
the same way. An experiment on a variable without a child in the list
changes nothing the list shows and is refused.
"""

import csv
import hashlib
import json
from collections.abc import Mapping
from dataclasses import dataclass
from pathlib import Path

import numpy as np
from scipy.stats import ks_2samp

from .data import DO, Dataset, Regime

DATASET = "lt_interventions_standard_v1"
CITATION = (
    "J. L. Gamella, J. Peters, P. Bühlmann. Causal chambers as a "
    "real-world physical testbed for AI methodology. Nature Machine "
    "Intelligence 7(1), 107-118 (2025), doi:10.1038/s42256-024-00964-x. "
    "Dataset lt_interventions_standard_v1, licence CC BY 4.0."
)
# The true graph below is this file, row by row (row i, column j non-zero
# means i -> j): 38 variables, 57 edges.
TRUTH_SOURCE = (
    "https://github.com/juangamella/causal-chamber-package, commit "
    "2fe32e50fec3012e1db35ebb041fa0b145556c5a, "
    "causalchamber/ground_truth/adjacencies/adjacency_lt_standard.csv"
)

# The chamber variables in the order of the files and of that matrix.
VARIABLES = tuple(
    "red green blue osr_c v_c current pol_1 pol_2 osr_angle_1 osr_angle_2 "
    "v_angle_1 v_angle_2 angle_1 angle_2 ir_1 vis_1 ir_2 vis_2 ir_3 vis_3 "
    "l_11 l_12 l_21 l_22 l_31 l_32 diode_ir_1 diode_vis_1 diode_ir_2 "
    "diode_vis_2 diode_ir_3 diode_vis_3 t_ir_1 t_vis_1 t_ir_2 t_vis_2 "
    "t_ir_3 t_vis_3".split()
)
COLUMNS = (
    ("timestamp", "config", "counter", "flag", "intervention")
    + VARIABLES
    + ("camera", "v_board", "v_reg")
)
_LIGHT = ("current", "ir_1", "vis_1", "ir_2", "vis_2", "ir_3", "vis_3")
# Children of each variable that has any, from TRUTH_SOURCE.
TRUE_CHILDREN = {
    "red": _LIGHT,
    "green": _LIGHT,
    "blue": _LIGHT,
    "osr_c": ("current",),
    "v_c": ("current",),
    "pol_1": ("angle_1", "ir_3", "vis_3"),
    "pol_2": ("angle_2", "ir_3", "vis_3"),
    "osr_angle_1": ("angle_1",),
    "osr_angle_2": ("angle_2",),
    "v_angle_1": ("angle_1",),
    "v_angle_2": ("angle_2",),
    "l_11": ("ir_1", "vis_1"),
    "l_12": ("ir_1", "vis_1"),
    "l_21": ("ir_2", "vis_2"),
    "l_22": ("ir_2", "vis_2"),
    "l_31": ("ir_3", "vis_3"),
    "l_32": ("ir_3", "vis_3"),
    "diode_ir_1": ("ir_1",),
    "diode_vis_1": ("vis_1",),
    "diode_ir_2": ("ir_2",),
    "diode_vis_2": ("vis_2",),
    "diode_ir_3": ("ir_3",),
    "diode_vis_3": ("vis_3",),
    "t_ir_1": ("ir_1",),
    "t_vis_1": ("vis_1",),
    "t_ir_2": ("ir_2",),
    "t_vis_2": ("vis_2",),
    "t_ir_3": ("ir_3",),
    "t_vis_3": ("vis_3",),
}
TRUE_EDGES = tuple(
    (parent, child)
    for parent, children in TRUE_CHILDREN.items()
    for child in children
)
MANIPULABLE = tuple(TRUE_CHILDREN)
SENSORS = tuple(v for v in VARIABLES if v not in TRUE_CHILDREN)
# Manipulable variables drawn at random in the reference; the others are
# sensor parameters, fixed there.
ACTUATORS = ("red", "green", "blue", "pol_1", "pol_2") + tuple(
    v for v in VARIABLES if v.startswith("l_")
)
PARAMETERS = tuple(v for v in MANIPULABLE if v not in ACTUATORS)

REFERENCE = "uniform_reference"
PREFIX = "uniform_"
# Strengths of the experiments on each manipulable variable, from the
# table of the dataset page, in increasing size of the shift.
_TWO = ("mid", "strong")
_THREE = ("weak", "mid", "strong")
STRENGTHS = {
    "red": _TWO,
    "green": _TWO,
    "blue": _TWO,
    "osr_c": _THREE,
    "v_c": _TWO,
    "pol_1": _TWO,
    "pol_2": _TWO,
    "osr_angle_1": _THREE,
    "osr_angle_2": _THREE,
    "v_angle_1": _TWO,
    "v_angle_2": _TWO,
    **{led: ("mid",) for led in ACTUATORS if led.startswith("l_")},
    **{f"diode_ir_{j}": _TWO for j in (1, 2, 3)},
    **{f"diode_vis_{j}": ("mid",) for j in (1, 2, 3)},
    **{f"t_{band}_{j}": _THREE for band in ("ir", "vis") for j in (1, 2, 3)},
}
EXPERIMENTS = (REFERENCE,) + tuple(
    f"{PREFIX}{variable}_{strength}"
    for variable, strengths in STRENGTHS.items()
    for strength in strengths
)
REFERENCE_ROWS = 10_000
EXPERIMENT_ROWS = 1_000
CONFIGURATION = "standard"
MANIFEST = "manifest.json"
# A Kolmogorov-Smirnov p-value below this says that a column moved. The
# dataset needs 58 x 38 tests: at this level a false alarm anywhere has a
# chance below 0.3 % (Bonferroni), while every published shift of a
# manipulable variable gives p-values below 1e-100.
CHANGE_LEVEL = 1e-6
ALL = "all"


def experiment_target(name):
    """(variable, strength) of an experiment from its file name, and
    (None, None) for the reference; an error for any other name."""
    if name == REFERENCE:
        return None, None
    variable, _, strength = name.removeprefix(PREFIX).rpartition("_")
    if not name.startswith(PREFIX) or strength not in STRENGTHS.get(
        variable, ()
    ):
        raise ValueError(f"{name!r} is not an experiment of {DATASET}")
    return variable, strength


def published_rows(name):
    return REFERENCE_ROWS if name == REFERENCE else EXPERIMENT_ROWS


def true_adjacency(variables):
    """The true graph induced on ``variables``: A[j, i] for j -> i."""
    variables = _checked_variables(variables)
    position = {name: index for index, name in enumerate(variables)}
    adjacency = np.zeros((len(variables), len(variables)), dtype=bool)
    for parent, child in TRUE_EDGES:
        if parent in position and child in position:
            adjacency[position[parent], position[child]] = True
    return adjacency


def _checked_variables(variables):
    variables = tuple(variables)
    unknown = [name for name in variables if name not in VARIABLES]
    if unknown:
        raise ValueError(f"Not chamber variables: {', '.join(unknown)}")
    if not variables or len(set(variables)) != len(variables):
        raise ValueError("Variables must be distinct and not empty")
    return variables


def listed_children(name, variables):
    """Listed children of the variable an experiment acts on: what the
    experiment can change among ``variables``."""
    target, _ = experiment_target(name)
    if target is None:
        raise ValueError("The reference is not an intervention")
    return tuple(c for c in TRUE_CHILDREN[target] if c in variables)


def regime_targets(name, variables):
    """Targets, among ``variables``, of the ``"do"`` regime that an
    experiment becomes (see the module docstring)."""
    variables = _checked_variables(variables)
    target, _ = experiment_target(name)
    children = listed_children(name, variables)
    if not children:
        raise ValueError(
            f"{name} acts on {target}, and no listed variable depends on "
            "it: the regime would show the reference distribution"
        )
    chosen = (target,) if target in variables else children
    return tuple(variables.index(node) for node in chosen)


def informative_experiments(variables, names=EXPERIMENTS):
    """The experiments among ``names`` that ``chambers_dataset`` accepts
    for ``variables``: those whose variable has a listed child."""
    variables = _checked_variables(variables)
    return tuple(
        name
        for name in names
        if name != REFERENCE and listed_children(name, variables)
    )


def sha256(path):
    digest = hashlib.sha256()
    with open(path, "rb") as stream:
        for chunk in iter(lambda: stream.read(1 << 20), b""):
            digest.update(chunk)
    return digest.hexdigest()


def write_manifest(directory, source):
    """Write ``manifest.json`` into ``directory``: the dataset, ``source``
    (where the files came from) and the sha256 of every CSV file there.
    ``read_experiments`` checks each file against it before parsing."""
    directory = Path(directory)
    files = {
        path.name: sha256(path) for path in sorted(directory.glob("*.csv"))
    }
    record = {"dataset": DATASET, "source": source, "files": files}
    (directory / MANIFEST).write_text(
        json.dumps(record, indent=1) + "\n", encoding="utf-8"
    )


def _checked_path(directory, name, manifest):
    """Path of an experiment's file whose sha256 matches the manifest."""
    file = f"{name}.csv"
    path = directory / file
    if file not in manifest["files"]:
        raise ValueError(f"{file} is not listed in {directory / MANIFEST}")
    if not path.is_file():
        raise FileNotFoundError(f"{path} is missing")
    found = sha256(path)
    if found != manifest["files"][file]:
        raise ValueError(
            f"{path} differs from the manifest: sha256 {found}, expected "
            f"{manifest['files'][file]}"
        )
    return path


def _manifest(directory):
    path = directory / MANIFEST
    if not path.is_file():
        raise FileNotFoundError(
            f"{path} is missing: fetch the data with "
            "scripts/fetch_q1_chambers.py, which verifies the archive"
        )
    manifest = json.loads(path.read_text(encoding="utf-8"))
    if manifest.get("dataset") != DATASET:
        raise ValueError(f"{path} describes {manifest.get('dataset')!r}")
    return manifest


@dataclass(frozen=True, eq=False)
class Experiment:
    """One checked file: ``values`` (rows x 38) of the chamber variables
    in the order of ``VARIABLES``, the target and strength that the name
    gives, and ``flag``, the number of the experiment in the run."""

    name: str
    target: str | None
    strength: str | None
    values: np.ndarray
    flag: float

    def column(self, variable):
        return self.values[:, VARIABLES.index(variable)]


def _rows_of(path):
    with open(path, newline="", encoding="utf-8") as handle:
        reader = csv.reader(handle)
        header = tuple(next(reader, ()))
        if header != COLUMNS:
            missing = [c for c in COLUMNS if c not in header]
            extra = [c for c in header if c not in COLUMNS]
            raise ValueError(
                f"{path} has other columns than {DATASET}: missing "
                f"{missing}, extra {extra}, or another order"
            )
        rows = list(reader)
    short = [n for n, row in enumerate(rows, 2) if len(row) != len(COLUMNS)]
    if short:
        raise ValueError(f"{path}: line {short[0]} has the wrong field count")
    return rows


def _parse(path, name, expected_rows):
    """The checked rows of one file as an ``Experiment``."""
    rows = _rows_of(path)
    if len(rows) != expected_rows:
        raise ValueError(
            f"{path} has {len(rows)} rows, {DATASET} has {expected_rows}"
        )
    config = COLUMNS.index("config")
    if any(row[config] != CONFIGURATION for row in rows):
        raise ValueError(f"{path}: a row is not of the standard tunnel")
    numeric = [k for k in range(len(COLUMNS)) if k != config]
    try:
        table = np.array([[row[k] for k in numeric] for row in rows], float)
    except ValueError as error:
        raise ValueError(f"{path} has a value that is not a number") from error
    if not np.all(np.isfinite(table)):
        raise ValueError(f"{path} has a value that is not finite")
    names = [COLUMNS[k] for k in numeric]
    intervention = table[:, names.index("intervention")]
    if np.any(intervention != 1):
        raise ValueError(
            f"{path}: a row was not measured right after a new setting "
            "(intervention != 1), so the rows are not independent draws"
        )
    flags = np.unique(table[:, names.index("flag")])
    if len(flags) != 1:
        raise ValueError(f"{path} mixes the flags {flags.tolist()}")
    values = table[:, [names.index(v) for v in VARIABLES]]
    values.setflags(write=False)
    target, strength = experiment_target(name)
    return Experiment(name, target, strength, values, float(flags[0]))


def changed_variables(reference, experiment, level=CHANGE_LEVEL):
    """Chamber variables whose distribution moved from the reference to
    the experiment: a constant that took another value, or a two-sample
    Kolmogorov-Smirnov p-value below ``level``."""
    changed = []
    for index, variable in enumerate(VARIABLES):
        before = reference.values[:, index]
        after = experiment.values[:, index]
        if np.ptp(before) == 0 and np.ptp(after) == 0:
            moved = before[0] != after[0]
        else:
            moved = ks_2samp(before, after).pvalue < level
        if moved:
            changed.append(variable)
    return tuple(changed)


def check_experiment(reference, experiment, level=CHANGE_LEVEL):
    """The variable the name gives must be the only manipulable variable
    that moved, and every sensor that moved must be its child in the true
    graph; returns the sensors that moved."""
    changed = changed_variables(reference, experiment, level)
    manipulated = tuple(v for v in changed if v in TRUE_CHILDREN)
    if manipulated != (experiment.target,):
        raise ValueError(
            f"{experiment.name} names {experiment.target}, but the "
            f"manipulable variables that moved are {manipulated}"
        )
    sensors = tuple(v for v in changed if v not in TRUE_CHILDREN)
    children = TRUE_CHILDREN[experiment.target]
    strangers = [s for s in sensors if s not in children]
    if strangers:
        raise ValueError(
            f"In {experiment.name} the sensors {strangers} moved, which "
            f"the true graph does not make children of {experiment.target}"
        )
    return sensors


def _shift(reference, experiment):
    target = experiment.target
    return abs(
        np.median(experiment.column(target))
        - np.median(reference.column(target))
    )


def _check_strengths(reference, experiments):
    """Within each variable the shift of its median must grow with the
    strength the names give."""
    for variable, strengths in STRENGTHS.items():
        found = [
            experiments[f"{PREFIX}{variable}_{strength}"]
            for strength in strengths
            if f"{PREFIX}{variable}_{strength}" in experiments
        ]
        shifts = [_shift(reference, experiment) for experiment in found]
        if any(b <= a for a, b in zip(shifts, shifts[1:])):
            raise ValueError(
                f"The shifts of {variable} do not grow with the strength: "
                + ", ".join(
                    f"{e.strength} {s:g}" for e, s in zip(found, shifts)
                )
            )


def read_experiments(directory, names=EXPERIMENTS, rows=None):
    """Checked experiments of a directory of extracted files, by name.

    Every file is first checked against the manifest that
    ``write_manifest`` left there (``scripts/fetch_q1_chambers.py``
    writes it once it has verified the archive), then parsed: the 46
    columns in the published order, the published number of rows
    (``rows`` maps a name to another count, for test files), the standard
    configuration, ``intervention`` = 1 and one flag on every row, flags
    distinct between files. The reference is always read: every other
    experiment is checked against it (``check_experiment``), and the
    shifts must grow with the strength.
    """
    directory = Path(directory)
    names = tuple(dict.fromkeys((REFERENCE,) + tuple(names)))
    rows = {} if rows is None else dict(rows)
    manifest = _manifest(directory)
    experiments = {
        name: _parse(
            _checked_path(directory, name, manifest),
            name,
            rows.get(name, published_rows(name)),
        )
        for name in names
    }
    flags = [experiment.flag for experiment in experiments.values()]
    if len(set(flags)) != len(flags):
        raise ValueError(f"Two files of {directory} share a flag: {flags}")
    reference = experiments[REFERENCE]
    for name in names[1:]:
        check_experiment(reference, experiments[name])
    _check_strengths(reference, experiments)
    return experiments


def _subsample(experiment, count, rng):
    """``count`` rows drawn without replacement, in file order."""
    available = len(experiment.values)
    if not 2 <= count <= available:
        raise ValueError(
            f"{experiment.name} has {available} rows; {count} were asked"
        )
    return np.sort(rng.choice(available, size=count, replace=False))


def _admissible(admissible, count):
    if isinstance(admissible, str):
        if admissible != ALL:
            raise ValueError(f"{admissible!r} is not {ALL!r} or a matrix")
        return ~np.eye(count, dtype=bool)
    return np.asarray(admissible, dtype=bool)


def chambers_dataset(
    source,
    variables,
    experiments,
    rng,
    observational=300,
    interventional=100,
    standardise=True,
    admissible=ALL,
):
    """A ``Dataset`` of ``variables`` from the light tunnel.

    ``source`` is the directory of the extracted files, or what
    ``read_experiments`` read from it, so that many datasets drawn from
    the same files read them once. Regime 0 holds ``observational`` rows
    of the reference drawn without replacement; each of ``experiments``
    gives a ``"do"`` regime of ``interventional`` rows of its file, with
    the targets of ``regime_targets``. ``standardise`` centres and scales
    every regime by the mean and the standard deviation of regime 0, as
    ``scm.make_dataset`` does. ``admissible`` is ``"all"`` (every ordered
    pair) or a matrix. The truth is the induced graph of
    ``true_adjacency``; true weights are not known for real data.
    """
    variables = _checked_variables(variables)
    experiments = tuple(experiments)
    if REFERENCE in experiments or len(set(experiments)) != len(experiments):
        raise ValueError("Give distinct experiments other than the reference")
    targets = [regime_targets(name, variables) for name in experiments]
    if not isinstance(source, Mapping):
        source = read_experiments(source, experiments)
    columns = [VARIABLES.index(v) for v in variables]
    reference = source[REFERENCE]
    fixed = [v for v in variables if np.ptp(reference.column(v)) == 0]
    if fixed:
        raise ValueError(
            f"{fixed} are constant in {REFERENCE}: a sensor parameter is "
            "fixed there, so no model of regime 0 can contain it"
        )
    rows = reference.values[_subsample(reference, observational, rng)]
    regimes = [Regime(rows[:, columns])]
    for name, chosen in zip(experiments, targets):
        rows = source[name].values[
            _subsample(source[name], interventional, rng)
        ]
        regimes.append(Regime(rows[:, columns], chosen, DO))
    if standardise:
        centre = regimes[0].samples.mean(axis=0)
        scale = regimes[0].samples.std(axis=0, ddof=1)
        regimes = [
            Regime((r.samples - centre) / scale, r.targets, r.kind)
            for r in regimes
        ]
    return Dataset(
        names=variables,
        regimes=tuple(regimes),
        admissible=_admissible(admissible, len(variables)),
        true_adjacency=true_adjacency(variables),
    )
