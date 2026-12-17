"""Measures of the experiment layer on hand-made cases."""

import numpy as np
import pytest
from scipy.stats import binom, binomtest, norm

from dagselect import (
    AcyclicityPrior,
    DagScorer,
    LinearSCM,
    ScoreOptions,
    SparsityPrior,
    make_dataset,
    notears_h,
    penalised,
    random_scm,
)
from dagselect.experiment import Condition
from dagselect.experiment_criteria import (
    CRITERIA,
    SUMMARY,
    CriteriaConfig,
    edge_profile,
    fill_fitted,
    fitted_weight,
)
from dagselect.experiment_metrics import (
    EXACT,
    EXACT_PAIRS,
    NO_TEST,
    NORMAL,
    SignedRank,
    calibration,
    code_masks,
    enumerated_dags,
    every_graph_acyclicity,
    every_graph_losses,
    full_space,
    graph_losses,
    local_table,
    log_covered,
    log_mass,
    mcnemar,
    median_graph,
    minimisers,
    signed_rank,
    tied,
    weighted_edges,
)
from dagselect.experiment_sampling import expected_total_variation
from dagselect.experiment_tables import _fitted_table


def test_tie_rule_separates_rounding_from_real_differences():
    losses = np.array([10.0, 10.0 + 1e-12, 10.0 + 1e-6, 12.0])
    np.testing.assert_array_equal(minimisers(losses), [1, 1, 0, 0])
    # The tolerance grows with the size of the loss.
    large = np.array([-1000.0, -1000.0 + 5e-7, -1000.0 + 2e-6])
    np.testing.assert_array_equal(minimisers(large), [1, 1, 0])
    assert tied(0.5 + 1e-10, 0.5) and not tied(0.5 + 1e-8, 0.5)


def test_markov_equivalent_dags_tie_under_the_observational_score():
    """The chain 0 -> 1 -> 2 is Markov equivalent to 0 <- 1 <- 2 and to
    0 <- 1 -> 2; with plenty of data these three are the minimisers."""
    weights = np.zeros((3, 3))
    weights[0, 1], weights[1, 2] = 1.2, -0.9
    dataset = make_dataset(
        LinearSCM(weights, np.ones(3)),
        np.random.default_rng(0),
        observational=3000,
        interventional=10,
    )
    scorer = DagScorer(dataset, ScoreOptions(), np.random.default_rng(1))
    space = dataset.space
    dags = enumerated_dags(space)
    losses = graph_losses(local_table(scorer), space, dags)
    found = {tuple(row) for row in dags[minimisers(losses)].tolist()}
    chain = [[0, 1, 0], [0, 0, 1], [0, 0, 0]]
    backward = [[0, 0, 0], [1, 0, 0], [0, 1, 0]]
    fork = [[0, 0, 0], [1, 0, 1], [0, 0, 0]]
    expected = {
        space.mask(np.array(graph, bool)) for graph in (chain, backward, fork)
    }
    assert found == expected


def test_the_graph_above_one_half_keeps_no_orientation_of_a_coin_flip():
    """The two orientations of the edge between two nodes are Markov
    equivalent, so each has probability 1/2; rounding moves them by about
    1e-13 to a side that depends on the machine. The truth 0 -> 1 must
    not be found by luck: below, the losses of the two orientations are
    also set one rounding step apart in each direction, so that a strict
    comparison keeps one of them whichever way the machine rounds."""
    weights = np.zeros((2, 2))
    weights[0, 1] = 1.2
    for seed in range(4):
        dataset = make_dataset(
            LinearSCM(weights, np.ones(2)),
            np.random.default_rng(seed),
            observational=3000,
            interventional=10,
        )
        scorer = DagScorer(dataset, ScoreOptions(), np.random.default_rng(1))
        dags = enumerated_dags(dataset.space)
        losses = graph_losses(local_table(scorer), dataset.space, dags)
        edges = weighted_edges(dags, losses)
        np.testing.assert_allclose(edges, 0.5, atol=1e-9)
        assert not median_graph(edges).any()
    space = dataset.space
    truth = space.mask(np.array([[0, 1], [0, 0]], dtype=bool))
    reverse = space.mask(np.array([[0, 0], [1, 0]], dtype=bool))
    rows = {tuple(row): number for number, row in enumerate(dags.tolist())}
    forward, backward = rows[truth], rows[reverse]
    for direction, kept in ((-np.inf, truth), (np.inf, reverse)):
        moved = np.array(losses)
        moved[backward] = losses[forward]
        moved[forward] = np.nextafter(losses[forward], direction)
        edges = weighted_edges(dags, moved)
        # The premise: a strict comparison keeps one orientation by a
        # rounding step alone.
        assert tuple((edges > 0.5).tolist()) == kept
        assert not median_graph(edges).any()
    np.testing.assert_array_equal(
        median_graph([0.5 + 2e-9, 0.5 + 1e-10, 0.7, 0.3]),
        [True, False, True, False],
    )


