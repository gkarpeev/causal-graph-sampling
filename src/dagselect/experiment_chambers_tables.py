"""Tables of family IV, the light tunnel, from the stored arrays only.

No module that computes results imports this one (a test checks it), so a
table can change without a rerun. A share of successes counts a failed
run as no success and shows the failures in brackets; another cell based
on fewer subsamples than its part holds shows their number in brackets;
every failure is listed with its cause.

Part 2 is checked against part 1 here: on every subsample that both
cover, the exact minimum of a criterion and its first minimiser must be
the same in both, since they rest on the same rows and weights. Part 3
must find the minima of part 1 over every DAG and repeat the samplers of
part 2: the same pooled edge frequencies and graphs evaluated. Part 4
must draw the subsamples of part 1, and each of its columns that is a
criterion of part 1 must give the same numbers. The shared shift of part
5 must be the criterion "regime, hidden" of part 4 on every subsample.

The price of an edge is chosen here, from the stored tuning parts, by
``choose_factor``: the one rule for the paper's criteria and for the
literature baselines (``scripts/run_q1_baselines.py``), which both
describe a method as a ``PriceCurve``. Curves set side by side must hold
the same subsamples, matched by number and digest.
"""

from dataclasses import dataclass

import numpy as np

from .baselines import MEASURES, TARGETS_WITHHELD, best_setting
from .experiment_chambers import (
    DECLARED_FACTOR,
    DEFAULT_FACTOR,
    EXACT_MEASURES,
    REFERENCE_MEASURES,
    SEARCH_MEASURES,
)
from .experiment_chambers_shift import KINDS, LIKELIHOOD, priced_losses
from .experiment_criteria import OWN_SHIFT, SHARED_SHIFT
from .experiment_metrics import tied
from .experiment_search import SAMPLING_KINDS
from .experiment_tables import (
    Table,
    _counted_calibration_cell,
    _failure_table,
    _mean_cell,
    _run_share,
    _tie_cell,
)
from .graphs import EdgeSpace, is_acyclic

INDEPENDENCE_NOTE = (
    "The subsamples of a cell are drawn from one recording of each "
    "experiment and overlap, so they are not independent: their spread "
    "says little about another recording of the tunnel."
)
# The measures of part 1 that are shares of successes. As in the tables of
# family III, a failed run counts there as no success, so that a method
# cannot gain by failing where it would be wrong; the other measures are
# means over the runs that finished.
SHARES = ("unique", "among", "colours_right")
FAILURE_NOTE = (
    "A share of successes counts a failed run as no success, [k failed] "
    "the failed runs; a subsample that could not be drawn is a failed run "
    "of every method. Other cells are over the runs that finished, [k] "
    "their number when it is smaller."
)
CRITERIA_COLUMNS = (
    ("unique", "unique minimum = published graph", 3),
    ("among", "published graph among the minimisers", 3),
    ("minimisers", "minimisers, mean", 2),
    ("hamming", "SHD", 2),
    ("skeleton_precision", "skeleton P", 3),
    ("skeleton_recall", "skeleton R", 3),
    ("orientation_precision", "directed P", 3),
    ("orientation_recall", "directed R", 3),
    ("edges", "edges", 2),
    ("colours_right", "colour part right", 3),
    ("sensor_edges", "sensor–sensor edges", 2),
)
# An edge frequency this far from the probability of the edge under pi
# counts as wrong.
EDGE_GAP = 0.1
# Paired comparisons of the outcome "unique minimum = published graph".
PAIRS = (
    ("pooled + W", "pooled + 2γ"),
    ("regime + W", "regime + 2γ"),
    ("regime + W, hidden", "regime + 2γ, hidden"),
    ("regime + 2γ, hidden", "pooled, hidden"),
    ("regime + 2γ, hidden", "pooled + 2γ"),
)


def _measure(arrays, name):
    return arrays["measures"][..., EXACT_MEASURES.index(name)]


def _ran(arrays, column):
    return np.flatnonzero(~arrays["failed"][:, column])


def _criteria(parts):
    names = {tuple(record["criteria"]) for _, _, record in parts}
    if len(names) != 1:
        raise ValueError(f"The cells have different criteria: {names}")
    return list(next(iter(names)))


def _criterion_cell(arrays, column, name, digits=3):
    """The measure ``name`` of the criterion in ``column`` over every
    subsample of a cell, by the rule of ``FAILURE_NOTE``."""
    values = _measure(arrays, name)[:, column]
    failed = arrays["failed"][:, column]
    if name in SHARES:
        return _run_share(values, failed, digits)
    return _mean_cell(values[~failed], len(failed), digits)


def summary_table(parts, name, title):
    """One measure: a row per criterion, a column per cell."""
    criteria = _criteria(parts)
    rows = []
    for column, criterion in enumerate(criteria):
        row = [criterion]
        for _, arrays, _ in parts:
            row.append(_criterion_cell(arrays, column, name))
        rows.append(row)
    return Table(
        title,
        ["criterion"] + [record["cell"] for _, _, record in parts],
        rows,
        [
            "Cells: "
            + "; ".join(record["label"] for _, _, record in parts)
            + ".",
            FAILURE_NOTE,
            INDEPENDENCE_NOTE,
        ],
    )


def cell_table(arrays, record):
    """Every measure of every criterion on one cell."""
    rows = []
    total = len(arrays["index"])
    for column, criterion in enumerate(record["criteria"]):
        ran = _ran(arrays, column)
        row = [criterion]
        for name, _, digits in CRITERIA_COLUMNS:
            row.append(_criterion_cell(arrays, column, name, digits))
        gap = (
            _measure(arrays, "truth_loss")[ran, column]
            - _measure(arrays, "minimum")[ran, column]
        )
        gap_cell = "n/a"
        if len(gap):
            gap_cell = f"{np.mean(gap):.2f} / {np.median(gap):.2f}"
            if len(gap) < total:
                gap_cell += f" [{len(gap)}]"
        row.append(gap_cell)
        row.append(int(arrays["failed"][:, column].sum()))
        rows.append(row)
    columns = (
        ["criterion"]
        + [title for _, title, _ in CRITERIA_COLUMNS]
        + ["J(truth) − min J, mean / median", "failed"]
    )
    return Table(
        f"Family IV, {record['label']}: exact minimisers against the "
        f"published graph, {total} subsamples",
        columns,
        rows,
        [
            "Structural measures are means over the minimisers of a "
            "subsample, then over the subsamples. The colour part is right "
            "when every edge with an end at a colour is as in the published "
            "graph; that graph has no edge between two sensors.",
            FAILURE_NOTE,
            INDEPENDENCE_NOTE,
        ],
    )


def discordant_cell(first, second):
    """The discordant counts "a:b": the subsamples where only the first
    is right : where only the second is. The subsamples of one recording
    are not independent, so on this family no test turns the counts into
    a p-value."""
    first = np.asarray(first, dtype=bool)
    second = np.asarray(second, dtype=bool)
    if first.shape != second.shape or first.ndim != 1:
        raise ValueError("Pair one outcome of each side per subsample")
    return f"{int(np.sum(first & ~second))}:{int(np.sum(second & ~first))}"


def mcnemar_table(parts):
    """The pairs of ``PAIRS``, a column per cell: discordant counts."""
    criteria = _criteria(parts)
    rows = []
    for first, second in PAIRS:
        a, b = criteria.index(first), criteria.index(second)
        row = [f"{first} vs {second}"]
        for _, arrays, _ in parts:
            right = (_measure(arrays, "unique") == 1) & ~arrays["failed"]
            row.append(discordant_cell(right[:, a], right[:, b]))
        rows.append(row)
    return Table(
        "Family IV: paired outcomes, unique minimum = published graph, "
        "only the first right : only the second right",
        ["pair"] + [record["cell"] for _, _, record in parts],
        rows,
        [
            "Discordant counts over every subsample of the cell, a failure "
            "counting as wrong; no p-value, since the subsamples of one "
            "recording are not independent. Criteria without “hidden” see "
            "the targets.",
            INDEPENDENCE_NOTE,
        ],
    )


def criteria_tables(parts):
    """Part 1: ``parts`` is a list of (part name, arrays, record), one
    per cell."""
    tables = [
        summary_table(
            parts,
            "unique",
            "Family IV: the exact minimum is unique and is the published "
            "graph (share of subsamples)",
        ),
        summary_table(
            parts,
            "colours_right",
            "Family IV: every edge with an end at a colour is as in the "
            "published graph (share, mean over the minimisers)",
        ),
        mcnemar_table(parts),
    ]
    for part, arrays, record in parts:
        tables.append(cell_table(arrays, record))
        tables.append(
            _failure_table(
                record,
                "failures",
                f"Family IV {part}: failures (cause, count)",
            )
        )
    return tables


