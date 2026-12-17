"""Tables of the experiments, computed from stored arrays only.

No module that computes results imports this one (a test checks it), so
a new or changed table needs no rerun and leaves the stored results
current.

A dataset can give a row no value for three reasons, which the tables
keep apart. A run that ended with an error is a failure of the method: a
share of successes counts it as no success and shows [k failed], and
McNemar counts it as a wrong answer. A design that the scorer refuses,
and a dataset whose truth or exact reference could not be built, are not
failures of the method: they leave the denominator, and are counted in
the cell or in a note. Other measures are means or medians over the runs
that finished, with their number in brackets whenever it is smaller than
the number of datasets of the row. A signed-rank test pairs the datasets
on which both runs finished, and a test left without a pair says so.
Every failure and skip is listed with its count.
"""

from dataclasses import asdict, dataclass, field

import numpy as np
from scipy.stats import rankdata

from .experiment_criteria import NO_PRIOR, SHARED_SHIFT, added_price, expanded
from .experiment_metrics import (
    EXACT,
    NO_TEST,
    TIE_TOLERANCE,
    calibration,
    mcnemar,
    signed_rank,
    tied,
)
from .experiment_prices import hidden_pairs
from .experiment_sampling import MEASURES as SAMPLING_MEASURES
from .experiment_sampling import RULES
from .experiment_search import (
    ESTIMATES,
    SAMPLING_KINDS,
    UNITS,
    reaches,
    tuning_choices,
)
from .experiment_search import MEASURES as SEARCH_MEASURES
from .scoring import MEAN, OBSERVATIONAL_DATA
from .stability import WASSERSTEIN

# The main comparison of experiment 1: the base size with known and with
# hidden targets, for both kinds of intervention.
MAIN_CONDITIONS = ("base", "noise, hidden targets", "do", "do, hidden targets")
# A paired test with no pair left is not a test in which no pair differs.
NO_PAIRS = "n/a (no pairs)"
# The tolerance of a tie as the notes print it (``experiment_metrics``).
TIE_TEXT = f"{TIE_TOLERANCE:.0e}".replace("e-0", "e-")
# ``experiment_metrics.median_graph``, which the stored outcomes of the
# graph of the edges above 1/2 come from.
MEDIAN_NOTE = (
    "The graph of the edges above 1/2 keeps an edge whose probability "
    f"exceeds 1/2 by more than {TIE_TEXT}: the two orientations of an "
    "edge the data cannot orient have probability 1/2 each up to "
    f"rounding, so an edge within {TIE_TEXT} of 1/2 is left out."
)


@dataclass
class Table:
    title: str
    columns: list
    rows: list
    notes: list = field(default_factory=list)


def markdown(table):
    """The table as Markdown, with its notes below it. A literal "|" in a
    column name or a cell is written "\\|": bare, it would end the cell,
    and the cells after it would move to the right. A backslash is doubled
    first, since one just before a pipe would turn that escape into an
    escaped backslash and a bare pipe; a newline, which a failure cause
    can hold, would end the row and is written as a space. The title and
    the notes are not in the grid and stay as they are. The table itself
    is left unchanged, since the JSON is written from it after the
    Markdown."""

    def cell(value):
        text = str(value).replace("\\", "\\\\").replace("|", "\\|")
        return text.replace("\n", " ")

    lines = [f"### {table.title}", ""]
    lines.append("| " + " | ".join(map(cell, table.columns)) + " |")
    lines.append("|" + "---|" * len(table.columns))
    for row in table.rows:
        lines.append("| " + " | ".join(map(cell, row)) + " |")
    lines += [""] + [f"{note}" for note in table.notes]
    return "\n".join(lines).rstrip() + "\n"


def as_dicts(tables):
    """The tables as plain data for the JSON output, every cell with its
    raw text: the escape of a pipe belongs to the Markdown only."""
    return [asdict(table) for table in tables]


def _number(value, digits=3):
    return "n/a" if not np.isfinite(value) else f"{value:.{digits}f}"


def _p_value(value):
    return f"{value:.2g}" if value >= 1e-4 else "<1e-4"


def _mean_cell(values, total, digits=3):
    """Mean of the values (finite by construction) and their number when
    it is smaller than ``total``."""
    if not len(values):
        return "n/a"
    if not np.all(np.isfinite(values)):
        raise ValueError("A value of a variant that ran is missing")
    text = _number(float(np.mean(values)), digits)
    return text if len(values) == total else f"{text} [{len(values)}]"


def _mcnemar_cell(first, second, total, failed=None):
    """ "a:b p=..." of paired successes, with their number when it is
    smaller than ``total``. ``failed``, the failed runs of each side among
    the pairs, adds their counts; a failed run is a wrong answer whatever
    outcome it holds, so that the rule does not rest on the parts storing
    none for it."""
    if not len(first):
        return NO_PAIRS
    if failed is not None:
        first = np.asarray(first, dtype=bool) & ~failed[0]
        second = np.asarray(second, dtype=bool) & ~failed[1]
    test = mcnemar(first, second)
    cell = f"{test.first_only}:{test.second_only} p={_p_value(test.p_value)}"
    if len(first) < total:
        cell += f" [{len(first)}]"
    return cell if failed is None else _failed_pair(cell, *failed)


def _calibration_cell(probabilities, outcomes):
    if not len(probabilities):
        return "n/a"
    found = calibration(probabilities, outcomes)
    return f"{found.brier:.4f} / {found.expected_error:.4f}"


def _counted_calibration_cell(probabilities, outcomes, total):
    """``_calibration_cell`` pooled over the datasets that ``probabilities``
    holds, one row each, with their number when it is smaller than
    ``total``: the pool must not shrink unseen when a run fails."""
    cell = _calibration_cell(probabilities, outcomes)
    if 0 < len(probabilities) < total:
        cell += f" [{len(probabilities)}]"
    return cell


def _ran(arrays, rows, column):
    """Rows where the variant neither failed nor was skipped."""
    ran = ~arrays["failed"][rows, column]
    if "skipped" in arrays:
        ran &= ~arrays["skipped"][rows, column]
    return rows[ran]


# Experiments 1 and 4 store one row per dataset and condition. A dataset
# that could not be built has no digest and no true graph (its mask is a
# placeholder) and is flagged failed for every criterion; a refused design
# is flagged skipped. Neither is a failure of the criterion.
CRITERIA_FAILURE_NOTE = (
    "A share of successes is over the datasets of the condition that have "
    "a true graph and whose design the scorer accepts, a failed run "
    "counted as no success: [n] is their number when it is smaller than "
    "the datasets of the condition, [k failed] the failed runs among them. "
    "Other cells are over the runs that finished, [k] their number when it "
    "is smaller."
)
CRITERIA_PAIRED_NOTE = (
    "McNemar pairs every dataset of the two rows that has a true graph and "
    "whose design both scorers accept; a failed run is a wrong answer, "
    "[a / b failed] counts them on the first / second side. [n] is the "
    "number of pairs when it is smaller than the datasets of the "
    "condition; n/a (no pairs) where none is left. p-values are exact "
    "two-sided and not corrected for the number of comparisons."
)
# The outcomes of experiments 1 and 4 that are shares of successes.
CRITERIA_SHARES = ("unique", "among", "random_pick", "pi_graph_exact")


def _share_rows(arrays, rows, column):
    """The rows among ``rows`` that a share of successes of the criterion
    in ``column`` counts: the dataset was built, so its truth exists, and
    the scorer accepted its design. A failed run among them counts as no
    success."""
    built = arrays["digest"][rows] != ""
    return rows[built & ~arrays["skipped"][rows, column]]


def _share_cell(arrays, rows, column, measure, total, digits=3):
    """The share of successes ``measure`` of a criterion over the rows
    ``_share_rows`` keeps of ``rows``, ``total`` the datasets assigned to
    the cell; an error where a run that finished has no value."""
    counted = _share_rows(arrays, rows, column)
    failed = arrays["failed"][counted, column]
    values = np.asarray(arrays[measure][counted, column], dtype=float)
    if np.isnan(values[~failed]).any():
        raise ValueError("A value of a variant that ran is missing")
    return _success_cell(values, failed, digits, total)


def _usable_pairs(arrays, sides):
    """Which pairs of two rows of a paired table, ``sides`` = ((rows,
    column), (rows, column)) matched position by position, are usable:
    the dataset was built on both sides and neither scorer refused it.
    Returns that mask and how many pairs were left out because a dataset
    could not be built, and because a design was refused. More than two
    sides are matched the same way."""
    lost = np.zeros(len(sides[0][0]), dtype=bool)
    refused = np.zeros_like(lost)
    for rows, column in sides:
        lost |= arrays["digest"][rows] == ""
        refused |= arrays["skipped"][rows, column]
    refused &= ~lost
    return ~lost & ~refused, int(lost.sum()), int(refused.sum())


def _unique_mcnemar(arrays, sides, total):
    """McNemar on the unique-minimiser outcome of two rows of a paired
    table over their usable pairs (``_usable_pairs``), a failed run a
    wrong answer: the cell and the pairs left out, as (cell, could not be
    built, refused)."""
    usable, lost, refused = _usable_pairs(arrays, sides)
    (first_rows, first), (second_rows, second) = sides
    first_rows, second_rows = first_rows[usable], second_rows[usable]
    cell = _mcnemar_cell(
        arrays["unique"][first_rows, first] == 1,
        arrays["unique"][second_rows, second] == 1,
        total,
        (
            arrays["failed"][first_rows, first],
            arrays["failed"][second_rows, second],
        ),
    )
    return cell, lost, refused


def _left_out_note(lost, refused, what="Pairs"):
    """The note of a paired table on the pairs it left out: ``lost`` maps
    a column to its datasets that could not be built, which every row
    leaves out alike, ``refused`` maps (row, column) to the further
    datasets on which a scorer refused the design of one side. ``what``
    names the units the table pairs."""
    parts = [
        f"{column}: {count} could not be built"
        for column, count in lost.items()
        if count
    ]
    parts += [
        f"{row} in {column}: {count} refused by the scorer"
        for (row, column), count in refused.items()
        if count
    ]
    if not parts:
        return []
    return [f"{what} left out: {'; '.join(parts)}."]


def _unbuilt_note(arrays, groups):
    """The note that counts, by condition, the datasets that could not be
    built, which every row leaves out alike; ``groups`` lists (condition
    name, its rows)."""
    lost = [
        f"{name} {int(np.sum(arrays['digest'][rows] == ''))} of {len(rows)}"
        for name, rows in groups
        if np.any(arrays["digest"][rows] == "")
    ]
    if not lost:
        return []
    return [
        "Datasets that could not be built, so have no true graph, left out "
        f"of every row: {', '.join(lost)}."
    ]


def _condition_rows(arrays, config, name):
    names = [condition.name for condition in config.conditions]
    return np.flatnonzero(arrays["condition"] == names.index(name))


def _indexed_rows(arrays, number):
    """Rows of condition ``number`` in the order of the dataset index, by
    which the tables pair conditions and parts. A dataset stored twice
    under one condition is an error: its pairs would be ambiguous."""
    rows = np.flatnonzero(arrays["condition"] == number)
    index = arrays["index"][rows]
    _once(index, f"Condition {number}")
    return rows[np.argsort(index, kind="stable")]


def _once(index, holder):
    """An error naming the first dataset index stored twice, if any."""
    values, counts = np.unique(index, return_counts=True)
    if np.any(counts > 1):
        twice = values[counts > 1][0]
        raise ValueError(f"{holder} holds dataset {twice} twice")


def _paired_rows(arrays, numbers):
    """Rows of conditions that share their SCMs, matched by the index; an
    error if they do not hold the same datasets, or if a dataset built
    under all of them has another true graph under one. A dataset that
    could not be built under one of them holds a placeholder for its
    true graph there, so it is not compared; the tables leave it out of
    the pairs."""
    found = [_indexed_rows(arrays, number) for number in numbers]
    for rows in found[1:]:
        if not np.array_equal(
            arrays["index"][rows], arrays["index"][found[0]]
        ):
            raise ValueError("Paired conditions hold different SCMs")
    built = np.all([arrays["digest"][rows] != "" for rows in found], axis=0)
    for rows in found[1:]:
        if not np.array_equal(
            arrays["true_mask"][rows[built]],
            arrays["true_mask"][found[0][built]],
        ):
            raise ValueError("Paired conditions hold different SCMs")
    return found


def _hidden_against_known(arrays, conditions, columns, label, title):
    """McNemar on the unique-minimiser outcome of the criterion in column
    ``columns[0]`` on a condition with hidden targets against that in
    ``columns[1]`` on the same rows with the targets known: one column of
    the table per such pair of conditions."""
    hidden_column, known_column = columns
    pairs = hidden_pairs(conditions)
    names = [
        f"{conditions[known].name} / {conditions[hidden].name}"
        for known, hidden in pairs
    ]
    cells, lost, refused = [], {}, {}
    for (known, hidden), name in zip(pairs, names, strict=True):
        known_rows, hidden_rows = _paired_rows(arrays, (known, hidden))
        cell, lost[name], refused[label, name] = _unique_mcnemar(
            arrays,
            ((hidden_rows, hidden_column), (known_rows, known_column)),
            len(known_rows),
        )
        cells.append(cell)
    return Table(
        title,
        ["pair"] + names,
        [[label] + cells],
        [
            "Each column: a condition with known targets / the same rows "
            "with the targets hidden. a:b = datasets where only the first "
            "criterion is right : only the second is right.",
            CRITERIA_PAIRED_NOTE,
        ]
        + _left_out_note(lost, refused),
    )


