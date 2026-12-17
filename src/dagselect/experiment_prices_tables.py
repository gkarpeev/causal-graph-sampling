"""Tables of experiment 4, computed from stored arrays only.

For each size of graph: (i) the share of datasets whose unique minimiser
is the truth, by criterion and condition, at c = 1, c = 2, the tuned c*
and with W, and beside it the outcomes that count a tie by its members:
the random pick, the truth among the minimisers and the number of
minimisers; (ii) the unique share against c for each score and
condition, with the share under W beside it and the c whose share is
nearest to it, then the same against c for each score that is taken at
every multiplier but never with W (``PricesConfig.priced_only``); (iii)
McNemar tests of W against c = 2 and against c*, and the regime score
with hidden targets against the pooled score with known targets on the
same rows, both at c = 2, by McNemar on the unique outcome and by
Wilcoxon on the random pick and the Hamming distance; then the error of
the fitted coefficients, the conditioning of the parent sets and, where
conditions differ only in alpha, how often the minimiser is unique and
the same graph under every alpha; (iv) the exact distribution pi of each
criterion against the generating graph: pi of the truth, the graph of
the edges with probability above 1/2 by more than a tie, and the Brier
score and expected calibration error of the edge probabilities, by
criterion and condition and against c. A minimiser that is the truth
only by chance, on edges the data cannot orient, shows here as edge
probabilities near 1/2: a calibrated pi gives them, a sharp one does
not.

The unique outcome counts a tie with the truth as a miss. The pooled
score fits each node on the rows of the regimes that do not target it
and is score-equivalent on the rows its nodes share, so graphs that
differ only there tie exactly; with hidden targets every node shares
every row. The regime score, with a variance per regime, almost never
ties. The outcomes that count a tie by its members compare the two
fairly. The random pick reads the exact number of minimisers; the
Hamming distance is a mean over the listed minimisers, at most
``LISTED`` of them.

Failed runs, refused designs and datasets that could not be built are
kept apart as in the tables of experiment 1 (``experiment_tables``).

The multiplier c* of a score for a size and for known or hidden targets
comes from the tuning part of that size, by the rule of the literature
baselines (``choose_multiplier``). On five nodes the flags of experiment 4
must equal those of experiment 1 on every dataset of every condition and
criterion both have (``agreement``): a difference is an error.
"""

import inspect
from dataclasses import replace
from functools import partial
from typing import NamedTuple

import numpy as np

from .baselines import best_setting
from .exact import exact_minimisers
from .experiment_criteria import FITTED, added_price, expanded
from .experiment_metrics import median_graph
from .experiment_prices import (
    DEFAULT_MULTIPLIER,
    design,
    hidden_pairs,
    price_name,
    stability_name,
)
from .experiment_tables import (
    CRITERIA_FAILURE_NOTE,
    CRITERIA_PAIRED_NOTE,
    CRITERIA_SHARES,
    MEDIAN_NOTE,
    NO_PAIRS,
    RANK_NOTE,
    RANK_SUMS_NOTE,
    TIE_TEXT,
    Table,
    _counted_calibration_cell,
    _failure_table,
    _hidden_against_known,
    _indexed_rows,
    _left_out_note,
    _mean_cell,
    _number,
    _paired_rows,
    _ran,
    _share_cell,
    _share_rows,
    _signed_rank_cells,
    _success_cell,
    _unbuilt_note,
    _unique_mcnemar,
    _usable_pairs,
)

DOUBLED = 2.0
# Two shares closer than this are equally near to the share under W.
NEAREST_TOLERANCE = 1e-12
# The most minimisers of one landscape that experiment 4 lists: it counts
# all of them but lists them up to the default limit of the programme
# (``experiment_exact.exact_of``), so a mean over the minimisers is over
# the listed ones. ``_cut`` checks the stored listings against it.
LISTED = inspect.signature(exact_minimisers).parameters["limit"].default
OVER_LISTED = f"over the listed minimisers (at most {LISTED})"


def _nodes(config):
    return config.conditions[0].nodes


def _names(config):
    """The names of the criteria of a part, which must differ: two
    multipliers that print alike (1 and 1.0000001) give two criteria one
    name, every lookup of that name would read the first column, and a
    table would show two rows under one label."""
    names = [criterion.name for criterion in config.criteria]
    if len(set(names)) < len(names):
        repeated = sorted({found for found in names if names.count(found) > 1})
        raise ValueError(
            f"Criteria of the part share a name: {', '.join(repeated)}"
        )
    return names


def _column(config, name):
    names = _names(config)
    if name not in names:
        raise ValueError(f"The part has no criterion {name!r}")
    return names.index(name)


def _grid_text(multipliers):
    return "(" + ", ".join(f"{value:.12g}" for value in multipliers) + ")"


