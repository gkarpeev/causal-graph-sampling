"""Tables of the experiment on the laboratory 4 equations.

They are computed from the stored arrays only. No module that computes
results imports this one (a test checks it), so a table can change
without a rerun.

Missing values follow the tables of family III. A sample has an exact
reference for a criterion when it was rebuilt and its graphs were
enumerated; a sample without one is out of every row alike, and the note
of the table counts it. A share of successes (a minimiser reached, the
truth chosen) is over the samples with a reference on which the row was
run: a failed run counts as no success, [k failed] counts such runs, and
[n] gives the samples when the budget refused the method on some of
them. Other cells are over the runs that finished, [k] their number when
it is smaller. McNemar pairs, by base sample (``base_wins``), every
sample with a reference on which both rows were run, a failed run a
wrong answer. "n/a" marks a cell with no sample, "—" one to which the
measure does not apply, and every failure is listed with its cause.

Rows: "exact minimiser" is the enumeration, then the methods. The stored
laboratory 3 draws sampled the J of the build only, and they hold only
what that sampler kept of its chains; they are compared with the new
samplers of the same distribution, exp(-J), in tables of their own, where
both sides are judged on states retained the same way
(``experiment_equations.retained``).
"""

import numpy as np

from eqgraph.config import DEFAULT_CONFIG as LAB4
from eqgraph.library import EDGES

from .experiment_criteria import fitted_weight
from .experiment_equations import (
    CANDIDATES,
    DOUBLED,
    EXACT_MEASURES,
    KINDS,
    MEASURES,
    NO_TERM,
    RULES,
    SAMPLING_KINDS,
    STABILITY,
    STORED_DRAWS,
    budget,
    compared_with_draws,
    row_names,
)
from .experiment_metrics import mcnemar, tied
from .experiment_tables import (
    NO_PAIRS,
    RANK_NOTE,
    RANK_SUMS_NOTE,
    TIE_TEXT,
    Table,
    _calibration_cell,
    _failed_mark,
    _failure_table,
    _mean_cell,
    _number,
    _p_value,
    _signed_rank_cells,
    _success_cell,
    reliability_table,
)

EXACT = "exact minimiser"
REFERENCE = "MH uniform"
FAILURE_NOTE = (
    "A share of successes is over the samples with an exact reference on "
    "which the row was run, a failed run counted as no success: [n] is "
    "their number when the budget refused the method on some samples of "
    "the column, [k failed] the failed runs among them. Other cells are "
    "over the runs that finished, [k] their number when it is smaller "
    "than the samples of the column with an exact reference."
)
PAIRED_NOTE = (
    "Paired by base sample, the unit of every paired test here: the copies "
    "of a base at its levels share the simulated fields, so they are not "
    "independent. A base counts for a variant when the variant recovers "
    "the truth on more of its copies than the other does, as a tie when on "
    "as many; a:b counts bases. McNemar pairs every sample with a reference "
    "on which both rows were run, a failed run counted as a wrong answer: "
    "[a / b failed] counts the failed runs of each side, [n] the base "
    "samples paired when fewer than the column holds. Numbers are paired "
    "as their means over the copies of a base. Base samples of one group "
    "still share data. McNemar's p-values are exact two-sided; no p-value "
    "is corrected for the number of comparisons."
)
RETAINED_NOTE = (
    "Both sides on the states that the laboratory 3 sampler of the build "
    f"kept of its chains: of a chain of n steps, every {LAB4.thin}th state "
    f"after the first n·{LAB4.burn_in}/{LAB4.steps} (the stored chains ran "
    f"{LAB4.steps} steps), the rule 'lowest loss' also among those states "
    "alone. The rows are the samplers of exp(−J), the distribution the "
    "stored chains sampled, at temperature 1; a chain at another "
    "temperature T samples exp(−J/T) and is left out. The rows retain "
    "different numbers of states, whose means the table of the total "
    "variation prints: chains of other lengths and numbers, and population "
    "MH retains the state of each member at every step of the population. "
    "The other tables judge the new chains on all their states after the "
    "start (lowest loss) and on the states after the burn-in (the other "
    "rules), and leave the stored draws out."
)


def _everything(arrays):
    return np.arange(len(arrays["row"]))


def _bases(arrays, members):
    """The base sample of each sample of ``members``, as a number from 0
    in order of first appearance: a base is one (model, base) pair."""
    keys = list(
        zip(
            np.asarray(arrays["model"])[members].tolist(),
            np.asarray(arrays["base"])[members].tolist(),
            strict=True,
        )
    )
    numbers = {}
    return np.array(
        [numbers.setdefault(key, len(numbers)) for key in keys], dtype=int
    )


def base_wins(arrays, members, first, second):
    """Paired outcomes per base sample: ``first`` and ``second`` say
    whether each variant recovers the truth on each sample of
    ``members``. A base is a win of a variant when the variant recovers
    the truth on more of the base's copies than the other variant does;
    (wins of the first, wins of the second), one entry per base, which
    ``mcnemar`` takes as its pairs."""
    bases = _bases(arrays, members)
    count = int(bases.max()) + 1 if len(bases) else 0
    one = np.bincount(bases, np.asarray(first, dtype=float), count)
    two = np.bincount(bases, np.asarray(second, dtype=float), count)
    return one > two, two > one


def base_means(arrays, members, values):
    """The mean of ``values`` over the copies of each base sample."""
    bases = _bases(arrays, members)
    count = int(bases.max()) + 1 if len(bases) else 0
    sums = np.bincount(bases, np.asarray(values, dtype=float), count)
    return sums / np.bincount(bases, minlength=count)


def base_count(arrays, members):
    """How many base samples ``members`` hold."""
    return len(set(_bases(arrays, members).tolist()))


def bases_note(arrays, groups):
    """The number of base samples of every column, for the note of a
    table of paired tests."""
    return "Base samples per column: " + ", ".join(
        f"{name} {base_count(arrays, members)}" for name, members in groups
    )


def base_mcnemar_cell(arrays, members, first, second, failed, total):
    """McNemar by base sample on the samples ``members``: ``first`` and
    ``second`` say whether each side recovers the truth there, and a
    failed run, ``failed`` = (failed runs of the first side, of the
    second), is a wrong answer whatever it holds. "a:b p=..." in the
    notation of family III: [n] the base samples paired when fewer than
    ``total``, the base samples of the column, [a / b failed] the failed
    runs of each side."""
    if not len(members):
        return NO_PAIRS
    one, two = (np.asarray(found, dtype=bool) for found in failed)
    wins = base_wins(
        arrays,
        members,
        np.asarray(first, dtype=bool) & ~one,
        np.asarray(second, dtype=bool) & ~two,
    )
    test = mcnemar(*wins)
    cell = f"{test.first_only}:{test.second_only} p={_p_value(test.p_value)}"
    if len(wins[0]) < total:
        cell += f" [{len(wins[0])}]"
    if one.any() or two.any():
        cell += f" [{int(one.sum())} / {int(two.sum())} failed]"
    return cell


def kind_groups(arrays):
    every = _everything(arrays)
    groups = [(kind, every[arrays["kind"] == kind]) for kind in KINDS]
    return groups + [("all", every)]


def level_groups(arrays):
    every = _everything(arrays)
    groups = []
    for level in sorted(set(arrays["level"].tolist())):
        members = every[arrays["level"] == level]
        alpha = arrays["alpha"][members[0]]
        groups.append((f"level {level}, α={alpha:g}", members))
    return groups


def edge_groups(arrays, config):
    every = _everything(arrays)
    edges = arrays["available"].sum(axis=1)
    return [
        (f"{count} edges, B={budget(count, config)}", every[edges == count])
        for count in sorted(set(edges.tolist()))
    ]


# Which samples a cell counts.


def _valid(arrays, criterion, members):
    """Samples of ``members`` with an exact reference for the criterion:
    rebuilt, and every graph enumerated."""
    return members[np.isfinite(arrays["exact"][members, criterion, 0])]


def _assigned(arrays, criterion, column, members):
    """Samples of ``members`` with a reference on which the row was run:
    the budget did not refuse the method there, and the row exists under
    the criterion (the stored draws sampled the J of the build only)."""
    valid = _valid(arrays, criterion, members)
    return valid[~arrays["skipped"][valid, criterion, column]]


def _ran(arrays, criterion, column, members):
    """Samples of ``members`` with a reference on which the row was run
    to the end."""
    assigned = _assigned(arrays, criterion, column, members)
    return assigned[~arrays["failed"][assigned, criterion, column]]


