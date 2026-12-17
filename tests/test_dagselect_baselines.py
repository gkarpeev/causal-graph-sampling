"""Tests of the established methods and their equivalence classes.

The tests without a package of a method run everywhere; a test that runs
a method skips where its package is absent.
"""

import ast
import importlib.util
import random
import re
import sys
import time
import types
from dataclasses import replace
from itertools import chain, combinations, product
from pathlib import Path

import numpy as np
import pytest

from dagselect.baselines import (
    ALL_ROWS,
    ALL_ROWS_RAW,
    DECLARED,
    DEFAULT,
    DEFAULT_IS_TUNED,
    DEFAULTS,
    DOUBLED_BIC,
    FIXED_VIEWS,
    GRID_POINT,
    GRIDS,
    KNOWN_TARGETS,
    MARKOV,
    MEASURES,
    METHODS,
    PACKAGES,
    RAW_VIEWS,
    REGIME_TARGETS,
    REGIME_ZERO,
    REGIME_ZERO_RAW,
    TARGETS_WITHHELD,
    TUNED,
    TUNED_VIEWS,
    UNTUNED_VIEWS,
    VARIABLE_TARGETS,
    BaselinesConfig,
    Output,
    Source,
    baseline,
    baselines_task,
    bic_weight,
    choose_settings,
    class_family,
    consistent_extension,
    describe,
    drop_weakest_until_acyclic,
    essential_graph,
    evaluated_baselines,
    from_adjacency,
    from_arcs,
    from_causallearn,
    grid_baselines,
    output_scores,
    raw_scale,
    run_baseline,
    run_baselines,
    run_gnies,
    run_gnies_every,
    time_limit,
    true_targets,
    tuning_summary,
    untuned_baselines,
    view_input,
    view_refusal,
)
from dagselect.baselines_families import (
    PRICE_CURVE_VIEWS,
    PRICE_FACTORS,
    price_curve_baselines,
    price_curve_columns,
    price_outcomes,
)
from dagselect.data import DO, NOISE
from dagselect.experiment import (
    SAMPLES,
    STRUCTURE,
    TARGETS,
    Condition,
    build_dataset,
    dataset_digest,
    stream,
)
from dagselect.experiment_criteria import CONDITIONS as E1_CONDITIONS
from dagselect.experiment_criteria import CRITERIA, criteria_task, fresh_score
from dagselect.experiment_criteria import SEED as E1_SEED
from dagselect.experiment_prices_tables import TuningPoint, choose_multiplier
from dagselect.experiment_search import MEASURES as SEARCH_MEASURES
from dagselect.graphs import EdgeSpace, all_dags
from dagselect.scm import LinearSCM, make_dataset, random_scm

SOURCE_ROOT = Path(__file__).resolve().parents[1] / "src"
RESULTS = Path(__file__).resolve().parents[1] / "results" / "q1"
BASE = Condition()
HIDDEN = Condition("noise, hidden targets", "hidden", hidden=True)


def _dags(count):
    space = EdgeSpace.from_admissible(~np.eye(count, dtype=bool))
    return space.adjacency(all_dags(space))


def _graph(count, *edges):
    graph = np.zeros((count, count), dtype=bool)
    for parent, child in edges:
        graph[parent, child] = True
    return graph


def _line(count, *pairs):
    """Undirected edges as both directions."""
    graph = np.zeros((count, count), dtype=bool)
    for a, b in pairs:
        graph[a, b] = graph[b, a] = True
    return graph


# ---------------------------------------------------------------------
# Brute force from the definitions, independent of Algorithm 1


def _v_structures(dag):
    found = set()
    for child in range(len(dag)):
        for a, b in combinations(np.flatnonzero(dag[:, child]), 2):
            if not (dag[a, b] or dag[b, a]):
                found.add((int(a), int(b), child))
    return frozenset(found)


def _markov(dag):
    """Same skeleton and v-structures (Verma and Pearl 1990)."""
    return (dag | dag.T).tobytes(), _v_structures(dag)


def _interventional(dag, family):
    """Theorem 10 of Hauser and Bühlmann (2012): the graphs with the
    edges into each target set removed are Markov equivalent."""
    signature = []
    for found in family:
        cut = dag.copy()
        cut[:, list(found)] = False
        signature.append(_markov(cut))
    return tuple(signature)


def _gnies_definition(dag, intervened):
    """Definition 3.1 of Gamella et al. (2022): skeleton, v-structures
    and the parents of every intervened variable."""
    parents = tuple(dag[:, node].tobytes() for node in sorted(intervened))
    return _markov(dag) + (parents,)


def _unions(dags, signature):
    """For every DAG, the union of the DAGs with the same signature."""
    groups = {}
    for dag in dags:
        key = signature(dag)
        groups[key] = groups.get(key, np.zeros_like(dag)) | dag
    return [groups[signature(dag)] for dag in dags]


def _families(count):
    """{} plus every collection of non-empty target sets."""
    nodes = range(count)
    sets = [
        found
        for size in range(1, count + 1)
        for found in combinations(nodes, size)
    ]
    return [
        ((),) + chosen
        for size in range(len(sets) + 1)
        for chosen in combinations(sets, size)
    ]


FOUR_NODE_FAMILIES = (
    ((),),
    ((), (0,)),
    ((), (1,), (2,)),
    ((), (0, 1)),
    ((), (3,), (0, 2)),
    ((), (0,), (1,), (2,), (3,)),
)


# ---------------------------------------------------------------------
# Essential graphs


def test_essential_graph_of_small_known_graphs():
    chain_graph = _graph(3, (0, 1), (1, 2))
    assert np.array_equal(
        essential_graph(chain_graph), _line(3, (0, 1), (1, 2))
    )
    collider = _graph(3, (0, 2), (1, 2))
    assert np.array_equal(essential_graph(collider), collider)
    # Meek's first rule: the collider orients 2 -> 3.
    longer = _graph(4, (0, 2), (1, 2), (2, 3))
    assert np.array_equal(essential_graph(longer), longer)
    # A target holding one end of an edge orients it; the rest of the
    # chain follows by protection (a).
    assert np.array_equal(
        essential_graph(chain_graph, ((), (1,))), chain_graph
    )
    assert np.array_equal(
        essential_graph(chain_graph, ((), (2,))),
        _line(3, (0, 1)) | _graph(3, (1, 2)),
    )
    # A target holding both ends orients neither.
    assert np.array_equal(
        essential_graph(chain_graph, ((), (0, 1, 2))),
        _line(3, (0, 1), (1, 2)),
    )


def test_essential_graph_needs_the_observational_regime_and_a_dag():
    with pytest.raises(ValueError, match="empty set"):
        essential_graph(_graph(2, (0, 1)), ((0,),))
    with pytest.raises(ValueError, match="DAG"):
        essential_graph(_graph(2, (0, 1), (1, 0)))
    with pytest.raises(ValueError, match="not a node"):
        essential_graph(_graph(2, (0, 1)), ((), (2,)))


def test_essential_graph_is_the_union_of_the_class_on_three_nodes():
    dags = _dags(3)
    assert len(dags) == 25
    for family in _families(3):
        expected = _unions(dags, lambda d: _interventional(d, family))
        for dag, union in zip(dags, expected):
            assert np.array_equal(essential_graph(dag, family), union), (
                family,
                dag.astype(int),
            )


@pytest.mark.parametrize("family", FOUR_NODE_FAMILIES)
def test_essential_graph_is_the_union_of_the_class_on_four_nodes(family):
    dags = _dags(4)
    assert len(dags) == 543
    expected = _unions(dags, lambda d: _interventional(d, family))
    for dag, union in zip(dags, expected):
        assert np.array_equal(essential_graph(dag, family), union)


@pytest.mark.parametrize("count", [3, 4])
def test_intervened_variables_give_the_class_of_definition_3_1(count):
    dags = _dags(count)
    for size in range(count + 1):
        for intervened in combinations(range(count), size):
            family = class_family(
                VARIABLE_TARGETS, [(node,) for node in intervened]
            )
            expected = _unions(
                dags, lambda d: _gnies_definition(d, intervened)
            )
            for dag, union in zip(dags, expected):
                assert np.array_equal(essential_graph(dag, family), union)


def test_class_family_of_each_notion():
    targets = ((2,), (0, 1))
    assert class_family(MARKOV, targets) == ((),)
    assert class_family(REGIME_TARGETS, targets) == ((), (2,), (0, 1))
    assert class_family(VARIABLE_TARGETS, targets) == ((), (0,), (1,), (2,))
    with pytest.raises(ValueError):
        class_family("other", targets)


def test_consistent_extension_is_a_member_of_the_class():
    for dag in _dags(4):
        for family in FOUR_NODE_FAMILIES:
            graph = essential_graph(dag, family)
            member = consistent_extension(graph)
            assert member is not None
            assert np.array_equal(essential_graph(member, family), graph)
            assert np.array_equal(member | member.T, graph | graph.T)


def test_consistent_extension_refuses_impossible_graphs():
    cycle = _line(4, (0, 1), (1, 2), (2, 3), (3, 0))
    assert consistent_extension(cycle) is None
    assert consistent_extension(_graph(3, (0, 1), (1, 2), (2, 0))) is None
    # 0 -> 1 - 2 with 0, 2 apart: 1 -> 2 is forced, 2 -> 1 would be a new
    # v-structure; the extension must choose the first.
    found = consistent_extension(_graph(3, (0, 1)) | _line(3, (1, 2)))
    assert np.array_equal(found, _graph(3, (0, 1), (1, 2)))


# ---------------------------------------------------------------------
# Conversions of package outputs


def test_causallearn_endpoints():
    endpoints = np.zeros((3, 3), dtype=int)
    endpoints[1, 0], endpoints[0, 1] = 1, -1  # 0 -> 1
    endpoints[1, 2] = endpoints[2, 1] = -1  # 1 - 2
    assert np.array_equal(
        from_causallearn(endpoints), _graph(3, (0, 1)) | _line(3, (1, 2))
    )
    endpoints[0, 2] = endpoints[2, 0] = 1  # 0 <-> 2
    with pytest.raises(ValueError, match="neither"):
        from_causallearn(endpoints)


def test_adjacency_and_arcs():
    assert np.array_equal(
        from_adjacency(np.array([[0, 1], [0, 0]])), _graph(2, (0, 1))
    )
    with pytest.raises(ValueError):
        from_adjacency(np.array([[0, 2], [0, 0]]))
    assert np.array_equal(
        from_arcs({(0, 1), (2, 1)}, 3), _graph(3, (0, 1), (2, 1))
    )
    with pytest.raises(ValueError, match="cycle"):
        from_arcs({(0, 1), (1, 0)}, 2)


def test_cutting_cycles_drops_the_weakest_edges_first():
    weights = np.zeros((3, 3))
    weights[0, 1], weights[1, 2], weights[2, 0] = 0.9, -0.8, 0.35
    weights[0, 2] = -0.5
    found = drop_weakest_until_acyclic(weights)
    expected = weights.copy()
    expected[2, 0] = 0
    assert np.array_equal(found, expected)
    assert np.array_equal(drop_weakest_until_acyclic(expected), expected)


# ---------------------------------------------------------------------
# Measures


def _output(method, graph, targets=(), rows=1, seconds=0.0):
    return Output(
        method, np.asarray(graph, dtype=bool), targets, rows, seconds
    )


