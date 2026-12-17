"""Tables of the lumped-element experiment, from saved parts.

Kept apart from ``experiment_lumped`` so that a change of a table does not
change the fingerprint of the results.

A system can give a row no value for three reasons, which the tables keep
apart, as those of the random family do. A run that ended with an error
is a failure of the method: a share of successes counts it as no success
and shows [k failed], and McNemar counts it as a wrong answer. A design
that the scorer refuses, a system whose datasets could not be built (it
has no true graph, and its stored values are placeholders) and, in part
``search``, a system whose reference failed are not failures of a method:
they leave the denominator of every method alike and are counted in the
cell or in a note. Other measures are means or medians over the runs that
finished, "[k]" their number when it is smaller than the systems of the
row; "n/a" marks a cell without a run, "-" a measure the row does not
have. A row of a selected graph says whether it is the exact minimum or
the graph of the reference search ("outcome"); a table never averages the
two.
"""

import numpy as np

from .experiment_lumped import (
    BLOCK,
    LAYER_COUNT,
    MASKS,
    WITH_PRIOR,
)
from .experiment_lumped_search import AFTER_CLIMB, SEARCH_MEASURES
from .experiment_metrics import TIE_TOLERANCE, calibration, mcnemar, tied
from .experiment_tables import Table, _failure_table, _mean_cell

LAYER_NAMES = ("state and drive", "element force", "net force", "acceleration")
# Pairs (first, second) whose recovery of the truth McNemar compares.
SELECTION_PAIRS = (
    ("pooled + W λ=1", "pooled"),
    ("pooled + W λ=1", "pooled + γ=ln(m)/2"),
    ("pooled, variance by regime + γ=ln(m)/2", "pooled + W λ=1"),
    ("pooled, variance by regime + γ=ln(m)/2", "pooled + γ=ln(m)/2"),
    (
        "pooled, variance by regime + γ=ln(m)/2",
        "pooled, variance by regime + W λ=1",
    ),
)
# Each run is compared with this one on reaching the reference.
SEARCH_BASELINE = "MH uniform"
_EVALUATIONS = SEARCH_MEASURES.index("evaluations")
_TIES = SEARCH_MEASURES.index("ties")
_PRICE_FITS = SEARCH_MEASURES.index("price_fits")
# A paired test with no pair left is not a test in which no pair differs.
NO_PAIRS = "n/a (no pairs)"
# The tolerance of ``tied``, for the notes of the comparisons made by it.
TIE_RULE = (
    f"{TIE_TOLERANCE:.0e}".replace("e-0", "e-")
    + " times the larger of 1 and |J|"
)
SHARE_NOTE = (
    "A share of successes is over the systems of the row that have a true "
    "graph and whose design the scorer accepts, a failed run counted as no "
    "success: [n] is their number when it is smaller than the systems of "
    "the row, [k failed] the failed runs among them. Other cells are over "
    "the runs that finished, [k] their number when it is smaller."
)
PAIRED_NOTE = (
    "McNemar pairs every system of the two rows that has a true graph and "
    "whose design both scorers accept; a failed run is a wrong answer, "
    "[a / b failed] counts them on the first / second side. [n] is the "
    "number of pairs when it is smaller than the systems; n/a (no pairs) "
    "where none is left. p-values are exact two-sided and not corrected "
    "for the number of comparisons."
)


def mean_cell(values, kept, digits=3):
    """Mean of ``values`` where ``kept``, with their number when it is
    smaller than the entries; a value missing where a run finished is an
    error, not a gap."""
    kept = np.asarray(kept, dtype=bool)
    return _mean_cell(np.asarray(values, dtype=float)[kept], len(kept), digits)


def success_cell(values, failed, total, digits=3):
    """Share of successes over the systems a method was assigned that have
    a reference, one value each; ``failed`` marks the runs that ended with
    an error, which count as no success whatever they hold. [n] is their
    number when it is smaller than ``total``, the systems of the row, and
    [k failed] counts the failed runs. A missing value where a run
    finished is an error: it would count as a miss unseen."""
    values = np.asarray(values, dtype=float)
    failed = np.asarray(failed, dtype=bool)
    if not len(values):
        return "n/a"
    if np.isnan(values[~failed]).any():
        raise ValueError("A run that finished has no value")
    text = f"{np.where(failed, 0.0, values).mean():.{digits}f}"
    if len(values) < total:
        text += f" [{len(values)}]"
    count = int(failed.sum())
    return f"{text} [{count} failed]" if count else text


def _right(values, failed):
    """The successes of one side of a pair: a failed run is a wrong
    answer, and a missing value where the run finished is an error."""
    values = np.asarray(values, dtype=float)
    if np.isnan(values[~failed]).any():
        raise ValueError("A run that finished has no value")
    return (values == 1) & ~failed


def mcnemar_cell(first, second, failed, total):
    """Systems where only the first, only the second was right, and the
    exact McNemar p-value, over one pair per system assigned to both sides
    that has a reference; ``failed`` holds the failed runs of each side.
    [n] is the number of pairs when it is smaller than ``total``, [a / b
    failed] the failed runs of each side."""
    failed = [np.asarray(side, dtype=bool) for side in failed]
    if not len(failed[0]):
        return NO_PAIRS
    paired = mcnemar(_right(first, failed[0]), _right(second, failed[1]))
    text = f"{paired.first_only}:{paired.second_only} p={paired.p_value:.3g}"
    if len(failed[0]) < total:
        text += f" [{len(failed[0])}]"
    if failed[0].any() or failed[1].any():
        text += f" [{int(failed[0].sum())} / {int(failed[1].sum())} failed]"
    return text


def calibration_cell(probabilities, outcomes, total):
    """Brier score / expected calibration error (10 bins) of edge
    probabilities pooled over the systems of the rows of ``probabilities``
    and their candidate edges, with the number of systems when it is
    smaller than ``total``: the pool must not shrink unseen."""
    probabilities = np.asarray(probabilities, dtype=float)
    outcomes = np.asarray(outcomes, dtype=float)
    held = ~np.isnan(probabilities)
    if not held.any():
        return "n/a"
    found = calibration(probabilities[held], outcomes[held])
    text = f"{found.brier:.3f} / {found.expected_error:.3f}"
    systems = int(held.reshape(len(held), -1).any(axis=1).sum())
    return text if systems == total else f"{text} [{systems}]"


