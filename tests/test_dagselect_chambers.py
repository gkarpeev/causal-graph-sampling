"""The light-tunnel reader, its checks and the datasets built from it.

Most tests write a small directory in the layout of the published files
(46 columns, one file per experiment, a manifest) from a linear model
over the true graph. The tests on the real files run when
DAGSELECT_CHAMBERS_DIR names the directory that
scripts/fetch_q1_chambers.py extracted, and are skipped otherwise.
"""

import csv
import importlib.util
import json
import os
import shutil
import zipfile
from pathlib import Path

import numpy as np
import pytest

from dagselect.chambers import (
    ACTUATORS,
    COLUMNS,
    DATASET,
    EXPERIMENTS,
    MANIFEST,
    PARAMETERS,
    REFERENCE,
    SENSORS,
    TRUE_CHILDREN,
    TRUE_EDGES,
    VARIABLES,
    chambers_dataset,
    experiment_target,
    informative_experiments,
    read_experiments,
    regime_targets,
    true_adjacency,
    write_manifest,
)
from dagselect.data import DO, OBSERVATIONAL

ENVIRONMENT = "DAGSELECT_CHAMBERS_DIR"
REAL = os.environ.get(ENVIRONMENT)
SCRIPT = Path(__file__).resolve().parents[1] / "scripts/fetch_q1_chambers.py"
MAIN = ("red", "green", "blue", "current", "ir_1", "vis_1", "ir_2", "vis_2")
PAPER = (
    "red", "green", "blue", "current", "ir_1", "ir_2", "ir_3", "vis_1",
    "vis_2", "vis_3", "pol_1", "pol_2", "angle_1", "angle_2", "l_11",
    "l_12", "l_21", "l_22", "l_31", "l_32",
)  # fmt: skip
# Ranges of the actuators and settings of the parameters in the
# reference, as on the dataset page.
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
# The synthetic experiments: what each changes, and its flag.
CHANGES = {
    REFERENCE: {},
    "uniform_red_mid": {"red": (86, 170)},
    "uniform_red_strong": {"red": (171, 255)},
    "uniform_green_mid": {"green": (86, 170)},
    "uniform_t_ir_1_mid": {"t_ir_1": 1.0},
    "uniform_l_11_mid": {"l_11": (171, 255)},
    "uniform_pol_1_mid": {"pol_1": (26, 65)},
}
SMALL_ROWS = {name: 400 if name == REFERENCE else 200 for name in CHANGES}


def _columns(rng, rows, changes):
    """One experiment of a linear tunnel: each sensor is the sum of its
    actuator parents times the ratio of its parameters to their reference
    settings, plus noise."""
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


