"""Family IV, the light tunnel: subsamples, exact criteria, search, prices,
tables.

Most tests write the reference and the experiments of two small cells at
their published sizes, from a linear model over the true graph, with a
manifest, so that every check of ``chambers.read_experiments`` applies.
On four variables every DAG can be enumerated, which checks the exact
minimum of each criterion independently of the recursion, at every price
of part 4, and pi of part 3 independently of its enumeration by layers.
The choice of a price is checked on curves made by hand. The tests on
the real files run when DAGSELECT_CHAMBERS_DIR names the extracted
directory and are skipped otherwise.
"""

import ast
import csv
import os
import re
import shutil
from dataclasses import replace
from pathlib import Path

import numpy as np
import pytest

from dagselect import experiment_chambers
from dagselect.chambers import (
    ACTUATORS,
    COLUMNS,
    PARAMETERS,
    REFERENCE,
    SENSORS,
    TRUE_EDGES,
    chambers_dataset,
    read_experiments,
    write_manifest,
)
from dagselect.data import DO, OBSERVATIONAL, hide_targets
from dagselect.exact import exact_minimisers
from dagselect.experiment import (
    SAMPLES,
    SCORING,
    SOURCE_ROOT,
    dataset_digest,
    stream,
)
from dagselect.experiment_chambers import (
    CELLS,
    COLOUR_EXPERIMENTS,
    COLOURS,
    COLOURS_ONLY,
    CRITERIA,
    EXACT_MEASURES,
    FAMILY,
    MAIN,
    PRICE_FACTORS,
    PRICE_LIKELIHOODS,
    REFERENCE_MEASURES,
    SEARCH_CRITERIA,
    SEARCH_MEASURES,
    SOURCES,
    TUNING_SEED,
    TUNING_SUBSAMPLES,
    WITH_PARAMETERS,
    Cell,
    CriteriaConfig,
    ExactCriterion,
    PriceConfig,
    SearchConfig,
    SearchPlan,
    choice_measures,
    criteria_config,
    data_digest,
    data_directory,
    exact_criterion,
    part_one_names,
    price_cells,
    price_config,
    run_criteria,
    run_prices,
    run_search,
    scorer_of,
    search_config,
    search_plans,
    subsample_dataset,
)
from dagselect.experiment_chambers_gibbs import (
    GIBBS_SOURCES,
    MASS_LEVELS,
    GibbsConfig,
    edge_masks,
    exact_target,
    layered_dags,
    run_gibbs,
)
from dagselect.experiment_chambers_tables import (
    CRITERIA_COLUMNS,
    EDGE_GAP,
    PAIRS,
    PROPOSED,
    SEARCH_COLUMNS,
    PriceCurve,
    chambers_tables,
    check_gibbs,
    check_prices,
    check_references,
    choice_rows,
    choose_factor,
    chosen_factors,
    criterion_curves,
    evaluation_curve_rows,
    gibbs_tables,
    joint_price_table,
    price_curve,
    search_tables,
    tuning_curve_rows,
)
from dagselect.experiment_metrics import (
    calibration,
    dag_rows,
    edge_prices,
    enumerated_dags,
    full_space,
    minimisers,
)
from dagselect.experiment_search import (
    GA_CROSSOVER,
    GA_DIFFUSION,
    GREEDY,
    MH_LOCALLY_BALANCED,
    MH_UNIFORM,
    POPULATION_MH,
    SAMPLING_KINDS,
)
from dagselect.experiment_tables import markdown
from dagselect.graphs import EdgeSpace, all_dags
from dagselect.scoring import DagScorer

ENVIRONMENT = "DAGSELECT_CHAMBERS_DIR"
REAL = os.environ.get(ENVIRONMENT)
SMALL = ("red", "green", "blue", "current")
COLOURS_CELL = Cell("test colours", SMALL, COLOURS_ONLY, 60, 30, 3)
PARAMETER_CELL = Cell("test parameters", SMALL, WITH_PARAMETERS, 60, 30, 3)
# Ranges of the actuators and settings of the parameters in the reference.
DRAWS = {
    **{colour: (0, 85) for colour in ("red", "green", "blue")},
    "pol_1": (-15, 25),
    "pol_2": (-15, 25),
    **{led: (0, 170) for led in ACTUATORS if led.startswith("l_")},
}
SETTINGS = {
    **{p: 1.0 for p in PARAMETERS if p.startswith("osr")},
    **{p: 5.0 for p in PARAMETERS if p.startswith("v_")},
    **{p: 2.0 for p in PARAMETERS if p.startswith("diode_ir")},
    **{p: 1.0 for p in PARAMETERS if p.startswith("diode_vis")},
    **{p: 3.0 for p in PARAMETERS if p.startswith("t_")},
}
CHANGES = {
    REFERENCE: {},
    "uniform_red_mid": {"red": (86, 170)},
    "uniform_red_strong": {"red": (171, 255)},
    "uniform_green_mid": {"green": (86, 170)},
    "uniform_green_strong": {"green": (171, 255)},
    "uniform_blue_mid": {"blue": (86, 170)},
    "uniform_blue_strong": {"blue": (171, 255)},
    "uniform_osr_c_weak": {"osr_c": 2.0},
    "uniform_osr_c_mid": {"osr_c": 4.0},
    "uniform_osr_c_strong": {"osr_c": 8.0},
    "uniform_v_c_mid": {"v_c": 4.0},
    "uniform_v_c_strong": {"v_c": 2.0},
}


def _columns(rng, rows, changes):
    """Each sensor is the sum of its actuator parents times the ratio of
    its parameters to their reference settings, plus noise."""
    columns = {}
    for variable, value in {**DRAWS, **SETTINGS, **changes}.items():
        if isinstance(value, tuple):
            columns[variable] = rng.uniform(*value, rows)
        else:
            columns[variable] = np.full(rows, value)
    for sensor in SENSORS:
        parents = [p for p, child in TRUE_EDGES if child == sensor]
        drive = sum(columns[p] for p in parents if p in ACTUATORS)
        gain = np.prod(
            [columns[p] / SETTINGS[p] for p in parents if p in PARAMETERS],
            axis=0,
        )
        columns[sensor] = gain * drive + rng.normal(0.0, 3.0, rows)
    return columns