def median_cell(values, kept, digits=0):
    """Median of ``values`` where ``kept``, with their number when it is
    smaller than the entries; a value missing where a run finished is an
    error."""
    kept = np.asarray(kept, dtype=bool)
    chosen = np.asarray(values, dtype=float)[kept]
    if not len(chosen):
        return "n/a"
    if np.isnan(chosen).any():
        raise ValueError("A run that finished has no value")
    text = f"{np.median(chosen):.{digits}f}"
    return text if kept.all() else f"{text} [{len(chosen)}]"


def failure_tables(record, title, notes=()):
    """The failures and the refusals of a part, by variant and cause, each
    table with ``notes``."""
    tables = [
        _failure_table(
            record, "failures", f"{title}: failures (variant, cause, count)"
        ),
        _failure_table(
            record,
            "refusals",
            f"{title}: refused by the scorer (variant, reason, count)",
        ),
    ]
    for table in tables:
        table.notes = list(notes)
    return tables


def _names(config, key):
    return [item["name"] for item in config[key]]


def _built(arrays):
    """Per system: whether its datasets were built. One simulation gives
    the rows of every condition, so a system has a digest in all of them
    or in none; without, it has no true graph, and its values are
    placeholders that no summary may read."""
    digests = np.asarray(arrays["digest"]) != ""
    built = digests.all(axis=1)
    if not np.array_equal(built, digests.any(axis=1)):
        raise ValueError("A system has datasets in some conditions only")
    return built


def _unbuilt_note(built):
    """The note that counts the systems whose datasets could not be built,
    which every row leaves out alike."""
    lost = int((~built).sum())
    if not lost:
        return []
    return [
        "Systems whose datasets could not be built, so have no true graph, "
        f"left out of every row: {lost} of {len(built)}."
    ]


def _ties_note(ties, finished, runs):
    """The rule by which a search selected the truth, and how many of the
    ``runs`` that finished had more than one graph at their lowest J,
    where it could select none."""
    ties = np.asarray(ties, dtype=float)[np.asarray(finished, dtype=bool)]
    if np.isnan(ties).any():
        raise ValueError("A run that finished has no count of ties")
    return (
        "A search selected the truth when the truth is the only graph it "
        "evaluated at its lowest J (tied); "
        f"{int((ties > 1).sum())} of the {len(ties)} {runs} that finished "
        "had more than one graph there."
    )


def _conditions_note(conditions):
    """The conditions a table names, from the record: the targets of the
    noise regimes and whether a method sees them. A name abbreviates its
    targets ("every node" for every non-root node), so the record's own
    words are printed."""
    described = "; ".join(
        f"{c['name'][:1]} {c['targets']}, "
        + ("hidden" if c["hidden"] else "known")
        for c in conditions
    )
    head = "Condition" if len(conditions) == 1 else "Conditions"
    return (
        f"{head} (targets of the noise regimes, whether a method sees "
        f"them): {described}."
    )


def _bodies(arrays):
    return arrays["index"] // BLOCK + 1


def _whole(flags):
    """Whether ``flags`` hold everywhere; an error where they hold on some
    systems only: ``ExactRule`` decides for a body count and mask at once,
    so a row that mixed exact and searched systems would be a defect."""
    flags = np.asarray(flags, dtype=bool)
    if flags.any() and not flags.all():
        raise ValueError("Exact on some systems of a row and not on others")
    return bool(flags.all())


# ----------------------------------------------------------------- collection


def layout_key(system):
    """The layout of a system's record, the same in both readings: its
    body count, driven body and set of elements; the text of "layout"
    names them in the system's own reading."""
    elements = sorted(tuple(element) for element in system["elements"])
    return system["bodies"], system["driven"], tuple(elements)


def displayed_coefficients(system):
    """The coefficients of a system's record in the order in which its
    "layout" names the elements (``lumped.describe_layout``): the wall
    elements, then the couplings, each in the order of the layout, which
    is the order of "elements" and "coefficients"."""
    elements, values = system["elements"], system["coefficients"]
    if len(elements) != len(values):
        raise ValueError(
            f"System {system['index']}: a coefficient per element"
        )
    # An element is [kind, body] on a wall, [kind, body, body] a coupling.
    order = sorted(range(len(elements)), key=lambda n: len(elements[n]) == 3)
    return [values[n] for n in order]


def collection_tables(arrays, record):
    systems = record["systems"]
    rows = []
    for bodies in sorted({s["bodies"] for s in systems}):
        for reading in ("mechanical", "electrical", "both"):
            chosen = [
                s
                for s in systems
                if s["bodies"] == bodies and reading in (s["reading"], "both")
            ]
            if not chosen:
                continue
            nodes = [s["nodes"] for s in chosen]
            edges = [s["true_edges"] for s in chosen]
            rows.append(
                [
                    str(bodies),
                    reading,
                    str(len(chosen)),
                    str(len({layout_key(s) for s in chosen})),
                    f"{min(nodes)}-{max(nodes)}",
                    f"{min(edges)}-{max(edges)} (mean {np.mean(edges):.1f})",
                    *(
                        f"{np.mean([s['candidates'][m] for s in chosen]):.1f}"
                        for m in MASKS
                    ),
                ]
            )
    summary = Table(
        "Collection",
        ["bodies", "reading", "systems", "distinct layouts", "nodes"]
        + ["true edges"]
        + [f"candidate edges, {mask}" for mask in MASKS],
        rows,
        ["A layout is the set of elements and the driven body."],
    )
    listing = Table(
        "Systems",
        ["index", "reading", "layout", "masses", "coefficients", "spacing"]
        + ["decay rate"],
        [
            [
                str(s["index"]),
                s["reading"],
                s["layout"],
                " ".join(f"{x:.3f}" for x in s["masses"]),
                " ".join(f"{x:.3f}" for x in displayed_coefficients(s)),
                str(s["spacing"]),
                f"{s['decay_rate']:.3f}",
            ]
            for s in systems
        ],
        [
            "Coefficients in the order the layout names the elements: k of "
            "a spring, c of a damper (electrical: 1/C and R); masses are m "
            "or L."
        ],
    )
    return [summary, listing]


