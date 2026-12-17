"""The comparison tables of scripts/run_q1_baselines.py on hand-made
arrays: which rows of the paper the tables show, read from stored parts,
which outcome counts as recovery, which criteria the paired tests take as
references, and what the counts and words of the tables say."""

import importlib.util
import inspect
import math
from pathlib import Path

import numpy as np
import pytest

from dagselect.baselines import (
    DEFAULTS,
    KNOWN_TARGETS,
    MEASURES,
    METHODS,
    REGIME_ZERO,
    TARGETS_WITHHELD,
    TUNING_SEED,
    BaselinesConfig,
    describe,
    grid_baselines,
    untuned_baselines,
)
from dagselect.experiment import Condition, fingerprint, save_part
from dagselect.experiment_criteria import CRITERIA, PRICED, CriteriaConfig
from dagselect.experiment_prices import (
    TUNING_MULTIPLIERS,
    price_name,
    prices_config,
    prices_tuning_config,
)
from dagselect.experiment_prices_tables import OVER_LISTED
from dagselect.experiment_search import (
    GREEDY,
    MH_UNIFORM,
    SearchConfig,
    search_condition,
)
from dagselect.experiment_search import MEASURES as SEARCH_MEASURES


@pytest.fixture(scope="module")
def script():
    path = Path(__file__).resolve().parents[1] / "scripts"
    spec = importlib.util.spec_from_file_location(
        "run_q1_baselines", path / "run_q1_baselines.py"
    )
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


DATASETS = 3
# The established methods of every hand-made part: PC on regime 0, GIES,
# which refuses hidden targets, at BIC and 2×BIC, and GnIES with every
# variable declared intervened at both prices, which the table of H7
# reads.
ITEMS = untuned_baselines(
    (
        ("pc", REGIME_ZERO),
        ("gies", KNOWN_TARGETS),
        ("gnies-every", TARGETS_WITHHELD),
    )
)
# Exact recovery of each method, a row per dataset: three datasets with
# known targets, then the same three with hidden targets; None where the
# method refuses the design.
BASELINE_EXACT = {
    ITEMS[0].name: [0, 1, 1, 1, 0, 1],
    ITEMS[1].name: [1, 1, 1, None, None, None],
    ITEMS[2].name: [0, 0, 0, None, None, None],
    ITEMS[3].name: [1, 0, 0, 0, 0, 1],
    ITEMS[4].name: [0, 0, 0, 0, 0, 0],
}
# The outcome of a criterion on a dataset: (among, minimisers, mean
# Hamming distance over the minimisers, skeleton precision and recall,
# orientation precision and recall, failed). u: the truth is the only
# minimiser; t: the truth ties another graph; m: a miss; f: a failed run
# that left the values of a success behind. s: the design is refused.
OUTCOMES = {
    "u": (1.0, 1.0, 0.0, 1.0, 1.0, 1.0, 1.0, False),
    "t": (1.0, 2.0, 1.0, 1.0, 1.0, 0.5, 0.5, False),
    "m": (0.0, 1.0, 2.0, 0.5, 0.5, 0.0, 0.0, False),
    "f": (1.0, 1.0, 0.0, 1.0, 1.0, 1.0, 1.0, True),
}
CRITERION_MEASURES = (
    "among",
    "minimisers",
    "hamming",
    "skeleton_precision",
    "skeleton_recall",
    "orientation_precision",
    "orientation_recall",
)
# The multiple c* that the hand-made tuning part makes the rule choose,
# by (score, targets hidden).
CHOSEN = {
    ("pooled", False): 4.0,
    ("pooled", True): 0.5,
    ("regime", False): 0.25,
    ("regime", True): 4.0,
}
# Experiment 4 on the evaluated datasets, by (criterion, condition number):
# condition 0 holds the targets known, condition 1 the same rows hidden.
E4_PLAN = {
    ("regime ×2", 0): "utu",
    ("regime ×1", 0): "uuu",
    ("regime ×0.25", 0): "mmu",
    ("pooled ×2", 0): "umf",
    ("pooled ×1", 0): "ttu",
    ("pooled ×4", 0): "uum",
    ("regime ×2", 1): "muu",
    ("regime ×1", 1): "mmm",
    ("regime ×4", 1): "uuu",
    ("pooled ×2", 1): "uuu",
    ("pooled ×1", 1): "sss",
    ("pooled ×0.5", 1): "mum",
}
E1_PLAN = {
    ("observational", 0): "uum",
    ("observational", 1): "mmm",
    ("observational + W λ=1", 0): "utm",
    ("observational + W λ=1", 1): "umu",
    ("pooled + W λ=1", 0): "uuu",
    ("pooled + W λ=1", 1): "tuu",
    ("pooled", 0): "uuu",
    ("pooled + γ=ln(m)/2", 0): "uuu",
    ("pooled + γ fitted", 0): "uuu",
}