def test_measures_of_a_class_and_of_a_dag():
    truth = _graph(3, (0, 1), (1, 2))
    cpdag = essential_graph(truth)
    found = output_scores(_output("ges", cpdag), truth, ((0,), (1,), (2,)))
    assert found["exact"] == 0 and found["in_class"] == 1
    assert found["class_match"] == 1 and found["class_hamming"] == 0
    assert found["valid"] == 1 and np.isnan(found["dag_hamming"])
    assert found["skeleton_precision"] == found["skeleton_recall"] == 1
    assert found["orientation_recall"] == 0 and found["undirected"] == 2
    reversed_edge = _graph(3, (1, 0), (1, 2))
    found = output_scores(_output("notears", reversed_edge), truth, ())
    assert found["exact"] == 0 and found["dag_hamming"] == 1
    # 1 <- 0 ... 1 -> 2 is in the class of the truth: no v-structure.
    assert found["in_class"] == 1 and found["class_hamming"] == 0
    assert found["orientation_precision"] == 0.5
    found = output_scores(_output("notears", truth), truth, ())
    assert found["exact"] == 1


def test_measures_with_estimated_targets():
    truth = _graph(2, (0, 1))
    # Nothing found: the returned class is the Markov class, which holds
    # the truth but is larger than its class under the true targets.
    found = output_scores(
        _output("gnies", _line(2, (0, 1)), ((),)), truth, ((0,), (1,))
    )
    assert found["in_class"] == 1 and found["class_match"] == 0
    assert found["target_precision"] == 1 and found["target_recall"] == 0
    found = output_scores(
        _output("gnies", truth, ((1,),)), truth, ((0,), (1,))
    )
    assert found["in_class"] == 1 and found["class_match"] == 1
    assert found["target_recall"] == 0.5 and found["targets_exact"] == 0
    ut = output_scores(
        _output("ut-igsp", truth, ((0,), (1,))), truth, ((0,), (1,))
    )
    assert ut["targets_exact"] == 1 and ut["exact"] == 1


def test_exact_recovery_is_judged_on_the_class_the_method_stands_for():
    """Truth 0 -> 1 and one experiment, on node 2: no data orient the
    edge, so a DAG of IGSP is one of two members of its class and counts
    as exact recovery no more than the class that GIES returns."""
    truth = _graph(3, (0, 1))
    outputs = {
        "igsp": _output("igsp", truth, ((2,),)),
        "ut-igsp": _output("ut-igsp", truth, ((2,),)),
        "gies": _output("gies", _line(3, (0, 1)), ((2,),)),
    }
    for method, output in outputs.items():
        found = output_scores(output, truth, ((2,),))
        assert found["class_match"] == 1, method
        assert found["exact"] == 0 and found["answer_hamming"] == 1, method
        assert found["exact_representative"] == (method != "gies"), method
    # An experiment on node 0 orients the edge: the class is the DAG.
    for method in outputs:
        found = output_scores(_output(method, truth, ((0,),)), truth, ((0,),))
        assert found["exact"] == 1 and found["answer_hamming"] == 0, method
    # NOTEARS answers its DAG, although its Markov class has 0 - 1.
    found = output_scores(_output("notears", truth), truth, ())
    assert found["exact"] == found["exact_representative"] == 1
    assert found["answer_hamming"] == 0 and found["class_match"] == 1
    found = output_scores(_output("notears", _graph(3, (1, 0))), truth, ())
    assert found["exact"] == 0 and found["answer_hamming"] == 1


def test_a_dag_with_estimated_targets_is_scored_in_its_own_class():
    """UT-IGSP estimates the targets that define the class of its DAG. On
    the chain 0 -> 1 -> 2 with the experiment on node 1 the class under
    the true targets is the chain itself; with no target found, the class
    of the returned chain is 0 - 1 - 2, which orients nothing. Scored
    under the true targets, the same answer would count as exact."""
    chain = _graph(3, (0, 1), (1, 2))
    found = output_scores(_output("ut-igsp", chain, ((),)), chain, ((1,),))
    assert found["exact"] == 0 and found["answer_hamming"] == 2
    assert found["undirected"] == 2 and found["class_match"] == 0
    assert found["class_hamming"] == 2 and found["in_class"] == 1
    assert found["orientation_recall"] == 0.0
    assert found["exact_representative"] == 1
    found = output_scores(_output("ut-igsp", chain, ((1,),)), chain, ((1,),))
    assert found["exact"] == 1 and found["undirected"] == 0


def test_directed_edges_are_scored_on_the_answer():
    """Truth 0 -> 1 and one experiment, on node 2: GIES returns the class
    0 - 1, IGSP and UT-IGSP its member 0 -> 1. Neither answer orients the
    edge, so neither finds a directed edge of the truth: recall 0, and
    precision 1, since no direction is claimed. Which member a method
    returns must not change its score."""
    truth = _graph(3, (0, 1))
    outputs = {
        "gies": _line(3, (0, 1)),
        "igsp": truth,
        "ut-igsp": truth,
    }
    for method, graph in outputs.items():
        found = output_scores(_output(method, graph, ((2,),)), truth, ((2,),))
        assert found["orientation_precision"] == 1.0, method
        assert found["orientation_recall"] == 0.0, method
        assert found["skeleton_recall"] == 1.0, method
    # An experiment on node 0 orients the edge in the class itself.
    found = output_scores(_output("igsp", truth, ((0,),)), truth, ((0,),))
    assert found["orientation_precision"] == found["orientation_recall"] == 1
    # The chain 0 -> 1 -> 2 with an experiment on node 2: its class has
    # 0 - 1 and 1 -> 2 (the target separates 1 from 2). IGSP returns the
    # member 1 -> 0, 1 -> 2: its answer claims one direction, 1 -> 2, which
    # is right, and misses 0 -> 1.
    chain = _graph(3, (0, 1), (1, 2))
    member = _graph(3, (1, 0), (1, 2))
    found = output_scores(_output("igsp", member, ((2,),)), chain, ((2,),))
    assert found["class_match"] == 1 and found["exact"] == 0
    assert found["orientation_precision"] == 1.0
    assert found["orientation_recall"] == 0.5
    # NOTEARS answers its DAG, whose directions count, although its Markov
    # class leaves 0 - 1 undirected.
    found = output_scores(_output("notears", truth), truth, ())
    assert found["orientation_precision"] == found["orientation_recall"] == 1
    assert found["undirected"] == 1


def test_declared_targets_define_the_class_and_are_not_scored():
    truth = _graph(3, (0, 1))
    every = ((0, 1, 2),)
    # Under the true target {2} the edge 0 - 1 has no direction; declared
    # targets on every variable make the returned class the DAG alone.
    found = output_scores(_output("gnies-every", truth, every), truth, ((2,),))
    assert found["exact"] == 1 and found["in_class"] == 1
    assert found["class_match"] == 0 and found["class_hamming"] == 1
    assert np.isnan(found["target_precision"])
    assert np.isnan(found["targets_exact"])


def test_a_graph_that_stands_for_no_class_is_not_valid():
    truth = _graph(3, (0, 1), (2, 1))
    # 0 -> 1 - 2 is no CPDAG: its only extension has the v-structure.
    found = output_scores(
        _output("pc", _graph(3, (0, 1)) | _line(3, (1, 2))), truth, ()
    )
    assert found["valid"] == 0 and found["in_class"] == 0


# ---------------------------------------------------------------------
# Views of a dataset


def _dataset(condition=BASE, index=0, seed=E1_SEED):
    source = Source("random", seed, index, condition)
    return build_dataset("random", seed, index, condition), source


def test_an_observational_method_gets_regime_zero_alone(monkeypatch):
    dataset, source = _dataset()
    seen = []

    def record(samples, alpha):
        seen.append(samples)
        return np.zeros((5, 5), dtype=bool), ()

    monkeypatch.setitem(METHODS, "pc", replace(METHODS["pc"], run=record))
    item = baseline("pc", REGIME_ZERO, DEFAULTS["pc"], DEFAULT)
    output = run_baseline(item, dataset, source, 0, 60)
    assert np.array_equal(seen[0], dataset.regimes[0].samples)
    assert output.rows == BASE.observational == len(seen[0])
    pooled = baseline("pc", ALL_ROWS, DEFAULTS["pc"], DEFAULT)
    output = run_baseline(pooled, dataset, source, 0, 60)
    assert np.array_equal(
        seen[1], np.vstack([regime.samples for regime in dataset.regimes])
    )
    assert output.rows == 300 + 5 * 100


def test_a_target_blind_method_never_gets_the_targets():
    for name in ("gnies", "gnies-every", "ut-igsp"):
        assert METHODS[name].views == (TARGETS_WITHHELD,)
    dataset, source = _dataset()
    (samples,) = view_input(TARGETS_WITHHELD, dataset, source)
    assert all(isinstance(rows, np.ndarray) for rows in samples)
    assert [len(rows) for rows in samples] == [300] + [100] * 5
    assert view_refusal(KNOWN_TARGETS, _dataset(HIDDEN)[0], source) != ""
    assert view_refusal(TARGETS_WITHHELD, _dataset(HIDDEN)[0], source) == ""


def test_hidden_targets_are_those_of_the_known_twin():
    hidden, source = _dataset(HIDDEN, 3)
    known, _ = _dataset(BASE, 3)
    found = true_targets(hidden, source)
    assert found == tuple(r.targets for r in known.interventional)
    assert found == ((0,), (1,), (2,), (3,), (4,))
    two = Condition("2 random targets", "targets", targets=2, hidden=True)
    dataset, source = _dataset(two, 3)
    assert len(true_targets(dataset, source)) == 2
    with pytest.raises(ValueError, match="known rows"):
        true_targets(dataset, replace(source, index=4))


def test_raw_scale_is_the_deviation_before_standardising():
    condition = E1_CONDITIONS[3]  # two random targets
    index = 5
    dataset, source = _dataset(condition, index)
    # The recipe of experiment.random_dataset without the standardising.
    scm = random_scm(
        condition.nodes,
        condition.edge_probability,
        stream(E1_SEED, "random", index, STRUCTURE),
    )
    order = stream(E1_SEED, "random", index, TARGETS).permutation(5)
    raw = make_dataset(
        scm,
        stream(E1_SEED, "random", index, SAMPLES),
        observational=condition.observational,
        interventional=condition.interventional,
        targets=sorted(int(node) for node in order[:2]),
        kind=condition.kind,
        alpha=condition.alpha,
        standardise=False,
    )
    observed = raw.regimes[0].samples
    np.testing.assert_allclose(
        raw_scale(dataset, source), observed.std(axis=0, ddof=1), rtol=1e-12
    )
    pooled = np.vstack([regime.samples for regime in raw.regimes])
    (found,) = view_input(ALL_ROWS_RAW, dataset, source)
    np.testing.assert_allclose(
        found, pooled - observed.mean(axis=0), rtol=1e-10, atol=1e-10
    )
    (found,) = view_input(REGIME_ZERO_RAW, dataset, source)
    np.testing.assert_allclose(
        found, observed - observed.mean(axis=0), rtol=1e-10, atol=1e-10
    )
    with pytest.raises(ValueError, match="not the SCM"):
        raw_scale(dataset, replace(source, index=index + 1))


def _stored_digests(name):
    """{(condition, index): digests} of a stored part, the condition a
    number (None in a part of one condition), the digests a set of the
    non-blank ones (a part of experiment 3 keeps one per method, blank
    where the method failed); None when the part is not stored."""
    path = RESULTS / f"{name}.npz"
    if not path.exists():
        return None
    with np.load(path) as stored:
        conditions = (
            stored["condition"].tolist()
            if "condition" in stored.files
            else [None] * len(stored["index"])
        )
        rows = zip(conditions, stored["index"].tolist(), stored["digest"])
        return {
            (condition, index): set(np.atleast_1d(digest).tolist()) - {""}
            for condition, index, digest in rows
        }


