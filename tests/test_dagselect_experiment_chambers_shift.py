"""Family IV, part 5: the regime likelihood with the targets hidden under
the shared and the own shift of each regime, the check of its shared half
against part 4, and the tables S1 to S4.

The parts run on small files written here from a linear model over the
true graph, with a manifest, as the tests of parts 1 to 4 write them; on
four variables every DAG can be enumerated. The tables are checked on
arrays made by hand, their expected cells computed in the tests.
"""

import ast
import csv
import importlib.util
import re
import sys
from dataclasses import replace
from functools import partial
from pathlib import Path
from types import SimpleNamespace

import numpy as np
import pytest

from dagselect import experiment_chambers_shift
from dagselect.baselines import (
    ALL_ROWS,
    DECLARED,
    DEFAULT,
    MEASURES,
    TARGETS_WITHHELD,
    baseline,
)
from dagselect.baselines_families import FamilyConfig, chambers_design
from dagselect.chambers import (
    ACTUATORS,
    COLUMNS,
    PARAMETERS,
    REFERENCE,
    SENSORS,
    TRUE_EDGES,
    write_manifest,
)
from dagselect.data import DO, Dataset, Regime, hide_targets
from dagselect.experiment import (
    SCORING,
    SOURCE_ROOT,
    dataset_digest,
    fingerprint,
    load_part,
    run_part,
    save_part,
    stream,
)
from dagselect.experiment_chambers import (
    _POOLED,
    _REGIME,
    DECLARED_FACTOR,
    EXACT_MEASURES,
    FAMILY,
    PRICE_FACTORS,
    PRICE_LIKELIHOODS,
    SEED,
    SOURCES,
    WITH_PARAMETERS,
    Cell,
    price_config,
    run_prices,
    scorer_of,
    subsample_dataset,
)
from dagselect.experiment_chambers_shift import (
    COLOUR,
    LIKELIHOOD,
    SENSOR_PARAMETER,
    SHIFT_SOURCES,
    ShiftConfig,
    check_scorer,
    experiment_kind,
    local_scores,
    priced_losses,
    run_shifts,
    shift_config,
    shift_part,
    shift_rows,
    shift_scorer,
)
from dagselect.experiment_chambers_tables import (
    GREEDY_COLUMNS,
    SHIFT_LABELS,
    _finished,
    check_shifts,
    greedy_exact_table,
    shift_pair_table,
    shift_tables,
    target_table,
)
from dagselect.experiment_criteria import (
    OWN_SHIFT,
    SHARED_SHIFT,
    SHIFTS,
    centred_by_regime,
)
from dagselect.experiment_metrics import (
    edge_prices,
    enumerated_dags,
    full_space,
    minimisers,
)
from dagselect.experiment_tables import markdown
from dagselect.graphs import random_dag
from dagselect.scoring import DagScorer

SMALL = ("red", "green", "blue", "current")
CELL = Cell("small", SMALL, WITH_PARAMETERS, 60, 30, 3)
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
    rng = np.random.default_rng(29)
    for flag, (name, changes) in enumerate(CHANGES.items()):
        rows = 10_000 if name == REFERENCE else 1_000
        _write(directory / f"{name}.csv", _columns(rng, rows, changes), flag)
    write_manifest(directory, {"made_by": "test"})
    return directory


@pytest.fixture(scope="module")
def shifts(synthetic):
    """Part 5 on the first two subsamples of the small cell, by one worker
    and by two: (config, (arrays, record), (arrays, record))."""
    config = shift_config(CELL, synthetic, subsamples=2)
    return (
        config,
        run_shifts(config, 1, data=synthetic),
        run_shifts(config, 2, data=synthetic),
    )


@pytest.fixture(scope="module")
def prices(synthetic):
    """Part 4 of "regime, hidden" alone on the same two subsamples."""
    config = price_config(
        CELL, synthetic, subsamples=2, likelihoods=(LIKELIHOOD,)
    )
    return run_prices(config, 1, data=synthetic)


def _measure(arrays, name):
    return arrays["measures"][..., EXACT_MEASURES.index(name)]


def test_part_5_takes_regime_hidden_of_part_4_on_its_subsamples():
    assert LIKELIHOOD in PRICE_LIKELIHOODS
    assert LIKELIHOOD.name == "regime, hidden"
    assert SHIFTS == (SHARED_SHIFT, OWN_SHIFT)
    config = ShiftConfig()
    assert config.factors is PRICE_FACTORS and config.seed == SEED
    assert config.count == 200
    assert [c.name for c in config.criteria] == [
        f"regime ×{factor:g}, hidden" for factor in PRICE_FACTORS
    ]
    assert [c.factor for c in config.criteria] == list(PRICE_FACTORS)
    with pytest.raises(ValueError, match="must increase"):
        ShiftConfig(factors=(1.0, 3.0, 2.0))
    with pytest.raises(ValueError, match="must hold 1 and 2"):
        ShiftConfig(factors=(1.0, 3.0))
    with pytest.raises(ValueError, match="200 subsamples"):
        ShiftConfig(subsamples=201)
    assert experiment_kind("uniform_red_mid") == COLOUR
    assert experiment_kind("uniform_t_ir_1_weak") == SENSOR_PARAMETER
    with pytest.raises(ValueError, match="neither on a colour"):
        experiment_kind("uniform_pol_1_mid")


def test_part_5_does_not_depend_on_the_workers(shifts):
    config, (arrays, record), (pooled, pooled_record) = shifts
    assert record["failures"] == [] and record == pooled_record
    assert arrays.keys() == pooled.keys()
    for name in arrays:
        np.testing.assert_array_equal(arrays[name], pooled[name], name)
    assert record["shifts"] == list(SHIFTS)
    assert record["factors"] == list(PRICE_FACTORS)
    assert record["criteria"] == [c.name for c in config.criteria]
    assert record["kinds"] == [COLOUR] * 6 + [SENSOR_PARAMETER] * 5
    assert (
        record["targets"]
        == [
            ["red"],
            ["red"],
            ["green"],
            ["green"],
            ["blue"],
            ["blue"],
        ]
        + [["current"]] * 5
    )


def test_the_stored_local_scores_give_the_loss_of_every_dag(shifts, synthetic):
    """The loss of any DAG at any price follows from the stored part: the
    sum of the stored local scores plus (c - 1) gamma |G| is the scorer's
    loss plus the same price, under both shifts, and its minimum over
    every DAG is the stored exact minimum."""
    config, (arrays, record), _ = shifts
    space = CELL.space
    dags = enumerated_dags(space)
    rng = np.random.default_rng(3)
    for row, index in enumerate(arrays["index"].tolist()):
        dataset = subsample_dataset(CELL, index, synthetic)
        assert arrays["digest"][row] == dataset_digest(dataset)
        # The moments of every regime, n - 1 in the denominator of the sd.
        samples = [regime.samples for regime in dataset.regimes]
        np.testing.assert_allclose(
            arrays["regime_mean"][row], [s.mean(axis=0) for s in samples]
        )
        np.testing.assert_allclose(
            arrays["regime_std"][row], [s.std(axis=0, ddof=1) for s in samples]
        )
        # Regime 0 is the reference, by which every regime is scaled.
        np.testing.assert_allclose(arrays["regime_std"][row, 0], 1.0)
        rows = sum(regime.size for regime in dataset.regimes)
        masks = [space.empty(), tuple(arrays["true_mask"][row])] + [
            random_dag(space, rng, 0.5) for _ in range(30)
        ]
        for number, shift in enumerate(SHIFTS):
            scorer = shift_scorer(dataset, shift, SEED, index)
            local, gamma = arrays["local"][row], arrays["gamma"][row]
            assert gamma[number] == float(edge_prices(scorer).mean())
            # Every regime enters the fit of every node: m_i = N.
            assert gamma[number] == pytest.approx(0.5 * np.log(rows))
            for column, factor in enumerate(config.factors):
                price = (factor - 1.0) * gamma[number]
                expected = [
                    scorer.loss(mask) + price * sum(mask) for mask in masks
                ]
                found = priced_losses(
                    local[number], gamma[number], factor, space, masks
                )
                np.testing.assert_allclose(found, expected, rtol=1e-12)
                every = priced_losses(
                    local[number], gamma[number], factor, space, dags
                )
                best = minimisers(every)
                minimum = _measure(arrays, "minimum")[row, number, column]
                assert minimum == pytest.approx(every.min(), rel=1e-12)
                assert _measure(arrays, "minimisers")[
                    row, number, column
                ] == float(best.sum())
                np.testing.assert_array_equal(
                    arrays["first_minimiser"][row, number, column],
                    dags[best][0],
                )
                truth = _measure(arrays, "truth_loss")[row, number, column]
                assert truth == pytest.approx(expected[1], rel=1e-12)
    # The two shifts are two losses on these data.
    assert not np.allclose(arrays["local"][:, 0], arrays["local"][:, 1])