def criteria_tables(arrays, record, config):
    """Every table of experiment 1.

    Comparisons and notes on omitted datasets identify criteria by name,
    so each name must identify a single column.
    """
    columns = {}
    for column, criterion in enumerate(config.criteria):
        if criterion.name in columns:
            raise ValueError(f"Duplicate criterion name {criterion.name!r}")
        columns[criterion.name] = column
    arrays = expanded(arrays)
    main = [
        name
        for name in MAIN_CONDITIONS
        if name in [condition.name for condition in config.conditions]
    ]
    every = [condition.name for condition in config.conditions]
    # A dataset that could not be built has no true graph.
    built = arrays["digest"] != ""
    tables = [
        _criteria_values(
            arrays,
            config,
            main,
            "unique",
            "E1 main: the truth is the unique minimiser, known against "
            "hidden targets",
        ),
        _criteria_values(
            arrays,
            config,
            main,
            "among",
            "E1: the truth is among the minimisers (ties count), known "
            "against hidden targets",
        ),
        _criteria_values(
            arrays,
            config,
            main,
            "random_pick",
            "E1: chance that a minimiser drawn at random is the truth "
            "(1 / number of minimisers when the truth is among them, else 0)",
        ),
        _criteria_values(
            arrays,
            config,
            main,
            "minimisers",
            "E1: number of tied minimisers, mean",
            digits=2,
        ),
        _criteria_values(
            arrays,
            config,
            every,
            "unique",
            "E1: the truth is the unique minimiser, by condition",
        ),
        _criteria_values(
            arrays,
            config,
            every,
            "hamming",
            "E1: mean structural Hamming distance of the minimisers to the "
            "truth, by condition",
            digits=2,
        ),
        _criteria_values(
            arrays,
            config,
            main,
            "p_truth",
            "E1: exact posterior probability of the true graph, mean",
        ),
        _criteria_values(
            arrays,
            config,
            main,
            "edges",
            "E1: edges of the minimiser, mean (the truth has "
            f"{_true_edges(arrays, config, main, built)})",
            digits=2,
        ),
    ]
    for reference in ("pooled", "observational"):
        if reference in columns:
            tables.append(_criteria_mcnemar(arrays, config, every, reference))
    reference, variants = _stability_distances(config)
    if reference is not None and variants:
        tables.append(
            _criteria_mcnemar(arrays, config, every, reference, variants)
        )
    tables.append(_criteria_pairs(arrays, config, every))
    cross = ("regime + γ=ln(m)/2", "pooled + γ=ln(m)/2")
    if set(cross) <= columns.keys() and hidden_pairs(config.conditions):
        tables.append(
            _hidden_against_known(
                arrays,
                config.conditions,
                [columns[name] for name in cross],
                f"{cross[0]}, hidden targets, against {cross[1]}, known",
                "E1: McNemar of the regime score with hidden targets against "
                "the pooled score with known targets (unique minimiser = "
                "truth)",
            )
        )
    tables.append(_criteria_calibration(arrays, config, main))
    for name in main[:2]:
        rows = _condition_rows(arrays, config, name)
        labelled = [
            (
                criterion.name,
                arrays["edge_marginals"][_ran(arrays, rows, column), column],
                arrays["true_mask"][_ran(arrays, rows, column)],
            )
            for column, criterion in enumerate(config.criteria)
        ]
        tables.append(
            reliability_table(
                f"E1: reliability of the exact edge marginals, {name}: "
                "share of true edges (pairs) per bin of the marginal",
                labelled,
            )
        )
    tables.append(_fitted_table(record))
    tables.append(
        _failure_table(
            record, "failures", "Failures (variant, cause, datasets)"
        )
    )
    tables.append(
        _failure_table(
            record,
            "refusals",
            "Skipped: the scorer refuses the options for this design "
            "(variant, reason, datasets)",
        )
    )
    return tables


def _true_edges(arrays, config, conditions, built):
    """Mean number of true edges over the built datasets of the
    ``conditions`` a table shows: a condition it does not show can hold
    other graphs."""
    rows = [_condition_rows(arrays, config, name) for name in conditions]
    rows = np.concatenate(rows) if rows else np.array([], dtype=int)
    rows = rows[built[rows]]
    if not len(rows):
        return "n/a"
    return f"{arrays['true_mask'][rows].sum(axis=1).mean():.2f}"


def _criteria_values(arrays, config, conditions, measure, title, digits=3):
    rows = []
    for column, criterion in enumerate(config.criteria):
        cells = []
        for name in conditions:
            every = _condition_rows(arrays, config, name)
            if measure in CRITERIA_SHARES:
                cells.append(
                    _share_cell(
                        arrays, every, column, measure, len(every), digits
                    )
                )
                continue
            ran = _ran(arrays, every, column)
            cells.append(
                _mean_cell(arrays[measure][ran, column], len(every), digits)
            )
        rows.append([criterion.name] + cells)
    groups = [
        (name, _condition_rows(arrays, config, name)) for name in conditions
    ]
    return Table(
        title,
        ["criterion"] + list(conditions),
        rows,
        [CRITERIA_FAILURE_NOTE] + _unbuilt_note(arrays, groups),
    )


def _stability_distances(config):
    """Return the mean Wasserstein reference name or None and the other
    distance or aggregate columns at stability weight 1. Only observational
    scores with a shared shift and no prior qualify. Two references raise
    ValueError.
    """
    reference, variants = None, []
    for column, criterion in enumerate(config.criteria):
        score = criterion.options
        if (
            criterion.sparsity != NO_PRIOR
            or criterion.shift != SHARED_SHIFT
            or score.data != OBSERVATIONAL_DATA
            or score.stability_weight != 1
        ):
            continue
        if score.distance == WASSERSTEIN and score.aggregate == MEAN:
            if reference is not None:
                raise ValueError(
                    f"Both {reference!r} and {criterion.name!r} are mean "
                    "Wasserstein references at weight 1"
                )
            reference = criterion.name
        else:
            variants.append(column)
    return reference, variants


def _criteria_mcnemar(arrays, config, conditions, reference, columns=None):
    """Return the discordant counts and exact p-values against ``reference``
    on the unique-minimiser outcome. Compare all other criteria by default.
    Given ``columns``, compare just those indices in order and list changes
    in score options from the reference to each variant.
    """
    names = [criterion.name for criterion in config.criteria]
    other = names.index(reference)
    rows, lost, refused = [], {}, {}
    notes = [CRITERIA_PAIRED_NOTE]
    original = asdict(config.criteria[other].options)
    for column in range(len(names)) if columns is None else columns:
        if column == other:
            continue
        name = names[column]
        if columns is not None:
            options = asdict(config.criteria[column].options)
            changes = ", ".join(
                f"{key} {original[key]} → {value}"
                for key, value in options.items()
                if original[key] != value
            )
            notes.append(f"From {reference} to {name}, {changes}.")
        cells = []
        for condition in conditions:
            every = _condition_rows(arrays, config, condition)
            cell, lost[condition], refused[name, condition] = _unique_mcnemar(
                arrays, ((every, column), (every, other)), len(every)
            )
            cells.append(cell)
        rows.append([name] + cells)
    return Table(
        f"E1: McNemar against {reference} (unique minimiser = truth); "
        "a:b = datasets where only the criterion is right : only "
        f"{reference} is right",
        ["criterion"] + list(conditions),
        rows,
        notes + _left_out_note(lost, refused),
    )


# Whether W is only a price: each score with W against the same score
# with the doubled price and with the price fitted to the edges under W.
STABILITY_PAIRS = tuple(
    (f"{score} + W λ=1", f"{score} + {price}")
    for score in ("observational", "pooled", "regime")
    for price in ("γ=ln(m)/2", "γ fitted")
)


def _criteria_pairs(arrays, config, conditions):
    """McNemar of the ``STABILITY_PAIRS`` that the configuration has."""
    names = [criterion.name for criterion in config.criteria]
    rows, lost, refused = [], {}, {}
    for first, second in STABILITY_PAIRS:
        if first not in names or second not in names:
            continue
        one, other = names.index(first), names.index(second)
        label = f"{first} against {second}"
        cells = []
        for condition in conditions:
            every = _condition_rows(arrays, config, condition)
            cell, lost[condition], refused[label, condition] = _unique_mcnemar(
                arrays, ((every, one), (every, other)), len(every)
            )
            cells.append(cell)
        rows.append([label] + cells)
    return Table(
        "E1: McNemar of W against the price of an edge (unique minimiser = "
        "truth); a:b = datasets where only W is right : only the price is "
        "right",
        ["pair"] + list(conditions),
        rows,
        [CRITERIA_PAIRED_NOTE] + _left_out_note(lost, refused),
    )


def _criteria_calibration(arrays, config, conditions):
    """Brier score and expected calibration error of the exact edge
    marginals against the true edges, pooled over the datasets where the
    criterion ran, with their number when it is smaller."""
    rows = []
    for column, criterion in enumerate(config.criteria):
        cells = []
        for name in conditions:
            every = _condition_rows(arrays, config, name)
            ran = _ran(arrays, every, column)
            cells.append(
                _counted_calibration_cell(
                    arrays["edge_marginals"][ran, column],
                    arrays["true_mask"][ran],
                    len(every),
                )
            )
        rows.append([criterion.name] + cells)
    return Table(
        "E1: calibration of the exact edge marginals against the true "
        "edges: Brier / expected calibration error (10 bins)",
        ["criterion"] + list(conditions),
        rows,
        [
            "Pooled over the datasets of the condition on which the "
            "criterion ran, [k] their number when it is smaller."
        ],
    )


def _fitted_table(record):
    rows = [
        [
            item["criterion"],
            item["condition"],
            _number(item["weight"], 2),
            _number(item["target_edges"], 2),
            _number(item["achieved_edges"], 2),
            item["fitted_on"],
            item["datasets"],
        ]
        for item in record["fitted"]
    ]
    return Table(
        "E1: fitted sparsity weight γ per condition",
        [
            "criterion",
            "condition",
            "γ",
            "target mean edges",
            "achieved",
            "fitted on",
            "datasets",
        ],
        rows,
        [
            "γ is fitted on the datasets where the criterion it is fitted "
            "to has values (fitted on); the target and the achieved mean "
            "edge count are over them, the edges of tied minimisers "
            "averaged as in the tables above. γ applies to every dataset "
            "of the criterion (datasets)."
        ],
    )


def _failure_table(record, kind, title):
    """Records of one kind counted by variant and cause."""
    counts = {}
    for item in record.get(kind, []):
        key = (item["variant"], item["cause"])
        counts[key] = counts.get(key, 0) + 1
    rows = [
        [variant, cause, count] for (variant, cause), count in counts.items()
    ]
    return Table(
        title, ["variant", "cause", "count"], rows or [["none", "", 0]]
    )


def _bin_labels(bins):
    edges = np.linspace(0, 1, bins + 1)
    labels = [
        f"[{low:.1f}, {high:.1f})" for low, high in zip(edges, edges[1:])
    ]
    labels[-1] = labels[-1][:-1] + "]"
    return labels


def reliability_table(title, labelled):
    """Reliability of several sets of probabilities: one row per set
    (label, probabilities, outcomes), one column per bin, each cell the
    observed frequency of the outcome and, in brackets, the pairs in the
    bin. The last bin also holds probability 1."""
    rows, bins = [], None
    for label, probabilities, outcomes in labelled:
        if not len(probabilities):
            continue
        found = calibration(probabilities, outcomes)
        bins = len(found.counts)
        rows.append(
            [label]
            + [
                "—" if count == 0 else f"{frequency:.3f} ({count})"
                for count, frequency in zip(found.counts, found.frequency)
            ]
        )
    labels = _bin_labels(bins) if bins else []
    return Table(title, [""] + labels, rows)


def _success_share(outcomes, failed, digits=3, total=None):
    """Mean success over the datasets that have a reference, ``outcomes``
    one per such dataset and ``failed`` the runs among them that failed.
    A failed run counts as no success whatever outcome it holds, so that
    the rule does not rest on the parts storing none for it; NaN, a run
    that gave no graph, counts as no success too. Their number when it is
    smaller than ``total``."""
    if not len(outcomes):
        return "n/a"
    outcomes = np.where(failed, 0.0, np.nan_to_num(outcomes, nan=0.0))
    text = _number(float(np.mean(outcomes)), digits)
    if total is not None and len(outcomes) < total:
        text += f" [{len(outcomes)}]"
    return text


def _success_cell(outcomes, failed, digits=3, total=None):
    """``_success_share`` with the number of failed runs."""
    return _failed_mark(
        _success_share(outcomes, failed, digits, total), failed
    )


def _run_share(values, failed, digits=3):
    """``_success_cell`` of one measure of the runs on the datasets with a
    reference, a failed run counted as no success; an error where a run
    that finished has no value, which would count as a miss unseen."""
    values = np.asarray(values, dtype=float)
    if np.isnan(values[~failed]).any():
        raise ValueError("A value of a variant that ran is missing")
    return _success_cell(values, failed, digits)


def _at_least(values, level):
    """1 where a value reaches ``level``, 0 below, NaN where it is NaN."""
    values = np.asarray(values, dtype=float)
    return np.where(np.isnan(values), np.nan, values >= level)


def _at_most(values, level):
    """1 where a value is at most ``level``, 0 above, NaN where it is
    NaN, so that a mean of it raises on a missing value."""
    values = np.asarray(values, dtype=float)
    return np.where(np.isnan(values), np.nan, values <= level)


def _failed_mark(text, failed):
    count = int(np.sum(failed))
    return text if not count else f"{text} [{count} failed]"


def _rank_p(test):
    """The p-value of a signed-rank test and how it was found."""
    if test.method == NO_TEST:
        return "1 (no pair differs)"
    kind = "exact" if test.method == EXACT else "normal"
    return f"{_p_value(test.p_value)} ({kind})"


def _signed_rank_p(first, second):
    """``_rank_p`` of the signed-rank test of paired values, or
    ``NO_PAIRS`` without a pair: ``signed_rank`` gives no pair the p = 1
    of pairs that never differ, which would pass for a test."""
    if not len(first):
        return NO_PAIRS
    return _rank_p(signed_rank(first, second))


def _rank_sums(differences, test):
    """The sums of the ranks of the absolute differences over the pairs
    with a positive and with a negative difference, as ``signed_rank``
    reads them in ``test``: the pairs that do not differ left out, equal
    sizes given their mean rank. The smaller sum is the statistic of the
    two-sided test, which is checked, so that the sums printed are those
    the test read."""
    differences = differences[differences != 0]
    ranks = rankdata(np.abs(differences))
    positive = float(ranks[differences > 0].sum())
    negative = float(ranks[differences < 0].sum())
    if len(differences) and not np.isclose(
        min(positive, negative), test.statistic
    ):
        raise ValueError(
            f"Sums of ranks {positive:g} and {negative:g} do not give the "
            f"statistic {test.statistic:g} of the signed-rank test"
        )
    return positive, negative


def _whole(value):
    """A count or a sum of ranks: whole, or with the half that mean ranks
    and medians of an even number of counts can leave."""
    return f"{value:.0f}" if float(value).is_integer() else f"{value:.1f}"


