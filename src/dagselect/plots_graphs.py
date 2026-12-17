"""Generating graphs and edge estimates from the stored parts of Q1.

Coordinates and stroke widths are in points. Each arrow has the identifier
"parent -> child", also used for its value where a number is shown.
"""

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.legend_handler import HandlerTuple
from matplotlib.lines import Line2D
from matplotlib.patches import Circle, FancyArrowPatch, FancyBboxPatch
from matplotlib.path import Path

from eqgraph.library import EDGES, mask_of

from . import lumped
from .experiment import complete_space
from .experiment_chambers import DECLARED_FACTOR
from .experiment_equations import CHILD_NODES, NODES, TERM_NODES, edge_nodes
from .experiment_examples import SHOWN
from .experiment_examples_tables import _binary, trace_summary
from .experiment_tables import _reference_rows
from .plots import (
    AXIS,
    COLORS,
    GRAY,
    INK,
    LABELS,
    LINE,
    MARKERS,
    WIDTH,
    _reject,
    configure,
)
from .plots import _column as _method_column

# Only an exact zero marks a reference edge as missing (a dashed hairline).
# Extra edges appear from LOW upwards. Unused candidates stay visible in gray.
MIN_WIDTH = 0.55
LOW, HIGH = 0.05, 0.95


def edge_width(value):
    """Stroke in points, linear from 0.55 at zero to 1.8 at one."""
    return MIN_WIDTH + (LINE - MIN_WIDTH) * value


def _panels(rows, columns, height, *, top=20, gap=25, bottom=25):
    """Panels with a common scale for node radii, strokes and type."""
    configure()
    total = top + rows * height + (rows - 1) * gap + bottom
    figure, axes = plt.subplots(
        rows, columns, figsize=(WIDTH, total / 72), squeeze=False
    )
    figure.subplots_adjust(
        left=0,
        right=1,
        top=1 - top / total,
        bottom=bottom / total,
        hspace=gap / height,
        wspace=0,
    )
    half = WIDTH * 36 / columns
    for axis in axes.flat:
        axis.set(xlim=(-half, half), ylim=(-height / 2, height / 2))
        axis.set_axis_off()
    return figure, axes


def _legend(figure, keys, columns=2, **position):
    """Colour and line keys, with three strokes for each varying width."""
    handles = []
    for key in keys:
        if key.startswith("edge "):
            handles.append(
                tuple(
                    Line2D([], [], lw=edge_width(v), color=INK)
                    for v in (0, 0.5, 1)
                )
            )
        else:
            kind = {
                "state extra": "extra edge",
                "state missing": "missing edge",
                "published edge": "true edge",
                "extra published": "extra edge",
            }.get(key, key)
            handles.append(
                Line2D(
                    [],
                    [],
                    color=COLORS[kind],
                    lw=MIN_WIDTH
                    if key in ("missing edge", "available edge")
                    else LINE,
                    ls="--" if kind == "missing edge" else "-",
                )
            )
    figure.legend(
        handles,
        [LABELS[key] for key in keys],
        loc="lower center",
        ncol=columns,
        handler_map={tuple: HandlerTuple(ndivide=None, pad=0.2)},
        **position,
    )


def _node(axis, name, xy, parents, spacing=4.5):
    """A labelled node whose boundary clips the incident arrows."""
    if isinstance(name, int):
        patch = Circle(xy, 7.5)
    else:
        width = 8 + 5.2 * len(name)
        height = max(16, spacing * parents)
        x, y = xy
        patch = FancyBboxPatch(
            (x - width / 2, y - height / 2),
            width,
            height,
            boxstyle="round,pad=0,rounding_size=4",
        )
    patch.set(facecolor="white", edgecolor=AXIS, lw=0.8, zorder=3)
    axis.add_patch(patch)
    axis.text(*xy, str(name), ha="center", va="center", fontsize=8, zorder=4)
    return patch