def test_a_stored_local_score_that_is_missing_is_an_error():
    space = full_space(3)
    local = np.zeros((3, 4))
    local[1, 2] = np.nan
    with pytest.raises(ValueError, match="local score of the part"):
        priced_losses(local, 1.0, 2.0, space, [space.empty()])
    with pytest.raises(ValueError, match="price of an edge"):
        priced_losses(np.zeros((3, 4)), np.nan, 2.0, space, [space.empty()])


def test_a_scorer_of_other_rows_than_its_shift_is_refused(synthetic):
    """The own shift must read rows centred in every regime: a scorer of
    that shift on the raw rows is refused rather than scored, and so is a
    scorer of either shift on any other rows."""
    dataset = subsample_dataset(CELL, 0, synthetic)

    def scorer(rows, options=_REGIME):
        return DagScorer(rows, options, stream(SEED, FAMILY, 0, SCORING))

    for shift in SHIFTS:
        check_scorer(shift_scorer(dataset, shift, SEED, 0), shift, dataset)
    raw = scorer(hide_targets(dataset))
    with pytest.raises(ValueError, match="not centred by its own mean"):
        check_scorer(raw, OWN_SHIFT, dataset)
    centred = scorer(shift_rows(dataset, OWN_SHIFT))
    with pytest.raises(ValueError, match="shared shift reads other rows"):
        check_scorer(centred, SHARED_SHIFT, dataset)
    # Centred, but with the targets shown.
    shown = scorer(centred_by_regime(dataset))
    with pytest.raises(ValueError, match="own shift reads other rows"):
        check_scorer(shown, OWN_SHIFT, dataset)
    other = subsample_dataset(CELL, 1, synthetic)
    with pytest.raises(ValueError, match="own shift reads other rows"):
        check_scorer(scorer(shift_rows(other, OWN_SHIFT)), OWN_SHIFT, dataset)
    with pytest.raises(ValueError, match="has the options"):
        check_scorer(
            scorer(hide_targets(dataset), _POOLED), SHARED_SHIFT, dataset
        )
    with pytest.raises(ValueError, match="is not one of"):
        shift_rows(dataset, "none")


def test_both_scorers_draw_the_resampling_weights_of_part_1(synthetic):
    """The likelihood has no stability term, so the weights change no
    number of part 5; they are still those of part 1, so that a term
    added later would rest on the same resamples."""
    dataset = subsample_dataset(CELL, 1, synthetic)
    reference = scorer_of(dataset, LIKELIHOOD.at(1.0), SEED, 1)
    for shift in SHIFTS:
        scorer = shift_scorer(dataset, shift, SEED, 1)
        assert len(scorer.resample_weights) == len(dataset.regimes)
        for found, expected in zip(
            scorer.resample_weights, reference.resample_weights, strict=True
        ):
            np.testing.assert_array_equal(found, expected)


def test_a_run_whose_own_scorer_reads_raw_rows_stops(synthetic, monkeypatch):
    """A scorer of other rows is a fault of the code, not a failure on a
    subsample: the run stops instead of storing another number."""

    def raw(dataset, shift, seed, index):
        return DagScorer(
            hide_targets(dataset),
            _REGIME,
            stream(seed, FAMILY, index, SCORING),
        )

    monkeypatch.setattr(experiment_chambers_shift, "shift_scorer", raw)
    config = shift_config(CELL, synthetic, subsamples=1)
    with pytest.raises(ValueError, match="not centred by its own mean"):
        run_shifts(config, 1, data=synthetic)


def test_a_subsample_with_other_targets_than_its_cell_stops_the_run(
    synthetic, monkeypatch
):
    """The record names the target of every experiment from the cell, and
    table S1 reads the moments of that target: a subsample whose regimes
    act elsewhere stops the run."""
    monkeypatch.setattr(
        experiment_chambers_shift,
        "experiment_targets",
        lambda cell: [(0,)] * len(cell.experiments),
    )
    config = shift_config(CELL, synthetic, subsamples=1)
    with pytest.raises(ValueError, match="other targets than its cell"):
        run_shifts(config, 1, data=synthetic)


def _broken_run(synthetic, monkeypatch, step, broken):
    """Part 5 on the first subsample of the small cell with the step
    ``step`` of ``experiment_chambers_shift`` replaced by ``broken``: its
    arrays of that subsample and the failures of its record as (variant,
    cause)."""
    monkeypatch.setattr(experiment_chambers_shift, step, broken)
    config = shift_config(CELL, synthetic, subsamples=1)
    arrays, record = run_shifts(config, 1, data=synthetic)
    found = {name: value[0] for name, value in arrays.items()}
    failures = [
        (item["variant"], item["cause"]) for item in record["failures"]
    ]
    assert all(item["task"] == [CELL.key, 0] for item in record["failures"])
    return found, failures


def _caused(failures, variants, message):
    """The failures are those of ``variants``, in order, each with the
    exception that ``message`` names as its cause."""
    assert [variant for variant, _ in failures] == variants
    assert all(cause.startswith(message) for _, cause in failures)


@pytest.mark.parametrize("broken_shift", SHIFTS)
@pytest.mark.parametrize("step", ["shift_scorer", "local_scores"])
def test_a_shift_without_its_scorer_or_local_scores_fails_at_every_price(
    shifts, synthetic, monkeypatch, step, broken_shift
):
    """Before the minima a shift has no value at any price: every price of
    it is a failure without measures, the other shift is as without the
    fault, and the failure is recorded once with its cause."""
    _, (whole, _), _ = shifts
    real = getattr(experiment_chambers_shift, step)
    number = SHIFTS.index(broken_shift)
    calls = []

    def broken(*arguments):
        # The shifts are scored in the order of SHIFTS.
        calls.append(None)
        if len(calls) == number + 1:
            raise RuntimeError(f"no {step} today")
        return real(*arguments)

    found, failures = _broken_run(synthetic, monkeypatch, step, broken)
    other = 1 - number
    assert found["failed"][number].all() and not found["failed"][other].any()
    assert np.isnan(found["measures"][number]).all()
    assert not found["first_minimiser"][number].any()
    assert np.isnan(found["local"][number]).all()
    assert np.isnan(found["gamma"][number])
    for name in ("measures", "first_minimiser", "local", "gamma"):
        np.testing.assert_array_equal(
            found[name][other], whole[name][0, other], name
        )
    _caused(failures, [f"{broken_shift} shift"], f"RuntimeError: no {step}")