def _failed(arrays, criterion, column, members):
    return arrays["failed"][members, criterion, column]


def _lost_note(arrays, criterion, groups, name=None):
    """The note on the samples of each group without an exact reference
    for the criterion, which every row leaves out alike; ``name`` names
    the criterion where a table reads two."""
    lost = []
    for group, members in groups:
        valid = len(_valid(arrays, criterion, members))
        if valid < len(members):
            lost.append(f"{group} {len(members) - valid} of {len(members)}")
    if not lost:
        return []
    which = "for this criterion" if name is None else f"with the {name}"
    return [
        f"Samples without an exact reference {which} (the sample could not "
        "be rebuilt or its enumeration failed), left out of every row: "
        f"{', '.join(lost)}."
    ]


# Cells by the rule of ``FAILURE_NOTE``.


def _checked(values, failed):
    """``values`` as numbers; an error where a run that finished has no
    value, which would otherwise count as a miss unseen."""
    values = np.asarray(values, dtype=float)
    if np.isnan(values[~failed]).any():
        raise ValueError("A value of a variant that ran is missing")
    return values


def _share(values, failed, total, digits=3):
    """A share of successes over the samples of ``values``, one value per
    sample on which the row was run, a failed run counted as no success;
    [n] their number when it is smaller than ``total``, the samples of
    the column with a reference, and [k failed]."""
    values = _checked(values, failed)
    return _success_cell(
        np.where(failed, np.nan, values), failed, digits, total
    )


def _shares(columns, failed, total, digits=3):
    """Shares of successes over the same samples joined by " / ", each by
    the rule of ``_share``, the marks once."""
    if not len(failed):
        return "n/a"
    texts = [
        _number(float(np.mean(np.where(failed, 0.0, values))), digits)
        for values in (_checked(column, failed) for column in columns)
    ]
    text = " / ".join(texts)
    if len(failed) < total:
        text += f" [{len(failed)}]"
    return _failed_mark(text, failed)


def _means(columns, total, digits):
    """Means over the same finished runs joined by " / ", each by
    ``_mean_cell``, with their number when it is smaller than
    ``total``."""
    count = len(columns[0])
    if not count:
        return "n/a"
    text = " / ".join(
        _mean_cell(values, count, places)
        for values, places in zip(columns, digits, strict=True)
    )
    return text if count == total else f"{text} [{count}]"


def _success(values, failed):
    """Whether the row recovered the truth on each sample: a failed run
    never did."""
    return (_checked(values, failed) == 1) & ~failed


def _tied_runs(arrays, criteria, rows, ties):
    """The runs of each row (name, column) under ``criteria`` that ended
    with more than one graph at their lowest J, among the runs that
    finished on a sample with a reference; ``ties(criterion, column,
    ran)`` gives the count of each run. "none" when no run did."""
    counts = []
    for name, column in rows:
        many = runs = 0
        for criterion in criteria:
            ran = _ran(arrays, criterion, column, _everything(arrays))
            found = _checked(ties(criterion, column, ran), _no_failures(ran))
            many += int(np.sum(found > 1))
            runs += len(ran)
        if many:
            counts.append(f"{name} {many} of {runs}")
    return ", ".join(counts) if counts else "none"


# How the final choice is made (``experiment_equations.method_values``) and
# its strict rule.
CHOICE_RULE = (
    "The final choice is the graph of the lowest computed J among the "
    "first B evaluated: of equal numbers the first evaluated, of two J "
    f"tied only up to rounding (within {TIE_TEXT} times the larger of 1 "
    "and |J|) the smaller number, whichever came first; its distances are "
    "those of that graph. It counts as the truth only when no other of "
    "those graphs ties its J within that tolerance, since which of tied "
    "graphs has the smaller number is an accident of rounding."
)
LOWEST_RULE = (
    "The rule 'lowest loss' picks the truth only when no other state it "
    "reads ties its J."
)


def _choice_tie_note(arrays, config, criteria):
    """The rule of the final choice and the runs it touched."""

    def ties(criterion, column, ran):
        return _measure(arrays, criterion, column, "chosen_ties", ran)

    return (
        f"{CHOICE_RULE} Runs with more than one graph at the lowest J: "
        f"{_tied_runs(arrays, criteria, _methods(config), ties)}."
    )


def _lowest_tie_note(arrays, criterion, rows, name):
    """The strict rule of 'lowest loss' and the runs of ``rows`` it
    touched, from the counts ``name``."""

    def ties(criterion, column, ran):
        return arrays[name][ran, criterion, column]

    return (
        f"{LOWEST_RULE} Runs with more than one state at the lowest J: "
        f"{_tied_runs(arrays, [criterion], rows, ties)}."
    )


def _paired_tie_note(rule, thing, sides, rows):
    """``rule``, then the runs that ended with more than one ``thing``
    (graph, state) at their lowest J, counted, unlike ``_tied_runs``, on
    the samples paired in each row of a paired table alone: ``rows`` holds
    (name, [(counts, failed) of each side named in ``sides``]), both over
    the samples paired in that row. "name a of n / b of m" in the order
    of the sides, n and m the runs of each side that finished there; a
    row where no run ended so is left out, "none" when every row is."""
    found = []
    for name, sides_of_row in rows:
        tied, ran = [], []
        for counts, failed in sides_of_row:
            failed = np.asarray(failed, dtype=bool)
            values = _checked(counts, failed)[~failed]
            tied.append(int(np.sum(values > 1)))
            ran.append(len(values))
        if any(tied):
            found.append(
                f"{name} "
                + " / ".join(f"{a} of {n}" for a, n in zip(tied, ran))
            )
    return (
        f"{rule} Runs with more than one {thing} at the lowest J, on the "
        f"samples paired in each row ({sides}): "
        f"{', '.join(found) if found else 'none'}."
    )


def _measure(arrays, criterion, column, name, members):
    return arrays["measures"][members, criterion, column, MEASURES.index(name)]


def _exact(arrays, criterion, name, members):
    return arrays["exact"][members, criterion, EXACT_MEASURES.index(name)]


def _hit_values(arrays, criterion, column, members):
    """1 where a minimiser of J was evaluated within the budget, 0 where
    it was not, NaN where nothing was stored."""
    found = _measure(arrays, criterion, column, "hit_evaluations", members)
    within = found <= arrays["budget"][members]
    return np.where(np.isnan(found), np.nan, within)


def _pooled(probabilities, arrays, members):
    """Probabilities of the available edges of the samples and whether
    each edge is in the truth, pooled."""
    available = arrays["available"][members]
    return probabilities[available], arrays["truth"][members][available]


def _pooled_cell(probabilities, arrays, members, total):
    """Brier / ECE of the edge probabilities of the samples ``members``
    (one row each) pooled, with their number when it is smaller than
    ``total``."""
    cell = _calibration_cell(*_pooled(probabilities, arrays, members))
    if 0 < len(members) < total:
        cell += f" [{len(members)}]"
    return cell


def _sampling(arrays, config, criterion):
    """The sampling methods, whose states are samples, that the budget
    admitted on some sample with a reference; the stored draws are
    compared with them apart (``_comparison_rows``)."""
    names = row_names(config)
    # A sample without a reference was never offered to a method, so its
    # flags say nothing of the budget.
    valid = _valid(arrays, criterion, _everything(arrays))
    return [
        (method.name, names.index(method.name))
        for method in config.methods
        if method.kind in SAMPLING_KINDS
        and not arrays["skipped"][
            valid, criterion, names.index(method.name)
        ].all()
    ]


def _comparison_rows(arrays, config, criterion):
    """The rows compared with the stored draws, the samplers of the same
    distribution (``compared_with_draws``) and the stored draws last; none
    under a criterion other than the J of the build, the only one the
    stored chains sampled."""
    if not config.criteria[criterion].of_build:
        return []
    compared = {
        method.name for method in config.methods if compared_with_draws(method)
    }
    stored = row_names(config).index(STORED_DRAWS)
    return [
        (name, column)
        for name, column in _sampling(arrays, config, criterion)
        if name in compared
    ] + [(STORED_DRAWS, stored)]


def _methods(config):
    return [(method.name, n) for n, method in enumerate(config.methods)]


def _cells(groups, cell):
    return [cell(members) for _, members in groups]


