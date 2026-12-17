"""Tests of the established methods on families other than "random".

The part is checked against ``baselines_task`` on datasets of the random
family dressed as a design; the methods are stand-ins unless a test needs
a package. The real files of family IV are read when
DAGSELECT_CHAMBERS_DIR names the extracted directory, and skipped
otherwise.
"""

import ast
import os
from dataclasses import dataclass, replace
from pathlib import Path
from typing import ClassVar

import numpy as np
import pytest

from dagselect import baselines_families, experiment_chambers
from dagselect.baselines import (
    ALL_ROWS,
    ALL_ROWS_RAW,
    DECLARED,
    DEFAULT,
    DEFAULTS,
    DOUBLED_BIC,
    GRID_POINT,
    KNOWN_TARGETS,
    MEASURES,
    METHOD_STREAM,
    METHODS,
    NOTIONS,
    REGIME_ZERO,
    TARGETS_WITHHELD,
    TUNED_VIEWS,
    UNTUNED_VIEWS,
    BaselinesConfig,
    baseline,
    baselines_task,
    choose_settings,
    class_family,
    essential_graph,
    untuned_baselines,
)
from dagselect.baselines_families import (
    PRICE_CURVE_VIEWS,
    PRICE_FACTORS,
    ChambersDesign,
    FamilyConfig,
    chambers_design,
    family_task,
    paired_rows,
    price_curve_baselines,
    price_curve_columns,
    price_outcomes,
    run_family,
)
from dagselect.chambers import regime_targets, true_adjacency
from dagselect.data import hide_targets
from dagselect.experiment import (
    Condition,
    build_dataset,
    dataset_digest,
    fingerprint,
    stream,
)
from dagselect.experiment_chambers import (
    CELLS,
    MAIN,
    PRICE_CELLS,
    PriceConfig,
    price_cells,
    subsample_dataset,
)
from dagselect.experiment_chambers_tables import choose_factor

SOURCE_ROOT = Path(__file__).resolve().parents[1] / "src"
RESULTS = Path(__file__).resolve().parents[1] / "results" / "q1"
REAL = os.environ.get("DAGSELECT_CHAMBERS_DIR")
SEED = 20261210
BASE = Condition()


@dataclass(frozen=True)
class RandomDesign:
    """Datasets of one condition of the random family as a design; the
    arrays can be given room for ``more`` (nodes, regimes) than a dataset
    has, or less with a negative number."""

    condition: Condition = BASE
    count: int = 2
    more: tuple = (0, 0)
    seed: int = SEED
    family: ClassVar[str] = "random"

    @property
    def indices(self):
        return tuple(range(self.count))

    @property
    def nodes(self):
        return self.condition.nodes + self.more[0]

    @property
    def regimes(self):
        return self.condition.nodes + 1 + self.more[1]

    def dataset(self, index, data):
        return build_dataset("random", self.seed, index, self.condition)


@dataclass(frozen=True)
class BrokenDesign(RandomDesign):
    def dataset(self, index, data):
        raise OSError(f"no file for dataset {index} in {data}")


def _stand_ins(monkeypatch):
    """Methods that return a graph of the data and record the seeds."""
    seeds = []

    def correlated(samples, alpha):
        strong = np.abs(np.corrcoef(samples.T)) > 0.3
        return np.triu(strong, 1), ()

    def seeded(regimes, targets, ci_level, invariance_level, seed):
        seeds.append(seed)
        count = regimes[0].shape[1]
        graph = np.zeros((count, count), dtype=bool)
        graph[0, 1 + seed % (count - 1)] = True
        return graph, tuple(targets)

    def two_targets(regimes, penalty):
        count = regimes[0].shape[1]
        return np.zeros((count, count), dtype=bool), ((0, count - 1),)

    for name, run in (
        ("pc", correlated),
        ("igsp", seeded),
        ("gnies", two_targets),
    ):
        monkeypatch.setitem(METHODS, name, replace(METHODS[name], run=run))
    return seeds


BASELINES = (
    baseline("pc", REGIME_ZERO, DEFAULTS["pc"], DEFAULT),
    baseline("igsp", KNOWN_TARGETS, DEFAULTS["igsp"], DEFAULT),
    baseline("gnies", TARGETS_WITHHELD, DEFAULTS["gnies"], DEFAULT),
)


def _without_seconds(measures):
    return np.delete(measures, MEASURES.index("seconds"), axis=-1)


# ---------------------------------------------------------------------
# The part


