"""SINDy (STLSQ) on the equations of laboratory 4.

The regression of each child must be the criterion's own, its answer the
terms with a nonzero coefficient joined over the children; a warning
fails a fit unless it is a notice about the interface (a remark) or the
message that every term was removed (an answer); the tuned setting of
a model must come from the other models alone; the pairing with the
criteria must refuse other weak-form rows. The tables of the script must
count a criterion only as the unique minimiser and pair base samples. The
tests that fit need pysindy, which lives in .venv-baselines, and are
skipped elsewhere.
"""

import ast
import importlib.util
import inspect
import warnings
from dataclasses import replace
from functools import partial
from pathlib import Path

import numpy as np
import pytest

from dagselect import baselines_equations
from dagselect.baselines_equations import (
    AS_THEY_ARE,
    DEFAULT,
    EVERY_TERM_REMOVED,
    GRID,
    NO_SETTING,
    SCALINGS,
    UNIT_NORM,
    SindyConfig,
    describe,
    edge_scores,
    leave_one_model_out,
    outcomes,
    paired_samples,
    run_sindy,
    sample_values,
    sindy_config,
    sindy_graph,
    stlsq_terms,
    tuned,
    warning_summary,
)
from dagselect.experiment import SOURCE_ROOT
from dagselect.experiment_equations import (
    CANDIDATES,
    read_collection,
    rebuild,
    rows_digest,
    sample_task,
)
from eqgraph.library import CHILDREN, child_edges

# eq03: u_t has the terms v and u; v_t has u, v, f and f_t, so its absent
# terms u_x and u_xx come before present ones in the library.
EQ03 = 482


@pytest.fixture(scope="module")
def stored():
    config = sindy_config()
    return config, read_collection(config)


@pytest.fixture(scope="module")
def eq03(stored):
    _, arrays = stored
    task = sample_task(arrays, EQ03)
    return task, rebuild(task)


# ---------------------------------------------------------------------
# The regression of each child and the union over the children


def test_each_child_gets_the_rows_of_the_criterion(eq03, monkeypatch):
    task, sample = eq03
    rows = sample.scorer.rows
    assert set(rows) == set(CHILDREN)
    for child, part in rows.items():
        # Absent terms come first in the library of v_t: a mistake that
        # maps a column to its place among the six terms shows here.
        assert set(part.edges) < set(child_edges(child))
    assert rows["v"].edges != child_edges("v")[: len(rows["v"].edges)]
    seen = []

    def record(X, y, scaling, threshold, alpha):
        seen.append((X, y, scaling, threshold, alpha))
        return np.arange(X.shape[1]) == X.shape[1] - 1, [f"W: {len(seen)}"]

    monkeypatch.setattr(baselines_equations, "stlsq_terms", record)
    graph, notes, causes = sindy_graph(rows, UNIT_NORM, 0.2, 0.5)
    assert len(seen) == len(rows) and causes == []
    for (X, y, scaling, threshold, alpha), part in zip(seen, rows.values()):
        assert X is part.X and y is part.y
        assert (scaling, threshold, alpha) == (UNIT_NORM, 0.2, 0.5)
    last = [part.edges[-1] for part in rows.values()]
    assert np.flatnonzero(graph).tolist() == sorted(last)
    # The warnings of each child's fit, with the child.
    assert notes == [(child, f"W: {n + 1}") for n, child in enumerate(rows)]

    def every(X, y, scaling, threshold, alpha):
        return np.ones(X.shape[1], dtype=bool), []

    monkeypatch.setattr(baselines_equations, "stlsq_terms", every)
    graph, notes, causes = sindy_graph(rows, AS_THEY_ARE, 0.1, 0.05)
    assert np.array_equal(graph, task.available) and notes == causes == []
    assert graph[list(child_edges("u"))].any()
    assert graph[list(child_edges("v"))].any()


def test_a_failure_is_counted_with_its_cause(stored, monkeypatch):
    _, arrays = stored
    task = sample_task(arrays, EQ03)
    config = SindyConfig(grid=(("threshold", (0.1, 1.0)), ("alpha", (0.05,))))
    values, failures, notes = sample_values(
        config, task, None, "OSError: lost"
    )
    assert values["sample_failed"] and values["failed"].all()
    assert [(f.variant, f.cause) for f in failures] == [
        ("sample", "OSError: lost")
    ]
    assert values["rows_digest"] == "" and notes == []
    # eq03, base sample 0 at level 2: the paired tests group the copies
    # by the base sample, never by the level.
    assert (task.key[2], task.level) == (0, 2)
    assert (values["base"], values["level"]) == (0, 2)

    def fail_large(X, y, scaling, threshold, alpha):
        if threshold > 0.5:
            raise FloatingPointError("overflow")
        return np.zeros(X.shape[1], dtype=bool), []

    monkeypatch.setattr(baselines_equations, "stlsq_terms", fail_large)
    values, failures, notes = sample_values(config, task, None, None)
    assert not values["sample_failed"] and notes == []
    assert values["failed"].tolist() == [[False, True], [False, True]]
    # One record per failed graph, with the cause of each child's fit.
    assert [f.variant for f in failures] == [
        f"STLSQ, {scaling}, threshold 1, α 0.05" for scaling in SCALINGS
    ]
    for failure in failures:
        assert [part.split(" [")[0] for part in failure.cause.split("; ")] == [
            f"{child}_t: FloatingPointError: overflow" for child in "uv"
        ]
    assert np.array_equal(values["truth"], task.truth)


