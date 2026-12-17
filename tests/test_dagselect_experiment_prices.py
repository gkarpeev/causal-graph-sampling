"""Experiment 4 and the priced loss that every experiment reads.

The priced loss must add the price once per edge in each of its forms.
The exact minima of experiment 4 must follow from an enumeration of all
DAGs with the datasets and the scoring stream of the experiment the
datasets come from, and agree with experiment 1 where both have the
criterion. The multiplier c* must be tuned on the tuning datasets of the
literature baselines, by their rule.
"""

import importlib.util
from dataclasses import replace
from pathlib import Path
from types import SimpleNamespace

import numpy as np
import pytest

from dagselect import (
    baselines,
    experiment_exact,
    experiment_prices,
    experiment_search_task,
)
from dagselect.data import UNKNOWN
from dagselect.experiment import (
    FAMILIES,
    SCORING,
    Condition,
    build_dataset,
    dataset_digest,
    stream,
)
from dagselect.experiment_criteria import (
    CRITERIA,
    EDGE_PRICE,
    FITTED,
    NO_PRIOR,
    OWN_SHIFT,
    SCALED_PRICE,
    CriteriaConfig,
    Criterion,
    mean_edge_price,
    priced,
    run_criteria,
)
from dagselect.experiment_criteria import SEED as CRITERIA_SEED
from dagselect.experiment_metrics import (
    dag_rows,
    edge_prices,
    enumerated_dags,
    graph_losses,
    incoming_edges,
    local_table,
    minimisers,
    structure_scores,
    tied,
)
from dagselect.experiment_prices import (
    DEFAULT_MULTIPLIER,
    MEASURES,
    SCORES,
    TUNING_DATASETS,
    TUNING_MULTIPLIERS,
    TUNING_SEED,
    PricesConfig,
    coefficient_error,
    condition_number,
    exact_measures,
    price_criterion,
    price_name,
    prices_config,
    prices_task,
    prices_tuning_config,
    run_prices,
    stability_name,
    with_hidden,
)
from dagselect.experiment_prices_tables import (
    TuningPoint,
    agreement,
    choose_multiplier,
    chosen_multipliers,
    prices_tables,
    tuning_summary,
)
from dagselect.experiment_search import SEED as SEARCH_SEED
from dagselect.experiment_search import search_condition
from dagselect.experiment_tables import RANK_SUMS_NOTE, markdown
from dagselect.graphs import random_dag
from dagselect.scm import make_dataset, random_scm
from dagselect.scoring import POOLED, DagScorer, ScoreOptions

ROOT = Path(__file__).resolve().parents[1]
SMALL = 4
KNOWN = (
    Condition("base", nodes=SMALL),
    Condition("α=2", "alpha", nodes=SMALL, alpha=2.0),
)
# The name experiment 1 gives the base condition with hidden targets.
NAMED = (Condition("hidden", "hidden", nodes=SMALL, hidden=True),)
SMALL_MULTIPLIERS = (0.5, 1.0, 2.0, 4.0)


def _criteria(*names):
    found = {criterion.name: criterion for criterion in CRITERIA}
    return tuple(found[name] for name in names)


def small_config(**settings):
    settings = {"multipliers": SMALL_MULTIPLIERS, **settings}
    return prices_config(CRITERIA_SEED, KNOWN, 2, NAMED, **settings)


@pytest.fixture(scope="module")
def prices_run():
    config = small_config()
    return config, run_prices(config, 1)


@pytest.fixture(scope="module")
def criteria_run():
    config = CriteriaConfig(
        datasets=2,
        conditions=KNOWN + NAMED,
        criteria=_criteria(
            "observational",
            "observational + W λ=1",
            "pooled",
            "pooled + W λ=1",
            "pooled + γ=ln(m)/2",
            "pooled + γ fitted",
            "regime",
            "regime + W λ=1",
            "regime + γ=ln(m)/2",
        ),
    )
    return config, run_criteria(config, 1)


def _dataset(nodes=SMALL, index=0, observational=300, seed=7):
    rng = np.random.default_rng(seed)
    scm = random_scm(nodes, 0.6, rng)
    return make_dataset(
        scm, rng, observational=observational, interventional=100
    )


# ---------------------------------------------------------------------
# The priced loss


def test_the_tuning_constants_are_those_of_the_baselines():
    assert TUNING_SEED == baselines.TUNING_SEED
    assert TUNING_DATASETS == baselines.TUNING_DATASETS
    assert TUNING_MULTIPLIERS == baselines.PENALTIES
    assert dict(baselines.DEFAULTS["gies"])["penalty"] == DEFAULT_MULTIPLIER


def test_a_criterion_refuses_a_price_it_cannot_have():
    with pytest.raises(ValueError, match="must be positive"):
        Criterion("free", sparsity=SCALED_PRICE, added_price=-1.0)
    with pytest.raises(ValueError, match="only a scaled edge price"):
        Criterion("doubled twice", sparsity=EDGE_PRICE, added_price=1.0)
    with pytest.raises(ValueError, match="is not one of"):
        Criterion("unknown", sparsity="price")
    Criterion("cheap", sparsity=SCALED_PRICE, added_price=-0.75)


@pytest.mark.parametrize(
    ("sparsity", "added", "multiple"),
    [
        (NO_PRIOR, 0.0, 0.0),
        (EDGE_PRICE, 0.0, 1.0),
        (SCALED_PRICE, -0.75, -0.75),
        (SCALED_PRICE, 2.0, 2.0),
    ],
)
def test_the_priced_loss_adds_the_price_once_per_edge(
    sparsity, added, multiple
):
    dataset = _dataset()
    options = ScoreOptions(data=POOLED)
    criterion = Criterion("c", options, sparsity=sparsity, added_price=added)
    scorer = DagScorer(dataset, options, np.random.default_rng(0))
    score = priced(criterion, scorer)
    gamma = float(np.mean(edge_prices(scorer)))
    assert score.gamma == gamma
    assert score.weight == multiple * gamma
    space = dataset.space
    dags = enumerated_dags(space)
    plain = graph_losses(local_table(scorer), space, dags)
    expected = plain + multiple * gamma * dags.sum(axis=1)
    np.testing.assert_array_equal(score.losses(dags), expected)
    np.testing.assert_allclose(
        graph_losses(score.table(), space, dags), expected, rtol=1e-12
    )
    rng = np.random.default_rng(1)
    for _ in range(10):
        mask = random_dag(space, rng, 0.5)
        assert tied(score.loss(mask), expected[dag_rows(dags, mask)[0]])
    table = score.table()
    for node in range(space.node_count):
        parents = [p for p in range(space.node_count) if p != node]
        for code in range(1 << len(parents)):
            chosen = tuple(p for b, p in enumerate(parents) if code >> b & 1)
            alone = scorer.local(node, chosen).total
            value = alone + multiple * gamma * len(chosen)
            assert score.local(node, chosen) == pytest.approx(value, rel=1e-15)
            assert table[node, code] == pytest.approx(value, rel=1e-15)


