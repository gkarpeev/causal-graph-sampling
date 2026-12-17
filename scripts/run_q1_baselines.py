"""Run the established methods on the datasets of experiments 1 and 3, and
of other families, and write their tables next to the paper's criteria.

    .venv-baselines/bin/python -I scripts/run_q1_baselines.py
        [--quick] [--workers N] [--rerun] [--tables] [--part NAME ...]
        [--family NAME [--data DIR]]

The methods' packages live in .venv-baselines (environment-q1-baselines.txt),
never in the project's .venv, which is why the script puts src on the path
itself: -I, needed where the script reads downloaded files, ignores
PYTHONPATH. Parts, saved to results/q1 (results/q1/quick with --quick) as
<part>.npz and <part>.json:

* baselines_tune_n5, baselines_tune_n8, baselines_tune_n10: every point of
  the tuning grids on 30 datasets of their own seed (``TUNING_SEED``): the
  base condition of experiment 1, and the condition of experiment 3 with
  known targets on 8 and 10 nodes;
* baselines_e1: the defaults and the tuned settings on the datasets of
  experiment 1, every condition, and the baselines that are never tuned;
* baselines_e3_n8, baselines_e3_n10: the same on the datasets of
  experiment 3, known and hidden targets.

--family chambers runs instead family IV, the light tunnel: a part per
cell (baselines_chambers_main, _colours, _large, _channels) on every
subsample of the cell (two with --quick), every method with its published
setting; on the cells of ``experiment_chambers.PRICE_CELLS`` (main,
colours, large) the methods with a BIC price also run at the multiples
``PRICE_FACTORS`` of it, a price curve, and at the same multiples on the
tuning subsamples of the cell (baselines_chambers_tune_<cell>, 30, two
with --quick), where the price of each method is chosen. DIR is the
directory of the extracted files, by default the one that
DAGSELECT_CHAMBERS_DIR names. Its tables, next to the stored parts of the
paper's criteria on the same subsamples (results/q1/chambers_<cell>), go
to baselines_chambers_tables.md and baselines_chambers_tables.json; when
the parts of the paper's criteria at every price are saved and current in
the same directory (chambers_prices_<cell> and chambers_prices_tune_<cell>,
scripts/run_q1_chambers.py), a joint table sets both sides side by side,
each at the price chosen by the same rule; when part 5 of the tunnel
(chambers_shift_<cell>) is saved and current there, a table sets the
greedy answer of GnIES with every variable declared intervened against
the exact minimum of its likelihood on the same subsample.

--family equations runs instead SINDy on family I, the equations of
laboratory 4 (``dagselect.baselines_equations``): the part
baselines_equations, STLSQ at every point of its grid in both scalings on
every sample of the collection with a true graph (one base sample per model
with --quick), each child on the weak-form rows of the criteria. Its tables,
next to the stored part of the paper's criteria on the same samples
(results/q1/equations_criteria, which must be current), go to
baselines_equations_tables.md and baselines_equations_tables.json.

--score-check compares, instead of running anything, the library's pooled
score with a noise variance per regime with the GnIES likelihood, and the
local scores of the paper's own-shift criterion with those of GnIES on the
conditions of experiment 1 where they are one likelihood, and writes
baselines_score_check.md and baselines_score_check.json (two datasets per
condition instead of 20, into results/q1/quick, with --quick).

An evaluation part runs only when its tuning part is saved and current. A
part saved with the current configuration, code and package versions is
kept unless --rerun is given; --part runs only the named parts; --tables
only recomputes the tables. The tables go to baselines_tables.md and
baselines_tables.json. Beside the methods they show the paper's rows: the
exact minima of experiment 4, the criteria of experiment 1 with the
stability term on five nodes, and the final choice of the sampler of
experiment 3 on 8 and 10 nodes (``all_tables``). They are read from the
stored parts of run_q1_experiment.py of the same size, results/q1/quick
with --quick, through the experiment layer and only when current; every
dataset is paired with its digest. The quick sizes of experiments 3 and 4
are five and six nodes, so with --quick the parts on 8 and 10 nodes have
no paper's rows. Family IV reads the paper's criteria from results/q1.
"""

import argparse
import inspect
import json
import sys
import time
from dataclasses import dataclass, field, replace
from functools import partial
from pathlib import Path

import numpy as np

# The project and the paper's script, which configures its own parts.
ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "src"), str(ROOT / "scripts")]

from run_q1_experiment import (  # noqa: E402
    EXPERIMENTS,
    RESULTS,
    Deferred,
    configured,
)

from dagselect import baselines_equations as sindy  # noqa: E402
from dagselect import experiment_equations_criteria  # noqa: E402
from dagselect.baselines import (  # noqa: E402
    DEFAULTS,
    MEASURES,
    METHODS,
    RAW_VIEWS,
    TUNING_DATASETS,
    TUNING_SEED,
    UNTUNED_VIEWS,
    BaselinesConfig,
    choose_settings,
    describe,
    evaluated_baselines,
    grid_baselines,
    package_versions,
    run_baselines,
    tuning_summary,
    untuned_baselines,
)
from dagselect.baselines_families import (  # noqa: E402
    PRICE_FACTORS,
    FamilyConfig,
    chambers_design,
    paired_rows,
    price_curve_baselines,
    price_curve_columns,
    price_outcomes,
    run_family,
)
from dagselect.data import DO, NOISE  # noqa: E402
from dagselect.experiment import (  # noqa: E402
    SCORING,
    build_dataset,
    is_current,
    load_part,
    run_part,
    stream,
)
from dagselect.experiment_chambers import (  # noqa: E402
    CELLS,
    TUNING_SUBSAMPLES,
    criteria_config,
    price_cells,
    price_config,
)
from dagselect.experiment_chambers import (  # noqa: E402
    TUNING_SEED as CHAMBERS_TUNING_SEED,
)
from dagselect.experiment_chambers_shift import (  # noqa: E402
    shift_config,
    shift_part,
)
from dagselect.experiment_chambers_tables import (  # noqa: E402
    CHOICE_COLUMNS,
    DECLARED_COLUMNS,
    choice_note,
    choice_rows,
    chosen_factors,
    criterion_curves,
    greedy_exact_table,
    joint_price_table,
    price_curve,
    tuning_curve_rows,
)
from dagselect.experiment_criteria import expanded  # noqa: E402
from dagselect.experiment_equations import KINDS  # noqa: E402
from dagselect.experiment_equations_tables import (  # noqa: E402
    PAIRED_NOTE,
    base_count,
    base_mcnemar_cell,
    bases_note,
)
from dagselect.experiment_metrics import mcnemar  # noqa: E402
from dagselect.experiment_prices import (  # noqa: E402
    DEFAULT_MULTIPLIER,
    design,
    price_name,
)
from dagselect.experiment_prices_tables import (  # noqa: E402
    DOUBLED,
    OVER_LISTED,
    chosen_multipliers,
)
from dagselect.experiment_search import (  # noqa: E402
    MEASURES as SEARCH_MEASURES,
)
from dagselect.experiment_tables import Table, as_dicts, markdown  # noqa: E402
from dagselect.graphs import is_acyclic  # noqa: E402

# Other experiments share the machine: at most this many processes here.
MOST_WORKERS = 4
# The paper's rows beside the methods (``all_tables``). Every table shows
# the exact minima of experiment 4 of these scores at the price of an edge
# declared in advance, ``DECLARED_MULTIPLE`` times what the score charges,
# at the plain price, which is the BIC price the methods take by default,
# and at the multiple chosen on the datasets on which the methods were
# tuned.
E4_SCORES = ("pooled", "regime")
DECLARED_MULTIPLE = DOUBLED
PLAIN_MULTIPLE = DEFAULT_MULTIPLIER
# The declared criteria, the references of the paired tests, as (score,
# whether it is one where the targets are hidden): the regime score in
# every condition, the pooled score, which reads the place of every
# intervention, where the targets are known.
REFERENCES = (("regime", True), ("pooled", False))
# On five nodes, criteria of experiment 1 shown beside them: the
# observational score and two scores with the stability term W, which is
# shown and enters no paired test.
E1_CRITERIA = ("observational", "observational + W λ=1", "pooled + W λ=1")
# On 8 and 10 nodes, the final choice of this sampler on the declared
# criteria, from the parts of experiment 3 named by ``SEARCH_PART``.
SEARCH_REFERENCE = "MH uniform"
SEARCH_PART = "e3p_n{nodes}_{target}"
# The experiments of run_q1_experiment.py whose parts the tables read.
PAPER_EXPERIMENTS = ("e1", "e3p", "e4")
NOT_STORED = "not stored"
# The settings of each method that are not tuned.
FIXED_SETTINGS = {
    "pc": "causal-learn pc: Fisher z, stable skeleton, uc_rule=0, "
    "uc_priority=2 (existing colliders kept), then Meek's rules",
    "ges": "ges.fit: forward, backward and turning phases once; Gaussian "
    "BIC GaussObsL0Pen, λ = penalty · ln(n)/2",
    "notears": "notears_linear: loss l2, max_iter=100, h_tol=1e-8, "
    "rho_max=1e16; edges with |w| below the threshold dropped; a cycle "
    "left is a failure, unless 'cycles cut': then the weakest edges are "
    "dropped until the graph is acyclic",
    "gies": "gies.fit: phases repeated until no change; GaussIntL0Pen with "
    "each regime centred, λ = penalty · ln(N)/2, N all rows",
    "igsp": "igsp: depth 4, 5 runs, initial order from the thresholded "
    "partial correlations; partial-correlation tests on regime 0 and "
    "Gaussian invariance tests of each regime against regime 0; the "
    "experiments with one target set pooled into one regime first, since "
    "the package keeps one experiment per target set",
    "ut-igsp": "unknown_target_igsp: as IGSP, use_lowest=True, "
    "tup_score=True; targets estimated per regime",
    "gnies": "gnies.fit: approach=greedy (targets added, then removed), "
    "I0 = {}, center=True (only noise variances change), ges_iterate=True, "
    "ges_phases forward, backward, turning; λ = penalty · ln(N)/2; never "
    "given the targets",
    "gnies-every": "gnies.fit as GnIES, with known_targets = every "
    "variable: the greedy search over the targets has nothing to add or "
    "remove, so the modified GES runs for I = every variable alone; never "
    "tuned, BIC and 2×BIC",
}


def _tuned_config(base, part, loaded):
    """The evaluation part with the settings chosen on its tuning part,
    named ``part``."""
    arrays, tuning = loaded
    chosen = choose_settings(tuning_summary(arrays, tuning), part)
    return replace(base, baselines=evaluated_baselines(chosen))


def _paper_parts():
    """The full-size configurations of the parts of experiments 1 and 3 by
    name: the evaluation parts take their seeds and conditions from them."""
    found = {}
    for experiment in ("e1", "e3"):
        for part, config, _ in EXPERIMENTS[experiment]["full"]:
            found[part] = config
    return found


def baseline_parts(quick):
    """(name, configuration, compute) of every part, tuning first."""
    paper = _paper_parts()
    criteria = paper["e1"]
    packages = package_versions()
    tuning = 1 if quick else TUNING_DATASETS

    def config(seed, conditions, datasets, baselines=()):
        return BaselinesConfig(
            seed=seed,
            conditions=tuple(conditions),
            baselines=baselines,
            datasets=datasets,
            family=criteria.family,
            packages=packages,
        )

    sizes = {5: (criteria.seed, criteria.conditions[0])}
    evaluations = [
        (
            "baselines_e1",
            5,
            config(
                criteria.seed,
                criteria.conditions,
                1 if quick else criteria.datasets,
            ),
        )
    ]
    for nodes in (8, 10):
        known = paper[f"e3_n{nodes}_known"]
        hidden = paper[f"e3_n{nodes}_hidden"]
        if known.seed != hidden.seed or known.datasets != hidden.datasets:
            raise ValueError("Known and hidden parts of E3 differ in data")
        sizes[nodes] = (known.seed, known.condition)
        evaluations.append(
            (
                f"baselines_e3_n{nodes}",
                nodes,
                config(
                    known.seed,
                    (known.condition, hidden.condition),
                    1 if quick else known.datasets,
                ),
            )
        )
    parts = []
    for nodes, (seed, condition) in sizes.items():
        if seed == TUNING_SEED:
            raise ValueError("The tuning datasets share a seed with a test")
        parts.append(
            (
                f"baselines_tune_n{nodes}",
                config(TUNING_SEED, (condition,), tuning, grid_baselines()),
                run_baselines,
            )
        )
    for part, nodes, base in evaluations:
        tuning_part = f"baselines_tune_n{nodes}"
        build = partial(_tuned_config, base, tuning_part)
        parts.append((part, Deferred(tuning_part, build), run_baselines))
    return parts


# ---------------------------------------------------------------------
# Reading the paper's parts


@dataclass
class PaperParts:
    """The stored parts of the paper's experiments that the tables read:
    ``directory`` holds them, ``configs`` maps the name of each to its
    configuration at the ``size`` of run_q1_experiment.py ("full" or
    "quick"), and ``say`` names a part left out with the reason. Each part
    is loaded once."""

    directory: Path
    size: str
    configs: dict
    say: object
    loaded: dict = field(default_factory=dict)

    def find(self, name):
        """(name, arrays, config) of the part ``name`` saved with the
        current code, or None."""
        if name not in self.loaded:
            self.loaded[name] = self._load(name)
        return self.loaded[name]

    def _load(self, name):
        if name not in self.configs:
            self.say(f"{name}: no part of the {self.size} experiments")
            return None
        config = self.configs[name]
        if not (self.directory / f"{name}.json").exists():
            self.say(f"{name}: not saved")
            return None
        if not is_current(self.directory, name, config):
            self.say(f"{name}: saved with other code or settings; left out")
            return None
        arrays, _ = load_part(self.directory, name, config)
        return name, arrays, config


