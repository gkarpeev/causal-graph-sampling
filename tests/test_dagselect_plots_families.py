"""The figures of the families draw the numbers of their tables.

As in test_dagselect_plots.py, each figure is built from small parts in
the stored layout and read back from its artists, the markers and lines
by their ``gid``; the numbers read back are compared with the cells that
the tables print for the same parts, and on the stored parts with the
stored tables.
"""

import builtins
import importlib.util
import json
import re
from dataclasses import asdict
from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import pytest  # noqa: E402
from matplotlib.markers import MarkerStyle  # noqa: E402

from dagselect import baselines_equations, plots, plots_families  # noqa: E402
from dagselect.baselines import MEASURES as BASELINE_MEASURES  # noqa: E402
from dagselect.baselines_families import price_curve_baselines  # noqa: E402
from dagselect.experiment import Condition  # noqa: E402
from dagselect.experiment_chambers import (  # noqa: E402
    CELLS,
    EXACT_MEASURES,
    PRICE_CELLS,
    PRICE_FACTORS,
    PriceConfig,
)
from dagselect.experiment_chambers_shift import (  # noqa: E402
    LIKELIHOOD,
    ShiftConfig,
)
from dagselect.experiment_chambers_tables import (  # noqa: E402
    _share,
    _share_distance_cell,
    criterion_curves,
)
from dagselect.experiment_criteria import (  # noqa: E402
    OWN_SHIFT,
    SHARED_SHIFT,
    SHIFTS,
)
from dagselect.experiment_equations import (  # noqa: E402
    EXACT_MEASURES as EQUATIONS_EXACT,
)
from dagselect.experiment_equations import (
    MEASURES as MEASURES_EQUATIONS,
)
from dagselect.experiment_equations import (
    EquationsConfig,
    equations_config,  # noqa: E402
)
from dagselect.experiment_equations import _layout as search_layout  # noqa: E402
from dagselect.experiment_equations_criteria import CriteriaConfig  # noqa: E402
from dagselect.experiment_equations_criteria import (  # noqa: E402
    _layout as criteria_layout,
)
from dagselect.experiment_equations_tables import (  # noqa: E402
    PRICE_ROWS,
    choice_table,
    hit_table,
    kind_groups,
    price_choices,
    price_recovery_table,
)
from dagselect.experiment_lumped_tables import (  # noqa: E402
    exact_tables,
    prior_tables,
    selection_tables,
)
from dagselect.experiment_prices import price_name, prices_config  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
RESULTS = ROOT / "results" / "q1"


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


SCRIPT = _script()


def markers(axis, key):
    """The markers of the series ``key`` as x -> (y, hollow)."""
    found = {}
    for artist in axis.get_lines():
        if artist.get_gid() != key or artist.get_linestyle() != "None":
            continue
        hollow = artist.get_markerfacecolor() == "white"
        for x, y in zip(artist.get_xdata(), artist.get_ydata()):
            found[round(float(x), 9)] = (float(y), hollow)
    return found


def legend_texts(figure):
    return {
        text.get_text() for legend in figure.legends for text in legend.texts
    }


def _first(cell):
    """The number a table cell starts with, without the mark of a chosen
    price."""
    return cell.split()[0].rstrip("*")


def _stored(part):
    """Arrays and record of a stored part, read as they lie: the tests
    check what the stored parts hold, not whether they are current."""
    arrays_path, record_path = (
        RESULTS / f"{part}.npz",
        RESULTS / f"{part}.json",
    )
    if not (arrays_path.exists() and record_path.exists()):
        pytest.skip(f"{part} is not stored")
    with np.load(arrays_path) as stored:
        arrays = {name: stored[name] for name in stored.files}
    arrays.pop("fingerprint")
    return arrays, json.loads(record_path.read_text(encoding="utf-8"))


def _stored_table(name, title):
    path = RESULTS / f"{name}.json"
    if not path.exists():
        pytest.skip(f"{name} is not stored")
    # The tables of the baselines keep their settings beside the tables.
    tables = json.loads(path.read_text(encoding="utf-8"))
    if isinstance(tables, dict):
        tables = tables["tables"]
    (table,) = [item for item in tables if item["title"].startswith(title)]
    return table


# ---------------------------------------------------------------------
# Family IV: the price of an edge on the light tunnel (F11)

CELL = {cell.key: cell for cell in CELLS}
UNIQUE = EXACT_MEASURES.index("unique")
# The literature marks of F11 and the view each is read on, stated apart
# from the code that draws them.
TUNNEL_OFFSETS = {"ges": -0.36, "gies": -0.24, "gnies": -0.12}
TUNNEL_VIEWS = {
    "ges": "regime 0",
    "gies": "known targets",
    "gnies": "regimes, targets withheld",
}


def _baselines_part(cell, digest, failed_row, seed):
    """The literature baselines of the price curve on ``cell`` as a part
    read through its record. GIES at 2×BIC failed on ``failed_row`` with
    an answer stored as right."""
    rng = np.random.default_rng(seed)
    items = price_curve_baselines(())
    count = len(digest)
    measures = np.full((count, len(items), len(BASELINE_MEASURES)), np.nan)
    right = rng.integers(0, 2, (count, len(items))).astype(float)
    for name in ("exact", "class_match"):
        measures[..., BASELINE_MEASURES.index(name)] = right
    measures[..., BASELINE_MEASURES.index("class_hamming")] = rng.integers(
        0, 6, (count, len(items))
    )
    failed = np.zeros((count, len(items)), dtype=bool)
    gies = [
        number
        for number, item in enumerate(items)
        if (item.method, item.view, item.settings)
        == ("gies", "known targets", (("penalty", 2.0),))
    ]
    failed[failed_row, gies] = True
    measures[failed_row, gies, BASELINE_MEASURES.index("exact")] = 1
    measures[failed_row, gies, BASELINE_MEASURES.index("class_match")] = 1
    blank = np.array([str(item) == "" for item in digest])
    failed[blank] = True
    arrays = {
        "index": np.arange(count),
        "digest": digest.astype(object),
        "failed": failed,
        "skipped": np.zeros_like(failed),
        "measures": measures,
    }
    record = {
        "configuration": json.loads(
            json.dumps(
                {
                    "design": {"cell": {"key": cell.key}},
                    "baselines": [asdict(item) for item in items],
                }
            )
        ),
        "sources": [],
    }
    return arrays, record, SCRIPT.recorded_config(record)


def _tunnel_cell(key, count=5, seed=11, blank=False):
    """Parts 4 and 5 and the baselines on one cell, ``count`` subsamples.
    Part 4: "regime ×2, hidden" failed on subsample 0 with an outcome
    stored as right; part 5 repeats it under the shared shift, and its
    own shift failed on subsample 1 at c = 1 with an outcome stored as
    right. With ``blank`` the last subsample could not be drawn: no
    digest, every run failed."""
    cell = CELL[key]
    rng = np.random.default_rng(seed)
    config = PriceConfig(cell=cell, subsamples=count)
    names = [criterion.name for criterion in config.criteria]
    size, width = cell.space.size, len(EXACT_MEASURES)
    digest = np.array([f"{key}{number}" for number in range(count)])
    if blank:
        digest[-1] = ""
    measures = rng.random((count, len(names), width))
    measures[..., UNIQUE] = rng.integers(0, 2, (count, len(names)))
    failed = np.zeros((count, len(names)), dtype=bool)
    regime = names.index("regime ×2, hidden")
    failed[0, regime] = True
    measures[0, regime, UNIQUE] = 1
    if blank:
        failed[-1] = True
        measures[-1] = np.nan
    prices = (
        {
            "index": np.arange(count),
            "digest": digest,
            "failed": failed,
            "measures": measures,
            "first_minimiser": rng.integers(0, 2, (count, len(names), size))
            > 0,
        },
        {"cell": key, "tuning": False, "criteria": names},
        config,
    )
    factors = list(config.factors)
    repeated = [names.index(LIKELIHOOD.at(f).name) for f in factors]
    shared, own = SHIFTS.index(SHARED_SHIFT), SHIFTS.index(OWN_SHIFT)
    shape = (count, len(SHIFTS), len(factors))
    shift_measures = rng.random((*shape, width))
    shift_measures[..., UNIQUE] = rng.integers(0, 2, shape)
    shift_failed = np.zeros(shape, dtype=bool)
    shift_first = rng.integers(0, 2, (*shape, size)) > 0
    shift_measures[:, shared] = measures[:, repeated]
    shift_failed[:, shared] = failed[:, repeated]
    shift_first[:, shared] = prices[0]["first_minimiser"][:, repeated]
    shift_failed[1, own, 0] = True
    shift_measures[1, own, 0, UNIQUE] = 1
    if blank:
        shift_failed[-1] = True
        shift_measures[-1] = np.nan
    shift = (
        {
            "index": np.arange(count),
            "digest": digest,
            "failed": shift_failed,
            "measures": shift_measures,
            "first_minimiser": shift_first,
        },
        {
            "cell": key,
            "shifts": list(SHIFTS),
            "factors": factors,
            "criteria": [LIKELIHOOD.at(f).name for f in factors],
        },
        ShiftConfig(cell=cell, subsamples=count),
    )
    return prices, shift, _baselines_part(cell, digest, 2, seed + 1)