def test_calibration_bins_and_scores_on_hand_made_pairs():
    probabilities = [0.0, 0.05, 0.1, 0.15, 0.95, 1.0, 0.5, 0.55]
    outcomes = [0, 0, 1, 0, 1, 1, 0, 1]
    found = calibration(probabilities, outcomes)
    np.testing.assert_array_equal(found.counts, [2, 2, 0, 0, 0, 2, 0, 0, 0, 2])
    used = found.counts > 0
    np.testing.assert_allclose(
        found.mean_probability[used], [0.025, 0.125, 0.525, 0.975]
    )
    np.testing.assert_allclose(found.frequency[used], [0.0, 0.5, 0.5, 1.0])
    assert np.all(np.isnan(found.frequency[~used]))
    # 2/8 (0.025 + 0.375 + 0.025 + 0.025) and the mean squared error.
    assert found.expected_error == pytest.approx(0.1125)
    assert found.brier == pytest.approx(1.29 / 8)
    with pytest.raises(ValueError, match="0 or 1"):
        calibration([0.2], [0.5])
    with pytest.raises(ValueError, match="lie in"):
        calibration([0.2, np.nan], [0, 1])


def test_mcnemar_is_the_exact_binomial_test_of_discordant_pairs():
    first = np.array([1] * 10 + [0] * 2 + [1] * 5 + [0] * 3, dtype=bool)
    second = np.array([0] * 10 + [1] * 2 + [1] * 5 + [0] * 3, dtype=bool)
    test = mcnemar(first, second)
    assert (test.first_only, test.second_only) == (10, 2)
    # Two-sided: 2 P(X <= 2) for X ~ Bin(12, 1/2) = 2 (1 + 12 + 66) / 4096.
    assert test.p_value == pytest.approx(158 / 4096)
    assert test.p_value == pytest.approx(binomtest(10, 12, 0.5).pvalue)
    assert mcnemar(second, first).p_value == pytest.approx(test.p_value)
    assert mcnemar(first, first).p_value == 1.0


def test_signed_rank_is_wilcoxon_with_equal_pairs_dropped():
    first = np.arange(1.0, 11.0)
    second = np.zeros(10)
    test = signed_rank(first, second)
    # All ten differences positive: the exact two-sided p-value is 2/2^10.
    assert test.p_value == pytest.approx(2 / 1024)
    assert (test.differing, test.method) == (10, EXACT)
    padded = signed_rank(
        np.append(first, [3.0, 4.0]), np.append(second, [3, 4])
    )
    assert padded.p_value == pytest.approx(test.p_value)
    assert signed_rank(first, first) == SignedRank(0.0, 1.0, 0, NO_TEST)


def test_equal_pairs_do_not_change_the_test():
    """Differences 1, ..., 5, all positive: exactly 2 / 2^5. Ninety-five
    equal pairs beside them change neither p nor the distribution."""
    differences = np.arange(1.0, 6.0)
    alone = signed_rank(differences, np.zeros(5))
    assert alone.p_value == pytest.approx(2 / 32)
    padded = signed_rank(
        np.append(differences, np.full(95, 7.0)),
        np.append(np.zeros(5), np.full(95, 7.0)),
    )
    assert padded == alone and padded.method == EXACT