# ---------------------------------------------------------------- part exact


def exact_tables(arrays, record):
    config = record["configuration"]
    criteria = _names(config, "criteria")
    conditions = _names(config, "conditions")
    columns = [f"{c[:1]}, {m}" for c in conditions for m in MASKS]
    named = [_conditions_note(config["conditions"])]
    built = _built(arrays)
    failed, skipped = arrays["failed"], arrays["skipped"]
    unique = np.where(
        np.isnan(arrays["among"]),
        np.nan,
        (arrays["among"] == 1) & (arrays["minimisers"] == 1),
    )
    # (title, values, whether a share of successes)
    measures = (
        ("truth is the unique minimiser", unique, True),
        ("truth is among the minimisers", arrays["among"], True),
        ("mean SHD of the minimisers", arrays["hamming"], False),
        ("posterior probability of the truth", arrays["p_truth"], False),
    )
    tables = []
    for title, values, share in measures:
        rows = []
        for c, name in enumerate(criteria):
            cells = []
            for k in range(len(conditions)):
                for w in range(len(MASKS)):
                    at = (slice(None), c, k, w)
                    if share:
                        assigned = built & ~skipped[at]
                        cells.append(
                            success_cell(
                                values[at][assigned],
                                failed[at][assigned],
                                len(built),
                            )
                        )
                    else:
                        cells.append(
                            mean_cell(values[at], ~failed[at] & ~skipped[at])
                        )
            rows.append([name] + cells)
        tables.append(
            Table(
                f"One body, exact: {title}",
                ["criterion"] + columns,
                rows,
                [SHARE_NOTE] + named + _unbuilt_note(built),
            )
        )
    rows = []
    for c, name in enumerate(criteria):
        cells = []
        for k in range(len(conditions)):
            for w, mask in enumerate(MASKS):
                kept = ~failed[:, c, k, w] & ~skipped[:, c, k, w]
                cells.append(
                    calibration_cell(
                        arrays[f"marginals_{mask}"][kept, c, k],
                        arrays[f"truth_{mask}"][kept],
                        len(kept),
                    )
                )
        rows.append([name] + cells)
    tables.append(
        Table(
            "One body, exact: calibration of the edge marginals (Brier / ECE)",
            ["criterion"] + columns,
            rows,
            [
                "Pairs (dataset, candidate edge) pooled over the systems on "
                "which the criterion ran, [k] their number when it is "
                "smaller; 10 bins."
            ]
            + named
            + _unbuilt_note(built),
        )
    )
    names = list(record["sampler_measures"])
    own, floor = names.index("tv_own"), names.index("tv_floor")
    sampler_failed = arrays["sampler_failed"]
    sampler_skipped = arrays["sampler_skipped"]
    if (sampler_failed & sampler_skipped).any():
        raise ValueError("A sampler check is marked refused and failed")
    sampled = _names(config, "sampled")
    rows = []
    for s, criterion in enumerate(sampled):
        for t, step in enumerate(config["checkpoints"]):
            cells = []
            for k in range(len(conditions)):
                for w in range(len(MASKS)):
                    kept = ~sampler_failed[:, s, k, w]
                    kept &= ~sampler_skipped[:, s, k, w]
                    values = arrays["sampler"][:, s, k, w, t]
                    cells.append(
                        mean_cell(values[:, own], kept)
                        + " / "
                        + mean_cell(values[:, floor], kept)
                    )
            rows.append([criterion, str(step)] + cells)
    tables.append(
        Table(
            "One body: uniform MH against the exact distribution, "
            "total variation / exact-sampling floor",
            ["criterion", "steps per chain"] + columns,
            rows,
            [
                f"{config['chains']} chains from the empty graph and random "
                "DAGs; the first quarter of each checkpoint is dropped; the "
                "floor is the mean TV of as many exact draws. The target is "
                "J of the criterion, its price of an edge included. Means "
                "over the systems on which the check finished (a system "
                "whose design the scorer refused is left out), [k] their "
                "number when it is smaller.",
                _untargeted_note(arrays, (criteria, sampled), built),
            ]
            + named
            + _unbuilt_note(built),
        )
    )
    return tables + failure_tables(record, "One body, exact")


def _untargeted_note(arrays, names, built):
    """The sampler checks without a target, from the stored flags: the
    exact table of their criterion failed, so no chain ran, and the check
    is stored as failed. ``names`` is (criteria, sampled criteria). A
    check not marked failed beside a failed table would have run against
    nothing: an error."""
    criteria, sampled = names
    lost = arrays["failed"][:, [criteria.index(name) for name in sampled]]
    accepted = built[:, None, None, None] & ~arrays["sampler_skipped"]
    if (accepted & lost & ~arrays["sampler_failed"]).any():
        raise ValueError("A sampler check without the exact table it reads")
    return (
        "A check of a criterion whose exact table failed has no target, so "
        "no chain ran; it is stored as failed and left out: "
        f"{int((accepted & lost).sum())} of the {int(accepted.sum())} checks "
        "(system, criterion, condition, mask) with a true graph and a "
        "design the scorer accepts."
    )


# ------------------------------------------------------------- part criteria