def _price_column(config, score, multiplier, tuned_on=None):
    """The column of ``score`` with the price of an edge ``multiplier``
    times its own, found by the number in the grid of the part, never by
    the printed name, which 2 and 2.0000001 share. A multiplier that the
    grid lacks is an error that names it and the grid, and for a c* the
    grid of the tuning it was chosen on (``tuned_on``): a column found by
    its label would print another criterion under c*."""
    grid = tuple(config.multipliers)
    found = [value for value in grid if value == multiplier]
    if not found:
        chosen = (
            ""
            if tuned_on is None
            else f", chosen on the tuning grid {_grid_text(tuned_on)},"
        )
        raise ValueError(
            f"{score}: the multiplier {multiplier:.12g}{chosen} is not in "
            f"the grid {_grid_text(grid)} of the part"
        )
    return _column(config, price_name(score, found[0]))


class TuningPoint(NamedTuple):
    """One multiplier of a score in a tuning part: the share of datasets
    whose unique minimiser is the truth, the mean Hamming distance over
    the listed minimisers (at most ``LISTED``), the datasets on which the
    criterion failed and the datasets of the condition."""

    multiplier: float
    share: float
    distance: float
    failures: int
    datasets: int


def tuning_summary(arrays, config):
    """For each score and condition of a tuning part, keyed by (score,
    targets hidden), a ``TuningPoint`` at each multiplier.

    A failed dataset counts as a miss at the largest distance n(n - 1)/2,
    as for the baselines (``baselines.tuning_summary``), so that a
    multiplier cannot gain by failing. A refused criterion cannot be
    tuned, and a part with two conditions of the same kind of targets
    has no single c* for them; both are errors.
    """
    found = expanded(arrays)
    nodes = _nodes(config)
    worst = nodes * (nodes - 1) / 2
    summary = {}
    for number, condition in enumerate(config.conditions):
        rows = _indexed_rows(arrays, number)
        if not len(rows):
            raise ValueError(f"The tuning part has no dataset of {condition}")
        for score in config.scores:
            if (score, condition.hidden) in summary:
                raise ValueError(
                    "A tuning part has one condition with known targets and "
                    "one with hidden targets"
                )
            points = []
            for multiplier in config.multipliers:
                name = price_name(score, multiplier)
                column = _price_column(config, score, multiplier)
                if arrays["skipped"][rows, column].any():
                    raise ValueError(f"{name} was refused on a tuning dataset")
                failed = arrays["failed"][rows, column]
                unique = np.where(failed, 0.0, found["unique"][rows, column])
                distance = np.where(
                    failed, worst, found["hamming"][rows, column]
                )
                points.append(
                    TuningPoint(
                        multiplier,
                        float(unique.mean()),
                        float(distance.mean()),
                        int(failed.sum()),
                        len(rows),
                    )
                )
            summary[score, condition.hidden] = points
    return summary


def choose_multiplier(points):
    """c* over ``TuningPoint``s by the rule that tunes the literature
    baselines (``baselines.best_setting``): among the multipliers at which
    the score ran on a tuning dataset, the largest share, then the
    smallest distance, then the default c = 1 (the plain BIC), then the
    first of the grid."""
    return best_setting(
        [point.share for point in points],
        [point.distance for point in points],
        [point.multiplier for point in points],
        DEFAULT_MULTIPLIER,
        ran=[point.failures < point.datasets for point in points],
    )


def _chosen(summary, part):
    """c* of every (score, targets hidden) of ``tuning_summary`` of the
    tuning part named ``part``. A score that failed on every dataset at
    every multiplier has no c*: its points would tie as misses, and the
    rule would give c = 1 as if it had been chosen, as for the baselines
    (``baselines.choose_settings``); a multiplier at which it failed on
    every dataset is not eligible (``choose_multiplier``)."""
    chosen = {}
    for (score, hidden), points in summary.items():
        if all(point.failures == point.datasets for point in points):
            place = "hidden" if hidden else "known"
            raise ValueError(
                f"{score} with {place} targets failed on every dataset of "
                f"the tuning part {part} at every multiplier"
            )
        chosen[score, hidden] = choose_multiplier(points)
    return chosen


def chosen_multipliers(arrays, config, part):
    """c* of every (score, targets hidden) of the tuning part named
    ``part`` (``_chosen``)."""
    return _chosen(tuning_summary(arrays, config), part)


def _cut(arrays, rows, column):
    """Which of ``rows`` tie more minimisers under the criterion in
    ``column`` than were listed, so that its means over the minimisers
    are over the first ``LISTED``; False where the run failed, whatever
    it holds. No refused design comes here: a tuning part with one is an
    error (``tuning_summary``) and the pairs leave them out. A listing
    that stopped short of ``LISTED`` is an error: the label of those
    means would misstate it."""
    listed = arrays["listed"][rows, column]
    cut = listed < arrays["minimisers"][rows, column]
    cut &= ~arrays["failed"][rows, column]
    if np.any(listed[cut] != LISTED):
        raise ValueError(
            f"A listing of minimisers stopped short of the limit {LISTED}"
        )
    return cut


def _cut_note(lead, counts):
    """``lead``, then the counts (cut, out of) by label, where any is
    cut."""
    parts = [
        f"{label} {cut} of {total}"
        for label, (cut, total) in counts.items()
        if cut
    ]
    return [f"{lead}: {', '.join(parts)}."] if parts else []


