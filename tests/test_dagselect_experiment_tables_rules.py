"""The rules every table follows, on hand-made stored arrays.

A run that ended with an error is no success in a share of successes and
a wrong answer in McNemar; a refused design and a dataset whose truth or
exact reference could not be built leave the denominator; other cells
are over the runs that finished and show their number when it is
smaller; a paired test without a pair says so. Each test builds the
smallest part that tells the rule from what the tables did before.
"""

import re
from dataclasses import replace
from pathlib import Path

import numpy as np
import pytest
from test_dagselect_experiment_tables import (
    _sampling,
    sampling_arrays,
    search_arrays,
    stop_by_the_cap,
)

from dagselect import experiment_tables
from dagselect.experiment import Condition, load_part
from dagselect.experiment_criteria import (
    CRITERIA,
    EDGE_PRICE,
    OWN_SHIFT,
    SUMMARY,
    CriteriaConfig,
    Criterion,
)
from dagselect.experiment_metrics import signed_rank
from dagselect.experiment_prices import MEASURES as PRICES_MEASURES
from dagselect.experiment_prices import (
    SCORES,
    price_criterion,
    price_name,
    prices_config,
    prices_tuning_config,
    stability_name,
)
from dagselect.experiment_prices_tables import agreement, prices_tables
from dagselect.experiment_search import (
    GA_CROSSOVER,
    GA_DIFFUSION,
    GREEDY,
    MH_INFORMED,
    MH_LOCALLY_BALANCED,
    MH_UNIFORM,
    POPULATION_MH,
    longer_config,
    priced_tuning_config,
    search_config,
    tuning_config,
)
from dagselect.experiment_search import MEASURES as SEARCH_MEASURES
from dagselect.experiment_tables import (
    RANK_SUMS_NOTE,
    criteria_tables,
    sampling_tables,
    search_tables,
    second_search_tables,
)
from dagselect.scoring import POOLED

SMALL = 4
SEED = CriteriaConfig().seed
BASE = (Condition("base", nodes=SMALL),)
HIDDEN = "base, hidden targets"
RECORD = {"failures": [], "refusals": [], "fitted": []}
NO_PAIRS = "n/a (no pairs)"


def _criteria(*names):
    found = {criterion.name: criterion for criterion in CRITERIA}
    return tuple(found[name] for name in names)


def _part(config, measures, right, failed, marginals):
    """Stored arrays of experiment 1 or 4: ``config.datasets`` datasets per
    condition, every one built with the truth edge 0 alone, the truth the
    only minimiser exactly where ``right[criterion name]`` (one flag per
    dataset, the same in every condition) says so, a miss one minimiser at
    distance 2; ``failed`` lists (row, criterion name) of failed runs. The
    probabilities of the edges, ``marginals``, are those of the truth."""
    datasets, conditions = config.datasets, len(config.conditions)
    rows, count = datasets * conditions, len(config.criteria)
    nodes = config.conditions[0].nodes
    size = nodes * (nodes - 1)
    names = [criterion.name for criterion in config.criteria]
    arrays = {
        "condition": np.repeat(np.arange(conditions), datasets),
        "index": np.tile(np.arange(datasets), conditions),
        "digest": np.array(["d" * 16] * rows),
        "true_mask": np.zeros((rows, size), dtype=bool),
        "failed": np.zeros((rows, count), dtype=bool),
        "skipped": np.zeros((rows, count), dtype=bool),
        "first": np.zeros((rows, count, size), dtype=bool),
    }
    arrays["true_mask"][:, 0] = True
    arrays[marginals] = np.zeros((rows, count, size))
    arrays[marginals][:, :, 0] = 1.0
    arrays.update({name: np.ones((rows, count)) for name in measures})
    arrays["among"][:] = 0.0
    arrays["hamming"][:] = 2.0
    for name, flags in right.items():
        flags = np.tile(flags, conditions).astype(bool)
        arrays["among"][flags, names.index(name)] = 1.0
        arrays["hamming"][flags, names.index(name)] = 0.0
    for row, name in failed:
        _fail(arrays, row, names.index(name))
    return arrays


def _fail(arrays, row, column):
    """The run of the criterion in ``column`` on ``row`` failed: it stored
    no value."""
    arrays["failed"][row, column] = True
    for value in arrays.values():
        if value.dtype.kind == "f" and value.ndim >= 2:
            value[row, column] = np.nan


def _refused(arrays, row, column):
    """The scorer of the criterion in ``column`` refused the design of
    ``row``: the run stored no value, and it did not fail."""
    _fail(arrays, row, column)
    arrays["failed"][row, column] = False
    arrays["skipped"][row, column] = True


def _unbuilt(arrays, row):
    """The dataset of ``row`` could not be built: no digest, a placeholder
    for its truth, every criterion failed."""
    arrays["digest"][row] = ""
    arrays["true_mask"][row] = False
    for column in range(arrays["failed"].shape[1]):
        _fail(arrays, row, column)


def criteria_part(config, right, failed=()):
    return _part(config, SUMMARY, right, failed, "edge_marginals")


def prices_part(config, right, failed=()):
    return _part(config, PRICES_MEASURES, right, failed, "edge_probabilities")


def _table(tables, words):
    (table,) = [table for table in tables if words in table.title]
    return table


def test_distances_pair_only_accepted_designs_and_count_failures_as_misses():
    mean, ks = _criteria("observational + W λ=1", "observational + KS λ=1")
    config = CriteriaConfig(
        datasets=7,
        conditions=BASE,
        criteria=(replace(ks, name="variant"), replace(mean, name="mean")),
    )
    arrays = criteria_part(
        config, {"variant": [1] * 7, "mean": [0, 0, 0, 1, 1, 1, 1]}
    )
    # Only the variant is right on 0–3, only the mean on 4 (a tie).
    arrays["failed"][3, 1] = True
    arrays["minimisers"][4, 0] = 2
    _refused(arrays, 5, 0)
    tables = criteria_tables(arrays, RECORD, config)
    paired = _table(tables, "McNemar against mean")
    assert paired.rows == [["variant", "4:1 p=0.38 [6] [0 / 1 failed]"]]
    assert "variant in base: 1 refused by the scorer" in paired.notes[-1]


def test_distance_comparison_needs_both_sides_at_unit_weight():
    mean, kl = _criteria("observational + W λ=1", "observational + KL λ=1")
    for reduced in (mean, kl):
        half = replace(reduced.options, stability_weight=0.5)
        criteria = tuple(
            replace(c, options=half) if c == reduced else c for c in (mean, kl)
        )
        config = CriteriaConfig(datasets=1, conditions=BASE, criteria=criteria)
        arrays = criteria_part(config, {})
        tables = criteria_tables(arrays, RECORD, config)
        assert not any("McNemar against" in t.title for t in tables)


def test_distances_exclude_priced_shifted_and_pooled_scores():
    mean, ks = _criteria("observational + W λ=1", "observational + KS λ=1")
    plain = (replace(mean, name="W"), replace(ks, name="KS"))
    criteria = (
        *plain,
        *(
            replace(c, name=c.name + " + price", sparsity=EDGE_PRICE)
            for c in plain
        ),
        *(
            replace(c, name=c.name + " centred", shift=OWN_SHIFT)
            for c in plain
        ),
        replace(
            ks, name="pooled KS", options=replace(ks.options, data=POOLED)
        ),
    )
    config = CriteriaConfig(datasets=1, conditions=BASE, criteria=criteria)
    tables = criteria_tables(
        criteria_part(config, {"KS": [1]}), RECORD, config
    )
    paired = _table(tables, "McNemar against W (")
    assert paired.rows == [["KS", "1:0 p=1"]]


def test_criteria_tables_reject_a_name_shared_by_two_scores():
    mean, ks = _criteria("observational + W λ=1", "observational + KS λ=1")
    plain = replace(mean, name="W")
    priced = replace(plain, sparsity=EDGE_PRICE)
    criteria = (priced, plain, replace(ks, name="KS"))
    config = CriteriaConfig(datasets=1, conditions=BASE, criteria=criteria)
    arrays = criteria_part(config, {})
    # KS beats the plain reference but ties the priced score.
    arrays["among"][0] = [1, 0, 1]
    arrays["hamming"][0] = [0, 2, 0]
    with pytest.raises(ValueError, match="Duplicate criterion name 'W'"):
        criteria_tables(arrays, RECORD, config)


def test_two_mean_wasserstein_references_name_both():
    (mean,) = _criteria("observational + W λ=1")
    criteria = tuple(replace(mean, name=name) for name in ("first", "second"))
    config = CriteriaConfig(datasets=1, conditions=BASE, criteria=criteria)
    with pytest.raises(ValueError, match="first.*second.*Wasserstein"):
        criteria_tables(criteria_part(config, {}), RECORD, config)


def test_distance_notes_compare_all_changed_options_with_the_reference():
    mean, ks, kl = _criteria(
        "observational + W λ=1",
        "observational + KS λ=1",
        "observational + KL λ=1",
    )
    criteria = (
        replace(
            ks, name="batches", options=replace(ks.options, test_level=0.1)
        ),
        replace(
            mean, name="mean", options=replace(mean.options, resamples=80)
        ),
        replace(kl, name="other"),
    )
    config = CriteriaConfig(datasets=1, conditions=BASE, criteria=criteria)
    tables = criteria_tables(criteria_part(config, {}), RECORD, config)
    paired = _table(tables, "McNemar against mean")
    assert paired.notes[1:] == [
        "From mean to batches, distance wasserstein → ks, resampling "
        "bootstrap → minibatch, resamples 80 → 10, test_level 0.05 → 0.1.",
        "From mean to other, distance wasserstein → kl, resamples 80 → 100.",
    ]


def test_stored_distances_cover_all_six_variants_and_all_conditions():
    results = Path(__file__).resolve().parents[1] / "results" / "q1"
    config = CriteriaConfig()
    arrays, record = load_part(results, "e1", config)
    tables = criteria_tables(arrays, record, config)
    paired = _table(tables, "McNemar against observational + W λ=1")
    assert paired.columns[1:] == [c.name for c in config.conditions]
    assert [row[0] for row in paired.rows] == [
        f"observational + {name} λ=1"
        for name in (
            "W max",
            "KS",
            "KS test",
            "studentised KS",
            "studentised KS test",
            "KL",
        )
    ]


def _unique_table(tables):
    """The main table of experiment 4, whose title is also the start of
    the title of its curve against c."""
    (table,) = [
        table
        for table in tables
        if table.title.endswith(": the truth is the unique minimiser")
    ]
    return table


def _cell(table, row, column):
    (found,) = [line for line in table.rows if line[0] == row]
    return found[table.columns.index(column)]


# ---------------------------------------------------------------------
# Experiments 1 and 4


def test_a_failed_run_is_no_success_and_a_wrong_answer_in_experiment_4():
    """Three datasets with a truth: W is right on all three, the doubled
    price on two and failed on the third."""
    config = prices_config(SEED, BASE, 3)
    stable, doubled = stability_name("pooled"), price_name("pooled", 2.0)
    stored = prices_part(
        config, {stable: [1, 1, 1], doubled: [1, 1, 1]}, failed=[(2, doubled)]
    )
    tables = prices_tables({}, {"e4_n4": (stored, {}, config)})
    unique = _unique_table(tables)
    assert _cell(unique, doubled, "base") == "0.667 [1 failed]"
    assert _cell(unique, stable, "base") == "1.000"
    assert _cell(unique, doubled, HIDDEN) == "1.000"
    pairs = _table(tables, "McNemar of W against the price")
    assert _cell(pairs, f"{stable} against {doubled}", "base") == (
        "1:0 p=1 [0 / 1 failed]"
    )


def test_a_failed_run_is_no_success_and_a_wrong_answer_in_experiment_1():
    """The case of experiment 4 in the main tables of experiment 1: W
    right on three datasets, the doubled price right on two and failed on
    the third, which also ties two graphs on a dataset with hidden
    targets."""
    config = CriteriaConfig(
        datasets=3,
        conditions=BASE
        + (
            Condition(
                "noise, hidden targets", "hidden", nodes=SMALL, hidden=True
            ),
        ),
        criteria=_criteria("pooled", "pooled + W λ=1", "pooled + γ=ln(m)/2"),
    )
    stable, doubled = "pooled + W λ=1", "pooled + γ=ln(m)/2"
    arrays = criteria_part(
        config, {stable: [1, 1, 1], doubled: [1, 1, 1]}, failed=[(2, doubled)]
    )
    arrays["minimisers"][3, 2] = 2.0
    tables = criteria_tables(arrays, RECORD, config)
    hidden = "noise, hidden targets"
    for words, among in (
        ("E1 main: the truth is the unique minimiser", "0.667"),
        ("among the minimisers (ties count)", "1.000"),
        ("drawn at random", "0.833"),
    ):
        table = _table(tables, words)
        assert _cell(table, doubled, "base") == "0.667 [1 failed]", words
        assert _cell(table, doubled, hidden) == among, words
    pairs = _table(tables, "McNemar of W against the price")
    assert _cell(pairs, f"{stable} against {doubled}", "base") == (
        "1:0 p=1 [0 / 1 failed]"
    )
    against = _table(tables, "McNemar against pooled")
    assert _cell(against, doubled, "base") == "2:0 p=0.5 [1 / 0 failed]"