def _edge_name(edge):
    return f"{edge[0]} -> {edge[1]}"


def _state_path(nodes, edge, tip, kinds):
    """Return a path that leaves and enters the two boxes horizontally.

    In a narrow panel a straight diagonal can pass through the next term
    or obscure the head of another arrow entering the same derivative.
    """
    source, target = edge
    box = nodes[source]
    x = box.get_x() + box.get_width() + 1.8
    y = box.get_y() + box.get_height() / 2
    if all((source, child) in kinds for child in CHILD_NODES):
        y += 3 if target == CHILD_NODES[0] else -3
    child = nodes[target]
    end = child.get_x() - 0.6
    # Stagger the longer paths into the lower derivative so their
    # nearly vertical sections stay apart.
    mid = (x + end) / 2
    if target == CHILD_NODES[1]:
        mid += 0.6 * (tip - child.get_y() - child.get_height() / 2)
    return Path(
        [(x, y), (mid, y), (mid, tip), (end, tip)],
        [Path.MOVETO, Path.CURVE4, Path.CURVE4, Path.CURVE4],
    )


def draw_graph(
    axis,
    positions,
    values,
    truth,
    *,
    part,
    available=(),
    routes=None,
    state=False,
):
    """Draw the directed edges and return counts in ink, orange and dashed.

    Values are keyed by (parent, child). A missing true edge has value
    zero. With a candidate set, show its unused edges as gray hairlines.
    A single state uses full strokes even for missing edges.
    Raise ValueError for any value outside [0, 1], including NaN.
    """
    routes = routes or {}
    kinds = {}
    for edge, value in values.items():
        if not 0 <= value <= 1:
            raise ValueError(f"{part}, {_edge_name(edge)}: invalid {value}")
        if edge in truth:
            kinds[edge] = "true edge" if value else "missing edge"
        elif edge in available:
            kinds[edge] = "available edge"
        elif value >= LOW:
            kinds[edge] = "extra edge"
    # In a layered graph aim at separate points along the left edge of
    # each box. The six candidates of u_t would otherwise share a tip.
    incoming = {name: [] for name in positions}
    for source, target in kinds:
        if (
            isinstance(target, str)
            and positions[source][0] < positions[target][0]
        ):
            incoming[target].append(source)
    nodes, tips = {}, {}
    spacing = 6.5 if state else 4.5
    for name, xy in positions.items():
        parents = sorted(incoming[name], key=lambda p: positions[p][1])
        nodes[name] = _node(axis, name, xy, len(parents), spacing)
        if len(parents) > 1:
            for i, parent in enumerate(parents):
                offset = spacing * (i - (len(parents) - 1) / 2)
                tips[parent, name] = (nodes[name].get_x() + 2, xy[1] + offset)
    for (source, target), kind in kinds.items():
        edge = source, target
        value = values[edge]
        start, end = positions[source], tips.get(edge, positions[target])
        # Separate opposite directions even when their widths coincide.
        bend = 0.34 if (target, source) in kinds else 0
        bend, t = routes.get(edge, (bend, 0.5))
        if state:
            route = dict(path=_state_path(nodes, edge, end[1], kinds))
        else:
            route = dict(
                posA=start,
                posB=end,
                patchA=nodes[source],
                patchB=nodes[target],
                shrinkA=1,
                shrinkB=1.5,
                connectionstyle=f"arc3,rad={bend}",
            )
        arrow = FancyArrowPatch(
            **route,
            arrowstyle="-|>",
            mutation_scale=8 if state else 8 + 2 * value,
            color=COLORS[kind],
            linewidth=LINE if state else edge_width(value),
            linestyle="--" if kind == "missing edge" else "-",
            gid=_edge_name(edge),
            zorder=2 if kind == "true edge" else 1,
        )
        axis.add_patch(arrow)
        if LOW <= value <= HIGH:
            # Arc3 is a quadratic Bézier with its control point displaced
            # from the midpoint by the bend times the rotated chord.
            x, y = start
            offset = 2 * t * (1 - t) * bend
            dx, dy = np.subtract(end, start)
            axis.text(
                x + t * dx + offset * dy,
                y + t * dy - offset * dx,
                f"{value:.2f}",
                va="center",
                ha="center",
                fontsize=7,
                zorder=5,
                bbox=dict(fc="white", ec="none", pad=0.5),
                gid=_edge_name(edge),
            )
    return [
        list(kinds.values()).count(key)
        for key in ("true edge", "extra edge", "missing edge")
    ]