def test_a_minimum_that_fails_at_one_price_fails_there_alone(
    shifts, synthetic, monkeypatch
):
    """The exact minimum of each shift fails at the declared price: that
    price of both shifts is a failure without measures, every other price
    and the local scores are as without the fault, and each failure is
    recorded with its cause."""
    _, (whole, _), _ = shifts
    real = experiment_chambers_shift.criterion_values
    declared = LIKELIHOOD.at(DECLARED_FACTOR)
    column = PRICE_FACTORS.index(DECLARED_FACTOR)

    def broken(scorer, criterion, *arguments):
        if criterion.name == declared.name:
            raise RuntimeError("no minimum today")
        return real(scorer, criterion, *arguments)

    found, failures = _broken_run(
        synthetic, monkeypatch, "criterion_values", broken
    )
    others = np.arange(len(PRICE_FACTORS)) != column
    assert found["failed"][:, column].all()
    assert not found["failed"][:, others].any()
    assert np.isnan(found["measures"][:, column]).all()
    assert not found["first_minimiser"][:, column].any()
    for name in ("measures", "first_minimiser"):
        np.testing.assert_array_equal(
            found[name][:, others], whole[name][0][:, others], name
        )
    for name in ("local", "gamma"):
        np.testing.assert_array_equal(found[name], whole[name][0], name)
    _caused(
        failures,
        [f"{declared.name}, {shift} shift" for shift in SHIFTS],
        "RuntimeError: no minimum",
    )


@pytest.mark.parametrize("broken_shift", SHIFTS)
def test_a_minimum_that_fails_under_one_shift_leaves_the_other_alone(
    shifts, synthetic, monkeypatch, broken_shift
):
    """The exact minimum fails at the declared price under one shift
    alone: that price of that shift is the only failure, and the other
    shift at the same price is as without the fault."""
    _, (whole, _), _ = shifts
    real = experiment_chambers_shift.criterion_values
    declared = LIKELIHOOD.at(DECLARED_FACTOR)
    column = PRICE_FACTORS.index(DECLARED_FACTOR)
    number = SHIFTS.index(broken_shift)
    calls = []

    def broken(scorer, criterion, *arguments):
        if criterion.name == declared.name:
            # The shifts are scored in the order of SHIFTS.
            calls.append(None)
            if len(calls) == number + 1:
                raise RuntimeError("no minimum today")
        return real(scorer, criterion, *arguments)

    found, failures = _broken_run(
        synthetic, monkeypatch, "criterion_values", broken
    )
    other = 1 - number
    assert found["failed"][number, column] and found["failed"].sum() == 1
    for name in ("measures", "first_minimiser"):
        np.testing.assert_array_equal(
            found[name][other], whole[name][0, other], name
        )
    for name in ("local", "gamma"):
        np.testing.assert_array_equal(found[name], whole[name][0], name)
    _caused(
        failures,
        [f"{declared.name}, {broken_shift} shift"],
        "RuntimeError: no minimum",
    )


class _Handed(Exception):
    """Stops a run once its subsamples are handed to the tasks."""


def test_part_5_hands_every_subsample_of_its_configuration_to_the_tasks(
    synthetic, monkeypatch
):
    """``run_shifts`` runs every subsample that its configuration names,
    in order, also beyond the few that the other tests run."""
    handed = []

    def stand_in(task, indices, workers, say=None):
        handed.append(list(indices))
        raise _Handed

    monkeypatch.setattr(experiment_chambers_shift, "run_tasks", stand_in)
    cell = replace(CELL, subsamples=150)
    for subsamples, count in ((None, 150), (120, 120)):
        config = shift_config(cell, synthetic, subsamples=subsamples)
        assert config.count == count
        with pytest.raises(_Handed):
            run_shifts(config, 1, data=synthetic)
        assert handed.pop() == list(range(count))


def test_a_subsample_that_cannot_be_drawn_fails_under_both_shifts(
    synthetic, monkeypatch
):
    """Without rows there is no value of either shift: every price of
    both is a failure without measures, and the subsample is recorded as
    the failure with its cause."""

    def broken(*arguments):
        raise RuntimeError("no rows today")

    found, failures = _broken_run(synthetic, monkeypatch, "_dataset", broken)
    assert found["failed"].shape == (len(SHIFTS), len(PRICE_FACTORS))
    assert found["failed"].all()
    for name in ("measures", "local", "gamma", "regime_mean", "regime_std"):
        assert np.isnan(found[name]).all(), name
    assert not found["first_minimiser"].any() and found["digest"] == ""
    assert found["index"] == 0
    _caused(failures, ["subsample"], "RuntimeError: no rows today")


def test_the_shared_shift_is_regime_hidden_of_part_4(shifts, prices):
    """Same rows, weights, local scores and prices: the shared half of
    part 5 repeats the columns of "regime, hidden" in part 4 to the last
    bit."""
    _, (arrays, record), _ = shifts
    stored, stored_record = prices
    np.testing.assert_array_equal(arrays["index"], stored["index"])
    np.testing.assert_array_equal(arrays["digest"], stored["digest"])
    shared = SHIFTS.index(SHARED_SHIFT)
    for column, name in enumerate(record["criteria"]):
        theirs = stored_record["criteria"].index(name)
        np.testing.assert_array_equal(
            arrays["failed"][:, shared, column], stored["failed"][:, theirs]
        )
        np.testing.assert_array_equal(
            arrays["measures"][:, shared, column],
            stored["measures"][:, theirs],
        )
        np.testing.assert_array_equal(
            arrays["first_minimiser"][:, shared, column],
            stored["first_minimiser"][:, theirs],
        )


def _dataset(means, rng, rows=200):
    """Two variables, x -> y, observed in regime 0 and in a do regime on
    x; ``means[r]`` is added to every row of regime r, x and y alike."""
    regimes = []
    for number, shift in enumerate(means):
        x = rng.normal(0.0, 1.0, rows)
        y = 0.8 * x + rng.normal(0.0, 0.5 + 0.5 * number, rows)
        samples = np.column_stack([x, y]) + np.asarray(shift)
        if number == 0:
            regimes.append(Regime(samples))
        else:
            regimes.append(Regime(samples, (0,), DO))
    truth = np.array([[False, True], [False, False]])
    return Dataset(("x", "y"), regimes, ~np.eye(2, dtype=bool), None, truth)


def _tables(dataset):
    return {
        shift: local_scores(shift_scorer(dataset, shift, SEED, 0))[0]
        for shift in SHIFTS
    }


def test_a_shift_of_the_mean_alone_separates_the_two_shifts():
    """The do regime moves only the mean of its target x, y following x
    through its slope. The shared intercept leaves that move in the
    residuals of x in the do regime, an intercept per regime takes it out;
    where no regime mean differs, the two shifts are one loss."""
    rng = np.random.default_rng(11)
    moved = _tables(_dataset([(0.0, 0.0), (3.0, 2.4)], rng))
    # x without parents: the shared fit leaves a mean shift of three
    # standard deviations in the residuals of the do regime.
    assert moved[SHARED_SHIFT][0, 0] - moved[OWN_SHIFT][0, 0] > 50.0
    # Equal means in every regime, to rounding: subtract each regime's
    # own mean and add one shift to all.
    still = _dataset([(0.0, 0.0), (0.0, 0.0)], rng)
    common = np.array([0.7, -1.3])
    still = replace(
        still,
        regimes=tuple(
            replace(r, samples=r.samples - r.samples.mean(axis=0) + common)
            for r in still.regimes
        ),
    )
    same = _tables(still)
    np.testing.assert_allclose(
        same[SHARED_SHIFT], same[OWN_SHIFT], rtol=1e-9, atol=1e-9
    )
    assert not np.array_equal(moved[SHARED_SHIFT], moved[OWN_SHIFT])


# ---------------------------------------------------------------------
# The fingerprint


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


def test_the_fingerprint_of_part_5_hashes_every_imported_source():
    found = _hashed("dagselect/experiment_chambers_shift.py")
    assert found == set(SHIFT_SOURCES)
    assert set(SHIFT_SOURCES) == set(SOURCES) | {
        "dagselect/experiment_chambers_shift.py"
    }
    assert ShiftConfig.sources == SHIFT_SOURCES
    assert "dagselect/experiment_chambers_tables.py" not in found


# ---------------------------------------------------------------------
# Tables S1 to S3 and the check against part 4, on hand-made arrays