def test_a_failed_fit_of_one_child_keeps_the_warnings_of_the_other(
    eq03, monkeypatch
):
    """eq03, whose rows give u_t two columns and v_t four: the fit of one
    child is usable with a remark, that of the other fails, in either
    order. The graph fails, the cause names the child that failed, and
    the remark on the usable fit is kept."""
    task, sample = eq03
    config = SindyConfig(
        grid=(("threshold", (0.1,)), ("alpha", (0.05,))),
        scalings=(UNIT_NORM,),
    )
    variant = f"STLSQ, {UNIT_NORM}, {describe(DEFAULT)}"
    for failing, usable in [("v", "u"), ("u", "v")]:
        columns = sample.scorer.rows[failing].X.shape[1]

        def half(X, y, scaling, threshold, alpha, columns=columns):
            if X.shape[1] == columns:
                raise RuntimeError("STLSQ fit unusable, UserWarning: a")
            return np.ones(X.shape[1], dtype=bool), ["FutureWarning: a"]

        monkeypatch.setattr(baselines_equations, "stlsq_terms", half)
        graph, _, _ = sindy_graph(sample.scorer.rows, UNIT_NORM, 0.1, 0.05)
        # No graph at all: the terms of the usable fit are not an answer.
        assert graph is None
        values, failures, notes = sample_values(config, task, None, None)
        assert values["failed"].tolist() == [[True]]
        assert not values["graphs"].any()
        [failure] = failures
        assert failure.variant == variant
        assert failure.cause.startswith(
            f"{failing}_t: RuntimeError: STLSQ fit unusable, UserWarning: a ["
        )
        assert [(note.variant, note.cause) for note in notes] == [
            (f"{variant}, {usable}_t", "FutureWarning: a")
        ]


def test_a_sample_that_does_not_reproduce_the_stored_truth_fails(stored):
    _, arrays = stored
    task = sample_task(arrays, EQ03)
    truth = task.truth.copy()
    truth[np.flatnonzero(task.available & ~truth)[0]] = True
    config = SindyConfig(grid=(("threshold", (0.1,)), ("alpha", (0.05,))))
    values, failures, _ = sample_values(
        config, replace(task, truth=truth), None, None
    )
    assert values["sample_failed"] and values["failed"].all()
    assert not values["graphs"].any() and values["rows_digest"] == ""
    [failure] = failures
    assert failure.variant == "sample"
    assert "another true graph" in failure.cause


def test_a_sample_keeps_its_digest_and_the_warnings_of_usable_fits(
    eq03, monkeypatch
):
    """The digest is that of the rows the criteria rebuild; a warning of
    a fit that stayed usable is kept with the variant and the child."""
    task, sample = eq03
    config = SindyConfig(
        grid=(("threshold", (0.1,)), ("alpha", (0.05,))),
        scalings=(UNIT_NORM,),
    )

    def remarked(rows, scaling, threshold, alpha):
        graph = np.zeros(CANDIDATES, dtype=bool)
        return graph, [("v", "FutureWarning: a")], []

    monkeypatch.setattr(baselines_equations, "sindy_graph", remarked)
    values, failures, notes = sample_values(config, task, None, None)
    assert failures == [] and not values["failed"].any()
    assert values["rows_digest"] == rows_digest(sample)
    assert [(note.task, note.variant, note.cause) for note in notes] == [
        (
            task.label,
            f"STLSQ, {UNIT_NORM}, {describe(DEFAULT)}, v_t",
            "FutureWarning: a",
        )
    ]


def test_the_warnings_of_usable_fits_are_counted_once_each():
    records = [
        {"task": ["eq03", 0], "variant": "STLSQ, x, u_t", "cause": "F: a"},
        {"task": ["eq03", 1], "variant": "STLSQ, y, v_t", "cause": "U: b"},
        {"task": ["eq09", 0], "variant": "STLSQ, z, u_t", "cause": "F: a"},
    ]
    assert warning_summary(records) == [
        {
            "warning": "F: a",
            "count": 2,
            "first": {"task": ["eq03", 0], "variant": "STLSQ, x, u_t"},
        },
        {
            "warning": "U: b",
            "count": 1,
            "first": {"task": ["eq03", 1], "variant": "STLSQ, y, v_t"},
        },
    ]


# ---------------------------------------------------------------------
# The tuned setting


def _arrays(models, graphs, truth, failed=None):
    graphs = np.asarray(graphs, dtype=bool)
    return {
        "model": np.array(models),
        "graphs": graphs,
        "failed": np.zeros(graphs.shape[:-1], dtype=bool)
        if failed is None
        else np.asarray(failed, dtype=bool),
        "truth": np.asarray(truth, dtype=bool),
    }


def _config(thresholds):
    return SindyConfig(
        grid=(("threshold", thresholds), ("alpha", (0.05,))),
        scalings=(AS_THEY_ARE,),
    )


TRUE = np.zeros(CANDIDATES, dtype=bool)
TRUE[[0, 6]] = True
ONE_OFF = TRUE.copy()
ONE_OFF[1] = True
FAR = ~TRUE


def test_tuning_never_sees_the_samples_it_is_judged_on():
    # Setting 0 is exact on the samples of "a", setting 2 on those of "b"
    # and "c", the default (1) on none. Judged on "b" and "c", "a" gets
    # setting 2; with its own samples counted it would get setting 0.
    config = _config((0.05, 0.1, 0.2))
    a = [[TRUE, ONE_OFF, ONE_OFF]]
    other = [[ONE_OFF, ONE_OFF, TRUE]]
    models = ["a", "a", "a", "b", "b", "c"]
    graphs = [a, a, a, other, other, other]
    found, chosen = leave_one_model_out(
        _arrays(models, graphs, [TRUE] * 6), config
    )
    assert found == ["a", "b", "c"]
    # b sees a (3 for setting 0) and c (1 for setting 2); c sees a and b,
    # 3 to 2.
    assert chosen.tolist() == [[2, 0, 0]]