def test_the_true_edges_in_a_title_are_those_of_the_conditions_shown():
    """The table of the edges of the minimiser shows the base condition
    alone. Its truths have one edge on the dataset that was built (the
    second could not be); a condition the table does not show holds
    truths with three edges, which the mean must leave out: 1.00, not
    (1 + 3 + 3) / 3."""
    config = CriteriaConfig(
        datasets=2,
        conditions=BASE + (Condition("denser", nodes=SMALL),),
        criteria=_criteria("pooled", "pooled + γ=ln(m)/2"),
    )
    arrays = criteria_part(config, {})
    _unbuilt(arrays, 1)
    arrays["true_mask"][2:, :3] = True
    tables = criteria_tables(arrays, RECORD, config)
    table = _table(tables, "edges of the minimiser")
    assert table.columns == ["criterion", "base"]
    assert table.title.endswith(" mean (the truth has 1.00)")


def test_a_failed_run_is_wrong_whatever_it_holds():
    """The parts store no outcome for a failed run, but the tables must
    not rest on that: a failed run that holds a success is a wrong answer
    in McNemar and no success in a share. Experiment 4: W right on
    datasets 0, 1 and 3 but failed on 1, the doubled price right on 2 and
    3 but failed on 2: W alone is right on dataset 0, neither side alone
    on another. Experiment 2: MH failed on dataset 1 with the outcomes of
    a success stored, and the exact minimiser is the truth on both."""
    config = prices_config(SEED, BASE, 4)
    stable, doubled = stability_name("pooled"), price_name("pooled", 2.0)
    stored = prices_part(config, {stable: [1, 1, 0, 1], doubled: [0, 0, 1, 1]})
    names = [criterion.name for criterion in config.criteria]
    stored["failed"][1, names.index(stable)] = True
    stored["failed"][2, names.index(doubled)] = True
    tables = prices_tables({}, {"e4_n4": (stored, {}, config)})
    pairs = _table(tables, "McNemar of W against the price")
    assert _cell(pairs, f"{stable} against {doubled}", "base") == (
        "1:0 p=1 [1 / 1 failed]"
    )
    assert _cell(_unique_table(tables), stable, "base") == "0.500 [1 failed]"
    assert _cell(_unique_table(tables), doubled, "base") == "0.250 [1 failed]"
    sampling = _sampling(2)
    arrays = sampling_arrays(
        sampling,
        exact_pick=[1, 1],
        exact_unique=[1, 1],
        failed=[[False, False], [True, False]],
        visited_minimiser=[[1, 0], [1, 0]],
    )
    arrays["rule_truth"][:, 0] = 1.0
    arrays["rule_minimiser"][:, 0] = 1.0
    tables = sampling_tables(arrays, {"failures": []}, sampling)
    distance = _table(tables, "distance to the exact distribution")
    assert _cell(distance, "MH uniform", "visited the minimiser") == (
        "0.500 [1 failed]"
    )
    (rules,) = [
        row[2:-1]
        for row in _table(tables, "exact minimiser / selects the truth").rows
        if row[0] == "MH uniform"
    ]
    assert set(rules) == {"0.500 / 0.500 [1 failed]"}
    # Only the exact minimiser selects the truth on dataset 1.
    (paired,) = [
        row[2:]
        for row in _table(tables, "H1, the chosen graph").rows
        if row[0] == "MH uniform"
    ]
    assert set(paired) == {"0:1 p=1 [1 failed]"}


def test_a_dataset_built_on_one_side_only_leaves_the_pairs():
    """Dataset 1 could not be built with hidden targets, so it has no truth
    there and its pair is left out of the comparison of hidden against
    known targets; the other two pairs are compared. The regime score
    with hidden targets is right on 0 and 2, the pooled score with known
    targets on 0 alone."""
    regime, pooled = "regime + γ=ln(m)/2", "pooled + γ=ln(m)/2"
    config = CriteriaConfig(
        datasets=3,
        conditions=BASE
        + (
            Condition(
                "noise, hidden targets", "hidden", nodes=SMALL, hidden=True
            ),
        ),
        criteria=_criteria(pooled, regime),
    )
    arrays = criteria_part(config, {regime: [1, 1, 1], pooled: [1, 0, 0]})
    _unbuilt(arrays, 4)
    tables = criteria_tables(arrays, RECORD, config)
    cross = _table(tables, "McNemar of the regime score with hidden")
    assert cross.rows[0][1] == "1:0 p=1 [2]"
    assert any(
        "noise, hidden targets: 1 could not be built" in note
        for note in cross.notes
    )
    unique = _table(tables, "E1 main: the truth is the unique minimiser")
    assert _cell(unique, regime, "noise, hidden targets") == "1.000 [2]"
    assert any(
        "left out of every row: noise, hidden targets 1 of 3" in note
        for note in unique.notes
    )
    # A dataset built on both sides with two truths is still an error.
    arrays["true_mask"][3, 1] = True
    with pytest.raises(ValueError, match="hold different SCMs"):
        criteria_tables(arrays, RECORD, config)
    # Experiment 4 pairs its conditions the same way.
    config = prices_config(SEED, BASE, 3)
    regime, pooled = price_name("regime", 2.0), price_name("pooled", 2.0)
    stored = prices_part(config, {regime: [1, 1, 1], pooled: [1, 0, 0]})
    _unbuilt(stored, 4)
    tables = prices_tables({}, {"e4_n4": (stored, {}, config)})
    cross = _table(tables, "against the pooled score with known targets")
    assert [row[1] for row in cross.rows[:2]] == [
        "1:0 p=1 [2]",
        "1.000 / 0.500 1:0 (ranks 1:0) p=1 (exact) [2]",
    ]
    assert any(f"{HIDDEN}: 1 could not be built" in n for n in cross.notes)


def test_a_condition_that_holds_a_dataset_twice_is_an_error():
    """The tables pair the conditions that share their SCMs by the stored
    dataset index. Two rows of one condition with the same index leave no
    single pair for that dataset, even when the condition paired with it
    holds the dataset twice as well."""
    config = prices_config(SEED, BASE, 3)
    stored = prices_part(config, {})
    stored["index"][[1, 4]] = 0
    with pytest.raises(ValueError, match="Condition 0 holds dataset 0 twice"):
        prices_tables({}, {"e4_n4": (stored, {}, config)})


def test_a_refused_design_leaves_the_pairs_of_a_mcnemar_table():
    """W is right on the three base datasets and the doubled price on
    dataset 2 alone, whose scorer refused the design of dataset 0: that
    pair is left out and the note says so; on the other two W alone is
    right on dataset 1."""
    config = prices_config(SEED, BASE, 3, scores=("pooled",))
    stable, doubled = stability_name("pooled"), price_name("pooled", 2.0)
    stored = prices_part(config, {stable: [1, 1, 1], doubled: [0, 0, 1]})
    names = [criterion.name for criterion in config.criteria]
    _refused(stored, 0, names.index(doubled))
    tables = prices_tables({}, {"e4_n4": (stored, {}, config)})
    pairs = _table(tables, "McNemar of W against the price")
    row = f"{stable} against {doubled}"
    assert _cell(pairs, row, "base") == "1:0 p=1 [2]"
    assert (
        f"Pairs left out: {row} in base: 1 refused by the scorer."
        in pairs.notes
    )


def test_a_failed_run_with_hidden_targets_leaves_the_wilcoxon_pairs():
    """The regime score with hidden targets is right on the three datasets
    but failed on dataset 2, holding the outcomes of a success; the pooled
    score with known targets is right on dataset 0 alone. McNemar counts
    the failed run as a miss; the signed-rank tests pair datasets 0 and 1,
    where both finished: random picks 1, 1 against 1, 0 and Hamming
    distances 0, 0 against 0, 2, the regime score ahead on dataset 1 by
    both, a higher pick and a smaller distance."""
    config = prices_config(SEED, BASE, 3)
    regime, pooled = price_name("regime", 2.0), price_name("pooled", 2.0)
    stored = prices_part(config, {regime: [1, 1, 1], pooled: [1, 0, 0]})
    names = [criterion.name for criterion in config.criteria]
    # Rows 3-5 hold the datasets with hidden targets.
    stored["failed"][5, names.index(regime)] = True
    tables = prices_tables({}, {"e4_n4": (stored, {}, config)})
    cross = _table(tables, "against the pooled score with known targets")
    assert [row[1] for row in cross.rows[:3]] == [
        "1:0 p=1 [1 / 0 failed]",
        "1.000 / 0.500 1:0 (ranks 1:0) p=1 (exact) [2]",
        "0.00 / 1.00 1:0 (ranks 1:0) p=1 (exact) [2]",
    ]


def test_the_multiplier_nearest_w_counts_a_failed_run_as_a_miss():
    """W is right on the three base datasets; c = 1 on datasets 0 and 1;
    c = 2 on all three but failed on dataset 2, holding a success; c = 4
    on dataset 0. The shares 2/3, 2/3 and 1/3 against 1 under W make c = 1
    and c = 2 equally near."""
    config = prices_config(SEED, BASE, 3, multipliers=(1.0, 2.0, 4.0))
    priced = [price_name("pooled", c) for c in (1.0, 2.0, 4.0)]
    stored = prices_part(
        config,
        {
            stability_name("pooled"): [1, 1, 1],
            priced[0]: [1, 1, 0],
            priced[1]: [1, 1, 1],
            priced[2]: [1, 0, 0],
        },
    )
    names = [criterion.name for criterion in config.criteria]
    stored["failed"][2, names.index(priced[1])] = True
    tables = prices_tables({}, {"e4_n4": (stored, {}, config)})
    curve = _table(tables, "unique minimiser against the multiplier")
    rows = {tuple(row[:2]): row[2:] for row in curve.rows}
    assert rows["pooled", "base"] == [
        "0.667",
        "0.667 [1 failed]",
        "0.333",
        "1.000",
        "1/2",
    ]


def test_the_tables_of_experiment_4_show_the_scores_without_w():
    """The regime score on rows centred by regime is taken at every
    multiplier but never with W, and has no c*: it has curve rows with a
    dash under W, and no row of its own among the chosen multipliers."""
    config = prices_config(SEED, BASE, 3, multipliers=(1.0, 2.0, 4.0))
    own = "regime, own shift"
    stored = prices_part(
        config,
        {price_name(own, 1.0): [1, 1, 0], price_name(own, 2.0): [1, 0, 0]},
        failed=[(0, price_name(own, 4.0))],
    )
    tables = prices_tables({}, {"e4_n4": (stored, {}, config)})
    curve = _table(tables, "unique minimiser against the multiplier")
    rows = {tuple(row[:2]): row[2:] for row in curve.rows}
    assert rows[own, "base"] == [
        "0.667",
        "0.333",
        "0.000 [1 failed]",
        "—",
        "—",
    ]
    assert rows[own, HIDDEN] == ["0.667", "0.333", "0.000", "—", "—"]
    assert any(f"{own}: taken at every multiplier" in n for n in curve.notes)
    calibration = _table(tables, "edge probabilities of π against the mult")
    rows = {tuple(row[:2]): row[2:] for row in calibration.rows}
    exact = "0.0000 / 0.0000"
    assert rows[own, "base"] == [exact, exact, f"{exact} [2]", "—"]
    unique = _unique_table(tables)
    assert not [row for row in unique.rows if row[0].startswith(own)]
    pairs = _table(tables, "McNemar of W against the price")
    assert not [row for row in pairs.rows if own in row[0]]


def test_means_over_the_minimisers_are_over_the_listed_ones():
    """On base dataset 0 the pooled score ties more minimisers than the
    1024 that experiment 4 lists: the tables say that the Hamming
    distance is a mean over the listed ones and count where the list was
    cut. A list cut short of 1024 cannot be read so, and is an error."""
    tuning = prices_tuning_config(Condition(nodes=SMALL), datasets=3)
    tuned = prices_part(tuning, {})
    names = [criterion.name for criterion in tuning.criteria]
    plain = names.index(price_name("pooled", 1.0))
    tuned["minimisers"][0, plain], tuned["listed"][0, plain] = 2000, 1024
    config = prices_config(SEED, BASE, 3)
    stored = prices_part(config, {})
    names = [criterion.name for criterion in config.criteria]
    doubled = names.index(price_name("pooled", 2.0))
    stored["minimisers"][0, doubled], stored["listed"][0, doubled] = 2000, 1024
    tables = prices_tables(
        {"e4tune_n4": (tuned, {}, tuning)}, {"e4_n4": (stored, {}, config)}
    )
    chosen = _table(tables, "chosen on 3 tuning datasets")
    assert "over the listed minimisers (at most 1024)" in chosen.title
    assert any(
        "more minimisers tie than the 1024 listed" in note
        and note.endswith(": pooled, known 1 of 3.")
        for note in chosen.notes
    )
    cross = _table(tables, "against the pooled score with known targets")
    assert cross.rows[2][0].startswith(
        "Hamming distance over the listed minimisers (at most 1024), mean"
    )
    assert any(
        note.startswith("Pairs in which more minimisers tie than the 1024")
        and note.endswith(f": base / {HIDDEN} 1 of 3.")
        for note in cross.notes
    )
    stored["listed"][0, doubled] = 8
    with pytest.raises(ValueError, match="stopped short of the limit 1024"):
        prices_tables({}, {"e4_n4": (stored, {}, config)})