def _tunnel_parts():
    return (*_tunnel_cell("main"), *_tunnel_cell("colours", 6, 12, True))


def _baseline_share(part, method, view, factor):
    """Share of subsamples where ``method`` on ``view`` at ``factor``×BIC
    returned the published graph, a failed run counting as wrong."""
    arrays, record, _ = part
    (column,) = [
        number
        for number, item in enumerate(record["configuration"]["baselines"])
        if (item["method"], item["view"], item["settings"])
        == (method, view, [["penalty", factor]])
    ]
    exact = arrays["measures"][:, column, BASELINE_MEASURES.index("exact")]
    return float(np.mean((exact == 1) & ~arrays["failed"][:, column]))


def test_the_tunnel_figure_draws_the_shares_of_the_tables():
    parts = _tunnel_parts()
    figure, caption = plots_families.chambers_price(*parts)
    panels = [axis for axis in figure.axes if axis.get_visible()]
    assert len(panels) == 2
    for axis, start in zip(panels, (0, 3)):
        prices, shift, baselines = parts[start : start + 3]
        arrays, record, config = prices
        assert axis.get_title(loc="left").startswith(
            plots.LABELS[f"cell {record['cell']}"]
        )
        curves = criterion_curves(*prices)
        for key, likelihood in (
            ("pooled", "pooled"),
            ("regime", "regime, hidden"),
        ):
            drawn = markers(axis, key)
            assert sorted(drawn) == list(PRICE_FACTORS)
            for factor in PRICE_FACTORS:
                value, hollow = drawn[factor]
                assert f"{value:.3f}" == _first(
                    _share(curves[likelihood], factor)
                )
                assert not hollow
        own = shift[1]["shifts"].index(OWN_SHIFT)
        drawn = markers(axis, "regime, own shift")
        for column, factor in enumerate(PRICE_FACTORS):
            cell = _share_distance_cell(shift[0], own, column)
            assert f"{drawn[factor][0]:.3f}" == _first(cell)
        for key in ("pooled", "regime", "regime, own shift"):
            (line,) = [
                line
                for line in axis.lines
                if line.get_gid() == key and line.get_linestyle() != "None"
            ]
            marks = markers(axis, key)
            assert line.get_visible() and line.get_linewidth() > 0
            assert list(line.get_xdata()) == sorted(marks)
            assert line.get_ydata() == pytest.approx(
                [marks[x][0] for x in sorted(marks)]
            )
        for method, view in TUNNEL_VIEWS.items():
            drawn = markers(axis, method)
            beside = 2 ** TUNNEL_OFFSETS[method]
            assert sorted(round(x / beside, 9) for x in drawn) == [1.0, 2.0]
            for x, (value, _) in drawn.items():
                factor = round(x / beside, 9)
                assert value == pytest.approx(
                    _baseline_share(baselines, method, view, factor)
                )
    # The failed runs stored as right are counted as wrong, and named.
    assert caption["failed runs"][:3] == [
        ["main", "regime", 2.0, 1],
        ["main", "regime, own shift", 1.0, 1],
        ["main", "gies", 2.0, 1],
    ]
    assert ["colours", "pooled", 1.0, 1] in caption["failed runs"]
    labels = legend_texts(figure)
    for _, label in plots_families.TUNNEL_LINES:
        assert plots.LABELS[label] in labels
    for _, _, label in plots_families.TUNNEL_BASELINES:
        assert plots.LABELS[label] in labels
    plt.close(figure)


def test_only_a_refused_or_failed_tunnel_run_can_lack_an_answer():
    prices, shift, baselines = _tunnel_cell("main")
    arrays, _, config = baselines
    columns = plots_families.stored_baselines(config)
    column = next(
        i
        for i, item in enumerate(columns)
        if item.name == "GES, all rows, BIC"
    )
    arrays["skipped"][:, column] = True
    arrays["measures"][:, column] = np.nan
    figure, _ = plots_families.chambers_price(prices, shift, baselines)
    assert len(markers(figure.axes[0], "ges")) == 2
    plt.close(figure)

    arrays["skipped"][3, column] = False
    where = (
        f"baselines_chambers_main, class_match, subsample 3, method {column}"
    )
    with pytest.raises(ValueError, match=where):
        plots_families.tunnel_baselines(baselines, prices)


def test_a_refused_subsample_is_left_out_of_the_tunnel_mark():
    prices, shift, baselines = _tunnel_cell("main")
    arrays, _, config = baselines
    columns = plots_families.stored_baselines(config)
    column = next(
        i
        for i, item in enumerate(columns)
        if item.name == "GES, regime 0, BIC"
    )
    arrays["skipped"][0, column] = True
    arrays["measures"][0, column] = np.nan
    figure, _ = plots_families.chambers_price(prices, shift, baselines)
    marks = markers(figure.axes[0], "ges")
    exact = arrays["measures"][1:, column, BASELINE_MEASURES.index("exact")]
    assert marks[min(marks)] == (pytest.approx(exact.mean()), True)
    plt.close(figure)


def test_a_missing_pooled_outcome_cannot_be_a_tunnel_miss():
    parts = SCRIPT.Parts(RESULTS)
    prices = parts["chambers_prices_colours"]
    arrays, _, config = prices
    column = [item.name for item in config.criteria].index("pooled ×1")
    assert arrays["measures"][6, column, UNIQUE] == 1
    arrays["measures"][6, column, UNIQUE] = np.nan
    where = f"chambers_prices_colours, subsample 6, criterion {column}"
    with pytest.raises(ValueError, match=where):
        plots_families.tunnel_lines(prices, parts["chambers_shift_colours"])


@pytest.mark.parametrize("value", [np.inf, -np.inf, 0.5, 2])
def test_family_shares_require_binary_outcomes(value):
    with pytest.raises(ValueError, match="dataset 0"):
        plots_families._counted([value, 0], [False, False])


def test_a_failed_run_stored_as_right_lowers_the_tunnel_share():
    prices, shift, baselines = _tunnel_cell("main")
    figure, _ = plots_families.chambers_price(prices, shift, baselines)
    axis = figure.axes[0]
    names = prices[1]["criteria"]
    regime = names.index("regime ×2, hidden")
    finished = ~prices[0]["failed"][:, regime]
    right = prices[0]["measures"][:, regime, UNIQUE] == 1
    assert markers(axis, "regime")[2.0][0] == pytest.approx(
        np.sum(right & finished) / len(right)
    )
    own = shift[1]["shifts"].index(OWN_SHIFT)
    stored = shift[0]["measures"][:, own, 0, UNIQUE] == 1
    ran = ~shift[0]["failed"][:, own, 0]
    assert markers(axis, "regime, own shift")[1.0][0] == pytest.approx(
        np.sum(stored & ran) / len(stored)
    )
    plt.close(figure)