FACTORS = (1.0, 2.0, 3.0)
TRIANGLE = full_space(3)
SHIFT = "chambers_shift_main"
PRICES = "chambers_prices_main"
SHARED, OWN = SHIFTS.index(SHARED_SHIFT), SHIFTS.index(OWN_SHIFT)


def _part_5(subsamples=4):
    """A part 5 of three variables (red, green, current) and five
    experiments, three on colours and two on a parameter of the current
    sensor; every run finished and every value 0 until a test sets it."""
    shape = (subsamples, len(SHIFTS), len(FACTORS))
    arrays = {
        "index": np.arange(subsamples),
        "digest": np.array([f"d{i}" for i in range(subsamples)]),
        "true_mask": np.zeros((subsamples, TRIANGLE.size), dtype=bool),
        "failed": np.zeros(shape, dtype=bool),
        "measures": np.zeros(shape + (len(EXACT_MEASURES),)),
        "first_minimiser": np.zeros(shape + (TRIANGLE.size,), dtype=bool),
        "local": np.zeros((subsamples, len(SHIFTS), 3, 4)),
        "gamma": np.ones((subsamples, len(SHIFTS))),
        "regime_mean": np.zeros((subsamples, 6, 3)),
        "regime_std": np.ones((subsamples, 6, 3)),
    }
    record = {
        "cell": "main",
        "label": "the main cell",
        "variables": ["red", "green", "current"],
        "edges": [list(edge) for edge in TRIANGLE.edges],
        "failures": [],
        "shifts": list(SHIFTS),
        "factors": list(FACTORS),
        "criteria": [f"regime ×{f:g}, hidden" for f in FACTORS],
        "measures": list(EXACT_MEASURES),
        "kinds": [COLOUR] * 3 + [SENSOR_PARAMETER] * 2,
        "targets": [["red"], ["red"], ["green"], ["current"], ["current"]],
    }
    return arrays, record


def _set(arrays, shift, column, values):
    for name, found in values.items():
        arrays["measures"][:, shift, column, EXACT_MEASURES.index(name)] = (
            found
        )


def test_s1_sets_the_target_of_each_experiment_against_the_reference():
    """Per experiment, (mean - reference mean) / reference sd and the
    ratio of the sds of its target, each a mean over the subsamples
    drawn; then smallest / median / largest over the experiments."""
    arrays, record = _part_5(subsamples=3)
    reference_mean = np.array([[0.0, 0.0, 0.0], [1.0, -1.0, 2.0]])
    reference_std = np.array([[1.0, 1.0, 1.0], [2.0, 2.0, 4.0]])
    # Per experiment, the shift and the ratio on the two subsamples.
    moved = [(2, 4), (1, 1), (3, 1), (0.5, 0.5), (-1, 0)]
    ratio = [(1.5, 2.5), (1, 1), (3, 2), (0.8, 1.2), (0.6, 0.6)]
    targets = [0, 0, 1, 2, 2]
    # The other variables of each experiment would move every cell if
    # they were read.
    arrays["regime_mean"][:] = 7.0
    arrays["regime_std"][:] = 9.0
    for s in range(2):
        arrays["regime_mean"][s, 0] = reference_mean[s]
        arrays["regime_std"][s, 0] = reference_std[s]
        for e, t in enumerate(targets):
            sd = reference_std[s, t]
            arrays["regime_mean"][s, e + 1, t] = (
                reference_mean[s, t] + moved[e][s] * sd
            )
            arrays["regime_std"][s, e + 1, t] = ratio[e][s] * sd
    # The third subsample could not be drawn.
    arrays["digest"][2] = ""
    arrays["regime_mean"][2] = arrays["regime_std"][2] = np.nan
    part = (SHIFT, arrays, record, PRICES, None)
    # Colours: shifts 3, 1, 2 and ratios 2, 1, 2.5 per experiment; the
    # parameter: shifts 0.5, -0.5 and ratios 1, 0.6.
    assert target_table([part]).rows == [
        [
            "main",
            COLOUR,
            3,
            "red, green",
            "1.00 / 2.00 / 3.00 [2]",
            "1.00 / 2.00 / 2.50 [2]",
        ],
        [
            "main",
            SENSOR_PARAMETER,
            2,
            "current",
            "-0.50 / 0.00 / 0.50 [2]",
            "0.60 / 0.80 / 1.00 [2]",
        ],
    ]
    arrays["regime_std"][1, 3, 1] = np.nan
    with pytest.raises(ValueError, match="moment of a drawn subsample"):
        target_table([part])
    arrays["regime_std"][1, 3, 1] = 2.0
    record["targets"][4] = ["current", "green"]
    with pytest.raises(ValueError, match="other than one target"):
        target_table([part])


def test_s1_says_which_rows_and_which_regimes_it_counts():
    """The moments are those of the rows standardised by the reference,
    before the own shift centres a regime; the regimes of a label are the
    experiments of the cell, and every fit holds the reference besides."""
    arrays, record = _part_5()
    colours = {
        **record,
        "cell": "colours",
        "label": "the colour cell",
        "kinds": [COLOUR] * 3,
        "targets": [["red"], ["green"], ["red"]],
    }
    fewer = {
        **arrays,
        "regime_mean": arrays["regime_mean"][:, :4],
        "regime_std": arrays["regime_std"][:, :4],
    }
    parts = [
        (SHIFT, arrays, record, PRICES, None),
        ("chambers_shift_colours", fewer, colours, PRICES, None),
    ]
    notes = target_table(parts).notes
    assert notes[0].endswith(
        "The moments are those of the rows of each subsample standardised by "
        "the reference, every regime centred and scaled by the mean and the "
        "standard deviation of the reference rows of the subsample, before "
        "the own shift of a regime is removed: the shared shift reads these "
        "rows, the own shift reads them with every regime centred by its own "
        "mean."
    )
    assert notes[1] == (
        "Cells: the main cell; the colour cell. The regimes that a label "
        "counts are the experiments of each cell (5, 3); with the reference "
        "regime every fit holds one more (6, 4). A subsample that could not "
        "be drawn is left out, [k] the number drawn when it is smaller."
    )
    for key in ("regime_mean", "regime_std"):
        for count in (5, 7):
            changed = np.concatenate([arrays[key]] * 2, axis=1)[:, :count]
            message = (
                f"{SHIFT}: {key} holds {count} regimes for 5 experiments and "
                "the reference"
            )
            with pytest.raises(ValueError, match=re.escape(message)):
                target_table(
                    [(SHIFT, {**arrays, key: changed}, record, PRICES, None)]
                )


def test_s1_averages_each_experiment_over_its_subsamples():
    """Per experiment the mean over three subsamples, not their median:
    the reference holds mean 0 and sd 1, and each experiment moves its
    target on the third subsample alone."""
    arrays, record = _part_5(subsamples=3)
    moved = [(0, 0, 3), (0, 0, 6), (0, 0, 9), (1, 1, 4), (0, 3, 3)]
    ratio = [(1, 1, 4), (1, 1, 1), (2, 2, 5), (1, 1, 1), (1, 1, 1)]
    targets = [0, 0, 1, 2, 2]
    for e, t in enumerate(targets):
        arrays["regime_mean"][:, e + 1, t] = moved[e]
        arrays["regime_std"][:, e + 1, t] = ratio[e]
    rows = target_table([(SHIFT, arrays, record, PRICES, None)]).rows
    # Means 1, 2, 3 and 2, 2 (medians 0, 0, 0 and 1, 3); ratios 2, 1, 3
    # and 1, 1 (medians 1, 1, 2).
    assert [row[4:] for row in rows] == [
        ["1.00 / 2.00 / 3.00", "1.00 / 2.00 / 3.00"],
        ["2.00 / 2.00 / 2.00", "1.00 / 1.00 / 1.00"],
    ]


