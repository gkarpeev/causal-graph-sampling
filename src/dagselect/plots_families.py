"""Figures of the families beyond the random linear models: the literature
baselines on random models, the physical equations (family I), the
lumped chains (family II) and the light tunnel (family IV).

As in ``plots``, whose style, palette, labels and shared pieces these
figures take, a figure function takes loaded parts, each (arrays,
record, config), returns the figure and its caption data, and reads no
file. The numbers drawn come from the functions that build the tables
of the family (``experiment_chambers_tables``,
``experiment_equations_tables``, ``experiment_lumped_tables``) or from
the same rule, which the tests pin to the tables. The tables of the
literature baselines are built in the environment of their methods
(``scripts/run_q1_baselines.py``): a figure reads the stored parts of
the baselines by the rules of those tables, and checks the printed cells
against the parts when the tables are available.

The light tunnel has no interval: its subsamples are drawn from one
recording of each experiment and are not independent.
"""

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.colors import to_hex, to_rgb
from matplotlib.lines import Line2D

from . import baselines_equations as sindy
from .baselines import (
    ALL_ROWS,
    DECLARED,
    DEFAULT,
    DEFAULT_IS_TUNED,
    KNOWN_TARGETS,
    MEASURES,
    REGIME_ZERO,
    TARGETS_WITHHELD,
    TUNED,
    Baseline,
)
from .baselines_families import price_curve_columns
from .data import NOISE
from .experiment import Condition
from .experiment_chambers import (
    DECLARED_FACTOR,
    DEFAULT_FACTOR,
    EXACT_MEASURES,
    PRICE_FACTORS,
)
from .experiment_chambers_tables import (
    _matched,
    check_shifts,
    criterion_curves,
)
from .experiment_criteria import OWN_SHIFT, SHIFTS
from .experiment_equations import KINDS
from .experiment_equations_tables import (
    PRICE_ROWS,
    _assigned,
    _exact,
    _hit_values,
    _measure,
    _price_groups,
    _right,
    _valid,
    price_choices,
)
from .experiment_lumped import MASKS, WITH_PRIOR
from .experiment_lumped_tables import _bodies, _built, _whole
from .experiment_prices import (
    DEFAULT_MULTIPLIER,
    design,
    hidden_pairs,
    price_name,
)
from .experiment_prices_tables import DOUBLED
from .experiment_prices_tables import _column as _price_column
from .experiment_tables import _indexed_rows
from .plots import (
    AXIS,
    COLORS,
    ENGLISH,
    INK,
    LABELS,
    LINE,
    MARKER,
    MARKERS,
    RUSSIAN,
    SECONDARY,
    WIDTH,
    _check_outcomes,
    _criteria_arrays,
    _dashed,
    _handle,
    _points,
    _reject,
    _weak_handle,
    configure,
    counted_share,
    share,
    wilson,
)

# ---------------------------------------------------------------------
# Family IV: the price of an edge on the light tunnel (F11)

# The lines of F11 as (key, legend label): the two criteria that the
# tables of the tunnel propose, from part 4, and the regime likelihood
# under the own shift of each regime, from part 5. Part 5 under the
# shared shift is the second line again, which ``tunnel_lines`` checks.
TUNNEL_LINES = (
    ("pooled", "pooled, place known"),
    ("regime", "regime, place hidden"),
    ("regime, own shift", "regime, own shift, place hidden"),
)
# The criterion of part 4 behind each line drawn from it.
TUNNEL_LIKELIHOODS = {"pooled": "pooled", "regime": "regime, hidden"}
# The literature algorithms that take a price of an edge, as (method,
# view of the data, label): GES on the rows of regime 0, GIES given the
# targets, GnIES estimating them.
TUNNEL_BASELINES = (
    ("ges", REGIME_ZERO, "ges, regime 0"),
    ("gies", KNOWN_TARGETS, "gies"),
    ("gnies", TARGETS_WITHHELD, "gnies"),
)
# Plain BIC and the price declared in advance: the published setting of
# the algorithms and the paper's criterion "+ 2γ".
TUNNEL_PRICES = (DEFAULT_FACTOR, DECLARED_FACTOR)
# The literature marks stand left of their price on the log axis, each
# algorithm at its own place: beside the markers of the lines rather than
# over them, and apart where they share a value, as all do on the cell
# "channels". A name written at each mark met the lines in three cells
# of four, so each algorithm has its shape and an entry in the legend.
BESIDE = {"ges": 2**-0.36, "gies": 2**-0.24, "gnies": 2**-0.12}


def stored_baselines(config):
    """The baselines of a part of the literature baselines as
    ``baselines.Baseline``. A part read through its record holds them as
    the record wrote them, the settings as lists."""
    return tuple(
        item
        if isinstance(item, Baseline)
        else Baseline(
            **{
                **item,
                "settings": tuple(tuple(pair) for pair in item["settings"]),
            }
        )
        for item in config.baselines
    )


def baseline_cell(config):
    """The key of the cell of the light tunnel that a part of the
    literature baselines ran on."""
    design = config.design
    cell = design["cell"] if isinstance(design, dict) else design.cell
    return cell["key"] if isinstance(cell, dict) else cell.key


def _counted(outcomes, failed, **location):
    """Return a binary share and its failure count, raising ValueError
    on an invalid outcome at the original position in the part."""
    return (
        *share(outcomes, failed, **location),
        int(np.count_nonzero(failed)),
    )


def tunnel_lines(prices, shift):
    """The lines of F11 on one cell: the factors of the price and, for
    each key of ``TUNNEL_LINES``, per factor the ``share`` of the
    subsamples whose exact minimum is unique and is the published graph,
    a failed run counted as wrong, with the failed runs. The criteria of
    part 4 come as the
    tables take them (``criterion_curves``, the table "the exact minimum
    is unique and is the published graph, at every total price c"), the
    own shift of part 5 by the rule of its table
    (``_share_distance_cell``). The shared shift of part 5 must repeat
    the regime likelihood with the targets hidden of part 4 on every
    subsample (``check_shifts``), so that line is drawn once."""
    arrays, price_info, config = prices
    shift_arrays, shift_info, shift_config = shift
    part = price_info.get("part", f"chambers_prices_{config.cell.key}")
    other = shift_info.get("part", f"chambers_shift_{shift_config.cell.key}")
    # The table helpers expect the column descriptions in a record.
    record = {
        "cell": config.cell.key,
        "tuning": config.tuning,
        "criteria": [item.name for item in config.criteria],
    }
    shift_record = {
        "cell": shift_config.cell.key,
        "shifts": list(SHIFTS),
        "criteria": [item.name for item in shift_config.criteria],
        "factors": list(shift_config.factors),
    }
    factors = list(config.factors)
    if shift_record["factors"] != factors:
        raise ValueError(f"{part} and {other} hold different prices")
    # criterion_curves compares raw outcomes with 1. Check them before
    # that comparison can turn a missing outcome into a miss.
    _check_outcomes(
        arrays["measures"][..., EXACT_MEASURES.index("unique")],
        arrays["failed"],
        part,
        axes=("subsample", "criterion"),
    )
    _check_outcomes(
        shift_arrays["measures"][..., EXACT_MEASURES.index("unique")],
        shift_arrays["failed"],
        other,
        axes=("subsample", "shift", "criterion"),
    )
    check_shifts(
        (shift_arrays, shift_record),
        (arrays, record),
        (other, part),
    )
    curves = criterion_curves(arrays, record, config)
    found = {}
    for key, likelihood in TUNNEL_LIKELIHOODS.items():
        curve = curves[likelihood]
        found[key] = [
            _counted(curve.right[:, at], curve.failed[:, at])
            for at in range(len(factors))
        ]
    own = SHIFTS.index(OWN_SHIFT)
    unique = shift_arrays["measures"][
        :, own, :, EXACT_MEASURES.index("unique")
    ]
    failed = shift_arrays["failed"][:, own]
    found["regime, own shift"] = [
        _counted(unique[:, at], failed[:, at]) for at in range(len(factors))
    ]
    return factors, found


