"""The figures draw the numbers of the tables.

Each figure is built from small parts in the stored layout and read back
from its artists: the markers and lines by their ``gid``, the name of
their series, and the bands by the edges of their polygons. The numbers
read back are compared with the cells that the tables print for the
same parts.
"""

import builtins
import importlib.util
import json
import re
import shutil
import unicodedata
from dataclasses import replace
from hashlib import sha256
from io import BytesIO
from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import pytest  # noqa: E402
from matplotlib.text import Text  # noqa: E402

from dagselect import plots  # noqa: E402
from dagselect.experiment import fingerprint, save_part  # noqa: E402
from dagselect.experiment_criteria import (  # noqa: E402
    CONDITIONS,
    CriteriaConfig,
    expanded,
)
from dagselect.experiment_metrics import calibration  # noqa: E402
from dagselect.experiment_prices import (  # noqa: E402
    price_name,
    prices_config,
    stability_name,
)
from dagselect.experiment_prices_tables import _curve_table  # noqa: E402
from dagselect.experiment_sampling import MEASURES as SAMPLING_MEASURES  # noqa: E402
from dagselect.experiment_sampling import SamplingConfig  # noqa: E402
from dagselect.experiment_search import (  # noqa: E402
    GA_CROSSOVER,
    GA_DIFFUSION,
    GREEDY,
    METHODS,
    MH_LOCALLY_BALANCED,
    MH_UNIFORM,
    POPULATION_MH,
    priced_tuning_config,
)
from dagselect.experiment_search import MEASURES as SEARCH_MEASURES  # noqa: E402
from dagselect.experiment_search_task import _layout  # noqa: E402
from dagselect.experiment_tables import (  # noqa: E402
    _criteria_values,
    _final_diversity,
    _method_name,
    _sampler_measures,
    _search_cells,
    _search_part_tables,
    _success_share,
    _target_label,
)

ROOT = Path(__file__).resolve().parents[1]
Z = 1.959963984540054


@pytest.fixture(autouse=True)
def close_figures():
    yield
    plt.close("all")


def _script():
    spec = importlib.util.spec_from_file_location(
        "make_q1_figures", ROOT / "scripts" / "make_q1_figures.py"
    )
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def series(axis, key):
    """The markers of the series ``key`` as x -> (y, hollow), and the y of
    its line (NaN where it is not joined), or None without a line."""
    markers, line = {}, None
    for artist in axis.get_lines():
        if artist.get_gid() != key:
            continue
        if artist.get_linestyle() != "None":
            assert artist.get_visible() and artist.get_linewidth() > 0
            line = np.asarray(artist.get_ydata(), dtype=float)
            x_line = artist.get_xdata()
            continue
        hollow = artist.get_markerfacecolor() == "white"
        for x, y in zip(artist.get_xdata(), artist.get_ydata()):
            markers[float(x)] = (float(y), hollow)
    # Reference levels can extend past the marks. Every joined point
    # of a data series must agree with the corresponding marker.
    if key in plots.COLORS and markers:
        assert line is not None
        for x, y in zip(x_line, line, strict=True):
            if np.isfinite(y):
                assert x in markers
                assert y == pytest.approx(markers[x][0])
    return markers, line


def band(axis, key):
    """x -> (lowest, highest) y of the band of the series ``key``."""
    found = {}
    (collection,) = [
        item for item in axis.collections if item.get_gid() == key
    ]
    assert collection.get_visible()
    assert collection.get_facecolors()[0, 3] > 0
    for path in collection.get_paths():
        for x, y in path.vertices:
            low, high = found.get(round(x, 9), (np.inf, -np.inf))
            found[round(x, 9)] = (min(low, y), max(high, y))
    assert found
    return found


def legend_texts(figure):
    return {
        text.get_text() for legend in figure.legends for text in legend.texts
    }


def closed_wilson(successes, runs):
    share = successes / runs
    centre = share + Z**2 / (2 * runs)
    half = Z * np.sqrt(share * (1 - share) / runs + Z**2 / (4 * runs**2))
    return (
        (centre - half) / (1 + Z**2 / runs),
        (centre + half) / (1 + Z**2 / runs),
    )


# ---------------------------------------------------------------------
# Shared pieces


def test_english_preserves_the_label_order_and_placeholders():
    assert list(plots.ENGLISH) == list(plots.RUSSIAN)
    for key, russian in plots.RUSSIAN.items():
        assert plots.ENGLISH[key].count("{}") == russian.count("{}"), key


def test_a_failed_run_is_no_success_with_or_without_a_recorded_value():
    outcomes = np.array([1.0, 1.0, np.nan, 0.0, 1.0])
    failed = np.array([False, True, True, False, False])
    value, successes, runs = plots.share(outcomes, failed)
    assert (value, successes, runs) == (0.4, 2.0, 5)
    assert f"{value:.3f}" == _success_share(outcomes, failed)


@pytest.mark.parametrize("value", [np.nan, np.inf, -np.inf, -1, 0.5, 2])
def test_successes_require_a_binary_outcome(value):
    with pytest.raises(ValueError, match="dataset 0"):
        plots.share([value], [False])
    arrays = expanded(_criteria_part()[0])
    arrays["unique"][1, 0] = value
    with pytest.raises(ValueError, match="criterion 0.*dataset 1"):
        plots.counted_share(arrays, np.array([1]), 0)


def test_the_interval_is_the_wilson_score_interval():
    for successes, runs in ((0, 100), (37, 100), (5, 6), (6, 6)):
        assert plots.wilson(successes, runs) == pytest.approx(
            closed_wilson(successes, runs)
        )
    assert np.isnan(plots.wilson(0, 0)).all()
    with pytest.raises(ValueError, match="not a count"):
        plots.wilson(0.5, 4)


def test_a_figure_is_saved_as_png_and_pdf_at_its_width(tmp_path):
    figure, _ = plots.highlight(*_search_parts())
    paths = plots.save(figure, tmp_path / "figures", "highlight")
    plt.close(figure)
    assert [path.name for path in paths] == ["highlight.png", "highlight.pdf"]
    assert all(path.stat().st_size > 0 for path in paths)
    assert figure.get_size_inches()[0] == plots.WIDTH
    with open(paths[0], "rb") as png:
        header = png.read(24)
    assert int.from_bytes(header[16:20], "big") == round(plots.WIDTH * 200)


# ---------------------------------------------------------------------
# Experiment 3: the summary (F10)

TUNED = (
    replace(GA_CROSSOVER, name="GA crossover, tuned"),
    replace(GA_DIFFUSION, name="GA diffusion, tuned"),
)
SEARCH_METHODS = (MH_UNIFORM, POPULATION_MH, *TUNED, GREEDY)


