"""Read the arrows, their values and their directions back from the panels."""

import json
from itertools import permutations
from math import dist
from pathlib import Path
from types import SimpleNamespace

import matplotlib.pyplot as plt
import numpy as np
import pytest
from matplotlib.colors import to_hex
from matplotlib.patches import FancyArrowPatch
from matplotlib.text import Text

from dagselect import plots
from dagselect import plots_graphs as graphs
from eqgraph.library import EDGES, mask_of
from graphmh import gibbs_distribution

RESULTS = Path(__file__).resolve().parents[1] / "results" / "q1"


@pytest.fixture(autouse=True)
def close_figures():
    yield
    plt.close("all")


def _stored(part):
    archive = RESULTS / f"{part}.npz"
    record = RESULTS / f"{part}.json"
    if not (archive.exists() and record.exists()):
        pytest.skip(f"{part} is not stored")
    with np.load(archive) as stored:
        arrays = dict(stored)
    info = json.loads(record.read_text(encoding="utf-8"))
    config = info["configuration"]
    if part.startswith("e3p"):
        config = SimpleNamespace(
            condition=SimpleNamespace(**config["condition"]),
            methods=[SimpleNamespace(**m) for m in config["methods"]],
        )
    return arrays, dict(info, part=part), config


def test_extra_edge_labels_give_the_drawing_cutoff():
    for labels in (plots.RUSSIAN, plots.ENGLISH):
        for key in ("extra edge", "extra published"):
            assert labels[key].endswith(f" {graphs.LOW})")


def _check_legend(figure, *keys):
    (legend,) = figure.legends
    assert [text.get_text() for text in legend.get_texts()] == [
        plots.LABELS[key] for key in keys
    ]
    colors = {
        "extra edge": "#f18a59",
        "extra published": "#f18a59",
        "available edge": "#b9b8b2",
        "missing edge": "#b9b8b2",
    }
    for key, line in zip(keys, legend.get_lines(), strict=True):
        assert line.get_visible()
        assert to_hex(line.get_color()) == colors.get(key, "#191919")
        style = "--" if key == "missing edge" else "-"
        assert line.get_linestyle() == style


def _check_arrows(axis, values, truth, candidates=()):
    """Check all the edges, including any that should have been omitted."""
    arrows = [p for p in axis.patches if isinstance(p, FancyArrowPatch)]
    numbers = [t for t in axis.texts if t.get_gid() is not None]
    nodes = {
        t.get_text(): t.get_position() for t in axis.texts if not t.get_gid()
    }
    by_name = {p.get_gid(): p for p in arrows}
    labels = {t.get_gid(): t.get_text() for t in numbers}
    assert len(by_name) == len(arrows)
    assert len(labels) == len(numbers)
    counts = [0, 0, 0]
    for (s, t), value in values.items():
        name = f"{s} -> {t}"
        if (s, t) in truth:
            color = "#191919" if value else "#b9b8b2"
            counts[0 if value else 2] += 1
        elif (s, t) in candidates:
            color = "#b9b8b2"
        elif value >= 0.05:
            color = "#f18a59"
            counts[1] += 1
        else:
            continue
        arrow = by_name.pop(name)
        assert arrow.get_visible()
        assert to_hex(arrow.get_edgecolor()) == color
        assert arrow.get_linewidth() == pytest.approx(0.55 + 1.25 * value)
        assert (arrow.get_linestyle() == "--") == (
            (s, t) in truth and value == 0
        )
        # The last polygon traces the head from corner to tip and back.
        _, tip, _, _ = arrow.get_path().to_polygons()[-1]
        assert dist(tip, nodes[str(t)]) < dist(tip, nodes[str(s)]), name
        if 0.05 <= value <= 0.95:
            assert labels.pop(name) == f"{value:.2f}"
    assert not by_name and not labels
    return counts