def _tuning_cell(point):
    text = f"{point.share:.3f} / {point.distance:.2f}"
    return f"{text} [{point.failures} failed]" if point.failures else text


def _tuning_table(part, summary, chosen, arrays, config):
    rows = [
        [score, "hidden" if hidden else "known"]
        + [_tuning_cell(point) for point in points]
        + [f"{chosen[score, hidden]:g}"]
        for (score, hidden), points in summary.items()
    ]
    counts = {}
    for number, condition in enumerate(config.conditions):
        every = _indexed_rows(arrays, number)
        for score in config.scores:
            cut = np.zeros(len(every), dtype=bool)
            for multiplier in config.multipliers:
                column = _price_column(config, score, multiplier)
                cut |= _cut(arrays, every, column)
            place = "hidden" if condition.hidden else "known"
            counts[f"{score}, {place}"] = (int(cut.sum()), len(every))
    return Table(
        f"E4 {part}: the multiplier c* chosen on {config.datasets} tuning "
        f"datasets of seed {config.seed}, {_nodes(config)} nodes: share "
        "of unique minimiser = truth / mean Hamming distance "
        f"{OVER_LISTED}",
        ["score", "targets"]
        + [f"c={multiplier:g}" for multiplier in config.multipliers]
        + ["c*"],
        rows,
        [
            "Rule of the literature baselines: among the multipliers at "
            "which the score ran on at least one tuning dataset (one at "
            "which it failed on every tuning dataset has no result and is "
            "not eligible), the largest share, then the smallest distance, "
            "then c = 1, then the first of the grid. A share or a distance "
            "ties with the best one when it is equal up to rounding: "
            f"within {TIE_TEXT} times the larger of 1 and the best one. A "
            "failure counts as a miss at the largest distance, [k failed] "
            "the failed datasets. A tuning dataset that could not be built "
            "counts as a failed run of every score at every multiplier, as "
            "in the tuning of the baselines, so that every multiplier is "
            "judged on the same datasets (the tuning of the genetic "
            "algorithms leaves out instead a dataset without an exact "
            "reference)."
        ]
        + _cut_note(
            f"Datasets on which more minimisers tie than the {LISTED} "
            "listed at one multiplier or more where the score finished, so "
            f"that the distance there is a mean over the first {LISTED}",
            counts,
        ),
    )


def _selected(config, star, tuned_on=None):
    """Rows (label, column per condition) at c = 1, c = 2, c* and with W,
    each column found by its multiplier (``_price_column``). The column of
    c* follows whether the condition hides the targets; it is None where
    the size has no tuning part. ``tuned_on`` is the grid c* was chosen
    on."""
    count = len(config.conditions)
    rows = []
    for score in config.scores:
        for multiplier in (DEFAULT_MULTIPLIER, DOUBLED):
            column = _price_column(config, score, multiplier)
            rows.append((price_name(score, multiplier), [column] * count))
        if star is None:
            rows.append((f"{score} ×c* (no tuning part)", [None] * count))
        else:
            known, hidden = star[score, False], star[score, True]
            columns = [
                _price_column(
                    config, score, star[score, condition.hidden], tuned_on
                )
                for condition in config.conditions
            ]
            rows.append(
                (
                    f"{score} ×c* (c* = {known:g} known, {hidden:g} hidden)",
                    columns,
                )
            )
        if config.stability:
            name = stability_name(score)
            rows.append((name, [_column(config, name)] * count))
    return rows


def _median_cell(values, total, digits=2):
    if not len(values):
        return "n/a"
    if not np.all(np.isfinite(values)):
        raise ValueError("A value of a variant that ran is missing")
    text = _number(float(np.median(values)), digits)
    return text if len(values) == total else f"{text} [{len(values)}]"


def _condition_groups(arrays, config):
    """(condition name, its rows) for every condition, as
    ``_unbuilt_note`` reads them."""
    return [
        (condition.name, _indexed_rows(arrays, number))
        for number, condition in enumerate(config.conditions)
    ]


def _measure_table(arrays, config, rows, measure, title, cell=_mean_cell):
    """One cell per row and condition: a share of successes
    (``CRITERIA_SHARES``) by ``_share_cell``, a failed run counted as no
    success; any other measure by ``cell`` over the runs that finished."""
    lines = []
    for label, columns in rows:
        cells = []
        for number, column in enumerate(columns):
            every = _indexed_rows(arrays, number)
            if column is None:
                cells.append("n/a")
            elif measure in CRITERIA_SHARES:
                cells.append(
                    _share_cell(arrays, every, column, measure, len(every))
                )
            else:
                ran = _ran(arrays, every, column)
                cells.append(cell(arrays[measure][ran, column], len(every)))
        lines.append([label] + cells)
    names = [condition.name for condition in config.conditions]
    return Table(
        title,
        ["criterion"] + names,
        lines,
        [CRITERIA_FAILURE_NOTE]
        + _unbuilt_note(arrays, _condition_groups(arrays, config)),
    )