def test_a_family_part_gives_what_the_random_part_gives(monkeypatch):
    seeds = _stand_ins(monkeypatch)
    random_part = BaselinesConfig(
        seed=SEED, conditions=(BASE,), baselines=BASELINES, datasets=2
    )
    family_part = FamilyConfig(RandomDesign(), BASELINES)
    for index in (0, 1):
        expected = baselines_task(random_part, (0, index)).values
        found = family_task(family_part, None, index).values
        assert found["index"] == index and found["nodes"] == 5
        for name in ("digest", "true_adjacency", "true_targets", "graphs"):
            assert np.array_equal(found[name], expected[name]), name
        for name in ("failed", "skipped", "targets"):
            assert np.array_equal(found[name], expected[name]), name
        assert np.array_equal(
            _without_seconds(found["measures"]),
            _without_seconds(expected["measures"]),
            equal_nan=True,
        )
    # Both parts give a column the seed of its place in the stream of the
    # dataset, whatever ran before it.
    expected = [
        int(
            stream(SEED, "random", index, METHOD_STREAM).integers(
                2**32, size=3
            )[1]
        )
        for index in (0, 1)
    ]
    assert seeds[0::2] == seeds[1::2] == expected


def test_hidden_targets_reach_the_measures_but_not_the_methods(monkeypatch):
    _stand_ins(monkeypatch)
    config = FamilyConfig(RandomDesign(), BASELINES, hidden=True)
    result = family_task(config, None, 1)
    values = result.values
    dataset = build_dataset("random", SEED, 1, BASE)
    assert values["digest"] == dataset_digest(hide_targets(dataset))
    assert values["skipped"].tolist() == [False, True, False]
    assert result.refusals[0].cause == "the targets are hidden"
    assert (
        values["true_targets"][1:].tolist() == np.eye(5, dtype=bool).tolist()
    )
    # The stand-in of GnIES finds two of the five intervened variables.
    gnies = values["measures"][2]
    assert gnies[MEASURES.index("target_precision")] == 1
    assert gnies[MEASURES.index("target_recall")] == pytest.approx(0.4)


def test_a_smaller_dataset_fills_the_first_rows_and_columns(monkeypatch):
    _stand_ins(monkeypatch)
    plain = family_task(FamilyConfig(RandomDesign(), BASELINES), None, 0)
    roomy = FamilyConfig(RandomDesign(more=(2, 2)), BASELINES)
    roomy = family_task(roomy, None, 0)
    plain, roomy = plain.values, roomy.values
    assert roomy["nodes"] == 5 and roomy["true_adjacency"].shape == (7, 7)
    assert roomy["true_targets"].shape == (8, 7)
    assert roomy["graphs"].shape == (3, 7, 7)
    for name, rows in (("true_adjacency", 5), ("true_targets", 6)):
        assert np.array_equal(roomy[name][:rows, :5], plain[name])
        assert roomy[name].sum() == plain[name].sum()
    assert np.array_equal(roomy["graphs"][:, :5, :5], plain["graphs"])
    assert roomy["graphs"].sum() == plain["graphs"].sum()
    assert np.array_equal(
        _without_seconds(roomy["measures"]),
        _without_seconds(plain["measures"]),
        equal_nan=True,
    )


def test_a_design_that_breaks_its_promises_stops_the_part(monkeypatch):
    _stand_ins(monkeypatch)
    hidden = Condition("hidden", "hidden", hidden=True)
    with pytest.raises(ValueError, match="hides its targets"):
        family_task(FamilyConfig(RandomDesign(hidden), BASELINES), None, 0)
    for less in ((-1, 0), (0, -1)):
        config = FamilyConfig(RandomDesign(more=less), BASELINES)
        with pytest.raises(ValueError, match="larger than its design"):
            family_task(config, None, 0)


def test_a_dataset_that_cannot_be_built_is_counted_with_the_cause():
    result = family_task(FamilyConfig(BrokenDesign(), BASELINES), "here", 1)
    assert result.values["failed"].all() and result.values["digest"] == ""
    (failure,) = result.failures
    assert failure.variant == "dataset" and failure.task == (1,)
    assert "no file for dataset 1 in here" in failure.cause


def test_a_part_refuses_the_raw_scale_repeated_names_and_missing_data():
    raw = baseline("notears", ALL_ROWS_RAW, DEFAULTS["notears"], DEFAULT)
    with pytest.raises(ValueError, match="raw scale"):
        FamilyConfig(RandomDesign(), BASELINES + (raw,))
    with pytest.raises(ValueError, match="distinct"):
        FamilyConfig(RandomDesign(), BASELINES + BASELINES[:1])
    with pytest.raises(ValueError, match="has 2 datasets"):
        FamilyConfig(RandomDesign(), BASELINES, datasets=3)
    assert FamilyConfig(RandomDesign(), BASELINES, datasets=1).indices == (0,)
    assert FamilyConfig(RandomDesign(), BASELINES).indices == (0, 1)