def _search_part(setting, datasets=6, methods=SEARCH_METHODS):
    """A part of experiment 3 on 5 nodes in the priced ``setting``, read
    at 16, 32 and 64 evaluations, every number 0 and nothing failed."""
    config = priced_tuning_config(
        5, 64, setting, datasets=datasets, checkpoints=3, methods=methods
    )
    arrays = {}
    for name, empty in _layout(config).items():
        empty = np.asarray(empty)
        if empty.dtype.kind == "f":
            empty = np.zeros_like(empty)
        arrays[name] = np.stack([empty] * datasets)
    arrays["index"] = np.arange(datasets)
    return arrays, {"failures": []}, config


def _filled(setting, scale=1.0, methods=SEARCH_METHODS, seed=3):
    """A part of ``_search_part`` on six datasets whose methods start as
    in ``SEARCH_METHODS``. The exact reference of dataset 5 failed, so
    every method failed there; MH failed on dataset 1 besides, with a best
    loss that reaches the minimum. The cap stopped MH on dataset 2 and
    population MH on datasets 0, 2 and 3 before the last checkpoint; the
    algorithm with crossover has no final population on dataset 3 and,
    at ``scale`` 1, reaches the minimum on datasets 0 and 1. Diffusion
    ties the minimum within the tolerance on dataset 4. A method after
    the first five reaches it on datasets 0 to 2 at the last checkpoint."""
    part = _search_part(setting, methods=methods)
    arrays = part[0]
    rng = np.random.default_rng(seed)
    shape = arrays["best"].shape
    arrays["reference"][:] = [0, 0, 0, 0, 0, np.nan]
    arrays["failed"][5] = True
    arrays["failed"][1, 0] = True
    best = np.ones(shape)
    best[0, 0, :] = 0
    best[[1, 2], 0, 1:] = 0
    best[3, 0, 2] = 0
    best[:4, 1, 2] = 0
    best[[0, 1], 2, 1:] = 0 if scale == 1 else 1
    best[4, 3, 2] = 5e-10
    best[:3, 5:, 2] = 0
    arrays["best"] = best
    arrays["measures"][..., SEARCH_MEASURES.index("evaluations")] = part[
        2
    ].budget
    arrays["covered"] = scale * rng.uniform(size=shape)
    arrays["covered"][1, 0] = np.nan
    arrays["covered"][5] = np.nan
    arrays["distinct"] = rng.integers(1, 5, size=shape).astype(float)
    arrays["distance"] = scale * rng.uniform(0, 9, size=shape)
    members = {0: 4, 1: 8}
    for column, rows in ((0, [2]), (1, [0, 2, 3]), (2, [3])):
        arrays["measures"][
            rows, column, SEARCH_MEASURES.index("evaluations")
        ] = 32
        arrays["measures"][rows, column, SEARCH_MEASURES.index("capped")] = 1
        for field in ("distinct", "distance", "stagnation", "elapsed"):
            arrays[field][rows, column, -1] = np.nan
        if column in members:
            size = members[column]
            held = rng.integers(0, size + 1, size=(len(rows), 20))
            arrays["final_edges"][rows, column] = held / size
    return part


@pytest.mark.parametrize(
    "setting, field, mark, value",
    [
        ("known", "best", -1, np.nan),
        ("single", "best", 0, -np.inf),
        ("single", "distance", -1, np.nan),
    ],
)
def test_a_completed_search_must_have_a_trace(setting, field, mark, value):
    name = f"e3p_n10_{setting}"
    part = _script().Parts(ROOT / "results/q1")[name]
    arrays, _, config = part
    column = [m.name for m in config.methods].index("MH uniform")
    assert not arrays["failed"][0, column]
    arrays[field][0, column, mark] = value
    checkpoint = mark % len(config.marks)
    where = f"{name}, dataset 0, method {column}, checkpoint {checkpoint}"
    with pytest.raises(ValueError, match=f"{where}: invalid {field}"):
        if field == "distance":
            plots.population_diversity(part)
        else:
            plots.search_budget(part)


def test_the_summary_and_calibration_require_consistent_populations():
    sharp, flat = _search_parts()
    sharp[0]["distance"][2, 0, -1] = 0
    with pytest.raises(ValueError, match="dataset 2.*did not reach"):
        plots.highlight(sharp, flat)
    first, second = _reliability_parts()
    first[0]["final_edges"][3, 2] = np.nan
    with pytest.raises(ValueError, match="dataset 3.*final_edges"):
        plots.edge_reliability(_sampling_part(), first, second)


def _search_parts():
    """The sharp and the flat setting of the summary, ``_filled``."""
    return _filled("known"), _filled("single", scale=0.5)


def _table(tables, words):
    table = next(table for table in tables if words in table.title)
    return {row[0]: row[1:] for row in table.rows}


def _check_diversity(axis, part, name, position):
    """The diversity of ``name`` in ``axis`` is the ``position``-th
    average of the tables' cells (0: distinct graphs, 1: distance), with
    hollow points where fewer runs than datasets reached the
    checkpoint, not joined below half of them; the distance ends in the
    median for the final population, hollow when a run has none."""
    arrays, record, config = part
    tables = _search_part_tables("part", arrays, record, config, "")
    cells = _table(tables, "diversity of the population")[name]
    number = [method.name for method in config.methods].index(name)
    valid = np.flatnonzero(np.isfinite(arrays["reference"]))
    ran = valid[~arrays["failed"][valid, number]]
    marks = [float(mark) for mark in config.marks]
    markers, line = series(axis, name)
    for index, (x, cell) in enumerate(zip(marks, cells)):
        runs = re.search(r"\[(\d+)\]$", cell)
        runs = int(runs.group(1)) if runs else len(valid)
        value, hollow = markers[x]
        digits = (1, 2)[position]
        average = cell.split(" [")[0].split(" / ")[position]
        assert f"{value:.{digits}f}" == average
        assert hollow == (runs < len(valid))
        assert np.isnan(line[index]) == (runs < len(valid) / 2)
    ends = [item for item in markers.items() if item[0] > marks[-1]]
    if position == 0:
        assert not ends
        return
    ((_, (value, hollow)),) = ends
    final = _final_diversity(arrays, config, number, None, ran)
    known = np.isfinite(final)
    assert value == pytest.approx(np.median(final[known]))
    assert hollow == (known.sum() < len(valid))


