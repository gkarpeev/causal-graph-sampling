"""Options and records of the genetic algorithms; population diversity."""

import numpy as np
import pytest

from dagselect import (
    DagProposal,
    Diversity,
    EdgeSpace,
    all_dags,
    genetic_crossover_search,
    genetic_diffusion_search,
    population_diversity,
    population_mh_search,
    random_dag,
)
from graphmh import mask_index


def full_space(count):
    return EdgeSpace.from_admissible(~np.eye(count, dtype=bool))


def table_loss(graphs, values):
    """Loss defined by a table over the given graphs only."""
    lookup = {tuple(row): value for row, value in zip(graphs.tolist(), values)}
    return lambda mask: lookup[tuple(bool(v) for v in mask)]


def random_table(count, seed):
    space = full_space(count)
    dags = all_dags(space)
    values = np.random.default_rng(seed).normal(size=len(dags))
    return space, dags, values, table_loss(dags, values)


def pairwise_diversity(masks):
    """Distinct rows and the mean Hamming distance over all pairs, by a
    loop over the pairs."""
    masks = np.asarray(masks, dtype=bool)
    distances = [
        np.sum(masks[a] != masks[b])
        for a in range(len(masks))
        for b in range(a + 1, len(masks))
    ]
    distinct = len({tuple(row) for row in masks.tolist()})
    return distinct, float(np.mean(distances)) if distances else 0.0


def test_population_diversity_on_hand_made_populations():
    hand = population_diversity([[1, 0, 0], [1, 0, 0], [0, 1, 1]])
    assert hand == Diversity(distinct=2, mean_distance=2.0)
    assert population_diversity([[1, 0, 1]]) == Diversity(1, 0.0)
    assert population_diversity(np.ones((4, 5))) == Diversity(1, 0.0)
    # Masks that differ past the first byte of their packed form.
    for size in (9, 17):
        masks = np.zeros((3, size), dtype=bool)
        masks[1, -1] = True
        assert population_diversity(masks).distinct == 2
    masks = np.random.default_rng(0).random((7, 20)) < 0.3
    masks[3] = masks[0]
    diversity = population_diversity(masks)
    assert (diversity.distinct, diversity.mean_distance) == pytest.approx(
        pairwise_diversity(masks)
    )
    assert diversity.distinct == 6
    for wrong in (np.zeros((0, 3)), [1, 0, 1]):
        with pytest.raises(ValueError, match="non-empty array of masks"):
            population_diversity(wrong)


def test_population_diversity_of_population_mh_states():
    space, dags, _, loss = random_table(3, seed=1)
    result = population_mh_search(
        space,
        loss,
        DagProposal(space),
        dags[:5],
        300,
        np.random.default_rng(2),
    )
    for step in (0, 150, 300):
        states = result.history.states[step]
        diversity = population_diversity(states)
        assert (diversity.distinct, diversity.mean_distance) == pytest.approx(
            pairwise_diversity(states)
        )


@pytest.mark.parametrize("algorithm", ["crossover", "diffusion"])
def test_history_holds_the_sorted_population_of_every_generation(algorithm):
    space, _, _, loss = random_table(4, seed=3)
    rng = np.random.default_rng(4)
    if algorithm == "crossover":
        result = genetic_crossover_search(space, loss, 8, 1, 15, rng)
    else:
        result = genetic_diffusion_search(
            space, loss, 5, 12, 15, rng, elitist=False
        )
    history = result.history
    assert history.generations == 15
    assert len(history.masks) == len(history.losses) == 16
    assert len(result.generation_best) == 16
    for masks, losses, best in zip(
        history.masks, history.losses, result.generation_best
    ):
        assert masks.shape == (len(losses), space.size)
        assert np.all(space.is_acyclic(masks))
        np.testing.assert_array_equal(
            losses, [loss(mask) for mask in masks.tolist()]
        )
        assert np.all(np.diff(losses) >= 0)
        assert best == losses[0]
        assert population_diversity(masks).distinct == len(masks)
    np.testing.assert_array_equal(history.masks[-1], result.population)
    np.testing.assert_array_equal(history.losses[-1], result.population_losses)


def test_distinct_removes_copies_from_the_starting_population():
    space, dags, _, loss = random_table(3, seed=5)
    twice = np.repeat(dags[:3], 2, axis=0)
    for distinct, size in ((True, 3), (False, 6)):
        first = genetic_crossover_search(
            space,
            loss,
            6,
            1,
            1,
            np.random.default_rng(0),
            starts=twice,
            distinct=distinct,
        )
        second = genetic_diffusion_search(
            space,
            loss,
            6,
            6,
            1,
            np.random.default_rng(0),
            starts=twice,
            distinct=distinct,
        )
        for result in (first, second):
            assert len(result.history.masks[0]) == size


