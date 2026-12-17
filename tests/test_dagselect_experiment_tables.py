"""Tables of experiments 2 and 3 on hand-made stored arrays.

Every cell is checked against a number worked out here from the arrays,
so a table that reads another measure, another row or another dataset
fails.
"""

import json
import re
from dataclasses import replace

import numpy as np

from dagselect.experiment import Condition
from dagselect.experiment_criteria import CRITERIA, PRICED
from dagselect.experiment_metrics import calibration
from dagselect.experiment_sampling import MEASURES as SAMPLING_MEASURES
from dagselect.experiment_sampling import PRICED_SAMPLERS, SamplingConfig
from dagselect.experiment_sampling import _layout as sampling_layout
from dagselect.experiment_search import (
    GA_CROSSOVER,
    GREEDY,
    MH_UNIFORM,
    longer_config,
    priced_tuning_config,
    search_config,
)
from dagselect.experiment_search import MEASURES as SEARCH_MEASURES
from dagselect.experiment_search_task import _layout
from dagselect.experiment_tables import (
    Table,
    _failure_table,
    as_dicts,
    markdown,
    sampling_tables,
    search_tables,
    second_search_tables,
    spread_tables,
)

METHODS = (MH_UNIFORM, GREEDY)
SAMPLERS = tuple(
    sampler
    for sampler in PRICED_SAMPLERS
    if sampler.name in ("MH uniform", "MH all graphs, soft acyclicity")
)


def search_arrays(config, **values):
    """The arrays of a search part in its stored layout, every number 0
    but the evaluated graphs, B, as for runs that spent their budget, and
    nothing failed, then the values given: ``values`` maps a name of the
    part to an array, or a measure of ``SEARCH_MEASURES`` to a (dataset,
    method) array."""
    arrays = {}
    for name, empty in _layout(config).items():
        empty = np.asarray(empty)
        if empty.dtype.kind == "f":
            empty = np.zeros_like(empty)
        arrays[name] = np.stack([empty] * config.datasets)
    arrays["index"] = np.arange(config.datasets)
    evaluations = SEARCH_MEASURES.index("evaluations")
    arrays["measures"][..., evaluations] = config.budget
    for name, value in values.items():
        if name in SEARCH_MEASURES:
            arrays["measures"][..., SEARCH_MEASURES.index(name)] = value
        else:
            arrays[name] = np.asarray(value)
    return arrays


POPULATION_AT_MARKS = ("distinct", "distance", "stagnation", "elapsed")


def stop_by_the_cap(arrays, config, row, column, evaluations):
    """Make the run of method ``column`` on dataset ``row`` one that the
    cap on proposals stopped after ``evaluations`` graphs, as the part
    stores it: marked capped, and without a population at the
    checkpoints it did not reach."""
    stored = arrays["measures"][row, column]
    stored[SEARCH_MEASURES.index("capped")] = 1
    stored[SEARCH_MEASURES.index("evaluations")] = evaluations
    beyond = np.asarray(config.marks) > evaluations
    for name in POPULATION_AT_MARKS:
        arrays[name][row, column, beyond] = np.nan