def test_a_fitted_price_and_a_scorer_of_other_options_are_refused():
    dataset = _dataset()
    scorer = DagScorer(dataset, ScoreOptions(), np.random.default_rng(0))
    fitted = Criterion("fitted", sparsity=FITTED, fitted_to="observational")
    with pytest.raises(ValueError, match="no loss on one dataset"):
        priced(fitted, scorer)
    with pytest.raises(ValueError, match="the scorer has options"):
        priced(Criterion("pooled", ScoreOptions(data=POOLED)), scorer)


# ---------------------------------------------------------------------
# Experiment 4 on small graphs


def test_the_configuration_refuses_what_it_cannot_run():
    with pytest.raises(ValueError, match="not a plain score"):
        small_config(scores=("pooled + γ fitted",))
    with pytest.raises(ValueError, match="not a plain score"):
        small_config(scores=("pooled + W λ=1",))
    with pytest.raises(ValueError, match="must be positive"):
        small_config(multipliers=(0.0, 1.0))
    with pytest.raises(ValueError, match="one size of graph"):
        PricesConfig(
            seed=1,
            conditions=(Condition(nodes=4), Condition("other", nodes=5)),
            datasets=1,
        )
    # Hiding the targets of a condition that hides them already would
    # list its datasets twice.
    with pytest.raises(ValueError, match="hides them"):
        with_hidden(KNOWN + NAMED)


def test_hidden_conditions_hide_the_targets_of_the_same_rows():
    config = small_config()
    names = [condition.name for condition in config.conditions]
    assert names == ["base", "α=2", "hidden", "α=2, hidden targets"]
    assert [c.hidden for c in config.conditions] == [False] * 2 + [True] * 2
    for known, hidden in ((0, 2), (1, 3)):
        first = build_dataset(
            "random", config.seed, 0, config.conditions[known]
        )
        second = build_dataset(
            "random", config.seed, 0, config.conditions[hidden]
        )
        assert {regime.kind for regime in second.interventional} == {UNKNOWN}
        for one, other in zip(first.regimes, second.regimes):
            np.testing.assert_array_equal(one.samples, other.samples)


def test_a_run_does_not_depend_on_the_workers(prices_run):
    config, (arrays, record) = prices_run
    pooled, pooled_record = run_prices(config, 2)
    assert record == pooled_record
    assert record["failures"] == [] and record["refusals"] == []
    assert arrays.keys() == pooled.keys()
    for name in arrays:
        np.testing.assert_array_equal(arrays[name], pooled[name], name)


def test_every_criterion_saw_the_rebuilt_dataset(prices_run):
    config, (arrays, _) = prices_run
    for row, number in enumerate(arrays["condition"]):
        dataset = build_dataset(
            config.family,
            config.seed,
            int(arrays["index"][row]),
            config.conditions[number],
        )
        assert arrays["digest"][row] == dataset_digest(dataset)
        np.testing.assert_array_equal(
            arrays["true_mask"][row], dataset.true_mask
        )


def test_a_refused_score_is_skipped_and_a_lost_dataset_fails(monkeypatch):
    """A refusal leaves its criteria flagged as skipped with every measure
    missing, the other criteria computed; a dataset that cannot be built
    leaves every criterion flagged as failed, with one failure."""
    config = small_config(stability=False)
    regime = price_criterion("regime", 1.0).options
    build = experiment_prices.scorer_or_refusal

    def refusing(dataset, options, rng):
        if options == regime:
            return None, "no variance per regime here"
        return build(dataset, options, rng)

    monkeypatch.setattr(experiment_prices, "scorer_or_refusal", refusing)
    result = prices_task(config, (0, 0))
    # The regime score on rows centred by regime has the options of the
    # regime score, so a scorer that refuses them refuses both scores.
    refused = np.array([c.options == regime for c in config.criteria])
    assert [c.name for c, no in zip(config.criteria, refused) if no] == [
        price_name(score, multiplier)
        for score in ("regime", "regime, own shift")
        for multiplier in SMALL_MULTIPLIERS
    ]
    np.testing.assert_array_equal(result.values["skipped"], refused)
    assert not result.values["failed"].any() and not result.failures
    assert [r.variant for r in result.refusals] == [
        c.name for c in config.criteria if c.options == regime
    ]
    for name in MEASURES:
        assert np.isnan(result.values[name][refused]).all(), name
        assert np.isfinite(result.values[name][~refused]).all(), name

    def lost(*arguments):
        raise ValueError("no rows to draw")

    monkeypatch.setattr(experiment_prices, "build_dataset", lost)
    result = prices_task(config, (1, 0))
    assert result.values["failed"].all()
    assert not result.values["skipped"].any() and not result.refusals
    assert [(f.task, f.variant) for f in result.failures] == [
        ((1, 0), "dataset")
    ]
    assert "no rows to draw" in result.failures[0].cause
    assert result.values["digest"] == ""
    for name in MEASURES:
        assert np.isnan(result.values[name]).all(), name


def test_the_measures_refuse_a_scorer_of_other_data():
    dataset, other = _dataset(), _dataset(seed=8)
    criterion = price_criterion("pooled", 2.0)
    scorer = DagScorer(dataset, criterion.options, np.random.default_rng(0))
    with pytest.raises(ValueError, match="The scorer saw dataset"):
        exact_measures(criterion, scorer, other, dataset_digest(other))