def _signed_rank_cells(differences, lower=False):
    """The counts and the p-value of the signed-rank test of paired
    values, from one array of their differences, first minus second:
    "a:b (ranks x:y)", the pairs in which the first is higher : the
    second is higher (lower : lower with ``lower``, for a measure of
    which less is better) and the sums of the ranks of their absolute
    differences in the same order, and ``_rank_p``; ``NO_PAIRS`` for both
    without a pair. The test is run on these differences against 0, so
    it drops exactly the pairs the counts leave out, those that do not
    differ. It reads the ranks, not the counts: the side ahead in more
    pairs can be behind by the sums of ranks, and the test then favours
    the other side; both are printed, so that neither can hide it."""
    differences = np.asarray(differences, dtype=float)
    if not len(differences):
        return NO_PAIRS, NO_PAIRS
    test = signed_rank(differences, np.zeros_like(differences))
    higher = int(np.sum(differences > 0))
    smaller = int(np.sum(differences < 0))
    up, down = _rank_sums(differences, test)
    first, second = (smaller, higher) if lower else (higher, smaller)
    ahead, behind = (down, up) if lower else (up, down)
    return (
        f"{first}:{second} (ranks {_whole(ahead)}:{_whole(behind)})",
        _rank_p(test),
    )


def _binary(values):
    return bool(np.all((values == 0) | (values == 1)))


def _success_test(
    first, second, total, failed, other_failed=None, ranks=False
):
    """The paired test of two successes at selecting the truth that count
    a tie among k graphs as 1/k when the truth is one of them, on the
    same datasets with a reference: the one place that decides which
    test applies. Where both are 0 or 1 on every dataset, McNemar,
    "a:b p=...", a failed run a miss whatever it holds. Otherwise the
    successes are fractional, which McNemar cannot take: "mean vs mean
    p=..." of the signed-rank test on the datasets where both finished,
    with their number when it is smaller than ``total``; with ``ranks``
    the pairs in which each side has the higher success and the sums of
    their ranks (``_signed_rank_cells``) stand before p. ``failed`` are
    the failed runs of the first side, ``other_failed`` those of the
    second, None for a side that cannot fail (the exact minimiser). NaN,
    a run that finished without a graph to pick, is a miss, as in the
    share of successes."""
    first_ran = ~np.asarray(failed, dtype=bool)
    second_ran = (
        np.ones_like(first_ran)
        if other_failed is None
        else ~np.asarray(other_failed, dtype=bool)
    )
    first = np.where(first_ran, np.nan_to_num(first, nan=0.0), 0.0)
    second = np.where(second_ran, np.nan_to_num(second, nan=0.0), 0.0)
    if _binary(first) and _binary(second):
        if other_failed is None:
            return _failed_mark(
                _mcnemar_cell(first == 1, second == 1, total), failed
            )
        return _mcnemar_cell(
            first == 1, second == 1, total, (failed, other_failed)
        )
    both = first_ran & second_ran
    if not both.any():
        return NO_PAIRS
    counts, p = _signed_rank_cells(first[both] - second[both])
    cell = f"{np.mean(first[both]):.3f} vs {np.mean(second[both]):.3f} "
    cell += f"{counts} p={p}" if ranks else f"p={p}"
    pairs = int(both.sum())
    return cell if pairs == total else f"{cell} [{pairs}]"


RANK_NOTE = (
    "Wilcoxon signed-rank: equal pairs are dropped first; p from the exact "
    "distribution of the statistic (exact) when no two absolute "
    "differences are equal and at most 50 pairs differ, otherwise from "
    "its normal approximation with the correction for ties (normal)."
)
RANK_SUMS_NOTE = (
    "Ranks x:y beside the counts a:b of the pairs in which each side is "
    "ahead: the sums of the ranks of the absolute differences over those "
    "pairs, in the same order, equal pairs left out and equal differences "
    "given their mean rank. The signed-rank test reads the ranks, not the "
    "counts: a side can be ahead in more pairs and behind by the sums of "
    "ranks, and the test then leans to the side of the larger sum."
)
FAILURE_NOTE = (
    "A share of successes counts a failed run as no success, over the "
    "datasets that have an exact reference; [k failed] counts such runs. "
    "Other cells are over the runs that finished, [k] their number when "
    "it is smaller."
)


# Experiment 2. Measures are stored as (task, sampler, checkpoint, measure).
DISTRIBUTION_COLUMNS = (
    ("tv_own", "TV to own target"),
    ("tv_floor", "TV of exact sampling"),
    ("tv_pi", "TV to π over DAGs"),
    ("dag_share", "DAG share"),
    ("visited_minimiser", "visited the minimiser"),
    ("edge_error_max", "largest edge error vs π"),
    ("edge_error", "mean edge error vs π"),
    ("chain_tv", "TV between chains"),
    ("chain_edge_gap", "edge gap between chains"),
)
COST_COLUMNS = (
    ("acceptance", "acceptance"),
    ("crossover_acceptance", "crossover acceptance"),
    ("median_acyclic", "median graph acyclic"),
    ("evaluated", "distinct graphs"),
    ("local_fits", "local fits"),
    ("instability_fits", "instability fits"),
    ("seconds", "seconds"),
)
# Total variation next to three clocks: steps, evaluated graphs and local
# computations (fits and instability evaluations). A locally balanced step
# evaluates whole neighbourhoods, so per step it is not comparable.
EFFORT_COLUMNS = (
    ("tv_own", "TV to own target"),
    ("tv_floor", "TV of exact sampling"),
    ("evaluated", "evaluated graphs"),
    ("computations", "local computations"),
    ("seconds", "seconds"),
)
# The frequencies of the kept states against the estimate from the
# distinct DAGs evaluated, each weighted by exp(-J).
WEIGHTS_COLUMNS = (
    ("tv_pi", "TV to π, frequencies"),
    ("tv_weights", "TV to π, weights = 1 - π(evaluated DAGs)"),
    ("edge_error_max", "largest edge error vs π, frequencies"),
    ("weights_edge_error_max", "largest edge error vs π, weights"),
    ("edge_error", "mean edge error vs π, frequencies"),
    ("weights_edge_error", "mean edge error vs π, weights"),
    ("evaluated", "distinct graphs evaluated"),
    ("evaluated_dags", "of them DAGs"),
)
# Measures that say whether a sampler succeeded: a failed run is a miss.
SAMPLING_SUCCESS = ("visited_minimiser",)


def _target_rows(arrays, rows):
    """The rows among ``rows`` whose exact target exists; where it does
    not, every sampler failed alike, and the dataset is left out."""
    return rows[np.isfinite(arrays["exact_pick"][rows])]


def sampling_tables(arrays, record, config):
    """Every table of experiment 2, one set per target criterion."""
    tables = []
    for number, criterion in enumerate(config.targets):
        every = np.flatnonzero(arrays["target"] == number)
        rows = _target_rows(arrays, every)
        name = criterion.name
        if config.condition.name != "base":
            name += f" ({config.condition.name})"
        lost = []
        if len(rows) < len(every):
            lost = [
                f"Datasets left out because the exact target failed: "
                f"{len(every) - len(rows)} of {len(every)}."
            ]
        notes = _soft_notes(arrays, rows, config) + [FAILURE_NOTE] + lost
        tables.append(
            _sampler_measures(
                arrays,
                rows,
                config,
                DISTRIBUTION_COLUMNS,
                f"E2, target {name}: distance to the exact distribution",
                notes,
            )
        )
        tables.append(
            _sampler_measures(
                arrays,
                rows,
                config,
                COST_COLUMNS,
                f"E2, target {name}: moves and cost (cumulative)",
                lost,
            )
        )
        tables.append(
            _sampler_measures(
                arrays,
                rows,
                config,
                EFFORT_COLUMNS,
                f"E2, target {name}: total variation against steps, "
                "evaluated graphs and local computations (cumulative)",
                [
                    "Local computations are fits and instability "
                    "evaluations (DagScorer.computation_count); five "
                    "nodes have 80 local models, so they level off early."
                ]
                + lost,
            )
        )
        tables.append(
            _sampler_measures(
                arrays,
                rows,
                config,
                WEIGHTS_COLUMNS,
                f"E2, target {name}: the frequencies of the kept states "
                "against the evaluated DAGs weighted by exp(-J) (cumulative)",
                [
                    "Weights: π renormalised on the distinct DAGs the sampler "
                    "evaluated up to the checkpoint, burn-in included; its "
                    "total variation to π is the mass of π on the DAGs it did "
                    "not evaluate. Edge error: the largest and the mean "
                    "absolute difference from the edge probabilities of π "
                    "over the edges."
                ]
                + lost,
            )
        )
        tables.append(_rule_table(arrays, rows, config, name, lost))
        tables.append(_rule_tests(arrays, rows, config, name, lost))
        tables.append(_sampler_calibration(arrays, rows, config, name, lost))
    tables.append(
        _failure_table(
            record, "failures", "Failures (variant, cause, datasets)"
        )
    )
    return tables


def _sampler_label(config, sampler, checkpoint):
    return [sampler.name, str(config.checkpoints[checkpoint])]


def _sampler_rows(arrays, rows, number):
    return rows[~arrays["failed"][rows, number]]


def _sampler_measures(arrays, rows, config, columns, title, notes=()):
    table_rows = []
    for number, sampler in enumerate(config.samplers):
        ran = _sampler_rows(arrays, rows, number)
        failed = arrays["failed"][rows, number]
        for checkpoint in range(len(config.checkpoints)):
            cells = []
            for name, _ in columns:
                at = SAMPLING_MEASURES.index(name)
                if name in SAMPLING_SUCCESS:
                    cells.append(
                        _success_cell(
                            arrays["measures"][rows, number, checkpoint, at],
                            failed,
                        )
                    )
                    continue
                values = arrays["measures"][ran, number, checkpoint, at]
                # Some measures are undefined for some samplers: the
                # crossover acceptance of a chain, the distance to pi of a
                # soft sampler that kept no DAG.
                values = values[np.isfinite(values)]
                counts = (
                    "evaluated",
                    "evaluated_dags",
                    "fits",
                    "computations",
                )
                digits = 1 if name.endswith(counts) else 3
                cells.append(_mean_cell(values, len(rows), digits))
            table_rows.append(
                _sampler_label(config, sampler, checkpoint) + cells
            )
    return Table(
        title,
        ["sampler", "steps per chain"] + [label for _, label in columns],
        table_rows,
        list(notes),
    )


def _soft_notes(arrays, rows, config):
    if not any(sampler.all_graphs for sampler in config.samplers):
        return []
    mass = arrays["soft_dag_mass"][rows]
    mass = mass[np.isfinite(mass)]
    if not len(mass):
        return []
    return [
        "The soft-acyclicity target puts on DAGs a share of its mass of "
        f"{mass.mean():.3f} on average (smallest {mass.min():.3f}). Its "
        "row is compared with π on DAGs alone: the distance to π, the edge "
        "errors, the edge frequencies and the rules by frequency (most "
        "frequent, median probability, shortlist) read its kept states "
        "that are DAGs, renormalised; the rule 'lowest loss' and the "
        "estimate by weights read the DAGs it evaluated, and 'visited the "
        "minimiser' the DAGs its chains held. 'TV to own target' and the "
        "columns between chains read all its kept states, over all "
        "directed graphs, and 'DAG share' is the share of DAGs among them. "
        "The tempered sampler's own target is π_T. 'TV of exact sampling' "
        "is the mean distance of as many independent draws from the own "
        "target."
    ]


def _rule_table(arrays, rows, config, name, lost):
    """Share of datasets where each rule's graph is an exact minimiser
    and its success at selecting the truth, a tie counted by a uniform
    pick; the exact minimiser with that rule and the strict one."""
    pick = _number(float(np.mean(arrays["exact_pick"][rows])))
    unique = _number(float(np.mean(arrays["exact_unique"][rows])))
    table_rows = [
        ["exact minimiser of J", "—"]
        + [f"— / {pick}" for _ in RULES]
        + [unique]
    ]
    for number, sampler in enumerate(config.samplers):
        failed = arrays["failed"][rows, number]
        for checkpoint in range(len(config.checkpoints)):
            cells = []
            for rule in range(len(RULES)):
                minimiser = arrays["rule_minimiser"][
                    rows, number, checkpoint, rule
                ]
                truth = arrays["rule_truth"][rows, number, checkpoint, rule]
                cells.append(
                    _failed_mark(
                        f"{_success_share(minimiser, failed)} / "
                        f"{_success_share(truth, failed)}",
                        failed,
                    )
                    if len(rows)
                    else "n/a"
                )
            table_rows.append(
                _sampler_label(config, sampler, checkpoint) + cells + ["—"]
            )
    return Table(
        f"E2, target {name}: the chosen graph is an exact minimiser / "
        "selects the truth",
        ["sampler", "steps per chain"]
        + list(RULES)
        + ["the truth is the unique exact minimiser"],
        table_rows,
        [
            "Selecting the truth: the chosen graph is the truth. The rule "
            "'lowest loss' picks among the DAGs the sampler evaluated, and "
            "when k of them tie the lowest loss it counts 1/k if the truth "
            "is one of them; the first row counts the exact minimiser the "
            "same way, 1 / (number of minimisers) when the truth is one of "
            "them. The last column is the strict share: the truth is the "
            "only minimiser.",
            FAILURE_NOTE,
        ]
        + lost,
    )


def _rule_tests(arrays, rows, config, name, lost):
    """H1: the chosen graph selects the truth no less often than the
    exact minimiser, both counting a tie by a uniform pick."""
    exact = arrays["exact_pick"][rows]
    table_rows = []
    for number, sampler in enumerate(config.samplers):
        failed = arrays["failed"][rows, number]
        for checkpoint in range(len(config.checkpoints)):
            # A rule without a graph is a run that finished (the soft
            # sampler kept no DAG): the table of the rules counts it as a
            # miss, and so does the test, or it would compare other
            # outcomes.
            cells = [
                _success_test(
                    arrays["rule_truth"][rows, number, checkpoint, rule],
                    exact,
                    len(rows),
                    failed,
                )
                for rule in range(len(RULES))
            ]
            table_rows.append(
                _sampler_label(config, sampler, checkpoint) + cells
            )
    return Table(
        f"E2, target {name}: H1, the chosen graph against the exact "
        "minimiser on selecting the truth",
        ["sampler", "steps per chain"] + list(RULES),
        table_rows,
        [
            "Both sides count a tie among k graphs as 1/k when the truth is "
            "one of them. Where both are 0 or 1 on every dataset: McNemar, "
            "a:b = datasets where only the chosen graph is the truth : "
            "only the exact minimiser is, on every dataset with an exact "
            "target, a failed run a miss. Otherwise the shares are "
            "fractional: mean success of the rule vs the exact minimiser "
            "and the signed-rank test on the datasets where the run of the "
            "sampler finished, [k] their number when it is smaller. A rule "
            "without a graph (the soft sampler kept no DAG) is a miss on "
            "both tests, as in the table of the rules. p-values are "
            "two-sided and not corrected.",
            RANK_NOTE,
        ]
        + lost,
    )


