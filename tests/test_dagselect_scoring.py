"""Local score, instability, priors and effect tests of a linear SCM."""

import re
from dataclasses import replace
from itertools import product

import numpy as np
import pytest
from scipy.optimize import minimize
from scipy.stats import wasserstein_distance

from dagselect import (
    DO,
    NOISE,
    UNKNOWN,
    AcyclicityPrior,
    DagScorer,
    Dataset,
    EdgeProbabilityPrior,
    EdgeSpace,
    LinearSCM,
    Regime,
    ScoreOptions,
    SparsityPrior,
    all_dags,
    coefficient_distance,
    effect_tests,
    hide_targets,
    make_dataset,
    penalised,
    random_scm,
    sample,
    scoring,
    uniform_prior,
)
from dagselect.scoring import REGIME

STABLE = ScoreOptions(stability_weight=1.0, resamples=60)
REGIME_POOLED = ScoreOptions(data="pooled", noise=REGIME)
EPS = np.finfo(float).eps


def two_node_dataset(observational=2000, interventional=2000, seed=1):
    """x1 = 1.5 x0 + noise, with a noise intervention on each node."""
    scm = LinearSCM(np.array([[0, 1.5], [0, 0.0]]), [1.0, 0.5])
    return make_dataset(
        scm,
        np.random.default_rng(seed),
        observational=observational,
        interventional=interventional,
    )


def three_node_dataset(seed=3):
    scm = random_scm(3, 0.7, np.random.default_rng(seed))
    return make_dataset(
        scm,
        np.random.default_rng(seed + 1),
        observational=200,
        interventional=80,
    )


def mixed_dataset():
    """0 -> 1 -> 2; noise on 0, random do on 1, constant do on 2."""
    weights = np.zeros((3, 3))
    weights[0, 1], weights[1, 2] = 1.0, 0.8
    scm = LinearSCM(weights, [1.0, 0.6, 0.6])
    generator = np.random.default_rng(9)
    regimes = (
        Regime(sample(scm, 300, generator)),
        Regime(sample(scm, 100, generator, added_std={0: 1.0}), (0,), NOISE),
        Regime(sample(scm, 100, generator, do={1: (0.0, 1.0)}), (1,), DO),
        Regime(sample(scm, 100, generator, do={2: (2.0, 0.0)}), (2,), DO),
    )
    return Dataset(
        names=("a", "b", "c"),
        regimes=regimes,
        admissible=~np.eye(3, dtype=bool),
        noise_std=scm.noise_std,
        true_adjacency=scm.adjacency,
        true_weights=scm.weights,
    )


def weighted_fit(samples, weights, node, parents, center=True):
    """Weighted least squares on the rows, independent of the moments."""
    columns = [samples[:, list(parents)]]
    if center:
        columns.append(np.ones((len(samples), 1)))
    design = np.hstack(columns)
    root = np.sqrt(weights)
    coefficients, *_ = np.linalg.lstsq(
        root[:, None] * design, root * samples[:, node], rcond=None
    )
    residual = samples[:, node] - design @ coefficients
    return coefficients[: len(parents)], float(weights @ residual**2)


def test_graph_loss_is_the_sum_of_cached_local_scores():
    dataset = three_node_dataset()
    scorer = DagScorer(dataset, STABLE, np.random.default_rng(0))
    dags = all_dags(dataset.space)
    first = [scorer.loss(mask) for mask in dags]
    # Four parent sets per node, three nodes: twelve fits in all.
    assert scorer.fit_count == 12
    assert scorer.stability_count == 9
    second = [scorer.loss(mask) for mask in dags]
    assert (scorer.fit_count, scorer.stability_count) == (12, 9)
    assert first == second
    for mask, value in zip(dags, first):
        parents = dataset.space.parent_sets(mask)
        expected = sum(
            scorer.local(node, nodes).total
            for node, nodes in enumerate(parents)
        )
        assert value == pytest.approx(expected, rel=1e-14)
        parts = scorer.parts(mask)
        assert parts.total == pytest.approx(value, rel=1e-14)


def test_cached_local_scores_equal_fresh_ones():
    dataset = three_node_dataset()
    shared = DagScorer(dataset, STABLE, np.random.default_rng(0))
    sets = [(), (0,), (1,), (2,), (0, 1), (0, 2), (1, 2)]
    pairs = [(n, s) for n in range(3) for s in sets if n not in s]
    for node, parents in pairs:
        shared.local(node, parents)
    for node, parents in reversed(pairs):
        fresh = DagScorer(dataset, STABLE, np.random.default_rng(0))
        expected = fresh.local(node, parents)
        cached = shared.local(node, parents[::-1])
        assert cached.total == expected.total
        np.testing.assert_array_equal(cached.weights, expected.weights)
        np.testing.assert_array_equal(cached.instability, expected.instability)


def test_equivalent_graphs_share_fit_and_complexity_in_regime_0():
    dataset = two_node_dataset(observational=500, interventional=100)
    forward, backward = (True, False), (False, True)
    assert dataset.space.edges == ((0, 1), (1, 0))
    profile = DagScorer(dataset, STABLE, np.random.default_rng(0))
    one, two = profile.parts(forward), profile.parts(backward)
    assert one.data + one.complexity == pytest.approx(
        two.data + two.complexity, rel=1e-12
    )
    # The stability term is what tells them apart.
    assert two.stability > 2 * one.stability
    for options in (
        ScoreOptions(noise="known"),
        ScoreOptions(data="pooled"),
    ):
        scorer = DagScorer(dataset, options, np.random.default_rng(0))
        assert abs(scorer.loss(forward) - scorer.loss(backward)) > 1.0


@pytest.mark.parametrize(
    "options",
    [
        STABLE,
        ScoreOptions(stability_weight=1.0, aggregate="max", resamples=60),
        ScoreOptions(
            stability_weight=1.0,
            distance="ks",
            resampling="minibatch",
            resamples=10,
        ),
    ],
)
def test_true_edge_is_much_more_stable_than_its_reversal(options):
    dataset = two_node_dataset()
    scorer = DagScorer(dataset, options, np.random.default_rng(2))
    true = scorer.local(1, (0,))
    reversed_edge = scorer.local(0, (1,))
    assert true.regimes == reversed_edge.regimes == (1, 2)
    assert reversed_edge.instability[0] > 2 * true.instability[0]
    assert reversed_edge.instability[0] - true.instability[0] > 0.2


def test_scale_free_distances_also_see_the_spread_of_a_kept_coefficient():
    """A noise intervention keeps the coefficient of the true edge but
    changes the spread of its estimate (more noise in the child, more
    variance in the parent). Bootstrap resamples estimate that spread so
    well that the KS test rejects for the true edge too; the Wasserstein
    share is small because it is measured against the size of the
    coefficient."""
    dataset = two_node_dataset()
    values = {}
    for distance in ("wasserstein", "ks_test"):
        options = ScoreOptions(stability_weight=1.0, distance=distance)
        scorer = DagScorer(dataset, options, np.random.default_rng(2))
        values[distance] = scorer.local(1, (0,)).instability[0]
    assert values["wasserstein"] < 0.05
    assert values["ks_test"] == 1.0


def test_instability_follows_its_definition():
    """Hand computation from the resampling weights: rows are refitted by
    weighted least squares, not through the moment matrices."""
    dataset = mixed_dataset()
    scorer = DagScorer(dataset, STABLE, np.random.default_rng(4))
    node, parents = 0, (1, 2)
    score = scorer.local(node, parents)
    # Regime 3 sets x2 to a constant; regimes 1 and 2 keep the mechanism
    # of node 0.
    assert score.regimes == (1, 2)
    samples = [regime.samples for regime in dataset.regimes]
    weights = scorer.resample_weights

    def draws(index):
        return np.array(
            [
                weighted_fit(samples[index], row, node, parents)[0]
                for row in weights[index]
            ]
        )

    before = draws(0)
    shares = []
    for index in score.regimes:
        after = draws(index)
        shift = np.array(
            [wasserstein_distance(before[:, k], after[:, k]) for k in range(2)]
        )
        shares.append(np.minimum(1, shift / np.abs(before).mean(axis=0)))
    np.testing.assert_allclose(score.instability, np.mean(shares, axis=0))
    price = 0.5 * np.log(dataset.regimes[0].size)
    assert score.stability == pytest.approx(price * sum(np.mean(shares, 0)))


def test_informative_regimes_follow_the_kind_of_intervention():
    dataset = mixed_dataset()
    scorer = DagScorer(dataset, STABLE, np.random.default_rng(4))
    # Noise regimes always count, also for their own target; a do regime
    # counts for every node except its target.
    assert [scorer.informative_regimes(node) for node in range(3)] == [
        (1, 2, 3),
        (1, 3),
        (1, 2),
    ]
    assert scorer.local(1, (0,)).regimes == (1, 3)
    # x2 is constant in regime 3, so that regime leaves a parent set with 2.
    assert scorer.local(1, (2,)).regimes == (1,)
    assert scorer.local(0, (2,)).regimes == (1, 2)
    assert scorer.uninformed_nodes() == ()


def test_node_without_an_informative_regime_gets_zero_instability():
    dataset = mixed_dataset()
    only_do = Dataset(
        names=dataset.names,
        regimes=dataset.regimes[:1] + dataset.regimes[2:3],
        admissible=dataset.admissible,
    )
    scorer = DagScorer(only_do, STABLE, np.random.default_rng(0))
    assert scorer.uninformed_nodes() == (1,)
    score = scorer.local(1, (0, 2))
    assert score.regimes == ()
    np.testing.assert_array_equal(score.instability, 0.0)
    assert score.stability == 0.0
    assert scorer.local(2, (1,)).regimes == (1,)


def test_unknown_regimes_count_for_every_node():
    """Hiding the targets of the mixed dataset turns the do on x1 into an
    unknown regime: it now enters u of the edge 0 -> 1, whose mechanism it
    cut, and the pooled fit of x1."""
    labelled = mixed_dataset()
    hidden = hide_targets(labelled)
    scorer = DagScorer(hidden, STABLE, np.random.default_rng(4))
    assert [scorer.informative_regimes(node) for node in range(3)] == [
        (1, 2, 3)
    ] * 3
    assert scorer.uninformed_nodes() == ()
    # x2 is still constant in regime 3, which leaves every parent set with 2.
    assert scorer.local(1, (2,)).regimes == (1, 2)
    known = DagScorer(labelled, STABLE, np.random.default_rng(4))
    assert known.local(1, (0,)).regimes == (1, 3)
    assert scorer.local(1, (0,)).regimes == (1, 2, 3)
    # The same weights give the same distances in regimes 1 and 3, so the
    # difference of the sums is the distance in regime 2, where x1 was set
    # from outside and the coefficient of x0 is gone.
    in_regime_2 = (
        3 * scorer.local(1, (0,)).instability[0]
        - 2 * known.local(1, (0,)).instability[0]
    )
    assert in_regime_2 > 0.8
    pooled = DagScorer(
        hidden, ScoreOptions(data="pooled"), np.random.default_rng(0)
    )
    rows = np.vstack([regime.samples for regime in hidden.regimes])
    _, rss = weighted_fit(rows, np.ones(len(rows)), 1, (0,))
    assert pooled.local(1, (0,)).data == pytest.approx(
        0.5 * len(rows) * np.log(rss / len(rows))
    )
    assert not effect_tests(hidden).tested.any()


def test_hiding_noise_targets_keeps_instability_but_not_the_pooled_fit():
    """Noise regimes are informative for every node already, so hiding
    their targets leaves u as it was; the pooled fit of each node gains the
    rows of the regime that targeted it."""
    dataset = two_node_dataset(observational=500, interventional=200)
    hidden = hide_targets(dataset)
    pairs = ((1, (0,)), (0, (1,)))
    for data in ("observational", "pooled"):
        options = ScoreOptions(stability_weight=1.0, resamples=60, data=data)
        known = DagScorer(dataset, options, np.random.default_rng(2))
        blind = DagScorer(hidden, options, np.random.default_rng(2))
        for node, parents in pairs:
            np.testing.assert_array_equal(
                blind.local(node, parents).instability,
                known.local(node, parents).instability,
            )
    known = DagScorer(
        dataset, ScoreOptions(data="pooled"), np.random.default_rng(0)
    )
    blind = DagScorer(
        hidden, ScoreOptions(data="pooled"), np.random.default_rng(0)
    )
    for node, parents in pairs:
        before, after = known.local(node, parents), blind.local(node, parents)
        assert after.data != pytest.approx(before.data, rel=1e-3)
        assert after.complexity == pytest.approx(0.5 * np.log(900))
        assert before.complexity == pytest.approx(0.5 * np.log(700))


def test_stability_term_needs_interventional_data():
    dataset = three_node_dataset()
    observational = Dataset(
        names=dataset.names,
        regimes=dataset.regimes[:1],
        admissible=dataset.admissible,
    )
    with pytest.raises(ValueError, match="interventional"):
        DagScorer(observational, STABLE, np.random.default_rng(0))
    scorer = DagScorer(observational, ScoreOptions(), np.random.default_rng(0))
    assert np.isfinite(scorer.loss((True,) + (False,) * 5))


def not_positive(place):
    """The pattern of the refusal of a fit of the stability term whose RSS
    computed from the moments is not positive; ``place`` names the fit."""
    return (
        "^" + re.escape(place) + ": the RSS computed from the moments is "
        r"not positive, which is an exact fit or a residual lost to "
        r"cancellation$"
    )


def test_a_resample_fitted_exactly_fails_the_instability():
    """Without centring, in a regime that holds y at zero every resample,
    whatever its weights, has the moments of y and of y with x zero: the
    solve gives a zero slope and an RSS of exactly zero, a resample fitted
    exactly, which the instability refuses, be that regime the compared one
    or regime 0 (the pooled fit of the data term then has the other
    regime's residual). In the other regime y = x + b over 64 rows, and no
    resample of it is fitted exactly."""
    a, b = (
        np.tile(column, 16)
        for column in np.array(list(product((-1.0, 1.0), repeat=2))).T
    )
    varied = np.column_stack([a, a + b])
    held = np.column_stack([a, np.zeros(len(a))])
    for data, rows, index in (
        ("observational", (varied, held), 1),
        ("pooled", (held, varied), 0),
    ):
        dataset = Dataset(
            ("x", "y"),
            (Regime(rows[0]), Regime(rows[1], (), UNKNOWN)),
            ~np.eye(2, dtype=bool),
        )
        options = ScoreOptions(data=data, center=False, stability_weight=1.0)
        scorer = DagScorer(dataset, options, np.random.default_rng(0))
        place = f"A resample of y <- (x) in regimes ({index},)"
        with pytest.raises(ValueError, match=not_positive(place)):
            scorer.local(1, (0,))