def _s2_s3_part():
    """At plain BIC the shared shift fails on the last subsample and is
    right on two of four, the own shift on three; at twice the price only
    the own shift is right, on two."""
    arrays, record = _part_5()
    nan = np.nan
    arrays["failed"][3, SHARED, 0] = True
    _set(
        arrays,
        SHARED,
        0,
        {
            "unique": [1, 0, 1, nan],
            "hamming": [0, 2, 0, nan],
            "colours_right": [1, 0.5, 1, nan],
            "sensor_edges": [0, 1, 0, nan],
            "edges": [3, 4, 3, nan],
            "truth_loss": [10, 12, 10, nan],
            "minimum": [10, 10, 10, nan],
        },
    )
    _set(
        arrays,
        OWN,
        0,
        {
            "unique": [1, 1, 0, 1],
            "hamming": [0, 0, 3, 0],
            "colours_right": [1, 1, 0, 1],
            "sensor_edges": [0, 0, 2, 0],
            "edges": [3, 3, 5, 3],
            "truth_loss": [10, 10, 13, 10],
            "minimum": [10, 10, 10, 10],
        },
    )
    _set(arrays, OWN, 1, {"unique": [1, 1, 0, 0]})
    return arrays, record


def test_s2_and_s3_count_failures_and_pair_the_shifts_both_ways():
    arrays, record = _s2_s3_part()
    tables = shift_tables([(SHIFT, arrays, record, PRICES, None)])
    curve, pair = tables[1], tables[2]
    assert curve.columns == ["cell", "shift", "c = 1", "c = 2", "c = 3"]
    assert curve.rows == [
        [
            "main",
            SHIFT_LABELS[SHARED_SHIFT],
            "0.500 / 0.67 [1 failed]",
            "0.000 / 0.00",
            "0.000 / 0.00",
        ],
        [
            "main",
            SHIFT_LABELS[OWN_SHIFT],
            "0.750 / 0.75",
            "0.500 / 0.00",
            "0.000 / 0.00",
        ],
    ]
    assert pair.rows == [
        [
            "main",
            "1",
            "1:2",
            "0.625 [1 failed]",
            "0.33 [3]",
            "0.67 / 0.00 [3]",
            "3.33 [3]",
            "0.750",
            "0.50",
            "0.75 / 0.00",
            "3.50",
        ],
        ["main", "2", "0:2"] + ["0.000", "0.00", "0.00 / 0.00", "0.00"] * 2,
    ]
    # Part 4 of the cell is not stored: both tables say so and name it.
    for table in (curve, pair):
        assert (
            "Not checked against part 4, which is not stored: main "
            f"({PRICES})." in table.notes
        )
        assert not any("as checked before" in note for note in table.notes)
    assert tables[0].title.startswith("Family IV")
    assert tables[3].title == f"Family IV {SHIFT}: failures (cause, count)"
    # A run that finished without its distance would drop out of the mean
    # unseen.
    arrays["measures"][1, OWN, 2, EXACT_MEASURES.index("hamming")] = np.nan
    missing = (
        f"{SHIFT}, subsample 1: the measure hamming under the own shift at "
        "c = 3 is nan in a run not marked failed"
    )
    with pytest.raises(ValueError, match=re.escape(missing)):
        shift_tables([(SHIFT, arrays, record, PRICES, None)])


def test_s2_and_s3_average_distances_and_gaps_over_finished_runs():
    """At twice BIC the own shift fails on the third of five subsamples.
    The failure counts against recovery but contributes no distance or J."""
    arrays, record = _part_5(subsamples=5)
    _set(
        arrays,
        OWN,
        1,
        {
            "unique": [1, 0, 0, 0, 0],
            "hamming": [0, 2, 0, 1, 2],
            "colours_right": [1, 0, 0, 0, 0],
            "edges": [2, 0, 0, 1, 1],
            "truth_loss": [10, 14, 0, 7, 12],
            "minimum": [10, 5, 0, 6, 8],
        },
    )
    arrays["failed"][2, OWN, 1] = True
    arrays["measures"][2, OWN, 1] = np.nan
    _, curve, pair, _ = shift_tables([(SHIFT, arrays, record, PRICES, None)])
    # One recovery in five, but the mean distance is (0 + 2 + 1 + 2) / 4.
    assert curve.rows[OWN][curve.columns.index("c = 2")] == (
        "0.200 / 1.25 [1 failed]"
    )
    # The gaps 0, 9, 1 and 4 have mean 14/4 and median (1 + 4)/2.
    assert pair.rows[1][1] == "2"
    assert pair.rows[1][-4:] == [
        "0.200 [1 failed]",
        "0.00 [4]",
        "3.50 / 2.50 [4]",
        "1.00 [4]",
    ]
    # Both tables use _finished for validation and apply their own masks,
    # so the cells alone cannot tell us which gaps it returns.
    truth = _measure(arrays, "truth_loss")[:, OWN, 1]
    minimum = _measure(arrays, "minimum")[:, OWN, 1]
    failed = arrays["failed"][:, OWN, 1]
    gaps = _finished(SHIFT, arrays["index"], truth - minimum, failed, "gap")
    assert gaps.tolist() == [0, 9, 1, 4]


@pytest.mark.parametrize(
    "name",
    [
        "unique",
        "colours_right",
        "sensor_edges",
        "truth_loss",
        "minimum",
        "edges",
    ],
)
def test_s3_refuses_a_value_that_is_missing_in_a_run_not_marked_failed(name):
    """A failed run holds NaN and its flag. A value that is not finite
    without the flag would print as a gap of nan or count as a wrong answer
    unseen, so it is an error naming the part, the subsample and the
    value; the failed run of the shared shift at c = 1 holds NaN and is
    read."""
    arrays, record = _s2_s3_part()
    assert arrays["failed"][3, SHARED, 0]
    assert np.isnan(
        arrays["measures"][3, SHARED, 0, EXACT_MEASURES.index(name)]
    )
    shift_pair_table([(SHIFT, arrays, record, PRICES, None)], [])
    for value in (np.nan, np.inf):
        doctored = {key: found.copy() for key, found in arrays.items()}
        doctored["measures"][2, OWN, 1, EXACT_MEASURES.index(name)] = value
        message = (
            f"{SHIFT}, subsample 2: the measure {name} under the own shift "
            f"at c = 2 is {value} in a run not marked failed"
        )
        with pytest.raises(ValueError, match=re.escape(message)):
            shift_pair_table([(SHIFT, doctored, record, PRICES, None)], [])


def test_s3_takes_the_median_of_the_gaps():
    """J(truth) - min J of the own shift at c = 1 on four subsamples, 0, 1,
    3 and 10: mean 3.50, median 2.00, the midpoint of the two middle
    values (the lower of them would be 1.00)."""
    arrays, record = _s2_s3_part()
    _set(arrays, OWN, 0, {"truth_loss": [10, 11, 13, 20]})
    table = shift_pair_table([(SHIFT, arrays, record, PRICES, None)], [])
    cell = table.columns.index("own: J(truth) − min J, mean / median")
    assert table.rows[0][1] == "1" and table.rows[0][cell] == "3.50 / 2.00"


def _part_4(arrays, record):
    """Part 4 of the cell whose columns "regime ×c, hidden" hold the shared
    shift of ``arrays``, in another order and beside another column."""
    names = ["pooled ×1"] + record["criteria"][::-1]
    columns = [None] + list(range(len(record["criteria"])))[::-1]
    count = len(arrays["index"])
    stored = {
        "index": arrays["index"].copy(),
        "digest": arrays["digest"].copy(),
        "failed": np.zeros((count, len(names)), dtype=bool),
        "measures": np.full((count, len(names), len(EXACT_MEASURES)), 5.0),
        "first_minimiser": np.zeros(
            (count, len(names), TRIANGLE.size), dtype=bool
        ),
    }
    for at, column in enumerate(columns):
        if column is not None:
            for name in ("failed", "measures", "first_minimiser"):
                stored[name][:, at] = arrays[name][:, SHARED, column]
    return stored, {"cell": record["cell"], "tuning": False, "criteria": names}


