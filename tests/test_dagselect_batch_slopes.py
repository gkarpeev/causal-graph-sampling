"""Batch regressions and comparisons in the two-node example."""

import numpy as np

from dagselect.batch_slopes import (
    batch_covariance,
    experiment,
    fit_batches,
    rejections,
    sgd,
)


def test_both_directions_with_intercepts():
    rng = np.random.default_rng(7)
    rows = rng.normal(size=(3, 30, 2)) + [5, -12]
    rows[..., 1] += 2 * rows[..., 0]
    ols, stochastic = fit_batches(rows, rng)
    for i, batch in enumerate(rows):
        for j in (0, 1):
            design = np.column_stack([batch[:, j], np.ones(len(batch))])
            fit, *_ = np.linalg.lstsq(design, batch[:, 1 - j], rcond=None)
            np.testing.assert_allclose(ols[i, j], fit[0])
    np.testing.assert_allclose(stochastic, ols, atol=0.01)


def test_one_epoch_from_zero():
    rows = np.array([[1.0, 3.0], [-3.0, 1.0], [2.0, -4.0]])
    slopes = sgd(rows, np.random.default_rng(12), rates=[0.1])
    forward = reverse = 0.0
    for x, y in np.random.default_rng(12).permutation(rows):
        forward -= 0.1 * (forward * x - y) * x / (14 / 3)
        reverse -= 0.1 * (reverse * y - x) * y / (26 / 3)
    np.testing.assert_allclose(slopes, [forward, reverse])


def test_covariance_centres_each_repeat_and_divides_by_batch_count():
    slopes = np.array([[[2, 5], [4, 7], [6, 3]], [[1, 2], [1, 2], [1, 2]]])
    expected = np.array([[[8, -4], [-4, 8]], [[0, 0], [0, 0]]]) / 3
    np.testing.assert_allclose(batch_covariance(slopes), expected)


def test_exact_ks_per_repeat_and_direction():
    # With ten values per sample D = 0.6 still passes, D = 0.7 rejects.
    base = np.arange(10)[None, :, None] + np.array([[0, 0], [50, 50]])[:, None]
    other = base + np.array([[6.5, 5.5], [-6.5, 6.5]])[:, None]
    np.testing.assert_array_equal(rejections(base, other), [2, 1])


def test_reproducible_regimes():
    ols, stochastic = experiment(repeats=30)
    assert ols.shape == stochastic.shape == (4, 30, 10, 2)
    assert not np.array_equal(ols[0], ols[1])
    expected = [[1, 1 / 2], [1, 1 / 2], [1, 2 / 3], [1, 1 / 3]]
    np.testing.assert_allclose(ols.mean(axis=(1, 2)), expected, atol=0.04)
    np.testing.assert_array_equal((ols, stochastic), experiment(repeats=30))