def _hand_made(monkeypatch, dataset, local, shift=0.0):
    """Let ``exact_measures`` read the local score ``local`` and, as the
    loss of a whole graph, the sum of it over the nodes plus ``shift``."""
    space = dataset.space

    def loss(mask):
        sets = enumerate(space.parent_sets(mask))
        return sum(local(node, parents) for node, parents in sets) + shift

    score = SimpleNamespace(local=local, loss=loss, gamma=0.5)
    monkeypatch.setattr(experiment_prices, "priced", lambda *_: score)


def test_the_measures_are_means_over_tied_minimisers(monkeypatch):
    """The empty graph and the graph 0 -> 1 tie on a hand-made score: the
    edge count and the distance are means over both."""
    dataset = _dataset()
    space = dataset.space

    def local(node, parents):
        free = not parents or (node, parents) == (1, (0,))
        return 0.0 if free else 1.0 + len(parents)

    _hand_made(monkeypatch, dataset, local)
    criterion = price_criterion("pooled", 1.0)
    scorer = DagScorer(dataset, criterion.options, np.random.default_rng(0))
    found = exact_measures(criterion, scorer, dataset, dataset_digest(dataset))
    adjacency = np.zeros((SMALL, SMALL), dtype=bool)
    adjacency[0, 1] = True
    tied_graphs = np.array([np.zeros(space.size, bool), space.mask(adjacency)])
    assert (found["minimisers"], found["minimum"]) == (2, 0.0)
    assert found["edges"] == 0.5
    distances = [
        structure_scores(space, mask, dataset.true_mask)["hamming"]
        for mask in tied_graphs
    ]
    assert found["hamming"] == pytest.approx(np.mean(distances))
    assert any(np.array_equal(found["first"], mask) for mask in tied_graphs)


def test_minimisers_beyond_the_list_are_counted(monkeypatch):
    """A constant local score ties every DAG on four nodes; with a list
    cut at eight the count is still that of all of them, and the means
    are over the eight listed."""
    dataset = _dataset()
    dags = enumerated_dags(dataset.space)
    _hand_made(monkeypatch, dataset, lambda node, parents: 1.5)
    real = experiment_exact.exact_minimisers
    listed = []

    def cut(*args, **kwargs):
        found = real(*args, **{**kwargs, "limit": 8})
        listed.append(found.masks)
        return found

    monkeypatch.setattr(experiment_exact, "exact_minimisers", cut)
    criterion = price_criterion("pooled", 1.0)
    scorer = DagScorer(dataset, criterion.options, np.random.default_rng(0))
    found = exact_measures(criterion, scorer, dataset, dataset_digest(dataset))
    assert (found["minimisers"], found["listed"]) == (len(dags), 8)
    assert found["among"] == 1.0
    assert found["edges"] == pytest.approx(listed[0].sum(axis=1).mean())


def test_the_measures_check_the_loss_of_the_truth(monkeypatch):
    """The truth is the only minimiser of a hand-made score; a loss of the
    whole graph that is not the sum of the local scores the programmes
    read is an error."""
    dataset = _dataset()
    truth = dataset.space.parent_sets(dataset.true_mask)

    def local(node, parents):
        return 0.0 if parents == truth[node] else 1.0 + len(parents)

    criterion = price_criterion("pooled", 1.0)
    scorer = DagScorer(dataset, criterion.options, np.random.default_rng(0))
    digest = dataset_digest(dataset)
    _hand_made(monkeypatch, dataset, local)
    found = exact_measures(criterion, scorer, dataset, digest)
    assert (found["minimisers"], found["listed"], found["among"]) == (1, 1, 1)
    assert found["truth_loss"] == 0.0
    _hand_made(monkeypatch, dataset, local, shift=1.0)
    with pytest.raises(
        ArithmeticError,
        match="loss 1.0 as the caller sums it and 0.0 from the local scores",
    ):
        exact_measures(criterion, scorer, dataset, digest)


def _centred(dataset):
    """The dataset with the rows of every regime minus their own mean."""
    return replace(
        dataset,
        regimes=tuple(
            replace(regime, samples=regime.samples - regime.samples.mean(0))
            for regime in dataset.regimes
        ),
    )


def test_exact_minima_follow_from_an_enumeration(prices_run):
    """Every stored measure of every criterion follows from the loss of
    every DAG, computed here with a fresh scorer on the scoring stream of
    experiment 1 and with the price c - 1 times gamma_0 added per edge:
    the minimisers and, from pi(G) ~ exp(-J(G)) over all of them, ln Z_rel,
    pi of the truth and the probability of every edge. A score that
    experiment 1 takes with its own shift per regime reads every regime
    centred by its own mean, centred here."""
    config, (arrays, _) = prices_run
    multiple = {
        price_name(score, c): c - 1.0
        for score in config.scores + config.priced_only
        for c in config.multipliers
    }
    multiple.update({stability_name(score): 0.0 for score in config.scores})
    centred = {
        price_name(score, c)
        for score in config.scores + config.priced_only
        for c in config.multipliers
        if _criteria(score)[0].shift == OWN_SHIFT
    }
    assert centred, "the part has no score with its own shift per regime"
    for row, number in enumerate(arrays["condition"]):
        index = int(arrays["index"][row])
        dataset = build_dataset(
            "random", CRITERIA_SEED, index, config.conditions[number]
        )
        space = dataset.space
        dags = enumerated_dags(space)
        truth = dag_rows(dags, dataset.true_mask)[0]
        for column, criterion in enumerate(config.criteria):
            scorer = DagScorer(
                _centred(dataset) if criterion.name in centred else dataset,
                criterion.options,
                stream(CRITERIA_SEED, "random", index, SCORING),
            )
            gamma = float(np.mean(edge_prices(scorer)))
            losses = graph_losses(local_table(scorer), space, dags)
            losses = losses + multiple[criterion.name] * gamma * dags.sum(1)
            best = minimisers(losses)
            found = {name: arrays[name][row, column] for name in MEASURES}
            assert found["minimisers"] == found["listed"] == best.sum()
            assert found["among"] == best[truth]
            assert tied(found["minimum"], losses.min())
            assert tied(found["truth_loss"], losses[truth])
            assert found["gamma"] == gamma
            assert found["edges"] == pytest.approx(dags[best].sum(1).mean())
            np.testing.assert_array_equal(
                arrays["first"][row, column], dags[best][0]
            )
            assert found["local_evaluations"] == SMALL * (1 << (SMALL - 1))
            assert found["parameter_error"] == pytest.approx(
                coefficient_error(scorer, dataset, dags[best][0]), rel=1e-12
            )
            relative = np.exp(-(losses - losses.min()))
            np.testing.assert_allclose(
                found["log_relative"], np.log(relative.sum()), atol=1e-10
            )
            pi = relative / relative.sum()
            np.testing.assert_allclose(
                found["truth_probability"], pi[truth], atol=1e-10
            )
            np.testing.assert_allclose(
                found["log_truth_probability"],
                -(losses[truth] - losses.min()) - np.log(relative.sum()),
                atol=1e-10,
            )
            np.testing.assert_allclose(
                arrays["edge_probabilities"][row, column],
                pi @ dags,
                atol=1e-10,
            )