def test_ties_go_to_distance_then_the_default_then_grid_order():
    config = _config((0.05, 0.1, 0.2))
    models = ["a", "b", "b"]
    truth = [TRUE] * 3
    three_off = TRUE.copy()
    three_off[[1, 2, 3]] = True
    # On b no setting is exact; setting 2 is nearest the truth.
    graphs = [[[TRUE] * 3], [[FAR, FAR, ONE_OFF]], [[FAR, FAR, ONE_OFF]]]
    _, chosen = leave_one_model_out(_arrays(models, graphs, truth), config)
    assert chosen[0, 0] == 2
    # All equal on b: the default, 0.1.
    graphs = [[[TRUE] * 3], [[FAR] * 3], [[FAR] * 3]]
    _, chosen = leave_one_model_out(_arrays(models, graphs, truth), config)
    assert chosen[0, 0] == 1
    # The default not among the best: the first of them in the grid.
    near = [[ONE_OFF, FAR, ONE_OFF]]
    graphs = [[[TRUE] * 3], near, near]
    _, chosen = leave_one_model_out(_arrays(models, graphs, truth), config)
    assert chosen[0, 0] == 0
    # A failure is a wrong graph at the largest distance: setting 2, whose
    # stored graph is empty (distance 2), fails on b and loses to setting
    # 0 at distance 3.
    graphs = [
        [[TRUE] * 3],
        [[three_off, FAR, np.zeros(CANDIDATES, bool)]],
        [[three_off, FAR, np.zeros(CANDIDATES, bool)]],
    ]
    failed = [[[False] * 3], [[False, False, True]], [[False, False, True]]]
    _, chosen = leave_one_model_out(
        _arrays(models, graphs, truth, failed), config
    )
    assert chosen[0, 0] == 0


def test_a_setting_without_a_fit_on_the_other_models_is_never_chosen():
    """On the samples of b, settings 0 and 2 miss at the largest distance
    and the default (1) fails: all three tie at share 0 and distance 12,
    and the default would win the tie without a single fit. It is not
    eligible, so a gets the first of the others. When every setting fails
    on b, a has no tuned setting at all."""
    config = _config((0.05, 0.1, 0.2))
    models = ["a", "b", "b"]
    truth = [TRUE] * 3
    graphs = [[[TRUE] * 3], [[FAR] * 3], [[FAR] * 3]]
    failed = [[[False] * 3], [[False, True, False]], [[False, True, False]]]
    _, chosen = leave_one_model_out(
        _arrays(models, graphs, truth, failed), config
    )
    assert chosen.tolist() == [[0, 1]]
    failed = [[[False] * 3], [[True] * 3], [[True] * 3]]
    _, chosen = leave_one_model_out(
        _arrays(models, graphs, truth, failed), config
    )
    # b is tuned on a, where every setting is exact: the default.
    assert chosen.tolist() == [[NO_SETTING, 1]]


def test_a_setting_with_a_fit_on_one_sample_of_the_other_models_is_eligible():
    """Setting 0 fails on the first sample of b and gives the true graph
    on the second; the default (1) is one edge off on both, setting 2 far
    off. Counted as a miss at the largest distance, the failure leaves
    setting 0 a share of 1/2, the largest on b; its fit on the other
    sample makes it eligible, so a gets it. When every setting fails on
    one sample of b and fits on the other, a still gets setting 0: a
    model is left without a tuned setting only where no setting gave a
    single fit."""
    config = _config((0.05, 0.1, 0.2))
    models = ["a", "b", "b"]
    truth = [TRUE] * 3
    # A failed fit is stored as an empty graph.
    empty = np.zeros(CANDIDATES, dtype=bool)
    graphs = [[[TRUE] * 3], [[empty, ONE_OFF, FAR]], [[TRUE, ONE_OFF, FAR]]]
    failed = [[[False] * 3], [[True, False, False]], [[False] * 3]]
    # On b, shares 1/2, 0, 0 and mean distances 6, 1, 12. b is tuned on
    # a, where every setting is exact: the default.
    _, chosen = leave_one_model_out(
        _arrays(models, graphs, truth, failed), config
    )
    assert chosen.tolist() == [[0, 1]]
    graphs = [[[TRUE] * 3], [[empty, ONE_OFF, empty]], [[TRUE, empty, FAR]]]
    failed = [[[False] * 3], [[True, False, True]], [[False, True, False]]]
    # No setting fits both samples of b, each fits one: shares 1/2, 0, 0
    # and mean distances 6, 6.5, 12.
    _, chosen = leave_one_model_out(
        _arrays(models, graphs, truth, failed), config
    )
    assert chosen.tolist() == [[0, 1]]


def test_the_tuned_graph_is_the_one_of_each_samples_model():
    # The graph of (sample, scaling, column) has one edge, its own.
    graphs = np.zeros((3, 2, 2, CANDIDATES), dtype=bool)
    failed = np.zeros((3, 2, 2), dtype=bool)
    for sample in range(3):
        for scaling in range(2):
            for column in range(2):
                graphs[
                    sample, scaling, column, 4 * sample + 2 * scaling + column
                ] = True
    failed[2, 1, 0] = True
    arrays = {"model": np.array(["b", "a", "b"]), "graphs": graphs}
    arrays["failed"] = failed
    chosen = np.array([[1, 0], [0, 1]])  # scaling x model ("a", "b")
    found, broken = tuned(arrays, ["a", "b"], chosen)
    assert found.shape == (3, 2, CANDIDATES)
    where = {"a": 0, "b": 1}
    for sample, model in enumerate(["b", "a", "b"]):
        for scaling in range(2):
            column = chosen[scaling, where[model]]
            edge = 4 * sample + 2 * scaling + column
            assert np.flatnonzero(found[sample, scaling]).tolist() == [edge]
    assert not broken.any()
    chosen = np.array([[1, 0], [0, 0]])
    _, broken = tuned(arrays, ["a", "b"], chosen)
    assert broken.tolist() == [[False, False], [False, False], [False, True]]
    # Model a has no tuned setting under the first scaling: its sample is a
    # failed run with an empty graph there, whatever the last column holds.
    chosen = np.array([[NO_SETTING, 0], [0, 0]])
    found, broken = tuned(arrays, ["a", "b"], chosen)
    assert not found[1, 0].any()
    assert np.flatnonzero(found[1, 1]).tolist() == [4 + 2]
    assert broken.tolist() == [[False, False], [True, False], [False, True]]


