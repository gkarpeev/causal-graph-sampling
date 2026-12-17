"""Everything exact about a criterion, against the enumeration of all DAGs.

On five nodes every DAG is scored with ``PricedScore.losses``, the loss
experiments 1 and 4 read, so the minimum, the minimisers, ln Z_rel and pi
of every edge and of the generating graph are known without the two
dynamic programmes.
"""

from dataclasses import replace

import numpy as np
import pytest
from scipy.special import logsumexp

from dagselect import experiment_exact
from dagselect.experiment import SCORING, build_dataset, stream
from dagselect.experiment_criteria import CRITERIA, priced
from dagselect.experiment_exact import exact_landscape, exact_of
from dagselect.experiment_metrics import (
    dag_rows,
    enumerated_dags,
    full_space,
    incoming_edges,
    minimisers,
)
from dagselect.experiment_search import SEED, search_condition
from dagselect.graphs import EdgeSpace
from dagselect.scoring import DagScorer

NAMED = {criterion.name: criterion for criterion in CRITERIA}


def _scorer(criterion, hidden, index):
    condition = search_condition(5, hidden)
    dataset = build_dataset("random", SEED, index, condition)
    rng = stream(SEED, "random", index, SCORING)
    return dataset, DagScorer(dataset, criterion.options, rng)


@pytest.mark.parametrize(
    ("name", "hidden"),
    [
        ("pooled + γ=ln(m)/2", False),
        ("regime + γ=ln(m)/2", True),
        ("pooled + W λ=1", False),
        ("observational", False),
    ],
)
def test_matches_the_enumeration_of_the_priced_loss(name, hidden):
    criterion = NAMED[name]
    for index in range(3):
        dataset, scorer = _scorer(criterion, hidden, index)
        found = exact_landscape(criterion, scorer, dataset.true_mask)
        dags = enumerated_dags(dataset.space)
        losses = priced(criterion, scorer).losses(dags)
        best = minimisers(losses)
        truth = int(dag_rows(dags, dataset.true_mask)[0])
        assert found.minimum == pytest.approx(losses.min(), rel=1e-12)
        np.testing.assert_array_equal(found.minimisers, dags[best])
        relative = logsumexp(-(losses - losses.min()))
        assert found.log_relative == pytest.approx(relative, abs=1e-9)
        probabilities = np.exp(-(losses - losses.min()) - relative)
        np.testing.assert_allclose(
            found.edge_probabilities, probabilities @ dags, atol=1e-10
        )
        assert found.truth_loss == pytest.approx(losses[truth], rel=1e-12)
        assert found.truth_probability == pytest.approx(
            probabilities[truth], rel=1e-9, abs=1e-300
        )
        assert found.truth_among == bool(best[truth])
        assert found.count == best.sum()
        assert found.truth_unique == bool(best[truth] and best.sum() == 1)
        assert found.pick_success == best[truth] / best.sum()
        # The price is added per parent set there and per graph here.
        np.testing.assert_allclose(
            found.losses(dags), losses, rtol=1e-12, atol=1e-9
        )


def test_the_price_moves_pi_and_the_plain_score_has_none():
    """The doubled price lowers every edge's weight against the plain
    pooled score, so pi of an edge differs; a missing price would leave
    them equal."""
    dataset, scorer = _scorer(NAMED["pooled"], False, 0)
    plain = exact_landscape(NAMED["pooled"], scorer, dataset.true_mask)
    doubled = exact_landscape(
        NAMED["pooled + γ=ln(m)/2"], scorer, dataset.true_mask
    )
    assert plain.score.weight == 0 and doubled.score.weight > 0
    assert doubled.score.weight == pytest.approx(doubled.score.gamma)
    edges = dataset.space.size
    assert np.sum(plain.edge_probabilities) > np.sum(
        doubled.edge_probabilities
    )
    assert edges and not np.allclose(
        plain.edge_probabilities, doubled.edge_probabilities
    )


def test_every_parent_set_is_scored_once():
    """Both programmes read one table: the scorer is asked for each
    parent set once, and for one single parent per node for the price."""
    criterion = NAMED["pooled + γ=ln(m)/2"]
    dataset, scorer = _scorer(criterion, False, 1)
    asked = []
    real = scorer.local

    def counted(node, parents):
        asked.append((node, tuple(parents)))
        return real(node, parents)

    scorer.local = counted
    exact_landscape(criterion, scorer, dataset.true_mask)
    sets = sum(1 << len(edges) for edges in incoming_edges(dataset.space))
    assert len(asked) == sets + dataset.node_count
    assert len(set(asked)) == sets


def test_a_fitted_price_has_no_landscape():
    criterion = NAMED["pooled + γ fitted"]
    dataset, scorer = _scorer(criterion, False, 0)
    with pytest.raises(ValueError, match="fitted price"):
        exact_landscape(criterion, scorer, dataset.true_mask)