def test_a_shared_shift_unlike_part_4_is_an_error():
    prices, shift, baselines = _tunnel_cell("main")
    shared = shift[1]["shifts"].index(SHARED_SHIFT)
    shift[0]["measures"][3, shared, 1, UNIQUE] = (
        1 - shift[0]["measures"][3, shared, 1, UNIQUE]
    )
    with pytest.raises(ValueError, match="shared shift"):
        plots_families.chambers_price(prices, shift, baselines)


def test_baselines_on_other_subsamples_are_an_error():
    prices, shift, baselines = _tunnel_cell("main")
    baselines[0]["digest"][4] = "another draw"
    with pytest.raises(ValueError, match="other data"):
        plots_families.chambers_price(prices, shift, baselines)


@pytest.mark.parametrize("key", PRICE_CELLS)
def test_the_shared_shift_is_the_regime_line_on_the_stored_parts(key):
    prices = _stored(f"chambers_prices_{key}")
    shift = _stored(f"chambers_shift_{key}")
    config = PriceConfig(cell=CELL[key])
    curve = criterion_curves(*prices, config)["regime, hidden"]
    shared = shift[1]["shifts"].index(SHARED_SHIFT)
    for column, factor in enumerate(shift[1]["factors"]):
        assert _first(_share(curve, factor)) == _first(
            _share_distance_cell(shift[0], shared, column)
        )


def _stored_tunnel():
    parts = []
    for key in PRICE_CELLS:
        arrays, record = _stored(f"chambers_prices_{key}")
        parts.append((arrays, record, PriceConfig(cell=CELL[key])))
        parts.append(
            (*_stored(f"chambers_shift_{key}"), ShiftConfig(cell=CELL[key]))
        )
        arrays, record = _stored(f"baselines_chambers_{key}")
        parts.append((arrays, record, SCRIPT.recorded_config(record)))
    return parts


def test_the_tunnel_figure_draws_the_stored_tables():
    figure, caption = plots_families.chambers_price(*_stored_tunnel())
    joint = _stored_table(
        "baselines_chambers_tables",
        "family IV, light tunnel, the paper's criteria and the baselines",
    )
    columns = joint["columns"]
    cells = {(row[0], row[1]): row for row in joint["rows"]}
    shifts = _stored_table(
        "chambers_tables",
        "Family IV: the exact minimum of the regime likelihood with the "
        "targets hidden",
    )
    own = {
        row[0]: row[2:]
        for row in shifts["rows"]
        if row[1] == "own: an intercept per regime"
    }
    methods = {
        "ges": "GES, regime 0",
        "gies": "GIES, known targets",
        "gnies": "GnIES, regimes, targets withheld",
    }
    for axis, key in zip(figure.axes, PRICE_CELLS):
        for line, name in (("pooled", "pooled"), ("regime", "regime, hidden")):
            drawn = markers(axis, line)
            for factor in PRICE_FACTORS:
                cell = cells[key, name][columns.index(f"c = {factor:g}")]
                assert f"{drawn[factor][0]:.3f}" == _first(cell)
        drawn = markers(axis, "regime, own shift")
        for column, factor in enumerate(PRICE_FACTORS):
            assert f"{drawn[factor][0]:.3f}" == _first(own[key][column])
        for method, name in methods.items():
            beside = 2 ** TUNNEL_OFFSETS[method]
            for x, (value, _) in markers(axis, method).items():
                factor = round(x / beside, 9)
                cell = cells[key, name][columns.index(f"c = {factor:g}")]
                assert f"{value:.3f}" == _first(cell)
    plt.close(figure)


# ---------------------------------------------------------------------
# The literature baselines on random linear models (F7)

# The rows of F7, the view each algorithm is read on and the roles of its
# two marks, stated apart from the code that draws them.
LITERATURE_VIEWS = {
    "pc": "all rows",
    "ges": "all rows",
    "notears": "all rows",
    "gies": "known targets",
    "igsp": "known targets",
    "ut-igsp": "regimes, targets withheld",
    "gnies": "regimes, targets withheld",
    "gnies-every": "regimes, targets withheld",
}
MAIN = ("default", "default = tuned")
LIGHTER = ("tuned", "declared in advance")


def _settings(method):
    """The baselines of one algorithm on its view of F7, as
    (role, settings): GnIES has one setting, GnIES with every node a
    target a second one fixed in advance."""
    if method == "gnies":
        return [("default = tuned", [["penalty", 1.0]])]
    second = "declared in advance" if method == "gnies-every" else "tuned"
    return [("default", [["penalty", 1.0]]), (second, [["penalty", 2.0]])]


def _literature_part(nodes, conditions, datasets=4, seed=21):
    """A part of the baselines read through its record: every algorithm
    of F7 on its view, PC on regime 0 and NOTEARS on the raw scale, which
    F7 leaves out, and a point of a tuning grid. GIES at its default
    failed on dataset 0 of the first condition with an answer stored as
    right; the algorithms given the targets are refused the conditions
    that hide them."""
    rng = np.random.default_rng(seed)
    items = [
        {
            "name": f"{method}, {view}, {role}",
            "method": method,
            "view": view,
            "settings": settings,
            "role": role,
        }
        for method, view in LITERATURE_VIEWS.items()
        for role, settings in _settings(method)
    ] + [
        {
            "name": "pc on regime 0",
            "method": "pc",
            "view": "regime 0",
            "settings": [["alpha", 0.05]],
            "role": "default",
        },
        {
            "name": "notears on the raw scale",
            "method": "notears",
            "view": "all rows, raw scale",
            "settings": [["l1", 0.1]],
            "role": "default",
        },
        {
            "name": "a grid point of GES",
            "method": "ges",
            "view": "all rows",
            "settings": [["penalty", 4.0]],
            "role": "grid point",
        },
    ]
    rows = datasets * len(conditions)
    condition = np.repeat(np.arange(len(conditions)), datasets)
    exact = rng.integers(0, 2, (rows, len(items))).astype(float)
    hidden = np.array([item["hidden"] for item in conditions])[condition]
    given = np.array([item["view"] == "known targets" for item in items])
    skipped = hidden[:, None] & given[None, :]
    exact[skipped] = np.nan
    failed = np.zeros((rows, len(items)), dtype=bool)
    gies = items.index(
        next(
            item
            for item in items
            if item["role"] == "default" and item["method"] == "gies"
        )
    )
    failed[0, gies] = True
    exact[0, gies] = 1
    measures = np.full((rows, len(items), len(BASELINE_MEASURES)), np.nan)
    measures[..., BASELINE_MEASURES.index("exact")] = exact
    arrays = {
        "condition": condition,
        "index": np.tile(np.arange(datasets), len(conditions)),
        "digest": np.full(rows, "d"),
        "failed": failed,
        "skipped": skipped,
        "measures": measures,
    }
    record = {
        "configuration": json.loads(
            json.dumps({"conditions": conditions, "baselines": items})
        ),
        "sources": [],
    }
    return arrays, record, SCRIPT.recorded_config(record)


def _conditions(nodes, *extra):
    """The noise intervention in every node with the place known and
    hidden, as stored, and ``extra`` conditions between them."""
    base = asdict(Condition(name=f"{nodes} nodes", nodes=nodes))
    return [
        base,
        *({**base, **change} for change in extra),
        {**base, "name": f"{nodes} nodes, hidden targets", "hidden": True},
    ]