def test_outcomes_and_edge_scores():
    truth = np.array([TRUE, TRUE])
    graphs = np.array([[TRUE, ONE_OFF], [FAR, TRUE]])
    failed = np.array([[False, False], [False, True]])
    exact, distance = outcomes(graphs, failed, truth)
    assert exact.tolist() == [[True, False], [False, False]]
    assert distance.tolist() == [[0, 1], [CANDIDATES, CANDIDATES]]
    precision, recall = edge_scores(
        np.array([ONE_OFF, np.zeros(CANDIDATES, bool), FAR]),
        np.array([TRUE, TRUE, np.zeros(CANDIDATES, bool)]),
    )
    assert precision.tolist() == [2 / 3, 1.0, 0.0]
    assert recall.tolist() == [1.0, 0.0, 1.0]


def test_samples_are_paired_by_row_and_checked_by_their_truth_and_rows():
    stored = {
        "row": np.array([5, 7, 9]),
        "available": np.ones((3, CANDIDATES), dtype=bool),
        "truth": np.array([TRUE, ONE_OFF, TRUE]),
        "model": np.array(["a", "a", "b"]),
        "kind": np.array(["lab"] * 3),
        "level": np.array([0, 1, 0]),
        "base": np.array([0, 0, 3]),
        "rows_digest": np.array(["d5", "d7", "d9"]),
        "sample_failed": np.zeros(3, dtype=bool),
    }
    mine = {name: value[[2, 0]] for name, value in stored.items()}
    assert paired_samples(mine, stored).tolist() == [2, 0]
    # A sample that one part could not rebuild has no digest there.
    mine["rows_digest"] = np.array(["", "d5"])
    mine["sample_failed"] = np.array([True, False])
    assert paired_samples(mine, stored).tolist() == [2, 0]
    mine["rows_digest"] = np.array(["d9", "d5"])
    mine["sample_failed"] = np.zeros(2, dtype=bool)
    lost = dict(
        stored,
        rows_digest=np.array(["", "d7", "d9"]),
        sample_failed=np.array([True, False, False]),
    )
    assert paired_samples(mine, lost).tolist() == [2, 0]
    mine["rows_digest"] = np.array(["d9", "e5"])
    with pytest.raises(
        ValueError,
        match=r"1 of 2 samples, the first at row 5 \(a, base 0, level 0\): "
        "digest e5 against d5",
    ):
        paired_samples(mine, stored)
    mine["rows_digest"] = np.array(["d9", "d5"])
    mine["truth"] = stored["truth"][[1, 0]]
    with pytest.raises(ValueError, match="other truth"):
        paired_samples(mine, stored)
    mine["row"] = np.array([4, 5])
    with pytest.raises(ValueError, match="no row 4"):
        paired_samples(mine, stored)


def test_the_pairing_refuses_a_stored_part_that_holds_a_row_twice():
    stored = {
        "row": np.array([5, 7, 5]),
        "available": np.ones((3, CANDIDATES), dtype=bool),
        "truth": np.array([TRUE, ONE_OFF, TRUE]),
        "model": np.array(["a", "a", "a"]),
        "kind": np.array(["lab"] * 3),
        "level": np.array([0, 1, 0]),
        "base": np.array([0, 0, 0]),
        "rows_digest": np.array(["d5", "d7", "d5"]),
        "sample_failed": np.zeros(3, dtype=bool),
    }
    mine = {name: value[:2] for name, value in stored.items()}
    with pytest.raises(ValueError, match="The stored part holds row 5 twice"):
        paired_samples(mine, stored)


def _paired_parts():
    """A stored part of three samples and a part holding two of them, in
    another order, that pair."""
    stored = {
        "row": np.array([5, 7, 9]),
        "available": np.ones((3, CANDIDATES), dtype=bool),
        "truth": np.array([TRUE, ONE_OFF, TRUE]),
        "model": np.array(["a", "a", "b"]),
        "kind": np.array(["lab"] * 3),
        "level": np.array([0, 1, 0]),
        "base": np.array([0, 0, 3]),
        "rows_digest": np.array(["d5", "d7", "d9"]),
        "sample_failed": np.zeros(3, dtype=bool),
    }
    mine = {name: value[[2, 0]] for name, value in stored.items()}
    assert paired_samples(mine, stored).tolist() == [2, 0]
    return mine, stored


def test_the_pairing_refuses_a_part_that_holds_a_row_twice():
    """Every answer of a part is one sample; a row read twice would count
    its sample twice in each share and paired test."""
    mine, stored = _paired_parts()
    twice = {name: value[[1, 1]] for name, value in mine.items()}
    with pytest.raises(ValueError, match="The part holds row 5 twice"):
        paired_samples(twice, stored)


def test_the_pairing_refuses_samples_of_other_bases():
    """The paired tests pool the samples of a base; a row placed under
    another base by one part would pair it with other samples."""
    mine, stored = _paired_parts()
    mine["base"] = np.array([3, 1])
    with pytest.raises(ValueError, match="other base values"):
        paired_samples(mine, stored)


def test_a_sample_that_one_part_could_not_rebuild_never_stops_the_pairing():
    """Such a sample is out of every row of the tables, so its digest is
    not compared, whatever it holds: rows 5 and 9 marked as not rebuilt,
    each by one part, with a digest other than the other part's. Rebuilt
    by both, the same digests are refused."""
    mine, stored = _paired_parts()
    mine["sample_failed"] = np.array([False, True])
    mine["rows_digest"] = np.array(["d9", "e5"])
    stored["sample_failed"] = np.array([False, False, True])
    stored["rows_digest"] = np.array(["d5", "d7", "x9"])
    assert paired_samples(mine, stored).tolist() == [2, 0]
    mine["sample_failed"] = np.zeros(2, dtype=bool)
    with pytest.raises(ValueError, match="row 5 .*: digest e5 against d5"):
        paired_samples(mine, stored)