def check_references(search, criteria):
    """The exact minimum of each plan on each subsample of part 2 must be
    that of part 1 on the same cell: same minimum, same first minimiser."""
    arrays, record = search
    stored, stored_record = criteria
    if record["cell"] != stored_record["cell"]:
        raise ValueError("Part 2 and part 1 cover different cells")
    rows = arrays["index"]
    if not np.all(np.isin(rows, stored["index"])):
        raise ValueError("Part 2 has subsamples that part 1 lacks")
    at = np.searchsorted(stored["index"], rows)
    for number, name in enumerate(record["criteria"]):
        column = stored_record["criteria"].index(name)
        both = (
            ~arrays["reference_failed"][:, number]
            & ~stored["failed"][at, column]
        )
        minimum = arrays["reference"][
            both, number, REFERENCE_MEASURES.index("minimum")
        ]
        expected = _measure(stored, "minimum")[at[both], column]
        same = [tied(a, b) for a, b in zip(minimum, expected)]
        first = arrays["reference_first"][both, number]
        if not all(same) or not np.array_equal(
            first, stored["first_minimiser"][at[both], column]
        ):
            raise ValueError(
                f"The exact minimum of {name} in part 2 differs from part 1"
            )


def _count_median(values):
    """The median of counts, a whole number or the half between two:
    rounding it would print first hits 1 and 2 as 2. A value that is not
    a whole number is no count, and is refused."""
    values = np.asarray(values, dtype=float)
    if not np.array_equal(values, np.round(values)):
        raise ValueError("A count of a search is not a whole number")
    median = float(np.median(values))
    return f"{median:.0f}" if median.is_integer() else f"{median:.1f}"


def _search_row(arrays, config, plan, column, method):
    """The row of a method by the rule of ``FAILURE_NOTE``: the first
    three shares count a failed run as no success, the other cells are
    over the runs that finished."""

    def measure(name):
        return arrays["measures"][:, plan, column, SEARCH_MEASURES.index(name)]

    failed = arrays["failed"][:, plan, column]
    ran = np.flatnonzero(~failed)
    total = len(failed)
    hits = measure("hit_evaluations")
    first_hit, edge_cell, evaluated = "n/a", "n/a", "n/a"
    if len(ran):
        median = float(np.median(hits[ran]))
        first_hit = _counted(
            f">{config.budget}"
            if median > config.budget
            else _count_median(hits[ran]),
            len(ran),
            total,
        )
        # A run stopped by the cap on proposals has evaluated fewer than B
        # distinct graphs, and its choice is among those alone.
        evaluated = _counted(
            _count_median(measure("evaluations")[ran]), len(ran), total
        )
        sampled = method.kind in SAMPLING_KINDS
        edges = "sample_edges" if sampled else "final_edges"
        edge_cell = _counted_calibration_cell(
            arrays[edges][ran, plan, column], arrays["true_mask"][ran], total
        ) + (" (kept states)" if sampled else " (final population)")
    return [
        method.name,
        _run_share(hits <= config.budget, failed),
        first_hit,
        _run_share(measure("exact"), failed),
        _tie_cell(measure("chosen_ties")[ran], total),
        _run_share(measure("chosen_minimiser"), failed),
        edge_cell,
        _mean_cell(measure("distinct")[ran], total, 1),
        evaluated,
        _mean_cell(measure("capped")[ran], total, 2),
        int(failed.sum()),
    ]


def _settings(method):
    """The settings of a method that its name does not say."""
    if method.kind == "mh":
        return f"{method.members} chains, {method.proposal} proposal"
    if method.kind == "population mh":
        return f"{method.members} members, crossover {method.crossover:g}"
    repair = ", cyclic children repaired" if method.repair else ""
    if method.kind == "genetic crossover":
        return (
            f"population {method.members}, {method.inversions} "
            f"inversion(s){repair}"
        )
    if method.kind == "genetic diffusion":
        tests = ", effect tests" if method.effects else ""
        return (
            f"{method.members} kept, {method.candidates} candidates, move "
            f"probabilities ×{method.rates:g}{repair}{tests}"
        )
    return "from the empty graph, then from random DAGs"


SEARCH_COLUMNS = [
    "method",
    "minimum reached within B",
    "evaluations to the first hit, median",
    "choice = published graph, without a tie",
    "ties of the final choice",
    "choice is a minimiser",
    "edge frequencies: Brier / ECE",
    "distinct graphs in the final population, mean",
    "distinct graphs evaluated, median",
    "stopped by the cap",
    "failed",
]


def search_tables(arrays, record, config):
    """Part 2: a table per criterion, a row per method."""
    tables = []
    total = len(arrays["index"])
    for plan, criterion in enumerate(record["criteria"]):
        failed = arrays["reference_failed"][:, plan]

        def reference(name):
            return arrays["reference"][:, plan, REFERENCE_MEASURES.index(name)]

        # The exact minimum itself: is it unique and the published graph,
        # and how often do several graphs share it over every DAG?
        rows = [
            [
                "exact minimum",
                "—",
                "—",
                _run_share(reference("unique"), failed),
                _tie_cell(reference("minimisers")[~failed], total),
            ]
            + ["—"] * 5
            + [int(failed.sum())]
        ]
        for column, method in enumerate(config.plans[plan].methods):
            rows.append(_search_row(arrays, config, plan, column, method))
        settings = "; ".join(
            f"{m.name}: {_settings(m)}" for m in config.plans[plan].methods
        )
        tables.append(
            Table(
                f"Family IV, search on {record['label']}, {criterion}: "
                f"B = {config.budget} distinct graphs, {total} subsamples",
                SEARCH_COLUMNS,
                rows,
                [
                    "The reference is the exact minimum. A subsample where it "
                    f"is not reached counts {config.budget + 1} evaluations; "
                    "a median above B says that at least half of the runs "
                    "missed it. A run stops at B distinct graphs or at "
                    f"{config.cap} B proposals, whichever comes first, so a "
                    "run stopped by the cap has evaluated fewer than B "
                    "distinct graphs. The choice is the graph of the lowest "
                    "loss among the graphs it evaluated, at most B. When k "
                    "distinct evaluated graphs tie that loss, within the "
                    "tolerance of the exact minimum, the loss cannot choose "
                    "between them, so the choice counts as the published "
                    "graph only when k = 1, as the exact minimum counts only "
                    "when it is unique. Ties: the share of the runs with "
                    "k > 1; for the exact minimum, of the subsamples with "
                    "more than one minimiser over every DAG. Edge "
                    "frequencies of the samplers come from their states "
                    f"after the first {config.burn_in:g} of each chain, of "
                    "the other methods from the final population (members "
                    "or local minima); Brier score and expected calibration "
                    "error pool every edge of every subsample against the "
                    "published graph.",
                    FAILURE_NOTE + " Where the exact minimum failed no "
                    "method ran: a failed run of each.",
                    f"Methods: {settings}.",
                    INDEPENDENCE_NOTE,
                ],
            )
        )
    tables.append(
        _failure_table(record, "failures", "Family IV search: failures")
    )
    return tables


def check_gibbs(gibbs, search, criteria):
    """Part 3 must rest on the subsamples of part 2, find the exact minima
    of part 1 over every DAG, and repeat the samplers of part 2."""
    arrays, record = gibbs
    found, found_record = search
    stored, stored_record = criteria
    if (record["cell"], record["criteria"]) != (
        found_record["cell"],
        found_record["criteria"],
    ):
        raise ValueError("Part 3 and part 2 cover different plans")
    if not (
        np.array_equal(arrays["index"], found["index"])
        and np.array_equal(arrays["digest"], found["digest"])
    ):
        raise ValueError("Part 3 and part 2 rest on different subsamples")
    if record["cell"] != stored_record["cell"] or not np.all(
        np.isin(arrays["index"], stored["index"])
    ):
        raise ValueError("Part 1 lacks subsamples of part 3")
    at = np.searchsorted(stored["index"], arrays["index"])
    for number, name in enumerate(record["criteria"]):
        column = stored_record["criteria"].index(name)
        both = ~arrays["failed"][:, number] & ~stored["failed"][at, column]
        expected = _measure(stored, "minimum")[at[both], column]
        least = arrays["minimum"][both, number]
        if not all(tied(a, b) for a, b in zip(least, expected)):
            raise ValueError(
                f"The least loss over every DAG under {name} is not the "
                "exact minimum of part 1"
            )
        for sampler, method in enumerate(record["samplers"]):
            j = found_record["methods"].index(method)
            ran = (
                ~arrays["sampler_failed"][:, number, sampler]
                & ~found["failed"][:, number, j]
            )
            evaluations = found["measures"][
                ran, number, j, SEARCH_MEASURES.index("evaluations")
            ]
            if not (
                np.array_equal(
                    arrays["pooled_edges"][ran, number, sampler],
                    found["sample_edges"][ran, number, j],
                )
                and np.array_equal(
                    arrays["evaluations"][ran, number, sampler], evaluations
                )
            ):
                raise ValueError(
                    f"{method} under {name} in part 3 is not the run of part 2"
                )


def _frequencies(found, config, plan, column):
    """Edge frequencies of a method of part 2 as its table uses them, and
    the subsamples where it ran."""
    method = config.plans[plan].methods[column]
    edges = "sample_edges" if method.kind in SAMPLING_KINDS else "final_edges"
    ran = ~found["failed"][:, plan, column]
    return found[edges][:, plan, column], ran