def _sampler_calibration(arrays, rows, config, name, lost):
    """Edge frequencies of the kept states against the true edges, with
    the exact marginals of π as the reference, pooled over the datasets
    where the run finished and kept a DAG, with their number when it is
    smaller."""
    table_rows = [
        ["exact π", "—"]
        + [
            _counted_calibration_cell(
                arrays["exact_marginals"][rows],
                arrays["true_mask"][rows],
                len(rows),
            )
        ]
    ]
    for number, sampler in enumerate(config.samplers):
        ran = _sampler_rows(arrays, rows, number)
        for checkpoint in range(len(config.checkpoints)):
            frequencies = arrays["edge_frequencies"][ran, number, checkpoint]
            # The sampler over every directed graph may keep no DAG.
            kept = np.isfinite(frequencies).all(axis=1)
            table_rows.append(
                _sampler_label(config, sampler, checkpoint)
                + [
                    _counted_calibration_cell(
                        frequencies[kept],
                        arrays["true_mask"][ran][kept],
                        len(rows),
                    )
                ]
            )
    return Table(
        f"E2, target {name}: calibration of edge frequencies against the "
        "true edges",
        ["sampler", "steps per chain", "Brier / expected calibration error"],
        table_rows,
        [
            "Pooled over the edges of the datasets where the run finished "
            "and kept a DAG, [k] their number when it is smaller."
        ]
        + lost,
    )


# Experiment 3. Each part is one size of graph and one target; ``loaded``
# maps its name to (arrays, record, config).

# A share of runs counts the mass of π a method covered as enough from
# this level on.
COVERED_LEVEL = 0.9
# The mass a run covers is often near 0 or near 1, so that a median
# between the two can describe few runs; the share at most this level
# gives the lower of the two, beside the share from COVERED_LEVEL on.
UNCOVERED_LEVEL = 0.1
# The method every other one is compared with, untuned and as the paper
# defines it.
REFERENCE_METHOD = "MH uniform"


def _reference(config):
    """The column of ``REFERENCE_METHOD`` in a part of experiment 3, the
    one place every table that compares a method with it reads it from.
    A part without it is an error: a table that took another column would
    print a comparison with another method under its name."""
    names = [method.name for method in config.methods]
    if REFERENCE_METHOD not in names:
        raise ValueError(
            f"{_target_label(config)}, {_size(config)}: the part has no "
            f"method {REFERENCE_METHOD!r} to compare the others with"
        )
    return names.index(REFERENCE_METHOD)


FINAL_CHOICE_NOTE = (
    "The final choice is the graph of the lowest loss among the distinct "
    "graphs the run evaluated, at most B. When k of them tie that loss, "
    "the loss cannot choose between them, and the choice is scored as a "
    "uniform pick among the k: it is the truth with chance 1/k when the "
    "truth is one of them, else 0, and its Hamming distance to the truth "
    "is the mean over the k. Ties: the share of the runs with k > 1."
)
STRICT_NOTE = (
    "Strictly: the k tied graphs are one graph and it is the truth, the "
    "strict share of successes beside the share with a tie as a uniform "
    "pick."
)
# The diffusion algorithm reads the effect tests of the dataset, computed
# from its interventional regimes. Beside a criterion that reads regime 0
# alone it has information that the criterion does not use and the other
# methods do not get, so its rows carry a mark.
EFFECTS_MARK = " †"
EFFECTS_NOTE = (
    "†: the method reads the effect tests of the dataset "
    "(experiment_search.significant_effects), which are computed from its "
    "interventional regimes; the criterion of this setting reads regime 0 "
    "alone, so the method has information that the criterion does not use "
    "and the other methods do not get."
)


def _reads_regime_zero(criterion):
    """The criterion reads regime 0 alone: an observational fit without
    the stability term, which compares regime 0 with the others."""
    options = criterion.options
    return options.data == OBSERVATIONAL_DATA and options.stability_weight == 0


def _method_name(method, config):
    """The name of a method in a row of a part, marked when the method
    reads the effect tests beside a criterion that reads regime 0 alone."""
    if method.effects and _reads_regime_zero(config.criterion):
        return method.name + EFFECTS_MARK
    return method.name


def _effects_note(labels):
    """The note that explains the mark of ``_method_name``, for a table
    one of whose row ``labels`` carries it."""
    marked = any(EFFECTS_MARK in label for label in labels)
    return [EFFECTS_NOTE] if marked else []


def _strict(pick):
    """The strict success from the uniform pick ``exact_pick``: 1 where
    the k tied graphs are one graph and it is the truth (1 / k = 1), else
    0; NaN where the run left no value, so that a share can tell it."""
    pick = np.asarray(pick, dtype=float)
    return np.where(np.isnan(pick), np.nan, pick == 1)


def _tie_cell(ties, total):
    """The share of the runs that finished whose final choice ties k > 1
    distinct evaluated graphs, with their number when it is smaller than
    ``total``."""
    ties = np.asarray(ties, dtype=float)
    if not np.all(np.isfinite(ties)):
        raise ValueError("A value of a variant that ran is missing")
    return _mean_cell(ties > 1, total)


def _by_target(loaded):
    """Parts grouped by target (``_target_label``), each group by
    increasing size of graph, as (part, arrays, record, config)."""
    targets = {}
    for part, (arrays, record, config) in loaded.items():
        key = _target_label(config)
        targets.setdefault(key, []).append((part, arrays, record, config))
    for parts in targets.values():
        parts.sort(key=lambda item: item[3].condition.nodes)
        names = [method.name for method in parts[0][3].methods]
        for part, _, _, config in parts:
            if [method.name for method in config.methods] != names:
                raise ValueError(
                    f"{part} has other methods than {parts[0][0]}"
                )
    return targets


def _target_label(config):
    """The criterion of a part and its targets: known or hidden, and how
    many random nodes they are when they are not every node."""
    condition = config.condition
    place = "hidden" if condition.hidden else "known"
    if condition.targets is None:
        return f"{config.criterion.name}, {place} targets"
    plural = "" if condition.targets == 1 else "s"
    return (
        f"{config.criterion.name}, {condition.targets} random "
        f"target{plural}, {place}"
    )


def _size(config):
    return f"n={config.condition.nodes}"


def _hits(arrays):
    """Evaluations to the first hit of the exact minimum, B + 1 for
    none."""
    return arrays["measures"][..., SEARCH_MEASURES.index("hit_evaluations")]


def _median_hit(values, budget):
    """The median of whole numbers of evaluations, ">B" above the budget.
    The median of an even number of runs can fall halfway between two
    counts, and its half is kept: the tuning breaks ties by this median,
    and 2.5 printed as 2 would pass for a tie with a setting at 2."""
    median = float(np.median(values))
    if median > budget:
        return f">{budget}"
    return _whole(median)


def _quartile_cell(values, total, digits=3):
    """Median [first quartile, third quartile] of the values, finite by
    construction, with their number when it is smaller than ``total``."""
    if not len(values):
        return "n/a"
    if not np.all(np.isfinite(values)):
        raise ValueError("A value of a variant that ran is missing")
    low, median, high = np.quantile(values, (0.25, 0.5, 0.75))
    text = f"{median:.{digits}f} [{low:.{digits}f}, {high:.{digits}f}]"
    return text if len(values) == total else f"{text} [{len(values)}]"


def _median_cell(values, total, digits=3):
    if not len(values):
        return "n/a"
    if not np.all(np.isfinite(values)):
        raise ValueError("A value of a variant that ran is missing")
    text = _number(float(np.median(values)), digits)
    return text if len(values) == total else f"{text} [{len(values)}]"


# The measures of a finished run of experiment 3 that can hold no value,
# as ``experiment_search.method_values`` stores them, with the reason. A
# cell of one of them is over the runs on which it is defined; a NaN in
# any other measure of a finished run is a defect, and its cell raises.
UNDEFINED_MEASURES = {
    "chain_gap": (
        "the gap between chains needs two chains or members that kept "
        "states after the burn-in, which a single chain, a method that "
        "keeps no states and chains whose turn never came within B lack"
    ),
    **{
        f"frequencies_{name}": (
            "the frequencies, their differences from π and their Brier "
            "score need a state kept after the burn-in, which a method "
            "that is not a sampler never has"
        )
        for name in ("max_error", "mean_error", "brier")
    },
    "hit_computations": "the computations up to the first hit need a hit",
    "cyclic_share": "the share of cyclic children needs a child",
    "finished_climbs": "climbs are counted for greedy search alone",
}


def _defined_cell(cell, values, name, total, dropped=None):
    """``cell`` of the measure ``name`` over the runs on which it is
    defined, counted against ``total``; a dash when no run gives it. A
    NaN is left out for a measure of ``UNDEFINED_MEASURES`` alone: in any
    other it reaches ``cell``, which raises. ``dropped`` collects the
    measures that some runs gave and others did not, for
    ``_undefined_note``."""
    if name in UNDEFINED_MEASURES:
        defined = values[~np.isnan(values)]
        if dropped is not None and 0 < len(defined) < len(values):
            dropped.add(name)
        values = defined
    return cell(values, total) if len(values) else "—"


def _undefined_note(dropped):
    """Why some cells are over fewer runs than finished: the reason of
    each measure in ``dropped``, once."""
    reasons = dict.fromkeys(
        reason
        for name, reason in UNDEFINED_MEASURES.items()
        if name in dropped
    )
    if not reasons:
        return []
    return [
        "A cell of a measure that some finished runs do not give is over "
        "the runs that give it, [k] their number: " + "; ".join(reasons) + "."
    ]


# The genetic algorithms: the children of their completed generations
# give the share of cyclic ones.
GENETIC_KINDS = ("genetic crossover", "genetic diffusion")
# What a run must be to hold each measure of ``UNDEFINED_MEASURES``, for
# the error that names a missing one; any other measure belongs to every
# run that finished.
REQUIRED_ON = {
    "chain_gap": "a run in which two chains or members kept states",
    **{
        f"frequencies_{name}": "a run of a sampler"
        for name in ("max_error", "mean_error", "brier")
    },
    "hit_computations": "a run that hit the exact minimum",
    "cyclic_share": "a run of a genetic algorithm that completed a generation",
    "finished_climbs": "a run of greedy search",
}
# Values per checkpoint: those of the trace exist at every checkpoint of
# a finished run, those of the population where the run reached it.
TRACE_AT_MARKS = ("best", "covered", "log_covered")
POPULATION_AT_MARKS = ("distinct", "distance", "stagnation", "elapsed")


def _may_lack(arrays, config, rows, column):
    """Where each measure of ``UNDEFINED_MEASURES`` may be missing on the
    finished runs ``rows`` of one method, as the code that stores the
    part (``experiment_search.method_values``) writes it: the gap between
    chains with fewer than two chains that kept states, the frequencies
    of a method that keeps no samples, the computations up to a hit on a
    miss, the share of cyclic children of a genetic algorithm that made
    no child (a method of another kind makes none) and the climbs of a
    method that is not greedy search."""
    method = config.methods[column]
    sampler = method.kind in SAMPLING_KINDS
    everywhere = np.ones(len(rows), dtype=bool)
    chains = arrays["chain_edges"][rows, column]
    kept = np.isfinite(chains).all(axis=-1).sum(axis=-1)
    measure = arrays["measures"][rows, column]
    proposals = measure[:, SEARCH_MEASURES.index("proposals")]
    hits = measure[:, SEARCH_MEASURES.index("hit_evaluations")]
    return {
        "chain_gap": everywhere if not sampler else kept < 2,
        **{
            f"frequencies_{name}": everywhere if not sampler else ~everywhere
            for name in ("max_error", "mean_error", "brier")
        },
        "hit_computations": hits > config.budget,
        "cyclic_share": proposals == 0
        if method.kind in GENETIC_KINDS
        else everywhere,
        "finished_climbs": ~everywhere
        if method.kind == "greedy"
        else everywhere,
    }


def _check_part(part, arrays, config):
    """A finished run with an exact reference holds every value that the
    tables read of it, except where the code that stores the part writes
    none (``_may_lack``): every measure, the edge frequencies of its final
    population and, for a sampler, of its samples, the values of its
    trace at every checkpoint and those of its population at every
    checkpoint it reached. A missing value elsewhere is a defect of the
    part: the error names the part, the dataset, the method and the
    measure, so that no cell is averaged in silence over fewer runs than
    it counts, or printed as nan.

    The run must also agree with itself as the part stores it: it is
    marked as stopped by the cap on proposals (``capped``) exactly when
    it evaluated fewer than B graphs, and its population was read at
    exactly the checkpoints it reached. The tables read a run that the
    cap stopped by that mark, the last checkpoint of its population, and
    its final population, which no checkpoint holds."""
    rows = _reference_rows(arrays)
    marks = np.asarray(config.marks)
    for column, method in enumerate(config.methods):
        ran = rows[~arrays["failed"][rows, column]]

        def check(wrong, name, on="a run that finished", text=None, ran=ran):
            if np.any(wrong):
                index = int(arrays["index"][ran[np.flatnonzero(wrong)[0]]])
                text = text or f"{name} is missing on {on}"
                raise ValueError(
                    f"{part}, dataset {index}, {method.name}: {text}"
                )

        measures = arrays["measures"][ran, column]
        lack = _may_lack(arrays, config, ran, column)
        for at, name in enumerate(SEARCH_MEASURES):
            allowed = lack.get(name, np.zeros(len(ran), dtype=bool))
            check(
                np.isnan(measures[:, at]) & ~allowed,
                name,
                REQUIRED_ON.get(name, "a run that finished"),
            )
        edges = ["final_edges"]
        if method.kind in SAMPLING_KINDS:
            edges.append("sample_edges")
        for name in edges:
            check(np.isnan(arrays[name][ran, column]).any(axis=1), name)
        evaluations = measures[:, SEARCH_MEASURES.index("evaluations")]
        capped = measures[:, SEARCH_MEASURES.index("capped")]
        stopped = evaluations < config.budget
        check(
            (capped == 1) & ~stopped,
            "capped",
            text="marked as stopped by the cap, yet it evaluated B graphs",
        )
        check(
            (capped != 1) & stopped,
            "capped",
            text="evaluated fewer than B graphs, yet it is not marked as "
            "stopped by the cap",
        )
        reached = evaluations[:, None] >= marks[None, :]
        for name in TRACE_AT_MARKS + POPULATION_AT_MARKS:
            if name not in arrays:
                continue
            missing = np.isnan(arrays[name][ran, column])
            if name in POPULATION_AT_MARKS:
                check(
                    (~missing & ~reached).any(axis=1),
                    name,
                    text=f"{name} holds a population at a checkpoint the "
                    "run did not reach",
                )
                missing &= reached
            check(missing.any(axis=1), name, "a checkpoint the run reached")