# The selected graph of a row: (header, measure of the reference search,
# measure of the exact minimisers, digits of its cell, whether it is a
# share of successes).
SELECTED = (
    ("selected = truth", "exact", "minimum_unique", 3, True),
    ("SHD", "hamming", "minimum_hamming", 3, False),
    (
        "skeleton P",
        "skeleton_precision",
        "minimum_skeleton_precision",
        3,
        False,
    ),
    ("skeleton R", "skeleton_recall", "minimum_skeleton_recall", 3, False),
    (
        "orientation P",
        "orientation_precision",
        "minimum_orientation_precision",
        3,
        False,
    ),
    (
        "orientation R",
        "orientation_recall",
        "minimum_orientation_recall",
        3,
        False,
    ),
    ("edges", "edges", "minimum_edges", 3, False),
    # The stored gap subtracts the lowest loss, which a graph tied with the
    # one the structure columns describe may hold.
    ("J(truth) - lowest J", "gap", "minimum_gap", 2, False),
)
OUTCOME_NOTE = (
    "Outcome exact: the minimisers of J over every DAG of the mask "
    "(exact.exact_minimisers); selected = truth when the truth is the only "
    "one, the structure columns are means over them. Outcome search: the "
    "graph of the reference search, the first it evaluated at its lowest J "
    "(tied). J(truth) - lowest J: J(truth) minus the least J of the "
    "outcome, the exact minimum or the lowest J the reference search found."
)
# The columns that read the variant of the reference search, which also
# computes whether the truth is a strict local minimum.
STRICT_MINIMUM = "truth strict local min (finished searches)"
BEATS_ALL = "truth beats all found (finished searches)"


def _search_columns_note(arrays, every, built):
    """The note of the columns of the reference search, with the exact
    minima of the table that failed: they leave their system out of
    "reached the exact minimum", whose reference they are. The count is
    over the minima that a task attempts: planned on a system with a true
    graph and a design the scorer accepts. Both truth columns compare by
    ``tied`` (``strict_local_minimum``, ``search_failure``)."""
    attempted = (
        arrays["minimum_planned"][every]
        & built[:, None, None]
        & ~arrays["skipped"][every]
    )
    lost = int((arrays["minimum_failed"][every] & attempted).sum())
    which = "a true graph and a design the scorer accepts"
    computed = (
        f"the exact minimum failed on {lost} of the {int(attempted.sum())} "
        f"(system, criterion, condition) that have it planned, {which}"
        if attempted.any()
        else "no (system, criterion, condition) of this table has the exact "
        f"minimum planned, {which}"
    )
    return (
        "Truth strict local min: every graph one move from the truth has a "
        "J higher than J(truth) by more than the tie tolerance "
        f"({TIE_RULE}). The last three columns are the reference search in "
        "every row; reached the exact minimum: it found a graph with the "
        f"least J, over the systems whose exact minimum was computed "
        f"({computed}); truth beats all found: J(truth) is below every "
        "graph it found by more than that tolerance. The two truth columns "
        "are over the searches that finished."
    )


def _selection_row(arrays, at, exact, built):
    """Cells of one criterion, condition and mask over the systems of a
    group, ``built`` theirs: the outcome, the selected graph, then the
    reference search."""
    skipped = arrays["skipped"][at]
    assigned = built & ~skipped
    searched = arrays["failed"][at]
    ran = ~searched & ~skipped
    # Where the exact minimum is the outcome, its failure is the failure
    # of the row's method; the search keeps its own.
    lost = arrays["minimum_failed"][at] if exact else searched
    finished = ~lost & ~skipped
    cells = []
    for _, search_measure, exact_measure, digits, share in SELECTED:
        values = arrays[exact_measure if exact else search_measure][at]
        cells.append(
            success_cell(values[assigned], lost[assigned], len(built), digits)
            if share
            else mean_cell(values, finished, digits)
        )
    cells.append(
        mean_cell(arrays["minimum_minimisers"][at], finished, 1)
        if exact
        else "-"
    )
    # The exact minimum is the reference of "reached": a system without it
    # is out of that column.
    measured = assigned & ~arrays["minimum_failed"][at]
    cells += [
        mean_cell(arrays["strict_minimum"][at], ran),
        success_cell(
            arrays["exact"][at][assigned], searched[assigned], len(built)
        ),
        (
            success_cell(
                arrays["minimum_reached"][at][measured],
                searched[measured],
                len(built),
            )
            if exact
            else "-"
        ),
        mean_cell(arrays["search_failure"][at], ran),
    ]
    return ["exact" if exact else "search"] + cells


def _pair_cell(arrays, at_first, at_second, built):
    """McNemar over the systems of the cell that enter a pair (datasets
    built, design accepted by both scorers): on the exact outcomes where
    both criteria are exact on every one of them, else on the graphs of
    the reference search, which the cell then says. The pairs come first,
    so that a system that enters none cannot decide which outcomes the
    others compare."""
    assigned = (
        built & ~arrays["skipped"][at_first] & ~arrays["skipped"][at_second]
    )
    planned = arrays["minimum_planned"]
    exact = (
        planned[at_first][assigned].all()
        and planned[at_second][assigned].all()
    )
    if exact:
        outcome, lost = "minimum_unique", "minimum_failed"
    else:
        outcome, lost = "exact", "failed"
    found = mcnemar_cell(
        arrays[outcome][at_first][assigned],
        arrays[outcome][at_second][assigned],
        (arrays[lost][at_first][assigned], arrays[lost][at_second][assigned]),
        len(built),
    )
    return found if exact else f"search {found}"