def paper_parts(directory, size, say):
    """``PaperParts`` of the experiments ``PAPER_EXPERIMENTS`` at ``size``
    in ``directory``; a part configured from its tuning part (an
    evaluation part of e3p) only when that one is saved and current."""
    configs = {}
    for experiment in PAPER_EXPERIMENTS:
        for part, config, _ in EXPERIMENTS[experiment][size]:
            config = configured(directory, part, config, configs, say)
            if config is not None:
                configs[part] = config
    return PaperParts(directory, size, configs, say)


def _stored_rows(keys, part):
    """{key: row} over the rows of the stored ``part``, ``keys`` one per
    row. A key stored twice would pair a dataset of mine with whichever
    of its rows came last, so it is an error naming the part and the
    dataset."""
    where = {}
    for row, key in enumerate(keys):
        if key in where:
            raise ValueError(f"Dataset {key} is stored twice in {part}")
        where[key] = row
    return where


def _e1_rows(mine, config, arrays, paper, part="experiment 1"):
    """For each of my tasks, its row in the stored experiment 1 (its part
    ``part``); the digests must agree."""
    names = [condition.name for condition in paper.conditions]
    where = _stored_rows(
        (
            (names[int(c)], int(i))
            for c, i in zip(arrays["condition"], arrays["index"])
        ),
        part,
    )
    rows = []
    for row, (c, i) in enumerate(zip(mine["condition"], mine["index"])):
        key = (config.conditions[int(c)].name, int(i))
        if key not in where:
            raise ValueError(f"Experiment 1 has no dataset {key}")
        other = where[key]
        if str(arrays["digest"][other]) != str(mine["digest"][row]):
            raise ValueError(f"Dataset {key} differs from experiment 1")
        rows.append(other)
    return np.array(rows)


def _e3_rows(mine, rows, arrays, part="experiment 3"):
    """For my tasks ``rows`` of one condition, the rows of a stored part
    ``part`` of experiment 3 with the same datasets, checked by digest."""
    where = _stored_rows((int(i) for i in arrays["index"]), part)
    found = []
    for row in rows:
        index = int(mine["index"][row])
        if index not in where:
            raise ValueError(f"Experiment 3 has no dataset {index}")
        digests = set(arrays["digest"][where[index]].tolist()) - {""}
        if not digests:
            raise ValueError(
                f"Experiment 3 has no digest of dataset {index}: no method "
                "ran on it"
            )
        if digests != {str(mine["digest"][row])}:
            raise ValueError(f"Dataset {index} differs from experiment 3")
        found.append(where[index])
    return np.array(found)


def _e4_rows(mine, config, arrays, stored_config, part="experiment 4"):
    """For each of my tasks, the row of a stored part ``part`` of
    experiment 4 with the same design of condition and the same dataset;
    the digests must agree."""
    designs = [design(condition) for condition in stored_config.conditions]
    where = _stored_rows(
        (
            (int(c), int(i))
            for c, i in zip(arrays["condition"], arrays["index"])
        ),
        part,
    )
    rows = []
    for row, (c, i) in enumerate(zip(mine["condition"], mine["index"])):
        condition = config.conditions[int(c)]
        if designs.count(design(condition)) != 1:
            raise ValueError(f"Experiment 4 has no condition {condition.name}")
        key = (designs.index(design(condition)), int(i))
        if key not in where:
            raise ValueError(f"Experiment 4 has no dataset {key}")
        other = where[key]
        if str(arrays["digest"][other]) != str(mine["digest"][row]):
            raise ValueError(f"Dataset {key} differs from experiment 4")
        rows.append(other)
    return np.array(rows, dtype=int)


# ---------------------------------------------------------------------
# Cells


def _measure(arrays, name):
    return arrays["measures"][..., MEASURES.index(name)]


def _baseline_values(arrays, rows, column, name, failure=None):
    """Values of a measure on the rows of a condition: None when the
    baseline does not take the design, otherwise (values, failures); a
    failure counts as ``failure`` when given, else it is left out."""
    skipped = arrays["skipped"][rows, column]
    if skipped.all():
        return None
    if skipped.any():
        raise ValueError("A design refused on part of one condition")
    failed = arrays["failed"][rows, column]
    values = _measure(arrays, name)[rows, column]
    if failure is not None:
        values = np.where(failed, failure, values)
    else:
        values = values[~failed]
    return values, int(failed.sum())


FAILURE_NOTE = (
    "A share of successes counts a failure or timeout as no success, "
    "[k failed] their number. Other cells are means over the runs that "
    "finished, [k] their number when it is smaller."
)


def _text(values, failures, digits, total):
    """A cell in the notation of the tables of family III
    (``FAILURE_NOTE``): a share of successes holds a value on all
    ``total`` datasets, the ``failures`` counted as no success; a mean
    holds the runs that finished alone."""
    if not len(values):
        return "n/a"
    if np.isnan(values).all():
        return "—"
    if np.isnan(values).any():
        raise ValueError("A measure is missing on part of the datasets")
    text = f"{np.mean(values):.{digits}f}"
    if len(values) < total:
        return f"{text} [{len(values)}]"
    return f"{text} [{failures} failed]" if failures else text


def _cell(arrays, rows, column, name, digits=3, failure=None):
    found = _baseline_values(arrays, rows, column, name, failure)
    if found is None:
        return "—"
    return _text(*found, digits, len(rows))


def _pair_cell(arrays, rows, column, first, second, digits=2):
    one = _cell(arrays, rows, column, first, digits)
    two = _cell(arrays, rows, column, second, digits)
    if one == two == "—":
        return "—"
    return f"{one} / {two}"


def _seconds_cell(arrays, rows, column):
    found = _baseline_values(arrays, rows, column, "seconds")
    if found is None:
        return "—"
    values, failures = found
    if not len(values):
        return "n/a"
    text = f"{np.mean(values):.3f} / {np.max(values):.2f}"
    return text + (f" [{len(values)}]" if failures else "")


def _paper_cell(values, failed, skipped, digits=3, failure=None):
    """A cell of a paper criterion on the paired rows."""
    if skipped.all():
        return "—"
    if skipped.any():
        raise ValueError("A criterion refused on part of one condition")
    if failure is not None:
        values = np.where(failed, failure, values)
    else:
        values = values[~failed]
    return _text(values, int(failed.sum()), digits, len(failed))


def _mcnemar_cell(first, second):
    test = mcnemar(first, second)
    p = test.p_value
    shown = f"{p:.2g}" if p >= 1e-4 else "<1e-4"
    return f"{test.first_only}:{test.second_only} p={shown}"


# ---------------------------------------------------------------------
# Tables of one evaluation part


MEASURE_TABLES = (
    # (key, title, measure(s), digits, a failure counts as)
    (
        "exact",
        "(a) the answer is the true DAG (share of datasets)",
        "exact",
        3,
        0.0,
    ),
    (
        "answer_hamming",
        "(a) structural Hamming distance between the answer and the true "
        "DAG, mean",
        "answer_hamming",
        2,
        None,
    ),
    (
        "exact_representative",
        "the returned DAG as it is equals the truth (share; methods that "
        "return one member of a class)",
        "exact_representative",
        3,
        0.0,
    ),
    (
        "in_class",
        "(b) the truth belongs to the returned class (share)",
        "in_class",
        3,
        0.0,
    ),
    (
        "class_match",
        "the returned class is the class of the truth under the true "
        "targets (share)",
        "class_match",
        3,
        0.0,
    ),
    (
        "class_hamming",
        "(c) structural Hamming distance between the returned class and the "
        "class of the truth (essential graphs), mean",
        "class_hamming",
        2,
        None,
    ),
    (
        "dag_hamming",
        "(c) structural Hamming distance between DAGs, mean (methods that "
        "return a DAG)",
        "dag_hamming",
        2,
        None,
    ),
    (
        "skeleton",
        "(d) skeleton precision / recall, means",
        ("skeleton_precision", "skeleton_recall"),
        2,
        None,
    ),
    (
        "orientation",
        "directed edges of the answer: precision / recall, means (an "
        "undirected edge counts as no direction)",
        ("orientation_precision", "orientation_recall"),
        2,
        None,
    ),
    (
        "targets",
        "intervened variables estimated: precision / recall, means",
        ("target_precision", "target_recall"),
        2,
        None,
    ),
    (
        "targets_exact",
        "intervened variables estimated exactly (share)",
        "targets_exact",
        3,
        0.0,
    ),
    (
        "valid",
        "the returned graph is the essential graph of some DAG (share of the "
        "runs that returned a graph)",
        "valid",
        3,
        None,
    ),
    ("edges", "adjacencies in the output, mean", "edges", 2, None),
    (
        "undirected",
        "undirected edges of the returned class, mean",
        "undirected",
        2,
        None,
    ),
)
NOTES = {
    "exact": [
        "'—': the method does not take this design (the targets are hidden).",
        "The answer of a method is the class it stands for under its own "
        "notion of equivalence and its own targets, given or estimated (a "
        "DAG of IGSP or UT-IGSP stands for its class); NOTEARS, which has "
        "no notion of equivalence, answers its DAG. The answer counts only "
        "when it has no undirected edge and equals the truth.",
    ],
    "answer_hamming": [
        "Zero exactly when the answer is the true DAG; an undirected edge "
        "of the answer counts as one difference."
    ],
    "exact_representative": [
        "Credits a returned DAG that happens to be the truth even when its "
        "class has undirected edges; the comparisons use (a)."
    ],
    "in_class": [
        "The class of a baseline is that of its notion of equivalence (the "
        "column 'class'), under the targets the method used, given or "
        "estimated."
    ],
    "class_match": [
        "Differs from (b) only for methods that estimate the targets "
        "(UT-IGSP, GnIES) or declare every variable intervened: here the "
        "class must also be the one that the true targets define."
    ],
    "valid": [
        "Checked by a consistent extension (Dor and Tarsi 1992) whose "
        "essential graph must be the returned graph; a returned DAG is "
        "always valid.",
        "A failure or timeout returns no graph: unlike a share of "
        "successes, this share leaves it out, [k] the runs that returned a "
        "graph when they are fewer than the datasets.",
    ],
}
CLASS_KEYS = ("in_class", "class_match", "class_hamming", "valid")


def _class_label(method):
    return METHODS[method].notion


def _defined(key, method):
    """Is the measure of a table defined for the method's output?"""
    found = METHODS[method]
    if key == "dag_hamming":
        return not found.returns_class
    if key == "exact_representative":
        return not found.returns_class and found.answers_class
    if key in ("targets", "targets_exact"):
        return found.estimates_targets
    if key == "valid":
        return found.returns_class
    return True


def _compared(baselines):
    """(column, baseline) of the baselines that enter the comparison: all
    but the runs on the raw scale, a diagnostic of the scale of the data
    that only ``scale_table`` shows."""
    return [
        (column, item)
        for column, item in enumerate(baselines)
        if item.view not in RAW_VIEWS
    ]


def _measure_tables(prefix, baselines, columns, paper, notes=(), keyed=None):
    """The measure tables of ``baselines`` that enter the comparison
    (``_compared``), a row each, and a column per (heading, arrays, rows)
    of ``columns``, with the paper's rows where they are stored: ``paper``
    maps a key of ``MEASURE_TABLES`` to rows [label, cells...] built by
    the caller; ``notes`` go under every table, ``keyed`` maps a key to
    the notes of its table alone."""
    headings = [heading for heading, _, _ in columns]
    keyed = keyed or {}
    tables = []
    for key, title, names, digits, failure in MEASURE_TABLES:
        rows = []
        for column, item in _compared(baselines):
            if not _defined(key, item.method):
                continue
            if isinstance(names, tuple):
                cells = [
                    _pair_cell(arrays, subset, column, *names, digits)
                    for _, arrays, subset in columns
                ]
            else:
                cells = [
                    _cell(arrays, subset, column, names, digits, failure)
                    for _, arrays, subset in columns
                ]
            if all(cell == "—" for cell in cells):
                continue
            label = [item.name]
            if key in CLASS_KEYS:
                label.append(_class_label(item.method))
            rows.append(label + cells)
        for label, cells in paper.get(key, []):
            extra = ["minimisers"] if key in CLASS_KEYS else []
            rows.append([label] + extra + cells)
        head = ["method"] + (["class"] if key in CLASS_KEYS else [])
        tables.append(
            Table(
                f"{prefix}: {title}",
                head + headings,
                rows,
                NOTES.get(key, [])
                + [FAILURE_NOTE]
                + list(notes)
                + keyed.get(key, []),
            )
        )
    seconds = [
        [item.name]
        + [
            _seconds_cell(arrays, subset, column)
            for _, arrays, subset in columns
        ]
        for column, item in _compared(baselines)
    ]
    tables.append(
        Table(
            f"{prefix}: (e) seconds per dataset, mean / largest",
            ["method"] + headings,
            seconds,
            [
                "Wall time of the method's call alone, one process, over "
                "the runs that finished, [k] their number when it is "
                "smaller."
            ]
            + list(notes),
        )
    )
    return tables


def _subsets(arrays, config):
    """The rows of each condition of an evaluation part."""
    return [
        np.flatnonzero(arrays["condition"] == number)
        for number in range(len(config.conditions))
    ]


def _part_tables(part, arrays, config, paper, keyed=None):
    """The measure tables of one evaluation part, a column per condition,
    with the paper's rows and their notes by table (``keyed``)."""
    columns = [
        (condition.name, arrays, rows)
        for condition, rows in zip(
            config.conditions, _subsets(arrays, config), strict=True
        )
    ]
    return _measure_tables(part, config.baselines, columns, paper, keyed=keyed)