def test_the_spread_table_reads_pi_and_the_methods_at_b():
    """Two settings of three datasets; in the second the reference of
    dataset 1 failed, so every method failed there, and greedy search
    failed on dataset 2 besides."""
    known = priced_tuning_config(5, 8, "known", datasets=3, methods=METHODS)
    single = priced_tuning_config(5, 8, "single", datasets=3, methods=METHODS)
    nan = np.nan
    first = search_arrays(
        known,
        log_relative=np.log([1.25, 2.0, 1.0]),
        exact_minimisers=[1, 1, 2],
        covered=[[0.99, 0.3], [0.95, 0.91], [0.5, 0.9]],
        weights_max_error=[[0.1, 0.4], [0.2, 0.6], [0.3, 0.8]],
        frequencies_max_error=[[0.5, nan], [0.7, nan], [0.9, nan]],
        final_max_error=[[0.6, 0.0], [0.6, 0.5], [0.6, 1.0]],
    )
    second = search_arrays(
        single,
        reference=[1.0, nan, 2.0],
        log_relative=[np.log(2.0), nan, np.log(4.0)],
        exact_minimisers=[1, nan, 3],
        failed=[[False, False], [True, True], [False, True]],
        covered=[[0.95, 0.2], [nan, nan], [0.5, nan]],
        weights_max_error=[[0.1, 0.3], [nan, nan], [0.2, nan]],
        frequencies_max_error=[[0.4, nan], [nan, nan], [0.6, nan]],
        final_max_error=[[0.5, 0.7], [nan, nan], [0.5, nan]],
    )
    (table,) = spread_tables(
        {
            "known": (first, {}, known),
            "single": (second, {}, single),
        }
    )
    assert "n=5, B=8" in table.title
    label = "pooled + γ=ln(m)/2, 1 random target, known"
    rows = {(row[0], row[1]): row[2:] for row in table.rows}
    # Medians of 1/1.25, 1/2, 1 and of 1/2, 1/4.
    assert rows["pooled + γ=ln(m)/2, known targets", "π"][:2] == [
        "0.800",
        "1.0",
    ]
    assert rows[label, "π"][:2] == ["0.375", "2.0"]
    assert rows["pooled + γ=ln(m)/2, known targets", "MH uniform"] == [
        "—",
        "—",
        "0.950",
        "0.667",
        "0.200 / 0.700 / 0.600",
    ]
    # 0.9 itself is covered: two of three.
    assert rows["pooled + γ=ln(m)/2, known targets", "greedy, restarts"][
        2:4
    ] == ["0.900", "0.667"]
    assert rows[label, "MH uniform"][2:] == [
        "0.725",
        "0.500",
        "0.150 / 0.500 / 0.500",
    ]
    # Greedy search ran on one of the two datasets with a reference: the
    # mass and the errors are over that run, and the share covered counts
    # the failed run as not covered.
    assert rows[label, "greedy, restarts"][2:] == [
        "0.200 [1]",
        "0.000 [1 failed]",
        "0.300 [1] / — / 0.700 [1]",
    ]
    assert any(f"{label} 1" in note for note in table.notes)


def test_the_spread_of_pi_is_printed_in_both_versions_of_the_search():
    """The second version, the pooled likelihood with the stability term
    and no added price, prints how spread pi is as the version with the
    doubled price does, under a title that does not claim that price, nor
    does a size that holds parts of both. The mode of pi has the
    probability exp(-log_relative): the median of 1, 1/2 and 1/4 is 1/2;
    the minimisers 1, 2 and 3, median 2."""
    plain = search_config(5, 8, datasets=3, methods=METHODS)
    priced = priced_tuning_config(5, 8, "known", datasets=3, methods=METHODS)
    parts = {}
    for config, head in (
        (plain, "E3, n=5"),
        (priced, "E3 with the doubled price, n=5"),
    ):
        arrays = search_arrays(
            config,
            reference=[0.0] * 3,
            log_relative=np.log([1.0, 2.0, 4.0]),
            exact_minimisers=[1, 2, 3],
        )
        loaded = {"part": (arrays, {"failures": []}, config)}
        parts[head] = loaded["part"]
        tables = second_search_tables({}, loaded, {})
        (spread,) = [t for t in tables if "how spread π" in t.title]
        assert spread.title == (
            f"{head}, B=8: how spread π is in each setting, and the methods "
            "against it"
        )
        assert spread.rows[0][1:4] == ["π", "0.500", "2.0"]
        tables = second_search_tables({}, loaded, {}, settings=False)
        assert not [t for t in tables if "how spread π" in t.title]
    (spread,) = spread_tables(parts)
    assert spread.title.startswith("E3, n=5, B=8: how spread π")


