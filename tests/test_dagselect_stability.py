"""Distances between coefficient samples of different sizes, minibatches of
a fixed size and the studentised KS distance and test."""

import numpy as np
import pytest
from scipy.integrate import quad
from scipy.stats import ks_2samp, norm, wasserstein_distance

from dagselect import (
    DagScorer,
    LinearSCM,
    ScoreOptions,
    Tracker,
    coefficient_distance,
    make_dataset,
)
from dagselect.stability import studentised_distance

BATCHES = dict(stability_weight=1.0, resampling="minibatch", batch_size=20)


def two_node_scm(weight=1.5, child_noise=0.5):
    """x1 = weight x0 + noise."""
    return LinearSCM(np.array([[0, weight], [0, 0.0]]), [1.0, child_noise])


def least_squares(rows, weights, node, parents):
    """Weighted least squares with an intercept on the rows themselves:
    coefficients of the parents, RSS and the inverse of X'WX."""
    design = np.column_stack([rows[:, list(parents)], np.ones(len(rows))])
    root = np.sqrt(weights)
    coefficients, *_ = np.linalg.lstsq(
        root[:, None] * design, root * rows[:, node], rcond=None
    )
    residual = rows[:, node] - design @ coefficients
    inverse = np.linalg.inv(design.T @ (weights[:, None] * design))
    return coefficients[: len(parents)], weights @ residual**2, inverse


def batch_estimates(samples, weights, node, parents):
    """Estimate and standard error of each coefficient on every batch."""
    estimates, errors = [], []
    for row in weights:
        rows = samples[row == 1]
        coefficients, rss, inverse = least_squares(
            rows, np.ones(len(rows)), node, parents
        )
        variance = rss / (len(rows) - len(parents) - 1)
        estimates.append(coefficients)
        errors.append(np.sqrt(variance * np.diag(inverse)[: len(parents)]))
    return np.array(estimates), np.array(errors)


def reference(first, second, node, parents, weighted):
    """w* on the rows of two regimes, each row weighted by the inverse
    residual variance of its regime or not at all."""
    weights = []
    for rows in (first, second):
        weight = 1.0
        if weighted:
            _, rss, _ = least_squares(rows, np.ones(len(rows)), node, parents)
            weight = (len(rows) - len(parents) - 1) / rss
        weights.append(np.full(len(rows), weight))
    rows = np.vstack([first, second])
    return least_squares(rows, np.concatenate(weights), node, parents)[0]


def test_wasserstein_share_between_samples_of_different_sizes():
    # Q0 = 0 on (0, 1/2] and 1 on (1/2, 1]; Qr = 0, 0.5, 1 on thirds: they
    # differ by 0.5 on (1/3, 2/3), so W1 = 1/6, against 0.5 to deletion.
    share = coefficient_distance(
        [[0.0], [1.0]], [[0.0], [0.5], [1.0]], "wasserstein"
    )
    np.testing.assert_allclose(share, [1 / 3])
    generator = np.random.default_rng(0)
    # Coprime sizes, a multiple and sizes with common grid points.
    for sizes in ((7, 5), (5, 7), (3, 9), (4, 6), (60, 25)):
        before = generator.normal(10.0, 1.0, size=(sizes[0], 3))
        after = generator.normal(10.5, 2.0, size=(sizes[1], 3))
        shift = np.array(
            [wasserstein_distance(before[:, k], after[:, k]) for k in range(3)]
        )
        np.testing.assert_allclose(
            coefficient_distance(before, after, "wasserstein"),
            shift / np.abs(before).mean(axis=0),
            rtol=1e-12,
        )