def _exact_outcomes(arrays, rows, column):
    """Exact recovery on the rows, a failure counting as none; None when
    the design is refused."""
    found = _baseline_values(arrays, rows, column, "exact", failure=0.0)
    return None if found is None else found[0] == 1


def _mcnemar_table(title, config, arrays, subsets, references, notes=()):
    """Each baseline of the comparison (``_compared``) against reference
    outcomes: ``references`` holds, per condition, the reference's
    outcomes on the datasets ``subsets`` of that condition, in their order
    (None when there is none, ``NOT_STORED`` when its part is not stored),
    or is None when no part of the reference is stored."""
    if references is None:
        references = [NOT_STORED] * len(subsets)
    rows = []
    for column, item in _compared(config.baselines):
        cells = []
        for subset, reference in zip(subsets, references, strict=True):
            mine = _exact_outcomes(arrays, subset, column)
            if mine is None or reference is None:
                cells.append("—")
            elif isinstance(reference, str):
                cells.append(reference)
            else:
                cells.append(_mcnemar_cell(mine, reference))
        if all(cell == "—" for cell in cells):
            continue
        rows.append([item.name] + cells)
    return Table(
        title,
        ["method"] + [condition.name for condition in config.conditions],
        rows,
        [
            "a:b = datasets where only the baseline is exact : where only "
            "the reference is; exact two-sided McNemar p-value, not "
            "corrected for the number of comparisons. A failure counts as "
            "no recovery on either side."
        ]
        + list(notes),
    )


def scale_table(part, arrays, config):
    """NOTEARS on the rows as every method sees them, every regime centred
    and scaled by regime 0, and on the raw scale, a column per condition:
    what the growth of the variances along the causal order, which the raw
    scale keeps, gives a least-squares method. A diagnostic, outside the
    comparison."""
    subsets = [
        np.flatnonzero(arrays["condition"] == number)
        for number in range(len(config.conditions))
    ]
    rows = [
        [item.name]
        + [
            f"{_cell(arrays, rows, column, 'exact', 3, 0.0)} / "
            f"{_cell(arrays, rows, column, 'answer_hamming', 2)}"
            for rows in subsets
        ]
        for column, item in enumerate(config.baselines)
        if item.method == "notears"
    ]
    return Table(
        f"{part}: NOTEARS on the standardised and on the raw scale, exact "
        "recovery (share) / structural Hamming distance between the answer "
        "and the true DAG (mean)",
        ["method"] + [condition.name for condition in config.conditions],
        rows,
        [
            "Every method sees the rows of each regime centred and scaled "
            "by regime 0. The raw scale multiplies them back by the "
            "standard deviations of regime 0 before that scaling, so the "
            "variances grow along the causal order as the model makes "
            "them. The runs on the raw scale show how much of the result of "
            "NOTEARS that growth gives; they enter no comparison and no "
            "other table but those of failures.",
            FAILURE_NOTE,
        ],
    )


def _failure_table(title, records):
    counts = {}
    for item in records:
        key = (item["variant"], item["cause"])
        counts[key] = counts.get(key, 0) + 1
    rows = [[variant, cause, n] for (variant, cause), n in counts.items()]
    return Table(
        title, ["variant", "cause", "count"], rows or [["none", "", 0]]
    )


# ---------------------------------------------------------------------
# The paper's rows next to the baselines

# What a row of a stored part of experiment 1 or 4 gives in each table:
# (table, measure or pair of measures, digits, what a failed run counts
# as, the end of the label). A criterion recovers the truth when the truth
# is its unique minimiser (``unique`` of ``expanded``).
E1_MEASURES = (
    ("exact", "unique", 3, 0.0, "the truth is the unique minimiser"),
    ("answer_hamming", "hamming", 2, None, "minimisers, mean"),
    ("in_class", "among", 3, 0.0, "the truth is among the minimisers"),
    ("dag_hamming", "hamming", 2, None, "minimisers, mean"),
    ("edges", "edges", 2, None, "minimisers, mean"),
)
E4_MEASURES = (
    ("exact", "unique", 3, 0.0, "the truth is its only minimiser"),
    ("answer_hamming", "hamming", 2, None, f"mean {OVER_LISTED}"),
    ("in_class", "among", 3, 0.0, "the truth is among its minimisers"),
    ("dag_hamming", "hamming", 2, None, f"mean {OVER_LISTED}"),
    (
        "skeleton",
        ("skeleton_precision", "skeleton_recall"),
        2,
        None,
        f"means {OVER_LISTED}",
    ),
    (
        "orientation",
        ("orientation_precision", "orientation_recall"),
        2,
        None,
        f"means {OVER_LISTED}",
    ),
    ("edges", "edges", 2, None, f"mean {OVER_LISTED}"),
)
# What the final choice of the sampler gives in each table. It recovers
# the truth when the evaluated graphs that tie its lowest loss are one
# graph and that graph is the truth (``exact_pick``, 1/k of k tied graphs
# that hold the truth, is 1); its distance is the mean over the tied
# graphs (``hamming_pick``); its skeleton and orientation are those of
# the first of them in the order of evaluation, as stored.
SEARCH_CELLS = {
    "exact": "the graphs that tie its lowest loss are one, the truth",
    "answer_hamming": "mean over the graphs that tie its lowest loss",
    "dag_hamming": "mean over the graphs that tie its lowest loss",
    "skeleton": "the first of the graphs that tie its lowest loss",
    "orientation": "the first of the graphs that tie its lowest loss",
}


def _column_of(config, name, part):
    """The column of the criterion ``name`` in the stored part ``part``."""
    names = [criterion.name for criterion in config.criteria]
    if name not in names:
        raise ValueError(f"{part} has no criterion {name!r}")
    return names.index(name)


def _joined(*parts):
    """One {table: list} of several, the lists of each table in the order
    of ``parts``."""
    joined = {}
    for part in parts:
        for key, items in part.items():
            joined.setdefault(key, []).extend(items)
    return joined


def _criterion_rows(lead, stored, subsets, columns, measures):
    """{table: [(label, cells)]} of one criterion of a stored part of
    experiment 1 or 4 by ``measures``, a cell per condition: ``stored``
    holds (its arrays as ``expanded`` gives them, the stored row of each
    of my datasets) or is None when the part is not stored; ``columns``
    gives the criterion's column in each condition of ``subsets``."""
    rows = {}
    for key, names, digits, failure, gives in measures:
        label = f"{lead}: {gives}"
        if stored is None:
            rows[key] = [(label, [NOT_STORED] * len(subsets))]
            continue
        arrays, paired = stored
        names = (names,) if isinstance(names, str) else names
        cells = []
        for subset, column in zip(subsets, columns, strict=True):
            other = paired[subset]
            found = [
                _paper_cell(
                    arrays[name][other, column],
                    arrays["failed"][other, column],
                    arrays["skipped"][other, column],
                    digits,
                    failure,
                )
                for name in names
            ]
            cells.append("—" if set(found) == {"—"} else " / ".join(found))
        rows[key] = [(label, cells)]
    return rows


def _e1_paper(part_arrays, part_config, paper):
    """Rows of ``E1_CRITERIA`` from the part e1 of experiment 1 for the
    tables of baselines_e1, and their notes by table."""
    subsets = _subsets(part_arrays, part_config)
    found = paper.find("e1")
    stored, columns = None, {}
    if found is not None:
        stored_part, arrays, config = found
        arrays = expanded(arrays)
        stored = (
            arrays,
            _e1_rows(part_arrays, part_config, arrays, config, stored_part),
        )
        columns = {
            name: [_column_of(config, name, "e1")] * len(subsets)
            for name in E1_CRITERIA
        }
    rows = _joined(
        *(
            _criterion_rows(
                f"E1 {name}", stored, subsets, columns.get(name), E1_MEASURES
            )
            for name in E1_CRITERIA
        )
    )
    note = (
        "E1: the part e1 of experiment 1 on the same datasets. Its criteria "
        "with the stability term W are shown beside the declared ones and "
        "enter no paired test."
    )
    return rows, {key: [note] for key in rows}


def _e4_prices(score, hidden, chosen, tuning):
    """(lead of the rows, multiple of the price in each condition) of
    ``score`` at the declared price, at the plain one and at the multiple
    c* chosen on the tuning part ``tuning``; ``chosen`` maps (score,
    targets hidden) to c* and ``hidden`` says whether each condition hides
    its targets. The multiples of c* are None when the tuning part is not
    stored."""
    count = len(hidden)
    prices = [
        (
            f"E4 {price_name(score, DECLARED_MULTIPLE)} (declared in "
            "advance), exact minimum",
            [DECLARED_MULTIPLE] * count,
        ),
        (
            f"E4 {price_name(score, PLAIN_MULTIPLE)} (the plain BIC price, "
            "the default of the established methods), exact minimum",
            [PLAIN_MULTIPLE] * count,
        ),
    ]
    if chosen is None:
        lead = f"E4 {score} ×c* (c* chosen on {tuning}), exact minimum"
        return prices + [(lead, None)]
    values = ", ".join(
        f"{chosen[score, kind]:g} with {'hidden' if kind else 'known'} targets"
        for kind in dict.fromkeys(hidden)
    )
    lead = (
        f"E4 {score} ×c* (c* = {values}, chosen on {tuning}, the datasets on "
        "which the established methods were tuned), exact minimum"
    )
    return prices + [(lead, [chosen[score, kind] for kind in hidden])]


def _e4_paper(part_arrays, part_config, nodes, paper):
    """Rows of the exact minima of ``E4_SCORES`` in the part e4_n<nodes>
    of experiment 4 at each price of ``_e4_prices``, c* chosen on the part
    e4tune_n<nodes> (``experiment_prices_tables.chosen_multipliers``), and
    their notes by table; then, for the paired tests, the outcomes of each
    declared criterion of ``REFERENCES`` per condition (None where it is
    no reference), or None when the part is not stored. A criterion
    recovers the truth when the truth is its only minimiser."""
    name, tuning = f"e4_n{nodes}", f"e4tune_n{nodes}"
    subsets = _subsets(part_arrays, part_config)
    hidden = [condition.hidden for condition in part_config.conditions]
    found, tuned = paper.find(name), paper.find(tuning)
    chosen = None
    if tuned is not None:
        chosen = chosen_multipliers(tuned[1], tuned[2], tuning)
    stored = None
    if found is not None:
        _, arrays, config = found
        arrays = expanded(arrays)
        stored = (
            arrays,
            _e4_rows(part_arrays, part_config, arrays, config, name),
        )
    parts = []
    for score in E4_SCORES:
        for lead, multiples in _e4_prices(score, hidden, chosen, tuning):
            if stored is None or multiples is None:
                parts.append(
                    _criterion_rows(lead, None, subsets, None, E4_MEASURES)
                )
                continue
            columns = [
                _column_of(config, price_name(score, multiple), name)
                for multiple in multiples
            ]
            parts.append(
                _criterion_rows(lead, stored, subsets, columns, E4_MEASURES)
            )
    rows = _joined(*parts)
    note = (
        f"E4: the part {name} of experiment 4 on the same datasets, paired "
        "by the design of the condition, the index and the digest; c* by "
        f"the rule that tunes the established methods, on {tuning}."
    )
    notes = {key: [note] for key in rows}
    if stored is None:
        return rows, notes, None
    arrays, paired = stored
    references = {}
    for score, everywhere in REFERENCES:
        column = _column_of(config, price_name(score, DECLARED_MULTIPLE), name)
        references[score] = []
        for subset, kind in zip(subsets, hidden, strict=True):
            other = paired[subset]
            outcome = None
            if everywhere or not kind:
                outcome = _outcomes(
                    arrays["unique"][other, column] == 1,
                    arrays["failed"][other, column],
                    arrays["skipped"][other, column],
                )
            references[score].append(None if outcome is None else outcome[0])
    return rows, notes, references


def _e3_paper(part_arrays, part_config, nodes, paper):
    """Rows of the final choice of ``SEARCH_REFERENCE`` on the declared
    criteria (``SEARCH_CELLS``) from the part of experiment 3 that
    ``SEARCH_PART`` names for the targets of each condition, and their
    notes by table; the outcomes of the paired test against it per
    condition, ``NOT_STORED`` where its part is not stored; and the parts
    read with their criteria."""
    cells = {key: [] for key in SEARCH_CELLS}
    outcomes, sources, ties = [], [], []
    for number, condition in enumerate(part_config.conditions):
        target = "hidden" if condition.hidden else "known"
        name = SEARCH_PART.format(nodes=nodes, target=target)
        found = paper.find(name)
        if found is None:
            outcomes.append(NOT_STORED)
            for key in cells:
                cells[key].append(NOT_STORED)
            continue
        _, arrays, config = found
        sources.append(f"{name}, {config.criterion.name}")
        method = [m.name for m in config.methods].index(SEARCH_REFERENCE)
        mine = np.flatnonzero(part_arrays["condition"] == number)
        other = _e3_rows(part_arrays, mine, arrays, name)
        failed = arrays["failed"][other, method]
        skipped = np.zeros_like(failed)

        def measure(key, other=other, arrays=arrays, method=method):
            return arrays["measures"][
                other, method, SEARCH_MEASURES.index(key)
            ]

        pick = measure("exact_pick")
        alone = np.where(np.isnan(pick), np.nan, pick == 1)
        cells["exact"].append(_paper_cell(alone, failed, skipped, 3, 0.0))
        for key in ("answer_hamming", "dag_hamming"):
            cells[key].append(
                _paper_cell(measure("hamming_pick"), failed, skipped, 2)
            )
        for key in ("skeleton", "orientation"):
            first = _paper_cell(
                measure(f"{key}_precision"), failed, skipped, 2
            )
            second = _paper_cell(measure(f"{key}_recall"), failed, skipped, 2)
            cells[key].append(f"{first} / {second}")
        outcomes.append(~failed & (alone == 1))
        tied = int(np.sum(measure("chosen_ties")[~failed] > 1))
        if tied:
            ties.append(f"{condition.name} {tied} of {int(np.sum(~failed))}")
    source = "; ".join(sources) or "no part stored"
    lead = f"{SEARCH_REFERENCE} final choice ({source})"
    rows = {
        key: [(f"{lead}: {gives}", cells[key])]
        for key, gives in SEARCH_CELLS.items()
    }
    note = (
        f"{SEARCH_REFERENCE}: its final choice in the second version of "
        "experiment 3 on the declared criteria, on the same datasets "
        "(checked by digest). It recovers the truth when the evaluated "
        "graphs that tie its lowest loss are one graph and that graph is "
        "the truth; its distance is the mean over the tied graphs."
    )
    notes = {key: [note] for key in rows}
    first = (
        f"{SEARCH_REFERENCE}: precision and recall of the first, in the "
        "order of evaluation, of the graphs that tie its lowest loss."
    )
    if ties:
        first += f" Runs in which several graphs tie it: {', '.join(ties)}."
    for key in ("skeleton", "orientation"):
        notes[key].append(first)
    return rows, notes, outcomes, source