def test_the_summary_draws_the_numbers_of_the_tables():
    parts = _search_parts()
    figure, caption = plots.highlight(*parts)
    for column, (arrays, record, config) in enumerate(parts):
        top, middle, bottom = figure.axes[column::2]
        marks = [float(mark) for mark in config.marks]
        tables = _search_part_tables("part", arrays, record, config, "")
        curve = _table(tables, "reaches the exact minimum")
        mass = _table(tables, "mass of π")
        valid = np.flatnonzero(np.isfinite(arrays["reference"]))
        for number, name in enumerate(plots.HIGHLIGHT):
            markers, line = series(top, name)
            assert [f"{markers[x][0]:.3f}" for x in marks] == [
                cell.split()[0] for cell in curve[name]
            ]
            successes = [round(markers[x][0] * len(valid)) for x in marks]
            for x, count in zip(marks, successes):
                assert band(top, name)[round(x, 9)] == pytest.approx(
                    closed_wilson(count, len(valid))
                )
            markers, _ = series(middle, name)
            spread = band(middle, name)
            for x, cell in zip(marks, mass[name]):
                median, low, high = re.match(
                    r"(\S+) \[(\S+), (\S+)\]", cell
                ).groups()
                assert f"{markers[x][0]:.3f}" == median
                assert markers[x][1] == (name == "MH uniform")
                assert [f"{edge:.3f}" for edge in spread[round(x, 9)]] == [
                    low,
                    high,
                ]
            if name not in plots.DIVERSE:
                assert series(bottom, name) == ({}, None)
                continue
            _check_diversity(bottom, (arrays, record, config), name, 1)
    weak = [item[2:] for item in caption["points on fewer runs"]]
    assert (
        weak
        == [
            ["MH uniform", 16, 4, 5],
            ["MH uniform", 32, 4, 5],
            ["MH uniform", 64, 4, 5],
            ["MH uniform", 16, 4, 5],
            ["MH uniform", 32, 4, 5],
            ["MH uniform", 64, 3, 5],
            ["population MH", 64, 2, 5],
            ["GA crossover, tuned", 64, 4, 5],
        ]
        * 2
    )
    assert [item[1:] for item in caption["failed runs"]] == [
        ["MH uniform", 1]
    ] * 2
    plt.close(figure)


def test_an_unreached_checkpoint_is_named_without_drawing_a_value():
    part = _filled("known")
    arrays, _, config = part
    arrays["measures"][:, 0, SEARCH_MEASURES.index("evaluations")] = 32
    arrays["measures"][:, 0, SEARCH_MEASURES.index("capped")] = 1
    for field in ("distinct", "distance", "stagnation", "elapsed"):
        arrays[field][:, 0, -1] = np.nan
    figure, caption = plots.population_diversity(part)
    for axis, field in zip(figure.axes, ("distinct", "distance")):
        marks, line = series(axis, "MH uniform")
        assert 64 not in marks and np.isnan(line[-1])
        assert [
            _target_label(config),
            field,
            "MH uniform",
            64,
            0,
            5,
        ] in caption["points on fewer runs"]
    plt.close(figure)


def test_every_series_of_the_summary_has_a_legend_entry():
    figure, _ = plots.highlight(*_search_parts())
    drawn = {
        artist.get_gid()
        for axis in figure.axes
        for artist in axis.get_lines() + axis.collections
    }
    assert drawn == set(plots.HIGHLIGHT)
    assert {plots.LABELS[key] for key in drawn} <= legend_texts(figure)
    plt.close(figure)


# ---------------------------------------------------------------------
# Experiment 3: the diversity of the population (F6)


def _diversity_parts():
    """The parts of the summary; in the flat one the two genetic
    algorithms have the same diversity throughout."""
    sharp, flat = _search_parts()
    for name in ("distinct", "distance", "stagnation", "elapsed", "measures"):
        flat[0][name][:, 3] = flat[0][name][:, 2]
    return sharp, flat


def test_the_population_diversity_draws_the_means_of_the_tables():
    parts = _diversity_parts()
    figure, caption = plots.population_diversity(*parts)
    for column, part in enumerate(parts):
        for row in range(2):
            axis = figure.axes[2 * row + column]
            for name in plots.DIVERSE:
                _check_diversity(axis, part, name, row)
    flat = "pooled + γ=ln(m)/2, 1 random target, known"
    assert caption["coinciding lines"] == [
        [flat, measure, "GA crossover, tuned", "GA diffusion, tuned"]
        for measure in ("distinct", "distance")
    ]
    assert [item[1:] for item in caption["members"][:4]] == [
        [method.name, method.members] for method in SEARCH_METHODS[:4]
    ]
    expected = [plots.LABELS[name] for name in plots.DIVERSE]
    assert set(expected + [plots.LABELS["weak"]]) <= legend_texts(figure)
    plt.close(figure)


# ---------------------------------------------------------------------
# Experiment 3: the search at equal budgets (F5)

CONTEXT = (MH_LOCALLY_BALANCED,)


def _budget_parts():
    """Two settings with a method of context beside those in colour; the
    observational one marks the diffusion algorithm, which reads the
    effect tests."""
    return [
        _filled(setting, methods=SEARCH_METHODS + CONTEXT)
        for setting in ("known", "observational")
    ]


def test_the_search_budget_draws_the_shares_of_the_tables():
    parts = _budget_parts()
    figure, caption = plots.search_budget(*parts)
    for axis, (arrays, record, config) in zip(figure.axes, parts):
        tables = _search_part_tables("part", arrays, record, config, "")
        curve = _table(tables, "reaches the exact minimum")
        marks = [float(mark) for mark in config.marks]
        valid = int(np.isfinite(arrays["reference"]).sum())
        for method in config.methods:
            cells = [
                cell.split()[0] for cell in curve[_method_name(method, config)]
            ]
            if method.name not in plots.COLOURED:
                (line,) = [
                    line
                    for line in axis.get_lines()
                    if line.get_gid() == "context"
                ]
                assert [f"{y:.3f}" for y in line.get_ydata()] == cells
                continue
            markers, _ = series(axis, method.name)
            assert [f"{markers[x][0]:.3f}" for x in marks] == cells
            for x in marks:
                count = round(markers[x][0] * valid)
                assert band(axis, method.name)[round(x, 9)] == pytest.approx(
                    closed_wilson(count, valid)
                )
        marked = [text for text in axis.texts if text.get_text() == "†"]
        if config.criterion.name.startswith("observational"):
            (mark,) = marked
            markers, _ = series(axis, "GA diffusion, tuned")
            assert mark.xy == (marks[-1], markers[marks[-1]][0])
        else:
            assert not marked
    assert caption["marked"] == [
        ["observational + γ=ln(m)/2, known targets", "GA diffusion, tuned †"]
    ]
    expected = [plots.LABELS[name] for name in plots.HIGHLIGHT]
    assert set(expected + [plots.LABELS["context"]]) <= legend_texts(figure)
    plt.close(figure)


@pytest.mark.parametrize("nodes", [8, 10])
def test_the_effect_test_mark_includes_the_three_context_methods(nodes):
    part = _script().Parts(ROOT / "results/q1")[f"e3p_n{nodes}_observational"]
    figure, caption = plots.search_budget(part)
    assert [name for _, name in caption["marked"]] == [
        "GA diffusion †",
        "GA diffusion, repair †",
        "GA diffusion, no elitism †",
        "GA diffusion, tuned †",
    ]
    plt.close(figure)