def test_each_setting_has_tables_of_its_own():
    """The settings with every node and with one random target share the
    criterion and the place of the targets; their parts must not be
    merged into one group of sizes."""
    known = priced_tuning_config(5, 8, "known", datasets=2, methods=METHODS)
    single = priced_tuning_config(5, 8, "single", datasets=2, methods=METHODS)
    tables = search_tables(
        {
            "known": (search_arrays(known), {"failures": []}, known),
            "single": (search_arrays(single), {"failures": []}, single),
        }
    )
    summaries = [
        table.title
        for table in tables
        if "against the exact landscape" in table.title
    ]
    assert summaries == [
        "E3, pooled + γ=ln(m)/2, known targets, n=5: against the exact "
        "landscape, B=8, 2 datasets",
        "E3, pooled + γ=ln(m)/2, 1 random target, known, n=5: against the "
        "exact landscape, B=8, 2 datasets",
    ]


def sampling_arrays(config, **values):
    """The arrays of a sampling part with one target and one checkpoint
    in their stored layout, every number 0 and nothing failed, then the
    values given: a name of the part to an array, or a measure of
    ``SAMPLING_MEASURES`` to a (dataset, sampler) array."""
    arrays = {}
    for name, empty in sampling_layout(config).items():
        empty = np.asarray(empty)
        if empty.dtype.kind == "f":
            empty = np.zeros_like(empty)
        arrays[name] = np.stack([empty] * config.datasets)
    arrays["index"] = np.arange(config.datasets)
    arrays["target"] = np.zeros(config.datasets, dtype=int)
    for name, value in values.items():
        if name in SAMPLING_MEASURES:
            at = SAMPLING_MEASURES.index(name)
            arrays["measures"][:, :, 0, at] = value
        else:
            arrays[name] = np.asarray(value, dtype=arrays[name].dtype)
    return arrays


def _sampling(datasets):
    criterion = next(c for c in CRITERIA if c.name == PRICED[False])
    return SamplingConfig(
        datasets=datasets,
        condition=Condition(nodes=3),
        checkpoints=(10,),
        targets=(criterion,),
        samplers=SAMPLERS,
    )


def _tables(arrays, config):
    tables = sampling_tables(arrays, {"failures": []}, config)
    return {table.title.split(": ", 1)[1]: table for table in tables[:-1]}


def _rows(table):
    return {row[0]: row[2:] for row in table.rows}