def _reference_tables(part, config, arrays, subsets, references, nodes):
    """McNemar of the baselines against each declared criterion of
    ``REFERENCES``, the exact minimum at the declared price in the part
    e4_n<nodes>: ``references`` as ``_e4_paper`` gives them."""
    tables = []
    for score, everywhere in REFERENCES:
        criterion = price_name(score, DECLARED_MULTIPLE)
        notes = []
        if not everywhere:
            notes.append(
                f"'—' also where the targets are hidden: {score} is declared "
                "for known targets only."
            )
        tables.append(
            _mcnemar_table(
                f"{part}: McNemar on exact recovery against E4 {criterion}, "
                f"declared in advance (e4_n{nodes}: the truth is the only "
                "minimiser of its exact minimum)",
                config,
                arrays,
                subsets,
                None if references is None else references[score],
                notes,
            )
        )
    return tables


# ---------------------------------------------------------------------
# Hypothesis H7: GnIES's greedy search against the exact minimum of the
# score it searches

H7_METHOD = "gnies-every"
# The prices of an edge, in multiples of the BIC price, at which GnIES
# runs with every variable declared intervened: its default and the
# setting declared in advance.
H7_MULTIPLES = (1.0, 2.0)
# The scores of the paper at the same prices: the one GnIES searches, each
# regime centred by its own mean, and the paper's, one intercept shared by
# the regimes.
H7_SCORES = ("regime, own shift", "regime")
H7_KINDS = ("greedy", "same score", "shared intercept")
H7_TIES = (
    "datasets on which the exact minimum of the score GnIES searches is tied"
)
# Marks the column of a condition in which the paper's own-shift score is
# another likelihood than the one GnIES searches.
H7_OTHER_LIKELIHOOD = "†"


def every_regime_in_every_fit(condition):
    """Whether every regime enters the fit of every node in the paper's
    regime scores (``DagScorer.data_regimes``), by the design of the
    condition: it does when the targets are hidden or every intervention
    adds noise; a do with known targets leaves its regime out of the fit
    of its target, which GnIES with every variable declared intervened
    keeps."""
    if condition.kind not in (NOISE, DO):
        raise ValueError(
            f"{condition.name}: no rule for interventions of kind "
            f"{condition.kind!r}"
        )
    return condition.hidden or condition.kind == NOISE


def h7_criterion(score, multiple, source):
    """The name of ``score`` at ``multiple`` times the BIC price in the
    stored part ``source``: in experiment 1 the plain score and the score
    with the price of an edge added once, in experiment 4 the score at
    the multiple."""
    if source == "e1":
        if multiple not in H7_MULTIPLES:
            raise ValueError(f"Experiment 1 has no price {multiple:g}×BIC")
        return score if multiple == 1 else f"{score} + γ=ln(m)/2"
    return price_name(score, multiple)


def _outcomes(right, failed, skipped):
    """(right, failed) on the rows of a condition, a failure counting as
    no success; None when the variant does not take the design."""
    if skipped.all():
        return None
    if skipped.any():
        raise ValueError("A variant refused part of one condition")
    return np.asarray(right, dtype=bool) & ~failed, failed


def gnies_every_outcomes(part, arrays, config, subsets):
    """{multiple: per condition, the (right, failed) of exact recovery of
    GnIES with every variable declared intervened}, ``subsets`` holding
    the rows of each condition. A failed run stores NaN and sets its flag.
    A nonfinite value without the flag would silently count as no recovery,
    so the error names the stored part, method, dataset and value."""
    found = {}
    for multiple in H7_MULTIPLES:
        (column,) = [
            number
            for number, item in enumerate(config.baselines)
            if item.method == H7_METHOD
            and dict(item.settings)["penalty"] == multiple
        ]
        exact = _measure(arrays, "exact")[:, column]
        failed = arrays["failed"][:, column]
        missing = np.flatnonzero(
            ~failed & ~arrays["skipped"][:, column] & ~np.isfinite(exact)
        )
        if len(missing):
            row = missing[0]
            condition = config.conditions[int(arrays["condition"][row])]
            raise ValueError(
                f"{part}, {config.baselines[column].name}, dataset "
                f"{(condition.name, int(arrays['index'][row]))}: exact "
                f"recovery is {exact[row]} in a run not marked failed"
            )
        found[multiple] = [
            _outcomes(
                exact[rows] == 1,
                failed[rows],
                arrays["skipped"][rows, column],
            )
            for rows in subsets
        ]
    return found


def _h7_stored(part_arrays, part_config, stored):
    """(source, arrays as ``expanded`` gives them, the stored row of each
    dataset of a part here, names of the criteria) of ``stored``, (name,
    arrays, config) of a part of experiment 1 or 4."""
    name, arrays, config = stored
    source = "e1" if name == "e1" else "e4"
    arrays = expanded(arrays)
    pair = _e1_rows if source == "e1" else _e4_rows
    paired = pair(part_arrays, part_config, arrays, config, name)
    names = [criterion.name for criterion in config.criteria]
    return source, arrays, paired, names


def h7_ties(part_arrays, part_config, stored, subsets):
    """{multiple: per condition, the number of datasets on which the exact
    minimum of the score GnIES searches (``H7_SCORES[0]``) in ``stored``
    has more than one minimiser, over the runs that finished; None where
    the criterion does not take the design}."""
    source, arrays, paired, names = _h7_stored(
        part_arrays, part_config, stored
    )
    found = {}
    for multiple in H7_MULTIPLES:
        column = names.index(h7_criterion(H7_SCORES[0], multiple, source))
        counts = []
        for rows in subsets:
            tied = _outcomes(
                arrays["minimisers"][paired[rows], column] > 1,
                arrays["failed"][paired[rows], column],
                arrays["skipped"][paired[rows], column],
            )
            counts.append(None if tied is None else int(tied[0].sum()))
        found[multiple] = counts
    return found


def h7_criterion_outcomes(part_arrays, part_config, stored, subsets):
    """{(multiple, kind): per condition (right, failed)} of the exact
    minima of ``H7_SCORES`` in ``stored``, (name, arrays, config) of a
    part of experiment 1 or 4, paired with the datasets of a part here;
    right: the truth is the unique minimiser."""
    source, arrays, paired, names = _h7_stored(
        part_arrays, part_config, stored
    )
    unique = arrays["unique"] == 1
    found = {}
    for multiple in H7_MULTIPLES:
        for kind, score in zip(H7_KINDS[1:], H7_SCORES, strict=True):
            column = names.index(h7_criterion(score, multiple, source))
            found[multiple, kind] = [
                _outcomes(
                    unique[paired[rows], column],
                    arrays["failed"][paired[rows], column],
                    arrays["skipped"][paired[rows], column],
                )
                for rows in subsets
            ]
    return found


def _outcome_cell(found):
    if found is None:
        return "—"
    right, failed = found
    return _text(right.astype(float), int(failed.sum()), 3, len(right))


def _h7_heading(condition):
    """The heading of the column of ``condition``, marked where the paper's
    own-shift score is another likelihood than GnIES's."""
    if every_regime_in_every_fit(condition):
        return condition.name
    return f"{condition.name} {H7_OTHER_LIKELIHOOD}"


def _h7_likelihoods_note(conditions):
    """The sentence of the notes on the columns where the two scores that
    the second row and GnIES take are different likelihoods."""
    marked = [c.name for c in conditions if not every_regime_in_every_fit(c)]
    if not marked:
        return (
            "In every condition here every regime enters the fit of every "
            "node, so the second row is the exact minimum of the likelihood "
            "that GnIES searches."
        )
    return (
        "A do regime with known targets leaves the fit of its target in the "
        "paper's score and stays in GnIES's: in the columns marked "
        f"{H7_OTHER_LIKELIHOOD} ({', '.join(marked)}), the designs with a do "
        "on known targets, the second row is the exact minimum of another "
        "likelihood than the one GnIES searches, and its comparison with the "
        "first sets two likelihoods against each other."
    )


def _ties_cells(counts, conditions):
    if counts is None:
        return ["not stored"] * len(conditions)
    return ["—" if count is None else count for count in counts]


def h7_table(title, conditions, outcomes, source=None, ties=None):
    """At each price: the share of exact recovery of GnIES's greedy search
    with every variable declared intervened, of the exact minimum of the
    score it searches with the number of datasets on which that minimum is
    tied, and of the exact minimum of the paper's score; then McNemar
    between the first two, the cost of the greedy search, and between the
    last two, the effect of the shared intercept. ``outcomes`` maps
    (multiple, kind of ``H7_KINDS``) to per-condition (right, failed),
    None where the variant does not take the design; a kind of row that is
    missing was not stored with the current code (``source`` names the
    stored part read). ``ties`` is what ``h7_ties`` gives, or None when
    that part is not stored."""
    labels = {
        "greedy": "GnIES, all variables declared intervened: greedy search",
        "same score": "the score GnIES searches, each regime centred by its "
        "own mean: exact minimum",
        "shared intercept": "the paper's regime score, one intercept shared "
        "by the regimes: exact minimum",
    }
    pairs = (
        ("greedy", "same score", "greedy : exact minimum of the same score"),
        (
            "same score",
            "shared intercept",
            "own means : shared intercept, exact minima",
        ),
    )
    rows = []
    for multiple in H7_MULTIPLES:
        price = describe(H7_METHOD, (("penalty", multiple),))
        for kind in H7_KINDS:
            found = outcomes.get((multiple, kind))
            rows.append(
                [price, labels[kind]]
                + (
                    ["not stored"] * len(conditions)
                    if found is None
                    else [_outcome_cell(cell) for cell in found]
                )
            )
            if kind == "same score":
                counts = None if ties is None else ties[multiple]
                rows.append([price, H7_TIES] + _ties_cells(counts, conditions))
        for first, second, label in pairs:
            one, two = (
                outcomes.get((multiple, first)),
                outcomes.get((multiple, second)),
            )
            cells = []
            for number in range(len(conditions)):
                if one is None or two is None:
                    cells.append("not stored")
                elif one[number] is None or two[number] is None:
                    cells.append("—")
                else:
                    cells.append(_mcnemar_cell(one[number][0], two[number][0]))
            rows.append([price, label] + cells)
    criteria = ", ".join(
        f"{h7_criterion(score, multiple, source or 'e1')!r}"
        for multiple in H7_MULTIPLES
        for score in H7_SCORES
    )
    return Table(
        f"{title}: H7, the greedy search of GnIES against the exact minimum "
        "of the score it searches (share of exact recovery)",
        ["price", "row"]
        + [_h7_heading(condition) for condition in conditions],
        rows,
        [
            "With every variable declared intervened GnIES searches the "
            "likelihood of the regimes centred by their own means, one noise "
            "variance per regime, at a price per edge of c times the BIC "
            "price ln(N)/2 (N all rows). Where every regime enters the fit "
            "of every node, the loss of the paper's regime score on the same "
            "centred rows is minus that score up to a constant, one for all "
            "graphs, at a common optimum of the inner fit of the "
            "coefficients and the noise variances. The package's inner fit "
            "with its default settings, at most 10 alternating steps from "
            "the pooled fit, may stop above the minimum, while the paper's "
            "runs to convergence; so the first two rows differ by GnIES's "
            "search as the package runs it: the greedy search over graphs "
            "together with the package's inner fit. "
            + _h7_likelihoods_note(conditions),
            "GnIES is right when its answer, a single DAG with every variable "
            "declared intervened, is the truth; a criterion when the truth "
            "is its unique minimiser. So an exact minimum that the truth "
            "shares with other graphs counts as no recovery, while the "
            "greedy answer, one graph, counts whenever it is the truth; the "
            "rows of ties count, per column, the datasets where the exact "
            "minimum of the score GnIES searches has more than one "
            "minimiser, over the runs that finished. A failure counts as no "
            "recovery and is counted in brackets.",
            "a:b = datasets where only the first row is right : where only "
            "the second is; exact two-sided McNemar p-value, not corrected "
            "for the number of comparisons.",
            f"Criteria{f' ({source})' if source else ''}: {criteria}.",
        ],
    )


def _h7(part, arrays, config, subsets, source, paper):
    """The table of H7 of an evaluation part, the exact minima read from
    the stored part ``source`` of ``paper`` (``PaperParts``)."""
    outcomes = {
        (multiple, "greedy"): found
        for multiple, found in gnies_every_outcomes(
            part, arrays, config, subsets
        ).items()
    }
    stored = paper.find(source)
    if stored is None:
        return h7_table(part, config.conditions, outcomes)
    outcomes.update(h7_criterion_outcomes(arrays, config, stored, subsets))
    return h7_table(
        part,
        config.conditions,
        outcomes,
        stored[0],
        h7_ties(arrays, config, stored, subsets),
    )


