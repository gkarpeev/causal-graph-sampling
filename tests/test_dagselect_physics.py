"""The physical examples refer to the same runs as the generating graphs."""

import os

import matplotlib.pyplot as plt
import numpy as np
import pytest
from PIL import Image

from dagselect import experiment_lumped, lumped, physics
from dagselect.experiment import SAMPLES, stream
from dagselect.experiment_chambers import ENVIRONMENT, data_directory
from scripts import make_q1_physics as figures


@pytest.fixture(scope="module")
def wave():
    if not (physics.RESULTS / "chain_trace.json").exists():
        pytest.skip("chain_trace is not stored")
    return physics.damped_wave()


def test_wave_grid_and_damped_fourier_modes(wave):
    np.testing.assert_allclose(wave.x, np.arange(256) * np.pi / 128)
    np.testing.assert_allclose(wave.t, np.arange(257) / 128)
    np.testing.assert_allclose(wave.u[0, 0], 0.27342717644)
    # Each harmonic of u_tt = c² u_xx - gamma u_t is a damped oscillator.
    c2, decay = 1.4495061070506337, 0.5201927979970072 / 2
    omega = np.sqrt(c2 * np.arange(1, 7) ** 2 - decay**2)
    u = np.fft.rfft(wave.u, axis=1)[:, 1:7]
    v0 = np.fft.rfft(wave.v[0])[1:7]
    t = wave.t[:, None]
    expected = np.exp(-decay * t) * (
        u[0] * np.cos(omega * t)
        + (v0 + decay * u[0]) * np.sin(omega * t) / omega
    )
    np.testing.assert_allclose(u, expected, rtol=0, atol=1e-8)


def test_displacements_at_every_recorded_step():
    if not (physics.RESULTS / "lumped/lumped_collection.json").exists():
        pytest.skip("lumped_collection is not stored")
    t, q, stride = physics.motion()
    collection = experiment_lumped.Collection()
    system = experiment_lumped.lumped_system(collection, 1000)
    rng = stream(collection.seed, experiment_lumped.FAMILY, 1000, SAMPLES)
    baseline = lumped.lumped_dataset(
        system, rng, targets=(), standardise=False
    ).regimes[0]
    assert stride == system.spacing == 270
    np.testing.assert_allclose(t[::stride], np.arange(300) * 5.4)
    np.testing.assert_allclose(
        q[::stride], baseline.samples[:, :2], atol=1e-12
    )


@pytest.fixture(scope="module")
def tunnel():
    if not os.getenv(ENVIRONMENT):
        pytest.skip(f"{ENVIRONMENT} is not set")
    return physics.tunnel_signals(data_directory())


def test_tunnel_clock_settings_and_full_recordings(tunnel):
    t, values, medians = tunnel
    assert values.shape == (20, 6)
    np.testing.assert_allclose(t[[0, 1, -1]], [0, 0.460583070, 7.599595460])
    np.testing.assert_array_equal(values[0], [72, 18, 60, 72, 14377, 1767])
    np.testing.assert_array_equal(values[-1], [38, 67, 49, 80, 10336, 1643])
    assert [list(m.values()) for m in medians] == [
        ["uniform_reference", 10000, 0, 85, 3, 73, 9837, 1464.5],
        ["uniform_red_mid", 1000, 86, 170, 3, 84, 22456, 3300.5],
        ["uniform_t_ir_1_mid", 1000, 0, 85, 1, 73, 2367, 1455.5],
    ]


def test_wave_animation_uses_simulated_profiles(tmp_path, wave):
    fig, update = figures.wave_animation(wave, en=False)
    update(128)
    np.testing.assert_allclose(
        fig.axes[-1].lines[-1].get_ydata(), np.r_[wave.u[128], wave.u[128, 0]]
    )
    path = tmp_path / "wave.gif"
    figures._gif(path, (fig, update), [0, 128, 256], 100)
    with Image.open(path) as gif:
        assert gif.n_frames == 3
        assert gif.info["duration"] == 100


def test_tunnel_highlights_a_single_synchronous_record(tunnel):
    times, values, _ = tunnel
    fig, select = figures.tunnel(times, values, en=True, animated=True)
    try:
        for i in (0, 17, 19):
            select(i)
            for axis, reading in zip(fig.axes[1:], values[i], strict=True):
                points, _, dot = axis.lines
                assert points.get_linestyle() == "None"
                np.testing.assert_array_equal(points.get_xdata(), times)
                np.testing.assert_allclose(
                    dot.get_xydata(), [[times[i], reading]]
                )
    finally:
        plt.close(fig)