@pytest.mark.parametrize("side", ["part", "stored part"])
def test_the_pairing_refuses_a_rebuilt_sample_without_a_digest(side):
    """A rebuilt sample without the digest of its rows would escape the
    comparison of the rows; only a sample its part could not rebuild has
    none."""
    mine, stored = _paired_parts()
    # Row 9 is the third of the stored part and the first of the pairs.
    blank = {"part": (mine, 1, 5), "stored part": (stored, 2, 9)}
    values, number, row = blank[side]
    values["rows_digest"] = values["rows_digest"].copy()
    values["rows_digest"][number] = ""
    with pytest.raises(
        ValueError,
        match=f"The {side} marks row {row} as rebuilt but holds no digest",
    ):
        paired_samples(mine, stored)
    values["sample_failed"] = values["sample_failed"].copy()
    values["sample_failed"][number] = True
    assert paired_samples(mine, stored).tolist() == [2, 0]


# ---------------------------------------------------------------------
# The configuration


def test_the_grid_holds_the_defaults_and_the_configuration_checks_it():
    config = SindyConfig()
    thresholds = dict(GRID)["threshold"]
    assert 8 <= len(thresholds) <= 10 and len(dict(GRID)["alpha"]) == 3
    assert list(thresholds) == sorted(thresholds)
    ratios = np.array(thresholds[1:]) / np.array(thresholds[:-1])
    assert np.all((ratios > 1.9) & (ratios < 2.6))
    assert DEFAULT in config.settings
    assert len(config.settings) == len(thresholds) * 3
    with pytest.raises(ValueError, match="defaults"):
        SindyConfig(grid=(("threshold", (0.2,)), ("alpha", (0.05,))))
    with pytest.raises(ValueError, match="Scalings"):
        SindyConfig(scalings=("columns centred",))
    with pytest.raises(ValueError, match="twice"):
        SindyConfig(scalings=(UNIT_NORM, UNIT_NORM))
    with pytest.raises(ValueError, match="threshold and the ridge"):
        SindyConfig(grid=(("alpha", (0.05,)), ("threshold", (0.1,))))


def _imported_files(path):
    packages = ("dagselect", "eqgraph", "emlab", "graphmh")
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


def test_the_fingerprint_hashes_every_imported_source():
    seen, waiting = set(), [SOURCE_ROOT / "dagselect/baselines_equations.py"]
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
    assert found == set(SindyConfig.sources)


# ---------------------------------------------------------------------
# With pysindy


def test_the_defaults_are_those_of_pysindy():
    pytest.importorskip("pysindy")
    from pysindy.optimizers import STLSQ

    parameters = inspect.signature(STLSQ).parameters
    assert {name: parameters[name].default for name, _ in DEFAULT} == dict(
        DEFAULT
    )
    # The original method thresholds the library as it is.
    assert parameters["normalize_columns"].default is False
    assert parameters["unbias"].default is True


def _terms(X, y, scaling, threshold, alpha):
    """The kept terms of a fit that gave no warning."""
    kept, notes = stlsq_terms(X, y, scaling, threshold, alpha)
    assert notes == []
    return kept.tolist()


def test_stlsq_keeps_large_coefficients_of_either_sign():
    pytest.importorskip("pysindy")
    rng = np.random.default_rng(3)
    X = np.linalg.qr(rng.normal(size=(60, 3)))[0]
    y = 2.0 * X[:, 0] - 3.0 * X[:, 1] + 0.01 * X[:, 2]
    for scaling in SCALINGS:
        kept = _terms(X, y, scaling, 0.1, 0.05)
        assert kept == [True, True, False], scaling
    # Below every coefficient nothing is removed; above all, everything,
    # which pysindy warns of: an answer, not a remark on the fit.
    assert all(_terms(X, y, AS_THEY_ARE, 0.001, 0.0005))
    assert not any(_terms(X, y, AS_THEY_ARE, 5.0, 0.05))
    # With unit norms the threshold is a share of the target's norm: the
    # answer does not change with the units of the target or of a term.
    small, stretched = 0.01 * y, X * np.array([1.0, 50.0, 0.02])
    assert not any(_terms(X, small, AS_THEY_ARE, 0.1, 0.05))
    assert _terms(X, small, UNIT_NORM, 0.1, 0.05) == [True, True, False]
    # A small ridge weight, so that the threshold alone decides.
    assert _terms(stretched, y, UNIT_NORM, 0.1, 1e-6) == [True, True, False]
    assert _terms(stretched, y, AS_THEY_ARE, 0.1, 1e-6) == [True, False, True]


def _stand_in(monkeypatch, coefficients, support=None, warned=()):
    """Puts in the place of STLSQ an estimator whose fit warns each (class,
    message) of ``warned`` and gives ``coefficients`` with the support
    ``support``, by default that of the nonzero coefficients: the real
    estimator cannot be made to give most of these. Returns the columns of
    a regression to fit."""
    pytest.importorskip("pysindy")
    import pysindy.optimizers

    coefficients = np.asarray(coefficients, dtype=float)
    if support is None:
        support = coefficients != 0

    class StandIn:
        def __init__(self, threshold, alpha):
            self.threshold, self.alpha = threshold, alpha

        def fit(self, X, y):
            for category, message in warned:
                warnings.warn(message, category)
            self.coef_ = coefficients[None, :].copy()
            self.ind_ = np.asarray(support, dtype=bool)[None, :].copy()
            return self

    monkeypatch.setattr(pysindy.optimizers, "STLSQ", StandIn)
    return _one_true_term()


@pytest.mark.parametrize(
    "category", [DeprecationWarning, PendingDeprecationWarning, FutureWarning]
)
def test_a_notice_about_the_interface_is_a_remark_on_a_usable_fit(
    monkeypatch, category
):
    """Kept word for word, whatever it says in passing: the class alone
    decides."""
    message = "An argument will be renamed; a singular matrix will raise"
    X, y = _stand_in(monkeypatch, [0, 2, 0], warned=[(category, message)])
    kept, notes = stlsq_terms(X, y, AS_THEY_ARE, 0.1, 0.05)
    assert kept.tolist() == [False, True, False]
    assert notes == [f"{category.__name__}: {message}"]