@pytest.mark.parametrize("value", [-0.01, 1.01, np.nan])
def test_draw_graph_rejects_an_invalid_edge_value(value):
    _, axis = plt.subplots()
    positions = {0: (0, 0), 1: (1, 0)}
    with pytest.raises(ValueError, match="small, 0 -> 1: invalid"):
        graphs.draw_graph(
            axis, positions, {(0, 1): value}, set(), part="small"
        )


def _search():
    # The second row by mode probability has dataset number 72. Row
    # zero has no reference. Neither the rows nor the methods are sorted.
    config = SimpleNamespace(
        condition=SimpleNamespace(nodes=3),
        methods=[
            SimpleNamespace(name=name)
            for name in ("GA crossover, tuned", "MH uniform")
        ],
    )
    failed = np.zeros((5, 2), dtype=bool)
    failed[0] = True
    arrays = {
        "index": np.arange(70, 75),
        "failed": failed,
        "true_mask": np.tile([1, 1, 0, 0, 0, 0], (5, 1)),
        "reference": np.array([np.nan, 0, 1, 2, 3]),
        "log_relative": -np.log([np.nan, 0.9, 0.3, 0.5, 0.1]),
        "exact_edges": np.zeros((5, 6)),
        "sample_edges": np.zeros((5, 2, 6)),
        "final_edges": np.zeros((5, 2, 6)),
    }
    for field in ("exact_edges", "sample_edges", "final_edges"):
        arrays[field][0] = np.nan
    arrays["exact_edges"][2] = [1, 0, 0, 0.049, 0.95, 0.05]
    arrays["sample_edges"][2, 1] = [0.04, 0.5, 0.951, 0.25, 0, 0]
    arrays["final_edges"][2, 0] = [0.8, 1, 0, 0, 0.015, 0]
    return arrays, {"part": "small_search"}, config


def _check_search(figure, caption, parts):
    assert [axis.get_title() for axis in figure.axes] == [
        "",
        plots.LABELS["sharp"],
        "",
        "",
        plots.LABELS["flat"],
        "",
    ]
    columns = ("exact edges", "MH uniform", "crossover edges")
    for axis, key in zip(figure.axes[:3], columns, strict=True):
        (heading,) = [
            t for t in axis.texts if t.get_transform() is axis.transAxes
        ]
        assert heading.get_text() == plots.LABELS[key]
    _check_legend(
        figure,
        "true edge",
        "extra edge",
        "missing edge",
        "edge probability",
        "edge frequency",
    )
    panels = caption[
        "part / dataset / edges / true / extra / missing / max extra"
    ]
    for row, (arrays, record, config) in enumerate(parts):
        names = [m.name for m in config.methods]
        valid = np.flatnonzero(np.isfinite(arrays["reference"]))
        probability = np.exp(-arrays["log_relative"])
        median = np.quantile(probability[valid], 0.5, method="lower")
        i = np.flatnonzero(probability == median)[0]
        edges = list(permutations(range(config.condition.nodes), 2))
        truth = {e for e, b in zip(edges, arrays["true_mask"][i]) if b}
        positions = []
        for j, (field, values) in enumerate(
            (
                ("exact_edges", arrays["exact_edges"][i]),
                (
                    "sample_edges",
                    arrays["sample_edges"][i, names.index("MH uniform")],
                ),
                (
                    "final_edges",
                    arrays["final_edges"][
                        i, names.index("GA crossover, tuned")
                    ],
                ),
            )
        ):
            axis = figure.axes[3 * row + j]
            positions.append(
                {
                    t.get_text(): t.get_position()
                    for t in axis.texts
                    if t.get_text().isdigit()
                }
            )
            by_edge = dict(zip(edges, values, strict=True))
            counts = _check_arrows(axis, by_edge, truth)
            largest = max(v for e, v in by_edge.items() if e not in truth)
            assert panels[3 * row + j] == [
                record["part"],
                arrays["index"][i],
                field,
                *counts,
                largest,
            ]
        assert positions[0] == positions[1] == positions[2]
        assert len(positions[0]) == config.condition.nodes


