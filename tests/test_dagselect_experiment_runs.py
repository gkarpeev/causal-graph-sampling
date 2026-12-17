"""End-to-end runs of the experiments at a small size.

Each experiment runs on a few small datasets, once in this process and
once in a pool of two workers, and must give the same arrays apart from
the measured seconds. Every variant must have seen the dataset that a
fresh build of the same index gives. The fingerprint must name what
changed when a stored part is stale, and the list of hashed sources must
be the import closure of the experiment's module.
"""

import ast
import json
import shutil
from dataclasses import replace
from pathlib import Path

import numpy as np
import pytest
from scipy.optimize import minimize_scalar

from dagselect import experiment, experiment_criteria
from dagselect.data import DO, NOISE, OBSERVATIONAL, Dataset, Regime
from dagselect.experiment import (
    SCORING,
    SOURCE_ROOT,
    Condition,
    Family,
    build_dataset,
    complete_space,
    dataset_digest,
    fingerprint,
    is_current,
    load_part,
    run_part,
    save_part,
    stream,
)
from dagselect.experiment_criteria import (
    CRITERIA,
    STORED,
    CriteriaConfig,
    compact,
    criteria_tasks,
    expanded,
    run_criteria,
)
from dagselect.experiment_metrics import (
    dag_rows,
    edge_prices,
    enumerated_dags,
    graph_losses,
    local_table,
    mcnemar,
    minimisers,
)
from dagselect.experiment_prices import PricesConfig, prices_task, prices_tasks
from dagselect.experiment_sampling import MEASURES as SAMPLING_MEASURES
from dagselect.experiment_sampling import (
    SamplingConfig,
    priced_sampling_config,
    run_sampling,
)
from dagselect.experiment_search import (
    LONGER_METHODS,
    SECOND_CAP,
    SearchConfig,
    evaluation_config,
    longer_config,
    search_config,
    tuning_config,
)
from dagselect.experiment_search import MEASURES as SEARCH_MEASURES
from dagselect.experiment_search_task import run_search_experiment
from dagselect.experiment_tables import (
    criteria_tables,
    markdown,
    sampling_tables,
    search_tables,
    second_search_tables,
)
from dagselect.scoring import POOLED, DagScorer
from graphmh import gibbs_distribution

SMALL = 4


def _criteria(*names):
    found = {criterion.name: criterion for criterion in CRITERIA}
    return tuple(found[name] for name in names)


def criteria_config(**settings):
    return CriteriaConfig(
        datasets=2,
        conditions=(
            Condition("base", nodes=SMALL),
            Condition("α=2", "alpha", nodes=SMALL, alpha=2.0),
            Condition("hidden", "hidden", nodes=SMALL, hidden=True),
        ),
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
            "regime + γ fitted",
        ),
        **settings,
    )


def sampling_config(**settings):
    return SamplingConfig(
        datasets=1,
        condition=Condition(nodes=SMALL),
        checkpoints=(20, 40),
        **settings,
    )


def search_configs():
    return [
        search_config(SMALL, 48, datasets=1, checkpoints=2),
        search_config(6, 48, hidden=True, datasets=1, checkpoints=2),
    ]


def _without_seconds(arrays, measures):
    arrays = dict(arrays)
    times = np.array(arrays["measures"], dtype=float)
    times[..., measures.index("seconds")] = np.nan
    arrays["measures"] = times
    if "effects_seconds" in arrays:
        arrays["effects_seconds"] = np.full(
            arrays["effects_seconds"].shape, np.nan
        )
    return arrays


def _assert_same(first, second):
    assert first.keys() == second.keys()
    for name in first:
        np.testing.assert_array_equal(first[name], second[name], err_msg=name)


@pytest.fixture(scope="module")
def criteria_runs():
    config = criteria_config()
    return config, run_criteria(config, 1), run_criteria(config, 2)


@pytest.fixture(scope="module")
def sampling_runs():
    config = sampling_config()
    return config, run_sampling(config, 1), run_sampling(config, 2)


@pytest.fixture(scope="module")
def priced_sampling_runs():
    """Experiment 2 on the criteria without W, targets known and hidden,
    on the datasets of ``criteria_config``."""
    conditions = criteria_config().conditions
    found = {}
    for hidden, condition in ((False, conditions[0]), (True, conditions[2])):
        config = priced_sampling_config(
            hidden, datasets=1, condition=condition, checkpoints=(20, 40)
        )
        found[hidden] = config, run_sampling(config, 1)
    return found


@pytest.fixture(scope="module")
def search_runs():
    return [
        (config, run_search_experiment(config, 1))
        for config in search_configs()
    ]