def _share(arrays, rows, column):
    """The unique share of ``_share_cell`` as a number, NaN where no
    dataset counts."""
    counted = _share_rows(arrays, rows, column)
    if not len(counted):
        return np.nan
    failed = arrays["failed"][counted, column]
    unique = np.where(failed, 0.0, arrays["unique"][counted, column])
    return float(unique.mean())


def _without_w_note(config):
    """The note on the scores taken at every multiplier but never with W,
    for a table with a column of W."""
    if not (config.stability and config.priced_only):
        return []
    return [
        f"{', '.join(config.priced_only)}: taken at every multiplier but "
        "never with W, which experiment 1 does not define for it; a dash "
        "under W and no multiplier nearest to it."
    ]


def _curve_table(arrays, config, title):
    """The share against c, the share under W and the c nearest to it,
    for each score; then the share against c for each score taken at
    every multiplier but never with W."""
    columns = ["score", "condition"] + [
        f"c={multiplier:g}" for multiplier in config.multipliers
    ]
    if config.stability:
        columns += ["W λ=1", "c nearest W"]
    lines = []
    for score in config.scores + config.priced_only:
        for number, condition in enumerate(config.conditions):
            every = _indexed_rows(arrays, number)
            cells, shares = [score, condition.name], []
            for multiplier in config.multipliers:
                column = _price_column(config, score, multiplier)
                cells.append(
                    _share_cell(arrays, every, column, "unique", len(every))
                )
                shares.append(_share(arrays, every, column))
            if config.stability and score in config.priced_only:
                cells += ["—", "—"]
            elif config.stability:
                column = _column(config, stability_name(score))
                cells.append(
                    _share_cell(arrays, every, column, "unique", len(every))
                )
                cells.append(
                    _nearest(
                        config.multipliers,
                        np.array(shares),
                        _share(arrays, every, column),
                    )
                )
            lines.append(cells)
    return Table(
        title,
        columns,
        lines,
        [CRITERIA_FAILURE_NOTE]
        + _unbuilt_note(arrays, _condition_groups(arrays, config))
        + _without_w_note(config),
    )


def _pi_graph_exact(arrays):
    """Per row and criterion: the graph of the edges whose probability
    under pi is above 1/2 by more than a tie (``median_graph``) is the
    truth; NaN where pi is missing."""
    edges = arrays["edge_probabilities"]
    found = np.all(
        median_graph(edges) == arrays["true_mask"][:, None, :], axis=-1
    ).astype(float)
    found[np.isnan(edges).any(axis=-1)] = np.nan
    return found


def _calibration_of(arrays, every, column):
    """Brier / expected calibration error of the edge probabilities of
    pi against the true edges, pooled over the rows where the criterion
    ran, with their number when some did not."""
    ran = _ran(arrays, every, column)
    return _counted_calibration_cell(
        arrays["edge_probabilities"][ran, column],
        arrays["true_mask"][ran],
        len(every),
    )


CALIBRATION_NOTES = [
    "π(G) ∝ exp(-J(G)) over every DAG, exact. Brier: the mean squared "
    "difference between the probability of a candidate edge and whether "
    "the generating graph has it; calibration error: the expected "
    "calibration error over ten bins of equal width, weighted by their "
    "size. Both pool the candidate edges of every dataset on which the "
    "criterion ran, [k] their number when it is smaller than the datasets "
    "of the condition."
]


def _calibration_table(arrays, config, rows, title):
    lines = []
    for label, columns in rows:
        cells = []
        for number, column in enumerate(columns):
            every = _indexed_rows(arrays, number)
            cells.append(
                "n/a"
                if column is None
                else _calibration_of(arrays, every, column)
            )
        lines.append([label] + cells)
    names = [condition.name for condition in config.conditions]
    return Table(title, ["criterion"] + names, lines, CALIBRATION_NOTES)


def _calibration_curve(arrays, config, title):
    """Brier / calibration error of pi against c for each score and
    condition, and under W; then against c for each score taken at every
    multiplier but never with W."""
    columns = ["score", "condition"] + [
        f"c={multiplier:g}" for multiplier in config.multipliers
    ]
    if config.stability:
        columns.append("W λ=1")
    lines = []
    for score in config.scores + config.priced_only:
        criteria = [
            _price_column(config, score, multiplier)
            for multiplier in config.multipliers
        ]
        for number, condition in enumerate(config.conditions):
            every = _indexed_rows(arrays, number)
            cells = [
                _calibration_of(arrays, every, column) for column in criteria
            ]
            if config.stability and score in config.priced_only:
                cells.append("—")
            elif config.stability:
                column = _column(config, stability_name(score))
                cells.append(_calibration_of(arrays, every, column))
            lines.append([score, condition.name] + cells)
    return Table(
        title, columns, lines, CALIBRATION_NOTES + _without_w_note(config)
    )