def test_the_message_that_every_term_was_removed_is_the_empty_answer(
    monkeypatch,
):
    """Neither a failure nor a remark; a remark beside it is kept."""
    removed = EVERY_TERM_REMOVED.format(0.2)
    warned = [(UserWarning, removed), (FutureWarning, "A default changes")]
    X, y = _stand_in(monkeypatch, [0, 0, 0], warned=warned)
    for scaling in SCALINGS:
        kept, notes = stlsq_terms(X, y, scaling, 0.2, 0.05)
        assert not kept.any()
        assert notes == ["FutureWarning: A default changes"]


def test_any_other_warning_makes_the_fit_unusable(monkeypatch):
    """The cause names the class and the message of the warning. Among
    them: a solver that says in a plain UserWarning that its coefficients
    are unusable, the singular matrix of SciPy's sparse solver, a
    ConvergenceWarning about something else, a singular matrix named in
    passing, and words of the message that every term was removed that
    are not that message: continued by another complaint, for another
    threshold than the fit's, or of another class."""
    pytest.importorskip("sklearn")
    from scipy.sparse.linalg import MatrixRankWarning
    from sklearn.exceptions import ConvergenceWarning

    removed = EVERY_TERM_REMOVED.format(0.2)
    for category, message in [
        (UserWarning, "Solver failed to converge; coefficients are unusable"),
        (MatrixRankWarning, "Matrix is exactly singular"),
        (ConvergenceWarning, "The maximum number of iterations was raised"),
        (RuntimeWarning, "No singular matrix was met; the fit is fine"),
        (UserWarning, removed + "; the refit then failed"),
        (UserWarning, EVERY_TERM_REMOVED.format(0.5)),
        (RuntimeWarning, removed),
    ]:
        X, y = _stand_in(monkeypatch, [0, 2, 0], warned=[(category, message)])
        with pytest.raises(RuntimeError) as failed:
            stlsq_terms(X, y, AS_THEY_ARE, 0.2, 0.05)
        assert str(failed.value) == (
            f"STLSQ fit unusable, {category.__name__}: {message}"
        ), message


def test_a_threshold_above_every_coefficient_gives_the_empty_set():
    """pysindy says so in the words of ``EVERY_TERM_REMOVED``, a UserWarning:
    the fit gives no term, with neither a failure nor a remark."""
    pytest.importorskip("pysindy")
    from pysindy.optimizers import STLSQ

    X, y = _one_true_term()
    with warnings.catch_warnings(record=True) as caught:
        warnings.simplefilter("always")
        STLSQ(threshold=5.0, alpha=0.05).fit(X, y)
    assert [(item.category, str(item.message)) for item in caught] == [
        (UserWarning, EVERY_TERM_REMOVED.format(5.0))
    ]
    for scaling in SCALINGS:
        kept, notes = stlsq_terms(X, y, scaling, 5.0, 0.05)
        assert not kept.any() and notes == [], scaling


def test_an_answer_with_a_coefficient_that_is_not_finite_fails(monkeypatch):
    """Whatever the warnings said, and with a support that agrees with
    it."""
    for value in (np.inf, -np.inf, np.nan):
        X, y = _stand_in(monkeypatch, [0, value, 0], support=[0, 1, 0])
        with pytest.raises(RuntimeError, match="not finite"):
            stlsq_terms(X, y, AS_THEY_ARE, 0.1, 0.05)


def test_an_answer_whose_support_is_not_that_of_the_refit_fails(monkeypatch):
    """A kept term with a refitted coefficient of zero, and a nonzero
    coefficient outside the support."""
    for coefficients, support in [
        ([0, 2, 0], [1, 1, 0]),
        ([1, 2, 0], [0, 1, 0]),
    ]:
        X, y = _stand_in(monkeypatch, coefficients, support=support)
        with pytest.raises(RuntimeError, match="not the support of the refit"):
            stlsq_terms(X, y, AS_THEY_ARE, 0.1, 0.05)


def _one_true_term():
    rng = np.random.default_rng(5)
    X = np.linalg.qr(rng.normal(size=(40, 3)))[0]
    return X, 2.0 * X[:, 1]


def test_a_remark_on_a_fit_keeps_its_answer(monkeypatch):
    """A FutureWarning during a fit that finds the one true term: the term
    stays and the warning is kept; failing the fit would have put the
    graph at the largest distance, all 12 candidate edges."""
    pytest.importorskip("pysindy")
    from pysindy.optimizers import STLSQ

    X, y = _one_true_term()
    assert _terms(X, y, AS_THEY_ARE, 0.1, 0.05) == [False, True, False]
    fit = STLSQ.fit

    def remarked(self, *args, **kwargs):
        warnings.warn("A default will change", FutureWarning)
        return fit(self, *args, **kwargs)

    monkeypatch.setattr(STLSQ, "fit", remarked)
    kept, notes = stlsq_terms(X, y, AS_THEY_ARE, 0.1, 0.05)
    assert kept.tolist() == [False, True, False]
    assert notes == ["FutureWarning: A default will change"]


def test_a_warning_of_the_estimators_constructor_is_recorded(monkeypatch):
    """A warning given when STLSQ is made speaks of the fit as much as one
    given during it."""
    pytest.importorskip("pysindy")
    import pysindy.optimizers

    class Remarked(pysindy.optimizers.STLSQ):
        def __init__(self, *args, **kwargs):
            warnings.warn("A parameter will be renamed", FutureWarning)
            super().__init__(*args, **kwargs)

    monkeypatch.setattr(pysindy.optimizers, "STLSQ", Remarked)
    X, y = _one_true_term()
    kept, notes = stlsq_terms(X, y, AS_THEY_ARE, 0.1, 0.05)
    assert kept.tolist() == [False, True, False]
    assert notes == ["FutureWarning: A parameter will be renamed"]