def _estimates_cell(cell, measure, suffix, total, dropped=None):
    """One cell per estimate in ``ESTIMATES`` of the measure
    "<estimate>_<suffix>", joined by " / ", each over the runs on which
    it is defined (``_defined_cell``): a dash for an estimate the method
    does not give (frequencies of a method that keeps no samples)."""
    return " / ".join(
        _defined_cell(
            cell,
            measure(f"{estimate}_{suffix}"),
            f"{estimate}_{suffix}",
            total,
            dropped,
        )
        for estimate in ESTIMATES
    )


def _exact_summary(arrays, config, label):
    """Every method of one part against the exact landscape: the exact
    minimum, the truth, the mass of π on its evaluated graphs, the three
    estimates of the edge probabilities against π and against the truth,
    and the chain diagnostic; π itself in the first row. Datasets whose
    exact reference failed are left out."""

    def measure(name):
        return arrays["measures"][ran, number, SEARCH_MEASURES.index(name)]

    def success(values):
        return _run_share(values, failed)

    valid = _reference_rows(arrays)
    total = len(valid)
    hits = _hits(arrays)
    dropped = set()
    exact = ["exact π", "—", "—", "—", "—", "—", "1", "—", "—", "0", "0"]
    exact += [
        _mean_cell(arrays["pi_brier"][valid], total, 4),
        _mean_cell(arrays["pi_median_exact"][valid], total),
        "—",
    ]
    rows = [exact]
    for number, method in enumerate(config.methods):
        failed = arrays["failed"][valid, number]
        ran = valid[~failed]
        mass = measure("covered")
        median = (
            "n/a"
            if not len(ran)
            else _median_hit(hits[ran, number], config.budget)
        )
        rows.append(
            [
                _method_name(method, config),
                success(hits[valid, number] <= config.budget),
                median if len(ran) in (0, total) else f"{median} [{len(ran)}]",
                success(_measure(arrays, valid, number, "exact_pick")),
                success(
                    _strict(_measure(arrays, valid, number, "exact_pick"))
                ),
                _tie_cell(measure("chosen_ties"), total),
                _quartile_cell(mass, total),
                success(
                    _at_least(
                        _measure(arrays, valid, number, "covered"),
                        COVERED_LEVEL,
                    )
                ),
                _mean_cell(_at_most(mass, UNCOVERED_LEVEL), total),
                _estimates_cell(
                    _median_cell, measure, "max_error", total, dropped
                ),
                _estimates_cell(
                    _mean_cell, measure, "mean_error", total, dropped
                ),
                _estimates_cell(
                    lambda values, count: _mean_cell(values, count, 4),
                    measure,
                    "brier",
                    total,
                    dropped,
                ),
                success(
                    _measure(arrays, valid, number, "weights_median_exact")
                ),
                _defined_cell(
                    _median_cell,
                    measure("chain_gap"),
                    "chain_gap",
                    total,
                    dropped,
                ),
            ]
        )
    probability = arrays["truth_probability"][valid]
    return Table(
        f"E3, {label}, {_size(config)}: against the exact landscape, "
        f"B={config.budget}, {config.datasets} datasets",
        [
            "method",
            "reached the exact minimum",
            "evaluations to reach it, median",
            "final choice = truth, a tie as a uniform pick",
            "final choice = truth, strictly",
            "ties of the final choice",
            "mass of π covered, median [quartiles]",
            f"covered ≥ {COVERED_LEVEL:g}",
            f"covered ≤ {UNCOVERED_LEVEL:g}",
            "largest difference from π over the edges, median: weights / "
            "frequencies / final",
            "mean difference from π over the edges, mean: weights / "
            "frequencies / final",
            "Brier against the truth: weights / frequencies / final",
            f"graph of the edges above 1/2 + {TIE_TEXT} = truth (weights)",
            "largest gap between two chains, median",
        ],
        rows,
        [
            "π(G) ∝ exp(-J(G)) over the DAGs, J the loss of the criterion "
            "with its price; its edge probabilities are exact. Weights: the "
            "distinct graphs the method evaluated within B, each weighted by "
            "exp(-J); its total variation to π is 1 minus the mass covered. "
            "Frequencies: the states the chains or members kept after the "
            "burn-in, samplers only. Final: the final population (chains, "
            "members or local minima).",
            "Differences from π are absolute, edge by edge. A dataset where "
            "the exact minimum was not reached counts as B + 1 evaluations. "
            "The row of π gives its Brier score and the share of datasets "
            f"where its graph of the edges above 1/2 + {TIE_TEXT} is the "
            "truth; π gives the truth itself a mean probability of "
            f"{_number(float(np.mean(probability))) if total else 'n/a'}.",
            MEDIAN_NOTE,
            f"Covered ≤ {UNCOVERED_LEVEL:g}: the share of the runs whose "
            f"mass of π covered is at most {UNCOVERED_LEVEL:g}, over the "
            "same runs as the median and the quartiles, those that "
            "finished, [k] their number when it is smaller. The mass is "
            "often near 0 or near 1, and a median between the two describes "
            f"few runs; covered ≥ {COVERED_LEVEL:g} and covered ≤ "
            f"{UNCOVERED_LEVEL:g} give the two groups. Covered ≥ "
            f"{COVERED_LEVEL:g} is a share of successes: a failed run counts "
            "as none, over every dataset with a reference, so that the two "
            "shares are over different runs when a run failed.",
            "Gap between chains: the largest difference of an edge "
            "frequency between two chains (members of population MH) that "
            "kept states after the burn-in.",
            FINAL_CHOICE_NOTE,
            STRICT_NOTE,
            FAILURE_NOTE,
        ]
        + _undefined_note(dropped)
        + _effects_note(row[0] for row in rows)
        + _lost_note(_lost(arrays)),
    )


def _measure(arrays, rows, number, name):
    return arrays["measures"][rows, number, SEARCH_MEASURES.index(name)]


def _lost(arrays, label=""):
    """How many datasets of a part lost their exact reference, as a list
    of at most one item for ``_lost_note``."""
    count = len(arrays["reference"])
    lost = count - len(_reference_rows(arrays))
    if not lost:
        return []
    return [f"{label} {lost} of {count}".strip()]


# MH, uniform and population, against the optimisers at equal budget.
PAIRED_FIRST = ("MH uniform", "population MH")
TUNED_GENETIC = ("GA crossover, tuned", "GA diffusion, tuned")
PAIRED_SECOND = TUNED_GENETIC + ("greedy, restarts",)
# The chains of MH uniform at lower temperatures.
COLDER_CHAINS = ("MH T=0.3", "MH T=0.1")


def _paired_tests(parts, label):
    """McNemar on reaching the exact minimum and Wilcoxon on the mass of
    π covered, each sampler of ``PAIRED_FIRST`` against each method of
    ``PAIRED_SECOND`` in the parts: McNemar on every dataset with an exact
    reference, a failed run a miss, Wilcoxon on those where both ran, on
    the logarithm of the mass, which keeps apart masses that underflow
    to 0."""
    rows, lost = [], []
    for _, arrays, _, config in parts:
        names = [method.name for method in config.methods]
        valid = _reference_rows(arrays)
        lost += _lost(arrays, _size(config))
        hits, failed = _hits(arrays), arrays["failed"]
        mass = arrays["measures"][..., SEARCH_MEASURES.index("covered")]
        log_mass = arrays["measures"][
            ..., SEARCH_MEASURES.index("log_covered")
        ]
        for first in PAIRED_FIRST:
            for second in PAIRED_SECOND:
                if first not in names or second not in names:
                    continue
                one, two = names.index(first), names.index(second)
                pair = (
                    f"{_method_name(config.methods[one], config)} "
                    f"against {_method_name(config.methods[two], config)}"
                )
                if not len(valid):
                    # Every exact reference failed: the comparison applies,
                    # but no dataset can pair the two methods.
                    rows.append([_size(config), pair, "n/a"] + [NO_PAIRS] * 5)
                    continue
                reached = (hits[valid] <= config.budget) & ~failed[valid]
                test = mcnemar(reached[:, one], reached[:, two])
                both = valid[~failed[valid, one] & ~failed[valid, two]]
                count = "" if len(both) == len(valid) else f" [{len(both)}]"
                rows.append(
                    [
                        _size(config),
                        pair,
                        _failed_pair(
                            f"{reached[:, one].mean():.2f} / "
                            f"{reached[:, two].mean():.2f}",
                            failed[valid, one],
                            failed[valid, two],
                        ),
                        f"{test.first_only}:{test.second_only}",
                        _p_value(test.p_value),
                        NO_PAIRS
                        if not len(both)
                        else f"{np.median(mass[both, one]):.3f} / "
                        f"{np.median(mass[both, two]):.3f}{count}",
                        *_signed_rank_cells(
                            log_mass[both, one] - log_mass[both, two]
                        ),
                    ]
                )
    return Table(
        f"E3, {label}: MH against the optimisers, reaching the exact minimum "
        "(McNemar) and the mass of π covered (Wilcoxon)",
        [
            "size",
            "pair",
            "reached: first / second",
            "only first : only second",
            "McNemar p",
            "mass covered, median: first / second",
            "covers more: first : second",
            "Wilcoxon p",
        ],
        rows,
        [
            "Paired by dataset, on the datasets with an exact reference. "
            "McNemar: a failed run is a miss, [a / b failed] counts them; "
            "Wilcoxon: the datasets where both ran, [k] their number when it "
            "is smaller, n/a (no pairs) where there is none, on the "
            "logarithm of the mass, which a mass that rounds to 0 keeps. "
            "Covers more: the pairs in which the first covers more : the "
            "second does, by the logarithms the test reads, equal pairs "
            "left out as by the test. p-values are two-sided, not corrected "
            "for the number of comparisons; McNemar's is exact.",
            RANK_NOTE,
            RANK_SUMS_NOTE,
        ]
        + _effects_note(row[1] for row in rows)
        + _lost_note(lost),
    )


def _failed_pair(text, first, second):
    """``text`` with the failed runs of two methods when there are any."""
    if not first.any() and not second.any():
        return text
    return f"{text} [{int(first.sum())} / {int(second.sum())} failed]"


def _brier(arrays, config, column, estimate, rows):
    """The Brier score of an estimate of the edge probabilities against
    the true graph, on the datasets ``rows``: the mean over the ordered
    pairs of nodes of (probability - truth)², as the parts store it."""
    return _measure(arrays, rows, column, f"{estimate}_brier")


def _largest_error(arrays, config, column, estimate, rows):
    """The largest absolute difference over the edges between an estimate
    of the edge probabilities and those of π, on the datasets ``rows``."""
    return _measure(arrays, rows, column, f"{estimate}_max_error")


# The kinds of method whose final population has a fixed number of
# members, every one of whom had its turn in a run that the cap on
# proposals stopped before B, which never ran out of budget: the
# independent chains, each started in the first round, and population
# MH. A genetic algorithm keeps up to P distinct members and greedy search
# the minima of the climbs it finished, and the parts do not store how
# many.
FIXED_POPULATIONS = ("mh", "population mh")


def _final_diversity(arrays, config, column, estimate, rows):
    """The mean number of edges in which two members of the final
    population differ (``selection.population_diversity``, a reversed
    edge counted twice), on the datasets ``rows``, which must hold only
    runs that finished: a failed run or a dataset without a reference
    neither stops the tables nor gets a value. NaN where the final
    population is not known.

    A run stops in the round in which it reaches B, so the population
    read at the last checkpoint, B, is its final one. A run that the cap
    stopped before B (``capped``) has none there, as ``_check_part``
    makes sure. For the kinds in ``FIXED_POPULATIONS`` its diversity is
    rebuilt from the edge frequencies of its final population
    (``final_edges``): an edge held by c of its P members separates
    c (P - c) of the P (P - 1) / 2 pairs, P the method's number of
    members; an edge frequency that is no multiple of 1/P says otherwise
    and is an error. For any other kind the number of members is not
    stored, and such a run has no value."""
    method = config.methods[column]
    diversity = arrays["distance"][rows, column, -1].copy()
    capped = _measure(arrays, rows, column, "capped") == 1
    if method.kind not in FIXED_POPULATIONS or not capped.any():
        return diversity
    frequencies = arrays["final_edges"][rows[capped], column]
    size = method.members
    present = frequencies * size
    whole = np.round(present)
    # A frequency is a mean of P booleans: a multiple of 1/P up to
    # rounding.
    if not np.allclose(present, whole, rtol=0, atol=1e-6):
        raise ValueError(
            f"{_target_label(config)}, {_size(config)}: the final "
            f"population of {method.name} has not {size} members"
        )
    pairs = size * (size - 1) / 2
    diversity[capped] = (
        np.sum(whole * (size - whole), axis=1) / pairs if pairs else 0.0
    )
    return diversity


def _sampler_pairs(config):
    """The estimate by weights against that by frequencies within each
    sampler of a part, every method whose states are samples of π
    (``SAMPLING_KINDS``) and so has frequencies: ``REFERENCE_METHOD``
    first, then the others in the order of the part. Read from the part,
    so that no sampler it holds is left untested."""
    names = [method.name for method in config.methods]
    reference = names[_reference(config)]
    samplers = [
        method.name
        for method in config.methods
        if method.kind in SAMPLING_KINDS and method.name != reference
    ]
    return tuple(
        ((name, "weights"), (name, "frequencies"))
        for name in [reference] + samplers
    )