def _counted(text, count, total):
    """``text`` with ``count``, the number of subsamples it rests on, when
    that is smaller than ``total`` (``FAILURE_NOTE``)."""
    return text if count == total else f"{text} [{count}]"


def _median_cell(values, total, digits=3):
    if not len(values):
        return "n/a"
    text = f"{float(np.median(values)):.{digits}f}"
    return _counted(text, len(values), total)


def _percentile_cell(values, total, percentile, digits=3):
    if not len(values):
        return "n/a"
    text = f"{np.percentile(values, percentile):.{digits}f}"
    return _counted(text, len(values), total)


def _holding_cell(holding, total):
    """For each level of pi, the median and the largest number of DAGs
    that hold it, one row of ``holding`` per subsample."""
    if not len(holding):
        return "n/a"
    text = " / ".join(
        f"{np.median(holding[:, k]):g} ({holding[:, k].max()})"
        for k in range(holding.shape[1])
    )
    return _counted(text, len(holding), total)


def _target_table(arrays, record):
    """pi itself: how much of it the published graph and the minimiser
    hold, and how widely it spreads."""
    total = len(arrays["index"])
    levels = " / ".join(f"{level:g}" for level in record["mass_levels"])
    rows = []
    for number, name in enumerate(record["criteria"]):
        ok = ~arrays["failed"][:, number]
        rows.append(
            [
                name,
                _median_cell(arrays["truth_probability"][ok, number], total),
                _mean_cell(arrays["truth_probability"][ok, number], total),
                _median_cell(
                    arrays["minimiser_probability"][ok, number], total
                ),
                _median_cell(arrays["entropy"][ok, number], total),
                _holding_cell(arrays["holding"][ok, number], total),
                int((~ok).sum()),
            ]
        )
    return Table(
        f"Family IV, pi on {record['label']}: the distribution the samplers "
        f"target, over every DAG ({total} subsamples)",
        [
            "criterion",
            "pi(published graph), median",
            "pi(published graph), mean",
            "pi(first minimiser), median",
            "entropy (nats), median",
            f"DAGs holding {levels} of pi, median (largest)",
            "failed",
        ],
        rows,
        [
            "pi(G) ∝ exp(-L(G)), L the loss of the criterion with its price "
            "gamma |G|, at temperature 1 as the samplers run; every DAG on "
            "the six variables is weighed.",
            FAILURE_NOTE,
            INDEPENDENCE_NOTE,
        ],
    )


def _gaps(arrays, found, config, plan, column, ran=True):
    """|f - p| per subsample and edge between a method's edge frequencies
    and the edge probabilities of pi, on the subsamples where both ran
    (and ``ran``), with those subsamples."""
    frequencies, done = _frequencies(found, config, plan, column)
    done = done & ~arrays["failed"][:, plan] & ran
    return done, np.abs(
        frequencies[done] - arrays["edge_probability"][done, plan]
    )


def _gap_table(arrays, record, found, config, plan):
    total = len(arrays["index"])
    rows = []
    for column, method in enumerate(config.plans[plan].methods):
        _, gap = _gaps(arrays, found, config, plan, column)
        largest, mean = gap.max(axis=1), gap.mean(axis=1)
        sampled = method.kind in SAMPLING_KINDS
        rows.append(
            [
                method.name,
                _median_cell(largest, total),
                _percentile_cell(largest, total, 90),
                _median_cell(mean, total),
                _mean_cell(largest > EDGE_GAP, total, 2),
                "kept states" if sampled else "final population",
            ]
        )
    name = record["criteria"][plan]
    return Table(
        f"Family IV, pi on {record['label']}, {name}: edge frequencies of "
        "each method against the exact edge probabilities of pi",
        [
            "method",
            "largest |f − p|, median",
            "largest |f − p|, 90th percentile",
            "mean |f − p|, median",
            f"share with largest |f − p| > {EDGE_GAP:g}",
            "frequencies from",
        ],
        rows,
        [
            "f: edge frequencies of the method as the search table uses them "
            "(samplers: states after the burn-in; the others: final "
            "population); p: the probability of the edge under pi. Largest "
            "and mean over the 30 edges of a subsample, then median and "
            "90th percentile over the subsamples.",
            FAILURE_NOTE,
            INDEPENDENCE_NOTE,
        ],
    )


def _calibration_table(arrays, record, found, config):
    """Brier score and expected calibration error against the published
    graph: pi itself, then every method as in the search table."""
    truth = found["true_mask"]
    total = len(arrays["index"])
    rows = [["exact pi"]]
    for number in range(len(record["criteria"])):
        ok = ~arrays["failed"][:, number]
        rows[0].append(
            _counted_calibration_cell(
                arrays["edge_probability"][ok, number], truth[ok], total
            )
        )
    for column, method in enumerate(config.plans[0].methods):
        row = [method.name]
        for number in range(len(record["criteria"])):
            frequencies, ran = _frequencies(found, config, number, column)
            row.append(
                _counted_calibration_cell(frequencies[ran], truth[ran], total)
            )
        rows.append(row)
    return Table(
        f"Family IV, pi on {record['label']}: edge probabilities of pi and "
        "edge frequencies of the methods against the published graph, "
        "Brier / ECE",
        ["edge probabilities of"]
        + [f"{name}: Brier / ECE" for name in record["criteria"]],
        rows,
        [
            "Every edge of every subsample pooled, as in the search tables; "
            "a sampler of pi at its best scores as pi does.",
            FAILURE_NOTE,
            INDEPENDENCE_NOTE,
        ],
    )


def _chains_table(arrays, record, found, config):
    """Samplers far from pi: do their chains disagree, or do all of them
    miss pi in the same way?"""
    total = len(arrays["index"])
    rows = []
    for number, name in enumerate(record["criteria"]):
        for sampler, method in enumerate(record["samplers"]):
            column = [m.name for m in config.plans[number].methods].index(
                method
            )
            done, gap = _gaps(
                arrays,
                found,
                config,
                number,
                column,
                ~arrays["sampler_failed"][:, number, sampler],
            )
            far = np.flatnonzero(done)[gap.max(axis=1) > EDGE_GAP]
            started = arrays["chain_kept"][far, number, sampler] > 0
            chains = arrays["chain_edges"][far, number, sampler]
            probability = arrays["edge_probability"][far, number][:, None]
            alone = np.abs(chains - probability).max(axis=2)
            every = np.where(started, alone, np.inf).min(axis=1) > EDGE_GAP
            high = np.where(started[..., None], chains, -np.inf).max(axis=1)
            low = np.where(started[..., None], chains, np.inf).min(axis=1)
            spread = (high - low).max(axis=1)
            rows.append(
                [
                    name,
                    method,
                    f"{len(far)} of {int(done.sum())}",
                    int(np.sum(spread > EDGE_GAP)),
                    int(np.sum(every)),
                    _median_cell(spread, len(far)),
                ]
            )
    return Table(
        f"Family IV, pi on {record['label']}: samplers with an edge "
        f"frequency more than {EDGE_GAP:g} from pi, and their chains "
        f"({total} subsamples)",
        [
            "criterion",
            "sampler",
            f"subsamples with largest |f − p| > {EDGE_GAP:g}",
            f"of these, two chains differ by > {EDGE_GAP:g} on an edge",
            f"of these, every chain alone > {EDGE_GAP:g} from pi",
            "spread between chains, median over these",
        ],
        rows,
        [
            "The samplers ran once more from the streams of part 2, keeping "
            "the states of each chain (population MH: of each member) after "
            "its burn-in; pooled, they give the frequencies of part 2 "
            "exactly. Spread: the largest difference between two chains in "
            "the frequency of one edge.",
            INDEPENDENCE_NOTE,
        ],
    )


def gibbs_tables(arrays, record, found, config):
    """Part 3: pi itself, each method against pi, Brier and ECE, and the
    chains of the samplers that miss pi."""
    return (
        [_target_table(arrays, record)]
        + [
            _gap_table(arrays, record, found, config, plan)
            for plan in range(len(record["criteria"]))
        ]
        + [
            _calibration_table(arrays, record, found, config),
            _chains_table(arrays, record, found, config),
            _failure_table(record, "failures", "Family IV pi: failures"),
        ]
    )


# ---------------------------------------------------------------------
# Part 4: the price of an edge

# The criteria that the paper proposes, as part 4 names its likelihoods:
# pooled when the place of an intervention is known, the noise variance
# per regime when it is hidden.
PROPOSED = ("pooled", "regime, hidden")


def choose_factor(shares, distances, factors, default=DEFAULT_FACTOR, *, ran):
    """The factor of ``factors`` that the rule of the baselines
    (``baselines.best_setting``) takes among those at which the method ran
    on a tuning subsample (``ran``, one flag per factor): the largest
    share of right answers, then the smallest mean distance to the truth,
    then ``default``, then the first in ``factors``. Shares and distances
    are means over the same tuning subsamples, one per factor."""
    return best_setting(shares, distances, factors, default, ran=ran)