def test_lower_median_edges_include_the_cutoffs_and_mark_missing_truth():
    parts = _search(), _search()
    figure, caption = graphs.sampled_graphs(*parts)
    _check_search(figure, caption, parts)
    plt.close(figure)


def test_a_failed_run_on_the_representative_dataset_is_an_error():
    part = _search()
    part[0]["failed"][2, 1] = True
    with pytest.raises(
        ValueError, match="small_search, dataset 2: MH uniform failed"
    ):
        graphs._estimates(part)


def test_a_negative_log_relative_is_an_error():
    part = _search()
    part[0]["log_relative"][1] = -0.1
    with pytest.raises(
        ValueError, match="small_search, dataset 1: invalid log_relative"
    ):
        graphs._representative(part)


@pytest.mark.parametrize(
    "field",
    [
        "reference",
        "log_relative",
        "exact_edges",
        "sample_edges",
        "final_edges",
    ],
)
def test_an_invalid_value_on_a_completed_run_names_the_part(field):
    part = _search()
    part[0][field][1] = np.nan
    with pytest.raises(ValueError, match=f"small_search, dataset 1.*{field}"):
        graphs.sampled_graphs(_search(), part)


def test_the_six_panels_draw_the_stored_edge_estimates():
    parts = _stored("e3p_n10_known"), _stored("e3p_n10_single")
    figure, caption = graphs.sampled_graphs(*parts)
    _check_search(figure, caption, parts)
    figure.canvas.draw()
    for axis in figure.axes:
        boxes = [text.get_window_extent() for text in axis.texts]
        for i, box in enumerate(boxes):
            assert not box.count_overlaps(boxes[:i])
    plt.close(figure)


def _tunnel(part):
    record = {
        "part": part,
        "variables": ["red", "green", "blue", "current", "ir_1", "ir_2"],
        "edges": [(1, 3), (0, 3), (4, 3), (2, 4)],
        "criteria": ["regime ×4, hidden", "regime ×2", "regime ×2, hidden"],
        "measures": ["minimisers"],
    }
    failed = np.zeros((4, 3), dtype=bool)
    failed[1, 2] = True
    first = np.zeros((4, 3, 4))
    first[:, 0] = [1, 0, 0, 1]
    first[:, 2] = [[1, 0, 1, 0], [np.nan] * 4, [1, 0, 0, 1], [1, 0, 1, 1]]
    return (
        {
            "true_mask": np.tile([1, 1, 0, 1], (4, 1)),
            "failed": failed,
            "measures": np.where(failed, np.nan, 1)[..., None],
            "first_minimiser": first,
        },
        record,
        None,
    )


def test_a_failed_subsample_leaves_the_numerator_and_denominator():
    figure, caption = graphs.chambers_graph(_tunnel("main"), _tunnel("both"))
    assert [axis.get_title() for axis in figure.axes] == [
        plots.LABELS["main graph"],
        plots.LABELS["channels graph"],
    ]
    _check_legend(
        figure,
        "published edge",
        "extra published",
        "edge share",
        "missing edge",
    )
    values = {
        ("green", "current"): 1,
        ("red", "current"): 0,
        ("ir_1", "current"): 2 / 3,
        ("blue", "ir_1"): 2 / 3,
    }
    truth = set(values) - {("ir_1", "current")}
    _check_arrows(figure.axes[0], values, truth)
    assert caption["main, used / failed"] == [3, 1]
    assert caption["both, used / failed"] == [4, 0]
    assert caption["main, outside published graph"] == [
        ["ir_1 -> current", 2 / 3]
    ]
    assert caption["main, published below 1"] == [
        ["red -> current", 0],
        ["blue -> ir_1", 2 / 3],
    ]
    plt.close(figure)