@pytest.fixture(scope="module")
def second_runs():
    """The second version of experiment 3 on graphs of 6 nodes with
    hidden targets: the tuning, the evaluation configured from it and the
    longer run, each as (config, (arrays, record))."""
    # The largest population of the grids, 100, must fit the budget.
    settings = {"datasets": 2, "checkpoints": 2}
    tuning = tuning_config(6, 128, True, datasets=1, checkpoints=2)
    tuned = run_search_experiment(tuning, 1)
    evaluation = evaluation_config(
        6, 128, True, (tuned[0], tuning), **settings
    )
    longer = longer_config(6, 128, True, **settings)
    return {
        "tuning": (tuning, tuned),
        "evaluation": (evaluation, run_search_experiment(evaluation, 1)),
        "longer": (longer, run_search_experiment(longer, 1)),
    }


def test_criteria_run_does_not_depend_on_the_workers(criteria_runs):
    _, (arrays, record), (pooled, pooled_record) = criteria_runs
    _assert_same(arrays, pooled)
    assert record == pooled_record
    assert record["failures"] == [] and record["refusals"] == []


def test_sampling_run_does_not_depend_on_the_workers(sampling_runs):
    _, (arrays, record), (pooled, pooled_record) = sampling_runs
    assert record["failures"] == [] and pooled_record["failures"] == []
    _assert_same(
        _without_seconds(arrays, SAMPLING_MEASURES),
        _without_seconds(pooled, SAMPLING_MEASURES),
    )


def test_search_run_does_not_depend_on_the_workers(search_runs):
    config, (arrays, record) = search_runs[1]
    pooled, pooled_record = run_search_experiment(config, 2)
    assert record["failures"] == [] and pooled_record["failures"] == []
    _assert_same(
        _without_seconds(arrays, SEARCH_MEASURES),
        _without_seconds(pooled, SEARCH_MEASURES),
    )


def test_the_locally_balanced_chain_counts_what_its_proposal_scores(
    sampling_runs,
):
    """Proposal and chain share one Tracker, so the neighbours a locally
    balanced proposal scores to weigh its moves count as evaluated: in as
    many steps, far more graphs than a uniform chain evaluates."""
    config, (arrays, _), _ = sampling_runs
    names = [sampler.name for sampler in config.samplers]
    evaluated = arrays["measures"][..., SAMPLING_MEASURES.index("evaluated")]
    balanced = evaluated[:, names.index("MH locally balanced"), 0]
    uniform = evaluated[:, names.index("MH uniform"), 0]
    assert np.all(balanced > 2 * uniform)


def test_the_priced_samplers_target_the_distribution_of_the_criteria_run(
    criteria_runs, priced_sampling_runs
):
    """The exact target of a criterion with its price is the pi of
    experiment 1 on the same dataset, up to the order in which the price
    is added; the weights estimate only improves as the sampler sees more
    graphs."""
    criteria, (arrays, _), _ = criteria_runs
    names = [criterion.name for criterion in criteria.criteria]
    for hidden, (config, (sampled, record)) in priced_sampling_runs.items():
        assert record["failures"] == []
        number = 2 if hidden else 0
        (criterion,) = config.targets
        row = np.flatnonzero(
            (arrays["condition"] == number) & (arrays["index"] == 0)
        )[0]
        np.testing.assert_allclose(
            sampled["exact_marginals"][0],
            arrays["edge_marginals"][row, names.index(criterion.name)],
            rtol=1e-9,
            atol=1e-300,
        )
        measures = sampled["measures"][0]
        outside = measures[..., SAMPLING_MEASURES.index("tv_weights")]
        # pi of every DAG sums to 1 up to rounding.
        assert np.all((outside >= 0) & (outside <= 1 + 1e-12))
        assert np.all(np.diff(outside, axis=1) <= 1e-15)
        evaluated = measures[..., SAMPLING_MEASURES.index("evaluated")]
        dags = measures[..., SAMPLING_MEASURES.index("evaluated_dags")]
        soft = [sampler.all_graphs for sampler in config.samplers]
        np.testing.assert_array_equal(
            evaluated[~np.array(soft)], dags[~np.array(soft)]
        )
        assert np.all(dags <= evaluated)


def _rebuilt_digest(config, condition, index):
    return dataset_digest(
        build_dataset(config.family, config.seed, int(index), condition)
    )


def test_every_criterion_saw_the_rebuilt_dataset(criteria_runs):
    """Each scorer's data is checked against the task's dataset in the
    run (a mismatch fails the criterion), and the stored digest is that
    of a fresh build of the same index."""
    config, (arrays, record), _ = criteria_runs
    assert record["failures"] == []
    for row, condition in enumerate(arrays["condition"]):
        expected = _rebuilt_digest(
            config, config.conditions[condition], arrays["index"][row]
        )
        assert arrays["digest"][row] == expected


