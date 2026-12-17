"""Reproduce the example rows from their stored graphs and regressions."""

import json
import re
import shutil
from dataclasses import replace

import matplotlib.pyplot as plt
import numpy as np
import pytest

from dagselect import baselines_equations as sindy
from dagselect import experiment_examples_tables as examples
from dagselect.experiment import fingerprint, save_part
from dagselect.experiment_equations import (
    DOUBLED,
    read_collection,
    rebuild,
    sample_task,
)
from dagselect.experiment_examples import run_chain_trace
from dagselect.experiment_examples_tables import (
    equation,
    equations_examples,
    trace_tables,
)
from dagselect.plots_graphs import chain_trace
from eqgraph.library import EDGES
from scripts import run_q1_examples as script


@pytest.fixture(scope="module")
def parts():
    return script.Parts(script.RESULTS)


def test_equation_follows_edge_order_and_prints_each_sign():
    weights = {"u_xx": 1.4341, "v": -0.5219, "u": -0.2}
    assert equation("v", weights) == "v_t = -0.200 u - 0.522 v + 1.434 u_xx"
    assert equation("u", {"v": 1}) == "u_t = 1.000 v"
    assert equation("v", {}) == "v_t = 0"
    assert equation("u", {"v": -0.0004}) == "u_t = 0.000 v"
    assert equation("u", {"v": 1, "u": -0.0004}) == "u_t = 1.000 v + 0.000 u"


@pytest.mark.parametrize("model", ["eq08", "eq05"])
def test_rows_reproduce_the_regression_and_the_sindy_choice(parts, model):
    criteria = parts["equations_criteria"]
    baseline = parts["baselines_equations"]
    table, record = equations_examples(criteria, baseline, [model])
    answers, _, settings = baseline
    models, choices = sindy.leave_one_model_out(answers, settings)
    column = list(models).index(model)
    scale = settings.scalings.index(sindy.AS_THEY_ARE)
    tuned = choices[scale, column]
    if model == "eq05":
        assert (
            tuned != choices[settings.scalings.index(sindy.UNIT_NORM), column]
        )
    arrays, info, config = criteria
    stored = read_collection(config)
    i = np.flatnonzero(
        (arrays["model"] == model)
        & (arrays["base"] == 0)
        & (arrays["level"] == 0)
    ).item()
    task = sample_task(stored, arrays["row"][i])
    sample = rebuild(task)
    graph = arrays["minimiser"][i, info["criteria"].index(DOUBLED.name)]
    assert len(record["rows"]) == len(table.rows) == 2
    for row in record["rows"]:
        assert row["tuned_setting"] == dict(settings.settings[tuned])
        assert (row["row"], row["base"], row["level"]) == (task.row, 0, 0)
        part = sample.scorer.rows[row["child"]]
        columns = [j for j, k in enumerate(part.edges) if graph[k]]
        x, y = part.X[:, columns], part.y
        coefficients = np.linalg.lstsq(x, y, rcond=None)[0]
        residual = y - x @ coefficients
        names = [EDGES[part.edges[j]].term for j in columns]
        assert row["n"] == len(y)
        assert row["fitted"] == pytest.approx(dict(zip(names, coefficients)))
        assert row["r2"] == pytest.approx(1 - residual @ residual / (y @ y))
    if model == "eq08":
        assert table.rows[1] == [
            "eq08",
            "v_t = -0.520 v + 1.450 u_xx",
            "v_t = -0.522 v + 1.434 u_xx",
            "0.9960",
            "yes",
            1,
            "v, u_xx",
            "u, u_xx",
            128,
        ]