# Statements of the paper read from per-dataset values that the summary
# against the exact landscape only averages, each tested per dataset in a
# table of its setting (``_estimate_tests``): the measure, its values on
# one side as (arrays, config, column, estimate, rows) -> one per row,
# how a cell averages them and to how many digits, whether the lower
# value is ahead, and the pairs, each side (method, estimate it is read
# by), or a function of the part that gives them.
DATASET_TESTS = (
    (
        "Brier against the truth, mean",
        _brier,
        np.mean,
        4,
        True,
        tuple(
            ((REFERENCE_METHOD, estimate), (other, "final"))
            for estimate in ("frequencies", "weights")
            for other in PAIRED_SECOND
        )
        + tuple(
            ((REFERENCE_METHOD, "frequencies"), (colder, "frequencies"))
            for colder in COLDER_CHAINS
        ),
    ),
    (
        "largest difference from π over the edges, median",
        _largest_error,
        np.median,
        3,
        True,
        _sampler_pairs,
    ),
    (
        "edges in which two members of the final population differ, median",
        _final_diversity,
        np.median,
        2,
        False,
        tuple(
            ((first, None), (second, None))
            for first in (REFERENCE_METHOD, "population MH")
            for second in TUNED_GENETIC
        ),
    ),
)
ESTIMATE_NAMES = {
    "weights": "weights",
    "frequencies": "frequencies",
    "final": "final population",
}
ESTIMATE_TESTS_NOTES = [
    "Paired by dataset, on the datasets with an exact reference on which "
    "both runs finished and both values exist, [k] their number when it is "
    "smaller, n/a (no pairs) where there is none; a cell gives the mean or "
    "the median of each side over those pairs. Lower (diversity: higher): "
    "the pairs in which the first is lower : the second is, for the "
    "diversity in which the first is higher : the second is, equal pairs "
    "left out as by the test. p-values are two-sided, not corrected for "
    "the number of comparisons.",
    "Brier against the truth, per dataset: the mean over the ordered pairs "
    "of nodes of (estimated probability of the edge - 1 where the true "
    "graph has it, else 0)². Frequencies: the states the chains or members "
    "kept after the burn-in; weights: the distinct graphs the method "
    "evaluated within B, each weighted by exp(-J); final population: its "
    "chains, members or local minima at the end of the run. The largest "
    "difference from π, per dataset: the largest absolute difference over "
    "the edges between the estimate and the edge probabilities of π, by "
    "the weights and by the frequencies of one run, for every sampler of "
    "the part (MH and population MH, whose states are samples of π).",
    "Diversity, per dataset: the mean over the pairs of members of the "
    "final population, the one the run ended with, of the number of edges "
    "in which they differ, a reversed edge counted twice. A run stops in "
    "the round in which it reaches B, so for a run that reached B it is "
    "the population read at B. A run that the cap on proposals stopped "
    "before B has none there, and the table of the diversity after k "
    "evaluations leaves it out at B. Here, for MH and population MH, "
    "whose every chain or member had its turn in such a run, its "
    "diversity is rebuilt from the edge frequencies of its final "
    "population (those of the estimate 'final') and the number of chains "
    "or members. A genetic algorithm keeps up to P distinct members, and "
    "how many it kept is not stored, so its run that the cap stopped "
    "before B enters neither the median nor the pairs, [k].",
    RANK_NOTE,
    RANK_SUMS_NOTE,
]


def _held(config, name):
    """The column of the method ``name`` in a part, None when the part
    does not hold it; ``REFERENCE_METHOD`` through ``_reference``, so a
    part without it is an error as in every comparison with it."""
    if name == REFERENCE_METHOD:
        return _reference(config)
    names = [method.name for method in config.methods]
    return names.index(name) if name in names else None


def _pair_text(first, second):
    """The pair of a row from its sides (method name, estimate or None):
    one method by two estimates, or two methods each by its own."""
    (one, first_estimate), (two, second_estimate) = first, second
    if one == two:
        return (
            f"{one}: {ESTIMATE_NAMES[first_estimate]} against "
            f"{ESTIMATE_NAMES[second_estimate]}"
        )

    def side(name, estimate):
        if estimate is None:
            return name
        return f"{name} ({ESTIMATE_NAMES[estimate]})"

    return f"{side(one, first_estimate)} against {side(two, second_estimate)}"


def _estimate_tests(parts, label):
    """The signed-rank tests of ``DATASET_TESTS`` in the parts of one
    setting, each over the datasets with an exact reference on which both
    runs finished and both values exist, with the pairs in which each side
    is ahead (``_signed_rank_cells``). A pair with a method that the parts
    do not hold is left out and named in a note."""
    rows, lost, absent = [], [], {}
    for _, arrays, _, config in parts:
        valid = _reference_rows(arrays)
        lost += _lost(arrays, _size(config))
        failed = arrays["failed"]
        for measure, values, average, digits, lower, pairs in DATASET_TESTS:
            if callable(pairs):
                pairs = pairs(config)
            for first, second in pairs:
                one, two = _held(config, first[0]), _held(config, second[0])
                if one is None or two is None:
                    absent[_pair_text(first, second)] = None
                    continue
                # The values are read on the runs that both finished
                # alone, so that a failed run can neither stop the table
                # nor be given a value.
                ran = valid[~failed[valid, one] & ~failed[valid, two]]
                a = values(arrays, config, one, first[1], ran)
                b = values(arrays, config, two, second[1], ran)
                both = np.isfinite(a) & np.isfinite(b)
                a, b = a[both], b[both]
                cell = NO_PAIRS
                if len(a):
                    cell = f"{average(a):.{digits}f} / {average(b):.{digits}f}"
                if 0 < len(a) < len(valid):
                    cell += f" [{len(a)}]"
                pair = _pair_text(
                    (_method_name(config.methods[one], config), first[1]),
                    (_method_name(config.methods[two], config), second[1]),
                )
                rows.append(
                    [_size(config), measure, pair, cell]
                    + list(_signed_rank_cells(a - b, lower=lower))
                )
    absent_note = []
    if absent:
        absent_note.append(
            "Pairs left out because the parts hold no such method: "
            f"{'; '.join(absent)}."
        )
    return Table(
        f"E3, {label}: calibration against the truth, the estimate by "
        "weights against that by frequencies, and the diversity of the "
        "final population, paired by dataset (Wilcoxon)",
        [
            "size",
            "measure",
            "pair",
            "first / second",
            "lower (diversity: higher): first : second",
            "Wilcoxon p",
        ],
        rows,
        ESTIMATE_TESTS_NOTES
        + absent_note
        + _effects_note(row[2] for row in rows)
        + _lost_note(lost),
    )


def search_tables(loaded):
    """Every table of experiment 3: for each target, the summary against
    the exact landscape, the paired tests of each size and the tests per
    dataset of the estimates and of the final population, the methods
    against the sizes, then the curves, cost, diversity and stagnation of
    each part."""
    for part, (arrays, _, config) in loaded.items():
        _check_part(part, arrays, config)
    tables = []
    for label, parts in _by_target(loaded).items():
        for _, arrays, _, config in parts:
            tables.append(_exact_summary(arrays, config, label))
        tables.append(_paired_tests(parts, label))
        tables.append(_estimate_tests(parts, label))
    for label, parts in _by_target(loaded).items():
        rows = {name: [] for name in SEARCH_TABLES}
        for number, method in enumerate(parts[0][3].methods):
            cells = [
                _search_cells(arrays, config, number)
                for _, arrays, _, config in parts
            ]
            name = _method_name(method, parts[0][3])
            for table in SEARCH_TABLES:
                rows[table].append(
                    [name]
                    + [
                        cell
                        for found in cells
                        for cell in (
                            found[table]
                            if table in SEARCH_COLUMNS
                            else (found[table],)
                        )
                    ]
                )
        budgets = ", ".join(
            f"{_size(config)}: B={config.budget}, {config.datasets} datasets"
            for *_, config in parts
        )
        lost = [
            item
            for _, arrays, _, config in parts
            for item in _lost(arrays, _size(config))
        ]
        for name, title in SEARCH_TABLES.items():
            heads = [_size(config) for *_, config in parts]
            if name in SEARCH_COLUMNS:
                heads = [
                    f"{head}: {what}"
                    for head in heads
                    for what in SEARCH_COLUMNS[name]
                ]
            tables.append(
                Table(
                    f"E3, {label}: {title}",
                    ["method"] + heads,
                    rows[name],
                    [f"Budgets: {budgets}."]
                    + SEARCH_NOTES.get(name, [])
                    + _effects_note(row[0] for row in rows[name])
                    + _lost_note(lost),
                )
            )
        for part, arrays, record, config in parts:
            tables += _search_part_tables(part, arrays, record, config, label)
    return tables


SEARCH_TABLES = {
    "hit": "the exact minimum is reached within the budget (share)",
    "speed": "evaluations to the first hit of the exact minimum, median "
    f"[fewer evaluations: the method : {REFERENCE_METHOD} (ranks), Wilcoxon "
    f"p against {REFERENCE_METHOD}]",
    "computations": "local computations up to the first hit, median over "
    "the datasets with a hit [their number]",
    "exact": "the final choice (the lowest loss among the graphs the run "
    "evaluated, at most B) is the truth: a tie among k graphs scored as a "
    f"uniform pick, strictly, and against {REFERENCE_METHOD}",
    "hamming": "structural Hamming distance of the final choice to the "
    "truth, mean, a tie among k graphs scored as a uniform pick",
    "ties": "the final choice is a tie: share of the runs in which k > 1 "
    "distinct evaluated graphs share the lowest loss",
    "samples": "calibration of the sampled edge frequencies against the "
    "true edges, Brier / expected calibration error",
    "final": "calibration of the edge frequencies of the final population "
    "(chains, members or local minima), Brier / expected calibration error",
}
# The tables of ``SEARCH_TABLES`` with several columns per size: the
# heads of those columns, whose cells ``_search_cells`` gives as a tuple.
SEARCH_COLUMNS = {
    "exact": (
        "a tie as a uniform pick",
        "strictly",
        f"against {REFERENCE_METHOD}",
    ),
}
FINAL_TEST_NOTE = (
    f"Against {REFERENCE_METHOD}: where both successes are 0 or 1 on every "
    "dataset with an exact reference, McNemar, a:b = datasets where only "
    f"the method's choice is the truth : only that of {REFERENCE_METHOD} "
    "is, a failed run a miss, [a / b failed] the failed runs of each side; "
    "otherwise a success is fractional on some dataset, and the cell is "
    f"the mean success of the method vs {REFERENCE_METHOD}, the pairs in "
    f"which the method's success is higher : that of {REFERENCE_METHOD} "
    "(ranks) and the signed-rank test on the datasets where both "
    "finished, [k] their number when it is smaller. p-values are "
    "two-sided and not corrected for the number of comparisons."
)
SEARCH_NOTES = {
    "speed": [
        "A dataset where the exact minimum was not reached counts as B + 1 "
        "evaluations. The median is over the runs that finished, [k] their "
        "number when it is smaller; the test pairs the datasets where both "
        f'the method and {REFERENCE_METHOD} ran, "k pairs" their number '
        "when it is smaller than the runs behind the median. Fewer "
        "evaluations: the pairs in which the method needed fewer : "
        f"{REFERENCE_METHOD} did. Pairs where both count B + 1 are equal "
        "and drop out of the counts and of the test, as do other equal "
        "pairs.",
        RANK_NOTE,
        RANK_SUMS_NOTE,
    ],
    "hit": [
        "The exact minimum is the least loss of the criterion with its "
        "price over every DAG, from its table of local scores.",
        FAILURE_NOTE,
    ],
    "exact": [
        FINAL_CHOICE_NOTE,
        STRICT_NOTE,
        FINAL_TEST_NOTE,
        RANK_NOTE,
        RANK_SUMS_NOTE,
        FAILURE_NOTE,
    ],
    "hamming": [FINAL_CHOICE_NOTE, FAILURE_NOTE],
    "ties": [FINAL_CHOICE_NOTE, FAILURE_NOTE],
    "computations": [
        "Local computations are fits and instability evaluations "
        "(DagScorer.computation_count) of the method's own scorer."
    ],
    "samples": [FAILURE_NOTE],
    "final": [FAILURE_NOTE],
}


def _search_cells(arrays, config, number):
    """The cell of every table in ``SEARCH_TABLES`` for one method on
    one part, over the datasets with an exact reference."""

    def measure(name):
        return _measure(arrays, ran, number, name)

    valid = _reference_rows(arrays)
    total = len(valid)
    failed = arrays["failed"][valid, number]
    ran = valid[~failed]
    hits = _hits(arrays)
    hit = measure("hit_evaluations") <= config.budget
    pick = _measure(arrays, valid, number, "exact_pick")
    reference = _reference(config)
    cells = {
        "hit": _run_share(hits[valid, number] <= config.budget, failed),
        "speed": _hit_cell(hits, arrays["failed"], valid, number, config),
        "computations": "n/a"
        if not hit.any()
        else f"{_whole(np.median(measure('hit_computations')[hit]))} "
        f"[{hit.sum()}]",
        "exact": (
            _run_share(pick, failed),
            _run_share(_strict(pick), failed),
            "—"
            if number == reference
            else _success_test(
                pick,
                _measure(arrays, valid, reference, "exact_pick"),
                total,
                failed,
                arrays["failed"][valid, reference],
                ranks=True,
            ),
        ),
        "hamming": _mean_cell(measure("hamming_pick"), total, 2),
        "ties": _tie_cell(measure("chosen_ties"), total),
    }
    truth = arrays["true_mask"][ran]
    for name, edges in (("samples", "sample_edges"), ("final", "final_edges")):
        frequencies = arrays[edges][ran, number]
        # A method that keeps no samples has no frequencies on any dataset.
        kept = np.isfinite(frequencies).all(axis=1)
        if not len(ran):
            cells[name] = "n/a"
        elif not kept.any():
            cells[name] = "—"
        else:
            cells[name] = _counted_calibration_cell(
                frequencies[kept], truth[kept], total
            )
    return cells


def _hit_cell(hits, failed, rows, number, config):
    """Median evaluations to the first hit over the runs among ``rows``
    that finished, with the Wilcoxon test against ``REFERENCE_METHOD`` on
    the datasets where both ran: the pairs in which each needed fewer
    evaluations and the sums of their ranks (``_signed_rank_cells``), the
    p-value, and the number of those pairs when it is smaller than the
    runs behind the median."""
    ran = rows[~failed[rows, number]]
    reference = _reference(config)
    if not len(ran):
        # No median, and no pair for the test against the reference, which
        # applies to every other method all the same.
        return "n/a" if number == reference else f"n/a [p={NO_PAIRS}]"
    text = _median_hit(hits[ran, number], config.budget)
    if len(ran) < len(rows):
        text += f" [{len(ran)}]"
    if number == reference:
        return text
    both = ran[~failed[ran, reference]]
    if not len(both):
        return f"{text} [p={NO_PAIRS}]"
    counts, p = _signed_rank_cells(
        hits[both, number] - hits[both, reference], lower=True
    )
    pairs = f", {len(both)} pairs" if len(both) < len(ran) else ""
    return f"{text} [{counts}, p={p}{pairs}]"


COST_MEASURES = (
    ("evaluations", "evaluated graphs, mean", 0),
    ("capped", "stopped by the cap", 2),
    ("proposals", "proposals, mean", 0),
    ("computations", "local computations, mean", 0),
    ("fits", "of them fits", 0),
    ("seconds", "seconds, mean", 2),
)