def test_every_sampler_and_search_saw_the_rebuilt_dataset(
    sampling_runs, search_runs, second_runs
):
    config, (arrays, _), _ = sampling_runs
    for row, index in enumerate(arrays["index"]):
        expected = _rebuilt_digest(config, config.condition, index)
        assert set(arrays["digest"][row]) == {expected}
    for config, (arrays, _) in search_runs + list(second_runs.values()):
        for row, index in enumerate(arrays["index"]):
            expected = _rebuilt_digest(config, config.condition, index)
            assert set(arrays["digest"][row]) == {expected}


def test_conditions_share_the_scm_and_hidden_targets_share_the_rows():
    config = criteria_config()
    base, alpha, hidden = config.conditions
    for index in range(3):
        first, second, third = (
            build_dataset("random", config.seed, index, condition)
            for condition in (base, alpha, hidden)
        )
        np.testing.assert_array_equal(first.true_mask, second.true_mask)
        for known, unknown in zip(first.regimes, third.regimes):
            np.testing.assert_array_equal(known.samples, unknown.samples)
        assert {regime.kind for regime in third.interventional} == {"unknown"}
    one = build_dataset("random", config.seed, 0, base)
    other_index = build_dataset("random", config.seed, 1, base)
    other_seed = build_dataset("random", config.seed + 1, 0, base)
    assert dataset_digest(one) != dataset_digest(other_index)
    assert dataset_digest(one) != dataset_digest(other_seed)


def test_samplers_target_the_distribution_of_the_criteria_run(
    criteria_runs, sampling_runs
):
    """Experiment 2 reuses the base datasets and the resampling weights
    of experiment 1, so its exact targets are the same distributions."""
    criteria, (arrays, _), _ = criteria_runs
    sampling, (sampled, _), _ = sampling_runs
    assert sampling.seed == criteria.seed
    names = [criterion.name for criterion in criteria.criteria]
    for row in range(len(sampled["index"])):
        index, target = sampled["index"][row], sampled["target"][row]
        base = np.flatnonzero(
            (arrays["condition"] == 0) & (arrays["index"] == index)
        )[0]
        column = names.index(sampling.targets[target].name)
        np.testing.assert_allclose(
            sampled["exact_marginals"][row],
            arrays["edge_marginals"][base, column],
            rtol=1e-12,
        )


def test_stored_outcomes_follow_from_recomputed_local_tables(
    criteria_runs,
):
    """For every criterion without a prior or with the doubled price, the
    stored outcome and the number of minimisers follow from a local table
    computed again here from a fresh build of the dataset and a fresh
    scorer, with the mean of ln(m_i)/2 added per edge for the price."""
    config, (arrays, _), _ = criteria_runs
    space = complete_space(config.conditions[0])
    dags = enumerated_dags(space)
    outcomes = expanded(arrays)
    multiple = {"none": 0.0, "edge price": 1.0}
    checked = set()
    for row, number in enumerate(arrays["condition"]):
        index = int(arrays["index"][row])
        dataset = build_dataset(
            config.family, config.seed, index, config.conditions[number]
        )
        truth = dag_rows(dags, dataset.true_mask)[0]
        for column, criterion in enumerate(config.criteria):
            if criterion.sparsity not in multiple:
                continue
            checked.add(criterion.sparsity)
            scorer = DagScorer(
                dataset,
                criterion.options,
                stream(config.seed, config.family, index, SCORING),
            )
            prices = edge_prices(scorer)
            if criterion.options.data != POOLED:
                # Regime 0 alone: every node pays ln(m_0)/2 for a parent.
                rows = dataset.regimes[0].size
                np.testing.assert_allclose(prices, np.log(rows) / 2)
            losses = graph_losses(local_table(scorer), space, dags)
            losses += (
                multiple[criterion.sparsity]
                * prices.mean()
                * (dags.sum(axis=1))
            )
            best = minimisers(losses)
            assert arrays["minimisers"][row, column] == best.sum()
            assert outcomes["among"][row, column] == best[truth]
            unique = float(best[truth] and best.sum() == 1)
            assert outcomes["unique"][row, column] == unique
            assert outcomes["random_pick"][row, column] == (
                best[truth] / best.sum()
            )
            # On small data the price often leaves the minimisers as they
            # are; pi moves with every loss, so a missing or doubled price
            # shows here.
            probabilities = gibbs_distribution(losses)
            np.testing.assert_allclose(
                arrays["p_truth"][row, column],
                probabilities[truth],
                rtol=1e-12,
            )
            excess = losses - losses.min()
            np.testing.assert_allclose(
                arrays["log_p_truth"][row, column],
                -excess[truth] - np.log(np.exp(-excess).sum()),
                rtol=1e-12,
            )
            np.testing.assert_allclose(
                arrays["edge_marginals"][row, column],
                probabilities @ dags,
                rtol=1e-12,
                atol=1e-300,
            )
    assert checked == set(multiple)


