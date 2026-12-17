"""Data model validation and the generator of random linear SCMs."""

import numpy as np
import pytest

from dagselect import (
    DO,
    NOISE,
    OBSERVATIONAL,
    UNKNOWN,
    Dataset,
    LinearSCM,
    Regime,
    bipartite_admissible,
    covariance,
    descendants,
    hide_targets,
    make_dataset,
    means,
    random_scm,
    sample,
)


def chain_scm():
    """0 -> 1 -> 2 and an isolated node 3."""
    weights = np.zeros((4, 4))
    weights[0, 1], weights[1, 2] = 1.5, -0.8
    return LinearSCM(weights, [1.0, 0.5, 0.7, 1.2], intercepts=[1, 0, 2, 0])


def small_dataset(**changes):
    generator = np.random.default_rng(0)
    fields = dict(
        names=("a", "b"),
        regimes=(
            Regime(generator.normal(size=(20, 2))),
            Regime(generator.normal(size=(10, 2)), (0,), NOISE),
        ),
        admissible=np.array([[0, 1], [1, 0]], dtype=bool),
        noise_std=[1.0, 2.0],
        true_adjacency=np.array([[0, 1], [0, 0]], dtype=bool),
        true_weights=np.array([[0, 0.5], [0, 0]]),
    )
    fields.update(changes)
    return Dataset(**fields)


def test_dataset_exposes_edges_in_row_major_order():
    dataset = small_dataset(
        admissible=np.array([[0, 1, 1], [1, 0, 0], [0, 1, 0]], dtype=bool),
        names=("a", "b", "c"),
        regimes=(Regime(np.zeros((3, 3)) + np.arange(3)[:, None]),),
        noise_std=None,
        true_adjacency=np.array([[0, 0, 1], [0, 0, 0], [0, 1, 0]], bool),
        true_weights=None,
    )
    assert dataset.space.edges == ((0, 1), (0, 2), (1, 0), (2, 1))
    assert dataset.true_mask == (False, True, False, True)
    assert dataset.interventional == ()


@pytest.mark.parametrize(
    ("changes", "message"),
    [
        (dict(names=("a", "a")), "distinct"),
        (dict(admissible=np.ones((2, 2), dtype=bool)), "Self-loops"),
        (dict(admissible=np.zeros((3, 3), dtype=bool)), "n x n"),
        (dict(noise_std=[1.0, 0.0]), "positive"),
        (dict(true_adjacency=np.array([[0, 1], [1, 0]], bool)), "cycle"),
        (
            dict(
                admissible=np.array([[0, 0], [1, 0]], bool),
                true_weights=None,
            ),
            "inadmissible",
        ),
        (dict(true_weights=np.array([[0, 0.0], [0, 0]])), "non-zero"),
        (dict(true_adjacency=None), "true graph"),
        (dict(regimes=(Regime(np.ones((4, 3))),)), "wrong variables"),
        (
            dict(regimes=(Regime(np.ones((4, 2)), (1,), NOISE),)),
            "Regime 0",
        ),
    ],
)
def test_dataset_refuses_inconsistent_input(changes, message):
    with pytest.raises(ValueError, match=message):
        small_dataset(**changes)


def test_regime_refuses_inconsistent_input():
    with pytest.raises(ValueError, match="finite"):
        Regime(np.array([[0.0, np.nan], [1.0, 2.0]]))
    with pytest.raises(ValueError, match="observational"):
        Regime(np.ones((3, 2)), (0,))
    with pytest.raises(ValueError, match="observational"):
        Regime(np.ones((3, 2)), (), NOISE)
    with pytest.raises(ValueError, match="unknown regime has no targets"):
        Regime(np.ones((3, 2)), (0,), UNKNOWN)
    assert Regime(np.ones((3, 2)), (), UNKNOWN).targets == ()
    with pytest.raises(ValueError, match="kind"):
        Regime(np.ones((3, 2)), (0,), "shift")
    with pytest.raises(ValueError, match="two rows"):
        Regime(np.ones((1, 2)))
    regime = Regime(np.ones((3, 2)), (1,), DO)
    with pytest.raises(ValueError, match="read-only"):
        regime.samples[0, 0] = 2.0


def test_hide_targets_keeps_rows_and_truth():
    dataset = make_dataset(
        chain_scm(),
        np.random.default_rng(8),
        observational=50,
        interventional=20,
        targets=(0, 2),
    )
    hidden = hide_targets(dataset)
    assert [regime.kind for regime in hidden.regimes] == [
        OBSERVATIONAL,
        UNKNOWN,
        UNKNOWN,
    ]
    assert all(regime.targets == () for regime in hidden.regimes)
    for before, after in zip(dataset.regimes, hidden.regimes, strict=True):
        np.testing.assert_array_equal(after.samples, before.samples)
    for field in ("admissible", "noise_std", "true_adjacency", "true_weights"):
        np.testing.assert_array_equal(
            getattr(hidden, field), getattr(dataset, field)
        )
    assert hidden.names == dataset.names
    assert hidden.space == dataset.space
    # The original keeps its labels.
    assert [regime.targets for regime in dataset.regimes] == [(), (0,), (2,)]


def test_bipartite_admissible_allows_only_source_to_sink_edges():
    admissible = bipartite_admissible(4, sources=(0, 1, 2), sinks=(3,))
    assert set(map(tuple, np.argwhere(admissible).tolist())) == {
        (0, 3),
        (1, 3),
        (2, 3),
    }