def _rows(stored, rows):
    return {name: values[rows] for name, values in stored.items()}


def test_the_shared_shift_is_checked_against_part_4_before_the_tables():
    arrays, record = _s2_s3_part()
    arrays["first_minimiser"][:, :, :, 1] = True
    stored, stored_record = _part_4(arrays, record)
    found = (stored, stored_record)
    tables = shift_tables([(SHIFT, arrays, record, PRICES, found)])
    assert any("as checked before" in note for note in tables[1].notes)
    assert not any("Not checked" in note for note in tables[2].notes)

    def refused(doctored, message, doctored_record=stored_record):
        with pytest.raises(ValueError, match=message):
            check_shifts(
                (arrays, record), (doctored, doctored_record), (SHIFT, PRICES)
            )
        with pytest.raises(ValueError, match=message):
            shift_tables(
                [(SHIFT, arrays, record, PRICES, (doctored, doctored_record))]
            )

    differs = (
        f"Cell main, subsample 2: regime ×2, hidden under the shared shift "
        f"in {SHIFT} differs from {PRICES}"
    )
    column = stored_record["criteria"].index("regime ×2, hidden")
    for name in ("minimum", "truth_loss"):
        doctored = {key: value.copy() for key, value in stored.items()}
        doctored["measures"][2, column, EXACT_MEASURES.index(name)] += 1e-9
        refused(doctored, differs)
    doctored = {key: value.copy() for key, value in stored.items()}
    doctored["first_minimiser"][2, column, 4] = True
    refused(doctored, differs)
    doctored = {key: value.copy() for key, value in stored.items()}
    doctored["failed"][2, column] = True
    refused(doctored, differs)
    doctored = {key: value.copy() for key, value in stored.items()}
    doctored["digest"][[0, 1]] = doctored["digest"][[1, 0]]
    refused(doctored, f"{SHIFT} and {PRICES} hold other data as subsample 0")
    refused(_rows(stored, [0, 1, 2]), f"{PRICES} lacks subsample 3 of {SHIFT}")
    longer = _rows(stored, [0, 1, 2, 3, 3])
    longer["index"][4] = 4
    refused(longer, f"{SHIFT} lacks subsample 4 of {PRICES}")
    refused(_rows(stored, [0, 1, 1, 3]), f"{PRICES} holds subsample 1 twice")
    refused(
        stored, "is not on the subsamples", {**stored_record, "tuning": True}
    )
    # A failed run that both parts hold, NaN in its measures, is the same.
    assert arrays["failed"][3, SHARED, 0] and stored["failed"][3, -1]
    check_shifts((arrays, record), found, (SHIFT, PRICES))


def test_the_check_against_part_4_covers_the_grid_bit_for_bit():
    """Every factor of the grid of part 5 is a column, in order, and each
    is compared byte for byte: the notes say so."""
    arrays, record = _s2_s3_part()
    stored, stored_record = _part_4(arrays, record)

    def refused(message, mine=arrays, mine_record=record, theirs=stored):
        with pytest.raises(ValueError, match=re.escape(message)):
            check_shifts(
                (mine, mine_record), (theirs, stored_record), (SHIFT, PRICES)
            )

    def copy(found):
        return {key: value.copy() for key, value in found.items()}

    # The last price differs in part 4; a record that leaves its column out
    # would compare the other two alone.
    theirs = copy(stored)
    column = stored_record["criteria"].index("regime ×3, hidden")
    theirs["measures"][0, column, EXACT_MEASURES.index("unique")] = 1.0
    grid = [f"regime ×{f:g}, hidden" for f in FACTORS]
    for criteria in (grid[:-1], grid[::-1], grid[:-1] + ["regime ×4, hidden"]):
        refused(
            f"{SHIFT} names its columns {criteria}, not one per factor of its "
            f"grid: {grid}",
            mine_record={**record, "criteria": criteria},
            theirs=theirs,
        )
    # A column beyond the grid would stand in no table and in no check.
    wider = copy(arrays)
    for key in ("failed", "measures", "first_minimiser"):
        wider[key] = np.concatenate([wider[key], wider[key][:, :, -1:]], 2)
    refused(f"{SHIFT} holds 4 columns of failed for the 3 factors", wider)
    differs = (
        f"Cell main, subsample 1: regime ×1, hidden under the shared shift in "
        f"{SHIFT} differs from {PRICES}"
    )
    column = stored_record["criteria"].index("regime ×1, hidden")
    price = EXACT_MEASURES.index("price")
    assert arrays["measures"][1, SHARED, 0, price] == 0.0
    theirs = copy(stored)
    theirs["measures"][1, column, price] = -0.0
    refused(differs, theirs=theirs)
    # Another NaN in the failed run on subsample 3.
    minimum = EXACT_MEASURES.index("minimum")
    assert np.isnan(stored["measures"][3, column, minimum])
    theirs = copy(stored)
    other_nan = np.array([0x7FF8000000000001], dtype=np.uint64).view(float)
    theirs["measures"][3, column, minimum] = other_nan[0]
    refused(differs.replace("subsample 1", "subsample 3"), theirs=theirs)
    theirs = copy(stored)
    theirs["first_minimiser"] = theirs["first_minimiser"].astype(np.uint8)
    refused(differs.replace("subsample 1", "subsample 0"), theirs=theirs)
    # The same NaN on both sides of a run that neither marks failed.
    mine, theirs = copy(arrays), copy(stored)
    mine["measures"][1, SHARED, 0, price] = np.nan
    theirs["measures"][1, column, price] = np.nan
    refused(
        f"Cell main, subsample 1: regime ×1, hidden under the shared shift "
        f"misses a measure in {SHIFT} and {PRICES}, which do not mark the run "
        "failed",
        mine,
        theirs=theirs,
    )
    tables = shift_tables(
        [(SHIFT, arrays, record, PRICES, (stored, stored_record))]
    )
    note = (
        "On every subsample of main, paired with part 4 by number and digest, "
        "the shared shift repeats the column “regime ×c, hidden” of part 4 at "
        "each c of its grid (c = 1, 2, 3), as checked before these tables: "
        f"the same failure flag, the same bytes of each of the "
        f"{len(EXACT_MEASURES)} measures that both store (the exact minimum "
        "and J(truth) among them; a missing value only in a run that both "
        "mark failed) and the same first minimiser."
    )
    assert note in tables[1].notes and note in tables[2].notes


# ---------------------------------------------------------------------
# Table S4: the greedy search of GnIES against the exact minimum

ROWS = 400
GAMMA = 0.5 * np.log(ROWS)
# The published graph red -> current <- green, its loss at c = 1 is 28.
TRUTH = np.zeros((3, 3), dtype=bool)
TRUTH[0, 2] = TRUTH[1, 2] = True
SINGLE = np.zeros((3, 3), dtype=bool)
SINGLE[0, 2] = True
UNDIRECTED = TRUTH.copy()
UNDIRECTED[0, 1] = UNDIRECTED[1, 0] = True
# Local scores at c = 1 by node and code of the parent set (bit b: the
# b-th candidate parent, in increasing order): the empty graph has loss
# 40, red -> current alone 35.
LOCAL = np.array(
    [
        [10.0, 10.5, 10.2, 11.0],
        [10.0, 10.5, 10.2, 11.0],
        [20.0, 15.0, 15.0, 8.0],
    ]
)
GNIES = "baselines_chambers_main"
LABEL = "family IV, light tunnel"