def test_the_datasets_are_those_of_experiments_1_and_3(monkeypatch):
    """This test runs in the environment of the established methods because
    the configurations of their parts record the package versions.

    For a few indices per condition, a task of the baselines builds the
    same dataset here as experiment 1 or 3. Where both parts are stored,
    their digests agree on every row. The last bits of a dataset depend on
    the linear algebra library of the machine that drew it, so we compare
    rebuilt datasets only with others rebuilt here."""
    for package in PACKAGES:
        module = (
            "causallearn"
            if package == "causal-learn"
            else package.replace("-", "_")
        )
        pytest.importorskip(
            module, reason=f"Cannot import {module} from {package}"
        )
    script = _script()
    # The tuning of an evaluation part chooses the settings of its methods,
    # not its datasets.
    monkeypatch.setattr(script, "_tuned_config", lambda base, part, _: base)
    parts = {}
    for name, config, _ in script.baseline_parts(False):
        if isinstance(config, script.Deferred):
            config = config.build(None)
        parts[name] = replace(config, baselines=())
    paper = script._paper_parts()
    e1 = replace(paper["e1"], criteria=())
    names = [condition.name for condition in e1.conditions]
    mine = parts["baselines_e1"]
    stored, theirs = _stored_digests("baselines_e1"), _stored_digests("e1")
    for number, condition in enumerate(mine.conditions):
        other = names.index(condition.name)
        assert e1.conditions[other] == condition
        for index in (0, 7, mine.datasets - 1):
            found = baselines_task(mine, (number, index)).values["digest"]
            expected = criteria_task(e1, (other, index)).values["digest"]
            assert found == expected != ""
        if stored is not None and theirs is not None:
            for index in range(mine.datasets):
                assert stored[number, index] == theirs[other, index]
    for nodes in (8, 10):
        mine = parts[f"baselines_e3_n{nodes}"]
        stored = _stored_digests(f"baselines_e3_n{nodes}")
        for number, condition in enumerate(mine.conditions):
            (name,) = [
                f"e3_n{nodes}_{target}"
                for target in ("known", "hidden")
                if paper[f"e3_n{nodes}_{target}"].condition == condition
            ]
            search = paper[name]
            for index in (0, 50, mine.datasets - 1):
                found = baselines_task(mine, (number, index)).values["digest"]
                dataset = build_dataset(
                    search.family, search.seed, index, search.condition
                )
                assert found == dataset_digest(dataset)
            theirs = _stored_digests(name)
            if stored is not None and theirs is not None:
                for index in range(mine.datasets):
                    assert stored[number, index] == theirs[None, index]


# ---------------------------------------------------------------------
# Running: time limit, failures, refusals


def test_time_limit_stops_a_method():
    start = time.perf_counter()
    with pytest.raises(TimeoutError):
        with time_limit(0.05):
            time.sleep(2)
    assert time.perf_counter() - start < 1


def test_time_limit_refuses_a_result_when_the_method_ate_the_alarm():
    def stubborn():
        try:
            time.sleep(2)
        except Exception:
            time.sleep(0.01)

    with pytest.raises(TimeoutError, match="caught"):
        with time_limit(0.05):
            stubborn()


def _small_config(baselines, conditions=(BASE, HIDDEN), datasets=2):
    return BaselinesConfig(
        seed=E1_SEED,
        conditions=conditions,
        baselines=baselines,
        datasets=datasets,
        time_limit=60,
    )


def test_failures_and_refusals_are_counted_with_the_cause(monkeypatch):
    def broken(regimes, targets, penalty):
        raise RuntimeError("broken on purpose")

    def empty(regimes, penalty):
        return np.zeros((5, 5), dtype=bool), ((),)

    monkeypatch.setitem(METHODS, "gies", replace(METHODS["gies"], run=broken))
    monkeypatch.setitem(METHODS, "gnies", replace(METHODS["gnies"], run=empty))
    config = _small_config(
        (
            baseline("gies", KNOWN_TARGETS, DEFAULTS["gies"], DEFAULT),
            baseline("gnies", TARGETS_WITHHELD, DEFAULTS["gnies"], DEFAULT),
        )
    )
    known = baselines_task(config, (0, 1))
    assert known.values["failed"].tolist() == [True, False]
    assert "broken on purpose" in known.failures[0].cause
    assert np.isnan(known.values["measures"][0]).all()
    assert known.values["measures"][1, MEASURES.index("edges")] == 0
    hidden = baselines_task(config, (1, 1))
    assert hidden.values["skipped"].tolist() == [True, False]
    assert hidden.refusals[0].cause == "the targets are hidden"
    assert hidden.values["true_targets"].tolist() == (
        known.values["true_targets"].tolist()
    )


def test_hashed_sources_are_the_import_closure():
    def imported(path):
        tree = ast.parse(path.read_text(encoding="utf-8"))
        return {
            SOURCE_ROOT / "dagselect" / f"{node.module}.py"
            for node in ast.walk(tree)
            if isinstance(node, ast.ImportFrom) and node.level == 1
        }

    seen, waiting = set(), [SOURCE_ROOT / "dagselect" / "baselines.py"]
    while waiting:
        current = waiting.pop()
        if current not in seen:
            seen.add(current)
            waiting.extend(imported(current))
    found = {str(path.relative_to(SOURCE_ROOT)) for path in seen}
    assert found == set(BaselinesConfig.sources)
    assert "dagselect/experiment_tables.py" not in found


# ---------------------------------------------------------------------
# Settings and tuning


def test_grid_and_evaluated_baselines():
    grid = grid_baselines()
    assert len(grid) == sum(
        int(np.prod([len(v) for v in GRIDS[method].values()]))
        for method, _ in TUNED_VIEWS
    )
    for method, view in TUNED_VIEWS:
        assert any(
            item.settings == DEFAULTS[method]
            for item in grid
            if (item.method, item.view) == (method, view)
        ), method
    chosen = {pair: DEFAULTS[pair[0]] for pair in TUNED_VIEWS}
    chosen["pc", REGIME_ZERO] = (("alpha", 0.01),)
    found = evaluated_baselines(chosen)
    fixed = untuned_baselines(FIXED_VIEWS)
    assert len(found) == len(TUNED_VIEWS) + 1 + len(fixed)
    assert found[-len(fixed) :] == fixed
    roles = [item.role for item in found if item.method == "pc"]
    assert roles == [DEFAULT, TUNED, DEFAULT_IS_TUNED]
    assert len({item.name for item in found}) == len(found)
    every = [item for item in found if item.method == "gnies-every"]
    assert [(item.settings, item.role) for item in every] == [
        (DEFAULTS["gnies-every"], DEFAULT),
        (DOUBLED_BIC, DECLARED),
    ]
    assert all(method != "gnies-every" for method, _ in TUNED_VIEWS)


def test_untuned_views_are_the_evaluated_views_but_the_raw_scale():
    """Where nothing is tuned (family IV) a method sees the views it sees
    in the random family, PC and NOTEARS both regime 0 and all rows, in
    the same order; only the raw scale, unknown there, is left out."""
    evaluated = [
        view for view in TUNED_VIEWS + FIXED_VIEWS if view[1] not in RAW_VIEWS
    ]
    assert list(UNTUNED_VIEWS) == evaluated
    for method in ("pc", "notears"):
        views = {view for name, view in UNTUNED_VIEWS if name == method}
        assert views == {REGIME_ZERO, ALL_ROWS}, method


def test_untuned_baselines_add_twice_the_bic_price_and_no_raw_scale():
    found = untuned_baselines(UNTUNED_VIEWS)
    assert len({item.name for item in found}) == len(found)
    assert {(item.method, item.view) for item in found} == set(UNTUNED_VIEWS)
    assert not {item.view for item in found} & set(RAW_VIEWS)
    for method, view in UNTUNED_VIEWS:
        settings = [
            (item.settings, item.role)
            for item in found
            if (item.method, item.view) == (method, view)
        ]
        expected = [(DEFAULTS[method], DEFAULT)]
        if method in ("ges", "gies", "gnies", "gnies-every"):
            expected.append(((("penalty", 2.0),), DECLARED))
        assert settings == expected, method
    # The two GnIES variants must not read alike in a table.
    names = {item.method: item.name for item in found if item.role == DEFAULT}
    assert "all variables declared intervened" in names["gnies-every"]
    assert "intervened" not in names["gnies"]


def _tuning_point(method, view, settings, exact, distance, failures=0):
    return {
        "method": method,
        "view": view,
        "settings": settings,
        "datasets": 30,
        "failures": failures,
        "exact": exact,
        "answer_hamming": distance,
    }


def _other_points(but):
    """A point at the default of every tuned (method, view) but one."""
    return [
        _tuning_point(method, view, DEFAULTS[method], 0.0, 0.0)
        for method, view in TUNED_VIEWS
        if (method, view) != but
    ]


def test_tuning_prefers_exact_recovery_then_distance_then_the_default():
    pc = ("pc", REGIME_ZERO)
    summary = [
        _tuning_point(*pc, (("alpha", 0.001),), 0.5, 2.0),
        _tuning_point(*pc, (("alpha", 0.01),), 0.6, 3.0),
        _tuning_point(*pc, (("alpha", 0.05),), 0.6, 3.0),
    ] + _other_points(pc)
    assert choose_settings(summary, "t")[pc] == (("alpha", 0.05),)
    summary[1]["answer_hamming"] = 2.5
    assert choose_settings(summary, "t")[pc] == (("alpha", 0.01),)
    # Within rounding of each other two shares tie.
    summary[2]["exact"] = 0.6 + 1e-13
    summary[2]["answer_hamming"] = 2.5
    assert choose_settings(summary, "t")[pc] == (("alpha", 0.05),)
    summary[0]["exact"] = 0.7
    assert choose_settings(summary, "t")[pc] == (("alpha", 0.001),)


def test_a_method_that_never_ran_in_tuning_has_no_tuned_setting():
    pc = ("pc", REGIME_ZERO)
    summary = [
        _tuning_point(*pc, (("alpha", alpha),), 0.0, 10.0, failures=30)
        for alpha in (0.01, 0.05)
    ] + _other_points(pc)
    with pytest.raises(ValueError, match="PC on the regime 0.*tune_n8"):
        choose_settings(summary, "baselines_tune_n8")
    # One fit that ran is enough: failures are then losses.
    summary[0]["failures"] = 29
    summary[0]["exact"] = 1 / 30
    assert choose_settings(summary, "t")[pc] == (("alpha", 0.01),)


def test_a_setting_that_never_ran_cannot_be_tuned():
    """30 datasets of two nodes: the default fails on every one, a second
    setting fails on 29 and returns the reversed arrow once. Both have
    the share 0 at the mean distance 1, the largest for two nodes, and
    the default would win the tie although it never gave an answer; the
    tables would then call it tuned."""
    view = ("notears", REGIME_ZERO)
    second = (("l1", 0.03), ("threshold", 0.3), ("cut_cycles", False))
    config = _small_config(
        (
            baseline(*view, DEFAULTS["notears"], GRID_POINT),
            baseline(*view, second, GRID_POINT),
        ),
        conditions=(Condition(nodes=2),),
        datasets=30,
    )
    truth = _graph(2, (0, 1))
    reversed_arrow = output_scores(
        _output("notears", _graph(2, (1, 0))), truth, ()
    )
    assert reversed_arrow["exact"] == 0
    assert reversed_arrow["answer_hamming"] == 1
    failed = np.ones((30, 2), dtype=bool)
    failed[0, 1] = False
    measures = np.full((30, 2, len(MEASURES)), np.nan)
    measures[0, 1] = [reversed_arrow[name] for name in MEASURES]
    arrays = {
        "measures": measures,
        "failed": failed,
        "skipped": np.zeros_like(failed),
    }
    found = tuning_summary(arrays, config)
    assert [
        (point["exact"], point["answer_hamming"], point["failures"])
        for point in found
    ] == [(0.0, 1.0, 30), (0.0, 1.0, 29)]
    chosen = choose_settings(found + _other_points(view), "t")
    assert chosen[view] == second
    roles = [
        (item.settings, item.role)
        for item in evaluated_baselines(chosen)
        if (item.method, item.view) == view
    ]
    assert roles == [(DEFAULTS["notears"], DEFAULT), (second, TUNED)]