def test_a_fit_that_did_not_converge_fails(monkeypatch):
    """One iteration of STLSQ, which then removes a small term: pysindy
    warns that the fit did not converge, and the fit fails."""
    pytest.importorskip("pysindy")
    import pysindy.optimizers

    X, _ = _one_true_term()
    y = 2.0 * X[:, 0] + 0.05 * X[:, 1] + X[:, 2]
    assert _terms(X, y, AS_THEY_ARE, 0.1, 0.05) == [True, False, True]
    short = partial(pysindy.optimizers.STLSQ, max_iter=1)
    monkeypatch.setattr(pysindy.optimizers, "STLSQ", short)
    with pytest.raises(
        RuntimeError,
        match="unusable, ConvergenceWarning: STLSQ did not converge",
    ):
        stlsq_terms(X, y, AS_THEY_ARE, 0.1, 0.05)


def test_the_scalings_are_those_of_pysindy(eq03):
    pytest.importorskip("pysindy")
    from pysindy.optimizers import STLSQ

    _, sample = eq03
    for part in sample.scorer.rows.values():
        for threshold in (0.01, 0.1, 0.5):
            plain = STLSQ(threshold=threshold, alpha=0.05).fit(part.X, part.y)
            mine, _ = stlsq_terms(part.X, part.y, AS_THEY_ARE, threshold, 0.05)
            assert np.array_equal(mine, plain.coef_[0] != 0)
            target = part.y / np.linalg.norm(part.y)
            normalised = STLSQ(
                threshold=threshold, alpha=0.05, normalize_columns=True
            ).fit(part.X, target)
            mine, _ = stlsq_terms(part.X, part.y, UNIT_NORM, threshold, 0.05)
            assert np.array_equal(mine, normalised.coef_[0] != 0)


def test_a_run_rebuilds_the_samples_and_does_not_depend_on_the_workers():
    pytest.importorskip("pysindy")
    config = sindy_config(
        bases=1,
        models=("eq03", "lab09-heat"),
        grid=(("threshold", (0.02, 0.1)), ("alpha", (0.05,))),
    )
    one, record = run_sindy(config, 1)
    two, pooled = run_sindy(config, 2)
    for name, values in one.items():
        assert np.array_equal(values, two[name]), name
    assert record == pooled
    assert record["failures"] == [] and record["warnings"] == []
    assert not one["sample_failed"].any() and not one["failed"].any()
    collection = read_collection(config)
    assert np.array_equal(one["truth"], collection["truth"][one["row"]])
    assert set(one["model"].tolist()) == {"eq03", "lab09-heat"}
    # Every answer is a graph on the edges the sample has.
    assert not (one["graphs"] & ~one["available"][:, None, None]).any()
    task = sample_task(collection, int(one["row"][0]))
    assert one["rows_digest"][0] == rows_digest(rebuild(task))


# ---------------------------------------------------------------------
# The tables of scripts/run_q1_baselines.py


@pytest.fixture(scope="module")
def script():
    path = Path(__file__).resolve().parents[1] / "scripts"
    spec = importlib.util.spec_from_file_location(
        "run_q1_baselines", path / "run_q1_baselines.py"
    )
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


CRITERIA = ("stability term", "no stability term", "doubled edge price")
TUNED = f"STLSQ tuned, the model left out, {AS_THEY_ARE}"
DEFAULT_ROW = f"STLSQ default ({describe(DEFAULT)}), {AS_THEY_ARE}"


def _parts():
    """A SINDy part and a part of the criteria on twelve samples: model a
    (synthetic), base samples 0 and 1 at four levels each; model b (lab),
    base sample 0 at four levels. STLSQ gives the true graph everywhere;
    the stability term gives it tied with another graph, J without the
    stability term alone, the doubled price never."""
    count = 12
    common = {
        "row": np.arange(count) + 100,
        "kind": np.array(["synthetic"] * 8 + ["lab"] * 4),
        "model": np.array(["a"] * 8 + ["b"] * 4),
        "base": np.array([0, 1] * 4 + [0] * 4),
        "level": np.array([0, 0, 1, 1, 2, 2, 3, 3, 0, 1, 2, 3]),
        "available": np.ones((count, CANDIDATES), dtype=bool),
        "truth": np.tile(TRUE, (count, 1)),
        "rows_digest": np.array([f"d{n}" for n in range(count)]),
        "sample_failed": np.zeros(count, dtype=bool),
    }
    config = SindyConfig(grid=(("threshold", (0.1,)), ("alpha", (0.05,))))
    shape = (count, len(config.scalings), len(config.settings))
    arrays = {
        **{name: np.array(value) for name, value in common.items()},
        "failed": np.zeros(shape, dtype=bool),
        "graphs": np.tile(TRUE, shape + (1,)),
    }
    minimiser = np.zeros((count, len(CRITERIA), CANDIDATES), dtype=bool)
    minimiser[:, :2] = TRUE
    stored = {
        **{name: np.array(value) for name, value in common.items()},
        "minimiser": minimiser,
        "minimisers": np.tile([2, 1, 1], (count, 1)),
        "failed": np.zeros((count, len(CRITERIA)), dtype=bool),
    }
    record = {"failures": [], "warnings": []}
    return config, arrays, record, stored, {"criteria": list(CRITERIA)}


def _sindy_tables(script, parts):
    config, arrays, record, stored, stored_record = parts
    return script.equations_tables(
        arrays, record, config, stored, stored_record
    )


def _paired(tables, first, second):
    (table,) = [t for t in tables if "(iii) McNemar" in t.title]
    (row,) = [r for r in table.rows if r[:2] == [first, second]]
    return row[2:]


def test_the_sindy_tables_count_a_criterion_only_as_its_unique_minimiser(
    script,
):
    tables = _sindy_tables(script, _parts())
    recovery = tables[0]
    assert recovery.columns == [
        "method",
        "synthetic (8)",
        "lab (4)",
        "all (12)",
    ]
    rows = {row[0]: row[1:] for row in recovery.rows}
    assert rows["criterion stability term"] == ["0.000"] * 3
    assert rows["criterion no stability term"] == ["1.000"] * 3
    assert rows["criterion doubled edge price"] == ["0.000"] * 3
    assert rows[TUNED] == rows[DEFAULT_ROW] == ["1.000"] * 3
    # The note states the rules as they are applied: a failed fit costs
    # all twelve candidate edges in the tuning, and the strict rule is that
    # of the tables of the exact minimisers.
    (note,) = [n for n in recovery.notes if n.startswith("STLSQ (pysindy)")]
    assert (
        "a failed fit on one of those samples counts as a wrong graph at "
        "distance 12, all candidate edges of the family, whatever the "
        "number of edges available in that sample;"
    ) in note
    assert (
        "a tie with another graph counted as a miss, as in the tables of "
        "the exact minimisers of the equations;"
    ) in note