def test_stored_arrays_are_compact_and_exact(criteria_runs):
    _, (arrays, _), _ = criteria_runs
    assert set(arrays) == set(STORED)
    for name, dtype in STORED.items():
        assert arrays[name].dtype == np.dtype(dtype), name
    # A value that the smaller dtype would round is refused.
    rounded = dict(arrays, among=np.full(arrays["among"].shape, 1 / 3))
    with pytest.raises(ValueError, match="among does not fit float16"):
        compact(rounded)


def test_tables_of_all_experiments_are_built(
    criteria_runs, sampling_runs, search_runs
):
    config, (arrays, record), _ = criteria_runs
    tables = criteria_tables(arrays, record, config)
    first = tables[0]
    assert first.rows[0][0] == "observational"
    base = arrays["condition"] == 0
    unique = expanded(arrays)["unique"]
    assert first.rows[0][1] == f"{unique[base, 0].mean():.3f}"
    # The configuration has the doubled and the fitted price of the
    # pooled and the regime score only.
    pairs = next(t for t in tables if "W against the price" in t.title)
    assert [row[0] for row in pairs.rows] == [
        f"{score} + W λ=1 against {score} + {price}"
        for score in ("pooled", "regime")
        for price in ("γ=ln(m)/2", "γ fitted")
    ]
    # The regime score with the targets hidden against the pooled score
    # with them known, on the same rows of the base condition.
    (cross,) = [t for t in tables if "hidden targets against" in t.title]
    assert cross.columns[1:] == ["base / hidden"]
    names = [criterion.name for criterion in config.criteria]
    hidden = arrays["condition"] == 2
    test = mcnemar(
        unique[hidden, names.index("regime + γ=ln(m)/2")] == 1,
        unique[base, names.index("pooled + γ=ln(m)/2")] == 1,
    )
    assert cross.rows[0][1].startswith(
        f"{test.first_only}:{test.second_only} "
    )
    # gamma is fitted, and its edges counted, where the criterion it is
    # fitted to ran.
    (fitted,) = [t for t in tables if "fitted sparsity weight" in t.title]
    criteria = {criterion.name: criterion for criterion in config.criteria}
    conditions = [condition.name for condition in config.conditions]
    assert len(fitted.rows) == len(record["fitted"]) == 2 * len(conditions)
    for row in fitted.rows:
        column = names.index(row[0])
        reference = names.index(criteria[row[0]].fitted_to)
        ran = arrays["condition"] == conditions.index(row[1])
        ran &= ~arrays["failed"][:, column] & ~arrays["failed"][:, reference]
        ran &= ~arrays["skipped"][:, reference]
        edges = arrays["edges"][ran]
        assert row[3:6] == [
            f"{edges[:, reference].mean():.2f}",
            f"{edges[:, column].mean():.2f}",
            int(ran.sum()),
        ]
    config, (arrays, record), _ = sampling_runs
    assert sampling_tables(arrays, record, config)
    loaded = {
        f"part {number}": (arrays, record, config)
        for number, (config, (arrays, record)) in enumerate(search_runs)
    }
    tables = search_tables(loaded)
    assert all(markdown(table) for table in tables)


def test_tables_of_the_second_version_are_built(second_runs):
    parts = {
        role: {f"{role} part": (arrays, record, config)}
        for role, (config, (arrays, record)) in second_runs.items()
    }
    tables = second_search_tables(**parts)
    assert all(markdown(table) for table in tables)
    titles = [table.title for table in tables]
    assert titles[0].startswith("E3 v2: settings of the genetic algorithms")
    assert any("H2" in title for title in titles)
    longer = next(t for t in tables if "the samplers with B=128" in t.title)
    assert [row[0] for row in longer.rows] == [
        method.name for method in LONGER_METHODS
    ]


def test_every_method_spends_the_budget_unless_the_cap_stops_it(
    search_runs, second_runs
):
    """In every version a run ends at B evaluated graphs exactly, or
    earlier at the cap of proposals, and the trace never passes B."""
    for config, (arrays, record) in search_runs + list(second_runs.values()):
        assert config.cap == SECOND_CAP and record["failures"] == []
        measures = arrays["measures"]
        evaluations = measures[..., SEARCH_MEASURES.index("evaluations")]
        capped = measures[..., SEARCH_MEASURES.index("capped")] == 1
        proposals = measures[..., SEARCH_MEASURES.index("proposals")]
        assert np.all(evaluations[~capped] == config.budget)
        assert np.all(evaluations[capped] < config.budget)
        assert np.all(proposals[capped] >= config.cap * config.budget)


def test_the_longer_run_repeats_the_shorter_up_to_its_budget(second_runs):
    """Same datasets, starts and streams: up to B evaluations the run
    with four times the budget is the run with budget B, so its best
    loss at every checkpoint up to B is the same."""
    shorter, (short, _) = second_runs["evaluation"]
    longer, (long, _) = second_runs["longer"]
    mark = longer.marks.index(shorter.budget)
    assert longer.marks[: mark + 1] == shorter.marks
    names = [method.name for method in shorter.methods]
    capped = SEARCH_MEASURES.index("capped")
    for number, method in enumerate(longer.methods):
        other = names.index(method.name)
        assert method == shorter.methods[other]
        # A shorter run stopped by the cap before B would end earlier.
        assert not short["measures"][:, other, capped].any()
        np.testing.assert_array_equal(
            long["best"][:, number, : mark + 1], short["best"][:, other]
        )


