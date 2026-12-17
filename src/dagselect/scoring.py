"""Decomposable score of a graph for a linear SCM seen in several regimes.

The model of node i is x_i = sum_{j in S} w_ji x_j + b_i + e_i with
S = pa_G(i), and the criterion is a sum over the nodes:

    J(G) = sum_i local(i, pa_G(i)),
    local(i, S) = data_i(S) + ln(m_i)/2 (|S| + lambda sum_{j in S} u_{j->i|S}).

data_i(S) measures the fit of node i: m_i/2 ln(RSS_i(S) / m_i) when the
noise variance is unknown (``noise="profile"``), RSS_i(S) / (2 sigma_i^2)
when it is known (``"known"``; the chi^2 / 2 of laboratory 3). RSS comes
from regime 0 (``data="observational"``, m_i = m_0) or from all regimes in
which i is not a target, with one coefficient vector (``"pooled"``, m_i
their total size).

With ``noise="regime"`` (pooled data only) the noise variance of i is
free in each regime of its fit, while the coefficients stay shared:

    data_i(S) = min_w sum_{r in R_i} m_r/2 ln(RSS_{i,r}(w) / m_r),

with m_i the total size of R_i. R_i holds regime 0 and the informative
regimes of i (below). Added noise keeps the coefficients of its target and
moves only its variance, which is free here, so a noise regime on i
enters, whereas the pooled profile score drops every regime that targets
i. The variances are as many for every parent set and do not enter the
price. The minimiser alternates weighted least squares (weight 1 / the
variance of the regime) with the variances RSS_r / m_r. Each step
minimises a majoriser of the loss (ln x <= ln a + (x - a) / a), so the
loss never increases and the alternation ends in a stationary point. The
loss is not convex in w: regimes that disagree about the conditional mean
of i, as when S misses a parent whose distribution moves between them,
give it several stationary points, and the unweighted pooled fit can sit
between them. The alternation runs first from the pooled fit. When every
regime of R_i determines the coefficients and the loss it reaches exceeds
the sum of the least losses of the regimes alone by at most
min_r m_r/2 ln 2, that stationary point is a global minimum
(``_certified``); the proof is asked only when that sum is resolved
(below). Otherwise it runs also from the least-squares fit of each
regime of R_i alone, which lies where that regime fits best, and
data_i(S) is the lowest of the stationary points they reach. The pooled
start keeps its result unless another start is lower by more than
``REGIME_MARGIN`` times m_i / 2 nats and more than the rounding of the
two losses, so that a fit without a rival returns the stationary point
of the pooled start, bit for bit; a start lower by more than
``LOSS_DOUBT`` nats but not by that margin fails the fit, since the two
losses cannot be told apart. An uncertified fit is the lowest of
R + 1 stationary points, not a proved global minimum: an optimum that no
start leads to is missed. Which failures of a start fail the fit is said
in ``_regime_fit``. A regime in which i is an exact linear function of S
makes the loss unbounded below, and the fit raises.

u_{j->i|S} in [0, 1] says how far the coefficient of j moves when the
system is intervened on without touching the mechanism of i. Node i is
fitted on S over B resamples of regime 0 and of every informative regime
r; d(P0, Pr) between the resampled coefficients (``stability.py``) is
aggregated over the regimes by mean or max. The informative regimes of
node i are every ``"noise"`` regime (added noise keeps every coefficient,
also when i itself is the target), every ``"do"`` regime that does not
target i, and every ``"unknown"`` regime, which nothing allows to exclude.
A regime in which a parent in S is constant (a variable set by a do) is
skipped for this S. When no regime is left u = 0, and
``LocalScore.regimes`` is empty, which is how a caller sees it.

An unknown regime that hid a do on node k has cut the mechanism of k, so
the coefficients of the parents of k move in that regime and look
unstable there: by that regime's share of u under the mean, by all of u
under the max. With ``data="pooled"`` the rows of an unknown regime enter
the fit of every node, those of k included.

All fits share one code path. A resample is a vector of weights over the
rows of a regime: multinomial counts for the bootstrap, 0/1 indicators of
disjoint batches for minibatches, ones for the full data. The weighted
moment matrices sum_t w_t z_t z_t', z = (x, 1), are formed once, when the
scorer is built, and every fit is a small batched solve. The weights are
drawn once, so local(i, S) is a deterministic function, which
Metropolis-Hastings requires.

Minibatches split each regime either into ``resamples`` batches, whose
size then differs between regimes of different size, or, with
``batch_size``, into as many batches of exactly that many rows as fit (the
rows left over are not used), so that every estimate rests on the same
number of rows. The studentised distances need the latter: every batch
gives an estimate with its standard error, and their pivots against the
estimate on the rows of regime 0 and regime r together are compared
between the two regimes (``stability.studentised_distance``). The
reference w* is a least-squares fit on the rows of both regimes in which
every row is weighted by the inverse residual variance of its regime
(``reference="weighted"``); unweighted (``"pooled"``), the noisier regime
blurs w*, and the error of w* then shifts the pivots of the two regimes by
different amounts, because their standard errors differ.

Moments square the condition number of the design. A Gram matrix that is
numerically singular (collinear parents) raises ``ValueError`` rather than
return coefficients that would be rounding noise. The RSS also loses about
log10(x_i'x_i / RSS) digits by cancellation: nothing for SCM data, a
relative 1e-6 for the very precise data of laboratory 3. Every loss a fit
returns, under each noise model, must be resolved: ``REGIME_ROUNDING``
times the estimate of its rounding at most ``LOSS_DOUBT`` nats or, for
the known-noise loss, which is proportional to the RSS, at most
``KNOWN_RELATIVE_DOUBT`` times the loss. A fit whose loss is not, most
often because its parents are nearly collinear or on scales far from
that of the node, raises ``ValueError``.
"""

from dataclasses import dataclass, replace

import numpy as np

from .data import NOISE
from .stability import (
    DISTANCES,
    STUDENTISED,
    WASSERSTEIN,
    coefficient_distance,
    studentised_distance,
)

PROFILE = "profile"
KNOWN = "known"
REGIME = "regime"
NOISE_MODELS = (PROFILE, KNOWN, REGIME)
OBSERVATIONAL_DATA = "observational"
POOLED = "pooled"
DATA_SOURCES = (OBSERVATIONAL_DATA, POOLED)
MEAN = "mean"
MAX = "max"
AGGREGATES = (MEAN, MAX)
BOOTSTRAP = "bootstrap"
MINIBATCH = "minibatch"
RESAMPLINGS = (BOOTSTRAP, MINIBATCH)
WEIGHTED = "weighted"
REFERENCES = (WEIGHTED, POOLED)

