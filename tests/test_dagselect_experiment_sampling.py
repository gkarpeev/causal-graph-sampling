"""Experiment 2: the estimate of pi from the evaluated DAGs, what each
rule selects and what a checkpoint compares with pi, and the
configurations on the criteria without W."""

from types import SimpleNamespace

import numpy as np
import pytest

from dagselect import experiment_sampling
from dagselect.experiment import Condition, build_dataset
from dagselect.experiment_criteria import CRITERIA, PRICED
from dagselect.experiment_criteria import SEED as CRITERIA_SEED
from dagselect.experiment_metrics import (
    enumerated_dags,
    full_space,
    graph_losses,
    parent_codes,
)
from dagselect.experiment_sampling import (
    MEASURES,
    PRICED_SAMPLERS,
    RULES,
    SAMPLERS,
    ExactTarget,
    Run,
    SamplingConfig,
    checkpoint_measures,
    priced_sampling_config,
    sampling_task,
    weights_estimate,
)

NAMED = {criterion.name: criterion for criterion in CRITERIA}
SAMPLER = {sampler.name: sampler for sampler in SAMPLERS}
# Graphs on three nodes as lists of edges.
CHAIN = ((0, 1), (1, 2))
FORWARD = ((0, 1),)
BACKWARD = ((1, 0),)
ASIDE = ((0, 2),)
CYCLE = ((0, 1), (1, 2), (2, 0))


def _exact(nodes=4, seed=5, spread=3.0):
    dataset = build_dataset("random", CRITERIA_SEED, 0, Condition(nodes=nodes))
    rng = np.random.default_rng(seed)
    table = rng.uniform(0.0, spread, size=(nodes, 1 << (nodes - 1)))
    return ExactTarget(dataset, table, 1000.0)


def test_the_weights_estimate_is_pi_on_the_dags_evaluated_by_then():
    exact = _exact()
    space, dags = exact.space, exact.dags
    cycle = space.mask(np.roll(np.eye(4, dtype=bool), 1, axis=1))
    masks = np.array([dags[0], dags[40], cycle, dags[200], dags[7]])
    trace = SimpleNamespace(
        masks=masks, losses=graph_losses(exact.table, space, masks)
    )
    pi = exact.dag_target()
    for evaluated, rows in (
        (2, [0, 40]),
        (4, [0, 40, 200]),
        (5, [0, 40, 200, 7]),
    ):
        edges, outside, count = weights_estimate(exact, trace, evaluated)
        assert count == len(rows)
        others = np.setdiff1d(np.arange(len(dags)), rows)
        np.testing.assert_allclose(outside, pi[others].sum(), rtol=1e-12)
        np.testing.assert_allclose(outside, 1 - pi[rows].sum(), atol=1e-12)
        np.testing.assert_allclose(
            edges, pi[rows] @ dags[rows] / pi[rows].sum(), rtol=1e-12
        )


def test_a_small_remaining_mass_keeps_its_digits():
    """With every DAG but one evaluated, the total variation is that DAG's
    probability, far below what 1 minus a sum near 1 resolves."""
    exact = _exact(spread=40.0)
    pi = exact.dag_target()
    rarest = int(np.argmin(pi))
    assert pi[rarest] < 1e-17
    kept = np.delete(exact.dags, rarest, axis=0)
    trace = SimpleNamespace(masks=kept, losses=exact.score(kept))
    _, outside, _ = weights_estimate(exact, trace, len(kept))
    np.testing.assert_allclose(outside, pi[rarest], rtol=1e-9)


def test_samplers_that_read_the_instability_are_refused_without_w():
    with pytest.raises(ValueError, match="MH lab 3 informed read"):
        SamplingConfig(targets=(NAMED[PRICED[False]],))
    SamplingConfig(targets=(NAMED[PRICED[False]],), samplers=PRICED_SAMPLERS)
    assert [s.name for s in PRICED_SAMPLERS] == [
        s.name for s in SAMPLERS if s.name != "MH lab 3 informed"
    ]