def test_a_failure_counts_as_the_worst_outcome_in_tuning():
    config = _small_config(
        (baseline("pc", REGIME_ZERO, DEFAULTS["pc"], DEFAULT),),
        conditions=(BASE,),
    )
    measures = np.zeros((2, 1, len(MEASURES)))
    measures[:, :, MEASURES.index("exact")] = 1
    measures[:, :, MEASURES.index("class_match")] = 0
    measures[:, :, MEASURES.index("class_hamming")] = 3
    measures[1] = np.nan
    arrays = {
        "measures": measures,
        "failed": np.array([[False], [True]]),
        "skipped": np.zeros((2, 1), dtype=bool),
    }
    (found,) = tuning_summary(arrays, config)
    # Five nodes: a failure is a miss at the largest distance, 10.
    assert found["exact"] == 0.5 and found["answer_hamming"] == 5
    assert found["failures"] == 1 and found["datasets"] == 2


# ---------------------------------------------------------------------
# What the wrappers hand to the packages: the price and the targets


def test_the_bic_price_is_half_the_log_of_the_rows():
    for rows in (40, 800, 12_500):
        assert bic_weight(rows, 1.0) == pytest.approx(0.5 * np.log(rows))
        assert bic_weight(rows, 2.0) == pytest.approx(np.log(rows))
    with pytest.raises(ValueError, match="positive"):
        bic_weight(100, 0.0)


def _recorded_fits(monkeypatch, method, count):
    """Replace the fitting function of the method's package by one that
    records the price per parameter it is given (and, for GnIES, every
    setting) and returns an empty graph."""
    calls = []

    def fit_score(score):
        calls.append({"lmbda": score.lmbda})
        return np.zeros((count, count), dtype=int), 0.0

    def fit_gnies(data, **settings):
        calls.append(settings)
        empty = np.zeros((count, count), dtype=int)
        return 0.0, empty, set(settings["known_targets"])

    if method in ("ges", "gies"):
        monkeypatch.setattr(pytest.importorskip(method), "fit", fit_score)
    else:
        monkeypatch.setattr(pytest.importorskip("gnies"), "fit", fit_gnies)
    return calls


def _package_price(method, inputs):
    """The price per parameter that the method's package takes when it is
    given none, for the same data."""
    if method == "ges":
        from ges.scores.gauss_obs_l0_pen import GaussObsL0Pen

        return GaussObsL0Pen(inputs[0]).lmbda
    if method == "gies":
        from gies.scores.gauss_int_l0_pen import GaussIntL0Pen

        regimes, targets = inputs
        family = [[]] + [list(found) for found in targets]
        return GaussIntL0Pen(list(regimes), family).lmbda
    from gnies.scores import GnIESScore

    return GnIESScore(list(inputs[0]), set()).lmbda


@pytest.mark.parametrize(
    ("method", "view"),
    [
        ("ges", REGIME_ZERO),
        ("ges", ALL_ROWS),
        ("gies", KNOWN_TARGETS),
        ("gnies", TARGETS_WITHHELD),
        ("gnies-every", TARGETS_WITHHELD),
    ],
)
def test_penalty_one_is_the_packages_own_bic_price(monkeypatch, method, view):
    """The setting called BIC must be the BIC of the package itself:
    ln(N)/2 per parameter, N the rows its score sees."""
    dataset, source = _dataset()
    calls = _recorded_fits(monkeypatch, method, dataset.node_count)
    price = _package_price(method, view_input(view, dataset, source))
    for penalty in (1.0, 2.0):
        item = baseline(method, view, (("penalty", penalty),), DEFAULT)
        output = run_baseline(item, dataset, source, 0, 60)
    assert price == pytest.approx(0.5 * np.log(output.rows))
    assert calls[0]["lmbda"] == pytest.approx(price)
    assert calls[1]["lmbda"] == pytest.approx(2 * price)


def _fake_gnies(monkeypatch, found=None):
    """A stand-in for the package that records the settings of every call
    and returns an empty graph with the declared targets, or ``found``."""
    calls = []

    def fit(data, **settings):
        calls.append(settings)
        count = data[0].shape[1]
        empty = np.zeros((count, count), dtype=int)
        return (
            0.0,
            empty,
            set(settings["known_targets"]) if found is None else found,
        )

    module = types.ModuleType("gnies")
    module.fit = fit
    monkeypatch.setitem(sys.modules, "gnies", module)
    return calls


def test_gnies_without_targets_declares_none_and_the_variant_declares_all(
    monkeypatch,
):
    calls = _fake_gnies(monkeypatch)
    dataset, source = _dataset()
    (regimes,) = view_input(TARGETS_WITHHELD, dataset, source)
    graph, targets = run_gnies(regimes, 1.0)
    assert calls[0]["known_targets"] == set() and targets == ((),)
    assert calls[0].get("I0", set()) == set()
    graph, targets = run_gnies_every(regimes, 1.0)
    assert calls[1]["known_targets"] == set(range(5))
    assert calls[1].get("I0", set()) == set()
    assert targets == ((0, 1, 2, 3, 4),)
    for call in calls:
        assert call["approach"] == "greedy" and call["center"] is True


def test_gnies_every_refuses_a_set_other_than_the_declared_one(monkeypatch):
    _fake_gnies(monkeypatch, found={0, 1})
    dataset, source = _dataset()
    (regimes,) = view_input(TARGETS_WITHHELD, dataset, source)
    with pytest.raises(RuntimeError, match="not the declared"):
        run_gnies_every(regimes, 1.0)


def test_gnies_keeps_every_declared_target():
    """The greedy search of the package has nothing to add or remove when
    every variable is known to be a target, so it returns them all."""
    gnies = pytest.importorskip("gnies")
    dataset, source = _dataset(E1_CONDITIONS[4], 2)  # one random target
    (regimes,) = view_input(TARGETS_WITHHELD, dataset, source)
    every = set(range(dataset.node_count))
    _, _, found = gnies.fit(list(regimes), known_targets=every)
    assert set(found) == every
    _, _, alone = gnies.fit(list(regimes), known_targets=set())
    assert set(alone) != every


def test_the_own_shift_criterion_is_the_gnies_score_up_to_a_constant():
    """With every variable declared intervened GnIES maximises, node by
    node, -1/2 sum_r m_r (1 + ln w_r) - lambda (|S| + e) over regimes
    centred by their own means, one variance w_r per regime. At a common
    optimum of the inner fit of the coefficients and the variances, the
    loss of the criterion "regime, own shift" is minus that score up to
    N/2 + lambda e for every parent set, at the BIC price ln(N)/2 per edge
    and, with the price of an edge added once, at twice it, wherever every
    regime enters the fit of every node: added noise, or the targets
    hidden. The package reaches that optimum here with its alternation run
    to convergence. With its default settings, at most 10 alternating
    steps from the pooled fit, its fit stops above the minimum on some
    parent sets of these datasets, and the library, which runs several
    starts to convergence, is never above it beyond rounding. A do regime
    with known targets leaves the fit of its target, and the two part."""
    scores = pytest.importorskip("gnies.scores")
    named = {criterion.name: criterion for criterion in CRITERIA}
    conditions = {condition.name: condition for condition in E1_CONDITIONS}
    stopped = 0
    for (condition, same), number in product(
        (("base", True), ("do, hidden targets", True), ("do", False)),
        (1, 6),
    ):
        dataset, _ = _dataset(conditions[condition], number)
        regimes = [regime.samples for regime in dataset.regimes]
        rows, count = sum(map(len, regimes)), dataset.node_count
        for name, multiple in (
            ("regime, own shift", 1.0),
            ("regime, own shift + γ=ln(m)/2", 2.0),
        ):
            mine = fresh_score(
                named[name], dataset, lambda: np.random.default_rng(0)
            )
            weight = multiple * np.log(rows) / 2
            converged = scores.GnIESScore(
                regimes,
                set(range(count)),
                lmbda=weight,
                max_iter=100_000,
                tol=1e-14,
            )
            default = scores.GnIESScore(
                regimes, set(range(count)), lmbda=weight
            )
            found = _gaps_to_gnies(converged, mine, count)
            assert len(found) == count * 2 ** (count - 1)
            expected = rows / 2 + weight * len(regimes)
            if not same:
                assert np.abs(found - expected).max() > 1.0, condition
                continue
            np.testing.assert_allclose(found, expected, rtol=0, atol=1e-8)
            # The library's loss above the package's by more than rounding
            # would be a fit of the library that stopped short.
            short = _gaps_to_gnies(default, mine, count) - expected
            assert short.min() >= -1e-8, (condition, number)
            stopped += int(np.sum(short > 1e-6))
    # Dataset 6 has parent sets where the package's default fit stops
    # above the minimum, so the bound above is not met trivially.
    assert stopped > 0


def _gaps_to_gnies(theirs, mine, count):
    """Minus the package's local score minus the library's loss for every
    node and parent set of ``count`` variables."""
    return np.array(
        [
            -theirs.local_score(node, set(parents)) - mine.local(node, parents)
            for node in range(count)
            for size in range(count)
            for parents in combinations(
                [k for k in range(count) if k != node], size
            )
        ]
    )


def _fake_igsp(monkeypatch):
    """Stand-ins for the packages of IGSP that record the contexts of the
    invariance tests and the settings, and return the empty graph."""
    seen = {}

    def invariance_suffstat(observational, contexts):
        seen["observational"] = observational
        seen["contexts"] = contexts

    def igsp(settings, nodes, ci, invariance):
        seen["settings"] = settings
        return types.SimpleNamespace(arcs=set())

    tests = types.ModuleType("conditional_independence")
    for name in (
        "MemoizedCI_Tester",
        "MemoizedInvarianceTester",
        "gauss_invariance_test",
        "partial_correlation_suffstat",
        "partial_correlation_test",
    ):
        setattr(tests, name, lambda *args, **kwargs: None)
    tests.gauss_invariance_suffstat = invariance_suffstat
    package = types.ModuleType("graphical_model_learning")
    package.igsp = igsp
    monkeypatch.setitem(sys.modules, "conditional_independence", tests)
    monkeypatch.setitem(sys.modules, "graphical_model_learning", package)
    return seen


def test_igsp_pools_the_experiments_that_share_a_target_set(monkeypatch):
    """The package keeps one experiment per target set; every row must
    still reach the invariance tests."""
    seen = _fake_igsp(monkeypatch)
    rng = np.random.default_rng(0)
    regimes = [rng.normal(size=(rows, 3)) for rows in (9, 4, 5, 6, 7)]
    targets = ((0,), (2,), (0,), (2,))
    item = baseline("igsp", KNOWN_TARGETS, DEFAULTS["igsp"], DEFAULT)
    dataset = types.SimpleNamespace(
        regimes=[types.SimpleNamespace(samples=s) for s in regimes],
        interventional=[
            types.SimpleNamespace(samples=s, targets=t, kind=NOISE)
            for s, t in zip(regimes[1:], targets)
        ],
    )
    output = run_baseline(item, dataset, None, 0, 60)
    assert seen["settings"] == [{"interventions": [0]}, {"interventions": [2]}]
    first, second = seen["contexts"]
    assert np.array_equal(first, np.vstack([regimes[1], regimes[3]]))
    assert np.array_equal(second, np.vstack([regimes[2], regimes[4]]))
    assert seen["observational"] is regimes[0]
    assert output.rows == 9 + 4 + 5 + 6 + 7 == 9 + len(first) + len(second)
    assert output.targets == ((0,), (2,))