def exact_table(arrays, criterion, groups, title):
    """The truth in the enumeration, one row per measure, over the
    samples with an exact reference."""

    def mean(name, digits=3):
        def cell(members):
            valid = _valid(arrays, criterion, members)
            values = _exact(arrays, criterion, name, valid)
            return _mean_cell(values, len(valid), digits)

        return cell

    def rank_spread(members):
        ranks = _exact(
            arrays, criterion, "truth_rank", _valid(arrays, criterion, members)
        )
        if not len(ranks):
            return "n/a"
        return f"{np.median(ranks):.0f} / {ranks.max():.0f}"

    def calibrated(members):
        valid = _valid(arrays, criterion, members)
        return _calibration_cell(
            *_pooled(
                arrays["exact_marginals"][valid, criterion], arrays, valid
            )
        )

    rows = [
        ("the truth is the unique minimiser of J", mean("unique")),
        ("the truth is among the minimisers", mean("among")),
        ("tied minimisers, mean", mean("minimisers", 2)),
        ("rank of the truth, mean", mean("truth_rank", 2)),
        ("rank of the truth, median / largest", rank_spread),
        ("π of the truth, mean", mean("truth_probability")),
        ("Hamming distance of the minimiser to the truth", mean("hamming", 2)),
        ("exact edge marginals: Brier / ECE", calibrated),
    ]
    return Table(
        title,
        ["measure"] + [name for name, _ in groups],
        [[label] + _cells(groups, cell) for label, cell in rows],
        [
            "The rank counts the graphs of lower J than the truth, plus "
            "one. ECE: expected calibration error over ten bins."
        ]
        + _lost_note(arrays, criterion, groups),
    )


def hit_table(arrays, config, criterion, groups, title):
    rows = []
    for name, column in _methods(config):
        cells = []
        for _, members in groups:
            assigned = _assigned(arrays, criterion, column, members)
            cells.append(
                _share(
                    _hit_values(arrays, criterion, column, assigned),
                    _failed(arrays, criterion, column, assigned),
                    len(_valid(arrays, criterion, members)),
                )
            )
        rows.append([name] + cells)
    return Table(
        title,
        ["method"] + [name for name, _ in groups],
        rows,
        [FAILURE_NOTE] + _lost_note(arrays, criterion, groups),
    )


def speed_table(arrays, config, criterion, groups, title):
    """Median evaluations to the first hit as a share of the budget over
    the runs that finished, with the Wilcoxon test against MH uniform on
    the samples where both ran, paired by base sample (``_speed_test``)."""
    reference = row_names(config).index(REFERENCE)
    valid = [(name, _valid(arrays, criterion, m)) for name, m in groups]
    rows = []
    for name, column in _methods(config):
        cells = []
        for _, members in valid:
            ran = _ran(arrays, criterion, column, members)
            if not len(ran):
                cells.append("n/a")
                continue
            median = float(np.median(_speed(arrays, criterion, column, ran)))
            text = ">1" if median > 1 else f"{median:.3f}"
            if len(ran) < len(members):
                text += f" [{len(ran)}]"
            if column != reference:
                both = _ran(arrays, criterion, reference, ran)
                test = _speed_test(
                    arrays, criterion, column, reference, both, members
                )
                text += f" [{test}]"
            cells.append(text)
        rows.append([name] + cells)
    return Table(
        title,
        ["method"] + [name for name, _ in groups],
        rows,
        [
            "Evaluations up to the first minimiser of J divided by the "
            "budget B; a run without a hit counts as (B + 1) / B, and "
            "'>1', a median above 1, means that at least half of the runs "
            "had none. In brackets the Wilcoxon signed-rank test against MH "
            "uniform on the means over the copies of each base sample, on "
            "the samples where both ran: a:b, the bases where the row needed "
            "fewer evaluations : where MH uniform did, with the sums of "
            "their ranks (ranks x:y); the p-value; then the bases ranked, "
            "those whose two means differ (a + b: the test drops equal "
            "ones), and the bases matched, where both rows ran, 'of m' when "
            "fewer than the m of the column with an exact reference.",
            RANK_NOTE,
            RANK_SUMS_NOTE,
            PAIRED_NOTE,
            FAILURE_NOTE,
            bases_note(arrays, valid),
        ]
        + _lost_note(arrays, criterion, groups),
    )


def _speed(arrays, criterion, column, members):
    found = _measure(arrays, criterion, column, "hit_evaluations", members)
    return found / arrays["budget"][members]


def _speed_test(arrays, criterion, column, reference, both, members):
    """The signed-rank test of the row against ``reference`` on the means
    of their speeds over the copies of each base sample, the samples
    ``both`` being those where both rows finished: "a:b (ranks x:y),
    p=..., bases: r ranked, k matched [of m]". a:b counts the bases where
    the row needed fewer evaluations : where the reference did, x:y the
    sums of their ranks (``_signed_rank_cells``); r = a + b are the bases
    the test ranks, the matched bases whose means differ, k the matched
    bases, and m those of the column when k is smaller. "p=n/a (no
    pairs)" without a matched base."""
    if not len(both):
        return f"p={NO_PAIRS}"
    row, other = (
        base_means(arrays, both, _speed(arrays, criterion, number, both))
        for number in (column, reference)
    )
    counts, p = _signed_rank_cells(row - other, lower=True)
    ranked = int(np.count_nonzero(row != other))
    matched, total = base_count(arrays, both), base_count(arrays, members)
    bases = f"bases: {ranked} ranked, {matched} matched"
    if matched < total:
        bases += f" of {total}"
    return f"{counts}, p={p}, {bases}"


def choice_table(arrays, config, criterion, groups, measure, title, digits=3):
    """The final choice of each method (the graph of the lowest computed J
    among the first B graphs it evaluated, ``_choice_tie_note``) against
    the truth; the enumeration first."""
    exact_measure = {"exact": "unique", "hamming": "hamming"}[measure]
    rows = [[EXACT]]
    for _, members in groups:
        valid = _valid(arrays, criterion, members)
        rows[0].append(
            _mean_cell(
                _exact(arrays, criterion, exact_measure, valid),
                len(valid),
                digits,
            )
        )
    for name, column in _methods(config):
        cells = []
        for _, members in groups:
            total = len(_valid(arrays, criterion, members))
            if measure == "exact":
                assigned = _assigned(arrays, criterion, column, members)
                cells.append(
                    _share(
                        _measure(arrays, criterion, column, measure, assigned),
                        _failed(arrays, criterion, column, assigned),
                        total,
                        digits,
                    )
                )
            else:
                ran = _ran(arrays, criterion, column, members)
                cells.append(
                    _mean_cell(
                        _measure(arrays, criterion, column, measure, ran),
                        total,
                        digits,
                    )
                )
        rows.append([name] + cells)
    return Table(
        title,
        ["method"] + [name for name, _ in groups],
        rows,
        [_choice_tie_note(arrays, config, [criterion]), FAILURE_NOTE]
        + _lost_note(arrays, criterion, groups),
    )


def calibration_table(arrays, config, criterion, groups, title):
    """Edge frequencies of the sampled states against the true edges."""
    rows = [[f"{EXACT}: exact π"]]
    for _, members in groups:
        valid = _valid(arrays, criterion, members)
        rows[0].append(
            _calibration_cell(
                *_pooled(
                    arrays["exact_marginals"][valid, criterion], arrays, valid
                )
            )
        )
    for name, column in _sampling(arrays, config, criterion):
        cells = []
        for _, members in groups:
            ran = _ran(arrays, criterion, column, members)
            cells.append(
                _pooled_cell(
                    arrays["sample_edges"][ran, criterion, column],
                    arrays,
                    ran,
                    len(_valid(arrays, criterion, members)),
                )
            )
        rows.append([name] + cells)
    return Table(
        title,
        ["row"] + [name for name, _ in groups],
        rows,
        [
            "Brier score / expected calibration error over ten bins.",
            FAILURE_NOTE,
        ]
        + _lost_note(arrays, criterion, groups),
    )