def _write(path, columns, flag, config="standard", intervention=1.0):
    rows = len(columns["red"])
    columns = {
        **columns,
        "timestamp": 1000.0 * flag + np.arange(rows),
        "counter": np.arange(rows, dtype=float),
        "flag": np.full(rows, float(flag)),
        "intervention": np.full(rows, intervention),
        "camera": np.zeros(rows),
        "v_board": np.full(rows, 1023.0),
        "v_reg": np.full(rows, 950.0),
    }
    with open(path, "w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle)
        writer.writerow(COLUMNS)
        for row in range(rows):
            writer.writerow(
                [
                    config
                    if name == "config"
                    else str(float(columns[name][row]))
                    for name in COLUMNS
                ]
            )


@pytest.fixture(scope="module")
def synthetic(tmp_path_factory):
    directory = tmp_path_factory.mktemp("tunnel")
    rng = np.random.default_rng(7)
    for flag, (name, changes) in enumerate(CHANGES.items()):
        columns = _columns(rng, SMALL_ROWS[name], changes)
        _write(directory / f"{name}.csv", columns, flag)
    write_manifest(directory, {"made_by": "test"})
    return directory


@pytest.fixture()
def copy(synthetic, tmp_path):
    """A copy of the synthetic directory that a test may spoil."""
    target = tmp_path / "copy"
    shutil.copytree(synthetic, target)
    return target


def _read(directory, names=tuple(CHANGES)):
    return read_experiments(directory, names, rows=SMALL_ROWS)


def test_true_graph_is_the_published_bipartite_graph():
    assert len(VARIABLES) == 38 and len(COLUMNS) == 46
    assert len(TRUE_EDGES) == len(set(TRUE_EDGES)) == 57
    assert {p for p, _ in TRUE_EDGES} == set(TRUE_CHILDREN)
    assert {c for _, c in TRUE_EDGES} == set(SENSORS)
    assert ("pol_1", "ir_3") in TRUE_EDGES
    assert ("pol_1", "ir_1") not in TRUE_EDGES
    assert ("l_21", "vis_2") in TRUE_EDGES
    assert true_adjacency(MAIN).sum() == 15
    assert true_adjacency(MAIN + ("ir_3", "vis_3")).sum() == 21
    assert true_adjacency(PAPER).sum() == 39
    adjacency = true_adjacency(("vis_2", "red"))
    assert adjacency.tolist() == [[False, False], [True, False]]


def test_names_give_target_and_strength():
    assert len(EXPERIMENTS) == 59
    assert experiment_target("uniform_osr_angle_1_weak") == (
        "osr_angle_1",
        "weak",
    )
    assert experiment_target("uniform_t_vis_3_strong") == ("t_vis_3", "strong")
    assert experiment_target(REFERENCE) == (None, None)
    # The dataset page writes osr_1; the files and columns say osr_angle_1.
    for wrong in ("uniform_osr_1_weak", "uniform_red_weak", "red_mid"):
        with pytest.raises(ValueError, match="not an experiment"):
            experiment_target(wrong)


def test_targets_of_listed_and_unlisted_variables():
    assert regime_targets("uniform_red_mid", MAIN) == (0,)
    # The exposure time of ir_1 changes the mechanism of ir_1.
    assert regime_targets("uniform_t_ir_1_mid", MAIN) == (4,)
    # An unlisted LED changes both sensors of its pair.
    assert regime_targets("uniform_l_11_mid", MAIN) == (4, 5)
    assert regime_targets("uniform_l_11_mid", PAPER) == (14,)
    with pytest.raises(ValueError, match="no listed variable depends"):
        regime_targets("uniform_pol_1_mid", MAIN)
    assert "uniform_pol_1_mid" not in informative_experiments(MAIN)
    assert "uniform_t_ir_1_weak" in informative_experiments(MAIN)
    assert len(informative_experiments(MAIN)) == 33


def test_synthetic_files_read_and_pass_every_check(synthetic):
    experiments = _read(synthetic)
    assert list(experiments) == list(CHANGES)
    red = experiments["uniform_red_mid"]
    assert (red.target, red.strength) == ("red", "mid")
    assert red.values.shape == (200, 38)
    assert red.column("red").min() >= 86


def test_a_changed_file_fails_the_manifest(copy):
    path = copy / "uniform_red_mid.csv"
    path.write_text(path.read_text().replace("standard", "standarD", 1))
    with pytest.raises(ValueError, match="differs from the manifest"):
        _read(copy)
    (copy / MANIFEST).unlink()
    with pytest.raises(FileNotFoundError, match="fetch_q1_chambers"):
        _read(copy)


def _rewrite(directory, name, transform):
    """Apply ``transform`` to the rows (header included) of a file and
    record the new file in the manifest, so that only the content check
    can object."""
    path = directory / f"{name}.csv"
    with open(path, newline="") as handle:
        rows = list(csv.reader(handle))
    with open(path, "w", newline="") as handle:
        csv.writer(handle).writerows(transform(rows))
    write_manifest(directory, {"made_by": "test"})


def test_columns_and_rows_are_checked(copy):
    def swap(rows):
        return [[row[1], row[0], *row[2:]] for row in rows]

    _rewrite(copy, "uniform_green_mid", swap)
    with pytest.raises(ValueError, match="other columns"):
        _read(copy)
    _rewrite(copy, "uniform_green_mid", swap)
    _rewrite(copy, "uniform_green_mid", lambda rows: rows[:-1])
    with pytest.raises(ValueError, match="has 199 rows"):
        _read(copy)
    # Without ``rows`` the published counts apply.
    with pytest.raises(ValueError, match="has 400 rows, .* has 10000"):
        read_experiments(copy, ("uniform_red_mid",))


def test_rows_must_follow_a_setting_of_the_standard_tunnel(copy):
    position = COLUMNS.index("intervention")

    def unmark(rows):
        rows[5][position] = "0.0"
        return rows

    _rewrite(copy, "uniform_red_mid", unmark)
    with pytest.raises(ValueError, match="intervention != 1"):
        _read(copy)
    columns = _columns(
        np.random.default_rng(1), 200, CHANGES["uniform_red_mid"]
    )
    _write(copy / "uniform_red_mid.csv", columns, 1, config="linked")
    write_manifest(copy, {"made_by": "test"})
    with pytest.raises(ValueError, match="not of the standard tunnel"):
        _read(copy)


def _replace(directory, name, changes, flag):
    columns = _columns(np.random.default_rng(3), SMALL_ROWS[name], changes)
    _write(directory / f"{name}.csv", columns, flag)
    write_manifest(directory, {"made_by": "test"})


def test_the_name_must_match_the_column_that_moved(copy):
    flag = list(CHANGES).index("uniform_red_mid")
    _replace(copy, "uniform_red_mid", {"green": (86, 170)}, flag)
    with pytest.raises(ValueError, match=r"moved are \('green',\)"):
        _read(copy)
    # The named variable must be the only one that moved.
    both = {"red": (86, 170), "green": (86, 170)}
    _replace(copy, "uniform_red_mid", both, flag)
    with pytest.raises(ValueError, match=r"moved are \('red', 'green'\)"):
        _read(copy)
    # A sensor outside the children of the target must not move.
    _replace(copy, "uniform_red_mid", {"red": (86, 170)}, flag)
    position = COLUMNS.index("angle_1")

    def shift(rows):
        for row in rows[1:]:
            row[position] = repr(float(row[position]) + 500.0)
        return rows

    _rewrite(copy, "uniform_red_mid", shift)
    with pytest.raises(ValueError, match=r"\['angle_1'\] moved"):
        _read(copy)


def test_shifts_must_grow_with_the_strength(copy):
    mid, strong = copy / "uniform_red_mid.csv", copy / "uniform_red_strong.csv"
    mid.rename(copy / "swap.csv")
    strong.rename(mid)
    (copy / "swap.csv").rename(strong)
    write_manifest(copy, {"made_by": "test"})
    with pytest.raises(ValueError, match="do not grow with the strength"):
        _read(copy)


def test_flags_must_differ_between_files(copy):
    _replace(copy, "uniform_green_mid", CHANGES["uniform_green_mid"], 1)
    with pytest.raises(ValueError, match="share a flag"):
        _read(copy)


def test_dataset_regimes_targets_and_truth(synthetic):
    experiments = _read(synthetic)
    chosen = ("uniform_red_mid", "uniform_t_ir_1_mid", "uniform_l_11_mid")
    raw = chambers_dataset(
        experiments,
        MAIN,
        chosen,
        np.random.default_rng(5),
        observational=120,
        interventional=50,
        standardise=False,
    )
    assert raw.names == MAIN
    assert [r.kind for r in raw.regimes] == [OBSERVATIONAL] + [DO] * 3
    assert [r.targets for r in raw.regimes] == [(), (0,), (4,), (4, 5)]
    assert [r.size for r in raw.regimes] == [120, 50, 50, 50]
    assert np.array_equal(raw.true_adjacency, true_adjacency(MAIN))
    assert raw.admissible.sum() == 8 * 7
    # Rows are distinct rows of their files.
    columns = [VARIABLES.index(v) for v in MAIN]
    for regime, name in zip(raw.regimes, (REFERENCE,) + chosen):
        rows = {tuple(r) for r in experiments[name].values[:, columns]}
        drawn = {tuple(r) for r in regime.samples}
        assert len(drawn) == regime.size and drawn <= rows
    scaled = chambers_dataset(
        experiments, MAIN, chosen, np.random.default_rng(5), 120, 50
    )
    first = raw.regimes[0].samples
    centre, scale = first.mean(axis=0), first.std(axis=0, ddof=1)
    for before, after in zip(raw.regimes, scaled.regimes):
        assert np.allclose((before.samples - centre) / scale, after.samples)


def test_columns_follow_the_order_of_the_variables(synthetic):
    """Variables listed out of the order of the files: each column of a
    regime is the variable named at its place, row by row."""
    experiments = _read(synthetic)
    shuffled = ("vis_1", "red", "current", "ir_1", "green", "blue")
    chosen = ("uniform_red_mid", "uniform_l_11_mid")
    raw = chambers_dataset(
        experiments,
        shuffled,
        chosen,
        np.random.default_rng(2),
        observational=120,
        interventional=50,
        standardise=False,
    )
    assert raw.names == shuffled
    assert [r.targets for r in raw.regimes[1:]] == [(1,), (3, 0)]
    columns = [VARIABLES.index(v) for v in shuffled]
    for regime, name in zip(raw.regimes, (REFERENCE,) + chosen):
        rows = {tuple(r) for r in experiments[name].values[:, columns]}
        assert {tuple(r) for r in regime.samples} <= rows
    np.testing.assert_array_equal(raw.true_adjacency, true_adjacency(shuffled))


def test_rows_are_drawn_at_random_from_the_whole_file(synthetic):
    """Rows of every regime are a random subset of its file, in file
    order: other seeds draw other rows, and they are not the first ones."""
    experiments = _read(synthetic)
    columns = [VARIABLES.index(v) for v in MAIN]
    drawn = []
    for seed in (1, 2):
        raw = chambers_dataset(
            experiments,
            MAIN,
            ("uniform_red_mid",),
            np.random.default_rng(seed),
            observational=120,
            interventional=50,
            standardise=False,
        )
        drawn.append(raw)
        for regime, name in zip(raw.regimes, (REFERENCE, "uniform_red_mid")):
            values = experiments[name].values[:, columns]
            # Each drawn row is at a position of the file, in increasing
            # order, and the positions reach past the first rows.
            where = [
                int(np.flatnonzero(np.all(values == row, axis=1))[0])
                for row in regime.samples
            ]
            assert where == sorted(set(where))
            assert where[-1] >= regime.size
    for first, second in zip(drawn[0].regimes, drawn[1].regimes):
        assert not np.array_equal(first.samples, second.samples)


def test_dataset_refuses_what_it_cannot_describe(synthetic):
    experiments = _read(synthetic)
    rng = np.random.default_rng(0)
    with pytest.raises(ValueError, match="no listed variable depends"):
        chambers_dataset(experiments, MAIN, ("uniform_pol_1_mid",), rng)
    with pytest.raises(ValueError, match="constant in uniform_reference"):
        chambers_dataset(
            experiments, ("red", "ir_1", "t_ir_1"), ("uniform_red_mid",), rng
        )
    with pytest.raises(ValueError, match="200 rows; 201 were asked"):
        chambers_dataset(
            experiments, MAIN, ("uniform_red_mid",), rng, 100, 201
        )


def _fetch_module():
    spec = importlib.util.spec_from_file_location("fetch_chambers", SCRIPT)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_fetch_verifies_the_archive_and_its_members(tmp_path):
    fetch = _fetch_module()
    archive = tmp_path / "data.zip"
    with zipfile.ZipFile(archive, "w") as opened:
        opened.writestr(f"{DATASET}/{REFERENCE}.csv", "a,b\n")
        opened.writestr(f"{DATASET}/../evil.csv", "a,b\n")
    size = archive.stat().st_size
    with pytest.raises(ValueError, match="md5"):
        fetch.verify_archive(archive, size=size)
    with pytest.raises(ValueError, match="bytes, expected"):
        fetch.verify_archive(archive, size=size + 1)
    target = tmp_path / "out"
    target.mkdir()
    with pytest.raises(ValueError, match="unexpected"):
        fetch.extract(archive, target, (REFERENCE,))
    assert not any(target.iterdir())
    clean = tmp_path / "clean.zip"
    with zipfile.ZipFile(clean, "w") as opened:
        opened.writestr(f"{DATASET}/{REFERENCE}.csv", "a,b\n")
    with pytest.raises(ValueError, match="lacks"):
        fetch.extract(clean, target, (REFERENCE, "uniform_red_mid"))
    fetch.extract(clean, target, (REFERENCE,))
    assert (target / f"{REFERENCE}.csv").read_text() == "a,b\n"


needs_real = pytest.mark.skipif(
    REAL is None, reason=f"{ENVIRONMENT} does not name the extracted data"
)


@pytest.fixture(scope="module")
def real():
    return read_experiments(Path(REAL))


@needs_real
def test_real_files_pass_every_check(real):
    assert list(real) == list(EXPERIMENTS)
    assert real[REFERENCE].values.shape == (10_000, 38)
    manifest = json.loads((Path(REAL) / MANIFEST).read_text())
    assert len(manifest["files"]) == 59
    # Every actuator is drawn in the reference; every parameter is fixed.
    reference = real[REFERENCE]
    for variable in ACTUATORS:
        assert np.ptp(reference.column(variable)) > 0
    for variable in PARAMETERS:
        assert np.ptp(reference.column(variable)) == 0


@needs_real
def test_real_main_dataset(real):
    colours = tuple(
        f"uniform_{c}_{s}"
        for c in ("red", "green", "blue")
        for s in ("mid", "strong")
    )
    dataset = chambers_dataset(
        real, MAIN, colours, np.random.default_rng(0), 300, 100
    )
    assert len(dataset.regimes) == 7
    assert dataset.true_adjacency.sum() == 15
    assert np.allclose(dataset.regimes[0].samples.mean(axis=0), 0.0)