def test_igsp_with_one_experiment_per_target_set_is_unchanged(monkeypatch):
    seen = _fake_igsp(monkeypatch)
    dataset, source = _dataset()
    item = baseline("igsp", KNOWN_TARGETS, DEFAULTS["igsp"], DEFAULT)
    run_baseline(item, dataset, source, 0, 60)
    experiments = dataset.interventional
    assert seen["settings"] == [
        {"interventions": list(regime.targets)} for regime in experiments
    ]
    assert len(seen["contexts"]) == len(experiments)
    for context, regime in zip(seen["contexts"], experiments):
        assert np.array_equal(context, regime.samples)


# ---------------------------------------------------------------------
# The packages: orientation of their outputs, classes, repeatability


def _identifiable():
    """0 -> 2 <- 1, 2 -> 3: every edge is oriented in the Markov class.
    Raw scale, so that the variances grow along the order."""
    weights = np.zeros((4, 4))
    weights[0, 2] = weights[1, 2] = 1.0
    weights[2, 3] = 1.0
    scm = LinearSCM(weights, np.ones(4))
    dataset = make_dataset(
        scm,
        np.random.default_rng(7),
        observational=3000,
        interventional=500,
        kind=NOISE,
        standardise=False,
    )
    return dataset, scm.adjacency


@pytest.mark.parametrize(
    ("method", "view", "package"),
    [
        ("pc", REGIME_ZERO, "causallearn"),
        ("ges", REGIME_ZERO, "ges"),
        ("notears", REGIME_ZERO, "notears"),
        ("gies", KNOWN_TARGETS, "gies"),
        ("igsp", KNOWN_TARGETS, "graphical_model_learning"),
        ("ut-igsp", TARGETS_WITHHELD, "graphical_model_learning"),
        ("gnies", TARGETS_WITHHELD, "gnies"),
        ("gnies-every", TARGETS_WITHHELD, "gnies"),
    ],
)
def test_each_method_returns_the_truth_in_our_orientation(
    method, view, package
):
    pytest.importorskip(package)
    dataset, truth = _identifiable()
    item = baseline(method, view, DEFAULTS[method], DEFAULT)
    output = run_baseline(item, dataset, None, 11, 120)
    assert np.array_equal(output.graph, truth), output.graph.astype(int)


def test_gnies_class_and_targets_on_an_identifiable_graph():
    pytest.importorskip("gnies")
    dataset, truth = _identifiable()
    item = baseline("gnies", TARGETS_WITHHELD, DEFAULTS["gnies"], DEFAULT)
    output = run_baseline(item, dataset, None, 0, 120)
    found = output_scores(output, truth, ((0,), (1,), (2,), (3,)))
    assert found["class_match"] == 1 and found["in_class"] == 1
    assert found["target_precision"] == 1 and found["target_recall"] > 0


def test_classes_agree_with_ges_and_gies():
    ges_utils = pytest.importorskip("ges.utils")
    gies_utils = pytest.importorskip("gies.utils")
    for dag in _dags(4):
        assert np.array_equal(
            essential_graph(dag), ges_utils.dag_to_cpdag(dag.astype(int)) != 0
        )
        for family in FOUR_NODE_FAMILIES:
            theirs = gies_utils.replace_unprotected(
                dag.astype(int), [list(found) for found in family]
            )
            assert np.array_equal(essential_graph(dag, family), theirs != 0)


def test_classes_agree_with_gnies():
    gnies_utils = pytest.importorskip("gnies.utils")
    rng = np.random.default_rng(3)
    dags = _dags(4)
    for dag in chain(_dags(3), dags[rng.choice(len(dags), 60, replace=False)]):
        count = len(dag)
        for size in range(count + 1):
            for intervened in combinations(range(count), size):
                family = class_family(
                    VARIABLE_TARGETS, [(node,) for node in intervened]
                )
                theirs = gnies_utils.dag_to_icpdag(
                    dag.astype(int), set(intervened)
                )
                assert np.array_equal(
                    essential_graph(dag, family), theirs != 0
                )


@pytest.mark.parametrize("method", ["igsp", "ut-igsp"])
def test_a_seeded_method_repeats(method):
    pytest.importorskip("graphical_model_learning")
    dataset, source = _dataset(E1_CONDITIONS[0], 4)
    view = METHODS[method].views[0]
    item = baseline(method, view, DEFAULTS[method], DEFAULT)
    first = run_baseline(item, dataset, source, 99, 120)
    random.seed(12345)
    random.random()
    second = run_baseline(item, dataset, source, 99, 120)
    assert np.array_equal(first.graph, second.graph)
    assert first.targets == second.targets


def test_results_do_not_depend_on_the_workers():
    pytest.importorskip("ges")
    pytest.importorskip("gnies")
    config = _small_config(
        (
            baseline("ges", REGIME_ZERO, DEFAULTS["ges"], DEFAULT),
            baseline("gnies", TARGETS_WITHHELD, DEFAULTS["gnies"], DEFAULT),
            baseline("gies", KNOWN_TARGETS, DEFAULTS["gies"], DEFAULT),
        )
    )
    one, record = run_baselines(config, 1)
    two, _ = run_baselines(config, 2)
    for name, values in one.items():
        if name == "measures":
            seconds = MEASURES.index("seconds")
            values = np.delete(values, seconds, axis=-1)
            other = np.delete(two[name], seconds, axis=-1)
            assert np.array_equal(values, other, equal_nan=True)
        else:
            assert np.array_equal(values, two[name]), name
    assert record["failures"] == []
    assert {item["variant"] for item in record["refusals"]} == {
        config.baselines[2].name
    }


# ---------------------------------------------------------------------
# The table of hypothesis H7 (scripts/run_q1_baselines.py)