@dataclass(frozen=True, eq=False)
class PriceCurve:
    """A method at every factor of ``factors`` on the subsamples ``index``
    (with their ``digest``), the tuning subsamples or not. ``right``
    holds, per subsample and factor, whether its answer is the published
    graph with every edge directed; ``distance`` the structural Hamming
    distance of its answer to that graph, a failure counting as wrong at
    the largest distance; ``failed`` where the method failed; ``answer``
    says what the method answers; ``part`` names the stored part the
    curve comes from, for the errors."""

    method: str
    answer: str
    tuning: bool
    factors: tuple
    right: np.ndarray
    distance: np.ndarray
    failed: np.ndarray
    index: np.ndarray
    digest: np.ndarray
    part: str = ""

    def __post_init__(self):
        name = self.name
        shape = (len(self.index), len(self.factors))
        if {self.right.shape, self.distance.shape, self.failed.shape} != {
            shape
        }:
            raise ValueError(f"{name}: one value per subsample, factor")
        if self.right.dtype != bool or not np.isfinite(self.distance).all():
            raise ValueError(f"{name}: an answer or distance is unset")
        if self.failed.dtype != bool or (self.right & self.failed).any():
            raise ValueError(f"{name}: a failure counted as right")
        if len(self.digest) != len(self.index):
            raise ValueError(f"{name}: one digest per subsample")
        # Curves are paired by subsample index, so a second row with one
        # index would leave the pairing to the order of the rows.
        values, counts = np.unique(self.index, return_counts=True)
        if (counts > 1).any():
            raise ValueError(
                f"{name} holds subsample {values[counts > 1][0]} twice"
            )
        # A blank digest marks a subsample that could not be drawn. It
        # holds no rows, so an answer there would be counted on no data.
        blank = np.array([str(d) == "" for d in self.digest.tolist()])
        answered = blank & ~self.failed.all(axis=1)
        if answered.any():
            raise ValueError(
                f"{name}: subsample {self.index[answered][0]} could not be "
                "drawn, yet a run on it did not fail"
            )

    @property
    def name(self):
        """The method and the stored part of the curve, as errors name
        them."""
        return f"{self.method} ({self.part})" if self.part else self.method

    def at(self, factor):
        """Right answers at ``factor``, one per subsample."""
        return self.right[:, self.factors.index(factor)]


def price_curve(
    method, answer, tuning, factors, outcomes, nodes, arrays, part=""
):
    """The ``PriceCurve`` of one method from its ``outcomes`` (right,
    distance, failed), one row per subsample of ``arrays``, the arrays of
    the stored ``part``: a failure counts as wrong at the largest
    distance, every pair of the ``nodes`` wrong, as
    ``baselines.tuning_summary`` counts it."""
    right, distance, failed = outcomes
    return PriceCurve(
        method,
        answer,
        tuning,
        tuple(factors),
        right & ~failed,
        np.where(failed, nodes * (nodes - 1) / 2, distance),
        np.asarray(failed, dtype=bool),
        arrays["index"],
        arrays["digest"],
        part,
    )


def criterion_curves(arrays, record, config, part=""):
    """``PriceCurve`` of every likelihood of a part 4 with its
    ``PriceConfig``, the stored ``part``: right when the exact minimum is
    unique and is the published graph; the distance is the mean over the
    minimisers."""
    names = record["criteria"]
    found = {}
    for likelihood in config.likelihoods:
        columns = [names.index(likelihood.at(f).name) for f in config.factors]
        outcomes = (
            _measure(arrays, "unique")[:, columns] == 1,
            _measure(arrays, "hamming")[:, columns],
            arrays["failed"][:, columns],
        )
        found[likelihood.name] = price_curve(
            likelihood.name,
            "unique minimiser",
            config.tuning,
            config.factors,
            outcomes,
            len(config.cell.variables),
            arrays,
            part,
        )
    return found


def _stable_share(arrays, record, likelihood):
    """The share of subsamples where the likelihood with W, at c = 1, has
    the published graph as its unique exact minimum."""
    column = record["criteria"].index(likelihood.with_stability().name)
    return _criterion_cell(arrays, column, "unique")


def check_prices(prices, criteria):
    """Part 4 on the subsamples of part 1 must draw the same subsamples,
    and each of its columns that is a criterion of part 1 must give the
    same failures, measures and first minimisers to the last bit: the
    same rows, resampling weights and local scores, the same price."""
    arrays, record = prices
    stored, stored_record = criteria
    if record["cell"] != stored_record["cell"] or record["tuning"]:
        raise ValueError("Part 4 is not on the subsamples of this part 1")
    where = {int(i): row for row, i in enumerate(stored["index"])}
    lacking = [int(i) for i in arrays["index"] if int(i) not in where]
    if lacking:
        raise ValueError(f"Part 1 lacks the subsamples {lacking} of part 4")
    at = np.array([where[int(i)] for i in arrays["index"]], dtype=int)
    if not np.array_equal(arrays["digest"], stored["digest"][at]):
        raise ValueError("Part 4 and part 1 drew different subsamples")
    for number, name in enumerate(record["part_1"]):
        if name is None:
            continue
        column = stored_record["criteria"].index(name)
        same = (
            np.array_equal(
                arrays["failed"][:, number], stored["failed"][at, column]
            )
            and np.array_equal(
                arrays["measures"][:, number],
                stored["measures"][at, column],
                equal_nan=True,
            )
            and np.array_equal(
                arrays["first_minimiser"][:, number],
                stored["first_minimiser"][at, column],
            )
        )
        if not same:
            raise ValueError(
                f"{record['criteria'][number]} of part 4 differs from "
                f"{name} of part 1"
            )


def _matched(index, digest, other_index, other_digest, names):
    """The row of the other side for each subsample of one side, matched
    by subsample number: both sides must hold the same numbers, each once,
    and the same digest at each. A subsample that could not be drawn has a
    blank digest on both sides, and its runs failed on both. ``names``
    (this side, the other side) name the sides in an error."""
    first, second = names
    rows = []
    for name, numbers in ((first, index), (second, other_index)):
        where = {}
        for row, number in enumerate(np.asarray(numbers).tolist()):
            if number in where:
                raise ValueError(f"{name} holds subsample {number} twice")
            where[number] = row
        rows.append(where)
    mine, theirs = rows
    for one, other, (name, other_name) in (
        (mine, theirs, names),
        (theirs, mine, names[::-1]),
    ):
        lacking = [number for number in one if number not in other]
        if lacking:
            raise ValueError(
                f"{other_name} lacks subsample {lacking[0]} of {name}"
            )
    numbers = np.asarray(index).tolist()
    at = np.array([theirs[number] for number in numbers], dtype=int)
    for number, mine_digest, their_digest in zip(
        numbers, np.asarray(digest), np.asarray(other_digest)[at]
    ):
        if str(mine_digest) != str(their_digest):
            raise ValueError(
                f"{first} and {second} hold other data as subsample {number}"
            )
    return at


def _subsamples(curves):
    """The digests of the subsamples of ``curves``, the curves of one side
    of a choice of price: every curve must hold the subsamples of the
    first, matched by number and digest (``_matched``), since its shares
    stand beside theirs. A subsample that could not be drawn holds no rows
    and gives no digest."""
    first, *others = curves
    for curve in others:
        _matched(
            first.index,
            first.digest,
            curve.index,
            curve.digest,
            (first.name, curve.name),
        )
    return frozenset(first.digest.tolist()) - {""}


def chosen_factors(tuning, evaluation, part):
    """{method: the factor that ``choose_factor`` takes on its tuning
    curve}. ``tuning`` and ``evaluation`` map the same methods to their
    curves on the tuning and on the evaluation subsamples, every curve of
    a side on the same subsamples (``_subsamples``); no subsample may be
    both, so nothing of the evaluation enters a choice. A method that
    failed on every tuning subsample at every factor has no chosen factor,
    and taking the default would label it chosen: that is an error naming
    the method and ``part``, the tuning subsamples."""
    if list(tuning) != list(evaluation):
        raise ValueError("The tuning and the evaluation hold other methods")
    if not tuning:
        raise ValueError(f"No method to choose a price for on {part}")
    if not all(curve.tuning for curve in tuning.values()) or any(
        curve.tuning for curve in evaluation.values()
    ):
        raise ValueError("A price is chosen on tuning curves only")
    shared = _subsamples(tuning.values()) & _subsamples(evaluation.values())
    if shared:
        raise ValueError(
            f"{len(shared)} tuning subsamples are evaluation subsamples"
        )
    chosen = {}
    for method, curve in tuning.items():
        if curve.factors != evaluation[method].factors:
            raise ValueError(f"{method}: other factors in the evaluation")
        ran = ~curve.failed.all(axis=0)
        if not ran.any():
            raise ValueError(
                f"{method} failed on every subsample of {part} at every "
                "price, so no price is chosen for it"
            )
        chosen[method] = choose_factor(
            curve.right.mean(axis=0),
            curve.distance.mean(axis=0),
            curve.factors,
            ran=ran,
        )
    return chosen