def test_ks_and_kl_between_samples_of_different_sizes():
    generator = np.random.default_rng(1)
    before = generator.normal([0.0, 0.0], [1.0, 1.0], size=(40, 2))
    after = generator.normal([0.0, 2.0], [1.0, 1.5], size=(25, 2))
    tests = [ks_2samp(before[:, k], after[:, k]) for k in range(2)]
    np.testing.assert_allclose(
        coefficient_distance(before, after, "ks"),
        [test.statistic for test in tests],
    )
    decisions = coefficient_distance(before, after, "ks_test", level=0.05)
    np.testing.assert_array_equal(decisions, [0.0, 1.0])
    assert [test.pvalue < 0.05 for test in tests] == [False, True]
    # KL(N0 || Nr) of the normal fits, by quadrature of the densities.
    for k in range(2):
        first = norm(before[:, k].mean(), before[:, k].std(ddof=1))
        second = norm(after[:, k].mean(), after[:, k].std(ddof=1))
        divergence = quad(
            lambda x: first.pdf(x) * (first.logpdf(x) - second.logpdf(x)),
            first.mean() - 12 * first.std(),
            first.mean() + 12 * first.std(),
        )[0]
        assert coefficient_distance(before, after, "kl")[k] == pytest.approx(
            1 - np.exp(-divergence), rel=1e-7
        )
    with pytest.raises(ValueError, match="same p"):
        coefficient_distance(before, after[:, :1], "ks")
    with pytest.raises(ValueError, match="at least two"):
        coefficient_distance(before, after[:1], "wasserstein")


def test_ks_test_refuses_a_p_value_that_is_not_finite():
    """A NaN p-value compared false with the level and counted as a test
    that does not reject, the same as a valid p-value above it."""
    generator = np.random.default_rng(1)
    before = generator.normal(size=(40, 2))
    after = generator.normal([0.0, 2.0], 1.0, size=(25, 2))
    np.testing.assert_array_equal(
        coefficient_distance(before, after, "ks_test"), [0.0, 1.0]
    )
    after[[3, 7], 1] = np.nan
    assert np.isnan(ks_2samp(before[:, 1], after[:, 1]).pvalue)
    with pytest.raises(
        ValueError,
        match=r"coefficient 1 gave the p-value nan; 2 of its values are not",
    ):
        coefficient_distance(before, after, "ks_test")


def test_minibatches_of_a_fixed_size_are_disjoint_and_full():
    dataset = make_dataset(
        two_node_scm(),
        np.random.default_rng(2),
        observational=300,
        interventional=110,
    )
    scorer = DagScorer(
        dataset, ScoreOptions(**BATCHES), np.random.default_rng(3)
    )
    for regime, weights in zip(dataset.regimes, scorer.resample_weights):
        count = regime.size // 20
        assert weights.shape == (count, regime.size)
        assert set(np.unique(weights)) == {0.0, 1.0}
        np.testing.assert_array_equal(weights.sum(axis=1), 20)
        # Every row is in one batch at most; the remainder is left out.
        assert weights.sum(axis=0).max() == 1
        assert weights.sum() == count * 20
    assert [len(weights) for weights in scorer.resample_weights] == [15, 5, 5]


def test_wasserstein_on_batches_of_a_fixed_size_follows_its_definition():
    """15 batches in regime 0 against 5 in each interventional regime."""
    dataset = make_dataset(
        two_node_scm(),
        np.random.default_rng(4),
        observational=300,
        interventional=100,
    )
    scorer = DagScorer(
        dataset, ScoreOptions(**BATCHES), np.random.default_rng(5)
    )
    samples = [regime.samples for regime in dataset.regimes]
    weights = scorer.resample_weights
    before = batch_estimates(samples[0], weights[0], 1, (0,))[0][:, 0]
    shares = []
    for index in (1, 2):
        after = batch_estimates(samples[index], weights[index], 1, (0,))[0]
        shift = wasserstein_distance(before, after[:, 0])
        shares.append(min(1.0, shift / np.abs(before).mean()))
    np.testing.assert_allclose(
        scorer.local(1, (0,)).instability, [np.mean(shares)], rtol=1e-9
    )