def test_the_fingerprint_records_the_design():
    untuned = untuned_baselines(UNTUNED_VIEWS)
    first = fingerprint(FamilyConfig(ChambersDesign(MAIN, "0" * 64), untuned))
    other = fingerprint(FamilyConfig(ChambersDesign(MAIN, "1" * 64), untuned))
    assert first.digest != other.digest
    design = first.configuration["design"]
    assert design["cell"]["key"] == "main" and design["seed"] == 20261214
    assert len(first.configuration["baselines"]) == len(untuned)


def _imported_files(path):
    """The files of the project's packages that ``path`` imports."""
    packages = ("dagselect", "graphmh")
    found = set()
    for node in ast.walk(ast.parse(path.read_text(encoding="utf-8"))):
        if not isinstance(node, ast.ImportFrom):
            continue
        if node.level == 1:
            stem = [path.parent.name] + (
                node.module.split(".") if node.module else []
            )
        elif node.module.split(".")[0] in packages:
            stem = node.module.split(".")
        else:
            continue
        for parts in [stem] + [stem + [alias.name] for alias in node.names]:
            module = SOURCE_ROOT.joinpath(*parts)
            if module.with_suffix(".py").is_file():
                found.add(module.with_suffix(".py"))
            elif (module / "__init__.py").is_file():
                found.add(module / "__init__.py")
    return found


def test_hashed_sources_are_the_import_closure():
    seen = set()
    waiting = [SOURCE_ROOT / "dagselect" / "baselines_families.py"]
    while waiting:
        current = waiting.pop()
        if current not in seen:
            seen.add(current)
            waiting.extend(_imported_files(current))
    found = {
        str(path.relative_to(SOURCE_ROOT))
        for path in seen
        if path.name != "__init__.py"
    }
    assert found == set(FamilyConfig.sources)


def test_the_class_of_the_published_graph_is_the_graph_in_every_cell():
    """The tables of family IV read a distance to the class of the truth
    as a distance to the published graph."""
    for cell in CELLS:
        truth = true_adjacency(cell.variables)
        targets = [
            regime_targets(name, cell.variables) for name in cell.experiments
        ]
        for notion in NOTIONS:
            family = class_family(notion, targets)
            assert np.array_equal(essential_graph(truth, family), truth), (
                cell.key,
                notion,
            )


# ---------------------------------------------------------------------
# The price curve of family IV


def test_the_price_curve_adds_each_missing_multiple_once():
    untuned = untuned_baselines(UNTUNED_VIEWS)
    curve = price_curve_baselines(untuned)
    every = untuned + curve
    assert len({item.name for item in every}) == len(every)
    assert {item.role for item in curve} == {GRID_POINT}
    assert {(item.method, item.view) for item in curve} == set(
        PRICE_CURVE_VIEWS
    )
    # The published price and its double are the columns already there.
    assert PRICE_FACTORS[:2] == (1.0, 2.0)
    assert list(PRICE_FACTORS) == sorted(set(PRICE_FACTORS))
    assert len(curve) == len(PRICE_CURVE_VIEWS) * (len(PRICE_FACTORS) - 2)
    assert price_curve_baselines(every) == ()
    columns = price_curve_columns(every)
    assert list(columns) == list(PRICE_CURVE_VIEWS)
    for (method, view), found in columns.items():
        assert DEFAULTS[method] == (("penalty", 1.0),)
        points = [every[column] for column in found]
        assert all(
            (item.method, item.view) == (method, view) for item in points
        )
        assert [item.settings for item in points] == [
            (("penalty", factor),) for factor in PRICE_FACTORS
        ]
        assert [item.role for item in points[:2]] == [DEFAULT, DECLARED]
        assert points[1].settings == DOUBLED_BIC
        assert all(column >= len(untuned) for column in found[2:])


def test_every_view_with_a_bic_price_runs_at_every_price_of_the_grid():
    """A part on a cell of the curve runs every view of a method whose
    setting is a multiple of the BIC price at every factor of the grid, so
    that each such row of the measure tables is a row of the joint table
    with every price."""
    untuned = untuned_baselines(UNTUNED_VIEWS)
    factors = {}
    for item in untuned + price_curve_baselines(untuned):
        settings = dict(item.settings)
        if "penalty" in settings:
            key = item.method, item.view
            factors.setdefault(key, []).append(settings["penalty"])
    assert set(factors) == {
        ("ges", REGIME_ZERO),
        ("ges", ALL_ROWS),
        ("gies", KNOWN_TARGETS),
        ("gnies", TARGETS_WITHHELD),
        ("gnies-every", TARGETS_WITHHELD),
    }
    for key, found in factors.items():
        assert sorted(found) == list(PRICE_FACTORS), key