def test_cut_listings_of_the_tuning_are_counted_over_finished_runs():
    """On tuning dataset 0 the plain pooled score ties more minimisers
    than the 1024 listed. The doubled price failed on dataset 1 and the
    price ×4 on dataset 2 with hidden targets, each holding a listing
    that a finished run would have had cut, the second even short of
    1024: neither is read, so one dataset of three counts with known
    targets, none with hidden ones, and nothing is an error."""
    tuning = prices_tuning_config(Condition(nodes=SMALL), datasets=3)
    tuned = prices_part(tuning, {})
    names = [criterion.name for criterion in tuning.criteria]
    plain = names.index(price_name("pooled", 1.0))
    doubled = names.index(price_name("pooled", 2.0))
    fourfold = names.index(price_name("pooled", 4.0))
    # Rows 0-2: the datasets with known targets; 3-5: hidden.
    for row, column, listed, failed in (
        (0, plain, 1024, False),
        (1, doubled, 1024, True),
        (5, fourfold, 8, True),
    ):
        tuned["minimisers"][row, column] = 2000
        tuned["listed"][row, column] = listed
        tuned["failed"][row, column] = failed
    tables = prices_tables({"e4tune_n4": (tuned, {}, tuning)}, {})
    chosen = _table(tables, "chosen on 3 tuning datasets")
    assert chosen.notes[-1].endswith(
        "at one multiplier or more where the score finished, so that the "
        "distance there is a mean over the first 1024: pooled, known 1 of 3."
    )


def test_two_multipliers_that_print_alike_are_an_error():
    """1 and 1.0000001 are two multipliers but one label, "×1", for each
    of the three scores of the tuning: the tables would read the column of
    the first for both."""
    tuning = prices_tuning_config(
        Condition(nodes=SMALL), datasets=3, multipliers=(0.5, 1.0, 1.0000001)
    )
    tuned = prices_part(tuning, {})
    repeated = "observational ×1, pooled ×1, regime ×1"
    with pytest.raises(ValueError, match=f"share a name: {repeated}$"):
        prices_tables({"e4tune_n4": (tuned, {}, tuning)}, {})


def _favour(multipliers, chosen, evaluated):
    """Tables of a tuning part on the grid ``multipliers`` whose datasets
    favour ``chosen`` for every score, and of an evaluation part on the
    grid (1, ``evaluated``) whose truth is the unique minimiser at
    ``evaluated`` alone. The evaluation part has no W, whose McNemar
    table finds c* too: here the rows of c* alone find it."""
    tuning = prices_tuning_config(
        Condition(nodes=SMALL), datasets=3, multipliers=multipliers
    )
    tuned = prices_part(
        tuning, {price_name(score, chosen): [1, 1, 1] for score in SCORES}
    )
    config = prices_config(
        SEED, BASE, 3, multipliers=(1.0, evaluated), stability=False
    )
    stored = prices_part(
        config, {price_name(score, evaluated): [1, 1, 1] for score in SCORES}
    )
    return prices_tables(
        {"e4tune_n4": (tuned, {}, tuning)}, {"e4_n4": (stored, {}, config)}
    )


def test_c_star_is_found_in_the_grid_of_the_evaluation_by_its_number():
    """The tuning datasets favour c = 2.0000001, which prints as "×2" like
    the c = 2 of the evaluation grid (1, 2): found by its label, the row
    of c* would show the column of 2, 1.000, for a multiplier that never
    ran. The error names the number and both grids. With 2 itself on
    both grids, the row of c* is that column."""
    message = re.escape(
        "observational: the multiplier 2.0000001, chosen on the tuning grid "
        "(1, 2.0000001), is not in the grid (1, 2) of the part"
    )
    with pytest.raises(ValueError, match=message):
        _favour((1.0, 2.0000001), 2.0000001, 2.0)
    unique = _unique_table(_favour((1.0, 2.0), 2.0, 2.0))
    row = "pooled ×c* (c* = 2 known, 2 hidden)"
    assert _cell(unique, row, "base") == "1.000"


def test_the_rows_at_c_1_and_c_2_are_found_by_their_numbers():
    """A grid with 1.0000001 and no 1, or 2.0000001 and no 2, prints the
    labels "×1" and "×2"; the rows of the plain and the doubled price
    would show a multiplier other than theirs."""
    for multipliers, missing in (((1.0000001, 2.0), 1), ((1.0, 2.0000001), 2)):
        config = prices_config(SEED, BASE, 3, multipliers=multipliers)
        grid = ", ".join(f"{value:.12g}" for value in multipliers)
        message = re.escape(
            f"observational: the multiplier {missing} is not in the grid "
            f"({grid}) of the part"
        )
        with pytest.raises(ValueError, match=message):
            prices_tables({}, {"e4_n4": (prices_part(config, {}), {}, config)})


def test_agreement_refuses_two_criteria_that_print_alike():
    """Experiment 4 at c = 1 and c = 1.0000001 holds two criteria
    "pooled ×1", and experiment 1 a counterpart of each: two rows of the
    table under one label could not be told apart (by the label alone,
    the cells of both went into one row)."""
    earlier_config = CriteriaConfig(
        datasets=2,
        conditions=BASE,
        criteria=_criteria("pooled", "pooled + γ=ln(m)/2")
        + (price_criterion("pooled", 1.0000001),),
    )
    earlier = criteria_part(earlier_config, {})
    config = prices_config(
        SEED,
        BASE,
        2,
        scores=("pooled",),
        multipliers=(1.0, 1.0000001, 2.0),
        stability=False,
        priced_only=(),
    )
    stored = prices_part(config, {})
    with pytest.raises(ValueError, match="share a name: pooled ×1$"):
        agreement((stored, {}, config), (earlier, RECORD, earlier_config))


def test_agreement_tells_the_regime_score_from_its_own_shift():
    """The regime score and the regime score on rows centred by regime
    share their options and their price: experiment 4 must be compared
    with the criterion of experiment 1 on the same rows, not with the
    last one of the same options. Here the two disagree on every flag."""
    regime, own = "regime", "regime, own shift"
    earlier_config = CriteriaConfig(
        datasets=2,
        conditions=BASE,
        criteria=_criteria(
            regime, f"{regime} + γ=ln(m)/2", own, f"{own} + γ=ln(m)/2"
        ),
    )
    earlier = criteria_part(earlier_config, {})
    earlier["among"][:] = [[1, 1, 0, 0], [0, 1, 1, 0]]
    earlier["minimisers"][:] = [[1, 1, 2, 3], [1, 1, 1, 3]]
    config = prices_config(
        SEED,
        BASE,
        2,
        scores=(regime,),
        multipliers=(1.0, 2.0),
        stability=False,
    )
    assert [criterion.name for criterion in config.criteria] == [
        f"{regime} ×1",
        f"{regime} ×2",
        f"{own} ×1",
        f"{own} ×2",
    ]
    stored = prices_part(config, {})
    # The base condition holds rows 0 and 1 in both parts, the criteria
    # in the same order.
    for name in ("among", "minimisers"):
        stored[name][:2] = earlier[name]
    table = agreement((stored, {}, config), (earlier, RECORD, earlier_config))
    assert table.columns == ["criterion", "base"]
    assert table.rows == [
        [f"{regime} ×1", "2"],
        [f"{regime} ×2", "2"],
        [f"{own} ×1", "2"],
        [f"{own} ×2", "2"],
    ]
    stored["among"][0, 2] = 1.0
    with pytest.raises(
        ValueError, match=f"{own} ×1, base, dataset 0: among differs"
    ):
        agreement((stored, {}, config), (earlier, RECORD, earlier_config))
    # Two criteria of experiment 1 with the same loss leave no single one
    # to compare with.
    (first,) = _criteria(regime)
    twice = (first, Criterion("regime again", first.options))
    with pytest.raises(ValueError, match="regime again of experiment 1 have"):
        agreement(
            (stored, {}, config),
            (earlier, RECORD, CriteriaConfig(datasets=2, criteria=twice)),
        )


def test_agreement_compares_failed_and_refused_runs_one_by_one():
    """Four base datasets; dataset 3 could not be built in either
    experiment. The pooled score was refused on dataset 2 and the doubled
    price failed on dataset 1, in both experiments: two datasets compared
    for each. A run refused in experiment 4 alone is a difference, and so
    is the doubled price failing on dataset 0 in experiment 4 where
    experiment 1 refused it: one experiment counts a miss there and the
    other leaves the dataset out."""
    earlier_config = CriteriaConfig(
        datasets=4,
        conditions=BASE,
        criteria=_criteria("pooled", "pooled + γ=ln(m)/2"),
    )
    earlier = criteria_part(earlier_config, {})
    config = prices_config(
        SEED, BASE, 4, scores=("pooled",), multipliers=(1.0, 2.0, 4.0)
    )
    stored = prices_part(config, {})
    names = [criterion.name for criterion in config.criteria]
    one, two = names.index("pooled ×1"), names.index("pooled ×2")
    for arrays, plain, doubled in ((earlier, 0, 1), (stored, one, two)):
        _refused(arrays, 2, plain)
        _fail(arrays, 1, doubled)
        _unbuilt(arrays, 3)
    table = agreement((stored, {}, config), (earlier, RECORD, earlier_config))
    assert table.rows == [
        ["pooled ×1", "2 [1 refused]"],
        ["pooled ×2", "2 [1 failed]"],
    ]
    assert table.notes[1:] == [
        "Criteria of experiment 4 at c = 1 or c = 2 without a counterpart "
        "in experiment 1, so not compared: pooled + W λ=1; regime, own "
        "shift ×1; regime, own shift ×2.",
        "Datasets that could not be built, so have no true graph, left out "
        "of every row: base 1 of 4.",
    ]
    refused = {name: value.copy() for name, value in stored.items()}
    _refused(refused, 0, one)
    with pytest.raises(
        ValueError,
        match="pooled ×1, base, dataset 0: refused in experiment 4, ran in "
        "experiment 1",
    ):
        agreement((refused, {}, config), (earlier, RECORD, earlier_config))
    _refused(earlier, 0, 1)
    _fail(stored, 0, two)
    with pytest.raises(
        ValueError,
        match="pooled ×2, base, dataset 0: failed in experiment 4, refused "
        "in experiment 1",
    ):
        agreement((stored, {}, config), (earlier, RECORD, earlier_config))


def test_the_choice_is_stable_across_alpha_when_unique_and_the_same():
    """Four SCMs under alpha 1, 0.5 and 2 with known targets. At c = 2 the
    minimiser of SCM 0 is unique and the same graph under every alpha; the
    run on SCM 1 failed under alpha 2; SCM 2 ties two graphs under alpha
    0.5, the first listed being the graph of the other two; SCM 3 has a
    unique minimiser under each alpha but another graph under alpha 2. One
    success in four: 0.250 with one failed run, where the first listed
    minimisers of the runs that finished gave 2/3. At c = 1 the scorer
    refused the design of SCM 3 under alpha 1, so three SCMs count."""
    known = (
        Condition("base", nodes=SMALL),
        Condition("α=0.5", "alpha", nodes=SMALL, alpha=0.5),
        Condition("α=2", "alpha", nodes=SMALL, alpha=2.0),
    )
    config = prices_config(
        SEED,
        known,
        4,
        scores=("pooled",),
        multipliers=(1.0, 2.0),
        stability=False,
        priced_only=(),
    )
    stored = prices_part(config, {})
    names = [criterion.name for criterion in config.criteria]
    one, two = names.index("pooled ×1"), names.index("pooled ×2")
    # Row = 4 × condition + SCM; the conditions base, α=0.5, α=2 are 0-2.
    _fail(stored, 2 * 4 + 1, two)
    stored["minimisers"][1 * 4 + 2, two] = 2.0
    stored["first"][2 * 4 + 3, two, 0] = True
    _refused(stored, 0 * 4 + 3, one)
    tables = prices_tables({}, {"e4_n4": (stored, {}, config)})
    table = _table(tables, "the same graph under every alpha")
    group = "base / α=0.5 / α=2"
    assert _cell(table, "pooled ×2", group) == "0.250 [1 failed]"
    assert _cell(table, "pooled ×1", group) == "1.000 [3]"
    assert "whose minimiser is unique and the same graph" in table.title
    hidden = f"{HIDDEN} / α=0.5, hidden targets / α=2, hidden targets"
    assert _cell(table, "pooled ×2", hidden) == "1.000"
    assert table.notes[1:] == [
        "SCMs on which the criterion finished under every alpha but tied "
        f"minimisers under one of them, so no success: pooled ×2 in {group}: "
        "1 of 4.",
        f"SCMs left out: pooled ×1 in {group}: 1 refused by the scorer.",
    ]


def test_the_notes_of_experiment_4_give_the_cutoffs_of_its_rules():
    """The tuning part: the pooled score failed on all three tuning
    datasets at c = 0.25, so that multiplier has no result and is out of
    the choice, a miss at the largest distance 4 · 3 / 2 = 6 on each.
    The tuning note names that rule and the tolerance of a tie of two
    means; the table of the graph of the edges above 1/2 names its
    cutoff."""
    tuning = prices_tuning_config(Condition(nodes=SMALL), datasets=3)
    tuned = prices_part(tuning, {})
    names = [criterion.name for criterion in tuning.criteria]
    for row in range(3):
        _fail(tuned, row, names.index(price_name("pooled", 0.25)))
    config = prices_config(SEED, BASE, 3)
    stored = prices_part(config, {})
    tables = prices_tables(
        {"e4tune_n4": (tuned, {}, tuning)}, {"e4_n4": (stored, {}, config)}
    )
    chosen = _table(tables, "chosen on 3 tuning datasets")
    rows = {tuple(row[:2]): row[2:] for row in chosen.rows}
    assert rows["pooled", "known"][0] == "0.000 / 6.00 [3 failed]"
    rule = chosen.notes[0]
    assert (
        "among the multipliers at which the score ran on at least one "
        "tuning dataset (one at which it failed on every tuning dataset "
        "has no result and is not eligible)"
    ) in rule
    assert (
        "A share or a distance ties with the best one when it is equal up "
        "to rounding: within 1e-9 times the larger of 1 and the best one."
    ) in rule
    median = _table(tables, "the graph of the edges with probability above")
    assert "above 1/2 + 1e-9 under π" in median.title
    assert median.notes[-1] == (
        "The graph of the edges above 1/2 keeps an edge whose probability "
        "exceeds 1/2 by more than 1e-9: the two orientations of an edge the "
        "data cannot orient have probability 1/2 each up to rounding, so an "
        "edge within 1e-9 of 1/2 is left out."
    )