def test_bipartite_admissible_takes_any_iterable_of_nodes():
    """An iterator of sinks was spent on the first source, which left the
    second without edges."""
    expected = np.zeros((4, 4), dtype=bool)
    expected[[0, 0, 1, 1], [2, 3, 2, 3]] = True
    for sources, sinks in (
        ([0, 1], iter([2, 3])),
        (iter([0, 1]), (node for node in (2, 3))),
        (range(2), range(2, 4)),
    ):
        np.testing.assert_array_equal(
            bipartite_admissible(4, sources, sinks), expected
        )
    for sources, sinks in (([-1], [2]), ([0], [4])):
        with pytest.raises(ValueError, match="is not one of 4 nodes"):
            bipartite_admissible(4, sources, sinks)


def test_random_scm_draws_a_dag_with_signed_weights_in_range():
    generator = np.random.default_rng(1)
    signs = []
    for _ in range(30):
        scm = random_scm(6, 0.5, generator, weight_range=(0.5, 2.0))
        magnitude = np.abs(scm.weights[scm.adjacency])
        assert np.all((magnitude >= 0.5) & (magnitude <= 2.0))
        assert np.all((scm.noise_std >= 0.5) & (scm.noise_std <= 1.5))
        assert len(np.unique(scm.noise_std)) == 6
        signs.extend(np.sign(scm.weights[scm.adjacency]))
    assert 0.35 < np.mean(np.array(signs) > 0) < 0.65
    with pytest.raises(ValueError, match="DAG"):
        LinearSCM(np.array([[0, 1.0], [1.0, 0]]), [1.0, 1.0])


def test_sample_moments_match_the_analytic_ones():
    scm = chain_scm()
    rows = sample(scm, 200_000, np.random.default_rng(2))
    expected = covariance(scm)
    # Five standard errors of the largest variance (2.5) at this size.
    np.testing.assert_allclose(np.cov(rows.T), expected, atol=0.04)
    np.testing.assert_allclose(rows.mean(axis=0), means(scm), atol=0.02)
    np.testing.assert_allclose(means(scm), [1.0, 1.5, 0.8, 0.0])


def test_noise_intervention_changes_only_target_and_descendants():
    scm = chain_scm()
    base = np.diag(covariance(scm))
    for target in range(4):
        moved = np.diag(covariance(scm, added_std={target: 1.0}))
        affected = {target, *descendants(scm.adjacency, target)}
        for node in range(4):
            if node in affected:
                assert moved[node] > base[node] + 0.3
            else:
                assert moved[node] == pytest.approx(base[node])
    # Added noise keeps the means and the mechanism of every node.
    np.testing.assert_allclose(means(scm, added_std={0: 1.0}), means(scm))
    rows = sample(scm, 200_000, np.random.default_rng(3), added_std={1: 1.0})
    empirical = rows.var(axis=0, ddof=1)
    target_variance = np.diag(covariance(scm, added_std={1: 1.0}))
    np.testing.assert_allclose(empirical, target_variance, rtol=0.02)


def test_do_intervention_cuts_the_mechanism_of_its_target():
    scm = chain_scm()
    cut = covariance(scm, do={1: (3.0, 0.4)})
    assert cut[0, 1] == pytest.approx(0.0)
    assert cut[1, 1] == pytest.approx(0.16)
    assert cut[1, 2] == pytest.approx(-0.8 * 0.16)
    rows = sample(scm, 1000, np.random.default_rng(4), do={1: (3.0, 0.0)})
    np.testing.assert_array_equal(rows[:, 1], 3.0)
    assert means(scm, do={1: (3.0, 0.0)})[2] == pytest.approx(2 - 2.4)


def test_dataset_regimes_follow_the_requested_interventions():
    scm = chain_scm()
    dataset = make_dataset(
        scm,
        np.random.default_rng(5),
        observational=300,
        interventional=100,
        targets=(0, 2),
        standardise=False,
    )
    assert [regime.targets for regime in dataset.regimes] == [(), (0,), (2,)]
    assert [regime.size for regime in dataset.regimes] == [300, 100, 100]
    assert [regime.kind for regime in dataset.interventional] == [NOISE] * 2
    np.testing.assert_array_equal(dataset.true_weights, scm.weights)
    do = make_dataset(
        scm,
        np.random.default_rng(5),
        kind=DO,
        alpha=0.0,
        do_value=2.0,
        standardise=False,
    )
    np.testing.assert_array_equal(do.regimes[2].samples[:, 1], 2.0)


def test_standardised_truth_describes_the_standardised_data():
    scm = random_scm(5, 0.6, np.random.default_rng(6))
    dataset = make_dataset(
        scm, np.random.default_rng(7), observational=200_000, targets=()
    )
    rows = dataset.regimes[0].samples
    np.testing.assert_allclose(rows.mean(axis=0), 0.0, atol=1e-12)
    np.testing.assert_allclose(rows.std(axis=0, ddof=1), 1.0)
    for node in range(5):
        parents = np.flatnonzero(dataset.true_adjacency[:, node])
        design = np.column_stack([rows[:, parents], np.ones(len(rows))])
        fitted, *_ = np.linalg.lstsq(design, rows[:, node], rcond=None)
        np.testing.assert_allclose(
            fitted[:-1], dataset.true_weights[parents, node], atol=0.01
        )
        residual = rows[:, node] - design @ fitted
        assert residual.std() == pytest.approx(
            dataset.noise_std[node], rel=0.01
        )