def _nearest(multipliers, shares, target):
    """The multipliers whose share is nearest to ``target``, ties joined."""
    if not np.isfinite(target) or not np.isfinite(shares).any():
        return "n/a"
    distance = np.abs(shares - target)
    least = np.nanmin(distance)
    near = np.flatnonzero(distance <= least + NEAREST_TOLERANCE)
    return "/".join(f"{multipliers[number]:g}" for number in near)


def _mcnemar_table(arrays, config, star, title, tuned_on=None):
    """W against c = 2 and against c*, on the unique-minimiser outcome;
    ``tuned_on`` is the grid c* was chosen on."""
    count = len(config.conditions)
    lines, lost, refused = [], {}, {}
    for score in config.scores:
        stable = _column(config, stability_name(score))
        doubled = _price_column(config, score, DOUBLED)
        others = [(f"against {price_name(score, DOUBLED)}", [doubled] * count)]
        if star is not None:
            others.append(
                (
                    f"against {score} ×c*",
                    [
                        _price_column(
                            config,
                            score,
                            star[score, condition.hidden],
                            tuned_on,
                        )
                        for condition in config.conditions
                    ],
                )
            )
        for label, columns in others:
            row = f"{stability_name(score)} {label}"
            cells = []
            for number, other in enumerate(columns):
                every = _indexed_rows(arrays, number)
                name = config.conditions[number].name
                cell, lost[name], refused[row, name] = _unique_mcnemar(
                    arrays, ((every, stable), (every, other)), len(every)
                )
                cells.append(cell)
            lines.append([row] + cells)
    return Table(
        title,
        ["pair"] + [condition.name for condition in config.conditions],
        lines,
        [
            "a:b = datasets where only W is right : only the price is right.",
            CRITERIA_PAIRED_NOTE,
        ]
        + _left_out_note(lost, refused),
    )


def _signed_rank_cell(first, second, total, digits, lower=False):
    """ "mean / mean a:b (ranks x:y) p=... (exact)" of paired values: the
    pairs in which each side is ahead, higher (lower with ``lower``) and
    the sums of their ranks, which the test reads
    (``_signed_rank_cells``), the two-sided Wilcoxon signed-rank p-value
    and how it was found, and their number when it is smaller than
    ``total``; ``NO_PAIRS`` without a pair."""
    if not len(first):
        return NO_PAIRS
    first = np.asarray(first, dtype=float)
    second = np.asarray(second, dtype=float)
    counts, p = _signed_rank_cells(first - second, lower=lower)
    cell = (
        f"{_number(float(np.mean(first)), digits)} / "
        f"{_number(float(np.mean(second)), digits)} {counts} p={p}"
    )
    return cell if len(first) == total else f"{cell} [{len(first)}]"


def _regime_against_pooled(arrays, config, title):
    """The regime score with hidden targets against the pooled score with
    known targets on the same rows, both at c = 2, one column per pair of
    conditions: McNemar on the unique outcome, then the means of the
    random pick and of the Hamming distance with the Wilcoxon signed-rank
    test over the pairs where both finished, which count a tie by its
    members."""
    first = price_name("regime", DOUBLED)
    second = price_name("pooled", DOUBLED)
    hidden_column = _price_column(config, "regime", DOUBLED)
    known_column = _price_column(config, "pooled", DOUBLED)
    table = _hidden_against_known(
        arrays,
        config.conditions,
        [hidden_column, known_column],
        f"{first}, hidden targets, against {second}, known: unique "
        "minimiser = truth, McNemar",
        title,
    )
    # Per pair of conditions: the rows of each side, the pairs where both
    # criteria finished, and how many of them list fewer minimisers than
    # tie on one side or both.
    pairs, cut = [], {}
    for known, hidden in hidden_pairs(config.conditions):
        known_rows, hidden_rows = _paired_rows(arrays, (known, hidden))
        sides = ((hidden_rows, hidden_column), (known_rows, known_column))
        both, _, _ = _usable_pairs(arrays, sides)
        for rows, column in sides:
            both &= ~arrays["failed"][rows, column]
        pairs.append((hidden_rows[both], known_rows[both], len(known_rows)))
        listed = np.zeros(int(both.sum()), dtype=bool)
        for rows, column in sides:
            listed |= _cut(arrays, rows[both], column)
        name = (
            f"{config.conditions[known].name} / "
            f"{config.conditions[hidden].name}"
        )
        cut[name] = (int(listed.sum()), int(both.sum()))
    for measure, label, digits, lower in (
        ("random_pick", "random pick, mean", 3, False),
        ("hamming", f"Hamming distance {OVER_LISTED}, mean", 2, True),
    ):
        cells = [
            _signed_rank_cell(
                arrays[measure][hidden_rows, hidden_column],
                arrays[measure][known_rows, known_column],
                total,
                digits,
                lower,
            )
            for hidden_rows, known_rows, total in pairs
        ]
        table.rows.append(
            [f"{label}, {first} hidden / {second} known, Wilcoxon"] + cells
        )
    table.notes.append(
        "Random pick: 1 / the number of minimisers when the truth is among "
        "them, else 0, every minimiser counted. Wilcoxon: the means, a:b "
        "the pairs in which the regime score with hidden targets is ahead "
        "(a higher random pick, a smaller Hamming distance) : the pooled "
        "score with known targets is, equal pairs left out, and the "
        "two-sided signed-rank p-value, over the datasets where both "
        "criteria finished, [k] their number when it is smaller, n/a (no "
        "pairs) where there is none. The unique outcome counts a tie with the "
        "truth as a miss, so it favours a score that never ties exactly, as "
        "the regime score with its variance per regime, over one that ties "
        "exactly on graphs it cannot tell apart, as the pooled score, which "
        "is score-equivalent on the rows its nodes share; the random pick, "
        "which counts every minimiser, and the Hamming distance, a mean "
        f"{OVER_LISTED}, count a tie by its members."
    )
    table.notes += _cut_note(
        f"Pairs in which more minimisers tie than the {LISTED} listed under "
        "one criterion or both, so that the distance there is a mean over "
        f"the first {LISTED}",
        cut,
    )
    table.notes += [RANK_NOTE, RANK_SUMS_NOTE]
    return table