def test_the_priced_parts_take_the_datasets_of_experiment_1():
    known, hidden = priced_sampling_config(False), priced_sampling_config(True)
    assert known.targets == (NAMED["pooled + γ=ln(m)/2"],)
    assert hidden.targets == (NAMED["regime + γ=ln(m)/2"],)
    assert known.condition == Condition()
    assert hidden.condition.hidden and hidden.condition.name == (
        "noise, hidden targets"
    )
    assert known.seed == hidden.seed == CRITERIA_SEED
    base = build_dataset("random", CRITERIA_SEED, 3, known.condition)
    masked = build_dataset("random", CRITERIA_SEED, 3, hidden.condition)
    np.testing.assert_array_equal(base.true_mask, masked.true_mask)
    assert len(enumerated_dags(base.space)) == 29281


def _mask(space, edges):
    adjacency = np.zeros((space.node_count, space.node_count), dtype=bool)
    for parent, child in edges:
        adjacency[parent, child] = True
    return np.array(space.mask(adjacency))


def _three_nodes(truth, *others):
    """The exact target on three nodes whose local score is 0 at the
    parent sets of ``truth`` and ``others`` and 1 at every other: these
    graphs, and any DAG made of their parent sets, are the minimisers."""
    space = full_space(3)
    masks = np.array([_mask(space, edges) for edges in (truth,) + others])
    table = np.ones((3, 4))
    for codes in parent_codes(space, masks):
        table[np.arange(3), codes] = 0.0
    dataset = SimpleNamespace(space=space, true_mask=masks[0])
    return ExactTarget(dataset, table, 1000.0)


def _run(exact, held, evaluated, counts):
    """A run of one chain that held ``held`` after its steps, from the
    first of them, and evaluated ``evaluated`` in this order: at
    checkpoint i the first ``counts[i]`` of them."""
    space = exact.space
    held = np.array([_mask(space, edges) for edges in held])
    masks = np.array([_mask(space, edges) for edges in evaluated])
    paths = np.concatenate([held[:1], held])[None]
    costs = [
        {
            "evaluated": count,
            "local_fits": 0,
            "instability_fits": 0,
            "seconds": 0.0,
            "computations": 0,
        }
        for count in counts
    ]
    return Run(
        paths=paths,
        path_losses=exact.score(paths[0])[None],
        accepted=np.zeros((1, len(held))),
        crossover=None,
        held=None,
        held_losses=None,
        costs=costs,
        trace=SimpleNamespace(masks=masks, losses=exact.score(masks)),
    )


def _measures(sampler, exact, run, checkpoints, number):
    config = SimpleNamespace(checkpoints=checkpoints, burn_in=0.0, shortlist=5)
    found, minimiser, success, edges = checkpoint_measures(
        sampler, config, exact, exact.own_target(sampler), run, number
    )
    return dict(zip(MEASURES, found, strict=True)), minimiser, success, edges


def test_lowest_loss_reads_the_graphs_evaluated_not_only_those_held():
    """A chain held the empty graph while its proposal evaluated the
    truth, the unique minimiser: the graph of lowest loss among the
    evaluated is the truth, though no other rule can see it; one step
    earlier only the empty graph had been evaluated."""
    exact = _three_nodes(CHAIN)
    assert exact.best.sum() == 1 and exact.best[exact.truth]
    run = _run(exact, [(), ()], [(), CHAIN, ASIDE], counts=(1, 3))
    sampler = SAMPLER["MH uniform"]
    _, minimiser, success, _ = _measures(sampler, exact, run, (1, 2), 0)
    assert minimiser == success == [0.0] * len(RULES)
    measures, minimiser, success, _ = _measures(sampler, exact, run, (1, 2), 1)
    assert minimiser == success == [1.0] + [0.0] * (len(RULES) - 1)
    # The estimate by weights renormalises pi on the three evaluated DAGs.
    rows = experiment_sampling.dag_rows(exact.dags, run.trace.masks)
    weights = np.exp(-exact.losses[rows])
    estimate = weights @ exact.dags[rows] / weights.sum()
    gap = np.abs(estimate - exact.dag_target() @ exact.dags)
    np.testing.assert_allclose(measures["weights_edge_error"], gap.mean())
    np.testing.assert_allclose(measures["weights_edge_error_max"], gap.max())
    assert gap.max() > gap.mean()