# ---------------------------------------------------------------------
# Settings and tuning


def _tuning_cell(point):
    """The result of one setting on the tuning datasets, a point of
    ``baselines.tuning_summary``: share of exact recovery / mean distance,
    each failure counted as a miss at the largest distance, [k failed]
    their number (``FAILURE_NOTE``)."""
    text = f"{point['exact']:.3f} / {point['answer_hamming']:.2f}"
    failures = point["failures"]
    return f"{text} [{failures} failed]" if failures else text


def _tuning_datasets(arrays, config, part, method, view):
    """The number of tuning datasets of ``part`` on which every setting of
    ``method`` on ``view`` ran. The rule compares the settings by their
    means over those datasets, so a setting that ran on other datasets
    than the default is an error naming a dataset that one of them
    lacks."""
    names = [condition.name for condition in config.conditions]
    where = _stored_rows(
        (
            (names[int(c)], int(i))
            for c, i in zip(arrays["condition"], arrays["index"])
        ),
        part,
    )
    found = [
        (
            item.settings,
            frozenset(
                key
                for key, row in where.items()
                if not arrays["skipped"][row, column]
            ),
        )
        for column, item in enumerate(config.baselines)
        if (item.method, item.view) == (method, view)
    ]
    default = next(
        datasets
        for settings, datasets in found
        if settings == DEFAULTS[method]
    )
    for settings, datasets in found:
        if datasets != default:
            raise ValueError(
                f"{METHODS[method].label} on the {view} ran on "
                f"{len(default)} tuning datasets of {part} by default and "
                f"on {len(datasets)} with {describe(method, settings)}; "
                f"dataset {min(default ^ datasets)} is not in both"
            )
    return len(default)


def _settings_tables(loaded):
    """The default and the tuned setting of every baseline with their
    results on the tuning datasets, and the fixed settings."""
    rows = []
    grids = {}
    for part, (arrays, _, config) in loaded.items():
        if not part.startswith("baselines_tune_"):
            continue
        summary = tuning_summary(arrays, config)
        grids[part] = summary
        chosen = choose_settings(summary, part)
        for (method, view), settings in chosen.items():
            default = DEFAULTS[method]

            def point(settings, method=method, view=view):
                return next(
                    p
                    for p in summary
                    if (p["method"], p["view"], tuple(p["settings"]))
                    == (method, view, settings)
                )

            first, best = point(default), point(settings)
            datasets = _tuning_datasets(arrays, config, part, method, view)
            rows.append(
                [
                    part,
                    f"{METHODS[method].label}, {view}",
                    describe(method, default),
                    _tuning_cell(first),
                    describe(method, settings),
                    _tuning_cell(best),
                    datasets,
                ]
            )
    tables = [
        Table(
            "Settings: published default and the setting tuned on the tuning "
            "datasets (share of exact recovery / Hamming distance between "
            "the answer and the true DAG, mean)",
            [
                "tuning part",
                "method, view",
                "default",
                "default on tuning data",
                "tuned",
                "tuned on tuning data",
                "datasets",
            ],
            rows,
            [
                "Tuning maximises the share of exact recovery, the measure "
                "of table (a), then minimises the mean distance between the "
                "answer and the true DAG, then keeps the default "
                "(baselines.best_setting, the rule of the price of an edge of "
                "the paper's criteria too); a failure counts as a miss at the "
                "largest distance n(n-1)/2, [k failed] their number. A "
                "setting under which the method failed on every tuning "
                "dataset is never chosen: it has no result to be chosen on.",
                f"Tuning datasets: seed {TUNING_SEED}, shared with no "
                "evaluated dataset.",
            ],
        ),
        Table(
            "Fixed settings of every method",
            ["method", "settings"],
            [
                [METHODS[name].label, text]
                for name, text in FIXED_SETTINGS.items()
            ],
        ),
    ]
    return tables, grids


def all_tables(loaded, paper):
    """Every table: settings, then each evaluation part with the paper's
    rows read from ``paper`` (``PaperParts``), the paired tests against
    the declared criteria and, on 8 and 10 nodes, against the final choice
    of the sampler, the table of H7, failures and refusals. The exact
    minima of experiment 4 come first in every table of measures; then on
    five nodes the criteria of experiment 1, on 8 and 10 nodes the final
    choice of the sampler."""
    tables, grids = _settings_tables(loaded)
    for part, (arrays, record, config) in loaded.items():
        if part.startswith("baselines_tune_"):
            continue
        nodes = config.conditions[0].nodes
        subsets = _subsets(arrays, config)
        rows, notes, references = _e4_paper(arrays, config, nodes, paper)
        search = None
        if part == "baselines_e1":
            found, found_notes = _e1_paper(arrays, config, paper)
            source = "e1"
        else:
            found, found_notes, search, read = _e3_paper(
                arrays, config, nodes, paper
            )
            source = f"e4_n{nodes}"
        tables += _part_tables(
            part,
            arrays,
            config,
            _joined(rows, found),
            _joined(notes, found_notes),
        )
        tables.append(scale_table(part, arrays, config))
        tables += _reference_tables(
            part, config, arrays, subsets, references, nodes
        )
        if search is not None:
            tables.append(
                _mcnemar_table(
                    f"{part}: McNemar on exact recovery against the final "
                    f"choice of {SEARCH_REFERENCE} ({read}: the graphs that "
                    "tie its lowest loss are one, the truth)",
                    config,
                    arrays,
                    subsets,
                    search,
                )
            )
        tables.append(_h7(part, arrays, config, subsets, source, paper))
        tables.append(
            _failure_table(
                f"{part}: failures and timeouts (variant, cause, count)",
                record["failures"],
            )
        )
        tables.append(
            _failure_table(
                f"{part}: not run, the design is refused (variant, reason, "
                "count)",
                record["refusals"],
            )
        )
    return tables, grids


# ---------------------------------------------------------------------
# Other families: the headline settings are not tuned on their data

QUICK_SUBSAMPLES = 2
UNTUNED_NOTE = (
    "The headline settings are not tuned on these data: every method runs "
    "with its published setting, and each method with a BIC price also "
    "with 2×BIC, a second setting declared before the run. Only the price "
    "of an edge chosen for a method is tuned, on the tuning subsamples of "
    "its cell, which share rows with the evaluation subsamples; it stands "
    "in the columns and tables of the chosen price alone."
)
CHAMBERS_NOTES = (
    UNTUNED_NOTE,
    "The subsamples of a cell are drawn from one recording, so they "
    "overlap and are not independent.",
    "In every cell the class of the published graph is the graph itself, "
    "whatever the notion of equivalence: each edge from a colour to a "
    "sensor is in a v-structure. A distance to the class of the truth is "
    "a distance to the published graph.",
)


@dataclass(frozen=True)
class FamilyPart:
    """A part of a family (``baselines_families``), the heading of its
    column and what the heading stands for, and the stored part of the
    paper's criteria on the same datasets with its configuration;
    ``measures`` names there exact recovery (the truth is the unique
    minimiser) and the mean Hamming distance of the minimisers. The
    baselines of ``curve``, points of the price curve, close the list of
    the part's baselines; the family's measure tables show the others,
    which every part of the family runs. A part with a curve may name the
    stored part of the paper's criteria at every price on its datasets
    (``prices``); a ``tuning`` part runs the curve alone, on the tuning
    datasets of its cell. ``shift`` names the stored part 5 of the tunnel
    on the datasets of the part, with its configuration."""

    name: str
    heading: str
    label: str
    config: FamilyConfig
    paper: str
    paper_config: object
    measures: tuple = ("unique", "hamming")
    curve: tuple = ()
    prices: str = ""
    prices_config: object = None
    tuning: bool = False
    shift: str = ""
    shift_config: object = None

    def __post_init__(self):
        if self.config.baselines[len(self.shared) :] != self.curve:
            raise ValueError(f"{self.name}: the curve must close the list")
        if self.tuning and (self.shared or not self.curve):
            raise ValueError(
                f"{self.name}: a tuning part runs the curve alone"
            )

    @property
    def shared(self):
        """The baselines that every part of the family runs."""
        baselines = self.config.baselines
        return baselines[: len(baselines) - len(self.curve)]


def chambers_parts(quick, data):
    """Family IV: a part per cell, beside the part of the paper's criteria
    on that cell (scripts/run_q1_chambers.py); the cells of
    ``PRICE_CELLS`` also run the price curve, and a part each on their
    tuning subsamples, beside the parts of the criteria at every price."""
    baselines = untuned_baselines(UNTUNED_VIEWS)
    curve = price_curve_baselines(baselines)
    grid = price_curve_baselines(())
    packages = package_versions()
    priced = {cell.key for cell in price_cells()}
    count = QUICK_SUBSAMPLES if quick else None
    parts = []
    for cell in CELLS:
        extra = curve if cell.key in priced else ()
        prices = {}
        if extra:
            prices = {
                "prices": f"chambers_prices_{cell.key}",
                "prices_config": price_config(cell, data, subsamples=count),
                "shift": shift_part(cell),
                "shift_config": shift_config(cell, data, subsamples=count),
            }
        parts.append(
            FamilyPart(
                f"baselines_chambers_{cell.key}",
                cell.key,
                cell.label,
                FamilyConfig(
                    chambers_design(cell, data),
                    baselines + extra,
                    datasets=count,
                    packages=packages,
                ),
                f"chambers_{cell.key}",
                criteria_config(cell, data),
                curve=extra,
                **prices,
            )
        )
    for cell in price_cells():
        name = f"chambers_prices_tune_{cell.key}"
        config = price_config(cell, data, tuning=True, subsamples=count)
        parts.append(
            FamilyPart(
                f"baselines_chambers_tune_{cell.key}",
                cell.key,
                f"{cell.label}, tuning subsamples",
                FamilyConfig(
                    chambers_design(cell, data, tuning=True),
                    grid,
                    datasets=count or TUNING_SUBSAMPLES,
                    packages=packages,
                ),
                name,
                config,
                curve=grid,
                prices=name,
                prices_config=config,
                tuning=True,
            )
        )
    return parts


# By the name that --family takes: the title of its tables, its parts and
# the notes under every table.
FAMILIES = {
    "chambers": ("family IV, light tunnel", chambers_parts, CHAMBERS_NOTES)
}


def _stored_criteria(part, arrays, say):
    """{criterion: (exact cell, distance cell)} of the stored part of the
    paper's criteria on the datasets of ``arrays``, or None when it is not
    saved with the current code, settings and files."""
    if not (RESULTS / f"{part.paper}.json").exists():
        say(f"{part.paper}: not saved")
        return None
    if not is_current(RESULTS, part.paper, part.paper_config):
        say(f"{part.paper}: saved with other code or settings; left out")
        return None
    stored, record = load_part(RESULTS, part.paper, part.paper_config)
    rows = paired_rows(
        arrays["index"], arrays["digest"], stored["index"], stored["digest"]
    )
    names = record["measures"]
    exact, distance = (names.index(name) for name in part.measures)
    measures = stored["measures"][rows]
    # The truth is the unique minimiser exactly when there is one minimiser
    # and it is the truth: a check that the columns are read as named.
    alone = measures[..., names.index("minimisers")] == 1
    found = np.all(
        stored["first_minimiser"][rows] == stored["true_mask"][rows, None],
        axis=-1,
    )
    if not np.array_equal(measures[..., exact] == 1, alone & found):
        raise ValueError(f"{part.paper}: '{part.measures[0]}' disagrees")
    cells = {}
    for number, criterion in enumerate(record["criteria"]):
        failed = stored["failed"][rows, number]
        skipped = np.zeros_like(failed)
        cells[criterion] = (
            _paper_cell(measures[:, number, exact], failed, skipped, 3, 0.0),
            _paper_cell(measures[:, number, distance], failed, skipped, 2),
        )
    return cells


def _family_paper(loaded, say):
    """Rows of the paper's criteria for the tables of a family, a cell
    per part."""
    stored = [
        _stored_criteria(part, arrays, say) for part, arrays, _ in loaded
    ]
    criteria = list(
        dict.fromkeys(c for found in stored if found for c in found)
    )
    rows = {
        "exact": [],
        "answer_hamming": [],
        "class_hamming": [],
        "dag_hamming": [],
    }
    for criterion in criteria:
        exact, distance = [], []
        for found in stored:
            if found is None:
                exact.append("left out")
                distance.append("left out")
            else:
                cells = found.get(criterion, ("—", "—"))
                exact.append(cells[0])
                distance.append(cells[1])
        rows["exact"].append(
            (
                f"criterion {criterion}: the truth is the unique minimiser",
                exact,
            )
        )
        for key in ("answer_hamming", "dag_hamming"):
            rows[key].append((f"criterion {criterion}: minimisers", distance))
        # A criterion answers DAGs, not classes: in the table of class
        # distances its row holds the same distance between DAGs.
        rows["class_hamming"].append(
            (
                f"criterion {criterion}: minimisers, distance between DAGs",
                distance,
            )
        )
    return rows


CRITERIA_CLASS_NOTE = (
    "In the rows of the criteria the distance is between DAGs, as in table "
    "(a): each minimiser against the published graph, a mean over the "
    "minimisers of a subsample; a minimiser is not replaced by its class."
)


PRICE_CURVE_NOTE = (
    "Nothing is chosen on this curve: the methods with a BIC price at "
    "multiples of it, the published BIC price and the 2×BIC declared in "
    "advance among them (the same columns as in the tables above); the "
    "price of each is chosen on the tuning subsamples of the cell, in the "
    "tables below. Cell: share of subsamples whose output is the published "
    "graph / mean structural Hamming distance between the returned class "
    "and the published graph. " + FAILURE_NOTE
)
CLASS_ANSWER = (
    "the returned class is the class of the published graph, which in "
    "every cell is the published graph itself with every edge directed"
)
ANSWER_NOTE = (
    "Answers: a criterion is right when its exact minimum is unique and is "
    "the published graph (“unique minimiser”); a baseline when the class "
    "it returns is the class of the published graph (“class”), which in "
    "every cell is the published graph with every edge directed, so both "
    "answers are that graph; a class match is checked to be exact recovery "
    "on every subsample."
)