def reliability(arrays, config, criterion, title):
    """The edge probabilities of every row pooled over its samples, with
    a note of how many samples each row pools: the bins count edges, which
    do not show that a row lost samples, and a row with none is left out
    of the table."""
    every = _everything(arrays)
    valid = _valid(arrays, criterion, every)
    labelled = [
        (
            f"{EXACT}: exact π",
            *_pooled(
                arrays["exact_marginals"][valid, criterion], arrays, valid
            ),
        )
    ]
    counts = [f"{EXACT} {len(valid)}"]
    for name, column in _sampling(arrays, config, criterion):
        ran = _ran(arrays, criterion, column, every)
        labelled.append(
            (
                name,
                *_pooled(
                    arrays["sample_edges"][ran, criterion, column], arrays, ran
                ),
            )
        )
        counts.append(f"{name} {len(ran)}")
    table = reliability_table(title, labelled)
    table.notes += [
        f"Samples pooled in each row, of {len(every)}: "
        + ", ".join(counts)
        + ". The exact row pools the samples with an exact reference, a "
        "sampler those of them on which it ran to the end; a row with no "
        "sample is not shown.",
    ] + _lost_note(arrays, criterion, [("all", every)])
    return table


def _rule_rows(arrays, criterion, rows, names):
    """A row per (row, kind of sample), a cell per rule: the shares of the
    samples where the rule picks a minimiser of J / the truth, from the
    arrays ``names`` = (minimiser, truth)."""
    found = []
    for name, column in rows:
        for kind, members in kind_groups(arrays)[:-1]:
            assigned = _assigned(arrays, criterion, column, members)
            failed = _failed(arrays, criterion, column, assigned)
            total = len(_valid(arrays, criterion, members))
            found.append(
                [f"{name}, {kind}"]
                + [
                    _shares(
                        [
                            arrays[array][assigned, criterion, column, rule]
                            for array in names
                        ],
                        failed,
                        total,
                    )
                    for rule in range(len(RULES))
                ]
            )
    return found


def _unique_note(arrays, criterion):
    """The share of samples of each kind where the truth is the unique
    minimiser of J, against which the rules read."""
    unique = []
    for kind, members in kind_groups(arrays)[:-1]:
        valid = _valid(arrays, criterion, members)
        share = _mean_cell(
            _exact(arrays, criterion, "unique", valid), len(valid)
        )
        unique.append(f"{kind} {share}")
    return (
        "The truth is the unique minimiser of J on a share of samples: "
        + ", ".join(unique)
        + "."
    )


def rule_table(arrays, config, criterion, title):
    """Shares of samples where each rule picks a minimiser of J / the
    truth, by kind of sample, for the new samplers."""
    rows = _sampling(arrays, config, criterion)
    return Table(
        title,
        ["sampler, samples"] + list(RULES),
        _rule_rows(arrays, criterion, rows, ("rule_minimiser", "rule_truth")),
        [
            _unique_note(arrays, criterion),
            "Lowest loss: among the states of each chain after its start, "
            "the burn-in included; the start itself is not among them. The "
            "other rules use the states after the burn-in, the first "
            f"{config.burn_in:g} of each chain.",
            _lowest_tie_note(arrays, criterion, rows, "lowest_ties"),
            FAILURE_NOTE,
        ]
        + _lost_note(arrays, criterion, kind_groups(arrays)[:-1]),
    )


def _successes(arrays, criterion, column, rule, members, truth="rule_truth"):
    """Did the row's choice equal the truth on each sample: the unique
    exact minimiser when ``column`` is None, else the row's final choice
    when ``rule`` is None, else the graph of the rule, read from
    ``truth``. A failed run did not."""
    if column is None:
        return _exact(arrays, criterion, "unique", members) == 1
    failed = _failed(arrays, criterion, column, members)
    if rule is None:
        values = _measure(arrays, criterion, column, "exact", members)
    else:
        values = arrays[truth][members, criterion, column, rule]
    return _success(values, failed)


def _no_failures(members):
    return np.zeros(len(members), dtype=bool)


def mcnemar_table(arrays, config, criterion, against, title):
    """Each method against ``against`` (None: the enumeration) on 'the
    chosen graph is the truth': the final choice by kind, and each rule of
    the samplers."""
    other = None if against is None else row_names(config).index(against)
    # The rules read sampled states: they do not apply to the other
    # methods. A sampler that the budget refused everywhere still has
    # them, with no pair.
    sampled = {
        column
        for column, method in enumerate(config.methods)
        if method.kind in SAMPLING_KINDS
    }
    groups = kind_groups(arrays)
    valid = [(name, _valid(arrays, criterion, m)) for name, m in groups]
    columns = [f"final choice, {name}" for name, _ in groups] + list(RULES)
    rows, chosen, lowest = [], [], []
    for name, column in _methods(config):
        if column == other:
            continue
        choices = [(None, members) for _, members in valid]
        choices += [(rule, valid[-1][1]) for rule in range(len(RULES))]
        cells = []
        for rule, members in choices:
            if rule is not None and column not in sampled:
                cells.append("—")
                continue
            both = _assigned(arrays, criterion, column, members)
            if other is not None:
                both = both[~arrays["skipped"][both, criterion, other]]
            cells.append(
                base_mcnemar_cell(
                    arrays,
                    both,
                    _successes(arrays, criterion, column, rule, both),
                    _successes(arrays, criterion, other, rule, both),
                    (
                        _failed(arrays, criterion, column, both),
                        _no_failures(both)
                        if other is None
                        else _failed(arrays, criterion, other, both),
                    ),
                    base_count(arrays, members),
                )
            )
        rows.append([name] + cells)
        # The pairs of the column of all samples, which the rules share.
        both = _assigned(arrays, criterion, column, valid[-1][1])
        if other is not None:
            both = both[~arrays["skipped"][both, criterion, other]]
        sides = [column] + ([] if other is None else [other])
        chosen.append(
            (
                name,
                [
                    (
                        _measure(arrays, criterion, side, "chosen_ties", both),
                        _failed(arrays, criterion, side, both),
                    )
                    for side in sides
                ],
            )
        )
        if column in sampled:
            lowest.append(
                (
                    name,
                    [
                        (
                            arrays["lowest_ties"][both, criterion, side],
                            _failed(arrays, criterion, side, both),
                        )
                        for side in sides
                        if side in sampled
                    ],
                )
            )
    target = EXACT if against is None else against
    sides = "the row" if against is None else f"the row / {against}"
    return Table(
        title,
        ["row"] + columns,
        rows,
        [
            f"a:b = base samples where the row picks the truth on more "
            f"copies : where {target} does, by the same rule. The exact "
            "minimiser counts as the truth only when it is unique.",
            _paired_tie_note(CHOICE_RULE, "graph", sides, chosen),
            _paired_tie_note(
                LOWEST_RULE,
                "state",
                sides if other in sampled else "the row",
                lowest,
            ),
            PAIRED_NOTE,
            bases_note(arrays, valid),
        ]
        + _lost_note(arrays, criterion, groups),
    )


def _distance_cell(arrays, criterion, column, members, names):
    """Mean total variation to π (mean kept states) of the runs among
    ``members`` that finished, from the arrays ``names`` = (total
    variation, kept)."""
    ran = _ran(arrays, criterion, column, members)
    if not len(ran):
        return "n/a"
    distance, kept = (arrays[name][ran, criterion, column] for name in names)
    text = (
        f"{_mean_cell(distance, len(ran))} ({_mean_cell(kept, len(ran), 0)})"
    )
    total = len(_valid(arrays, criterion, members))
    return text if len(ran) == total else f"{text} [{len(ran)}]"


def distance_table(arrays, config, criterion, title):
    """Total variation between the frequencies of the kept states and π."""
    groups = kind_groups(arrays)
    names = ("total_variation", "kept")
    measured = dict(arrays)
    for name in names:
        measured[name] = arrays["measures"][..., MEASURES.index(name)]
    rows = [
        [name]
        + [
            _distance_cell(measured, criterion, column, members, names)
            for _, members in groups
        ]
        for name, column in _sampling(arrays, config, criterion)
    ]
    return Table(
        title,
        ["row"] + [name for name, _ in groups],
        rows,
        [
            "Mean total variation; in brackets the mean number of kept "
            "states, which bounds how close a sample of that size can be.",
            FAILURE_NOTE,
        ]
        + _lost_note(arrays, criterion, groups),
    )


def _unfinished_note(arrays, config, criterion):
    """The samples on which no climb of greedy search finished within the
    budget, so that its population is the lowest graph it evaluated."""
    notes = []
    for column, method in enumerate(config.methods):
        if method.kind != "greedy":
            continue
        ran = _ran(arrays, criterion, column, _everything(arrays))
        climbs = _checked(
            _measure(arrays, criterion, column, "finished_climbs", ran),
            _no_failures(ran),
        )
        notes.append(
            f"{method.name}: no climb finished on {int(np.sum(climbs == 0))} "
            f"of {len(ran)} samples; there its population is the lowest "
            "graph it evaluated."
        )
    return notes