def _digest(condition, index):
    return f"{'hidden' if condition else 'known'} {index}"


def _baselines_part(conditions):
    """A part of the established methods on ``DATASETS`` datasets of each
    of the two ``conditions``, exact recovery as ``BASELINE_EXACT``."""
    config = BaselinesConfig(
        seed=1, conditions=conditions, baselines=ITEMS, datasets=DATASETS
    )
    tasks = [(c, i) for c in range(2) for i in range(DATASETS)]
    measures = np.zeros((len(tasks), len(ITEMS), len(MEASURES)))
    skipped = np.zeros((len(tasks), len(ITEMS)), dtype=bool)
    for column, item in enumerate(ITEMS):
        for row, value in enumerate(BASELINE_EXACT[item.name]):
            skipped[row, column] = value is None
            measures[row, column, MEASURES.index("exact")] = value or 0
    arrays = {
        "condition": np.array([c for c, _ in tasks]),
        "index": np.array([i for _, i in tasks]),
        "digest": np.array([_digest(c, i) for c, i in tasks]),
        "measures": measures,
        "failed": np.zeros_like(skipped),
        "skipped": skipped,
    }
    return arrays, {"failures": [], "refusals": []}, config


def _criteria_part(config, plan, order):
    """Arrays of a stored part of experiment 1 or 4 under ``config``:
    ``plan`` maps (criterion, condition number) to the letters of
    ``OUTCOMES`` of its datasets, every other criterion misses; the rows
    are held in the order ``order``."""
    names = [criterion.name for criterion in config.criteria]
    tasks = [
        (c, i)
        for c in range(len(config.conditions))
        for i in range(config.datasets)
    ]
    shape = (len(tasks), len(names))
    arrays = {
        "condition": np.array([c for c, _ in tasks]),
        "index": np.array([i for _, i in tasks]),
        "digest": np.array([_digest(c, i) for c, i in tasks]),
        "failed": np.zeros(shape, dtype=bool),
        "skipped": np.zeros(shape, dtype=bool),
        "edges": np.ones(shape),
    }
    for number, name in enumerate(CRITERION_MEASURES):
        arrays[name] = np.full(shape, OUTCOMES["m"][number])
    for (name, condition), letters in plan.items():
        column = names.index(name)
        for index, letter in enumerate(letters):
            row = tasks.index((condition, index))
            if letter == "s":
                arrays["skipped"][row, column] = True
                for measure in CRITERION_MEASURES:
                    arrays[measure][row, column] = np.nan
                continue
            *values, failed = OUTCOMES[letter]
            for measure, value in zip(CRITERION_MEASURES, values):
                arrays[measure][row, column] = value
            arrays["failed"][row, column] = failed
    return {key: value[order] for key, value in arrays.items()}


def _store(directory, name, config, arrays):
    save_part(directory, name, arrays, {"failures": []}, fingerprint(config))
    return config