def test_the_price_moves_the_minimisers(prices_run):
    """A higher price never gives a minimiser with more edges."""
    config, (arrays, _) = prices_run
    for score in config.scores:
        columns = [
            [c.name for c in config.criteria].index(price_name(score, m))
            for m in config.multipliers
        ]
        edges = arrays["edges"][:, columns]
        assert np.all(np.diff(edges, axis=1) <= 1e-12)


def test_coefficient_error_is_in_the_units_of_the_data():
    dataset = _dataset(observational=200_000)
    scorer = DagScorer(dataset, ScoreOptions(), np.random.default_rng(0))
    truth = dataset.true_mask
    samples = dataset.regimes[0].samples
    fitted = np.zeros((SMALL, SMALL))
    for node in range(SMALL):
        parents = np.flatnonzero(dataset.true_adjacency[:, node])
        if len(parents):
            design = np.column_stack(
                [samples[:, parents], np.ones(len(samples))]
            )
            solution = np.linalg.lstsq(design, samples[:, node], rcond=None)
            fitted[parents, node] = solution[0][:-1]
    pairs = ~np.eye(SMALL, dtype=bool)
    expected = np.sqrt(np.mean((fitted - dataset.true_weights)[pairs] ** 2))
    found = coefficient_error(scorer, dataset, truth)
    assert found == pytest.approx(expected, rel=1e-6)
    # With this many rows the fit is close to the generating weights in
    # the units of the standardised data.
    assert found < 0.01
    empty = np.zeros_like(truth)
    assert coefficient_error(scorer, dataset, empty) == pytest.approx(
        np.sqrt(np.mean(dataset.true_weights[pairs] ** 2))
    )


def test_condition_number_of_the_parent_sets():
    dataset = _dataset()
    space = dataset.space
    samples = dataset.regimes[0].samples
    centred = samples - samples.mean(axis=0)
    adjacency = np.zeros((SMALL, SMALL), dtype=bool)
    adjacency[[0, 1], 3] = True
    adjacency[0, 2] = True
    gram = centred[:, [0, 1]].T @ centred[:, [0, 1]]
    assert condition_number(dataset, space.mask(adjacency)) == pytest.approx(
        np.linalg.cond(gram)
    )
    assert condition_number(dataset, np.zeros(space.size, bool)) == 1.0
    adjacency[1, 3] = False
    assert condition_number(dataset, space.mask(adjacency)) == 1.0


def test_the_condition_number_does_not_move_with_the_mean_of_the_data():
    """The fit has an intercept, so what conditions the coefficients is the
    Gram matrix of the centred parents. Stored data have mean 0 in regime
    0 by their standardisation; shifted data must give the same number."""
    dataset = _dataset()
    adjacency = np.zeros((SMALL, SMALL), dtype=bool)
    adjacency[[0, 1], 3] = True
    mask = dataset.space.mask(adjacency)
    first = dataset.regimes[0]
    shifted = replace(first, samples=first.samples + [5.0, -3.0, 2.0, 7.0])
    moved = replace(dataset, regimes=(shifted,) + dataset.regimes[1:])
    assert condition_number(moved, mask) == pytest.approx(
        condition_number(dataset, mask), rel=1e-9
    )


def test_agreement_with_experiment_1(prices_run, criteria_run):
    config, (arrays, record) = prices_run
    earlier_config, (earlier, earlier_record) = criteria_run
    prices = (arrays, record, config)
    criteria = (earlier, earlier_record, earlier_config)
    table = agreement(prices, criteria)
    assert table.columns == ["criterion", "base", "α=2", "hidden"]
    compared = [row[0] for row in table.rows]
    assert compared == [
        "observational ×1",
        "pooled ×1",
        "pooled ×2",
        "regime ×1",
        "regime ×2",
        "observational + W λ=1",
        "pooled + W λ=1",
        "regime + W λ=1",
    ]
    assert table.notes[1].endswith(
        "not compared: observational ×2; regime, own shift ×1; regime, own "
        "shift ×2."
    )
    names = [criterion.name for criterion in config.criteria]
    column = names.index("pooled ×2")
    for name, value in (("among", 1.0), ("minimisers", 5.0)):
        changed = dict(arrays)
        changed[name] = arrays[name].copy()
        if arrays[name][0, column] == value:
            value = 0.0
        changed[name][0, column] = value
        with pytest.raises(ValueError, match=f"{name} differs"):
            agreement((changed, record, config), criteria)
    changed = dict(arrays, digest=arrays["digest"].copy())
    changed["digest"][1] = "0" * 16
    with pytest.raises(ValueError, match="the datasets differ"):
        agreement((changed, record, config), criteria)
    changed = dict(arrays, failed=arrays["failed"].copy())
    changed["failed"][0, column] = True
    with pytest.raises(
        ValueError, match="pooled ×2, base, dataset 0: failed in experiment 4"
    ):
        agreement((changed, record, config), criteria)
    other = replace(earlier_config, seed=earlier_config.seed + 1)
    with pytest.raises(ValueError, match="other seeds"):
        agreement(prices, (earlier, earlier_record, other))