# ---------------------------------------------------------------------
# Experiments 2 and 3


def test_a_calibration_cell_counts_the_datasets_it_pools():
    """MH has the truth itself as its edge frequencies on dataset 0 and the
    opposite on dataset 1: pooled, the Brier score and the calibration
    error are 1/2. When the run on dataset 1 fails, the cell is that of
    dataset 0 alone and must say so."""
    config = _sampling(2)
    truth = np.array([True, False, False, True, False, False])
    arrays = sampling_arrays(config)
    arrays["true_mask"][:] = truth
    arrays["edge_frequencies"][0, :, 0] = truth
    arrays["edge_frequencies"][1, :, 0] = ~truth
    tables = sampling_tables(arrays, {"failures": []}, config)
    calibration = _table(tables, "calibration of edge frequencies")
    assert (
        _cell(calibration, "MH uniform", "Brier / expected calibration error")
        == "0.5000 / 0.5000"
    )
    arrays["failed"][1, 0] = True
    arrays["edge_frequencies"][1, 0] = np.nan
    tables = sampling_tables(arrays, {"failures": []}, config)
    calibration = _table(tables, "calibration of edge frequencies")
    assert (
        _cell(calibration, "MH uniform", "Brier / expected calibration error")
        == "0.0000 / 0.0000 [1]"
    )
    # The same in experiment 3, where MH failed on dataset 1 and greedy
    # search keeps no samples.
    search = search_config(5, 8, datasets=2, methods=(MH_UNIFORM, GREEDY))
    nan = np.nan
    arrays = search_arrays(
        search,
        reference=[0.0, 0.0],
        failed=[[False, False], [True, False]],
        hit_evaluations=[[3, 9], [nan, 9]],
        covered=[[0.95, 0.5], [nan, 0.5]],
    )
    stop_by_the_cap(arrays, search, 0, 0, 5)
    arrays["true_mask"][:, 0] = True
    arrays["sample_edges"][:] = nan
    arrays["sample_edges"][0, 0] = arrays["true_mask"][0]
    tables = search_tables({"part": (arrays, {"failures": []}, search)})
    samples = _table(tables, "calibration of the sampled edge frequencies")
    assert [row[1] for row in samples.rows] == ["0.0000 / 0.0000 [1]", "—"]
    cost = _table(tables, "cost of the whole run")
    assert [row[1] for row in cost.rows] == ["5 [1]", "8"]
    # One run covered at least 0.9 of pi and the other failed: half of the
    # datasets, not all of the runs that finished.
    summary = _table(tables, "against the exact landscape")
    assert _cell(summary, "MH uniform", "covered ≥ 0.9") == "0.500 [1 failed]"
    assert _cell(summary, "greedy, restarts", "covered ≥ 0.9") == "0.000"


def test_the_mass_covered_is_shown_with_both_of_its_groups():
    """MH covers 0.9, 0.02, 0.1 and 0.5 of pi on datasets 0 to 3 and
    failed on dataset 4; greedy search covers 0.004, 0.003, 1, 1 and 0.5.
    The median and the quartiles of MH are over its four finished runs,
    0.3 [0.08, 0.6], and so is the share at most 0.1, with 0.1 itself: 2
    of 4. The share from 0.9 on is a share of successes, 1 of 5 with the
    failure a miss. Greedy search: median 0.5 between two groups of two
    runs each, near 0 and at 1."""
    config = search_config(5, 8, datasets=5, methods=(MH_UNIFORM, GREEDY))
    nan = np.nan
    mass = np.array(
        [[0.9, 0.004], [0.02, 0.003], [0.1, 1.0], [0.5, 1.0], [nan, 0.5]]
    )
    arrays = search_arrays(
        config,
        reference=[0.0] * 5,
        failed=[[False, False]] * 4 + [[True, False]],
        covered=mass,
        log_covered=np.log(mass),
    )
    tables = search_tables({"part": (arrays, {"failures": []}, config)})
    summary = _table(tables, "against the exact landscape")
    at = summary.columns.index("mass of π covered, median [quartiles]")
    assert summary.columns[at + 1 : at + 3] == [
        "covered ≥ 0.9",
        "covered ≤ 0.1",
    ]
    rows = {row[0]: row[at : at + 3] for row in summary.rows}
    assert rows["exact π"] == ["1", "—", "—"]
    assert rows["MH uniform"] == [
        "0.300 [0.080, 0.600] [4]",
        "0.200 [1 failed]",
        "0.500 [4]",
    ]
    assert rows["greedy, restarts"] == [
        "0.500 [0.004, 1.000]",
        "0.400",
        "0.400",
    ]
    assert any(
        note.startswith("Covered ≤ 0.1: the share of the runs whose mass")
        and "over the same runs as the median" in note
        for note in summary.notes
    )


def test_a_paired_test_without_a_pair_says_so():
    """MH finished on dataset 0 alone and greedy search on dataset 1 alone:
    McNemar pairs both datasets, each failure a miss, but no dataset has
    two masses or two counts of evaluations to compare."""
    config = search_config(5, 8, datasets=2, methods=(MH_UNIFORM, GREEDY))
    nan = np.nan
    mass = np.array([[0.5, nan], [nan, 0.4]])
    arrays = search_arrays(
        config,
        reference=[0.0, 0.0],
        failed=[[False, True], [True, False]],
        hit_evaluations=[[3, nan], [nan, 5]],
        covered=mass,
        log_covered=np.log(mass),
    )
    tables = search_tables({"part": (arrays, {"failures": []}, config)})
    paired = _table(tables, "MH against the optimisers")
    (row,) = paired.rows
    assert (
        row[2:] == ["0.50 / 0.50 [1 / 1 failed]", "1:1", "1"] + [NO_PAIRS] * 3
    )
    speed = _table(tables, "evaluations to the first hit")
    assert _cell(speed, "greedy, restarts", "n=5") == (f"5 [1] [p={NO_PAIRS}]")


def test_a_wilcoxon_cell_counts_the_pairs_in_which_each_side_is_ahead():
    """MH and greedy search cover nearly all of pi on five datasets, so
    both medians print 1.000. By the logarithms of the masses MH covers
    more on datasets 0, 1 and 2, by 3e-4, 4e-4 and 5e-4, less on dataset 3,
    by 2e-5, and the same on dataset 4, which the test drops: 3:1, and the
    one rank on the side of greedy search is the smallest, ranks 2 + 3 +
    4 = 9 against W = 1, exact two-sided p = 2 * 2/16. The tuned genetic
    algorithm covers what MH covers: 0:0. H2: MH hits after 3, 5 and 4
    evaluations and misses twice (B + 1 = 9), the genetic algorithm after
    6 and 2 and misses three times; MH needs fewer on datasets 0 and 1, by
    3 and 4, more on dataset 3, by 2, and both count 9 on datasets 2 and
    4: 2:1, ranks 2 + 3 against W = 1, p = 2 * 2/8."""
    tuned = replace(GA_CROSSOVER, name="GA crossover, tuned")
    methods = (MH_UNIFORM, tuned, GREEDY)
    config = search_config(5, 8, datasets=5, methods=methods)
    mh = [-1e-4, -1e-4, -1e-4, -3e-5, -5e-5]
    greedy = [-4e-4, -5e-4, -6e-4, -1e-5, -5e-5]
    log_mass = np.array([mh, mh, greedy]).T
    arrays = search_arrays(
        config,
        reference=[0.0] * 5,
        hit_evaluations=[[3, 6, 9], [5, 9, 9], [9, 9, 9], [4, 2, 9], [9] * 3],
        covered=np.exp(log_mass),
        log_covered=log_mass,
    )
    loaded = {"part": (arrays, {"failures": []}, config)}
    tables = second_search_tables({}, loaded, {})
    paired = _table(tables, "MH against the optimisers")
    assert paired.columns[5:] == [
        "mass covered, median: first / second",
        "covers more: first : second",
        "Wilcoxon p",
    ]
    rows = {row[1]: row[2:] for row in paired.rows}
    assert rows["MH uniform against greedy, restarts"] == [
        "0.60 / 0.00",
        "3:0",
        "0.25",
        "1.000 / 1.000",
        "3:1 (ranks 9:1)",
        "0.25 (exact)",
    ]
    assert rows["MH uniform against GA crossover, tuned"][3:] == [
        "1.000 / 1.000",
        "0:0 (ranks 0:0)",
        "1 (no pair differs)",
    ]
    hypothesis = _table(tables, "H2")
    assert hypothesis.columns[5:] == [
        "evaluations to the first hit, median MH / GA",
        "fewer evaluations: MH : GA",
        "Wilcoxon p",
    ]
    (row,) = hypothesis.rows
    assert row[1:] == [
        "GA crossover, tuned",
        "0.60 / 0.40",
        "1:0",
        "1",
        "5 / >8",
        "2:1 (ranks 5:1)",
        "0.5 (exact)",
    ]


def test_a_wilcoxon_cell_gives_the_sums_of_ranks_that_the_test_reads():
    """In units of 1/64 of the logarithm of the mass, MH covers more than
    greedy search on datasets 0 to 2, by 1, 2 and 3, and less on datasets
    3 and 4, by 4 and 5: MH is ahead in more pairs, 3:2, but behind by
    the sums of ranks, 1 + 2 + 3 = 6 against 4 + 5 = 9, and the test reads
    W = 6: exact two-sided p = 2 * 13/32 = 0.8125. Against the tuned
    crossover algorithm MH covers more by 16 and 32 and less by 16, equal
    on datasets 3 and 4: the two equal sizes share the ranks 1 and 2,
    ranks 1.5 + 3 against 1.5, and the normal approximation with the
    correction for ties gives z = (1.5 - 3) / sqrt(3.5 - 6/48), p = 0.41.
    Every table that prints sums of ranks says what they are. A test
    whose statistic is not the smaller sum is an error, not a cell."""
    tuned = replace(GA_CROSSOVER, name="GA crossover, tuned")
    config = search_config(
        5, 8, datasets=5, methods=(MH_UNIFORM, tuned, GREEDY)
    )
    mh = np.full(5, -1.0)
    ga = mh - np.array([16, -16, 32, 0, 0]) / 64
    greedy = mh - np.array([1, 2, 3, -4, -5]) / 64
    log_mass = np.array([mh, ga, greedy]).T
    arrays = search_arrays(
        config,
        reference=[0.0] * 5,
        covered=np.exp(log_mass),
        log_covered=log_mass,
    )
    loaded = {"part": (arrays, {"failures": []}, config)}
    tables = second_search_tables({}, loaded, {})
    paired = _table(tables, "MH against the optimisers")
    rows = {row[1]: row[5:] for row in paired.rows}
    assert rows["MH uniform against greedy, restarts"] == [
        "0.368 / 0.362",
        "3:2 (ranks 6:9)",
        "0.81 (exact)",
    ]
    assert rows["MH uniform against GA crossover, tuned"] == [
        "0.368 / 0.368",
        "2:1 (ranks 4.5:1.5)",
        "0.41 (normal)",
    ]
    ranked = [
        table
        for table in tables
        if any("(ranks " in str(cell) for row in table.rows for cell in row)
    ]
    assert paired in ranked
    for table in ranked:
        assert RANK_SUMS_NOTE in table.notes, table.title
    assert "behind by the sums of ranks" in RANK_SUMS_NOTE

    def shifted(first, second):
        test = signed_rank(first, second)
        return replace(test, statistic=test.statistic + 1)

    with pytest.MonkeyPatch.context() as patch:
        patch.setattr(experiment_tables, "signed_rank", shifted)
        with pytest.raises(ValueError, match="do not give the statistic"):
            second_search_tables({}, loaded, {})


def _estimate_part(final_edges=None):
    """Four datasets of five nodes. MH uniform, the second method, has the
    Brier scores 0.01 to 0.04 by frequencies and 0.001 to 0.004 by
    weights, and largest differences from pi 0, 0.1, 0.2, 0 by weights
    and 0.3, 0.5, 0.1, 0 by frequencies. The tuned crossover algorithm
    failed on dataset 3 and population MH on dataset 1, each holding its
    values all the same; MH at T=0.1 failed everywhere. MH reached B on
    datasets 0 and 1, where three of its chains had started and the
    diversity at B is 4/3, and 1/2; the cap stopped it after 6 of the
    B = 8 graphs on datasets 2 and 3, whose final populations hold the
    first edge in 2 and 3 of the 4 chains and the second edge in 1 and 0
    of them. The diffusion algorithm reached B with the diversities 2,
    1/2, 1 and 3; the cap stopped the crossover algorithm before B on
    dataset 0, where its final population has no stored size, and every
    other population has the diversity 0."""
    tuned = (
        replace(GA_CROSSOVER, name="GA crossover, tuned"),
        replace(GA_DIFFUSION, name="GA diffusion, tuned"),
    )
    colder = tuple(
        replace(MH_UNIFORM, name=f"MH T={value}", temperature=value)
        for value in (0.3, 0.1)
    )
    methods = (POPULATION_MH, MH_UNIFORM) + colder + tuned + (GREEDY,)
    config = search_config(5, 8, datasets=4, methods=methods)
    arrays = search_arrays(config, reference=[0.0] * 4)
    for row in range(4):
        _fail(arrays, row, 3)
    _fail(arrays, 3, 4)
    _fail(arrays, 1, 0)
    measures = {
        "frequencies_brier": {1: [0.01, 0.02, 0.03, 0.04]},
        "weights_brier": {1: [0.001, 0.002, 0.003, 0.004]},
        "final_brier": {
            4: [0.05, 0.01, 0.06, 0.5],
            6: [0.001, 0.005, 0.007, 0.011],
        },
        "weights_max_error": {
            0: [0.1, 0.2, 0.3, 0.4],
            1: [0.0, 0.1, 0.2, 0.0],
        },
        "frequencies_max_error": {
            0: [0.2, 0.9, 0.1, 0.7],
            1: [0.3, 0.5, 0.1, 0.0],
        },
    }
    for name, columns in measures.items():
        for column, values in columns.items():
            at = SEARCH_MEASURES.index(name)
            arrays["measures"][:, column, at] = values
    edges = np.zeros((4, 20))
    edges[0, :2] = [1 / 3, 2 / 3]
    edges[1, 0] = 1 / 4
    edges[2, :2] = [2 / 4, 1 / 4]
    edges[3, 0] = 3 / 4
    if final_edges is not None:
        edges[2, :2] = final_edges
    arrays["final_edges"][:, 1] = edges
    for row, column in ((2, 1), (3, 1), (0, 4)):
        stop_by_the_cap(arrays, config, row, column, 6)
    arrays["distance"][:2, 1, -1] = [4 / 3, 0.5]
    arrays["distance"][:, 5, -1] = [2.0, 0.5, 1.0, 3.0]
    arrays["distance"][1, 0, -1] = 5.0
    return arrays, config