def tunnel_baselines(baselines, prices):
    """Return recovery shares and failure counts by method and price.

    A refusal leaves the subsample out of that mark. A failure counts
    as a miss. Raise ValueError for unmatched subsamples, missing or
    duplicate price columns, or invalid or inconsistent outcomes.
    """
    arrays, info, config = baselines
    price_arrays, record, price_config = prices
    cell = price_config.cell.key
    part = info.get("part", f"baselines_chambers_{cell}")
    _matched(
        price_arrays["index"],
        price_arrays["digest"],
        arrays["index"],
        arrays["digest"],
        (record.get("part", f"chambers_prices_{cell}"), part),
    )
    skipped = arrays["skipped"]
    unavailable = arrays["failed"] | skipped
    for name in ("class_match", "exact"):
        _check_outcomes(
            arrays["measures"][..., MEASURES.index(name)],
            unavailable,
            f"{part}, {name}",
            axes=("subsample", "method"),
        )
    # price_outcomes requires a complete grid. Keep its check that a
    # class match identifies the published graph wherever a method ran.
    columns = price_curve_columns(stored_baselines(config))
    right = arrays["measures"][..., MEASURES.index("class_match")]
    exact = arrays["measures"][..., MEASURES.index("exact")]
    grid = np.zeros(right.shape[1], dtype=bool)
    for indices in columns.values():
        grid[indices] = True
    _reject(
        grid & ~unavailable & (right != exact),
        part,
        "a class match disagrees with exact recovery",
        axes=("subsample", "method"),
    )
    found = {}
    for method, view, _ in TUNNEL_BASELINES:
        found[method] = []
        for factor in TUNNEL_PRICES:
            column = columns[method, view][PRICE_FACTORS.index(factor)]
            ran = ~skipped[:, column]
            found[method].append(
                _counted(right[ran, column], arrays["failed"][ran, column])
            )
    return found


def _cell_title(config):
    """The cell as the tables describe it (``Cell.label``)."""
    cell = config.cell
    return LABELS["cell"].format(
        LABELS[f"cell {cell.key}"],
        len(cell.variables),
        len(cell.experiments),
        cell.observational,
        cell.interventional,
    )


def chambers_price(*parts):
    """F11: at which price of an edge is the exact minimum the published
    graph of the light tunnel? A panel per cell, ``parts`` as (part 4,
    part 5, the literature baselines) of each cell in turn. Lines: the
    share of subsamples whose exact minimum is unique and is the
    published graph against the multiple c of the BIC price of an edge,
    for the pooled likelihood with the place of every intervention known
    and the regime likelihood with the place hidden, under the shift that
    the regimes share and under its own shift (``tunnel_lines``); gray
    marks beside c = 1 and c = 2: the literature algorithms that take a
    price (``tunnel_baselines``). No interval: the subsamples of a cell
    share one recording."""
    configure()
    if not parts or len(parts) % 3:
        raise ValueError("F11 takes (part 4, part 5, baselines) per cell")
    cells = [parts[start : start + 3] for start in range(0, len(parts), 3)]
    rows = (len(cells) + 1) // 2
    figure, axes = plt.subplots(
        rows,
        2,
        figsize=(WIDTH, 2.6 * rows + 1.1),
        sharex=True,
        sharey=True,
        squeeze=False,
        layout="constrained",
    )
    caption = {
        "cells": [],
        "shares": [],
        "coinciding lines": [],
        "literature": [],
        "failed runs": [],
    }
    for axis, (prices, shift, baselines) in zip(axes.flat, cells):
        arrays, _, config = prices
        cell = config.cell.key
        found = {shift[2].cell.key, baseline_cell(baselines[2])}
        if found != {cell}:
            raise ValueError(f"cell {cell}: the parts come from {found}")
        factors, lines = tunnel_lines(prices, shift)
        total = len(arrays["index"])
        caption["cells"].append([cell, total])
        for key, _ in TUNNEL_LINES:
            values, _, runs, failed = map(list, zip(*lines[key]))
            axis.plot(
                factors,
                values,
                color=COLORS[key],
                linewidth=LINE,
                zorder=3,
                gid=key,
            )
            _points(axis, factors, values, runs, total, key)
            caption["shares"].append([cell, key, *values])
            caption["failed runs"] += [
                [cell, key, factor, count]
                for factor, count in zip(factors, failed)
                if count
            ]
        # A line drawn over another with the same values hides it; the
        # caption has to say that both are there.
        drawn = [key for key, _ in TUNNEL_LINES]
        caption["coinciding lines"] += [
            [cell, first, second]
            for number, first in enumerate(drawn)
            for second in drawn[number + 1 :]
            if [item[0] for item in lines[first]]
            == [item[0] for item in lines[second]]
        ]
        marks = tunnel_baselines(baselines, prices)
        for method, _, _ in TUNNEL_BASELINES:
            values, _, runs, failed = map(list, zip(*marks[method]))
            x = np.array(TUNNEL_PRICES) * BESIDE[method]
            _points(axis, x, values, runs, total, method)
            caption["literature"].append([cell, method, *values])
            caption["failed runs"] += [
                [cell, method, factor, count]
                for factor, count in zip(TUNNEL_PRICES, failed)
                if count
            ]
        axis.set_title(_cell_title(config), loc="left")
    for axis in axes.flat[len(cells) :]:
        axis.set_visible(False)
    left = PRICE_FACTORS[0] * min(BESIDE.values()) / 1.25
    for axis in axes.flat:
        axis.set_xscale("log", base=2)
        axis.set_xticks(
            list(PRICE_FACTORS), [f"{factor:g}" for factor in PRICE_FACTORS]
        )
        axis.minorticks_off()
        axis.set_xlim(left, PRICE_FACTORS[-1] * 1.2)
        axis.set_ylim(-0.04, 1.04)
        axis.set_yticks([0, 0.25, 0.5, 0.75, 1], ["0", "", "0.5", "", "1"])
    for axis in axes[-1]:
        axis.set_xlabel(LABELS["price"])
    figure.supylabel(LABELS["published"], fontsize=9)
    handles = [_handle(key) for key, _ in TUNNEL_LINES] + [
        _handle(method, line=False) for method, _, _ in TUNNEL_BASELINES
    ]
    labels = [LABELS[label] for _, label in TUNNEL_LINES] + [
        LABELS[label] for _, _, label in TUNNEL_BASELINES
    ]
    # The lines in the first column of the legend, the literature beside
    # them.
    figure.legend(
        handles,
        labels,
        loc="outside lower center",
        ncol=2,
        handlelength=2.2,
        columnspacing=1.6,
    )
    return figure, caption