def test_the_rules_count_ties_and_failed_runs():
    """Four datasets. The exact minimiser is the truth on 0 and 3, one of
    three tied minimisers on 1 and misses on 2. The soft sampler failed
    on dataset 3 and kept no DAG on dataset 0, where the rules that read
    the kept states have no graph."""
    config = _sampling(4)
    nan = np.nan
    arrays = sampling_arrays(
        config,
        exact_pick=[1, 1 / 3, 0, 1],
        exact_unique=[1, 0, 0, 1],
        failed=[[False, False], [False, False], [False, False], [False, True]],
        visited_minimiser=[[1, 1], [1, 1], [0, 1], [1, nan]],
    )
    truth, minimiser = arrays["rule_truth"], arrays["rule_minimiser"]
    # (dataset, rule) of MH uniform, then of the soft sampler.
    truth[:, 0, 0] = [[1, 1, 1, 1], [0.5, 0, 0, 0], [0, 0, 0, 0], [1, 1, 0, 1]]
    minimiser[:, 0, 0] = [[1, 1, 1, 1], [1, 0, 0, 0], [0, 0, 0, 0], [1] * 4]
    truth[:, 1, 0] = [[1, nan, nan, nan], [0.5, 0, 0, 0], [0] * 4, [nan] * 4]
    minimiser[:, 1, 0] = [[1, nan, nan, nan], [1, 0, 0, 0], [1, 1, 1, 1]] + [
        [nan] * 4
    ]
    tables = _tables(arrays, config)
    rules = _rows(
        tables["the chosen graph is an exact minimiser / selects the truth"]
    )
    # The exact side: the truth with chance 1, 1/3, 0 and 1; uniquely on
    # datasets 0 and 3.
    assert rules["exact minimiser of J"] == ["— / 0.583"] * 4 + ["0.500"]
    assert rules["MH uniform"] == [
        "0.750 / 0.625",
        "0.500 / 0.500",
        "0.500 / 0.250",
        "0.500 / 0.500",
        "—",
    ]
    soft = "MH all graphs, soft acyclicity"
    assert rules[soft] == [
        "0.750 / 0.375 [1 failed]",
        "0.250 / 0.000 [1 failed]",
        "0.250 / 0.000 [1 failed]",
        "0.250 / 0.000 [1 failed]",
    ] + ["—"]
    tests = _rows(
        tables[
            "H1, the chosen graph against the exact minimiser on selecting "
            "the truth"
        ]
    )
    # The exact side is fractional on dataset 1, so both rules take the
    # signed-rank test; there one pair differs, by 1/6 and by -1/3.
    assert tests["MH uniform"][:2] == [
        "0.625 vs 0.583 p=1 (exact)",
        "0.500 vs 0.583 p=1 (exact)",
    ]
    # The soft sampler ran on three datasets. Its rule "most frequent" has
    # no graph on dataset 0, a miss as in the table of the rules, so it
    # loses to the exact side on datasets 0 and 1: p = 2 / 2^2.
    assert tests[soft][:2] == [
        "0.500 vs 0.444 p=1 (exact) [3]",
        "0.000 vs 0.444 p=0.5 (exact) [3]",
    ]
    distance = tables["distance to the exact distribution"]
    assert any("compared with π on DAGs alone" in n for n in distance.notes)
    column = distance.columns.index("visited the minimiser")
    visited = {row[0]: row[column] for row in distance.rows}
    assert visited == {"MH uniform": "0.750", soft: "0.750 [1 failed]"}


def test_mcnemar_pairs_every_dataset_when_both_sides_are_0_or_1():
    config = _sampling(3)
    arrays = sampling_arrays(
        config,
        exact_pick=[1, 0, 1],
        failed=[[False, False], [False, False], [False, True]],
    )
    arrays["rule_truth"][:, :, 0, 0] = [[0, 1], [1, 1], [1, np.nan]]
    tests = _tables(arrays, config)[
        "H1, the chosen graph against the exact minimiser on selecting the "
        "truth"
    ]
    rows = _rows(tests)
    # Only the rule is right on dataset 1, only the exact minimiser on 0;
    # the failed run of the soft sampler on dataset 2 is a miss.
    assert rows["MH uniform"][0] == "1:1 p=1"
    assert rows["MH all graphs, soft acyclicity"][0] == "1:1 p=1 [1 failed]"
    assert any("McNemar" in note for note in tests.notes)
    assert any("normal approximation" in note for note in tests.notes)