# ---------------------------------------------------------------------
# Experiment 1: the criteria by condition (F1)


def _criteria_part(datasets=4, seed=5):
    """A part of experiment 1 with ``datasets`` per condition. Dataset 3
    of the first condition could not be built: it has no digest and is
    flagged failed for every criterion. W with pooled rows failed on
    dataset 0 of the second condition, with an outcome that is right; the
    scorer refused the design of dataset 1 of the third condition for the
    regime score with the doubled price."""
    config = CriteriaConfig(datasets=datasets)
    rng = np.random.default_rng(seed)
    conditions, criteria = len(config.conditions), len(config.criteria)
    rows = datasets * conditions
    arrays = {
        "condition": np.repeat(np.arange(conditions), datasets),
        "index": np.tile(np.arange(datasets), conditions),
        "digest": np.full(rows, "d" * 16),
        "failed": np.zeros((rows, criteria), dtype=bool),
        "skipped": np.zeros((rows, criteria), dtype=bool),
        "among": rng.integers(0, 2, (rows, criteria)).astype(np.float16),
        "minimisers": rng.integers(1, 3, (rows, criteria)).astype(np.float16),
    }
    names = [criterion.name for criterion in config.criteria]
    arrays["digest"][datasets - 1] = ""
    arrays["failed"][datasets - 1] = True
    pooled = names.index("pooled + W λ=1")
    arrays["failed"][datasets, pooled] = True
    arrays["among"][datasets, pooled] = 1
    arrays["minimisers"][datasets, pooled] = 1
    arrays["skipped"][2 * datasets + 1, names.index("regime + γ=ln(m)/2")] = (
        True
    )
    return arrays, {"failures": [], "refusals": []}, config


# The likelihood of each criterion of F1, stated apart from the code that
# finds it.
LIKELIHOODS = {
    "observational": "observational",
    "observational + W λ=1": "observational",
    "pooled + γ=ln(m)/2": "pooled",
    "pooled + W λ=1": "pooled",
    "regime + γ=ln(m)/2": "regime",
    "regime + W λ=1": "regime",
}


@pytest.mark.parametrize("count", [np.nan, 0])
def test_a_successful_criterion_has_at_least_one_minimiser(count):
    part = _script().Parts(ROOT / "results/q1")["e1"]
    assert part[0]["among"][1, 0] == part[0]["minimisers"][1, 0] == 1
    part[0]["minimisers"][1, 0] = count
    with pytest.raises(
        ValueError, match="e1, dataset 1, criterion 0.*minimiser"
    ):
        plots.criteria_conditions(part)


def test_the_criteria_by_condition_draw_the_shares_of_the_table():
    part = _criteria_part()
    arrays, _, config = part
    figure, caption = plots.criteria_conditions(part)
    conditions = [condition.name for condition in config.conditions]
    table = _criteria_values(
        expanded(arrays), config, conditions, "unique", ""
    )
    cells = {row[0]: row[1:] for row in table.rows}
    titles = [axis.get_title() for axis in figure.axes]
    assert titles == [
        plots.LABELS[name] for name in ("observational", "pooled", "regime")
    ]
    for criterion in config.criteria:
        if criterion.name not in plots.CONDITION_CRITERIA:
            continue
        group = LIKELIHOODS[criterion.name]
        axis = figure.axes[titles.index(plots.LABELS[group])]
        offset = 0.17 if criterion.options.stability_weight else -0.17
        markers = {}
        for line in axis.get_lines():
            if line.get_gid() == criterion.name:
                hollow = line.get_markerfacecolor() == "white"
                for x, y in zip(line.get_xdata(), line.get_ydata()):
                    markers[round(y - offset)] = (x, hollow, round(y, 9))
        (whiskers,) = [
            item
            for item in axis.collections
            if item.get_gid() == criterion.name
        ]
        assert np.all(whiskers.get_linewidths() > 0)
        for row, cell in enumerate(cells[criterion.name]):
            value, hollow, y = markers[row]
            assert y == round(row + offset, 9)
            assert f"{value:.3f}" == cell.split()[0]
            counted = re.search(r"\[(\d+)\]", cell)
            runs = int(counted.group(1)) if counted else config.datasets
            assert hollow == (runs < config.datasets)
            (low, _), (high, _) = whiskers.get_segments()[row]
            successes = round(value * runs)
            assert (low, high) == pytest.approx(closed_wilson(successes, runs))
    first, second, third = conditions[:3]
    assert caption["fewer datasets"] == [
        [name, first, 3, 4] for name in plots.CONDITION_CRITERIA[:4]
    ] + [
        ["regime + γ=ln(m)/2", first, 3, 4],
        ["regime + γ=ln(m)/2", third, 3, 4],
        ["regime + W λ=1", first, 3, 4],
    ]
    assert caption["failed runs"] == [["pooled + W λ=1", second, 1]]
    assert {plots.LABELS[name] for name in plots.CONDITION_CRITERIA} | {
        plots.LABELS["weak"]
    } <= legend_texts(figure)
    plt.close(figure)


def test_a_criterion_wears_the_colour_of_its_likelihood_and_w_a_diamond():
    figure, _ = plots.criteria_conditions(_criteria_part())
    config = _criteria_part()[2]
    by_name = {criterion.name: criterion for criterion in config.criteria}
    for axis in figure.axes:
        for line in axis.get_lines():
            criterion = by_name[line.get_gid()]
            group = LIKELIHOODS[criterion.name]
            assert plots.COLORS[group] in (
                line.get_markerfacecolor(),
                line.get_markeredgecolor(),
            )
            marker = "D" if criterion.options.stability_weight else None
            assert line.get_marker() == (marker or plots.MARKERS[group])
    plt.close(figure)


# ---------------------------------------------------------------------
# Experiment 4: the share against the price of an edge (F2)