def _baseline_curves(part, arrays):
    """``PriceCurve`` of every view of the price curve in a part."""
    design = part.config.design
    return {
        f"{METHODS[method].label}, {view}": price_curve(
            f"{METHODS[method].label}, {view}",
            "class",
            design.seed == CHAMBERS_TUNING_SEED,
            PRICE_FACTORS,
            outcomes,
            design.nodes,
            arrays,
            part.name,
        )
        for (method, view), outcomes in price_outcomes(
            arrays, part.config
        ).items()
    }


def _criterion_curves(name, config, directory, say):
    """The curves of the paper's criteria at every price from their
    stored part, or None when it is not saved with the current code."""
    if not is_current(directory, name, config):
        say(f"{name}: not saved with the current code; left out")
        return None
    arrays, record = load_part(directory, name, config)
    return criterion_curves(arrays, record, config, name)


def price_choice_tables(title, loaded, directory, say):
    """On each cell with a tuning part: the tuning curve of every
    baseline, the price chosen on it with the result on the evaluation
    subsamples and, when the parts of the paper's criteria at every price
    are saved in ``directory``, the joint table of both sides."""
    parts = {}
    for part, arrays, _ in loaded:
        if part.curve:
            parts.setdefault(part.heading, {})[part.tuning] = (part, arrays)
    tables, rows, cells, left_out = [], [], [], []
    for heading, found in parts.items():
        if set(found) != {False, True}:
            say(f"{heading}: a price is chosen with both parts; left out")
            continue
        (tuning_part, tuning_arrays), (part, arrays) = (
            found[True],
            found[False],
        )
        tuning = _baseline_curves(tuning_part, tuning_arrays)
        evaluation = _baseline_curves(part, arrays)
        chosen = chosen_factors(tuning, evaluation, tuning_part.name)
        tables.append(
            Table(
                f"{title}: price of an edge on {tuning_part.label} "
                f"({len(tuning_arrays['index'])} datasets), class match / "
                "class distance",
                ["method"] + [f"{factor:g}×BIC" for factor in PRICE_FACTORS],
                tuning_curve_rows(tuning, chosen),
                [
                    "Share of subsamples whose class matches the class of the "
                    "published graph / mean structural Hamming distance "
                    "between the classes, [k failed] the failures; * marks "
                    "the chosen price.",
                    choice_note(CLASS_ANSWER),
                ],
            )
        )
        rows += [
            [heading] + row for row in choice_rows(tuning, evaluation, chosen)
        ]
        criteria = [
            _criterion_curves(item.prices, item.prices_config, directory, say)
            for item in (tuning_part, part)
        ]
        if None in criteria:
            left_out.append(heading)
        else:
            cells.append(
                (
                    heading,
                    {**criteria[0], **tuning},
                    {**criteria[1], **evaluation},
                )
            )
    if not rows:
        return tables
    tables.append(
        Table(
            f"{title}: each baseline at the price declared in advance, and "
            "at the price chosen on the tuning subsamples",
            ["cell", "method"] + DECLARED_COLUMNS + CHOICE_COLUMNS,
            rows,
            [
                choice_note(CLASS_ANSWER),
                ANSWER_NOTE,
                FAILURE_NOTE,
                CHAMBERS_NOTES[1],
            ],
        )
    )
    if not cells:
        return tables
    notes = [ANSWER_NOTE, CHAMBERS_NOTES[1]]
    if left_out:
        notes.append(
            f"Cells left out: {', '.join(left_out)}; the parts of the "
            "paper's criteria at every price are not saved with the current "
            "code."
        )
    return tables + [
        joint_price_table(
            f"{title}, the paper's criteria and the baselines", cells, notes
        )
    ]


def price_curve_table(title, part, arrays):
    """Exact recovery and the class distance of every method of the price
    curve (a row) at every multiple of the BIC price (a column) on the
    datasets of one part."""
    rows = np.arange(len(arrays["index"]))
    found = []
    for (method, view), columns in price_curve_columns(
        part.config.baselines
    ).items():
        cells = [
            f"{_cell(arrays, rows, column, 'exact', 3, 0.0)} / "
            f"{_cell(arrays, rows, column, 'class_hamming', 2)}"
            for column in columns
        ]
        found.append([f"{METHODS[method].label}, {view}"] + cells)
    return Table(
        f"{title}: price curve on {part.label} ({len(rows)} datasets), "
        "exact / class distance",
        ["method"] + [f"{factor:g}×BIC" for factor in PRICE_FACTORS],
        found,
        [PRICE_CURVE_NOTE],
    )


def greedy_tables(title, loaded, directory, say):
    """The greedy search of GnIES against the exact minimum of its
    likelihood (``greedy_exact_table``) on every cell whose part 5 of the
    tunnel is saved in ``directory`` with the current code."""
    cells = []
    for part, arrays, _ in loaded:
        if not part.shift:
            continue
        if not (directory / f"{part.shift}.json").exists():
            say(f"{part.shift}: not saved; left out")
            continue
        if not is_current(directory, part.shift, part.shift_config):
            say(f"{part.shift}: saved with other code or settings; left out")
            continue
        found, record = load_part(directory, part.shift, part.shift_config)
        cells.append(
            (
                part.heading,
                (part.name, arrays, part.config.baselines),
                (part.shift, found, record),
            )
        )
    if not cells:
        return []
    return [greedy_exact_table(title, cells, [CHAMBERS_NOTES[1]])]


def _part_failures(title, loaded):
    """The failures and the refusals of the parts of ``loaded``."""
    tables = []
    for kind, heading in (
        ("failures", "failures and timeouts"),
        ("refusals", "not run, the design is refused"),
    ):
        records = [
            {**item, "variant": f"{part.heading}: {item['variant']}"}
            for part, _, record in loaded
            for item in record[kind]
        ]
        tables.append(
            _failure_table(
                f"{title}: {heading} (part: variant, cause, count)", records
            )
        )
    return tables


def family_tables(title, loaded, family_notes, say):
    """The tables of a family, a column per part: the measures with the
    paper's criteria, failures, refusals and the settings; then the price
    curve of every part that runs one."""
    baselines = loaded[0][0].shared
    if any(part.shared != baselines for part, _, _ in loaded):
        raise ValueError("The parts of a family run different baselines")
    columns = [
        (part.heading, arrays, np.arange(len(arrays["index"])))
        for part, arrays, _ in loaded
    ]
    notes = tuple(family_notes) + (
        "Columns: "
        + "; ".join(
            f"{part.label}, {len(arrays['index'])} datasets"
            for part, arrays, _ in loaded
        )
        + ". Criteria: the stored parts "
        + ", ".join(part.paper for part, _, _ in loaded)
        + ", paired with these datasets by number and digest; the Hamming "
        "distance of a criterion is between DAGs, its mean over the "
        "minimisers.",
    )
    tables = _measure_tables(
        title,
        baselines,
        columns,
        _family_paper(loaded, say),
        notes,
        keyed={"class_hamming": [CRITERIA_CLASS_NOTE]},
    )
    tables += _part_failures(title, loaded)
    tables.append(
        Table(
            f"{title}: settings of every method",
            ["method", "settings"],
            [
                [METHODS[name].label, text]
                for name, text in FIXED_SETTINGS.items()
            ],
            [UNTUNED_NOTE],
        )
    )
    tables.extend(
        price_curve_table(title, part, arrays)
        for part, arrays, _ in loaded
        if part.curve
    )
    return tables


def run_family_parts(args, directory, say):
    """Run the parts of the family of --family that are not current, then
    write the family's tables."""
    title, build, family_notes = FAMILIES[args.family]
    parts = build(args.quick, args.data)
    unknown = set(args.part) - {part.name for part in parts}
    if unknown:
        raise SystemExit(f"no such part: {', '.join(sorted(unknown))}")
    compute = partial(run_family, data=args.data)
    loaded = []
    for part in parts:
        chosen = not args.tables and (not args.part or part.name in args.part)
        if chosen and is_current(directory, part.name, part.config):
            if not args.rerun:
                say(f"{part.name} is up to date; use --rerun to run it again")
                chosen = False
        if chosen:
            say(f"running {part.name}: {len(part.config.baselines)} baselines")
            _, record = run_part(
                directory, part.name, part.config, compute, args.workers, say
            )
            say(
                f"{part.name}: {record['wall_seconds']:.0f} s, "
                f"{len(record['failures'])} failures"
            )
        if not (directory / f"{part.name}.json").exists():
            say(f"{part.name} not run yet, left out of the tables")
            continue
        arrays, record = load_part(directory, part.name, part.config)
        loaded.append((part, arrays, record))
    if not loaded:
        return
    evaluated = [item for item in loaded if not item[0].tuning]
    tuned = [item for item in loaded if item[0].tuning]
    tables = (
        family_tables(title, evaluated, family_notes, say) if evaluated else []
    )
    tables += price_choice_tables(title, loaded, directory, say)
    tables += greedy_tables(title, evaluated, directory, say)
    if tuned:
        tables += _part_failures(f"{title}, tuning subsamples", tuned)
    text = "\n".join(markdown(table) for table in tables)
    stem = directory / f"baselines_{args.family}_tables"
    stem.with_suffix(".md").write_text(text, encoding="utf-8")
    stem.with_suffix(".json").write_text(
        json.dumps({"tables": as_dicts(tables)}, indent=1, ensure_ascii=False)
        + "\n",
        encoding="utf-8",
    )
    print(text)


# ---------------------------------------------------------------------
# Family I, the equations of laboratory 4: SINDy, a regression per child

EQUATIONS = "equations"
EQUATIONS_PART = "baselines_equations"
# The stored part of the paper's criteria on the samples of the collection
# (scripts/run_q1_equations.py), in the same directory: with --quick both
# parts take the first base sample of every model.
EQUATIONS_CRITERIA = "equations_criteria"
QUICK_BASES = 1
SHORT_SCALINGS = {
    sindy.AS_THEY_ARE: "as they are",
    sindy.UNIT_NORM: "unit norm",
}
EQUATIONS_NOTE = (
    "STLSQ (pysindy) on the weak-form rows of the criteria, each child "
    "apart; its graph is the union over the children of the terms with a "
    "nonzero coefficient. Default: pysindy's threshold 0.1 and ridge "
    "weight 0.05. Tuned: for the samples of a model, among the settings of "
    "the grid that gave a fit on a sample of the other models, the one "
    "with the largest share of true graphs on the samples of all other "
    "models (then the smallest mean Hamming distance, then the default, "
    "then grid order); a failed fit on one of those samples counts as a "
    "wrong graph at distance 12, all candidate edges of the family, "
    "whatever the number of edges available in that sample; with no such "
    "setting the model has no tuned setting and its samples are failed "
    "runs. Unit norm: the terms and the target of a child scaled to unit "
    "norm, so that the threshold is a share of the target's norm. "
    "Criterion: right when the true graph is its unique exact minimiser, "
    "a tie with another graph counted as a miss, as in the tables of the "
    "exact minimisers of the equations; its distances are those of the "
    "first graph of least loss in the order of enumeration. Both sides on "
    "the same weak-form rows, sample by sample (their digests agree)."
)


def equations_part(quick):
    """The configuration of the SINDy part and that of the part of the
    paper's criteria on the same samples."""
    bases = QUICK_BASES if quick else None
    config = sindy.sindy_config(bases=bases, packages=sindy.package_versions())
    return config, experiment_equations_criteria.criteria_config(bases=bases)


def _equations_variants(arrays, config, stored, record):
    """(name, short name, graphs, failed, alone) of the defaults and the
    tuned settings of each scaling and of the paper's criteria on the
    samples of the part, the tuning (models, chosen columns), and the
    samples rebuilt by both parts. A criterion's graph is its first
    minimiser and ``alone`` says whether it is the only one; STLSQ returns
    one graph."""
    rows = sindy.paired_samples(arrays, stored)
    rebuilt = np.flatnonzero(
        ~arrays["sample_failed"] & ~stored["sample_failed"][rows]
    )
    models, chosen = sindy.leave_one_model_out(arrays, config)
    graphs, failed = sindy.tuned(arrays, models, chosen)
    default = config.settings.index(sindy.DEFAULT)
    single = np.ones(len(arrays["truth"]), dtype=bool)
    found = []
    for number, scaling in enumerate(config.scalings):
        found.append(
            (
                f"STLSQ default ({sindy.describe(sindy.DEFAULT)}), {scaling}",
                f"default, {SHORT_SCALINGS[scaling]}",
                arrays["graphs"][:, number, default],
                arrays["failed"][:, number, default],
                single,
            )
        )
    for number, scaling in enumerate(config.scalings):
        found.append(
            (
                f"STLSQ tuned, the model left out, {scaling}",
                f"tuned, {SHORT_SCALINGS[scaling]}",
                graphs[:, number],
                failed[:, number],
                single,
            )
        )
    for number, criterion in enumerate(record["criteria"]):
        found.append(
            (
                f"criterion {criterion}",
                criterion,
                stored["minimiser"][rows, number],
                stored["failed"][rows, number],
                stored["minimisers"][rows, number] == 1,
            )
        )
    return found, (models, chosen), rebuilt


def _share(exact, failed, members):
    """The share of ``members`` where the variant gives the true graph, a
    failure counted as no success (``FAILURE_NOTE``)."""
    return _text(
        exact[members].astype(float),
        int(failed[members].sum()),
        3,
        len(members),
    )