def test_a_dataset_without_its_exact_target_is_left_out():
    """The exact target failed on dataset 1, so every sampler failed
    there and nothing of it is stored; the soft sampler kept no DAG on
    dataset 0, where its distance to pi and its edge frequencies are
    undefined."""
    config = _sampling(3)
    nan = np.nan
    arrays = sampling_arrays(
        config,
        exact_pick=[1, nan, 0],
        exact_unique=[1, nan, 0],
        failed=[[False, False], [True, True], [False, False]],
        tv_pi=[[0.2, nan], [nan, nan], [0.4, 0.3]],
        edge_error_max=[[0.34, 0.1], [nan, nan], [0.5, 0.2]],
        edge_error=[[0.25, 0.1], [nan, nan], [0.1, 0.1]],
        visited_minimiser=[[1, 0], [nan, nan], [1, 1]],
    )
    arrays["exact_marginals"][:] = [[0.9, 0.1, 0.2, 0.7, 0.4, 0.3]]
    arrays["true_mask"][:] = [[True, False, False, True, False, False]]
    frequencies = arrays["edge_frequencies"]
    frequencies[0, 1] = nan
    frequencies[1] = nan
    frequencies[2, :, 0] = [[0.8, 0.2, 0.1, 0.9, 0.5, 0.0]] * 2
    tables = _tables(arrays, config)
    distance = tables["distance to the exact distribution"]
    soft = "MH all graphs, soft acyclicity"
    rows = _rows(distance)
    columns = distance.columns[2:]
    uniform = dict(zip(columns, rows["MH uniform"], strict=True))
    assert [
        uniform[name]
        for name in (
            "TV to π over DAGs",
            "largest edge error vs π",
            "mean edge error vs π",
            "visited the minimiser",
        )
    ] == ["0.300", "0.420", "0.175", "1.000"]
    assert rows[soft][columns.index("TV to π over DAGs")] == "0.300 [1]"
    assert any("1 of 3" in note for note in distance.notes)
    rules = _rows(
        tables["the chosen graph is an exact minimiser / selects the truth"]
    )
    assert rules["exact minimiser of J"][-1] == "0.500"
    reliability = _rows(
        tables["calibration of edge frequencies against the true edges"]
    )
    # Pooled over dataset 2 alone of the two with an exact target.
    kept = calibration(frequencies[2:, 1, 0], arrays["true_mask"][2:])
    assert reliability[soft] == [
        f"{kept.brier:.4f} / {kept.expected_error:.4f} [1]"
    ]


def _named(tables, part):
    return next(table for table in tables if part in table.title)


def test_a_failed_run_is_a_miss_and_a_failed_reference_is_left_out():
    """Three datasets: the reference of dataset 2 failed, so every method
    failed there; MH failed on dataset 1 besides. MH reached the minimum
    on dataset 0, the genetic algorithm on dataset 1, greedy search on
    none; greedy search finished no climb on dataset 0."""
    tuned = replace(GA_CROSSOVER, name="GA crossover, tuned")
    config = search_config(
        5, 8, datasets=3, methods=(MH_UNIFORM, tuned, GREEDY)
    )
    nan = np.nan
    mass = np.array([[0.9, 0.2, 0.5], [nan, 0.95, 0.4], [nan] * 3])
    arrays = search_arrays(
        config,
        reference=[0.0, 0.0, nan],
        truth_loss=[0.0, 1.0, nan],
        exact_unique=[1.0, 0.0, nan],
        failed=[[False, False, False], [True, False, False], [True] * 3],
        hit_evaluations=[[3, 9, 9], [nan, 5, 9], [nan] * 3],
        exact_pick=[[1, 0, 0], [nan, 1, 0], [nan] * 3],
        covered=mass,
        log_covered=np.log(mass),
        finished_climbs=[[nan, nan, 0], [nan, nan, 2], [nan] * 3],
    )
    arrays["best"][:] = np.where(
        (
            arrays["measures"][..., SEARCH_MEASURES.index("hit_evaluations")]
            <= 8
        )[..., None],
        0.0,
        1.0,
    )
    loaded = {"part": (arrays, {"failures": []}, config)}
    tables = search_tables(loaded)
    summary = _named(tables, "against the exact landscape")
    rows = {row[0]: row[1:] for row in summary.rows}
    # One hit of two datasets with a reference, the failed run a miss.
    assert rows["MH uniform"][:3] == [
        "0.500 [1 failed]",
        "3 [1]",
        "0.500 [1 failed]",
    ]
    assert rows["GA crossover, tuned"][:3] == ["0.500", "7", "0.500"]
    assert rows["greedy, restarts"][:3] == ["0.000", ">8", "0.000"]
    assert any("1 of 3" in note for note in summary.notes)
    # Over the two datasets with a reference: the truth is a minimiser on
    # dataset 0 alone, and the unique one there.
    among = (
        "The truth is an exact minimiser on 0.500 of the datasets and the "
        "unique one on 0.500."
    )
    assert any(among in table.notes for table in tables)
    paired = _named(tables, "MH against the optimisers")
    (row,) = [
        r for r in paired.rows if r[1] == "MH uniform against greedy, restarts"
    ]
    assert row[2:5] == ["0.50 / 0.00 [1 / 0 failed]", "1:0", "1"]
    # Wilcoxon on dataset 0 alone, where both ran and MH covers more.
    assert row[5:] == ["0.900 / 0.500 [1]", "1:0 (ranks 1:0)", "1 (exact)"]
    # McNemar pairs dataset 1 too: the failed run of MH is a miss against
    # the hit of the genetic algorithm.
    (row,) = [
        r
        for r in paired.rows
        if r[1] == "MH uniform against GA crossover, tuned"
    ]
    assert row[2:5] == ["0.50 / 0.50 [1 / 0 failed]", "1:1", "1"]
    hit = _named(tables, "the exact minimum is reached within the budget")
    assert [r[1] for r in hit.rows] == ["0.500 [1 failed]", "0.500", "0.000"]
    curve = _named(tables, "the best loss after k evaluations")
    assert curve.rows[0][-1] == "0.500 [1 failed]"
    assert curve.notes[0].startswith(
        "The truth is an exact minimiser on 0.500"
    )
    diversity = _named(tables, "diversity of the population")
    assert any(
        "no climb finished on 1 of 2 datasets" in note
        for note in diversity.notes
    )
    (hypothesis,) = [
        t for t in second_search_tables({}, loaded, {}) if "H2" in t.title
    ]
    (row,) = hypothesis.rows
    assert row[1:5] == [
        "GA crossover, tuned",
        "0.50 / 0.50 [1 / 0 failed]",
        "1:1",
        "1",
    ]