def _prices_part(datasets=4, seed=7):
    """A part of experiment 4 on the base condition and on it with the
    targets hidden. Dataset 3 of the base condition could not be built;
    W with the observational likelihood failed on dataset 0 of the base
    condition and the pooled score at the BIC price on dataset 0 of the
    hidden one, each with an outcome that is right; the scorer refused
    the design of dataset 1 of the hidden condition for W with the
    regime likelihood."""
    config = prices_config(
        11, CONDITIONS[:1], datasets, CONDITIONS, multipliers=(0.5, 1.0, 2.0)
    )
    rng = np.random.default_rng(seed)
    rows, columns = 2 * datasets, len(config.criteria)
    names = [criterion.name for criterion in config.criteria]
    arrays = {
        "condition": np.repeat(np.arange(2), datasets),
        "index": np.tile(np.arange(datasets), 2),
        "digest": np.full(rows, "d" * 16),
        "failed": np.zeros((rows, columns), dtype=bool),
        "skipped": np.zeros((rows, columns), dtype=bool),
        "among": rng.integers(0, 2, (rows, columns)).astype(float),
        "minimisers": rng.integers(1, 3, (rows, columns)).astype(float),
    }
    arrays["digest"][datasets - 1] = ""
    arrays["failed"][datasets - 1] = True
    arrays["among"][datasets - 1] = np.nan
    for row, name in (
        (0, "observational + W λ=1"),
        (datasets, price_name("pooled", 1.0)),
    ):
        arrays["failed"][row, names.index(name)] = True
        arrays["among"][row, names.index(name)] = 1
        arrays["minimisers"][row, names.index(name)] = 1
    refused = names.index("regime + W λ=1")
    arrays["skipped"][datasets + 1, refused] = True
    arrays["among"][datasets + 1, refused] = np.nan
    return arrays, {"failures": [], "refusals": []}, config


def _cell_runs(cell, total):
    """The datasets a share cell of the tables rests on: [n] when fewer."""
    counted = re.search(r"\[(\d+)\]", cell)
    return int(counted.group(1)) if counted else total


def test_the_price_curve_draws_the_shares_of_the_table():
    part = _prices_part()
    arrays, _, config = part
    figure, caption = plots.price_curve(part)
    known, hidden = (condition.name for condition in config.conditions)
    table = _curve_table(expanded(arrays), config, "")
    cells = {(row[0], row[1]): row[2:] for row in table.rows}
    prices = list(config.multipliers)
    assert [axis.get_title() for axis in figure.axes] == [
        plots.LABELS["known"].format(5),
        plots.LABELS["hidden"].format(5),
    ]
    for axis, condition in zip(figure.axes, (known, hidden)):
        texts = "\n".join(text.get_text() for text in axis.texts)
        for score in config.scores:
            row = cells[(score, condition)]
            name = stability_name(score)
            drawn, bands = series(axis, score)[0], band(axis, score)
            markers, level = series(axis, name)
            (whiskers,) = [
                item for item in axis.collections if item.get_gid() == name
            ]
            assert np.all(whiskers.get_linewidths() > 0)
            (((_, low), (_, high)),) = whiskers.get_segments()
            # W stands at the BIC price, the price its score charges.
            assert list(markers) == [1.0]
            assert np.all(level == markers[1.0][0])
            points = [
                (drawn[x], bands[round(x, 9)], cell)
                for x, cell in zip(prices, row)
            ] + [(markers[1.0], (low, high), row[len(prices)])]
            for (value, hollow), interval, cell in points:
                runs = _cell_runs(cell, config.datasets)
                assert f"{value:.3f}" == cell.split()[0]
                assert hollow == (runs < config.datasets)
                successes = round(value * runs)
                assert interval == pytest.approx(
                    closed_wilson(successes, runs)
                )
            assert plots.LABELS[name] in texts
            for line in axis.get_lines():
                if line.get_gid() == name:
                    assert line.get_color() == plots.COLORS[score]
                    if line.get_linestyle() == "None":
                        assert line.get_marker() == "D"
    assert caption["failed runs"] == [
        [known, "observational + W λ=1", 1],
        [hidden, price_name("pooled", 1.0), 1],
    ]
    assert caption["fewer datasets"] == [
        [known, name, 3, 4]
        for score in config.scores
        for name in [price_name(score, price) for price in prices]
        + [stability_name(score)]
    ] + [[hidden, "regime + W λ=1", 3, 4]]
    expected = {plots.LABELS[score] for score in config.scores}
    expected |= {plots.LABELS[stability_name(s)] for s in config.scores}
    assert expected | {plots.LABELS["weak"]} <= legend_texts(figure)
    plt.close(figure)


def test_a_run_that_ran_without_a_value_is_an_error():
    arrays, record, config = _prices_part()
    arrays["among"][1, 0] = np.nan
    with pytest.raises(
        ValueError, match="e4_n5, dataset 1, criterion 0: .*among"
    ):
        plots.price_curve((arrays, record, config))


def test_a_level_label_keeps_off_the_data_or_says_it_cannot():
    plots.configure()
    figure, axis = plt.subplots(figsize=(3, 2))
    axis.set_ylim(0, 1)
    axis.axhline(0.5)
    figure.canvas.draw()
    assert plots._level_labels(axis, [(0.5, "level")]) == []
    (label,) = axis.texts
    assert not plots._meets(label.get_window_extent(), axis, [])
    # Lines close over and under the level leave a label no free spot.
    for level in (0.45, 0.55):
        axis.axhline(level)
    assert plots._level_labels(axis, [(0.5, "level")]) == ["level"]
    plt.close(figure)


# ---------------------------------------------------------------------
# Experiment 2: the sampler against π (F3), edge frequencies (F4)


def _sampling_part(datasets=4, seed=9):
    """A part of experiment 2 with every sampler on ``datasets`` datasets
    of each target and one floor per dataset and checkpoint. The exact
    target of dataset 3 of the first target failed, and with it every
    sampler; population MH failed on dataset 0 of the first target and
    MH uniform on dataset 2 of the second, with values that look fine; the
    sampler over all graphs kept no DAG in the window of the last
    checkpoint on dataset 1 of the second target."""
    config = SamplingConfig(datasets=datasets, checkpoints=(10, 20, 40))
    names = [sampler.name for sampler in config.samplers]
    rows, samplers = 2 * datasets, len(names)
    rng = np.random.default_rng(seed)
    shape = (rows, samplers, 3, len(SAMPLING_MEASURES))
    measures = rng.uniform(0.01, 0.6, shape)
    measures[..., SAMPLING_MEASURES.index("tv_floor")] = rng.uniform(
        0.001, 0.01, (rows, 1, 3)
    )
    arrays = {
        "target": np.repeat(np.arange(2), datasets),
        "exact_pick": np.ones(rows),
        "failed": np.zeros((rows, samplers), dtype=bool),
        "measures": measures,
        "exact_marginals": rng.uniform(size=(rows, 20)),
        "edge_frequencies": rng.uniform(size=(rows, samplers, 3, 20)),
    }
    arrays["exact_pick"][datasets - 1] = np.nan
    arrays["failed"][datasets - 1] = True
    arrays["measures"][datasets - 1] = np.nan
    arrays["failed"][0, names.index("population MH")] = True
    arrays["failed"][datasets + 2, names.index("MH uniform")] = True
    soft = names.index("MH all graphs, soft acyclicity")
    arrays["measures"][
        datasets + 1, soft, 2, SAMPLING_MEASURES.index("dag_share")
    ] = 0
    arrays["measures"][
        datasets + 1, soft, 2, SAMPLING_MEASURES.index("tv_pi")
    ] = np.nan
    return arrays, {"failures": []}, config