def _share(curve, factor):
    """The share of right answers of ``curve`` at ``factor``, a failure
    counting as wrong, with the number of failures (``FAILURE_NOTE``)."""
    at = curve.factors.index(factor)
    return _run_share(curve.right[:, at].astype(float), curve.failed[:, at])


def _paired(curve, other):
    """Rows of ``other`` on the subsamples of ``curve``: both must hold
    the same subsamples, matched by number and digest (``_matched``). A
    subsample that could not be drawn has a blank digest on both sides
    and is a failed run of both, paired with itself like any other."""
    return _matched(
        curve.index,
        curve.digest,
        other.index,
        other.digest,
        (curve.name, other.name),
    )


def _marked(text, factor, chosen):
    """``text`` with * after its values, before a count in brackets, when
    ``factor`` is the chosen one."""
    if factor != chosen:
        return text
    values, bracket, count = text.partition(" [")
    return f"{values}*{bracket}{count}"


def evaluation_curve_rows(evaluation, chosen, extra=None, answers=False):
    """A row per method: its share of right answers at every factor, the
    chosen factor marked, after the method's answer when ``answers``;
    then the ``extra`` cells of the method."""
    rows = []
    for method, curve in evaluation.items():
        cells = [
            _marked(_share(curve, factor), factor, chosen[method])
            for factor in curve.factors
        ]
        head = [method, curve.answer] if answers else [method]
        rows.append(head + cells + list((extra or {}).get(method, ())))
    return rows


def tuning_curve_rows(tuning, chosen):
    """A row per method: share / mean distance at every factor on the
    tuning subsamples, the values that the choice compares (a failure
    wrong at the largest distance) with the number of failures, the
    chosen factor marked."""
    rows = []
    for method, curve in tuning.items():
        shares = curve.right.mean(axis=0)
        distances = curve.distance.mean(axis=0)
        cells = []
        for factor, share, distance, failures in zip(
            curve.factors, shares, distances, curve.failed.sum(axis=0)
        ):
            text = f"{share:.3f} / {distance:.2f}"
            if failures:
                text += f" [{failures} failed]"
            cells.append(_marked(text, factor, chosen[method]))
        rows.append([method] + cells)
    return rows


def choice_rows(tuning, evaluation, chosen, rivals=(), extra=None):
    """A row per method: on the evaluation subsamples the share of right
    answers at the price declared in advance and at plain BIC
    (``DECLARED_COLUMNS``); then the factor chosen on the tuning
    subsamples, the share there and the share on the evaluation subsamples
    at that factor (``CHOICE_COLUMNS``); then, for each method of
    ``rivals``, the discordant counts of the rival against this method,
    both at the declared price, on the evaluation subsamples paired by
    index (``_paired``); then ``extra`` cells."""
    rows = []
    for method, curve in evaluation.items():
        factor = chosen[method]
        tests = []
        for rival in rivals:
            if rival == method:
                tests.append("—")
                continue
            theirs = evaluation[rival]
            paired = theirs.at(DECLARED_FACTOR)[_paired(curve, theirs)]
            tests.append(discordant_cell(paired, curve.at(DECLARED_FACTOR)))
        rows.append(
            [
                method,
                _share(curve, DECLARED_FACTOR),
                _share(curve, DEFAULT_FACTOR),
                f"{factor:g}",
                _share(tuning[method], factor),
                _share(curve, factor),
            ]
            + tests
            + list((extra or {}).get(method, ()))
        )
    return rows


# The price declared before any result was seen gives the headline; the
# price chosen on the tuning subsamples stands beside it. Those are other
# draws of rows from the same recordings and share most rows with the
# evaluation subsamples, so the chosen price is not held out.
DECLARED_COLUMNS = [
    f"right at c = {DECLARED_FACTOR:g}, declared in advance",
    f"right at c = {DEFAULT_FACTOR:g}, plain BIC",
]
CHOICE_COLUMNS = [
    "c chosen on other subsamples of the same recording",
    "right at that c, on those subsamples",
    "right at that c, evaluation subsamples (sharing rows with those)",
]


def choice_note(answer):
    """How the prices of a table of choices are read, for its notes;
    ``answer`` says what counts as a right answer."""
    return (
        "The headline is the total price of an edge declared in advance, "
        f"c = {DECLARED_FACTOR:g} times the BIC price ln(m)/2. Beside it, "
        "the c chosen for each method on the tuning subsamples of its cell: "
        "other draws of rows from the same recordings, which share most "
        "rows with the evaluation subsamples, so the chosen c is not held "
        "out and its share on the evaluation subsamples is optimistic. The "
        f"rule: the largest share of right answers ({answer}), then the "
        "smallest mean structural Hamming distance to the published graph, "
        "then plain BIC (c = 1), then the smaller c; a failure counts as "
        "wrong at the largest distance, and a c at which the method failed "
        "on every tuning subsample cannot be chosen; the rule that tunes "
        "the literature baselines (baselines.best_setting)."
    )


UNIQUE_ANSWER = "the exact minimum is unique and is the published graph"


def price_tables(prices, criteria_parts):
    """Part 4: ``prices`` holds (cell, evaluation, tuning), each part as
    (arrays, record, config); the evaluation part is checked against part
    1 of its cell when ``criteria_parts`` has it."""
    stored = {
        record["cell"]: (arrays, record)
        for _, arrays, record in criteria_parts
    }
    curves, choices, failures = [], [], []
    for cell, evaluation, tuning in prices:
        arrays, record, config = evaluation
        if cell in stored:
            check_prices((arrays, record), stored[cell])
        found = criterion_curves(*evaluation)
        tuned = criterion_curves(*tuning)
        chosen = chosen_factors(
            tuned, found, f"the tuning part of the cell {cell}"
        )
        stable = {
            item.name: [_stable_share(arrays, record, item)]
            for item in config.likelihoods
        }
        factors = [f"c = {factor:g}" for factor in config.factors]
        checked = (
            "the columns that are criteria of part 1 repeat it, as checked "
            "on every subsample"
            if cell in stored
            else "part 1 is not loaded, so they are not checked against it"
        )
        curves.append(
            Table(
                f"Family IV, {record['label']}: the exact minimum is unique "
                "and is the published graph, at every total price c of an "
                f"edge ({len(arrays['index'])} subsamples)",
                ["likelihood"] + factors + ["W, c = 1"],
                evaluation_curve_rows(found, chosen, stable),
                [
                    "Share of subsamples, a failure counting as wrong, "
                    "[k failed] the failures; * marks the c chosen on the "
                    "tuning subsamples, other draws from the same "
                    "recordings. c = 1 is the likelihood as it is (plain "
                    "BIC), c = 2 the price declared in advance, that of the "
                    "“+ 2γ” criteria of part 1, and the column W the "
                    "likelihood with the stability term at c = 1; "
                    f"{checked}.",
                    INDEPENDENCE_NOTE,
                ],
            )
        )
        curves.append(
            Table(
                f"Family IV, {record['label']}: the tuning subsamples "
                f"({len(tuning[0]['index'])})",
                ["likelihood"] + factors,
                tuning_curve_rows(tuned, chosen),
                [
                    f"Share of subsamples where {UNIQUE_ANSWER} / mean "
                    "structural Hamming distance of the minimisers, "
                    "[k failed] the failures; * marks the chosen c.",
                    choice_note(UNIQUE_ANSWER),
                ],
            )
        )
        choices += [
            [cell] + row
            for row in choice_rows(tuned, found, chosen, extra=stable)
        ]
        for (part_arrays, part_record, _), kind in (
            (tuning, "tuning"),
            (evaluation, "evaluation"),
        ):
            failures.append(
                _failure_table(
                    part_record,
                    "failures",
                    f"Family IV prices, {cell}, {kind}: failures "
                    "(cause, count)",
                )
            )
    choice = Table(
        "Family IV: the price of an edge declared in advance, and the price "
        "chosen on the tuning subsamples",
        ["cell", "likelihood"]
        + DECLARED_COLUMNS
        + CHOICE_COLUMNS
        + ["W, c = 1"],
        choices,
        [choice_note(UNIQUE_ANSWER), FAILURE_NOTE, INDEPENDENCE_NOTE],
    )
    return curves + [choice] + failures