def test_search_stays_within_the_budget(search_runs):
    for config, (arrays, _) in search_runs:
        measures = arrays["measures"]
        evaluations = measures[..., SEARCH_MEASURES.index("evaluations")]
        hits = measures[..., SEARCH_MEASURES.index("hit_evaluations")]
        best = measures[..., SEARCH_MEASURES.index("best_loss")]
        assert np.all(evaluations <= config.budget)
        assert np.all(hits <= config.budget + 1)
        np.testing.assert_array_equal(arrays["best"][..., -1], best)
        # The reference is the exact minimum: no method finds a lower loss,
        # and one that reaches it reaches it at its first hit.
        reference = arrays["reference"][:, None]
        assert np.all((best > reference) | (hits <= config.budget))
        covered = measures[..., SEARCH_MEASURES.index("covered")]
        np.testing.assert_array_equal(arrays["covered"][..., -1], covered)
        # A share far below the smallest double is stored as 0.
        assert np.all((covered >= 0) & (covered <= 1))


def _broken_build(seed, index, condition):
    if index == 1:
        raise ValueError("broken dataset")
    return experiment.random_dataset(seed, index, condition)


def test_a_refused_design_is_skipped_with_the_reason():
    """Ten minibatches of a 33-row regime leave too few rows per batch:
    the scorer refuses, and the criterion is skipped, not failed."""
    config = CriteriaConfig(
        datasets=1,
        conditions=(
            Condition(nodes=SMALL, observational=100, interventional=33),
        ),
        criteria=_criteria("observational + KS λ=1", "observational"),
    )
    arrays, record = run_criteria(config, 1)
    np.testing.assert_array_equal(arrays["skipped"], [[True, False]])
    assert not arrays["failed"].any() and record["failures"] == []
    (refusal,) = record["refusals"]
    assert refusal["variant"] == "observational + KS λ=1"
    assert "10 batches of 33 rows" in refusal["cause"]
    unique = expanded(arrays)["unique"]
    assert np.isnan(unique[0, 0]) and unique[0, 1] >= 0
    tables = criteria_tables(arrays, record, config)
    assert tables[4].rows[_row_of(config, "KS")][1] == "n/a"
    skipped = tables[-1]
    assert skipped.rows == [[refusal["variant"], refusal["cause"], 1]]


def _row_of(config, word):
    return next(
        row
        for row, criterion in enumerate(config.criteria)
        if word in criterion.name
    )


def test_failures_are_counted_with_their_cause(monkeypatch):
    monkeypatch.setitem(
        experiment.FAMILIES,
        "random",
        Family(1, _broken_build, complete_space),
    )
    real_table = experiment_criteria.local_table

    def no_pooled_table(scorer):
        if scorer.options.data == POOLED:
            raise RuntimeError("no pooled table")
        return real_table(scorer)

    monkeypatch.setattr(experiment_criteria, "local_table", no_pooled_table)
    config = criteria_config()
    arrays, record = run_criteria(config, 1)
    broken = arrays["index"] == 1
    assert arrays["failed"][broken].all()
    pooled = [
        column
        for column, criterion in enumerate(config.criteria)
        if criterion.options.data == POOLED
    ]
    assert arrays["failed"][~broken][:, pooled].all()
    assert not arrays["failed"][~broken][:, : pooled[0]].any()
    causes = {(item["variant"], item["cause"]) for item in record["failures"]}
    assert any(
        variant == "dataset" and cause.startswith("ValueError: broken")
        for variant, cause in causes
    )
    assert any(
        variant == "pooled + W λ=1" and "no pooled table" in cause
        for variant, cause in causes
    )
    counted = len(config.conditions) * (1 + len(pooled))
    assert len(record["failures"]) == counted
    tables = criteria_tables(arrays, record, config)
    failures = next(t for t in tables if t.title.startswith("Failures"))
    assert sum(row[2] for row in failures.rows) == counted
    # A value computed from fewer datasets than the condition has shows
    # their number.
    assert tables[0].rows[0][1].endswith("[1]")