def test_the_sampler_figure_draws_the_means_of_the_table():
    part = _sampling_part()
    arrays, _, config = part
    tv, floor = (
        SAMPLING_MEASURES.index(name) for name in ("tv_pi", "tv_floor")
    )
    uniform = [s.name for s in config.samplers].index("MH uniform")
    arrays["measures"][arrays["failed"], :, floor] = 0.3
    figure, caption = plots.sampler_exact(part)
    for number, (axis, panel) in enumerate(
        zip(figure.axes, caption["panels"])
    ):
        rows = np.flatnonzero(
            (arrays["target"] == number) & np.isfinite(arrays["exact_pick"])
        )
        columns = (("tv_pi", ""), ("tv_floor", ""))
        table = _sampler_measures(arrays, rows, config, columns, "")
        cells = {(row[0], row[1]): row[2:] for row in table.rows}
        for column, sampler in enumerate(config.samplers):
            markers, line = series(axis, sampler.name)
            assert not axis.collections
            for checkpoint, step in enumerate(config.checkpoints):
                values = arrays["measures"][rows, column, checkpoint, tv]
                ran = ~arrays["failed"][rows, column] & np.isfinite(values)
                values = values[ran]
                cell = cells[(sampler.name, str(step))][0]
                y, hollow = markers[step]
                assert y == pytest.approx(values.mean())
                assert f"{y:.3f}" == cell.split()[0]
                assert line[checkpoint] == pytest.approx(y)
                assert hollow == (len(values) < len(rows)) == ("[" in cell)
                medians = next(
                    entry[2:]
                    for entry in caption["sampler medians"]
                    if entry[:2] == [panel, sampler.name]
                )
                assert medians[checkpoint] == pytest.approx(np.median(values))
        marks, line = series(axis, "floor")
        ran = rows[~arrays["failed"][rows, uniform]]
        values = arrays["measures"][ran, uniform, :, floor]
        assert line == pytest.approx(values.mean(axis=0))
        assert caption["floor, median"][number][1:] == pytest.approx(
            np.median(values, axis=0)
        )
        for step, y in zip(config.checkpoints, line):
            cell = cells[("MH uniform", str(step))][1]
            assert f"{y:.3f}" == cell.split()[0]
            if len(ran) < len(rows):
                assert marks[step] == (y, True)
                assert [panel, "floor", step, len(ran), len(rows)] in caption[
                    "points on fewer runs"
                ]
        assert plots.LABELS["floor"] in [
            text.get_text() for text in axis.texts
        ]
    first, second = caption["panels"]
    assert caption["failed runs"] == [
        [first, "population MH", 1],
        [second, "MH uniform", 1],
    ]
    assert [first, "population MH", 40, 2, 3] in caption[
        "points on fewer runs"
    ]
    assert [second, "MH all graphs, soft acyclicity", 40, 3, 4] in caption[
        "points on fewer runs"
    ]
    expected = {plots.LABELS[sampler.name] for sampler in config.samplers}
    expected |= {plots.LABELS["floor"], plots.LABELS["weak"]}
    assert expected <= legend_texts(figure)
    plt.close(figure)


@pytest.mark.parametrize("measure", ["tv_pi", "tv_floor"])
def test_a_sampler_with_dags_must_have_finite_distances(measure):
    part = _script().Parts(ROOT / "results/q1")["e2_hidden"]
    # The last sampler targets π but some earlier columns do not.
    column = [item.name for item in part[2].samplers].index(
        "MH locally balanced"
    )
    part[0]["measures"][1, column, 2, SAMPLING_MEASURES.index(measure)] = (
        np.inf
    )
    with pytest.raises(
        ValueError, match=rf"^e2_hidden, .*invalid {measure}"
    ) as error:
        plots.sampler_exact(part)
    for location in ("dataset 1", f"sampler {column}", "checkpoint 2"):
        assert location in str(error.value)
    plt.close("all")


def test_missing_tv_requires_an_empty_dag_window():
    part = _sampling_part()
    arrays, _, config = part
    name = "MH all graphs, soft acyclicity"
    column = [sampler.name for sampler in config.samplers].index(name)
    window = arrays["measures"][1, column, 1]
    window[SAMPLING_MEASURES.index("tv_pi")] = np.nan
    share = SAMPLING_MEASURES.index("dag_share")
    window[share] = 1
    with pytest.raises(ValueError, match="invalid tv_pi"):
        plots.sampler_exact(part)
    plt.close("all")

    window[share] = 0
    figure, caption = plots.sampler_exact(part)
    marks, _ = series(figure.axes[0], name)
    assert marks[20][1]
    assert [caption["panels"][0], name, 20, 2, 3] in caption[
        "points on fewer runs"
    ]
    plt.close(figure)


def test_a_sampler_without_any_dags_at_a_checkpoint_is_named():
    part = _sampling_part()
    arrays, _, config = part
    name = "MH all graphs, soft acyclicity"
    number = [item.name for item in config.samplers].index(name)
    arrays["measures"][:, number, 1, SAMPLING_MEASURES.index("tv_pi")] = np.nan
    arrays["measures"][:, number, 1, SAMPLING_MEASURES.index("dag_share")] = 0
    figure, caption = plots.sampler_exact(part)
    panel = caption["panels"][0]
    assert [panel, name, 20, 0, 3] in caption["points on fewer runs"]
    assert 20 not in series(figure.axes[0], name)[0]
    plt.close(figure)


def test_samplers_of_pi_with_unequal_floors_are_an_error():
    arrays, record, config = _sampling_part()
    names = [sampler.name for sampler in config.samplers]
    at = SAMPLING_MEASURES.index("tv_floor")
    arrays["measures"][1, names.index("population MH"), 0, at] *= 2
    with pytest.raises(ValueError, match="unequal samples"):
        plots.sampler_exact((arrays, record, config))


COLD = next(method for method in METHODS if method.name == "MH T=0.1")


def _reliability_parts(seed=13):
    """Two parts of ``_filled`` with the cold chain after the first five
    methods: MH uniform keeps edge frequencies in quarters, the tuned
    genetic algorithms and the cold chain end on populations of their
    size and the truth is drawn at random."""
    parts = []
    for setting in ("known", "hidden"):
        part = _filled(setting, methods=SEARCH_METHODS + (COLD,))
        arrays, _, config = part
        rng = np.random.default_rng(seed)
        datasets, edges = arrays["true_mask"].shape
        arrays["true_mask"][:] = rng.uniform(size=(datasets, edges)) < 0.4
        arrays["sample_edges"][:, 0] = (
            rng.integers(0, 5, (datasets, edges)) / 4
        )
        for column in (2, 3, 5):
            size = config.methods[column].members
            held = rng.integers(0, size + 1, (datasets, edges))
            arrays["final_edges"][:, column] = held / size
        parts.append(part)
    return parts