def test_the_tables_are_built_and_check_experiment_1(prices_run, criteria_run):
    config, (arrays, record) = prices_run
    earlier_config, (earlier, earlier_record) = criteria_run
    tuning = prices_tuning_config(
        KNOWN[0], 1, NAMED, multipliers=SMALL_MULTIPLIERS[:3]
    )
    tuned = run_prices(tuning, 1)
    tables = prices_tables(
        {"e4tune_n4": (*tuned, tuning)},
        {"e4_n4": (arrays, record, config)},
        (earlier, earlier_record, earlier_config),
    )
    titles = [table.title for table in tables]
    assert any(title.startswith("E4 against E1") for title in titles)
    assert any("same graph under every alpha" in t for t in titles)
    assert all(markdown(table) for table in tables)
    alone = prices_tables({}, {"e4_n4": (arrays, record, config)})
    assert any(t.title.endswith("not checked") for t in alone)
    assert any("(no tuning part)" in row[0] for row in alone[0].rows)


# ---------------------------------------------------------------------
# The choice of c*


def _points(*values, failures=None):
    """``TuningPoint``s on 30 datasets from (c, share, distance), with the
    failed datasets of each when given."""
    failures = failures or [0] * len(values)
    return [
        TuningPoint(*value, failed, 30)
        for value, failed in zip(values, failures, strict=True)
    ]


def test_the_tuning_rule_is_that_of_the_baselines():
    # The largest share wins.
    assert (
        choose_multiplier(
            _points(
                (0.25, 0.2, 3), (0.5, 0.9, 3), (1.0, 0.5, 3), (4.0, 0.1, 3)
            )
        )
        == 0.5
    )
    # Equal shares: the smallest mean distance.
    assert (
        choose_multiplier(
            _points(
                (0.25, 0.9, 2.0),
                (0.5, 0.9, 1.0),
                (1.0, 0.8, 0.0),
                (4.0, 0.9, 3),
            )
        )
        == 0.5
    )
    # Equal shares and distances: the default c = 1.
    assert (
        choose_multiplier(
            _points(
                (0.25, 0.9, 1.0),
                (1.0, 0.9, 1.0),
                (2.0, 0.9, 1.0),
                (4.0, 0.9, 1.0),
            )
        )
        == 1.0
    )
    # Without the default among the best: the first of them in the grid.
    assert (
        choose_multiplier(
            _points(
                (0.25, 0.5, 1.0),
                (0.5, 0.9, 1.0),
                (1.0, 0.8, 1.0),
                (2.0, 0.9, 1.0),
                (4.0, 0.9, 1.0),
            )
        )
        == 0.5
    )
    # A multiplier that failed on every dataset cannot win the tie with
    # one that ran once and missed: both are misses at the largest
    # distance, 6 on four nodes, and c = 1 would win as the default.
    assert (
        choose_multiplier(
            _points((1.0, 0.0, 6.0), (2.0, 0.0, 6.0), failures=[30, 29])
        )
        == 2.0
    )


def test_a_multiplier_at_which_the_score_never_ran_is_not_chosen():
    """The pooled score with known targets failed on every tuning dataset
    at every multiplier but c = 2, where it ran once and missed at the
    largest distance. Every multiplier has the share 0 and the mean
    distance 6, so the tie would go to c = 1, which never ran."""
    config = prices_tuning_config(Condition(nodes=SMALL), datasets=3)
    names = [criterion.name for criterion in config.criteria]
    worst = SMALL * (SMALL - 1) / 2
    arrays = _synthetic(config, {})
    known = arrays["condition"] == 0
    for multiplier in config.multipliers:
        column = names.index(price_name("pooled", multiplier))
        arrays["failed"][known, column] = True
        arrays["among"][known, column] = np.nan
    doubled = names.index(price_name("pooled", 2.0))
    arrays["failed"][0, doubled] = False
    arrays["among"][0, doubled] = 0.0
    arrays["hamming"][0, doubled] = worst
    points = tuning_summary(arrays, config)["pooled", False]
    assert [(point.share, point.distance) for point in points] == [
        (0.0, worst)
    ] * len(config.multipliers)
    assert [point.failures for point in points] == [
        2 if point.multiplier == 2.0 else 3 for point in points
    ]
    chosen = chosen_multipliers(arrays, config, "e4tune_n4")
    assert chosen["pooled", False] == 2.0


def _synthetic(config, right, failed=()):
    """Arrays of a part with three datasets per condition where the truth
    is the unique minimiser exactly where ``right[criterion name]`` (one
    flag per dataset) says so; a miss has one minimiser at distance 2."""
    count, rows = len(config.criteria), 3 * len(config.conditions)
    size = SMALL * (SMALL - 1)
    names = [criterion.name for criterion in config.criteria]
    arrays = {
        "condition": np.repeat(np.arange(len(config.conditions)), 3),
        "index": np.tile(np.arange(3), len(config.conditions)),
        "digest": np.array(["d"] * rows),
        "true_mask": np.zeros((rows, size), dtype=bool),
        "failed": np.zeros((rows, count), dtype=bool),
        "skipped": np.zeros((rows, count), dtype=bool),
        "first": np.zeros((rows, count, size), dtype=bool),
        "edge_probabilities": np.zeros((rows, count, size)),
    }
    arrays.update({name: np.ones((rows, count)) for name in MEASURES})
    arrays["among"][:] = 0.0
    arrays["hamming"][:] = 2.0
    for name, flags in right.items():
        column = names.index(name)
        flags = np.tile(flags, len(config.conditions)).astype(bool)
        arrays["among"][flags, column] = 1.0
        arrays["hamming"][flags, column] = 0.0
    for row, name in failed:
        column = names.index(name)
        arrays["failed"][row, column] = True
        arrays["among"][row, column] = np.nan
    return arrays


def test_a_failure_counts_as_a_miss_and_a_refusal_cannot_be_tuned():
    config = prices_tuning_config(Condition(nodes=SMALL), datasets=3)
    best = price_name("pooled", 0.25)
    arrays = _synthetic(config, {best: [1, 1, 1]}, failed=[(0, best)])
    summary = tuning_summary(arrays, config)
    worst = SMALL * (SMALL - 1) / 2
    point = summary["pooled", False][0]
    assert point.share == pytest.approx(2 / 3)
    assert point.distance == pytest.approx(worst / 3)
    assert (point.failures, point.datasets) == (1, 3)
    # The failed dataset of c = 0.25 is a miss there, but c = 0.25 still
    # has the largest share.
    chosen = chosen_multipliers(arrays, config, "e4tune_n4")
    assert chosen["pooled", False] == 0.25
    assert chosen["regime", True] == 1.0
    arrays["skipped"][0, 0] = True
    with pytest.raises(ValueError, match="refused on a tuning dataset"):
        tuning_summary(arrays, config)