def test_a_stale_part_is_refused_with_what_changed(tmp_path, monkeypatch):
    root = tmp_path / "src"
    config = criteria_config()
    for name in config.sources:
        (root / name).parent.mkdir(parents=True, exist_ok=True)
        shutil.copy(SOURCE_ROOT / name, root / name)
    monkeypatch.setattr(experiment, "SOURCE_ROOT", root)
    arrays = {"values": np.arange(float(config.stored_rows))}
    save_part(tmp_path, "part", arrays, {"failures": []}, fingerprint(config))
    loaded, record = load_part(tmp_path, "part", config)
    np.testing.assert_array_equal(loaded["values"], arrays["values"])
    assert is_current(tmp_path, "part", config)
    with pytest.raises(ValueError, match="the configuration"):
        load_part(tmp_path, "part", replace(config, datasets=3))
    changed = root / "dagselect" / "scoring.py"
    changed.write_text(changed.read_text() + "\n# changed\n")
    assert not is_current(tmp_path, "part", config)
    with pytest.raises(ValueError, match="dagselect/scoring.py"):
        load_part(tmp_path, "part", config)


def test_a_source_changed_during_a_run_is_reported(tmp_path, monkeypatch):
    root = tmp_path / "src"
    config = criteria_config()
    for name in config.sources:
        (root / name).parent.mkdir(parents=True, exist_ok=True)
        shutil.copy(SOURCE_ROOT / name, root / name)
    monkeypatch.setattr(experiment, "SOURCE_ROOT", root)

    def compute(config, workers, say):
        changed = root / "dagselect" / "stability.py"
        changed.write_text(changed.read_text() + "\n# changed\n")
        return {"values": np.zeros(1)}, {"failures": []}

    with pytest.raises(RuntimeError, match="dagselect/stability.py"):
        run_part(tmp_path, "part", config, compute, 1)
    with pytest.raises(ValueError, match="stale"):
        load_part(tmp_path, "part", config)


def _save(directory, config, values):
    save_part(
        directory,
        "part",
        {"values": values},
        {"failures": []},
        fingerprint(config),
    )