def _distances(graphs, failed, truth, members):
    """Mean Hamming distance, precision and recall of the edges over the
    runs among ``members`` that did not fail, [k] their number when it is
    smaller (``FAILURE_NOTE``)."""
    kept = members[~failed[members]]
    if not len(kept):
        return "n/a"
    precision, recall = sindy.edge_scores(graphs[kept], truth[kept])
    distance = (graphs[kept] != truth[kept]).sum(axis=1)
    text = (
        f"{distance.mean():.2f} / {precision.mean():.3f} / {recall.mean():.3f}"
    )
    return text if len(kept) == len(members) else f"{text} [{len(kept)}]"


def _unbuilt_note(rebuilt, groups):
    """The samples of each group that a part could not rebuild, left out
    of the evaluation of every row alike; the tuning reads the whole SINDy
    part, these samples included."""
    lost = [
        f"{name} {len(members) - int(np.isin(members, rebuilt).sum())} of "
        f"{len(members)}"
        for name, members in groups
        if not np.isin(members, rebuilt).all()
    ]
    if not lost:
        return []
    return [
        "Samples that the SINDy part or the part of the criteria could not "
        f"rebuild, left out of the evaluation of every row: "
        f"{', '.join(lost)}. They stay in the tuning, which reads every "
        "sample of the SINDy part: one the SINDy part rebuilt enters the "
        "choice of the setting for the other models, one it could not is a "
        "failed fit of every setting there."
    ]


def _setting_cell(config, column):
    """The tuned setting of a model as table (iv) prints it."""
    if column == sindy.NO_SETTING:
        return "none (no fit)"
    return sindy.describe(config.settings[column])


def _warnings_note(record):
    """The warnings of the fits that stayed usable, counted, and every
    cause that fails a fit (``sindy.stlsq_terms``); the record of the part
    keeps each distinct warning with its count."""
    found = record["warnings"]
    total = sum(item["count"] for item in found)
    return (
        f"Warnings of fits that stayed usable: {total} ({len(found)} "
        "distinct, kept in the record of the part), the fit of each child "
        "apart, also where the fit of another child of the sample failed. "
        "A fit fails on an exception, on a warning other than a notice "
        "about the interface of a package (DeprecationWarning, "
        "PendingDeprecationWarning, FutureWarning: the warnings kept), on a "
        "coefficient that is not finite, and on terms with a nonzero "
        "coefficient that are not the support of the refit. The warning by "
        "which STLSQ says, word for word, that the threshold removed every "
        "term of a child is an answer, the empty set of terms."
    )


def equations_tables(arrays, record, config, stored, stored_record):
    """Tables (i)-(iv) of SINDy beside the paper's criteria, and the
    failures, on the samples that both parts rebuilt from the same
    weak-form rows."""
    truth = arrays["truth"]
    variants, (models, chosen), rebuilt = _equations_variants(
        arrays, config, stored, stored_record
    )
    every = np.arange(len(truth))
    whole = [(kind, every[arrays["kind"] == kind]) for kind in KINDS] + [
        ("all", every)
    ]
    groups = [(kind, np.intersect1d(m, rebuilt)) for kind, m in whole]
    heads = [f"{kind} ({len(members)})" for kind, members in groups]
    lost = _unbuilt_note(rebuilt, whole)
    exact = {}
    for name, _, graphs, failed, alone in variants:
        # A criterion recovers the truth when the truth is its unique
        # minimiser, the rule of the tables of the exact minimisers of the
        # equations.
        exact[name] = sindy.outcomes(graphs, failed, truth)[0] & alone
    title = "family I, equations"
    tables = [
        Table(
            f"{title}: (i) the graph is the true graph (share of samples)",
            ["method"] + heads,
            [
                [name] + [_share(exact[name], failed, m) for _, m in groups]
                for name, _, _, failed, _ in variants
            ],
            [
                EQUATIONS_NOTE,
                "Grid: threshold "
                + ", ".join(f"{v:g}" for v in dict(config.grid)["threshold"])
                + "; ridge weight "
                + ", ".join(f"{v:g}" for v in dict(config.grid)["alpha"])
                + ".",
                FAILURE_NOTE,
                _warnings_note(record),
            ]
            + lost,
        )
    ]
    model_rows = []
    for model in models:
        members = np.intersect1d(
            np.flatnonzero(arrays["model"] == model), rebuilt
        )
        model_rows.append(
            [
                model,
                str(arrays["kind"][arrays["model"] == model][0]),
                len(members),
            ]
            + [
                _share(exact[name], failed, members)
                for name, _, _, failed, _ in variants
            ]
        )
    tables.append(
        Table(
            f"{title}: (ii) the graph is the true graph, by model",
            ["model", "kind", "samples"]
            + [short for _, short, _, _, _ in variants],
            model_rows,
            ["Columns as the rows of (i).", FAILURE_NOTE] + lost,
        )
    )
    # The defaults of every scaling come first, then the tuned settings,
    # then the criteria.
    names = [name for name, _, _, _, _ in variants]
    failures = {name: failed for name, _, _, failed, _ in variants}
    count = len(config.scalings)
    tuned_names, criteria = names[count : 2 * count], names[2 * count :]
    tables.append(
        Table(
            f"{title}: (iii) McNemar, tuned STLSQ against each criterion",
            ["STLSQ", "criterion"] + [kind for kind, _ in groups],
            [
                [first, second]
                + [
                    base_mcnemar_cell(
                        arrays,
                        m,
                        exact[first][m],
                        exact[second][m],
                        (failures[first][m], failures[second][m]),
                        base_count(arrays, m),
                    )
                    for _, m in groups
                ]
                for first in tuned_names
                for second in criteria
            ],
            [
                "a:b = base samples where STLSQ gives the true graph on more "
                "copies : where the criterion does; the same samples on "
                "both sides.",
                PAIRED_NOTE,
                bases_note(arrays, groups),
            ]
            + lost,
        )
    )
    tables.append(
        Table(
            f"{title}: (iii) Hamming distance / precision / recall of the "
            "edges, means",
            ["method"] + heads,
            [
                [name]
                + [_distances(graphs, failed, truth, m) for _, m in groups]
                for name, _, graphs, failed, _ in variants
            ],
            [
                "Over the 12 candidate edges; precision is 1 when no edge "
                "is returned, recall 1 when the truth has none.",
                FAILURE_NOTE,
            ]
            + lost,
        )
    )
    tables.append(
        Table(
            f"{title}: (iv) the setting chosen for each model, on the "
            "samples of the other models",
            ["model", "kind"] + [f"tuned, {s}" for s in config.scalings],
            [
                [
                    model,
                    str(arrays["kind"][arrays["model"] == model][0]),
                ]
                + [
                    _setting_cell(config, chosen[number, column])
                    for number in range(len(config.scalings))
                ]
                for column, model in enumerate(models)
            ],
            [f"Default: {sindy.describe(sindy.DEFAULT)}."]
            + (
                [
                    "none (no fit): no setting of the grid gave a fit on a "
                    "sample of the other models; the samples of the model "
                    "are failed runs of its tuned row."
                ]
                if (chosen == sindy.NO_SETTING).any()
                else []
            ),
        )
    )
    tables.append(
        _failure_table(
            f"{title}: failures (variant, cause, count)", record["failures"]
        )
    )
    return tables


def run_equations_part(args, directory, say):
    """Run the SINDy part unless it is current, then write its tables
    beside the stored part of the paper's criteria in the same directory,
    which must be current."""
    config, criteria = equations_part(args.quick)
    unknown = set(args.part) - {EQUATIONS_PART}
    if unknown:
        raise SystemExit(f"no such part: {', '.join(sorted(unknown))}")
    if not args.tables:
        if is_current(directory, EQUATIONS_PART, config) and not args.rerun:
            say(f"{EQUATIONS_PART} is up to date; use --rerun to run it again")
        else:
            say(
                f"running {EQUATIONS_PART}: {len(config.settings)} settings, "
                f"{len(config.scalings)} scalings"
            )
            _, record = run_part(
                directory,
                EQUATIONS_PART,
                config,
                sindy.run_sindy,
                args.workers,
                say,
            )
            say(
                f"{EQUATIONS_PART}: {record['wall_seconds']:.0f} s, "
                f"{len(record['failures'])} failures"
            )
    if not (directory / f"{EQUATIONS_PART}.json").exists():
        say(f"{EQUATIONS_PART} not run yet, no tables")
        return
    arrays, record = load_part(directory, EQUATIONS_PART, config)
    if not is_current(directory, EQUATIONS_CRITERIA, criteria):
        command = "scripts/run_q1_equations.py" + (
            " --quick" if args.quick else ""
        )
        raise SystemExit(
            f"{directory / EQUATIONS_CRITERIA} is not saved with the current "
            f"code and collection: run {command} first"
        )
    stored, stored_record = load_part(directory, EQUATIONS_CRITERIA, criteria)
    tables = equations_tables(arrays, record, config, stored, stored_record)
    text = "\n".join(markdown(table) for table in tables)
    stem = directory / f"{EQUATIONS_PART}_tables"
    stem.with_suffix(".md").write_text(text, encoding="utf-8")
    stem.with_suffix(".json").write_text(
        json.dumps({"tables": as_dicts(tables)}, indent=1, ensure_ascii=False)
        + "\n",
        encoding="utf-8",
    )
    print(text)


# ---------------------------------------------------------------------
# The library's likelihood with a free noise variance per regime against
# the GnIES likelihood

SCORE_CHECK_DATASETS = 20
# GnIES fits the coefficients and the noise variances of a node by
# alternating steps from the pooled fit, by default at most 10 of them. The
# long variant allows this many; the package stops earlier when no value
# moves by more than its tolerance and does not say which rule stopped it,
# so the variant is named by what it allows, not as converged.
GNIES_STEPS = 10_000
GNIES_LONG = "GnIES, at most {} alternating steps".format(
    f"{GNIES_STEPS:,}".replace(",", " ")
)


def _centred_in_each_regime(dataset):
    return replace(
        dataset,
        regimes=tuple(
            replace(regime, samples=regime.samples - regime.samples.mean(0))
            for regime in dataset.regimes
        ),
    )


def reversal_table(rows, datasets, defaults):
    """The table of the reversals of ``score_check``: ``rows`` as it
    collects them, on ``datasets`` datasets; ``defaults`` (steps,
    tolerance) of the package's alternation, for the notes."""
    steps, tolerance = defaults
    pairs = (
        ("library", "GnIES"),
        ("library, centred in each regime", "GnIES"),
        ("library, centred in each regime", GNIES_LONG),
        ("GnIES", GNIES_LONG),
    )
    table = []
    for first, second in pairs:
        one = np.array([row[first] for row in rows])
        two = np.array([row[second] for row in rows])
        gap = np.abs(one - two)
        table.append(
            [
                f"{first} − {second}",
                f"{np.median(gap):.2e}",
                f"{gap.max():.2e}",
                f"{np.mean(np.sign(one) == np.sign(two)):.3f}",
            ]
        )
    return Table(
        "The library's pooled score with a noise variance per regime "
        "against the GnIES likelihood (every node a target): loss of a "
        "single-edge reversal minus loss of the true graph, "
        f"{len(rows)} reversals in {datasets} datasets of the base "
        "condition of experiment 1",
        ["pair", "median absolute gap", "largest absolute gap", "same sign"],
        table,
        [
            "Gaps in nats; the differences themselves (GnIES) range from "
            f"{min(row['GnIES'] for row in rows):.1f} to "
            f"{max(row['GnIES'] for row in rows):.1f}.",
            "GnIES centres every environment (an intercept per regime); "
            "the library fits one intercept shared by the regimes.",
            f"GnIES: the package with its defaults, at most {steps} "
            "alternating steps of the fit of the coefficients and the noise "
            f"variances of a node; {GNIES_LONG}: the same with that limit. "
            "The package stops earlier when no value moves by more than "
            f"{tolerance:g} and does not record which rule stopped a fit, "
            "so neither variant is known to have converged.",
        ],
    )


def reversals(score, datasets):
    """Differences of the loss between the true graph and each of its
    single-edge reversals that stay acyclic, in the first ``datasets``
    datasets of the base condition of experiment 1: the library's pooled
    score with a free noise variance per regime against the GnIES
    log-likelihood with every node a target, ``score`` the class of the
    package's score. A reversal keeps the number of edges, of variances
    and of rows of every fit, so both penalties cancel. The library's
    score is also taken on the rows centred in each regime, as GnIES
    centres them, and GnIES also with at most ``GNIES_STEPS`` alternating
    steps of its inner fit instead of its default 10."""
    from dagselect.scoring import POOLED, REGIME, DagScorer, ScoreOptions

    criteria = _paper_parts()["e1"]
    condition = criteria.conditions[0]
    options = ScoreOptions(noise=REGIME, data=POOLED)
    rows = []
    for index in range(datasets):
        dataset = build_dataset(
            criteria.family, criteria.seed, index, condition
        )
        draws = partial(stream, criteria.seed, criteria.family, index, SCORING)
        ours = DagScorer(dataset, options, draws())
        centred = DagScorer(_centred_in_each_regime(dataset), options, draws())
        regimes = [regime.samples for regime in dataset.regimes]
        every = set(range(dataset.node_count))
        theirs = score(regimes, every)
        longer = score(regimes, every, max_iter=GNIES_STEPS)
        space, truth = dataset.space, dataset.true_adjacency

        def mask(graph, space=space):
            return tuple(graph[space.edge_parents, space.edge_children])

        for parent, child in zip(*np.nonzero(truth)):
            other = truth.copy()
            other[parent, child], other[child, parent] = False, True
            if not is_acyclic(other):
                continue
            rows.append(
                {
                    "index": index,
                    "reversed": [int(parent), int(child)],
                    "library": ours.loss(mask(other)) - ours.loss(mask(truth)),
                    "library, centred in each regime": centred.loss(
                        mask(other)
                    )
                    - centred.loss(mask(truth)),
                    "GnIES": theirs.full_score(truth.astype(int))
                    - theirs.full_score(other.astype(int)),
                    GNIES_LONG: longer.full_score(truth.astype(int))
                    - longer.full_score(other.astype(int)),
                }
            )
    return rows