def test_the_estimates_and_the_final_population_are_tested_per_dataset():
    """Each row pairs the datasets with a reference on which both runs
    finished and both values exist.

    MH by frequencies against the crossover algorithm: datasets 0 to 2,
    means 0.02 and 0.04; MH lower by 0.04 and 0.03, higher by 0.01, so
    2:1, ranks 3 + 2 against W = 1, exact two-sided p = 2 * 2/8. MH by
    weights against greedy search: equal on dataset 0, which the test
    drops, lower on the other three, 3:0, ranks 6:0, p = 2/8. Weights
    against frequencies of MH: lower by 0.3 and 0.4, higher by 0.1, 2:1,
    ranks 5:1, p = 0.5; of population MH on datasets 0, 2 and 3: lower by
    0.1 and 0.3, higher by 0.2, ranks 1 + 3 against W = 2, p = 2 * 3/8.
    The diversity of the final population of MH is 4/3 and 1/2 where it
    reached B, and where the cap stopped it (2·2 + 1·3) / 6 = 7/6 and
    3·1 / 6 = 1/2: medians 0.83 against 1.50 of the diffusion algorithm,
    MH higher on dataset 2 by 1/6, lower on 0 and 3 by 2/3 and 5/2, so
    1:2, ranks 1:5, and p = 0.5; against the crossover algorithm on
    datasets 1 and 2 alone, 2:0, ranks 3:0, p = 2/4; population MH
    against the diffusion algorithm on datasets 0, 2 and 3, 0:3, ranks
    0:6, p = 2/8. A part without the
    tuned genetic algorithms, the colder chains and population MH names
    the pairs it leaves out."""
    arrays, config = _estimate_part()
    hidden = search_config(
        5, 8, hidden=True, datasets=4, methods=(MH_UNIFORM, GREEDY)
    )
    loaded = {
        "known": (arrays, {"failures": []}, config),
        "hidden": (search_arrays(hidden), {"failures": []}, hidden),
    }
    tables = search_tables(loaded)
    # The cap stopped MH on datasets 2 and 3 and GA crossover on dataset 0
    # of the three on which it finished.
    hit = [t for t in tables if t.title.endswith("minimum (share)")][0]
    assert hit.notes[-1].endswith(
        ": MH uniform 2 of 4; GA crossover, tuned 1 of 3."
    )
    words = "the estimate by weights against that by frequencies"
    known, alone = [table for table in tables if words in table.title]
    assert known.columns[3:] == [
        "first / second",
        "lower (diversity: higher): first : second",
        "Wilcoxon p",
    ]
    rows = {row[2]: row[3:] for row in known.rows}
    against = "MH uniform (frequencies) against "
    assert rows[against + "GA crossover, tuned (final population)"] == [
        "0.0200 / 0.0400 [3]",
        "2:1 (ranks 5:1)",
        "0.5 (exact)",
    ]
    assert rows[
        "MH uniform (weights) against greedy, restarts (final population)"
    ] == ["0.0025 / 0.0060", "3:0 (ranks 6:0)", "0.25 (exact)"]
    assert rows[against + "MH T=0.1 (frequencies)"] == [NO_PAIRS] * 3
    assert rows["MH uniform: weights against frequencies"] == [
        "0.050 / 0.200",
        "2:1 (ranks 5:1)",
        "0.5 (exact)",
    ]
    assert rows["population MH: weights against frequencies"] == [
        "0.300 / 0.200 [3]",
        "2:1 (ranks 4:2)",
        "0.75 (exact)",
    ]
    assert rows["MH uniform against GA diffusion, tuned"] == [
        "0.83 / 1.50",
        "1:2 (ranks 1:5)",
        "0.5 (exact)",
    ]
    assert rows["MH uniform against GA crossover, tuned"] == [
        "0.83 / 0.00 [2]",
        "2:0 (ranks 3:0)",
        "0.5 (exact)",
    ]
    assert rows["population MH against GA diffusion, tuned"] == [
        "0.00 / 2.00 [3]",
        "0:3 (ranks 0:6)",
        "0.25 (exact)",
    ]
    assert any("the one the run ended with" in note for note in known.notes)
    assert [row[2] for row in alone.rows] == [
        against + "greedy, restarts (final population)",
        "MH uniform (weights) against greedy, restarts (final population)",
        "MH uniform: weights against frequencies",
    ]
    (note,) = [n for n in alone.notes if n.startswith("Pairs left out")]
    assert note == (
        "Pairs left out because the parts hold no such method: "
        f"{against}GA crossover, tuned (final population); "
        f"{against}GA diffusion, tuned (final population); "
        "MH uniform (weights) against GA crossover, tuned (final "
        "population); MH uniform (weights) against GA diffusion, tuned "
        f"(final population); {against}MH T=0.3 (frequencies); "
        f"{against}MH T=0.1 (frequencies); MH uniform against GA crossover, "
        "tuned; MH uniform against GA diffusion, tuned; population MH "
        "against GA crossover, tuned; population MH against GA diffusion, "
        "tuned."
    )
    # A run that the cap stopped holds every chain: an edge frequency of
    # 1/3 among four chains is another population.
    arrays, config = _estimate_part(final_edges=[1 / 3, 0.0])
    with pytest.raises(ValueError, match="MH uniform has not 4 members"):
        search_tables({"known": (arrays, {"failures": []}, config)})


def test_every_sampler_of_a_part_has_its_estimates_compared():
    """Weights against frequencies within each sampler the part holds, MH
    uniform first, then the others in the order of the part; greedy
    search and the genetic algorithm keep no samples. Locally balanced
    MH: largest errors 0.1, 0.2, 0.3 by weights and 0.5, 0.15, 0.6 by
    frequencies, the weights lower by 0.4 and 0.3 and higher by 0.05, so
    2:1, ranks 3 + 2 against W = 1, exact p = 2 * 2/8. The informed
    proposal: 0 by weights against 0.005, 0.01 and 0.02, 3:0, ranks 6:0,
    p = 2/8."""
    informed = replace(MH_INFORMED, name="MH lab 3 informed, reversal 1")
    tuned = replace(GA_CROSSOVER, name="GA crossover, tuned")
    methods = (
        POPULATION_MH,
        MH_LOCALLY_BALANCED,
        MH_UNIFORM,
        informed,
        GREEDY,
        tuned,
    )
    config = search_config(5, 8, datasets=3, methods=methods)
    arrays = search_arrays(
        config,
        reference=[0.0] * 3,
        weights_max_error=[
            [0, 0.1, 0, 0, 0, 0],
            [0, 0.2, 0, 0, 0, 0],
            [0, 0.3, 0, 0, 0, 0],
        ],
        frequencies_max_error=[
            [0, 0.5, 0, 0.005, 0, 0],
            [0, 0.15, 0, 0.01, 0, 0],
            [0, 0.6, 0, 0.02, 0, 0],
        ],
    )
    loaded = {"known": (arrays, {"failures": []}, config)}
    words = "the estimate by weights against that by frequencies"
    table = _table(search_tables(loaded), words)
    rows = {
        row[2]: row[3:]
        for row in table.rows
        if row[1] == "largest difference from π over the edges, median"
    }
    assert list(rows) == [
        f"{name}: weights against frequencies"
        for name in (
            "MH uniform",
            "population MH",
            "MH locally balanced",
            "MH lab 3 informed, reversal 1",
        )
    ]
    assert rows["MH locally balanced: weights against frequencies"] == [
        "0.200 / 0.500",
        "2:1 (ranks 5:1)",
        "0.5 (exact)",
    ]
    informed = "MH lab 3 informed, reversal 1: weights against frequencies"
    assert rows[informed] == [
        "0.000 / 0.010",
        "3:0 (ranks 6:0)",
        "0.25 (exact)",
    ]
    assert rows["MH uniform: weights against frequencies"] == [
        "0.000 / 0.000",
        "0:0 (ranks 0:0)",
        "1 (no pair differs)",
    ]


def _diversity_part():
    """Five datasets of five nodes, B = 8; dataset 3 has no reference, so
    every method failed there. Diversities at B: MH uniform 1 and 3/2 on
    datasets 0 and 1, the crossover algorithm 2, 1 and 3 on datasets 0,
    2 and 4, the diffusion algorithm 1/2, 1, 2 and 3/2 on datasets 0, 1,
    2 and 4. The cap stopped MH after 6 graphs on dataset 4, where its
    four chains hold the first edge twice and the second once, and the
    crossover algorithm on dataset 1, where half of its members hold
    each of two edges. MH failed on dataset 2 and left there all the same
    a diversity of 9 at B and, as on dataset 3, frequencies that no four
    chains give."""
    tuned = (
        replace(GA_CROSSOVER, name="GA crossover, tuned"),
        replace(GA_DIFFUSION, name="GA diffusion, tuned"),
    )
    config = search_config(5, 8, datasets=5, methods=(MH_UNIFORM,) + tuned)
    nan = np.nan
    arrays = search_arrays(config, reference=[0.0, 0.0, 0.0, nan, 0.0])
    arrays["failed"][3] = True
    arrays["failed"][2, 0] = True
    arrays["distance"][:, :, -1] = [
        [1.0, 2.0, 0.5],
        [1.5, nan, 1.0],
        [9.0, 1.0, 2.0],
        [nan, nan, nan],
        [nan, 3.0, 1.5],
    ]
    for row, column in ((4, 0), (1, 1)):
        stop_by_the_cap(arrays, config, row, column, 6)
    arrays["final_edges"][4, 0, :2] = [2 / 4, 1 / 4]
    arrays["final_edges"][1, 1, :2] = [0.5, 0.5]
    arrays["final_edges"][[2, 3], 0, 0] = 1 / 3
    return arrays, config


def test_the_final_diversity_is_rebuilt_only_where_the_members_are_known():
    """The rebuilt diversity of MH on dataset 4 is (2·2 + 1·3) / 6 = 7/6.
    The crossover algorithm keeps up to 20 distinct members and the part
    does not store how many, so its run that the cap stopped is left out:
    against it MH pairs datasets 0 and 4, medians (1 + 7/6) / 2 and 5/2,
    behind by 1 and 11/6, so 0:2, ranks 0:3, exact p = 2/4. Against the
    diffusion algorithm datasets 0, 1 and 4: MH ahead by 1/2 twice and
    behind by 1/3, 2:1, the tied pair sharing the ranks 2 and 3, so ranks
    5:1, and the normal approximation with the tie correction gives
    z = (1 - 3) / sqrt(3.5 - 6/48), p = 0.28. What MH left on the failed
    run and on the dataset without a reference is not read."""
    arrays, config = _diversity_part()
    loaded = {"known": (arrays, {"failures": []}, config)}
    table = _table(search_tables(loaded), "diversity of the final population")
    rows = {row[2]: row[3:] for row in table.rows}
    assert rows["MH uniform against GA crossover, tuned"] == [
        "1.08 / 2.50 [2]",
        "0:2 (ranks 0:3)",
        "0.5 (exact)",
    ]
    assert rows["MH uniform against GA diffusion, tuned"] == [
        "1.17 / 1.00 [3]",
        "2:1 (ranks 5:1)",
        "0.28 (normal)",
    ]
    assert any(
        "how many it kept is not stored, so its run that the cap stopped "
        "before B enters neither the median nor the pairs" in note
        for note in table.notes
    )


def _lacking_part():
    """Three datasets of five nodes, B = 8. MH has gaps between chains of
    0.2 and 0.4 on datasets 0 and 1; on dataset 2 one chain alone kept
    states, so it has none there. Its largest differences from pi by
    frequencies are 0.1, 0.2 and 0.3. Greedy search keeps no samples and
    finished two climbs on each dataset. The crossover algorithm made
    cyclic children in the shares 0.5 and 0.3 on datasets 0 and 2; on
    dataset 1 the budget ended before its first generation was complete,
    so it made no child there."""
    methods = (MH_UNIFORM, GREEDY, GA_CROSSOVER)
    config = search_config(5, 8, datasets=3, methods=methods)
    nan = np.nan
    no_samples = [nan, nan]
    arrays = search_arrays(
        config,
        reference=[0.0] * 3,
        chain_gap=[[0.2] + no_samples, [0.4] + no_samples, [nan] * 3],
        frequencies_max_error=[
            [0.1] + no_samples,
            [0.2] + no_samples,
            [0.3] + no_samples,
        ],
        frequencies_mean_error=[[0.05] + no_samples] * 3,
        frequencies_brier=[[0.01] + no_samples] * 3,
        cyclic_share=[[nan, nan, 0.5], [nan, nan, nan], [nan, nan, 0.3]],
        proposals=[[40, 40, 40], [40, 40, 0], [40, 40, 40]],
        finished_climbs=[[nan, 2, nan]] * 3,
    )
    arrays["sample_edges"][:, 1:] = nan
    arrays["chain_edges"][:, 1:] = nan
    arrays["chain_edges"][2, 0, 1:] = nan
    return arrays, config