def _greedy_parts():
    """Six subsamples. GnIES at c = 1 answers the truth, the empty graph,
    a class with an undirected edge, nothing (it fails), red -> current
    alone and the truth; at c = 2 the truth, the truth, red -> current
    alone, nothing, the class and the truth. The exact minimum of the own
    shift is the truth, unique except on the fourth subsample, and fails
    on the last. On the fifth subsample red -> current alone costs 36."""
    found, record = _part_5(subsamples=6)
    found["local"][:] = LOCAL
    found["local"][4, :, 2, 1] = 16.0
    # The shared shift holds other scores, which S4 must not read.
    found["local"][:, SHARED, 2, 3] = 0.0
    found["gamma"][:] = GAMMA
    found["failed"][5] = True
    for column, factor in enumerate(FACTORS):
        _set(
            found,
            OWN,
            column,
            {
                "unique": [1, 1, 1, 0, 1, np.nan],
                "minimum": [28 + 2 * (factor - 1) * GAMMA] * 5 + [np.nan],
            },
        )
        _set(found, SHARED, column, {"minimum": -100.0})
    # The exact search sums the local scores in another order, so its
    # minimum may differ by rounding from J of the same graph.
    found["measures"][0, OWN, :, EXACT_MEASURES.index("minimum")] += 1e-11
    baselines = (
        baseline("ges", ALL_ROWS, (("penalty", 1.0),), DEFAULT),
        baseline(
            "gnies-every", TARGETS_WITHHELD, (("penalty", 2.0),), DECLARED
        ),
        baseline(
            "gnies-every", TARGETS_WITHHELD, (("penalty", 1.0),), DEFAULT
        ),
    )
    answers = {
        2: [TRUTH, np.zeros((3, 3), bool), UNDIRECTED, None, SINGLE, TRUTH],
        1: [TRUTH, TRUTH, SINGLE, None, UNDIRECTED, TRUTH],
    }
    arrays = {
        "index": np.arange(6),
        "digest": found["digest"].copy(),
        "failed": np.zeros((6, 3), dtype=bool),
        "skipped": np.zeros((6, 3), dtype=bool),
        "measures": np.full((6, 3, len(MEASURES)), np.nan),
        "graphs": np.zeros((6, 3, 3, 3), dtype=bool),
    }
    # GES fails where GnIES answers the truth.
    arrays["failed"][0, 0] = True
    for column, graphs in answers.items():
        for row, graph in enumerate(graphs):
            if graph is None:
                arrays["failed"][row, column] = True
                continue
            arrays["graphs"][row, column] = graph
            at = arrays["measures"][row, column]
            at[MEASURES.index("exact")] = float(np.array_equal(graph, TRUTH))
            at[MEASURES.index("rows")] = ROWS
    return (GNIES, arrays, baselines), (SHIFT, found, record)


def _greedy(greedy, exact):
    return greedy_exact_table(LABEL, [("main", greedy, exact)])


def test_s4_sets_the_greedy_answer_against_the_exact_minimum():
    table = _greedy(*_greedy_parts())
    assert table.title.startswith(f"{LABEL}: the greedy search of GnIES")
    assert table.columns == GREEDY_COLUMNS
    # c = 3 has an exact minimum but no greedy answer: left out. At
    # c = 2, red -> current alone costs 7 - gamma more than the truth.
    assert table.rows == [
        [
            "main",
            "1",
            "0.333 [1 failed]",
            "0.667 [1 failed]",
            "3:1",
            "0.167 [2 failed]",
            "8.00 / 0.00 / 12.00 [3]",
            1,
            "1 / 1",
        ],
        [
            "main",
            "2",
            "0.500 [1 failed]",
            "0.667 [1 failed]",
            "2:1",
            "0.333 [2 failed]",
            f"0.00 / 0.00 / {7 - GAMMA:.2f} [3]",
            1,
            "1 / 1",
        ],
    ]
    assert f"{7 - GAMMA:.2f}" == "4.00"
    notes = " ".join(table.notes)
    for words in (
        "this library's fit of the likelihood",
        "not the values that the package computed during its search",
        "c · ln(N)/2 on both sides, N all rows",
        "below the exact minimum beyond it is an error",
    ):
        assert words in notes


def test_s4_refuses_what_it_cannot_pair_or_price():
    def refused(change, message):
        (part, arrays, baselines), (shift, found, record) = _greedy_parts()
        arrays, baselines, found = change(arrays, baselines, found)
        with pytest.raises(ValueError, match=message):
            _greedy((part, arrays, baselines), (shift, found, record))

    def below(arrays, baselines, found):
        # The empty graph, the answer on subsample 1, costs 40.
        found["measures"][1, OWN, 0, EXACT_MEASURES.index("minimum")] = 40.5
        return arrays, baselines, found

    refused(
        below,
        f"Subsample 1, c = 1: the answer of {GNIES} has a loss below the "
        f"exact minimum of {SHIFT}",
    )

    def digest(arrays, baselines, found):
        arrays["digest"][4] = "other"
        return arrays, baselines, found

    refused(digest, f"{SHIFT} and {GNIES} hold other data as subsample 4")

    def fewer(arrays, baselines, found):
        return _rows(arrays, slice(0, 5)), baselines, found

    refused(fewer, f"{GNIES} lacks subsample 5 of {SHIFT}")

    def fewer_exact(arrays, baselines, found):
        return arrays, baselines, _rows(found, slice(0, 5))

    refused(fewer_exact, f"{SHIFT} lacks subsample 5 of {GNIES}")

    def rows(arrays, baselines, found):
        arrays["measures"][0, 2, MEASURES.index("rows")] = 500
        return arrays, baselines, found

    refused(
        rows,
        f"Subsample 0: the price of an edge in {SHIFT} is not ln.N./2 of the "
        f"500 rows that {GNIES} saw",
    )

    def cycle(arrays, baselines, found):
        arrays["graphs"][1, 2] = np.roll(np.eye(3, dtype=bool), 1, axis=1)
        return arrays, baselines, found

    refused(cycle, f"{GNIES}: the answer on subsample 1 at c = 1 has a cycle")

    def unpriced(arrays, baselines, found):
        extra = baseline(
            "gnies-every", TARGETS_WITHHELD, (("penalty", 5.0),), DEFAULT
        )
        return arrays, baselines + (extra,), found

    refused(unpriced, f"{SHIFT} has no exact minimum at c = 5, where {GNIES}")

    def twice(arrays, baselines, found):
        return arrays, baselines[:2] + (baselines[1],), found

    refused(twice, "its price is run twice")

    def skipped(arrays, baselines, found):
        arrays["skipped"][2, 1] = True
        return arrays, baselines, found

    refused(skipped, f"{GNIES}: GnIES was refused a subsample")

    def absent(arrays, baselines, found):
        return arrays, baselines[:1], found

    refused(absent, f"{GNIES} does not run GnIES")


def test_s4_counts_every_answer_of_gnies_with_an_undirected_edge():
    """An answer with an undirected edge counts wherever GnIES answered,
    also on the subsample where the exact minimum failed; a failed run of
    GnIES gave no answer, whatever its graph holds."""
    (part, arrays, baselines), exact = _greedy_parts()
    # At c = 1 (column 2) the class stands on subsample 4; now also on
    # subsample 5, where the exact minimum failed.
    arrays["graphs"][5, 2] = UNDIRECTED
    arrays["measures"][5, 2, MEASURES.index("exact")] = 0.0
    arrays["graphs"][3, 2] = UNDIRECTED
    assert arrays["failed"][3, 2] and exact[1]["failed"][5].all()
    table = _greedy((part, arrays, baselines), exact)
    column = GREEDY_COLUMNS.index("greedy answers with an undirected edge")
    assert [row[column] for row in table.rows] == [2, 1]
    assert (
        "such answers are counted over every subsample where GnIES answered, "
        "whether or not the exact minimum ran" in " ".join(table.notes)
    )