def selection_tables(arrays, record):
    config = record["configuration"]
    criteria = _names(config, "criteria")
    conditions = _names(config, "conditions")
    named = [_conditions_note(config["conditions"])]
    bodies = _bodies(arrays)
    built = _built(arrays)
    tables = []
    headers = (
        ["criterion", "condition", "outcome"]
        + [header for header, *_ in SELECTED]
        + ["minimisers", STRICT_MINIMUM]
        + ["search: selected = truth", "search reached the exact minimum"]
        + [BEATS_ALL]
    )
    for count in sorted(set(bodies.tolist())):
        group = bodies == count
        true_edges = mean_cell(arrays["true_edges"][group], built[group], 1)
        for w, mask in enumerate(MASKS):
            rows = []
            for c, name in enumerate(criteria):
                for k, condition in enumerate(conditions):
                    at = (group, c, k, w)
                    exact = _whole(arrays["minimum_planned"][at])
                    rows.append(
                        [name, condition[:1]]
                        + _selection_row(arrays, at, exact, built[group])
                    )
            every = (group, slice(None), slice(None), w)
            searched = (
                built[group][:, None, None]
                & ~arrays["skipped"][every]
                & ~arrays["failed"][every]
            )
            tables.append(
                Table(
                    f"{count} bodies, mask {mask}: the selected graph",
                    headers,
                    rows,
                    [
                        f"{int(group.sum())} systems, {true_edges} true edges "
                        "on average.",
                        OUTCOME_NOTE,
                        _search_columns_note(arrays, every, built[group]),
                    ]
                    + [
                        _ties_note(
                            arrays["ties"][every],
                            searched,
                            "runs of the reference search",
                        ),
                        SHARE_NOTE,
                    ]
                    + named
                    + _unbuilt_note(built[group]),
                )
            )
    groups = [(f"{n} bodies", bodies == n) for n in sorted(set(bodies))]
    groups.append(("all", np.ones(len(bodies), dtype=bool)))
    for first, second in SELECTION_PAIRS:
        # A configuration without one of the pair has no such comparison.
        if first not in criteria or second not in criteria:
            continue
        a, b = criteria.index(first), criteria.index(second)
        rows = []
        for label, group in groups:
            for w, mask in enumerate(MASKS):
                rows.append(
                    [label, mask]
                    + [
                        _pair_cell(
                            arrays,
                            (group, a, k, w),
                            (group, b, k, w),
                            built[group],
                        )
                        for k in range(len(conditions))
                    ]
                )
        tables.append(
            Table(
                f"McNemar, selected = truth: {first} against {second}",
                ["systems", "mask"] + [c[:1] for c in conditions],
                rows,
                [
                    "Cell: only the first : only the second, exact p-value, "
                    "on the exact minimisers (the truth is the only one).",
                    "search: one of the two is not exact on every system of "
                    "the cell that enters a pair; the cell compares the "
                    "graphs of the reference search, which says how the "
                    "search did, not the criteria.",
                    PAIRED_NOTE,
                ]
                + named
                + _unbuilt_note(built),
            )
        )
    return tables + failure_tables(record, "Two and three bodies")


# ---------------------------------------------------------------- part prior


def prior_tables(arrays, record):
    config = record["configuration"]
    criteria = _names(config, "criteria")
    conditions = _names(config, "conditions")
    bodies = _bodies(arrays)
    built = _built(arrays)
    without = WITH_PRIOR.index("without prior")
    with_prior = WITH_PRIOR.index("with prior")
    share_rows, test_rows = [], []
    for count in sorted(set(bodies.tolist())):
        group = bodies == count
        for c, name in enumerate(criteria):
            outcome = (
                "exact"
                if _whole(arrays["minimum_planned"][group, c])
                else "search"
            )
            shares, tests = [], []
            for k in range(len(conditions)):
                at = (group, c, k)
                # A refusal is the scorer's, so it holds with and without
                # the prior alike.
                assigned = built[group] & ~arrays["skipped"][at].any(axis=1)
                exact = arrays["exact"][at][assigned]
                failed = arrays["failed"][at][assigned]
                total = int(group.sum())
                shares.append(
                    success_cell(exact[:, without], failed[:, without], total)
                    + " -> "
                    + success_cell(
                        exact[:, with_prior], failed[:, with_prior], total
                    )
                )
                tests.append(
                    mcnemar_cell(
                        exact[:, with_prior],
                        exact[:, without],
                        (failed[:, with_prior], failed[:, without]),
                        total,
                    )
                )
            share_rows.append([str(count), name, outcome] + shares)
            test_rows.append([str(count), name, outcome] + tests)
    columns = ["bodies", "criterion", "outcome"] + [c[:1] for c in conditions]
    # The stored outcome of a search is ``selects_truth``; this part keeps
    # no count of the searches with several graphs at their lowest J, so
    # the note gives the rule alone.
    outcomes = (
        "Outcome exact: selected = truth when the truth is the only "
        "minimiser of J (one body: every DAG enumerated; more: "
        "exact.exact_minimisers). Outcome search: selected = truth when the "
        "truth is the only graph the reference search evaluated at its "
        "lowest J (tied)."
    )
    unbuilt = _unbuilt_note(built)
    named = [_conditions_note(config["conditions"])]
    tables = [
        Table(
            "Prior from the collection, mask all: selected = truth, without "
            "-> with the prior",
            columns,
            share_rows,
            [
                "Two-fold cross-fitting over systems of one body count; "
                "type = (layer of parent, layer of child).",
                outcomes,
                SHARE_NOTE,
            ]
            + named
            + unbuilt,
        ),
        Table(
            "Prior from the collection: McNemar, with against without",
            columns,
            test_rows,
            ["Cell: only with : only without, exact p-value.", outcomes]
            + [PAIRED_NOTE]
            + named
            + unbuilt,
        ),
    ]
    rows = []
    for count in sorted(set(bodies.tolist())):
        group = bodies == count
        learnt = arrays["probabilities"][group]
        for parent in range(LAYER_COUNT):
            rows.append(
                [str(count), LAYER_NAMES[parent]]
                + [
                    mean_cell(learnt[:, parent, child], built[group])
                    for child in range(1, LAYER_COUNT)
                ]
            )
    built_note = (
        "Means over the test systems that have a true graph, [k] their "
        "number when it is smaller."
    )
    tables.append(
        Table(
            "Learnt probability of an edge by type (mean over test systems)",
            ["bodies", "parent layer"]
            + [f"child: {n}" for n in LAYER_NAMES[1:]],
            rows,
            [built_note] + unbuilt,
        )
    )
    recovers = arrays["fine_prior_recovers"]
    tables.append(
        Table(
            "A prior of the fine type alone, without data",
            ["bodies", "systems", "its preferred graph is the truth"],
            [
                [
                    str(count),
                    str(int((bodies == count).sum())),
                    mean_cell(
                        recovers[bodies == count], built[bodies == count]
                    ),
                ]
                for count in sorted(set(bodies.tolist()))
            ],
            [
                "Fine type: roles of parent and child (position, velocity, "
                "drive, wall or coupling spring or damper, net force, "
                "acceleration) and whether they share a body.",
                built_note,
            ]
            + unbuilt,
        )
    )
    return tables + failure_tables(record, "Prior from the collection")