# The exact minima of experiment 4 as a table of the baselines prints
# them, per (score, multiple) and condition: known, then hidden.
E4_CELLS = {
    ("pooled", 2.0): ("1.000", "0.250"),
    ("pooled", 1.0): ("0.750", "0.000"),
    ("regime", 2.0): ("0.250", "0.750 [1 failed]"),
    ("regime", 1.0): ("0.500", "0.500"),
}


def _literature_tables(parts):
    """The table "(a) the answer is the true DAG" of each part as the
    tables of the baselines print it: a share counts a failed run as no
    success and names the failures; '—' where the design is refused.
    Beside the algorithms, the exact minima of experiment 4 at the
    declared price, at plain BIC and at a chosen multiple, which F7 does
    not take."""
    tables = []
    for arrays, record, _ in parts:
        conditions = record["configuration"]["conditions"]
        exact = arrays["measures"][..., BASELINE_MEASURES.index("exact")]
        rows = []
        for column, item in enumerate(record["configuration"]["baselines"]):
            cells = []
            for number in range(len(conditions)):
                at = arrays["condition"] == number
                if arrays["skipped"][at, column].all():
                    cells.append("—")
                    continue
                failed = arrays["failed"][at, column]
                value = np.where(failed, 0, exact[at, column]).mean()
                text = f"{value:.3f}"
                cells.append(
                    f"{text} [{failed.sum()} failed]" if failed.any() else text
                )
            rows.append([item["name"], *cells])
        hidden = [item["hidden"] for item in conditions]
        for (score, multiple), (known, unknown) in E4_CELLS.items():
            rows.append(
                [
                    f"E4 {score} ×{multiple:g} (as declared), exact minimum: "
                    "the truth is its only minimiser",
                    *(unknown if place else known for place in hidden),
                ]
            )
        for score in ("pooled", "regime"):
            rows.append(
                [
                    f"E4 {score} ×c* (c* chosen), exact minimum",
                    *("0.000" for _ in hidden),
                ]
            )
        tables.append(
            {
                "title": f"part: {plots_families.EXACT_TITLE}",
                "columns": ["method", *(item["name"] for item in conditions)],
                "rows": rows,
            }
        )
    return {"tables": tables}


def _literature_parts():
    first = _literature_part(
        5,
        _conditions(
            5,
            {"name": "do", "kind": "do"},
            {"name": "rows", "observational": 100},
        ),
    )
    second = _literature_part(8, _conditions(8), seed=22)
    return [first, second]


def _price_parts(parts):
    """Four datasets per condition, with the counts behind E4_CELLS."""
    prices = []
    for _, _, config in parts:
        known = [Condition(**c) for c in config.conditions if not c["hidden"]]
        price = prices_config(11, known, 4, multipliers=(1.0, 2.0))
        names = [c.name for c in price.criteria]
        count = 4 * len(price.conditions)
        arrays = {
            "condition": np.repeat(np.arange(len(price.conditions)), 4),
            "index": np.tile(np.arange(4), len(price.conditions)),
            "digest": np.full(count, "d"),
            "among": np.zeros((count, len(names))),
            "minimisers": np.ones((count, len(names))),
            "failed": np.zeros((count, len(names)), dtype=bool),
            "skipped": np.zeros((count, len(names)), dtype=bool),
        }
        for i, condition in enumerate(price.conditions):
            successes = (1, 0, 3, 2) if condition.hidden else (4, 3, 1, 2)
            for pair, number in zip(E4_CELLS, successes):
                column = names.index(price_name(*pair))
                arrays["among"][4 * i : 4 * i + number, column] = 1
            if condition.hidden:
                arrays["failed"][4 * i + 3, names.index("regime ×2")] = True
        prices.append((arrays, {}, price))
    return prices


def _point(axis, gid):
    """(x, y) of the one marker and (low, high) of the whisker of
    ``gid``."""
    (marker,) = [
        line
        for line in axis.get_lines()
        if line.get_gid() == gid and line.get_linestyle() == "None"
    ]
    (whisker,) = [item for item in axis.collections if item.get_gid() == gid]
    assert np.all(whisker.get_linewidths() > 0)
    (low, y), (high, _) = whisker.get_segments()[0]
    return (
        float(marker.get_xdata()[0]),
        float(marker.get_ydata()[0]),
        (low, high),
        y,
    )


def _check_literature(figure, caption, parts, tables):
    """Every mark and whisker of F7 against the printed tables: the
    algorithms by the names of their settings at the condition with the
    place known, the criteria by the rows of experiment 4, the pooled
    score with the place known and the regime score with it hidden."""
    figure.canvas.draw()
    labels = [text.get_text() for text in figure.axes[0].get_yticklabels()]
    proposed = [
        plots.LABELS["pooled, place known"],
        plots.LABELS["regime, place hidden"],
    ]
    assert labels[:2] == proposed
    by_table = []
    for arrays, record, _ in parts:
        conditions = record["configuration"]["conditions"]
        names = [item["name"] for item in conditions]
        (table,) = [
            item
            for item in tables["tables"]
            if item["columns"] == ["method", *names]
            and item["title"].endswith(plots_families.EXACT_TITLE)
        ]
        by_table.append(
            ({row[0]: row[1:] for row in table["rows"]}, conditions)
        )
    means = {}
    for method, view in LITERATURE_VIEWS.items():
        found = []
        for (rows, _), (arrays, record, _) in zip(by_table, parts):
            (item,) = [
                item
                for item in record["configuration"]["baselines"]
                if (item["method"], item["view"]) == (method, view)
                and item["role"] in MAIN
            ]
            found.append(float(rows[item["name"]][0].split()[0]))
        means[method, view] = np.mean(found)
    expected = sorted(LITERATURE_VIEWS.items(), key=lambda row: -means[row])
    assert labels[2:] == [
        plots.LABELS[f"{method}, {view}"] for method, view in expected
    ]
    for axis, (rows, conditions), (arrays, record, _) in zip(
        figure.axes, by_table, parts
    ):
        hidden = next(
            number
            for number, item in enumerate(conditions)
            if item["hidden"] and item["kind"] == "noise"
        )
        counts = np.bincount(arrays["condition"], minlength=len(conditions))
        marks = []
        for method, view in LITERATURE_VIEWS.items():
            for roles, gid in (
                (MAIN, method),
                (LIGHTER, f"{method}, lighter"),
            ):
                chosen = [
                    item
                    for item in record["configuration"]["baselines"]
                    if (item["method"], item["view"]) == (method, view)
                    and item["role"] in roles
                ]
                row = labels.index(plots.LABELS[f"{method}, {view}"])
                marks.append(
                    (
                        gid,
                        row,
                        chosen and rows[chosen[0]["name"]][0],
                        counts[0],
                    )
                )
        for score, column in (("pooled", 0), ("regime", hidden)):
            row = [0, 1][score == "regime"]
            for multiple, gid in ((2.0, score), (1.0, f"{score}, lighter")):
                (label,) = [
                    label
                    for label in rows
                    if label.startswith(f"E4 {score} ×{multiple:g} (")
                ]
                marks.append((gid, row, rows[label][column], counts[column]))
        for gid, row, cell, runs in marks:
            drawn = [
                line for line in axis.get_lines() if line.get_gid() == gid
            ]
            if not cell:
                assert not drawn
                continue
            x, y, whisker, level = _point(axis, gid)
            offset = plots_families.SLOTS[gid.endswith("lighter")]
            assert y == level == pytest.approx(row + offset)
            assert f"{x:.3f}" == cell.split()[0]
            successes = round(float(cell.split()[0]) * runs)
            assert whisker == pytest.approx(closed_wilson(successes, runs))


Z = 1.959963984540054


def closed_wilson(successes, runs):
    share = successes / runs
    centre = share + Z**2 / (2 * runs)
    half = Z * np.sqrt(share * (1 - share) / runs + Z**2 / (4 * runs**2))
    return (
        (centre - half) / (1 + Z**2 / runs),
        (centre + half) / (1 + Z**2 / runs),
    )