def test_a_measure_that_a_finished_run_can_lack_is_over_the_runs_with_it():
    """The gap between chains of MH is over the two runs that give it,
    median 0.3, and the note says why; greedy search and the genetic
    algorithm keep no samples: dashes. The share of cyclic children of
    the genetic algorithm is over the two runs that made children, mean
    0.4, and the note counts the run left out. Once MH gives every gap,
    no cell is over fewer runs and the note goes."""
    arrays, config = _lacking_part()
    loaded = {"known": (arrays, {"failures": []}, config)}
    tables = search_tables(loaded)
    table = _table(tables, "against the exact landscape")
    rows = {row[0]: row for row in table.rows}
    columns = (
        "largest difference from π over the edges, median: weights / "
        "frequencies / final",
        "Brier against the truth: weights / frequencies / final",
        "largest gap between two chains, median",
    )
    at = [table.columns.index(column) for column in columns]
    assert [rows["MH uniform"][i] for i in at] == [
        "0.000 / 0.200 / 0.000",
        "0.0000 / 0.0100 / 0.0000",
        "0.300 [2]",
    ]
    dashes = ["0.000 / — / 0.000", "0.0000 / — / 0.0000", "—"]
    assert [rows["greedy, restarts"][i] for i in at] == dashes
    assert [rows["GA crossover"][i] for i in at] == dashes
    (note,) = [n for n in table.notes if "some finished runs" in n]
    assert note == (
        "A cell of a measure that some finished runs do not give is over "
        "the runs that give it, [k] their number: the gap between chains "
        "needs two chains or members that kept states after the burn-in, "
        "which a single chain, a method that keeps no states and chains "
        "whose turn never came within B lack."
    )
    cost = _table(tables, "cost of the whole run")
    assert [row[-1] for row in cost.rows] == ["—", "—", "0.400 [2]"]
    assert (
        "Runs that completed no generation, and so made no child, are left "
        "out of the share of cyclic children: GA crossover 1 of 3."
    ) in cost.notes
    arrays["chain_edges"][2, 0, 1] = 0.0
    arrays["measures"][2, 0, SEARCH_MEASURES.index("chain_gap")] = 0.5
    table = _table(search_tables(loaded), "against the exact landscape")
    assert table.rows[1][at[-1]] == "0.400"
    assert not [n for n in table.notes if "some finished runs" in n]


def test_a_value_that_a_finished_run_must_hold_is_an_error_when_missing():
    """A finished run lacks a value only where the code that stores the
    part writes none; anywhere else the error names the part, the
    dataset, the method and the value. A failed run and a dataset
    without a reference are not read."""

    def spoil(arrays, rows, column, name, at=None):
        if name in SEARCH_MEASURES:
            arrays["measures"][rows, column, SEARCH_MEASURES.index(name)] = (
                np.nan
            )
        else:
            arrays[name][rows, column, at] = np.nan

    cases = [
        (1, 0, "frequencies_max_error", "a run of a sampler"),
        (
            0,
            0,
            "chain_gap",
            "a run in which two chains or members kept states",
        ),
        (2, 1, "finished_climbs", "a run of greedy search"),
        (
            0,
            2,
            "cyclic_share",
            "a run of a genetic algorithm that completed a generation",
        ),
        (0, 0, "hit_evaluations", "a run that finished"),
        (1, 2, "weights_brier", "a run that finished"),
        (1, 0, "sample_edges", "a run that finished"),
        (2, 2, "final_edges", "a run that finished"),
        (0, 1, "distance", "a checkpoint the run reached"),
        (1, 1, "best", "a checkpoint the run reached"),
    ]
    names = [method.name for method in _lacking_part()[1].methods]
    for row, column, name, on in cases:
        arrays, config = _lacking_part()
        spoil(arrays, row, column, name, at=0)
        loaded = {"e3v2_n5_known": (arrays, {"failures": []}, config)}
        message = (
            f"e3v2_n5_known, dataset {row}, {names[column]}: {name} is "
            f"missing on {on}"
        )
        with pytest.raises(ValueError, match=re.escape(message)):
            search_tables(loaded)
        arrays["failed"][row, column] = True
        search_tables(loaded)
    arrays, config = _lacking_part()
    arrays["reference"][0] = np.nan
    arrays["failed"][0] = True
    spoil(arrays, 0, 0, "weights_brier")
    search_tables({"known": (arrays, {"failures": []}, config)})


def test_a_part_that_disagrees_with_itself_is_an_error():
    """A run is marked as stopped by the cap exactly when it evaluated
    fewer than B graphs, and holds a population at exactly the
    checkpoints it reached; the tables read a capped run by that mark.
    Each break of it names the part, the dataset and the method."""

    def reached_b_without_population(arrays):
        arrays["distance"][0, 0, -1] = np.nan

    def capped_at_b(arrays):
        arrays["measures"][4, 0, SEARCH_MEASURES.index("evaluations")] = 8

    def short_without_the_mark(arrays):
        arrays["measures"][0, 0, SEARCH_MEASURES.index("evaluations")] = 7

    def capped_with_population_at_b(arrays):
        arrays["distance"][4, 0, -1] = 1.0

    defects = {
        reached_b_without_population: "dataset 0, MH uniform: distance is "
        "missing on a checkpoint the run reached",
        capped_at_b: "dataset 4, MH uniform: marked as stopped by the cap, "
        "yet it evaluated B graphs",
        short_without_the_mark: "dataset 0, MH uniform: evaluated fewer "
        "than B graphs, yet it is not marked as stopped by the cap",
        capped_with_population_at_b: "dataset 4, MH uniform: distance holds "
        "a population at a checkpoint the run did not reach",
    }
    for spoil, message in defects.items():
        arrays, config = _diversity_part()
        spoil(arrays)
        loaded = {"known": (arrays, {"failures": []}, config)}
        with pytest.raises(ValueError, match=message):
            search_tables(loaded)


def test_a_comparison_without_a_usable_pair_keeps_its_row_or_cell():
    """Every exact reference of the first part failed, so every method
    failed there and no dataset can pair two methods: the rows of MH
    against the optimisers and of H2 stay, with n/a (no pairs). In the
    second part the tuned crossover algorithm failed on both datasets:
    no median, and no pair for its test against MH, which reached the
    minimum after 3 and 5 evaluations, median 4. Where MH failed on both
    as well, its own cell has no test to show."""
    tuned = replace(GA_CROSSOVER, name="GA crossover, tuned")
    methods = (MH_UNIFORM, tuned, GREEDY)
    config = search_config(5, 8, datasets=2, methods=methods)
    nan = np.nan
    arrays = search_arrays(config, reference=[nan, nan])
    for row in range(2):
        for column in range(3):
            _fail(arrays, row, column)
    loaded = {"known": (arrays, {"failures": []}, config)}
    tables = second_search_tables({}, loaded, {})
    paired = _table(tables, "MH against the optimisers")
    assert [row[1:] for row in paired.rows] == [
        ["MH uniform against GA crossover, tuned", "n/a"] + [NO_PAIRS] * 5,
        ["MH uniform against greedy, restarts", "n/a"] + [NO_PAIRS] * 5,
    ]
    hypothesis = _table(tables, "H2")
    assert [row[1:] for row in hypothesis.rows] == [
        ["GA crossover, tuned", "n/a"] + [NO_PAIRS] * 5
    ]
    arrays = search_arrays(
        config,
        reference=[0.0, 0.0],
        hit_evaluations=[[3, nan, 9], [5, nan, 9]],
    )
    for row in range(2):
        _fail(arrays, row, 1)
    tables = search_tables({"known": (arrays, {"failures": []}, config)})
    speed = _table(tables, "evaluations to the first hit of the exact")
    cells = {row[0]: row[1] for row in speed.rows}
    assert cells["MH uniform"] == "4"
    assert cells["GA crossover, tuned"] == f"n/a [p={NO_PAIRS}]"
    for row in range(2):
        _fail(arrays, row, 0)
    tables = search_tables({"known": (arrays, {"failures": []}, config)})
    speed = _table(tables, "evaluations to the first hit of the exact")
    assert speed.rows[0][:2] == ["MH uniform", "n/a"]


def test_the_cost_and_diversity_cells_read_the_runs_that_finished():
    """The cap stopped MH after 5 and 7 graphs on the two datasets, the
    smallest 5; greedy search failed on dataset 1. MH kept 4 and 2
    distinct graphs, whose members differ in 1 and 0.5 edges on average:
    3.0 / 0.75 at every checkpoint up to 4, none at B = 8, which neither
    run reached; greedy search kept one graph on dataset 0 alone, and its
    cells count that one run."""
    config = search_config(5, 8, datasets=2, methods=(MH_UNIFORM, GREEDY))
    nan = np.nan
    arrays = search_arrays(
        config,
        reference=[0.0, 0.0],
        failed=[[False, False], [False, True]],
        hit_evaluations=[[3, 9], [9, nan]],
    )
    arrays["distinct"][:, 0] = [[4.0], [2.0]]
    arrays["distance"][:, 0] = [[1.0], [0.5]]
    arrays["distinct"][:, 1] = [[1.0], [nan]]
    arrays["distance"][:, 1] = [[0.0], [nan]]
    stop_by_the_cap(arrays, config, 0, 0, 5)
    stop_by_the_cap(arrays, config, 1, 0, 7)
    arrays["measures"][:, 0, SEARCH_MEASURES.index("seconds")] = [0.5, 1.0]
    tables = search_tables({"part": (arrays, {"failures": []}, config)})
    carried = (
        "Runs that the cap on proposals stopped before B evaluations keep "
        "at every later checkpoint the best loss and the mass they had "
        "when they stopped: MH uniform 2 of 2."
    )
    hit = _table(tables, "reaches the exact minimum (share)")
    mass = _table(tables, "mass of π on the graphs evaluated")
    assert carried in hit.notes and carried in mass.notes
    cost = _table(tables, "cost of the whole run")
    # Smallest and mean evaluations, share stopped by the cap, proposals,
    # computations, fits and seconds: MH over its two runs, greedy search
    # over the one that finished, with each digits of its column.
    assert cost.rows[0][:8] == ["MH uniform", "5", "6", "1.00"] + [
        "0",
        "0",
        "0",
        "0.75",
    ]
    assert cost.rows[1][:8] == ["greedy, restarts", "8 [1]", "8 [1]"] + [
        "0.00 [1]",
        "0 [1]",
        "0 [1]",
        "0 [1]",
        "0.00 [1]",
    ]
    diversity = _table(tables, "diversity of the population")
    assert {row[0]: row[1:] for row in diversity.rows} == {
        "MH uniform": ["3.0 / 0.75"] * 6 + ["—"],
        "greedy, restarts": ["1.0 / 0.00 [1]"] * 7,
    }


def test_both_averages_at_a_checkpoint_are_over_the_same_runs():
    """The cap stopped MH after 2 graphs on dataset 1, so at the
    checkpoints 4 and 8 both its averages are over dataset 0 alone, 4.0
    and 1.00, and before them over both runs, 3.0 and 0.75. A run that
    reached a checkpoint holds both values there, which come from one
    population: one without the distance, or greedy search without its
    distinct graphs, is an error, not a cell over another set of runs."""
    config = search_config(5, 8, datasets=2, methods=(MH_UNIFORM, GREEDY))
    nan = np.nan
    arrays = search_arrays(config, reference=[0.0, 0.0])
    arrays["distinct"][:, 0] = [[4.0], [2.0]]
    arrays["distance"][:, 0] = [[1.0], [0.5]]
    stop_by_the_cap(arrays, config, 1, 0, 2)
    loaded = {"part": (arrays, {"failures": []}, config)}
    diversity = _table(search_tables(loaded), "diversity of the population")
    assert diversity.rows[0][1:] == ["3.0 / 0.75"] * 5 + ["4.0 / 1.00 [1]"] * 2
    for row, column, name in ((0, 0, "distance"), (1, 1, "distinct")):
        spoiled = {key: value.copy() for key, value in arrays.items()}
        spoiled[name][row, column, -1] = nan
        with pytest.raises(
            ValueError,
            match=f"dataset {row}, {config.methods[column].name}: {name} is "
            "missing on a checkpoint the run reached",
        ):
            search_tables({"part": (spoiled, {"failures": []}, config)})