@pytest.mark.parametrize(
    ("part", "key"),
    [
        ("equations_criteria", "minimiser"),
        ("equations_criteria", "minimisers"),
        ("equations_criteria", "rows_digest"),
        ("baselines_equations", "rows_digest"),
        ("equations_criteria", "available"),
        ("baselines_equations", "truth"),
    ],
)
def test_a_different_sample_or_minimiser_names_the_example(
    parts, monkeypatch, part, key
):
    arrays, record, _ = parts[part]
    i = np.flatnonzero(arrays["model"] == "eq05")[0]
    changed = arrays[key].copy()
    message = f"^eq05: .*{key}"
    if key == "minimiser":
        changed[i, record["criteria"].index(DOUBLED.name), 0] ^= True
    elif key == "minimisers":
        changed[i, record["criteria"].index(DOUBLED.name)] = 2
        message = "^eq05: Different number of minimisers, stored 2, rebuilt 1$"
    elif key == "rows_digest":
        message = re.escape(
            f"eq05: {part}: different rows_digest for row {arrays['row'][i]}, "
            f"stored different, rebuilt {changed[i]}"
        )
        message = f"^{message}$"
        changed[i] = "different"
    else:
        changed[i, 0] ^= True
    monkeypatch.setitem(arrays, key, changed)
    with pytest.raises(ValueError, match=message):
        equations_examples(
            parts["equations_criteria"],
            parts["baselines_equations"],
            ["eq05"],
            skip_missing=True,
        )


def test_the_fit_of_the_truth_is_checked_against_the_collection(
    parts, monkeypatch
):
    criteria = parts["equations_criteria"]
    stored = examples.read_examples(criteria[2])
    stored["truth_weights"][stored["model"] == "eq08", 0] += 0.001
    monkeypatch.setattr(examples, "read_examples", lambda config: stored)
    with pytest.raises(
        ValueError, match="^eq08: fit differs from truth_weights$"
    ):
        equations_examples(criteria, parts["baselines_equations"], ["eq08"])


def test_tables_flag_needs_only_the_two_equation_parts(tmp_path, monkeypatch):
    for part in ("equations_criteria", "baselines_equations"):
        for suffix in ("npz", "json"):
            name = f"{part}.{suffix}"
            (tmp_path / name).symlink_to(script.RESULTS / name)
    inputs = set(tmp_path.iterdir())
    monkeypatch.setattr(script, "RESULTS", tmp_path)
    monkeypatch.setattr(
        "sys.argv", ["run_q1_examples.py", "--tables", "--examples", "eq08"]
    )
    monkeypatch.setattr(
        script, "run_chain_trace", lambda *args: pytest.fail("ran chains")
    )
    script.main()
    path = tmp_path / "equations_examples.json"
    assert set(tmp_path.iterdir()) - inputs == {path, path.with_suffix(".md")}
    record = json.loads(path.read_text())
    assert [row["model"] for row in record["rows"]] == ["eq08", "eq08"]


def test_missing_source_stops_the_script_unless_omissions_are_requested(
    parts, tmp_path, monkeypatch
):
    def missing(task):
        if task.model == "eq05":
            raise FileNotFoundError(2, "No such file", "source.npz")
        return rebuild(task)

    monkeypatch.setattr(examples, "rebuild", missing)
    monkeypatch.setattr(script, "RESULTS", tmp_path)
    monkeypatch.setattr(script, "Parts", lambda path: parts)
    args = ["run_q1_examples.py", "--tables", "--examples", "eq05", "eq08"]
    monkeypatch.setattr("sys.argv", args)
    with pytest.raises(FileNotFoundError, match="source.npz"):
        script.main()
    assert not list(tmp_path.iterdir())
    monkeypatch.setattr("sys.argv", [*args, "--skip-missing"])
    script.main()
    text = (tmp_path / "equations_examples.md").read_text()
    record = json.loads((tmp_path / "equations_examples.json").read_text())
    assert "Could not rebuild eq05 because `source.npz` is missing." in text
    assert record["omitted"] == [{"model": "eq05", "file": "source.npz"}]
    assert [row["model"] for row in record["rows"]] == ["eq08", "eq08"]


@pytest.fixture(scope="module")
def trace(parts):
    arrays, _, config = parts["equations_criteria"]
    settings = script.trace_config((arrays, config))
    values, _ = run_chain_trace(settings)
    return values, settings