def _share(letters):
    """The share of datasets whose criterion has the truth as its only
    minimiser, a failed run counted as none, in the notation of the
    tables; a dash when every dataset is refused."""
    if set(letters) == {"s"}:
        return "—"
    text = f"{letters.count('u') / len(letters):.3f}"
    failed = letters.count("f")
    return f"{text} [{failed} failed]" if failed else text


def _distance(letters):
    """The mean Hamming distance over the runs that finished."""
    kept = [OUTCOMES[letter][2] for letter in letters if letter != "f"]
    text = f"{np.mean(kept):.2f}"
    return text if len(kept) == len(letters) else f"{text} [{len(kept)}]"


def _mcnemar(first, second):
    """'b:c p=...' of paired outcomes by the exact binomial test."""
    first, second = np.asarray(first, bool), np.asarray(second, bool)
    only_first = int(np.sum(first & ~second))
    only_second = int(np.sum(~first & second))
    pairs = only_first + only_second
    tail = sum(
        math.comb(pairs, k) for k in range(min(only_first, only_second) + 1)
    )
    p = 1.0 if pairs == 0 else min(1.0, 2 * tail / 2**pairs)
    return f"{only_first}:{only_second} p={p:.2g}"


def _tables(found):
    return {table.title: table for table in found}


def _five_node_parts(directory):
    """The stored parts that the tables of baselines_e1 read on three
    nodes, under configurations of their own experiments."""
    known = Condition("base", nodes=3)
    hidden = Condition("noise, hidden targets", "hidden", nodes=3, hidden=True)
    configs = {}
    e1 = CriteriaConfig(seed=1, datasets=DATASETS, conditions=(known, hidden))
    order = np.array([4, 1, 5, 0, 3, 2])
    configs["e1"] = _store(
        directory, "e1", e1, _criteria_part(e1, E1_PLAN, order)
    )
    # The hidden condition of experiment 4 keeps a name of its own: the
    # rows pair by the design of the condition.
    e4 = prices_config(1, (known,), DATASETS)
    assert e4.conditions[1].name != hidden.name
    configs["e4_n3"] = _store(
        directory, "e4_n3", e4, _criteria_part(e4, E4_PLAN, order[::-1])
    )
    tuning = prices_tuning_config(known, 2)
    plan = {
        (price_name(score, multiple), number): (
            "uu" if CHOSEN.get((score, number == 1)) == multiple else "mm"
        )
        for score in tuning.scores
        for multiple in TUNING_MULTIPLIERS
        for number in range(2)
    }
    configs["e4tune_n3"] = _store(
        directory,
        "e4tune_n3",
        tuning,
        _criteria_part(tuning, plan, np.arange(4)),
    )
    return (known, hidden), configs


def _chosen_lead(score):
    known, hidden = CHOSEN[score, False], CHOSEN[score, True]
    return (
        f"E4 {score} ×c* (c* = {known:g} with known targets, {hidden:g} with "
        "hidden targets, chosen on e4tune_n3, the datasets on which the "
        "established methods were tuned), exact minimum"
    )