def test_the_literature_figure_draws_the_shares_of_the_tables():
    parts = _literature_parts()
    tables = _literature_tables(parts)
    figure, caption = plots_families.baselines(
        *parts, *_price_parts(parts), tables
    )
    _check_literature(figure, caption, parts, tables)
    assert caption["failed runs"] == [
        [5, "E4 regime ×2", 1],
        [5, "gies, known targets, default", 1],
        [8, "E4 regime ×2", 1],
        [8, "gies, known targets, default", 1],
    ]
    assert caption["one setting"] == [
        [5, plots.LABELS["gnies, regimes, targets withheld"]],
        [8, plots.LABELS["gnies, regimes, targets withheld"]],
    ]
    assert caption["datasets"] == [
        [5, "5 nodes", 4, "5 nodes, hidden targets", 4],
        [8, "8 nodes", 4, "8 nodes, hidden targets", 4],
    ]
    texts = legend_texts(figure)
    for key in ("literature", "pooled, place known", "regime, place hidden"):
        for slot in ("main", "second"):
            assert plots.LABELS[f"{key} {slot}"] in texts
    plt.close(figure)


def test_a_failed_run_stored_as_right_is_no_success_in_the_literature():
    parts = _literature_parts()
    figure, _ = plots_families.baselines(
        *parts, *_price_parts(parts), _literature_tables(parts)
    )
    arrays, record, _ = parts[0]
    column = [
        item["name"] for item in record["configuration"]["baselines"]
    ].index("gies, known targets, default")
    known = arrays["condition"] == 0
    exact = arrays["measures"][known, column, BASELINE_MEASURES.index("exact")]
    finished = ~arrays["failed"][known, column]
    x, *_ = _point(figure.axes[0], "gies")
    assert x == pytest.approx(np.sum((exact == 1) & finished) / known.sum())
    plt.close(figure)


def test_tables_that_print_other_shares_than_their_parts_are_an_error():
    parts = _literature_parts()
    tables = _literature_tables(parts)
    for row in tables["tables"][1]["rows"]:
        if row[0] == "ut-igsp, regimes, targets withheld, tuned":
            row[1] = "0.999"
    with pytest.raises(ValueError, match="rebuild the tables"):
        plots_families.baselines(*parts, *_price_parts(parts), tables)


def test_each_proposed_mark_counts_datasets_failures_and_refusals():
    parts = _literature_parts()
    prices = _price_parts(parts)
    arrays, _, config = prices[1]
    names = [item.name for item in config.criteria]
    pooled = names.index("pooled ×1")
    regime = names.index("regime ×2")
    # One missing dataset in both parts, a refusal at plain BIC with
    # known targets and two at the doubled price with hidden targets.
    parts[1][0]["digest"][0] = arrays["digest"][0] = ""
    arrays["failed"][0] = True
    arrays["skipped"][1, pooled] = True
    arrays["failed"][2, pooled] = True
    arrays["skipped"][4:6, regime] = True
    figure, caption = plots_families.baselines(*parts, *prices)
    assert [
        row for row in caption["datasets per criterion"] if row[0] == 8
    ] == [
        [8, "E4 pooled ×2", 3],
        [8, "E4 pooled ×1", 2],
        [8, "E4 regime ×2", 2],
        [8, "E4 regime ×1", 4],
    ]
    assert caption["refused runs"] == [
        [8, "E4 pooled ×1", 1],
        [8, "E4 regime ×2", 2],
    ]
    assert [8, "E4 pooled ×1", 1] in caption["failed runs"]
    assert [8, "E4 regime ×2", 1] in caption["failed runs"]
    plt.close(figure)


def test_a_reduced_denominator_sets_the_interval_of_the_criterion():
    parts = _literature_parts()
    prices = _price_parts(parts)
    arrays, _, config = prices[0]
    column = [c.name for c in config.criteria].index("pooled ×2")
    arrays["among"][1, column] = 0
    arrays["skipped"][2:4, column] = True
    tables = _literature_tables(parts)
    row = next(
        row
        for row in tables["tables"][0]["rows"]
        if row[0].startswith("E4 pooled ×2 (")
    )
    row[1] = "0.500 [2]"
    figure, _ = plots_families.baselines(*parts, *prices, tables)
    x, _, whisker, _ = _point(figure.axes[0], "pooled")
    assert x == 0.5
    assert whisker == pytest.approx(closed_wilson(1, 2))
    plt.close(figure)
    row[1] = "0.500"
    with pytest.raises(ValueError, match="E4 pooled"):
        plots_families.proposed_shares(parts[0], prices[0], tables)
    assert plots_families.proposed_shares(parts[0], prices[0])["pooled", 2][
        :3
    ] == (0.5, 1, 2)


@pytest.mark.parametrize("lead", ["pc,", "E4 regime ×2", "E4 pooled ×1"])
def test_hidden_cells_are_checked_even_when_the_mark_uses_known_targets(lead):
    parts = _literature_parts()
    tables = _literature_tables(parts)
    row = next(
        row for row in tables["tables"][0]["rows"] if row[0].startswith(lead)
    )
    row[-1] = "0.999 [3 failed]"
    with pytest.raises(ValueError, match="rebuild the tables"):
        plots_families.proposed_shares(
            parts[0], _price_parts(parts)[0], tables
        )


def test_an_ambiguous_label_or_a_different_dataset_prevents_pairing():
    parts = _literature_parts()
    prices = _price_parts(parts)
    tables = _literature_tables(parts)
    rows = tables["tables"][0]["rows"]
    rows.append(rows[0])
    with pytest.raises(ValueError, match="duplicate row"):
        plots_families.proposed_shares(parts[0], prices[0], tables)
    prices[0][0]["digest"][1] = "x"
    with pytest.raises(ValueError, match="digest"):
        plots_families.proposed_shares(parts[0], prices[0])


def test_the_literature_figure_draws_the_stored_tables():
    parts = []
    for part in ("baselines_e1", "baselines_e3_n8", "baselines_e3_n10"):
        arrays, record = _stored(part)
        parts.append((arrays, record, SCRIPT.recorded_config(record)))
    path = RESULTS / "baselines_tables.json"
    if not path.exists():
        pytest.skip("the tables of the baselines are not stored")
    tables = json.loads(path.read_text(encoding="utf-8"))
    stored = SCRIPT.Parts(RESULTS)
    prices = [stored[f"e4_n{nodes}"] for nodes in (5, 8, 10)]
    figure, caption = plots_families.baselines(*parts, *prices, tables)
    _check_literature(figure, caption, parts, tables)
    plt.close(figure)


# ---------------------------------------------------------------------
# Family I: the physical equations (F12)

# The rows of SINDy in its table, stated apart from the code: pysindy's
# defaults and the setting tuned on the other models, on the columns as
# they are.
SINDY_LABELS = {
    "sindy tuned": "STLSQ tuned, the model left out, columns as they are",
    "sindy default": (
        "STLSQ default (threshold 0.1, α 0.05), columns as they are"
    ),
}


def _equations_parts():
    """The stored parts of family I with the configuration of the search
    part, and the stored table of SINDy; the arrays are fresh copies, so
    a test may change them."""
    criteria = (*_stored("equations_criteria"), CriteriaConfig())
    arrays, record = _stored("equations")
    config = equations_config(
        per_stratum=record["configuration"]["per_stratum"]
    )
    path = RESULTS / "baselines_equations_tables.json"
    if not path.exists():
        pytest.skip("the tables of SINDy are not stored")
    tables = json.loads(path.read_text(encoding="utf-8"))
    baseline = (
        *_stored("baselines_equations"),
        baselines_equations.SindyConfig(),
    )
    return criteria, (arrays, record, config), baseline, tables


def _single(axis, gid):
    """(x, y, hollow) of the one marker of ``gid``."""
    (line,) = [
        line
        for line in axis.get_lines()
        if line.get_gid() == gid and line.get_linestyle() == "None"
    ]
    return (
        float(line.get_xdata()[0]),
        float(line.get_ydata()[0]),
        line.get_markerfacecolor() == "white",
    )