def test_tied_differences_take_the_normal_approximation():
    """Absolute differences 1, 1, 2, 3, 3, 3: the exact distribution does
    not hold with ties, so p is that of the normal approximation with the
    variance corrected for the ties, without continuity correction."""
    differences = np.array([1.0, -1.0, 2.0, 3.0, 3.0, -3.0])
    found = signed_rank(differences, np.zeros(6))
    # Midranks 1.5, 1.5, 3, 5, 5, 5; the negative ones sum to 1.5 + 5.
    smaller, n = 6.5, 6
    variance = n * (n + 1) * (2 * n + 1) / 24 - ((2**3 - 2) + (3**3 - 3)) / 48
    z = (smaller - n * (n + 1) / 4) / np.sqrt(variance)
    assert found.method == NORMAL and found.statistic == smaller
    assert found.p_value == pytest.approx(2 * norm.cdf(z), rel=1e-12)
    # Past EXACT_PAIRS distinct differences, the approximation as well.
    many = np.arange(1.0, EXACT_PAIRS + 2.0)
    assert signed_rank(many, np.zeros(len(many))).method == NORMAL


def test_exact_tables_equal_the_scorer_with_its_priors():
    dataset = make_dataset(
        random_scm(4, 0.5, np.random.default_rng(3)),
        np.random.default_rng(4),
        observational=200,
        interventional=60,
    )
    options = ScoreOptions(data="pooled", stability_weight=1.0, resamples=30)
    scorer = DagScorer(dataset, options, np.random.default_rng(5))
    space = dataset.space
    dags = enumerated_dags(space)
    table = local_table(scorer)
    loss = penalised(scorer.loss, SparsityPrior(2.5))
    expected = [loss(mask) for mask in dags.tolist()]
    found = graph_losses(table, space, dags) + 2.5 * dags.sum(axis=1)
    np.testing.assert_allclose(found, expected, rtol=1e-13)
    # Graphs with cycles are scored by the same sum of local scores.
    cyclic = np.random.default_rng(6).random((50, space.size)) < 0.5
    np.testing.assert_allclose(
        graph_losses(table, space, cyclic),
        [scorer.loss(mask) for mask in cyclic.tolist()],
        rtol=1e-13,
    )


def test_every_directed_graph_with_the_soft_acyclicity_prior():
    dataset = make_dataset(
        random_scm(3, 0.6, np.random.default_rng(7)),
        np.random.default_rng(8),
        observational=100,
        interventional=40,
    )
    scorer = DagScorer(dataset, ScoreOptions(), np.random.default_rng(9))
    space = dataset.space
    masks = code_masks(np.arange(1 << space.size), space.size)
    prior = AcyclicityPrior(space, 7.0)
    loss = penalised(scorer.loss, prior)
    found = every_graph_losses(local_table(scorer), space)
    found = found + 7.0 * every_graph_acyclicity(space)
    np.testing.assert_allclose(
        found, [loss(mask) for mask in masks.tolist()], rtol=1e-12
    )
    values = every_graph_acyclicity(space)
    assert values[0] == 0.0
    assert notears_h(space.adjacency(masks[-1])) == pytest.approx(values[-1])


def test_fitted_weight_matches_the_mean_edge_count_closest_to_the_target():
    """Dataset 1 has minimiser edge counts 2, 1, 0 for gamma below 1,
    between 1 and 6, above 6; dataset 2 has 2, 1, 0 below 0.5, between
    0.5 and 1, above 1. Mean 1.5 holds for gamma in (0.5, 1)."""
    profiles = np.array([[10.0, 4.0, 3.0], [5.0, 4.0, 3.5]])
    weight, mean = fitted_weight(profiles, target=1.4)
    assert mean == 1.5
    assert weight == pytest.approx((0.5 + 0.75) / 2)
    assert fitted_weight(profiles, target=0.4) == (pytest.approx(2.25), 0.5)
    assert fitted_weight(profiles, target=3.0) == (0.0, 2.0)
    # Mean 0.5 holds only at the breakpoint 1, where both counts tie:
    # gamma 0 (one edge) and gamma 2 (none) are as near, the smaller wins.
    assert fitted_weight(np.array([[1.0, 0.0]]), target=0.5) == (0.0, 1.0)
    losses = np.array([3.0, 1.0, 2.0, 0.5])
    np.testing.assert_array_equal(
        edge_profile(losses, np.array([0, 1, 1, 3]), 3), [3, 1, np.inf, 0.5]
    )