def _column(names, x, top, bottom):
    return {
        name: (x, y)
        for name, y in zip(names, np.linspace(top, bottom, len(names)))
    }


# Clockwise orders chosen to reduce crossings on the two representative
# datasets. Node numbers remain the zero-based indices of the masks.
SHARP = (0, 1, 8, 6, 4, 2, 9, 5, 7, 3)
FLAT = (0, 2, 7, 3, 8, 4, 1, 5, 6, 9)


# Curvature and label position along each arc in the crowded population
# panel. Several chords share a midpoint or pass through an arrowhead.
SHARP_ROUTES = {
    (0, 8): (-0.75, 0.36),
    (1, 4): (0.3, 0.64),
    (1, 5): (0.15, 0.52),
    (1, 7): (0.05, 0.48),
    (2, 4): (0.45, 0.48),
    (2, 5): (-0.6, 0.28),
    (3, 1): (-0.75, 0.36),
    (3, 8): (-0.05, 0.76),
    (5, 0): (-0.1, 0.44),
    (5, 1): (0.05, 0.48),
    (5, 6): (-0.35, 0.36),
    (5, 8): (0.6, 0.24),
    (6, 0): (-0.05, 0.28),
    (6, 4): (-0.45, 0.48),
    (6, 5): (-0.05, 0.64),
    (8, 2): (0.7, 0.36),
    (8, 3): (-0.3, 0.44),
    (8, 5): (-0.05, 0.72),
    (9, 6): (0.05, 0.2),
}


FLAT_ROUTES = {(3, 4): (0.22, 0.46), (4, 5): (0.13, 0.57)}


def _circle(nodes, order, radius):
    if nodes != len(order):
        order = range(nodes)
    return {
        name: (radius * np.sin(angle), radius * np.cos(angle))
        for name, angle in zip(order, np.arange(nodes) * 2 * np.pi / nodes)
    }