def test_a_score_that_never_ran_has_no_c_star():
    """The pooled score failed on every tuning dataset with known targets
    at every multiplier. Its points then tie as misses and the rule would
    give c = 1, which the tables would show as chosen. Once it runs on
    one dataset at one multiplier, the failures are misses again."""
    config = prices_tuning_config(Condition(nodes=SMALL), datasets=3)
    names = [criterion.name for criterion in config.criteria]
    pooled = [
        names.index(price_name("pooled", multiplier))
        for multiplier in config.multipliers
    ]
    arrays = _synthetic(config, {})
    known = arrays["condition"] == 0
    for column in pooled:
        arrays["failed"][known, column] = True
        arrays["among"][known, column] = np.nan
    message = "pooled with known targets failed on every dataset of the "
    message += "tuning part e4tune_n4 at every multiplier"
    with pytest.raises(ValueError, match=message):
        chosen_multipliers(arrays, config, "e4tune_n4")
    with pytest.raises(ValueError, match=message):
        prices_tables({"e4tune_n4": (arrays, {}, config)}, {})
    # Right on one dataset at c = 2 and failed elsewhere, at the largest
    # distance 6: c = 2 has the largest share, and the table counts the
    # failures of every point.
    doubled = names.index(price_name("pooled", 2.0))
    arrays["failed"][0, doubled] = False
    arrays["among"][0, doubled] = 1.0
    arrays["hamming"][0, doubled] = 0.0
    chosen = chosen_multipliers(arrays, config, "e4tune_n4")
    assert chosen["pooled", False] == 2.0
    (table,) = [
        t
        for t in prices_tables({"e4tune_n4": (arrays, {}, config)}, {})
        if "chosen on" in t.title
    ]
    row = next(r for r in table.rows if r[:2] == ["pooled", "known"])
    assert row[table.columns.index("c=2")] == "0.333 / 4.00 [2 failed]"
    assert row[table.columns.index("c=1")] == "0.000 / 6.00 [3 failed]"
    assert row[-1] == "2"
    # A dataset that could not be built is stored as failed by every
    # criterion, and the note says how the choice counts it.
    assert any(
        "could not be built counts as a failed run of every score at every "
        "multiplier"
        in note
        and "the tuning of the genetic algorithms leaves out instead a "
        "dataset without an exact reference"
        in note
        for note in table.notes
    )


def test_a_tuning_part_has_one_condition_per_kind_of_targets():
    """Two conditions with known targets would give two c* for one key."""
    config = prices_config(
        TUNING_SEED,
        KNOWN,
        3,
        NAMED,
        multipliers=TUNING_MULTIPLIERS,
        stability=False,
    )
    with pytest.raises(ValueError, match="one condition with known targets"):
        tuning_summary(_synthetic(config, {}), config)


def test_the_tables_take_c_star_from_the_tuning_part():
    """The tuning datasets favour c = 0.5 and the evaluation datasets
    c = 4: c* and its row must come from the tuning part."""
    tuning = prices_tuning_config(Condition(nodes=SMALL), datasets=3)
    tuned = _synthetic(
        tuning,
        {price_name(score, 0.5): [1, 1, 1] for score in SCORES},
    )
    evaluation = prices_config(CRITERIA_SEED, KNOWN, 3, NAMED)
    right = {price_name(score, 4.0): [1, 1, 1] for score in SCORES}
    right.update({price_name(score, 0.5): [1, 0, 0] for score in SCORES})
    right.update({stability_name(score): [1, 0, 0] for score in SCORES})
    stored = _synthetic(evaluation, right)
    tables = prices_tables(
        {"e4tune_n4": (tuned, {}, tuning)},
        {"e4_n4": (stored, {}, evaluation)},
    )
    assert tables[0].rows[0][-1] == "0.5"
    main = next(t for t in tables if t.title.endswith("unique minimiser"))
    row = next(r for r in main.rows if r[0].startswith("pooled ×c*"))
    assert row[0] == "pooled ×c* (c* = 0.5 known, 0.5 hidden)"
    assert row[1:] == ["0.333"] * len(evaluation.conditions)
    curve = next(t for t in tables if "against the multiplier" in t.title)
    assert curve.rows[0][-1] == "0.5"


def test_the_measure_tables_on_a_hand_made_part():
    """Rows 0-2 hold the base condition, 3-5 alpha = 2, 6-8 and 9-11 the
    same with hidden targets, datasets 0, 1, 2 in each."""
    config = prices_config(CRITERIA_SEED, KNOWN, 3, NAMED)
    names = [criterion.name for criterion in config.criteria]
    stable = stability_name("pooled")
    stored = _synthetic(config, {stable: [1, 1, 0]})
    # On base dataset 1, W ties two graphs, the truth one of them.
    stored["minimisers"][1, names.index(stable)] = 2.0
    plain = names.index(price_name("pooled", 1.0))
    # Under alpha = 2 the first minimiser of dataset 0 is another graph.
    stored["first"][3, plain, 0] = True
    stored["parameter_error"][:3, plain] = [0.1, 0.2, 0.6]
    stored["condition_number"][:3, plain] = [1.0, 2.0, 10.0]
    tables = prices_tables({}, {"e4_n4": (stored, {}, config)})

    def cell(word, row, column):
        table = next(t for t in tables if word in t.title)
        found = next(r for r in table.rows if r[0].startswith(row))
        return found[table.columns.index(column)]

    assert cell("same graph", "pooled ×1", "base / α=2") == "0.667"
    assert cell("same graph", "pooled ×1", "hidden / α=2, hidden targets") == (
        "1.000"
    )
    assert cell("coefficients", "pooled ×1", "base") == "0.300"
    assert cell("condition number", "pooled ×1", "base") == "2.00"
    # W has the truth as its only minimiser on base dataset 0, tied on 1.
    assert cell("unique minimiser", stable, "base") == "0.333"
    assert cell("drawn at random", stable, "base") == "0.500"
    assert cell("among the minimisers", stable, "base") == "0.667"
    assert cell("number of tied minimisers", stable, "base") == "1.33"
    assert cell("number of tied minimisers", stable, "α=2") == "1.00"
    # On the unique outcome W is right on one dataset where the doubled
    # price is not; the tie on dataset 1 counts as a miss.
    assert cell("McNemar of W", f"{stable} against", "base") == "1:0 p=1"
    assert cell("McNemar of W", f"{stable} against", "α=2") == "2:0 p=0.5"