def test_some_resamples_fitted_exactly_fail_the_instability():
    """Without centring, in a regime of 16 rows where x = +-1 and y is
    zero but in the first row, a resample that misses that row has every
    moment with y zero and an RSS of exactly zero; one that draws it w
    times has the RSS w (16 - w) / 16, exactly and positive, since x is not
    proportional to y on the rows. The seeded weights miss the row in 42
    of the 100 resamples when the regime is the compared one and in 37
    when it is regime 0, and those are enough for the instability to
    refuse."""
    a, b = (
        np.tile(column, 16)
        for column in np.array(list(product((-1.0, 1.0), repeat=2))).T
    )
    varied = np.column_stack([a, a + b])
    sparse = np.column_stack([a[:16], np.eye(16)[0]])
    for data, rows, index in (
        ("observational", (varied, sparse), 1),
        ("pooled", (sparse, varied), 0),
    ):
        dataset = Dataset(
            ("x", "y"),
            (Regime(rows[0]), Regime(rows[1], (), UNKNOWN)),
            ~np.eye(2, dtype=bool),
        )
        options = ScoreOptions(data=data, center=False, stability_weight=1.0)
        scorer = DagScorer(dataset, options, np.random.default_rng(0))
        weights = scorer.resample_weights[index]
        moments = scoring._moments(sparse, weights)
        rss = scoring._solve(moments, 1, [0], "")[1]
        np.testing.assert_array_equal(
            rss, weights[:, 0] * (16 - weights[:, 0]) / 16
        )
        assert 0 < np.sum(rss == 0) < len(rss)
        place = f"A resample of y <- (x) in regimes ({index},)"
        with pytest.raises(ValueError, match=not_positive(place)):
            scorer.local(1, (0,))


def test_a_reference_fit_without_a_positive_rss_is_refused(monkeypatch):
    """The reference w* of the studentised distances is refused, like a
    resample, when the RSS that the moments give for it is not positive.
    Without centring, y = 2x over x = +-1 in two regimes of eight rows
    makes the pooled reference an exact fit: its moments give the slope
    32 / 16 = 2 and the RSS 64 - 32 * 2 = 0, exactly. The weighted
    reference cannot get there in exact arithmetic: it is fitted only when
    each regime has a positive RSS_r, and with the weights (m_r - p) /
    RSS_r its combined RSS is at least sum_r (m_r - p). Only rounding
    reaches it, which a stand-in for the solve supplies here by zeroing
    the RSS of the combined fit of y = x + b."""
    x, b = (
        np.tile(column, 2)
        for column in np.array(list(product((-1.0, 1.0), repeat=2))).T
    )
    names, admissible = ("x", "y"), ~np.eye(2, dtype=bool)
    options = ScoreOptions(
        center=False,
        stability_weight=1.0,
        resampling="minibatch",
        batch_size=4,
        distance="studentised_ks",
    )
    place = "The reference fit of y <- (x) in regimes (0, 1)"
    exact = np.column_stack([x, 2 * x])
    dataset = Dataset(
        names, (Regime(exact), Regime(exact, (), UNKNOWN)), admissible
    )
    pooled = replace(options, reference="pooled")
    scorer = DagScorer(dataset, pooled, np.random.default_rng(0))
    with pytest.raises(ValueError, match=not_positive(place)):
        scorer._reference(1, 1, (0,), [0])
    noisy = np.column_stack([x, x + b])
    dataset = Dataset(
        names, (Regime(noisy), Regime(noisy, (), UNKNOWN)), admissible
    )
    scorer = DagScorer(dataset, options, np.random.default_rng(0))
    np.testing.assert_allclose(scorer._reference(1, 1, (0,), [0]), [1.0])
    solve = scoring._solve

    def zeroed(moments, node, columns, context):
        coefficients, rss = solve(moments, node, columns, context)
        # The combined fit is the only one of a single moment matrix.
        return coefficients, rss if len(moments) > 1 else 0.0 * rss

    monkeypatch.setattr(scoring, "_solve", zeroed)
    with pytest.raises(ValueError, match=not_positive(place)):
        scorer._reference(1, 1, (0,), [0])


def test_data_terms_match_least_squares_on_the_rows():
    dataset = mixed_dataset()
    rows = dataset.regimes[0].samples
    ones = np.ones(len(rows))
    sigma = dataset.noise_std
    known = DagScorer(
        dataset,
        ScoreOptions(noise="known", center=False),
        np.random.default_rng(0),
    )
    weights, rss = weighted_fit(rows, ones, 2, (0, 1), center=False)
    score = known.local(2, (0, 1))
    assert score.data == pytest.approx(0.5 * rss / sigma[2] ** 2, rel=1e-9)
    np.testing.assert_allclose(score.weights, weights, rtol=1e-9)
    profile = DagScorer(dataset, ScoreOptions(), np.random.default_rng(0))
    _, rss = weighted_fit(rows, ones, 2, (0, 1))
    size = len(rows)
    assert profile.local(2, (0, 1)).data == pytest.approx(
        0.5 * size * np.log(rss / size), rel=1e-12
    )
    assert profile.local(2, ()).complexity == 0.0
    assert profile.local(2, (0, 1)).complexity == pytest.approx(np.log(size))


def test_pooled_data_uses_the_regimes_that_keep_the_mechanism():
    dataset = mixed_dataset()
    scorer = DagScorer(
        dataset, ScoreOptions(data="pooled"), np.random.default_rng(0)
    )
    # Node 1 is a target in regime 2 only.
    kept = np.vstack([dataset.regimes[k].samples for k in (0, 1, 3)])
    _, rss = weighted_fit(kept, np.ones(len(kept)), 1, (0,))
    size = len(kept)
    score = scorer.local(1, (0,))
    assert score.data == pytest.approx(0.5 * size * np.log(rss / size))
    assert score.complexity == pytest.approx(0.5 * np.log(size))