# ---------------------------------------------------------------- part search


def _with_reference(arrays, number):
    """Per system: whether landscape ``number`` has a reference. Not where
    the datasets could not be built, the scorer refused the landscape or
    the reference failed; there every run is out alike. The flags and the
    stored reference must agree, and so must the flags and the stored loss
    of the reference search, which only the exact minimum can stand
    in for."""
    valid = (
        _built(arrays)
        & ~arrays["skipped"][:, number]
        & ~arrays["reference_failed"][:, number]
    )
    if not np.array_equal(valid, np.isfinite(arrays["reference"][:, number])):
        raise ValueError(
            f"Landscape {number}: the stored references disagree with the "
            "flags of the systems without one"
        )
    searched = valid & ~arrays["reference_search_failed"][:, number]
    found = valid & np.isfinite(arrays["reference_search"][:, number])
    if not np.array_equal(searched, found):
        raise ValueError(
            f"Landscape {number}: the stored losses of the reference search "
            "disagree with the flags of the searches that failed"
        )
    if (valid & ~searched & ~arrays["reference_exact"][:, number]).any():
        raise ValueError(
            f"Landscape {number}: a reference without the exact minimum or "
            "the reference search"
        )
    return valid


def _left_out_note(arrays, group, number):
    """The systems of a group without a reference on landscape ``number``,
    by reason."""
    built = _built(arrays)[group]
    refused = arrays["skipped"][group, number] & built
    lost = arrays["reference_failed"][group, number] & built & ~refused
    reasons = [
        f"{int(count)} {reason}"
        for count, reason in (
            ((~built).sum(), "could not be built"),
            (refused.sum(), "refused by the scorer"),
            (lost.sum(), "lost their reference"),
        )
        if count
    ]
    if not reasons:
        return []
    return [
        "Systems without a reference, left out of every run alike: "
        f"{', '.join(reasons)}, of {len(built)}."
    ]


def _ties(values, references):
    """``tied`` of each value with its own reference."""
    return np.array(
        [bool(tied(v, r)) for v, r in zip(values, references, strict=True)],
        dtype=bool,
    )


REFERENCE_KINDS = {
    True: "the exact minimum of J (exact.exact_minimisers)",
    False: (
        "not exact, the lowest J of the reference search and of the runs "
        "that finished"
    ),
}
SEARCH_SHARE_NOTE = (
    "A share of successes is over the systems with a reference, a failed "
    "run counted as no success, [k failed] the failed runs. Other cells "
    "are over the runs that finished, [k] their number when it is smaller "
    "than the systems with a reference."
)


def _reference_note(arrays, group, number):
    """'Reference: ...' of a landscape on a group of systems."""
    exact = _whole(arrays["reference_exact"][group, number])
    return f"Reference: {REFERENCE_KINDS[exact]}."


def _price_fits_note(price_fits, finished):
    """The local fits of the price of an edge that the scorer of each
    finished run made before its counter started (``Run.price_fits``),
    as a sentence, or none when no run finished."""
    found = np.asarray(price_fits, dtype=float)[np.asarray(finished, bool)]
    if np.isnan(found).any():
        raise ValueError("A run that finished has no count of price fits")
    counts = sorted(set(found.astype(int).tolist()))
    if not counts:
        return []
    if counts == [0]:
        return ["No local fit precedes the counter of a run (no price)."]
    span = str(counts[0]) if len(counts) == 1 else f"{counts[0]}-{counts[-1]}"
    return [
        "Local fits leave out those of the price of an edge, "
        f"{span} per run, made on its scorer before its counter starts; a "
        "graph that needs one of those local scores later finds it "
        "computed."
    ]


def _cap_note(cap):
    """What "stopped by the cap" counts, and how the stored proposals are
    counted. A round that the limit of evaluations cut short ends the run
    at that limit, so the share does not depend on how that round is
    counted."""
    return (
        "Stopped by the cap: share of the runs that finished which made "
        f"{cap} L proposals before they evaluated L graphs, L the run's "
        "limit of evaluations (B, or the longer budget); the cap is checked "
        "between rounds. Proposals count the steps of chains and the "
        "children of generations that were completed, and the moves a "
        "greedy climb scanned: the step or the generation that the limit "
        "cut short is not counted, while a climb counts the neighbour the "
        "limit denied. Such a round ends the run at L evaluations, so this "
        "does not change the share."
    )


def _search_notes(arrays, group, number, factors):
    """Size, budget, the kind of reference, how it compares with the truth
    and with the reference search, what the cost columns count and the
    rule of "best = truth"; ``factors`` are the budgets of the runs in
    units of B. The systems left out follow in the table's own notes."""
    valid = group & _with_reference(arrays, number)
    reference = arrays["reference"][valid, number]
    truth = arrays["truth_loss"][valid, number]
    found = arrays["reference_search"][valid, number]
    # The order of the stored diagnostics ("truth_reached" and
    # "search_failure" test a loss against J(truth)): the tolerance of
    # ``tied`` scales with its second argument, so near it the other order
    # can call J(truth) tied where a run at the reference misses it.
    beaten = (truth < reference) & ~_ties(reference, truth)
    alone = (found < reference) | _ties(found, reference)
    # A system whose datasets were not built holds no budget.
    budgets = sorted(set(arrays["budget"][group & _built(arrays)].tolist()))
    if _whole(arrays["reference_exact"][group, number]):
        minimisers = mean_cell(
            arrays["minimisers"][group, number], valid[group], 1
        )
        lost = int(arrays["reference_search_failed"][valid, number].sum())
        # The task stops when J(truth) is below the minimum and not tied
        # with it, so J(truth) may lie below it within the tolerance.
        compared = (
            f"{minimisers} minimisers on average; J(truth) is never below "
            f"it by more than the tie tolerance ({TIE_RULE}; checked); the "
            f"reference search reached it on {int(alone.sum())} of "
            f"{int(valid.sum())} systems"
            + (f" and failed on {lost}." if lost else ".")
        )
    else:
        compared = (
            "J(truth) is below it by more than the tie tolerance "
            f"({TIE_RULE}) on {int(beaten.sum())} of {int(valid.sum())} "
            "systems; the reference search alone ties it on "
            f"{int(alone.sum())}."
        )
    finished = ~arrays["failed"][valid, number]
    longer = sorted({factor for factor in factors if factor != 1})
    size = f"{int(group.sum())} systems, B = {budgets}"
    if longer:
        size += "; the longer runs have " + ", ".join(f"{f} B" for f in longer)
    return [
        f"{size}.",
        f"{_reference_note(arrays, group, number)} {compared}",
        " ".join(
            [
                "Reached: a graph that ties or beats the reference; "
                "evaluations and local fits to the first such graph are "
                "medians over the runs that reached it. Gap: lowest J found "
                "- reference."
            ]
            + _price_fits_note(
                arrays["measures"][valid, number, :, _PRICE_FITS], finished
            )
        ),
        _ties_note(
            arrays["measures"][valid, number, :, _TIES], finished, "runs"
        ),
        SEARCH_SHARE_NOTE,
    ]