def test_a_tied_minimum_names_the_subsample():
    part = _tunnel("main")
    part[0]["measures"][3, 2, 0] = 2
    with pytest.raises(
        ValueError, match="main, subsample 3: expected exactly one minimiser"
    ):
        graphs.chambers_graph(part, _tunnel("both"))


def test_a_changed_published_graph_names_the_subsample():
    part = _tunnel("main")
    part[0]["true_mask"][3, 0] = 0
    with pytest.raises(
        ValueError, match="main, subsample 3: published graph changed"
    ):
        graphs.chambers_graph(part, _tunnel("both"))


def test_an_invalid_first_minimiser_names_the_subsample_and_edge():
    part = _tunnel("main")
    part[0]["first_minimiser"][3, 2, 1] = np.inf
    with pytest.raises(ValueError, match="main, subsample 3, edge 1"):
        graphs.chambers_graph(part, _tunnel("both"))


def _tunnel_edges(record):
    names = record["variables"]
    return [(names[i], names[j]) for i, j in record["edges"]]


def test_both_tunnel_panels_use_the_recorded_order_and_hidden_price():
    parts = (
        _stored("chambers_prices_main"),
        _stored("chambers_prices_channels"),
    )
    figure, caption = graphs.chambers_graph(*parts)
    _check_legend(figure, "published edge", "extra published", "edge share")
    for axis, (arrays, record, _), factor in zip(figure.axes, parts, [2, 4]):
        column = record["criteria"].index(f"regime ×{factor}, hidden")
        ran = ~arrays["failed"][:, column]
        first = arrays["first_minimiser"][ran, column]
        edges = _tunnel_edges(record)
        truth = {e for e, b in zip(edges, arrays["true_mask"][ran][0]) if b}
        shares = dict(zip(edges, first.sum(0) / len(first)))
        _check_arrows(axis, shares, truth)
        key = record["part"] + ", outside published graph"
        assert dict(caption[key]) == {
            f"{s} -> {t}": v
            for (s, t), v in shares.items()
            if v > 0 and (s, t) not in truth
        }
    plt.close(figure)


def test_a_wave_cannot_have_an_unavailable_true_edge():
    wave = mask_of(("u_t <- v", "v_t <- u_xx", "v_t <- v"))
    available = mask_of(("u_t <- v", "v_t <- u_xx"))
    arrays = {
        "sample_failed": np.array([False]),
        "truth": wave[None, :],
        "available": available[None, :],
    }
    with pytest.raises(
        ValueError, match="wave, sample 0: unavailable true edge"
    ):
        graphs._wave((arrays, {"part": "wave"}, None))