def _representative(loaded):
    """The lower median of the mode probabilities in spread_tables.

    Return its row, probability, candidate edges and generating graph.
    A nonfinite reference on a completed run or no usable row is an error.
    """
    arrays, record, config = loaded
    part = record["part"]
    _reject(
        ~np.isfinite(arrays["reference"]) & ~arrays["failed"].all(1),
        part,
        "invalid reference",
    )
    rows = _reference_rows(arrays)
    if not len(rows):
        raise ValueError(f"{part}: no exact reference")
    logs = arrays["log_relative"][rows]
    _reject(
        ~np.isfinite(logs) | (logs < 0), part, "invalid log_relative", rows
    )
    probabilities = np.exp(-logs)
    rank = np.argsort(probabilities, kind="stable")[(len(rows) - 1) // 2]
    masks = _binary(arrays["true_mask"][rows], part, rows, ("dataset", "edge"))
    edges = complete_space(config.condition).edges
    truth = {e for e, b in zip(edges, masks[rank], strict=True) if b}
    return rows[rank], float(probabilities[rank]), edges, truth


def _wave_layout(terms, left=-80, right=80, scale=1):
    """Return the two columns of the wave at the requested spacing."""
    positions = _column(terms, left, 66 * scale, -66 * scale)
    positions.update(_column(CHILD_NODES, right, 38 * scale, -38 * scale))
    return positions


def _wave(loaded):
    """The first damped wave and its candidates, or an error if absent."""
    arrays, record, _ = loaded
    part = record["part"]
    rows = np.flatnonzero(~arrays["sample_failed"])
    mask = mask_of(("u_t <- v", "v_t <- u_xx", "v_t <- v"))
    graphs = _binary(arrays["truth"][rows], part, rows, ("sample", "edge"))
    matches = rows[np.all(graphs == mask, axis=1)]
    if not len(matches):
        raise ValueError(f"{part}: no damped wave")
    row = matches[0]
    available = _binary(
        arrays["available"][[row]], part, [row], ("sample", "edge")
    )[0]
    if np.any(mask & ~available):
        raise ValueError(f"{part}, sample {row}: unavailable true edge")
    edges = [tuple(NODES[i] for i in edge_nodes(k)) for k in range(len(EDGES))]
    candidates = {e for e, b in zip(edges, available) if b}
    truth = {e for e, b in zip(edges, mask) if b}
    terms = [t for t in TERM_NODES if any(e[0] == t for e in candidates)]
    return row, _wave_layout(terms), candidates, truth


def _chain(loaded):
    """Rebuild the first two-body mechanical graph from its recorded layout."""
    _, record, _ = loaded
    part = record["part"]
    for item in record["systems"]:
        if item["reading"] == lumped.MECHANICAL and item["bodies"] == 2:
            break
    else:
        raise ValueError(f"{part}: no two-body mechanical system")
    try:
        elements = tuple(
            lumped.Element(kind, bodies) for kind, *bodies in item["elements"]
        )
        layout = lumped.Layout(item["bodies"], elements, item["driven"])
        system = lumped.LumpedSystem(
            layout, item["masses"], item["coefficients"]
        )
    except ValueError as error:
        raise ValueError(f"{part}, system {item['index']}: {error}") from error
    truth = {
        (system.names[i], system.names[j])
        for i, j in np.argwhere(system.adjacency)
    }
    # Keep the drive above the element forces: it acts directly on a net.
    positions = {}
    for layer, x, top, bottom in (
        (lumped.STATE, -106, 66, -66),
        (lumped.ELEMENT, -32, 34, -66),
        (lumped.NET, 44, 44, -44),
        (lumped.ACCELERATION, 106, 44, -44),
    ):
        names = [
            name
            for name, level in zip(system.names, system.layers)
            if level == layer
        ]
        if layer == lumped.STATE:
            names.sort(key=lambda name: "fvq".index(name[0]))
        if layer == lumped.ELEMENT:
            names.sort()
        positions.update(_column(names, x, top, bottom))
    return item["index"], positions, truth


def _published(loaded, rows):
    """The recorded variables, edges and common published mask of the rows."""
    arrays, record, _ = loaded
    part = record["part"]
    if not len(rows):
        raise ValueError(f"{part}: no usable subsamples")
    masks = _binary(
        arrays["true_mask"][rows], part, rows, ("subsample", "edge")
    )
    _reject(
        (masks != masks[0]).any(1),
        part,
        "published graph changed",
        rows,
        ("subsample",),
    )
    names = record["variables"]
    edges = [(names[i], names[j]) for i, j in record["edges"]]
    truth = {e for e, b in zip(edges, masks[0], strict=True) if b}
    # The current separates the two sensors. Their two channels stay
    # adjacent so an edge within a sensor cannot pass under another node.
    outputs = list(names[3:])
    if "current" in outputs:
        outputs.remove("current")
        outputs.insert(len(outputs) // 2, "current")
    positions = _column(names[:3], -87, 60, -60)
    positions.update(_column(outputs, 87, 60, -60))
    return positions, edges, truth


def graph_examples(equations, collection, sharp, main):
    """Four generating graphs and the sample identifiers for their caption.

    Raise ValueError if any example is missing or its graph is invalid.
    """
    sample, terms, candidates, wave = _wave(equations)
    index, layers, chain = _chain(collection)
    row, probability, _, random = _representative(sharp)
    circle = _circle(sharp[2].condition.nodes, SHARP, 69)
    rows = np.flatnonzero(~main[0]["failed"].all(1))
    tunnel, _, published = _published(main, rows)
    figure, axes = _panels(2, 2, 162)
    for axis, title, loaded, positions, truth, available in zip(
        axes.flat,
        ("wave", "chain", "random graph", "tunnel graph"),
        (equations, collection, sharp, main),
        (terms, layers, circle, tunnel),
        (wave, chain, random, published),
        (candidates, (), (), ()),
    ):
        axis.set_title(LABELS[title])
        values = {e: int(e in truth) for e in sorted(available or truth)}
        draw_graph(
            axis,
            positions,
            values,
            truth,
            part=loaded[1]["part"],
            available=available,
        )
    _legend(figure, ["true edge", "available edge"])
    arrays = equations[0]
    return figure, {
        "wave, model / sample / base / level": [
            str(arrays["model"][sample]),
            int(arrays["row"][sample]),
            int(arrays["base"][sample]),
            int(arrays["level"][sample]),
        ],
        "available edges": [len(candidates)],
        "mechanical system": [index],
        "random dataset": [int(sharp[0]["index"][row])],
        "mode of π": [probability],
        "edges by family": [
            len(wave),
            len(chain),
            len(random),
            len(published),
        ],
    }


def _estimates(loaded):
    """Three edge vectors for the representative dataset.

    Refuse invalid probabilities or frequencies on completed runs. If a
    selected run failed, changing datasets would change the comparison.
    """
    arrays, record, config = loaded
    part = record["part"]
    row, probability, edges, truth = _representative(loaded)
    columns = {}
    for field, method in (
        ("exact_edges", None),
        ("sample_edges", "MH uniform"),
        ("final_edges", "GA crossover, tuned"),
    ):
        if method is None:
            rows = _reference_rows(arrays)
            values = arrays[field]
        else:
            column = _method_column(config, method, part)
            failed = arrays["failed"][:, column]
            if failed[row]:
                raise ValueError(f"{part}, dataset {row}: {method} failed")
            rows = np.flatnonzero(~failed)
            values = arrays[field][:, column]
        valid = values[rows]
        _reject(
            ~np.isfinite(valid) | (valid < 0) | (valid > 1),
            part,
            f"invalid {field}",
            rows,
            ("dataset", "edge"),
        )
        columns[field] = dict(zip(edges, values[row], strict=True))
    return int(arrays["index"][row]), probability, truth, columns


def sampled_graphs(sharp, flat):
    """Exact edge probabilities and two estimates at each lower median.

    Return the figure and per-panel counts and maxima. Raise ValueError
    for invalid edge values or an unavailable comparison.
    """
    estimates = [_estimates(loaded) for loaded in (sharp, flat)]
    figure, axes = _panels(2, 3, 194, top=60, gap=22, bottom=50)
    for axis, key in zip(
        axes[0], ("exact edges", "MH uniform", "crossover edges")
    ):
        axis.text(
            0.5,
            1.16,
            LABELS[key],
            transform=axis.transAxes,
            ha="center",
            va="bottom",
            fontsize=9,
        )
    panels, modes = [], []
    for group, loaded, estimate, setting, order in zip(
        axes, (sharp, flat), estimates, ("sharp", "flat"), (SHARP, FLAT)
    ):
        group[1].set_title(LABELS[setting])
        part = loaded[1]["part"]
        index, probability, truth, columns = estimate
        modes.append([part, index, probability])
        positions = _circle(loaded[2].condition.nodes, order, 74)
        for axis, (field, values) in zip(group, columns.items()):
            routes = None
            if field == "final_edges" and len(positions) == 10:
                routes = SHARP_ROUTES if setting == "sharp" else FLAT_ROUTES
            counts = draw_graph(
                axis, positions, values, truth, part=part, routes=routes
            )
            largest = max(
                (v for e, v in values.items() if e not in truth), default=0.0
            )
            panels.append([part, index, field, *counts, float(largest)])
    _legend(
        figure,
        [
            "true edge",
            "extra edge",
            "missing edge",
            "edge probability",
            "edge frequency",
        ],
    )
    return figure, {
        "part / dataset / mode of π": modes,
        "part / dataset / edges / true / extra / missing / max extra": panels,
    }


def _subsamples(loaded, factor):
    """Edge shares in unique exact minimisers, excluding failed subsamples.

    Raise ValueError for a missing criterion, no usable subsamples or
    invalid entries in the selected column.
    """
    arrays, record, _ = loaded
    part = record["part"]
    criterion = f"regime ×{factor:g}, hidden"
    if criterion not in record["criteria"]:
        raise ValueError(f"{part}: no criterion {criterion!r}")
    column = record["criteria"].index(criterion)
    failed = arrays["failed"][:, column]
    rows = np.flatnonzero(~failed)
    positions, edges, truth = _published(loaded, rows)
    # With a tie, the first minimiser depends on the order of the graphs.
    measure = record["measures"].index("minimisers")
    _reject(
        arrays["measures"][rows, column, measure] != 1,
        part,
        "expected exactly one minimiser",
        rows,
        ("subsample",),
    )
    first = _binary(
        arrays["first_minimiser"][rows, column],
        part,
        rows,
        ("subsample", "edge"),
    )
    shares = dict(zip(edges, first.mean(axis=0), strict=True))
    return positions, shares, truth, [len(rows), int(failed.sum())]


def chambers_graph(main, channels):
    """Two published graphs with edge shares and exceptions for the caption.

    Include even rare extra edges in the caption. Raise ValueError if
    either column has no valid data or contains a malformed graph.
    """
    panels = _subsamples(main, DECLARED_FACTOR), _subsamples(channels, 4)
    figure, axes = _panels(1, 2, 158, bottom=38)
    caption = {}
    legend = ["published edge", "extra published", "edge share"]
    for axis, key, loaded, panel in zip(
        axes.flat, ("main graph", "channels graph"), (main, channels), panels
    ):
        part = loaded[1]["part"]
        positions, shares, truth, counts = panel
        axis.set_title(LABELS[key])
        _, _, missing = draw_graph(axis, positions, shares, truth, part=part)
        if missing and "missing edge" not in legend:
            legend.append("missing edge")
        caption[f"{part}, used / failed"] = counts
        caption[f"{part}, outside published graph"] = [
            [_edge_name(edge), float(value)]
            for edge, value in shares.items()
            if edge not in truth and value > 0
        ]
        caption[f"{part}, published below 1"] = [
            [_edge_name(edge), float(value)]
            for edge, value in shares.items()
            if edge in truth and value < 1
        ]
    _legend(figure, legend)
    return figure, caption


LOSS_GAP = r"$\mathcal{L} - \mathcal{L}_{\min}$"


def _loss_panel(axis, gaps, steps, step_threshold, gap_threshold):
    """Draw the loss at every step and mark the graphs shown above."""
    last = gaps.shape[1] - 1
    x = np.arange(last + 1)
    lines = []
    for i, gap in enumerate(gaps):
        shown = i == SHOWN
        (line,) = axis.step(
            x,
            gap,
            where="post",
            gid=f"chain {i + 1}",
            color=COLORS["MH uniform"] if shown else GRAY,
            linewidth=LINE if shown else 1.1,
            zorder=3 if shown else 2,
        )
        lines.append(line)
    (marks,) = axis.plot(
        steps,
        gaps[SHOWN, steps],
        linestyle="None",
        color=COLORS["MH uniform"],
        marker=MARKERS["MH uniform"],
        markeredgecolor="white",
        markeredgewidth=0.65,
        gid="MH uniform",
        zorder=5,
    )
    minimum = axis.axhline(
        0,
        color=INK,
        linestyle="--",
        linewidth=0.9,
        gid="exact minimum",
        zorder=4,
    )
    # Linear intervals separate the first proposals and losses near zero.
    axis.set_xscale("symlog", base=2, linthresh=step_threshold, linscale=0.75)
    axis.set_yscale("symlog", linthresh=gap_threshold, linscale=1.3)
    xticks = [k for k in (0, 1, 2, 3, 4, 5, 10, 20, 40, 80, 160) if k < last]
    xticks.append(last)
    axis.set_xticks(xticks, list(map(str, xticks)))
    top = max(10, gaps.max() * 1.7)
    yticks = [k for k in (0, 5, 10, 100, 1000, 10000, 50000) if k <= top]
    axis.set_yticks(yticks, list(map(str, yticks)))
    axis.set(
        xlim=(-0.45, last),
        ylim=(-3, top),
        xlabel=LABELS["step"],
        ylabel=LOSS_GAP,
    )
    axis.legend(
        [lines[SHOWN], marks, lines[0], minimum],
        [
            LABELS[key]
            for key in (
                "shown chain",
                "shown steps",
                "other chains",
                "exact minimum",
            )
        ],
        loc="upper right",
        frameon=True,
        framealpha=1,
        edgecolor="none",
    )


def chain_trace(loaded):
    """Return the four loss paths, record graphs of chain two and caption.

    Raise ValueError naming the part for nonfinite values, states outside
    the enumeration or a mismatch between the paths and the landscape.
    """
    arrays, record, _ = loaded
    part = record["part"]
    gaps, summary = trace_summary(loaded)
    steps = [r["step"] for r in summary["records"] if r["drawn"]]
    edges = [tuple(edge) for edge in arrays["edges"].tolist()]
    truth = {edge for edge, on in zip(edges, arrays["truth"]) if on}
    terms = [term for term in TERM_NODES if term in arrays["nodes"]]
    positions = _wave_layout(terms, -24, 29, 0.85)
    generating, fitted = summary["generating"], summary["fitted"]

    height, bottom = 136, 310
    figure, axes = _panels(1, len(steps), height, top=3, bottom=bottom)
    for axis, step in zip(axes.flat, steps):
        values = dict(zip(edges, arrays["states"][SHOWN, step], strict=True))
        draw_graph(axis, positions, values, truth, part=part, state=True)
        axis.text(
            0.5,
            -0.02,
            f"{LABELS['step']} {step}:\n{LOSS_GAP} = {gaps[SHOWN, step]:.1f}",
            transform=axis.transAxes,
            ha="center",
            va="top",
            fontsize=8,
        )
    total = figure.get_figheight() * 72
    _legend(
        figure,
        ["true edge", "state extra", "state missing"],
        columns=3,
        bbox_to_anchor=(0.5, (bottom - 61) / total),
    )
    for y, label, equations in (
        (bottom - 69, "generating equations", generating),
        (bottom - 84, "best equations", fitted),
    ):
        figure.text(
            0.5,
            y / total,
            f"{LABELS[label]} {', '.join(equations)}",
            ha="center",
            va="center",
            fontsize=8,
        )
    panel = figure.add_axes([0.112, 38 / total, 0.864, 168 / total])
    thresholds = [summary["step_threshold"], summary["gap_threshold"]]
    _loss_panel(panel, gaps, steps, *thresholds)
    return figure, {
        "model / sample / base / level": [
            summary[key] for key in ("model", "row", "base", "level")
        ],
        "graphs": summary["graphs"],
        "π of lowest-loss graph": summary["lowest_probability"],
        "lowest-loss graph is generating": summary["lowest_is_truth"],
        "chain / first step at minimum / share after first quarter": [
            [c["chain"], c["first"], c["share"]] for c in summary["chains"]
        ],
        "steps shown": steps,
        "linear thresholds, step / loss gap": thresholds,
        "generating equations": generating,
        "equations of the lowest-loss graph": fitted,
    }