def _alpha_groups(config):
    """Conditions that differ only in alpha, so share SCMs and noise."""
    groups = {}
    for number, condition in enumerate(config.conditions):
        key = replace(design(condition), alpha=1.0)
        groups.setdefault(key, []).append(number)
    return [
        numbers
        for numbers in groups.values()
        if len({config.conditions[n].alpha for n in numbers}) > 1
    ]


def _same_choice_table(arrays, config, rows, title):
    """The share of SCMs on which the criterion chooses one graph under
    every alpha of a group of conditions that differ only in alpha: its
    minimiser is unique under each alpha and is the same graph. The first
    listed minimiser of a tie is an arbitrary one of them, so a tie is no
    such choice. A share of successes: a run that failed under any alpha
    is no success, and an SCM that could not be built, or whose design
    the scorer refused, under some alpha leaves the denominator."""
    groups = _alpha_groups(config)
    names = [
        " / ".join(config.conditions[n].name for n in numbers)
        for numbers in groups
    ]
    lines, tied, refused = [], [], {}
    for label, columns in rows:
        cells = []
        for numbers, name in zip(groups, names, strict=True):
            column = columns[numbers[0]]
            if column is None or any(columns[n] != column for n in numbers):
                cells.append("n/a")
                continue
            found = _paired_rows(arrays, numbers)
            usable, _, refused[label, name] = _usable_pairs(
                arrays, [(group_rows, column) for group_rows in found]
            )
            found = [group_rows[usable] for group_rows in found]
            failed = np.zeros(len(found[0]), dtype=bool)
            unique = np.ones_like(failed)
            for group_rows in found:
                failed |= arrays["failed"][group_rows, column]
                unique &= arrays["minimisers"][group_rows, column] == 1
            same = np.ones_like(failed)
            for group_rows in found[1:]:
                same &= np.all(
                    arrays["first"][group_rows, column]
                    == arrays["first"][found[0], column],
                    axis=1,
                )
            ties = int(np.sum(~failed & ~unique))
            if ties:
                tied.append(f"{label} in {name}: {ties} of {len(failed)}")
            cells.append(
                _success_cell(
                    ~failed & unique & same, failed, total=len(usable)
                )
            )
        lines.append([label] + cells)
    grouped = [
        (config.conditions[n].name, _indexed_rows(arrays, n))
        for numbers in groups
        for n in numbers
    ]
    return Table(
        title,
        ["criterion"] + names,
        lines,
        [
            "A share of successes over the SCMs of the group that were "
            "built and whose design the scorer accepts under every alpha, "
            "[n] their number when it is smaller: a success when the "
            "minimiser is unique under each alpha and is the same graph; a "
            "run that failed under any alpha is no success, [k failed] "
            "their number.",
            "SCMs on which the criterion finished under every alpha but "
            "tied minimisers under one of them, so no success: "
            + ("; ".join(tied) if tied else "none")
            + ".",
        ]
        + _left_out_note({}, refused, what="SCMs")
        + _unbuilt_note(arrays, grouped),
    )