def test_the_tables_compare_with_mh_uniform_found_by_name():
    """The tuned genetic algorithm is the first method of the part and MH
    uniform the second; MH failed on dataset 4. The genetic algorithm hit
    the minimum after 1, 2, 4, 8 and 5 evaluations, median 4; MH after 3
    and 5 and not on datasets 2 and 3 (B + 1 = 9), median 7 over its 4
    runs. On the four pairs the genetic algorithm is faster by 2, 3, 5
    and 1: every signed rank on one side, exact two-sided p = 2/16; the
    test has four pairs where the median beside it has five runs. H2:
    MH hits on 2 of 5 datasets, the genetic algorithm on all, 0:3 with
    McNemar p = 2/8; medians 7 and 3 on the four pairs. A part without
    MH uniform has nothing to compare with and is an error."""
    tuned = replace(GA_CROSSOVER, name="GA crossover, tuned")
    config = search_config(5, 8, datasets=5, methods=(tuned, MH_UNIFORM))
    nan = np.nan
    arrays = search_arrays(
        config,
        reference=[0.0] * 5,
        failed=[[False, False]] * 4 + [[False, True]],
        hit_evaluations=[[1, 3], [2, 5], [4, 9], [8, 9], [5, nan]],
    )
    loaded = {"part": (arrays, {"failures": []}, config)}
    tables = second_search_tables({}, loaded, {})
    speed = _table(tables, "evaluations to the first hit")
    assert speed.title.endswith(
        "median [fewer evaluations: the method : MH uniform (ranks), "
        "Wilcoxon p against MH uniform]"
    )
    assert [row[1] for row in speed.rows] == [
        "4 [4:0 (ranks 10:0), p=0.12 (exact), 4 pairs]",
        "7 [4]",
    ]
    (row,) = _table(tables, "H2").rows
    assert row[1:] == [
        "GA crossover, tuned",
        "0.40 / 1.00 [1 / 0 failed]",
        "0:3",
        "0.25",
        "7 / 3 [4]",
        "0:4 (ranks 0:10)",
        "0.12 (exact)",
    ]
    alone = search_config(5, 8, datasets=5, methods=(tuned,))
    arrays = search_arrays(alone, reference=[0.0] * 5)
    with pytest.raises(ValueError, match="has no method 'MH uniform'"):
        search_tables({"part": (arrays, {"failures": []}, alone)})
    with pytest.raises(ValueError, match="has no method 'MH uniform'"):
        second_search_tables({}, {"part": (arrays, {}, alone)}, {})


def test_the_final_choice_is_scored_as_a_uniform_pick():
    """The final choice ties three graphs for MH on dataset 1 and two for
    greedy search on dataset 2, where MH failed. The first of the tied
    graphs (the stored ``exact`` and ``hamming``) is an arbitrary one; the
    tables read the uniform pick among them and show the share of ties."""
    config = search_config(5, 8, datasets=3, methods=(MH_UNIFORM, GREEDY))
    nan = np.nan
    arrays = search_arrays(
        config,
        reference=[0.0, 0.0, 0.0],
        failed=[[False, False], [False, False], [True, False]],
        hit_evaluations=[[9, 9], [9, 9], [nan, 9]],
        exact=[[1, 0], [1, 1], [nan, 0]],
        exact_pick=[[1, 0], [1 / 3, 1], [nan, 0.5]],
        hamming=[[0, 2], [0, 0], [nan, 3]],
        hamming_pick=[[0, 2], [2, 0], [nan, 2]],
        chosen_ties=[[1, 1], [3, 1], [nan, 2]],
    )
    tables = search_tables({"part": (arrays, {"failures": []}, config)})
    summary = _table(tables, "against the exact landscape")
    final = "final choice = truth, a tie as a uniform pick"
    # MH: (1 + 1/3 + 0) / 3, the failed run no success.
    assert _cell(summary, "MH uniform", final) == "0.444 [1 failed]"
    assert _cell(summary, "greedy, restarts", final) == "0.500"
    ties = "ties of the final choice"
    assert _cell(summary, "MH uniform", ties) == "0.500 [2]"
    assert _cell(summary, "greedy, restarts", ties) == "0.333"
    assert any("uniform pick among the k" in note for note in summary.notes)
    exact = _table(tables, "the final choice (the lowest loss")
    assert "a tie among k graphs scored as a uniform pick" in exact.title
    assert [row[1] for row in exact.rows] == ["0.444 [1 failed]", "0.500"]
    hamming = _table(tables, "Hamming distance of the final choice")
    assert [row[1] for row in hamming.rows] == ["1.00 [2]", "1.33"]
    shared = _table(tables, "the final choice is a tie")
    assert [row[1] for row in shared.rows] == ["0.500 [2]", "0.333"]


def test_the_final_choice_is_strict_and_tested_against_mh_uniform():
    """On five nodes MH ties two, three and four graphs with the truth
    among them, so its success is fractional; the tuned genetic algorithm
    misses everywhere and greedy search is right on datasets 0 and 2. On
    six nodes every success is 0 or 1, and MH failed on dataset 2 with a
    success stored, which must count as a miss."""
    tuned = replace(GA_CROSSOVER, name="GA crossover, tuned")
    methods = (MH_UNIFORM, tuned, GREEDY)
    loaded = {}
    for nodes, pick, failed in (
        (5, [[1 / 2, 0, 1], [1 / 3, 0, 0], [1 / 4, 0, 1]], [False] * 3),
        (6, [[1, 0, 1], [0, 1, 1], [1, 1, 0]], [False, False, True]),
    ):
        config = search_config(nodes, 8, datasets=3, methods=methods)
        arrays = search_arrays(
            config,
            reference=[0.0] * 3,
            failed=[[flag, False, False] for flag in failed],
            exact_pick=pick,
        )
        loaded[f"n{nodes}"] = (arrays, {"failures": []}, config)
    tables = search_tables(loaded)
    exact = _table(tables, "the final choice (")
    assert exact.columns[1:4] == [
        "n=5: a tie as a uniform pick",
        "n=5: strictly",
        "n=5: against MH uniform",
    ]
    rows = {row[0]: row[1:] for row in exact.rows}
    # Five nodes: MH (1/2 + 1/3 + 1/4) / 3 = 0.361 with no strict success.
    # Against it the successes are fractional: the signed-rank test on the
    # three pairs, all of whose differences have one sign for the genetic
    # algorithm, MH higher by 1/4, 1/3 and 1/2 of ranks 1, 2, 3, p = 2 /
    # 2^3, and for greedy search +1/2, -1/3, +3/4, of ranks 2, 1, 3, so
    # W- = 1 and p = 2 * 2 / 2^3.
    assert rows["MH uniform"][:3] == ["0.361", "0.000", "—"]
    assert rows["GA crossover, tuned"][:3] == [
        "0.000",
        "0.000",
        "0.000 vs 0.361 0:3 (ranks 0:6) p=0.25 (exact)",
    ]
    assert rows["greedy, restarts"][:3] == [
        "0.667",
        "0.667",
        "0.667 vs 0.361 2:1 (ranks 5:1) p=0.5 (exact)",
    ]
    # Six nodes: McNemar, the failed run of MH a miss though it holds 1.
    # Only the genetic algorithm is right on 1 and 2, only MH on 0.
    assert rows["MH uniform"][3:] == ["0.333 [1 failed]"] * 2 + ["—"]
    assert rows["GA crossover, tuned"][3:] == [
        "0.667",
        "0.667",
        "2:1 p=1 [0 / 1 failed]",
    ]
    assert rows["greedy, restarts"][5] == "1:0 p=1 [0 / 1 failed]"
    summary = _table(tables, "n=5: against the exact landscape")
    assert _cell(summary, "MH uniform", "final choice = truth, strictly") == (
        "0.000"
    )
    assert any(note.startswith("Strictly:") for note in summary.notes)


def test_the_notes_of_experiments_2_and_3_say_what_the_tables_read():
    """Experiment 2: the soft sampler puts 0.55, 0.6 and 0.95 of its mass
    on DAGs, 0.700 on average (the median is 0.600); its note says which
    columns read its kept states that are DAGs,
    which the DAGs it evaluated and which the DAGs its chains held.
    Experiment 3: the diffusion algorithm reads the effect tests, which
    took 0.2, 0.3 and 0.43 s on the three datasets with an exact reference
    and 9 s on the fourth, which has none: its seconds leave them out,
    (0.2 + 0.3 + 0.43) / 3 = 0.31 s on average. The final choice is among
    the graphs a run evaluated, at most B, and the graph of the edges
    above 1/2 names its cutoff."""
    sampling = _sampling(3)
    arrays = sampling_arrays(sampling, soft_dag_mass=[0.55, 0.6, 0.95])
    tables = sampling_tables(arrays, {"failures": []}, sampling)
    distance = _table(tables, "distance to the exact distribution")
    (soft,) = [note for note in distance.notes if note.startswith("The soft-")]
    assert soft.startswith(
        "The soft-acyclicity target puts on DAGs a share of its mass of "
        "0.700 on average (smallest 0.550)."
    )
    assert (
        "the distance to π, the edge errors, the edge frequencies and the "
        "rules by frequency (most frequent, median probability, shortlist) "
        "read its kept states that are DAGs, renormalised; the rule 'lowest "
        "loss' and the estimate by weights read the DAGs it evaluated, and "
        "'visited the minimiser' the DAGs its chains held."
    ) in soft
    methods = (MH_UNIFORM, GA_DIFFUSION)
    config = search_config(5, 8, datasets=4, methods=methods)
    arrays = search_arrays(
        config,
        reference=[0.0, 0.0, 0.0, np.nan],
        failed=[[False, False]] * 3 + [[True, True]],
        effects_seconds=[0.2, 0.3, 0.43, 9.0],
    )
    tables = search_tables({"part": (arrays, {"failures": []}, config)})
    cost = _table(tables, "cost of the whole run")
    assert (
        "The seconds of the methods that read the effect tests of the "
        "dataset (GA diffusion) leave the tests out: they are computed once "
        "per dataset before the methods run, 0.31 s on average over 3 "
        "datasets."
    ) in cost.notes
    summary = _table(tables, "against the exact landscape")
    assert summary.columns[-2] == (
        "graph of the edges above 1/2 + 1e-9 = truth (weights)"
    )
    assert any(
        note.startswith("The graph of the edges above 1/2 keeps an edge")
        for note in summary.notes
    )
    exact = _table(tables, "the final choice (")
    assert any(
        note.startswith(
            "The final choice is the graph of the lowest loss among the "
            "distinct graphs the run evaluated, at most B."
        )
        for note in exact.notes
    )


def _tuning_part(setting=None):
    """Two tuning datasets with an exact reference; the crossover
    algorithm failed on dataset 1, reached the minimum after 3 evaluations
    on dataset 0; the diffusion algorithm reached it after 5 on dataset 1
    alone; MH reached it on neither."""
    methods = (MH_UNIFORM, GA_CROSSOVER, GA_DIFFUSION)
    if setting is None:
        config = tuning_config(5, 8, datasets=2, methods=methods)
    else:
        config = priced_tuning_config(
            5, 8, setting, datasets=2, methods=methods
        )
    nan = np.nan
    arrays = search_arrays(
        config,
        reference=[0.0, 0.0],
        failed=[[False, False, False], [False, True, False]],
        hit_evaluations=[[9, 3, 9], [9, nan, 5]],
        evaluations=[[8, 8, 8], [8, nan, 8]],
    )
    return {"tuning": (arrays, {"failures": []}, config)}


def test_the_tuning_tables_count_their_runs_and_name_the_tie_breaker():
    """The crossover algorithm: one hit of two datasets, the failed run a
    miss; the tie-breaker the median of 3 and B + 1 = 9; the evaluated
    graphs of the one run that finished."""
    tables = second_search_tables(_tuning_part(), {}, {})
    cell = (
        "hit share / median evaluations up to the first hit, B + 1 "
        "without one / mean evaluated graphs"
    )
    chosen = _table(tables, "settings of the genetic algorithms chosen")
    assert chosen.columns[2] == chosen.columns[4] == cell
    (row,) = chosen.rows
    assert row[1:] == [
        "GA crossover",
        "0.50 [1 failed] / 6 / 8 [1]",
        "GA diffusion",
        "0.50 / 7 / 8",
    ]
    assert any("B + 1" in note for note in chosen.notes)
    grid = _table(tables, "E3 v2 tuning")
    assert grid.title.endswith(cell)
    assert [row[1] for row in grid.rows] == [
        "0.00 / >8 / 8",
        "0.50 [1 failed] / 6 / 8 [1] (chosen)",
        "0.50 / 7 / 8 (chosen)",
    ]


def test_the_tuning_tables_count_the_datasets_without_a_reference():
    """The datasets of the tuning part above and a third whose exact
    reference failed, so every setting failed there too: the cells are
    over the first two as before, and both tables say that one dataset
    of three is left out."""
    methods = (MH_UNIFORM, GA_CROSSOVER, GA_DIFFUSION)
    config = tuning_config(5, 8, datasets=3, methods=methods)
    nan = np.nan
    arrays = search_arrays(
        config,
        reference=[0.0, 0.0, nan],
        failed=[[False, False, False], [False, True, False], [True] * 3],
        hit_evaluations=[[9, 3, 9], [9, nan, 5], [nan] * 3],
        evaluations=[[8, 8, 8], [8, nan, 8], [nan] * 3],
    )
    tuning = {"tuning": (arrays, {"failures": []}, config)}
    tables = second_search_tables(tuning, {}, {})
    left = "Datasets left out because their exact reference failed: "
    chosen = _table(tables, "settings of the genetic algorithms chosen")
    (row,) = chosen.rows
    assert row[2] == "0.50 [1 failed] / 6 / 8 [1]"
    assert chosen.notes[-1] == f"{left}{row[0]} 1 of 3."
    grid = _table(tables, "E3 v2 tuning")
    assert grid.rows[1][1] == "0.50 [1 failed] / 6 / 8 [1] (chosen)"
    assert grid.notes[-1] == f"{left}n=5 1 of 3."
    # The rule is stated beside that of the tuning of the price, which
    # counts a dataset it could not build as a failed run instead.
    rule = "A tuning dataset without an exact reference is left out for "
    rule += "every setting, so that all are judged on the same datasets"
    assert all(any(rule in n for n in t.notes) for t in (chosen, grid))


