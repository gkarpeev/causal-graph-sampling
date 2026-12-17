"""Physical signals underlying the wave, two-body and light tunnel graphs."""

import json
from dataclasses import replace
from pathlib import Path

import numpy as np

from eqgraph.collection import SETUP, generator
from eqgraph.config import DEFAULT_CONFIG
from eqgraph.equations import EQUATIONS
from eqgraph.simulate import simulate
from eqgraph.synthetic import make_setup

from . import chambers, lumped
from .experiment import SAMPLES, stream
from .experiment_chambers import ONE_CHANNEL
from .experiment_lumped import FAMILY

ROOT = Path(__file__).resolve().parents[2]
RESULTS = ROOT / "results/q1"
RECORDINGS = (chambers.REFERENCE, "uniform_red_mid", "uniform_t_ir_1_mid")
RECORDS = 20


def damped_wave():
    """Recover the periodic field of chain_trace before measurement noise."""
    trace = json.loads((RESULTS / "chain_trace.json").read_text("utf-8"))
    config = trace["configuration"]
    row = config["row"]
    with np.load(ROOT / config["collection"]) as archive:
        key = tuple(
            archive[k][row] for k in ("kind", "model", "base", "level")
        )
        if row != 1680 or key != ("synthetic", "eq08", 0, 0):
            raise ValueError(f"Unexpected wave at row {row}: {key}")
        rng = generator(DEFAULT_CONFIG, ("synthetic", 8, 0), 0, SETUP)
        setup = make_setup(EQUATIONS[7], rng, DEFAULT_CONFIG)
        if not np.array_equal(setup.weights, archive["weights"][row]):
            raise ValueError("Wave parameters differ from the collection")
    return simulate(setup)


def motion():
    """Displacements at every integration step of the observational run.

    Keep the run length, drive and calibration sample exactly as in
    lumped_dataset. A finer output grid in the second call changes only
    the accelerometer errors, drawn after the forces and never fed back.
    """
    path = RESULTS / "lumped/lumped_collection.json"
    record = json.loads(path.read_text("utf-8"))
    item = next(
        s
        for s in record["systems"]
        if s["reading"] == lumped.MECHANICAL and s["bodies"] == 2
    )
    elements = tuple(lumped.Element(k, ids) for k, *ids in item["elements"])
    system = lumped.LumpedSystem(
        lumped.Layout(2, elements, item["driven"]),
        item["masses"],
        item["coefficients"],
        spacing=item["spacing"],
        time_step=item["time_step"],
    )
    forces = {
        k
        for k, level in zip(system.names, system.layers)
        if level == lumped.ELEMENT
    }
    if system.layout.driven or forces != {"s12", "s2", "d1", "d12"}:
        raise ValueError("The two-body layout differs from the drawing")
    config = record["configuration"]["collection"]
    rng = stream(config["seed"], FAMILY, item["index"], SAMPLES)
    rows = config["observational"]
    drive = lumped.lumped_drive(system, rows, rng)
    clean = lumped.simulate_lumped(
        system, rows, np.zeros(system.node_count), rng, drive
    )
    noise = config["noise_share"] * clean.std(axis=0, ddof=1)
    noise[system.layers == lumped.STATE] = 0
    steps = 1 + (rows - 1) * system.spacing
    states = lumped.simulate_lumped(
        replace(system, spacing=1), steps, noise, rng, drive
    )
    return np.arange(steps) * system.time_step, states[:, :2], system.spacing


def tunnel_signals(directory):
    """First settings and readings with elapsed seconds, plus medians."""
    data = chambers.read_experiments(directory, RECORDINGS)
    ref = data[chambers.REFERENCE]
    values = np.column_stack([ref.column(k)[:RECORDS] for k in ONE_CHANNEL])
    # Experiment retains the chamber variables but omits the clock.
    time = np.loadtxt(
        directory / f"{ref.name}.csv",
        delimiter=",",
        skiprows=1,
        usecols=chambers.COLUMNS.index("timestamp"),
        max_rows=RECORDS,
    )
    if np.any(np.diff(time) <= 0):
        raise ValueError("The time stamps must increase")
    return time - time[0], values, [_medians(data[k]) for k in RECORDINGS]


def _medians(experiment):
    red = experiment.column("red")
    (exposure,) = np.unique(experiment.column("t_ir_1"))
    return {
        "experiment": experiment.name,
        "rows": len(red),
        "red_min": red.min(),
        "red_max": red.max(),
        "t_ir_1": exposure,
        **{
            f"{k}_median": np.median(experiment.column(k))
            for k in ONE_CHANNEL[3:]
        },
    }