def _search_part_tables(part, arrays, record, config, label):
    """Hit rate after B / 2^k evaluations, the cost, the diversity of the
    population and its stagnation at the same points, and the failures,
    over the datasets with an exact reference."""
    marks = [str(mark) for mark in config.marks]
    title = f"E3, {label}, {_size(config)}"
    valid = _reference_rows(arrays)
    total = len(valid)
    reached = np.stack(
        [
            reaches(best, reference)
            for best, reference in zip(arrays["best"], arrays["reference"])
        ]
    )
    lost = _lost_note(_lost(arrays))
    curve, mass, cost, diversity, stagnation = [], [], [], [], []
    for number, method in enumerate(config.methods):
        failed = arrays["failed"][valid, number]
        ran = valid[~failed]
        name = _method_name(method, config)
        curve.append(
            [name]
            + [
                _success_cell(reached[valid, number, mark], failed)
                for mark in range(len(marks))
            ]
        )
        mass.append(
            [name]
            + [
                _quartile_cell(arrays["covered"][ran, number, mark], total)
                for mark in range(len(marks))
            ]
        )
        measures = arrays["measures"][ran, number]
        evaluations = measures[:, SEARCH_MEASURES.index("evaluations")]
        smallest = "n/a" if not len(ran) else f"{evaluations.min():.0f}"
        if 0 < len(ran) < total:
            smallest += f" [{len(ran)}]"
        cost.append(
            [name, smallest]
            + [
                _mean_cell(
                    measures[:, SEARCH_MEASURES.index(measure)], total, digits
                )
                for measure, _, digits in COST_MEASURES
            ]
            + [_cyclic_cell(measures, total)]
        )
        diversity.append(
            [name]
            + [
                _at_mark(
                    arrays["distinct"][ran, number, mark],
                    arrays["distance"][ran, number, mark],
                    np.nanmean,
                    "{:.1f} / {:.2f}",
                    total,
                )
                for mark in range(len(marks))
            ]
        )
        if "stagnation" in arrays:
            stagnation.append(
                [f"{name} ({UNITS[method.kind]})"]
                + [
                    _at_mark(
                        arrays["stagnation"][ran, number, mark],
                        arrays["elapsed"][ran, number, mark],
                        np.nanmedian,
                        "{:.0f} / {:.0f}",
                        total,
                    )
                    for mark in range(len(marks))
                ]
            )
    marked = _effects_note(row[0] for row in curve)
    carried = _carried_note(arrays, config, valid)
    notes = [FAILURE_NOTE]
    if total:
        among = _ties(arrays["truth_loss"][valid], arrays["reference"][valid])
        notes.insert(
            0,
            f"The truth is an exact minimiser on {among.mean():.3f} of the "
            "datasets and the unique one on "
            f"{np.mean(arrays['exact_unique'][valid]):.3f}.",
        )
    read_at = (
        "Read at the end of the round in which the method reached k "
        "evaluations, so a population may be that of a few more."
    )
    # The effect tests are computed once per dataset, before the methods,
    # and no method's seconds include them (``experiment_search_task``).
    readers = [method.name for method in config.methods if method.effects]
    effects = arrays["effects_seconds"][valid]
    effects = effects[np.isfinite(effects)]
    effects_cost = []
    if readers and len(effects):
        effects_cost.append(
            "The seconds of the methods that read the effect tests of the "
            f"dataset ({'; '.join(readers)}) leave the tests out: they are "
            "computed once per dataset before the methods run, "
            f"{np.mean(effects):.2g} s on average over {len(effects)} "
            "datasets."
        )
    tables = [
        Table(
            f"{title}: the best loss after k evaluations reaches the exact "
            "minimum (share)",
            ["method"] + marks,
            curve,
            notes + marked + carried + lost,
        ),
        Table(
            f"{title}: mass of π on the graphs evaluated after k "
            "evaluations, median [quartiles]",
            ["method"] + marks,
            mass,
            [
                "π(G) ∝ exp(-J(G)) over the DAGs, J the loss of the "
                "criterion with its price. The mass of π on the distinct "
                "graphs a method evaluated is the accuracy of its weights "
                "estimate (each graph weighted by exp(-J)): the total "
                "variation of that estimate to π is 1 minus the mass."
            ]
            + marked
            + carried
            + lost,
        ),
        Table(
            f"{title}: cost of the whole run",
            ["method", "evaluated graphs, smallest"]
            + [label for _, label, _ in COST_MEASURES]
            + ["cyclic children"],
            cost,
            [
                f"The budget is B={config.budget} evaluated graphs; a run "
                f"also stops after {config.cap} B proposals, a cap checked "
                "between rounds. Greedy search is charged every move it "
                "scanned. Local computations are fits and instability "
                "evaluations. Cyclic children: their share among the "
                "children of the completed generations of a genetic "
                "algorithm, dropped or, with repair, repaired. Every "
                "column is over the runs that finished, [k] their number "
                "when it is smaller."
            ]
            + effects_cost
            + _childless_note(arrays, config, valid)
            + marked
            + lost,
        ),
        Table(
            f"{title}: diversity of the population after k evaluations, "
            "distinct graphs / mean edges in which two members differ",
            ["method"] + marks,
            diversity,
            [
                "The population is the current state of each chain, the "
                "members of population MH and of a genetic algorithm, and "
                "the local minima of the climbs of greedy search that "
                "finished. A reversed edge counts twice. " + read_at,
                "Over the runs that finished and reached k evaluations, [k] "
                "their number when it is smaller.",
            ]
            + _unfinished_note(arrays, config, valid)
            + marked
            + lost,
        ),
    ]
    if stagnation:
        tables.append(
            Table(
                f"{title}: units of time since the lowest loss in the "
                "population last fell / units elapsed, medians",
                ["method (unit)"] + marks,
                stagnation,
                [
                    f"{read_at} A loss that ties the lowest one is no "
                    "improvement. Over the runs that finished and reached k "
                    "evaluations, [k] their number when it is smaller."
                ]
                + marked
                + lost,
            )
        )
    tables.append(
        _failure_table(
            record, "failures", f"E3 {part}: failures (variant, cause, count)"
        )
    )
    return tables


def _unfinished_note(arrays, config, rows):
    """The datasets among ``rows`` on which no climb of greedy search
    finished, so that its population is the lowest graph it evaluated."""
    notes = []
    for number, method in enumerate(config.methods):
        if method.kind != "greedy":
            continue
        ran = rows[~arrays["failed"][rows, number]]
        climbs = _measure(arrays, ran, number, "finished_climbs")
        notes.append(
            f"{method.name}: no climb finished on {int(np.sum(climbs == 0))} "
            f"of {len(ran)} datasets; there its population is the lowest "
            "graph it evaluated."
        )
    return notes


def _cyclic_cell(measures, total):
    """Mean share of cyclic children over the runs that made children; a
    dash for a method that makes none (it is not a genetic algorithm)."""
    shares = measures[:, SEARCH_MEASURES.index("cyclic_share")]
    return _defined_cell(_mean_cell, shares, "cyclic_share", total)


def _carried_note(arrays, config, rows):
    """The finished runs among ``rows`` that the cap on proposals stopped
    before B, per method: at every later checkpoint the part holds their
    last best loss and the mass of the graphs they evaluated
    (``experiment_search.method_values``), so that a hit or a mass there
    is the one they had when they stopped."""
    capped = SEARCH_MEASURES.index("capped")
    counts = []
    for number, method in enumerate(config.methods):
        ran = rows[~arrays["failed"][rows, number]]
        stopped = int(np.sum(arrays["measures"][ran, number, capped] == 1))
        if stopped:
            counts.append(f"{method.name} {stopped} of {len(ran)}")
    if not counts:
        return []
    return [
        "Runs that the cap on proposals stopped before B evaluations keep "
        "at every later checkpoint the best loss and the mass they had when "
        "they stopped: " + "; ".join(counts) + "."
    ]


def _childless_note(arrays, config, rows):
    """The runs among ``rows`` that finished without a completed
    generation, per genetic algorithm that has any: they made no child,
    so the share of cyclic children leaves them out."""
    counts = []
    for number, method in enumerate(config.methods):
        if method.kind not in GENETIC_KINDS:
            continue
        ran = rows[~arrays["failed"][rows, number]]
        shares = _measure(arrays, ran, number, "cyclic_share")
        if np.isnan(shares).any():
            counts.append(
                f"{method.name} {int(np.isnan(shares).sum())} of {len(ran)}"
            )
    if not counts:
        return []
    return [
        "Runs that completed no generation, and so made no child, are left "
        f"out of the share of cyclic children: {'; '.join(counts)}."
    ]


def _at_mark(first, second, average, form, total):
    """Two averages over the runs that reached the checkpoint with both
    values, one each in ``first`` and ``second`` from the runs that
    finished, with their number when it is smaller than ``total``, the
    datasets of the cell; a dash where no run gives both. Both averages
    are over the same runs, so that the one count holds for both."""
    both = np.isfinite(first) & np.isfinite(second)
    if not both.any():
        return "—"
    text = form.format(average(first[both]), average(second[both]))
    return text if both.sum() == total else f"{text} [{both.sum()}]"


def _ties(values, references):
    return np.array(
        [
            bool(tied(value, reference))
            for value, reference in zip(values, references)
        ],
        dtype=bool,
    )


# The second version of experiment 3: parts ``tuning`` (the grids of the
# genetic algorithms), ``evaluation`` and ``longer`` (four times the
# budget), each a dictionary like ``loaded``.
HYPOTHESIS_PAIRS = (
    "GA crossover, tuned",
    "GA diffusion, tuned",
    "GA crossover",
    "GA diffusion",
)


def second_search_tables(tuning, evaluation, longer, settings=True):
    """The chosen settings of the genetic algorithms, hypothesis H2, how
    spread pi is in each setting of the evaluation parts
    (``spread_tables``; left out with ``settings`` False), the tables of
    experiment 3 on the evaluation parts, the samplers with four times
    the budget, and the whole grid of the tuning. Every version prints
    the spread of pi: how often a method covers pi or finds its mode is
    read against how concentrated pi is."""
    for parts in (tuning, evaluation, longer):
        for part, (arrays, _, config) in parts.items():
            _check_part(part, arrays, config)
    tables = []
    if tuning:
        tables.append(_chosen_settings(tuning))
    if evaluation:
        tables.append(_hypothesis_table(evaluation))
        if settings:
            tables += spread_tables(evaluation)
        tables += search_tables(evaluation)
    for part, (arrays, record, config) in longer.items():
        tables += _longer_tables(part, arrays, record, config, evaluation)
    if tuning:
        tables += _tuning_tables(tuning)
    return tables


# What the tuning of the genetic algorithms (``tuning_choices``) reads of
# a setting, in the order of its keys.
TUNING_CELL = (
    "hit share / median evaluations up to the first hit, B + 1 without "
    "one / mean evaluated graphs"
)
TUNING_NOTE = (
    "A tuning dataset without an exact reference is left out for every "
    "setting, so that all are judged on the same datasets (the tuning of "
    "the price of an edge counts instead a dataset that could not be "
    "built as a failed run at every multiplier). "
    "Hit share: the tuning datasets with an exact reference on which the "
    "setting reached the exact minimum within B, a failed run counted as "
    "a miss, [k failed] the failed runs. The tie-breaker is the median "
    "over the same datasets of the number of evaluated graphs up to the "
    "first that reaches the exact minimum, counted as B + 1 where none "
    "did within B, a failed run included. The mean of the evaluated "
    "graphs is over the runs that finished, [k] their number when it is "
    "smaller."
)


def _tuning_cell(arrays, config, number):
    """What ``tuning_choices`` reads of one setting, over the tuning
    datasets with an exact reference: the share on which it reached the
    exact minimum within B, a failed run counted as a miss, with the
    failed runs; the tie-breaker, the median number of evaluated graphs
    up to and including the first that reaches the exact minimum,
    counted as B + 1 where none did within B, a failed run included; and
    the mean number of evaluated graphs over the runs that finished, with
    their number when it is smaller."""
    valid = _reference_rows(arrays)
    if not len(valid):
        return "n/a"
    failed = arrays["failed"][valid, number]
    hits = np.where(failed, config.budget + 1, _hits(arrays)[valid, number])
    evaluated = _measure(arrays, valid[~failed], number, "evaluations")
    share = _run_share(hits <= config.budget, failed, digits=2)
    return (
        f"{share} / {_median_hit(hits, config.budget)} / "
        f"{_mean_cell(evaluated, len(valid), 0)}"
    )


def _chosen_settings(tuning):
    rows, lost = [], []
    for label, parts in _by_target(tuning).items():
        for _, arrays, _, config in parts:
            lost += _lost(arrays, f"{_size(config)}, {label}")
            row = [f"{_size(config)}, {label}"]
            for number in tuning_choices(arrays, config).values():
                row += [
                    _method_name(config.methods[number], config),
                    _tuning_cell(arrays, config, number),
                ]
            rows.append(row)
    return Table(
        "E3 v2: settings of the genetic algorithms chosen on the tuning "
        "datasets",
        [
            "size, criterion and targets",
            "GA crossover, tuned",
            TUNING_CELL,
            "GA diffusion, tuned",
            TUNING_CELL,
        ],
        rows,
        [
            "Chosen by the hit share, ties broken by the median number of "
            "evaluated graphs up to the first hit of the exact minimum (B + "
            "1 without one), then by the order of the grid. The tuning "
            "datasets share no seed with the evaluation. moves×s scales "
            "the four move probabilities of the diffusion algorithm by s.",
            TUNING_NOTE,
        ]
        + _effects_note(name for row in rows for name in row[1::2])
        + _lost_note(lost),
    )


def _tuning_tables(tuning):
    """Every setting of the grids on the tuning datasets."""
    tables = []
    for label, parts in _by_target(tuning).items():
        chosen = [
            set(tuning_choices(arrays, config).values())
            for _, arrays, _, config in parts
        ]
        rows = []
        for number, method in enumerate(parts[0][3].methods):
            rows.append(
                [_method_name(method, parts[0][3])]
                + [
                    _tuning_cell(arrays, config, number)
                    + (" (chosen)" if number in picked else "")
                    for (_, arrays, _, config), picked in zip(parts, chosen)
                ]
            )
        budgets = ", ".join(
            f"{_size(config)}: B={config.budget}, {config.datasets} datasets"
            for *_, config in parts
        )
        lost = [
            item
            for _, arrays, _, config in parts
            for item in _lost(arrays, _size(config))
        ]
        tables.append(
            Table(
                f"E3 v2 tuning, {label}: {TUNING_CELL}",
                ["setting"] + [_size(config) for *_, config in parts],
                rows,
                [f"Budgets: {budgets}.", TUNING_NOTE]
                + _effects_note(row[0] for row in rows)
                + _lost_note(lost),
            )
        )
        for part, _, record, _ in parts:
            tables.append(
                _failure_table(
                    record,
                    "failures",
                    f"E3 {part}: failures (variant, cause, count)",
                )
            )
    return tables