@pytest.mark.parametrize("algorithm", ["crossover", "diffusion"])
def test_without_distinct_copies_fill_the_population(algorithm):
    """From the six worst DAGs on three nodes: distinct survivors keep six
    different graphs in every generation and reach the minimum; with
    copies allowed the population collapses onto one graph (by generation
    7 under crossover, 3 under diffusion) and stops above the minimum."""
    space, dags, values, loss = random_table(3, seed=6)
    starts = dags[np.argsort(values)[-6:]]
    runs = {}
    for distinct in (True, False):
        rng = np.random.default_rng(7)
        if algorithm == "crossover":
            runs[distinct] = genetic_crossover_search(
                space, loss, 6, 0, 40, rng, starts=starts, distinct=distinct
            )
        else:
            runs[distinct] = genetic_diffusion_search(
                space, loss, 6, 6, 40, rng, starts=starts, distinct=distinct
            )
    kept = [population_diversity(masks) for masks in runs[True].history.masks]
    assert all(diversity.distinct == 6 for diversity in kept)
    assert min(diversity.mean_distance for diversity in kept) > 1
    collapsed = population_diversity(runs[False].history.masks[-1])
    assert collapsed == Diversity(1, 0.0)
    assert runs[True].best[1] == values.min() < runs[False].best[1]


def test_without_elitism_the_best_graph_can_be_lost():
    """Two nodes, every entry inverted: 0 -> 1 becomes 1 -> 0 and back,
    and the empty graph becomes a cycle, which is dropped, so that the
    generation keeps the empty graph, with or without elitism; repaired,
    the cycle loses one of its two edges at random."""
    space = full_space(2)
    forward, backward, empty = (True, False), (False, True), (False, False)
    losses = {forward: 0.0, backward: 1.0, empty: 2.0}

    def run(start, elitist, repair=False, seed=0):
        return genetic_diffusion_search(
            space,
            lambda mask: losses[tuple(mask)],
            1,
            1,
            6,
            np.random.default_rng(seed),
            inheritance=0.0,
            complexity=1.0,
            starts=[start],
            elitist=elitist,
            repair=repair,
        )

    np.testing.assert_array_equal(run(forward, True).generation_best, 0.0)
    swinging = run(forward, False)
    np.testing.assert_array_equal(
        swinging.generation_best, [0, 1, 0, 1, 0, 1, 0]
    )
    assert (swinging.cyclic_candidates, swinging.empty_generations) == (0, 0)
    for elitist in (True, False):
        stuck = run(empty, elitist)
        np.testing.assert_array_equal(stuck.generation_best, 2.0)
        np.testing.assert_array_equal(stuck.history.masks, [[[0, 0]]] * 7)
        assert (stuck.cyclic_candidates, stuck.empty_generations) == (6, 6)
    first = [
        run(empty, False, True, seed).history.masks[1][0].tolist()
        for seed in range(40)
    ]
    assert {tuple(mask) for mask in first} == {forward, backward}
    repaired = run(empty, False, repair=True)
    assert (repaired.cyclic_candidates, repaired.empty_generations) == (1, 0)


def test_diffusion_refuses_edge_probabilities_outside_the_unit_interval():
    """Every entry redrawn: probabilities 1 and 0 give 0 -> 1 without
    1 -> 0. A draw u < p made NaN an absent edge and 1.3 a present one."""
    space = full_space(2)

    def run(probabilities):
        return genetic_diffusion_search(
            space,
            lambda mask: float(sum(mask)),
            1,
            1,
            1,
            np.random.default_rng(0),
            inheritance=0.0,
            prior=1.0,
            complexity=0.0,
            edge_probabilities=probabilities,
            starts=[space.empty()],
        )

    np.testing.assert_array_equal(
        run([1.0, 0.0]).trace.masks, [[False, False], [True, False]]
    )
    for probabilities, message in (
        ([np.nan, 0.5], "edge 0 is nan"),
        ([0.5, 1.3], "edge 1 is 1.3"),
        ([-0.1, 0.5], "edge 0 is -0.1"),
        ([0.5, np.inf], "edge 1 is inf"),
    ):
        with pytest.raises(ValueError, match=f"{message}, not one in"):
            run(probabilities)


@pytest.mark.parametrize("algorithm", ["crossover", "diffusion"])
def test_repair_scores_every_child_and_is_reproducible(algorithm):
    """On five nodes many children are cyclic; repaired, every child is
    scored, so a run evaluates more graphs."""
    space = full_space(5)
    generator = np.random.default_rng(8)
    target = np.array(random_dag(space, generator, 0.5))
    jitter = generator.uniform(0, 0.4, size=1 << space.size)

    def loss(mask):
        mask = np.array(mask, dtype=bool)
        return float(np.sum(mask != target)) + jitter[mask_index(mask)]

    def run(repair, seed=9):
        rng = np.random.default_rng(seed)
        if algorithm == "crossover":
            return genetic_crossover_search(
                space, loss, 12, 2, 25, rng, repair=repair
            )
        return genetic_diffusion_search(
            space, loss, 6, 12, 25, rng, complexity=0.2, repair=repair
        )

    dropped, repaired = run(False), run(True)
    assert repaired.cyclic_candidates > 0
    assert repaired.empty_generations == 0
    assert repaired.trace.evaluations > dropped.trace.evaluations
    assert np.all(space.is_acyclic(repaired.trace.masks))
    again = run(True)
    np.testing.assert_array_equal(repaired.trace.masks, again.trace.masks)
    np.testing.assert_array_equal(
        repaired.generation_best, again.generation_best
    )
    assert not np.array_equal(repaired.trace.masks, run(True, 10).trace.masks)
