"""Batch slopes in both directions for x1 = e1, x2 = x1 + e2."""

import numpy as np
from scipy.stats import ks_2samp

from .scm import LinearSCM, sample

SEED = 20261207
REPEATS, BATCHES, SIZE = 200, 10, 30
LEVEL = 0.05
RATES = np.geomspace(0.04, 0.0004, 50)
REGIMES = {
    "base": None,
    "control": None,
    "noise x1": {0: 1},
    "noise x2": {1: 1},
}


def sgd(centred, rng, rates=RATES):
    """Start at zero and reshuffle each batch independently each epoch.

    For half the squared error, divide the learning rate by the mean
    squared predictor in the batch. Both directions use the same row.
    """
    size = centred.shape[-2]
    batches = centred.reshape(-1, size, 2)
    scale = (batches**2).mean(axis=1)
    slopes = np.zeros_like(scale)
    indices = np.broadcast_to(np.arange(size), batches.shape[:2])
    batch = np.arange(len(batches))
    for rate in rates:
        step = rate / scale
        for index in rng.permuted(indices, axis=1).T:
            row = batches[batch, index]
            slopes += step * row * (row[:, ::-1] - slopes * row)
    return slopes.reshape(*centred.shape[:-2], 2)


def fit_batches(rows, rng):
    """Fit x2 on x1 and x1 on x2, with a separate intercept per batch."""
    centred = rows - rows.mean(axis=-2, keepdims=True)
    cross = (centred[..., 0] * centred[..., 1]).sum(axis=-1)
    ols = cross[..., None] / (centred**2).sum(axis=-2)
    return ols, sgd(centred, rng)


def experiment(repeats=REPEATS, seed=SEED):
    """Return OLS and SGD slopes by regime, repeat, batch and direction."""
    rng = np.random.default_rng(seed)
    scm = LinearSCM([[0, 1], [0, 0]], [1, 1])
    rows = np.stack(
        [
            sample(scm, repeats * BATCHES * SIZE, rng, added_std=extra)
            for extra in REGIMES.values()
        ]
    )
    return fit_batches(rows.reshape(-1, repeats, BATCHES, SIZE, 2), rng)


def batch_covariance(slopes):
    """Empirical covariance across batches within each repeat."""
    centred = slopes - slopes.mean(axis=1, keepdims=True)
    return centred.swapaxes(1, 2) @ centred / slopes.shape[1]


def rejections(base, other):
    """Count rejections across repeats, separately for each direction."""
    test = ks_2samp(
        base, other, axis=1, alternative="two-sided", method="exact"
    )
    return (test.pvalue < LEVEL).sum(axis=0)


def main():
    ols, stochastic = experiment()
    print(
        f"Seed {SEED}, {REPEATS} repeats, {BATCHES} batches of {SIZE}, "
        f"added SD 1, exact two-sided KS at {LEVEL}. "
        f"SGD over {len(RATES)} epochs, rate {RATES[0]} to {RATES[-1]}.\n"
    )
    print(
        "| Method | Regime | 1→2 | 2→1 | C11 | C12 | C22 | KS 1→2 | KS 2→1 |"
    )
    print("|---|---|---:|---:|---:|---:|---:|---:|---:|")
    for method, estimates in (("OLS", ols), ("SGD", stochastic)):
        for i, name in enumerate(REGIMES):
            slopes = estimates[i]
            forward, reverse = slopes.mean(axis=(0, 1))
            cov = batch_covariance(slopes).mean(axis=0)
            counts = rejections(estimates[0], slopes) if i else ("—", "—")
            print(
                f"| {method} | {name} | {forward:.4f} | {reverse:.4f} | "
                f"{cov[0, 0]:.5f} | {cov[0, 1]:.5f} | {cov[1, 1]:.5f} | "
                f"{counts[0]} | {counts[1]} |"
            )
    difference = np.abs(stochastic - ols).mean()
    print(f"\nMean absolute SGD–OLS difference {difference:.6f}.")


if __name__ == "__main__":
    main()