def _row_numbers(axis):
    axis.figure.canvas.draw()
    return [text.get_text() for text in axis.get_yticklabels()]


def _check_equations(figure, criteria, search, tables):
    left, right = figure.axes
    arrays, record, _ = criteria
    table = price_recovery_table(arrays, *price_choices(arrays, record)[:2])
    groups = [header.split(" (")[0] for header in table.columns[1:]]
    labels = _row_numbers(left)
    for name, *cells in table.rows:
        row = labels.index(plots.LABELS[name])
        for group, cell in zip(groups, cells):
            x, y, hollow = _single(left, f"{name} | {group}")
            assert hollow == (group != "all")
            assert f"{x:.3f}" == _first(cell)
            # Every sample at the row, the kinds above and below it.
            if group == "all":
                assert y == row
            else:
                assert 0 < abs(y - row) < 0.5
    (sindy,) = [
        item
        for item in tables["tables"]
        if item["title"].endswith(
            "(i) the graph is the true graph (share of samples)"
        )
    ]
    printed = {row[0]: row[1:] for row in sindy["rows"]}
    for key, label in SINDY_LABELS.items():
        row = labels.index(plots.LABELS[key])
        for header, cell in zip(sindy["columns"][1:], printed[label]):
            group = header.split(" (")[0]
            x, y, hollow = _single(left, f"{key} | {group}")
            assert hollow == (group != "all")
            assert (y == row) == (group == "all")
            assert f"{x:.3f}" == _first(cell)
    arrays, _, config = search
    build = [item.of_build for item in config.criteria].index(True)
    groups = kind_groups(arrays)
    hits = hit_table(arrays, config, build, groups, "")
    chosen = choice_table(arrays, config, build, groups, "exact", "")
    labels = _row_numbers(right)
    annotations = {text.get_gid(): text.get_text() for text in right.texts}
    for (method, *hit), (_, *choice) in zip(hits.rows, chosen.rows[1:]):
        row = labels.index(plots.LABELS[method])
        for cell, part, hollow in (
            (hit[-1], "hit", True),
            (choice[-1], "chosen", False),
        ):
            x, y, drawn = _single(right, f"{method} | {part}")
            assert (f"{x:.3f}", y, drawn) == (_first(cell), row, hollow)
        counted = re.search(r"\[(\d+)\]", hit[-1])
        written = annotations.get(f"{method} | samples")
        if counted:
            assert written == plots.LABELS["samples n"].format(
                counted.group(1)
            )
        else:
            assert written is None
    (line,) = [item for item in right.get_lines() if item.get_gid() == "exact"]
    assert f"{line.get_xdata()[0]:.3f}" == chosen.rows[0][-1]


def test_an_infinite_equations_reference_is_an_error():
    arrays, record = _stored("equations")
    config = equations_config(
        per_stratum=record["configuration"]["per_stratum"]
    )
    column = [item.of_build for item in config.criteria].index(True)
    arrays["exact"][0, column, EQUATIONS_EXACT.index("unique")] = np.inf
    where = f"equations, criterion {column}, reference, sample 0"
    with pytest.raises(ValueError, match=where):
        plots_families.search_shares((arrays, record, config))


def test_the_equations_figure_draws_the_shares_of_the_tables():
    criteria, search, baseline, tables = _equations_parts()
    figure, caption = plots_families.equations(
        criteria, search, baseline, tables
    )
    _check_equations(figure, criteria, search, tables)
    assert caption["search criterion"] == "stability term"
    assert {row[0] for row in caption["fewer samples"]} == {
        "population MH",
        "GA crossover",
        "GA diffusion, no effect tests",
    }
    assert "not comparable" in caption
    texts = legend_texts(figure)
    assert plots.LABELS["evaluated minimum"] in texts
    assert plots.LABELS["chose truth"] in texts
    plt.close(figure)


def test_failed_runs_stored_as_right_are_no_success_in_the_equations():
    criteria, search, baseline, tables = _equations_parts()
    arrays, record, _ = criteria
    column = record["criteria"].index("stability term")
    recovered = (
        np.all(arrays["minimiser"][:, column] == arrays["truth"], axis=1)
        & (arrays["minimisers"][:, column] == 1)
        & ~arrays["failed"][:, column]
        & ~arrays["sample_failed"]
    )
    first = np.flatnonzero(recovered)[0]
    arrays["failed"][first, column] = True
    search_arrays, _, config = search
    build = [item.of_build for item in config.criteria].index(True)
    exact = search_arrays["measures"][..., MEASURES_EQUATIONS.index("exact")]
    ran = (
        ~search_arrays["skipped"][:, build, 0]
        & ~search_arrays["failed"][:, build, 0]
    )
    chosen = np.flatnonzero(ran & (exact[:, build, 0] == 1))[0]
    search_arrays["failed"][chosen, build, 0] = True
    figure, caption = plots_families.equations(criteria, search, baseline)
    _check_equations(figure, criteria, search, tables)
    x, _, _ = _single(figure.axes[0], "stability term | all")
    rebuilt = ~arrays["sample_failed"]
    assert x == pytest.approx((recovered.sum() - 1) / rebuilt.sum())
    assert ["stability term", "all", 1] in caption["failed runs"]
    assert ["MH uniform", "search", 1] in caption["failed runs"]
    plt.close(figure)


def _small_collection():
    """Return four samples with empty answers, correct on synthetic data."""

    def samples(layout):
        arrays = {key: np.stack([value] * 4) for key, value in layout.items()}
        arrays["row"] = np.arange(4)
        arrays["model"] = np.array(["a", "a", "b", "b"])
        arrays["kind"] = np.array(["synthetic", "synthetic", "lab", "lab"])
        arrays["rows_digest"] = np.array(list("abcd"))
        arrays["available"][:, 0] = True
        arrays["truth"][2:, 0] = True
        return arrays

    criteria = CriteriaConfig()
    stored = samples(criteria_layout(criteria))
    stored["minimisers"][:] = 1
    stored["profile"][:] = np.inf
    stored["profile"][:, :2] = [0, 1]
    stored["profile_second"][:] = np.inf
    stored["profile_graph"][:, 1, 0] = True
    config = baselines_equations.SindyConfig()
    arrays = samples(baselines_equations._layout(config))
    search = EquationsConfig()
    runs = samples(search_layout(search))
    runs["budget"][:] = 2
    runs["exact"][:] = 1
    runs["measures"][:] = 1
    return (stored, {}, criteria), (runs, {}, search), (arrays, {}, config)


def _paired_table(synthetic, cells):
    """Return the paired table with both lab samples retained."""
    labels = [f"criterion {name}" for name in PRICE_ROWS[:-1]]
    table = {
        "title": plots_families.SINDY_TITLE,
        "columns": [
            "method",
            f"synthetic ({synthetic})",
            "lab (2)",
            f"all ({synthetic + 2})",
        ],
        "rows": [
            [label, *cells] for label in [*labels, *SINDY_LABELS.values()]
        ],
    }
    return {"tables": [table]}