# Smallest eigenvalue of the cosine matrix of the regressors below which a
# fit counts as singular: the solve would then keep fewer than about five
# correct digits (relative error ~ machine epsilon / eigenvalue).
RANK_TOLERANCE = 1e-10
# An RSS below this share of the sum of squares of the node is rounding
# noise: the node is an exact linear function of its parents.
RESIDUAL_TOLERANCE = 1e-12
# The alternation of noise="regime" stops when a step lowers the loss by
# less than this times m_i / 2 nats, that is when the log-variances move by
# about this much on average: a thousand times the rounding of the loss,
# and far below any difference between graphs that a selection reads.
REGIME_TOLERANCE = 1e-12
# Two losses of the alternation that differ by less than this many times
# the estimate of their rounding are equal as far as the arithmetic can
# tell. The estimate (``_rounding``): each RSS_r is a sum of terms whose
# absolute values add up to T_r, so it carries about machine epsilon times
# T_r, and m_r/2 ln RSS_r that times m_r / (2 RSS_r). Sums over the p^2
# products of p columns can pile up p^2 roundings, p up to about thirty;
# on data with noise from 1e-5 to 1e-2 around means up to 50, where
# rounding is most of the loss's last changes, a difference made by
# rounding stayed below the estimate. A step minimises a majoriser of the
# loss and cannot raise it in exact arithmetic, so a rise beyond this is
# a fault. The estimate does not see the rounding of the moments
# themselves, which summed over m rows carry about sqrt(m) roundings that
# large coefficients multiply: with 4e5 rows a regime the least RSS of a
# regime alone was off by 8 times this allowance. LOSS_DOUBT leaves room
# for that: 8 times 0.01 nat is far below the price of an edge, at least
# 0.35 nats.
REGIME_ROUNDING = 1e3
# A start replaces the best one before it only when its loss is lower by
# more than this times m_i / 2 nats, a millionth of the log-variances on
# average, and by more than REGIME_ROUNDING times the rounding of the two
# losses. Starts that reach one stationary point stop apart by what a
# slow linear rate leaves after a step below REGIME_TOLERANCE: less than
# that tolerance on random linear SCMs, 24 times it at a rate of 0.98 and
# 5e5 times at 0.998, where two minima are about to merge (two
# mirror-image regimes, slopes +-1.01 and +-1.001); and by their rounding,
# which is the larger part on very precise data. A rival closer than this
# moves the loss by far less than the price of an edge, ln(m_i) / 2 nats.
REGIME_MARGIN = 1e6 * REGIME_TOLERANCE
# The alternation from each start converges linearly: from the pooled fit
# it took at most 201 steps on the 2000 datasets of experiment 1, 4 in the
# median; from any start at most 242 on 16 regimes of 100 rows and 15 to
# 19 parents, and 3833 at the rate of 0.998 above. A start that has not
# settled after this many steps has a nearly flat loss along some
# direction, and it is reported rather than returned.
REGIME_STEPS = 10_000
# A loss is resolved when REGIME_ROUNDING times the estimate of its
# rounding is at most this many nats or, under the known noise alone, at
# most KNOWN_RELATIVE_DOUBT times the loss (``_resolved``). That guards
# three things: every loss a fit returns, under each noise model, which
# must be resolved or the fit raises (``_check_resolved``); a start of the
# regime fit that ends more than this below the result without clearing
# the margin above, which fails the fit (``_check_doubt``); and the lower
# bound of the certificate of the regime fit, which must be resolved for
# the certificate to be asked, else the other starts run (``_certified``).
# It is far below the price of an edge, ln(m_i) / 2, which is 0.35 nats
# for two rows and more for more, and far above the margin of a
# well-scaled fit (REGIME_MARGIN times m_i / 2 is 5e-4 nats for a
# thousand rows) and the doubt of the losses and lower bounds of the
# experiments, at most 2e-6 nats.
LOSS_DOUBT = 1e-2
# The known-noise loss is resolved also when REGIME_ROUNDING times the
# estimate of its rounding is at most this share of the loss
# (``_resolved``). The loss is RSS / (2 sigma^2) and the estimate eps T /
# (2 sigma^2), T being the sum of the absolute values of the terms of the
# RSS (``_terms``), so the condition is REGIME_ROUNDING eps T at most this
# share of the RSS: without the safety factor of REGIME_ROUNDING, an RSS
# that keeps four digits. The losses of the other two noise models are
# logarithms of an RSS, in doubt by m/2 times its relative rounding
# whatever its scale, and LOSS_DOUBT alone holds them. This loss is
# proportional to the RSS and has no upper scale: with a small sigma it is
# 1e11 nats for a poor parent set, and no double holds such a number to
# LOSS_DOUBT with the safety factor, since REGIME_ROUNDING eps times a loss
# above 4.5e10 nats exceeds LOSS_DOUBT even when the terms add up to the
# RSS itself. At a high signal-to-noise ratio the moments lose log10(y'y /
# RSS) digits of the RSS by cancellation, so the loss of a good parent set
# is right to a relative error, not to LOSS_DOUBT. On the silica problem
# of laboratory 3 (160 rows, seven term columns, sigma = 1 after scaling,
# no centring) the seven terms without parents have losses of 2.5e8 to
# 1.6e14 nats, in doubt by 5.5e-5 to 35.9 nats, 2.2e-13 of the loss each;
# the 117 fits of the target, 82.92 to 1.1e11 nats, are in doubt by
# 0.0247 to 6.3e4 nats, every one above LOSS_DOUBT, and by 2.2e-13 to
# 6.4e-3 of the loss; the five best, 82.92 to 82.97 nats, by 0.105 nats
# each. This share accepts all of them. An RSS clamped to zero
# (``DagScorer._new_fit``) has no relative accuracy: its loss of zero
# passes only LOSS_DOUBT.
KNOWN_RELATIVE_DOUBT = 0.1


@dataclass(frozen=True)
class ScoreOptions:
    """Choices that define the local score (see the module docstring)."""

    noise: str = PROFILE
    data: str = OBSERVATIONAL_DATA
    center: bool = True
    stability_weight: float = 0.0
    distance: str = WASSERSTEIN
    aggregate: str = MEAN
    resampling: str = BOOTSTRAP
    resamples: int = 100
    test_level: float = 0.05
    batch_size: int | None = None
    reference: str = WEIGHTED

    def __post_init__(self):
        for value, allowed in (
            (self.noise, NOISE_MODELS),
            (self.data, DATA_SOURCES),
            (self.distance, DISTANCES),
            (self.aggregate, AGGREGATES),
            (self.resampling, RESAMPLINGS),
            (self.reference, REFERENCES),
        ):
            if value not in allowed:
                raise ValueError(f"{value!r} is not one of {allowed}")
        if self.noise == REGIME and self.data != POOLED:
            raise ValueError(
                "A noise variance per regime needs data='pooled': the "
                "observational data are one regime, where it is the profile "
                "score"
            )
        weight = self.stability_weight
        if not (np.isfinite(weight) and weight >= 0):
            raise ValueError("The stability weight must be finite and >= 0")
        if self.resamples < 2:
            raise ValueError("A distribution needs at least two resamples")
        if not 0 < self.test_level < 1:
            raise ValueError("The test level must lie in (0, 1)")
        if self.batch_size is not None:
            if self.resampling != MINIBATCH:
                raise ValueError("A batch size needs minibatch resampling")
            if not (
                isinstance(self.batch_size, (int, np.integer))
                and self.batch_size >= 2
            ):
                raise ValueError("A batch needs a whole number of rows >= 2")
        if self.distance in STUDENTISED and self.batch_size is None:
            raise ValueError(
                "A studentised distance needs minibatches of equal size: "
                "set batch_size"
            )