def test_the_declared_criteria_are_the_rows_and_references_of_five_nodes(
    script, tmp_path
):
    conditions, configs = _five_node_parts(tmp_path)
    paper = script.PaperParts(tmp_path, "full", configs, lambda _: None)
    loaded = {"baselines_e1": _baselines_part(conditions)}
    tables = _tables(script.all_tables(loaded, paper)[0])
    exact = tables[
        "baselines_e1: (a) the answer is the true DAG (share of datasets)"
    ]
    rows = {row[0]: row[1:] for row in exact.rows}
    only = "exact minimum: the truth is its only minimiser"
    for score in ("pooled", "regime"):
        leads = {
            2.0: f"E4 {score} ×2 (declared in advance)",
            1.0: f"E4 {score} ×1 (the plain BIC price, the default of the "
            "established methods)",
        }
        for multiple, lead in leads.items():
            name = price_name(score, multiple)
            assert rows[f"{lead}, {only}"] == [
                _share(E4_PLAN[name, 0]),
                _share(E4_PLAN[name, 1]),
            ]
        # c* of each condition, by whether it hides its targets.
        assert rows[
            f"{_chosen_lead(score)}: the truth is its only minimiser"
        ] == [
            _share(E4_PLAN[price_name(score, CHOSEN[score, False]), 0]),
            _share(E4_PLAN[price_name(score, CHOSEN[score, True]), 1]),
        ]
    # A tie with the truth is no recovery, nor is a failed run.
    assert rows[f"E4 regime ×2 (declared in advance), {only}"][0] == "0.667"
    assert rows[f"E4 pooled ×2 (declared in advance), {only}"][0] == (
        "0.333 [1 failed]"
    )
    # Experiment 1 keeps its observational row and those with W.
    assert [label for label in rows if label.startswith("E1 ")] == [
        f"E1 {name}: the truth is the unique minimiser"
        for name in (
            "observational",
            "observational + W λ=1",
            "pooled + W λ=1",
        )
    ]
    assert rows["E1 observational: the truth is the unique minimiser"] == [
        _share(E1_PLAN["observational", 0]),
        _share(E1_PLAN["observational", 1]),
    ]
    distance = tables[
        "baselines_e1: (a) structural Hamming distance between the answer "
        "and the true DAG, mean"
    ]
    rows = {row[0]: row[1:] for row in distance.rows}
    lead = "E4 pooled ×2 (declared in advance), exact minimum"
    assert rows[f"{lead}: mean {OVER_LISTED}"] == [
        _distance("umf"),
        _distance("uuu"),
    ]
    # The paired tests take the declared criteria, the pooled score where
    # the targets are known; no criterion with W.
    paired = [title for title in tables if "McNemar" in title]
    assert not [title for title in paired if "W λ" in title]
    references = {
        "regime": [
            title for title in paired if "against E4 regime ×2" in title
        ],
        "pooled": [
            title for title in paired if "against E4 pooled ×2" in title
        ],
    }
    assert all(len(found) == 1 for found in references.values())
    for score, (title,) in references.items():
        cells = {row[0]: row[1:] for row in tables[title].rows}
        known, hidden = (
            [letter == "u" for letter in E4_PLAN[f"{score} ×2", number]]
            for number in range(2)
        )
        exact_pc = BASELINE_EXACT[ITEMS[0].name]
        exact_gies = BASELINE_EXACT[ITEMS[2].name]
        assert cells[ITEMS[0].name] == [
            _mcnemar(exact_pc[:3], known),
            _mcnemar(exact_pc[3:], hidden) if score == "regime" else "—",
        ]
        assert cells[ITEMS[2].name] == [_mcnemar(exact_gies[:3], known), "—"]


def _search_part(directory, condition):
    """The final choice of MH uniform on three datasets, stored as the
    part e3p_n4_known: on dataset 0 the lowest loss ties two graphs and
    the first of them is the truth; dataset 1 is a clean recovery; on
    dataset 2 the run failed and left the values of a recovery behind."""
    config = SearchConfig(
        datasets=DATASETS,
        condition=condition,
        criterion={c.name: c for c in CRITERIA}[PRICED[False]],
        methods=(MH_UNIFORM, GREEDY),
        budget=16,
        checkpoints=2,
    )
    measures = np.zeros((DATASETS, 2, len(SEARCH_MEASURES)))
    values = {
        "exact": [1, 1, 1],
        "exact_pick": [0.5, 1, 1],
        "chosen_ties": [2, 1, 1],
        "hamming": [0, 0, 0],
        "hamming_pick": [1.0, 0, 0],
        "skeleton_precision": [1, 1, 1],
        "skeleton_recall": [1, 1, 1],
        "orientation_precision": [1, 1, 1],
        "orientation_recall": [1, 1, 1],
    }
    for name, column in values.items():
        measures[:, 0, SEARCH_MEASURES.index(name)] = column
    failed = np.zeros((DATASETS, 2), dtype=bool)
    failed[2, 0] = True
    digest = np.array([[_digest(0, i)] * 2 for i in range(DATASETS)])
    digest[2, 0] = ""
    arrays = {
        "index": np.arange(DATASETS),
        "digest": digest,
        "failed": failed,
        "measures": measures,
    }
    return _store(directory, "e3p_n4_known", config, arrays)


