"""Distances d(P0, Pr) in [0, 1] between resampled coefficient values.

Every distance takes ``before`` and ``after``: arrays (B0, p) and (Br, p)
with resampled values of p coefficients, fitted in regime 0 and in one
interventional regime with the same parent set, and returns d for each
coefficient. B0 and Br may differ: minibatches of a fixed number of rows
give more estimates in a larger regime.

The studentised distances compare pivots instead of raw estimates; see
``studentised_distance``.
"""

import numpy as np
from scipy.stats import ks_2samp

WASSERSTEIN = "wasserstein"
KS = "ks"
KS_TEST = "ks_test"
KL = "kl"
STUDENTISED_KS = "studentised_ks"
STUDENTISED_KS_TEST = "studentised_ks_test"
# A studentised distance is the raw distance between pivots.
STUDENTISED = {STUDENTISED_KS: KS, STUDENTISED_KS_TEST: KS_TEST}
DISTANCES = (WASSERSTEIN, KS, KS_TEST, KL, *STUDENTISED)


def _check(before, after):
    before = np.asarray(before, dtype=float)
    after = np.asarray(after, dtype=float)
    if (
        before.ndim != 2
        or after.ndim != 2
        or before.shape[1] != after.shape[1]
    ):
        raise ValueError("Expected arrays B0 x p and Br x p with the same p")
    if min(len(before), len(after)) < 2:
        raise ValueError("A distribution needs at least two values")
    return before, after


def _wasserstein(before, after):
    """W1 between the empirical distributions of each column.

    W1 is the integral over u in (0, 1) of |Q0(u) - Qr(u)|, Q being the
    quantile functions. Q0 is constant on ((k-1)/B0, k/B0] and Qr on
    ((k-1)/Br, k/Br], so both are constant between consecutive points of
    the merged grid of steps and the integral is a finite sum over it.
    With B0 = Br it is the mean distance between the sorted samples.
    """
    first, second = np.sort(before, axis=0), np.sort(after, axis=0)
    count_first, count_second = len(first), len(second)
    if count_first == count_second:
        return np.mean(np.abs(first - second), 0)
    # Grid points in units of 1 / (B0 Br), so that the grid is exact.
    ends = np.union1d(
        np.arange(1, count_first + 1) * count_second,
        np.arange(1, count_second + 1) * count_first,
    )
    widths = np.diff(ends, prepend=0) / (count_first * count_second)
    # On an interval that ends at u, the quantile of a sample of size B is
    # its value of rank ceil(u B).
    gaps = (
        first[(ends - 1) // count_second] - second[(ends - 1) // count_first]
    )
    return widths @ np.abs(gaps)


def wasserstein_share(before, after):
    """min(1, W1(P0, Pr) / W1(P0, delta_0)): the shift of the coefficient as
    a share of the way to deletion of the edge, as in laboratory 3.

    W1 to the point mass at zero is the mean absolute value.
    """
    before, after = _check(before, after)
    shift = _wasserstein(before, after)
    removal = np.mean(np.abs(before), axis=0)
    # A coefficient that is zero in every resample cannot be told from a
    # deleted edge; laboratory 3 declares such an edge unstable.
    share = np.ones_like(shift)
    np.divide(shift, removal, out=share, where=removal > 0)
    return np.minimum(share, 1.0)


def ks_statistic(before, after):
    """Two-sample Kolmogorov-Smirnov statistic sup |F0 - Fr|."""
    before, after = _check(before, after)
    return np.atleast_1d(ks_2samp(before, after, axis=0).statistic)


def ks_rejection(before, after, level):
    """1 where the two-sample KS test rejects P0 = Pr at ``level``, else 0."""
    if not 0 < level < 1:
        raise ValueError("The test level must lie in (0, 1)")
    before, after = _check(before, after)
    p_value = np.atleast_1d(ks_2samp(before, after, axis=0).pvalue)
    # A NaN p-value compares false with the level, and would pass for a
    # test that does not reject.
    bad = np.flatnonzero(~np.isfinite(p_value))
    if len(bad):
        column = bad[0]
        lost = np.sum(~np.isfinite(before[:, column])) + np.sum(
            ~np.isfinite(after[:, column])
        )
        raise ValueError(
            f"The KS test of coefficient {column} gave the p-value "
            f"{p_value[column]}; {lost} of its values are not finite"
        )
    return (p_value < level).astype(float)


def kl_share(before, after):
    """1 - exp(-KL(N0 || Nr)) for the normal fits N0 of P0 and Nr of Pr.

    The direction measures P0 against Pr. Interventional regimes are
    usually smaller than regime 0, so Pr is usually wider; in this
    direction a wider Pr costs only ln(sr / s0), while the other direction
    would grow as (sr / s0)^2.
    """
    before, after = _check(before, after)
    mean_before, mean_after = before.mean(axis=0), after.mean(axis=0)
    std_before = before.std(axis=0, ddof=1)
    std_after = after.std(axis=0, ddof=1)
    if np.any(std_before == 0) or np.any(std_after == 0):
        raise ValueError("A coefficient does not vary: KL is undefined")
    divergence = (
        np.log(std_after / std_before)
        + (std_before**2 + (mean_before - mean_after) ** 2)
        / (2 * std_after**2)
        - 0.5
    )
    return 1.0 - np.exp(-divergence)


def coefficient_distance(before, after, distance, level=0.05):
    """d(P0, Pr) of the named kind for every coefficient."""
    if distance == WASSERSTEIN:
        return wasserstein_share(before, after)
    if distance == KS:
        return ks_statistic(before, after)
    if distance == KS_TEST:
        return ks_rejection(before, after, level)
    if distance == KL:
        return kl_share(before, after)
    if distance in STUDENTISED:
        raise ValueError(
            f"{distance!r} needs standard errors: use studentised_distance"
        )
    raise ValueError(f"Unknown distance {distance!r}")


def _pivots(estimates, errors, reference):
    estimates = np.asarray(estimates, dtype=float)
    errors = np.asarray(errors, dtype=float)
    if errors.shape != estimates.shape:
        raise ValueError("One standard error per estimate")
    if not np.all(np.isfinite(errors) & (errors > 0)):
        raise ValueError("Standard errors must be positive and finite")
    return (estimates - np.asarray(reference, dtype=float)) / errors


def studentised_distance(
    before,
    before_errors,
    after,
    after_errors,
    reference,
    distance,
    level=0.05,
):
    """KS statistic or KS test decision between the pivots of two regimes.

    For each batch b of a regime the pivot of a coefficient is
    t_b = (w_b - w*) / se_b: w_b is its estimate on the batch, se_b the
    standard error of that estimate and w* (``reference``, one value per
    coefficient) the estimate on the rows of both regimes together. If the
    coefficient is the same in both regimes, the pivots of both follow one
    Student distribution, whatever the design of each regime, which is
    what changes the spread of raw estimates. If it differs, w* lies
    between the two values and the pivots of the two regimes move apart.
    Batches must have the same number of rows in both regimes, or the
    degrees of freedom, and with them the distributions, differ.

    The Student law is approximate: it holds for a w* fixed in advance,
    while w* is estimated from the rows of both regimes, those of the
    batches among them. Every pivot then also carries the error of w*, the
    same for all pivots and correlated with the estimate of each batch;
    its share shrinks as the regimes hold more batches.
    """
    raw = STUDENTISED.get(distance)
    if raw is None:
        raise ValueError(f"{distance!r} is not a studentised distance")
    return coefficient_distance(
        _pivots(before, before_errors, reference),
        _pivots(after, after_errors, reference),
        raw,
        level,
    )