def test_the_sindy_mcnemar_pairs_base_samples(script):
    """STLSQ right on every copy, the stability term on none: model a has
    eight samples of two base samples, so 2:0 and p = 0.5, where pairing
    by sample would give 8:0."""
    tables = _sindy_tables(script, _parts())
    assert _paired(tables, TUNED, "criterion stability term") == [
        "2:0 p=0.5",
        "1:0 p=1",
        "3:0 p=0.25",
    ]
    assert (
        _paired(tables, TUNED, "criterion no stability term")
        == ["0:0 p=1"] * 3
    )


def test_the_sindy_tables_refuse_other_weak_form_rows(script):
    """A sample whose rows differ between the parts is refused by name; a
    sample one part could not rebuild is out of every row, counted."""
    parts = _parts()
    _, arrays, _, stored, _ = parts
    stored["rows_digest"][3] = "other"
    with pytest.raises(
        ValueError, match=r"row 103 \(a, base 1, level 1\): digest d3"
    ):
        _sindy_tables(script, parts)
    stored["rows_digest"][3] = ""
    stored["sample_failed"][3] = True
    stored["failed"][3] = True
    tables = _sindy_tables(script, parts)
    assert tables[0].columns == [
        "method",
        "synthetic (7)",
        "lab (4)",
        "all (11)",
    ]
    assert tables[0].notes[-1] == (
        "Samples that the SINDy part or the part of the criteria could not "
        "rebuild, left out of the evaluation of every row: synthetic 1 of 8, "
        "all 1 of 12. They stay in the tuning, which reads every sample of "
        "the SINDy part: one the SINDy part rebuilt enters the choice of the "
        "setting for the other models, one it could not is a failed fit of "
        "every setting there."
    )
    # Base sample (a, 1) has three copies left, still a win of STLSQ.
    assert _paired(tables, TUNED, "criterion stability term")[0] == (
        "2:0 p=0.5"
    )


def test_the_sindy_tables_count_failures_and_warnings(script):
    """Every fit on the first sample failed: a miss counted and marked in
    the shares, left out of the means, a wrong answer of STLSQ in
    McNemar. The warnings of usable fits are counted in a note."""
    parts = _parts()
    _, arrays, record, _, _ = parts
    arrays["failed"][0] = True
    record["warnings"] = [
        {"warning": "F: a", "count": 5, "first": {"task": [], "variant": ""}},
        {"warning": "U: b", "count": 2, "first": {"task": [], "variant": ""}},
    ]
    tables = _sindy_tables(script, parts)
    rows = {row[0]: row[1:] for row in tables[0].rows}
    assert rows[DEFAULT_ROW] == [
        f"{7 / 8:.3f} [1 failed]",
        "1.000",
        f"{11 / 12:.3f} [1 failed]",
    ]
    assert (
        "Warnings of fits that stayed usable: 7 (2 distinct, kept in the "
        "record of the part), the fit of each child apart, also where the "
        "fit of another child of the sample failed. A fit fails on an "
        "exception, on a warning other than a notice about the interface "
        "of a package (DeprecationWarning, PendingDeprecationWarning, "
        "FutureWarning: the warnings kept), on a coefficient that is not "
        "finite, and on terms with a nonzero coefficient that are not the "
        "support of the refit. The warning by which STLSQ says, word for "
        "word, that the threshold removed every term of a child is an "
        "answer, the empty set of terms."
    ) in tables[0].notes
    (distances,) = [t for t in tables if "precision / recall" in t.title]
    (row,) = [r for r in distances.rows if r[0] == DEFAULT_ROW]
    assert row[1:] == [
        "0.00 / 1.000 / 1.000 [7]",
        "0.00 / 1.000 / 1.000",
        "0.00 / 1.000 / 1.000 [11]",
    ]
    # Base sample (a, 0): STLSQ right on three copies, the criterion on four.
    assert _paired(tables, TUNED, "criterion no stability term")[0] == (
        "0:1 p=1 [1 / 0 failed]"
    )


def test_a_model_without_a_fit_on_the_other_models_has_no_tuned_setting(
    script,
):
    """Every fit on the samples of model a fails with the columns as they
    are. Model b is tuned on a alone, so no setting is eligible there: b
    has no tuned setting, and its four samples are failed runs of the
    tuned row, where the default, which never ran on a, would have given
    the true graph on all four. Model a is tuned on b, where the default
    ran."""
    parts = _parts()
    _, arrays, _, _, _ = parts
    arrays["failed"][:8, 0] = True
    tables = _sindy_tables(script, parts)
    rows = {row[0]: row[1:] for row in tables[0].rows}
    assert rows[DEFAULT_ROW] == [
        "0.000 [8 failed]",
        "1.000",
        f"{4 / 12:.3f} [8 failed]",
    ]
    assert rows[TUNED] == [
        "0.000 [8 failed]",
        "0.000 [4 failed]",
        "0.000 [12 failed]",
    ]
    assert (
        rows[f"STLSQ tuned, the model left out, {UNIT_NORM}"] == ["1.000"] * 3
    )
    (settings,) = [t for t in tables if "(iv)" in t.title]
    assert settings.rows == [
        ["a", "synthetic", describe(DEFAULT), describe(DEFAULT)],
        ["b", "lab", "none (no fit)", describe(DEFAULT)],
    ]
    assert settings.notes[-1].startswith("none (no fit): no setting")
    # The base sample of b: STLSQ failed on its four copies.
    assert _paired(tables, TUNED, "criterion no stability term")[1] == (
        "0:1 p=1 [4 / 0 failed]"
    )