def _fitted_part(tables, reference_edges, reference_failed, conditions):
    """Stored arrays of experiment 1 on two nodes, before the fit: the
    local table of the fitted criterion is the same for both nodes, its
    entries for no parent and for the other node as parent."""
    names = ("pooled + W λ=1", "pooled + γ fitted")
    criteria = tuple(c for c in CRITERIA if c.name in names)
    config = CriteriaConfig(
        datasets=len(tables), conditions=conditions, criteria=criteria
    )
    count = len(tables)
    arrays = {
        "condition": np.array([number for number, _ in tables]),
        "index": np.arange(count),
        "failed": np.zeros((count, 2), dtype=bool),
        "skipped": np.zeros((count, 2), dtype=bool),
        "admissible": np.tile(~np.eye(2, dtype=bool), (count, 1, 1)),
        "true_mask": np.zeros((count, 2), dtype=bool),
        "local_table": np.full((count, 2, 2, 2), np.nan),
        "edge_marginals": np.full((count, 2, 2), np.nan),
    }
    arrays.update({name: np.full((count, 2), np.nan) for name in SUMMARY})
    arrays["failed"][:, 0] = reference_failed
    arrays["edges"][:, 0] = reference_edges
    for row, (_, (alone, parent)) in enumerate(tables):
        arrays["local_table"][row, 1] = [alone, parent]
    return config, arrays


def test_the_price_is_fitted_on_the_datasets_of_its_target():
    """With both nodes alike the empty graph has loss 2a and each graph of
    one edge a + b. Condition "fit": the losses of no edge are 2, 1 and
    1.2 against 0 for one edge, so the breakpoints are 2, 1 and 1.2. The
    target is the mean edge count of the stability criterion, 0.5, on the
    first two datasets, as its run on the third failed; there gamma 1.5
    gives one edge and none, mean 0.5. Fitted on all three datasets,
    gamma would be 1.1 with the mean 2/3, as near to 0.5 as the mean 1/3
    at 1.6. The price applies to the third dataset too: 1.2 < 1.5, no
    edge.

    Condition "ties": target 1; on the second dataset every graph has
    loss 2, so at gamma 0 three graphs tie with 0, 1 and 1 edges. The
    tables average them, 2/3 edges, and the first dataset has one edge:
    achieved 5/6, though the fewest edges of each would give 0.5."""
    conditions = (Condition("fit", nodes=2), Condition("ties", nodes=2))
    tables = [
        (0, (1.0, -1.0)),
        (0, (0.5, -0.5)),
        (0, (0.6, -0.6)),
        (1, (0.5, -0.5)),
        (1, (1.0, 1.0)),
    ]
    failed = [False, False, True, False, False]
    config, arrays = _fitted_part(tables, [1, 0, 1, 1, 1], failed, conditions)
    fitted, failures = fill_fitted(config, arrays)
    assert failures == []
    first, second = fitted
    assert first["condition"] == "fit" and second["condition"] == "ties"
    assert first["weight"] == pytest.approx(1.5)
    assert first["target_edges"] == 0.5 and first["achieved_edges"] == 0.5
    assert (first["fitted_on"], first["datasets"]) == (2, 3)
    np.testing.assert_array_equal(arrays["edges"][:3, 1], [1, 0, 0])
    assert second["weight"] == 0.0 and second["target_edges"] == 1.0
    assert second["achieved_edges"] == pytest.approx(5 / 6)
    np.testing.assert_allclose(arrays["edges"][3:, 1], [1, 2 / 3])
    np.testing.assert_array_equal(arrays["minimisers"][3:, 1], [2, 3])
    # The table names both: the datasets of the fit and those priced.
    table = _fitted_table({"fitted": fitted})
    assert [row[5:] for row in table.rows] == [[2, 3], [2, 2]]


def test_expected_total_variation_of_independent_draws():
    """Against the binomial counts summed directly, and a simulation."""
    probabilities = np.array([0.5, 0.3, 0.15, 0.05, 0.0])
    for draws in (1, 7, 40):
        counts = np.arange(draws + 1)
        direct = sum(
            np.sum(np.abs(counts - draws * p) * binom.pmf(counts, draws, p))
            for p in probabilities
        ) / (2 * draws)
        assert expected_total_variation(probabilities, draws) == (
            pytest.approx(direct, rel=1e-12)
        )
    # Draws from a point mass always match it.
    assert expected_total_variation([1.0, 0.0], 10) == 0.0
    rng = np.random.default_rng(10)
    target = rng.dirichlet(np.ones(300))
    sample = rng.multinomial(500, target, size=4000) / 500
    simulated = 0.5 * np.abs(sample - target).sum(axis=1).mean()
    assert expected_total_variation(target, 500) == pytest.approx(
        simulated, rel=0.01
    )