def test_the_tables_of_pi_on_a_hand_made_part():
    """Every truth has edge 0 alone and pi gives it probability 1, except
    pi of the plain pooled score on base datasets 0, 1, 2: 0.9, 0.6 and
    1/2 up to a rounding error. Every other edge has probability 0."""
    config = prices_config(CRITERIA_SEED, KNOWN, 3, NAMED)
    names = [criterion.name for criterion in config.criteria]
    plain = names.index(price_name("pooled", 1.0))
    stored = _synthetic(config, {})
    stored["true_mask"][:, 0] = True
    stored["edge_probabilities"][:, :, 0] = 1.0
    stored["edge_probabilities"][:3, plain, 0] = [0.9, 0.6, 0.5 + 1e-13]
    stored["truth_probability"][:3, plain] = [0.5, 0.25, 0.0]
    tables = prices_tables({}, {"e4_n4": (stored, {}, config)})

    def cell(words, row, column):
        table = next(t for t in tables if words in t.title)
        found = next(r for r in table.rows if r[0].startswith(row))
        return found[table.columns.index(column)]

    assert cell("π of the generating graph", "pooled ×1", "base") == "0.2500"
    assert cell("above 1/2", "pooled ×1", "base") == "0.667"
    assert cell("above 1/2", "pooled ×1", "α=2") == "1.000"
    # 3 datasets of 12 candidate edges: Brier (0.1² + 0.4² + 0.5²) / 36;
    # the calibration error (0.1 + 0.4 + 0.5) / 36 from three bins of one
    # edge each, the bin at 0 being exact.
    expected = "0.0117 / 0.0278"
    assert cell("of π against the generating graph", "pooled ×1", "base") == (
        expected
    )
    curve = next(t for t in tables if "of π against the multiplier" in t.title)
    row = next(r for r in curve.rows if r[:2] == ["pooled", "base"])
    assert row[curve.columns.index("c=1")] == expected
    assert row[curve.columns.index("W λ=1")] == "0.0000 / 0.0000"
    row = next(r for r in curve.rows if r[:2] == ["pooled", "α=2"])
    assert row[curve.columns.index("c=1")] == "0.0000 / 0.0000"
    # A failed criterion has no pi, and its run counts as no success; one
    # that ran must have pi.
    stored["failed"][0, plain] = True
    stored["edge_probabilities"][0, plain] = np.nan
    tables = prices_tables({}, {"e4_n4": (stored, {}, config)})
    assert cell("above 1/2", "pooled ×1", "base") == "0.333 [1 failed]"
    stored["failed"][0, plain] = False
    with pytest.raises(ValueError, match="variant that ran is missing"):
        prices_tables({}, {"e4_n4": (stored, {}, config)})


def test_the_regime_score_against_the_pooled_score_counts_ties_fairly():
    """Rows 0-2 hold the base condition with known targets and rows 6-8
    the same rows hidden. The regime score with hidden targets is right
    on datasets 0 and 1; the pooled score with known targets is right on
    0, ties two graphs with the truth among them on 1 and fails on 2."""
    config = prices_config(CRITERIA_SEED, KNOWN, 3, NAMED)
    names = [criterion.name for criterion in config.criteria]
    regime = names.index(price_name("regime", 2.0))
    pooled = names.index(price_name("pooled", 2.0))
    stored = _synthetic(config, {})
    stored["among"][[6, 7], regime] = 1.0
    stored["hamming"][[6, 7], regime] = 0.0
    stored["among"][[0, 1], pooled] = 1.0
    stored["minimisers"][1, pooled] = stored["listed"][1, pooled] = 2.0
    stored["hamming"][[0, 1], pooled] = [0.0, 1.0]
    stored["failed"][2, pooled] = True
    stored["among"][2, pooled] = np.nan
    tables = prices_tables({}, {"e4_n4": (stored, {}, config)})
    (cross,) = [t for t in tables if "against the pooled score" in t.title]
    base = cross.columns.index("base / hidden")
    # McNemar pairs dataset 2 too, the failed run a wrong answer against
    # the miss of the regime score; the signed-rank tests pair the two
    # datasets where both finished: on dataset 1 the regime score has the
    # higher pick, 1 against 1/2, and the smaller distance, 0 against 1.
    assert [row[base] for row in cross.rows] == [
        "1:0 p=1 [0 / 1 failed]",
        "1.000 / 0.750 1:0 (ranks 1:0) p=1 (exact) [2]",
        "0.00 / 0.50 1:0 (ranks 1:0) p=1 (exact) [2]",
    ]
    alpha = cross.columns.index("α=2 / α=2, hidden targets")
    assert [row[alpha] for row in cross.rows] == [
        "0:0 p=1",
        "0.000 / 0.000 0:0 (ranks 0:0) p=1 (no pair differs)",
        "2.00 / 2.00 0:0 (ranks 0:0) p=1 (no pair differs)",
    ]
    assert "random pick" in cross.rows[1][0]
    assert "Hamming" in cross.rows[2][0]
    assert any("a tie with the truth as a miss" in n for n in cross.notes)
    assert RANK_SUMS_NOTE in cross.notes


# ---------------------------------------------------------------------
# The parts of the paper