def joint_price_table(title, cells, notes=()):
    """The paper's criteria and the literature baselines in one table, a
    row per cell and method: the curve on the evaluation subsamples, the
    choice on the tuning subsamples and the discordant counts of each
    criterion of ``PROPOSED`` against the method at the price declared in
    advance. ``cells`` holds (label, tuning, evaluation) per cell, mapping
    every method of both sides to its ``PriceCurve``; every curve rests on
    one grid of prices."""
    rows, grids = [], set()
    declared = len(DECLARED_COLUMNS)
    for label, tuning, evaluation in cells:
        chosen = chosen_factors(
            tuning, evaluation, f"the tuning parts of {label}"
        )
        grids |= {curve.factors for curve in evaluation.values()}
        missing = [method for method in PROPOSED if method not in evaluation]
        if missing:
            raise ValueError(f"{label}: no curve of {missing}")
        curves = evaluation_curve_rows(evaluation, chosen, answers=True)
        choices = choice_rows(tuning, evaluation, chosen, PROPOSED)
        # The shares at the declared price and at plain BIC are columns of
        # the curve already.
        rows += [
            [label] + curve + choice[1 + declared :]
            for curve, choice in zip(curves, choices, strict=True)
        ]
    if len(grids) != 1:
        raise ValueError(f"The methods ran on other prices: {sorted(grids)}")
    (factors,) = grids
    return Table(
        f"{title}: every method at every price of an edge, c = "
        f"{DECLARED_FACTOR:g} declared in advance, and the price chosen on "
        "other subsamples of the same recording",
        ["cell", "method", "answer"]
        + [f"c = {factor:g}" for factor in factors]
        + CHOICE_COLUMNS
        + [
            f"{method} : this method, c = {DECLARED_FACTOR:g}"
            for method in PROPOSED
        ],
        rows,
        [
            "Columns c: share of the evaluation subsamples with a right "
            "answer, a failure counting as wrong, [k failed] the failures; "
            "a subsample that could not be drawn is a failed run of every "
            "method. * marks the c chosen on the tuning subsamples. c is "
            "the multiple of the BIC price: c γ per edge for a criterion, "
            "the BIC penalty times c for a baseline.",
            choice_note("each method's own answer, see the notes"),
            "Last columns: evaluation subsamples where only the proposed "
            "criterion is right : where only this method is, both at the "
            "declared price, a subsample of one method paired with the same "
            "subsample of the other; discordant counts without a p-value, "
            "since the subsamples of one recording are not independent.",
            *notes,
        ],
    )


# ---------------------------------------------------------------------
# Part 5: the shift of each regime

SHIFT_LABELS = {
    SHARED_SHIFT: "shared: one intercept per node",
    OWN_SHIFT: "own: an intercept per regime",
}
SHIFT_NOTE = (
    "The regime likelihood with the targets hidden: a noise variance per "
    "regime and coefficients that the regimes share; no regime is said to "
    "act on any node, so every regime enters the fit of every node. Shared "
    "shift: one intercept per node for all regimes, the criterion “regime, "
    "hidden” of part 4. Own shift: an intercept per regime, the same score "
    "on the rows with every regime centred by its own mean, the likelihood "
    "of GnIES with every variable declared intervened. c multiplies the "
    "BIC price of an edge, ln(N)/2 with N all rows of the subsample."
)


def _finished(part, index, values, failed, what):
    """``values`` of the runs that did not fail, a row per subsample
    numbered by ``index``. A failed fit stores NaN and sets its flag; a
    value that is not finite without the flag would print as nan or count
    as no success unseen, so it is an error naming the part, the
    subsample and the value."""
    values = np.asarray(values, dtype=float)
    failed = np.asarray(failed, dtype=bool)
    flat = values.reshape(len(values), int(np.prod(values.shape[1:])))
    bad = ~np.isfinite(flat)
    missing = np.flatnonzero(~failed & bad.any(axis=1))
    if len(missing):
        row = missing[0]
        raise ValueError(
            f"{part}, subsample {int(index[row])}: {what} is "
            f"{flat[row][bad[row]][0]} in a run not marked failed"
        )
    return values[~failed]


def _shift_measure(part, arrays, record, name, number, column):
    """The measure ``name`` of shift ``number`` at factor ``column`` of
    part 5 on every subsample, NaN where that run failed
    (``_finished``)."""
    values = _measure(arrays, name)[:, number, column]
    _finished(
        part,
        arrays["index"],
        values,
        arrays["failed"][:, number, column],
        f"the measure {name} under the {record['shifts'][number]} shift at "
        f"c = {record['factors'][column]:g}",
    )
    return values


COMPARED = ("failed", "measures", "first_minimiser")


def check_shifts(shift, prices, names):
    """On every subsample, the shared shift of part 5 at every factor of
    its grid must be the column "regime ×c, hidden" of part 4 to the last
    bit: the same failure flag, the same bytes of every measure (the exact
    minimum and J(truth) among them) and the same first minimiser, since
    both rest on the same rows, resampling weights and local scores; a
    missing measure only in a run that both mark failed. ``names`` (part
    5, part 4) name the parts in an error."""
    arrays, record = shift
    stored, stored_record = prices
    cell = record["cell"]
    if stored_record["cell"] != cell or stored_record["tuning"]:
        raise ValueError(f"{names[1]} is not on the subsamples of {names[0]}")
    # The notes say that every price of the grid was compared: the columns
    # must be the grid, one per factor and in its order.
    grid = [LIKELIHOOD.at(factor).name for factor in record["factors"]]
    if list(record["criteria"]) != grid:
        raise ValueError(
            f"{names[0]} names its columns {record['criteria']}, not one "
            f"per factor of its grid: {grid}"
        )
    for key in COMPARED:
        if arrays[key].shape[2] != len(grid):
            raise ValueError(
                f"{names[0]} holds {arrays[key].shape[2]} columns of {key} "
                f"for the {len(grid)} factors of its grid"
            )
    at = _matched(
        arrays["index"],
        arrays["digest"],
        stored["index"],
        stored["digest"],
        names,
    )
    shared = record["shifts"].index(SHARED_SHIFT)
    for column, name in enumerate(grid):
        if name not in stored_record["criteria"]:
            raise ValueError(f"{names[1]} has no column {name}")
        theirs = stored_record["criteria"].index(name)
        mine = {key: arrays[key][:, shared, column] for key in COMPARED}
        other = {key: stored[key][at, theirs] for key in COMPARED}
        for row, index in enumerate(arrays["index"].tolist()):
            # Bytes, not numbers: -0.0 is not 0.0 and every NaN is the
            # NaN of the other part.
            if any(
                mine[key][row].dtype != other[key][row].dtype
                or mine[key][row].tobytes() != other[key][row].tobytes()
                for key in COMPARED
            ):
                raise ValueError(
                    f"Cell {cell}, subsample {index}: {name} under the "
                    f"shared shift in {names[0]} differs from {names[1]}"
                )
            if (
                not mine["failed"][row]
                and np.isnan(mine["measures"][row]).any()
            ):
                raise ValueError(
                    f"Cell {cell}, subsample {index}: {name} under the "
                    f"shared shift misses a measure in {names[0]} and "
                    f"{names[1]}, which do not mark the run failed"
                )


def _spread_cell(values, count, total):
    """Smallest / median / largest of ``values``, which rest on ``count``
    subsamples of ``total``."""
    if not count:
        return "n/a"
    text = (
        f"{np.min(values):.2f} / {np.median(values):.2f} / "
        f"{np.max(values):.2f}"
    )
    return _counted(text, count, total)


def target_table(shifts):
    """S1: per cell and kind of experiment, what the experiments of that
    kind change in their target, from the moments of every regime that
    part 5 keeps."""
    rows = []
    for part, arrays, record, _, _ in shifts:
        variables, total = record["variables"], len(arrays["index"])
        if any(len(found) != 1 for found in record["targets"]):
            raise ValueError(
                f"{part}: an experiment has other than one target"
            )
        drawn = np.array([str(digest) != "" for digest in arrays["digest"]])
        mean, std = arrays["regime_mean"][drawn], arrays["regime_std"][drawn]
        if not (np.isfinite(mean).all() and np.isfinite(std).all()):
            raise ValueError(
                f"{part}: a moment of a drawn subsample is missing"
            )
        # Experiment e is regime e + 1, regime 0 the reference; the note
        # counts the regimes of the fits so.
        nodes = [variables.index(found[0]) for found in record["targets"]]
        for key in ("regime_mean", "regime_std"):
            if arrays[key].shape[1] != len(nodes) + 1:
                raise ValueError(
                    f"{part}: {key} holds {arrays[key].shape[1]} regimes "
                    f"for {len(nodes)} experiments and the reference"
                )
        regimes = np.arange(1, len(nodes) + 1)
        count = int(drawn.sum())
        moved = ratio = np.full(len(nodes), np.nan)
        if count:
            reference_mean = mean[:, 0, nodes]
            reference_std = std[:, 0, nodes]
            moved = (mean[:, regimes, nodes] - reference_mean) / reference_std
            ratio = std[:, regimes, nodes] / reference_std
            moved, ratio = moved.mean(axis=0), ratio.mean(axis=0)
        kinds = np.array(record["kinds"])
        for kind in KINDS:
            chosen = np.flatnonzero(kinds == kind)
            if not len(chosen):
                continue
            targets = sorted(
                {record["targets"][e][0] for e in chosen}, key=variables.index
            )
            rows.append(
                [
                    record["cell"],
                    kind,
                    len(chosen),
                    ", ".join(targets),
                    _spread_cell(moved[chosen], count, total),
                    _spread_cell(ratio[chosen], count, total),
                ]
            )
    experiments = [len(record["targets"]) for _, _, record, _, _ in shifts]
    return Table(
        "Family IV: what an experiment changes in its target, the shift of "
        "the mean and the ratio of the standard deviation to the reference, "
        "smallest / median / largest over the experiments of a kind",
        [
            "cell",
            "kind of experiment",
            "experiments",
            "targets",
            "(mean − reference mean) / reference sd",
            "sd / reference sd",
        ],
        rows,
        [
            "Per experiment, the mean over the subsamples of the shift of the "
            "target's mean from its mean in the reference, in standard "
            "deviations of the reference, and of the ratio of the target's "
            "standard deviation to the one in the reference (n − 1 in the "
            "denominator); then the smallest, the median and the largest "
            "over the experiments of the kind. The target of an experiment "
            "on a colour is that colour, of an experiment on a sensor "
            "parameter the sensor that the parameter acts on. The moments "
            "are those of the rows of each subsample standardised by the "
            "reference, every regime centred and scaled by the mean and the "
            "standard deviation of the reference rows of the subsample, "
            "before the own shift of a regime is removed: the shared shift "
            "reads these rows, the own shift reads them with every regime "
            "centred by its own mean.",
            "Cells: "
            + "; ".join(record["label"] for _, _, record, _, _ in shifts)
            + ". The regimes that a label counts are the experiments of each "
            f"cell ({', '.join(str(n) for n in experiments)}); with the "
            "reference regime every fit holds one more "
            f"({', '.join(str(n + 1) for n in experiments)}). A subsample "
            "that could not be drawn is left out, [k] the number drawn when "
            "it is smaller.",
            INDEPENDENCE_NOTE,
        ],
    )