def _write(path, columns, flag):
    rows = len(columns["red"])
    columns = {
        **columns,
        "timestamp": 1000.0 * flag + np.arange(rows),
        "counter": np.arange(rows, dtype=float),
        "flag": np.full(rows, float(flag)),
        "intervention": np.ones(rows),
        "camera": np.zeros(rows),
        "v_board": np.full(rows, 1023.0),
        "v_reg": np.full(rows, 950.0),
    }
    table = np.column_stack(
        [columns[name] for name in COLUMNS if name != "config"]
    ).astype(str)
    at = COLUMNS.index("config")
    with open(path, "w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle)
        writer.writerow(COLUMNS)
        for row in table.tolist():
            writer.writerow(row[:at] + ["standard"] + row[at:])


@pytest.fixture(scope="module")
def synthetic(tmp_path_factory):
    directory = tmp_path_factory.mktemp("tunnel")
    rng = np.random.default_rng(17)
    for flag, (name, changes) in enumerate(CHANGES.items()):
        rows = 10_000 if name == REFERENCE else 1_000
        _write(directory / f"{name}.csv", _columns(rng, rows, changes), flag)
    write_manifest(directory, {"made_by": "test"})
    return directory


@pytest.fixture(scope="module")
def runs(synthetic):
    config = criteria_config(PARAMETER_CELL, synthetic, subsamples=2)
    first = run_criteria(config, 1, data=synthetic)
    return config, first, run_criteria(config, 2, data=synthetic)


def _plans():
    methods = (MH_UNIFORM, GA_CROSSOVER, GA_DIFFUSION, GREEDY)
    return tuple(SearchPlan(c, methods) for c in SEARCH_CRITERIA)


@pytest.fixture(scope="module")
def searches(synthetic):
    config = search_config(
        _plans(), synthetic, cell=PARAMETER_CELL, subsamples=2, budget=64
    )
    first = run_search(config, 1, data=synthetic)
    return config, first, run_search(config, 2, data=synthetic)


def test_cells_and_criteria_are_those_of_the_design():
    assert [c.key for c in CELLS] == ["main", "colours", "large", "channels"]
    assert [len(c.experiments) for c in CELLS] == [21, 6, 21, 29]
    assert [c.subsamples for c in CELLS] == [200, 100, 100, 100]
    assert [(c.observational, c.interventional) for c in CELLS] == [
        (300, 100),
        (300, 100),
        (2000, 500),
        (300, 100),
    ]
    assert CELLS[0] is MAIN and MAIN.experiments[:6] == COLOUR_EXPERIMENTS
    assert len(CRITERIA) == 12
    assert [c.name for c in CRITERIA if c.hidden] == [
        "pooled, hidden",
        "pooled + W, hidden",
        "regime, hidden",
        "regime + 2γ, hidden",
        "regime + W, hidden",
    ]
    assert [c.name for c in SEARCH_CRITERIA] == [
        "regime + 2γ, hidden",
        "pooled + W",
    ]
    assert PARAMETER_CELL.experiments == COLOUR_EXPERIMENTS + (
        "uniform_osr_c_weak",
        "uniform_osr_c_mid",
        "uniform_osr_c_strong",
        "uniform_v_c_mid",
        "uniform_v_c_strong",
    )
    with pytest.raises(ValueError, match="three colours"):
        Cell("no colours", ("red", "current"), COLOURS_ONLY, 60, 30, 1)


def test_subsamples_are_reproducible_and_share_rows(synthetic):
    first = subsample_dataset(PARAMETER_CELL, 0, synthetic)
    again = subsample_dataset(PARAMETER_CELL, 0, synthetic)
    other = subsample_dataset(PARAMETER_CELL, 1, synthetic)
    for a, b in zip(first.regimes, again.regimes):
        np.testing.assert_array_equal(a.samples, b.samples)
    assert not np.array_equal(
        first.regimes[0].samples, other.regimes[0].samples
    )
    # The rows come from the stream SAMPLES of the subsample.
    names = PARAMETER_CELL.experiments
    expected = chambers_dataset(
        read_experiments(synthetic, names),
        SMALL,
        names,
        stream(experiment_chambers.SEED, FAMILY, 0, SAMPLES),
        observational=60,
        interventional=30,
    )
    for a, b in zip(first.regimes, expected.regimes):
        np.testing.assert_array_equal(a.samples, b.samples)
    assert [r.kind for r in first.regimes] == [OBSERVATIONAL] + [DO] * 11
    # Every parameter experiment changes the mechanism of the current.
    assert [r.targets for r in first.regimes[7:]] == [(3,)] * 5
    assert first.true_adjacency.sum() == 3
    # The colours-only cell is the same subsample without the parameters.
    colours = subsample_dataset(COLOURS_CELL, 0, synthetic)
    assert len(colours.regimes) == 7
    for a, b in zip(colours.regimes, first.regimes):
        np.testing.assert_array_equal(a.samples, b.samples)


def test_a_constant_variable_in_a_regime_is_an_error(synthetic, tmp_path):
    copy = tmp_path / "copy"
    shutil.copytree(synthetic, copy)
    rng = np.random.default_rng(4)
    columns = _columns(rng, 1_000, CHANGES["uniform_red_strong"])
    # A saturated sensor: the current reads one value in every row.
    columns["current"] = np.full(1_000, 640.0)
    flag = list(CHANGES).index("uniform_red_strong")
    _write(copy / "uniform_red_strong.csv", columns, flag)
    write_manifest(copy, {"made_by": "test"})
    with pytest.raises(ValueError, match=r"\['current'\] are constant in"):
        subsample_dataset(COLOURS_CELL, 0, copy)


def test_the_files_must_be_those_of_the_configuration(synthetic, tmp_path):
    config = criteria_config(COLOURS_CELL, synthetic, subsamples=1)
    assert config.data_sha256 == data_digest(synthetic)
    with pytest.raises(ValueError, match="not those of the configuration"):
        run_criteria(replace(config, data_sha256="0" * 64), 1, data=synthetic)
    with pytest.raises(FileNotFoundError, match="fetch_q1_chambers"):
        data_digest(tmp_path)


def test_without_a_directory_the_environment_names_it(monkeypatch):
    monkeypatch.delenv(ENVIRONMENT, raising=False)
    with pytest.raises(ValueError, match=ENVIRONMENT):
        data_directory()
    monkeypatch.setenv(ENVIRONMENT, "/some/where")
    assert data_directory() == Path("/some/where")
    assert data_directory("/else") == Path("/else")


def _losses(dataset, criterion, index, seed=experiment_chambers.SEED):
    """J of every DAG of a subsample and gamma, with a scorer built here
    as the module docstring says: targets hidden for a hidden criterion,
    weights from the stream SCORING of the subsample."""
    seen = hide_targets(dataset) if criterion.hidden else dataset
    scorer = DagScorer(
        seen, criterion.options, stream(seed, FAMILY, index, SCORING)
    )
    dags = all_dags(dataset.space)
    losses = np.array([scorer.loss(tuple(mask)) for mask in dags])
    return dags, losses, float(edge_prices(scorer).mean())


def _enumerated(dataset, criterion, index):
    """J + gamma |G| of every DAG of a subsample for a criterion of part
    1, the price gamma added when it is doubled."""
    dags, losses, gamma = _losses(dataset, criterion, index)
    price = gamma if criterion.doubled else 0.0
    return dags, losses + price * dags.sum(axis=1), price


def test_every_criterion_has_the_minimum_of_the_enumeration(runs, synthetic):
    config, (arrays, record), _ = runs
    assert record["failures"] == [] and record["cell"] == "test parameters"

    def measure(name):
        return arrays["measures"][:, :, EXACT_MEASURES.index(name)]

    for row, index in enumerate(arrays["index"]):
        dataset = subsample_dataset(PARAMETER_CELL, int(index), synthetic)
        truth = np.array(dataset.true_mask)
        np.testing.assert_array_equal(arrays["true_mask"][row], truth)
        for column, criterion in enumerate(config.criteria):
            dags, losses, price = _enumerated(dataset, criterion, int(index))
            best = minimisers(losses)
            assert measure("minimum")[row, column] == pytest.approx(
                losses.min(), rel=1e-12
            )
            assert measure("minimisers")[row, column] == best.sum()
            np.testing.assert_array_equal(
                arrays["first_minimiser"][row, column], dags[best][0]
            )
            on_truth = np.all(dags == truth, axis=1)
            assert measure("among")[row, column] == best[on_truth][0]
            assert measure("unique")[row, column] == (
                best[on_truth][0] and best.sum() == 1
            )
            assert measure("truth_loss")[row, column] == pytest.approx(
                losses[on_truth][0], rel=1e-12
            )
            assert measure("price")[row, column] == price
            assert measure("edges")[row, column] == pytest.approx(
                dags[best].sum(axis=1).mean()
            )
            # Edges between the current and a colour touch a colour; with
            # one sensor there is no edge between sensors.
            assert measure("sensor_edges")[row, column] == 0
            colour = [
                bool({dataset.names[p], dataset.names[c]} & set(COLOURS))
                for p, c in dataset.space.edges
            ]
            right = np.all(dags[best][:, colour] == truth[colour], axis=1)
            assert measure("colours_right")[row, column] == right.mean()
            assert measure("local_evaluations")[row, column] == 4 * 2**3
    prices = measure("price")[:, [c.doubled for c in config.criteria]]
    assert np.all(prices > 0)


def test_part_1_does_not_depend_on_the_workers(runs):
    _, (arrays, record), (pooled, pooled_record) = runs
    assert record == pooled_record
    assert arrays.keys() == pooled.keys()
    for name in arrays:
        np.testing.assert_array_equal(arrays[name], pooled[name], name)


def test_a_failed_criterion_is_counted_with_its_cause(synthetic, monkeypatch):
    def broken(*arguments):
        raise RuntimeError("no minimum today")

    monkeypatch.setattr(experiment_chambers, "exact_minimisers", broken)
    config = criteria_config(COLOURS_CELL, synthetic, subsamples=1)
    arrays, record = run_criteria(config, 1, data=synthetic)
    assert arrays["failed"].all() and np.isnan(arrays["measures"]).all()
    causes = {(item["variant"], item["cause"]) for item in record["failures"]}
    assert {variant for variant, _ in causes} == {c.name for c in CRITERIA}
    assert all(
        cause.startswith("RuntimeError: no minimum") for _, cause in causes
    )
    tables = chambers_tables([("chambers_test", arrays, record)])
    failures = next(
        t for t in tables if t.title.endswith("failures (cause, count)")
    )
    assert len(failures.rows) == len(CRITERIA)
    # A failure is no success in a share, and has no value in a mean.
    summary = tables[0]
    assert all(row[1] == "0.000 [1 failed]" for row in summary.rows)
    cell = next(t for t in tables if t.title.startswith("Family IV, test"))
    minimisers = 1 + [name for name, _, _ in CRITERIA_COLUMNS].index(
        "minimisers"
    )
    assert all(row[minimisers] == "n/a" for row in cell.rows)


def test_search_stays_within_the_budget_and_does_not_depend_on_workers(
    searches,
):
    config, (arrays, record), (pooled, pooled_record) = searches
    assert record["failures"] == [] and record == pooled_record
    for name in arrays:
        found, other = arrays[name], pooled[name]
        if name == "measures":
            at = SEARCH_MEASURES.index("seconds")
            found, other = np.delete(found, at, -1), np.delete(other, at, -1)
        np.testing.assert_array_equal(found, other, name)

    def measure(name):
        return arrays["measures"][..., SEARCH_MEASURES.index(name)]

    capped = measure("capped") == 1
    assert np.all((measure("evaluations") == config.budget) | capped)
    assert np.all(measure("hit_evaluations") <= config.budget + 1)
    # The choice ties the minimum exactly when the minimum was reached.
    hit = measure("hit_evaluations") <= config.budget
    np.testing.assert_array_equal(measure("chosen_minimiser") == 1, hit)
    assert hit.any()
    sampled = [m.kind == "mh" for m in config.plans[0].methods]
    assert np.isnan(arrays["sample_edges"][:, :, ~np.array(sampled)]).all()
    assert not np.isnan(arrays["sample_edges"][:, :, sampled]).any()
    assert np.isfinite(arrays["final_edges"]).all()
    assert record["methods"] == [m.name for m in config.plans[0].methods]
    assert arrays["reference"].shape[-1] == len(REFERENCE_MEASURES)


def test_part_2_has_the_exact_minima_of_part_1(searches, runs):
    _, (arrays, record), _ = searches
    _, criteria, _ = runs
    check_references((arrays, record), criteria)
    tables = chambers_tables(
        [("chambers_test", *criteria)], (arrays, record, searches[0])
    )
    assert all(markdown(table) for table in tables)
    spoiled = dict(arrays)
    spoiled["reference"] = arrays["reference"].copy()
    spoiled["reference"][0, 0, REFERENCE_MEASURES.index("minimum")] -= 1.0
    with pytest.raises(ValueError, match="differs from part 1"):
        check_references((spoiled, record), criteria)


def test_search_losses_are_checked_against_the_local_scores(synthetic):
    dataset = subsample_dataset(COLOURS_CELL, 0, synthetic)
    criterion = SEARCH_CRITERIA[0]
    scorer = scorer_of(dataset, criterion, experiment_chambers.SEED, 0)
    exact = exact_criterion(scorer, criterion, 100)
    dags = all_dags(dataset.space)[:50]
    losses = np.array(
        [scorer.loss(tuple(m)) + exact.price * m.sum() for m in dags]
    )
    exact.check(dataset.space, dags, losses)
    with pytest.raises(ValueError, match="differs from the local scores"):
        exact.check(dataset.space, dags, losses + 1e-6 * np.abs(losses))
    # A minimum above a graph the local scores give cannot be exact.
    wrong = replace(exact, minimum=exact.minimum + 1.0)
    with pytest.raises(RuntimeError, match="below the exact minimum"):
        wrong.check(dataset.space, exact.masks, [exact.minimum])


def test_a_search_whose_loss_is_not_j_fails(synthetic, monkeypatch):
    class Shifted(DagScorer):
        def loss(self, mask):
            return super().loss(mask) + 1.0

    # The exact minimum reads local scores, the searches read the loss.
    monkeypatch.setattr(experiment_chambers, "DagScorer", Shifted)
    config = search_config(
        _plans(), synthetic, cell=PARAMETER_CELL, subsamples=1, budget=64
    )
    arrays, record = run_search(config, 1, data=synthetic)
    assert arrays["failed"].all() and not arrays["reference_failed"].any()
    causes = [item["cause"] for item in record["failures"]]
    assert len(causes) == arrays["failed"].size
    assert all("differs from the local scores" in c for c in causes)


def test_a_tie_at_the_lowest_loss_does_not_select_the_published_graph():
    """The final choice selects the published graph only when no other
    evaluated graph ties its loss, whatever the order of evaluation; the
    distance is the mean over the tied graphs."""
    space = full_space(3)
    truth = space.mask([[0, 1, 0], [0, 0, 1], [0, 0, 0]])
    # One pair from the truth (the extra edge 0 -> 2), and two pairs (both
    # edges reversed).
    near = space.mask([[0, 1, 1], [0, 0, 1], [0, 0, 0]])
    far = space.mask([[0, 0, 0], [1, 0, 0], [0, 1, 0]])
    # A tie is a difference of at most 1e-9 of the loss, here 1e-8.
    within, beyond = 10.0 + 5e-9, 10.0 + 2e-8

    def measures(masks, losses):
        return choice_measures(space, np.array(masks), losses, truth)

    tied = {"exact": 0.0, "hamming": 0.5, "chosen_ties": 2.0}
    assert measures([truth, near, far], [10.0, within, 12.0]) == tied
    assert measures([near, truth, far], [within, 10.0, 12.0]) == tied
    assert measures([far, truth, near], [12.0, 10.0, beyond]) == {
        "exact": 1.0,
        "hamming": 0.0,
        "chosen_ties": 1.0,
    }
    assert measures([truth, near, far], [11.0, 10.0, 10.0]) == {
        "exact": 0.0,
        "hamming": 1.5,
        "chosen_ties": 2.0,
    }


def _tying_scorer(parent, child):
    """A scorer under which the edge ``parent`` -> ``child`` leaves the
    local score of ``child`` as it is without that edge, so that every DAG
    ties the DAG that differs from it in that edge alone."""

    class Tying(DagScorer):
        def local(self, node, parents):
            found = super().local(node, parents)
            if node != child or parent not in parents:
                return found
            rest = tuple(p for p in parents if p != parent)
            gap = super().local(node, rest).total - found.total
            return replace(found, data=found.data + gap)

    return Tying


def test_a_search_does_not_select_the_published_graph_from_a_tie(
    synthetic, monkeypatch
):
    """The published graph lacks the edge red -> green; with that edge
    free, the published graph ties the graph that adds it. A search that
    evaluates both cannot choose between them and does not select the
    published graph, even where the published graph came first."""
    names = list(PARAMETER_CELL.variables)
    monkeypatch.setattr(
        experiment_chambers,
        "DagScorer",
        _tying_scorer(names.index("red"), names.index("green")),
    )
    # A price added per edge would break the tie.
    plan = SearchPlan(SEARCH_CRITERIA[1], (MH_UNIFORM, GREEDY))
    assert plan.criterion.factor == 1
    config = search_config(
        (plan,), synthetic, cell=PARAMETER_CELL, subsamples=2, budget=64
    )
    arrays, record = run_search(config, 1, data=synthetic)
    assert record["failures"] == []

    def measure(name):
        return arrays["measures"][:, 0, :, SEARCH_MEASURES.index(name)]

    ties = measure("chosen_ties")
    first = np.all(
        arrays["choice"][:, 0] == arrays["true_mask"][:, None], axis=-1
    )
    np.testing.assert_array_equal(measure("exact"), first & (ties == 1))
    tied = first & (ties > 1)
    assert tied.any()
    # The truth at distance 0 and every other tied graph at 1 or more.
    assert np.all(measure("hamming")[tied] >= (ties[tied] - 1) / ties[tied])
    table = search_tables(arrays, record, config)[0]
    unique, minimisers = (
        arrays["reference"][:, 0, REFERENCE_MEASURES.index(name)]
        for name in ("unique", "minimisers")
    )
    assert table.rows[0][3:5] == [
        f"{np.mean(unique):.3f}",
        f"{np.mean(minimisers > 1):.3f}",
    ]
    for number, row in enumerate(table.rows[1:]):
        assert row[3:5] == [
            f"{np.mean(first[:, number] & (ties[:, number] == 1)):.3f}",
            f"{np.mean(ties[:, number] > 1):.3f}",
        ]


def test_the_work_at_the_first_hit_is_counted_by_the_scorer(
    synthetic, monkeypatch
):
    """The computations at the first hit are the local computations of
    the scorer up to the first graph that reaches the exact minimum, not
    the number of graphs evaluated: with every computation counted a
    thousand times, they are whole thousands."""

    class Thousandfold(DagScorer):
        @property
        def computation_count(self):
            return 1000 * super().computation_count

    monkeypatch.setattr(experiment_chambers, "DagScorer", Thousandfold)
    plan = SearchPlan(SEARCH_CRITERIA[1], (MH_UNIFORM, GREEDY))
    config = search_config(
        (plan,), synthetic, cell=PARAMETER_CELL, subsamples=2, budget=64
    )
    arrays, record = run_search(config, 1, data=synthetic)
    assert record["failures"] == []

    def measure(name):
        return arrays["measures"][:, 0, :, SEARCH_MEASURES.index(name)]

    hit = measure("hit_evaluations") <= config.budget
    assert hit.any()
    work = measure("hit_computations")[hit]
    assert np.all(work % 1000 == 0) and np.all(work >= 1000)
    assert np.all(work <= measure("computations")[hit])
    assert np.isnan(measure("hit_computations")[~hit]).all()


def test_tables_are_built_from_the_stored_arrays(runs):
    _, (arrays, record), _ = runs
    tables = chambers_tables([("chambers_test", arrays, record)])
    assert all(markdown(table) for table in tables)
    unique = arrays["measures"][:, :, EXACT_MEASURES.index("unique")]
    for column, row in enumerate(tables[0].rows):
        assert row[0] == record["criteria"][column]
        assert row[1] == f"{unique[:, column].mean():.3f}"
    pairs = tables[2]
    assert pairs.rows[0][0] == "pooled + W vs pooled + 2γ"
    first = unique[:, record["criteria"].index("pooled + W")] == 1
    second = unique[:, record["criteria"].index("pooled + 2γ")] == 1
    expected = f"{int(np.sum(first & ~second))}:{int(np.sum(~first & second))}"
    assert pairs.rows[0][1].startswith(expected)


def _doctored(arrays, failed, values):
    """Copies of ``arrays`` with the cells ``failed`` ((key, index), ...)
    flagged failed and ``values`` ((key, index, value), ...) written, as a
    failed run with values left over from an earlier step would hold."""
    found = {name: np.array(item, copy=True) for name, item in arrays.items()}
    for key, at in failed:
        found[key][at] = True
    for key, at, value in values:
        found[key][at] = value
    return found


def test_a_failed_criterion_is_no_success_and_paired_outcomes_have_no_test(
    runs,
):
    """A share counts a failed run as no success, a mean leaves it out,
    and a paired comparison of the outcomes gives the discordant counts
    alone, a failure counting as wrong."""
    _, (arrays, record), _ = runs
    first, second = (record["criteria"].index(name) for name in PAIRS[0])
    unique, among, minimisers, colours = (
        EXACT_MEASURES.index(name)
        for name in ("unique", "among", "minimisers", "colours_right")
    )
    # The first criterion failed on subsample 0, whose stale values say it
    # was right there; the second criterion is wrong on both subsamples.
    doctored = _doctored(
        arrays,
        [("failed", (0, first))],
        [
            ("measures", (slice(None), first, unique), 1.0),
            ("measures", (slice(None), first, among), 1.0),
            ("measures", (0, first, minimisers), 99.0),
            ("measures", (1, first, minimisers), 3.0),
            ("measures", (0, first, colours), 1.0),
            ("measures", (1, first, colours), 0.5),
            ("measures", (slice(None), second, unique), 0.0),
        ],
    )
    tables = chambers_tables([("chambers_test", doctored, record)])
    shares, colour_shares, pairs = tables[:3]
    assert shares.rows[first][1] == "0.500 [1 failed]"
    assert colour_shares.rows[first][1] == "0.250 [1 failed]"
    cell = next(t for t in tables if t.title.startswith("Family IV, test"))
    names = [name for name, _, _ in CRITERIA_COLUMNS]
    row = cell.rows[first]
    assert row[1 + names.index("unique")] == "0.500 [1 failed]"
    assert row[1 + names.index("among")] == "0.500 [1 failed]"
    assert row[1 + names.index("minimisers")] == "3.00 [1]"
    truth_loss, minimum = (
        EXACT_MEASURES.index(name) for name in ("truth_loss", "minimum")
    )
    gap = doctored["measures"][1, first, [truth_loss, minimum]] @ [1, -1]
    assert row[-2] == f"{gap:.2f} / {gap:.2f} [1]"
    assert row[-1] == 1
    # Only the first is right on subsample 1, both are wrong on 0.
    assert pairs.rows[0][0] == f"{PAIRS[0][0]} vs {PAIRS[0][1]}"
    assert pairs.rows[0][1] == "1:0"
    texts = [str(c) for t in tables for r in t.rows for c in r]
    assert not any("p=" in text for text in texts)


def test_a_failed_search_is_no_success_in_a_share(searches):
    """The shares of a search count a failed run as no success, the other
    cells are over the runs that finished; so is the exact minimum."""
    config, (arrays, record), _ = searches
    hits, exact, ties, chosen, distinct, capped, evaluations = (
        SEARCH_MEASURES.index(name)
        for name in (
            "hit_evaluations",
            "exact",
            "chosen_ties",
            "chosen_minimiser",
            "distinct",
            "capped",
            "evaluations",
        )
    )
    unique, minimisers = (
        REFERENCE_MEASURES.index(name) for name in ("unique", "minimisers")
    )
    # The first method of the first plan failed on subsample 0 and the
    # exact minimum of the second plan failed there; both leave values
    # that would count as right, or as no tie.
    doctored = _doctored(
        arrays,
        [("failed", (0, 0, 0)), ("reference_failed", (0, 1))],
        [
            ("measures", (slice(None), 0, 0, hits), 1.0),
            ("measures", (slice(None), 0, 0, exact), 1.0),
            ("measures", (0, 0, 0, ties), 1.0),
            ("measures", (1, 0, 0, ties), 2.0),
            ("measures", (0, 0, 0, chosen), 1.0),
            ("measures", (1, 0, 0, chosen), 0.0),
            ("measures", (0, 0, 0, distinct), 50.0),
            ("measures", (1, 0, 0, distinct), 7.0),
            ("measures", (0, 0, 0, capped), 1.0),
            ("measures", (1, 0, 0, capped), 0.0),
            ("measures", (0, 0, 0, evaluations), 64.0),
            ("measures", (1, 0, 0, evaluations), 41.0),
            ("reference", (slice(None), 1, unique), 1.0),
            ("reference", (0, 1, minimisers), 1.0),
            ("reference", (1, 1, minimisers), 3.0),
        ],
    )
    tables = search_tables(doctored, record, config)
    method = config.plans[0].methods[0]
    assert method.kind in SAMPLING_KINDS
    edges = calibration(
        doctored["sample_edges"][[1], 0, 0], doctored["true_mask"][[1]]
    )
    assert tables[0].rows[1] == [
        method.name,
        "0.500 [1 failed]",
        "1 [1]",
        "0.500 [1 failed]",
        "1.000 [1]",
        "0.000 [1 failed]",
        f"{edges.brier:.4f} / {edges.expected_error:.4f} [1] (kept states)",
        "7.0 [1]",
        "41 [1]",
        "0.00 [1]",
        1,
    ]
    assert tables[1].rows[0][3:] == (
        ["0.500 [1 failed]", "1.000 [1]"] + ["—"] * 5 + [1]
    )
    assert all(len(row) == len(SEARCH_COLUMNS) for row in tables[0].rows)
    assert "among the graphs it evaluated, at most B" in tables[0].notes[0]


def test_the_medians_of_counts_in_a_search_keep_their_half(searches):
    """The median of first hits 1 and 2 is 1.5, which rounding would print
    as 2; the median of the distinct graphs evaluated, below B for a run
    stopped by the cap, keeps its half too. A count that is not a whole
    number is refused."""
    config, (arrays, record), _ = searches
    hits, evaluations = (
        SEARCH_MEASURES.index(name)
        for name in ("hit_evaluations", "evaluations")
    )
    doctored = _doctored(
        arrays,
        [],
        [
            ("measures", (0, 0, 1, hits), 1.0),
            ("measures", (1, 0, 1, hits), 2.0),
            ("measures", (0, 0, 1, evaluations), 40.0),
            ("measures", (1, 0, 1, evaluations), 41.0),
            ("measures", (slice(None), 0, 2, hits), 3.0),
            ("measures", (slice(None), 0, 2, evaluations), 64.0),
        ],
    )
    assert not doctored["failed"][:, 0, 1:3].any()
    rows = search_tables(doctored, record, config)[0].rows
    first, evaluated = (
        SEARCH_COLUMNS.index(name)
        for name in (
            "evaluations to the first hit, median",
            "distinct graphs evaluated, median",
        )
    )
    assert [rows[2][first], rows[2][evaluated]] == ["1.5", "40.5"]
    assert [rows[3][first], rows[3][evaluated]] == ["3", "64"]
    for name in (hits, evaluations):
        broken = _doctored(doctored, [], [("measures", (0, 0, 1, name), 7.5)])
        with pytest.raises(ValueError, match="not a whole number"):
            search_tables(broken, record, config)


def test_configurations_refuse_what_they_cannot_run():
    plans = _plans()
    other = (replace(plans[0], methods=(MH_UNIFORM, GREEDY)),) + plans[1:]
    with pytest.raises(ValueError, match="same methods"):
        SearchConfig(other)
    with pytest.raises(ValueError, match="starting graphs"):
        SearchConfig(plans, budget=GA_CROSSOVER.members)
    with pytest.raises(ValueError, match="distinct names"):
        CriteriaConfig(criteria=(CRITERIA[0], CRITERIA[0]))
    with pytest.raises(ValueError, match="has 200"):
        CriteriaConfig(subsamples=201)
    tuned = {False: (GA_CROSSOVER,), True: (GA_DIFFUSION,)}
    found = search_plans(tuned)
    assert [p.criterion.hidden for p in found] == [True, False]
    assert found[0].methods[3] is GA_DIFFUSION
    assert found[1].methods[3] is GA_CROSSOVER


def test_the_family_has_a_seed_code_of_its_own():
    rng = stream(experiment_chambers.SEED, FAMILY, 0, 2)
    expected = np.random.default_rng(
        [experiment_chambers.SEED, experiment_chambers.FAMILY_CODE, 0, 2]
    )
    assert rng.random() == expected.random()


def _imported_files(path):
    """Source files of this repository that a module imports."""
    packages = ("dagselect", "graphmh", "eqgraph", "emlab")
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


def _hashed(module):
    """The sources a module imports, and theirs, relative to ``src``."""
    seen, waiting = set(), [SOURCE_ROOT / module]
    while waiting:
        current = waiting.pop()
        if current not in seen:
            seen.add(current)
            waiting.extend(_imported_files(current))
    return {
        str(path.relative_to(SOURCE_ROOT))
        for path in seen
        if path.name != "__init__.py"
    }


def test_fingerprint_hashes_every_imported_source():
    found = _hashed("dagselect/experiment_chambers.py")
    assert found == set(SOURCES)
    assert (
        CriteriaConfig.sources
        == SearchConfig.sources
        == PriceConfig.sources
        == SOURCES
    )
    assert "dagselect/experiment_chambers_tables.py" not in found


needs_real = pytest.mark.skipif(
    REAL is None, reason=f"{ENVIRONMENT} does not name the extracted data"
)


@needs_real
def test_real_subsamples_of_every_cell():
    for cell in CELLS:
        dataset = subsample_dataset(cell, 0, Path(REAL))
        assert len(dataset.regimes) == len(cell.experiments) + 1
        assert dataset.regimes[0].size == cell.observational
        assert dataset.true_adjacency.sum() == 3 * (len(cell.variables) - 3)
    main = subsample_dataset(MAIN, 3, Path(REAL))
    colours = subsample_dataset(CELLS[1], 3, Path(REAL))
    for a, b in zip(colours.regimes, main.regimes):
        np.testing.assert_array_equal(a.samples, b.samples)


# Part 3: pi over every DAG, and the samplers once more.


@pytest.mark.parametrize("count", [2, 3, 4, 5])
def test_layers_give_every_dag_once(count):
    space = full_space(count)
    expected = enumerated_dags(space)
    rows = dag_rows(expected, edge_masks(space, layered_dags(count)))
    assert sorted(rows.tolist()) == list(range(len(expected)))
    assert len(expected) == {2: 3, 3: 25, 4: 543, 5: 29_281}[count]


def test_six_nodes_give_3781503_dags_once():
    dags = layered_dags(6)
    assert len(dags) == 3_781_503 and not dags.flags.writeable
    codes = sum(
        dags[:, node].astype(np.int64) << 6 * node for node in range(6)
    )
    assert len(np.unique(codes)) == len(dags)
    for node in range(6):
        assert not np.any(dags[:, node] >> node & 1)
    space = full_space(6)
    assert space.is_acyclic(edge_masks(space, dags[::1009])).all()
    with pytest.raises(ValueError, match="1 to 6 nodes"):
        layered_dags(7)


def _criterion(space, scores):
    """``ExactCriterion`` of local scores given by (node, parents)."""
    table = {}

    def local(node, parents):
        table[node, parents] = scores(node, parents)
        return table[node, parents]

    found = exact_minimisers(space, local, limit=1000)
    return ExactCriterion(
        found.loss, found.masks, 0.0, table, found.local_evaluations
    )


def _direct(space, exact):
    """pi of ``exact`` over ``graphs.all_dags``."""
    dags = enumerated_dags(space)
    losses = exact.losses(space, dags)
    weights = np.exp(-(losses - losses.min()))
    return dags, losses, weights / weights.sum()


@pytest.mark.parametrize("shift", [0.0, -4000.0])
def test_pi_is_that_of_a_direct_enumeration(shift):
    space = full_space(4)
    rng = np.random.default_rng(5)
    scores = {}
    for node in range(4):
        others = [n for n in range(4) if n != node]
        for size in range(4):
            for chosen in _subsets(others, size):
                scores[node, chosen] = shift / 4 + rng.normal()
    exact = _criterion(space, lambda node, parents: scores[node, parents])
    dags, losses, pi = _direct(space, exact)
    found = exact_target(space, exact, dags[17])
    np.testing.assert_allclose(
        found["edge_probability"], pi @ dags, atol=1e-12
    )
    assert found["truth_probability"] == pytest.approx(pi[17], rel=1e-9)
    assert found["minimiser_probability"] == pytest.approx(pi.max(), rel=1e-9)
    positive = pi[pi > 0]
    entropy = -np.sum(positive * np.log(positive))
    assert found["entropy"] == pytest.approx(entropy, rel=1e-9)
    held = np.cumsum(np.sort(pi)[::-1])
    assert found["holding"] == [
        int(np.argmax(held >= level)) + 1 for level in MASS_LEVELS
    ]
    assert found["holding"][0] < found["holding"][-1]
    assert found["minimisers"] == 1
    assert found["minimum"] == pytest.approx(losses.min(), rel=1e-12)


def _subsets(items, size):
    if size == 0:
        return [()]
    return [
        (first,) + rest
        for at, first in enumerate(items)
        for rest in _subsets(items[at + 1 :], size - 1)
    ]


def _tied_criterion():
    """Three nodes where 0 -> 1 and 1 -> 0 tie at the minimum."""
    space = full_space(3)

    def scores(node, parents):
        if not parents:
            return 0.0
        return -1.0 if {node, *parents} == {0, 1} else 1.0

    return space, _criterion(space, scores)


def test_pi_with_tied_minimisers():
    space, exact = _tied_criterion()
    dags, _, pi = _direct(space, exact)
    assert len(exact.masks) == 2
    found = exact_target(space, exact, exact.masks[1])
    assert found["minimisers"] == 2
    first = dag_rows(dags, exact.masks[:1])[0]
    assert found["minimiser_probability"] == pytest.approx(pi[first])
    assert found["truth_probability"] == pytest.approx(pi[first])
    np.testing.assert_allclose(
        found["edge_probability"], pi @ dags, atol=1e-12
    )


def test_pi_must_find_the_exact_minimum_and_its_minimisers():
    space, exact = _tied_criterion()
    truth = exact.masks[0]
    lower = replace(exact, minimum=exact.minimum - 1.0)
    with pytest.raises(RuntimeError, match="is not the exact minimum"):
        exact_target(space, lower, truth)
    with pytest.raises(RuntimeError, match="ties 2 DAGs"):
        exact_target(space, replace(exact, masks=exact.masks[:1]), truth)
    lacking = dict(exact.table)
    del lacking[2, (0, 1)]
    with pytest.raises(ValueError, match="node 2 lack a set"):
        exact_target(space, replace(exact, table=lacking), truth)
    admissible = ~np.eye(3, dtype=bool)
    admissible[2, 0] = False
    with pytest.raises(ValueError, match="every ordered pair"):
        exact_target(EdgeSpace.from_admissible(admissible), exact, truth)


def _sampler_plans():
    methods = (MH_UNIFORM, MH_LOCALLY_BALANCED, POPULATION_MH, GREEDY)
    return tuple(SearchPlan(c, methods) for c in SEARCH_CRITERIA)


@pytest.fixture(scope="module")
def gibbs_runs(synthetic):
    config = search_config(
        _sampler_plans(),
        synthetic,
        cell=PARAMETER_CELL,
        subsamples=2,
        budget=64,
    )
    search = run_search(config, 1, data=synthetic)
    gibbs = GibbsConfig(config)
    return (
        config,
        search,
        run_gibbs(gibbs, 1, data=synthetic),
        run_gibbs(gibbs, 2, data=synthetic),
    )


def test_part_3_weighs_pi_and_repeats_part_2(gibbs_runs, runs, synthetic):
    config, search, (arrays, record), (pooled, pooled_record) = gibbs_runs
    assert record["failures"] == [] and record == pooled_record
    for name in arrays:
        np.testing.assert_array_equal(arrays[name], pooled[name], name)
    assert record["samplers"] == [
        m.name for m in _sampler_plans()[0].methods[:3]
    ]
    _, criteria, _ = runs
    check_gibbs((arrays, record), search, criteria)
    kept = arrays["chain_kept"]
    # Four chains of MH, eight members of population MH; with this budget
    # a chain of the locally balanced proposal may get no step.
    assert (kept[:, :, 0, :4] > 0).all() and (kept[:, :, :2, 4:] == 0).all()
    assert (kept[:, :, 2] > 0).all() and (kept[:, :, 1, :4] == 0).any()
    np.testing.assert_array_equal(
        np.isnan(arrays["chain_edges"]).all(axis=-1), kept == 0
    )
    np.testing.assert_allclose(
        np.nansum(arrays["chain_edges"] * kept[..., None], axis=3)
        / kept.sum(axis=3)[..., None],
        arrays["pooled_edges"],
        atol=1e-12,
    )
    # pi of the hidden criterion on subsample 1, enumerated directly.
    criterion = config.plans[0].criterion
    dataset = subsample_dataset(PARAMETER_CELL, 1, synthetic)
    scorer = scorer_of(dataset, criterion, config.seed, 1)
    exact = exact_criterion(scorer, criterion, config.minimiser_limit)
    dags, _, pi = _direct(dataset.space, exact)
    np.testing.assert_allclose(
        arrays["edge_probability"][1, 0], pi @ dags, atol=1e-12
    )
    changes = {
        "minimum": (0, 1, 1.0),
        "pooled_edges": (1, 0, 2, 3, 0.25),
        "evaluations": (0, 1, 0, 1),
    }
    for name, (*at, change) in changes.items():
        spoiled = dict(arrays)
        spoiled[name] = arrays[name].copy()
        spoiled[name][tuple(at)] += change
        with pytest.raises(ValueError, match="not the"):
            check_gibbs((spoiled, record), search, criteria)


def test_tables_of_part_3(gibbs_runs, runs):
    config, (found, found_record), gibbs, _ = gibbs_runs
    arrays, record = gibbs
    _, criteria, _ = runs
    tables = chambers_tables(
        [("chambers_test", *criteria)], (found, found_record, config), gibbs
    )
    assert all(markdown(table) for table in tables)
    gaps = [t for t in tables if "edge frequencies of each method" in t.title]
    assert len(gaps) == 2 and record["criteria"][0] in gaps[0].title
    gap = np.abs(
        found["sample_edges"][:, 0, 0] - arrays["edge_probability"][:, 0]
    )
    largest = gap.max(axis=1)
    assert gaps[0].rows[0][1:4] == [
        f"{np.median(largest):.3f}",
        f"{np.percentile(largest, 90):.3f}",
        f"{np.median(gap.mean(axis=1)):.3f}",
    ]
    greedy = np.abs(
        found["final_edges"][:, 1, 3] - arrays["edge_probability"][:, 1]
    )
    assert gaps[1].rows[3][1] == f"{np.median(greedy.max(axis=1)):.3f}"
    brier = next(t for t in tables if t.title.endswith("Brier / ECE"))
    exact = calibration(arrays["edge_probability"][:, 1], arrays["true_mask"])
    assert brier.rows[0][2] == (
        f"{exact.brier:.4f} / {exact.expected_error:.4f}"
    )
    chains = next(t for t in tables if "and their chains" in t.title)
    for row, (plan, sampler) in zip(
        chains.rows, [(p, s) for p in range(2) for s in range(3)]
    ):
        frequencies = found["sample_edges"][:, plan, sampler]
        far = np.flatnonzero(
            np.abs(frequencies - arrays["edge_probability"][:, plan]).max(1)
            > EDGE_GAP
        )
        assert row[2] == f"{len(far)} of 2"
        apart = every = 0
        for index in far:
            started = arrays["chain_kept"][index, plan, sampler] > 0
            each = arrays["chain_edges"][index, plan, sampler][started]
            apart += (each.max(axis=0) - each.min(axis=0)).max() > EDGE_GAP
            alone = each - arrays["edge_probability"][index, plan]
            every += np.abs(alone).max(axis=1).min() > EDGE_GAP
        assert row[3:5] == [apart, every]
        assert len(far) == 0 or row[5] != "n/a"
    assert any(row[2] != "0 of 2" for row in chains.rows)
    with pytest.raises(ValueError, match="read against part 2"):
        chambers_tables([("chambers_test", *criteria)], None, gibbs)


def test_the_spread_between_chains_is_a_median_over_the_far_subsamples(
    gibbs_runs,
):
    """Three subsamples on which the first sampler is far from pi, its
    chains apart by 0.2, 0.3 and 0.9 on one edge: the median is 0.3, where
    a mean would give 0.467."""
    config, (found, _), (arrays, record), _ = gibbs_runs
    # The third subsample is a copy of the first.
    found, arrays = (
        {name: np.concatenate([value, value[:1]]) for name, value in a.items()}
        for a in (found, arrays)
    )
    found["index"] = arrays["index"] = np.arange(3)
    probability = arrays["edge_probability"][:, 0]
    found["sample_edges"][:, 0, 0] = np.where(probability > 0.5, 0.0, 1.0)
    chains = arrays["chain_edges"][:, 0, 0]
    chains[arrays["chain_kept"][:, 0, 0] > 0] = 0.05
    assert (arrays["chain_kept"][:, 0, 0, 0] > 0).all()
    chains[:, 0, 0] = 0.05 + np.array([0.2, 0.3, 0.9])
    table = next(
        t
        for t in gibbs_tables(arrays, record, found, config)
        if "and their chains" in t.title
    )
    row = table.rows[0]
    assert row[:2] == [record["criteria"][0], record["samplers"][0]]
    assert row[2:4] == ["3 of 3", 3] and row[5] == "0.300"


def _part_3_with_failures(gibbs_runs):
    """The tables of part 3 after pi of the second plan failed on
    subsample 0, and the first method of the first plan failed there in
    part 2; with the arrays they read."""
    config, (found, _), (arrays, record), _ = gibbs_runs
    arrays = _doctored(arrays, [("failed", (0, 1))], [])
    found = _doctored(found, [("failed", (0, 0, 0))], [])
    return gibbs_tables(arrays, record, found, config), arrays, found, config


def test_the_dags_holding_pi_show_the_number_of_subsamples(gibbs_runs):
    tables, arrays, _, _ = _part_3_with_failures(gibbs_runs)
    target = tables[0]
    (at,) = [
        number
        for number, title in enumerate(target.columns)
        if title.startswith("DAGs holding")
    ]
    holding = arrays["holding"][1, 1]
    assert target.rows[1][at] == (
        " / ".join(f"{value:g} ({value})" for value in holding) + " [1]"
    )
    assert "[" not in target.rows[0][at]


def test_the_90th_percentile_of_the_gaps_shows_the_number_of_subsamples(
    gibbs_runs,
):
    tables, arrays, found, config = _part_3_with_failures(gibbs_runs)
    first, second = tables[1:3]
    at = first.columns.index("largest |f − p|, 90th percentile")
    for plan, table, marked in ((0, first, [0]), (1, second, [0, 1, 2, 3])):
        for column, method in enumerate(config.plans[plan].methods):
            sampled = method.kind in SAMPLING_KINDS
            edges = found["sample_edges" if sampled else "final_edges"]
            gap = np.abs(
                edges[:, plan, column] - arrays["edge_probability"][:, plan]
            ).max(axis=1)
            if column in marked:
                expected = f"{gap[1]:.3f} [1]"
            else:
                expected = f"{np.percentile(gap, 90):.3f}"
            assert table.rows[column][at] == expected, (plan, method.name)


def test_the_calibration_of_part_3_shows_the_number_of_subsamples(
    gibbs_runs,
):
    tables, arrays, found, _ = _part_3_with_failures(gibbs_runs)
    brier = tables[3]
    truth = found["true_mask"]

    def cell(probabilities, rows):
        pooled = calibration(probabilities, truth[rows])
        return f"{pooled.brier:.4f} / {pooled.expected_error:.4f}"

    probability = arrays["edge_probability"]
    assert brier.rows[0][1:] == [
        cell(probability[:, 0], [0, 1]),
        cell(probability[[1], 1], [1]) + " [1]",
    ]
    assert brier.rows[1][1:] == [
        cell(found["sample_edges"][[1], 0, 0], [1]) + " [1]",
        cell(found["sample_edges"][:, 1, 0], [0, 1]),
    ]


def test_part_3_refuses_what_it_cannot_weigh():
    plans = tuple(SearchPlan(c, (GREEDY,)) for c in SEARCH_CRITERIA)
    with pytest.raises(ValueError, match="no sampler"):
        GibbsConfig(SearchConfig(plans))
    channels = SearchConfig(_sampler_plans(), cell=CELLS[3], subsamples=1)
    with pytest.raises(ValueError, match="at most 6 nodes"):
        GibbsConfig(channels)


def test_part_3_hashes_every_imported_source():
    found = _hashed("dagselect/experiment_chambers_gibbs.py")
    assert (
        found
        == set(GIBBS_SOURCES)
        == set(SOURCES) | {"dagselect/experiment_chambers_gibbs.py"}
    )
    assert GibbsConfig.sources == GIBBS_SOURCES


# Part 4: the price of an edge.


@pytest.fixture(scope="module")
def prices(synthetic):
    """Part 4 on the two subsamples of ``runs`` (False) and on two tuning
    subsamples (True), each as (arrays, record, config)."""
    found = {}
    for tuning in (False, True):
        config = price_config(
            PARAMETER_CELL, synthetic, tuning=tuning, subsamples=2
        )
        found[tuning] = (*run_prices(config, 1, data=synthetic), config)
    return found


# The columns of part 4 that are criteria of part 1.
REPEATS = {
    "observational ×1": "observational",
    "pooled ×1": "pooled",
    "pooled ×2": "pooled + 2γ",
    "pooled + W": "pooled + W",
    "regime ×1": "regime",
    "regime ×2": "regime + 2γ",
    "regime + W": "regime + W",
    "pooled ×1, hidden": "pooled, hidden",
    "pooled + W, hidden": "pooled + W, hidden",
    "regime ×1, hidden": "regime, hidden",
    "regime ×2, hidden": "regime + 2γ, hidden",
    "regime + W, hidden": "regime + W, hidden",
}


def test_part_4_runs_every_likelihood_at_every_price_of_the_grid():
    config = PriceConfig()
    # The baselines take their prices from the same object (their tests
    # check their side), so neither side has more prices to choose from.
    assert config.factors is PRICE_FACTORS
    assert (config.seed, config.count) == (experiment_chambers.SEED, 200)
    tuning = PriceConfig(tuning=True)
    assert (tuning.seed, tuning.count) == (TUNING_SEED, TUNING_SUBSAMPLES)
    assert tuning.seed != config.seed
    names = [criterion.name for criterion in config.criteria]
    assert len(names) == len(PRICE_LIKELIHOODS) * (len(PRICE_FACTORS) + 1)
    assert names[: len(PRICE_FACTORS) + 1] == [
        f"observational ×{factor:g}" for factor in PRICE_FACTORS
    ] + ["observational + W"]
    assert names[-1] == "regime + W, hidden"
    assert [c.factor for c in config.criteria[: len(PRICE_FACTORS)]] == list(
        PRICE_FACTORS
    )
    # Every cell, "channels" too: none is left out on its results.
    assert [cell.key for cell in price_cells()] == [
        "main",
        "colours",
        "large",
        "channels",
    ]
    with pytest.raises(ValueError, match="must increase"):
        PriceConfig(factors=(1.0, 3.0, 2.0))
    with pytest.raises(ValueError, match="must hold 1 and 2"):
        PriceConfig(factors=(1.0, 3.0))
    with pytest.raises(ValueError, match="30 subsamples"):
        PriceConfig(tuning=True, subsamples=31)
    with pytest.raises(ValueError, match="200 subsamples"):
        PriceConfig(subsamples=201)
    with pytest.raises(ValueError, match="positive"):
        PRICE_LIKELIHOODS[1].at(0.0)


def test_every_likelihood_of_part_1_runs_at_every_price():
    """Each likelihood that a criterion of part 1 takes, with the targets
    as it sees them, is a column of part 4 at every price of the grid and
    with W, so that each is a row of the joint table at every price; and
    every criterion of part 1 is one of those columns."""
    columns = PriceConfig().criteria
    plain = {
        (criterion.options, criterion.hidden)
        for criterion in CRITERIA
        if criterion.factor == 1 and criterion.options.stability_weight == 0
    }
    assert len(plain) == 5
    for options, hidden in plain:
        stable = replace(options, stability_weight=1.0)
        assert [
            c.factor
            for c in columns
            if (c.options, c.hidden) == (options, hidden)
        ] == list(PRICE_FACTORS)
        assert [
            c.factor
            for c in columns
            if (c.options, c.hidden) == (stable, hidden)
        ] == [1.0]
    names = set(part_one_names(columns)) - {None}
    assert names == {criterion.name for criterion in CRITERIA}


def test_prices_at_bic_and_twice_it_repeat_part_1(prices, runs):
    _, (stored, stored_record), _ = runs
    arrays, record, _ = prices[False]
    assert record["failures"] == [] and record["tuning"] is False
    named = dict(zip(record["criteria"], record["part_1"]))
    assert {c: n for c, n in named.items() if n is not None} == REPEATS
    np.testing.assert_array_equal(arrays["digest"], stored["digest"])
    for column, name in REPEATS.items():
        mine = record["criteria"].index(column)
        theirs = stored_record["criteria"].index(name)
        for values in ("failed", "measures", "first_minimiser"):
            np.testing.assert_array_equal(
                arrays[values][:, mine], stored[values][:, theirs], column
            )
    check_prices((arrays, record), (stored, stored_record))


def test_a_part_4_that_departs_from_part_1_stops_the_tables(prices, runs):
    _, (stored, stored_record), _ = runs
    arrays, record, _ = prices[False]
    part_1 = (stored, stored_record)
    column = record["criteria"].index("regime ×2, hidden")
    spoiled = {**arrays, "measures": arrays["measures"].copy()}
    at = (1, column, EXACT_MEASURES.index("price"))
    spoiled["measures"][at] = np.nextafter(spoiled["measures"][at], np.inf)
    with pytest.raises(ValueError, match="×2, hidden of part 4 differs"):
        check_prices((spoiled, record), part_1)
    failing = {**arrays, "failed": arrays["failed"].copy()}
    failing["failed"][0, column] = True
    turned = {**arrays, "first_minimiser": ~arrays["first_minimiser"]}
    for other in (failing, turned):
        with pytest.raises(ValueError, match="differs from"):
            check_prices((other, record), part_1)
    swapped = {**arrays, "digest": arrays["digest"][::-1].copy()}
    with pytest.raises(ValueError, match="different subsamples"):
        check_prices((swapped, record), part_1)
    fewer = {name: values[:1] for name, values in stored.items()}
    with pytest.raises(ValueError, match=r"lacks the subsamples \[1\]"):
        check_prices((arrays, record), (fewer, stored_record))
    tuning_arrays, tuning_record, _ = prices[True]
    with pytest.raises(ValueError, match="not on the subsamples"):
        check_prices((tuning_arrays, tuning_record), part_1)


def test_every_price_has_the_minimum_of_the_enumeration(prices, synthetic):
    for arrays, record, config in prices.values():
        assert record["failures"] == [] and record["seed"] == config.seed

        def measure(name, arrays=arrays):
            return arrays["measures"][:, :, EXACT_MEASURES.index(name)]

        for row, index in enumerate(arrays["index"].tolist()):
            dataset = subsample_dataset(
                PARAMETER_CELL, index, synthetic, config.seed
            )
            assert arrays["digest"][row] == dataset_digest(dataset)
            truth = np.array(dataset.true_mask)
            scored = {}
            for column, criterion in enumerate(config.criteria):
                key = (criterion.options, criterion.hidden)
                if key not in scored:
                    scored[key] = _losses(
                        dataset, criterion, index, config.seed
                    )
                dags, losses, gamma = scored[key]
                price = (criterion.factor - 1.0) * gamma
                losses = losses + price * dags.sum(axis=1)
                best = minimisers(losses)
                assert measure("price")[row, column] == pytest.approx(
                    price, rel=1e-12, abs=1e-12
                )
                assert measure("minimum")[row, column] == pytest.approx(
                    losses.min(), rel=1e-12
                )
                assert measure("minimisers")[row, column] == best.sum()
                np.testing.assert_array_equal(
                    arrays["first_minimiser"][row, column], dags[best][0]
                )
                on_truth = np.all(dags == truth, axis=1)
                assert measure("unique")[row, column] == (
                    best[on_truth][0] and best.sum() == 1
                )


def test_tuning_subsamples_are_other_draws_from_the_same_recordings(prices):
    evaluation, tuning = prices[False], prices[True]
    assert tuning[1]["seed"] == TUNING_SEED and tuning[1]["tuning"] is True
    assert evaluation[1]["seed"] == experiment_chambers.SEED
    np.testing.assert_array_equal(tuning[0]["index"], [0, 1])
    drawn = set(evaluation[0]["digest"].tolist())
    assert len(drawn) == 2 and "" not in drawn
    assert not drawn & set(tuning[0]["digest"].tolist())


@needs_real
def test_real_tuning_subsamples_are_not_evaluation_subsamples():
    data = Path(REAL)
    for cell in price_cells():
        drawn = {}
        for tuning in (False, True):
            config = PriceConfig(cell, tuning=tuning)
            drawn[tuning] = {
                dataset_digest(subsample_dataset(cell, i, data, config.seed))
                for i in range(config.count)
            }
            assert len(drawn[tuning]) == config.count, cell.key
        assert not drawn[False] & drawn[True], cell.key


def test_a_tie_keeps_the_default_price_and_then_the_order_of_the_grid():
    grid = (1.0, 2.0, 3.0)
    every = [True] * 3
    # Plain BIC is first in the grid, where the order alone would keep it.
    assert (
        choose_factor([0.5] * 3, [2.0] * 3, grid, default=2.0, ran=every)
        == 2.0
    )
    assert choose_factor([0.5] * 3, [2.0] * 3, (2.0, 1.0, 3.0), ran=every) == 1
    # The share decides first, then the distance, then the default.
    assert (
        choose_factor([0.5, 0.4, 0.6], [0.0, 0.0, 9.0], grid, ran=every) == 3
    )
    assert choose_factor([0.6] * 3, [2.0, 1.0, 1.0], grid, ran=every) == 2.0
    assert choose_factor([0.6] * 3, [2.0, 1.0, 1.0], grid, 3.0, ran=every) == 3
    # Without the default among the best, the first of them in the grid.
    assert (
        choose_factor([0.6] * 3, [2.0, 1.0, 1.0], (1.0, 3.0, 2.0), ran=every)
        == 3
    )
    # Values within rounding of each other tie.
    assert (
        choose_factor([0.5 + 1e-12, 0.5, 0.5], [2.0] * 3, grid, 2.0, ran=every)
        == 2
    )
    assert (
        choose_factor([0.5] * 3, [2.0, 2.0 + 1e-11, 2.0], grid, 2.0, ran=every)
        == 2
    )
    # A price at which the method never ran is out, whatever its values.
    assert (
        choose_factor(
            [0.9, 0.5, 0.5], [0.0] * 3, grid, ran=[False, True, True]
        )
        == 2
    )
    with pytest.raises(ValueError, match="not on the grid"):
        choose_factor([1.0, 1.0], [0.0, 0.0], (2.0, 3.0), ran=every[:2])
    with pytest.raises(ValueError, match="one share and one distance"):
        choose_factor([1.0, 0.5], [0.0], grid[:2], ran=every[:2])
    with pytest.raises(ValueError, match="missing"):
        choose_factor([np.nan, 0.5], [0.0, 0.0], grid[:2], ran=every[:2])
    # Failure counts are no flags: read as flags they would make every
    # price that failed somewhere eligible.
    with pytest.raises(ValueError, match="one flag per setting"):
        choose_factor([0.5] * 3, [2.0] * 3, grid, ran=[30, 29, 0])
    with pytest.raises(ValueError, match="No setting ran"):
        choose_factor([0.5] * 3, [2.0] * 3, grid, ran=[False] * 3)


def _curve(
    method,
    tuning,
    right,
    distance=None,
    digests=None,
    factors=None,
    index=None,
):
    """A ``PriceCurve`` made by hand on the prices 1, 2, 3, its rows the
    subsamples ``index`` (0, 1, ... by default); a wrong answer lies at
    distance 3 unless ``distance`` says otherwise."""
    right = np.array(right, dtype=bool)
    rows = len(right)
    if distance is None:
        distance = np.where(right, 0.0, 3.0)
    if index is None:
        index = np.arange(rows)
    if digests is None:
        kind = "tuning" if tuning else "evaluation"
        digests = [f"{kind} {row}" for row in index]
    return PriceCurve(
        method,
        "its answer",
        tuning,
        factors or (1.0, 2.0, 3.0),
        right,
        np.array(distance, dtype=float),
        np.zeros_like(right),
        np.asarray(index),
        np.array(digests),
    )


def test_the_price_is_chosen_on_the_tuning_subsamples_only():
    # "share": c = 3 is right most often on the tuning subsamples, c = 2
    # on the evaluation subsamples, by so much that it also wins on both
    # together. "distance": c = 2 and 3 are right equally often on the
    # tuning subsamples, where c = 3 lies nearer the truth; on the
    # evaluation subsamples c = 2 does.
    tuning = {
        "share": _curve(
            "share", True, [[0, 0, 1]] * 5 + [[0, 1, 0]] * 4 + [[0, 0, 0]]
        ),
        "distance": _curve(
            "distance",
            True,
            [[0, 1, 1]] * 5 + [[0, 0, 0]] * 5,
            [[3, 2, 1]] * 5 + [[3, 3, 2]] * 5,
        ),
    }
    evaluation = {
        "share": _curve("share", False, [[0, 1, 0]] * 40),
        "distance": _curve(
            "distance", False, [[0, 1, 1]] * 40, [[3, 0, 2]] * 40
        ),
    }
    chosen = chosen_factors(tuning, evaluation, "t")
    assert chosen == {"share": 3.0, "distance": 3.0}
    # At the declared c = 2 and plain BIC on the evaluation subsamples,
    # then the chosen c, its share on the tuning and on the evaluation
    # subsamples.
    assert choice_rows(tuning, evaluation, chosen) == [
        ["share", "1.000", "0.000", "3", "0.500", "0.000"],
        ["distance", "1.000", "0.000", "3", "0.500", "1.000"],
    ]
    with pytest.raises(ValueError, match="tuning curves only"):
        chosen_factors(evaluation, tuning, "t")
    shared = ["evaluation 7"] + [f"tuning {row}" for row in range(1, 10)]
    leaked = {
        method: replace(curve, digest=np.array(shared))
        for method, curve in tuning.items()
    }
    with pytest.raises(ValueError, match="1 tuning subsamples are evaluation"):
        chosen_factors(leaked, evaluation, "t")
    apart = {
        **tuning,
        "share": replace(
            tuning["share"],
            digest=np.array([f"other {row}" for row in range(10)]),
        ),
    }
    with pytest.raises(
        ValueError, match="share and distance hold other data as subsample 0"
    ):
        chosen_factors(apart, evaluation, "t")
    with pytest.raises(ValueError, match="other methods"):
        chosen_factors({"share": tuning["share"]}, evaluation, "t")
    regrid = {m: replace(c, factors=(1, 2, 4)) for m, c in tuning.items()}
    with pytest.raises(ValueError, match="other factors"):
        chosen_factors(regrid, evaluation, "t")


def test_a_failure_is_a_wrong_answer_at_the_largest_distance():
    right = np.array([[True, True], [True, False]])
    distance = np.array([[0.0, 0.0], [0.0, 2.0]])
    failed = np.array([[False, True], [False, False]])
    arrays = {"index": np.arange(2), "digest": np.array(["a", "b"])}
    curve = price_curve(
        "m", "its answer", True, (1, 2), (right, distance, failed), 4, arrays
    )
    np.testing.assert_array_equal(curve.right, [[True, False], [True, False]])
    np.testing.assert_array_equal(curve.distance, [[0.0, 6.0], [0.0, 2.0]])
    assert curve.at(2).tolist() == [False, False]
    with pytest.raises(ValueError, match="unset"):
        replace(curve, distance=np.full((2, 2), np.nan))
    with pytest.raises(ValueError, match="one value per subsample"):
        replace(curve, right=right[:1])
    with pytest.raises(ValueError, match="one digest per subsample"):
        replace(curve, digest=np.array(["a"]))
    with pytest.raises(ValueError, match="a failure counted as right"):
        replace(curve, right=np.ones((2, 2), dtype=bool))


def test_a_method_that_never_ran_on_the_tuning_subsamples_has_no_price():
    """Failures are losses in the choice of a price, but a method that
    failed on every tuning subsample at every price has nothing to choose
    from: falling back to plain BIC would label that price chosen."""
    arrays = {
        "index": np.arange(3),
        "digest": np.array([f"tuning {row}" for row in range(3)]),
    }
    shape = (3, 3)
    failed = np.ones(shape, dtype=bool)
    never = price_curve(
        "m",
        "its answer",
        True,
        (1.0, 2.0, 3.0),
        (np.ones(shape, dtype=bool), np.zeros(shape), failed),
        4,
        arrays,
    )
    evaluation = {"m": _curve("m", False, [[0, 0, 0]] * 2)}
    with pytest.raises(
        ValueError, match="m failed on every subsample of tune_x at every"
    ):
        chosen_factors({"m": never}, evaluation, "tune_x")
    # One run that finished, right at c = 3: the other runs count as wrong
    # at the largest distance, and c = 3 is chosen.
    failed[1, 2] = False
    once = price_curve(
        "m",
        "its answer",
        True,
        (1.0, 2.0, 3.0),
        (np.ones(shape, dtype=bool), np.zeros(shape), failed),
        4,
        arrays,
    )
    assert chosen_factors({"m": once}, evaluation, "tune_x") == {"m": 3.0}


def test_a_price_at_which_the_method_never_ran_cannot_be_chosen():
    """30 tuning subsamples of two variables: plain BIC fails on all of
    them, c = 2 fails on 29 and returns the reversed arrow once. Both
    have the share 0 at the largest mean distance, 1 for two variables,
    and plain BIC would win the tie as the default although it never
    ran: the table would show a price as chosen that gave no answer."""
    arrays = {
        "index": np.arange(30),
        "digest": np.array([f"tuning {row}" for row in range(30)]),
    }
    failed = np.ones((30, 2), dtype=bool)
    failed[0, 1] = False
    distance = np.zeros((30, 2))
    distance[0, 1] = 1.0  # the reversed arrow: the one pair differs
    curve = price_curve(
        "m",
        "its answer",
        True,
        (1.0, 2.0),
        (np.zeros((30, 2), dtype=bool), distance, failed),
        2,
        arrays,
    )
    assert curve.right.mean(axis=0).tolist() == [0.0, 0.0]
    assert curve.distance.mean(axis=0).tolist() == [1.0, 1.0]
    evaluation = {"m": _curve("m", False, [[0, 0]] * 2, factors=(1.0, 2.0))}
    chosen = chosen_factors({"m": curve}, evaluation, "t")
    assert chosen == {"m": 2.0}
    assert tuning_curve_rows({"m": curve}, chosen) == [
        ["m", "0.000 / 1.00 [30 failed]", "0.000 / 1.00* [29 failed]"]
    ]


def test_a_failure_is_counted_beside_the_share_it_lowers():
    """In the tables of prices a failure is a wrong answer, as in the
    choice of the price, and their count stands beside the share."""
    right, distance = np.ones((2, 3), dtype=bool), np.zeros((2, 3))
    factors = (1.0, 2.0, 3.0)
    failed = np.zeros((2, 3), dtype=bool)
    failed[0, 1] = True
    arrays = {"index": np.arange(2), "digest": np.array(["e 0", "e 1"])}
    evaluation = {
        "m": price_curve(
            "m",
            "its answer",
            False,
            factors,
            (right, distance, failed),
            4,
            arrays,
        )
    }
    failed = np.zeros((2, 3), dtype=bool)
    failed[1, 0] = True
    arrays = {"index": np.arange(2), "digest": np.array(["t 0", "t 1"])}
    tuning = {
        "m": price_curve(
            "m",
            "its answer",
            True,
            factors,
            (right, distance, failed),
            4,
            arrays,
        )
    }
    # Plain BIC failed once on the tuning subsamples, wrong at distance 6:
    # c = 2 and c = 3 tie, and the first of them is chosen.
    chosen = chosen_factors(tuning, evaluation, "t")
    assert chosen == {"m": 2.0}
    assert tuning_curve_rows(tuning, chosen) == [
        ["m", "0.500 / 3.00 [1 failed]", "1.000 / 0.00*", "1.000 / 0.00"]
    ]
    assert evaluation_curve_rows(evaluation, chosen) == [
        ["m", "1.000", "0.500* [1 failed]", "1.000"]
    ]
    assert choice_rows(tuning, evaluation, chosen) == [
        ["m", "0.500 [1 failed]", "1.000", "2", "1.000", "0.500 [1 failed]"]
    ]


def _outcomes(part, likelihood):
    """Unique minimisers equal to the truth, and the mean distance of the
    minimisers, of a likelihood at every price of a stored part 4."""
    arrays, record, config = part
    columns = [
        record["criteria"].index(likelihood.at(factor).name)
        for factor in config.factors
    ]
    measures = arrays["measures"][:, columns]
    return (
        measures[..., EXACT_MEASURES.index("unique")] == 1,
        measures[..., EXACT_MEASURES.index("hamming")],
    )


def test_tables_of_part_4(prices, runs):
    _, part_1, _ = runs
    evaluation, tuning = prices[False], prices[True]
    cells = [(PARAMETER_CELL.key, evaluation, tuning)]
    tables = chambers_tables([("chambers_test", *part_1)], prices=cells)
    assert all(markdown(table) for table in tables)
    arrays, record, config = evaluation
    (curve,) = [t for t in tables if "at every total price" in t.title]
    (choice,) = [t for t in tables if t.title.endswith("tuning subsamples")]
    assert "repeat it, as checked" in curve.notes[0]
    assert len(curve.rows) == len(choice.rows) == len(PRICE_LIKELIHOODS)
    for row, likelihood in zip(curve.rows, config.likelihoods):
        right, distance = _outcomes(tuning, likelihood)
        assert tuning[1]["failures"] == []
        chosen = choose_factor(
            right.mean(axis=0),
            distance.mean(axis=0),
            PRICE_FACTORS,
            ran=[True] * len(PRICE_FACTORS),
        )
        right, _ = _outcomes(evaluation, likelihood)
        stable = record["criteria"].index(likelihood.with_stability().name)
        unique = arrays["measures"][:, stable, EXACT_MEASURES.index("unique")]
        assert row == [likelihood.name] + [
            f"{share:.3f}" + ("*" if factor == chosen else "")
            for factor, share in zip(PRICE_FACTORS, right.mean(axis=0))
        ] + [f"{unique.mean():.3f}"]
        (mine,) = [r for r in choice.rows if r[1] == likelihood.name]
        declared = right.mean(axis=0)[PRICE_FACTORS.index(2.0)]
        assert mine[:3] == [
            PARAMETER_CELL.key,
            likelihood.name,
            f"{declared:.3f}",
        ]
        assert mine[4] == f"{chosen:g}"
    alone = chambers_tables([], prices=cells)
    assert "not checked against it" in alone[0].notes[0]


def test_the_tables_take_the_price_from_the_tuning_part(prices):
    """Without part 1 the parts can be doctored: the tuning subsamples
    favour c = 5 alone, the evaluation subsamples c = 1."""

    def favouring(part, favoured):
        arrays, record, config = part
        measures = arrays["measures"].copy()
        unique = EXACT_MEASURES.index("unique")
        hamming = EXACT_MEASURES.index("hamming")
        for likelihood in config.likelihoods:
            for factor in config.factors:
                column = record["criteria"].index(likelihood.at(factor).name)
                right = float(factor == favoured)
                measures[:, column, unique] = right
                measures[:, column, hamming] = 1 - right
        return {**arrays, "measures": measures}, record, config

    evaluation = favouring(prices[False], 1.0)
    tuning = favouring(prices[True], 5.0)
    tables = chambers_tables([], prices=[("doctored", evaluation, tuning)])
    (curve,) = [t for t in tables if "at every total price" in t.title]
    (choice,) = [t for t in tables if t.title.endswith("tuning subsamples")]
    at = PRICE_FACTORS.index(5.0)
    expected = ["1.000"] + ["0.000"] * (len(PRICE_FACTORS) - 1)
    expected[at] += "*"
    for row, mine in zip(curve.rows, choice.rows, strict=True):
        assert row[1:-1] == expected
        # The headline at the declared c = 2, plain BIC, then the c of the
        # tuning subsamples with its share there and on the evaluation.
        assert mine[2:7] == ["0.000", "1.000", "5", "1.000", "0.000"]


def test_one_joint_table_sets_the_proposed_criteria_against_each_method():
    pooled, hidden = PROPOSED
    tuning = {
        pooled: _curve(pooled, True, [[0, 0, 1]] * 4),
        hidden: _curve(hidden, True, [[0, 1, 0]] * 4),
        "GES": _curve("GES", True, [[0, 0, 0]] * 4),
    }
    ges = np.zeros((6, 3), dtype=bool)
    ges[[2, 3, 4], 0] = True
    ges[[0, 1], 1] = True
    # The baseline holds the evaluation subsamples in another order.
    order = np.arange(6)[::-1]
    evaluation = {
        pooled: _curve(pooled, False, [[0, 0, 1]] * 4 + [[0, 0, 0]] * 2),
        hidden: _curve(hidden, False, [[0, 1, 0]] * 2 + [[0, 0, 0]] * 4),
        "GES": _curve("GES", False, ges[order], index=order),
    }
    cells = [("a cell", tuning, evaluation), ("another", tuning, evaluation)]
    table = joint_price_table("Test", cells)
    assert markdown(table)
    assert table.columns == [
        "cell",
        "method",
        "answer",
        "c = 1",
        "c = 2",
        "c = 3",
        "c chosen on other subsamples of the same recording",
        "right at that c, on those subsamples",
        "right at that c, evaluation subsamples (sharing rows with those)",
        f"{pooled} : this method, c = 2",
        f"{hidden} : this method, c = 2",
    ]
    assert [row[:3] for row in table.rows] == [
        [cell, method, "its answer"]
        for cell in ("a cell", "another")
        for method in (pooled, hidden, "GES")
    ]
    rows = {row[1]: row for row in table.rows[:3]}
    assert rows[pooled][3:8] == ["0.000", "0.000", "0.667*", "3", "1.000"]
    assert rows[hidden][3:7] == ["0.000", "0.333*", "0.000", "2"]
    assert rows["GES"][3:9] == [
        "0.500*",
        "0.333",
        "0.000",
        "1",
        "0.000",
        "0.500",
    ]
    # Subsamples where only the proposed criterion is right : where only
    # this method is, both at the declared c = 2, paired by subsample: GES
    # is right on the subsamples 0 and 1, held in its rows 5 and 4.
    assert rows[pooled][-2] == "—" and rows[hidden][-1] == "—"
    assert rows[pooled][-1] == "2:0" and rows[hidden][-2] == "0:2"
    assert rows["GES"][-2:] == ["0:2", "0:0"]
    regrid = [
        {name: replace(curve, factors=(1, 2, 4)) for name, curve in part}
        for part in (tuning.items(), evaluation.items())
    ]
    with pytest.raises(ValueError, match="other prices"):
        joint_price_table("Test", cells[:1] + [("another", *regrid)])
    without = {m: c for m, c in evaluation.items() if m != hidden}
    with pytest.raises(ValueError, match="no curve of"):
        joint_price_table(
            "Test", [("a cell", {m: tuning[m] for m in without}, without)]
        )


def test_the_joint_table_pairs_subsamples_by_index_and_checks_digests():
    """The discordant counts pair a subsample of one method with the same
    subsample of the other, by index, whatever the order of the rows and
    even when two subsamples hold the same data; a subsample that could
    not be built is a failed run of every method, paired with itself."""
    pooled, hidden = PROPOSED
    tuning = {
        name: _curve(name, True, [[0, 1, 0]] * 4)
        for name in (pooled, hidden, "GES")
    }
    # Right at c = 2 on the subsamples 0, 1, 2; subsample 3 could not be
    # built, and the subsamples 0 and 1 drew the same rows.
    declared = {pooled: [1, 0, 1], hidden: [0, 1, 1], "GES": [0, 1, 0]}
    digests = np.array(["same", "same", "d2", ""])
    order = {pooled: [0, 1, 2, 3], hidden: [3, 0, 2, 1], "GES": [3, 2, 1, 0]}

    def curve(name, digest=digests):
        right = np.zeros((4, 3), dtype=bool)
        right[:3, 1] = declared[name]
        failed = np.zeros((4, 3), dtype=bool)
        failed[3] = True
        rows = order[name]
        made = _curve(name, False, right[rows], index=rows)
        return replace(made, failed=failed[rows], digest=digest[rows])

    evaluation = {name: curve(name) for name in declared}
    table = joint_price_table("Test", [("a cell", tuning, evaluation)])
    rows = {row[1]: row[-2:] for row in table.rows}
    # Only the proposed criterion right : only this method right.
    assert rows == {
        pooled: ["—", "1:1"],
        hidden: ["1:1", "—"],
        "GES": ["2:1", "1:0"],
    }
    # The same data, but GES holds the rows of subsample 0 as subsample 2.
    swapped = digests[[2, 1, 0, 3]]
    spoiled = {**evaluation, "GES": curve("GES", swapped)}
    with pytest.raises(
        ValueError, match=f"{pooled} and GES hold other data as subsample 0"
    ):
        joint_price_table("Test", [("a cell", tuning, spoiled)])
    with pytest.raises(ValueError, match="GES holds subsample 1 twice"):
        replace(evaluation["GES"], index=np.array([3, 1, 1, 0]))
    fewer = {
        **evaluation,
        hidden: _curve(hidden, False, [[0, 0, 0]] * 3, digests=digests[:3]),
    }
    with pytest.raises(ValueError, match=f"{hidden} lacks subsample 3"):
        joint_price_table("Test", [("a cell", tuning, fewer)])


def _drawn_curve(method, tuning, index, part):
    """A curve of ``_curve`` from the stored ``part``, right at c = 2 on
    the subsamples ``index``; subsample 3 could not be drawn: it has a
    blank digest and every run on it failed."""
    index = np.asarray(index)
    made = _curve(method, tuning, [[0, 1, 0]] * len(index), index=index)
    failed = np.zeros((len(index), 3), dtype=bool)
    failed[index == 3] = True
    return replace(
        made,
        right=made.right & ~failed,
        failed=failed,
        digest=np.where(index == 3, "", made.digest),
        part=part,
    )


def test_every_curve_of_a_side_holds_the_same_subsamples():
    """The shares of one side stand in one table and the discordant
    counts pair subsamples, so every curve must hold the subsamples of the
    others, by number and digest, whichever of two curves lacks one; a
    subsample that could not be drawn is no exception. The error names
    the stored part of each curve and the subsample."""
    pooled, hidden = PROPOSED
    criteria, baselines = "chambers_prices_x", "baselines_chambers_x"
    parts = ((pooled, criteria), (hidden, criteria), ("GES", baselines))
    tuning = {m: _drawn_curve(m, True, [0, 1, 2], p) for m, p in parts}
    evaluation = {m: _drawn_curve(m, False, [0, 1, 2, 3], p) for m, p in parts}
    table = joint_price_table("Test", [("a cell", tuning, evaluation)])
    # Subsample 3 is a failed run of every method, c = 2 the chosen price.
    assert {row[1]: row[4] for row in table.rows} == {
        method: "0.750* [1 failed]" for method, _ in parts
    }
    lacking = re.escape(
        f"GES ({baselines}) lacks subsample 3 of {pooled} ({criteria})"
    )
    fewer = {
        **evaluation,
        "GES": _drawn_curve("GES", False, [0, 1, 2], baselines),
    }
    with pytest.raises(ValueError, match=lacking):
        joint_price_table("Test", [("a cell", tuning, fewer)])
    # Without the choice: GES is paired with each proposed criterion, and
    # the criterion holds a subsample that GES lacks.
    chosen = dict.fromkeys(evaluation, 2.0)
    assert len(choice_rows(tuning, evaluation, chosen, PROPOSED)) == 3
    with pytest.raises(ValueError, match=lacking):
        choice_rows(tuning, fewer, chosen, PROPOSED)
    # On the tuning side the rows of subsamples 0 and 1 swap their numbers
    # in one curve: the same set of digests, other data at each number.
    swapped = replace(tuning[hidden], digest=tuning[hidden].digest[[1, 0, 2]])
    with pytest.raises(
        ValueError,
        match=re.escape(
            f"{pooled} ({criteria}) and {hidden} ({criteria}) hold other "
            "data as subsample 0"
        ),
    ):
        joint_price_table(
            "Test", [("a cell", {**tuning, hidden: swapped}, evaluation)]
        )


def test_a_subsample_that_could_not_be_drawn_failed_at_every_price():
    """A blank digest marks a subsample that could not be drawn; an
    answer there would be counted on no rows."""
    curve = _drawn_curve("m", False, [0, 1, 2, 3], "")
    assert curve.failed[3].all() and not curve.failed[:3].any()
    with pytest.raises(
        ValueError,
        match="^m: subsample 1 could not be drawn, yet a run on it did not",
    ):
        replace(curve, digest=np.where(curve.index >= 1, "", curve.digest))
    partly = curve.failed.copy()
    partly[1, 0] = True
    with pytest.raises(ValueError, match="m: subsample 1 could not be drawn"):
        replace(curve, failed=partly, digest=np.array(["a", "", "c", ""]))
    right, distance = np.zeros((2, 2), dtype=bool), np.zeros((2, 2))
    failed = np.array([[False, False], [True, False]])
    arrays = {"index": np.arange(2), "digest": np.array(["a", ""])}
    with pytest.raises(
        ValueError,
        match=re.escape("m (chambers_prices_x): subsample 1 could not be"),
    ):
        price_curve(
            "m",
            "its answer",
            False,
            (1, 2),
            (right, distance, failed),
            4,
            arrays,
            "chambers_prices_x",
        )


def test_the_curves_of_a_part_4_carry_its_name(prices):
    arrays, record, config = prices[False]
    named = criterion_curves(arrays, record, config, "chambers_prices_test")
    assert len(named) == len(config.likelihoods)
    for method, curve in named.items():
        assert curve.part == "chambers_prices_test"
        assert curve.name == f"{method} (chambers_prices_test)"
    assert {c.name for c in criterion_curves(*prices[False]).values()} == {
        likelihood.name for likelihood in config.likelihoods
    }