def test_a_tie_at_the_lowest_loss_is_no_recovery_of_the_sampler(
    script, tmp_path
):
    conditions = (search_condition(4), search_condition(4, hidden=True))
    configs = {"e3p_n4_known": _search_part(tmp_path, conditions[0])}
    said = []
    paper = script.PaperParts(tmp_path, "full", configs, said.append)
    loaded = {"baselines_e3_n4": _baselines_part(conditions)}
    tables = _tables(script.all_tables(loaded, paper)[0])
    lead = "MH uniform final choice (e3p_n4_known, pooled + γ=ln(m)/2)"
    exact = tables[
        "baselines_e3_n4: (a) the answer is the true DAG (share of datasets)"
    ]
    rows = {row[0]: row[1:] for row in exact.rows}
    # The first of the tied graphs is the truth, and still the run is no
    # recovery; the failed run is none either.
    assert rows[
        f"{lead}: the graphs that tie its lowest loss are one, the truth"
    ] == ["0.333 [1 failed]", "not stored"]
    distance = tables[
        "baselines_e3_n4: (a) structural Hamming distance between the answer "
        "and the true DAG, mean"
    ]
    rows = {row[0]: row[1:] for row in distance.rows}
    assert rows[f"{lead}: mean over the graphs that tie its lowest loss"] == [
        "0.50 [2]",
        "not stored",
    ]
    skeleton = tables[
        "baselines_e3_n4: (d) skeleton precision / recall, means"
    ]
    assert any(
        "first, in the order of evaluation, of the graphs that tie" in note
        and "4 nodes 1 of 2" in note
        for note in skeleton.notes
    )
    (title,) = [
        title
        for title in tables
        if "McNemar" in title and "final choice of MH uniform" in title
    ]
    cells = {row[0]: row[1:] for row in tables[title].rows}
    exact_pc = BASELINE_EXACT[ITEMS[0].name]
    assert cells[ITEMS[0].name] == [
        _mcnemar(exact_pc[:3], [False, True, False]),
        "not stored",
    ]
    # Experiment 4 is not stored: its rows and references say so.
    for title in tables:
        if "against E4" in title:
            assert {row[1] for row in tables[title].rows} == {"not stored"}
    assert "e4_n4: no part of the full experiments" in said


def test_the_share_of_valid_classes_is_over_the_runs_that_returned_one(
    script,
):
    conditions = (search_condition(4), search_condition(4, hidden=True))
    arrays, _, config = _baselines_part(conditions)
    # PC returns a class: invalid on dataset 1, failed on dataset 2 with
    # the value of a valid class left behind.
    arrays["measures"][:3, 0, MEASURES.index("valid")] = [1, 0, 1]
    arrays["measures"][3:, 0, MEASURES.index("valid")] = 1
    arrays["failed"][2, 0] = True
    tables = _tables(script._part_tables("part", arrays, config, {}))
    valid = tables[
        "part: the returned graph is the essential graph of some DAG (share "
        "of the runs that returned a graph)"
    ]
    rows = {row[0]: row[2:] for row in valid.rows}
    assert rows[ITEMS[0].name] == ["0.500 [2]", "1.000"]
    assert any("leaves it out" in note for note in valid.notes)
    assert (
        "part: directed edges of the answer: precision / recall, means (an "
        "undirected edge counts as no direction)"
    ) in tables


