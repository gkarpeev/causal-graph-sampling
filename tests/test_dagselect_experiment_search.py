"""Choices of experiment 3 that need no search: the tuned setting of a
genetic algorithm, the count of stagnation and the configuration of the
longer run."""

import importlib.util
from dataclasses import replace
from pathlib import Path

import numpy as np
import pytest

from dagselect.experiment import build_dataset
from dagselect.experiment_proposals import INFORMED
from dagselect.experiment_search import (
    CROSSOVER_GRID,
    DIFFUSION_GRID,
    EVALUATION_METHODS,
    GREEDY,
    LONGER_FACTOR,
    LONGER_METHODS,
    MEASURES,
    MH_UNIFORM,
    SECOND_CAP,
    SECOND_METHODS,
    SEED,
    TUNED,
    TUNING_METHODS,
    TUNING_SEED,
    SearchConfig,
    Stagnation,
    evaluation_config,
    longer_config,
    priced_setting,
    priced_tuning_config,
    search_condition,
    search_config,
    tuned_methods,
    tuning_choices,
    tuning_config,
)

BUDGET = 8


def _tuning_part(hits, failed, reference=None):
    """A tuning part with the given evaluations to the first hit per
    setting and dataset (B + 1 = 9 for a miss); a dataset whose
    ``reference`` is NaN lost its exact reference."""
    datasets = len(hits[0])
    methods = (MH_UNIFORM, GREEDY) + CROSSOVER_GRID[:3] + DIFFUSION_GRID[:3]
    config = tuning_config(5, BUDGET, datasets=datasets, methods=methods)
    measures = np.full((datasets, len(methods), len(MEASURES)), np.nan)
    measures[..., MEASURES.index("hit_evaluations")] = np.array(hits).T
    arrays = {
        "measures": measures,
        "failed": np.array(failed).T,
        "reference": np.zeros(datasets)
        if reference is None
        else np.array(reference),
    }
    return arrays, config


HITS = [
    [1, 1, 1, 1],  # MH uniform: not a genetic algorithm
    [1, 1, 1, 1],  # greedy search
    [1, 2, 9, 9],  # hit rate 0.5
    [3, 3, 3, 9],  # 0.75: the crossover setting to choose
    [1, 1, 1, 9],  # 0.75 with a smaller median, but failed on dataset 0
    [2, 2, 9, 9],  # 0.5, median 5.5: the diffusion setting to choose
    [1, 3, 9, 9],  # 0.5, median 6
    [2, 2, 9, 9],  # equal to the first: the order of the grid decides
]
FAILED = [[False] * 4 for _ in HITS]
FAILED[4][0] = True


def test_the_tuning_picks_the_hit_rate_then_the_median_then_the_order():
    arrays, config = _tuning_part(HITS, FAILED)
    assert tuning_choices(arrays, config) == {
        "genetic crossover": 3,
        "genetic diffusion": 5,
    }
    crossover, diffusion = tuned_methods(arrays, config)
    assert crossover == replace(config.methods[3], name=TUNED[crossover.kind])
    assert diffusion == replace(config.methods[5], name=TUNED[diffusion.kind])
    # Without its failure, the fourth setting wins by the median.
    unfailed = [[False] * 4 for _ in HITS]
    arrays, config = _tuning_part(HITS, unfailed)
    assert tuning_choices(arrays, config)["genetic crossover"] == 4


def test_a_dataset_without_its_reference_is_out_of_the_tuning():
    """Every method failed on dataset 4, whose reference failed. Counted
    as a miss of each setting it would tie the medians of the first two
    crossover settings at 9, and the order of the grid would choose the
    first; without it the second wins by its median, 5 against 6."""
    hits = (
        [[1, 1, 1, 1, 9]] * 2
        + [
            [3, 3, 9, 9, 9],
            [1, 1, 9, 9, 9],
            [9, 9, 9, 9, 9],
        ]
        + [[1, 1, 9, 9, 9]] * 3
    )
    failed = [[False] * 4 + [True] for _ in hits]
    arrays, config = _tuning_part(hits, failed, (0.0,) * 4 + (np.nan,))
    assert tuning_choices(arrays, config)["genetic crossover"] == 3