@pytest.mark.parametrize("failed", ["SINDy", "criteria"])
def test_equations_rows_use_the_samples_rebuilt_for_each_table(failed):
    criteria, search, baseline = _small_collection()
    lost = baseline[0] if failed == "SINDy" else criteria[0]
    lost["sample_failed"][0] = True
    lost["failed"][0] = True
    lost["rows_digest"][0] = ""
    if failed == "criteria":
        lost["profile_failed"][0] = True

    arrays, record, config = baseline
    reverse = {key: values[::-1] for key, values in arrays.items()}
    # The comparison in the SINDy table always has one success in three.
    tables = _paired_table(1, ["1.000", "0.000", "0.333"])
    figure, caption = plots_families.equations(
        criteria, search, (reverse, record, config), tables
    )
    count = 4 if failed == "SINDy" else 3
    assert dict(caption["criteria samples"]) == {
        "all": count,
        "synthetic": count - 2,
        "lab": 2,
    }
    assert dict(caption["SINDy samples"]) == {
        "all": 3,
        "synthetic": 1,
        "lab": 2,
    }
    for key in (*PRICE_ROWS, *SINDY_LABELS):
        total = count if key in PRICE_ROWS else 3
        x, _, _ = _single(figure.axes[0], f"{key} | all")
        assert x == pytest.approx((total - 2) / total)
        assert _single(figure.axes[0], f"{key} | synthetic")[0] == 1
        assert _single(figure.axes[0], f"{key} | lab")[0] == 0
    plt.close(figure)


def test_a_kind_without_paired_samples_has_no_sindy_share():
    criteria, _, baseline = _small_collection()
    # Each part loses a different synthetic sample. The criteria table
    # still has one such sample, while the paired table has none.
    for row, part in enumerate((criteria, baseline)):
        part[0]["sample_failed"][row] = True
        part[0]["failed"][row] = True
        part[0]["rows_digest"][row] = ""
    criteria[0]["profile_failed"][0] = True
    tables = _paired_table(0, ["n/a", "0.000", "0.000"])
    found = plots_families.collection_shares(criteria, baseline, tables)
    for name in PRICE_ROWS:
        assert found[name]["synthetic"] == (1, 1, 1, 0)
    for name in SINDY_LABELS:
        share, successes, total, failures = found[name]["synthetic"]
        assert np.isnan(share)
        assert (successes, total, failures) == (0, 0, 0)


def test_sindy_counts_the_paired_samples_without_a_table():
    criteria, _, baseline, _ = _equations_parts()
    arrays, record, config = baseline
    reversed_rows = {name: values[::-1] for name, values in arrays.items()}
    shares = plots_families.collection_shares(
        criteria, (reversed_rows, record, config)
    )
    stored, description, _ = criteria
    rebuilt, choices, _ = price_choices(stored, description)
    table = price_recovery_table(stored, rebuilt, choices)
    for name, *cells in table.rows:
        for group, cell in zip(("synthetic", "lab", "all"), cells):
            assert f"{shares[name][group][0]:.3f}" == _first(cell)
    for key, counts in (
        ("sindy tuned", (1688, 1366, 3054)),
        ("sindy default", (661, 600, 1261)),
    ):
        for group, count in zip(("synthetic", "lab", "all"), counts):
            value, successes, total, failures = shares[key][group]
            assert (successes, failures) == (count, 0)
            assert value == pytest.approx(count / total)
    arrays["rows_digest"][0] = "different"
    with pytest.raises(ValueError, match="row"):
        plots_families.collection_shares(criteria, baseline)


def test_a_sindy_cell_with_the_wrong_failure_count_is_an_error():
    criteria, _, baseline, tables = _equations_parts()
    for item in tables["tables"]:
        for row in item["rows"]:
            if row[0] == SINDY_LABELS["sindy default"]:
                row[-1] = "0.900 [20 failed]"
    with pytest.raises(ValueError, match="STLSQ default"):
        plots_families.collection_shares(criteria, baseline, tables)


def test_a_table_of_sindy_unlike_the_collection_is_an_error():
    criteria, search, baseline, tables = _equations_parts()
    for item in tables["tables"]:
        for row in item["rows"]:
            if row[0] == "criterion stability term":
                row[3] = "0.123"
    with pytest.raises(ValueError, match="rebuild the tables"):
        plots_families.equations(criteria, search, baseline, tables)


# ---------------------------------------------------------------------
# Family II: the lumped chains (F9)

# The criteria of the two figures, stated apart from the code.
SELECTION_SERIES = (
    "pooled + γ=ln(m)/2",
    "pooled, variance by regime + γ=ln(m)/2",
    "pooled + W λ=1",
    "pooled, variance by regime + W λ=1",
)
PRIOR_CRITERIA = (
    "pooled",
    "pooled, variance by regime",
    "pooled, variance by regime + γ=ln(m)/2",
)


def _lumped(part):
    return SCRIPT.Parts(RESULTS)[f"lumped/{part}"]


def test_lumped_columns_follow_the_configured_order():
    prior = _lumped("lumped_prior")
    config = prior[1]["configuration"]
    for field in ("criteria", "conditions"):
        items = config[field]
        items[0], items[1] = items[1], items[0]
    before, after, _ = plots_families.prior_shares(prior)[1, "pooled", "D"]
    assert (before[0], after[0]) == (0.62, 0.98)


def test_tunnel_columns_follow_the_configured_order():
    prices, shift, _ = _tunnel_cell("colours")
    expected = plots_families.tunnel_lines(prices, shift)
    prices[1]["criteria"].reverse()
    shift[1]["shifts"].reverse()
    assert plots_families.tunnel_lines(prices, shift) == expected


def _runs(cell, total):
    """The systems behind a share: [n] when the cell names fewer."""
    counted = re.search(r"\[(\d+)\]", cell)
    return int(counted.group(1)) if counted else total


def _marks_by_x(axis, gid):
    """x -> (y, hollow, (low, high)) of the marks and whiskers of ``gid``."""
    whiskers = {}
    for item in axis.collections:
        if item.get_gid() == gid:
            assert np.all(item.get_linewidths() > 0)
            for (x, low), (_, high) in item.get_segments():
                whiskers[round(x, 9)] = (low, high)
    found = {}
    for line in axis.get_lines():
        if line.get_gid() != gid or line.get_linestyle() != "None":
            continue
        hollow = line.get_markerfacecolor() == "white"
        for x, y in zip(line.get_xdata(), line.get_ydata()):
            found[round(float(x), 9)] = (
                float(y),
                hollow,
                whiskers[round(x, 9)],
            )
    return found


def _check_selection(figure, exact, criteria):
    cells = {}
    (one,) = [
        table
        for table in exact_tables(*exact[:2])
        if table.title.endswith("truth is the unique minimiser")
    ]
    for name, *row in one.rows:
        for column, cell in zip(one.columns[1:], row):
            letter, mask = column.split(", ")
            if mask == "layered":
                cells[1, name, letter] = (
                    "exact",
                    cell,
                    len(exact[0]["index"]),
                )
    bodies = criteria[0]["index"] // 1000 + 1
    for table in selection_tables(*criteria[:2]):
        found = re.match(
            r"(\d+) bodies, mask layered: the selected", table.title
        )
        if found:
            count = int(found.group(1))
            for name, letter, outcome, cell, *_ in table.rows:
                cells[count, name, letter] = (
                    outcome,
                    cell,
                    int((bodies == count).sum()),
                )
    for axis, count in zip(figure.axes, (1, 2, 3)):
        letters = [text.get_text() for text in axis.get_xticklabels()]
        for name in SELECTION_SERIES:
            drawn = _marks_by_x(axis, name)
            assert len(drawn) == len(letters)
            for (x, (y, hollow, whisker)), letter in zip(
                sorted(drawn.items()), letters
            ):
                assert abs(x - letters.index(letter)) < 0.5
                outcome, cell, total = cells[count, name, letter]
                assert f"{y:.3f}" == _first(cell)
                assert hollow == (outcome == "search")
                runs = _runs(cell, total)
                assert whisker == pytest.approx(
                    closed_wilson(round(y * runs), runs)
                )


def test_the_selection_figure_draws_the_shares_of_the_tables():
    exact, criteria = _lumped("lumped_exact"), _lumped("lumped_criteria")
    figure, caption = plots_families.lumped_selection(exact, criteria)
    figure.canvas.draw()
    _check_selection(figure, exact, criteria)
    assert {(count, name) for count, name, _ in caption["search outcome"]} == {
        (3, "pooled + W λ=1"),
        (3, "pooled, variance by regime + W λ=1"),
    }
    assert plots.LABELS["search outcome"] in legend_texts(figure)
    plt.close(figure)