def test_the_four_generating_graphs_match_the_collection():
    wave = _stored("equations_criteria")
    chain = _stored("lumped/lumped_collection")
    random = _stored("e3p_n10_known")
    tunnel = _stored("chambers_prices_main")
    figure, caption = graphs.graph_examples(wave, chain, random, tunnel)
    a, b, c, d = figure.axes
    assert [axis.get_title() for axis in figure.axes] == [
        plots.LABELS[key]
        for key in ("wave", "chain", "random graph", "tunnel graph")
    ]
    _check_legend(figure, "true edge", "available edge")

    arrays = wave[0]
    row = np.flatnonzero(arrays["model"] == "eq08")[0]
    assert caption["wave, model / sample / base / level"] == [
        "eq08",
        arrays["row"][row],
        arrays["base"][row],
        arrays["level"][row],
    ]
    values = {
        (edge.term, f"{edge.child}_t"): int(arrays["truth"][row, i])
        for i, edge in enumerate(EDGES)
        if arrays["available"][row, i]
    }
    _check_arrows(a, values, {e for e, v in values.items() if v}, values)

    system = next(
        s
        for s in chain[1]["systems"]
        if s["bodies"] == 2 and s["reading"] == "mechanical"
    )
    assert caption["mechanical system"] == [system["index"]]
    forces = {("f", f"F{1 + system['driven']}"), ("F1", "a1"), ("F2", "a2")}
    for kind, *bodies in system["elements"]:
        state, force = ("q", "s") if kind == "spring" else ("v", "d")
        name = force + "".join(str(i + 1) for i in bodies)
        for i in bodies:
            forces.add((f"{state}{i + 1}", name))
            forces.add((name, f"F{i + 1}"))
    _check_arrows(b, dict.fromkeys(forces, 1), forces)

    arrays = random[0]
    row = np.argsort(-arrays["log_relative"])[(len(arrays["index"]) - 1) // 2]
    assert caption["random dataset"] == [arrays["index"][row]]
    for axis, edges, mask in (
        (c, permutations(range(10), 2), arrays["true_mask"][row]),
        (d, _tunnel_edges(tunnel[1]), tunnel[0]["true_mask"][0]),
    ):
        truth = {edge for edge, bit in zip(edges, mask, strict=True) if bit}
        _check_arrows(axis, dict.fromkeys(truth, 1), truth)
    plt.close(figure)


def _trace():
    """Four short walks. Only chain three reaches the minimum."""
    edges = [("v", "u_t"), ("u", "u_t"), ("v", "v_t"), ("u_xx", "v_t")]
    space = (np.arange(16)[:, None] & [8, 4, 2, 1]) != 0
    values = np.full(16, 1240.0)
    # Records in the second chain at 0, 1, 2, 6, 7, 9, 10 and 12.
    values[[0, 1, 3, 7, 5, 12, 13, 15, 11]] = [
        1225,
        1224,
        1218,
        1213,
        1210,
        1207,
        1203,
        1201,
        1200,
    ]
    walk = np.array(
        [
            [0] * 13,
            [0, 1, 3, 3, 2, 3, 7, 5, 4, 12, 13, 13, 15],
            [11] * 11 + [15, 11],
            [14] * 13,
        ]
    )
    arrays = dict(
        model="small",
        row=2,
        base=0,
        level=0,
        rows_digest="digest",
        nodes=np.array(["u", "v", "u_xx", "u_t", "v_t"]),
        edges=np.array(edges),
        truth=space[11],
        graphs=space,
        graph_losses=values,
        minimum=values[11],
        minimisers=space[[11]],
        states=space[walk],
        losses=values[walk],
        accepted=walk[:, :-1] != walk[:, 1:],
        best=space[15],
        weights=np.array([1.0, 0, -0.5, 1.5]),
        truth_weights=np.array([0.9, 0, -0.4, 1.4]),
        best_weights=np.array([0.9, 0.1, -0.4, 1.4]),
    )
    return arrays, {"part": "small_trace"}, None


def test_trace_shows_the_largest_drops_and_breaks_ties_by_earlier_step():
    part = _trace()
    data = part[0]
    figure, caption = graphs.chain_trace(part)
    # Interior drops of 1, 6, 5, 3, 3 and 4 leave the earlier 3 at step 7.
    steps = [0, 2, 6, 7, 10, 12]
    assert caption["steps shown"] == steps
    assert not caption["lowest-loss graph is generating"]
    # The second path ends at graph 15. The first never leaves graph 0.
    assert caption["π of lowest-loss graph"] == pytest.approx(
        gibbs_distribution(data["graph_losses"])[15]
    )
    assert figure.get_figwidth() == 7.4
    for axis, step in zip(figure.axes[:-1], steps, strict=True):
        arrows = {
            p.get_gid(): p
            for p in axis.patches
            if isinstance(p, FancyArrowPatch)
        }
        assert all(t.get_gid() is None for t in axis.texts)
        assert set(data["nodes"]) <= {t.get_text() for t in axis.texts}
        state = data["states"][1, step]
        for (u, v), on, true in zip(data["edges"], state, data["truth"]):
            if not (on or true):
                continue
            arrow = arrows.pop(f"{u} -> {v}")
            assert arrow.get_linewidth() == plots.LINE
            assert (arrow.get_linestyle() == "--") == (not on)
            color = "#191919" if true else "#f18a59"
            assert to_hex(arrow.get_edgecolor()) == (
                color if on else "#b9b8b2"
            )
        assert not arrows
        gap = data["losses"][1, step] - data["minimum"]
        label = axis.texts[-1].get_text()
        assert label.startswith(f"{plots.LABELS['step']} {step}:")
        assert label.endswith(f"= {gap:.1f}")
    chains = caption[
        "chain / first step at minimum / share after first quarter"
    ]
    assert chains[1:] == [[2, None, 0.0], [3, 0, 8 / 9], [4, None, 0.0]]
    assert caption["equations of the lowest-loss graph"][0] == (
        "u_t = 0.900 v + 0.100 u"
    )


def test_step_lines_preserve_every_state_and_mark_the_graphs_shown():
    part = _trace()
    figure, caption = graphs.chain_trace(part)
    lines = {line.get_gid(): line for line in figure.axes[-1].lines}
    gaps = part[0]["losses"] - part[0]["minimum"]
    for i, gap in enumerate(gaps):
        line = lines[f"chain {i + 1}"]
        assert line.get_drawstyle() == "steps-post"
        assert line.get_color() == (plots.BLUE if i == 1 else plots.GRAY)
        np.testing.assert_array_equal(line.get_xdata(), np.arange(len(gap)))
        np.testing.assert_array_equal(line.get_ydata(), gap)
    marks = lines["MH uniform"]
    assert marks.get_marker() == plots.MARKERS["MH uniform"]
    steps = caption["steps shown"]
    np.testing.assert_array_equal(marks.get_xdata(), steps)
    np.testing.assert_array_equal(marks.get_ydata(), gaps[1, steps])
    assert lines["exact minimum"].get_linestyle() == "--"
    assert list(lines["exact minimum"].get_ydata()) == [0, 0]
    panel = figure.axes[-1]
    assert (
        caption["linear thresholds, step / loss gap"]
        == [
            panel.xaxis.get_transform().linthresh,
            panel.yaxis.get_transform().linthresh,
        ]
        == [5, 10]
    )


@pytest.mark.parametrize(
    "language, chain, steps",
    [
        ("ru", "цепь, показанная сверху", "шаги, показанные сверху"),
        ("en", "chain shown above", "steps shown above"),
    ],
)
def test_trace_legends_and_equations_fit_at_tick_size(
    language, chain, steps, monkeypatch
):
    labels = plots.LANGUAGES[language]
    for key, value in labels.items():
        monkeypatch.setitem(plots.LABELS, key, value)
    figure, caption = graphs.chain_trace(_stored("chain_trace"))
    figure.canvas.draw()
    panel = figure.axes[-1]
    sizes = {
        t.get_fontsize()
        for t in panel.get_xticklabels() + panel.get_yticklabels()
    }
    (size,) = sizes
    for text in figure.findobj(Text):
        if text.get_visible() and text.get_text():
            assert text.get_fontsize() >= size, text.get_text()
    (legend,) = figure.legends
    assert [t.get_text() for t in legend.get_texts()] == [
        labels[key] for key in ("true edge", "state extra", "state missing")
    ]
    assert [
        (to_hex(line.get_color()), line.get_linestyle())
        for line in legend.get_lines()
    ] == [("#191919", "-"), ("#f18a59", "-"), ("#b9b8b2", "--")]
    # Check the vertical gaps in the actual rendering of both translations.
    generating, fitted = figure.texts
    assert generating.get_text().endswith(
        ", ".join(caption["generating equations"])
    )
    assert fitted.get_text().endswith(
        ", ".join(caption["equations of the lowest-loss graph"])
    )
    boxes = [
        figure.axes[0].texts[-1].get_window_extent(),
        legend.get_window_extent(),
        generating.get_window_extent(),
        fitted.get_window_extent(),
        panel.bbox,
    ]
    assert all(upper.y0 > lower.y1 for upper, lower in zip(boxes, boxes[1:]))
    assert all(0 <= box.x0 < box.x1 <= figure.bbox.width for box in boxes)
    bottom = panel.get_legend()
    assert [t.get_text() for t in bottom.get_texts()] == [
        chain,
        steps,
        labels["other chains"],
        labels["exact minimum"],
    ]
    line, circles, *_ = bottom.get_lines()
    assert line.get_marker() == "None"
    assert circles.get_marker() == "o" and circles.get_linestyle() == "None"


@pytest.mark.parametrize("problem", ["missing", "reordered", "repeated"])
def test_trace_requires_the_whole_graph_space_in_order(problem):
    part = _trace()
    data = part[0]
    # Neither graph 8 nor graph 9 occurs on a path or minimises the loss.
    order = np.arange(16)
    if problem == "missing":
        order = np.delete(order, 8)
    elif problem == "reordered":
        order[[8, 9]] = [9, 8]
    else:
        order[8] = 9
    for key in ("graphs", "graph_losses"):
        data[key] = data[key][order]
    with pytest.raises(
        ValueError, match="small_trace.*full graph space.*order"
    ):
        graphs.chain_trace(part)


@pytest.mark.parametrize(
    "problem",
    [
        "nonfinite",
        "minimum",
        "state",
        "loss",
        "state loss",
        "best",
        "weights",
        "row",
    ],
)
def test_a_bad_trace_names_the_part_even_for_an_unshown_step(problem):
    part = _trace()
    data = part[0]
    where = "small_trace, chain 4, step 8"
    if problem == "nonfinite":
        data["graph_losses"][8] = np.inf
        message = "small_trace, graph 8: nonfinite graph loss"
    elif problem == "minimum":
        data["minimum"] += 1
        message = "small_trace: inconsistent minimum"
    elif problem == "state":
        data["states"] = data["states"].astype(int)
        data["states"][3, 8, 1] = 2
        message = f"{where}, edge 1: expected 0 or 1"
    elif problem == "loss":
        data["losses"][3, 8] = np.nan
        message = f"{where}: nonfinite loss"
    elif problem == "best":
        data["best"] = data["truth"]
        message = "small_trace: inconsistent lowest-loss state"
    elif problem == "weights":
        data["best_weights"] = data["best_weights"][:-1]
        message = "small_trace: expected 4 entries in best_weights"
    elif problem == "row":
        data["row"] = np.inf
        message = "small_trace: invalid row"
    else:
        data["losses"][3, 8] += 1
        message = f"{where}: state loss disagrees with enumeration"
    with pytest.raises(ValueError, match=message):
        graphs.chain_trace(part)


def test_stored_caption_counts_the_first_visit_and_post_quarter_share():
    part = _stored("chain_trace")
    data = part[0]
    _, caption = graphs.chain_trace(part)
    losses = data["graph_losses"]
    minimum = losses.min()
    mass = np.exp(minimum - losses)
    best = data["losses"][1].min()
    probability = np.exp(minimum - best) / mass.sum()
    assert caption["π of lowest-loss graph"] == pytest.approx(probability)
    assert caption["graphs"] == len(losses)
    assert caption["lowest-loss graph is generating"] == np.array_equal(
        data["states"][1, data["losses"][1].argmin()], data["truth"]
    )
    expected = []
    for i, path in enumerate(data["losses"], 1):
        hits = np.flatnonzero(path == minimum)
        kept = path[1:][(len(path) - 1) // 4 :]
        expected.append(
            [i, hits[0] if len(hits) else None, (kept == minimum).mean()]
        )
    assert (
        caption["chain / first step at minimum / share after first quarter"]
        == expected
    )