# ---------------------------------------------------------------------
# The literature baselines on random linear models (F7)

# The rows of the literature as (method, view): each algorithm on the
# view of the data its table compares, every row of every regime for
# those that take one matrix (PC, GES, NOTEARS), the rows the criteria
# read; their views of regime 0 alone stay in the tables.
LITERATURE_ROWS = (
    ("pc", ALL_ROWS),
    ("ges", ALL_ROWS),
    ("notears", ALL_ROWS),
    ("gies", KNOWN_TARGETS),
    ("igsp", KNOWN_TARGETS),
    ("ut-igsp", TARGETS_WITHHELD),
    ("gnies", TARGETS_WITHHELD),
    ("gnies-every", TARGETS_WITHHELD),
)
# The setting of the main mark and of the lighter one, by role: the
# published default, and the setting tuned on the tuning datasets. GnIES
# with every node declared a target is never tuned; its second setting
# is the doubled price fixed in advance.
MAIN_ROLES = (DEFAULT, DEFAULT_IS_TUNED)
SECOND_ROLES = (TUNED, DECLARED)
# The declared criteria of the tables of the baselines as (score,
# targets hidden), their exact minima from experiment 4 at the price
# declared in advance (the main mark) and at plain BIC (the lighter one).
PROPOSED_ROWS = (("pooled", False), ("regime", True))
PROPOSED_PRICES = (DOUBLED, DEFAULT_MULTIPLIER)
EXACT_TITLE = "(a) the answer is the true DAG (share of datasets)"
# Where the main and the lighter mark of a row stand about it.
SLOTS = (-0.15, 0.15)
# The lighter mark is its colour mixed with this much white, and drawn
# smaller: its outline in the full colour would otherwise make it look
# the larger of the two.
TINT = 0.55
LIGHTER_SIZE = 0.8


def tint(color):
    """``color`` mixed with ``TINT`` of white: the lighter mark of a row,
    which a hollow mark would confuse with a point on fewer runs."""
    return to_hex([TINT + (1 - TINT) * value for value in to_rgb(color)])


def _mark_style(key, slot):
    """Marker settings of the main (slot 0) or the lighter (slot 1) mark
    of a row."""
    color = COLORS[key]
    return {
        "marker": MARKERS[key],
        "markersize": MARKER * (LIGHTER_SIZE if slot else 1),
        "color": color,
        "markerfacecolor": tint(color) if slot else color,
        "markeredgecolor": color if slot else "white",
        "markeredgewidth": 0.8,
    }


def noise_pair(config):
    """The numbers of the condition with a noise intervention in every
    node and the place known and of the condition of the same design with
    the place hidden (``experiment_prices.hidden_pairs``), and the
    conditions of the part."""
    conditions = [
        Condition(**item) if isinstance(item, dict) else item
        for item in config.conditions
    ]
    found = [
        (known, hidden)
        for known, hidden in hidden_pairs(conditions)
        if conditions[known].kind == NOISE
        and conditions[known].targets is None
    ]
    if len(found) != 1:
        raise ValueError(
            "a part of the baselines needs one condition with a noise "
            f"intervention in every node and its hidden pair, not {found}"
        )
    return (*found[0], conditions)


def literature_shares(part):
    """For each row of ``LITERATURE_ROWS``, {0: main, 1: lighter} as
    (name of the setting, share, successes, datasets, failed runs) of the
    datasets with the place known on which the answer is the true DAG,
    fully directed (``baselines.MEASURES`` "exact"), a failed run counted
    as no success: the cells of the table "(a) the answer is the true
    DAG"."""
    arrays, record, config = part
    source = record.get("part", "baselines")
    known, _, _ = noise_pair(config)
    rows = np.flatnonzero(arrays["condition"] == known)
    exact = arrays["measures"][..., MEASURES.index("exact")]
    found = {}
    for column, item in enumerate(stored_baselines(config)):
        if (item.method, item.view) not in LITERATURE_ROWS:
            continue
        if item.role in MAIN_ROLES:
            slot = 0
        elif item.role in SECOND_ROLES:
            slot = 1
        else:
            continue
        settings = found.setdefault((item.method, item.view), {})
        if slot in settings:
            raise ValueError(
                f"{source}, {item.name}: a second setting in one role"
            )
        method = f"{source}, method {column} ({item.name})"
        _reject(
            arrays["skipped"][rows, column], method, "refused dataset", rows
        )
        failed = arrays["failed"][rows, column]
        values = exact[rows, column]
        cell = _counted(values, failed, part=method, rows=rows)
        settings[slot] = (item.name, *cell)
    missing = [row for row in LITERATURE_ROWS if 0 not in found.get(row, {})]
    if missing:
        raise ValueError(f"{source}: no default setting of {missing}")
    return found


def _table_rows(table):
    rows = {}
    for label, *cells in table["rows"]:
        if label in rows:
            raise ValueError(f"duplicate row {label} in {table['title']}")
        rows[label] = cells
    return rows


def _exact_table(tables, names):
    """The table "(a) the answer is the true DAG" of the part whose
    conditions are ``names``: its rows by label."""
    found = [
        table
        for table in tables["tables"]
        if table["title"].endswith(EXACT_TITLE)
        and table["columns"] == ["method", *names]
    ]
    if len(found) != 1:
        raise ValueError(f"{len(found)} tables of exact recovery on {names}")
    return _table_rows(found[0])


def _share_text(found, total):
    """A share as the tables of the baselines print it."""
    value, _, runs, failed = found
    if not runs:
        return "—"
    text = f"{value:.3f}"
    if runs < total:
        return f"{text} [{runs}]"
    return f"{text} [{failed} failed]" if failed else text


def _check_row(table, label, expected):
    if table.get(label) != expected:
        raise ValueError(
            f"the stored table disagrees on {label}: "
            "rebuild the tables of the baselines"
        )


def _check_literature(part, subsets, table):
    """Check all columns of the algorithm settings represented in F7."""
    arrays, record, config = part
    source = record.get("part", "baselines")
    exact = arrays["measures"][..., MEASURES.index("exact")]
    for column, item in enumerate(stored_baselines(config)):
        if (item.method, item.view) not in LITERATURE_ROWS:
            continue
        if item.role not in (*MAIN_ROLES, *SECOND_ROLES):
            continue
        expected = []
        for rows in subsets:
            ran = rows[~arrays["skipped"][rows, column]]
            found = _counted(
                exact[ran, column],
                arrays["failed"][ran, column],
                part=f"{source}, method {column} ({item.name})",
                rows=ran,
            )
            expected.append(_share_text(found, len(rows)))
        _check_row(table, item.name, expected)