def _hypothesis_table(evaluation):
    """H2: at equal budget MH (uniform proposal) finds the exact minimum
    no less often than the genetic algorithms, tuned and as in the
    texts: McNemar on every dataset with an exact reference, a failed run
    a miss, and Wilcoxon on the evaluations to the first hit where both
    ran."""
    rows, lost = [], []
    for label, parts in _by_target(evaluation).items():
        for _, arrays, _, config in parts:
            names = [method.name for method in config.methods]
            first = _reference(config)
            valid = _reference_rows(arrays)
            lost += _lost(arrays, f"{_size(config)}, {label}")
            hits, failed = _hits(arrays), arrays["failed"]
            reached = (hits[valid] <= config.budget) & ~failed[valid]
            for name in HYPOTHESIS_PAIRS:
                if name not in names:
                    continue
                second = names.index(name)
                setting = f"{_size(config)}, {label}"
                genetic = _method_name(config.methods[second], config)
                if not len(valid):
                    # Every exact reference failed: the comparison applies,
                    # but no dataset can pair the two methods.
                    rows.append([setting, genetic, "n/a"] + [NO_PAIRS] * 5)
                    continue
                test = mcnemar(reached[:, first], reached[:, second])
                both = valid[~failed[valid, first] & ~failed[valid, second]]
                mh, ga = hits[both, first], hits[both, second]
                count = "" if len(both) == len(valid) else f" [{len(both)}]"
                rows.append(
                    [
                        setting,
                        genetic,
                        _failed_pair(
                            f"{reached[:, first].mean():.2f} / "
                            f"{reached[:, second].mean():.2f}",
                            failed[valid, first],
                            failed[valid, second],
                        ),
                        f"{test.first_only}:{test.second_only}",
                        _p_value(test.p_value),
                        NO_PAIRS
                        if not len(both)
                        else f"{_median_hit(mh, config.budget)} / "
                        f"{_median_hit(ga, config.budget)}{count}",
                        *_signed_rank_cells(mh - ga, lower=True),
                    ]
                )
    return Table(
        "E3 v2, H2: at equal budget MH finds the exact minimum no less "
        "often than the genetic algorithm",
        [
            "size, criterion and targets",
            "genetic algorithm",
            "hit MH / GA",
            "only MH : only GA",
            "McNemar p",
            "evaluations to the first hit, median MH / GA",
            "fewer evaluations: MH : GA",
            "Wilcoxon p",
        ],
        rows,
        [
            "MH is MH with the uniform proposal, 4 chains, T=1, untuned. "
            "Evaluations to the first hit count B + 1 where the exact "
            "minimum was not reached. Paired by dataset, on the datasets "
            "with an exact reference. McNemar: a failed run is a miss, "
            "[a / b failed] counts them; Wilcoxon: the datasets where both "
            "ran, [k] their number when it is smaller, n/a (no pairs) "
            "where there is none. Fewer evaluations: the pairs in which MH "
            "needed fewer : the genetic algorithm did, equal pairs (both "
            "B + 1 among them) left out as by the test. p-values are "
            "two-sided, not corrected for the number of comparisons; "
            "McNemar's is exact.",
            RANK_NOTE,
            RANK_SUMS_NOTE,
        ]
        + _effects_note(row[1] for row in rows)
        + _lost_note(lost),
    )


def _reference_rows(arrays):
    """Datasets whose exact reference exists. Where it does not, every
    method failed alike and there is nothing to measure them against, so
    the dataset is out of every summary."""
    return np.flatnonzero(np.isfinite(arrays["reference"]))


def _lost_note(lost):
    """The note that counts the datasets without a reference, by part."""
    if not lost:
        return []
    return [
        "Datasets left out because their exact reference failed: "
        f"{', '.join(lost)}."
    ]


def spread_tables(evaluation):
    """For each size of graph, how spread pi is in each setting of the
    evaluation parts, the probability of its mode and the number of
    minimisers, medians over the datasets, and every method against it:
    the mass of pi covered by B and the largest error over the edges of
    its three estimates of pi (``ESTIMATES``)."""
    sizes = {}
    for part, (arrays, _, config) in evaluation.items():
        _check_part(part, arrays, config)
        sizes.setdefault(config.condition.nodes, []).append((arrays, config))
    tables = []
    for nodes in sorted(sizes):
        rows, lost, dropped = [], [], set()
        for arrays, config in sizes[nodes]:
            label = _target_label(config)
            valid = _reference_rows(arrays)
            total = len(valid)
            lost += _lost(arrays, label)
            rows.append(
                [
                    label,
                    "π",
                    _median_cell(
                        np.exp(-arrays["log_relative"][valid]), total
                    ),
                    _median_cell(arrays["exact_minimisers"][valid], total, 1),
                    "—",
                    "—",
                    "—",
                ]
            )
            for number, method in enumerate(config.methods):
                failed = arrays["failed"][valid, number]
                ran = valid[~failed]

                def measure(name, ran=ran, number=number, arrays=arrays):
                    found = arrays["measures"][ran, number]
                    return found[:, SEARCH_MEASURES.index(name)]

                mass = measure("covered")
                covered = _measure(arrays, valid, number, "covered")
                rows.append(
                    [
                        label,
                        _method_name(method, config),
                        "—",
                        "—",
                        _median_cell(mass, total),
                        _run_share(_at_least(covered, COVERED_LEVEL), failed),
                        _estimates_cell(
                            _median_cell, measure, "max_error", total, dropped
                        ),
                    ]
                )
        budgets = sorted({config.budget for _, config in sizes[nodes]})
        doubled = all(
            added_price(config.criterion) == 1 for _, config in sizes[nodes]
        )
        head = "E3 with the doubled price" if doubled else "E3"
        tables.append(
            Table(
                f"{head}, n={nodes}, B="
                f"{', '.join(str(budget) for budget in budgets)}: how "
                "spread π is in each setting, and the methods against it",
                [
                    "criterion and targets",
                    "method",
                    "probability of the mode of π, median",
                    "minimisers, median",
                    "mass of π covered at B, median",
                    f"covered ≥ {COVERED_LEVEL:g}",
                    "largest difference from π over the edges, median: "
                    "weights / frequencies / final",
                ],
                rows,
                [
                    "π(G) ∝ exp(-J(G)) over the DAGs, J the loss of the "
                    "criterion with its price; its mode has the probability "
                    "exp(-ln Z_rel), the share of every minimiser. Weights: "
                    "the distinct graphs a method evaluated within B, each "
                    "weighted by exp(-J); frequencies: the states the "
                    "chains or members kept after the burn-in, samplers "
                    "only; final: the final population.",
                    FAILURE_NOTE,
                ]
                + _undefined_note(dropped)
                + _effects_note(row[1] for row in rows)
                + _lost_note(lost),
            )
        )
    return tables


def _longer_tables(part, arrays, record, config, evaluation):
    """The samplers with four times the budget against the same samplers
    in the evaluation part of the same condition, criterion and seed, on
    the datasets that both hold (``_joined``), whatever number of
    datasets each configuration lists. Two such parts would leave the
    pairing to the order in which they were loaded: an error."""
    matching = [
        name
        for name, item in evaluation.items()
        if item[2].condition == config.condition
        and item[2].criterion == config.criterion
        and item[2].seed == config.seed
    ]
    if len(matching) > 1:
        raise ValueError(
            f"{part}: more than one part with budget B to compare with: "
            f"{', '.join(matching)}"
        )
    label = _target_label(config)
    tables = []
    if matching:
        tables.append(_longer_table(arrays, config, *evaluation[matching[0]]))
    return tables + _search_part_tables(
        part, arrays, record, config, f"{label}, {config.budget} evaluations"
    )


def _reached(best, references):
    return np.array(
        [bool(reaches(b, r)) for b, r in zip(best, references)], dtype=bool
    )


def _joined(arrays, shorter):
    """The rows of the longer part and of the part with budget B that
    hold the same dataset, matched by the stored dataset index, and how
    many datasets only one of the two holds: nothing makes the rows of
    two parts follow one order. A dataset stored twice in a part, or seen
    with other digests by the methods of the two parts, is an error: the
    rows would pair other data. So are two parts without a dataset in
    common, which leave nothing to compare."""
    _once(arrays["index"], "The longer run")
    _once(shorter["index"], "The run with budget B")
    # A run stores the digest of its data when it finishes and none when
    # it fails, so that a dataset without any digest on one side is one on
    # which every run of that side failed.
    for name, part in (
        ("The longer run", arrays),
        ("The run with budget B", shorter),
    ):
        blank = (part["digest"] == "") & ~part["failed"]
        if blank.any():
            row = np.flatnonzero(blank.any(axis=1))[0]
            raise ValueError(
                f"{name}: a run that finished on dataset "
                f"{part['index'][row]} stored no digest"
            )
    common, long_rows, short_rows = np.intersect1d(
        arrays["index"], shorter["index"], return_indices=True
    )
    if not len(common):
        raise ValueError(
            "The longer run and the run with budget B share no dataset"
        )
    for row, other in zip(long_rows, short_rows, strict=True):
        # A method that failed or a dataset that could not be built
        # leaves its digest empty.
        seen = set(arrays["digest"][row]) | set(shorter["digest"][other])
        if len(seen - {""}) > 1:
            raise ValueError(
                "The longer run is not on the datasets of the part: dataset "
                f"{arrays['index'][row]} has other digests"
            )
    single = len(arrays["index"]) + len(shorter["index"]) - 2 * len(common)
    return long_rows, short_rows, single


def _longer_table(arrays, config, shorter, _, base):
    """Hit rate of the exact minimum and the truth below the best found,
    with budget B from the part of that budget and at the longer budget
    from the longer run, over the datasets that both parts hold
    (``_joined``) and whose exact reference exists in both runs."""
    budget = base.budget
    mark = config.marks.index(budget)
    long_rows, short_rows, single = _joined(arrays, shorter)
    joined = len(long_rows)
    # A dataset whose exact reference is missing in one of the two runs
    # has nothing to pair, and its true graph may be a placeholder there:
    # the checks that both runs describe the same models are made over
    # the datasets that both have.
    valid = np.isfinite(arrays["reference"][long_rows]) & np.isfinite(
        shorter["reference"][short_rows]
    )
    long_rows, short_rows = long_rows[valid], short_rows[valid]
    if arrays["true_mask"].shape[1:] != shorter["true_mask"].shape[1:] or (
        not np.array_equal(
            arrays["true_mask"][long_rows], shorter["true_mask"][short_rows]
        )
    ):
        raise ValueError("The longer run is not on the datasets of the part")
    reference = arrays["reference"][long_rows]
    if not np.all(_ties(shorter["reference"][short_rows], reference)):
        raise ValueError("The parts have other exact minima")
    # Each run is read with the loss of the truth of its own part; the two
    # describe one model, so they must agree.
    truth = arrays["truth_loss"][long_rows]
    short_truth = shorter["truth_loss"][short_rows]
    both = np.isfinite(truth) & np.isfinite(short_truth)
    other_truth = both & ~_ties(truth, short_truth)
    if other_truth.any():
        index = arrays["index"][long_rows[other_truth]][0]
        raise ValueError(
            f"The parts give the truth other losses on dataset {index}"
        )
    # Where no run of one side stored a digest, every run of that side
    # failed: nothing confirms that both saw the same data, and those
    # failed runs stay misses.
    blind = (arrays["digest"][long_rows] == "").all(axis=1) | (
        shorter["digest"][short_rows] == ""
    ).all(axis=1)
    total = len(long_rows)
    names = [method.name for method in base.methods]
    capped = SEARCH_MEASURES.index("capped")
    rows, agree = [], []
    for number, method in enumerate(config.methods):
        other = names.index(method.name)
        # The run with budget B is read from its own part: it may have
        # stopped at its cap before B, where the longer run went on.
        short_failed = shorter["failed"][short_rows, other]
        long_failed = arrays["failed"][long_rows, number]
        first = (_hits(shorter)[short_rows, other] <= budget) & ~short_failed
        last = (
            _hits(arrays)[long_rows, number] <= config.budget
        ) & ~long_failed
        rows.append(
            [
                method.name,
                _success_cell(first, short_failed),
                _success_cell(last, long_failed),
                _mcnemar_cell(last, first, total),
                _mean_cell(
                    _below(
                        short_truth[~short_failed],
                        shorter["best"][short_rows[~short_failed], other, -1],
                    ),
                    total,
                ),
                _mean_cell(
                    _below(
                        truth[~long_failed],
                        arrays["best"][long_rows[~long_failed], number, -1],
                    ),
                    total,
                ),
            ]
        )
        # Up to B evaluations the longer run repeats the run with budget
        # B, unless that one stopped at the cap before B.
        full = (
            ~long_failed
            & ~short_failed
            & (shorter["measures"][short_rows, other, capped] == 0)
        )
        same = _ties(
            arrays["best"][long_rows[full], number, mark],
            shorter["best"][short_rows[full], other, -1],
        )
        agree.append(f"{method.name} {int(same.sum())} of {int(full.sum())}")
    among = _ties(truth, reference).sum()
    notes = [
        "A hit is a hit of the exact minimum of the criterion; the truth "
        f"is an exact minimiser on {among} of {total} datasets.",
        f"The columns at {budget} are those of the run with that budget. Up "
        f"to {budget} evaluations the longer run repeats it, so it has the "
        "same best loss there on the datasets where that run reached "
        f"{budget}: {', '.join(agree)} datasets.",
        "McNemar on every dataset with an exact reference in both runs, a "
        "failed run a miss; the truth below the best is over the runs that "
        "finished. " + FAILURE_NOTE,
    ]
    if single:
        notes.append(
            f"The two runs hold {joined} datasets in common; left out "
            f"because only one of the two holds them: {single}."
        )
    if blind.any():
        notes.append(
            "Datasets on which every run of one of the two parts failed, so "
            "that no digest confirms that both saw the same data; its runs "
            f"there are misses: {int(blind.sum())} of {total}."
        )
    left = joined - total
    if left:
        notes.append(
            "Datasets left out because their exact reference failed in the "
            f"run with B={budget} or in the longer run: {left} of {joined}."
        )
    label = _target_label(config)
    return Table(
        f"E3 v2, {label}, {_size(config)}: the samplers with B={budget} "
        f"and with {config.budget} evaluated graphs",
        [
            "method",
            f"reaches the exact minimum at {budget}",
            f"at {config.budget}",
            f"only at {config.budget} : only at {budget}",
            f"truth below the method's best at {budget}",
            f"at {config.budget}",
        ],
        rows,
        notes,
    )


def _below(truth, losses):
    """True where the truth has a lower loss than ``losses``, not tied."""
    truth = np.asarray(truth, dtype=float)
    losses = np.asarray(losses, dtype=float)
    return (truth < losses) & ~_ties(truth, losses)