@dataclass(frozen=True, eq=False)
class LocalScore:
    """local(i, S) with its parts, in nats.

    ``weights`` are the fitted coefficients of the parents, with
    ``noise="regime"`` those shared by all regimes of the fit; its noise
    variances are then in ``variances``, one per regime of
    ``DagScorer.data_regimes(node)``, and None under the other noise
    models. ``instability`` holds u of each parent and ``regimes`` the
    regimes that entered it; both are None when lambda = 0, because then
    nothing is resampled.
    """

    node: int
    parents: tuple
    data: float
    complexity: float
    stability: float
    weights: np.ndarray
    instability: np.ndarray | None
    regimes: tuple | None
    variances: np.ndarray | None = None

    @property
    def total(self):
        return self.data + self.complexity + self.stability


@dataclass(frozen=True, eq=False)
class GraphParts:
    """J(G) term by term; per-edge arrays follow the candidate edges and
    hold zero for absent edges (``instability`` is None when lambda = 0)."""

    data: float
    complexity: float
    stability: float
    weights: np.ndarray
    instability: np.ndarray | None

    @property
    def total(self):
        return self.data + self.complexity + self.stability


@dataclass(frozen=True, eq=False)
class _NodeFit:
    """One fit of a node on a parent set. With noise="regime" also: the
    alternation steps of all starts, the start whose stationary point was
    taken (0 the pooled fit, k the fit on the k-th regime of the fit), the
    starts dropped by the rule of ``_regime_fit``, and whether
    ``_certified`` proved the result a global minimum."""

    weights: np.ndarray
    rss: float
    size: int
    data: float
    variances: np.ndarray | None = None
    steps: int = 0
    start: int = 0
    dropped: tuple = ()
    certified: bool = False


def _moments(samples, weights):
    """sum_t w_bt z_t z_t' with z = (x, 1): (B, m) weights -> (B, n+1, n+1)."""
    rows = np.column_stack([samples, np.ones(len(samples))])
    width = rows.shape[1]
    outer = (rows[:, :, None] * rows[:, None, :]).reshape(len(rows), -1)
    return (weights @ outer).reshape(len(weights), width, width)


def _normal_equations(moments, node, columns, context):
    """The normal equations of every moment matrix of the stack in cosine
    form: (sum of squares of the node, cross products, scales, cosines)."""
    total = moments[:, node, node]
    gram = moments[:, columns][:, :, columns]
    cross = moments[:, columns, node]
    scale = np.sqrt(np.diagonal(gram, axis1=1, axis2=2))
    if np.any(scale == 0):
        raise ValueError(f"A regressor of {context} is identically zero")
    # The cosine form makes the singularity test free of units and the
    # solve better conditioned.
    cosines = gram / (scale[:, :, None] * scale[:, None, :])
    smallest = np.linalg.eigvalsh(cosines)[:, 0].min()
    if smallest < RANK_TOLERANCE:
        raise ValueError(
            f"The regressors of {context} are collinear: the smallest "
            f"eigenvalue of their cosine matrix is {smallest:.1e}"
        )
    return total, cross, scale, cosines


def _solve(moments, node, columns, context):
    """Least squares of variable ``node`` on ``columns`` for every moment
    matrix of the stack: coefficients (B, len(columns)) and RSS (B,)."""
    if not columns:
        return np.zeros((len(moments), 0)), moments[:, node, node]
    total, cross, scale, cosines = _normal_equations(
        moments, node, columns, context
    )
    coefficients = (
        np.linalg.solve(cosines, (cross / scale)[:, :, None])[:, :, 0] / scale
    )
    return coefficients, total - np.sum(cross * coefficients, axis=1)


def _solve_with_errors(moments, node, columns, rows, context):
    """Coefficients and their standard errors (B, len(columns)) for every
    moment matrix of the stack, ``rows`` (B,) being the number of rows
    behind each: se_j^2 = RSS / (rows - columns) * [(X'X)^-1]_jj."""
    total, cross, scale, cosines = _normal_equations(
        moments, node, columns, context
    )
    inverse = np.linalg.inv(cosines)
    coefficients = np.einsum("bij,bj->bi", inverse, cross / scale) / scale
    rss = total - np.sum(cross * coefficients, axis=1)
    freedom = np.asarray(rows) - len(columns)
    if np.any(freedom < 1) or np.any(rss <= 0):
        raise ValueError(
            f"A batch of {context} is fitted exactly: no standard error"
        )
    variance = (rss / freedom)[:, None]
    diagonal = np.diagonal(inverse, axis1=1, axis2=2)
    return coefficients, np.sqrt(variance * diagonal) / scale


def _check_residual(rss, place):
    """Refuse a fit of the stability term whose RSS computed from the
    moments is not positive. That is an exact fit or a residual lost to
    cancellation, which the moments cannot tell apart, and after the
    latter the coefficients need not be those of least squares on the
    rows. Every regression of the stability term whose coefficients are
    used has the sign of its RSS checked: the resamples
    (``DagScorer._resample_estimates``) and the reference fit
    (``DagScorer._reference``) here, the batches in ``_solve_with_errors``.
    """
    if np.any(rss <= 0):
        raise ValueError(
            f"{place}: the RSS computed from the moments is not positive, "
            "which is an exact fit or a residual lost to cancellation"
        )


def _least_squares(stack, node, columns):
    """The least-squares fit of ``node`` on ``columns`` in each moment
    matrix of the stack alone: coefficients (R, len(columns)), RSS (R,) and
    whether the regressors determine the coefficients (R,).

    The regressors may be collinear in one regime, for example a parent
    that a do holds constant there. They count as undetermined by the test
    of ``_normal_equations``, a cosine eigenvalue below RANK_TOLERANCE, and
    the solve is then the minimum-norm least squares of the cosine form,
    which drops the directions it takes for empty and leaves them at zero.
    A dropped direction may still carry data below the resolution of the
    moments (two parents that differ by 1e-8 of their values), and then the
    RSS returned exceeds the smallest one. The other regimes have one
    solution, solved together.
    """
    count = len(stack)
    if not columns:
        return np.zeros((count, 0)), stack[:, node, node], np.ones(count, bool)
    gram = stack[:, columns][:, :, columns]
    # A regressor that is zero throughout a regime stays zero.
    scale = np.sqrt(np.diagonal(gram, axis1=1, axis2=2))
    scale = np.where(scale > 0, scale, 1.0)
    cross = stack[:, columns, node] / scale
    cosines = gram / (scale[:, :, None] * scale[:, None, :])
    determined = np.linalg.eigvalsh(cosines)[:, 0] >= RANK_TOLERANCE
    solution = np.zeros_like(cross)
    if determined.any():
        solution[determined] = np.linalg.solve(
            cosines[determined], cross[determined][:, :, None]
        )[:, :, 0]
    for index in np.flatnonzero(~determined):
        solution[index] = np.linalg.lstsq(
            cosines[index], cross[index], rcond=None
        )[0]
    rss = stack[:, node, node] - np.sum(cross * solution, axis=1)
    return solution / scale, rss, determined


def _evaluable(rss, floors):
    """Whether the loss can be evaluated from the RSS of every regime, on
    the last axis of ``rss``. RSS_r(w) is at least the smallest RSS of the
    regime, which ``_regime_fit`` checks to lie above the floor, so an RSS
    at or below it is cancellation that has eaten the digits; one that is
    not finite has overflowed."""
    return np.all(np.isfinite(rss) & (rss > floors), axis=-1)