def proposed_shares(part, prices, tables=None):
    """Return share, successes, datasets, failures and refusals per
    (score, price) in experiment 4.

    The truth must be the unique exact minimiser. Each criterion counts
    the matching datasets its scorer accepted, with failures as misses.
    Raise ValueError for unmatched datasets, inconsistent tables,
    nonbinary outcomes or nonfinite values on completed runs.
    """
    arrays, _, config = part
    stored, record, price_config = prices
    known, hidden, conditions = noise_pair(config)
    source = record.get("part", f"e4_n{conditions[known].nodes}")
    subsets = [_indexed_rows(arrays, i) for i in range(len(conditions))]
    designs = [design(item) for item in price_config.conditions]
    paired = []
    for condition, rows in zip(conditions, subsets):
        if designs.count(design(condition)) != 1:
            raise ValueError(
                f"{source}: no unique design for {condition.name}"
            )
        other = _indexed_rows(stored, designs.index(design(condition)))
        for key in ("index", "digest"):
            if not np.array_equal(arrays[key][rows], stored[key][other]):
                raise ValueError(
                    f"{source}: {key} differs for {condition.name}"
                )
        paired.append(other)
    table = None
    if tables is not None:
        table = _exact_table(tables, [c.name for c in conditions])
        _check_literature(part, subsets, table)
    expanded_prices = _criteria_arrays(stored, source)
    shares = {}
    for score, place_hidden in PROPOSED_ROWS:
        condition = hidden if place_hidden else known
        rows = paired[condition]
        built = stored["digest"][rows] != ""
        for multiple in PROPOSED_PRICES:
            name = price_name(score, multiple)
            column = _price_column(price_config, name)
            cells = [
                counted_share(expanded_prices, rows, column, part=source)
                for rows in paired
            ]
            if table is not None:
                (label,) = [
                    row for row in table if row.startswith(f"E4 {name} (")
                ]
                _check_row(
                    table,
                    label,
                    [
                        _share_text(cell, len(rows))
                        for cell, rows in zip(cells, paired)
                    ],
                )
            # A dataset that could not be built has no design to refuse.
            refused = int(
                np.count_nonzero(built & stored["skipped"][rows, column])
            )
            shares[score, multiple] = (*cells[condition], refused)
    return shares