def test_resampling_weights_are_drawn_once_and_reproducibly():
    dataset = mixed_dataset()
    boot = DagScorer(dataset, STABLE, np.random.default_rng(5))
    for regime, weights in zip(dataset.regimes, boot.resample_weights):
        assert weights.shape == (60, regime.size)
        np.testing.assert_array_equal(weights.sum(axis=1), regime.size)
        np.testing.assert_array_equal(weights, np.round(weights))
    batches = ScoreOptions(
        stability_weight=1.0, resampling="minibatch", resamples=10
    )
    mini = DagScorer(dataset, batches, np.random.default_rng(5))
    for regime, weights in zip(dataset.regimes, mini.resample_weights):
        np.testing.assert_array_equal(weights.sum(axis=0), 1.0)
        assert set(weights.sum(axis=1)) == {regime.size // 10}
    again = DagScorer(dataset, STABLE, np.random.default_rng(5))
    other = DagScorer(dataset, STABLE, np.random.default_rng(6))
    first = boot.local(2, (0, 1)).instability
    np.testing.assert_array_equal(again.local(2, (0, 1)).instability, first)
    assert not np.array_equal(other.local(2, (0, 1)).instability, first)
    too_many = ScoreOptions(resampling="minibatch", resamples=30)
    with pytest.raises(ValueError, match="batches"):
        DagScorer(dataset, too_many, np.random.default_rng(0))


def test_collinear_parents_and_exact_relations_fail_loudly():
    generator = np.random.default_rng(0)
    base = generator.normal(size=(50, 2))
    rows = np.column_stack(
        [base, base.sum(axis=1), base[:, 0] - generator.normal(size=50)]
    )
    dataset = Dataset(
        names=("a", "b", "sum", "d"),
        regimes=(Regime(rows),),
        admissible=~np.eye(4, dtype=bool),
        noise_std=np.ones(4),
    )
    scorer = DagScorer(dataset, ScoreOptions(), np.random.default_rng(0))
    with pytest.raises(ValueError, match="collinear"):
        scorer.local(3, (0, 1, 2))
    with pytest.raises(ValueError, match="exact linear relation"):
        scorer.local(2, (0, 1))
    known = DagScorer(
        dataset, ScoreOptions(noise="known"), np.random.default_rng(0)
    )
    assert known.local(2, (0, 1)).data == pytest.approx(0.0, abs=1e-10)
    assert np.isfinite(scorer.local(3, (0, 1)).total)


def exact_pair(x, slope, deviation=1e-10):
    """y = slope * x on the given x, with a known noise deviation."""
    x = np.asarray(x, dtype=float)
    return Dataset(
        names=("x", "y"),
        regimes=(Regime(np.column_stack([x, slope * x])),),
        admissible=~np.eye(2, dtype=bool),
        noise_std=np.full(2, deviation),
    )


def unresolved(call, place, relative=False):
    """The loss and its doubt in nats with which the fit that ``call``
    makes refuses a loss that the moment matrices cannot resolve; ``place``
    names the fit as the message does. With ``relative`` the message names
    also the second limit of a finite known-noise loss, a tenth of it."""
    with pytest.raises(ValueError) as caught:
        call()
    limits = r"0\.01 nats"
    if relative:
        limits += r" and 0\.1 times the loss, (\S+) nats"
    numbers = re.fullmatch(
        re.escape(place) + r": the loss of (\S+) nats is in doubt by (\S+) "
        r"nats \(1e\+03 times the estimate of its rounding\), more than the "
        rf"limit of {limits}; usually the regressors are nearly collinear, "
        r"or on scales so far apart that the moment matrices cannot resolve "
        r"the residual",
        str(caught.value),
    )
    assert numbers is not None, str(caught.value)
    loss, doubt = float(numbers[1]), float(numbers[2])
    if relative:
        tenth = float(numbers[3])
        assert tenth == pytest.approx(0.1 * loss, rel=1e-3)
        assert doubt > tenth
    return loss, doubt


def terms_and_rss(design, target, point):
    """|v|' |M| |v| with M the moments of (target, design) on the rows and
    v = (1, -point): the sum of the absolute values of the terms of the
    RSS of ``target`` on ``design`` at ``point``; and that RSS."""
    columns = np.column_stack([target, design])
    vector = np.abs(np.concatenate([[1.0], point]))
    residual = target - design @ point
    return vector @ np.abs(columns.T @ columns) @ vector, residual @ residual


def least_squares_terms(rows, node, parents):
    """``terms_and_rss`` at the least-squares fit of ``node`` on ``parents``
    and an intercept, on the rows of one regime centred as the scorer
    centres them."""
    centred = rows - rows.mean(axis=0)
    design = np.column_stack([centred[:, list(parents)], np.ones(len(rows))])
    point = np.linalg.lstsq(design, centred[:, node], rcond=None)[0]
    return terms_and_rss(design, centred[:, node], point)


def log_loss_doubt(terms, rss, sizes):
    """REGIME_ROUNDING times the estimate of the rounding of sum_r m_r/2
    ln(RSS_r / m_r), from the terms of each RSS (``terms_and_rss``)."""
    sizes = np.asarray(sizes, dtype=float)
    logs = np.abs(np.log(rss / sizes))
    scale = scoring.REGIME_ROUNDING * EPS / 2
    return scale * np.sum(sizes * (terms / rss + logs))


def test_known_noise_floor_only_clamps_the_rss_and_the_loss_must_be_resolved(
    monkeypatch,
):
    """The RSS of an exact relation is rounding: a unit or so in the last
    place of y'y, negative, zero or positive as the arithmetic rounds it.
    Divided by sigma^2 = 1e-20, one such unit is a loss of 3.6e5 nats for
    y = 5x on x = 0, 1, 2. An RSS is known to about eps T, T the sum of the
    absolute values of its terms, here 4 y'y, so the loss to eps T / (2
    sigma^2) nats: the fit returns the loss while REGIME_ROUNDING times
    that is at most LOSS_DOUBT and raises beyond, whether the RSS lies
    inside its floor, 1e-12 y'y, where it counts as zero, or above it. Both
    signs inside the floor are checked on an RSS set to half the floor
    below and above zero, thousands of units in the last place from zero
    and from the floor, besides the RSS that the solve gives. The second
    limit of a known-noise loss, a tenth of it, accepts none of these:
    inside the floor the loss is zero, and 1e-3 of the floor above it the
    doubt is 0.89 of the loss. A negative RSS beyond the floor raises under
    both noise models."""
    known = ScoreOptions(noise="known")
    solve = scoring._solve

    def placed(value):
        def patched(moments, node, columns, context):
            coefficients, rss = solve(moments, node, columns, context)
            return coefficients, np.full_like(rss, value)

        return patched

    for x, slope in (((0, 1, 2), 5.0), ((0, 1, 3), 0.7)):
        dataset = exact_pair(x, slope)
        rows = dataset.regimes[0].samples
        centred = rows - rows.mean(axis=0)
        squares = centred[:, 1] @ centred[:, 1]
        terms, _ = least_squares_terms(rows, 1, (0,))
        assert terms == pytest.approx(4 * squares)
        floor = scoring.RESIDUAL_TOLERANCE * squares
        for patch in (solve, placed(-0.5 * floor), placed(0.5 * floor)):
            monkeypatch.setattr(scoring, "_solve", patch)
            scorer = DagScorer(dataset, known, np.random.default_rng(0))
            loss, doubt = unresolved(
                lambda: scorer.local(1, (0,)), "y <- (x) in regimes (0,)", True
            )
            assert loss == 0.0
            assert doubt == pytest.approx(
                scoring.REGIME_ROUNDING * EPS * terms / 2e-20, rel=1e-3
            )
            # Against sigma = 1 the loss is resolved to 2.2e-11 nats.
            calm = DagScorer(
                exact_pair(x, slope, 1.0), known, np.random.default_rng(0)
            )
            assert calm.local(1, (0,)).data == 0.0
    # y - mean(y) = (-5, 0, 5) for y = 5x on x = 0, 1, 2: T = 200, and the
    # loss is resolved to 0.01 nats at sigma^2 = 1e3 eps T / 0.02. The RSS
    # is set 1e-3 of the floor inside or outside it, seven units in the
    # last place of y'y = 50: set, not added to the rounding of the solve,
    # so that its side of the floor does not depend on that rounding. At a
    # share of 0.999 the clamp of an RSS of 0.999 floor moves the loss by
    # 0.0112 nats, 1.12 times its doubt.
    floor, terms = scoring.RESIDUAL_TOLERANCE * 50.0, 200.0
    for share in (1.001, 0.999):
        deviation = np.sqrt(1e3 * EPS * terms / (0.02 * share))
        dataset = exact_pair((0, 1, 2), 5.0, deviation)
        for offset in (0.0, -0.999, 0.999, 1.001):
            monkeypatch.setattr(scoring, "_solve", placed(offset * floor))
            scorer = DagScorer(dataset, known, np.random.default_rng(0))
            if share > 1:
                loss, doubt = unresolved(
                    lambda: scorer.local(1, (0,)),
                    "y <- (x) in regimes (0,)",
                    True,
                )
                assert doubt == pytest.approx(0.01 * share, rel=1e-3)
            else:
                loss = scorer.local(1, (0,)).data
            inside = offset < 1
            expected = 0.0 if inside else 0.5 * offset * floor / deviation**2
            assert loss == pytest.approx(expected, rel=1e-3, abs=0.0)
    monkeypatch.setattr(scoring, "_solve", placed(-1.001 * floor))
    for options in (known, ScoreOptions()):
        scorer = DagScorer(dataset, options, np.random.default_rng(0))
        with pytest.raises(
            ValueError,
            match=r"y <- \(x\) in regimes \(0,\) has a negative RSS, "
            r"-5\.00\de-11, beyond its rounding floor 5\.000e-11",
        ):
            scorer.local(1, (0,))


def test_known_noise_refuses_a_loss_the_moments_cannot_resolve():
    """Over the sign combinations of u, v and e:

    - y = x + 5e-7 z + 1e-8 e with x = u, z = v and sigma_y = 1e-8. On the
      rows the losses of y on {x} and on {x, z} are 10 004 and 4 nats; both
      RSS lie inside the floor, 1e-12 y'y = 8e-12, and the terms of each
      add up to 32, which leaves the loss in doubt by 3.6e4 nats.
    - x1 = u, x2 = u + 1.5e-5 v, y = v + 0.02 e with sigma_y = 0.01: the
      parents are nearly collinear and y loads their difference, so the
      slopes are 6.7e4 and the terms of the RSS add up to T = 1.4e11. The
      RSS on the rows, 3.2e-3, is a hundred times eps T, so the moments give
      it to about a hundredth; on the rows the loss is 16 nats.
    - x = u, y = u + 1.5e-6 e on four rows with sigma_y = 1e-8: the RSS,
      9e-12, lies 1.25 floors above the floor, and on the rows the loss is
      45 000 nats.

    Each fit raises, its doubt being REGIME_ROUNDING times eps T / (2
    sigma^2): above LOSS_DOUBT and above a tenth of the loss. The loss is
    zero inside the floor; in the last two cases the doubt is ten times the
    loss and 0.39 of it. Every RSS lies a hundred times eps T or more from
    the floor, from minus the floor and from where the doubt would fall to
    a tenth of the loss, so the side of the floor that the moments put it
    on, and the rule that refuses, do not depend on how they round."""
    u, v, e = np.array(list(product((-1.0, 1.0), repeat=3))).T
    a, b = np.array(list(product((-1.0, 1.0), repeat=2))).T
    first = np.column_stack([u, v, u + 5e-7 * v + 1e-8 * e])
    cases = [
        (("x", "z", "y"), first, 1e-8, (0,), 10_004.0),
        (("x", "z", "y"), first, 1e-8, (0, 1), 4.0),
        (
            ("x1", "x2", "y"),
            np.column_stack([u, u + 1.5e-5 * v, v + 0.02 * e]),
            0.01,
            (0, 1),
            16.0,
        ),
        (
            ("x", "y"),
            np.column_stack([a, a + 1.5e-6 * b]),
            1e-8,
            (0,),
            45_000.0,
        ),
    ]
    for names, rows, deviation, parents, on_rows in cases:
        node = len(names) - 1
        deviations = np.ones(len(names))
        deviations[node] = deviation
        dataset = Dataset(
            names,
            (Regime(rows),),
            ~np.eye(len(names), dtype=bool),
            noise_std=deviations,
        )
        scorer = DagScorer(
            dataset, ScoreOptions(noise="known"), np.random.default_rng(0)
        )
        terms, rss = least_squares_terms(rows, node, parents)
        assert 0.5 * rss / deviation**2 == pytest.approx(on_rows, rel=1e-6)
        target = rows[:, node] - rows[:, node].mean()
        inside = rss <= scoring.RESIDUAL_TOLERANCE * (target @ target)
        place = (
            f"y <- ({', '.join(names[k] for k in parents)}) in regimes (0,)"
        )
        loss, doubt = unresolved(
            lambda: scorer.local(node, parents), place, True
        )
        assert (loss == 0.0) == inside
        expected = scoring.REGIME_ROUNDING * EPS * terms / (2 * deviation**2)
        assert doubt == pytest.approx(expected, rel=1e-3)


def precise_pair(spread, scale=1.0, unknown=False):
    """x = a and y = scale (a + spread b) over the sign combinations of a
    and b, the noise of y known to be scale * spread, so that on the rows
    the known-noise loss of y on x is 2 nats; with ``unknown`` the same
    rows form a second regime, unknown to the method."""
    a, b = np.array(list(product((-1.0, 1.0), repeat=2))).T
    rows = np.column_stack([a, scale * (a + spread * b)])
    regimes = (Regime(rows),)
    if unknown:
        regimes += (Regime(rows, (), UNKNOWN),)
    return Dataset(
        ("x", "y"),
        regimes,
        ~np.eye(2, dtype=bool),
        noise_std=np.array([1.0, scale * spread]),
    )


def test_known_noise_loss_at_a_high_signal_to_noise_ratio_is_returned():
    """``precise_pair(1e-5)``: on the rows the loss of y on x is 2 nats.
    The moments lose ten digits of the RSS by cancellation (y'y / RSS =
    1e10), and the terms of the RSS add up to 16, so the loss is known to
    eps T / (2 sigma^2) = 1.8e-5 nats and in doubt by REGIME_ROUNDING times
    that, 0.0178 nats: above LOSS_DOUBT and below a tenth of the loss. The
    fit returns the loss, 1.7e-7 nats from that on the rows, within the
    estimate itself."""
    dataset = precise_pair(1e-5)
    variance = dataset.noise_std[1] ** 2
    terms, rss = least_squares_terms(dataset.regimes[0].samples, 1, (0,))
    on_rows, estimate = 0.5 * rss / variance, 0.5 * EPS * terms / variance
    assert on_rows == pytest.approx(2.0, rel=1e-9)
    assert 0.01 < 1e3 * estimate < 0.1 * on_rows
    scorer = DagScorer(
        dataset, ScoreOptions(noise="known"), np.random.default_rng(0)
    )
    assert abs(scorer.local(1, (0,)).data - on_rows) < estimate


def test_known_noise_loss_is_resolved_to_a_tenth_of_itself_and_no_further():
    """``precise_pair(d)``: on the rows the loss is 2 nats, the RSS 4 d^2,
    and its terms add up to 16 + 4 d^2, so the loss is in doubt by
    REGIME_ROUNDING eps (4 / d^2 + 1) of itself, which is 0.1 share at
    d^2 = 4 eps / (1e-4 share - eps), and by 0.2 share nats, far above
    LOSS_DOUBT. The fit returns the loss at a share of 0.999 and raises at
    1.001."""
    for share in (0.999, 1.001):
        spread = np.sqrt(4 * EPS / (1e-4 * share - EPS))
        dataset = precise_pair(spread)
        rows = dataset.regimes[0].samples
        terms, rss = least_squares_terms(rows, 1, (0,))
        assert 1e3 * EPS * terms / rss == pytest.approx(0.1 * share, rel=1e-6)
        scorer = DagScorer(
            dataset, ScoreOptions(noise="known"), np.random.default_rng(0)
        )
        if share < 1:
            loss = scorer.local(1, (0,)).data
        else:
            loss, doubt = unresolved(
                lambda: scorer.local(1, (0,)), "y <- (x) in regimes (0,)", True
            )
            assert doubt == pytest.approx(0.1 * share * loss, rel=1e-3)
        # Within the estimate, eps T / (2 sigma^2) = 1e-4 share of the loss.
        assert loss == pytest.approx(0.5 * rss / spread**2, rel=1e-4)


def test_known_noise_loss_without_cancellation_is_returned_however_large():
    """x = 0, 1, 2 without parents and sigma_x = 1e-6: the RSS, 2, is the
    sum of its terms itself, and the loss of 1e12 nats is in doubt by
    REGIME_ROUNDING eps of itself, 0.22 nats, above LOSS_DOUBT, which no
    loss above 4.5e10 nats can meet. The fit returns it. At sigma_x =
    1e-160 the loss overflows, and an infinite loss is not resolved to a
    share of itself."""
    known = ScoreOptions(noise="known")
    scorer = DagScorer(
        exact_pair((0, 1, 2), 5.0, 1e-6), known, np.random.default_rng(0)
    )
    assert scorer.local(0, ()).data == pytest.approx(1e12, rel=1e-15)
    scorer = DagScorer(
        exact_pair((0, 1, 2), 5.0, 1e-160), known, np.random.default_rng(0)
    )
    with np.errstate(over="ignore"):
        loss, doubt = unresolved(
            lambda: scorer.local(0, ()), "x <- () in regimes (0,)"
        )
    assert loss == np.inf and np.isfinite(doubt)


def test_profile_and_regime_losses_have_no_relative_limit():
    """``precise_pair(1e-5, 1e6)``, scaled so that the profile loss is
    positive, in one regime and again in a second, unknown to the method.
    The RSS of y on x is 400 and its terms add up to 1.6e13, so it is
    resolved to a tenth: REGIME_ROUNDING eps T = 3.6. On the rows the
    profile loss is 2 ln 100 = 9.21 nats, in doubt by 0.0178 nats, and the
    loss with a noise variance per regime is twice that, in doubt by
    0.0355: each above LOSS_DOUBT and below a tenth of the loss, but only
    the known-noise loss has that second limit, so both fits raise. The
    known-noise loss of the same rows, 2 nats in doubt by 0.0178, is
    returned."""
    dataset = precise_pair(1e-5, 1e6, unknown=True)
    terms, rss = least_squares_terms(dataset.regimes[0].samples, 1, (0,))
    assert 1e3 * EPS * terms < 0.1 * rss
    for options, regimes in ((ScoreOptions(), (0,)), (REGIME_POOLED, (0, 1))):
        scorer = DagScorer(dataset, options, np.random.default_rng(0))
        loss, doubt = unresolved(
            lambda: scorer.local(1, (0,)), f"y <- (x) in regimes {regimes}"
        )
        assert loss == pytest.approx(len(regimes) * 2 * np.log(100), rel=1e-5)
        assert 0.01 < doubt < 0.1 * loss
    known = DagScorer(
        dataset, ScoreOptions(noise="known"), np.random.default_rng(0)
    )
    assert known.local(1, (0,)).data == pytest.approx(2.0, rel=1e-5)


def test_profile_loss_the_moments_cannot_resolve_fails_the_fit():
    """A thousand times the sign combinations of u, v and e: x1 = u,
    x2 = u + 2e-5 v and y = v + 0.01 e. The cosine matrix of x1 and x2 has
    an eigenvalue of 2e-10, above RANK_TOLERANCE, and y loads their
    difference, so the slopes are 5e4 and the terms of the RSS add up to
    1e11 times it. The loss the moments give is off on the rows by more
    than the price of an edge, ln(m) / 2, and REGIME_ROUNDING times the
    estimate of its rounding is 1e5 nats: the fit raises."""
    u, v, e = (
        np.tile(column, 1000)
        for column in np.array(list(product((-1.0, 1.0), repeat=3))).T
    )
    rows = np.column_stack([u, u + 2e-5 * v, v + 0.01 * e])
    dataset = Dataset(
        ("x1", "x2", "y"), (Regime(rows),), ~np.eye(3, dtype=bool)
    )
    scorer = DagScorer(dataset, ScoreOptions(), np.random.default_rng(0))
    loss, doubt = unresolved(
        lambda: scorer.local(2, (0, 1)), "y <- (x1, x2) in regimes (0,)"
    )
    size = len(rows)
    terms, rss = least_squares_terms(rows, 2, (0, 1))
    assert abs(loss - 0.5 * size * np.log(rss / size)) > 0.5 * np.log(size)
    # The doubt is that of the loss given, at the RSS behind it.
    computed = size * np.exp(2 * loss / size)
    assert doubt == pytest.approx(
        log_loss_doubt(terms, computed, size), rel=1e-3
    )


def test_dataset_and_options_of_a_scorer_are_read_only():
    """Scores are cached for one dataset and one set of options; another
    one assigned later would be served the old scores."""
    dataset, options = three_node_dataset(), ScoreOptions()
    scorer = DagScorer(dataset, options, np.random.default_rng(0))
    before = scorer.local(1, (0,)).data
    for name, value in (
        ("options", ScoreOptions(noise="known")),
        ("dataset", two_node_dataset()),
    ):
        with pytest.raises(AttributeError):
            setattr(scorer, name, value)
    assert scorer.options is options and scorer.dataset is dataset
    assert scorer.local(1, (0,)).data == before


def test_options_and_inputs_are_validated():
    for changes in (
        dict(noise="gaussian"),
        dict(data="all"),
        dict(distance="energy"),
        dict(aggregate="median"),
        dict(resampling="jackknife"),
        dict(stability_weight=-1.0),
        dict(resamples=1),
        dict(test_level=1.0),
    ):
        with pytest.raises(ValueError):
            ScoreOptions(**changes)
    dataset = three_node_dataset()
    no_sigma = Dataset(
        names=dataset.names,
        regimes=dataset.regimes,
        admissible=dataset.admissible,
    )
    with pytest.raises(ValueError, match="noise deviations"):
        DagScorer(
            no_sigma, ScoreOptions(noise="known"), np.random.default_rng(0)
        )
    scorer = DagScorer(dataset, ScoreOptions(), np.random.default_rng(0))
    with pytest.raises(ValueError, match="distinct"):
        scorer.local(1, (1, 0))


def test_parts_place_weights_and_instability_on_their_edges():
    dataset = mixed_dataset()
    scorer = DagScorer(dataset, STABLE, np.random.default_rng(4))
    mask = dataset.true_mask
    parts = scorer.parts(mask)
    space = dataset.space
    for edge, (parent, child) in enumerate(space.edges):
        if mask[edge]:
            local = scorer.local(child, space.parent_sets(mask)[child])
            position = local.parents.index(parent)
            assert parts.weights[edge] == local.weights[position]
            assert parts.instability[edge] == local.instability[position]
        else:
            assert parts.weights[edge] == parts.instability[edge] == 0.0
    np.testing.assert_array_equal(scorer.instability(mask), parts.instability)
    assert parts.weights[space.index[(0, 1)]] == pytest.approx(1.0, abs=0.15)
    plain = DagScorer(
        dataset, ScoreOptions(resamples=60), np.random.default_rng(4)
    )
    assert plain.parts(mask).instability is None
    assert plain.stability_count == 0
    np.testing.assert_array_equal(plain.instability(mask), parts.instability)


def test_distances_on_hand_made_samples():
    generator = np.random.default_rng(1)
    before = generator.normal(loc=[2.0, 0.0], scale=0.1, size=(200, 2))
    same = before[::-1]
    shifted = before + [1.0, 5.0]
    for name in ("wasserstein", "ks", "ks_test", "kl"):
        np.testing.assert_allclose(
            coefficient_distance(before, same, name), 0.0, atol=1e-12
        )
    # W1 of a shift is the shift; W1 to zero is the mean absolute value.
    share = 1.0 / np.abs(before[:, 0]).mean()
    np.testing.assert_allclose(
        coefficient_distance(before, shifted, "wasserstein"), [share, 1.0]
    )
    for name in ("ks", "ks_test"):
        np.testing.assert_array_equal(
            coefficient_distance(before, shifted, name), 1.0
        )
    kl = coefficient_distance(before, shifted, "kl")
    mean_gap = 1.0 / before[:, 0].std(ddof=1)
    assert kl[0] == pytest.approx(1 - np.exp(-0.5 * mean_gap**2), rel=1e-9)
    # Estimates around zero: the way to deletion is the mean absolute value
    # (about 0.8 here), not the absolute mean (about 0.02).
    centred = generator.normal(size=(400, 1))
    assert abs(centred.mean()) < 0.1
    np.testing.assert_allclose(
        coefficient_distance(centred, centred + 0.4, "wasserstein"),
        0.4 / np.abs(centred).mean(),
    )
    # Zero estimates everywhere: the edge cannot be told from a deleted one.
    zero = np.zeros((10, 1))
    assert coefficient_distance(zero, zero, "wasserstein")[0] == 1.0
    with pytest.raises(ValueError, match="does not vary"):
        coefficient_distance(zero, zero + 1, "kl")
    with pytest.raises(ValueError, match="Unknown"):
        coefficient_distance(before, same, "energy")


def test_priors_and_the_penalised_loss():
    space = EdgeSpace.from_admissible(~np.eye(3, dtype=bool))
    mask = (True, False, False, True, False, False)
    assert uniform_prior(mask) == 0.0
    assert SparsityPrior(0.7)(mask) == pytest.approx(1.4)
    probabilities = np.linspace(0.1, 0.6, 6)
    expected = -np.sum(
        np.where(mask, np.log(probabilities), np.log(1 - probabilities))
    )
    assert EdgeProbabilityPrior(probabilities)(mask) == pytest.approx(expected)
    acyclic = AcyclicityPrior(space, 3.0)
    assert acyclic(mask) == pytest.approx(0.0, abs=1e-12)
    two_cycle = space.mask(np.array([[0, 1, 0], [1, 0, 0], [0, 0, 0]], bool))
    assert acyclic(two_cycle) == pytest.approx(3.0 * (2 * np.cosh(1) - 2))
    loss = penalised(lambda m: 10.0, SparsityPrior(0.7), acyclic)
    assert loss(mask) == pytest.approx(11.4)
    with pytest.raises(ValueError, match="strictly"):
        EdgeProbabilityPrior([0.5, 1.0])
    with pytest.raises(ValueError):
        SparsityPrior(-1.0)


def test_effect_tests_find_descendants_of_the_intervened_node():
    weights = np.zeros((4, 4))
    weights[0, 1], weights[1, 2] = 1.2, 0.9
    scm = LinearSCM(weights, [1.0, 0.6, 0.6, 1.0])
    dataset = make_dataset(
        scm, np.random.default_rng(3), observational=2000, interventional=2000
    )
    table = effect_tests(dataset)
    assert np.all(np.isnan(np.diag(table.p_values)))
    for target, node in ((0, 1), (0, 2), (1, 2)):
        assert table.p_values[target, node] < 1e-6
    for target, node in ((1, 0), (2, 0), (2, 1), (3, 0), (0, 3), (3, 2)):
        assert table.p_values[target, node] > 1e-3
    assert table.significant[0, 2] and not table.significant[2, 0]
    shifted = make_dataset(
        scm,
        np.random.default_rng(3),
        kind=DO,
        alpha=0.0,
        do_value=3.0,
        targets=(1,),
    )
    do_table = effect_tests(shifted)
    assert do_table.significant[1, 2] and not do_table.significant[1, 0]
    assert not do_table.tested[0].any()


# noise="regime": shared coefficients and a noise variance per regime.


def regime_parts(dataset, node, parents, regimes, intercept=True):
    """Design and target of each regime, from the rows."""
    parts = []
    for index in regimes:
        rows = dataset.regimes[index].samples
        columns = [rows[:, list(parents)]]
        if intercept:
            columns.append(np.ones((len(rows), 1)))
        parts.append((np.hstack(columns), rows[:, node]))
    return parts


def regime_loss(coefficients, parts):
    """sum_r m_r/2 ln(RSS_r / m_r) and its gradient, from the rows."""
    value, gradient = 0.0, np.zeros_like(coefficients)
    for design, target in parts:
        residual = target - design @ coefficients
        rss = residual @ residual
        size = len(target)
        value += 0.5 * size * np.log(rss / size)
        gradient -= size / rss * design.T @ residual
    return value, gradient


def pooled_fit(parts):
    design = np.vstack([design for design, _ in parts])
    target = np.concatenate([target for _, target in parts])
    return np.linalg.lstsq(design, target, rcond=None)[0]


def direct_minimum(parts, rng, starts=5):
    """The lowest of BFGS minimisations from the unweighted pooled fit and
    from random points around it."""
    pooled = pooled_fit(parts)
    points = [pooled] + [
        pooled + rng.normal(scale=2.0, size=pooled.shape)
        for _ in range(starts - 1)
    ]
    found = [
        minimize(
            regime_loss,
            point,
            args=(parts,),
            jac=True,
            method="BFGS",
            options={"gtol": 1e-10, "maxiter": 10_000},
        )
        for point in points
    ]
    return min(found, key=lambda result: result.fun)


def heteroscedastic_dataset(
    seed, deviations=(0.5, 1.5, 3.0), sizes=(200, 80, 120)
):
    """c = 0.7 a - 1.2 b + 0.3 + e, with a noise deviation of c and a
    distribution of (a, b) per regime; the regimes after the first are
    unknown, so every score uses all of them."""
    generator = np.random.default_rng(seed)
    regimes = []
    for number, (deviation, size) in enumerate(zip(deviations, sizes)):
        inputs = generator.normal(loc=number, scale=1 + number, size=(size, 2))
        output = (
            inputs @ HETERO_WEIGHTS
            + 0.3
            + deviation * generator.standard_normal(size)
        )
        rows = np.column_stack([inputs, output])
        regimes.append(Regime(rows, (), UNKNOWN) if number else Regime(rows))
    return Dataset(
        names=("a", "b", "c"),
        regimes=tuple(regimes),
        admissible=~np.eye(3, dtype=bool),
    )


HETERO_WEIGHTS = np.array([0.7, -1.2])
SETS_OF_THREE = [(), (0,), (1,), (2,), (0, 1), (0, 2), (1, 2)]


def test_regime_score_with_one_regime_is_the_profile_score():
    dataset = three_node_dataset()
    single = Dataset(
        names=dataset.names,
        regimes=dataset.regimes[:1],
        admissible=dataset.admissible,
    )
    regime = DagScorer(single, REGIME_POOLED, np.random.default_rng(0))
    profile = DagScorer(single, ScoreOptions(), np.random.default_rng(0))
    size = single.regimes[0].size
    for node in range(3):
        assert regime.data_regimes(node) == (0,)
        for parents in SETS_OF_THREE:
            if node in parents:
                continue
            ours, theirs = (
                regime.local(node, parents),
                profile.local(node, parents),
            )
            assert ours.data == pytest.approx(theirs.data, rel=0, abs=1e-10)
            assert ours.complexity == theirs.complexity
            np.testing.assert_allclose(ours.weights, theirs.weights, rtol=1e-9)
            np.testing.assert_allclose(
                ours.variances, [np.exp(2 * theirs.data / size)], rtol=1e-9
            )
    assert profile.local(2, (0, 1)).variances is None


@pytest.mark.parametrize("seed", [0, 1, 2])
def test_regime_score_is_the_minimum_of_its_loss(seed):
    dataset = heteroscedastic_dataset(seed)
    scorer = DagScorer(dataset, REGIME_POOLED, np.random.default_rng(0))
    generator = np.random.default_rng(seed + 100)
    for parents in [(), (0,), (1,), (0, 1)]:
        score = scorer.local(2, parents)
        parts = regime_parts(dataset, 2, parents, scorer.data_regimes(2))
        best = direct_minimum(parts, generator)
        # The regimes differ enough for the pooled fit to be far from it.
        assert regime_loss(pooled_fit(parts), parts)[0] > best.fun + 0.5
        assert score.data == pytest.approx(best.fun, rel=0, abs=1e-7)
        np.testing.assert_allclose(
            score.weights, best.x[: len(parents)], rtol=1e-6, atol=1e-9
        )
        variances = [
            np.sum((target - design @ best.x) ** 2) / len(target)
            for design, target in parts
        ]
        np.testing.assert_allclose(score.variances, variances, rtol=1e-6)


def test_regime_fit_recovers_shared_coefficients_and_regime_variances():
    deviations, sizes = np.array([0.3, 1.0, 3.0]), (300, 100, 100)
    errors = {"regime": [], "pooled": []}
    for seed in range(40):
        dataset = heteroscedastic_dataset(seed, deviations, sizes)
        regime = DagScorer(dataset, REGIME_POOLED, np.random.default_rng(0))
        pooled = DagScorer(
            dataset, ScoreOptions(data="pooled"), np.random.default_rng(0)
        )
        fit = regime.local(2, (0, 1))
        errors["regime"].append(np.sum((fit.weights - HETERO_WEIGHTS) ** 2))
        errors["pooled"].append(
            np.sum((pooled.local(2, (0, 1)).weights - HETERO_WEIGHTS) ** 2)
        )
        # Five standard errors of the weighted fit with the true variances
        # and of a variance estimate on m_r rows.
        parts = regime_parts(dataset, 2, (0, 1), (0, 1, 2))
        information = sum(
            design.T @ design / deviation**2
            for (design, _), deviation in zip(parts, deviations)
        )
        error = np.sqrt(np.diag(np.linalg.inv(information)))[:2]
        assert np.all(np.abs(fit.weights - HETERO_WEIGHTS) < 5 * error)
        spread = deviations**2 * np.sqrt(2 / np.array(sizes))
        assert np.all(np.abs(fit.variances - deviations**2) < 5 * spread)
    assert np.mean(errors["regime"]) < 0.5 * np.mean(errors["pooled"])


def test_regime_variances_orient_an_edge_that_the_pooled_profile_cannot():
    """A -> B with added noise on A and on B, targets hidden."""
    scm = LinearSCM(np.array([[0, 1.2], [0, 0.0]]), [1.0, 0.8])
    forward, backward = (True, False), (False, True)
    right, gaps = 0, []
    for seed in range(100):
        dataset = hide_targets(
            make_dataset(
                scm,
                np.random.default_rng(seed),
                observational=300,
                interventional=100,
            )
        )
        regime = DagScorer(dataset, REGIME_POOLED, np.random.default_rng(0))
        right += regime.loss(forward) < regime.loss(backward)
        profile = DagScorer(
            dataset, ScoreOptions(data="pooled"), np.random.default_rng(0)
        )
        ahead, behind = profile.loss(forward), profile.loss(backward)
        gaps.append(abs(ahead - behind) / max(1.0, abs(ahead)))
    assert right >= 95
    # With one variance both directions fit the pooled covariance exactly,
    # so they tie up to rounding.
    assert max(gaps) < 1e-9


def test_regime_fit_keeps_noise_regimes_of_the_node_and_drops_its_do():
    # Regimes: 0 observational, 1 noise on a, 2 random do on b, 3 constant
    # do on c.
    dataset = mixed_dataset()
    scorer = DagScorer(dataset, REGIME_POOLED, np.random.default_rng(0))
    profile = DagScorer(
        dataset, ScoreOptions(data="pooled"), np.random.default_rng(0)
    )
    assert [scorer.data_regimes(node) for node in range(3)] == [
        (0, 1, 2, 3),
        (0, 1, 3),
        (0, 1, 2),
    ]
    assert [profile.data_regimes(node) for node in range(3)] == [
        (0, 2, 3),
        (0, 1, 3),
        (0, 1, 2),
    ]
    generator = np.random.default_rng(7)
    # Node b on c also checks a regime in which a parent is constant.
    for node, parents in [
        (0, ()),
        (0, (1, 2)),
        (1, (2,)),
        (1, (0, 2)),
        (2, (1,)),
    ]:
        regimes = scorer.data_regimes(node)
        score = scorer.local(node, parents)
        best = direct_minimum(
            regime_parts(dataset, node, parents, regimes), generator
        )
        assert score.data == pytest.approx(best.fun, rel=0, abs=1e-7)
        size = sum(dataset.regimes[index].size for index in regimes)
        assert score.complexity == pytest.approx(
            0.5 * np.log(size) * len(parents)
        )
        assert score.variances.shape == (len(regimes),)
    # A do regime that holds both parents of c constant still enters the
    # fit of c: within it the parents are collinear, with the intercept
    # or, without it, with each other.
    first = generator.normal(size=(100, 3))
    held = np.column_stack(
        [np.full(100, 2.0), np.full(100, 3.0), generator.normal(size=100)]
    )
    dataset = Dataset(
        ("a", "b", "c"),
        (Regime(first), Regime(held, (0, 1), DO)),
        ~np.eye(3, dtype=bool),
    )
    for center in (True, False):
        options = replace(REGIME_POOLED, center=center)
        score = DagScorer(dataset, options, np.random.default_rng(0)).local(
            2, (0, 1)
        )
        parts = regime_parts(dataset, 2, (0, 1), (0, 1), intercept=center)
        assert score.data == pytest.approx(
            direct_minimum(parts, generator).fun, rel=0, abs=1e-7
        )


def test_regime_score_refuses_one_regime_and_exact_relations_in_a_regime():
    with pytest.raises(ValueError, match="data='pooled'"):
        ScoreOptions(noise=REGIME)
    generator = np.random.default_rng(0)
    first = generator.normal(size=(200, 2))
    first = np.column_stack([first, first[:, 0] + generator.normal(size=200)])
    second = generator.normal(size=(60, 2))
    # c = -3 a exactly in the second regime, far from c = a in the first:
    # the alternation alone would settle near c = a.
    exact = np.column_stack([second, -3.0 * second[:, 0]])
    constant = np.column_stack([second, np.full(60, 2.0)])
    names, admissible = ("a", "b", "c"), ~np.eye(3, dtype=bool)
    scorer = DagScorer(
        Dataset(
            names, (Regime(first), Regime(exact, (), UNKNOWN)), admissible
        ),
        REGIME_POOLED,
        np.random.default_rng(0),
    )
    for parents in [(0,), (0, 1)]:
        with pytest.raises(
            ValueError, match="exact linear relation in regime 1"
        ):
            scorer.local(2, parents)
    assert np.isfinite(scorer.local(2, (1,)).total)
    held = DagScorer(
        Dataset(
            names, (Regime(first), Regime(constant, (), UNKNOWN)), admissible
        ),
        REGIME_POOLED,
        np.random.default_rng(0),
    )
    with pytest.raises(ValueError, match="exact linear relation in regime 1"):
        held.local(2, ())
    assert np.isfinite(held.local(0, (2,)).total)


def test_regime_loss_is_the_sum_of_local_scores_and_reproducible():
    dataset = three_node_dataset()
    options = replace(REGIME_POOLED, stability_weight=1.0, resamples=60)
    first = DagScorer(dataset, options, np.random.default_rng(0))
    second = DagScorer(dataset, options, np.random.default_rng(0))
    dags = all_dags(dataset.space)
    losses = [first.loss(mask) for mask in dags]
    # The second scorer meets the parent sets in the other order.
    assert [second.loss(mask) for mask in dags[::-1]][::-1] == losses
    for mask, value in zip(dags, losses):
        parents = dataset.space.parent_sets(mask)
        expected = sum(
            first.local(node, nodes).total
            for node, nodes in enumerate(parents)
        )
        assert value == pytest.approx(expected, rel=1e-14)
    # The stability term is the one of the profile score, at this price.
    profile = DagScorer(
        dataset, replace(options, noise="profile"), np.random.default_rng(0)
    )
    for node, parents in [(0, (1,)), (1, (0, 2)), (2, (0, 1))]:
        ours, theirs = first.local(node, parents), profile.local(node, parents)
        np.testing.assert_array_equal(ours.instability, theirs.instability)
        size = sum(dataset.regimes[k].size for k in first.data_regimes(node))
        assert ours.stability == pytest.approx(
            0.5 * np.log(size) * ours.instability.sum()
        )


def test_regime_alternation_never_raises_the_loss_and_its_cap_raises(
    monkeypatch,
):
    # c = a + e in regime 0 and c = -a + e in a hidden regime: the shared
    # slope is a compromise, which the alternation reaches in tens of steps.
    generator = np.random.default_rng(0)
    first, second = generator.normal(size=300), generator.normal(size=300)
    regimes = (
        Regime(np.column_stack([first, first + generator.normal(size=300)])),
        Regime(
            np.column_stack([second, -second + generator.normal(size=300)]),
            (),
            UNKNOWN,
        ),
    )
    dataset = Dataset(("a", "c"), regimes, ~np.eye(2, dtype=bool))
    scorer = DagScorer(dataset, REGIME_POOLED, np.random.default_rng(0))
    steps = scoring._alternation(
        np.stack(scorer._full), np.array([300.0, 300.0]), 1, [0, 2], "c <- a"
    )
    losses = np.array([next(steps)[2] for _ in range(400)])
    changes = np.diff(losses)
    # The pooled start stops at the first step that lowers the loss by at
    # most REGIME_TOLERANCE times m / 2.
    needed = 1 + np.flatnonzero(-changes <= scoring.REGIME_TOLERANCE * 300)[0]
    assert needed > 20
    assert np.all(changes <= 1e-12 * np.abs(losses[1:]))
    assert np.all(changes[: needed // 2] < -1e-9)
    # The steps of a fit are those of all its starts.
    assert scorer._fit(1, (0,)).steps > needed
    monkeypatch.setattr(scoring, "REGIME_STEPS", needed - 1)
    fresh = DagScorer(dataset, REGIME_POOLED, np.random.default_rng(0))
    with pytest.raises(
        RuntimeError, match=r"in regimes \(0, 1\): the alternation did not"
    ):
        fresh.local(1, (0,))


def pooled_start_fit(stack, sizes, node, columns):
    """The fit as it was made before it had other starts, operation for
    operation: coefficients, variances, loss, steps and whether the last
    step raised the loss by rounding; ValueError("exact linear relation")
    or ValueError("collinear") where it refused the data."""

    def solve(moments):
        if not columns:
            return np.zeros(0)
        gram = moments[columns][:, columns]
        cross = moments[columns, node]
        scale = np.sqrt(np.diagonal(gram))
        cosines = gram / (scale[:, None] * scale[None, :])
        if np.linalg.eigvalsh(cosines)[0] < scoring.RANK_TOLERANCE:
            raise ValueError("collinear")
        return (
            np.linalg.solve(cosines[None], (cross / scale)[None, :, None])[
                0, :, 0
            ]
            / scale
        )

    for moments in stack:
        rss = moments[node, node]
        if columns:
            gram = moments[np.ix_(columns, columns)]
            scale = np.sqrt(np.diagonal(gram))
            scale = np.where(scale > 0, scale, 1.0)
            cross = moments[columns, node] / scale
            cosines = gram / np.outer(scale, scale)
            rss = rss - cross @ np.linalg.lstsq(cosines, cross, rcond=None)[0]
        if rss <= scoring.RESIDUAL_TOLERANCE * moments[node, node]:
            raise ValueError("exact linear relation")
    total = stack[:, node, node]
    cross = stack[:, columns, node]
    gram = stack[:, columns][:, :, columns]
    coefficients = solve(stack.sum(axis=0))
    loss, steps = None, 0
    while True:
        rss = (
            total
            - 2 * cross @ coefficients
            + np.einsum("i,rij,j->r", coefficients, gram, coefficients)
        )
        new = 0.5 * np.sum(sizes * np.log(rss / sizes))
        if loss is not None:
            steps += 1
            if loss - new <= scoring.REGIME_TOLERANCE * 0.5 * sizes.sum():
                return coefficients, rss / sizes, new, steps, new > loss
        loss = new
        coefficients = solve(np.tensordot(sizes / rss, stack, axes=1))


def weighted_rows(parts, weights):
    """Least squares on the rows of all regimes, regime r weighted by
    ``weights[r]``."""
    design = np.vstack([np.sqrt(w) * d for (d, _), w in zip(parts, weights)])
    target = np.concatenate(
        [np.sqrt(w) * t for (_, t), w in zip(parts, weights)]
    )
    return np.linalg.lstsq(design, target, rcond=None)[0]


def row_descent(parts, coefficients):
    """The alternation on the rows from ``coefficients``, independent of the
    moments, until a step lowers the loss by at most 1e-14 m: its loss."""
    size = sum(len(target) for _, target in parts)
    loss = regime_loss(coefficients, parts)[0]
    for _ in range(20_000):
        variances = [
            np.sum((target - design @ coefficients) ** 2) / len(target)
            for design, target in parts
        ]
        coefficients = weighted_rows(parts, 1 / np.array(variances))
        new = regime_loss(coefficients, parts)[0]
        if loss - new <= 1e-14 * size:
            return new
        loss = new
    raise AssertionError("The reference alternation did not settle")


def mirrored_dataset(slope):
    """x and e run over {-1, 1}: y = slope x + e in four rows and
    y = -slope x + e in four more, a regime unknown to the method."""
    x, e = np.array([-1.0, -1.0, 1.0, 1.0]), np.array([-1.0, 1.0, -1.0, 1.0])
    regimes = (
        Regime(np.column_stack([x, slope * x + e])),
        Regime(np.column_stack([x, -slope * x + e]), (), UNKNOWN),
    )
    return Dataset(("x", "y"), regimes, ~np.eye(2, dtype=bool))


def mirrored_descent(slope):
    """The alternation from w = slope on ``mirrored_dataset``: its weighted
    least squares is w -> 2 s^2 w / (1 + s^2 + w^2) and its loss
    2 ln(1 + (s - w)^2) + 2 ln(1 + (s + w)^2). The steps and the slope at
    which it stops."""

    def loss(w):
        return 2 * np.log(1 + (slope - w) ** 2) + 2 * np.log(
            1 + (slope + w) ** 2
        )

    w, steps = slope, 0
    while True:
        new = 2 * slope**2 * w / (1 + slope**2 + w**2)
        steps += 1
        if loss(w) - loss(new) <= scoring.REGIME_TOLERANCE * 4:
            return steps, new
        w = new


# 4.0 puts the minima far from the pooled fit; 1.01 puts the pooled loss
# 2.03 times the bound of the certificate above the lower bound, near the
# factor 2 below which no rival was found on two regimes.
@pytest.mark.parametrize("slope", [4.0, 1.01])
def test_regime_fit_takes_the_lowest_stationary_point_of_its_starts(slope):
    scorer = DagScorer(
        mirrored_dataset(slope), REGIME_POOLED, np.random.default_rng(0)
    )
    # The pooled fit w = 0 is stationary and sits between the minima at
    # w = +-sqrt(s^2 - 1); the lower bound, both regimes at their own fit,
    # is 0.
    pooled, lowest = 4 * np.log(1 + slope**2), 4 * np.log(2 * slope)
    assert pooled > 2 * np.log(2)
    assert scorer.local(1, ()).data == pytest.approx(pooled, rel=1e-12)
    score = scorer.local(1, (0,))
    assert score.data == pytest.approx(lowest, rel=0, abs=1e-9)
    # Near s = 1 the minima are shallow, and the alternation stops short
    # of sqrt(s^2 - 1) by 3e-4 of it: where the scalar map stops.
    steps, weight = mirrored_descent(slope)
    assert weight == pytest.approx(np.sqrt(slope**2 - 1), rel=1e-3)
    np.testing.assert_allclose(score.weights, [weight], rtol=1e-9)
    np.testing.assert_allclose(
        score.variances,
        [(slope - weight) ** 2 + 1, (slope + weight) ** 2 + 1],
        rtol=1e-9,
    )
    # The edge costs ln(8) / 2: at s = 4 it wins where the pooled start
    # alone lost it, at s = 1.01 it gains less than its price.
    edge = scorer.loss((True, False)) < scorer.loss((False, False))
    assert edge == (lowest + 0.5 * np.log(8) < pooled) == (slope > 2)
    fit = scorer._fit(1, (0,))
    # Of the two mirror-image minima the first start, the fit on regime 0
    # alone, is kept; the pooled start settles in one step.
    assert (fit.start, fit.certified, fit.dropped) == (1, False, ())
    assert fit.steps == 1 + 2 * steps
    # The fits without x are at the lower bound.
    assert (scorer.rival_count, scorer.certified_count) == (1, 2)
    scorer.local(1, (0,))
    assert scorer.rival_count == 1
    for name in ("rival_count", "certified_count", "dropped_count"):
        with pytest.raises(AttributeError):
            setattr(scorer, name, 0)


def shifted_dataset(seed):
    """a -> b -> c; every regime after the first shifts the mean of one
    node and scales its noise, and is unknown to the method."""
    generator = np.random.default_rng(seed)
    weights = np.zeros((3, 3))
    weights[0, 1] = generator.choice([-1, 1]) * generator.uniform(0.5, 1.5)
    weights[1, 2] = generator.choice([-1, 1]) * generator.uniform(0.5, 1.5)
    noise = generator.uniform(0.5, 1.5, size=3)
    regimes = [Regime(sample(LinearSCM(weights, noise), 150, generator))]
    for _ in range(int(generator.integers(2, 4))):
        node = int(generator.integers(3))
        intercepts = np.zeros(3)
        intercepts[node] = generator.choice([-1, 1]) * generator.uniform(1, 3)
        scaled = noise.copy()
        scaled[node] *= np.exp(generator.uniform(np.log(0.05), 0.0))
        scm = LinearSCM(weights, scaled, intercepts=intercepts)
        rows = sample(scm, int(generator.integers(30, 90)), generator)
        regimes.append(Regime(rows, (), UNKNOWN))
    return Dataset(("a", "b", "c"), tuple(regimes), ~np.eye(3, dtype=bool))


def test_regime_fit_is_the_lowest_of_random_starts_and_certificates_hold():
    expected = {"rivals": 0, "certified": 0}
    found = {"rivals": 0, "certified": 0}
    fits = 0
    # Seed 91 holds the one fit of its first 400 in which a second rival
    # replaces a first one.
    for seed in [*range(20), 91]:
        dataset = shifted_dataset(seed)
        scorer = DagScorer(dataset, REGIME_POOLED, np.random.default_rng(0))
        generator = np.random.default_rng(seed + 50)
        for node, parents in [
            (node, parents)
            for node in range(3)
            for parents in SETS_OF_THREE
            if node not in parents
        ]:
            regimes = scorer.data_regimes(node)
            parts = regime_parts(dataset, node, parents, regimes)
            sizes = np.array([len(target) for _, target in parts], float)
            half = sizes.sum() / 2
            pooled = row_descent(parts, pooled_fit(parts))
            best = min(
                row_descent(
                    parts,
                    weighted_rows(
                        parts, np.exp(3 * generator.normal(size=len(parts)))
                    ),
                )
                for _ in range(30)
            )
            score = scorer.local(node, parents)
            fits += 1
            assert score.data <= best + 1e-9 * half
            # The variances belong to the weights: they reproduce the loss,
            # and the fit weighted by them returns the weights up to the
            # last move of a stopped alternation.
            assert 0.5 * sizes @ np.log(score.variances) == pytest.approx(
                score.data, rel=0, abs=1e-9 * half
            )
            np.testing.assert_allclose(
                weighted_rows(parts, 1 / score.variances)[: len(parents)],
                score.weights,
                rtol=1e-4,
                atol=1e-7,
            )
            # A rival lies at least 0.9 nats below the pooled start here.
            assert best > pooled - 1e-9 * half or best < pooled - 0.5
            expected["rivals"] += best < pooled - 0.5
            least = [
                np.sum((t - d @ np.linalg.lstsq(d, t, rcond=None)[0]) ** 2)
                for d, t in parts
            ]
            gap = pooled - 0.5 * sizes @ np.log(least / sizes)
            ratio = gap / (0.5 * sizes.min() * np.log(2))
            # No ratio is within rounding of the bound.
            assert abs(ratio - 1) > 1e-3
            if ratio <= 1:
                expected["certified"] += 1
                assert best >= score.data - 1e-9 * half
        found["rivals"] += scorer.rival_count
        found["certified"] += scorer.certified_count
    assert found == expected
    assert expected["rivals"] >= 15
    assert 25 <= expected["certified"] <= fits - 25


def test_regime_fit_without_a_rival_is_the_pooled_start_bit_for_bit(
    monkeypatch,
):
    reached = []
    original = scoring._rivals

    def recorded(*arguments):
        ends, dropped, made = original(*arguments)
        reached.append(min(end[2] for end in ends.values()))
        return ends, dropped, made

    monkeypatch.setattr(scoring, "_rivals", recorded)
    precise = []
    for seed in (0, 2):
        generator = np.random.default_rng(seed)
        weights = np.zeros((4, 4))
        weights[0, 1], weights[1, 2], weights[0, 3], weights[2, 3] = (
            1.3,
            -0.7,
            0.9,
            1.1,
        )
        noise = np.exp(generator.uniform(np.log(1e-5), np.log(1e-2), size=4))
        means = generator.uniform(-50, 50, size=4)
        scm = LinearSCM(weights, noise, intercepts=means)
        regimes = [Regime(sample(scm, 200, generator))]
        for _ in range(3):
            scaled = noise * np.exp(generator.uniform(-1, 1, size=4))
            scm = LinearSCM(weights, scaled, intercepts=means)
            regimes.append(Regime(sample(scm, 80, generator), (), UNKNOWN))
        precise.append(
            Dataset(tuple("abcd"), tuple(regimes), ~np.eye(4, dtype=bool))
        )
    cases = [(heteroscedastic_dataset(seed), True) for seed in range(3)]
    cases += [(mixed_dataset(), True), (three_node_dataset(), True)]
    cases += [(dataset, center) for dataset in precise for center in (1, 0)]
    fits = rises = refused = doubted = 0
    kept = []
    for dataset, center in cases:
        options = replace(REGIME_POOLED, center=bool(center))
        scorer = DagScorer(dataset, options, np.random.default_rng(0))
        count = dataset.node_count
        for node in range(count):
            others = [k for k in range(count) if k != node]
            for parents in [
                tuple(int(k) for k in np.flatnonzero(chosen))
                for chosen in np.ndindex(*(2,) * len(others))
            ]:
                parents = tuple(others[k] for k in parents)
                regimes = scorer.data_regimes(node)
                stack = np.stack([scorer._full[k] for k in regimes])
                sizes = np.array(
                    [dataset.regimes[k].size for k in regimes], float
                )
                columns = scorer._columns(parents)
                try:
                    coefficients, variances, loss, _, rose = pooled_start_fit(
                        stack, sizes, node, columns
                    )
                except ValueError as refusal:
                    # Without centring the precise data hold collinear
                    # parents and exact relations, refused as before.
                    with pytest.raises(ValueError, match=str(refusal)):
                        scorer._fit(node, parents)
                    refused += 1
                    continue
                order = [node, *columns]
                vector = np.concatenate([[1.0], np.abs(coefficients)])
                terms = np.einsum(
                    "i,rij,j->r",
                    vector,
                    np.abs(stack[:, order][:, :, order]),
                    vector,
                )
                doubt = log_loss_doubt(terms, variances * sizes, sizes)
                del reached[:]
                if doubt > scoring.LOSS_DOUBT:
                    # The pooled start is kept, and its loss refused.
                    value, reported = unresolved(
                        lambda: scorer._fit(node, parents),
                        scorer._describe(node, parents, regimes),
                    )
                    assert value == pytest.approx(loss, rel=0, abs=1e-6)
                    assert reported == pytest.approx(doubt, rel=1e-3)
                    doubted += 1
                else:
                    fit = scorer._fit(node, parents)
                    assert fit.start == 0
                    assert fit.data == loss
                    assert np.array_equal(
                        fit.weights, coefficients[: len(parents)]
                    )
                    assert np.array_equal(fit.variances, variances)
                    fits += 1
                    rises += rose
                if reached and reached[0] < loss:
                    kept.append(loss - reached[0])
    # 188 parent sets, of which the code before refused 16; on the precise
    # data without centring, means of up to 50 against noise from 1e-5 to
    # 1e-2, the moments cannot resolve the loss of 34 more.
    assert (fits, refused, doubted) == (138, 16, 34)
    # Pooled starts that end on a rise by rounding, and rivals below the
    # pooled start by less than the margin, are both met; on the precise
    # data without centring some rivals fall below REGIME_MARGIN.
    assert rises > 0
    assert len(kept) > 0
    assert max(kept) > scoring.REGIME_MARGIN


def held_dataset(offset, level, deviation):
    """y = x + e in regime 0; a do holds x at its mean in regime 0 plus
    ``offset`` in regime 1, where y = ``level`` + ``deviation`` e. Within
    regime 1 the slope and the intercept are collinear."""
    generator = np.random.default_rng(5)
    x = generator.normal(size=200)
    first = np.column_stack([x, x + generator.normal(size=200)])
    held = np.column_stack(
        [
            np.full(60, x.mean() + offset),
            level + deviation * generator.normal(size=60),
        ]
    )
    return Dataset(
        ("x", "y"),
        (Regime(first), Regime(held, (0,), DO)),
        ~np.eye(2, dtype=bool),
    )


def held_start(dataset):
    """The minimum-norm least squares of regime 1 alone in the cosine form
    of the moments centred on regime 0: the shift mu of y is split evenly
    between the slope column, constant at the shift c of x, and the
    intercept column, so w = (mu / (2 c), mu / 2). Returned centred, and
    on the rows, where the intercept takes the means of regime 0."""
    first, held = (regime.samples for regime in dataset.regimes)
    means = first.mean(axis=0)
    shift = held.mean(axis=0) - means
    slope, intercept = shift[1] / (2 * shift[0]), shift[1] / 2
    rows = [slope, intercept + means[1] - slope * means[0]]
    return np.array([slope, intercept]), np.array(rows)


def test_regime_fit_starts_from_a_regime_whose_parent_a_do_holds():
    dataset = held_dataset(offset=1.0, level=4.0, deviation=1e-2)
    scorer = DagScorer(dataset, REGIME_POOLED, np.random.default_rng(0))
    coefficients, least, determined = scoring._least_squares(
        np.stack(scorer._full), 1, [0, 2]
    )
    centred, start = held_start(dataset)
    np.testing.assert_allclose(coefficients[1], centred, rtol=1e-9)
    assert determined.tolist() == [True, False]
    parts = regime_parts(dataset, 1, (0,), (0, 1))
    residual = parts[1][1] - parts[1][0] @ start
    assert least[1] == pytest.approx(residual @ residual, rel=1e-6)
    fit = scorer._fit(1, (0,))
    assert (fit.start, fit.dropped) == (2, ())
    assert fit.data == pytest.approx(
        row_descent(parts, start), rel=0, abs=1e-9 * 130
    )
    assert fit.data < row_descent(parts, pooled_fit(parts)) - 100


def test_regime_fit_drops_a_broken_start_only_above_its_result(monkeypatch):
    # x held 0.01 from its mean: the start of regime 1 puts the slope at
    # about 250, its loss is high, and with a noise of 1e-5 its first
    # weighted solve is singular.
    dataset = held_dataset(offset=0.01, level=5.0, deviation=1e-5)
    parts = regime_parts(dataset, 1, (0,), (0, 1))
    scorer = DagScorer(dataset, REGIME_POOLED, np.random.default_rng(0))
    fit = scorer._fit(1, (0,))
    assert (fit.start, fit.dropped, scorer.dropped_count) == (0, (2,), 1)
    sizes = np.array([200.0, 60.0])
    pooled = pooled_start_fit(np.stack(scorer._full), sizes, 1, [0, 2])
    assert fit.data == pooled[2]
    assert regime_loss(held_start(dataset)[1], parts)[0] > fit.data + 100
    # The breakdown comes after the start was evaluated, so it drops the
    # start also when its regime determines the coefficients.
    original = scoring._least_squares

    def determined(*arguments):
        coefficients, least, flags = original(*arguments)
        return coefficients, least, np.ones_like(flags)

    monkeypatch.setattr(scoring, "_least_squares", determined)
    fresh = DagScorer(dataset, REGIME_POOLED, np.random.default_rng(0))
    again = fresh._fit(1, (0,))
    assert (again.start, again.dropped, again.data) == (0, (2,), pooled[2])
    monkeypatch.undo()
    # x held 1 from its mean: the start of regime 1 is already 570 nats
    # below the pooled fit when its weighted solve breaks down, so
    # dropping it would hide a lower point.
    dataset = held_dataset(offset=1.0, level=4.0, deviation=1e-5)
    parts = regime_parts(dataset, 1, (0,), (0, 1))
    scorer = DagScorer(dataset, REGIME_POOLED, np.random.default_rng(0))
    pooled = pooled_start_fit(np.stack(scorer._full), sizes, 1, [0, 2])[2]
    reached = regime_loss(held_start(dataset)[1], parts)[0]
    assert reached < pooled - 500
    with pytest.raises(ValueError, match="collinear") as caught:
        scorer.local(1, (0,))
    (note,) = caught.value.__notes__
    numbers = re.fullmatch(
        r"Before it the start had reached a loss of (\S+) nats, below the "
        r"(\S+) of the fit\.",
        note,
    )
    # The RSS of regime 1 is 6e-12 of its sum of squares there, so the
    # moments keep about four of its digits.
    assert float(numbers[1]) == pytest.approx(reached, rel=1e-4)
    assert float(numbers[2]) == pytest.approx(pooled, rel=1e-5)


def test_a_rise_of_the_regime_loss_beyond_rounding_raises(monkeypatch):
    dataset = heteroscedastic_dataset(0)
    original, calls = scoring._solve, []

    def pushed(*arguments):
        coefficients, rss = original(*arguments)
        calls.append(None)
        # The first weighted step lands far from its minimiser.
        if len(calls) == 2:
            coefficients = coefficients + 1.0
        return coefficients, rss

    monkeypatch.setattr(scoring, "_solve", pushed)
    scorer = DagScorer(dataset, REGIME_POOLED, np.random.default_rng(0))
    with pytest.raises(
        RuntimeError, match=r"\(0, 1, 2\): step 1 of the alternation raised"
    ):
        scorer.local(2, (0, 1))
    monkeypatch.undo()
    # On these data only a regime start ends on a rise, by rounding: it
    # passes, and with no allowance for rounding it is a fault.
    dataset = shifted_dataset(5)
    assert np.isfinite(
        DagScorer(dataset, REGIME_POOLED, np.random.default_rng(0))
        .local(0, ())
        .data
    )
    monkeypatch.setattr(scoring, "REGIME_ROUNDING", 0.0)
    scorer = DagScorer(dataset, REGIME_POOLED, np.random.default_rng(0))
    with pytest.raises(RuntimeError, match="started from regime .* raised"):
        scorer.local(0, ())


def test_certificate_condition_on_hand_computed_numbers():
    # Least losses 5 ln 2 and 20 ln(1/2): the lower bound is -15 ln 2, and
    # the bound of the smaller regime 5 ln 2, so the condition is
    # loss <= -10 ln 2. The larger regime would allow 20 ln 2.
    lower, bound = -15 * np.log(2), 5 * np.log(2)
    for sizes, least in [
        ([10.0, 40.0], [20.0, 20.0]),
        ([40.0, 10.0], [20.0, 20.0]),
    ]:
        sizes, least = np.array(sizes), np.array(least)
        assert 0.5 * sizes @ np.log(least / sizes) == pytest.approx(lower)
        for loss, certified in [
            (lower + bound - 1e-9, True),
            (lower + bound + 1e-9, False),
            (lower + 4 * bound, False),
        ]:
            assert scoring._certified(loss, least, sizes, 0.0) is certified
        # A condition met by less than the allowance for rounding is not met.
        assert not scoring._certified(
            lower + bound - 1e-9, least, sizes, 1e-11
        )
        assert scoring._certified(lower + bound - 1e-9, least, sizes, 1e-13)


SIGNS_OF_TWO = np.array(list(product((-1.0, 1.0), repeat=2))).T
SIGNS_OF_THREE = np.array(list(product((-1.0, 1.0), repeat=3))).T


def test_regime_fit_with_an_undetermined_regime_is_never_certified():
    """Regime 0 holds ten copies of the rows (x1, x2, y) = (u, u + 1e-8 v,
    v + 0.01 e) over the sign combinations of u, v and e; regime 1 the rows
    (u, u + v, e). The cosine matrix of regime 0 has an eigenvalue of
    5e-17, so its solve drops x2 - x1, which carries y: its RSS, 80.008,
    is not the smallest one, 0.008, and the sum of the least losses is no
    lower bound. The condition holds on it, yet the slopes (-1e8, 1e8)
    give -221.05 nats on the rows, far below the pooled start."""
    u, v, e = np.array(list(product((-1.0, 1.0), repeat=3))).T
    first = np.tile(np.column_stack([u, u + 1e-8 * v, v + 0.01 * e]), (10, 1))
    dataset = Dataset(
        ("x1", "x2", "y"),
        (Regime(first), Regime(np.column_stack([u, u + v, e]), (), UNKNOWN)),
        ~np.eye(3, dtype=bool),
    )
    scorer = DagScorer(dataset, REGIME_POOLED, np.random.default_rng(0))
    stack, sizes = np.stack(scorer._full), np.array([80.0, 8.0])
    _, least, determined = scoring._least_squares(stack, 2, [0, 1, 3])
    parts = regime_parts(dataset, 2, (0, 1), (0, 1))
    smallest = [
        np.sum((t - d @ np.linalg.lstsq(d, t, rcond=None)[0]) ** 2)
        for d, t in parts
    ]
    np.testing.assert_allclose(smallest, [0.008, 8.0], rtol=1e-6)
    assert determined.tolist() == [False, True]
    assert least[0] == pytest.approx(80.008, rel=1e-9)
    fit = scorer._fit(2, (0, 1))
    assert scoring._certified(fit.data, least, sizes, 0.0)
    assert not fit.certified and scorer.certified_count == 0
    pooled = pooled_start_fit(stack, sizes, 2, [0, 1, 3])
    assert (fit.start, fit.data) == (0, pooled[2])
    assert fit.steps > pooled[3]
    assert regime_loss(np.array([-1e8, 1e8, 0.0]), parts)[0] < fit.data - 200
    # A do that holds x at 1 keeps y = x + e there, with a noise of 0.5:
    # here the solve of that regime drops a direction without data, and the
    # pooled start is the minimum on the rows, but the moments cannot tell
    # the two cases apart, so the rivals run and leave the result as it is.
    generator = np.random.default_rng(5)
    x = generator.normal(size=200)
    held = np.column_stack([np.ones(60), 1 + 0.5 * generator.normal(size=60)])
    dataset = Dataset(
        ("x", "y"),
        (
            Regime(np.column_stack([x, x + generator.normal(size=200)])),
            Regime(held, (0,), DO),
        ),
        ~np.eye(2, dtype=bool),
    )
    scorer = DagScorer(dataset, REGIME_POOLED, np.random.default_rng(0))
    stack, sizes = np.stack(scorer._full), np.array([200.0, 60.0])
    _, least, determined = scoring._least_squares(stack, 1, [0, 2])
    assert determined.tolist() == [True, False]
    coefficients, variances, loss, steps, _ = pooled_start_fit(
        stack, sizes, 1, [0, 2]
    )
    assert scoring._certified(loss, least, sizes, 0.0)
    fit = scorer._fit(1, (0,))
    assert (fit.start, fit.certified, fit.data) == (0, False, loss)
    assert np.array_equal(fit.variances, variances)
    assert fit.steps > steps
    parts = regime_parts(dataset, 1, (0,), (0, 1))
    assert fit.data == pytest.approx(
        direct_minimum(parts, generator).fun, rel=0, abs=1e-7
    )


def test_regime_fit_whose_lower_bound_is_not_resolved_is_never_certified():
    """Twenty times the sign combinations of u, v and e in each regime:
    (x1, x2, y) = (u, v, u + v + e) in regime 0 and (u, u + 1.5e-5 v,
    2u + 0.4 v + e) in regime 1. Both regimes determine the coefficients.
    The shared ones end near (1, 1), where the loss is resolved, but the
    fit of regime 1 alone needs slopes of 2.7e4 on its nearly collinear
    parents, which leaves the lower bound of the certificate in doubt by
    0.05 nats. The condition of the certificate holds even with that doubt
    counted, yet it is not asked: the other starts run, and the fit is the
    minimum on the rows."""
    u, v, e = (np.tile(column, 20) for column in SIGNS_OF_THREE)
    dataset = Dataset(
        ("x1", "x2", "y"),
        (
            Regime(np.column_stack([u, v, u + v + e])),
            Regime(
                np.column_stack([u, u + 1.5e-5 * v, 2 * u + 0.4 * v + e]),
                (),
                UNKNOWN,
            ),
        ),
        ~np.eye(3, dtype=bool),
    )
    scorer = DagScorer(dataset, REGIME_POOLED, np.random.default_rng(0))
    stack, sizes = np.stack(scorer._full), np.array([160.0, 160.0])
    assert scoring._least_squares(stack, 2, [0, 1, 3])[2].all()
    parts = regime_parts(dataset, 2, (0, 1), (0, 1))
    own = [np.linalg.lstsq(*part, rcond=None)[0] for part in parts]
    terms, least = np.array(
        [terms_and_rss(*part, point) for part, point in zip(parts, own)]
    ).T
    lower = log_loss_doubt(terms, least, sizes)
    assert lower > scoring.LOSS_DOUBT
    fit = scorer._fit(2, (0, 1))
    # The loss returned is resolved, so REGIME_ROUNDING times the rounding
    # of the two sides of the condition is at most LOSS_DOUBT plus the
    # doubt of the lower bound; the condition holds with that counted.
    rounding = (scoring.LOSS_DOUBT + lower) / scoring.REGIME_ROUNDING
    assert scoring._certified(fit.data, least, sizes, rounding)
    assert (fit.start, fit.certified, scorer.certified_count) == (0, False, 0)
    pooled = pooled_start_fit(stack, sizes, 2, [0, 1, 3])
    assert fit.data == pooled[2]
    assert fit.steps > pooled[3]
    assert fit.data == pytest.approx(
        direct_minimum(parts, np.random.default_rng(1)).fun, rel=0, abs=1e-9
    )


def three_regime_dataset():
    """Balanced signs u, e: x = u, y = u + e in 800 rows; a do holds x at
    1, where y = 1 + 1e-4 e, in 80 rows; x = u, y = 1 + 100 (u - 1) + 50 e
    in eight rows, a regime unknown to the method."""
    u, e = SIGNS_OF_TWO
    tied = np.column_stack([np.ones(80), 1 + 1e-4 * np.tile([-1.0, 1.0], 40)])
    last = np.column_stack([u, 1 + 100 * (u - 1) + 50 * e])
    return Dataset(
        ("x", "y"),
        (
            Regime(np.tile(np.column_stack([u, u + e]), (200, 1))),
            Regime(tied, (0,), DO),
            Regime(np.tile(last, (2, 1)), (), UNKNOWN),
        ),
        ~np.eye(2, dtype=bool),
    )


def test_regime_fit_drops_a_start_that_breaks_down_after_its_start():
    """The start of the third regime, whose regime determines the
    coefficients, is evaluated, but its first weighted solve puts so much
    weight on the regime that holds x that the weighted cosine matrix has
    the eigenvalue 5.5e-12. The start is dropped, and the result is that of
    the pooled start, the minimum on the rows."""
    dataset = three_regime_dataset()
    scorer = DagScorer(dataset, REGIME_POOLED, np.random.default_rng(0))
    stack, sizes = np.stack(scorer._full), np.array([800.0, 80.0, 8.0])
    starts, _, determined = scoring._least_squares(stack, 1, [0, 2])
    assert determined.tolist() == [True, False, True]
    fit = scorer._fit(1, (0,))
    pooled = pooled_start_fit(stack, sizes, 1, [0, 2])
    assert (fit.start, fit.dropped, fit.data) == (0, (3,), pooled[2])
    assert scorer.dropped_count == 1
    parts = regime_parts(dataset, 1, (0,), (0, 1, 2))
    best = direct_minimum(parts, np.random.default_rng(1))
    # The reference minimises the loss on the rows. The fit stops after a
    # step that lowers the loss by at most REGIME_TOLERANCE m/2 nats, and
    # what a slow linear rate leaves below that point it holds to
    # REGIME_MARGIN m/2, within which it takes two starts for one stationary
    # point. That is how far the loss on the rows at the point of the fit
    # may lie from the reference minimum.
    on_rows = regime_loss(pooled[0], parts)[0]
    stop = scoring.REGIME_MARGIN * 0.5 * sizes.sum()
    assert on_rows == pytest.approx(best.fun, rel=0, abs=stop)
    # The fit takes the loss from the moment matrices. In regime 1 the RSS
    # is 1e-8 of the sum of squares of y, so they lose eight digits of it,
    # and the loss is in doubt by REGIME_ROUNDING times the estimate of its
    # rounding, the doubt that the fit itself holds to LOSS_DOUBT.
    terms, rss = np.array(
        [terms_and_rss(*part, pooled[0]) for part in parts]
    ).T
    doubt = log_loss_doubt(terms, rss, sizes)
    assert fit.data == pytest.approx(on_rows, rel=0, abs=doubt)
    assert regime_loss(np.array([100.0, -99.0]), parts)[0] > fit.data + 1e3
    moments = stack[:, [1, 0, 2]][:, :, [1, 0, 2]].reshape(3, -1)
    _, dropped, _ = scoring._rivals(
        moments, sizes, starts, determined, 0.0, ["0", "1", "2"]
    )
    assert list(dropped) == [2]
    assert str(dropped[2][2]).endswith("cosine matrix is 5.5e-12")


def test_a_start_that_cannot_be_evaluated_fails_a_regime_that_determines():
    """In regime 1, y = 3x exactly, so at its own least-squares fit its RSS
    is at most rounding, within the floor: the loss cannot be evaluated at
    that start. That fails the fit when the regime determines the
    coefficients; otherwise the start is dropped with an infinite loss."""
    u, e = SIGNS_OF_TWO
    moments = np.array(
        [
            block.T @ block
            for block in (
                np.column_stack([u + e, u, np.ones(4)]),
                np.column_stack([3 * u, u, np.ones(4)]),
            )
        ]
    ).reshape(2, -1)
    sizes, starts = np.array([4.0, 4.0]), np.array([[1.0, 0.0], [3.0, 0.0]])
    places = ["from regime 0", "from regime 1"]
    with pytest.raises(
        RuntimeError,
        match="from regime 1: the RSS of a regime fell below its smallest "
        "value by rounding",
    ):
        scoring._rivals(moments, sizes, starts, np.ones(2, bool), 1.0, places)
    _, dropped, _ = scoring._rivals(
        moments, sizes, starts, np.array([True, False]), 1.0, places
    )
    assert dropped[1][0] == np.inf
    assert "fell below its smallest value" in str(dropped[1][2])


def tiny_regressor_dataset():
    """Two identical regimes of four rows: x = 2**-518 u and y = u + e over
    the sign combinations of u and e, so that y = 2**518 x + e."""
    u, e = SIGNS_OF_TWO
    rows = np.column_stack([2.0**-518 * u, u + e])
    return Dataset(
        ("x", "y"),
        (Regime(rows), Regime(rows, (), UNKNOWN)),
        ~np.eye(2, dtype=bool),
    )


def test_rival_starts_end_when_the_squares_of_the_coefficients_overflow(
    monkeypatch,
):
    """The pooled start reaches w = 2**518 with the loss 0 and both
    variances 1 in one step, but its rounding, like the RSS of the rival
    starts, needs the square of w, which overflows: the certificate fails
    and the rivals run. Their RSS is not finite at their own starting
    points, least-squares fits of regimes that determine the coefficients,
    so the fit fails and names the scale of the regressors. A loop that
    counted only the steps of starts with a finite loss never ended."""
    dataset = tiny_regressor_dataset()
    scorer = DagScorer(dataset, REGIME_POOLED, np.random.default_rng(0))
    stack, sizes = np.stack(scorer._full), np.array([4.0, 4.0])
    coefficients, variances, loss, steps, _ = pooled_start_fit(
        stack, sizes, 1, [0, 2]
    )
    assert coefficients[0] == pytest.approx(2.0**518, rel=1e-12)
    assert (loss, steps, variances.tolist()) == (0.0, 1, [1.0, 1.0])
    starts, _, determined = scoring._least_squares(stack, 1, [0, 2])
    assert determined.tolist() == [True, True]
    moments = stack[:, [1, 0, 2]][:, :, [1, 0, 2]].reshape(2, -1)
    places = ["first", "second"]
    with np.errstate(over="ignore", invalid="ignore"):
        with pytest.raises(
            RuntimeError,
            match=r"y <- \(x\) in regimes \(0, 1\), started from regime 0: "
            "the RSS of a regime is not finite, most likely because the "
            "regressors are on a scale so far from that of the node",
        ):
            scorer.local(1, (0,))
        # Regimes that do not determine the coefficients drop such starts.
        ends, dropped, made = scoring._rivals(
            moments, sizes, starts, ~determined, 1.0, places
        )
        assert (ends, made) == ({}, 0)
        assert [dropped[start][0] for start in (0, 1)] == [np.inf] * 2
        # Every pass is a step of every start still alive, so the loop ends
        # even when a breakdown goes unnoticed.
        passes = []

        def blind(rss, floors):
            passes.append(None)
            assert len(passes) <= 100, "the alternation ran past its cap"
            return np.ones(len(rss), bool)

        monkeypatch.setattr(scoring, "_evaluable", blind)
        monkeypatch.setattr(scoring, "REGIME_STEPS", 25)
        with pytest.raises(RuntimeError, match="did not settle in 25 steps"):
            scoring._rivals(moments, sizes, starts, determined, 1.0, places)
    assert len(passes) == 26


def test_an_rss_that_is_not_finite_fails_the_pooled_start(monkeypatch):
    """A pooled fit 1e200 out, as if the regressors were on a scale far
    from that of the node, makes the RSS overflow: the pooled start fails
    at once and says so, instead of going on with a loss that is not a
    number."""
    original = scoring._solve

    def far(*arguments):
        coefficients, rss = original(*arguments)
        return coefficients + 1e200, rss

    monkeypatch.setattr(scoring, "_solve", far)
    scorer = DagScorer(
        heteroscedastic_dataset(0), REGIME_POOLED, np.random.default_rng(0)
    )
    with np.errstate(over="ignore", invalid="ignore"):
        with pytest.raises(
            RuntimeError,
            match=r"c <- \(a, b\) in regimes \(0, 1, 2\): the RSS of a regime "
            "is not finite",
        ):
            scorer.local(2, (0, 1))


def offset_slopes_dataset():
    """y = (700000 + 2) x + e in regime 0 and y = (700000 - 2) x + e in a
    regime unknown to the method, 80 rows each over the sign combinations
    of x and e."""
    x, e = SIGNS_OF_TWO
    blocks = [
        np.tile(np.column_stack([x, (700000.0 + sign) * x + e]), (20, 1))
        for sign in (2.0, -2.0)
    ]
    return Dataset(
        ("x", "y"),
        (Regime(blocks[0]), Regime(blocks[1], (), UNKNOWN)),
        ~np.eye(2, dtype=bool),
    )


def doubt_numbers(error):
    """The loss a start reached, the loss of the fit and the margin with
    its two parts, as a failure of ``_check_doubt`` gives them."""
    numbers = re.search(
        r"reached a loss of (\S+) nats, \S+ below the (\S+) of the fit but "
        r"within the margin of (\S+) nats that a start must clear \(1e-06 "
        r"times m/2: (\S+); 1e\+03 times the rounding of the two losses: "
        r"(\S+)\): the losses of two stationary points cannot be told apart "
        r"at the precision of the moment matrices",
        str(error),
    )
    return [float(number) for number in numbers.groups()]


def test_a_start_lower_by_more_than_the_doubt_but_within_the_margin_fails(
    monkeypatch,
):
    """With d = w - 700000 the loss is 40 ln(1 + (2 - d)^2) + 40 ln(1 +
    (2 + d)^2): the pooled start d = 0 is stationary at 80 ln 5 = 128.755
    nats and the minima d = +-sqrt(3) lie at 80 ln 4 = 110.904, 17.85 nats
    lower, seven times the price of the edge, ln(160) / 2. The rounding of
    the losses of points this far out makes the margin 24 nats, so no
    rival can replace the pooled start. The loss of the pooled start is
    itself in doubt by 7 nats, so at the limit of LOSS_DOUBT the fit
    raises on that, as the next test shows; under a limit of 8 nats that
    loss is resolved, and the fit raises on the rival 17.85 nats below it
    rather than pass it over."""
    monkeypatch.setattr(scoring, "LOSS_DOUBT", 8.0)
    dataset = offset_slopes_dataset()
    scorer = DagScorer(dataset, REGIME_POOLED, np.random.default_rng(0))
    with pytest.raises(
        ValueError,
        match=r"y <- \(x\) in regimes \(0, 1\), started from regime 0 reached",
    ) as caught:
        scorer.local(1, (0,))
    reached, result, margin, fixed, rounded = doubt_numbers(caught.value)
    assert result == pytest.approx(80 * np.log(5), rel=1e-9)
    assert reached == pytest.approx(80 * np.log(4), rel=0, abs=1e-2)
    assert fixed == pytest.approx(1e-6 * 80, rel=1e-3)
    assert margin == rounded > result - reached > 0.5 * np.log(160)
    # A start that breaks down after reaching such a loss fails it alike.
    original = scoring._rivals

    def breaking(*arguments):
        ends, dropped, made = original(*arguments)
        for start, (_, _, value, rounding) in ends.items():
            dropped[start] = value, rounding, RuntimeError("a breakdown")
        return {}, dropped, made

    monkeypatch.setattr(scoring, "_rivals", breaking)
    broken = DagScorer(dataset, REGIME_POOLED, np.random.default_rng(0))
    with pytest.raises(ValueError, match="started from regime 0 reached"):
        broken.local(1, (0,))
    monkeypatch.undo()
    # A gain of at most LOSS_DOUBT inside the margin passes in silence.
    monkeypatch.setattr(scoring, "LOSS_DOUBT", 1.01 * (result - reached))
    quiet = DagScorer(dataset, REGIME_POOLED, np.random.default_rng(0))
    fit = quiet._fit(1, (0,))
    assert fit.start == 0
    assert fit.data == pytest.approx(80 * np.log(5), rel=1e-9)


def far_out_blocks():
    """The sign combinations of u, v and e as rows (x1, x2, y, 1) of two
    regimes: x1 = u in both; x2 = u + 2e-5 v and y = u + e in regime 0;
    x2 = v and y = -999 u + 1000 v + 1000 e in regime 1."""
    u, v, e = SIGNS_OF_THREE
    return [
        np.column_stack([u, u + 2e-5 * v, u + e, np.ones(8)]),
        np.column_stack([u, v, -999 * u + 1000 * v + 1000 * e, np.ones(8)]),
    ]


def far_out_fit(count):
    """The regime fit of y on x1, x2 and an intercept over the regimes of
    ``far_out_blocks`` with ``count`` rows each, given by their exact
    moments."""
    stack = [count / 8 * block.T @ block for block in far_out_blocks()]
    return scoring._regime_fit(
        np.array(stack),
        np.array([count, count]),
        2,
        [0, 1, 3],
        (0, 1),
        "y <- x1, x2",
    )


def test_a_regime_fit_raises_rather_than_return_a_loss_it_cannot_resolve():
    """The rule holds however the fit ends.

    On ``offset_slopes_dataset`` the other starts run and the margin keeps
    the pooled start; at slopes of 7e5 the terms of each RSS add up to
    3.9e11 times it, and the loss is in doubt by 7 nats.

    On ``far_out_blocks`` regime 1 pins the shared slopes near (-999,
    1000), along x2 - x1, which regime 0 barely sees, and the certificate
    proves the pooled start a global minimum: its lower bound is resolved,
    since the fit of each regime alone has terms of at most nine times its
    RSS. At the result the terms of the RSS of regime 0 add up to 4e6
    times it, so the doubt of the loss, which grows with the rows, is
    0.0044 nats with 10 000 rows a regime and 0.044 with 100 000: the
    certified fit is returned, and then refused."""
    dataset = offset_slopes_dataset()
    scorer = DagScorer(dataset, REGIME_POOLED, np.random.default_rng(0))
    loss, doubt = unresolved(
        lambda: scorer.local(1, (0,)), "y <- (x) in regimes (0, 1)"
    )
    assert loss == pytest.approx(80 * np.log(5), rel=1e-9)
    parts = regime_parts(dataset, 1, (0,), (0, 1))
    pooled = np.array([700000.0, 0.0])
    terms, rss = np.array([terms_and_rss(*part, pooled) for part in parts]).T
    assert doubt == pytest.approx(
        log_loss_doubt(terms, rss, [80, 80]), rel=1e-3
    )
    # Per row of a regime: the minimum of the loss, and the doubts of the
    # lower bound and of the loss at the result.
    parts = [(block[:, [0, 1, 3]], block[:, 2]) for block in far_out_blocks()]
    minimum = direct_minimum(parts, np.random.default_rng(0)).fun / 8
    own = [np.linalg.lstsq(*part, rcond=None)[0] for part in parts]
    terms, least = np.array(
        [terms_and_rss(*part, point) for part, point in zip(parts, own)]
    ).T
    lower = log_loss_doubt(terms, least, [8, 8]) / 8
    fit = far_out_fit(1e4)
    assert (fit.start, fit.certified) == (0, True)
    assert fit.loss == pytest.approx(1e4 * minimum, rel=0, abs=1e-5)
    terms, rss = np.array(
        [terms_and_rss(*part, fit.coefficients) for part in parts]
    ).T
    result = log_loss_doubt(terms, rss, [8, 8]) / 8
    # With 100 000 rows a regime the certificate is still asked.
    assert 1e5 * lower < scoring.LOSS_DOUBT
    assert 1e4 * result < scoring.LOSS_DOUBT < 1e5 * result
    loss, doubt = unresolved(lambda: far_out_fit(1e5), "y <- x1, x2")
    assert loss == pytest.approx(1e5 * minimum, rel=0, abs=1e-5)
    assert doubt == pytest.approx(1e5 * result, rel=1e-3)


def mirrored_fit(slope, count):
    """The regime fit of y on x and an intercept over two regimes of
    ``count`` rows each, y = slope x + e and y = -slope x + e over the
    sign combinations of x and e, given by their exact moments."""
    x, e = SIGNS_OF_TWO
    stack = []
    for sign in (1.0, -1.0):
        block = np.column_stack([x, sign * slope * x + e, np.ones(4)])
        stack.append(count / 4 * block.T @ block)
    return scoring._regime_fit(
        np.array(stack), np.array([count, count]), 1, [0, 2], (0, 1), "y <- x"
    )


def test_the_fixed_part_of_the_margin_does_not_hide_a_gain_above_the_doubt():
    """Two regimes of ten million rows each, y = 1.0014 x + e and
    y = -1.0014 x + e over the sign combinations of x and e, given by
    their exact moments. The pooled start w = 0 lies (m/2) ln((1 + s^2) /
    (2 s)) = 9.786 nats above the minima: more than the price of an edge,
    ln(m) / 2 = 8.41 nats, less than the fixed part of the margin,
    1e-6 m / 2 = 10 nats."""
    slope, count = 1.0014, 1e7
    with pytest.raises(
        ValueError, match="y <- x, started from regime 0 reached"
    ) as caught:
        mirrored_fit(slope, count)
    reached, result, margin, fixed, rounded = doubt_numbers(caught.value)
    assert result == pytest.approx(count * np.log(1 + slope**2), rel=1e-12)
    gain = count * np.log((1 + slope**2) / (2 * slope))
    assert result - reached == pytest.approx(gain, rel=0, abs=1e-2)
    assert margin == fixed == 10.0 > gain > 0.5 * np.log(2 * count)
    assert rounded < scoring.LOSS_DOUBT


def test_a_gain_inside_the_margin_fails_the_fit_only_above_the_doubt():
    """With s = 1.001 the minima of ``mirrored_fit`` lie (m/2) ln((1 +
    s^2) / (2 s)) below the pooled start w = 0, half the fixed part of the
    margin, 1e-6 m / 2, for any number of rows m: no rival replaces the
    pooled start, and LOSS_DOUBT alone decides. The rivals take the same
    steps for any m (``mirrored_descent``). With 10 000 rows a regime they
    stop 0.005 nats below the pooled start and the fit returns it; with
    80 000 they stop 0.04 nats below, and the fit raises."""
    slope = 1.001
    steps, weight = mirrored_descent(slope)
    # Per row of a regime: the loss of the pooled start and the loss where
    # a rival stops.
    pooled = np.log(1 + slope**2)
    stop = 0.5 * np.log(1 + (slope - weight) ** 2) + 0.5 * np.log(
        1 + (slope + weight) ** 2
    )
    assert 1e4 * (pooled - stop) < scoring.LOSS_DOUBT < 8e4 * (pooled - stop)
    quiet = mirrored_fit(slope, 1e4)
    assert (quiet.start, quiet.steps) == (0, 1 + 2 * steps)
    assert quiet.loss == pytest.approx(1e4 * pooled, rel=1e-12)
    with pytest.raises(
        ValueError, match="y <- x, started from regime 0 reached"
    ) as caught:
        mirrored_fit(slope, 8e4)
    reached, result, margin, fixed, rounded = doubt_numbers(caught.value)
    # The message gives both losses to six decimals.
    assert result == pytest.approx(8e4 * pooled, rel=0, abs=1e-6)
    assert reached == pytest.approx(8e4 * stop, rel=0, abs=1e-6)
    assert margin == fixed == pytest.approx(1e-6 * 8e4, rel=1e-3)
    assert margin > result - reached


def test_the_loss_of_a_rival_that_wins_must_be_resolved_too():
    """``mirrored_fit`` with s = 4: the pooled start w = 0 lies at m ln 17
    nats and the rivals stop near w = +-sqrt(15), at m ln 8. There the
    terms of the RSS of the regime that a rival fits add up to 62 times
    it, against once at w = 0, so the doubt of a loss, which grows with
    the rows m, is nine times larger at the rival: with a billion rows a
    regime the rival is returned at 0.0075 nats, and with three billion
    the fit raises on its 0.022 nats, although the pooled start, at 0.0026
    nats, would pass."""
    slope = 4.0
    _, weight = mirrored_descent(slope)
    x, e = SIGNS_OF_TWO
    parts = [
        (np.column_stack([x, np.ones(4)]), sign * slope * x + e)
        for sign in (1.0, -1.0)
    ]

    def per_row(point):
        """The doubt of the loss at ``point`` per row of a regime."""
        terms, rss = np.array(
            [terms_and_rss(*part, point) for part in parts]
        ).T
        return log_loss_doubt(terms, rss, [4, 4]) / 4

    rival, pooled = per_row(np.array([weight, 0.0])), per_row(np.zeros(2))
    assert 1e9 * rival < scoring.LOSS_DOUBT < 3e9 * rival
    assert 3e9 * pooled < scoring.LOSS_DOUBT
    # The loss per row of a regime where the rival stops.
    stop = 0.5 * np.log(1 + (slope - weight) ** 2) + 0.5 * np.log(
        1 + (slope + weight) ** 2
    )
    fit = mirrored_fit(slope, 1e9)
    assert (fit.start, fit.certified) == (1, False)
    assert fit.loss == pytest.approx(1e9 * stop, rel=1e-12)
    loss, doubt = unresolved(lambda: mirrored_fit(slope, 3e9), "y <- x")
    assert loss == pytest.approx(3e9 * stop, rel=1e-12)
    assert doubt == pytest.approx(3e9 * rival, rel=1e-3)