def _rss_failure(place, rss, floors):
    """Why the loss cannot be evaluated from ``rss``, the RSS of each regime
    at one point (``_evaluable``)."""
    if not np.all(np.isfinite(rss)):
        return RuntimeError(
            f"{place}: the RSS of a regime is not finite, most likely because "
            "the regressors are on a scale so far from that of the node that "
            "the squares of the coefficients overflow"
        )
    return RuntimeError(
        f"{place}: the RSS of a regime fell below its smallest value by "
        "rounding"
    )


def _alternation(stack, sizes, node, columns, context):
    """Coefficients, RSS of each regime and loss sum_r m_r/2 ln(RSS_r / m_r)
    after each step of the alternation of the module docstring, the
    unweighted pooled fit first; ``stack`` holds one moment matrix per
    regime, of ``sizes`` rows each."""
    total = stack[:, node, node]
    cross = stack[:, columns, node]
    gram = stack[:, columns][:, :, columns]
    floors = RESIDUAL_TOLERANCE * total
    coefficients = _solve(stack.sum(axis=0)[None], node, columns, context)[0]
    while True:
        rss = (
            total
            - 2 * cross @ coefficients[0]
            + np.einsum("i,rij,j->r", coefficients[0], gram, coefficients[0])
        )
        if not _evaluable(rss, floors):
            raise _rss_failure(context, rss, floors)
        yield coefficients[0], rss, 0.5 * np.sum(sizes * np.log(rss / sizes))
        # Weighted least squares with the weights 1 / (RSS_r / m_r).
        weighted = np.tensordot(sizes / rss, stack, axes=1)
        coefficients = _solve(weighted[None], node, columns, context)[0]


def _outer(vectors):
    """v v' of every vector v on the last axis, flattened."""
    outer = vectors[..., :, None] * vectors[..., None, :]
    return outer.reshape(*vectors.shape[:-1], -1)


def _terms(absolute, coefficients):
    """|v|' |M_r| |v| with v = (1, -w) for every row w of ``coefficients``
    and every regime r, ``absolute`` holding |M_r| flattened (R, p * p):
    the sum of the absolute values of the terms of RSS_r(w) = v' M_r v."""
    magnitude = np.abs(coefficients)
    ones = np.ones(magnitude.shape[:-1] + (1,))
    return _outer(np.concatenate([ones, magnitude], axis=-1)) @ absolute.T


def _rounding(terms, sizes, rss):
    """The estimate of the rounding of sum_r m_r/2 ln(RSS_r / m_r) over the
    last axis (REGIME_ROUNDING), ``terms`` from ``_terms``; with one moment
    matrix, of the profile loss m/2 ln(RSS / m)."""
    eps = np.finfo(float).eps
    logs = np.abs(np.log(rss / sizes))
    return eps * 0.5 * np.sum(sizes * (terms / rss + logs), axis=-1)


def _check_rise(place, step, change, rounding):
    """A step minimises a majoriser of the loss and cannot raise it in exact
    arithmetic, so a rise beyond REGIME_ROUNDING times the ``rounding`` of
    the two losses is a fault; a smaller one is rounding at the minimum."""
    if -change > REGIME_ROUNDING * rounding:
        raise RuntimeError(
            f"{place}: step {step} of the alternation raised the loss by "
            f"{-change:.1e} nats, more than {REGIME_ROUNDING:.0e} times its "
            f"rounding ({rounding:.1e}); a step that minimises a majoriser "
            "cannot do that"
        )


def _unsettled(place, change):
    """The failure of a start that has not settled in REGIME_STEPS steps."""
    return RuntimeError(
        f"{place}: the alternation did not settle in {REGIME_STEPS} steps; "
        f"the last one lowered the loss by {change:.1e} nats"
    )


def _descend(stack, sizes, node, columns, context, absolute):
    """The alternation from the pooled fit (``_alternation``) until a step
    lowers the loss by at most REGIME_TOLERANCE times m_i / 2 nats, or
    raises it by rounding: the coefficients, the RSS of each regime, the
    loss and the steps made. ``absolute`` serves ``_terms``."""
    points = _alternation(stack, sizes, node, columns, context)
    tolerance = REGIME_TOLERANCE * 0.5 * sizes.sum()
    last = next(points)
    for step in range(1, REGIME_STEPS + 1):
        point = next(points)
        change = last[2] - point[2]
        if change < 0:
            rounding = sum(
                _rounding(_terms(absolute, coefficients), sizes, rss)
                for coefficients, rss, _ in (last, point)
            )
            _check_rise(context, step, change, rounding)
        if change <= tolerance:
            coefficients, rss, loss = point
            return coefficients, rss, float(loss), step
        last = point
    raise _unsettled(context, change)


def _certified(loss, least, sizes, rounding):
    """Whether a stationary point at which the loss of ``_regime_fit`` is
    ``loss`` is a global minimum, by the sufficient condition

        loss - sum_r m_r/2 ln(c_r / m_r) <= min_r m_r/2 ln 2,

    with c_r (``least``) the smallest RSS of regime r alone and m_r
    (``sizes``) its rows; the sum is a lower bound of the loss. It is one
    only if every c_r is the true smallest RSS: the RSS of a regime that
    does not determine the coefficients (``_least_squares``) exceeds it
    when a direction that the solve dropped carries data, and the moments
    cannot tell that direction from one without data, so ``_regime_fit``
    asks for the proof only when every regime determines the coefficients.
    It asks for it only when the lower bound is resolved, too
    (``_resolved``): the estimate of its rounding linearises ln c_r, and
    when the estimate is large the error of ln c_r is larger still, as in
    a regime whose regressors are nearly collinear on their own, while the
    shared coefficients of the result can be moderate and its loss
    resolved.

    Proof. RSS_r(w) = c_r + |X_r (w - w_r)|^2 with w_r a least-squares fit
    of regime r alone, and ln(c + |z|^2) has a positive semi-definite
    Hessian exactly where |z|^2 <= c, so the loss is convex on the convex
    set D = {w : RSS_r(w) <= 2 c_r for every r}. A point w at which the
    loss is at most ``loss`` has m_r/2 ln(RSS_r(w) / c_r) <= ``loss`` minus
    the lower bound for every r, since every other regime contributes at
    least its least term; under the condition RSS_r(w) <= 2 c_r, so that
    sublevel set lies in D. The stationary point belongs to it and
    minimises the convex loss over D; outside D the loss is higher.

    The condition must hold with ``rounding``, the estimate of the
    rounding of both sides, counted REGIME_ROUNDING times against it, so
    that rounding alone does not certify.
    """
    lower = 0.5 * np.sum(sizes * np.log(least / sizes))
    bound = 0.5 * sizes.min() * np.log(2.0)
    return bool(loss - lower + REGIME_ROUNDING * rounding <= bound)


def _margin_parts(sizes, rounding):
    """The two parts of ``_margin``: REGIME_MARGIN times m_i / 2 nats, and
    REGIME_ROUNDING times the ``rounding`` of the two losses."""
    return REGIME_MARGIN * 0.5 * sizes.sum(), REGIME_ROUNDING * rounding