def test_failed_runs_and_ties_are_no_success_in_the_chains():
    exact, criteria = _lumped("lumped_exact"), _lumped("lumped_criteria")
    names = [item["name"] for item in exact[1]["configuration"]["criteria"]]
    column = names.index("pooled + γ=ln(m)/2")
    arrays = exact[0]
    right = (arrays["among"][:, column, 0, 0] == 1) & (
        arrays["minimisers"][:, column, 0, 0] == 1
    )
    arrays["failed"][np.flatnonzero(right)[0], column, 0, 0] = True
    # The truth tied with another minimiser is no recovery either.
    regime = names.index("pooled, variance by regime + γ=ln(m)/2")
    tied = np.flatnonzero(arrays["among"][:, regime, 2, 0] == 1)[0]
    arrays["minimisers"][tied, regime, 2, 0] = 2
    arrays = criteria[0]
    first = np.flatnonzero(arrays["minimum_unique"][:, column, 1, 0] == 1)[0]
    arrays["minimum_failed"][first, column, 1, 0] = True
    figure, caption = plots_families.lumped_selection(exact, criteria)
    figure.canvas.draw()
    _check_selection(figure, exact, criteria)
    count = int(arrays["index"][first] // 1000 + 1)
    assert caption["failed runs"] == [
        [1, "pooled + γ=ln(m)/2", "A", 1],
        [count, "pooled + γ=ln(m)/2", "B", 1],
    ]
    plt.close(figure)


def _check_prior(figure, prior):
    (table,) = [
        table
        for table in prior_tables(*prior[:2])
        if table.title.startswith("Prior from the collection, mask all")
    ]
    bodies = prior[0]["index"] // 1000 + 1
    figure.canvas.draw()
    for count, name, outcome, *cells in table.rows:
        if name not in PRIOR_CRITERIA:
            continue
        for axis, cell in zip(figure.axes, cells):
            ends = []
            for slot, text in enumerate(cell.split(" -> ")):
                gid = f"{count} | {name} | {'with' if slot else 'without'}"
                x, y, hollow = _single(axis, gid)
                (whisker,) = [
                    i for i in axis.collections if i.get_gid() == gid
                ]
                assert np.all(whisker.get_linewidths() > 0)
                (low, _), (high, _) = whisker.get_segments()[0]
                assert f"{x:.3f}" == _first(text)
                assert hollow == (outcome == "search")
                runs = _runs(text, int((bodies == int(count)).sum()))
                assert (low, high) == pytest.approx(
                    closed_wilson(round(x * runs), runs)
                )
                ends.append(y)
            # Without the prior above, with it below.
            assert ends[0] < ends[1]


def test_the_prior_figure_draws_the_shares_of_the_table():
    prior = _lumped("lumped_prior")
    figure, caption = plots_families.lumped_prior(prior)
    _check_prior(figure, prior)
    assert caption["fewer systems"] == []
    assert [row[0] for row in caption["search outcome"]] == [3, 3, 3]
    plt.close(figure)


def test_a_reduced_set_of_systems_is_counted_for_selection_and_prior():
    exact, criteria = _lumped("lumped_exact"), _lumped("lumped_criteria")
    name = "pooled + γ=ln(m)/2"
    column = [item.name for item in exact[2].criteria].index(name)
    exact[0]["skipped"][0, column, 3] = True
    figure, caption = plots_families.lumped_selection(exact, criteria)
    assert [1, 100] in caption["systems"]
    assert [1, name, "D", 99] in caption["fewer systems"]
    plt.close(figure)
    prior = _lumped("lumped_prior")
    column = [item.name for item in prior[2].criteria].index("pooled")
    prior[0]["skipped"][0, column, 3, 0] = True
    figure, caption = plots_families.lumped_prior(prior)
    assert [1, 100] in caption["systems"]
    assert caption["fewer systems"] == [[1, "pooled", "D", 99]]
    assert ["D", 1, "pooled", 61 / 99, 97 / 99] in caption["shares"]
    plt.close(figure)


def test_a_failed_run_with_the_prior_stored_as_right_is_no_success():
    prior = _lumped("lumped_prior")
    arrays = prior[0]
    names = [item["name"] for item in prior[1]["configuration"]["criteria"]]
    column = names.index("pooled")
    first = np.flatnonzero(arrays["exact"][:, column, 2, 1] == 1)[0]
    arrays["failed"][first, column, 2, 1] = True
    figure, caption = plots_families.lumped_prior(prior)
    _check_prior(figure, prior)
    count = int(arrays["index"][first] // 1000 + 1)
    assert caption["failed runs"] == [["C", count, "pooled", 1, 1]]
    plt.close(figure)


def test_a_finished_run_without_an_outcome_is_an_error():
    exact, criteria = _lumped("lumped_exact"), _lumped("lumped_criteria")
    names = [item["name"] for item in criteria[1]["configuration"]["criteria"]]
    column = names.index("pooled + γ=ln(m)/2")
    arrays = criteria[0]
    finished = ~arrays["minimum_failed"][:, column, 0, 0]
    system = np.flatnonzero(finished)[0]
    arrays["minimum_unique"][system, column, 0, 0] = np.nan
    where = (
        f"lumped/lumped_criteria, criterion {column}, condition 0, mask 0, "
        f"system {system}: .*has no outcome"
    )
    with pytest.raises(ValueError, match=where):
        plots_families.lumped_selection(exact, criteria)


# ---------------------------------------------------------------------
# Every figure of the families


@pytest.mark.parametrize(
    "name", ["criteria_conditions", "lumped_selection", "lumped_prior"]
)
def test_the_frame_leaves_room_for_the_whole_marker(name):
    parts = SCRIPT.Parts(RESULTS)
    draw, needed = SCRIPT.FIGURES[name]
    figure, _ = draw(*(parts[k] for k in needed))
    figure.canvas.draw()
    for axis in figure.axes:
        ticks = (
            axis.get_yticks()
            if name == "lumped_selection"
            else axis.get_xticks()
        )
        assert ticks == pytest.approx([0, 0.25, 0.5, 0.75, 1])
        for line in axis.lines:
            if line.get_marker() == "None" or not line.get_clip_on():
                continue
            marker = MarkerStyle(line.get_marker())
            path = marker.get_path().transformed(marker.get_transform())
            offsets = path.get_extents().get_points() * line.get_markersize()
            offsets *= figure.dpi / 72
            centers = axis.transData.transform(line.get_xydata())
            assert np.all(centers + offsets[0] >= axis.bbox.min)
            assert np.all(centers + offsets[1] <= axis.bbox.max)
    plt.close(figure)


def _every_figure():
    """Each figure function with its parts, loaded before any check."""
    literature = _literature_parts()
    criteria, search, baseline, tables = _equations_parts()
    return [
        (plots_families.chambers_price, _tunnel_parts()),
        (
            plots_families.baselines,
            [
                *literature,
                *_price_parts(literature),
                _literature_tables(literature),
            ],
        ),
        (plots_families.equations, [criteria, search, baseline, tables]),
        (
            plots_families.lumped_selection,
            [_lumped("lumped_exact"), _lumped("lumped_criteria")],
        ),
        (plots_families.lumped_prior, [_lumped("lumped_prior")]),
    ]


def test_a_series_keeps_its_colour_and_marker_in_every_figure():
    for draw, parts in _every_figure():
        figure, _ = draw(*parts)
        for axis in figure.axes:
            for artist in axis.get_lines():
                key = artist.get_gid()
                if key not in plots.COLORS or artist.get_linestyle() != "None":
                    continue
                assert artist.get_color() == plots.COLORS[key]
                assert artist.get_marker() == plots.MARKERS[key]
        plt.close(figure)


def test_no_figure_of_the_families_reads_a_file(monkeypatch):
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