def _baseline(runs):
    """The column of ``SEARCH_BASELINE``, the run every other run is
    compared with, or None in a part without it."""
    return runs.index(SEARCH_BASELINE) if SEARCH_BASELINE in runs else None


NO_BASELINE_NOTE = (
    f"No run of {SEARCH_BASELINE} in this part: the comparisons of each run "
    "with it are left out."
)


def _against_baseline(arrays, columns, groups, number, title, notes=()):
    """McNemar of "reached the reference" between each run and the run of
    ``SEARCH_BASELINE``, per group, over the systems with a reference on
    landscape ``number``; ``columns`` is (names of the runs, column of
    the baseline), ``notes`` go before those of the systems left out."""
    runs, baseline = columns
    measures, failures = arrays["measures"], arrays["failed"]
    reached = SEARCH_MEASURES.index("reached")
    valid = _with_reference(arrays, number)
    rows = []
    for m, name in enumerate(runs):
        if m == baseline:
            continue
        cells = []
        for _, group in groups:
            chosen = np.flatnonzero(group & valid)
            cells.append(
                mcnemar_cell(
                    measures[chosen, number, m, reached],
                    measures[chosen, number, baseline, reached],
                    (
                        failures[chosen, number, m],
                        failures[chosen, number, baseline],
                    ),
                    len(chosen),
                )
            )
        rows.append([name] + cells)
    return Table(
        title,
        ["run"] + [label for label, _ in groups],
        rows,
        [
            f"Cell: only the run : only {SEARCH_BASELINE}, exact p-value, "
            "over the systems with a reference; a failed run is a miss, "
            "[a / b failed] counts them."
        ]
        + [
            f"{label}: {_reference_note(arrays, group, number)}"
            for label, group in groups
        ]
        + list(notes)
        + [
            f"{label}: {note}"
            for label, group in groups
            for note in _left_out_note(arrays, group, number)
        ],
    )


def _after_climb(record):
    """The columns of the runs whose chains start where a greedy climb
    ends, by the kind of their method in the record (the methods, then the
    longer runs, as the runs are ordered)."""
    config = record["configuration"]
    methods = list(config["methods"]) + list(config["longer"])
    runs = record["runs"]
    if len(methods) != len(runs) or not all(
        run.startswith(method["name"])
        for run, method in zip(runs, methods, strict=True)
    ):
        raise ValueError("The runs of the record are not its methods")
    kinds = [method["kind"] for method in methods]
    return [m for m, kind in enumerate(kinds) if kind == AFTER_CLIMB]


def _unstepped_notes(arrays, record, chosen, number):
    """Per run of chains after a climb: on how many of its finished runs on
    ``chosen`` the climb used the whole limit, so that no chain made a
    step, and what such a run holds then. Counted from the stored arrays
    as the runs without a retained sample; one that did not evaluate its
    whole limit would have stopped for another reason, which the note
    would misstate: an error."""
    notes = []
    for m in _after_climb(record):
        ran = chosen[~arrays["failed"][chosen, number, m]]
        samples = arrays["sample_edges"][ran, number, m]
        unstepped = np.isnan(samples).all(axis=1)
        limit = arrays["budget"][ran] * record["factors"][m]
        whole = arrays["measures"][ran, number, m, _EVALUATIONS] == limit
        if (unstepped & ~whole).any():
            raise ValueError(
                f"{record['runs'][m]}: a run kept no state before its limit"
            )
        notes.append(
            f"{record['runs'][m]}: on {int(unstepped.sum())} of the "
            f"{len(ran)} runs that finished, the climb used the whole "
            "limit, so no chain made a step and no state was kept; the "
            "population of such a run, at every mark and at the end, is the "
            "graph of lowest J the climb evaluated."
        )
    return notes


def _held_at_marks(arrays, record, at, steps):
    """Systems x marks: whether the run reached the mark. A run the cap
    stopped earlier holds no population there."""
    number, m = at
    limit = arrays["budget"] * record["factors"][m]
    evaluations = arrays["measures"][:, number, m, _EVALUATIONS]
    return np.stack(
        [evaluations >= (limit >> k) for k in reversed(range(steps))],
        axis=1,
    )


def _diversity_cell(arrays, at, kept):
    distinct = mean_cell(arrays["distinct"][at], kept, 1)
    return f"{distinct} / {mean_cell(arrays['distance'][at], kept, 1)}"