def _margin(sizes, rounding):
    """How much lower one loss of the alternation must be than another to
    count as lower: the larger of ``_margin_parts``."""
    return max(_margin_parts(sizes, rounding))


def _resolved(rounding, noise, loss=None):
    """Whether a loss under the noise model ``noise`` whose estimate of
    rounding is ``rounding`` is resolved: REGIME_ROUNDING times the
    estimate at most LOSS_DOUBT nats or, for a known-noise ``loss``, at
    most KNOWN_RELATIVE_DOUBT times it. A loss that has overflowed would
    bound its own doubt by infinity, so that share is taken only of a
    finite one."""
    doubt = REGIME_ROUNDING * rounding
    if doubt <= LOSS_DOUBT:
        return True
    return bool(
        noise == KNOWN
        and np.isfinite(loss)
        and doubt <= KNOWN_RELATIVE_DOUBT * loss
    )


def _check_resolved(place, loss, rounding, noise):
    """The rule for every loss that a fit returns, under each noise model
    ``noise``: it must be resolved (``_resolved``), ``rounding`` being the
    estimate of its rounding. The message names the limits that applied."""
    if _resolved(rounding, noise, loss):
        return
    limits = f"the limit of {LOSS_DOUBT} nats"
    if noise == KNOWN and np.isfinite(loss):
        limits += (
            f" and {KNOWN_RELATIVE_DOUBT} times the loss, "
            f"{KNOWN_RELATIVE_DOUBT * loss:.4g} nats"
        )
    raise ValueError(
        f"{place}: the loss of {loss:.6f} nats is in doubt by "
        f"{REGIME_ROUNDING * rounding:.4g} nats ({REGIME_ROUNDING:.0e} "
        f"times the estimate of its rounding), more than {limits}; usually "
        "the regressors are nearly collinear, or on scales so far apart "
        "that the moment matrices cannot resolve the residual"
    )


def _check_doubt(place, value, loss, sizes, rounding):
    """A start that reached the loss ``value`` more than LOSS_DOUBT nats
    below the result ``loss`` of the fit, but not by the margin, fails the
    fit; ``rounding`` is that of the two losses."""
    if loss - value <= LOSS_DOUBT:
        return
    fixed, rounded = _margin_parts(sizes, rounding)
    raise ValueError(
        f"{place} reached a loss of {value:.6f} nats, {loss - value:.4g} "
        f"below the {loss:.6f} of the fit but within the margin of "
        f"{max(fixed, rounded):.4g} nats that a start must clear "
        f"({REGIME_MARGIN:.0e} times m/2: {fixed:.4g}; {REGIME_ROUNDING:.0e} "
        f"times the rounding of the two losses: {rounded:.4g}): the losses "
        "of two stationary points cannot be told apart at the precision of "
        "the moment matrices"
    )


def _breakdown(start, failure, reached, determined, dropped):
    """A numerical breakdown of ``start``, which had reached the loss
    ``reached``, infinite while its starting point is not evaluated: the
    fit's failure when that point cannot be evaluated although the regime
    of the start determines the coefficients, else kept in ``dropped`` for
    the rule of ``_regime_fit``."""
    if determined[start] and not np.isfinite(reached):
        raise failure
    dropped[int(start)] = failure


def _rivals(moments, sizes, starts, determined, smallest, places):
    """The alternation from every row of ``starts`` at once, each start
    stopping by the rule of ``_descend``.

    ``moments`` (R, p * p) holds the moment matrix of each regime over the
    node and its regressors, node first, flattened; ``determined`` says
    whether the regime of each start determines the coefficients, and
    ``places`` names the starts in messages. ``smallest`` is the smallest
    eigenvalue of the cosine matrix of the pooled regressors. A weighted
    Gram matrix is at least its smallest weight times the pooled one, and
    its diagonal at most the largest weight times the pooled one, so its
    cosine matrix has no eigenvalue below ``smallest`` times the ratio of
    the two weights: the eigenvalues are computed only when that bound
    falls below RANK_TOLERANCE.

    Returns, by start, the coefficients, the RSS of each regime, the loss
    and its rounding of every start that settled; by start, the lowest
    loss, its rounding and the breakdown of every start that broke down
    (``_breakdown``), the loss infinite when it broke down at its start;
    and the steps of all starts.
    """
    count, width = starts.shape[0], starts.shape[1] + 1
    absolute = np.abs(moments)
    floors = RESIDUAL_TOLERANCE * moments[:, 0]
    tolerance = REGIME_TOLERANCE * 0.5 * sizes.sum()
    vectors = np.column_stack([np.ones(count), -starts])
    # The previous point of each start: for the rounding of a rise, and the
    # lowest point of a start that breaks down.
    earlier = np.empty_like(vectors)
    last = np.empty((count, len(sizes)))
    losses = np.full(count, np.inf)
    made = np.zeros(count, dtype=int)
    alive = np.arange(count)
    ends, dropped = {}, {}
    # Pass 0 evaluates the starts and pass k the k-th step of every start
    # still alive, whatever its loss, so that no input makes more than
    # REGIME_STEPS steps.
    for step in range(REGIME_STEPS + 1):
        if not alive.size:
            break
        rss = _outer(vectors[alive]) @ moments.T
        broken = ~_evaluable(rss, floors)
        for start, values in zip(alive[broken], rss[broken]):
            failure = _rss_failure(places[start], values, floors)
            _breakdown(start, failure, losses[start], determined, dropped)
        alive, rss = alive[~broken], rss[~broken]
        made[alive] = step
        new = 0.5 * np.sum(sizes * np.log(rss / sizes), axis=1)
        change = losses[alive] - new
        for position in np.flatnonzero(change < 0):
            start = alive[position]
            rounding = _rounding(
                _terms(absolute, -earlier[start, 1:]), sizes, last[start]
            ) + _rounding(
                _terms(absolute, -vectors[start, 1:]), sizes, rss[position]
            )
            _check_rise(places[start], step, change[position], rounding)
        settled = change <= tolerance
        for position in np.flatnonzero(settled):
            start, point = int(alive[position]), -vectors[alive[position], 1:]
            rounding = _rounding(_terms(absolute, point), sizes, rss[position])
            ends[start] = point, rss[position], float(new[position]), rounding
        alive, rss = alive[~settled], rss[~settled]
        new, change = new[~settled], change[~settled]
        if step == REGIME_STEPS and alive.size:
            raise _unsettled(places[alive[0]], change[0])
        earlier[alive], last[alive], losses[alive] = vectors[alive], rss, new
        # Weighted least squares with the weights 1 / (RSS_r / m_r).
        weights = sizes / rss
        weighted = (weights @ moments).reshape(len(alive), width, width)
        gram = weighted[:, 1:, 1:]
        scale = np.sqrt(np.diagonal(gram, axis1=1, axis2=2))
        cosines = gram / (scale[:, :, None] * scale[:, None, :])
        ratio = weights.min(axis=1) / weights.max(axis=1)
        doubtful = np.flatnonzero(smallest * ratio < RANK_TOLERANCE)
        if doubtful.size:
            values = np.linalg.eigvalsh(cosines[doubtful])[:, 0]
            keep = np.ones(len(alive), bool)
            for position, value in zip(doubtful, values):
                start = alive[position]
                if value >= RANK_TOLERANCE:
                    continue
                failure = ValueError(
                    f"The regressors of {places[start]} are collinear: the "
                    "smallest eigenvalue of their cosine matrix is "
                    f"{value:.1e}"
                )
                _breakdown(start, failure, losses[start], determined, dropped)
                keep[position] = False
            alive, weighted = alive[keep], weighted[keep]
            scale, cosines = scale[keep], cosines[keep]
        solution = np.linalg.solve(
            cosines, (weighted[:, 1:, 0] / scale)[:, :, None]
        )[:, :, 0]
        vectors[alive, 1:] = -solution / scale
    # The point before a breakdown is the lowest of its start, which
    # ``_regime_fit`` compares with the result.
    for start, failure in dropped.items():
        rounding = 0.0
        if np.isfinite(losses[start]):
            terms = _terms(absolute, -earlier[start, 1:])
            rounding = _rounding(terms, sizes, last[start])
        dropped[start] = float(losses[start]), rounding, failure
    return ends, dropped, int(made.sum())