def test_pooled_edge_errors_match_the_uniform_chain_table_cells():
    script = _script()
    parts = script.Parts(ROOT / "results/q1")
    draw, needed = script.FIGURES["edge_reliability"]
    figure, caption = draw(*(parts[name] for name in needed))
    arrays, _, config = parts["e2"]
    number = [item.name for item in config.targets].index("pooled + W λ=1")
    rows = np.flatnonzero(arrays["target"] == number)
    measures = (("edge_error", ""), ("edge_error_max", ""))
    table = _sampler_measures(arrays, rows, config, measures, "")
    ((mean, largest),) = [
        row[2:] for row in table.rows if row[:2] == ["MH uniform", "8000"]
    ]
    assert caption["points"] == [4000]
    (error,) = caption["mean |frequency - probability|"]
    assert f"{error:.3f}" == mean == "0.003"
    (per_dataset,) = caption[
        "mean of dataset maxima of |frequency - probability|"
    ]
    assert f"{per_dataset:.3f}" == largest == "0.014"
    (overall,) = caption["maximum |frequency - probability| over all points"]
    assert f"{overall:.3f}" == "0.500"
    plt.close(figure)


def test_the_reliability_figure_draws_the_calibration_of_the_tables():
    sampling, parts = _sampling_part(), _reliability_parts()
    figure, caption = plots.edge_reliability(sampling, *parts)
    left, *panels = figure.axes
    for axis in figure.axes:
        (diagonal,) = [
            line for line in axis.lines if line.get_gid() == "diagonal"
        ]
        assert diagonal.get_visible() and diagonal.get_linewidth() > 0
        np.testing.assert_array_equal(diagonal.get_xydata(), [(0, 0), (1, 1)])
    arrays, _, config = sampling
    target = "pooled + W λ=1"
    assert plots.LABELS[target] in left.get_title()
    assert plots.LABELS["place known"] in left.get_title()
    number = [item.name for item in config.targets].index(target)
    rows = np.flatnonzero(
        (arrays["target"] == number)
        & np.isfinite(arrays["exact_pick"])
        & ~arrays["failed"][:, 0]
    )
    (points,) = [
        line for line in left.get_lines() if line.get_gid() == "MH uniform"
    ]
    assert points.get_xdata() == pytest.approx(
        arrays["exact_marginals"][rows].ravel()
    )
    frequency = arrays["edge_frequencies"][rows, 0, -1]
    assert points.get_ydata() == pytest.approx(frequency.ravel())
    calibrated = iter(
        caption["calibration: setting, method, edges, Brier, error"]
    )
    for axis, (arrays, _, config) in zip(panels, parts):
        valid = np.flatnonzero(np.isfinite(arrays["reference"]))
        for name, source in plots.RELIABILITY:
            column = [method.name for method in config.methods].index(name)
            ran = valid[~arrays["failed"][valid, column]]
            frequencies = arrays[source][ran, column]
            kept = np.isfinite(frequencies).all(axis=1)
            found = calibration(
                frequencies[kept], arrays["true_mask"][ran][kept]
            )
            used = found.counts > 0
            markers = series(axis, name)[0]
            assert sorted(markers) == pytest.approx(
                found.mean_probability[used]
            )
            for x, y, count in zip(
                found.mean_probability[used],
                found.frequency[used],
                found.counts[used],
            ):
                assert markers[x] == (
                    pytest.approx(y),
                    count < plots.FEW_EDGES,
                )
            cell = _search_cells(arrays, config, column)[
                "samples" if source == "sample_edges" else "final"
            ]
            _, method, edges, brier, error = next(calibrated)
            assert method == name and edges == kept.sum() * 20
            assert f"{brier:.4f} / {error:.4f}" == cell.split(" [")[0]
    expected = {
        plots.LABELS[source].format(plots.LABELS[name])
        for name, source in plots.RELIABILITY
    }
    expected |= {plots.LABELS["identity"]}
    expected |= {plots.LABELS["few edges"].format(plots.FEW_EDGES)}
    assert expected <= legend_texts(figure)
    plt.close(figure)


# ---------------------------------------------------------------------
# Every figure


def _every_figure():
    """Each figure function with synthetic parts for it."""
    return [
        (plots.highlight, _search_parts()),
        (plots.search_budget, _budget_parts()),
        (plots.population_diversity, _diversity_parts()),
        (plots.criteria_conditions, [_criteria_part()]),
        (plots.price_curve, [_prices_part()]),
        (plots.sampler_exact, [_sampling_part()]),
        (plots.edge_reliability, [_sampling_part(), *_reliability_parts()]),
    ]


def test_a_method_keeps_its_colour_and_marker_in_every_figure():
    for draw, parts in _every_figure():
        figure, _ = draw(*parts)
        for axis in figure.axes:
            for artist in axis.get_lines():
                key = artist.get_gid()
                if key not in plots.COLORS:
                    continue
                assert artist.get_color() == plots.COLORS[key]
                if artist.get_linestyle() == "None":
                    assert artist.get_marker() == plots.MARKERS[key]
                    assert plots.COLORS[key] in (
                        artist.get_markerfacecolor(),
                        artist.get_markeredgecolor(),
                    )
        plt.close(figure)


def test_no_figure_function_reads_a_file(monkeypatch):
    every = _every_figure()

    def refuse(*args, **kwargs):
        raise AssertionError("a figure function read a file")

    for owner, name in (
        (builtins, "open"),
        (np, "load"),
        (Path, "open"),
        (Path, "read_text"),
        (Path, "read_bytes"),
    ):
        monkeypatch.setattr(owner, name, refuse)
    for draw, parts in every:
        plt.close(draw(*parts)[0])


# ---------------------------------------------------------------------
# The script


@pytest.fixture(scope="module")
def stored_figures():
    script = _script()
    return script, script.Parts(script.RESULTS)


def _png_hash(script, name, parts):
    figure, _ = script.draw_figure(name, parts)
    try:
        with BytesIO() as data:
            figure.savefig(data, format="png", dpi=200)
            return sha256(data.getvalue()).hexdigest()
    finally:
        plt.close(figure)


@pytest.mark.parametrize("language", ["ru", "en"])
def test_figures_match_the_stored_pngs(stored_figures, language):
    assert plots.LABELS == plots.RUSSIAN
    script, parts = stored_figures
    directory = script.OUTPUT if language == "ru" else script.OUTPUT / "en"
    try:
        plots.set_language(language)
        for name in script.FIGURES:
            stored = directory / f"{name}.png"
            expected = sha256(stored.read_bytes()).hexdigest()
            assert _png_hash(script, name, parts) == expected, name
    finally:
        plots.set_language("ru")