def _tuning_part():
    """A tuning part on three datasets of three nodes, every grid point a
    miss at distance 1 except two settings of PC on regime 0: the default
    fails on datasets 0 and 1; another setting recovers the truth there
    and fails on dataset 2, so the rule chooses it. Returns the loaded
    part and the columns of the two settings."""
    grid = grid_baselines()
    config = BaselinesConfig(
        seed=TUNING_SEED,
        conditions=(Condition("base", nodes=3),),
        baselines=grid,
        datasets=3,
    )
    measures = np.zeros((3, len(grid), len(MEASURES)))
    measures[..., MEASURES.index("answer_hamming")] = 1.0
    failed = np.zeros((3, len(grid)), dtype=bool)
    pc = [
        column
        for column, item in enumerate(grid)
        if (item.method, item.view) == ("pc", REGIME_ZERO)
    ]
    (default,) = [c for c in pc if grid[c].settings == DEFAULTS["pc"]]
    tuned = next(c for c in pc if c != default)
    failed[:2, default] = True
    measures[:2, tuned, MEASURES.index("exact")] = 1.0
    measures[:2, tuned, MEASURES.index("answer_hamming")] = 0.0
    failed[2, tuned] = True
    arrays = {
        "condition": np.zeros(3, dtype=int),
        "index": np.arange(3),
        "digest": np.array([_digest(0, i) for i in range(3)]),
        "measures": measures,
        "failed": failed,
        "skipped": np.zeros_like(failed),
    }
    return {"baselines_tune_n3": (arrays, {}, config)}, default, tuned


def test_the_settings_table_shows_the_failures_of_both_settings(script):
    loaded, _, tuned = _tuning_part()
    settings = script._settings_tables(loaded)[0][0]
    (row,) = [
        row
        for row in settings.rows
        if row[1] == f"{METHODS['pc'].label}, {REGIME_ZERO}"
    ]
    # A failure is a miss at the largest distance, 3 on three nodes.
    assert row == [
        "baselines_tune_n3",
        f"{METHODS['pc'].label}, {REGIME_ZERO}",
        describe("pc", DEFAULTS["pc"]),
        f"0.000 / {(3 + 3 + 1) / 3:.2f} [2 failed]",
        describe("pc", grid_baselines()[tuned].settings),
        f"0.667 / {(0 + 0 + 3) / 3:.2f} [1 failed]",
        3,
    ]
    assert any(
        "failed on every tuning dataset is never chosen" in note
        for note in settings.notes
    )


def test_a_view_whose_settings_ran_on_other_datasets_is_an_error(script):
    loaded, default, _ = _tuning_part()
    arrays, _, _ = loaded["baselines_tune_n3"]
    arrays["skipped"][0, default] = True
    with pytest.raises(
        ValueError, match="2 tuning datasets of baselines_tune_n3"
    ):
        script._settings_tables(loaded)


def test_the_note_of_h7_states_where_the_two_scores_agree(script):
    (note, *_) = script.h7_table("t", [Condition()], {}).notes
    for claim in (
        "is minus that score up to a constant, one for all graphs, at a "
        "common optimum of the inner fit",
        "at most 10 alternating steps from the pooled fit, may stop above "
        "the minimum",
        "differ by GnIES's search as the package runs it: the greedy search "
        "over graphs together with the package's inner fit",
    ):
        assert claim in " ".join(note.split())


def test_the_inner_fit_of_gnies_stops_after_the_steps_the_note_gives():
    gnies = pytest.importorskip("gnies.scores")
    defaults = inspect.signature(gnies.GnIESScore).parameters
    assert defaults["max_iter"].default == 10


# The joins of my rows with the stored parts of experiments 3 and 4.


def _e4_join():
    """My part on two conditions of three nodes, the stored part of
    experiment 4 on the same datasets held in another order, its
    configuration, whose hidden condition has a name of its own, and that
    order."""
    known = Condition("base", nodes=3)
    hidden = Condition("noise, hidden targets", "hidden", nodes=3, hidden=True)
    mine, _, config = _baselines_part((known, hidden))
    e4 = prices_config(1, (known,), DATASETS)
    order = np.array([4, 1, 5, 0, 3, 2])
    return mine, config, _criteria_part(e4, {}, order), e4, order