@dataclass(frozen=True, eq=False)
class _RegimeFit:
    """The result of ``_regime_fit``: the coefficients shared by the
    regimes, the noise variance of each, the loss, the start whose
    stationary point it is (0 the pooled fit, k the fit on the k-th regime
    alone), the steps of all starts, the starts dropped, and whether
    ``_certified`` proved it a global minimum."""

    coefficients: np.ndarray
    variances: np.ndarray
    loss: float
    start: int = 0
    steps: int = 0
    dropped: tuple = ()
    certified: bool = False


def _regime_fit(stack, sizes, node, columns, regimes, context):
    """The lowest stationary point of the alternation over R + 1 starts.

    Start 0 is the unweighted pooled fit; start k is the least-squares fit
    of the k-th regime of ``regimes`` alone (``_least_squares``), from the
    solve that checks that regime for an exact linear relation. When every
    regime determines the coefficients and ``_certified`` proves the
    stationary point of start 0 a global minimum, the other starts are not
    run. The proof needs the true smallest RSS of every regime, and the
    solve of a regime that does not determine the coefficients misses it
    when a direction it dropped carries data, so such a fit runs them all,
    as does a fit whose lower bound is not resolved (``_certified``).
    The starts are taken in order, and one replaces the best so far only
    when its loss is lower by more than REGIME_MARGIN times m_i / 2 nats
    and more than REGIME_ROUNDING times the rounding of the two losses:
    start 0 keeps its result unless another start is that much lower, and
    of the starts that reach one stationary point the first is kept,
    whatever rounding says. A start that ends more than LOSS_DOUBT nats
    below the result without clearing that margin fails the fit
    (``_check_doubt``): the higher of two stationary points that the
    margin cannot tell apart would be returned. The loss returned,
    certified or not, must be resolved (``_check_resolved``).

    A failure of start 0 raises, and so does a start whose regime
    determines the coefficients when the loss cannot be evaluated at its
    starting point (an RSS at its floor or not finite): that point is the
    minimiser of the regime's RSS, which the loss must be able to
    evaluate, and dropping it could hide the lowest point. Any other
    numerical breakdown of a start (an RSS at its floor or not finite after
    a step, a singular weighted solve, or the starting point of a regime
    that does not determine the coefficients) drops that start, which is
    recorded. The alternation can put nearly all the weight on a regime
    whose moments are singular in some direction, so that it cannot be
    followed, and the start of such a regime is one arbitrary point of a
    set of minimisers of its RSS; the result stands on the other starts.
    That holds as long as no loss the dropped start reached before is
    lower than the result by the margin above, which the result would
    hide, so the breakdown then raises, or by LOSS_DOUBT.
    """
    starts, least, determined = _least_squares(stack, node, columns)
    exact = least <= RESIDUAL_TOLERANCE * stack[:, node, node]
    if exact.any():
        raise ValueError(
            f"{context} is an exact linear relation in regime "
            f"{regimes[int(np.argmax(exact))]}"
        )
    order = [node, *columns]
    moments = stack[:, order][:, :, order].reshape(len(stack), -1)
    absolute = np.abs(moments)
    coefficients, rss, loss, steps = _descend(
        stack, sizes, node, columns, context, absolute
    )
    pooled = _RegimeFit(coefficients, rss / sizes, loss, steps=steps)
    rounding = _rounding(_terms(absolute, coefficients), sizes, rss)
    certified = False
    if determined.all():
        lower = _rounding(np.diagonal(_terms(absolute, starts)), sizes, least)
        certified = _resolved(lower, REGIME) and _certified(
            loss, least, sizes, rounding + lower
        )
    places = [f"{context}, started from regime {index}" for index in regimes]
    ends, dropped, made = {}, {}, 0
    if not certified:
        width = len(order)
        gram = moments.sum(axis=0).reshape(width, width)[1:, 1:]
        scale = np.sqrt(np.diagonal(gram))
        smallest = np.linalg.eigvalsh(gram / np.outer(scale, scale))[0]
        ends, dropped, made = _rivals(
            moments, sizes, starts, determined, smallest, places
        )
    best = replace(
        pooled,
        steps=steps + made,
        dropped=tuple(sorted(1 + start for start in dropped)),
        certified=certified,
    )
    for start in sorted(ends):
        point, residual, value, error = ends[start]
        if value < best.loss - _margin(sizes, rounding + error):
            best = replace(
                best,
                coefficients=point,
                variances=residual / sizes,
                loss=value,
                start=1 + start,
            )
            rounding = error
    # Before the starts are compared with the result: against a loss that
    # is not resolved the comparison says nothing.
    _check_resolved(context, best.loss, rounding, REGIME)
    # Against the result, not the best of its turn: a start that a later
    # one beats has not been passed over.
    for start in sorted(ends):
        _, _, value, error = ends[start]
        _check_doubt(places[start], value, best.loss, sizes, rounding + error)
    for start in sorted(dropped):
        value, error, failure = dropped[start]
        if value < best.loss - _margin(sizes, rounding + error):
            failure.add_note(
                f"Before it the start had reached a loss of {value:.6g} "
                f"nats, below the {best.loss:.6g} of the fit."
            )
            raise failure
        _check_doubt(places[start], value, best.loss, sizes, rounding + error)
    return best