def baselines(*parts):
    """F7: how do the proposed criteria compare with the algorithms of
    the literature on random linear models? A panel per part of the
    baselines (5, 8 and 10 nodes), followed by the corresponding parts
    of experiment 4 and the optional stored tables. A row per algorithm
    (``LITERATURE_ROWS``) and per declared criterion (``PROPOSED_ROWS``).
    The x coordinate gives the share of datasets with a noise
    intervention in every node on which the answer is the true DAG, fully
    directed (for a criterion: the truth is its only exact minimiser),
    each with its Wilson 95 % interval over the datasets. An algorithm in
    gray at its published default, lighter at its tuned setting; a
    criterion in its colour at the price declared in advance, lighter at
    plain BIC. The criteria first, then the algorithms by their mean
    share at the default over the panels."""
    configure()
    tables = None
    if parts[-1] is None or isinstance(parts[-1], dict):
        *parts, tables = parts
    half = len(parts) // 2
    panels = []
    seen = set()
    for part, prices in zip(parts[:half], parts[half:], strict=True):
        known, hidden, conditions = noise_pair(part[2])
        nodes = conditions[known].nodes
        if nodes in seen:
            raise ValueError(f"duplicate panel for {nodes} nodes")
        seen.add(nodes)
        runs = [
            int(np.sum(part[0]["condition"] == number))
            for number in (known, hidden)
        ]
        panels.append(
            (
                literature_shares(part),
                proposed_shares(part, prices, tables),
                conditions[known],
                conditions[hidden],
                runs,
            )
        )
    mean = {
        row: np.mean([literature[row][0][1] for literature, *_ in panels])
        for row in LITERATURE_ROWS
    }
    methods = sorted(LITERATURE_ROWS, key=lambda row: -mean[row])
    order = [score for score, _ in PROPOSED_ROWS] + methods
    row_keys = [
        f"{score}, place {'hidden' if hidden else 'known'}"
        for score, hidden in PROPOSED_ROWS
    ] + [f"{method}, {view}" for method, view in methods]
    figure, axes = plt.subplots(
        1,
        len(panels),
        figsize=(WIDTH, 4.6),
        sharey=True,
        squeeze=False,
        layout="constrained",
    )
    axes = axes[0]
    caption = {
        "datasets": [],
        # The caption identifies rows by their original Russian names.
        "rows": [RUSSIAN[key] for key in row_keys],
        "shares": [],
        "one setting": [],
        "datasets per criterion": [],
        "failed runs": [],
        "refused runs": [],
    }
    for axis, (literature, proposed, known, hidden, runs) in zip(axes, panels):
        nodes = known.nodes
        caption["datasets"].append(
            [nodes, known.name, runs[0], hidden.name, runs[1]]
        )
        for number, row in enumerate(order):
            if row in literature:
                key = row[0]
                found = [
                    literature[row].get(slot) for slot in range(len(SLOTS))
                ]
                found = [None if item is None else item[1:4] for item in found]
                for item in literature[row].values():
                    if item[4]:
                        caption["failed runs"].append(
                            [nodes, item[0], item[4]]
                        )
                if found[1] is None:
                    caption["one setting"].append(
                        [nodes, caption["rows"][number]]
                    )
            else:
                key = row
                found = []
                for multiple in PROPOSED_PRICES:
                    value, successes, total, failed, refused = proposed[
                        row, multiple
                    ]
                    found.append((value, successes, total))
                    label = f"E4 {price_name(row, multiple)}"
                    caption["datasets per criterion"].append(
                        [nodes, label, total]
                    )
                    if failed:
                        caption["failed runs"].append([nodes, label, failed])
                    if refused:
                        caption["refused runs"].append([nodes, label, refused])
            caption["shares"].append(
                [
                    nodes,
                    key,
                    *(None if item is None else item[0] for item in found),
                ]
            )
            for slot, item in enumerate(found):
                if item is None:
                    continue
                value, successes, total = item
                low, high = wilson(successes, total)
                style = _mark_style(key, slot)
                gid = f"{key}, lighter" if slot else key
                y = number + SLOTS[slot]
                axis.hlines(
                    y,
                    low,
                    high,
                    color=style["markerfacecolor"],
                    linewidth=0.9,
                    gid=gid,
                )
                axis.plot(
                    [value],
                    [y],
                    linestyle="none",
                    zorder=4,
                    gid=gid,
                    **style,
                )
        axis.axhline(len(PROPOSED_ROWS) - 0.5, color=AXIS, linewidth=0.6)
        axis.set_title(LABELS["panel nodes"].format(nodes, runs[0]))
        axis.set_xlim(-0.03, 1.03)
        axis.set_xticks([0, 0.25, 0.5, 0.75, 1], ["0", "", "0.5", "", "1"])
        axis.grid(axis="y", visible=False)
        axis.tick_params(axis="y", length=0)
    axes[0].set_yticks(range(len(order)), [LABELS[key] for key in row_keys])
    axes[0].set_ylim(len(order) - 0.4, -0.6)
    axes[len(axes) // 2].set_xlabel(LABELS["true DAG"])
    handles, labels = [], []
    for key, text in (
        ("pc", "literature"),
        ("pooled", "pooled, place known"),
        ("regime", "regime, place hidden"),
    ):
        for slot in range(len(SLOTS)):
            handles.append(
                Line2D([], [], linestyle="none", **_mark_style(key, slot))
            )
            labels.append(LABELS[f"{text} {'second' if slot else 'main'}"])
    figure.legend(
        handles,
        labels,
        loc="outside lower center",
        ncol=3,
        handlelength=1.2,
        columnspacing=1.4,
    )
    return figure, caption


# ---------------------------------------------------------------------
# Family I: the physical equations (F12)

# The table prints both scalings. Keeping the columns as they are uses
# the package's own default scaling for both the tuned and default fits.
SINDY_ROWS = {
    "sindy tuned": f"STLSQ tuned, the model left out, {sindy.AS_THEY_ARE}",
    "sindy default": (
        f"STLSQ default ({sindy.describe(sindy.DEFAULT)}), {sindy.AS_THEY_ARE}"
    ),
}
SINDY_TITLE = "(i) the graph is the true graph (share of samples)"
# The groups of samples of the collection, the whole first: its mark is
# the large one, the kinds of sample the smaller ones.
COLLECTION_GROUPS = ("all", *KINDS)
SMALLER = 0.7
# The kinds stand above and below the mark of every sample: the three
# shares lie within a few hundredths, and side by side the marks hid
# each other.
GROUP_OFFSETS = {"all": 0.0, KINDS[0]: -0.24, KINDS[1]: 0.24}


def _check_collection(tables, groups, found):
    """Compare the printed shares and failure counts on the paired rows."""
    (table,) = [
        item
        for item in tables["tables"]
        if item["title"].endswith(SINDY_TITLE)
    ]
    headers = [f"{name} ({len(rows)})" for name, rows in groups.items()]
    if table["columns"] != ["method", *headers]:
        raise ValueError("the table of SINDy covers other samples")
    rows = _table_rows(table)
    labels = {name: f"criterion {name}" for name in PRICE_ROWS[:-1]}
    for key, label in (labels | SINDY_ROWS).items():
        # An empty group is printed as n/a in the SINDy table.
        expected = [
            _share_text(found[key][group], len(members))
            if len(members)
            else "n/a"
            for group, members in groups.items()
        ]
        _check_row(rows, label, expected)


def _criterion_shares(stored, choices, groups):
    """Return recovery shares and counts by criterion and sample group.

    The group indices refer to the rows of the criteria archive.
    """
    return {
        name: {
            group: _counted(
                _right(stored, choice, members), choice[2][members]
            )
            for group, members in groups.items()
        }
        for name, choice in choices.items()
    }


def collection_shares(criteria, baseline, tables=None):
    """Return the recovery share, successes, samples and failures for
    each method, overall and by sample kind.

    A criterion recovers the truth if it is the unique exact minimiser
    on a sample rebuilt for the criteria table. SINDy must return the
    true graph on a sample rebuilt by both parts. Its tuned setting
    uses the other models before restricting the comparison to pairs.
    Raise ValueError for inconsistent samples or tables, nonfinite
    minimiser counts on completed runs or nonbinary recovery outcomes.
    """
    stored, info, criteria_config = criteria
    part = info.get("part", "equations_criteria")
    record = {"criteria": [item.name for item in criteria_config.criteria]}
    arrays, description, config = baseline
    other = description.get("part", "baselines_equations")
    try:
        rows = sindy.paired_samples(arrays, stored)
    except ValueError as problem:
        raise ValueError(f"{other} and {part}: {problem}") from problem
    paired = np.flatnonzero(
        ~arrays["sample_failed"] & ~stored["sample_failed"][rows]
    )
    groups = dict(_price_groups(arrays, paired))
    _reject(
        ~stored["failed"]
        & ~stored["sample_failed"][:, None]
        & ~np.isfinite(stored["minimisers"]),
        part,
        "invalid minimiser count",
        axes=("sample", "criterion"),
    )
    try:
        rebuilt, choices, _ = price_choices(stored, record)
    except ValueError as problem:
        raise ValueError(f"{part}: {problem}") from problem
    found = _criterion_shares(
        stored, choices, dict(_price_groups(stored, rebuilt))
    )
    graphs, failed = sindy.tuned(
        arrays, *sindy.leave_one_model_out(arrays, config)
    )
    scaling = config.scalings.index(sindy.AS_THEY_ARE)
    default = config.settings.index(sindy.DEFAULT)
    for key, graphs, failed in (
        ("sindy tuned", graphs[:, scaling], failed[:, scaling]),
        (
            "sindy default",
            arrays["graphs"][:, scaling, default],
            arrays["failed"][:, scaling, default],
        ),
    ):
        right, _ = sindy.outcomes(graphs, failed, arrays["truth"])
        found[key] = {
            group: _counted(right[members], failed[members])
            for group, members in groups.items()
        }
    if tables is not None:
        # The SINDy table also prints the criteria on its paired samples.
        # Map these groups back to the row order of the criteria archive.
        matched = {key: rows[members] for key, members in groups.items()}
        compared = _criterion_shares(stored, choices, matched)
        _check_collection(tables, groups, found | compared)
    return found


def search_shares(search):
    """The right panel of F12, on the criterion of the build: for each
    method, (share of the samples on which it evaluated a minimiser of J
    within the budget, share on which its final choice is the truth,
    samples it ran on, failed runs), by the rules of the tables "a
    minimiser of J is evaluated within the budget" and "the final choice
    is the truth"; and the share of the samples on which the exact
    minimiser is the truth, with the samples that have a reference. A
    method is run only where the budget leaves it graphs beyond its
    starting ones, so rows on fewer samples stand on other samples."""
    arrays, record, config = search
    criterion = [item.of_build for item in config.criteria].index(True)
    part = record.get("part", "equations")
    source = f"{part}, criterion {criterion}"
    every = np.arange(len(arrays["row"]))
    reference = arrays["exact"][:, criterion, 0]
    ran = ~(arrays["failed"][:, criterion] | arrays["skipped"][:, criterion])
    _reject(
        ~np.isfinite(reference) & ran.any(axis=1),
        source,
        "invalid reference",
        axes=("sample",),
    )
    valid = _valid(arrays, criterion, every)
    exact = _exact(arrays, criterion, "unique", valid)
    _check_outcomes(
        exact,
        np.zeros(len(valid), dtype=bool),
        f"{source}, reference",
        valid,
        ("sample",),
    )
    found = {}
    for column, method in enumerate(config.methods):
        assigned = _assigned(arrays, criterion, column, every)
        failed = arrays["failed"][assigned, criterion, column]
        evaluations = _measure(
            arrays, criterion, column, "hit_evaluations", assigned
        )
        name = f"{source}, method {column} ({method.name})"
        _reject(
            ~failed & ~np.isfinite(evaluations),
            name,
            "invalid hit evaluations",
            assigned,
            ("sample",),
        )
        hit = _hit_values(arrays, criterion, column, assigned)
        chosen = _measure(arrays, criterion, column, "exact", assigned)
        hit_share, _, count, failures = _counted(hit, failed)
        recovery, _, _ = share(
            chosen, failed, part=name, rows=assigned, axes=("sample",)
        )
        found[method.name] = (hit_share, recovery, count, failures)
    return (
        config.criteria[criterion].name,
        found,
        float(np.mean(exact)),
        len(valid),
    )


def equations(criteria, search, baseline, tables=None):
    """F12: family I, the physical equations. Left: on the whole
    collection, the share of samples on which the true graph is
    recovered by each criterion (``PRICE_ROWS``) and by SINDy at its
    defaults and tuned on the other models (``collection_shares``), a
    large mark over every sample and smaller ones over each kind of
    sample. Right: the search at a budget of a quarter of the graphs on
    the criterion of the build (``search_shares``), per method the share
    of samples on which it evaluated the exact minimum (hollow) and on
    which its choice is the true graph (filled), the share of the exact
    minimum as a reference. No interval: the samples of a base sample
    are copies of one series, not independent draws."""
    configure()
    collection = collection_shares(criteria, baseline, tables)
    name, methods, exact, references = search_shares(search)
    figure, (left, right) = plt.subplots(
        1,
        2,
        figsize=(WIDTH, 3.9),
        layout="constrained",
        gridspec_kw={"width_ratios": (1, 1)},
    )
    caption = {
        "criteria samples": [
            [group, collection[PRICE_ROWS[0]][group][2]]
            for group in COLLECTION_GROUPS
        ],
        "SINDy samples": [
            [group, collection["sindy default"][group][2]]
            for group in COLLECTION_GROUPS
        ],
        "collection": [
            [key, *(collection[key][group][0] for group in COLLECTION_GROUPS)]
            for key in collection
        ],
        "search criterion": name,
        "exact minimum": [exact, references],
        "search": [
            [method, *values[:3]] for method, values in methods.items()
        ],
        "fewer samples": [],
        "failed runs": [
            [key, group, values[3]]
            for key, groups in collection.items()
            for group, values in groups.items()
            if values[3]
        ]
        + [
            [method, "search", values[3]]
            for method, values in methods.items()
            if values[3]
        ],
    }
    rows = list(collection)
    for number, key in enumerate(rows):
        color = COLORS[key]
        for group in COLLECTION_GROUPS:
            large = group == "all"
            left.plot(
                [collection[key][group][0]],
                [number + GROUP_OFFSETS[group]],
                linestyle="none",
                marker=MARKERS[group],
                markersize=MARKER * (1 if large else SMALLER),
                color=color,
                markerfacecolor=color if large else "white",
                markeredgecolor="white" if large else color,
                markeredgewidth=0.8 if large else 1.0,
                zorder=4 if large else 5,
                gid=f"{key} | {group}",
            )
    left.set_yticks(range(len(rows)), [LABELS[key] for key in rows])
    left.set_ylim(len(rows) - 0.5, -0.5)
    left.set_title(LABELS["collection"], loc="left")
    left.set_xlabel(LABELS["recovered"])
    order = list(methods)
    for number, method in enumerate(order):
        hit, chosen, samples, _ = methods[method]
        color = COLORS[method]
        right.plot(
            [hit, chosen],
            [number, number],
            color=color,
            linewidth=0.9,
            zorder=3,
            gid=f"{method} | span",
        )
        for value, filled, part in (
            (hit, False, "hit"),
            (chosen, True, "chosen"),
        ):
            right.plot(
                [value],
                [number],
                linestyle="none",
                marker=MARKERS[method],
                markersize=MARKER,
                color=color,
                markerfacecolor=color if filled else "white",
                markeredgecolor="white" if filled else color,
                markeredgewidth=0.8 if filled else 1.2,
                zorder=4,
                gid=f"{method} | {part}",
            )
        if samples < references:
            caption["fewer samples"].append([method, samples, references])
            # On the side of the row that its marks leave free.
            free_left = min(hit, chosen) > 1 - max(hit, chosen)
            right.annotate(
                LABELS["samples n"].format(samples),
                (0.0 if free_left else 1.0, number),
                xycoords=("axes fraction", "data"),
                xytext=(3 if free_left else -3, 0),
                textcoords="offset points",
                ha="left" if free_left else "right",
                va="center",
                fontsize=7.5,
                color=INK,
                gid=f"{method} | samples",
            )
    if caption["fewer samples"]:
        caption["not comparable"] = (
            "rows on fewer samples stand on other samples than the rest"
        )
    _dashed(right, [exact, exact], [-0.5, len(order) - 0.5], gid="exact")
    right.annotate(
        LABELS["exact minimum"],
        (exact, -0.5),
        xytext=(-3, 2),
        textcoords="offset points",
        ha="right",
        va="bottom",
        fontsize=8,
        color=INK,
    )
    right.set_yticks(range(len(order)), [LABELS[method] for method in order])
    right.set_ylim(len(order) - 0.5, -0.9)
    right.set_title(LABELS["search budget"], loc="left")
    right.set_xlabel(LABELS["share of samples"])
    for axis in (left, right):
        axis.set_xlim(-0.03, 1.03)
        axis.set_xticks([0, 0.25, 0.5, 0.75, 1], ["0", "", "0.5", "", "1"])
        axis.grid(axis="y", visible=False)
        axis.tick_params(axis="y", length=0)
    counts = dict(caption["criteria samples"])
    for group, paired in caption["SINDy samples"]:
        if paired != counts[group]:
            counts[group] = f"{counts[group]}, SINDy {paired}"
    handles = [
        Line2D(
            [],
            [],
            linestyle="none",
            marker=MARKERS[group],
            markersize=MARKER * (1 if group == "all" else SMALLER),
            color=INK,
            markerfacecolor=INK if group == "all" else "white",
            markeredgecolor="white" if group == "all" else INK,
        )
        for group in COLLECTION_GROUPS
    ] + [
        Line2D(
            [],
            [],
            linestyle="none",
            marker="o",
            markersize=MARKER,
            color=SECONDARY,
            markerfacecolor="white",
            markeredgecolor=SECONDARY,
            markeredgewidth=1.2,
        ),
        Line2D(
            [],
            [],
            linestyle="none",
            marker="o",
            markersize=MARKER,
            color=SECONDARY,
            markerfacecolor=SECONDARY,
            markeredgecolor="white",
        ),
    ]
    labels = [
        LABELS[f"group {group}"].format(counts[group])
        for group in COLLECTION_GROUPS
    ] + [LABELS["evaluated minimum"], LABELS["chose truth"]]
    figure.legend(
        handles,
        labels,
        loc="outside lower center",
        ncol=3,
        handlelength=1.2,
        columnspacing=1.4,
    )
    return figure, caption


# ---------------------------------------------------------------------
# Family II: the lumped chains (F9)

# The criteria of the selection figure as (name, likelihood, marker):
# the price of an edge doubled and the stability term W, each with the
# pooled likelihood and with a noise variance per regime; W a diamond in
# the colour of its likelihood.
LUMPED_SERIES = (
    ("pooled + γ=ln(m)/2", "pooled", "pooled"),
    ("pooled, variance by regime + γ=ln(m)/2", "regime", "regime"),
    ("pooled + W λ=1", "pooled", "W"),
    ("pooled, variance by regime + W λ=1", "regime", "W"),
)
LUMPED_MASK = "layered"
# Where the series of one condition stand about it.
SERIES_STEP = 0.17
# The criteria of the prior figure, with the likelihood of each.
PRIOR_SERIES = (
    ("pooled", "pooled"),
    ("pooled, variance by regime", "regime"),
    ("pooled, variance by regime + γ=ln(m)/2", "regime"),
)


def _letter(condition):
    """A condition as the tables of family II head it: its letter."""
    return condition.name[:1]


def one_body_shares(exact):
    """{(criterion, condition letter): (share, successes, systems, failed
    runs, outcome)} on one body, mask ``LUMPED_MASK``, for the criteria of
    ``LUMPED_SERIES``: the truth is the unique minimiser over every DAG,
    by the rule of the table "One body, exact: truth is the unique
    minimiser" (``exact_tables``), over the systems with a true graph
    whose design the scorer accepts."""
    arrays, record, config = exact
    part = record.get("part", "lumped_exact")
    criteria = [item.name for item in config.criteria]
    built = _built(arrays)
    mask = MASKS.index(LUMPED_MASK)
    ran = built[:, None, None, None] & ~arrays["skipped"] & ~arrays["failed"]
    axes = ("system", "criterion", "condition", "mask")
    _reject(
        ran & ~np.isfinite(arrays["minimisers"]),
        part,
        "invalid minimiser count",
        axes=axes,
    )
    _check_outcomes(arrays["among"], ~ran, part, axes=axes)
    unique = np.where(
        np.isnan(arrays["among"]),
        np.nan,
        (arrays["among"] == 1) & (arrays["minimisers"] == 1),
    )
    found = {}
    for name, _, _ in LUMPED_SERIES:
        column = criteria.index(name)
        for number, condition in enumerate(config.conditions):
            at = (slice(None), column, number, mask)
            assigned = built & ~arrays["skipped"][at]
            found[name, _letter(condition)] = (
                *_counted(
                    unique[at][assigned], arrays["failed"][at][assigned]
                ),
                "exact",
            )
    return found


def chain_shares(criteria):
    """{(bodies, criterion, condition letter): (share, successes, systems,
    failed runs, outcome)} on chains of two and more bodies, mask
    ``LUMPED_MASK``, by the rule of the table "<n> bodies, mask layered:
    the selected graph" (``selection_tables``): the truth is the only
    exact minimiser where the exact minimum was planned for the row
    (outcome "exact"), else the graph of the reference search is the
    truth (outcome "search")."""
    arrays, record, config = criteria
    part = record.get("part", "lumped_criteria")
    names = [item.name for item in config.criteria]
    bodies = _bodies(arrays)
    built = _built(arrays)
    mask = MASKS.index(LUMPED_MASK)
    found = {}
    for count in sorted(set(bodies.tolist())):
        group = bodies == count
        for name, _, _ in LUMPED_SERIES:
            column = names.index(name)
            for number, condition in enumerate(config.conditions):
                at = (group, column, number, mask)
                exact = _whole(arrays["minimum_planned"][at])
                assigned = built[group] & ~arrays["skipped"][at]
                lost = arrays["minimum_failed" if exact else "failed"][at]
                values = arrays["minimum_unique" if exact else "exact"][at]
                source = (
                    f"{part}, criterion {column}, condition {number}, "
                    f"mask {mask}"
                )
                cell = _counted(
                    values[assigned],
                    lost[assigned],
                    part=source,
                    rows=np.flatnonzero(group)[assigned],
                    axes=("system",),
                )
                found[count, name, _letter(condition)] = (
                    *cell,
                    "exact" if exact else "search",
                )
    return found


def _family_marks(axis, x, value, interval, key, marker, hollow, gid):
    """One mark of family II with its Wilson whisker: filled for the exact
    minimum, hollow for the graph of the reference search."""
    color = COLORS[key]
    axis.vlines(x, *interval, color=color, linewidth=0.9, gid=gid)
    axis.plot(
        [x],
        [value],
        linestyle="none",
        marker=MARKERS[marker],
        markersize=MARKER,
        color=color,
        markerfacecolor="white" if hollow else color,
        markeredgecolor=color if hollow else "white",
        markeredgewidth=1.2 if hollow else 0.8,
        zorder=4,
        gid=gid,
    )


def _family_handles(series):
    handles = [
        _handle(likelihood, MARKERS[marker], line=False)
        for _, likelihood, marker in series
    ]
    labels = [LABELS[name] for name, _, _ in series]
    return handles, labels


def lumped_selection(exact, criteria):
    """F9: does the criterion still select the true graph as the chain
    grows? A panel per number of bodies (one from the part of the exact
    distribution, more from the part of the criteria), mask "layered":
    per condition A-D and criterion of ``LUMPED_SERIES`` the share of
    systems on which the true graph is selected, with its Wilson 95 %
    interval over the systems; hollow where the answer is the graph of
    the reference search, not the exact minimum."""
    configure()
    single = one_body_shares(exact)
    chains = chain_shares(criteria)
    found = {(1, *key): value for key, value in single.items()}
    found.update(chains)
    counts = sorted({key[0] for key in found})
    letters = list(dict.fromkeys(key[2] for key in found))
    figure, axes = plt.subplots(
        1,
        len(counts),
        figsize=(WIDTH, 3.3),
        sharey=True,
        squeeze=False,
        layout="constrained",
    )
    axes = axes[0]
    caption = {
        "systems": [],
        "shares": [],
        "search outcome": [],
        "fewer systems": [],
        "failed runs": [],
    }
    offsets = (
        np.arange(len(LUMPED_SERIES)) - (len(LUMPED_SERIES) - 1) / 2
    ) * SERIES_STEP
    # At 9 pt the gap between English titles is barely a word space.
    title_size = 8 if LABELS == ENGLISH else 9
    for axis, count in zip(axes, counts):
        part = exact if count == 1 else criteria
        bodies = (
            _bodies(part[0]) if count > 1 else np.ones(len(part[0]["index"]))
        )
        systems = int(_built(part[0])[bodies == count].sum())
        caption["systems"].append([count, systems])
        for (name, likelihood, marker), offset in zip(LUMPED_SERIES, offsets):
            values = []
            for number, letter in enumerate(letters):
                value, successes, runs, failed, outcome = found[
                    count, name, letter
                ]
                values.append(value)
                hollow = outcome == "search"
                _family_marks(
                    axis,
                    number + offset,
                    value,
                    wilson(successes, runs),
                    likelihood,
                    marker,
                    hollow,
                    name,
                )
                if hollow:
                    caption["search outcome"].append([count, name, letter])
                if runs < systems:
                    caption["fewer systems"].append(
                        [count, name, letter, runs]
                    )
                if failed:
                    caption["failed runs"].append(
                        [count, name, letter, failed]
                    )
            caption["shares"].append([count, name, *values])
        axis.set_title(
            LABELS["bodies"].format(count, systems), fontsize=title_size
        )
        axis.set_xticks(range(len(letters)), letters)
        axis.set_xlim(-0.6, len(letters) - 0.4)
        axis.set_ylim(-0.06, 1.06)
        axis.set_yticks([0, 0.25, 0.5, 0.75, 1], ["0", "", "0.5", "", "1"])
        axis.grid(axis="x", visible=False)
    axes[0].set_ylabel(LABELS["selected"])
    axes[len(axes) // 2].set_xlabel(LABELS["condition"])
    handles, labels = _family_handles(LUMPED_SERIES)
    if caption["search outcome"]:
        handles.append(_weak_handle())
        labels.append(LABELS["search outcome"])
    figure.legend(
        handles,
        labels,
        loc="outside lower center",
        ncol=3,
        handlelength=1.2,
        columnspacing=1.4,
    )
    return figure, caption


def prior_shares(prior):
    """{(bodies, criterion, condition letter): ((share, successes,
    systems, failed runs) without the prior, the same with it, outcome)},
    mask "all", by the rule of the table "Prior from the
    collection, mask all: selected = truth, without -> with the prior"
    (``prior_tables``): over the systems with a true graph whose design
    the scorer accepts, with and without alike."""
    arrays, record, config = prior
    part = record.get("part", "lumped_prior")
    names = [item.name for item in config.criteria]
    bodies = _bodies(arrays)
    built = _built(arrays)
    without = WITH_PRIOR.index("without prior")
    with_prior = WITH_PRIOR.index("with prior")
    found = {}
    for count in sorted(set(bodies.tolist())):
        group = bodies == count
        for name, _ in PRIOR_SERIES:
            column = names.index(name)
            outcome = (
                "exact"
                if _whole(arrays["minimum_planned"][group, column])
                else "search"
            )
            for number, condition in enumerate(config.conditions):
                at = (group, column, number)
                assigned = built[group] & ~arrays["skipped"][at].any(axis=1)
                exact = arrays["exact"][at][assigned]
                failed = arrays["failed"][at][assigned]
                _check_outcomes(
                    exact,
                    failed,
                    f"{part}, criterion {column}, condition {number}",
                    np.flatnonzero(group)[assigned],
                    ("system", "prior"),
                )
                found[count, name, _letter(condition)] = (
                    _counted(exact[:, without], failed[:, without]),
                    _counted(exact[:, with_prior], failed[:, with_prior]),
                    outcome,
                )
    return found


def lumped_prior(prior):
    """F9, second figure: what does a prior learnt on the other half of
    the systems add? A panel per condition A-D, mask "all", a row per
    criterion of ``PRIOR_SERIES`` and number of bodies: the share of
    systems on which the true graph is selected without the prior
    (lighter) and with it (filled), each with its Wilson 95 % interval
    over the systems; hollow marks where the answer is the graph of the
    reference search."""
    configure()
    found = prior_shares(prior)
    counts = sorted({key[0] for key in found})
    letters = list(dict.fromkeys(key[2] for key in found))
    rows = [
        (count, name, likelihood)
        for name, likelihood in PRIOR_SERIES
        for count in counts
    ]
    figure, axes = plt.subplots(
        1,
        len(letters),
        figsize=(WIDTH, 3.9),
        sharey=True,
        squeeze=False,
        layout="constrained",
    )
    axes = axes[0]
    arrays = prior[0]
    bodies = _bodies(arrays)
    built = _built(arrays)
    totals = {count: int(built[bodies == count].sum()) for count in counts}
    caption = {
        "systems": [[count, total] for count, total in totals.items()],
        "shares": [],
        "search outcome": [],
        "failed runs": [],
        "fewer systems": [],
    }
    for axis, letter in zip(axes, letters):
        for number, (count, name, likelihood) in enumerate(rows):
            before, after, outcome = found[count, name, letter]
            # Both states use the same paired systems. Hollow already
            # distinguishes search from an exact minimum.
            if before[2] < totals[count]:
                caption["fewer systems"].append(
                    [count, name, letter, before[2]]
                )
            hollow = outcome == "search"
            ends = []
            for slot, (value, successes, runs, failed) in enumerate(
                (before, after)
            ):
                y = number + SLOTS[slot]
                low, high = wilson(successes, runs)
                style = _mark_style(likelihood, 1 - slot)
                if hollow:
                    style["markerfacecolor"] = "white"
                    style["markeredgecolor"] = COLORS[likelihood]
                gid = f"{count} | {name} | {'with' if slot else 'without'}"
                axis.hlines(
                    y,
                    low,
                    high,
                    color=style["markerfacecolor"]
                    if not hollow
                    else COLORS[likelihood],
                    linewidth=0.9,
                    gid=gid,
                )
                axis.plot(
                    [value], [y], linestyle="none", zorder=4, gid=gid, **style
                )
                ends.append((value, y))
                if failed:
                    caption["failed runs"].append(
                        [letter, count, name, slot, failed]
                    )
            axis.plot(
                *zip(*ends),
                color=COLORS[likelihood],
                linewidth=0.6,
                zorder=3,
                gid=f"{count} | {name} | span",
            )
            if hollow and letter == letters[0]:
                caption["search outcome"].append([count, name])
            caption["shares"].append(
                [letter, count, name, before[0], after[0]]
            )
        axis.set_title(letter)
        axis.set_xlim(-0.06, 1.06)
        axis.set_xticks([0, 0.25, 0.5, 0.75, 1], ["0", "", "0.5", "", "1"])
        axis.grid(axis="y", visible=False)
        axis.tick_params(axis="y", length=0)
    axes[0].set_yticks(
        range(len(rows)),
        [
            LABELS["prior row"].format(LABELS[name], count)
            for count, name, _ in rows
        ],
    )
    axes[0].set_ylim(len(rows) - 0.4, -0.6)
    # Under the first panel, running on under the others: a label in the
    # middle of the figure met the legend.
    axes[0].set_xlabel(LABELS["selected"].replace("\n", " "), loc="left")
    # The colours name the likelihood, which the rows already say; the
    # legend says which end of a row is which.
    handles = [
        Line2D(
            [],
            [],
            linestyle="none",
            marker="o",
            markersize=MARKER * (LIGHTER_SIZE if slot else 1),
            color=SECONDARY,
            markerfacecolor=tint(SECONDARY) if slot else SECONDARY,
            markeredgecolor=SECONDARY if slot else "white",
            markeredgewidth=0.8,
        )
        for slot in (1, 0)
    ]
    labels = [LABELS["without prior"], LABELS["with prior"]]
    if caption["search outcome"]:
        handles.append(_weak_handle())
        labels.append(LABELS["search outcome"])
    figure.legend(
        handles,
        labels,
        loc="outside lower center",
        ncol=2,
        handlelength=1.2,
        columnspacing=1.4,
    )
    return figure, caption