@pytest.mark.parametrize(
    "name", ["exact", "rows", "unique", "minimum", "local", "gamma"]
)
def test_s4_refuses_a_value_that_is_missing_in_a_run_not_marked_failed(name):
    """On subsample 1 GnIES at c = 1 answers the truth and the exact
    minimum ran. A value of either side that is not finite there would
    count as a wrong answer or print as a gap of nan unseen; the failed
    runs of the parts, which hold NaN, are read without error."""
    (part, arrays, baselines), (shift, found, record) = _greedy_parts()
    if name in ("exact", "rows"):
        arrays["measures"][1, 2, MEASURES.index(name)] = np.nan
        message = f"{GNIES}, subsample 1: the measure {name} of GnIES at c = 1"
    elif name in ("unique", "minimum"):
        found["measures"][1, OWN, 0, EXACT_MEASURES.index(name)] = np.nan
        message = (
            f"{SHIFT}, subsample 1: the measure {name} under the own shift at "
            "c = 1"
        )
    else:
        found[name][1, OWN] = np.nan
        what = "a local score" if name == "local" else "gamma"
        message = (
            f"{SHIFT}, subsample 1: {what} of the own shift, read at c = 1,"
        )
    with pytest.raises(
        ValueError,
        match=re.escape(f"{message} is nan in a run not marked failed"),
    ):
        _greedy((part, arrays, baselines), (shift, found, record))


# ---------------------------------------------------------------------
# The scripts


def _script(name):
    path = Path(__file__).resolve().parents[1] / "scripts"
    spec = importlib.util.spec_from_file_location(name, path / f"{name}.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


@pytest.fixture(scope="module")
def chambers_script():
    return _script("run_q1_chambers")


@pytest.fixture(scope="module")
def baselines_script():
    return _script("run_q1_baselines")


def test_part_5_is_planned_after_part_4(chambers_script, synthetic):
    script = chambers_script
    cells = script.price_cells()
    for quick, count in ((False, None), (True, script.QUICK_SUBSAMPLES)):
        planned = script.parts(quick, synthetic, None)
        assert [part for part, _, _ in planned] == (
            [f"chambers_{cell.key}" for cell in script.CELLS]
            + [
                script.price_part(cell, tuning)
                for cell in cells
                for tuning in (True, False)
            ]
            + [f"chambers_shift_{cell.key}" for cell in cells]
        )
        for cell, (_, config, compute) in zip(cells, planned[-len(cells) :]):
            assert compute is run_shifts
            assert config == shift_config(cell, synthetic, subsamples=count)


def _run_script(script, monkeypatch, *arguments):
    monkeypatch.setattr(sys, "argv", ["run_q1_chambers.py", *arguments])
    script.main()


def test_the_script_runs_part_5_and_writes_its_tables(
    chambers_script, synthetic, tmp_path, monkeypatch
):
    script = chambers_script
    monkeypatch.setattr(script, "RESULTS", tmp_path)
    monkeypatch.setattr(script, "CELLS", (CELL,))
    monkeypatch.setattr(script, "price_cells", lambda: (CELL,))
    data = ["--data", str(synthetic), "--quick", "--workers", "1"]
    with pytest.raises(SystemExit) as stopped:
        _run_script(script, monkeypatch, *data, "--part", "chambers_shift_x")
    assert stopped.value.code == 2
    # Part 5 alone: S1 to S3, not checked against the missing part 4.
    _run_script(script, monkeypatch, *data, "--part", "chambers_shift_small")
    quick = tmp_path / "quick"
    assert (quick / "chambers_shift_small.npz").exists()
    assert not (quick / "chambers_prices_small.json").exists()
    text = (quick / "chambers_tables.md").read_text(encoding="utf-8")
    assert "### Family IV: what an experiment changes in its target" in text
    assert "### Family IV: the shared against the own shift" in text
    assert (
        "Not checked against part 4, which is not stored: small "
        "(chambers_prices_small)." in text
    )
    _run_script(script, monkeypatch, *data, "--part", "chambers_prices_small")
    text = (quick / "chambers_tables.md").read_text(encoding="utf-8")
    assert (
        "On every subsample of small, paired with part 4 by number and "
        "digest, the shared shift repeats" in text
    )
    assert "Not checked" not in text


def test_the_comparison_reads_part_5_beside_its_cells(
    baselines_script, synthetic, tmp_path, monkeypatch
):
    """Each cell of the tunnel names its part 5, and the comparison loads
    it only when current and pairs it with the answers of GnIES."""
    script = baselines_script
    # The versions of the methods' packages, which only their environment
    # has, enter the configuration of a part but not the name of part 5.
    monkeypatch.setattr(script, "package_versions", lambda: ())
    priced = {cell.key: cell for cell in script.price_cells()}
    for part in script.chambers_parts(True, synthetic):
        if part.tuning:
            assert part.shift == ""
            continue
        cell = priced[part.heading]
        assert part.shift == shift_part(cell) == f"chambers_shift_{cell.key}"
        assert part.shift_config == shift_config(cell, synthetic, subsamples=2)
    config = shift_config(CELL, synthetic, subsamples=2)
    name = shift_part(CELL)
    run_part(tmp_path, name, config, partial(run_shifts, data=synthetic), 1)
    found, _ = load_part(tmp_path, name, config)
    # GnIES answers the first minimiser of the own shift, at c = 1 and 2.
    columns = {1.0: 1, 2.0: 0}
    arrays = {
        "index": found["index"],
        "digest": found["digest"],
        "failed": np.zeros((2, 2), dtype=bool),
        "skipped": np.zeros((2, 2), dtype=bool),
        "measures": np.full((2, 2, len(MEASURES)), np.nan),
        "graphs": np.zeros((2, 2, 4, 4), dtype=bool),
    }
    for row, index in enumerate(found["index"]):
        dataset = subsample_dataset(CELL, int(index), synthetic)
        for factor, column in columns.items():
            first = found["first_minimiser"][row, OWN, FACTORS.index(factor)]
            arrays["graphs"][row, column] = CELL.space.adjacency(first)
            # Every other measure is 1, so that a share of the published
            # graph read from any of them would differ.
            arrays["measures"][row, column] = 1.0
            arrays["measures"][row, column, MEASURES.index("exact")] = 0.0
            arrays["measures"][row, column, MEASURES.index("rows")] = sum(
                regime.size for regime in dataset.regimes
            )
    gnies = tuple(
        baseline("gnies-every", TARGETS_WITHHELD, (("penalty", f),), DEFAULT)
        for f in (2.0, 1.0)
    )
    family = FamilyConfig(chambers_design(CELL, synthetic), gnies, datasets=2)
    part = SimpleNamespace(
        name="baselines_chambers_small",
        heading="small",
        tuning=False,
        shift=name,
        shift_config=config,
        config=family,
    )
    said = []

    def tables(item):
        return script.greedy_tables(
            LABEL, [(item, arrays, {})], tmp_path, said.append
        )

    (table,) = tables(part)
    assert said == []
    assert [row[:2] for row in table.rows] == [["small", "1"], ["small", "2"]]
    for row in table.rows:
        assert row[2] == "0.000"
        assert row[5] == "1.000" and row[6] == "0.00 / 0.00 / 0.00"
    elsewhere = replace(config, subsamples=1)
    stale = SimpleNamespace(**{**vars(part), "shift_config": elsewhere})
    assert tables(stale) == []
    missing = SimpleNamespace(**{**vars(part), "shift": "chambers_shift_x"})
    assert tables(missing) == []
    assert said == [
        f"{name}: saved with other code or settings; left out",
        "chambers_shift_x: not saved; left out",
    ]
    # The family's tables end with S4 when the part of GnIES is saved too;
    # the other tables of the family have their own tests.
    save_part(
        tmp_path,
        part.name,
        arrays,
        {"failures": [], "refusals": []},
        fingerprint(family),
    )
    monkeypatch.setattr(
        script, "FAMILIES", {"chambers": (LABEL, lambda *_: [part], ())}
    )
    monkeypatch.setattr(script, "family_tables", lambda *_: [])
    monkeypatch.setattr(script, "price_choice_tables", lambda *_: [])
    options = SimpleNamespace(
        family="chambers", quick=True, data=synthetic, part=[], tables=True
    )
    script.run_family_parts(options, tmp_path, said.append)
    text = (tmp_path / "baselines_chambers_tables.md").read_text("utf-8")
    assert text.startswith(f"### {LABEL}: the greedy search of GnIES")
    assert markdown(table) in text