@pytest.mark.parametrize("weighted", [True, False])
def test_studentised_distances_follow_their_definition(weighted):
    """Pivots from batch fits on the rows, against the scorer's moments."""
    dataset = make_dataset(
        two_node_scm(),
        np.random.default_rng(6),
        observational=300,
        interventional=100,
    )
    samples = [regime.samples for regime in dataset.regimes]
    choice = "weighted" if weighted else "pooled"
    for name in ("studentised_ks", "studentised_ks_test"):
        options = ScoreOptions(**BATCHES, distance=name, reference=choice)
        scorer = DagScorer(dataset, options, np.random.default_rng(7))
        weights = scorer.resample_weights
        for node, parents in ((1, (0,)), (0, (1,))):
            before = batch_estimates(samples[0], weights[0], node, parents)
            values = []
            for index in (1, 2):
                after = batch_estimates(
                    samples[index], weights[index], node, parents
                )
                star = reference(
                    samples[0], samples[index], node, parents, weighted
                )
                first = (before[0][:, 0] - star[0]) / before[1][:, 0]
                second = (after[0][:, 0] - star[0]) / after[1][:, 0]
                test = ks_2samp(first, second)
                if name == "studentised_ks":
                    values.append(test.statistic)
                else:
                    values.append(float(test.pvalue < 0.05))
                np.testing.assert_allclose(
                    studentised_distance(*before, *after, star, name),
                    [values[-1]],
                )
            np.testing.assert_allclose(
                scorer.local(node, parents).instability,
                [np.mean(values)],
                rtol=1e-9,
            )


def rejection_rates(scm, target, seeds=500, **changes):
    """Share of seeds in which the test rejects the true edge 0 -> 1 and
    the reversed edge 1 -> 0, with one noise regime on ``target``."""
    options = ScoreOptions(**BATCHES, **changes)
    true, reversed_edge = [], []
    for seed in range(seeds):
        dataset = make_dataset(
            scm,
            np.random.default_rng(seed),
            observational=600,
            interventional=300,
            targets=(target,),
        )
        scorer = DagScorer(
            dataset, options, np.random.default_rng(10_000 + seed)
        )
        true.append(scorer.local(1, (0,)).instability[0])
        reversed_edge.append(scorer.local(0, (1,)).instability[0])
    return np.mean(true), np.mean(reversed_edge)


@pytest.mark.parametrize("target", [0, 1])
def test_studentised_test_keeps_its_level_and_rejects_a_reversed_edge(target):
    """x1 = x0 + e1 with unit noises, 600 rows against 300, batches of 20,
    test level 0.05: the noise intervention keeps the true coefficient and
    changes the reversed one. Measured on 500 seeds: true edge 0.040
    (noise on x0) and 0.034 (on x1), reversed edge 0.976 and 1.000."""
    true, reversed_edge = rejection_rates(
        two_node_scm(1.0, 1.0), target, distance="studentised_ks_test"
    )
    assert 0.01 <= true <= 0.08
    assert reversed_edge >= 0.9


def test_studentising_against_a_weighted_reference_removes_false_rejections():
    """Noise on the child of x1 = 1.5 x0 + e1, s1 = 0.5, makes the estimate
    of the true coefficient four times as noisy in that regime. Raw
    estimates then differ in spread, and the raw KS test rejects the true
    edge in 39% of 500 seeds. Pivots remove the spread, but against an
    unweighted w* the error of w*, divided by standard errors that differ
    between the regimes, still moves the two sets of pivots apart: 13%. The
    weighted w* has a smaller error: 3%."""
    scm = two_node_scm(1.5, 0.5)
    raw = rejection_rates(scm, 1, distance="ks_test")
    pooled = rejection_rates(
        scm, 1, distance="studentised_ks_test", reference="pooled"
    )
    weighted = rejection_rates(scm, 1, distance="studentised_ks_test")
    assert raw[0] > 0.3
    assert pooled[0] > 0.1
    assert weighted[0] <= 0.05
    assert min(raw[1], pooled[1], weighted[1]) == 1.0