def diversity_table(arrays, config, criterion, title):
    groups = kind_groups(arrays)
    rows = []
    for name, column in _methods(config):
        cells = []
        for _, members in groups:
            ran = _ran(arrays, criterion, column, members)
            cells.append(
                _means(
                    [
                        _measure(arrays, criterion, column, "distinct", ran),
                        _measure(arrays, criterion, column, "distance", ran),
                    ],
                    len(_valid(arrays, criterion, members)),
                    (1, 2),
                )
            )
        rows.append([name] + cells)
    return Table(
        title,
        ["method"] + [name for name, _ in groups],
        rows,
        [
            "Distinct graphs / mean number of edges in which two members "
            "differ, at the end of the run: the members of a population, "
            "the last states of the chains that ran, the local minima of "
            "the greedy search.",
        ]
        + _unfinished_note(arrays, config, criterion)
        + [FAILURE_NOTE]
        + _lost_note(arrays, criterion, groups),
    )


COST_COLUMNS = (
    ("evaluations", "distinct graphs (≤ B)", 0),
    ("capped", "stopped by the cap", 2),
    ("computations", "fits + instabilities up to B", 0),
    ("fits", "child fits, whole run", 0),
    ("instabilities", "child instabilities, whole run", 0),
)


def cost_table(arrays, config, criterion, title):
    every = _everything(arrays)
    total = len(_valid(arrays, criterion, every))
    rows = []
    for name, column in _methods(config):
        ran = _ran(arrays, criterion, column, every)
        rows.append(
            [name]
            + [
                _mean_cell(
                    _measure(arrays, criterion, column, measure, ran),
                    total,
                    digits,
                )
                for measure, _, digits in COST_COLUMNS
            ]
        )
    return Table(
        title,
        ["method"] + [label for _, label, _ in COST_COLUMNS],
        rows,
        [
            "Means over the samples. A fit or an instability is counted "
            "once per distinct subgraph of one child; an instability is a "
            "bootstrap of the fit with the intervened copies. A budget "
            "smaller than the starting graphs of a population refuses that "
            "method, so its means may cover fewer samples than the others'.",
            FAILURE_NOTE,
        ]
        + _lost_note(arrays, criterion, [("all", every)]),
    )


def pair_table(arrays, config, first, second, title):
    """The truth recovered by criteria ``first`` and ``second``, paired:
    the exact minimiser and the final choice of each method, on the
    samples with a reference under both on which the row ran under
    both."""
    groups = kind_groups(arrays)
    valid = [
        (name, _valid(arrays, second, _valid(arrays, first, members)))
        for name, members in groups
    ]
    rows, chosen = [], []
    for name, column in [(EXACT, None)] + _methods(config):
        cells = []
        for _, members in valid:
            both = members
            failed = (_no_failures(both), _no_failures(both))
            if column is not None:
                both = both[
                    ~arrays["skipped"][both, first, column]
                    & ~arrays["skipped"][both, second, column]
                ]
                failed = (
                    _failed(arrays, first, column, both),
                    _failed(arrays, second, column, both),
                )
            if not len(both):
                cells.append(NO_PAIRS)
                continue
            one = _successes(arrays, first, column, None, both)
            other = _successes(arrays, second, column, None, both)
            test = base_mcnemar_cell(
                arrays, both, one, other, failed, base_count(arrays, members)
            )
            shares = f"{one.mean():.3f} / {other.mean():.3f}"
            # The [n] of the test counts bases, which a refused copy can
            # leave as many: the shares say how many samples they hold.
            if len(both) < len(members):
                shares += f" [{len(both)}]"
            cells.append(f"{shares}, {test}")
        rows.append([name] + cells)
        if column is not None:
            # The pairs of the column of all samples.
            every = valid[-1][1]
            both = every[
                ~arrays["skipped"][every, first, column]
                & ~arrays["skipped"][every, second, column]
            ]
            chosen.append(
                (
                    name,
                    [
                        (
                            _measure(
                                arrays, number, column, "chosen_ties", both
                            ),
                            _failed(arrays, number, column, both),
                        )
                        for number in (first, second)
                    ],
                )
            )
    names = [config.criteria[number].name for number in (first, second)]
    lost = _lost_note(arrays, first, groups, names[0]) + _lost_note(
        arrays, second, groups, names[1]
    )
    if lost:
        lost.append(
            "Samples with an exact reference with both: "
            + ", ".join(f"{name} {len(m)}" for name, m in valid)
            + "."
        )
    return Table(
        title,
        ["row"] + [name for name, _ in groups],
        rows,
        [
            f"share of samples where the choice is the truth with the "
            f"{names[0]} / with the {names[1]}, a failed run counted as no "
            f"success, [n] the samples when the budget refused the method "
            f"on some of the column; then McNemar: a:b = base samples where "
            f"the {names[0]} gives the truth on more copies : where the "
            f"{names[1]} does.",
            _paired_tie_note(
                CHOICE_RULE,
                "graph",
                f"with the {names[0]} / with the {names[1]}",
                chosen,
            ),
            PAIRED_NOTE,
            bases_note(arrays, valid),
        ]
        + lost,
    )


def retained_rule_table(arrays, config, criterion, title):
    """The rules on the retained states of each sampler and on the stored
    draws, by kind of sample: shares where the rule picks a minimiser of
    J / the truth."""
    rows = _comparison_rows(arrays, config, criterion)
    return Table(
        title,
        ["sampler, samples"] + list(RULES),
        _rule_rows(
            arrays, criterion, rows, ("retained_minimiser", "retained_truth")
        ),
        [
            _unique_note(arrays, criterion),
            RETAINED_NOTE,
            _lowest_tie_note(arrays, criterion, rows, "retained_lowest_ties"),
            FAILURE_NOTE,
        ]
        + _lost_note(arrays, criterion, kind_groups(arrays)[:-1]),
    )


def retained_mcnemar_table(arrays, config, criterion, title):
    """Each sampler against the stored draws on 'the rule's graph is the
    truth', both on retained states, one column per rule."""
    rows = _comparison_rows(arrays, config, criterion)
    stored = rows[-1][1]
    every = _valid(arrays, criterion, _everything(arrays))
    found, lowest = [], []
    for name, column in rows[:-1]:
        both = _assigned(arrays, criterion, column, every)
        both = both[~arrays["skipped"][both, criterion, stored]]
        failed = (
            _failed(arrays, criterion, column, both),
            _failed(arrays, criterion, stored, both),
        )
        lowest.append(
            (
                name,
                [
                    (
                        arrays["retained_lowest_ties"][both, criterion, side],
                        gone,
                    )
                    for side, gone in zip((column, stored), failed)
                ],
            )
        )
        found.append(
            [name]
            + [
                base_mcnemar_cell(
                    arrays,
                    both,
                    _successes(
                        arrays, criterion, column, rule, both, "retained_truth"
                    ),
                    _successes(
                        arrays, criterion, stored, rule, both, "retained_truth"
                    ),
                    failed,
                    base_count(arrays, every),
                )
                for rule in range(len(RULES))
            ]
        )
    return Table(
        title,
        ["sampler"] + list(RULES),
        found,
        [
            "a:b = base samples where the sampler picks the truth on more "
            f"copies : where the {STORED_DRAWS} do, by the same rule.",
            RETAINED_NOTE,
            _paired_tie_note(
                LOWEST_RULE,
                "state",
                f"the sampler / the {STORED_DRAWS}",
                lowest,
            ),
            PAIRED_NOTE,
            bases_note(arrays, [("all", every)]),
        ]
        + _lost_note(arrays, criterion, [("all", _everything(arrays))]),
    )