def _runner():
    path = ROOT / "scripts" / "run_q1_experiment.py"
    spec = importlib.util.spec_from_file_location("run_q1_experiment", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_the_parts_read_the_datasets_of_experiments_1_and_3(monkeypatch):
    """The parts of experiment 4 on 8 and 10 nodes take the datasets of
    experiment 3. Dataset 0 is built here by the task of each experiment
    and the two must be one; where the parts of both are stored, their
    digests of every dataset must agree. A stored digest is never
    compared with one computed here: the data of a part carry the
    rounding of the machine that computed it."""
    runner = _runner()
    parts = {
        part: config for part, config, _ in runner.EXPERIMENTS["e4"]["full"]
    }
    searches = {
        part: config for part, config, _ in runner.EXPERIMENTS["e3"]["full"]
    }
    criteria = CriteriaConfig()
    small = parts["e4_n5"]
    assert (small.seed, small.datasets) == (criteria.seed, criteria.datasets)
    designs = [replace(c, name="", factor="") for c in small.conditions]
    for condition in criteria.conditions:
        assert condition in small.conditions
        assert designs.count(replace(condition, name="", factor="")) == 1
    assert len(small.conditions) == 16
    assert sum(condition.hidden for condition in small.conditions) == 8

    class Built(BaseException):
        """Carries the dataset a task built past ``attempt``, which catches
        every ``Exception``, and stops the task there."""

    def built(module, task, config, key):
        def stop(*arguments):
            raise Built(build_dataset(*arguments))

        monkeypatch.setattr(module, "build_dataset", stop)
        with pytest.raises(Built) as found:
            task(config, key)
        return found.value.args[0]

    stored = ROOT / "results" / "q1"
    for nodes in (8, 10):
        config = parts[f"e4_n{nodes}"]
        assert (config.seed, config.datasets) == (SEARCH_SEED, 100)
        for hidden in (False, True):
            part = f"e3_n{nodes}_" + ("hidden" if hidden else "known")
            search = searches[part]
            condition = search_condition(nodes, hidden)
            assert search.condition == condition
            assert condition in config.conditions
            column = config.conditions.index(condition)
            priced = built(experiment_prices, prices_task, config, (column, 0))
            searched = built(
                experiment_search_task,
                experiment_search_task.search_task,
                search,
                (0,),
            )
            assert dataset_digest(priced) == dataset_digest(searched)
            files = stored / f"{part}.npz", stored / f"e4_n{nodes}.npz"
            if not all(path.exists() for path in files):
                continue
            with np.load(files[0]) as e3, np.load(files[1]) as e4:
                # One digest per method that ran on a dataset of experiment
                # 3, one per dataset and condition in experiment 4.
                theirs = {
                    index: set(row) - {""}
                    for index, row in zip(
                        e3["index"].tolist(), e3["digest"].tolist()
                    )
                }
                rows = e4["condition"] == column
                ours = dict(
                    zip(
                        e4["index"][rows].tolist(), e4["digest"][rows].tolist()
                    )
                )
            assert ours.keys() == theirs.keys() and any(theirs.values())
            assert all(
                digests == {ours[index]}
                for index, digests in theirs.items()
                if digests
            )
        kinds = {(c.kind, c.hidden) for c in config.conditions}
        assert kinds == {
            (kind, hidden) for kind in ("noise", "do") for hidden in (0, 1)
        }


def test_the_tuning_parts_read_the_datasets_of_the_baselines():
    parts = {
        part: config for part, config, _ in _runner().EXPERIMENTS["e4"]["full"]
    }
    evaluation_seeds = {parts[f"e4_n{n}"].seed for n in (5, 8, 10)}
    assert baselines.TUNING_SEED not in evaluation_seeds
    first = {5: CriteriaConfig().conditions[0]}
    first.update({nodes: search_condition(nodes) for nodes in (8, 10)})
    for nodes, condition in first.items():
        config = parts[f"e4tune_n{nodes}"]
        assert config.seed == baselines.TUNING_SEED
        assert config.datasets == baselines.TUNING_DATASETS
        assert config.multipliers == baselines.PENALTIES
        assert not config.stability
        known, hidden = config.conditions
        assert known == condition
        assert hidden.hidden
        assert replace(hidden, name="", factor="") == replace(
            condition, name="", factor="", hidden=True
        )


def _restricted(dataset, admissible):
    return replace(
        dataset, admissible=admissible, true_adjacency=None, true_weights=None
    )


def test_the_price_of_an_edge_leaves_out_nodes_without_candidate_parents():
    """A node that can have no parent pays no price, so it does not lower
    the mean; with every node open the price is the mean over all."""
    dataset = _dataset()
    # Interventions on nodes 0 and 2 alone: the pooled score fits a node on
    # the rows that do not intervene on it, 400 or 500, so the prices of
    # the nodes differ.
    dataset = replace(
        dataset, regimes=dataset.regimes[:2] + dataset.regimes[3:4]
    )
    criterion = price_criterion("pooled", 2.0)
    admissible = ~np.eye(SMALL, dtype=bool)
    admissible[:, 0] = False
    # Node 1 keeps a single candidate parent, and pays the price of it.
    admissible[:, 1] = False
    admissible[2, 1] = True
    scorer = DagScorer(
        _restricted(dataset, admissible),
        criterion.options,
        np.random.default_rng(0),
    )
    prices = edge_prices(scorer)
    candidates = [len(into) for into in incoming_edges(scorer.space)]
    assert candidates == [0, 1, 3, 3]
    assert prices[1] != prices[2:].mean()
    assert mean_edge_price(scorer) == prices[1:].mean()
    assert mean_edge_price(scorer) > prices.mean()
    assert priced(criterion, scorer).gamma == mean_edge_price(scorer)
    whole = DagScorer(dataset, criterion.options, np.random.default_rng(0))
    assert mean_edge_price(whole) == edge_prices(whole).mean()
    closed = DagScorer(
        _restricted(dataset, np.zeros((SMALL, SMALL), dtype=bool)),
        criterion.options,
        np.random.default_rng(0),
    )
    with pytest.raises(ValueError, match="no edge to price"):
        mean_edge_price(closed)


def test_every_registered_space_lets_each_node_have_a_parent():
    """``mean_edge_price`` averages ``edge_prices`` over the nodes that
    can have a parent; on the spaces of experiments 1 and 4 that is every
    node, so their price is the mean over every node, as it was before
    the definition left out the other nodes."""
    runner = _runner()
    configs = [config for _, config, _ in runner.EXPERIMENTS["e1"]["full"]]
    for mode in ("full", "quick"):
        configs += [config for _, config, _ in runner.EXPERIMENTS["e4"][mode]]
    sizes = set()
    for config in configs:
        for condition in config.conditions:
            space = FAMILIES[config.family].space(condition)
            into = incoming_edges(space)
            assert len(into) == space.node_count
            assert all(len(edges) for edges in into), condition.name
            sizes.add(space.node_count)
    assert sizes == {5, 6, 8, 10}