def search_tables(arrays, record):
    """Part ``search``: one condition, every landscape and body count,
    over the systems with a reference."""
    config = record["configuration"]
    condition = config["condition"]["name"]
    named = [_conditions_note([config["condition"]])]
    landscapes = _names(config, "landscapes")
    runs, samplers = record["runs"], record["samplers"]
    bodies = _bodies(arrays)
    groups = [(f"{n} bodies", bodies == n) for n in sorted(set(bodies))]
    measures, failures = arrays["measures"], arrays["failed"]
    column = {name: k for k, name in enumerate(SEARCH_MEASURES)}
    steps = config["checkpoints"]
    marks = [f"L/{1 << k}" if k else "L" for k in reversed(range(steps))]
    baseline = _baseline(runs)
    without = [] if baseline is not None else [NO_BASELINE_NOTE]
    tables = []
    for number, landscape in enumerate(landscapes):
        valid = _with_reference(arrays, number)
        unstepped = {
            label: _unstepped_notes(
                arrays, record, np.flatnonzero(group & valid), number
            )
            for label, group in groups
        }
        labelled = [
            f"{label}: {note}"
            for label, _ in groups
            for note in unstepped[label]
        ]
        for label, group in groups:
            chosen = np.flatnonzero(group & valid)
            rows = []
            for m, name in enumerate(runs):
                failed = failures[chosen, number, m]
                found = measures[chosen, number, m]
                hit = ~failed & (found[:, column["reached"]] == 1)
                rows.append(
                    [
                        name,
                        success_cell(
                            found[:, column["reached"]], failed, len(chosen)
                        ),
                        success_cell(
                            found[:, column["truth_reached"]],
                            failed,
                            len(chosen),
                        ),
                        success_cell(
                            found[:, column["exact"]], failed, len(chosen)
                        ),
                        median_cell(found[:, column["hit_evaluations"]], hit),
                        median_cell(found[:, column["hit_fits"]], hit),
                        mean_cell(found[:, column["gap"]], ~failed, 1),
                        mean_cell(found[:, column["hamming"]], ~failed, 1),
                        mean_cell(found[:, column["capped"]], ~failed),
                        median_cell(found[:, column["seconds"]], ~failed, 1),
                    ]
                )
            tables.append(
                Table(
                    f"Search, {landscape}, {condition}, {label}",
                    [
                        "run",
                        "reached",
                        "reached J(truth)",
                        "best = truth",
                        "evaluations to reach",
                        "fits to reach",
                        "gap",
                        "SHD of best",
                        "stopped by the cap",
                        "seconds",
                    ],
                    rows,
                    _search_notes(arrays, group, number, record["factors"])
                    + [_cap_note(config["cap"])]
                    + named
                    + unstepped[label]
                    + _left_out_note(arrays, group, number)
                    + without,
                )
            )
        if baseline is not None:
            tables.append(
                _against_baseline(
                    arrays,
                    (runs, baseline),
                    groups,
                    number,
                    f"McNemar, reached the reference: each run against "
                    f"{SEARCH_BASELINE}, {landscape}, {condition}",
                    named + labelled,
                )
            )
        for label, group in groups:
            chosen = np.flatnonzero(group & valid)
            left_out = _left_out_note(arrays, group, number)
            gaps, diversity = [], []
            for m, name in enumerate(runs):
                finished = ~failures[chosen, number, m]
                gaps.append(
                    [name]
                    + [
                        median_cell(
                            arrays["gap_at"][chosen, number, m, k], finished, 1
                        )
                        for k in range(steps)
                    ]
                )
                at_marks = _held_at_marks(arrays, record, (number, m), steps)
                diversity.append(
                    [name]
                    + [
                        _diversity_cell(
                            arrays,
                            (chosen, number, m, k),
                            finished & at_marks[chosen, k],
                        )
                        for k in range(steps)
                    ]
                )
            tables.append(
                Table(
                    f"Lowest J found - reference over time, {landscape}, "
                    f"{condition}, {label}",
                    ["run"] + marks,
                    gaps,
                    [
                        "L is the run's own limit: B, or the longer budget; "
                        "medians over the runs that finished, [k] their "
                        "number when it is smaller than the systems with a "
                        "reference.",
                        _reference_note(arrays, group, number),
                    ]
                    + named
                    + unstepped[label]
                    + left_out,
                )
            )
            tables.append(
                Table(
                    f"Diversity over time, {landscape}, {condition}, {label}",
                    ["run"] + marks,
                    diversity,
                    [
                        "Distinct graphs / mean Hamming distance between "
                        "the graphs a run holds (chains, members or local "
                        "minima), means over the runs that finished and "
                        "reached the mark; [k]: their number when it is "
                        "smaller than the systems with a reference, as a "
                        "run failed or the cap stopped it before the mark "
                        "on the others.",
                        "Read at the end of the round in which the run "
                        "reached the mark, so a population may be that of "
                        "a few more evaluations; for greedy search and the "
                        "chains after a climb a round is a whole climb, so "
                        "at an early mark it may be that of many more.",
                    ]
                    + named
                    + unstepped[label]
                    + left_out,
                )
            )
        rows = []
        for m, name in enumerate(runs):
            row = [name]
            for _, group in groups:
                chosen = np.flatnonzero(group & valid)
                ran = chosen[~failures[chosen, number, m]]
                truth = arrays["truth_edges"][ran]
                for key in ("sample_edges", "final_edges"):
                    if key == "sample_edges" and not samplers[m]:
                        row.append("-")
                        continue
                    row.append(
                        calibration_cell(
                            arrays[key][ran, number, m], truth, len(chosen)
                        )
                    )
            rows.append(row)
        tables.append(
            Table(
                f"Calibration of edge frequencies, {landscape}, {condition}",
                ["run"]
                + [
                    f"{label}, {kind}"
                    for label, _ in groups
                    for kind in ("samples", "final population")
                ],
                rows,
                [
                    "Brier / ECE (10 bins) of the frequency of each candidate "
                    "edge against the truth, pooled over the systems with a "
                    "reference on which the run finished and their edges, "
                    "[k] the systems when they are fewer. Samples: the states "
                    "a sampler kept after the burn-in; the pool holds only "
                    "the runs that kept some, a run that kept none is left "
                    "out of it."
                ]
                + named
                + labelled
                + [
                    f"{label}: {note}"
                    for label, group in groups
                    for note in _left_out_note(arrays, group, number)
                ],
            )
        )
    return tables + failure_tables(record, f"Search, {condition}", named)