def test_weighted_edges_weigh_each_graph_by_exp_minus_its_loss():
    """Losses ln 1, ln 2, ln 4 above a large constant: the weights are 4,
    2 and 1 sevenths, whatever the constant."""
    masks = np.array([[1, 0, 1], [0, 1, 1], [1, 1, 0]], dtype=bool)
    for constant in (0.0, 5000.0, -5000.0):
        losses = constant + np.log([1.0, 2.0, 4.0])
        np.testing.assert_allclose(
            weighted_edges(masks, losses), [5 / 7, 3 / 7, 6 / 7], rtol=1e-12
        )
        assert log_mass(losses, constant) == pytest.approx(np.log(7 / 4))
    with pytest.raises(ValueError, match="listed twice"):
        weighted_edges(masks[[0, 1, 0]], [0.0, 1.0, 0.0])
    with pytest.raises(ValueError, match="one loss for each"):
        weighted_edges(masks, [0.0, 1.0])


def test_the_mass_covered_is_the_accuracy_of_the_weights_estimate():
    """On the 543 DAGs of four nodes: the estimate renormalised on a set
    V is pi(G) / pi(V) there, at total variation 1 - pi(V) from pi, and
    every edge obeys pi(V) q <= p <= pi(V) q + 1 - pi(V)."""
    rng = np.random.default_rng(5)
    dags = enumerated_dags(full_space(4))
    losses = 3000 + rng.uniform(0, 6, len(dags))
    pi = np.exp(-(losses - losses.min()))
    log_relative = np.log(pi.sum())
    pi /= pi.sum()
    edges = pi @ dags
    for share in (0.02, 0.3, 0.9):
        chosen = rng.random(len(dags)) < share
        log = log_covered(losses[chosen], losses.min(), log_relative, "here")
        mass = np.exp(log)
        assert mass == pytest.approx(pi[chosen].sum(), rel=1e-12)
        renormalised = np.where(chosen, pi, 0) / pi[chosen].sum()
        distance = 0.5 * np.abs(renormalised - pi).sum()
        assert distance == pytest.approx(1 - mass, abs=1e-12)
        estimate = weighted_edges(dags[chosen], losses[chosen])
        assert np.all(mass * estimate <= edges + 1e-12)
        assert np.all(edges <= mass * estimate + 1 - mass + 1e-12)
    assert log_covered(losses, losses.min(), log_relative, "here") == 0.0


def test_a_mass_that_underflows_keeps_its_logarithm():
    """Two graphs 800 and 801 above the minimum, the only other graph:
    their mass e^-800 (1 + e^-1) / Z_rel is 0 as a float, its logarithm
    -800 + ln(1 + e^-1) - ln Z_rel is not, and it orders the two sets."""
    losses = np.array([0.0, 800.0, 801.0])
    log_relative = np.log(1 + np.exp(-800.0) + np.exp(-801.0))
    both = log_covered(losses[1:], 0.0, log_relative, "here")
    assert np.exp(both) == 0.0
    assert both == pytest.approx(-800 + np.log1p(np.exp(-1.0)), rel=1e-15)
    one = log_covered(losses[2:], 0.0, log_relative, "here")
    assert one == pytest.approx(-801.0, rel=1e-15) and one < both


def test_a_loss_below_the_exact_table_is_an_error_that_names_the_dataset():
    losses = np.array([100.0, 101.0])
    log_relative = np.log(1 + np.exp(-1.0))
    assert log_covered(losses, 100.0, log_relative, "dataset 7") == 0.0
    # A tie with the minimum is rounding, and the share stays at most 1.
    shifted = losses - 1e-12
    assert log_covered(shifted, 100.0, log_relative, "dataset 7") == 0.0
    with pytest.raises(ValueError, match="dataset 7: the evaluated graphs"):
        log_covered(losses - 1e-3, 100.0, log_relative, "dataset 7")
    # The tie is relative, as ``tied``: 1e-7 below a minimum of 5000 is one.
    assert tied(5000.0 - 1e-7, 5000.0)
    large = 5000.0 + losses - 100.0 - 1e-7
    assert log_covered(large, 5000.0, log_relative, "dataset 7") == 0.0