def _grid(shifts, key):
    found = {tuple(record[key]) for _, _, record, _, _ in shifts}
    if len(found) != 1:
        raise ValueError(f"The parts of part 5 hold other {key}: {found}")
    return list(next(iter(found)))


def _share_distance_cell(arrays, number, column):
    """The cell "share / mean structural Hamming distance" of the exact
    minimisers of one shift and factor, by the rule of ``FAILURE_NOTE``:
    the share counts a failed run as no success, the distance is over the
    runs that finished, [k failed] the failures."""
    failed = arrays["failed"][:, number, column]
    share = _run_share(_measure(arrays, "unique")[:, number, column], failed)
    # The failures stand in one bracket after both values.
    values, bracket, count = share.partition(" [")
    finished = _measure(arrays, "hamming")[~failed, number, column]
    if not np.isfinite(finished).all():
        raise ValueError("A value of a variant that ran is missing")
    distance = f"{np.mean(finished):.2f}" if len(finished) else "n/a"
    return f"{values} / {distance}{bracket}{count}"


def shift_curve_table(shifts, notes):
    """S2: the exact minimum is unique and is the published graph, a row
    per cell and shift, a column per factor."""
    factors = _grid(shifts, "factors")
    rows = []
    for part, arrays, record, _, _ in shifts:
        for number, shift in enumerate(record["shifts"]):
            for column in range(len(factors)):
                for name in ("unique", "hamming"):
                    _shift_measure(part, arrays, record, name, number, column)
            rows.append(
                [record["cell"], SHIFT_LABELS[shift]]
                + [
                    _share_distance_cell(arrays, number, column)
                    for column in range(len(factors))
                ]
            )
    return Table(
        "Family IV: the exact minimum of the regime likelihood with the "
        "targets hidden is unique and is the published graph, shared and own "
        "shift of each regime, at every total price c of an edge",
        ["cell", "shift"] + [f"c = {factor:g}" for factor in factors],
        rows,
        [
            "Share of subsamples / mean structural Hamming distance between "
            "the minimisers and the published graph (a mean over the "
            "minimisers of a subsample, then over the subsamples that "
            "finished); c = 1 is plain BIC, c = 2 the price declared in "
            "advance.",
            SHIFT_NOTE,
            *notes,
            "Cells: "
            + "; ".join(
                f"{record['label']}, {len(arrays['index'])} subsamples"
                for _, arrays, record, _, _ in shifts
            )
            + ".",
            FAILURE_NOTE,
            INDEPENDENCE_NOTE,
        ],
    )


def _shift_cells(part, arrays, record, number, column):
    """What the minimisers of one shift hold at one factor, the cells of
    ``SHIFT_PAIR_CELLS``."""
    failed = arrays["failed"][:, number, column]
    total = len(failed)

    def value(name):
        return _shift_measure(part, arrays, record, name, number, column)

    def finished(name):
        return value(name)[~failed]

    gap = finished("truth_loss") - finished("minimum")
    gap_cell = "n/a"
    if len(gap):
        gap_cell = _counted(
            f"{np.mean(gap):.2f} / {np.median(gap):.2f}", len(gap), total
        )
    return [
        _run_share(value("colours_right"), failed),
        _mean_cell(finished("sensor_edges"), total, 2),
        gap_cell,
        _mean_cell(finished("edges"), total, 2),
    ]


def _shift_right(part, arrays, record, number, column):
    """Per subsample, whether the exact minimum of shift ``number`` at
    factor ``column`` is unique and is the published graph, a failure
    counting as wrong."""
    unique = _shift_measure(part, arrays, record, "unique", number, column)
    return (unique == 1) & ~arrays["failed"][:, number, column]


SHIFT_PAIR_CELLS = [
    "colour part right",
    "sensor–sensor edges",
    "J(truth) − min J, mean / median",
    "edges",
]


def shift_pair_table(shifts, notes):
    """S3: per cell, at plain BIC and at the price declared in advance,
    the two shifts paired on each subsample, and what each one's
    minimisers hold."""
    factors = _grid(shifts, "factors")
    rows = []
    for part, arrays, record, _, _ in shifts:
        shared = record["shifts"].index(SHARED_SHIFT)
        own = record["shifts"].index(OWN_SHIFT)
        for factor in (DEFAULT_FACTOR, DECLARED_FACTOR):
            column = factors.index(factor)
            rows.append(
                [
                    record["cell"],
                    f"{factor:g}",
                    discordant_cell(
                        _shift_right(part, arrays, record, shared, column),
                        _shift_right(part, arrays, record, own, column),
                    ),
                ]
                + _shift_cells(part, arrays, record, shared, column)
                + _shift_cells(part, arrays, record, own, column)
            )
    return Table(
        "Family IV: the shared against the own shift of each regime, regime "
        f"likelihood with the targets hidden, at c = {DEFAULT_FACTOR:g} "
        f"(plain BIC) and c = {DECLARED_FACTOR:g} (declared in advance)",
        ["cell", "c", "unique minimum = published graph, shared : own"]
        + [f"shared: {name}" for name in SHIFT_PAIR_CELLS]
        + [f"own: {name}" for name in SHIFT_PAIR_CELLS],
        rows,
        [
            "Discordant counts: subsamples where only the shared shift has "
            "the published graph as its unique exact minimum : where only "
            "the own shift has, a subsample paired with itself, a failure "
            "counting as wrong; no p-value, since the subsamples of one "
            "recording are not independent. The colour part is right when "
            "every edge with an end at a colour is as in the published "
            "graph, which has no edge between two sensors; structural "
            "measures are means over the minimisers of a subsample, then "
            "over the subsamples. The price of J is the one of its row.",
            SHIFT_NOTE,
            *notes,
            FAILURE_NOTE,
            INDEPENDENCE_NOTE,
        ],
    )


def _check_notes(shifts):
    """What the check against part 4 covered, for the notes of S2, S3."""
    checked = [
        record["cell"]
        for _, _, record, _, found in shifts
        if found is not None
    ]
    unchecked = [
        f"{record['cell']} ({prices})"
        for _, _, record, prices, found in shifts
        if found is None
    ]
    notes = []
    if checked:
        factors = ", ".join(f"{f:g}" for f in _grid(shifts, "factors"))
        measures = len(_grid(shifts, "measures"))
        notes.append(
            "On every subsample of "
            + ", ".join(checked)
            + ", paired with part 4 by number and digest, the shared shift "
            "repeats the column “regime ×c, hidden” of part 4 at each c of "
            f"its grid (c = {factors}), as checked before these tables: the "
            f"same failure flag, the same bytes of each of the {measures} "
            "measures that both store (the exact minimum and J(truth) among "
            "them; a missing value only in a run that both mark failed) and "
            "the same first minimiser."
        )
    if unchecked:
        notes.append(
            "Not checked against part 4, which is not stored: "
            + ", ".join(unchecked)
            + "."
        )
    return notes


def shift_tables(shifts):
    """Part 5: ``shifts`` holds, per cell, (part, arrays, record, prices,
    found): the part, the name of the evaluation part 4 of the cell and
    that part as (arrays, record), or None when it is not stored. The
    shared shift is checked against part 4 before any table is made."""
    for part, arrays, record, prices, found in shifts:
        if found is not None:
            check_shifts((arrays, record), found, (part, prices))
    notes = _check_notes(shifts)
    tables = [
        target_table(shifts),
        shift_curve_table(shifts, notes),
        shift_pair_table(shifts, notes),
    ]
    for part, _, record, _, _ in shifts:
        tables.append(
            _failure_table(
                record,
                "failures",
                f"Family IV {part}: failures (cause, count)",
            )
        )
    return tables


# ---------------------------------------------------------------------
# The greedy search of GnIES against the exact minimum of its likelihood