def test_the_trace_reproduces_every_array_of_the_same_wave(parts, trace):
    first, config = trace
    second, _ = run_chain_trace(config)
    assert first.keys() == second.keys()
    for name in first:
        np.testing.assert_array_equal(first[name], second[name], err_msg=name)
    saved, _, _ = parts["chain_trace"]
    for name in first:
        np.testing.assert_array_equal(first[name], saved[name], err_msg=name)
    criteria = parts["equations_criteria"][0]
    wave = np.flatnonzero(criteria["model"] == "eq08")[0]
    for key in ("model", "row", "base", "level", "rows_digest"):
        assert first[key] == criteria[key][wave]
    available = criteria["available"][wave]
    np.testing.assert_array_equal(
        first["truth"], criteria["truth"][wave, available]
    )
    assert first["edges"].tolist() == [
        [e.term, f"{e.child}_t"] for e, on in zip(EDGES, available) if on
    ]


def test_each_chain_moves_by_one_edge_and_reads_the_enumerated_loss(trace):
    data, config = trace
    states = data["states"]
    size = len(data["edges"])
    assert states.shape == (4, config.steps + 1, size)
    assert not states[0, 0].any()
    assert states[1:, 0].any(axis=1).all()
    changes = np.count_nonzero(states[:, 1:] != states[:, :-1], axis=2)
    assert (changes <= 1).all()
    np.testing.assert_array_equal(data["accepted"], changes == 1)
    losses = dict(zip(map(tuple, data["graphs"]), data["graph_losses"]))
    assert len(losses) == 2**size
    assert min(losses.values()) == data["minimum"]
    for path, values in zip(states, data["losses"], strict=True):
        assert [losses[tuple(state)] for state in path] == list(values)


def test_trace_rejects_a_foreign_rows_digest(parts):
    arrays, _, config = parts["equations_criteria"]
    settings = script.trace_config((arrays, config))
    message = (
        "^eq08: different rows_digest, configured foreign, "
        f"rebuilt {settings.rows_digest}$"
    )
    with pytest.raises(ValueError, match=message):
        run_chain_trace(replace(settings, rows_digest="foreign"))


def test_trace_loader_refuses_missing_or_stale_paths(tmp_path, trace):
    arrays, config = trace
    for suffix in ("npz", "json"):
        name = f"equations_criteria.{suffix}"
        (tmp_path / name).symlink_to(script.RESULTS / name)
    loader = script.Parts(tmp_path)
    runner = "scripts/run_q1_examples.py --trace-only"
    with pytest.raises(SystemExit) as missing:
        loader["chain_trace"]
    assert (
        str(missing.value)
        == f"chain_trace: not saved in {tmp_path}; run {runner}"
    )
    other = replace(config, seed=config.seed + 1)
    save_part(tmp_path, "chain_trace", arrays, {}, fingerprint(other))
    with pytest.raises(
        SystemExit,
        match="chain_trace: .*stale.*run_q1_examples.py --trace-only",
    ):
        loader["chain_trace"]
    loader.declared["chain_trace"] = replace(
        loader.declared["chain_trace"], runner="build_wave.py"
    )
    with pytest.raises(SystemExit, match="stale.*Rerun build_wave.py$"):
        loader["chain_trace"]