def test_programmes_that_disagree_stop_the_run(monkeypatch):
    """ln Z_rel below 0, or a truth listed among the minimisers with a
    loss above the minimum, means the two programmes read other losses."""
    criterion = NAMED["pooled + γ=ln(m)/2"]
    dataset, scorer = _scorer(criterion, False, 0)
    found = exact_landscape(criterion, scorer, dataset.true_mask)
    assert found.truth_unique
    real_distribution = experiment_exact.exact_distribution
    monkeypatch.setattr(
        experiment_exact,
        "exact_distribution",
        lambda *args: replace(
            real_distribution(*args),
            log_partition=real_distribution(*args).log_partition - 50,
        ),
    )
    with pytest.raises(ArithmeticError, match="below 0"):
        exact_landscape(criterion, scorer, dataset.true_mask)
    monkeypatch.setattr(
        experiment_exact, "exact_distribution", real_distribution
    )
    real_minimisers = experiment_exact.exact_minimisers
    monkeypatch.setattr(
        experiment_exact,
        "exact_minimisers",
        lambda *args, **kwargs: replace(
            real_minimisers(*args, **kwargs),
            loss=real_minimisers(*args, **kwargs).loss + 1,
        ),
    )
    with pytest.raises(ArithmeticError, match="listed among"):
        exact_landscape(criterion, scorer, dataset.true_mask)


def test_a_truth_tied_with_equivalent_graphs_is_not_unique():
    """Under the observational score the Markov equivalent graphs of the
    truth tie with it; on dataset 8 it is one of 32 minimisers, on 21 the
    only one."""
    criterion = NAMED["observational"]
    for index, count in ((8, 32), (21, 1)):
        dataset, scorer = _scorer(criterion, False, index)
        found = exact_landscape(criterion, scorer, dataset.true_mask)
        assert found.truth_among and len(found.minimisers) == count
        assert found.count == count
        assert found.truth_unique == (count == 1)
        assert found.pick_success == 1 / count


def _one_edge():
    """Two nodes and the one candidate edge 0 -> 1, whose parent set costs
    2: the empty graph has the loss 0 and the edge the loss 2."""
    return EdgeSpace(2, ((0, 1),)), lambda node, parents: 2.0 * len(parents)


def test_the_loss_of_the_truth_must_be_the_sum_of_its_local_scores():
    """With the edge as the truth, pi(truth) = e^-2 / (1 + e^-2); a
    caller's loss of 20 for it would give e^-20 / (1 + e^-2), and must be
    refused although the truth is no minimiser either way."""
    space, local = _one_edge()
    truth = np.array([True])
    with pytest.raises(ArithmeticError, match="loss 20.0 as the caller"):
        exact_of(space, local, truth, 20.0)
    # Within a tie of 2, so accepted; pi is read from the sum itself.
    found = exact_of(space, local, truth, 2.0 + 1e-9)
    assert found.truth_loss == 2.0
    assert found.truth_probability == pytest.approx(
        np.exp(-2.0) / (1.0 + np.exp(-2.0)), rel=1e-12
    )
    assert not found.truth_among and found.count == 1
    assert found.pick_success == 0.0


def test_the_probability_of_a_truth_far_above_the_minimum_keeps_its_log():
    """An edge that costs 800: pi(truth) = e^-800 / (1 + e^-800) is 0 as a
    float, its logarithm -800 - ln(1 + e^-800) = -800 is kept."""
    space = EdgeSpace(2, ((0, 1),))
    found = exact_of(
        space, lambda node, parents: 800.0 * len(parents), [True], 800.0
    )
    assert found.truth_probability == 0.0
    assert found.log_truth_probability == -800.0
    # Near the minimum both agree.
    space, local = _one_edge()
    found = exact_of(space, local, np.array([True]), 2.0)
    assert found.log_truth_probability == pytest.approx(
        -2.0 - np.log1p(np.exp(-2.0)), rel=1e-15
    )
    assert found.truth_probability == np.exp(found.log_truth_probability)


def test_a_flat_landscape_is_counted_beyond_the_list():
    """Every one of the 29 281 DAGs on five nodes ties under a constant
    local score: they are counted, 1024 of them listed, and a truth that
    is not listed is still a minimiser by its loss."""
    space = full_space(5)
    dags = enumerated_dags(space)
    found = exact_of(space, lambda node, parents: 0.5, dags[0], 2.5)
    assert found.count == len(dags) == 29281
    assert len(found.minimisers) == 1024
    assert len(dag_rows(dags, found.minimisers)) == 1024
    codes = {tuple(row) for row in found.minimisers}
    truth = next(row for row in dags if tuple(row) not in codes)
    found = exact_of(space, lambda node, parents: 0.5, truth, 2.5)
    assert found.truth_among and not found.truth_unique
    assert found.pick_success == 1 / len(dags)
    assert found.log_relative == pytest.approx(np.log(len(dags)), rel=1e-12)
    np.testing.assert_allclose(
        found.edge_probabilities, dags.mean(axis=0), rtol=1e-12
    )


def test_a_whole_list_without_a_tied_truth_is_an_error(monkeypatch):
    """When every minimiser is listed, a truth tied with the minimum must
    be one of them; a list that lost it means the listing and the loss of
    the truth read other numbers."""
    space, _ = _one_edge()
    real = experiment_exact.exact_minimisers

    def without_the_empty_graph(*args, **kwargs):
        found = real(*args, **kwargs)
        assert found.count == 2
        return replace(found, masks=np.ones((1, 1), dtype=bool), count=1)

    monkeypatch.setattr(
        experiment_exact, "exact_minimisers", without_the_empty_graph
    )
    with pytest.raises(ArithmeticError, match="is not listed among"):
        exact_of(space, lambda node, parents: 0.0, np.array([False]), 0.0)