def test_a_median_halfway_between_two_counts_keeps_its_half():
    """Both algorithms reached the minimum on both tuning datasets, the
    crossover algorithm after 2 and 3 evaluations, median 2.5, the
    diffusion algorithm after 2 and 4, median 3; MH reached it on
    neither, B + 1 = 9 twice."""
    methods = (MH_UNIFORM, GA_CROSSOVER, GA_DIFFUSION)
    config = tuning_config(5, 8, datasets=2, methods=methods)
    arrays = search_arrays(
        config,
        reference=[0.0, 0.0],
        hit_evaluations=[[9, 2, 2], [9, 3, 4]],
        evaluations=[[8, 8, 8], [8, 8, 8]],
    )
    tuning = {"tuning": (arrays, {"failures": []}, config)}
    tables = second_search_tables(tuning, {}, {})
    chosen = _table(tables, "settings of the genetic algorithms chosen")
    (row,) = chosen.rows
    assert row[1:] == [
        "GA crossover",
        "1.00 / 2.5 / 8",
        "GA diffusion",
        "1.00 / 3 / 8",
    ]
    grid = _table(tables, "E3 v2 tuning")
    assert [row[1] for row in grid.rows] == [
        "0.00 / >8 / 8",
        "1.00 / 2.5 / 8 (chosen)",
        "1.00 / 3 / 8 (chosen)",
    ]


def test_computations_up_to_the_first_hit_keep_the_half_of_a_median():
    """MH hit the exact minimum on datasets 0-3 after 2, 3, 4 and 100
    local computations and missed on dataset 4, where the part stores
    none: median 3.5 over four hits (the mean is 27.25). Greedy search
    never hit. A run that hit
    without its count is a defect of the part, named with its dataset,
    method and measure, in every table that reads the part."""
    config = search_config(5, 8, datasets=5, methods=(MH_UNIFORM, GREEDY))
    nan = np.nan
    arrays = search_arrays(
        config,
        reference=[0.0] * 5,
        hit_evaluations=[[3, 9], [4, 9], [5, 9], [6, 9], [9, 9]],
        hit_computations=[[2, nan], [3, nan], [4, nan], [100, nan]]
        + [[nan, nan]],
    )
    loaded = {"e3v2_n5_known": (arrays, {"failures": []}, config)}
    table = _table(search_tables(loaded), "local computations up to")
    assert [row[1] for row in table.rows] == ["3.5 [4]", "n/a"]
    arrays["measures"][1, 0, SEARCH_MEASURES.index("hit_computations")] = nan
    message = (
        "e3v2_n5_known, dataset 1, MH uniform: hit_computations is missing "
        "on a run that hit the exact minimum"
    )
    with pytest.raises(ValueError, match=message):
        search_tables(loaded)
    with pytest.raises(ValueError, match=message):
        second_search_tables(loaded, {}, {})


def test_diffusion_is_marked_beside_a_criterion_of_regime_0():
    """The diffusion algorithm reads effect tests computed from the
    interventional regimes; beside the observational criterion, which
    reads regime 0 alone, its rows carry a mark that a note explains."""
    methods = (MH_UNIFORM, GA_DIFFUSION)
    loaded = {}
    for setting in ("observational", "known"):
        config = priced_tuning_config(
            5, 8, setting, datasets=2, methods=methods
        )
        loaded[setting] = (search_arrays(config), {"failures": []}, config)
    tables = search_tables(loaded)
    marked = _table(
        tables,
        "observational + γ=ln(m)/2, known targets, n=5: "
        "against the exact landscape",
    )
    assert [row[0] for row in marked.rows] == [
        "exact π",
        "MH uniform",
        "GA diffusion †",
    ]
    assert any(
        note.startswith("†: the method reads the effect tests")
        for note in marked.notes
    )
    plain = next(
        table
        for table in tables
        if "against the exact landscape" in table.title
        and not table.title.startswith("E3, observational")
    )
    assert [row[0] for row in plain.rows][-1] == "GA diffusion"
    assert not any("†" in note for note in plain.notes)
    grid = _table(
        second_search_tables(_tuning_part("observational"), {}, {}),
        "E3 v2 tuning",
    )
    assert [row[0] for row in grid.rows] == [
        "MH uniform",
        "GA crossover",
        "GA diffusion †",
    ]


def test_the_longer_run_pairs_the_datasets_with_both_references():
    """The exact reference of dataset 1 failed in the longer run, which
    therefore failed there; the other two datasets are compared. With
    B = 64 MH missed the minimum on dataset 0 and hit it on dataset 2;
    the longer run hit it on both."""
    shorter = search_config(4, 64, datasets=3, methods=(MH_UNIFORM,), cap=1)
    longer = longer_config(
        4, 64, False, datasets=3, methods=(MH_UNIFORM,), cap=1
    )
    nan = np.nan
    short = search_arrays(
        shorter,
        reference=[0.0, 0.0, 0.0],
        truth_loss=[0.0, 0.0, 0.0],
        hit_evaluations=[[65], [10], [10]],
        digest=[["d0"], ["d1"], ["d2"]],
    )
    stop_by_the_cap(short, shorter, 0, 0, 55)
    short["true_mask"][:, 0] = True
    short["best"][:] = [[[1.0] * 7], [[1.0] * 3 + [0.0] * 4]] + [
        [[1.0] * 3 + [0.0] * 4]
    ]
    long = search_arrays(
        longer,
        reference=[0.0, nan, 0.0],
        truth_loss=[0.0, nan, 0.0],
        failed=[[False], [True], [False]],
        hit_evaluations=[[62], [nan], [10]],
        digest=[["d0"], [""], ["d2"]],
    )
    long["true_mask"][:, 0] = True
    long["best"][:] = [[[1.0] * 6 + [0.0] * 3], [[nan] * 9]] + [
        [[1.0] * 3 + [0.0] * 6]
    ]

    def table(short=short):
        tables = second_search_tables(
            {},
            {"short": (short, {"failures": []}, shorter)},
            {"long": (long, {"failures": []}, longer)},
        )
        return _table(tables, "the samplers with B=64")

    row = ["MH uniform", "0.500", "1.000", "1:0 p=1", "0.500", "0.000"]
    left = "failed in the run with B=64 or in the longer run: 1 of 3"
    assert table().rows == [row]
    assert any(left in note for note in table().notes)
    # Each run is read with the loss of the truth of its own part, and the
    # two parts must agree on it.
    other = {name: value.copy() for name, value in short.items()}
    other["truth_loss"][2] = 1.0
    with pytest.raises(ValueError, match="other losses on dataset 2"):
        table(other)
    # The run with B = 64 failed on dataset 2 and stored no digest there:
    # a miss, on a dataset whose data no digest confirms. On dataset 0 it
    # missed and its best loss stayed above the truth.
    failed = {name: value.copy() for name, value in short.items()}
    _fail(failed, 2, 0)
    failed["digest"][2] = ""
    blind = table(failed)
    assert blind.rows == [
        ["MH uniform", "0.000 [1 failed]", "1.000", "2:0 p=0.5"]
        + ["1.000 [1]", "0.000"]
    ]
    assert (
        "Datasets on which every run of one of the two parts failed, so "
        "that no digest confirms that both saw the same data; its runs "
        "there are misses: 1 of 2."
    ) in blind.notes
    # A run that finished stores the digest of its data.
    failed["digest"][0] = ""
    with pytest.raises(ValueError, match="finished on dataset 0 stored no"):
        table(failed)
    # A dataset that could not be built holds a placeholder for its truth,
    # which is not compared either.
    long["true_mask"][1] = False
    assert table().rows == [row]
    # Two truths on a dataset that both runs have is still an error.
    long["true_mask"][0, 1] = True
    with pytest.raises(ValueError, match="not on the datasets of the part"):
        table()


def test_one_digest_of_a_part_confirms_its_data():
    """MH failed on the one dataset in the run with B = 64 and stored no
    digest; population MH finished there and stored one, which confirms
    the data: the note on datasets without a digest stays out."""
    methods = (MH_UNIFORM, POPULATION_MH)
    shorter = search_config(4, 64, datasets=1, methods=methods, cap=1)
    longer = longer_config(4, 64, False, datasets=1, methods=methods, cap=1)
    short = search_arrays(shorter, digest=[["", "d0"]])
    _fail(short, 0, 0)
    long = search_arrays(longer, digest=[["d0", "d0"]])
    tables = second_search_tables(
        {},
        {"short": (short, {"failures": []}, shorter)},
        {"long": (long, {"failures": []}, longer)},
    )
    table = _table(tables, "the samplers with B=64")
    assert table.rows[0][1] == "0.000 [1 failed]"
    assert not [note for note in table.notes if "no digest" in note]


def test_a_hit_at_the_last_evaluation_counts_in_both_runs():
    """MH hit the exact minimum at its 64th evaluation on dataset 0 in
    both runs, which agree up to 64; on dataset 1 the run with B = 64
    missed and the longer run hit at its 256th, its last."""
    shorter = search_config(4, 64, datasets=2, methods=(MH_UNIFORM,), cap=1)
    longer = longer_config(
        4, 64, False, datasets=2, methods=(MH_UNIFORM,), cap=1
    )
    digest = [["d0"], ["d1"]]
    short = search_arrays(shorter, hit_evaluations=[[64], [65]], digest=digest)
    short["best"][:] = [[[1.0] * 6 + [0.0]], [[1.0] * 7]]
    long = search_arrays(longer, hit_evaluations=[[64], [256]], digest=digest)
    long["best"][:] = [[[1.0] * 6 + [0.0] * 3], [[1.0] * 8 + [0.0]]]
    tables = second_search_tables(
        {},
        {"short": (short, {"failures": []}, shorter)},
        {"long": (long, {"failures": []}, longer)},
    )
    table = _table(tables, "the samplers with B=64")
    row = ["MH uniform", "0.500", "1.000", "1:0 p=1", "0.500", "0.000"]
    assert table.rows == [row]


def test_the_longer_run_is_joined_to_its_part_by_the_dataset_index():
    """With B = 64 MH hit the minimum on dataset 0 and missed it on 1 and
    2; the longer run failed on 0, where its exact reference failed, and
    hit the minimum on 1 after 62 evaluations and on 2 after 100. The rows
    of a part need not follow the order of the datasets: with the rows of
    the longer part reversed, its index too, the table must not change,
    and a dataset that only one part holds is left out and counted."""
    shorter = search_config(4, 64, datasets=3, methods=(MH_UNIFORM,), cap=1)
    longer = longer_config(
        4, 64, False, datasets=3, methods=(MH_UNIFORM,), cap=1
    )
    nan = np.nan
    short = search_arrays(
        shorter,
        reference=[0.0] * 3,
        truth_loss=[0.0] * 3,
        hit_evaluations=[[10], [65], [65]],
        digest=[["d0"], ["d1"], ["d2"]],
    )
    stop_by_the_cap(short, shorter, 1, 0, 55)
    short["best"][:] = [[[1.0] * 4 + [0.0] * 3], [[1.0] * 7], [[1.0] * 7]]
    long = search_arrays(
        longer,
        reference=[nan, 0.0, 0.0],
        truth_loss=[nan, 0.0, 0.0],
        failed=[[True], [False], [False]],
        hit_evaluations=[[nan], [62], [100]],
        digest=[[""], ["d1"], ["d2"]],
    )
    long["best"][:] = [[[nan] * 9], [[1.0] * 6 + [0.0] * 3]] + [
        [[1.0] * 7 + [0.0] * 2]
    ]

    def table(long):
        tables = second_search_tables(
            {},
            {"short": (short, {"failures": []}, shorter)},
            {"long": (long, {"failures": []}, longer)},
        )
        return _table(tables, "the samplers with B=64")

    # Datasets 1 and 2: missed at 64 and hit at 256, the truth below the
    # best loss at 64 on both and at 256 on neither. Dataset 2 did not
    # stop at the cap, and both runs hold the same best loss at 64 there.
    row = ["MH uniform", "0.000", "1.000", "2:0 p=0.5", "1.000", "0.000"]
    assert table(long).rows == [row]
    assert any("MH uniform 1 of 1 datasets" in n for n in table(long).notes)
    reversed_rows = {name: value[::-1] for name, value in long.items()}
    assert table(reversed_rows).rows == [row]
    sliced = {name: value[1:] for name, value in long.items()}
    one_side = table(sliced)
    assert one_side.rows == [row]
    held = (
        "The two runs hold 2 datasets in common; left out because only one "
        "of the two holds them: 1."
    )
    assert held in one_side.notes
    # A longer run configured with two datasets against a part of three is
    # compared on the two that both hold, as above.
    tables = second_search_tables(
        {},
        {"short": (short, {"failures": []}, shorter)},
        {"long": (sliced, {"failures": []}, replace(longer, datasets=2))},
    )
    fewer = _table(tables, "the samplers with B=64")
    assert (fewer.rows, held in fewer.notes) == ([row], True)
    # No dataset in common leaves nothing to compare.
    apart = dict(sliced, index=sliced["index"] + 3)
    with pytest.raises(ValueError, match="share no dataset"):
        table(apart)
    # Two parts with budget B on the same condition leave no single one.
    with pytest.raises(ValueError, match="more than one part with budget B"):
        second_search_tables(
            {},
            {
                "short": (short, {"failures": []}, shorter),
                "again": (short, {"failures": []}, shorter),
            },
            {"long": (long, {"failures": []}, longer)},
        )
    # A part that holds a dataset twice leaves no single row to pair.
    twice = {name: value[[1, 1, 2]] for name, value in long.items()}
    with pytest.raises(ValueError, match="longer run holds dataset 1 twice"):
        table(twice)
    # The same index with other data in the two parts is an error.
    long["digest"][2] = "dx"
    with pytest.raises(ValueError, match="dataset 2 has other digests"):
        table(long)