class DagScorer:
    """Local scores of one dataset under one set of options, cached.

    ``fit_count`` counts distinct fits of a node on a parent set, the unit
    of computational cost; ``stability_count`` counts distinct instability
    evaluations, each a batched fit of B resamples in regime 0 and in the
    informative regimes. With lambda > 0 every local score with parents
    and an informative regime needs one of each. ``computation_count`` is
    their sum, one number for the cost of a search that also pays for the
    instability, for example under data-informed proposals with lambda = 0.
    ``rival_count`` counts the distinct fits of ``noise="regime"`` whose
    loss came from a start other than the pooled fit, ``certified_count``
    those whose pooled stationary point was proved a global minimum, and
    ``dropped_count`` those that dropped a start that broke down
    (``_regime_fit``).
    ``rng`` is used only here, to draw the resampling weights.
    """

    def __init__(self, dataset, options, rng):
        self._dataset = dataset
        self._options = options
        self.space = dataset.space
        if options.noise == KNOWN and dataset.noise_std is None:
            raise ValueError("The known-noise score needs noise deviations")
        if options.stability_weight > 0 and not dataset.interventional:
            raise ValueError("The stability term needs interventional data")
        regimes = dataset.regimes
        # Subtracting the same constants from every regime changes neither
        # slopes nor RSS of a model with an intercept, and it removes the
        # cancellation between large means in the moments.
        shift = (
            regimes[0].samples.mean(axis=0)
            if options.center
            else np.zeros(dataset.node_count)
        )
        self.resample_weights = tuple(
            self._draw_weights(regime.size, rng) for regime in regimes
        )
        self._check_batches()
        self._full = [
            _moments(regime.samples - shift, np.ones((1, regime.size)))[0]
            for regime in regimes
        ]
        self._resampled = [
            _moments(regime.samples - shift, weights)
            for regime, weights in zip(regimes, self.resample_weights)
        ]
        self._constant = [
            np.ptp(regime.samples, axis=0) == 0 for regime in regimes
        ]
        self._informative = tuple(
            self._informative_of(node) for node in range(dataset.node_count)
        )
        self._data_regimes = tuple(
            self._data_regimes_of(node) for node in range(dataset.node_count)
        )
        self._locals = {}
        self._fits = {}
        self._stabilities = {}
        self._fit_count = 0
        self._stability_count = 0
        self._rival_count = 0
        self._certified_count = 0
        self._dropped_count = 0

    # Read-only: the cached scores belong to this dataset and these
    # options, and another one assigned later would be served the old ones.
    @property
    def dataset(self):
        return self._dataset

    @property
    def options(self):
        return self._options

    @property
    def fit_count(self):
        return self._fit_count

    @property
    def rival_count(self):
        return self._rival_count

    @property
    def certified_count(self):
        return self._certified_count

    @property
    def dropped_count(self):
        return self._dropped_count

    @property
    def stability_count(self):
        return self._stability_count

    @property
    def computation_count(self):
        return self._fit_count + self._stability_count

    def _draw_weights(self, size, rng):
        count = self.options.resamples
        if self.options.resampling == BOOTSTRAP:
            return rng.multinomial(
                size, np.full(size, 1.0 / size), size=count
            ).astype(float)
        rows = self.options.batch_size
        if rows is not None:
            count = size // rows
            order = rng.permutation(size)[: count * rows]
            weights = np.zeros((count, size))
            weights[np.repeat(np.arange(count), rows), order] = 1.0
            return weights
        weights = np.zeros((count, size))
        for row, batch in enumerate(
            np.array_split(rng.permutation(size), count)
        ):
            weights[row, batch] = 1.0
        return weights

    def _check_batches(self):
        if self.options.resampling != MINIBATCH:
            return
        coefficients = self.dataset.admissible.sum(axis=0).max()
        coefficients += int(self.options.center)
        smallest = min(regime.size for regime in self.dataset.regimes)
        rows = self.options.batch_size
        if rows is not None:
            if rows <= coefficients:
                raise ValueError(
                    f"Batches of {rows} rows leave no more rows than the "
                    f"{coefficients} coefficients of the largest local model"
                )
            if smallest // rows < 2:
                raise ValueError(
                    f"A regime of {smallest} rows gives fewer than two "
                    f"batches of {rows} rows"
                )
            return
        if smallest // self.options.resamples <= coefficients:
            raise ValueError(
                f"{self.options.resamples} batches of {smallest} rows leave "
                f"no more rows than the {coefficients} coefficients of the "
                "largest local model"
            )

    def _data_regimes_of(self, node):
        if self.options.data == OBSERVATIONAL_DATA:
            return (0,)
        if self.options.noise == REGIME:
            # The regimes that keep the coefficients of the node, the
            # same as for its instability.
            return (0,) + self._informative[node]
        # An unknown regime has no targets, so it enters every fit.
        return tuple(
            index
            for index, regime in enumerate(self.dataset.regimes)
            if node not in regime.targets
        )

    def _informative_of(self, node):
        # An unknown regime names no target (Regime checks it), so it
        # counts for every node.
        return tuple(
            index
            for index, regime in enumerate(self.dataset.regimes)
            if index > 0
            and (regime.kind == NOISE or node not in regime.targets)
        )

    def informative_regimes(self, node):
        """Regimes that can enter u of the edges into ``node``."""
        return self._informative[node]

    def data_regimes(self, node):
        """Regimes whose rows enter the fit of ``node``."""
        return self._data_regimes[node]

    def uninformed_nodes(self):
        """Nodes without an informative regime: their edges get u = 0."""
        return tuple(
            node
            for node, regimes in enumerate(self._informative)
            if not regimes
        )

    def _key(self, node, parents):
        """Cache key of every per-node result: the node and the parent set
        in increasing order."""
        node = int(node)
        parents = tuple(sorted(int(parent) for parent in parents))
        count = self.dataset.node_count
        if not 0 <= node < count or any(not 0 <= p < count for p in parents):
            raise ValueError("A node is out of range")
        if node in parents or len(set(parents)) != len(parents):
            raise ValueError(
                "Parents must be distinct nodes other than the child"
            )
        return node, parents

    def _columns(self, parents):
        intercept = [self.dataset.node_count] if self.options.center else []
        return list(parents) + intercept

    def _describe(self, node, parents, regimes):
        names = self.dataset.names
        return (
            f"{names[node]} <- ({', '.join(names[p] for p in parents)}) "
            f"in regimes {regimes}"
        )

    def local(self, node, parents):
        """local(i, S) with its parts."""
        key = self._key(node, parents)
        if key not in self._locals:
            self._locals[key] = self._local(*key)
        return self._locals[key]

    def _local(self, node, parents):
        fit = self._fit(node, parents)
        price = 0.5 * float(np.log(fit.size))
        instability = regimes = None
        stability = 0.0
        weight = self.options.stability_weight
        if weight > 0:
            instability, regimes = self._instability(node, parents)
            stability = price * weight * float(instability.sum())
        return LocalScore(
            node=node,
            parents=parents,
            data=fit.data,
            complexity=price * len(parents),
            stability=stability,
            weights=fit.weights,
            instability=instability,
            regimes=regimes,
            variances=fit.variances,
        )

    def _fit(self, node, parents):
        key = (node, parents)
        if key not in self._fits:
            fit = self._new_fit(node, parents)
            self._fits[key] = fit
            self._fit_count += 1
            self._rival_count += fit.start != 0
            self._certified_count += fit.certified
            self._dropped_count += bool(fit.dropped)
        return self._fits[key]

    def _new_fit(self, node, parents):
        regimes = self._data_regimes[node]
        size = sum(self.dataset.regimes[index].size for index in regimes)
        context = self._describe(node, parents, regimes)
        if self.options.noise == REGIME:
            return self._regime_node_fit(node, parents, regimes, context)
        moments = sum(self._full[index] for index in regimes)
        columns = self._columns(parents)
        coefficients, rss = _solve(moments[None], node, columns, context)
        rss = float(rss[0])
        # Below this floor the RSS is rounding noise of an exact linear
        # relation, of either sign: the profile likelihood is then
        # unbounded, and the known-noise loss is that of an RSS of zero. A
        # negative value beyond the floor is not rounding of a zero.
        floor = RESIDUAL_TOLERANCE * moments[node, node]
        if rss < -floor:
            raise ValueError(
                f"{context} has a negative RSS, {rss:.3e}, beyond its "
                f"rounding floor {floor:.3e}: the solve broke down"
            )
        if rss <= floor and self.options.noise == PROFILE:
            raise ValueError(f"{context} is an exact linear relation")
        order = [node, *columns]
        absolute = np.abs(moments[np.ix_(order, order)]).reshape(1, -1)
        terms = _terms(absolute, coefficients)[0]
        if self.options.noise == PROFILE:
            data = 0.5 * size * np.log(rss / size)
            rounding = _rounding(terms, np.array([size]), np.array([rss]))
        else:
            deviation = self.dataset.noise_std[node]
            # The floor decides only that the RSS is zero. The terms of the
            # RSS add up to at least 4 y'y - 3 RSS, since w'X'y and w'X'Xw
            # are y'y - RSS at the solution, so inside the floor
            # REGIME_ROUNDING times their rounding is at least 0.89 times
            # the floor: the clamp moves the loss by at most 1.13 times its
            # doubt, which the rule of every fit, below, holds to LOSS_DOUBT
            # for a loss of zero, since a share of zero allows none.
            if rss <= floor:
                rss = 0.0
            data = 0.5 * rss / deviation**2
            # The loss is RSS / (2 sigma^2), and the RSS is known to eps T.
            rounding = 0.5 * np.finfo(float).eps * terms[0] / deviation**2
        _check_resolved(context, data, rounding, self.options.noise)
        weights = coefficients[0, : len(parents)]
        weights.setflags(write=False)
        return _NodeFit(weights=weights, rss=rss, size=size, data=float(data))

    def _regime_node_fit(self, node, parents, regimes, context):
        sizes = np.array(
            [self.dataset.regimes[index].size for index in regimes],
            dtype=float,
        )
        fit = _regime_fit(
            np.stack([self._full[index] for index in regimes]),
            sizes,
            node,
            self._columns(parents),
            regimes,
            context,
        )
        weights = fit.coefficients[: len(parents)]
        for array in (weights, fit.variances):
            array.setflags(write=False)
        return _NodeFit(
            weights=weights,
            rss=float(fit.variances @ sizes),
            size=int(sizes.sum()),
            data=fit.loss,
            variances=fit.variances,
            steps=fit.steps,
            start=fit.start,
            dropped=fit.dropped,
            certified=fit.certified,
        )

    def _instability(self, node, parents):
        key = (node, parents)
        if key not in self._stabilities:
            self._stabilities[key] = self._new_instability(node, parents)
        return self._stabilities[key]

    def _new_instability(self, node, parents):
        """u of every parent and the regimes that entered it."""
        count = len(parents)
        regimes = tuple(
            index
            for index in self._informative[node]
            if count and not self._constant[index][list(parents)].any()
        )
        if not regimes:
            return np.zeros(count), ()
        self._stability_count += 1
        columns = self._columns(parents)
        if self.options.distance in STUDENTISED:
            distances = self._studentised(node, parents, columns, regimes)
        else:
            distances = self._distances(node, parents, columns, regimes)
        if self.options.aggregate == MEAN:
            values = np.mean(distances, axis=0)
        else:
            values = np.max(distances, axis=0)
        values.setflags(write=False)
        return values, regimes

    def _resample_estimates(self, index, node, parents, columns):
        """The coefficients of the parents in every resample of regime
        ``index``, refused when the RSS of a resample is not positive
        (``_check_residual``)."""
        context = self._describe(node, parents, (index,))
        coefficients, rss = _solve(
            self._resampled[index], node, columns, context
        )
        _check_residual(rss, f"A resample of {context}")
        return coefficients[:, : len(parents)]

    def _distances(self, node, parents, columns, regimes):
        before = self._resample_estimates(0, node, parents, columns)
        distances = []
        for index in regimes:
            after = self._resample_estimates(index, node, parents, columns)
            distances.append(
                coefficient_distance(
                    before,
                    after,
                    self.options.distance,
                    self.options.test_level,
                )
            )
        return distances

    def _batch_estimates(self, index, node, parents, columns):
        rows = self.resample_weights[index].sum(axis=1)
        coefficients, errors = _solve_with_errors(
            self._resampled[index],
            node,
            columns,
            rows,
            self._describe(node, parents, (index,)),
        )
        return coefficients[:, : len(parents)], errors[:, : len(parents)]

    def _studentised(self, node, parents, columns, regimes):
        before = self._batch_estimates(0, node, parents, columns)
        distances = []
        for index in regimes:
            after = self._batch_estimates(index, node, parents, columns)
            reference = self._reference(index, node, parents, columns)
            distances.append(
                studentised_distance(
                    *before,
                    *after,
                    reference,
                    self.options.distance,
                    self.options.test_level,
                )
            )
        return distances

    def _reference(self, index, node, parents, columns):
        """w*: one fit on the rows of regime 0 and regime ``index``,
        refused when its RSS is not positive (``_check_residual``)."""
        context = self._describe(node, parents, (0, index))
        first, second = self._full[0], self._full[index]
        if self.options.reference == WEIGHTED:
            rows = [self.dataset.regimes[k].size for k in (0, index)]
            rss = _solve(np.stack([first, second]), node, columns, context)[1]
            if np.any(rss <= 0):
                raise ValueError(f"{context} is an exact linear relation")
            variance = rss / (np.array(rows) - len(columns))
            first, second = first / variance[0], second / variance[1]
        coefficients, rss = _solve(
            (first + second)[None], node, columns, context
        )
        _check_residual(rss, f"The reference fit of {context}")
        return coefficients[0, : len(parents)]

    def loss(self, mask):
        """J(G) without a prior: the sum of the local scores."""
        return float(
            sum(
                self.local(node, parents).total
                for node, parents in enumerate(self.space.parent_sets(mask))
            )
        )

    def parts(self, mask):
        """Data, complexity and stability terms with per-edge values."""
        scores = [
            self.local(node, parents)
            for node, parents in enumerate(self.space.parent_sets(mask))
        ]
        weights = np.zeros(self.space.size)
        instability = None
        if self.options.stability_weight > 0:
            instability = np.zeros(self.space.size)
        for score in scores:
            for position, parent in enumerate(score.parents):
                edge = self.space.index[(parent, score.node)]
                weights[edge] = score.weights[position]
                if instability is not None:
                    instability[edge] = score.instability[position]
        return GraphParts(
            data=float(sum(score.data for score in scores)),
            complexity=float(sum(score.complexity for score in scores)),
            stability=float(sum(score.stability for score in scores)),
            weights=weights,
            instability=instability,
        )

    def instability(self, mask):
        """u of every present edge within its parent set, zero for absent
        edges; computed whatever lambda is, for data-informed proposals."""
        values = np.zeros(self.space.size)
        for node, parents in enumerate(self.space.parent_sets(mask)):
            if parents:
                key = self._key(node, parents)
                for parent, value in zip(parents, self._instability(*key)[0]):
                    values[self.space.index[(parent, node)]] = value
        return values