def test_the_paired_masses_are_compared_by_their_logarithms():
    """On three datasets both methods cover a mass that rounds to 0, MH
    always the larger: its logarithm is above that of greedy search on
    each, by 100, 10 and 200, of ranks 2, 1 and 3, so the exact Wilcoxon
    p is 2 / 2^3 = 0.25, where the masses alone have no pair that
    differs."""
    config = search_config(5, 8, datasets=3, methods=METHODS)
    arrays = search_arrays(
        config,
        reference=[0.0, 0.0, 0.0],
        hit_evaluations=[[9, 9]] * 3,
        covered=[[0.0, 0.0]] * 3,
        log_covered=[[-800.0, -900.0], [-750.0, -760.0], [-1e3, -1.2e3]],
    )
    loaded = {"part": (arrays, {"failures": []}, config)}
    paired = _named(search_tables(loaded), "MH against the optimisers")
    (row,) = paired.rows
    assert row[5:] == ["0.000 / 0.000", "3:0 (ranks 6:0)", "0.25 (exact)"]


def test_the_run_with_budget_b_is_read_from_its_own_part():
    """MH with B = 64 and a cap of one proposal per graph stopped at 55
    evaluations without a hit on dataset 0; the longer run on the same
    streams went on and hit the minimum at 62. At B the table must say
    the run with budget B missed."""
    shorter = search_config(4, 64, datasets=2, methods=(MH_UNIFORM,), cap=1)
    longer = longer_config(
        4, 64, False, datasets=2, methods=(MH_UNIFORM,), cap=1
    )
    assert longer.budget == 256 and 64 in longer.marks
    short = search_arrays(
        shorter,
        reference=[0.0, 0.0],
        truth_loss=[0.0, 0.0],
        hit_evaluations=[[65], [10]],
        digest=[["d0"], ["d1"]],
    )
    stop_by_the_cap(short, shorter, 0, 0, 55)
    short["best"][:] = [[[1.0] * 7], [[1.0] * 3 + [0.0] * 4]]
    long = search_arrays(
        longer,
        reference=[0.0, 0.0],
        truth_loss=[0.0, 0.0],
        hit_evaluations=[[62], [10]],
        digest=[["d0"], ["d1"]],
    )
    long["best"][:] = [[[1.0] * 6 + [0.0] * 3], [[1.0] * 3 + [0.0] * 6]]
    tables = second_search_tables(
        {},
        {"short": (short, {"failures": []}, shorter)},
        {"long": (long, {"failures": []}, longer)},
    )
    table = _named(tables, "the samplers with B=64")
    (row,) = table.rows
    assert row == ["MH uniform", "0.500", "1.000", "1:0 p=1", "0.500", "0.000"]
    assert any("MH uniform 1 of 1" in note for note in table.notes)