def _script():
    path = Path(__file__).resolve().parents[1] / "scripts"
    spec = importlib.util.spec_from_file_location(
        "run_q1_baselines", path / "run_q1_baselines.py"
    )
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def _stored_criteria(names, conditions, unique, failed, order):
    """A stored part of the paper's criteria in the layout of experiment 1:
    ``unique`` and ``failed`` per (dataset, criterion), datasets numbered
    0, 1, 2 in each condition, held in the rows ``order``."""
    count = len(unique)
    # Where the truth is not the unique minimiser it is, by turns, tied
    # with a second graph or no minimiser at all.
    tied = np.arange(unique.size).reshape(unique.shape) % 2 == 0
    rows = {
        "condition": np.repeat(np.arange(len(conditions)), count // 2),
        "index": np.tile(np.arange(count // 2), len(conditions)),
        "digest": np.array([f"d{row}" for row in range(count)]),
        "among": np.where(unique | tied, 1.0, 0.0),
        "minimisers": np.where(unique | ~tied, 1.0, 2.0),
        "failed": np.asarray(failed),
        "skipped": np.zeros_like(np.asarray(failed)),
    }
    config = types.SimpleNamespace(
        conditions=conditions,
        criteria=[types.SimpleNamespace(name=name) for name in names],
    )
    return {key: value[order] for key, value in rows.items()}, config


def test_the_table_of_h7_pairs_greedy_search_and_exact_minima_by_dataset():
    script = _script()
    conditions = (Condition("base"), Condition("do", "kind", kind=DO))
    config = BaselinesConfig(
        seed=1,
        conditions=conditions,
        baselines=untuned_baselines((("gnies-every", TARGETS_WITHHELD),)),
        datasets=3,
    )
    exact = np.zeros((6, 2, len(MEASURES)))
    # GnIES at BIC, then at 2×BIC; dataset 1 of "do" fails at BIC, and a
    # failure is no recovery whatever its measures hold.
    exact[:, 0, 0] = [1, 1, 0, 0, 1, 1]
    exact[:, 1, 0] = [1, 0, 0, 0, 0, 0]
    failed = np.zeros((6, 2), dtype=bool)
    failed[4, 0] = True
    arrays = {
        "condition": np.repeat([0, 1], 3),
        "index": np.tile([0, 1, 2], 2),
        "digest": np.array([f"d{row}" for row in range(6)]),
        "measures": exact,
        "failed": failed,
        "skipped": np.zeros((6, 2), dtype=bool),
    }
    assert MEASURES[0] == "exact"
    names = [
        "regime, own shift",
        "regime",
        "regime, own shift + γ=ln(m)/2",
        "regime + γ=ln(m)/2",
    ]
    unique = np.array(
        [
            [1, 1, 1, 0],
            [0, 1, 1, 0],
            [0, 1, 0, 0],
            [1, 0, 0, 1],
            [1, 0, 0, 1],
            [1, 0, 0, 1],
        ],
        dtype=bool,
    )
    stored_failed = np.zeros((6, 4), dtype=bool)
    stored_failed[5, 1] = True
    # The stored part holds the datasets in another order.
    order = np.array([3, 0, 5, 1, 4, 2])
    stored = _stored_criteria(names, conditions, unique, stored_failed, order)
    subsets = [np.arange(3), np.arange(3, 6)]
    outcomes = {
        (multiple, "greedy"): found
        for multiple, found in script.gnies_every_outcomes(
            "part", arrays, config, subsets
        ).items()
    }
    outcomes.update(
        script.h7_criterion_outcomes(arrays, config, ("e1", *stored), subsets)
    )
    table = script.h7_table("part", conditions, outcomes, "e1")
    rows = {(row[0], row[1][:12]): row[2:] for row in table.rows}
    assert rows["BIC", "GnIES, all v"] == ["0.667", "0.333 [1 failed]"]
    assert rows["BIC", "the score Gn"] == ["0.333", "1.000"]
    assert rows["BIC", "the paper's "] == ["1.000", "0.000 [1 failed]"]
    # Greedy against the same score: base 1:0, do 0:2 (the failure is no
    # recovery); own means against the shared intercept: 0:2 and 3:0.
    assert rows["BIC", "greedy : exa"] == ["1:0 p=1", "0:2 p=0.5"]
    assert rows["BIC", "own means : "] == ["0:2 p=0.5", "3:0 p=0.25"]
    assert rows["2×BIC", "GnIES, all v"] == ["0.333", "0.000"]
    assert rows["2×BIC", "greedy : exa"] == ["0:1 p=1", "0:0 p=1"]
    assert rows["2×BIC", "own means : "] == ["2:0 p=0.5", "0:3 p=0.25"]
    # A dataset whose rows differ from the stored ones is refused.
    other = dict(arrays, digest=np.array([f"d{row}" for row in range(6)]))
    other["digest"][2] = "x"
    with pytest.raises(ValueError, match="differs from experiment 1"):
        script.h7_criterion_outcomes(other, config, ("e1", *stored), subsets)
    # Experiment 4 names its criteria by multiple and pairs by the design
    # of the condition, whatever its name.
    renamed = tuple(replace(c, name=f"{c.name}, e4") for c in conditions)
    e4_names = [
        script.h7_criterion(score, multiple, "e4")
        for score, multiple in (
            ("regime, own shift", 1.0),
            ("regime", 1.0),
            ("regime, own shift", 2.0),
            ("regime", 2.0),
        )
    ]
    assert e4_names[0] == "regime, own shift ×1"
    e4 = _stored_criteria(e4_names, renamed, unique, stored_failed, order)
    found = script.h7_criterion_outcomes(
        arrays, config, ("e4_n8", *e4), subsets
    )
    for key, value in found.items():
        expected = outcomes[key]
        for mine, theirs in zip(value, expected, strict=True):
            assert np.array_equal(mine[0], theirs[0]), key
            assert np.array_equal(mine[1], theirs[1]), key


def test_greedy_recovery_missing_in_a_run_not_marked_failed_is_refused():
    """A failed run of GnIES stores NaN and sets its flag; a NaN without
    the flag would count as no recovery unseen. NaN in a failed run, or in
    a condition whose design GnIES refuses, is read without error."""
    script = _script()
    conditions = (Condition("base"), Condition("do", "kind", kind=DO))
    config = BaselinesConfig(
        seed=1,
        conditions=conditions,
        baselines=untuned_baselines((("gnies-every", TARGETS_WITHHELD),)),
        datasets=3,
    )
    measures = np.zeros((6, 2, len(MEASURES)))
    measures[:, :, MEASURES.index("exact")] = 1.0
    failed = np.zeros((6, 2), dtype=bool)
    skipped = np.zeros((6, 2), dtype=bool)
    failed[1, 0] = True
    measures[1, 0] = np.nan
    arrays = {
        "condition": np.repeat([0, 1], 3),
        "index": np.tile([0, 1, 2], 2),
        "measures": measures,
        "failed": failed,
        "skipped": skipped,
    }
    subsets = [np.arange(3), np.arange(3, 6)]
    part = "baselines_e1"
    found = script.gnies_every_outcomes(part, arrays, config, subsets)
    right, failures = found[1.0][0]
    assert right.tolist() == [True, False, True]
    assert failures.tolist() == [False, True, False]
    # GnIES refused the design of "do" at 2×BIC: no outcome there.
    skipped[3:, 1] = True
    measures[3:, 1] = np.nan
    found = script.gnies_every_outcomes(part, arrays, config, subsets)
    assert found[2.0][1] is None
    for value in (np.nan, np.inf):
        doctored = dict(arrays, measures=measures.copy())
        doctored["measures"][4, 0, MEASURES.index("exact")] = value
        message = (
            f"{part}, {config.baselines[0].name}, dataset ('do', 1): "
            f"exact recovery is {value} in a run not marked failed"
        )
        with pytest.raises(ValueError, match=re.escape(message)):
            script.gnies_every_outcomes(part, doctored, config, subsets)


def test_the_columns_of_h7_are_marked_by_the_design_of_the_condition():
    """A column of H7 is marked where the paper's own-shift score leaves a
    regime out of the fit of a node, which GnIES keeps: by the kind of
    intervention and whether the targets are hidden, as the scorer of that
    criterion decides it on a dataset of each condition of experiment 1,
    never by the name of the condition."""
    script = _script()
    own = {criterion.name: criterion for criterion in CRITERIA}[
        "regime, own shift"
    ]
    for condition in E1_CONDITIONS:
        dataset, _ = _dataset(condition)
        scorer = fresh_score(
            own, dataset, lambda: np.random.default_rng(0)
        ).scorer
        every = tuple(range(len(dataset.regimes)))
        kept = all(
            scorer.data_regimes(node) == every
            for node in range(dataset.node_count)
        )
        assert script.every_regime_in_every_fit(condition) == kept, condition
    assert [
        condition.name
        for condition in E1_CONDITIONS
        if not script.every_regime_in_every_fit(condition)
    ] == ["do"]
    conditions = (
        Condition("base", kind=DO),
        Condition("do", kind=NOISE),
        Condition("do, hidden targets", "hidden", kind=DO, hidden=True),
    )
    table = script.h7_table("part", conditions, {})
    assert table.columns[2:] == ["base †", "do", "do, hidden targets"]
    (note, *_) = table.notes
    assert "in the columns marked † (base), the designs with a do" in note
    assert "comparison with the first sets two likelihoods" in note
    unmarked = script.h7_table("part", conditions[1:], {})
    assert unmarked.columns[2:] == ["do", "do, hidden targets"]
    assert "marked" not in unmarked.notes[0]
    assert (
        "every regime enters the fit of every node, so the second row is "
        "the exact minimum of the likelihood that GnIES searches"
    ) in unmarked.notes[0]
    with pytest.raises(ValueError, match="no rule for interventions"):
        script.every_regime_in_every_fit(replace(BASE, kind="soft"))


def test_h7_counts_the_datasets_where_the_minimum_of_its_score_is_tied():
    """Per column and price, the datasets on which the exact minimum of
    the score GnIES searches has more than one minimiser, a failed run left
    out; '—' where that criterion does not take the design. The rule of
    ties stands in the notes: such a minimum is no recovery, and the
    greedy answer counts whenever it is the truth."""
    script = _script()
    conditions = (Condition("base"), Condition("do", "kind", kind=DO))
    config = BaselinesConfig(
        seed=1,
        conditions=conditions,
        baselines=untuned_baselines((("gnies-every", TARGETS_WITHHELD),)),
        datasets=3,
    )
    arrays = {
        "condition": np.repeat([0, 1], 3),
        "index": np.tile([0, 1, 2], 2),
        "digest": np.array([f"d{row}" for row in range(6)]),
        "measures": np.zeros((6, 2, len(MEASURES))),
        "failed": np.zeros((6, 2), dtype=bool),
        "skipped": np.zeros((6, 2), dtype=bool),
    }
    names = [
        "regime, own shift",
        "regime",
        "regime, own shift + γ=ln(m)/2",
        "regime + γ=ln(m)/2",
    ]
    # In the columns of the own shift (0 and 2) a dataset where the truth
    # is not the unique minimiser is tied with a second graph.
    unique = np.zeros((6, 4), dtype=bool)
    unique[:, 0] = [0, 0, 1, 0, 1, 1]
    unique[:, 2] = [1, 0, 0, 0, 0, 1]
    unique[:, 1] = unique[:, 3] = True
    failed = np.zeros((6, 4), dtype=bool)
    # Ties at BIC: base on datasets 0 and 1, but 0 failed; do on 3.
    # At twice BIC: base on 1 and 2; do on 3 and 4.
    failed[0, 0] = True
    order = np.array([3, 0, 5, 1, 4, 2])
    stored = _stored_criteria(names, conditions, unique, failed, order)
    assert np.array_equal(
        stored[0]["minimisers"][np.argsort(order)][:, [0, 2]],
        np.where(unique[:, [0, 2]], 1.0, 2.0),
    )
    subsets = [np.arange(3), np.arange(3, 6)]
    ties = script.h7_ties(arrays, config, ("e1", *stored), subsets)
    assert ties == {1.0: [1, 1], 2.0: [2, 2]}
    skipped = dict(stored[0], skipped=stored[0]["skipped"].copy())
    skipped["skipped"][np.isin(order, [3, 4, 5]), 2] = True
    assert script.h7_ties(arrays, config, ("e1", skipped, stored[1]), subsets)[
        2.0
    ] == [2, None]
    paper = types.SimpleNamespace(find=lambda name: ("e1", *stored))
    table = script._h7("part", arrays, config, subsets, "e1", paper)
    rows = {(row[0], row[1]): row[2:] for row in table.rows}
    assert rows["BIC", script.H7_TIES] == [1, 1]
    assert rows["2×BIC", script.H7_TIES] == [2, 2]
    labels = [row[1] for row in table.rows[:4]]
    assert labels[1].startswith("the score GnIES searches")
    assert labels[2] == script.H7_TIES
    for claim in (
        "an exact minimum that the truth shares with other graphs counts as "
        "no recovery",
        "the greedy answer, one graph, counts whenever it is the truth",
        "datasets where the exact minimum of the score GnIES searches has "
        "more than one minimiser, over the runs that finished",
    ):
        assert claim in table.notes[1]
    absent = types.SimpleNamespace(find=lambda name: None)
    table = script._h7("part", arrays, config, subsets, "e1", absent)
    rows = {(row[0], row[1]): row[2:] for row in table.rows}
    assert rows["BIC", script.H7_TIES] == ["not stored"] * 2


def _family_tables(script, monkeypatch, criterion, notes=()):
    """The tables of a family of one part without baselines, whose stored
    criterion ``criterion`` is right on half the datasets at a mean
    distance 1.25 over one dataset: {title: table}."""
    monkeypatch.setattr(
        script,
        "_stored_criteria",
        lambda part, arrays, say: {criterion: ("0.500", "1.25 [1]")},
    )
    part = types.SimpleNamespace(
        shared=(), heading="main", label="main cell", paper="p", curve=()
    )
    record = {"failures": [], "refusals": []}
    loaded = [(part, {"index": np.arange(2)}, record)]
    said = []
    tables = script.family_tables("t", loaded, notes, said.append)
    assert said == []
    return {table.title: table for table in tables}


def test_the_class_distance_of_a_criterion_is_said_to_be_between_dags(
    monkeypatch,
):
    """In the table of class distances of a family, the row of a criterion
    holds the mean distance between its minimisers, DAGs, and the truth:
    its label and a note of that table say so, and its cells are those of
    the distance between DAGs."""
    script = _script()
    criterion = "regime + 2γ, hidden"
    tables = _family_tables(script, monkeypatch, criterion)
    titles = {key: f"t: {title}" for key, title, *_ in script.MEASURE_TABLES}
    classes = tables[titles["class_hamming"]]
    assert classes.rows == [
        [f"criterion {criterion}: minimisers, distance between DAGs"]
        + ["minimisers", "1.25 [1]"]
    ]
    assert script.CRITERIA_CLASS_NOTE in classes.notes
    for key in ("answer_hamming", "dag_hamming"):
        found = tables[titles[key]]
        assert found.rows[0][0] == f"criterion {criterion}: minimisers"
        assert found.rows[0][-1] == "1.25 [1]"
        assert script.CRITERIA_CLASS_NOTE not in found.notes


def test_the_tables_of_the_tunnel_say_what_is_tuned_and_on_what(
    monkeypatch,
):
    """Under the tables of the tunnel the note on tuning says both what
    is true: the headline settings are not tuned on these data, and the
    chosen price is, on subsamples that share rows with the evaluation
    ones."""
    script = _script()
    _, _, notes = script.FAMILIES["chambers"]
    assert notes == script.CHAMBERS_NOTES
    tables = _family_tables(script, monkeypatch, "regime", notes)
    noted = {
        title
        for title, table in tables.items()
        if script.UNTUNED_NOTE in table.notes
    }
    measures = {f"t: {name}" for _, name, *_ in script.MEASURE_TABLES}
    assert noted >= measures | {"t: settings of every method"}
    texts = " ".join(note for table in tables.values() for note in table.notes)
    assert "Nothing is tuned" not in texts
    note = " ".join(script.UNTUNED_NOTE.split())
    for claim in (
        "The headline settings are not tuned on these data",
        "Only the price of an edge chosen for a method is tuned, on the "
        "tuning subsamples of its cell, which share rows with the "
        "evaluation subsamples",
    ):
        assert claim in note


class _StandInScore:
    """The package's score as the score check builds it, without the
    package: the score of a graph weighs each edge by its place, scaled by
    1 + max_iter / 10^5, so that the variant built with a longer
    alternation shows in every value."""

    made = []

    def __init__(self, data, targets, lmbda=None, tol=1e-16, max_iter=10):
        self.made.append(max_iter)
        self.scale = 1 + max_iter / 1e5

    def full_score(self, adjacency):
        places = np.arange(adjacency.size).reshape(adjacency.shape)
        return float(np.sum(adjacency * places)) * self.scale


def test_the_score_check_names_the_long_alternation_by_its_limit():
    """The variant of GnIES with a longer alternation of its inner fit is
    built with at most 10 000 steps and named by that limit: the package
    does not record whether a fit converged, so no row says it did."""
    script = _script()
    _StandInScore.made = []
    assert script.package_defaults(_StandInScore) == (10, 1e-16)
    rows = script.reversals(_StandInScore, 1)
    assert rows and {row["index"] for row in rows} == {0}
    assert _StandInScore.made == [10, script.GNIES_STEPS] == [10, 10_000]
    long = script.GNIES_LONG
    assert long == "GnIES, at most 10 000 alternating steps"
    for row in rows:
        assert row[long] == pytest.approx(row["GnIES"] * 1.1 / 1.0001)
    table = script.reversal_table(rows, 1, (10, 1e-16))
    assert [row[0] for row in table.rows] == [
        "library − GnIES",
        "library, centred in each regime − GnIES",
        f"library, centred in each regime − {long}",
        f"GnIES − {long}",
    ]
    labels = [table.title, *(row[0] for row in table.rows)]
    assert not any("converged" in text for text in labels)
    assert (
        "GnIES: the package with its defaults, at most 10 alternating steps"
        in table.notes[-1]
    )
    assert "neither variant is known to have converged" in table.notes[-1]


# Local scores of three nodes by node and code of the parent set (bit b:
# the b-th other node in increasing order): red -> current <- green, codes
# (0, 0, 3), is the one DAG of least loss, 28; every other costs 29 or more.
LOCAL_THREE = np.array(
    [
        [10.0, 11.0, 11.0, 12.0],
        [10.0, 11.0, 11.0, 12.0],
        [20.0, 15.0, 15.0, 8.0],
    ]
)


def _local_row(condition, multiple, changes, longer=None):
    """A row of ``local_scores`` on one dataset of three nodes: the library
    holds ``LOCAL_THREE``, the package the same but for ``changes``
    {(node, code): value}, and its long alternation ``longer`` alike."""
    script = _script()

    def changed(found):
        table = LOCAL_THREE.copy()
        for at, value in found.items():
            table[at] = value
        return table.tolist()

    row = {
        "condition": condition,
        "index": 0,
        "multiple": multiple,
        "truth": [0, 0, 3],
        "library": LOCAL_THREE.tolist(),
        "GnIES": changed(changes),
    }
    if longer is not None:
        row[script.GNIES_LONG] = changed(longer)
    return row


def test_the_local_scores_of_the_score_check_are_tabled_by_hand():
    """On condition a at BIC the package is above by 10 at the true parents
    of current, which makes two DAGs of least loss for it (red -> current,
    green -> current, 35), and by 1e-7 with the long alternation; at 2×BIC
    the library is above by 1e-11 at the parents of red. On condition b at
    BIC the package is above by 3e-6 off the truth, by 2e-6 with the long
    alternation; at 2×BIC the library is above by 5e-6 off the truth, which
    is no worse fit of the package."""
    script = _script()
    rows = [
        _local_row("a", 1.0, {(2, 3): 18.0}, {(2, 3): 8.0 + 1e-7}),
        _local_row("a", 2.0, {(0, 0): 10.0 - 1e-11}),
        _local_row("b", 1.0, {(1, 1): 11.0 + 3e-6}, {(1, 1): 11.0 + 2e-6}),
        _local_row("b", 2.0, {(0, 1): 11.0 - 5e-6}),
    ]
    table = script.local_score_table(rows, 1, (10, 1e-16))
    long = script.GNIES_LONG
    assert table.columns == [
        "condition",
        "price of an edge",
        "local scores",
        "smallest difference",
        "largest difference",
        "package above by more than 1e-06",
        f"the same, {long}",
        "largest |difference| at the true parents",
        "same best DAG of 3 nodes",
    ]
    rest = ["1.0e+01", "0 of 1"]
    assert table.rows == [
        ["a", "1×BIC", 12, "-1.00e+01", "0.00e+00", "1 of 12", "0 of 12"]
        + rest,
        ["a", "2×BIC", 12, "0.00e+00", "1.00e-11", "0 of 12", "—"]
        + ["1.0e-11", "1 of 1"],
        ["b", "1×BIC", 12, "-3.00e-06", "0.00e+00", "1 of 12", "1 of 12"]
        + ["0.0e+00", "1 of 1"],
        ["b", "2×BIC", 12, "0.00e+00", "5.00e-06", "0 of 12", "—"]
        + ["0.0e+00", "1 of 1"],
        ["all", "1×BIC", 24, "-1.00e+01", "0.00e+00", "2 of 24", "1 of 24"]
        + ["1.0e+01", "1 of 2"],
        ["all", "2×BIC", 24, "0.00e+00", "5.00e-06", "0 of 24", "—"]
        + ["1.0e-11", "2 of 2"],
        ["all", "both", 48, "-1.00e+01", "5.00e-06", "2 of 48", "1 of 24"]
        + ["1.0e+01", "3 of 4"],
    ]
    notes = " ".join(table.notes)
    for words in (
        "“regime, own shift” and “regime, own shift + γ=ln(m)/2”",
        "(at most 10 alternating steps, tolerance 1e-16)",
        f"{long}: the same with that limit, run only on the conditions and "
        "prices where the defaults leave such a local score",
        "Conditions: a, b;",
    ):
        assert words in notes
    rows[3]["library"][1][2] = np.nan
    with pytest.raises(
        ValueError, match=re.escape("Dataset ('b', 0) at 2×BIC: a local")
    ):
        script.local_score_table(rows, 1, (10, 1e-16))


def test_the_score_check_takes_local_scores_where_both_are_one_likelihood(
    monkeypatch,
):
    """The local scores come from the conditions of experiment 1 where every
    regime enters every fit, at BIC and twice it, for every node and set of
    parents; the package is built with every variable a target and
    lambda = c ln(N)/2, and its long alternation runs only where its
    defaults are above the library. Stand-ins: the library scores c 100 +
    node + |S|, the package the same, 1 more at 2×BIC with its defaults."""
    script = _script()
    from dagselect import experiment_criteria
    from dagselect.experiment_metrics import parent_codes

    doubled = script.h7_criterion("regime, own shift", 2.0, "e1")

    def library(criterion, dataset, scoring):
        assert criterion.name in ("regime, own shift", doubled)
        multiple = 2.0 if criterion.name == doubled else 1.0
        return types.SimpleNamespace(
            local=lambda node, parents: 100 * multiple + node + len(parents)
        )

    monkeypatch.setattr(experiment_criteria, "fresh_score", library)
    built = []

    class Package:
        def __init__(self, data, targets, lmbda, max_iter=10):
            rows = sum(len(samples) for samples in data)
            self.multiple = round(lmbda / (np.log(rows) / 2), 12)
            self.constant = rows / 2 + lmbda * len(data)
            self.worse = self.multiple == 2 and max_iter == 10
            built.append((sorted(targets), self.multiple, max_iter))

        def local_score(self, node, parents):
            value = 100 * self.multiple + node + len(parents) + self.worse
            return -value - self.constant

    rows = script.local_scores(Package, 1)
    names = [c.name for c in E1_CONDITIONS if c.kind == NOISE or c.hidden]
    assert len(names) == 9 and "do" not in names
    assert [(row["condition"], row["multiple"]) for row in rows] == [
        (name, multiple) for name in names for multiple in (1.0, 2.0)
    ]
    every, steps = list(range(5)), script.GNIES_STEPS
    # Per condition its defaults at both prices, then the long alternation
    # at the price where they are above.
    assert built == [
        (every, multiple, limit)
        for _ in names
        for multiple, limit in ((1.0, 10), (2.0, 10), (2.0, steps))
    ]
    codes = np.arange(16)
    popcount = np.array([bin(code).count("1") for code in codes])
    for row in rows:
        library = 100 * row["multiple"] + np.arange(5)[:, None] + popcount
        assert np.array_equal(row["library"], library)
        worse = row["multiple"] == 2
        assert np.allclose(row["GnIES"], library + worse, rtol=0, atol=1e-9)
        assert (script.GNIES_LONG in row) == worse
        if worse:
            assert np.allclose(row[script.GNIES_LONG], library, atol=1e-9)
    dataset = build_dataset("random", E1_SEED, 0, E1_CONDITIONS[0])
    truth = parent_codes(dataset.space, dataset.true_mask)[0].tolist()
    assert rows[0]["condition"] == E1_CONDITIONS[0].name
    assert rows[0]["truth"] == rows[1]["truth"] == truth


def test_a_dataset_stored_twice_in_a_part_of_the_paper_is_refused():
    """The joins with the paper's parts look each of my datasets up by its
    key; a key stored twice would pair it with whichever row came last.
    The error names the part, as each table reads it, and the dataset."""
    script = _script()
    config = types.SimpleNamespace(conditions=(Condition("base", nodes=3),))
    mine = {
        "condition": np.array([0, 0]),
        "index": np.array([0, 1]),
        "digest": np.array(["a", "b"]),
    }
    # The rows 1 and 2 both claim dataset 0; the last one holds its data.
    stored = {
        "condition": np.zeros(3, dtype=int),
        "index": np.array([1, 0, 0]),
        "digest": np.array(["b", "x", "a"]),
        "among": np.ones(3),
        "minimisers": np.ones(3),
    }
    once = {name: value[[0, 2]] for name, value in stored.items()}
    assert script._e1_rows(mine, config, once, config).tolist() == [1, 0]
    assert script._e4_rows(mine, config, once, config).tolist() == [1, 0]
    search = {
        "index": stored["index"],
        "digest": np.stack([stored["digest"]] * 2, axis=1),
    }
    once = {name: value[[0, 2]] for name, value in search.items()}
    assert script._e3_rows(mine, [0, 1], once).tolist() == [1, 0]
    first = r"^Dataset \('base', 0\) is stored twice in e1$"
    with pytest.raises(ValueError, match=first):
        script._e1_rows(mine, config, stored, config, "e1")
    fourth = r"^Dataset \(0, 0\) is stored twice in e4_n3$"
    with pytest.raises(ValueError, match=fourth):
        script._e4_rows(mine, config, stored, config, "e4_n3")
    third = "^Dataset 0 is stored twice in e3p_n3_known$"
    with pytest.raises(ValueError, match=third):
        script._e3_rows(mine, [0, 1], search, "e3p_n3_known")
    # Each reader passes the name of the part it found.
    method = types.SimpleNamespace(name=script.SEARCH_REFERENCE)
    found = {
        "e1": (stored, config),
        "e4_n3": (stored, config),
        "e3p_n3_known": (
            search,
            types.SimpleNamespace(
                criterion=types.SimpleNamespace(name="a criterion"),
                methods=[method],
            ),
        ),
    }
    paper = types.SimpleNamespace(
        find=lambda name: (name, *found[name]) if name in found else None
    )
    with pytest.raises(ValueError, match=first):
        script._e1_paper(mine, config, paper)
    with pytest.raises(ValueError, match=fourth):
        script._e4_paper(mine, config, 3, paper)
    with pytest.raises(ValueError, match=third):
        script._e3_paper(mine, config, 3, paper)
    for name, match in (("e1", first), ("e4_n3", fourth)):
        with pytest.raises(ValueError, match=match):
            script._h7_stored(mine, config, (name, *found[name]))


def _tuning_part(script, skipped=None, right=None):
    """A tuning part of three datasets of three nodes on the grid of every
    method, each answer a miss at distance 1, with the settings of PC on
    regime 0 (default first): ``skipped`` maps a setting's place there to
    the dataset it did not run on, ``right`` gives the setting that
    recovers the truth wherever it runs. Returns the loaded part and the
    settings of PC there."""
    grid = grid_baselines()
    config = BaselinesConfig(
        seed=1,
        conditions=(Condition("base", nodes=3),),
        baselines=grid,
        datasets=3,
    )
    columns = [
        column
        for column, item in enumerate(grid)
        if (item.method, item.view) == ("pc", REGIME_ZERO)
    ]
    columns.sort(key=lambda column: grid[column].settings != DEFAULTS["pc"])
    measures = np.zeros((3, len(grid), len(MEASURES)))
    measures[..., MEASURES.index("answer_hamming")] = 1.0
    if right is not None:
        measures[:, columns[right], MEASURES.index("exact")] = 1.0
        measures[:, columns[right], MEASURES.index("answer_hamming")] = 0.0
    skips = np.zeros((3, len(grid)), dtype=bool)
    for place, dataset in (skipped or {}).items():
        skips[dataset, columns[place]] = True
    arrays = {
        "condition": np.zeros(3, dtype=int),
        "index": np.arange(3),
        "digest": np.array(["a", "b", "c"]),
        "measures": measures,
        "failed": np.zeros_like(skips),
        "skipped": skips,
    }
    settings = [grid[column].settings for column in columns]
    return {"baselines_tune_n3": (arrays, {}, config)}, settings


def test_every_setting_of_a_view_ran_on_the_same_tuning_datasets():
    """The rule compares the settings of a view by their means over its
    tuning datasets, so every setting must have run on the same ones:
    not only the default and the tuned setting, and not only as many."""
    script = _script()
    loaded, settings = _tuning_part(script)
    (row,) = [
        row
        for row in script._settings_tables(loaded)[0][0].rows
        if row[1] == f"{METHODS['pc'].label}, {REGIME_ZERO}"
    ]
    assert row[-1] == 3
    label = f"{METHODS['pc'].label} on the {REGIME_ZERO} ran on"
    # A setting that is neither the default nor the tuned one lacks a
    # dataset; the default stays tuned.
    loaded, settings = _tuning_part(script, skipped={2: 1})
    with pytest.raises(ValueError) as error:
        script._settings_tables(loaded)
    assert str(error.value) == (
        f"{label} 3 tuning datasets of baselines_tune_n3 by default and on 2 "
        f"with {describe('pc', settings[2])}; dataset ('base', 1) is not in "
        "both"
    )
    # The tuned setting ran on as many datasets as the default, not on the
    # same ones.
    loaded, settings = _tuning_part(script, skipped={0: 0, 1: 1}, right=1)
    with pytest.raises(ValueError) as error:
        script._settings_tables(loaded)
    assert str(error.value) == (
        f"{label} 2 tuning datasets of baselines_tune_n3 by default and on 2 "
        f"with {describe('pc', settings[1])}; dataset ('base', 0) is not in "
        "both"
    )


def test_the_curves_of_the_comparison_carry_the_names_of_their_parts(
    monkeypatch,
):
    """An error of pairing names the stored part of each curve, so each
    curve is built with the name of the part it comes from."""
    script = _script()
    untuned = untuned_baselines(UNTUNED_VIEWS)
    every = untuned + price_curve_baselines(untuned)
    blank = np.zeros((2, len(every)), dtype=bool)
    arrays = {
        "index": np.arange(2),
        "digest": np.array(["a", "b"]),
        "measures": np.zeros((2, len(every), len(MEASURES))),
        "failed": blank,
        "skipped": blank,
    }
    design = types.SimpleNamespace(seed=1, nodes=6)
    part = types.SimpleNamespace(
        name="baselines_chambers_x",
        config=types.SimpleNamespace(design=design, baselines=every),
    )
    curves = script._baseline_curves(part, arrays)
    assert len(curves) == len(PRICE_CURVE_VIEWS)
    assert {curve.part for curve in curves.values()} == {part.name}
    monkeypatch.setattr(script, "is_current", lambda *_: True)
    monkeypatch.setattr(script, "load_part", lambda *_: ({}, {}))
    monkeypatch.setattr(
        script, "criterion_curves", lambda arrays, record, config, name: name
    )
    found = script._criterion_curves("chambers_prices_x", None, None, None)
    assert found == "chambers_prices_x"


def test_the_price_curve_keeps_the_distance_of_each_subsample():
    """The class distance of a baseline at each price is read per
    subsample: here 10 r + p on subsample r at the p-th price."""
    untuned = untuned_baselines(UNTUNED_VIEWS)
    every = untuned + price_curve_baselines(untuned)
    measures = np.zeros((3, len(every), len(MEASURES)))
    for columns in price_curve_columns(every).values():
        for place, column in enumerate(columns):
            measures[:, column, MEASURES.index("class_hamming")] = [
                place,
                10 + place,
                20 + place,
            ]
    blank = np.zeros((3, len(every)), dtype=bool)
    arrays = {"measures": measures, "failed": blank, "skipped": blank}
    found = price_outcomes(arrays, types.SimpleNamespace(baselines=every))
    expected = 10 * np.arange(3)[:, None] + np.arange(len(PRICE_FACTORS))
    assert list(found) == list(PRICE_CURVE_VIEWS)
    for _, distance, _ in found.values():
        np.testing.assert_array_equal(distance, expected)


def test_a_multiplier_at_which_the_score_never_ran_cannot_be_chosen():
    """30 tuning datasets of two nodes: at c = 1 the score failed on every
    one, at c = 2 on all but one, where its minimiser is the reversed
    arrow. Both miss everywhere at the largest distance, 1, and c = 1
    would win the tie as the default although it never ran."""
    points = [
        TuningPoint(1.0, 0.0, 1.0, 30, 30),
        TuningPoint(2.0, 0.0, 1.0, 29, 30),
    ]
    assert choose_multiplier(points) == 2.0
    ran = [TuningPoint(1.0, 0.0, 1.0, 29, 30), points[1]]
    assert choose_multiplier(ran) == 1.0


def test_the_row_of_the_sampler_pairs_precision_with_recall_and_ties():
    """The row of the final choice of the sampler: precision / recall of
    skeleton and directions, each a mean over the datasets; the note
    counts the runs in which more than one graph ties its lowest loss,
    three as well as two."""
    script = _script()
    config = types.SimpleNamespace(conditions=(Condition("base", nodes=4),))
    mine = {
        "condition": np.zeros(3, dtype=int),
        "index": np.arange(3),
        "digest": np.array(["a", "b", "c"]),
    }
    values = {
        "exact_pick": [1, 0, 0],
        "hamming_pick": [0, 1, 2],
        "skeleton_precision": [1.0, 0.5, 0.5],
        "skeleton_recall": [1.0, 1.0, 0.25],
        "orientation_precision": [1.0, 0.0, 0.5],
        "orientation_recall": [1.0, 0.0, 0.0],
        "chosen_ties": [1, 3, 2],
    }
    measures = np.full((3, 1, len(SEARCH_MEASURES)), np.nan)
    for name, column in values.items():
        measures[:, 0, SEARCH_MEASURES.index(name)] = column
    stored = {
        "index": np.arange(3),
        "digest": mine["digest"][:, None],
        "failed": np.zeros((3, 1), dtype=bool),
        "measures": measures,
    }
    search = types.SimpleNamespace(
        criterion=types.SimpleNamespace(name="pooled + γ=ln(m)/2"),
        methods=[types.SimpleNamespace(name=script.SEARCH_REFERENCE)],
    )
    part = script.SEARCH_PART.format(nodes=4, target="known")
    paper = types.SimpleNamespace(
        find=lambda name: (name, stored, search) if name == part else None
    )
    rows, notes, _, _ = script._e3_paper(mine, config, 4, paper)
    assert rows["skeleton"][0][1] == ["0.67 / 0.75"]
    assert rows["orientation"][0][1] == ["0.50 / 0.33"]
    for key in ("skeleton", "orientation"):
        assert notes[key][-1].endswith(
            "Runs in which several graphs tie it: base 2 of 3."
        )


def test_the_raw_scale_appears_only_in_its_diagnostic_table():
    script = _script()
    items = (
        baseline("pc", REGIME_ZERO, DEFAULTS["pc"], DEFAULT),
        baseline("notears", REGIME_ZERO, DEFAULTS["notears"], DEFAULT),
        baseline("notears", REGIME_ZERO_RAW, DEFAULTS["notears"], DEFAULT),
        baseline("notears", ALL_ROWS_RAW, DEFAULTS["notears"], DEFAULT),
    )
    conditions = (Condition("base"), Condition("do", "kind", kind=DO))
    config = BaselinesConfig(
        seed=1, conditions=conditions, baselines=items, datasets=2
    )
    measures = np.zeros((4, len(items), len(MEASURES)))
    exact, distance = MEASURES.index("exact"), MEASURES.index("answer_hamming")
    # Standardised NOTEARS right once in four, on the raw scale always.
    measures[:, :, exact] = [[1, 0, 1, 1], [0, 1, 1, 1], [0, 0, 1, 1]] + [
        [0, 0, 1, 1]
    ]
    measures[:, :, distance] = 1 - measures[:, :, exact]
    arrays = {
        "condition": np.array([0, 0, 1, 1]),
        "measures": measures,
        "failed": np.zeros((4, len(items)), dtype=bool),
        "skipped": np.zeros((4, len(items)), dtype=bool),
    }
    raw = {items[2].name, items[3].name}
    tables = script._part_tables("part", arrays, config, {})
    assert tables and all(
        not raw & {row[0] for row in table.rows} for table in tables
    )
    assert any(items[1].name in {row[0] for row in t.rows} for t in tables)
    subsets = [np.array([0, 1]), np.array([2, 3])]
    reference = [np.array([True, False]), np.array([False, False])]
    mcnemar_table = script._mcnemar_table(
        "t", config, arrays, subsets, reference
    )
    assert [row[0] for row in mcnemar_table.rows] == [
        items[0].name,
        items[1].name,
    ]
    scale = script.scale_table("part", arrays, config)
    assert [row[0] for row in scale.rows] == [item.name for item in items[1:]]
    assert scale.rows[0][1:] == ["0.500 / 0.50", "0.000 / 1.00"]
    assert scale.rows[1][1:] == scale.rows[2][1:] == ["1.000 / 0.00"] * 2


def test_a_share_counts_a_failure_and_a_mean_leaves_it_out():
    """The cells of the comparison in the notation of family III: a share
    of successes over every dataset, a failure counted as none and the
    failures in brackets; a mean over the runs that finished, their number
    in brackets."""
    script = _script()
    items = (baseline("pc", REGIME_ZERO, DEFAULTS["pc"], DEFAULT),)
    config = BaselinesConfig(
        seed=1, conditions=(Condition("base"),), baselines=items, datasets=4
    )
    measures = np.zeros((4, 1, len(MEASURES)))
    # The run on dataset 0 failed and left values that would count.
    measures[:, 0, MEASURES.index("exact")] = [1, 1, 0, 1]
    measures[:, 0, MEASURES.index("answer_hamming")] = [9, 0, 2, 0]
    measures[:, 0, MEASURES.index("seconds")] = [100, 1, 2, 3]
    failed = np.zeros((4, 1), dtype=bool)
    failed[0] = True
    arrays = {
        "condition": np.zeros(4, dtype=int),
        "measures": measures,
        "failed": failed,
        "skipped": np.zeros_like(failed),
    }
    tables = {
        table.title: table
        for table in script._part_tables("part", arrays, config, {})
    }
    exact = tables["part: (a) the answer is the true DAG (share of datasets)"]
    assert exact.rows == [[items[0].name, "0.500 [1 failed]"]]
    assert script.FAILURE_NOTE in exact.notes
    (distance,) = [t for t in tables.values() if "answer and the" in t.title]
    assert distance.rows == [[items[0].name, "0.67 [3]"]]
    (seconds,) = [t for t in tables.values() if "(e) seconds" in t.title]
    assert seconds.rows == [[items[0].name, "2.000 / 3.00 [3]"]]