def test_a_part_is_current_only_with_the_archive_it_was_saved_with(
    tmp_path,
):
    """New arrays beside the record of an earlier run of the same
    configuration, a truncated archive, a record without the digest of
    its archive and an archive without one row per task are not current,
    and loading them is an error that names the part."""
    config = criteria_config()
    rows = config.stored_rows
    assert rows == len(criteria_tasks(config)) == 6
    archive, record = tmp_path / "part.npz", tmp_path / "part.json"

    def refused(match):
        assert not is_current(tmp_path, "part", config)
        with pytest.raises(ValueError, match=match):
            load_part(tmp_path, "part", config)

    _save(tmp_path, config, np.zeros(rows))
    assert is_current(tmp_path, "part", config)
    earlier = record.read_bytes()
    _save(tmp_path, config, np.ones(rows))
    record.write_bytes(earlier)
    refused(r"part.npz is not the archive \S*part.json was written with")
    _save(tmp_path, config, np.zeros(rows))
    whole = archive.read_bytes()
    archive.write_bytes(whole[: len(whole) // 2])
    refused("part.npz is not the archive")
    _save(tmp_path, config, np.zeros(rows))
    stored = json.loads(record.read_text(encoding="utf-8"))
    assert stored["shapes"] == {"values": [rows]}
    del stored["archive_sha256"]
    record.write_text(json.dumps(stored), encoding="utf-8")
    refused("part.json has no digest of its archive")
    _save(tmp_path, config, np.zeros(rows - 1))
    refused("part.npz does not hold one row for each of the 6 tasks")
    _save(tmp_path, config, np.zeros(rows))
    arrays, _ = load_part(tmp_path, "part", config)
    np.testing.assert_array_equal(arrays["values"], np.zeros(rows))


def test_a_save_stopped_midway_leaves_the_part_as_it_was(
    tmp_path, monkeypatch
):
    config = criteria_config()
    rows = config.stored_rows
    _save(tmp_path, config, np.zeros(rows))

    def stopped(file, **arrays):
        file.write(b"PK\x03\x04 the first bytes of an archive")
        raise RuntimeError("stopped")

    monkeypatch.setattr(np, "savez_compressed", stopped)
    with pytest.raises(RuntimeError, match="stopped"):
        _save(tmp_path, config, np.ones(rows))
    assert is_current(tmp_path, "part", config)
    arrays, _ = load_part(tmp_path, "part", config)
    np.testing.assert_array_equal(arrays["values"], np.zeros(rows))
    assert sorted(path.name for path in tmp_path.iterdir()) == [
        "part.json",
        "part.npz",
    ]
    # The record of a run cannot hide what identifies its archive.
    with pytest.raises(ValueError, match=r"may not set \['shapes'\]"):
        save_part(tmp_path, "part", {}, {"shapes": {}}, fingerprint(config))


def _imported_files(path):
    """Source files a module imports from this repository, through
    package ``__init__`` files, which only re-export."""
    tree = ast.parse(path.read_text(encoding="utf-8"))
    found = set()
    for node in ast.walk(tree):
        if not isinstance(node, ast.ImportFrom):
            continue
        if node.level == 1:
            parts = [path.parent.name] + node.module.split(".")
        elif node.module.split(".")[0] in ("dagselect", "graphmh"):
            parts = node.module.split(".")
        else:
            continue
        module = SOURCE_ROOT.joinpath(*parts).with_suffix(".py")
        found.add(
            module
            if module.exists()
            else SOURCE_ROOT.joinpath(*parts, "__init__.py")
        )
    return found


def _closure(path):
    seen, waiting = set(), [path]
    while waiting:
        current = waiting.pop()
        if current not in seen:
            seen.add(current)
            waiting.extend(_imported_files(current))
    return {
        str(file.relative_to(SOURCE_ROOT))
        for file in seen
        if file.name != "__init__.py"
    }


@pytest.mark.parametrize(
    ("module", "config"),
    [
        ("experiment_criteria", CriteriaConfig),
        ("experiment_sampling", SamplingConfig),
        ("experiment_search_task", SearchConfig),
        ("experiment_prices", PricesConfig),
    ],
)
def test_fingerprint_hashes_every_imported_source(module, config):
    found = _closure(SOURCE_ROOT / "dagselect" / f"{module}.py")
    assert found == set(config.sources)
    assert "dagselect/experiment_tables.py" not in found


def test_every_hashed_source_exists():
    for config in (CriteriaConfig, SamplingConfig, SearchConfig, PricesConfig):
        for name in config.sources:
            assert Path(SOURCE_ROOT / name).is_file(), name


def test_a_dataset_that_was_not_built_is_out_of_the_true_edges(
    criteria_runs,
):
    """Dataset 0 failed in every condition: it has no true graph, and the
    number of true edges in the title is that of the other datasets."""
    config, (arrays, record), _ = criteria_runs
    broken = {name: np.array(values) for name, values in arrays.items()}
    lost = broken["index"] == 0
    broken["digest"][lost] = ""
    broken["true_mask"][lost] = False
    broken["failed"][lost] = True
    (title,) = [
        table.title
        for table in criteria_tables(broken, record, config)
        if table.title.startswith("E1: edges of the minimiser")
    ]
    edges = arrays["true_mask"].sum(axis=1)
    assert title.endswith(f"(the truth has {edges[~lost].mean():.2f})")
    assert f"{edges[~lost].mean():.2f}" != (
        f"{np.where(lost, 0, edges).mean():.2f}"
    )


# ---------------------------------------------------------------------
# Criteria that read every regime centred by its own mean


def _criterion(name):
    (found,) = [criterion for criterion in CRITERIA if criterion.name == name]
    return found


def _shifted_dataset():
    """x0 -> x1 in three regimes whose means move apart: noise on x0 with
    its mean moved by 3, and noise on x1 with its mean moved by 2, which
    nothing in x0 explains."""
    rng = np.random.default_rng(5)
    regimes = []
    for kind, targets, shift0, shift1, rows in (
        (OBSERVATIONAL, (), 0.0, 0.0, 60),
        (NOISE, (0,), 3.0, 0.0, 40),
        (NOISE, (1,), 0.0, 2.0, 40),
    ):
        x0 = rng.normal(size=rows) + shift0
        x1 = 0.8 * x0 + 0.5 * rng.normal(size=rows) + shift1
        regimes.append(Regime(np.column_stack([x0, x1]), targets, kind))
    return Dataset(("x0", "x1"), regimes, ~np.eye(2, dtype=bool))


def _own_shift_data(dataset, node, parent):
    """min over w of sum_r m_r/2 ln(RSS_r(w) / m_r) with every regime
    centred by its own mean, by a search over the slope: every stationary
    point weighs the slopes of the regimes alone, so the minimum lies
    between the smallest and the largest of them."""
    regimes = [r.samples - r.samples.mean(axis=0) for r in dataset.regimes]

    def loss(slope):
        return sum(
            len(rows)
            / 2
            * np.log(
                np.sum((rows[:, node] - slope * rows[:, parent]) ** 2)
                / len(rows)
            )
            for rows in regimes
        )

    slopes = [
        (rows[:, parent] @ rows[:, node]) / (rows[:, parent] @ rows[:, parent])
        for rows in regimes
    ]
    grid = np.linspace(min(slopes), max(slopes), 4001)
    start = grid[int(np.argmin([loss(slope) for slope in grid]))]
    step = grid[1] - grid[0]
    found = minimize_scalar(
        loss,
        bounds=(start - step, start + step),
        method="bounded",
        options={"xatol": 1e-12},
    )
    return found.fun


def test_a_criterion_with_its_own_shift_reads_every_regime_centred():
    dataset = _shifted_dataset()
    own = _criterion("regime, own shift")
    doubled = _criterion("regime, own shift + γ=ln(m)/2")
    shared = _criterion("regime")
    assert own.options == doubled.options == shared.options

    def scoring():
        return np.random.default_rng(0)

    found = experiment_criteria.fresh_score(own, dataset, scoring)
    local = found.scorer.local(1, (0,))
    assert local.data == pytest.approx(
        _own_shift_data(dataset, 1, 0), abs=1e-7
    )
    # Every regime enters the fit of x1: the price of an edge is that of
    # all 140 rows, and the doubled criterion adds it once more.
    assert local.complexity == pytest.approx(np.log(140) / 2)
    assert found.weight == 0
    assert experiment_criteria.fresh_score(
        doubled, dataset, scoring
    ).weight == pytest.approx(np.log(140) / 2)
    # The shared intercept cannot absorb the shift of x1 alone.
    raw = experiment_criteria.fresh_score(shared, dataset, scoring)
    assert raw.scorer.local(1, (0,)).data > local.data + 1.0
    with pytest.raises(ValueError, match="not centred by its own mean"):
        experiment_criteria.priced(
            own, DagScorer(dataset, own.options, scoring())
        )


def test_the_run_scores_the_own_shift_on_rows_centred_in_each_regime():
    names = ("regime", "regime, own shift", "regime, own shift + γ=ln(m)/2")
    config = CriteriaConfig(
        datasets=2,
        conditions=(Condition("do", "kind", nodes=SMALL, kind=DO),),
        criteria=tuple(_criterion(name) for name in names),
    )
    space = complete_space(config.conditions[0])
    dags = enumerated_dags(space)
    for task in criteria_tasks(config):
        values = experiment_criteria.criteria_task(config, task).values
        assert not values["failed"].any()
        index = task[1]
        dataset = build_dataset(
            config.family, config.seed, index, config.conditions[0]
        )
        truth = dag_rows(dags, dataset.true_mask)[0]
        centred = replace(
            dataset,
            regimes=tuple(
                replace(
                    regime,
                    samples=regime.samples - regime.samples.mean(axis=0),
                )
                for regime in dataset.regimes
            ),
        )
        scorer = DagScorer(
            centred,
            config.criteria[1].options,
            stream(config.seed, config.family, index, SCORING),
        )
        losses = graph_losses(local_table(scorer), space, dags)
        for column, added in ((1, 0.0), (2, 1.0)):
            priced = losses + added * edge_prices(scorer).mean() * dags.sum(1)
            probabilities = gibbs_distribution(priced)
            np.testing.assert_allclose(
                values["p_truth"][column], probabilities[truth], rtol=1e-12
            )
            assert values["minimisers"][column] == minimisers(priced).sum()
        # The do regimes move the means, so the shift changes the loss.
        assert values["p_truth"][0] != values["p_truth"][1]


def test_the_price_experiment_scores_the_own_shift_on_centred_rows():
    """Experiment 4 takes "regime, own shift" at every multiplier, after
    the other criteria, from a scorer of the rows centred in each regime;
    the regime score beside it keeps the shared intercept."""
    config = PricesConfig(
        seed=CriteriaConfig().seed,
        conditions=(Condition("do", "kind", nodes=SMALL, kind=DO),),
        datasets=2,
        scores=("regime",),
        multipliers=(1.0, 2.0),
        stability=False,
    )
    assert [criterion.name for criterion in config.criteria] == [
        "regime ×1",
        "regime ×2",
        "regime, own shift ×1",
        "regime, own shift ×2",
    ]
    space = complete_space(config.conditions[0])
    dags = enumerated_dags(space)
    for task in prices_tasks(config):
        values = prices_task(config, task).values
        assert not values["failed"].any() and not values["skipped"].any()
        index = task[1]
        dataset = build_dataset(
            config.family, config.seed, index, config.conditions[0]
        )
        assert values["digest"] == dataset_digest(dataset)
        truth = dag_rows(dags, dataset.true_mask)[0]
        centred = replace(
            dataset,
            regimes=tuple(
                replace(
                    regime,
                    samples=regime.samples - regime.samples.mean(axis=0),
                )
                for regime in dataset.regimes
            ),
        )
        for rows, columns in ((dataset, (0, 1)), (centred, (2, 3))):
            scorer = DagScorer(
                rows,
                config.criteria[columns[0]].options,
                stream(config.seed, config.family, index, SCORING),
            )
            losses = graph_losses(local_table(scorer), space, dags)
            for column, multiplier in zip(columns, (1.0, 2.0), strict=True):
                added = (multiplier - 1.0) * edge_prices(scorer).mean()
                priced = losses + added * dags.sum(1)
                least = minimisers(priced)
                assert values["minimum"][column] == pytest.approx(
                    priced.min(), rel=1e-12
                )
                assert values["truth_loss"][column] == pytest.approx(
                    priced[truth], rel=1e-12
                )
                assert values["minimisers"][column] == least.sum()
                assert values["among"][column] == least[truth]
        # The do regimes move the means, so the shift changes the loss.
        assert values["truth_loss"][2] != values["truth_loss"][0]