def test_a_point_of_the_curve_missing_or_run_twice_stops_the_table():
    untuned = untuned_baselines(UNTUNED_VIEWS)
    curve = price_curve_baselines(untuned)
    with pytest.raises(ValueError, match="3×BIC is run 0 times"):
        price_curve_columns(untuned)
    twice = replace(curve[0], name="the same point under another name")
    with pytest.raises(ValueError, match="run 2 times"):
        price_curve_columns(untuned + curve + (twice,))


def test_the_curve_runs_on_every_cell_of_family_iv():
    keys = [cell.key for cell in CELLS]
    assert [cell.key for cell in price_cells()] == list(PRICE_CELLS)
    assert list(PRICE_CELLS) == keys


def _grids_written_out(module):
    """How often a module writes out the prices of ``PRICE_FACTORS``."""
    path = SOURCE_ROOT / "dagselect" / module
    found = 0
    for node in ast.walk(ast.parse(path.read_text(encoding="utf-8"))):
        if isinstance(node, (ast.Tuple, ast.List)) and all(
            isinstance(item, ast.Constant) for item in node.elts
        ):
            found += [item.value for item in node.elts] == list(PRICE_FACTORS)
    return found


def test_one_grid_of_prices_for_the_criteria_and_the_baselines():
    assert PRICE_FACTORS is experiment_chambers.PRICE_FACTORS
    assert PriceConfig().factors is baselines_families.PRICE_FACTORS
    # A module compiles equal tuples into one object, so a copy of the grid
    # in experiment_chambers would pass the checks above until it differs.
    assert _grids_written_out("experiment_chambers.py") == 1
    assert _grids_written_out("baselines_families.py") == 0


def test_a_price_is_chosen_by_the_rule_that_tunes_the_baselines():
    """``choose_factor`` agrees with ``baselines.choose_settings`` when a
    grid of prices stands for the settings of every tuned method, plain
    BIC for its default, on draws with many ties, with settings that
    failed on both datasets, and in any order."""
    rng = np.random.default_rng(3)
    never = 0
    for _ in range(300):
        grid = tuple(float(f) for f in rng.permutation(PRICE_FACTORS))
        summary, expected = [], {}
        for method, view in TUNED_VIEWS:
            shares = rng.integers(0, 3, len(grid)) / 2
            distances = rng.integers(0, 3, len(grid)).astype(float)
            failures = rng.integers(0, 3, len(grid))
            if (failures == 2).all():
                failures[rng.integers(len(grid))] = 1
            never += int(np.sum(failures == 2))
            for factor, share, distance, failed in zip(
                grid, shares, distances, failures
            ):
                settings = (
                    DEFAULTS[method] if factor == 1.0 else (("c", factor),)
                )
                summary.append(
                    {
                        "method": method,
                        "view": view,
                        "settings": settings,
                        "datasets": 2,
                        "failures": int(failed),
                        "exact": share,
                        "answer_hamming": distance,
                    }
                )
            expected[method, view] = choose_factor(
                shares, distances, grid, ran=failures < 2
            )
        for (method, view), settings in choose_settings(summary, "t").items():
            found = 1.0 if settings == DEFAULTS[method] else settings[0][1]
            assert found == expected[method, view]
    assert never > 0


def _price_part(rows=3):
    """Arrays of a part of family IV that runs the price curve, every
    point right and at the distance of its factor's place in the grid."""
    untuned = untuned_baselines(UNTUNED_VIEWS)
    every = untuned + price_curve_baselines(untuned)
    config = FamilyConfig(ChambersDesign(MAIN, "0" * 64), every)
    measures = np.zeros((rows, len(every), len(MEASURES)))
    for found in price_curve_columns(every).values():
        for place, column in enumerate(found):
            measures[:, column, MEASURES.index("class_hamming")] = place
    measures[..., MEASURES.index("class_match")] = 1.0
    measures[..., MEASURES.index("exact")] = 1.0
    arrays = {
        "measures": measures,
        "failed": np.zeros((rows, len(every)), dtype=bool),
        "skipped": np.zeros((rows, len(every)), dtype=bool),
    }
    return arrays, config