def test_trace_table_counts_misses_departures_and_records_by_hand():
    # Graph 3 minimises the loss. Chain 2 reaches only graph 2, the
    # generating graph. Chain 3 starts at the minimum and leaves twice.
    graphs = np.array([[0, 0], [0, 1], [1, 0], [1, 1]], dtype=bool)
    losses = np.array([12.0, 13.0, 11.0, 10.0])
    walk = np.array(
        [
            [0, 2, 3, 3, 3],
            [1, 0, 2, 2, 2],
            [3, 2, 3, 1, 3],
            [2, 2, 2, 3, 1],
        ]
    )
    arrays = dict(
        model="small",
        row=7,
        base=1,
        level=0,
        edges=np.array([["v", "u_t"], ["u", "v_t"]]),
        truth=graphs[2],
        graphs=graphs,
        graph_losses=losses,
        minimum=10.0,
        minimisers=graphs[[3]],
        states=graphs[walk],
        losses=losses[walk],
        accepted=walk[:, 1:] != walk[:, :-1],
        best=graphs[2],
        weights=np.array([1.0, 0.0]),
        truth_weights=np.array([0.90004, 0.0]),
        best_weights=np.array([0.90004, 0.0]),
    )
    info = dict(part="walk", fingerprint="sample", regression_rows=18)
    tables, record = trace_tables((arrays, info, None))
    sample, chains, path, equations = tables
    assert record["parts"] == {"walk": "sample"}
    # Relative masses are exp(-2), exp(-3), exp(-1) and 1.
    pi = 1 / (1 + np.exp(-1) + np.exp(-2) + np.exp(-3))
    assert record["minimiser_probability"] == pytest.approx(pi)
    assert record["lowest_probability"] == pytest.approx(pi * np.exp(-1))
    assert sample.rows == [
        ["small", 7, 1, 0, 18, 2, 4, "10.000000", 1, "no", "0.643914", 4]
    ]
    assert chains.rows == [
        [1, "empty", 0, "2.0", 2, "1.000", 2, 0, "no"],
        [2, "random", 1, "3.0", "not reached", "0.000", 2, 0, "yes"],
        [3, "random", 2, "0.0", 0, "0.667", 4, 2, "no"],
        [4, "random", 1, "1.0", 3, "0.333", 2, 1, "no"],
    ]
    assert record["chains"][1]["first"] is None
    assert record["chains"][2]["share"] == 2 / 3
    assert path.rows == [
        [0, "3.0", "u -> v_t", "v -> u_t", "yes"],
        [1, "2.0", "—", "v -> u_t", "yes"],
        [2, "1.0", "—", "—", "yes"],
    ]
    assert record["generating_weights"] == {"u": {"v": 1.0}, "v": {}}
    assert record["fitted_weights"] == {"u": {"v": 0.90004}, "v": {}}
    assert equations.rows == [
        ["u_t = 1.000 v", "u_t = 0.900 v"],
        ["v_t = 0", "v_t = 0"],
    ]


def test_stored_trace_table_matches_the_caption_without_running_chains(
    parts, tmp_path, monkeypatch
):
    part = parts["chain_trace"]
    saved = script.RESULTS / "chain_trace.json"
    original = json.loads(saved.read_text())
    table = original.pop("table")
    path = tmp_path / saved.name
    path.write_text(json.dumps(original))
    archive = path.with_suffix(".npz")
    shutil.copy(saved.with_suffix(".npz"), archive)
    monkeypatch.setattr(script, "RESULTS", tmp_path)
    monkeypatch.setattr(
        "sys.argv", ["run_q1_examples.py", "--tables", "--trace-only"]
    )
    monkeypatch.setattr(
        script, "run_chain_trace", lambda *args: pytest.fail("ran chains")
    )
    script.main()
    rebuilt = json.loads(path.read_text())
    assert rebuilt.pop("table") == table
    assert rebuilt == original
    assert archive.read_bytes() == saved.with_suffix(".npz").read_bytes()
    assert (
        path.with_suffix(".md").read_bytes()
        == saved.with_suffix(".md").read_bytes()
    )
    assert table["parts"] == {"chain_trace": original["fingerprint"]}
    figure, caption = chain_trace(part)
    plt.close(figure)
    assert caption["model / sample / base / level"] == [
        table[key] for key in ("model", "row", "base", "level")
    ]
    assert caption["graphs"] == table["graphs"]
    assert caption["π of lowest-loss graph"] == table["lowest_probability"]
    assert table["lowest_probability"] == table["minimiser_probability"]
    assert (
        caption["lowest-loss graph is generating"] == table["lowest_is_truth"]
    )
    assert caption[
        "chain / first step at minimum / share after first quarter"
    ] == [
        [row["chain"], row["first"], row["share"]] for row in table["chains"]
    ]
    assert (
        caption["steps shown"]
        == [row["step"] for row in table["records"] if row["drawn"]]
        == [0, 5, 8, 9, 17, 41]
    )
    assert caption["linear thresholds, step / loss gap"] == [
        table["step_threshold"],
        table["gap_threshold"],
    ]
    assert caption["generating equations"] == table["generating"]
    assert caption["equations of the lowest-loss graph"] == table["fitted"]