def agreement(prices, criteria):
    """Experiment 4 against experiment 1, both as (arrays, record,
    config): on every condition of the same design and every criterion of
    the same options, rows (``Criterion.shift``) and added price, the
    datasets must be the same, the flags ``failed`` and ``skipped`` the
    same one by one, and the flags ``among`` and ``minimisers`` identical
    where the criterion ran in both. Any difference raises with the
    criterion, the condition and the dataset; the table counts, per
    criterion and condition, the datasets whose flags were compared."""
    found, _, config = prices
    earlier, _, earlier_config = criteria
    if (config.seed, config.family) != (
        earlier_config.seed,
        earlier_config.family,
    ):
        raise ValueError("Experiments 1 and 4 hold datasets of other seeds")

    # The loss of a criterion on one dataset. The regime score and the
    # same score on rows centred by regime share their options and differ
    # in their rows alone.
    def loss(criterion):
        return criterion.options, criterion.shift, added_price(criterion)

    keys = {}
    for column, criterion in enumerate(earlier_config.criteria):
        if criterion.sparsity == FITTED:
            continue
        if loss(criterion) in keys:
            other = earlier_config.criteria[keys[loss(criterion)]]
            raise ValueError(
                f"{other.name} and {criterion.name} of experiment 1 have "
                "the same loss"
            )
        keys[loss(criterion)] = column
    shared = [
        (keys[loss(criterion)], column, criterion)
        for column, criterion in enumerate(config.criteria)
        if loss(criterion) in keys
    ]
    # Experiment 1 holds each score plain, with W and with the price of
    # an edge doubled: c = 1 and c = 2 here. A criterion at c = 1 or 2
    # without its counterpart there goes unchecked, so the note names it.
    unmatched = [
        criterion.name
        for criterion in config.criteria
        if added_price(criterion) in (0.0, 1.0) and loss(criterion) not in keys
    ]
    # Rows are keyed by the column of experiment 4, one per criterion and
    # so per multiplier, and labelled by its name, which must differ.
    _names(config)
    names, cells, grouped = [], {}, []
    for number, condition in enumerate(earlier_config.conditions):
        matches = [
            other
            for other, candidate in enumerate(config.conditions)
            if design(candidate) == design(condition)
        ]
        if not matches:
            continue
        (other,) = matches
        mine = _indexed_rows(found, other)
        theirs = _indexed_rows(earlier, number)
        if not np.array_equal(found["index"][mine], earlier["index"][theirs]):
            raise ValueError(
                f"{condition.name}: the parts hold other datasets"
            )
        if not np.array_equal(
            found["digest"][mine], earlier["digest"][theirs]
        ):
            raise ValueError(f"{condition.name}: the datasets differ")
        names.append(condition.name)
        grouped.append((condition.name, mine))
        for column, mine_column, criterion in shared:
            cells.setdefault(mine_column, (criterion.name, []))[1].append(
                _agree(
                    (found, mine, mine_column),
                    (earlier, theirs, column),
                    f"{criterion.name}, {condition.name}",
                )
            )
    if not names or not shared:
        raise ValueError("Experiments 1 and 4 share no condition or criterion")
    return Table(
        f"E4 against E1 on {_nodes(config)} nodes: the same runs failed or "
        "were refused, and the flags among and minimisers are identical "
        "where both ran",
        ["criterion"] + names,
        [[name] + row for name, row in cells.values()],
        [
            "Each cell: the datasets on which the criterion ran in both "
            "experiments, whose flags among and minimisers were compared; "
            "[k failed] and [k refused] count the datasets on which it "
            "failed, or its scorer refused the design, in both. The flags "
            "failed and refused are compared one by one, so a run that "
            "failed in one experiment and was refused in the other is a "
            "difference; any difference is an error.",
            "Criteria of experiment 4 at c = 1 or c = 2 without a "
            "counterpart in experiment 1, so not compared: "
            + ("; ".join(unmatched) if unmatched else "none")
            + ".",
        ]
        + _unbuilt_note(found, grouped),
    )


def _agree(mine, theirs, label):
    """The cell of ``agreement`` for one criterion on one condition, from
    (arrays, rows, column) of experiment 4 and of experiment 1 with the
    rows matched by dataset; an error naming ``label`` and the dataset at
    the first difference."""

    def state(arrays, row, column):
        flags = [
            word
            for word, name in (("failed", "failed"), ("refused", "skipped"))
            if arrays[name][row, column]
        ]
        return " and ".join(flags) or "ran"

    (found, rows, column), (earlier, other_rows, other) = mine, theirs
    differ = np.zeros(len(rows), dtype=bool)
    for name in ("failed", "skipped"):
        differ |= found[name][rows, column] != earlier[name][other_rows, other]
    if differ.any():
        first = np.flatnonzero(differ)[0]
        raise ValueError(
            f"{label}, dataset {found['index'][rows[first]]}: "
            f"{state(found, rows[first], column)} in experiment 4, "
            f"{state(earlier, other_rows[first], other)} in experiment 1"
        )
    failed = found["failed"][rows, column]
    refused = found["skipped"][rows, column]
    ran = ~failed & ~refused
    for name in ("among", "minimisers"):
        here = found[name][rows[ran], column].astype(float)
        there = earlier[name][other_rows[ran], other].astype(float)
        if not np.array_equal(here, there):
            index = found["index"][rows[ran]][np.flatnonzero(here != there)[0]]
            raise ValueError(
                f"{label}, dataset {index}: {name} differs from experiment 1"
            )
    # A dataset that could not be built is flagged failed for every
    # criterion in both experiments; the note of the table counts it.
    built = found["digest"][rows] != ""
    marks = [
        f"{int(count)} {word}"
        for count, word in (
            ((failed & built).sum(), "failed"),
            ((refused & built).sum(), "refused"),
        )
        if count
    ]
    cell = str(int(ran.sum()))
    return f"{cell} [{', '.join(marks)}]" if marks else cell