# GnIES with every variable declared intervened (``baselines``), which
# never sees the targets: its likelihood is the own shift of part 5.
GREEDY = ("gnies-every", TARGETS_WITHHELD)


def greedy_columns(baselines):
    """{c: the column of ``GREEDY`` at c times the BIC price} among the
    ``baselines`` of a part, by increasing c; a price run twice is an
    error."""
    found = {}
    for column, item in enumerate(baselines):
        if (item.method, item.view) != GREEDY:
            continue
        factor = float(dict(item.settings)["penalty"])
        if factor in found:
            raise ValueError(f"{item.name}: its price is run twice")
        found[factor] = column
    return dict(sorted(found.items()))


GREEDY_COLUMNS = [
    "cell",
    "c",
    "greedy answer = published graph",
    "exact minimum unique = published graph",
    "only exact right : only greedy right",
    "greedy answer is a minimiser",
    "J(greedy) − min J, median / smallest / largest (nats)",
    "greedy answers with an undirected edge",
    "failed, greedy / exact",
]


def _greedy_row(greedy, exact, at, factor, space):
    """The cells of ``GREEDY_COLUMNS`` after the cell and c, for one
    factor: ``greedy`` = (part, arrays, column) of the baselines part,
    ``exact`` = (part, arrays, record) of part 5, ``at`` the row of the
    baselines part for each subsample of part 5."""
    part, arrays, k = greedy
    shift_part, found, record = exact
    own = record["shifts"].index(OWN_SHIFT)
    j = record["factors"].index(factor)
    if arrays["skipped"][at, k].any():
        raise ValueError(f"{part}: GnIES was refused a subsample")
    total = len(at)

    def measure(name):
        return arrays["measures"][at, k, MEASURES.index(name)]

    greedy_failed = arrays["failed"][at, k]
    exact_failed = found["failed"][:, own, j]
    for name in ("exact", "rows"):
        _finished(
            part,
            found["index"],
            measure(name),
            greedy_failed,
            f"the measure {name} of GnIES at c = {factor:g}",
        )
    for name in ("unique", "minimum"):
        _shift_measure(shift_part, found, record, name, own, j)
    # The own shift holds its local scores and gamma unless it failed at
    # every price.
    for name, what in (("local", "a local score"), ("gamma", "gamma")):
        _finished(
            shift_part,
            found["index"],
            found[name][:, own],
            exact_failed,
            f"{what} of the own shift, read at c = {factor:g},",
        )
    greedy_right = (measure("exact") == 1) & ~greedy_failed
    exact_right = (_measure(found, "unique")[:, own, j] == 1) & ~exact_failed
    both = ~greedy_failed & ~exact_failed
    minimiser = np.zeros(total, dtype=bool)
    gaps = []
    nodes = space.node_count
    graphs = arrays["graphs"][at, k][:, :nodes, :nodes]
    # A class of several DAGs is an answer of GnIES whether or not the
    # exact minimum ran beside it.
    undirected = int(
        sum((graph & graph.T).any() for graph in graphs[~greedy_failed])
    )
    for row in np.flatnonzero(both):
        index = int(found["index"][row])
        gamma = found["gamma"][row, own]
        seen = measure("rows")[row]
        # Both sides charge c ln(N)/2 per edge, N all rows of the
        # subsample: the price of part 5 must be that of the rows GnIES
        # saw.
        if not tied(gamma, 0.5 * np.log(seen)):
            raise ValueError(
                f"Subsample {index}: the price of an edge in {shift_part} is "
                f"not ln(N)/2 of the {seen:g} rows that {part} saw"
            )
        graph = graphs[row]
        # A class of several DAGs has no one J and holds no minimiser.
        if (graph & graph.T).any():
            continue
        if not is_acyclic(graph):
            raise ValueError(
                f"{part}: the answer on subsample {index} at c = {factor:g} "
                "has a cycle"
            )
        loss = priced_losses(
            found["local"][row, own], gamma, factor, space, [space.mask(graph)]
        )[0]
        minimum = _measure(found, "minimum")[row, own, j]
        if tied(loss, minimum):
            minimiser[row] = True
            gaps.append(0.0)
        elif loss < minimum:
            raise ValueError(
                f"Subsample {index}, c = {factor:g}: the answer of {part} has "
                f"a loss below the exact minimum of {shift_part}"
            )
        else:
            gaps.append(loss - minimum)
    gap_cell = "n/a"
    if gaps:
        gap_cell = _counted(
            f"{np.median(gaps):.2f} / {np.min(gaps):.2f} / {np.max(gaps):.2f}",
            len(gaps),
            total,
        )
    return [
        _run_share(greedy_right.astype(float), greedy_failed),
        _run_share(exact_right.astype(float), exact_failed),
        discordant_cell(exact_right, greedy_right),
        _run_share(minimiser.astype(float), ~both),
        gap_cell,
        undirected,
        f"{int(greedy_failed.sum())} / {int(exact_failed.sum())}",
    ]


def greedy_exact_table(title, cells, notes=()):
    """S4: the greedy search of GnIES with every variable declared
    intervened against the exact minimum of the same likelihood, the own
    shift of part 5, a row per cell and every c at which GnIES ran.
    ``cells`` holds per cell (label, (part, arrays, baselines) of the
    baselines part, (part, arrays, record) of part 5); a subsample of one
    part is paired with the same subsample of the other by number and
    digest, and every subsample must be in both."""
    rows = []
    for label, (part, arrays, baselines), exact in cells:
        shift_part, found, record = exact
        columns = greedy_columns(baselines)
        if not columns:
            raise ValueError(f"{part} does not run GnIES on {GREEDY[1]}")
        lacking = [f for f in columns if f not in record["factors"]]
        if lacking:
            raise ValueError(
                f"{shift_part} has no exact minimum at c = {lacking[0]:g}, "
                f"where {part} runs GnIES"
            )
        at = _matched(
            found["index"],
            found["digest"],
            arrays["index"],
            arrays["digest"],
            (shift_part, part),
        )
        space = EdgeSpace(len(record["variables"]), record["edges"])
        for factor, column in columns.items():
            rows.append(
                [label, f"{factor:g}"]
                + _greedy_row((part, arrays, column), exact, at, factor, space)
            )
    return Table(
        f"{title}: the greedy search of GnIES with every variable declared "
        "intervened against the exact minimum of its likelihood, the regime "
        "likelihood with the targets hidden and an intercept per regime "
        "(own shift)",
        GREEDY_COLUMNS,
        rows,
        [
            "Both losses are this library's fit of the likelihood (the "
            "alternation of the coefficients and the noise variances from "
            "several starts until convergence), not the values that the "
            "package computed during its search: J of the greedy answer "
            "comes from the local scores that part 5 stores, at the c of "
            "the row. The price of an edge is c · ln(N)/2 on both sides, N "
            "all rows of the subsample, as checked against the rows that "
            "GnIES saw.",
            "The greedy answer is a minimiser when its J ties the exact "
            "minimum within the tolerance of the exact minimum; a greedy "
            "answer below the exact minimum beyond it is an error. An answer "
            "with an undirected edge stands for several DAGs: it is not a "
            "minimiser and has no J; such answers are counted over every "
            "subsample where GnIES answered, whether or not the exact minimum "
            "ran. The gap is over the subsamples where both ran and the "
            "answer is a DAG, [k] their number when it is smaller.",
            "Shares count a failed run as no success, [k failed] the "
            "failures: of GnIES, of the exact minimum, and of either for "
            "“is a minimiser”. Discordant counts: subsamples where only the "
            "exact minimum is unique and is the published graph : where "
            "only the greedy answer is that graph, a subsample paired with "
            "itself by number and digest; no p-value, since the subsamples "
            "of one recording are not independent.",
            *notes,
        ],
    )


def chambers_tables(
    criteria_parts, search=None, gibbs=None, prices=(), shifts=()
):
    """Every table of family IV. ``criteria_parts``: (part, arrays,
    record) per cell; ``search``: (arrays, record, config) of part 2, which
    is checked against the part 1 of its cell; ``gibbs``: (arrays, record)
    of part 3, checked against both; ``prices``: the parts of part 4, as
    ``price_tables`` takes them; ``shifts``: the parts of part 5, as
    ``shift_tables`` takes them."""
    tables = criteria_tables(criteria_parts) if criteria_parts else []
    if search is None and gibbs is not None:
        raise ValueError("Part 3 is read against part 2")
    if search is not None:
        arrays, record, config = search
        cells = {rec["cell"]: (arr, rec) for _, arr, rec in criteria_parts}
        if record["cell"] not in cells:
            raise ValueError(f"Part 1 of {record['cell']} is missing")
        check_references((arrays, record), cells[record["cell"]])
        tables += search_tables(arrays, record, config)
        if gibbs is not None:
            check_gibbs(gibbs, (arrays, record), cells[record["cell"]])
            tables += gibbs_tables(*gibbs, arrays, config)
    if prices:
        tables += price_tables(prices, criteria_parts)
    if shifts:
        tables += shift_tables(shifts)
    return tables