def test_lowest_loss_picks_uniformly_among_the_evaluated_ties():
    """The empty graph, 0->1 (the truth) and 1->0 tie at the least loss.
    Among the evaluated graphs the rule cannot choose by the loss, so it
    is the truth with chance 1/k for k tied ones that include it."""
    exact = _three_nodes(FORWARD, BACKWARD)
    assert exact.best.sum() == 3
    sampler = SAMPLER["MH uniform"]
    for evaluated, expected in (
        ([(), FORWARD, ASIDE], 0.5),
        ([FORWARD, ASIDE], 1.0),
        ([BACKWARD, (), ASIDE], 0.0),
    ):
        run = _run(exact, [ASIDE], evaluated, counts=(len(evaluated),))
        _, minimiser, success, _ = _measures(sampler, exact, run, (1,), 0)
        assert minimiser[0] == 1.0
        assert success[0] == expected, evaluated


def test_the_exact_minimiser_picks_the_truth_among_its_ties(monkeypatch):
    exact = _three_nodes(FORWARD, BACKWARD)
    monkeypatch.setattr(experiment_sampling, "_exact", lambda *_: exact)
    monkeypatch.setattr(experiment_sampling, "_sampler_values", lambda *_: {})
    config = SamplingConfig(
        datasets=1, condition=Condition(nodes=3), checkpoints=(4,)
    )
    values = sampling_task(config, (0, 0)).values
    assert values["exact_minimisers"] == 3 and values["exact_among"] == 1
    assert values["exact_pick"] == pytest.approx(1 / 3)
    assert values["exact_unique"] == 0
    unique = _three_nodes(CHAIN)
    monkeypatch.setattr(experiment_sampling, "_exact", lambda *_: unique)
    values = sampling_task(config, (0, 0)).values
    assert values["exact_pick"] == values["exact_unique"] == 1


def test_the_soft_sampler_is_compared_with_pi_on_its_dags():
    """Under a uniform pi the soft sampler kept each of the 25 DAGs once
    and one cycle 25 times. On its DAGs it is pi exactly: total
    variation 0 and edge error 0; against its own target, which has no
    mass on the cycle, all its states count."""
    space = full_space(3)
    dataset = SimpleNamespace(space=space, true_mask=_mask(space, ()))
    exact = ExactTarget(dataset, np.zeros((3, 4)), 1000.0)
    sampler = SAMPLER["MH all graphs, soft acyclicity"]
    dags = [
        tuple(np.array(exact.space.edges)[row].tolist()) for row in exact.dags
    ]
    held = dags + [CYCLE] * 25
    run = _run(exact, held, dags + [CYCLE], counts=(26,))
    measures, minimiser, _, edges = _measures(sampler, exact, run, (50,), 0)
    # Every DAG is a minimiser, the cycle is not: each rule chose a DAG.
    assert minimiser == [1.0] * len(RULES)
    # Each edge is in 8 of the 25 DAGs.
    np.testing.assert_allclose(exact.dag_target() @ exact.dags, 8 / 25)
    np.testing.assert_allclose(edges, 8 / 25)
    assert measures["tv_pi"] == pytest.approx(0.0, abs=1e-12)
    assert measures["edge_error"] == pytest.approx(0.0, abs=1e-12)
    assert measures["edge_error_max"] == pytest.approx(0.0, abs=1e-12)
    assert measures["dag_share"] == 0.5
    # With the cycle the edges on it have frequency 33/50 and the others
    # 8/50, against 8/25 under its own target.
    assert measures["edge_error_own_max"] == pytest.approx(0.34)
    assert measures["edge_error_own"] == pytest.approx(0.25)
    assert measures["tv_own"] == pytest.approx(0.5)


def test_a_sampler_over_dags_must_not_meet_a_cycle():
    exact = _three_nodes(CHAIN)
    sampler = SAMPLER["MH uniform"]
    for held, evaluated in (
        ([(), CYCLE], [(), CYCLE]),
        ([(), ()], [(), CYCLE]),
    ):
        run = _run(exact, held, evaluated, counts=(2,))
        with pytest.raises(ValueError, match="sampled or evaluated a cyclic"):
            _measures(sampler, exact, run, (2,), 0)