def test_pooled_data_with_a_stability_term():
    """The pooled fit sets the data term and the price ln(m)/2 of the
    stability term; u depends on the resamples only, not on the data."""
    dataset = make_dataset(
        two_node_scm(),
        np.random.default_rng(8),
        observational=300,
        interventional=100,
    )
    pooled = DagScorer(
        dataset,
        ScoreOptions(stability_weight=2.5, resamples=40, data="pooled"),
        np.random.default_rng(9),
    )
    observational = DagScorer(
        dataset,
        ScoreOptions(stability_weight=2.5, resamples=40),
        np.random.default_rng(9),
    )
    # Node 1 keeps its mechanism in regime 0 and under noise on x0 only.
    kept = np.vstack([dataset.regimes[k].samples for k in (0, 1)])
    _, rss, _ = least_squares(kept, np.ones(len(kept)), 1, (0,))
    size = len(kept)
    score = pooled.local(1, (0,))
    plain = observational.local(1, (0,))
    np.testing.assert_array_equal(score.instability, plain.instability)
    assert score.regimes == plain.regimes == (1, 2)
    assert score.data == pytest.approx(0.5 * size * np.log(rss / size))
    price = 0.5 * np.log(size)
    assert score.complexity == pytest.approx(price)
    assert score.stability == pytest.approx(
        price * 2.5 * score.instability.sum()
    )
    assert plain.stability == pytest.approx(
        0.5 * np.log(300) * 2.5 * plain.instability.sum()
    )
    true, reversed_graph = (True, False), (False, True)
    parts = pooled.parts(true)
    assert pooled.loss(true) == pytest.approx(parts.total)
    assert parts.stability < pooled.parts(reversed_graph).stability
    assert pooled.loss(true) < pooled.loss(reversed_graph)


def test_computation_count_adds_instability_evaluations_to_fits():
    dataset = make_dataset(
        two_node_scm(), np.random.default_rng(10), interventional=100
    )
    stable = DagScorer(
        dataset,
        ScoreOptions(stability_weight=1.0, resamples=20),
        np.random.default_rng(0),
    )
    stable.local(1, (0,))
    stable.local(1, (0,))
    assert (stable.fit_count, stable.stability_count) == (1, 1)
    assert stable.computation_count == 2
    # No parents: a fit and nothing to resample.
    stable.local(0, ())
    assert (stable.fit_count, stable.computation_count) == (2, 3)
    # With lambda = 0 a data-informed proposal pays for the instability
    # itself: only the computation count sees it.
    plain = DagScorer(
        dataset, ScoreOptions(resamples=20), np.random.default_rng(0)
    )
    tracker = Tracker(plain.loss, lambda: plain.computation_count)
    tracker((True, False))
    # u of the edge 1 -> 0, as an informed proposal would ask for it.
    plain.instability((False, True))
    tracker((False, True))
    assert (plain.fit_count, plain.stability_count) == (4, 1)
    np.testing.assert_array_equal(tracker.trace().fits, [2, 5])


def test_studentised_options_and_inputs_are_validated():
    for changes, message in (
        (dict(batch_size=20), "needs minibatch"),
        (dict(resampling="minibatch", batch_size=1), "whole number"),
        (dict(resampling="minibatch", batch_size=2.5), "whole number"),
        (dict(distance="studentised_ks"), "set batch_size"),
        (dict(reference="median"), "not one of"),
    ):
        with pytest.raises(ValueError, match=message):
            ScoreOptions(**changes)
    dataset = make_dataset(
        two_node_scm(), np.random.default_rng(11), interventional=100
    )
    for rows, message in ((2, "no more rows"), (60, "fewer than two")):
        options = ScoreOptions(**{**BATCHES, "batch_size": rows})
        with pytest.raises(ValueError, match=message):
            DagScorer(dataset, options, np.random.default_rng(0))
    values = np.ones((5, 1))
    with pytest.raises(ValueError, match="needs standard errors"):
        coefficient_distance(values, values, "studentised_ks")
    with pytest.raises(ValueError, match="not a studentised"):
        studentised_distance(values, values, values, values, [0.0], "ks")
    with pytest.raises(ValueError, match="One standard error"):
        studentised_distance(
            values, values[:4], values, values, [0.0], "studentised_ks"
        )
    with pytest.raises(ValueError, match="positive"):
        studentised_distance(
            values, 0 * values, values, values, [0.0], "studentised_ks"
        )