def test_a_class_match_counts_as_the_published_graph_only_if_it_is():
    arrays, config = _price_part()
    found = price_outcomes(arrays, config)
    assert list(found) == list(PRICE_CURVE_VIEWS)
    for right, distance, failed in found.values():
        assert right.shape == (3, len(PRICE_FACTORS)) and right.all()
        assert not failed.any()
        np.testing.assert_array_equal(
            distance, np.tile(np.arange(len(PRICE_FACTORS)), (3, 1))
        )
    column = price_curve_columns(config.baselines)["gies", KNOWN_TARGETS][3]
    arrays["measures"][1, column, MEASURES.index("exact")] = 0.0
    with pytest.raises(ValueError, match="not the published graph"):
        price_outcomes(arrays, config)
    # A failed point is not checked: the tables count it as wrong.
    arrays["failed"][1, column] = True
    right, _, failed = price_outcomes(arrays, config)["gies", KNOWN_TARGETS]
    assert failed[1, 3] and right[1, 3]
    arrays["skipped"][0, column] = True
    with pytest.raises(ValueError, match="refused a dataset"):
        price_outcomes(arrays, config)


# ---------------------------------------------------------------------
# Pairing with a stored part


def test_rows_are_paired_by_number_and_checked_by_digest():
    stored_index = np.array([0, 1, 2, 3])
    stored_digest = np.array(["a", "b", "c", "d"])
    found = paired_rows([2, 0], ["c", "a"], stored_index, stored_digest)
    assert found.tolist() == [2, 0]
    with pytest.raises(ValueError, match="differs"):
        paired_rows([2, 0], ["c", "b"], stored_index, stored_digest)
    with pytest.raises(ValueError, match="differs"):
        paired_rows([1], [""], stored_index, np.array(["", "", "", ""]))
    with pytest.raises(ValueError, match="no dataset 7"):
        paired_rows([7], ["a"], stored_index, stored_digest)
    with pytest.raises(ValueError, match="twice"):
        paired_rows([0], ["a"], np.array([0, 0]), np.array(["a", "a"]))


# ---------------------------------------------------------------------
# With the packages and with the real files


def test_family_results_do_not_depend_on_the_workers():
    pytest.importorskip("ges")
    pytest.importorskip("graphical_model_learning")
    config = FamilyConfig(
        RandomDesign(count=3),
        (
            baseline("ges", REGIME_ZERO, DEFAULTS["ges"], DEFAULT),
            baseline("igsp", KNOWN_TARGETS, DEFAULTS["igsp"], DEFAULT),
        ),
        time_limit=60,
    )
    one, record = run_family(config, 1)
    two, _ = run_family(config, 2)
    for name, values in one.items():
        if name == "measures":
            values, other = (
                _without_seconds(values),
                _without_seconds(two[name]),
            )
            assert np.array_equal(values, other, equal_nan=True)
        else:
            assert np.array_equal(values, two[name]), name
    assert record == {"failures": [], "refusals": []}


needs_real = pytest.mark.skipif(
    REAL is None, reason="DAGSELECT_CHAMBERS_DIR does not name the data"
)


@needs_real
def test_a_chambers_design_rebuilds_the_stored_subsamples():
    stored = {}
    for cell in CELLS:
        path = RESULTS / f"chambers_{cell.key}.npz"
        if path.exists():
            with np.load(path) as arrays:
                stored[cell.key] = dict(zip(arrays["index"], arrays["digest"]))
    if not stored:
        pytest.skip("no stored part of family IV")
    data = Path(REAL)
    for cell in CELLS:
        if cell.key not in stored:
            continue
        design = chambers_design(cell, data)
        assert design.nodes == len(cell.variables)
        for index in (0, 1):
            dataset = design.dataset(index, data)
            assert len(dataset.regimes) == design.regimes
            assert dataset_digest(dataset) == str(stored[cell.key][index])
    with pytest.raises(ValueError, match="not those of the configuration"):
        replace(design, data_sha256="0" * 64).dataset(0, data)


@needs_real
def test_the_tuning_design_draws_the_tuning_subsamples_of_the_criteria():
    data = Path(REAL)
    for cell in price_cells():
        tuning = chambers_design(cell, data, tuning=True)
        evaluation = chambers_design(cell, data)
        assert tuning.seed == PriceConfig(cell, tuning=True).seed
        assert evaluation.seed == PriceConfig(cell).seed != tuning.seed
        for index in (0, 1):
            mine = dataset_digest(tuning.dataset(index, data))
            criteria = subsample_dataset(cell, index, data, tuning.seed)
            assert mine == dataset_digest(criteria), cell.key
            other = evaluation.dataset(index, data)
            assert mine != dataset_digest(other), cell.key