def package_defaults(score):
    """(steps, tolerance) of the alternation of the package's ``score``
    with its defaults."""
    found = inspect.signature(score).parameters
    return found["max_iter"].default, found["tol"].default


# The local scores of the paper's own-shift criterion against the GnIES
# score with every variable declared intervened, on the conditions of
# experiment 1 where the two are one likelihood. A local score of the
# package above the library's by more than ABOVE nats is a worse fit of the
# node, far beyond the rounding of either fit.
ABOVE = 1e-6
QUICK_SCORE_CHECK_DATASETS = 2


def gnies_loss(score, node, parents, rows, weight, regimes):
    """The package's local score of ``node`` given ``parents`` on the
    library's sign and constant: the package gives
    -1/2 sum_r n_r (1 + ln w_r) - lambda (|S| + R) for R regimes and N
    rows in all, so its negative less N/2 and lambda R is
    1/2 sum_r n_r ln w_r + lambda |S|."""
    return -score.local_score(node, set(parents)) - (
        rows / 2 + weight * regimes
    )


def _local_table(space, local):
    """``experiment_metrics.local_table`` of the local scores
    ``local(node, parents)``, in its layout."""
    from types import SimpleNamespace

    from dagselect.experiment_metrics import local_table

    return local_table(
        SimpleNamespace(
            space=space,
            local=lambda node, parents: SimpleNamespace(
                total=local(node, parents)
            ),
        )
    )


def local_scores(score, datasets):
    """Per dataset, the first ``datasets`` of each condition of experiment
    1 where every regime enters every fit (``every_regime_in_every_fit``),
    and per price of ``H7_MULTIPLES``: the tables of local scores of every
    node and set of parents of the paper's own-shift criterion at that
    price and of the package's score (``score`` its class, with its
    defaults, ``gnies_loss``), and the parent set of each node in the true
    graph. Where the defaults leave the package above the library by more
    than ``ABOVE`` on a local score of a condition and price, every dataset
    of them also gets the package's table with at most ``GNIES_STEPS``
    alternating steps."""
    from dagselect.experiment_criteria import fresh_score
    from dagselect.experiment_metrics import full_space, parent_codes

    criteria = _paper_parts()["e1"]
    named = {criterion.name: criterion for criterion in criteria.criteria}
    rows = []
    for condition in criteria.conditions:
        if not every_regime_in_every_fit(condition):
            continue
        found = []
        for index in range(datasets):
            dataset = build_dataset(
                criteria.family, criteria.seed, index, condition
            )
            space = dataset.space
            # The tables and the enumeration of the DAGs read every other
            # node as a candidate parent.
            if space != full_space(dataset.node_count):
                raise ValueError(
                    f"Dataset {(condition.name, index)}: a pair of nodes is "
                    "no candidate edge"
                )
            draws = partial(
                stream, criteria.seed, criteria.family, index, SCORING
            )
            regimes = [regime.samples for regime in dataset.regimes]
            count = sum(len(samples) for samples in regimes)
            every = set(range(dataset.node_count))
            for multiple in H7_MULTIPLES:
                name = h7_criterion(H7_SCORES[0], multiple, "e1")
                ours = fresh_score(named[name], dataset, draws)
                weight = multiple * np.log(count) / 2
                fit = (count, weight, len(regimes))
                theirs = score(regimes, every, lmbda=weight)
                row = {
                    "condition": condition.name,
                    "index": index,
                    "multiple": multiple,
                    "truth": parent_codes(space, dataset.true_mask)[
                        0
                    ].tolist(),
                    "library": _local_table(space, ours.local).tolist(),
                    "GnIES": _local_table(
                        space,
                        lambda node, parents, theirs=theirs: gnies_loss(
                            theirs, node, parents, *fit
                        ),
                    ).tolist(),
                }
                found.append((row, regimes, every, fit, space))
        for multiple in H7_MULTIPLES:
            group = [item for item in found if item[0]["multiple"] == multiple]
            above = [
                np.array(row["GnIES"]) - np.array(row["library"]) > ABOVE
                for row, *_ in group
            ]
            if not np.any(above):
                continue
            for row, regimes, every, fit, space in group:
                longer = score(
                    regimes, every, lmbda=fit[1], max_iter=GNIES_STEPS
                )
                row[GNIES_LONG] = _local_table(
                    space,
                    lambda node, parents, longer=longer: gnies_loss(
                        longer, node, parents, *fit
                    ),
                ).tolist()
        rows += [row for row, *_ in found]
    return rows


def _local_cells(rows):
    """The cells of ``local_score_table`` after the condition and the
    price, over ``rows`` of ``local_scores``."""
    from dagselect.experiment_metrics import (
        enumerated_dags,
        full_space,
        graph_losses,
        minimisers,
    )

    gaps, longer, truth, agree = [], [], [], 0
    for row in rows:
        library = np.array(row["library"])
        theirs = np.array(row["GnIES"])
        nodes = len(library)
        if library.shape != (nodes, 1 << (nodes - 1)) or not (
            np.isfinite(library).all() and np.isfinite(theirs).all()
        ):
            raise ValueError(
                f"Dataset {(row['condition'], row['index'])} at "
                f"{row['multiple']:g}×BIC: a local score is missing"
            )
        gaps.append((library - theirs).ravel())
        if GNIES_LONG in row:
            longer.append((np.array(row[GNIES_LONG]) - library).ravel())
        truth.append(
            (library - theirs)[np.arange(nodes), row["truth"]].ravel()
        )
        space = full_space(nodes)
        dags = enumerated_dags(space)
        agree += np.array_equal(
            minimisers(graph_losses(library, space, dags)),
            minimisers(graph_losses(theirs, space, dags)),
        )
    gaps = np.concatenate(gaps)
    long_cell = "—"
    if longer:
        longer = np.concatenate(longer)
        long_cell = f"{int(np.sum(longer > ABOVE))} of {len(longer)}"
    return [
        len(gaps),
        f"{gaps.min():.2e}",
        f"{gaps.max():.2e}",
        f"{int(np.sum(-gaps > ABOVE))} of {len(gaps)}",
        long_cell,
        f"{np.abs(np.concatenate(truth)).max():.1e}",
        f"{agree} of {len(rows)}",
    ]


def local_score_table(rows, datasets, defaults):
    """The table of ``local_scores``: a row per condition and price, then
    per price and over both prices for all conditions; ``rows`` as it
    collects them on the first ``datasets`` datasets of each condition,
    ``defaults`` (steps, tolerance) of the package's alternation for the
    notes."""
    steps, tolerance = defaults
    conditions = list(dict.fromkeys(row["condition"] for row in rows))
    multiples = sorted({row["multiple"] for row in rows})
    table = []
    for condition in conditions:
        for multiple in multiples:
            chosen = [
                row
                for row in rows
                if row["condition"] == condition
                and row["multiple"] == multiple
            ]
            table.append(
                [condition, f"{multiple:g}×BIC"] + _local_cells(chosen)
            )
    for multiple in multiples:
        chosen = [row for row in rows if row["multiple"] == multiple]
        table.append(["all", f"{multiple:g}×BIC"] + _local_cells(chosen))
    table.append(["all", "both"] + _local_cells(rows))
    nodes = len(rows[0]["library"])
    return Table(
        "The paper's own-shift criterion against the GnIES score with every "
        "variable declared intervened: the library's local score minus the "
        "package's, every node and set of parents of the first "
        f"{datasets} datasets of each condition of experiment 1 where "
        "every regime enters every fit",
        [
            "condition",
            "price of an edge",
            "local scores",
            "smallest difference",
            "largest difference",
            f"package above by more than {ABOVE:g}",
            f"the same, {GNIES_LONG}",
            "largest |difference| at the true parents",
            f"same best DAG of {nodes} nodes",
        ],
        table,
        [
            "Differences in nats. The criteria “"
            + "” and “".join(
                h7_criterion(H7_SCORES[0], multiple, "e1")
                for multiple in multiples
            )
            + "” of experiment 1 against GnIESScore(data, every variable, "
            "lmbda = c ln(N)/2) with its other settings at their defaults "
            f"(at most {steps} alternating steps, tolerance {tolerance:g}), "
            "c the multiple of the BIC price and N the rows of the dataset; "
            "the package's local score -1/2 Σ_r n_r (1 + ln ω_r) - λ (|S| + "
            "R), R regimes, is negated and less N/2 and λ R to stand on the "
            "library's sign and constant.",
            f"Package above: local scores where the package exceeds the "
            f"library by more than {ABOVE:g} nats, a worse fit of the node. "
            f"{GNIES_LONG}: the same with that limit, run only on the "
            "conditions and prices where the defaults leave such a local "
            "score (— elsewhere); in the rows of all conditions, over the "
            "conditions and prices where it ran.",
            "At the true parents: the parent set of each node in the true "
            "graph. Same best DAG: datasets on which the DAGs of least loss "
            f"over every DAG of the {nodes} nodes, the exact enumeration of "
            "the library on each table of local scores (minimisers within "
            "its tolerance), are the same under both.",
            "Conditions: "
            + ", ".join(conditions)
            + "; where every regime enters the fit of every node (hidden "
            "targets or noise interventions), the paper's own-shift score "
            "and the GnIES score are one likelihood.",
        ],
    )


def score_check(datasets=SCORE_CHECK_DATASETS):
    """The tables of ``reversals`` and of ``local_scores`` on the first
    ``datasets`` datasets, and their rows by name."""
    # Imported here: only this check reads GnIES's own score, and the runs
    # of the baselines do not need it.
    from gnies.scores import GnIESScore

    rows = reversals(GnIESScore, datasets)
    local = local_scores(GnIESScore, datasets)
    defaults = package_defaults(GnIESScore)
    return (
        [
            reversal_table(rows, datasets, defaults),
            local_score_table(local, datasets, defaults),
        ],
        {"reversals": rows, "local scores": local},
    )


# ---------------------------------------------------------------------


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--quick", action="store_true")
    parser.add_argument("--workers", type=int, default=MOST_WORKERS)
    parser.add_argument("--rerun", action="store_true")
    parser.add_argument("--tables", action="store_true")
    parser.add_argument("--part", action="append", default=[])
    parser.add_argument("--family", choices=sorted([*FAMILIES, EQUATIONS]))
    parser.add_argument("--data", type=Path, default=None)
    parser.add_argument("--score-check", action="store_true")
    args = parser.parse_args()
    if args.data is not None and args.family in (None, EQUATIONS):
        parser.error("--data names the files of --family chambers")
    if args.score_check:
        directory = RESULTS / "quick" if args.quick else RESULTS
        directory.mkdir(parents=True, exist_ok=True)
        tables, rows = score_check(
            QUICK_SCORE_CHECK_DATASETS if args.quick else SCORE_CHECK_DATASETS
        )
        text = "\n".join(markdown(table) for table in tables)
        (directory / "baselines_score_check.md").write_text(text, "utf-8")
        (directory / "baselines_score_check.json").write_text(
            json.dumps(
                {"tables": as_dicts(tables), **rows},
                indent=1,
                ensure_ascii=False,
            )
            + "\n",
            encoding="utf-8",
        )
        print(text)
        return
    if not 1 <= args.workers <= MOST_WORKERS:
        parser.error(f"use between 1 and {MOST_WORKERS} workers")
    directory = RESULTS / "quick" if args.quick else RESULTS
    start = time.perf_counter()

    def say(message):
        print(f"[{time.perf_counter() - start:6.0f} s] {message}", flush=True)

    if args.family == EQUATIONS:
        run_equations_part(args, directory, say)
        return
    if args.family is not None:
        run_family_parts(args, directory, say)
        return
    parts = baseline_parts(args.quick)
    unknown = set(args.part) - {part for part, _, _ in parts}
    if unknown:
        parser.error(f"no such part: {', '.join(sorted(unknown))}")
    configs = {}
    for part, config, compute in parts:
        config = configured(directory, part, config, configs, say)
        if config is None:
            continue
        configs[part] = config
        if args.tables or (args.part and part not in args.part):
            continue
        if is_current(directory, part, config) and not args.rerun:
            say(f"{part} is up to date; use --rerun to run it again")
            continue
        say(f"running {part}: {len(config.baselines)} baselines")
        _, record = run_part(
            directory, part, config, compute, args.workers, say
        )
        say(
            f"{part}: {record['wall_seconds']:.0f} s, "
            f"{len(record['failures'])} failures"
        )
    loaded, missing = {}, []
    for part, _, _ in parts:
        if part in configs and (directory / f"{part}.json").exists():
            config = configs[part]
            loaded[part] = (*load_part(directory, part, config), config)
        else:
            missing.append(part)
    if missing:
        say(f"not run yet, left out of the tables: {', '.join(missing)}")
    if not loaded:
        return
    # The paper's parts of the same size: the quick parts pair with the
    # quick baselines, and a quick check needs no full run.
    size = "quick" if args.quick else "full"
    tables, grids = all_tables(loaded, paper_parts(directory, size, say))
    text = "\n".join(markdown(table) for table in tables)
    (directory / "baselines_tables.md").write_text(text, encoding="utf-8")
    (directory / "baselines_tables.json").write_text(
        json.dumps(
            {"tables": as_dicts(tables), "tuning": grids},
            indent=1,
            ensure_ascii=False,
        )
        + "\n",
        encoding="utf-8",
    )
    print(text)


if __name__ == "__main__":
    main()