def test_a_setting_that_never_ran_is_no_candidate():
    """Every crossover setting misses on every dataset, and the first of
    them failed on all of them. Counted as misses, the three would tie at
    the hit rate 0 and the median B + 1, and the order of the grid would
    choose the one that never ran."""
    hits = HITS[:2] + [[np.nan] * 4] + [[9] * 4] * 2 + HITS[5:]
    failed = [[False] * 4 for _ in hits]
    failed[2] = [True] * 4
    arrays, config = _tuning_part(hits, failed)
    assert tuning_choices(arrays, config)["genetic crossover"] == 3


def test_a_kind_whose_settings_all_failed_has_no_choice():
    failed = [[False] * 4 for _ in HITS]
    for row in (5, 6, 7):
        failed[row] = [True] * 4
    arrays, config = _tuning_part(HITS, failed)
    with pytest.raises(ValueError, match="No setting of genetic diffusion"):
        tuning_choices(arrays, config)
    # One run on one dataset is enough to choose.
    failed[6][0] = False
    arrays, config = _tuning_part(HITS, failed)
    assert tuning_choices(arrays, config)["genetic diffusion"] == 6


def test_the_evaluation_adds_the_tuned_settings_to_the_methods():
    tuning = _tuning_part(HITS, FAILED)
    config = evaluation_config(5, BUDGET, False, tuning, datasets=3)
    assert config.methods == EVALUATION_METHODS + tuned_methods(*tuning)
    # The informed row names its proposal; the other families pick the
    # same method from the shared list by its shorter name.
    informed = [m for m in config.methods if m.proposal in INFORMED]
    assert [(m.name, m.proposal) for m in informed] == [
        ("MH lab 3 informed, reversal 1", "lab 3 informed, reversal 1")
    ]
    assert [
        replace(m, name="MH lab 3 informed") if m in informed else m
        for m in EVALUATION_METHODS
    ] == list(SECOND_METHODS)
    assert config.seed != tuning[1].seed
    # A tuning part without a setting of one algorithm cannot choose one.
    arrays, whole = _tuning_part(HITS, FAILED)
    crossover_only = replace(whole, methods=whole.methods[:5])
    arrays = dict(
        arrays,
        measures=arrays["measures"][:, :5],
        failed=arrays["failed"][:, :5],
    )
    with pytest.raises(ValueError, match="no setting of genetic diffusion"):
        tuning_choices(arrays, crossover_only)


def test_stagnation_counts_units_since_the_lowest_loss_fell():
    count = Stagnation(10.0)
    count.add([11.0, 9.0, 9.5])
    assert (count.units, count.since) == (3, 1)
    # A loss that ties the lowest one up to rounding is no improvement.
    count.add([9.0 - 1e-12, 8.0, 8.0])
    assert (count.units, count.since, count.best) == (6, 1, 8.0)
    first = Stagnation()
    first.add([5.0])
    assert (first.units, first.since) == (1, 0)
    first.add([6.0, 7.0])
    assert first.since == 2


def _runner():
    path = Path(__file__).resolve().parents[1] / "scripts"
    spec = importlib.util.spec_from_file_location(
        "run_q1_experiment", path / "run_q1_experiment.py"
    )
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


SETTINGS = ("known", "hidden", "single", "observational")