def retained_distance_table(arrays, config, criterion, title):
    """Total variation to π and calibration of the edge frequencies of the
    retained states of each sampler and of the stored draws."""
    groups = kind_groups(arrays)
    rows = []
    for name, column in _comparison_rows(arrays, config, criterion):
        cells = [
            _distance_cell(
                arrays,
                criterion,
                column,
                members,
                ("retained_total_variation", "retained_kept"),
            )
            for _, members in groups
        ]
        for _, members in groups:
            ran = _ran(arrays, criterion, column, members)
            cells.append(
                _pooled_cell(
                    arrays["retained_edges"][ran, criterion, column],
                    arrays,
                    ran,
                    len(_valid(arrays, criterion, members)),
                )
            )
        rows.append([name] + cells)
    return Table(
        title,
        ["row"]
        + [f"total variation (kept), {name}" for name, _ in groups]
        + [f"Brier / ECE, {name}" for name, _ in groups],
        rows,
        [
            "Mean total variation between the frequencies of the retained "
            "states and π, in brackets the mean number of retained states; "
            "Brier score / expected calibration error of the edge "
            "frequencies over ten bins.",
            RETAINED_NOTE,
            FAILURE_NOTE,
        ]
        + _lost_note(arrays, criterion, groups),
    )


def composition_table(arrays):
    """Samples per model and level, with the parts of the lab 4 split."""
    levels = sorted(set(arrays["level"].tolist()))
    parts = ("train", "validation", "test")
    rows = []
    for model in sorted(set(arrays["model"].tolist())):
        members = arrays["model"] == model
        edges = int(arrays["available"][members][0].sum())
        rows.append(
            [model, str(arrays["kind"][members][0]), edges]
            + [int(np.sum(members & (arrays["level"] == lv))) for lv in levels]
            + [int(np.sum(members & (arrays["part"] == n))) for n in range(3)]
            + [len(set(arrays["base"][members].tolist()))]
        )
    return Table(
        "Equations: the subset, samples per model and level",
        ["model", "kind", "available edges"]
        + [f"level {level}" for level in levels]
        + list(parts)
        + ["base samples"],
        rows,
        [
            f"{len(arrays['row'])} samples. Parts are those of the "
            "laboratory 4 split, kept as labels."
        ],
    )


def equations_tables(arrays, record, config):
    """Every table of the search part."""
    tables = [composition_table(arrays)]
    for number, criterion in enumerate(config.criteria):
        tables += _criterion_tables(arrays, config, number, criterion)
    build = [c.of_build for c in config.criteria].index(True)
    for number, criterion in enumerate(config.criteria):
        if number != build:
            tables.append(
                pair_table(
                    arrays,
                    config,
                    build,
                    number,
                    f"Equations: the choice is the truth with the "
                    f"{config.criteria[build].name} and with the "
                    f"{criterion.name}",
                )
            )
    tables.append(
        _failure_table(
            record, "failures", "Equations: failures (variant, cause, count)"
        )
    )
    tables.append(
        _failure_table(
            record,
            "refusals",
            "Equations: methods not run, the budget being too small "
            "(variant, cause, count)",
        )
    )
    return tables


def _criterion_tables(arrays, config, number, criterion):
    label = f"Equations, {criterion.name}"
    tables = [
        exact_table(
            arrays,
            number,
            kind_groups(arrays),
            f"{label}: the truth among all graphs",
        ),
        exact_table(
            arrays,
            number,
            level_groups(arrays),
            f"{label}: the truth among all graphs, by level",
        ),
    ]
    tables += _split_tables(arrays, config, number, kind_groups(arrays), label)
    tables += _split_tables(
        arrays, config, number, level_groups(arrays), f"{label}, by level"
    )
    by_edges = edge_groups(arrays, config)
    edges = f"{label}, by number of available edges"
    tables += [
        hit_table(
            arrays,
            config,
            number,
            by_edges,
            f"{edges}: a minimiser of J is evaluated within the budget",
        ),
        choice_table(
            arrays,
            config,
            number,
            by_edges,
            "exact",
            f"{edges}: the final choice is the truth",
        ),
        rule_table(
            arrays,
            config,
            number,
            f"{label}: the rule picks a minimiser of J / the truth (shares)",
        ),
        mcnemar_table(
            arrays,
            config,
            number,
            None,
            f"{label}: McNemar against the exact minimiser on 'the chosen "
            "graph is the truth'",
        ),
        mcnemar_table(
            arrays,
            config,
            number,
            REFERENCE,
            f"{label}: McNemar against {REFERENCE} on 'the chosen graph is "
            "the truth'",
        ),
        distance_table(
            arrays,
            config,
            number,
            f"{label}: total variation between the kept states and π",
        ),
        diversity_table(
            arrays, config, number, f"{label}: diversity at the end of the run"
        ),
        cost_table(arrays, config, number, f"{label}: cost"),
        reliability(
            arrays,
            config,
            number,
            f"{label}: reliability of edge probabilities over all samples, "
            "share of true edges per bin (edges in the bin)",
        ),
    ]
    if _comparison_rows(arrays, config, number):
        retained = (
            f"{label}: the samplers against the {STORED_DRAWS}, states after "
            "the burn-in, every tenth"
        )
        tables += [
            retained_rule_table(
                arrays,
                config,
                number,
                f"{retained}: the rule picks a minimiser of J / the truth "
                "(shares)",
            ),
            retained_mcnemar_table(
                arrays,
                config,
                number,
                f"{retained}: McNemar on 'the chosen graph is the truth'",
            ),
            retained_distance_table(
                arrays,
                config,
                number,
                f"{retained}: total variation to π and calibration",
            ),
        ]
    return tables


def _split_tables(arrays, config, number, groups, label):
    """Hit rate, speed, recovery of the truth, its distance and the
    calibration, one column per group of samples."""
    return [
        hit_table(
            arrays,
            config,
            number,
            groups,
            f"{label}: a minimiser of J is evaluated within the budget "
            "(share)",
        ),
        speed_table(
            arrays,
            config,
            number,
            groups,
            f"{label}: evaluations to the first minimiser of J / B, median "
            f"[Wilcoxon p against {REFERENCE}]",
        ),
        choice_table(
            arrays,
            config,
            number,
            groups,
            "exact",
            f"{label}: the final choice is the truth (share)",
        ),
        choice_table(
            arrays,
            config,
            number,
            groups,
            "hamming",
            f"{label}: structural Hamming distance of the final choice to "
            "the truth, mean",
            digits=2,
        ),
        calibration_table(
            arrays,
            config,
            number,
            groups,
            f"{label}: calibration of the sampled edge frequencies against "
            "the true edges",
        ),
    ]


# The criteria on the whole collection (``experiment_equations_criteria``).
# The reference of every criterion there is the rebuilt sample, whose
# truth the rebuild checked: a sample that could not be rebuilt is out of
# every row; a criterion whose enumeration failed is a failed run, and so
# is the fitted price on a sample whose profile failed or whose kind has
# no sample to fit gamma on.

FITTED = "fitted edge price"
# The order in which the criteria are compared.
PRICE_ROWS = (NO_TERM.name, STABILITY.name, DOUBLED.name, FITTED)
# Which tables count a tie with the truth as a miss: those of the exact
# minimisers, of the final choice and of the rule 'lowest loss', where
# which of tied graphs is read first is an accident. The other rules of
# the samplers return one graph by rules of their own.
STRICT_NOTE = (
    "A tie with the truth counts as a miss here, the truth being right "
    "only as the unique exact minimiser, and so it does in the tables of "
    "the exact minimisers, of the final choice of a method and of the "
    "rule 'lowest loss'. The rules 'most frequent', 'median probability' "
    "and 'shortlist' of the samplers return one graph each by their own "
    "rule (the first visited of equally frequent states; the edges in "
    "more than half of the kept states; among the most frequent states, "
    "the lowest J, the more frequent of equal ones), and that graph is "
    "right when it is the truth."
)
COLLECTION_FAILURE_NOTE = (
    "A share of successes is over the samples that were rebuilt, a failed "
    "run of the criterion (its enumeration; for the fitted price, the "
    "profile, or the fit of gamma, which a kind lacks when none of its "
    "samples has both the stability term and the profile) counted as no "
    "success: [k failed] counts such runs. Other cells are over the runs "
    "that finished, [k] their number when it is smaller."
)


def _rebuilt(arrays):
    """The samples that were rebuilt, the reference of every criterion."""
    return np.flatnonzero(~np.asarray(arrays["sample_failed"]))


def _unbuilt_note(arrays, groups):
    """The note on the samples of each group of the whole collection that
    could not be rebuilt, which every row leaves out alike."""
    lost = [
        f"{name} {int(arrays['sample_failed'][members].sum())} of "
        f"{len(members)}"
        for name, members in groups
        if arrays["sample_failed"][members].any()
    ]
    if not lost:
        return []
    return [
        "Samples that could not be rebuilt, left out of every row: "
        f"{', '.join(lost)}."
    ]