def prices_tables(tuning, evaluation, criteria=None):
    """Every table of experiment 4. ``tuning`` and ``evaluation`` map part
    names to (arrays, record, config); ``criteria`` is the part of
    experiment 1, when it is loaded, for ``agreement``."""
    tables, chosen, grids = [], {}, {}
    for part, (arrays, _, config) in tuning.items():
        summary = tuning_summary(arrays, config)
        found = chosen[_nodes(config)] = _chosen(summary, part)
        grids[_nodes(config)] = tuple(config.multipliers)
        tables.append(_tuning_table(part, summary, found, arrays, config))
    compared = False
    for part, (stored, record, config) in evaluation.items():
        nodes = _nodes(config)
        arrays = expanded(stored)
        star = chosen.get(nodes)
        rows = _selected(config, star, grids.get(nodes))
        head = f"E4, {nodes} nodes"
        tables.append(
            _measure_table(
                arrays,
                config,
                rows,
                "unique",
                f"{head}: the truth is the unique minimiser",
            )
        )
        tables += [
            _measure_table(arrays, config, rows, measure, f"{head}: {title}")
            for measure, title in (
                (
                    "random_pick",
                    "chance that a minimiser drawn at random is the truth "
                    "(1 / number of minimisers when the truth is among "
                    "them, else 0), mean",
                ),
                ("among", "the truth is among the minimisers (ties count)"),
            )
        ]
        tables.append(
            _measure_table(
                arrays,
                config,
                rows,
                "minimisers",
                f"{head}: number of tied minimisers, mean",
                cell=partial(_mean_cell, digits=2),
            )
        )
        tables.append(
            _curve_table(
                arrays,
                config,
                f"{head}: the truth is the unique minimiser against the "
                "multiplier c of the price of an edge",
            )
        )
        arrays["pi_graph_exact"] = _pi_graph_exact(arrays)
        median = _measure_table(
            arrays,
            config,
            rows,
            "pi_graph_exact",
            f"{head}: the graph of the edges with probability above 1/2 + "
            f"{TIE_TEXT} under π is the generating graph",
        )
        median.notes.append(MEDIAN_NOTE)
        tables += [
            _measure_table(
                arrays,
                config,
                rows,
                "truth_probability",
                f"{head}: π of the generating graph, mean",
                cell=partial(_mean_cell, digits=4),
            ),
            median,
            _calibration_table(
                arrays,
                config,
                rows,
                f"{head}: Brier score / expected calibration error of the "
                "edge probabilities of π against the generating graph",
            ),
            _calibration_curve(
                arrays,
                config,
                f"{head}: Brier score / expected calibration error of the "
                "edge probabilities of π against the multiplier c",
            ),
        ]
        if config.stability:
            tables.append(
                _mcnemar_table(
                    arrays,
                    config,
                    star,
                    f"{head}: McNemar of W against the price "
                    "(unique minimiser = truth)",
                    grids.get(nodes),
                )
            )
        # The rows above need c = 2 in the grid already, and
        # _regime_against_pooled finds its columns by that number.
        priced = set(config.scores + config.priced_only)
        if {"regime", "pooled"} <= priced and hidden_pairs(config.conditions):
            tables.append(
                _regime_against_pooled(
                    arrays,
                    config,
                    f"{head}: the regime score with hidden targets against "
                    "the pooled score with known targets on the same rows, "
                    "both at c = 2",
                )
            )
        tables.append(
            _measure_table(
                arrays,
                config,
                rows,
                "parameter_error",
                f"{head}: root mean square error of the fitted coefficients "
                "of the first minimiser, mean",
            )
        )
        tables.append(
            _measure_table(
                arrays,
                config,
                rows,
                "condition_number",
                f"{head}: largest condition number of the Gram matrix of "
                "the parents on regime 0, first minimiser, median",
                cell=_median_cell,
            )
        )
        if _alpha_groups(config):
            tables.append(
                _same_choice_table(
                    arrays,
                    config,
                    rows,
                    f"{head}: share of SCMs whose minimiser is unique and "
                    "the same graph under every alpha",
                )
            )
        if criteria is not None and nodes == _nodes(criteria[2]):
            tables.append(agreement((stored, record, config), criteria))
            compared = True
    if evaluation and not compared:
        tables.append(
            Table(
                "E4 against E1 on five nodes: not checked",
                ["reason"],
                [
                    [
                        "the part of experiment 1 or of experiment 4 on five "
                        "nodes is not loaded"
                    ]
                ],
            )
        )
    for part, (_, record, _) in {**tuning, **evaluation}.items():
        tables.append(
            _failure_table(
                record, "failures", f"E4 {part}: failures (variant, cause)"
            )
        )
        tables.append(
            _failure_table(
                record,
                "refusals",
                f"E4 {part}: skipped, the scorer refuses the design "
                "(variant, reason)",
            )
        )
    return tables