def test_the_priced_parts_are_one_per_size_and_setting():
    """Each size has a tuning and an evaluation part in every setting, the
    evaluation configured from the tuning part of its own setting; the
    parts with every node intervened on keep their names and their
    configuration."""
    runner = _runner()
    parts = {
        part: config for part, config, _ in runner.EXPERIMENTS["e3p"]["full"]
    }
    sizes = runner.SEARCH_SIZES
    assert set(parts) == {
        f"{kind}_n{nodes}_{setting}"
        for kind in ("e3ptune", "e3p")
        for nodes, _, _ in sizes
        for setting in SETTINGS
    }
    for nodes, budget, datasets in sizes:
        for setting in SETTINGS:
            tuning = parts[f"e3ptune_n{nodes}_{setting}"]
            assert (tuning.seed, tuning.datasets) == (TUNING_SEED, 30)
            assert tuning.methods == TUNING_METHODS
            assert (tuning.budget, tuning.cap) == (budget, SECOND_CAP)
            deferred = parts[f"e3p_n{nodes}_{setting}"]
            assert deferred.needs == f"e3ptune_n{nodes}_{setting}"
            evaluation = deferred.build(_tuning_part(HITS, FAILED))
            assert (evaluation.seed, evaluation.datasets) == (SEED, datasets)
            assert evaluation.condition == tuning.condition
            assert evaluation.criterion == tuning.criterion
        known = parts[f"e3ptune_n{nodes}_known"]
        hidden = parts[f"e3ptune_n{nodes}_hidden"]
        assert known.condition == search_condition(nodes)
        assert hidden.condition == search_condition(nodes, hidden=True)
        assert known.criterion.name == "pooled + γ=ln(m)/2"
        assert hidden.criterion.name == "regime + γ=ln(m)/2"
        single = parts[f"e3ptune_n{nodes}_single"]
        assert single.condition.targets == 1
        assert replace(single.condition, name="", targets=None) == replace(
            known.condition, name=""
        )
        assert single.criterion == known.criterion
        observational = parts[f"e3ptune_n{nodes}_observational"]
        assert observational.condition == known.condition
        assert observational.criterion.name == "observational + γ=ln(m)/2"


def test_one_random_target_keeps_the_models_of_every_node_intervened():
    """The setting with one random target draws its datasets from the
    seed and the models of the others: the same graph, and one
    interventional regime instead of one per node."""
    known = priced_setting("known").condition(5)
    single = priced_setting("single").condition(5)
    for index in range(3):
        every = build_dataset("random", SEED, index, known)
        one = build_dataset("random", SEED, index, single)
        np.testing.assert_array_equal(one.true_mask, every.true_mask)
        assert len(every.interventional) == 5
        assert len(one.interventional) == 1
    with pytest.raises(ValueError, match="No priced setting 'single '"):
        priced_setting("single ")


def test_the_longer_run_has_the_budget_of_the_evaluation_as_a_checkpoint():
    shorter = evaluation_config(
        10, 8192, True, _tuning_part(HITS, FAILED), datasets=100
    )
    longer = longer_config(10, 8192, True, datasets=100)
    assert longer.budget == LONGER_FACTOR * shorter.budget
    assert longer.marks[: len(shorter.marks)] == shorter.marks
    assert longer.methods == LONGER_METHODS
    assert set(LONGER_METHODS) <= set(shorter.methods)
    for name in ("seed", "family", "datasets", "condition", "criterion"):
        assert getattr(longer, name) == getattr(shorter, name), name
    assert longer.cap == shorter.cap


def test_every_version_stops_at_b_under_one_cap():
    """The first version has the accounting of the later ones: no option
    lets a round run past B, and every configuration has one cap."""
    tuning = _tuning_part(HITS, FAILED)
    configs = (
        search_config(5, BUDGET),
        tuning_config(5, BUDGET),
        evaluation_config(5, BUDGET, False, tuning),
        longer_config(5, BUDGET, False),
        priced_tuning_config(5, BUDGET, "observational"),
    )
    assert {config.cap for config in configs} == {SECOND_CAP} == {50}
    with pytest.raises(TypeError, match="exact_budget"):
        SearchConfig(exact_budget=False)