def _profiles(arrays, members):
    """The profile of each sample of ``members``, which the callers take
    among the samples whose profile ran: the least J without the
    stability term of every number of edges and that of the second graph
    (``profile``, ``profile_second``). +inf marks a number of edges the
    sample lacks, or a single graph of k edges, beside a finite least J.
    Anything else that is not finite is an error that names the row: a
    NaN would read as no tie (``not tied(NaN, least)`` holds), so as a
    unique minimiser, and a profile without a finite least J would give
    a graph of no meaning, a silent miss."""
    least = np.asarray(arrays["profile"], dtype=float)[members]
    second = np.asarray(arrays["profile_second"], dtype=float)[members]
    for broken, what in (
        (np.isnan(least).any(axis=1), "a NaN least J"),
        (np.isnan(second).any(axis=1), "a NaN J of a second graph"),
        (
            np.isneginf(least).any(axis=1) | np.isneginf(second).any(axis=1),
            "a J of -inf",
        ),
        (~np.isfinite(least).any(axis=1), "no finite least J"),
    ):
        if broken.any():
            row = np.asarray(arrays["row"])[members][broken][0]
            raise ValueError(
                f"The profile of row {row}, not marked failed, holds {what}"
            )
    return least, second


def _priced(arrays, members, gamma):
    """J without the stability term plus gamma k for every number of
    edges k on the samples ``members``: of the first graph of k edges and
    of the second (``_profiles``). A sample whose profile failed has no
    priced loss; the callers leave it out."""
    least, second = _profiles(arrays, members)
    counts = np.arange(CANDIDATES + 1)
    return least + gamma * counts, second + gamma * counts


def priced_minimisers(arrays, members, gamma):
    """The minimiser of J without the stability term plus gamma |G| on
    each sample, read from its profile: the number of edges of least
    priced loss, the smaller of two equal ones, and its first graph."""
    priced, _ = _priced(arrays, members, gamma)
    chosen = np.argmin(priced, axis=1)
    return arrays["profile_graph"][members, chosen]


def priced_alone(arrays, members, gamma):
    """Whether that minimiser is the only one on each sample: a single
    number of edges k ties the least J + gamma k, and the second graph
    of k edges does not. Both are ties of the priced losses (``tied``),
    whose tolerance grows with the loss, so that the same two graphs can
    tie at one price and not at another."""
    priced, second = _priced(arrays, members, gamma)
    alone = np.zeros(len(members), dtype=bool)
    for place, (losses, others) in enumerate(zip(priced, second, strict=True)):
        least = losses.min()
        chosen = int(np.argmin(losses))
        alone[place] = tied(losses, least).sum() == 1 and not tied(
            others[chosen], least
        )
    return alone


def fitted_prices(arrays, record, groups):
    """gamma of the fitted price in each group of samples: the minimisers
    of J without the stability term plus gamma |G| have on average as many
    edges as those of the stability term (``fitted_weight`` of experiment
    1), over the samples of the group where the stability term and the
    profile ran. Returns, per group, gamma, the two mean edge counts and
    the samples of the fit; None for a group with no such sample, which
    has no price to fit."""
    stability = record["criteria"].index(STABILITY.name)
    fits = {}
    for name, members in groups:
        used = members[
            ~arrays["failed"][members, stability]
            & ~arrays["profile_failed"][members]
        ]
        if not len(used):
            fits[name] = None
            continue
        target = float(arrays["minimiser"][used, stability].sum(axis=1).mean())
        least, _ = _profiles(arrays, used)
        gamma, achieved = fitted_weight(least, target)
        fits[name] = (gamma, target, achieved, used)
    return fits


def _priced_choice(arrays, members, gamma, failed):
    """(first minimiser, whether it is the only one, whether the run
    failed) of J without the stability term plus gamma |G| on the samples
    ``members``, as ``price_choices`` holds a criterion; ``failed`` marks
    the failed runs among all samples, which keep no graph."""
    graphs = np.zeros_like(arrays["truth"])
    alone = np.zeros(len(graphs), dtype=bool)
    priced = members[~failed[members]]
    graphs[priced] = priced_minimisers(arrays, priced, gamma)
    alone[priced] = priced_alone(arrays, priced, gamma)
    return graphs, alone, failed


def price_choices(arrays, record):
    """The rebuilt samples; the minimiser of each criterion of
    ``PRICE_ROWS``, the fitted price with the gamma of the kind of each
    sample, as (first minimiser, whether it is the only one, whether the
    run failed); and the fits. The run of the fitted price fails where
    the profile failed, and on every sample of a kind without a fit."""
    rebuilt = _rebuilt(arrays)
    groups = [
        (kind, rebuilt[arrays["kind"][rebuilt] == kind]) for kind in KINDS
    ]
    fits = fitted_prices(arrays, record, groups)
    choices = {}
    for name in PRICE_ROWS[:-1]:
        column = record["criteria"].index(name)
        choices[name] = (
            arrays["minimiser"][:, column],
            arrays["minimisers"][:, column] == 1,
            np.asarray(arrays["failed"][:, column], dtype=bool),
        )
    # A copy: the failures of the kinds without a fit are added to it.
    failed = np.array(arrays["profile_failed"], dtype=bool)
    for name, members in groups:
        if fits[name] is None:
            failed[members] = True
    fitted = np.zeros_like(arrays["truth"])
    alone = np.zeros(len(fitted), dtype=bool)
    for name, members in groups:
        if fits[name] is not None:
            graphs, single, _ = _priced_choice(
                arrays, members, fits[name][0], failed
            )
            fitted[members], alone[members] = graphs[members], single[members]
    choices[FITTED] = fitted, alone, failed
    return rebuilt, choices, fits


def _right(arrays, choice, members):
    """The criterion recovers the truth on each sample of ``members``:
    the truth is its unique minimiser, the strict rule of every table of
    the collection (``STRICT_NOTE``); a failed run does not."""
    graphs, alone, failed = choice
    same = np.all(graphs[members] == arrays["truth"][members], axis=1)
    return same & alone[members] & ~failed[members]


def _right_cell(arrays, choice, members):
    """The share of ``members`` where the criterion recovers the truth,
    by the rule of ``COLLECTION_FAILURE_NOTE``."""
    failed = choice[2][members]
    right = _right(arrays, choice, members).astype(float)
    return _success_cell(np.where(failed, np.nan, right), failed)


def _price_groups(arrays, members):
    return [
        (kind, members[arrays["kind"][members] == kind]) for kind in KINDS
    ] + [("all", members)]


def price_recovery_table(arrays, rebuilt, choices):
    groups = _price_groups(arrays, rebuilt)
    whole = _price_groups(arrays, _everything(arrays))
    rows = [
        [name]
        + [
            _right_cell(arrays, choices[name], members)
            for _, members in groups
        ]
        for name in PRICE_ROWS
    ]
    return Table(
        "Collection: the true graph is the unique exact minimiser (share)",
        ["criterion"] + [f"{kind} ({len(m)})" for kind, m in groups],
        rows,
        [
            STRICT_NOTE,
            "Doubled edge price: J without the stability term plus ln(m)/2 "
            "per edge, twice the price J charges. Fitted edge price: J "
            "without the stability term plus gamma |G|, gamma fitted in each "
            "kind of sample.",
            COLLECTION_FAILURE_NOTE,
        ]
        + _unbuilt_note(arrays, whole),
    )


def price_model_table(arrays, rebuilt, choices):
    rows = []
    for model in sorted(set(arrays["model"][rebuilt].tolist())):
        members = rebuilt[arrays["model"][rebuilt] == model]
        rows.append(
            [model, str(arrays["kind"][members[0]]), len(members)]
            + [
                _right_cell(arrays, choices[name], members)
                for name in PRICE_ROWS
            ]
        )
    every = _everything(arrays)
    return Table(
        "Collection: the true graph is the unique exact minimiser, by model",
        ["model", "kind", "samples"] + list(PRICE_ROWS),
        rows,
        [COLLECTION_FAILURE_NOTE]
        + _unbuilt_note(
            arrays,
            [
                (model, every[arrays["model"] == model])
                for model in sorted(set(arrays["model"].tolist()))
            ],
        ),
    )