def _cells(line):
    """The cells of a row of a Markdown table as a renderer reads them: a
    pipe ends a cell unless a backslash escapes it."""
    return [cell.strip() for cell in re.split(r"(?<!\\)\|", line)[1:-1]]


def test_a_pipe_in_a_cell_or_a_column_name_stays_in_its_cell():
    """A variant whose name holds pipes failed three times: the count must
    stay in the count column, not land two columns to the right. The
    title and the notes are not cells and keep their pipes as they are."""
    record = {"failures": [{"variant": "a | b | c", "cause": "x"}] * 3}
    table = _failure_table(record, "failures", "Failures | by variant")
    table.columns[0] = "variant | name"
    table.notes.append("a | note")
    lines = markdown(table).splitlines()
    assert lines[0] == "### Failures | by variant"
    assert lines[2] == r"| variant \| name | cause | count |"
    assert _cells(lines[2]) == [r"variant \| name", "cause", "count"]
    assert lines[4] == r"| a \| b \| c | x | 3 |"
    assert _cells(lines[4]) == [r"a \| b \| c", "x", "3"]
    assert lines[-1] == "a | note"
    plain = Table("plain", ["a", "b"], [["1", 2.5]])
    assert (
        markdown(plain) == "### plain\n\n| a | b |\n|---|---|\n| 1 | 2.5 |\n"
    )


def test_a_backslash_and_a_newline_keep_a_cell_in_its_place():
    """A variant named after the pattern "\\|" failed twice with a cause
    over two lines. Bare, the backslash before the pipe would itself be
    escaped and leave the pipe to end the cell, and the newline would end
    the row. The table keeps its raw text for the JSON."""
    variant, cause = r"split on \|", "first line\nsecond line"
    record = {"failures": [{"variant": variant, "cause": cause}] * 2}
    table = _failure_table(record, "failures", "Failures")
    lines = markdown(table).splitlines()
    assert lines[4] == r"| split on \\\| | first line second line | 2 |"
    assert table.rows == [[variant, cause, 2]]


def test_a_row_with_pipes_keeps_its_columns_and_the_json_its_raw_text():
    """Pipes as the tables hold them, in a column name (a difference in
    absolute value) and in a settings cell. The Markdown is written before
    the JSON from the same tables, as the scripts do, so a writer that
    escaped the table in place would leave its escapes in the JSON."""
    notears = "edges with |w| below the threshold dropped"
    table = Table(
        "Settings | and differences",
        ["method", "largest |f − p|, median", "settings"],
        [["NOTEARS", "0.120", notears], ["GES", "0.300", "BIC"]],
        ["Differences are |f − p| per edge."],
    )
    lines = markdown(table).splitlines()
    end = 4 + len(table.rows)
    header, delimiter, *rows = lines[2:end]
    assert delimiter == "|---|---|---|" and lines[end] == ""

    def separators(line):
        return len(re.findall(r"(?<!\\)\|", line))

    for line in [header, *rows]:
        assert separators(line) == separators(delimiter)
    assert _cells(header)[1] == r"largest \|f − p\|, median"
    assert _cells(rows[0])[2] == notears.replace("|", r"\|")
    (stored,) = json.loads(json.dumps(as_dicts([table]), ensure_ascii=False))
    assert stored == {
        "title": "Settings | and differences",
        "columns": ["method", "largest |f − p|, median", "settings"],
        "rows": [["NOTEARS", "0.120", notears], ["GES", "0.300", "BIC"]],
        "notes": ["Differences are |f − p| per edge."],
    }