def test_switching_back_to_russian_reproduces_the_first_figure(stored_figures):
    script, parts = stored_figures
    first = _png_hash(script, "highlight", parts)
    try:
        plots.set_language("en")
        assert _png_hash(script, "highlight", parts) != first
    finally:
        plots.set_language("ru")
    assert _png_hash(script, "highlight", parts) == first


def test_every_english_figure_is_free_of_cyrillic(stored_figures):
    script, parts = stored_figures
    plots.set_language("en")
    try:
        for name in script.FIGURES:
            figure, _ = script.draw_figure(name, parts)
            try:
                # The renderer supplies the tick labels on the first draw.
                figure.canvas.draw()
                texts = {t.get_text() for t in figure.findobj(Text)}
            finally:
                plt.close(figure)
            assert texts.intersection(plots.ENGLISH.values()), name
            for text in texts:
                assert not any(
                    "CYRILLIC" in unicodedata.name(c, "") for c in text
                ), (name, text)
    finally:
        plots.set_language("ru")


def test_the_script_separates_languages_and_keeps_the_caption(
    tmp_path, monkeypatch, capsys
):
    script = _script()
    monkeypatch.setattr(script, "ROOT", tmp_path)
    monkeypatch.setattr(script, "OUTPUT", tmp_path / "figures")
    args = ["make_q1_figures.py", "--only", "baselines"]

    def render(*options):
        monkeypatch.setattr("sys.argv", [*args, *options])
        script.main()
        return capsys.readouterr().out.splitlines()[1:]

    try:
        english = render("--language", "en")
        russian = render()
    finally:
        plots.set_language("ru")
    assert english == russian
    for directory in (script.OUTPUT, script.OUTPUT / "en"):
        for suffix in ("png", "pdf"):
            assert (directory / f"baselines.{suffix}").stat().st_size > 0
    assert (script.OUTPUT / "baselines.png").read_bytes() != (
        script.OUTPUT / "en" / "baselines.png"
    ).read_bytes()


def test_every_figure_takes_parts_of_the_experiments():
    script = _script()
    parts = script.Parts(ROOT / "results" / "q1")
    needed = {name for _, names in script.FIGURES.values() for name in names}
    tuning = {
        part.config.needs
        for part in parts.declared.values()
        if isinstance(part.config, script.Deferred)
    }
    assert set(parts.declared) == needed | tuning
    assert parts.declared["equations"].runner == "scripts/run_q1_equations.py"
    assert parts.declared["baselines_equations"].runner == (
        "scripts/run_q1_baselines.py --family equations"
    )


def test_a_missing_part_is_an_error_that_names_it(tmp_path):
    parts = _script().Parts(tmp_path)
    with pytest.raises(SystemExit) as missing:
        parts["e1"]
    assert str(missing.value) == (
        f"e1: not saved in {tmp_path}; run scripts/run_q1_experiment.py"
    )


def _quick_e1(directory):
    """The quick part of experiment 1 saved under the name of the full
    one, whose configuration differs: a stale part."""
    quick = ROOT / "results" / "q1" / "quick"
    if not (quick / "e1.json").exists():
        pytest.skip("the quick results are not stored")
    for suffix in (".npz", ".json"):
        shutil.copy(quick / f"e1{suffix}", directory / f"e1{suffix}")


def test_a_stale_part_is_an_error(tmp_path):
    _quick_e1(tmp_path)
    with pytest.raises(SystemExit, match="^e1: .* is stale"):
        _script().Parts(tmp_path)["e1"]


def test_a_damaged_archive_is_an_error(tmp_path):
    _quick_e1(tmp_path)
    with open(tmp_path / "e1.npz", "ab") as archive:
        archive.write(b"\0")
    with pytest.raises(SystemExit, match="^e1: .*not the archive"):
        _script().Parts(tmp_path)["e1"]


@pytest.mark.parametrize("key", ["configuration", "sources"])
def test_the_record_must_describe_the_fingerprinted_part(tmp_path, key):
    part = "lumped/lumped_prior"
    (tmp_path / "lumped").mkdir()
    directory = ROOT / "results/q1"
    shutil.copy(directory / f"{part}.npz", tmp_path / f"{part}.npz")
    record = json.loads((directory / f"{part}.json").read_text())
    if key == "configuration":
        items = record[key]["criteria"]
        items[0], items[1] = items[1], items[0]
    else:
        record[key][next(iter(record[key]))] = "changed"
    (tmp_path / f"{part}.json").write_text(json.dumps(record))
    with pytest.raises(SystemExit, match=f"{part}: {key}"):
        _script().Parts(tmp_path)[part]


def _sindy_paths():
    """Return both stored paths, skipping the test if the part is absent."""
    stem = ROOT / "results/q1/baselines_equations"
    archive, record = stem.with_suffix(".npz"), stem.with_suffix(".json")
    if not (archive.exists() and record.exists()):
        pytest.skip("baselines_equations is not stored")
    return archive, record


def test_sindy_loads_with_every_recorded_package():
    archive, path = _sindy_paths()
    arrays, record, config = _script().Parts(archive.parent)[archive.stem]
    packages = json.loads(path.read_text())["configuration"]["packages"]
    assert config.packages == tuple(map(tuple, packages))
    assert len(arrays["row"]) == record["shapes"]["row"][0]


@pytest.mark.parametrize("field", ["configuration.packages", "versions"])
def test_a_changed_sindy_version_names_the_part_and_field(tmp_path, field):
    archive, path = _sindy_paths()
    shutil.copy(archive, tmp_path)
    record = json.loads(path.read_text())
    if field == "versions":
        record[field]["numpy"] = "changed"
    else:
        record["configuration"]["packages"][-1][1] = "changed"
    (tmp_path / path.name).write_text(json.dumps(record))
    with pytest.raises(SystemExit, match=rf"^baselines_equations: .*{field}"):
        _script().Parts(tmp_path)[archive.stem]


def test_cross_checks_are_optional(tmp_path):
    parts = _script().Parts(tmp_path)
    assert parts["baselines_tables"] is None
    assert parts["baselines_equations_tables"] is None


def test_a_current_part_short_of_rows_is_an_error(tmp_path):
    arrays, record, config = _search_part("known", datasets=3)
    shorter = {name: value[:2] for name, value in arrays.items()}
    save_part(tmp_path, "part", shorter, record, fingerprint(config))
    script = _script()
    parts = script.Parts(tmp_path)
    parts.declared["part"] = script.Part(config)
    with pytest.raises(SystemExit, match="^part: .*one row for each"):
        parts["part"]