def price_mcnemar_table(arrays, rebuilt, choices):
    groups = _price_groups(arrays, rebuilt)
    rows = []
    stability = choices[STABILITY.name]
    for name in PRICE_ROWS:
        if name == STABILITY.name:
            continue
        cells = [
            base_mcnemar_cell(
                arrays,
                members,
                _right(arrays, stability, members),
                _right(arrays, choices[name], members),
                (stability[2][members], choices[name][2][members]),
                base_count(arrays, members),
            )
            for _, members in groups
        ]
        rows.append([name] + cells)
    return Table(
        "Collection: McNemar of the stability term against each other "
        "criterion on 'the exact minimiser is the true graph'",
        ["against"] + [kind for kind, _ in groups],
        rows,
        [
            "a:b = base samples where the stability term gives the truth on "
            "more copies : where the other criterion does.",
            PAIRED_NOTE,
            bases_note(arrays, groups),
        ]
        + _unbuilt_note(arrays, _price_groups(arrays, _everything(arrays))),
    )


def price_edges_table(arrays, rebuilt, choices):
    groups = _price_groups(arrays, rebuilt)
    rows = [
        ["true graph"]
        + [
            _mean_cell(arrays["truth"][m].sum(axis=1), len(m))
            for _, m in groups
        ]
    ]
    for name in PRICE_ROWS:
        graphs, _, failed = choices[name]
        rows.append(
            [name]
            + [
                _mean_cell(graphs[m[~failed[m]]].sum(axis=1), len(m))
                for _, m in groups
            ]
        )
    return Table(
        "Collection: mean number of edges of the exact minimisers",
        ["graph"] + [kind for kind, _ in groups],
        rows,
        [
            "The graph of least loss; of graphs whose losses are equal, a "
            "criterion counts the first in the order of enumeration, while "
            "the fitted price counts the smaller number of edges k of least "
            "J + gamma k and, among the graphs of k edges, the first of "
            "least J in that order.",
            COLLECTION_FAILURE_NOTE,
        ]
        + _unbuilt_note(arrays, _price_groups(arrays, _everything(arrays))),
    )


def gamma_table(arrays, record, rebuilt, fits):
    """The fitted gamma of each kind, and one gamma fitted to all samples
    for comparison; "n/a" where no sample has both the stability term and
    the profile. The samples of a kind without a gamma are failed runs of
    the price of their kind; the row of one gamma prices them with it and
    fails only the samples whose profile failed."""
    groups = dict(_price_groups(arrays, rebuilt))
    together = fitted_prices(arrays, record, [("all, one gamma", rebuilt)])
    profile_failed = np.asarray(arrays["profile_failed"], dtype=bool)
    rows, unfitted = [], []
    for name, fit in list(fits.items()) + list(together.items()):
        members = groups.get(name, rebuilt)
        if fit is None:
            unfitted.append(name)
            failed = np.ones(len(arrays["truth"]), dtype=bool)
            choice = _priced_choice(arrays, members[:0], 0.0, failed)
            share = _right_cell(arrays, choice, members)
            rows.append([name, 0, "n/a", "n/a", "n/a", "n/a", share])
            continue
        gamma, target, achieved, used = fit
        choice = _priced_choice(arrays, members, gamma, profile_failed)
        price = arrays["price"][used].mean()
        rows.append(
            [
                name,
                len(used),
                f"{gamma:.3f}",
                f"{gamma / price:.3f}",
                f"{target:.3f}",
                f"{achieved:.3f}",
                _right_cell(arrays, choice, members),
            ]
        )
    notes = [
        "gamma is added per edge to J without the stability term, which "
        "already charges ln(m)/2 per edge; the doubled price is gamma = "
        "ln(m)/2. gamma is fitted as experiment 1 fits it: of 0, the "
        "middles between two steps of the edge count of the minimisers and "
        "1 beyond the last step, never at a step, the smallest at which the "
        "mean edge count of the minimisers comes nearest that of the "
        "stability term, on the samples where the stability term and the "
        "profile ran, whose number the second column gives; the two mean "
        "edge counts and the mean ln(m)/2 are over those samples, the share "
        "of the truth over all samples of the row.",
        COLLECTION_FAILURE_NOTE,
    ]
    kinds = [name for name in unfitted if name in fits]
    if together["all, one gamma"] is None:
        # The samples of the fit to all are those of every kind together.
        notes.append(
            "No gamma is fitted (n/a): no sample has both the stability "
            "term and the profile, and every sample counts as a failed run "
            "of the fitted edge price, in every row."
        )
    elif kinds:
        notes.append(
            f"No gamma is fitted for {', '.join(kinds)} (n/a): no sample "
            "there has both the stability term and the profile. Its samples "
            "count as failed runs of the fitted edge price in the rows with "
            "a price per kind, its own here and those of the other tables "
            "of the collection; the row 'all, one gamma' prices them with "
            "the gamma fitted to all samples, and fails only those whose "
            "profile failed."
        )
    return Table(
        "Collection: the fitted edge price",
        [
            "samples",
            "samples of the fit",
            "gamma",
            "gamma / mean ln(m)/2",
            "edges, stability term",
            "edges, fitted price",
            "the truth is the unique minimiser",
        ],
        rows,
        notes
        + _unbuilt_note(arrays, _price_groups(arrays, _everything(arrays))),
    )


def _edge_name(edge):
    return f"{EDGES[edge].term} → {EDGES[edge].child}_t"


def discordant_table(arrays, rebuilt, choices, kind):
    """Where only one of the stability term and the doubled price gives
    the truth: the true edges the other one lost and the edges it added,
    counted by edge, on the samples where both ran. The other one may
    have lost by a tie alone, its first minimiser the truth; such a
    sample has no edge to count, and the notes count it."""
    stability, doubled = choices[STABILITY.name], choices[DOUBLED.name]
    of_kind = rebuilt[arrays["kind"][rebuilt] == kind]
    members = of_kind[~stability[2][of_kind] & ~doubled[2][of_kind]]
    truth = arrays["truth"][members]
    right_stability = _right(arrays, stability, members)
    right_doubled = _right(arrays, doubled, members)
    cases = [
        (right_stability & ~right_doubled, doubled[0][members]),
        (right_doubled & ~right_stability, stability[0][members]),
    ]
    counts, by_tie = [], []
    for case, wrong in cases:
        lost = (truth & ~wrong)[case].sum(axis=0)
        added = (wrong & ~truth)[case].sum(axis=0)
        counts.append((lost, added))
        by_tie.append(int(np.all(wrong == truth, axis=1)[case].sum()))
    rows = [
        [_edge_name(edge)]
        + [int(c[part][edge]) for c in counts for part in (0, 1)]
        for edge in range(CANDIDATES)
        if any(c[part][edge] for c in counts for part in (0, 1))
    ]
    return Table(
        f"Collection, {kind}: edges where the stability term and the "
        "doubled price disagree",
        [
            "edge",
            "doubled price wrong: true edge lost",
            "doubled price wrong: edge added",
            "stability term wrong: true edge lost",
            "stability term wrong: edge added",
        ],
        rows or [["none", 0, 0, 0, 0]],
        [
            f"{int(cases[0][0].sum())} samples where only the stability term "
            f"gives the truth, {int(cases[1][0].sum())} where only the "
            f"doubled price does, among the {len(members)} of "
            f"{len(of_kind)} rebuilt samples where both ran; a sample counts "
            "once for each edge in which the wrong minimiser differs from "
            "the truth.",
            "Lost by a tie alone, the first minimiser being the truth tied "
            f"with another graph, so that no edge differs: {by_tie[0]} of "
            "the samples where only the stability term gives the truth, "
            f"{by_tie[1]} of those where only the doubled price does.",
            "These count samples where both ran, not base samples as the "
            "McNemar table does, which also counts a failed run as a wrong "
            "answer.",
        ]
        + _unbuilt_note(
            arrays, [(kind, np.flatnonzero(arrays["kind"] == kind))]
        ),
    )


def criteria_tables(arrays, record):
    """Every table of the collection part."""
    rebuilt, choices, fits = price_choices(arrays, record)
    return (
        [
            price_recovery_table(arrays, rebuilt, choices),
            price_mcnemar_table(arrays, rebuilt, choices),
            price_edges_table(arrays, rebuilt, choices),
            gamma_table(arrays, record, rebuilt, fits),
            price_model_table(arrays, rebuilt, choices),
        ]
        + [discordant_table(arrays, rebuilt, choices, kind) for kind in KINDS]
        + [
            _failure_table(
                record,
                "failures",
                "Collection: failures (variant, cause, count)",
            )
        ]
    )