def test_the_rows_of_experiment_4_pair_by_design_and_dataset(script):
    """My task (condition c, dataset i) is task 3c + i of the stored part,
    which holds it at the place of 3c + i in ``order``."""
    mine, config, stored, e4, order = _e4_join()
    assert config.conditions[1].name != e4.conditions[1].name
    rows = script._e4_rows(mine, config, stored, e4)
    assert rows.tolist() == np.argsort(order).tolist()
    assert np.array_equal(stored["digest"][rows], mine["digest"])


def test_the_join_with_experiment_4_refuses_what_does_not_pair(script):
    mine, config, stored, e4, _ = _e4_join()
    # No condition of experiment 4 has the design of a denser graph.
    denser = Condition("denser", nodes=3, edge_probability=0.6)
    assert denser.edge_probability != config.conditions[0].edge_probability
    other_design = BaselinesConfig(
        seed=1,
        conditions=(denser, config.conditions[1]),
        baselines=ITEMS,
        datasets=DATASETS,
    )
    with pytest.raises(
        ValueError, match="^Experiment 4 has no condition denser$"
    ):
        script._e4_rows(mine, other_design, stored, e4)
    # Two conditions with the design of mine: which one pairs is unknown.
    doubled = prices_config(
        1,
        (Condition("base", nodes=3), Condition("base, again", nodes=3)),
        DATASETS,
    )
    with pytest.raises(
        ValueError, match="^Experiment 4 has no condition base$"
    ):
        script._e4_rows(mine, config, stored, doubled)
    where = {
        (int(c), int(i)): row
        for row, (c, i) in enumerate(zip(stored["condition"], stored["index"]))
    }
    kept = np.delete(np.arange(len(stored["index"])), where[0, 2])
    lost = {name: value[kept] for name, value in stored.items()}
    with pytest.raises(
        ValueError, match=r"^Experiment 4 has no dataset \(0, 2\)$"
    ):
        script._e4_rows(mine, config, lost, e4)
    other = {name: np.array(value) for name, value in stored.items()}
    other["digest"][where[1, 1]] = _digest(0, 1)
    with pytest.raises(
        ValueError, match=r"^Dataset \(1, 1\) differs from experiment 4$"
    ):
        script._e4_rows(mine, config, other, e4)


def _e3_part():
    """The stored part of experiment 3 on the datasets of the known
    condition, held in the order 2, 0, 1, two methods each; the second
    did not run on dataset 0 and stored no digest there."""
    order = (2, 0, 1)
    digest = np.array([[_digest(0, i)] * 2 for i in order])
    digest[order.index(0), 1] = ""
    return {"index": np.array(order), "digest": digest}


def test_the_rows_of_experiment_3_are_checked_by_digest(script):
    conditions = (search_condition(4), search_condition(4, hidden=True))
    mine, _, _ = _baselines_part(conditions)
    known, hidden = np.arange(DATASETS), np.arange(DATASETS, 2 * DATASETS)
    stored = _e3_part()
    assert script._e3_rows(mine, known, stored).tolist() == [1, 2, 0]
    # The datasets of the hidden condition are other data.
    with pytest.raises(
        ValueError, match="^Dataset 0 differs from experiment 3$"
    ):
        script._e3_rows(mine, hidden, stored)
    lost = {name: value[[0, 1]] for name, value in stored.items()}
    with pytest.raises(ValueError, match="^Experiment 3 has no dataset 1$"):
        script._e3_rows(mine, known, lost)
    blank = _e3_part()
    blank["digest"][2] = ""
    with pytest.raises(
        ValueError,
        match="^Experiment 3 has no digest of dataset 1: no method ran on it$",
    ):
        script._e3_rows(mine, known, blank)
    # Two methods of one dataset that stored other digests.
    other = _e3_part()
    other["digest"][0, 1] = _digest(1, 2)
    with pytest.raises(
        ValueError, match="^Dataset 2 differs from experiment 3$"
    ):
        script._e3_rows(mine, known, other)
