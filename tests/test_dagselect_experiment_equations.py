"""The experiment on the equations of laboratory 4.

A rebuilt sample must reproduce the stored collection, and its loss must
be J of ``eqgraph`` by each criterion; the adapter must count the fits the
scorer makes and give the informed proposal of laboratory 3; the subset
must be stratified; a run must not depend on the number of workers; a
failed sample must be counted with its cause. The samples below have a
minimiser of J that changes with the stability weight, so a wrong weight
cannot pass unnoticed. The tables must follow the rules of family III for
failed runs and samples without a reference, and compare the stored draws
with the new samplers on states retained alike.
"""

import ast
import re
import types
from collections import Counter
from dataclasses import replace

import numpy as np
import pytest

from dagselect import (
    experiment_equations,
    experiment_equations_criteria,
    experiment_search,
)
from dagselect.experiment import SEARCH, SOURCE_ROOT
from dagselect.experiment_equations import (
    CANDIDATES,
    CHILD_NODES,
    DOUBLED,
    DRAWS_TOLERANCE,
    EXACT_MEASURES,
    KINDS,
    MEASURES,
    METHODS,
    NO_TERM,
    NODES,
    STABILITY,
    STORED_DRAWS,
    TERM_NODES,
    Criterion,
    EquationsConfig,
    budget,
    check_draws_distance,
    check_minimiser,
    checked_exact,
    compared_with_draws,
    draw_subset,
    equations_config,
    exact_target,
    exact_values,
    read_collection,
    rebuild,
    retained,
    retained_values,
    row_names,
    rows_digest,
    run_equations,
    run_search,
    sample_task,
    starting_graphs,
    starts,
    stream,
)
from dagselect.experiment_equations_criteria import (
    CriteriaConfig,
    criteria_config,
    profile,
    run_criteria,
)
from dagselect.experiment_equations_tables import (
    _edge_name,
    _right,
    base_count,
    base_mcnemar_cell,
    base_means,
    base_wins,
    criteria_tables,
    equations_tables,
    fitted_prices,
    priced_alone,
    priced_minimisers,
)
from dagselect.experiment_examples import TraceConfig
from dagselect.experiment_metrics import mcnemar, tied
from dagselect.experiment_proposals import LAB3_FLOOR, make_proposal
from dagselect.experiment_tables import NO_PAIRS, markdown
from dagselect.search import Tracker
from eqgraph.config import DEFAULT_CONFIG as LAB4
from eqgraph.library import EDGES
from eqgraph.targets import exact_losses
from graphmh import all_masks, mask_index

# eq01 (10 edges), eq03 (6), eq09 (4), lab08-wave (4), lab09-heat (3).
REBUILT = (2, 482, 1955, 3452, 3921)
# Small samples for whole runs: eq09, lab06-rlc (5 edges), lab09-heat.
RUN = (1955, 3222, 3921)
OTHER_WEIGHT = {STABILITY.weight: NO_TERM.weight}
OTHER_WEIGHT[NO_TERM.weight] = STABILITY.weight
# Tables of the first criterion, the J of the build.
LABEL = f"Equations, {STABILITY.name}"
RETAINED = (
    f"{LABEL}: the samplers against the {STORED_DRAWS}, states after the "
    "burn-in, every tenth"
)
RULES_TITLE = ": the rule picks a minimiser of J / the truth (shares)"
# lab06-rlc: its truth is the unique minimiser of the J of the build.
UNIQUE = RUN[1]


def _table(tables, title):
    (found,) = [table for table in tables if table.title == title]
    return found


def _row(table, name):
    (found,) = [row for row in table.rows if row[0] == name]
    return found


def _copy(arrays):
    return {name: np.array(value) for name, value in arrays.items()}


def _is_tie(values, reference):
    """|value - reference| within 1e-9 of max(1, |reference|), each."""
    values = np.asarray(values, dtype=float)
    return np.abs(values - reference) <= 1e-9 * max(1.0, abs(reference))


def _rule_flags(states, sample, exact, size):
    """Whether the graph of each rule, found here from ``states`` and the
    losses of the enumeration, is a minimiser of J / the truth: the lowest
    loss among the distinct states (the truth only when no other of them
    ties it), the most frequent state (the earliest of equals), the edges
    in more than half of the states, the lowest loss among the ``size``
    most frequent states."""
    rows = [tuple(state) for state in np.asarray(states, dtype=bool)]
    distinct = list(dict.fromkeys(rows))
    loss = {row: exact.loss_of(np.array(row)) for row in distinct}
    counts = Counter(rows)
    lowest = min(distinct, key=loss.get)
    ties = sum(bool(_is_tie(loss[row], loss[lowest])) for row in distinct)
    frequent = max(distinct, key=counts.get)
    median = tuple(np.asarray(states, dtype=bool).mean(axis=0) > 0.5)
    listed = sorted(distinct, key=counts.get, reverse=True)[:size]
    short = min(listed, key=loss.get)
    least = float(exact.losses.min())
    graphs = [lowest, frequent, median, short]
    minimiser = [
        float(_is_tie(exact.loss_of(np.array(g)), least)) for g in graphs
    ]
    truth = [float(g == tuple(sample.truth)) for g in graphs]
    truth[0] = float(truth[0] == 1 and ties == 1)
    return minimiser, truth


@pytest.fixture(scope="module")
def stored():
    config = equations_config()
    return config, read_collection(config)


@pytest.fixture(scope="module")
def rebuilt(stored):
    _, arrays = stored
    return {row: rebuild(sample_task(arrays, row)) for row in REBUILT}


@pytest.fixture(scope="module")
def runs():
    config = equations_config(rows=RUN)
    return config, run_equations(config, 1), run_equations(config, 2)


@pytest.fixture(scope="module")
def criteria_runs():
    config = criteria_config(bases=1, models=("eq09", "lab09-heat"))
    return config, run_criteria(config, 1), run_criteria(config, 2)


def test_rebuilt_samples_reproduce_the_collection(stored, rebuilt):
    _, arrays = stored
    for row, sample in rebuilt.items():
        task = sample_task(arrays, row)
        np.testing.assert_array_equal(sample.graph(sample.truth), task.truth)
        found = []
        for criterion in (STABILITY, NO_TERM):
            exact = checked_exact(sample, criterion, task)
            found.append(exact.masks[int(np.argmin(exact.losses))])
            # The minimiser of the other weight is a wrong answer here.
            other = task.minimisers[OTHER_WEIGHT[criterion.weight]]
            with pytest.raises(ValueError, match="another minimiser"):
                check_minimiser(sample, exact, other)
        assert not np.array_equal(*found)


def test_each_criterion_is_j_of_eqgraph(rebuilt):
    """The enumeration over the space, in its order, gives the J that
    eqgraph computes over all candidate edges in the order of
    ``all_masks``; the doubled price adds ln(m)/2 per edge."""
    for sample in rebuilt.values():
        masks = np.array(all_masks(sample.space.size))
        for criterion in (STABILITY, NO_TERM):
            exact = exact_target(sample, criterion)
            np.testing.assert_array_equal(
                exact.losses, exact_losses(sample.scorer, criterion.weight)
            )
            np.testing.assert_array_equal(exact.masks, masks)
            assert exact.probabilities.sum() == pytest.approx(1)
            np.testing.assert_allclose(
                exact.marginals, exact.probabilities @ exact.masks
            )
        doubled = exact_target(sample, DOUBLED).losses
        price = [
            sample.scorer.edge_price[EDGES[edge].child]
            for edge in np.flatnonzero(sample.available)
        ]
        expected = exact_losses(sample.scorer, 0.0) + masks @ price
        assert all(tied(a, b) for a, b in zip(doubled, expected))


def test_the_space_joins_terms_to_children(rebuilt):
    for sample in rebuilt.values():
        edges = np.flatnonzero(sample.available)
        assert sample.space.size == len(edges)
        for (term, child), edge in zip(sample.space.edges, edges):
            assert NODES[term] == EDGES[edge].term
            assert NODES[child] == f"{EDGES[edge].child}_t"
            assert term < len(TERM_NODES) <= child < len(NODES)
        assert len(CHILD_NODES) == 2
        masks = np.array(all_masks(sample.space.size))
        assert sample.space.is_acyclic(masks).all()


def test_the_counter_counts_the_fits_the_scorer_makes(stored):
    """On a fresh scorer, the counter agrees with the scorer's caches; a
    second counter on the same scorer counts its own work from zero."""
    _, arrays = stored
    sample = rebuild(sample_task(arrays, 2))
    counted = sample.counted()
    rng = np.random.default_rng(0)
    masks = rng.random((12, sample.space.size)) < 0.5
    for mask in masks[:6]:
        counted.loss(NO_TERM)(mask)
    assert counted.instabilities == 0
    assert counted.fits == len(sample.scorer._fits)
    for mask in masks[6:]:
        counted.loss(STABILITY)(mask)
    counted.instability(masks[0])
    assert counted.fits == len(sample.scorer._fits)
    assert counted.instabilities == len(sample.scorer._instability)
    again = sample.counted()
    again.loss(STABILITY)(masks[0])
    assert again.fits == 2 and again.instabilities <= 2


def test_informed_proposal_is_that_of_laboratory_3(rebuilt):
    """Deleting a present edge has the weight of the laboratory 3 flip,
    floor + u_e, adding an edge weight 1."""
    assert LAB3_FLOOR == LAB4.proposal_floor
    sample = rebuilt[2]
    counted = sample.counted()
    proposal = make_proposal(
        "lab 3 informed",
        sample.space,
        counted,
        Tracker(counted.loss(STABILITY)),
        1.0,
    )
    rng = np.random.default_rng(1)
    for mask in rng.random((5, sample.space.size)) < 0.5:
        weights = proposal.weights(tuple(mask.tolist()))
        lab3 = sample.scorer.informed_weights(sample.graph(mask))
        lab3 = lab3[sample.available]
        np.testing.assert_allclose(weights.deletion[mask], lab3[mask])
        np.testing.assert_array_equal(weights.addition, 1.0)
        # Every move is an addition or a deletion: no edge is reversible.
        assert len(proposal.distribution(tuple(mask.tolist()))) == len(mask)


def test_the_subset_is_stratified_by_model_and_level(stored):
    config, arrays = stored
    rows = draw_subset(arrays, config)
    assert len(rows) == len(set(rows)) == 640
    assert np.all(np.diff(rows) > 0) and arrays["has_truth"][rows].all()
    models = sorted(set(arrays["model"][arrays["has_truth"]].tolist()))
    assert len(models) == 20
    assert set(arrays["kind"][rows].tolist()) == {"synthetic", "lab"}
    for model in models:
        mine = rows[arrays["model"][rows] == model]
        for level in range(4):
            assert np.sum(arrays["level"][mine] == level) == 8, (model, level)
        bases = len(set(arrays["base"][arrays["model"] == model].tolist()))
        # A base sample enters at two levels only when the model lacks
        # base samples for 32 distinct ones.
        drawn = len(set(arrays["base"][mine].tolist()))
        assert drawn == min(32, bases), model
    np.testing.assert_array_equal(rows, draw_subset(arrays, config))
    other = draw_subset(arrays, replace(config, seed=config.seed + 1))
    assert not np.array_equal(rows, other)


def _assert_same(first, second):
    assert first.keys() == second.keys()
    for name in first:
        np.testing.assert_array_equal(first[name], second[name], err_msg=name)


def test_a_run_does_not_depend_on_the_workers(runs):
    """No time is kept, so every stored array agrees."""
    _, (arrays, record), (pooled, pooled_record) = runs
    assert record == pooled_record and record["failures"] == []
    assert "seconds" not in MEASURES
    _assert_same(arrays, pooled)


def test_cost_and_diversity_say_how_many_samples_a_mean_holds(runs):
    """Budgets 4, 8 and 2: GA diffusion, five members, runs on the second
    sample alone, so its means hold one sample and say so; MH uniform runs
    on all three. No column keeps time."""
    config, (arrays, record), _ = runs
    names = row_names(config)
    diffusion = names.index("GA diffusion, no effect tests")
    uniform = names.index("MH uniform")
    assert arrays["budget"].tolist() == [4, 8, 2]
    ran = ~arrays["skipped"][:, 0, diffusion]
    assert ran.tolist() == [False, True, False]
    tables = equations_tables(arrays, record, config)
    cost = _table(tables, f"{LABEL}: cost")
    assert not any("second" in column for column in cost.columns)
    measures = arrays["measures"][:, 0]
    fits = cost.columns.index("child fits, whole run")
    column = MEASURES.index("fits")
    assert (
        _row(cost, "GA diffusion, no effect tests")[fits]
        == f"{measures[1, diffusion, column]:.0f} [1]"
    )
    assert (
        _row(cost, "MH uniform")[fits]
        == f"{measures[:, uniform, column].mean():.0f}"
    )
    assert set(_row(cost, "population MH")[1:]) == {"n/a"}
    diversity = _table(tables, f"{LABEL}: diversity at the end of the run")
    distinct = measures[1, diffusion, MEASURES.index("distinct")]
    distance = measures[1, diffusion, MEASURES.index("distance")]
    one = f"{distinct:.1f} / {distance:.2f} [1]"
    # Columns: synthetic (sample 1), lab (samples 2 and 3), all.
    assert _row(diversity, "GA diffusion, no effect tests")[1:] == [
        "n/a",
        one,
        one,
    ]
    assert "[" not in _row(diversity, "MH uniform")[-1]


def test_retained_states_are_those_the_build_kept():
    """eqgraph keeps, of each chain of LAB4.steps steps from its start,
    states[burn_in + 1 :: thin]; the path of a new chain leaves out its
    start, and a shorter path loses the same share to the burn-in."""
    chains = [
        np.arange(LAB4.steps + 1)[:, None] + 10_000 * chain
        for chain in range(3)
    ]
    stored = np.concatenate(
        [states[LAB4.burn_in + 1 :: LAB4.thin] for states in chains]
    )
    found = retained([states[1:] for states in chains])
    np.testing.assert_array_equal(found, stored)
    assert len(found) == 3 * 90
    short = np.arange(500)[:, None]
    np.testing.assert_array_equal(retained([None, short]), short[50::10])


def test_a_new_chain_is_retained_as_the_stored_draws(runs, stored):
    """MH uniform on lab06-rlc run again with its stream: the states
    retained are a tenth of each path dropped, then every tenth state (on
    this path the burn-in changes the edge frequencies), and the other
    tables keep all but the first quarter of each path. The stored draws
    are three chains of 90 such states, and they hold no measure of the
    other tables."""
    config, (arrays, _), _ = runs
    _, collection = stored
    names = row_names(config)
    uniform, draws = names.index("MH uniform"), names.index(STORED_DRAWS)
    assert LAB4.steps == 10 * LAB4.burn_in and LAB4.thin == 10
    for row in RUN:
        assert len(sample_task(collection, row).draws) == 3 * 90
    assert arrays["retained_kept"][:, 0, draws].tolist() == [270.0] * 3
    assert np.isnan(arrays["measures"][:, 0, draws]).all()
    assert np.isnan(arrays["rule_truth"][:, 0, draws]).all()
    # Only the J of the build was sampled by the stored chains.
    assert np.isnan(arrays["retained_kept"][:, 1:]).all()
    task = sample_task(collection, RUN[1])
    sample = rebuild(task)
    search = run_search(
        config.methods[uniform],
        sample,
        STABILITY,
        config,
        starts(config, sample.space, task),
        stream(config, task, SEARCH),
    )
    paths = [p for p in search.runner.chain_samples(0.0) if p is not None]
    lengths = [len(path) for path in paths]
    assert sum(lengths) > 0
    expected = sum(len(range(n // 10, n, 10)) for n in lengths)
    assert arrays["retained_kept"][1, 0, uniform] == expected
    frequencies = np.concatenate([p[len(p) // 10 :: 10] for p in paths])
    frequencies = frequencies.mean(axis=0)
    with_burn_in = np.concatenate([p[::10] for p in paths]).mean(axis=0)
    assert not np.array_equal(frequencies, with_burn_in)
    np.testing.assert_array_equal(
        arrays["retained_edges"][1, 0, uniform][arrays["available"][1]],
        frequencies,
    )
    kept = sum(n - int(n * config.burn_in) for n in lengths)
    assert arrays["measures"][1, 0, uniform, MEASURES.index("kept")] == kept
    states = np.concatenate([p[len(p) // 10 :: 10] for p in paths])
    exact = checked_exact(sample, STABILITY, task)
    minimiser, truth = _rule_flags(states, sample, exact, config.shortlist)
    assert arrays["retained_minimiser"][1, 0, uniform].tolist() == minimiser
    assert arrays["retained_truth"][1, 0, uniform].tolist() == truth


def test_every_rule_reads_the_retained_states_alone(stored):
    """lab06-rlc, whose truth is the unique minimiser of J, with retained
    states that begin with the empty graph and hold the truth once and the
    full graph three times. The graph of each rule, found here from the
    states and the losses of the enumeration: the lowest loss and the
    shortlist pick the truth, the most frequent state and the median
    graph the full one. The rule "lowest loss" reads all the states, not
    the first alone, which is the empty graph."""
    config, collection = stored
    task = sample_task(collection, UNIQUE)
    sample = rebuild(task)
    exact = checked_exact(sample, STABILITY, task)
    empty = np.zeros(sample.space.size, dtype=bool)
    full = ~empty
    truth = np.array(sample.truth)
    assert exact.best[exact.truth] and exact.best.sum() == 1
    states = np.array([empty, full, truth, full, full])
    found = retained_values(states, sample, exact, config)
    minimiser, right = _rule_flags(states, sample, exact, config.shortlist)
    assert right == [1.0, 0.0, 0.0, 1.0] and minimiser == right
    assert found["retained_minimiser"] == minimiser
    assert found["retained_truth"] == right
    # The empty graph alone would give the rule "lowest loss" neither.
    assert not exact.best[exact.rows(empty)[0]]
    assert found["retained_kept"] == len(states)


def test_the_rule_lowest_loss_is_no_truth_where_another_state_ties_it(
    stored,
):
    """lab06-rlc, states [truth, a neighbour, truth]: the rule 'lowest
    loss' picks the truth, alone at the lowest J. With the J of the
    neighbour made to tie that of the truth (1e-12 apart), the rule picks
    a minimiser of J but no longer the truth, on retained states and on
    the states a chain holds alike, and two states are counted."""
    config, collection = stored
    task = sample_task(collection, UNIQUE)
    sample = rebuild(task)
    exact = checked_exact(sample, STABILITY, task)
    truth = np.array(sample.truth)
    neighbour = truth.copy()
    neighbour[0] = not neighbour[0]
    states = np.array([truth, neighbour, truth])
    found = retained_values(states, sample, exact, config)
    assert found["retained_truth"][0] == 1.0
    assert found["retained_lowest_ties"] == 1.0
    losses = np.array(exact.losses)
    losses[exact.rows(neighbour)[0]] = losses[exact.truth] + 1e-12
    tie = replace(exact, losses=losses)
    found = retained_values(states, sample, tie, config)
    assert found["retained_truth"][0] == 0.0
    assert found["retained_minimiser"][0] == 1.0
    assert found["retained_lowest_ties"] == 2.0
    held = experiment_equations.sample_values(
        states[2:], states, sample, tie, config
    )
    assert held["rule_truth"][0] == 0.0 and held["lowest_ties"] == 2.0
    # The other rules read the kept states, here the truth alone.
    assert held["rule_truth"][1:] == [1.0, 1.0, 1.0]


def test_a_final_choice_tied_with_another_graph_is_no_success(
    stored, monkeypatch
):
    """MH uniform on eq03 chooses the truth, alone at the lowest J of the
    sixteen graphs it evaluated within the budget. A graph it evaluated
    later made to tie that J (in the trace and in the enumeration alike)
    leaves the choice where it was, first by the order of evaluation, and
    the choice is no longer a success."""
    config, collection = stored
    task = sample_task(collection, REBUILT[1])
    sample = rebuild(task)
    exact = checked_exact(sample, STABILITY, task)
    method = config.methods[row_names(config).index("MH uniform")]
    starting = starts(config, sample.space, task)
    exact_at, ties_at = MEASURES.index("exact"), MEASURES.index("chosen_ties")
    values = experiment_equations.method_values
    found = values(method, sample, STABILITY, exact, config, starting, task)
    assert found["measures"][exact_at] == 1.0
    assert found["measures"][ties_at] == 1.0
    search = run_search(
        method,
        sample,
        STABILITY,
        config,
        starting,
        stream(config, task, SEARCH),
    )
    limit = budget(sample.space.size, config)
    seen = search.trace.losses[:limit]
    choice = int(np.argmin(seen))
    assert np.array_equal(search.trace.masks[choice], sample.truth)
    later = choice + 1
    assert later < min(limit, len(seen))
    losses = np.array(search.trace.losses)
    losses[later] = seen[choice]
    tied_search = replace(search, trace=replace(search.trace, losses=losses))
    enumerated = np.array(exact.losses)
    enumerated[exact.rows(search.trace.masks[later])[0]] = seen[choice]
    monkeypatch.setattr(
        experiment_equations, "run_search", lambda *args: tied_search
    )
    tie = replace(exact, losses=enumerated)
    found = values(method, sample, STABILITY, tie, config, starting, task)
    assert found["measures"][ties_at] == 2.0
    assert found["measures"][exact_at] == 0.0
    # The distances are those of the first of two equal numbers, the truth.
    assert found["measures"][MEASURES.index("hamming")] == 0.0


def test_a_final_choice_is_tied_up_to_rounding_and_no_further(
    stored, monkeypatch
):
    """MH uniform on eq03 as above, the truth alone at the lowest J of the
    graphs it evaluated within the budget. The graph it evaluated next is
    brought just above that J, in the trace and in the enumeration alike.
    At 1e-12 of J above it, a difference of rounding, the two graphs tie
    as equal ones do: the choice stays the truth but is no success, and
    both graphs are counted. At 1.1e-9 of J above it, just beyond the
    tolerance of a tie (1e-9 of J), the graph is merely the next best,
    and the choice is a success counted alone."""
    config, collection = stored
    task = sample_task(collection, REBUILT[1])
    sample = rebuild(task)
    exact = checked_exact(sample, STABILITY, task)
    method = config.methods[row_names(config).index("MH uniform")]
    starting = starts(config, sample.space, task)
    search = run_search(
        method,
        sample,
        STABILITY,
        config,
        starting,
        stream(config, task, SEARCH),
    )
    seen = search.trace.losses[: budget(sample.space.size, config)]
    choice = int(np.argmin(seen))
    assert np.array_equal(search.trace.masks[choice], sample.truth)
    least = float(seen[choice])
    # The tolerance is 1e-9 of J only where J exceeds 1.
    assert least > 1
    later = choice + 1
    assert later < len(seen)
    row = exact.rows(search.trace.masks[later])[0]

    def measures(loss):
        """Success, count of ties and distance of the final choice, with
        the later graph at J ``loss``."""
        losses = np.array(search.trace.losses)
        losses[later] = loss
        moved = replace(search, trace=replace(search.trace, losses=losses))
        enumerated = np.array(exact.losses)
        enumerated[row] = loss
        monkeypatch.setattr(
            experiment_equations, "run_search", lambda *args: moved
        )
        found = experiment_equations.method_values(
            method,
            sample,
            STABILITY,
            replace(exact, losses=enumerated),
            config,
            starting,
            task,
        )["measures"]
        names = ("exact", "chosen_ties", "hamming")
        return {name: found[MEASURES.index(name)] for name in names}

    within, beyond = least * (1 + 1e-12), least * (1 + 1.1e-9)
    # Neither equals the J of the truth: only the tolerance can tie them.
    assert least < within < beyond
    tie, apart = measures(within), measures(beyond)
    assert tie["chosen_ties"] == 2.0 and tie["exact"] == 0.0
    assert apart["chosen_ties"] == 1.0 and apart["exact"] == 1.0
    # The choice is the truth either way: only the count of ties differs.
    assert tie["hamming"] == apart["hamming"] == 0.0


def test_of_two_graphs_tied_up_to_rounding_the_choice_is_the_smaller_j(
    stored, monkeypatch
):
    """The final choice is the graph of the lowest computed J, not the
    first evaluated of tied graphs: MH uniform on eq03, its trace reordered
    so that the truth comes first at J = 1.0000000002 and another graph
    second at J = 1.0, every other graph far above, in the trace and in
    the enumeration alike. The two tie (2e-10 apart, within 1e-9 of J), so
    two graphs are counted and the choice is no success; the choice is
    the second graph, and its distance to the truth is the one stored."""
    config, collection = stored
    task = sample_task(collection, REBUILT[1])
    sample = rebuild(task)
    exact = checked_exact(sample, STABILITY, task)
    method = config.methods[row_names(config).index("MH uniform")]
    starting = starts(config, sample.space, task)
    search = run_search(
        method,
        sample,
        STABILITY,
        config,
        starting,
        stream(config, task, SEARCH),
    )
    limit = budget(sample.space.size, config)
    masks = np.array(search.trace.masks)
    truth = np.array(sample.truth)
    (where,) = np.flatnonzero((masks[:limit] == truth).all(axis=1))
    masks[[0, where]] = masks[[where, 0]]
    other = masks[1]
    distance = int(np.sum(other != truth))
    assert distance > 0
    enumerated = np.full(len(exact.losses), 50.0)
    enumerated[exact.truth] = 1.0000000002
    enumerated[exact.rows(other)[0]] = 1.0
    reordered = replace(
        search,
        trace=replace(
            search.trace, masks=masks, losses=enumerated[exact.rows(masks)]
        ),
    )
    monkeypatch.setattr(
        experiment_equations, "run_search", lambda *args: reordered
    )
    found = experiment_equations.method_values(
        method,
        sample,
        STABILITY,
        replace(exact, losses=enumerated),
        config,
        starting,
        task,
    )["measures"]
    assert found[MEASURES.index("chosen_ties")] == 2.0
    assert found[MEASURES.index("exact")] == 0.0
    assert found[MEASURES.index("hamming")] == distance


def test_the_notes_count_the_runs_that_ended_in_a_tie(runs):
    """One run of MH uniform made to end with two graphs at its lowest J,
    one with three states at the lowest J of its path, and one retained
    set of the stored draws with two: each note counts its runs."""
    config, (arrays, record), _ = runs
    names = row_names(config)
    uniform, draws = names.index("MH uniform"), names.index(STORED_DRAWS)
    found = _copy(arrays)
    tables = equations_tables(found, record, config)
    choice = _table(tables, f"{LABEL}: the final choice is the truth (share)")
    assert choice.notes[0].endswith(
        "Runs with more than one graph at the lowest J: none."
    )
    # The choice as ``selection.lowest_loss`` makes it.
    assert (
        "of equal numbers the first evaluated, of two J tied only up to "
        "rounding (within 1e-9 times the larger of 1 and |J|) the smaller "
        "number, whichever came first"
    ) in choice.notes[0]
    found["measures"][1, 0, uniform, MEASURES.index("chosen_ties")] = 2.0
    found["lowest_ties"][2, 0, uniform] = 3.0
    found["retained_lowest_ties"][0, 0, draws] = 2.0
    tables = equations_tables(found, record, config)
    choice = _table(tables, f"{LABEL}: the final choice is the truth (share)")
    assert choice.notes[0].endswith(
        "Runs with more than one graph at the lowest J: MH uniform 1 of 3."
    )
    rules = _table(tables, LABEL + RULES_TITLE)
    assert (
        "The rule 'lowest loss' picks the truth only when no other state it "
        "reads ties its J. Runs with more than one state at the lowest J: "
        "MH uniform 1 of 3."
    ) in rules.notes
    retained = _table(tables, RETAINED + RULES_TITLE)
    assert any(
        note.endswith(f"at the lowest J: {STORED_DRAWS} 1 of 3.")
        for note in retained.notes
    )
    # The paired tables count the runs of both sides on the samples paired
    # in each row alone: GA diffusion ran on lab06-rlc only, and population
    # MH and GA crossover nowhere, so they have no pair there.
    choice_rule = choice.notes[0][: choice.notes[0].index(" Runs with")]
    lowest_rule = rules.notes[2][: rules.notes[2].index(" Runs with")]
    chosen = " Runs with more than one graph at the lowest J, on the samples "
    states = " Runs with more than one state at the lowest J, on the samples "

    def paired(tables):
        against = _table(
            tables,
            f"{LABEL}: McNemar against MH uniform on 'the chosen graph is "
            "the truth'",
        )
        exact = _table(
            tables,
            f"{LABEL}: McNemar against the exact minimiser on 'the chosen "
            "graph is the truth'",
        )
        retained = _table(
            tables, f"{RETAINED}: McNemar on 'the chosen graph is the truth'"
        )
        return (
            against.notes,
            exact.notes,
            _table(tables, PAIRS).notes,
            (retained.notes),
        )

    against, exact, pairs, retained = paired(tables)
    assert (
        f"{choice_rule}{chosen}paired in each row (the row / MH uniform): "
        "MH lab 3 informed 0 of 3 / 1 of 3, MH T=0.3 0 of 3 / 1 of 3, "
        "GA diffusion, no effect tests 0 of 1 / 1 of 1, greedy, restarts "
        "0 of 3 / 1 of 3."
    ) in against
    assert (
        f"{lowest_rule}{states}paired in each row (the row / MH uniform): "
        "MH lab 3 informed 0 of 3 / 1 of 3, MH T=0.3 0 of 3 / 1 of 3."
    ) in against
    assert (
        f"{choice_rule}{chosen}paired in each row (the row): MH uniform "
        "1 of 3."
    ) in exact
    assert (
        f"{choice_rule}{chosen}paired in each row (with the {STABILITY.name} "
        f"/ with the {NO_TERM.name}): MH uniform 1 of 3 / 0 of 3."
    ) in pairs
    assert (
        f"{lowest_rule}{states}paired in each row (the sampler / the "
        f"{STORED_DRAWS}): MH uniform 0 of 3 / 1 of 3, MH lab 3 informed "
        "0 of 3 / 1 of 3."
    ) in retained
    # A second tie of MH uniform, on eq09, where GA diffusion did not run:
    # outside its pairs, so its row keeps one; and eq09 left without a
    # reference under the second criterion, outside the pairs of the
    # paired table, which keeps the tie of lab06-rlc alone.
    found["measures"][0, 0, uniform, MEASURES.index("chosen_ties")] = 2.0
    found["exact"][0, 1] = np.nan
    found["failed"][0, 1] = True
    against, _, pairs, _ = paired(equations_tables(found, record, config))
    assert (
        f"{choice_rule}{chosen}paired in each row (the row / MH uniform): "
        "MH lab 3 informed 0 of 3 / 2 of 3, MH T=0.3 0 of 3 / 2 of 3, "
        "GA diffusion, no effect tests 0 of 1 / 1 of 1, greedy, restarts "
        "0 of 3 / 2 of 3."
    ) in against
    assert (
        f"{choice_rule}{chosen}paired in each row (with the {STABILITY.name} "
        f"/ with the {NO_TERM.name}): MH uniform 1 of 2 / 0 of 2."
    ) in pairs
    # A run that finished must have its count.
    found["measures"][0, 0, uniform, MEASURES.index("chosen_ties")] = np.nan
    with pytest.raises(ValueError, match="A value of a variant that ran"):
        equations_tables(found, record, config)


def test_a_stored_run_keeps_the_proposals_and_evaluations_of_its_search(
    runs, stored
):
    """MH uniform on lab06-rlc run again with its stream: the stored
    proposals and evaluations are those of the search, which differ
    here, so that neither can stand for the other."""
    config, (arrays, _), _ = runs
    _, collection = stored
    uniform = row_names(config).index("MH uniform")
    task = sample_task(collection, UNIQUE)
    sample = rebuild(task)
    search = run_search(
        config.methods[uniform],
        sample,
        STABILITY,
        config,
        starts(config, sample.space, task),
        stream(config, task, SEARCH),
    )
    measures = arrays["measures"][1, 0, uniform]
    assert measures[MEASURES.index("proposals")] == search.proposals
    assert measures[MEASURES.index("evaluations")] == search.trace.evaluations
    assert search.proposals != search.trace.evaluations


def test_the_retained_distance_table_gives_the_states_kept(runs):
    """The stored draws: three chains of 90 retained states on every
    sample, their mean total variation and that count in brackets."""
    config, (arrays, record), _ = runs
    draws = row_names(config).index(STORED_DRAWS)
    table = _table(
        equations_tables(arrays, record, config),
        f"{RETAINED}: total variation to π and calibration",
    )
    distance = arrays["retained_total_variation"][:, 0, draws]
    kept = arrays["retained_kept"][:, 0, draws]
    assert kept.tolist() == [270.0] * 3
    lab = arrays["kind"] == "lab"
    assert _row(table, STORED_DRAWS)[1:4] == [
        f"{distance[~lab].mean():.3f} (270)",
        f"{distance[lab].mean():.3f} (270)",
        f"{distance.mean():.3f} (270)",
    ]


def test_the_stored_draws_meet_the_samplers_on_retained_states_alone(runs):
    """MH uniform made to pick the truth by every rule on its retained
    states and by none on all its states: the general table reads all
    the states after the start, the comparison the retained states; the
    stored draws are a row of the comparison alone, under the J of the
    build alone."""
    config, (arrays, record), _ = runs
    names = row_names(config)
    uniform, draws = names.index("MH uniform"), names.index(STORED_DRAWS)
    found = _copy(arrays)
    found["rule_truth"][:, 0, uniform] = 0.0
    found["retained_truth"][:, 0, uniform] = 1.0
    tables = equations_tables(found, record, config)
    rules = ": the rule picks a minimiser of J / the truth (shares)"
    whole = _table(tables, LABEL + rules)
    kept = _table(tables, RETAINED + rules)
    for kind in KINDS:
        cells = _row(whole, f"MH uniform, {kind}")[1:]
        assert [cell.split(" / ")[1] for cell in cells] == ["0.000"] * 4
        cells = _row(kept, f"MH uniform, {kind}")[1:]
        assert [cell.split(" / ")[1] for cell in cells] == ["1.000"] * 4
    lab = np.flatnonzero(arrays["kind"] == "lab")
    shares = [
        f"{arrays['retained_minimiser'][lab, 0, draws, rule].mean():.3f} / "
        f"{arrays['retained_truth'][lab, 0, draws, rule].mean():.3f}"
        for rule in range(4)
    ]
    assert _row(kept, f"{STORED_DRAWS}, lab")[1:] == shares
    # McNemar, rule "lowest loss": MH uniform right on every base sample.
    mcnemar_table = _table(
        tables, f"{RETAINED}: McNemar on 'the chosen graph is the truth'"
    )
    wrong = int(np.sum(arrays["retained_truth"][:, 0, draws, 0] != 1))
    p = min(1.0, 2 * 0.5**wrong)
    assert _row(mcnemar_table, "MH uniform")[1] == f"{wrong}:0 p={p:.2g}"
    for table in tables:
        if any(str(row[0]).startswith(STORED_DRAWS) for row in table.rows):
            assert table.title.startswith(RETAINED), table.title
    titles = [table.title for table in tables if "every tenth" in table.title]
    assert len(titles) == 3
    assert all(title.startswith(RETAINED) for title in titles)


def test_the_stored_draws_meet_the_samplers_of_their_distribution_alone(
    runs,
):
    """The stored chains sampled exp(-J); MH T=0.3 samples exp(-J/0.3),
    so it has no retained values and no row in the comparison, even when
    its arrays are made to hold some. Population MH, refused on these
    small samples, would be a row."""
    config, (arrays, record), _ = runs
    by_name = {method.name: method for method in config.methods}
    assert [
        name for name, method in by_name.items() if compared_with_draws(method)
    ] == ["MH uniform", "MH lab 3 informed", "population MH"]
    cold = row_names(config).index("MH T=0.3")
    assert by_name["MH T=0.3"].temperature == 0.3
    assert np.isnan(arrays["retained_kept"][:, :, cold]).all()
    assert np.isfinite(arrays["measures"][:, 0, cold]).any()
    found = _copy(arrays)
    for name in ("retained_minimiser", "retained_truth", "retained_kept"):
        found[name][:, 0, cold] = 1.0
    found["retained_total_variation"][:, 0, cold] = 0.5
    found["retained_edges"][:, 0, cold] = np.where(
        arrays["available"], 0.5, np.nan
    )
    tables = equations_tables(found, record, config)
    compared = {"MH uniform", "MH lab 3 informed", STORED_DRAWS}
    for table in tables:
        if table.title.startswith(RETAINED):
            # Rows are "row" or "row, kind of sample"; McNemar's rows are
            # the samplers, the stored draws being what they meet.
            rows = {row[0].split(", ")[0] for row in table.rows}
            assert {"MH uniform", "MH lab 3 informed"} <= rows <= compared
            (note,) = [n for n in table.notes if "temperature" in n]
            assert "temperature T samples exp(−J/T) and is left out" in note
            assert (
                "population MH retains the state of each member at every "
                "step of the population" in note
            )
            assert (
                "judge the new chains on all their states after the start "
                "(lowest loss)" in note
            )


def test_two_rows_of_one_name_are_refused_when_the_configuration_is_made():
    """A name identifies the column of a row in every table."""
    cold = replace(METHODS[3], name=STORED_DRAWS)
    with pytest.raises(ValueError, match="Two rows have the same name"):
        EquationsConfig(methods=METHODS[:3] + (cold,))
    with pytest.raises(ValueError, match="Two rows have the same name"):
        EquationsConfig(methods=METHODS[:2] + METHODS[1:2])
    assert row_names(EquationsConfig())[-1] == STORED_DRAWS


def test_a_run_stays_within_the_budget_and_finds_the_minimisers(runs, stored):
    config, (arrays, _), _ = runs
    _, collection = stored
    np.testing.assert_array_equal(arrays["row"], RUN)
    edges = arrays["available"].sum(axis=1)
    np.testing.assert_array_equal(arrays["edges"], edges)
    np.testing.assert_array_equal(
        arrays["budget"], [budget(count, config) for count in edges]
    )
    np.testing.assert_array_equal(
        arrays["exact_minimiser"][:, 0], collection["minimiser"][list(RUN)]
    )
    np.testing.assert_array_equal(
        arrays["exact_minimiser"][:, 1],
        collection["minimiser_without_stability"][list(RUN)],
    )
    # A method runs unless its starting graphs leave nothing of B; the
    # stored draws sampled the J of the build only.
    expected = np.zeros_like(arrays["skipped"])
    for column, method in enumerate(METHODS):
        refused = starting_graphs(method) >= arrays["budget"]
        expected[:, :, column] = refused[:, None]
    expected[:, 1:, row_names(config).index(STORED_DRAWS)] = True
    np.testing.assert_array_equal(arrays["skipped"], expected)
    assert expected[:, :, : len(METHODS)].any()
    ran = ~arrays["skipped"][:, :, : len(METHODS)]
    searched = arrays["measures"][:, :, : len(METHODS)]
    limit = np.broadcast_to(arrays["budget"][:, None, None], ran.shape)[ran]
    evaluations = searched[..., MEASURES.index("evaluations")][ran]
    capped = searched[..., MEASURES.index("capped")][ran] == 1
    hits = searched[..., MEASURES.index("hit_evaluations")][ran]
    # max_evaluations stops every method at B unless the cap came first.
    assert np.all((evaluations == limit) | capped)
    assert np.all(evaluations <= limit) and np.all(hits <= limit + 1)
    # A final choice can be the truth only if it is a minimiser of J or
    # the truth is not one.
    exact = searched[..., MEASURES.index("exact")][ran] == 1
    unique = arrays["exact"][..., EXACT_MEASURES.index("unique")] == 1
    unique = np.broadcast_to(unique[..., None], searched.shape[:3])[ran]
    assert np.all(~exact | (hits <= limit) | ~unique)


def test_a_failed_sample_is_counted_with_its_cause(monkeypatch):
    real = experiment_equations.make_samples

    def broken(key, config):
        if key[0] == "lab":
            raise RuntimeError("no such data")
        return real(key, config)

    monkeypatch.setattr(experiment_equations, "make_samples", broken)
    config = equations_config(rows=RUN)
    arrays, record = run_equations(config, 1)
    lab = arrays["kind"] == "lab"
    assert arrays["sample_failed"][lab].all()
    assert arrays["failed"][lab].all() and not arrays["failed"][~lab].any()
    causes = [(item["variant"], item["cause"]) for item in record["failures"]]
    assert len(causes) == lab.sum()
    assert all(
        variant == "sample" and cause.startswith("RuntimeError: no such data")
        for variant, cause in causes
    )
    tables = equations_tables(arrays, record, config)
    failures = next(t for t in tables if t.title.startswith("Equations: f"))
    assert failures.rows == [["sample", causes[0][1], int(lab.sum())]]
    # A sample without a reference is out of every row and counted in the
    # note: the cells hold the synthetic sample alone, unmarked.
    hit = _table(
        tables,
        f"{LABEL}: a minimiser of J is evaluated within the budget (share)",
    )
    assert hit.notes[-1].endswith(
        "left out of every row: lab 2 of 2, all 2 of 3."
    )
    found = arrays["measures"][0, 0, 0, MEASURES.index("hit_evaluations")]
    within = f"{float(found <= arrays['budget'][0]):.3f}"
    assert _row(hit, "MH uniform")[1:] == [within, "n/a", within]


def test_the_stored_draws_fail_where_the_collection_gives_another_distance(
    stored, monkeypatch
):
    """The total variation of the stored draws to pi of the rebuilt J is
    the one the collection stores, within ``DRAWS_TOLERANCE`` on lab06-rlc:
    its last digits follow the linear algebra of the machine. Moved by
    2e-6 there, the stored row fails on that sample alone, with a cause
    that says why; moved by 5e-7, it stands; a stored distance that is
    not finite fails as such."""
    config, collection = stored
    task = sample_task(collection, UNIQUE)
    sample = rebuild(task)
    exact = checked_exact(sample, STABILITY, task)
    stored_values = experiment_equations.stored_values
    found = stored_values(task, sample, exact, config)
    distance = found["retained_total_variation"]
    assert abs(distance - task.total_variation) <= DRAWS_TOLERANCE
    near = replace(task, total_variation=distance + 5e-7)
    again = stored_values(near, sample, exact, config)
    assert again["retained_kept"] == found["retained_kept"] == 270
    far = replace(task, total_variation=distance + 2e-6)
    with pytest.raises(ValueError, match="sampled another distribution"):
        stored_values(far, sample, exact, config)
    for value in (np.nan, np.inf, -np.inf):
        broken = replace(task, total_variation=value)
        with pytest.raises(ValueError, match="is not finite"):
            stored_values(broken, sample, exact, config)
    real = experiment_equations.read_collection

    def doctored(config):
        arrays = dict(real(config))
        arrays["total_variation"] = np.array(arrays["total_variation"])
        arrays["total_variation"][UNIQUE] += 1e-5
        return arrays

    monkeypatch.setattr(experiment_equations, "read_collection", doctored)
    run = equations_config(rows=RUN)
    arrays, record = run_equations(run, 1)
    draws = row_names(run).index(STORED_DRAWS)
    assert arrays["failed"][:, 0, draws].tolist() == [False, True, False]
    assert not arrays["failed"][:, 0, :draws].any()
    [failure] = [
        item
        for item in record["failures"]
        if item["variant"].startswith(STORED_DRAWS)
    ]
    assert failure["variant"] == f"{STORED_DRAWS}, {STABILITY.name}"
    cause = failure["cause"]
    assert "the stored chains sampled another distribution" in cause


def test_the_distance_of_the_stored_draws_allows_a_rounding_of_j_alone():
    """The pair below differs by 1.1e-8, as two machines that round J
    differently in its last digits give it: it passes. A difference of
    2e-6, far below what another criterion moves, fails as another
    distribution; a distance that is not finite fails on either side,
    whatever the other, with a cause that says so."""
    check_draws_distance(0.10899859758708436, 0.10899859634949093)
    check_draws_distance(0.25, 0.25)
    for pair in ((0.4, 0.400002), (0.400002, 0.4)):
        with pytest.raises(ValueError, match="sampled another distribution"):
            check_draws_distance(*pair)
    for value in (np.nan, np.inf, -np.inf):
        for pair in ((value, 0.4), (0.4, value), (value, value)):
            with pytest.raises(ValueError, match="is not finite"):
                check_draws_distance(*pair)


def test_the_rank_of_the_truth_counts_from_one(stored):
    """lab06-rlc, whose truth is the unique minimiser of the J of the
    build: rank 1. With two other graphs moved below the J of the truth
    and a third below it by a tie alone, rank 3: a tie is not lower."""
    config, collection = stored
    task = sample_task(collection, UNIQUE)
    sample = rebuild(task)
    exact = checked_exact(sample, STABILITY, task)
    rank = EXACT_MEASURES.index("truth_rank")
    values, _ = exact_values(sample, exact)
    assert values[rank] == 1.0
    losses = np.array(exact.losses)
    least = float(losses[exact.truth])
    others = [row for row in range(len(losses)) if row != exact.truth]
    losses[others[0]] = least - 1.0
    losses[others[1]] = least - 2.0
    losses[others[2]] = least - 1e-12 * max(1.0, abs(least))
    assert losses[others[2]] < least
    values, _ = exact_values(sample, replace(exact, losses=losses))
    assert values[rank] == 3.0


def test_a_profile_that_raises_fails_the_profile_alone(monkeypatch):
    """The profile of eq09 made to raise: the criteria keep their
    minimisers, the profile is marked failed with its cause and holds no
    value, and the fitted price counts the sample as a failed run."""

    def broken(sample, task):
        raise FloatingPointError("overflow")

    monkeypatch.setattr(experiment_equations_criteria, "profile", broken)
    config = criteria_config(bases=1, models=("eq09", "lab09-heat"))
    arrays, record = run_criteria(config, 1)
    assert arrays["profile_failed"].all()
    assert not arrays["sample_failed"].any() and not arrays["failed"].any()
    assert np.isnan(arrays["profile"]).all()
    assert np.isnan(arrays["profile_second"]).all()
    causes = [(item["variant"], item["cause"]) for item in record["failures"]]
    assert len(causes) == len(arrays["row"])
    assert all(
        variant == "profile" and cause.startswith("FloatingPointError")
        for variant, cause in causes
    )
    recovery = _table(criteria_tables(arrays, record), RECOVERY)
    (fitted,) = [row for row in recovery.rows if row[0] == "fitted edge price"]
    assert all(cell.endswith(" failed]") for cell in fitted[1:])


def test_a_stored_minimiser_that_differs_fails_the_criterion(monkeypatch):
    swapped = {
        STABILITY.weight: "minimiser_without_stability",
        NO_TERM.weight: "minimiser",
    }
    monkeypatch.setattr(experiment_equations, "STORED_MINIMISERS", swapped)
    config = equations_config(rows=RUN[:1])
    arrays, record = run_equations(config, 1)
    assert arrays["failed"].all() and not arrays["sample_failed"].any()
    variants = sorted(item["variant"] for item in record["failures"])
    names = sorted(criterion.name for criterion in config.criteria)
    assert variants == [f"exact, {name}" for name in names]
    causes = [item["cause"] for item in record["failures"]]
    assert all("another minimiser" in cause for cause in causes)


def test_the_criteria_part_counts_the_minimisers_of_every_criterion(
    criteria_runs, stored
):
    """The stored number of minimisers of each criterion against a count
    made here on its enumeration, the doubled price included."""
    config, (arrays, _), _ = criteria_runs
    _, collection = stored
    for number, row in enumerate(arrays["row"].tolist()):
        sample = rebuild(sample_task(collection, row))
        for column, criterion in enumerate(config.criteria):
            losses = exact_target(sample, criterion).losses
            count = int(np.sum(_is_tie(losses, losses.min())))
            assert arrays["minimisers"][number, column] == count, (
                row,
                criterion.name,
            )


def test_tables_are_built_from_the_stored_arrays(runs):
    config, (arrays, record), _ = runs
    tables = equations_tables(arrays, record, config)
    assert all(markdown(table) for table in tables)
    hit = tables[3]
    assert hit.title.startswith("Equations, stability term: a minimiser")
    column = MEASURES.index("hit_evaluations")
    expected = np.mean(arrays["measures"][:, 0, 0, column] <= arrays["budget"])
    assert hit.rows[0][-1] == f"{expected:.3f}"
    composition = tables[0]
    levels = [
        n
        for n, name in enumerate(composition.columns)
        if name.startswith("level ")
    ]
    assert sum(row[n] for row in composition.rows for n in levels) == len(RUN)


def test_the_criteria_part_does_not_depend_on_the_workers(criteria_runs):
    _, (arrays, record), (pooled, pooled_record) = criteria_runs
    assert record == pooled_record and record["failures"] == []
    _assert_same(arrays, pooled)
    assert len(arrays["row"]) == 8


def test_the_profile_gives_the_minimiser_of_every_price(criteria_runs, stored):
    """At gamma = ln(m)/2 the profile gives the doubled price, at gamma 0
    J without the stability term; both checked against the enumeration
    and the stored minimisers."""
    config, (arrays, record), _ = criteria_runs
    _, collection = stored
    columns = [config.criteria.index(c) for c in (STABILITY, NO_TERM)]
    for column, name in zip(
        columns, ("minimiser", "minimiser_without_stability")
    ):
        np.testing.assert_array_equal(
            arrays["minimiser"][:, column], collection[name][arrays["row"]]
        )
    doubled = config.criteria.index(DOUBLED)
    for row in range(len(arrays["row"])):
        members = np.array([row])
        price = arrays["price"][row]
        np.testing.assert_array_equal(
            priced_minimisers(arrays, members, price)[0],
            arrays["minimiser"][row, doubled],
        )
        np.testing.assert_array_equal(
            priced_minimisers(arrays, members, 0.0)[0],
            arrays["minimiser"][row, columns[1]],
        )
    sample = rebuild(sample_task(collection, 2))
    least, graphs, second = profile(sample, sample_task(collection, 2))
    exact = exact_target(sample, NO_TERM)
    size = sample.space.size
    for count in range(size + 1):
        members = exact.masks.sum(axis=1) == count
        losses = np.sort(exact.losses[members])
        assert least[count] == losses[0]
        assert graphs[count].sum() == count
        found = exact.masks[members][np.argmin(exact.losses[members])]
        np.testing.assert_array_equal(graphs[count], sample.graph(found))
        # One graph has no edge and one has every edge.
        assert second[count] == (losses[1] if 0 < count < size else np.inf)
    assert np.all(np.isinf(least[size + 1 :]))
    assert np.all(np.isinf(second[size + 1 :]))


def test_criteria_tables_are_built_from_the_stored_arrays(criteria_runs):
    _, (arrays, record), _ = criteria_runs
    tables = criteria_tables(arrays, record)
    assert all(markdown(table) for table in tables)
    recovery = tables[0]
    column = record["criteria"].index(STABILITY.name)
    right = np.all(arrays["minimiser"][:, column] == arrays["truth"], axis=1)
    right &= arrays["minimisers"][:, column] == 1
    stability_row = next(r for r in recovery.rows if r[0] == STABILITY.name)
    assert stability_row[-1] == f"{right.mean():.3f}"


def test_a_tie_with_the_truth_is_no_recovery_in_the_collection_tables(
    criteria_runs,
):
    """The truth tied with a second graph: first in the order of
    enumeration, yet not recovered, by a stored criterion and by the
    fitted price alike."""
    _, (arrays, record), _ = criteria_runs
    column = record["criteria"].index(STABILITY.name)
    right = np.all(arrays["minimiser"][:, column] == arrays["truth"], axis=1)
    right &= arrays["minimisers"][:, column] == 1
    assert right.any()
    tied_arrays = {name: np.array(value) for name, value in arrays.items()}
    tied_arrays["minimisers"][np.flatnonzero(right)[0], column] = 2

    def shares(found):
        (recovery,) = [
            table
            for table in criteria_tables(found, record)
            if table.title.endswith("unique exact minimiser (share)")
        ]
        return {row[0]: float(row[-1]) for row in recovery.rows}

    before, after = shares(arrays), shares(tied_arrays)
    total = len(arrays["row"])
    assert after[STABILITY.name] == pytest.approx(
        before[STABILITY.name] - 1 / total, abs=6e-4
    )
    # The fitted price: every number of edges has a second graph of the
    # least J, so no minimiser of J + gamma |G| is the only one.
    assert before["fitted edge price"] > 0
    lost = {name: np.array(value) for name, value in arrays.items()}
    lost["profile_second"] = np.array(lost["profile"])
    assert shares(lost)["fitted edge price"] == 0
    assert shares(lost)[STABILITY.name] == before[STABILITY.name]


def test_the_collection_says_which_tables_count_a_tie_as_a_miss(
    criteria_runs,
):
    """Not every table: the rules of the samplers other than 'lowest loss'
    return one graph each and are judged on it."""
    _, (arrays, record), _ = criteria_runs
    recovery = _table(criteria_tables(arrays, record), RECOVERY)
    assert recovery.notes[0] == (
        "A tie with the truth counts as a miss here, the truth being right "
        "only as the unique exact minimiser, and so it does in the tables "
        "of the exact minimisers, of the final choice of a method and of "
        "the rule 'lowest loss'. The rules 'most frequent', 'median "
        "probability' and 'shortlist' of the samplers return one graph "
        "each by their own rule (the first visited of equally frequent "
        "states; the edges in more than half of the kept states; among the "
        "most frequent states, the lowest J, the more frequent of equal "
        "ones), and that graph is right when it is the truth."
    )


def test_methods_are_those_of_experiment_3():
    """The methods are those of the second version of experiment 3, the
    diffusion algorithm without effect tests; so is the proposal cap."""
    assert EquationsConfig().cap == experiment_search.SECOND_CAP
    theirs = {m.name: m for m in experiment_search.SECOND_METHODS}
    for method in METHODS:
        if method.name in theirs:
            assert method is theirs[method.name]
        else:
            assert method.name == "GA diffusion, no effect tests"
            assert (
                replace(method, name="GA diffusion", effects=True)
                == theirs["GA diffusion"]
            )


def _imported_files(path):
    """Source files of this repository that a module imports."""
    packages = ("dagselect", "graphmh", "eqgraph", "emlab")
    found = set()
    for node in ast.walk(ast.parse(path.read_text(encoding="utf-8"))):
        if not isinstance(node, ast.ImportFrom):
            continue
        if node.level == 1:
            stem = [path.parent.name] + (
                node.module.split(".") if node.module else []
            )
        elif node.module.split(".")[0] in packages:
            stem = node.module.split(".")
        else:
            continue
        for parts in [stem] + [stem + [alias.name] for alias in node.names]:
            module = SOURCE_ROOT.joinpath(*parts)
            if module.with_suffix(".py").is_file():
                found.add(module.with_suffix(".py"))
            elif (module / "__init__.py").is_file():
                found.add(module / "__init__.py")
    return found


@pytest.mark.parametrize(
    "module, config",
    [
        ("experiment_equations", EquationsConfig),
        ("experiment_equations_criteria", CriteriaConfig),
        ("experiment_examples", TraceConfig),
    ],
)
def test_fingerprint_hashes_every_imported_source(module, config):
    seen, waiting = set(), [SOURCE_ROOT / f"dagselect/{module}.py"]
    while waiting:
        current = waiting.pop()
        if current not in seen:
            seen.add(current)
            waiting.extend(_imported_files(current))
    found = {
        str(path.relative_to(SOURCE_ROOT))
        for path in seen
        if path.name != "__init__.py"
    }
    assert found == set(config.sources)
    assert "dagselect/experiment_equations_tables.py" not in found
    for name in config.sources:
        assert (SOURCE_ROOT / name).is_file(), name


def test_the_configuration_refuses_an_unchecked_criterion():
    with pytest.raises(ValueError, match="No stored minimiser"):
        EquationsConfig(criteria=(Criterion("half", 0.5),))
    with pytest.raises(ValueError, match="share a name"):
        CriteriaConfig(
            criteria=(STABILITY, replace(NO_TERM, name=STABILITY.name))
        )
    config = equations_config()
    with pytest.raises(ValueError, match="sha256"):
        read_collection(replace(config, collection_sha256="0" * 64))


def _first_edges(count):
    """The first ``count`` candidate edges, u_t <- v and u_t <- u."""
    found = np.zeros(CANDIDATES, dtype=bool)
    found[:count] = True
    return found


def _two_edge_profile(monkeypatch, losses):
    """The profile of a sample of two edges whose four graphs, in the
    order of enumeration (none, the first edge, the second, both), have
    J without the stability term ``losses``."""
    masks = np.array([[0, 0], [1, 0], [0, 1], [1, 1]], dtype=bool)
    exact = types.SimpleNamespace(masks=masks, losses=np.array(losses))
    monkeypatch.setattr(
        experiment_equations_criteria,
        "checked_exact",
        lambda sample, criterion, task: exact,
    )

    def graph(mask):
        found = np.zeros(CANDIDATES, dtype=bool)
        found[:2] = mask
        return found

    sample = types.SimpleNamespace(space=types.SimpleNamespace(size=2))
    sample.graph = graph
    return experiment_equations_criteria.profile(sample, None)


def test_the_profile_keeps_the_second_graph_of_every_number_of_edges(
    monkeypatch,
):
    """Two edges: the two graphs of one edge tie within rounding, and the
    priced minimiser at one edge is then not unique."""
    least, graphs, second = _two_edge_profile(
        monkeypatch, [1.0, 0.5, 0.5 + 1e-12, 2.0]
    )
    assert least[:3].tolist() == [1.0, 0.5, 2.0]
    assert second[:3].tolist() == [np.inf, 0.5 + 1e-12, np.inf]
    assert np.isinf(least[3:]).all() and np.isinf(second[3:]).all()
    assert graphs[1].tolist() == _first_edges(1).tolist()
    arrays = {"profile": least[None], "profile_second": second[None]}
    members = np.array([0])
    # gamma 0: one edge is cheapest, held by two graphs; gamma 1: none.
    assert not priced_alone(arrays, members, 0.0)[0]
    assert priced_alone(arrays, members, 1.0)[0]
    # gamma 0.5: no edge and one edge tie, 1.0 against 0.5 + 0.5.
    assert not priced_alone(arrays, members, 0.5)[0]


def test_two_graphs_that_tie_at_the_priced_loss_alone_are_no_single_minimiser(
    monkeypatch,
):
    """J 200, 1, 1 + 1e-8 and 0: the two graphs of one edge are 1e-8
    apart, more than the tolerance of a tie at J = 1 (1e-9) and less than
    at J + 50.5 = 51.5 (5.15e-8). At gamma 50.5 one edge is the only
    number of edges of least priced loss, and its two graphs tie there,
    so the minimiser is not the only one; at gamma 0 the full graph is."""
    least, _, second = _two_edge_profile(monkeypatch, [200, 1, 1 + 1e-8, 0])
    gap = second[1] - least[1]
    assert 1e-9 < gap <= 1e-9 * (least[1] + 50.5)
    arrays = {"profile": least[None], "profile_second": second[None]}
    members = np.array([0])
    assert not priced_alone(arrays, members, 50.5)[0]
    assert priced_alone(arrays, members, 0.0)[0]
    # A sample whose profile failed has no priced loss at all.
    failed = {
        "row": np.array([7]),
        "profile": np.full((1, CANDIDATES + 1), np.nan),
    }
    failed["profile_second"] = failed["profile"]
    with pytest.raises(ValueError, match="row 7, not marked failed"):
        priced_alone(failed, members, 0.0)


def _collection(
    kinds, losses, stability, truth, profile_failed=(), stability_failed=()
):
    """Hand-made arrays of the criteria part on samples with the two
    candidate edges u_t <- v and u_t <- u: sample d, of kind ``kinds[d]``
    and its own base sample, has J without the stability term
    ``losses[d]`` on its four graphs (none, the first edge, the second,
    both), whose profile is worked out here; the stability term chooses
    the first ``stability[d]`` edges, the truth holds the first
    ``truth[d]``, the two other criteria choose the empty graph, every
    minimiser alone, every price ln(m)/2 = 2. The samples
    ``profile_failed`` keep the values of a failed profile, and the
    stability term failed on the samples ``stability_failed``."""
    count = len(kinds)
    profile = np.full((count, CANDIDATES + 1), np.inf)
    second = np.full((count, CANDIDATES + 1), np.inf)
    graphs = np.zeros((count, CANDIDATES + 1, CANDIDATES), dtype=bool)
    for number, (none, first, other, both) in enumerate(losses):
        profile[number, :3] = [none, min(first, other), both]
        second[number, 1] = max(first, other)
        graphs[number, 1, 0 if first <= other else 1] = True
        graphs[number, 2, :2] = True
    minimiser = np.zeros((count, 3, CANDIDATES), dtype=bool)
    minimiser[:, 0] = [_first_edges(edges) for edges in stability]
    failed = np.zeros(count, dtype=bool)
    failed[list(profile_failed)] = True
    profile[failed] = second[failed] = np.nan
    graphs[failed] = False
    criteria_failed = np.zeros((count, 3), dtype=bool)
    criteria_failed[list(stability_failed), 0] = True
    arrays = {
        "row": np.arange(count) + 100,
        "kind": np.array(kinds),
        "model": np.array([f"{kind} model" for kind in kinds]),
        "base": np.arange(count),
        "level": np.zeros(count, dtype=int),
        "part": np.zeros(count, dtype=int),
        "available": np.tile(_first_edges(2), (count, 1)),
        "truth": np.array([_first_edges(edges) for edges in truth]),
        "rows_digest": np.array([f"d{number}" for number in range(count)]),
        "price": np.full(count, 2.0),
        "sample_failed": np.zeros(count, dtype=bool),
        "failed": criteria_failed,
        "minimiser": minimiser,
        "minimisers": np.ones((count, 3)),
        "profile_failed": failed,
        "profile": profile,
        "profile_graph": graphs,
        "profile_second": second,
    }
    names = [criterion.name for criterion in (STABILITY, NO_TERM, DOUBLED)]
    return arrays, {"criteria": names, "failures": []}


GAMMA = "Collection: the fitted edge price"


def test_the_fitted_price_reads_a_tie_at_its_own_price(monkeypatch):
    """A synthetic sample with J 200, 1, 1 + 1e-8 and 0 on its graphs,
    whose stability term chooses one edge: the fitted gamma lies between
    the steps 1 and 100 of the edge count, 50.5, and there the two
    graphs of one edge tie, so the truth, the first of them, is not
    recovered. A lab sample with J 10, 5, 7 and 6 fits gamma 0, where one
    graph of one edge is the minimiser, the truth."""
    arrays, record = _collection(
        ["synthetic", "lab"],
        [[200, 1, 1 + 1e-8, 0], [10, 5, 7, 6]],
        stability=[1, 1],
        truth=[1, 1],
    )
    tables = criteria_tables(arrays, record)
    assert _row(_table(tables, RECOVERY), "fitted edge price")[1:] == [
        "0.000",
        "1.000",
        "0.500",
    ]
    gamma = _table(tables, GAMMA)
    assert _row(gamma, "synthetic") == [
        "synthetic",
        1,
        "50.500",
        f"{50.5 / 2:.3f}",
        "1.000",
        "1.000",
        "0.000",
    ]
    assert _row(gamma, "lab")[1:4] == [1, "0.000", "0.000"]


def test_the_edge_price_is_fitted_on_the_samples_whose_profile_ran():
    """A second synthetic sample whose profile failed: it does not enter
    the fit, which stays at 50.5 on the first sample alone; its run of the
    fitted price fails."""
    arrays, record = _collection(
        ["synthetic", "synthetic", "lab"],
        [[200, 1, 1 + 1e-8, 0], [200, 1, 1 + 1e-8, 0], [10, 5, 7, 6]],
        stability=[1, 1, 1],
        truth=[1, 1, 1],
        profile_failed=[1],
    )
    tables = criteria_tables(arrays, record)
    assert _row(_table(tables, GAMMA), "synthetic")[1:3] == [1, "50.500"]
    assert _row(_table(tables, RECOVERY), "fitted edge price")[1] == (
        "0.000 [1 failed]"
    )


def test_a_profile_not_marked_failed_without_its_numbers_stops_the_tables():
    """A synthetic sample with J 200, 1, 1 + 1e-8 and 0 (its fitted price
    ties the two graphs of one edge, a miss) and a lab sample with J 10,
    5, 7 and 6. +inf for the counts of edges they lack and for the
    second graph of a count with one graph stays valid. A NaN, least or
    second, a -inf, or a profile with no finite least J, in a row not
    marked failed, stops the tables with an error that names the row: a
    NaN second graph would read as no tie, the truth recovered alone."""
    lists = [[200, 1, 1 + 1e-8, 0], [10, 5, 7, 6]]
    arrays, record = _collection(
        ["synthetic", "lab"], lists, stability=[1, 1], truth=[1, 1]
    )
    assert np.isinf(arrays["profile"][:, 3:]).all()
    assert np.isinf(arrays["profile_second"][:, [0, 2]]).all()
    recovery = _table(criteria_tables(arrays, record), RECOVERY)
    assert _row(recovery, "fitted edge price")[1:3] == ["0.000", "1.000"]
    for name, sample, count, value, what in [
        ("profile_second", 0, 1, np.nan, "a NaN J of a second graph"),
        ("profile", 1, 2, np.nan, "a NaN least J"),
        ("profile_second", 1, 1, -np.inf, "a J of -inf"),
        ("profile", 1, slice(None), np.inf, "no finite least J"),
    ]:
        arrays, record = _collection(
            ["synthetic", "lab"], lists, stability=[1, 1], truth=[1, 1]
        )
        arrays[name][sample, count] = value
        message = f"The profile of row {100 + sample}, not marked failed, "
        message += f"holds {what}"
        with pytest.raises(ValueError, match=re.escape(message)):
            criteria_tables(arrays, record)
        # The fit of gamma reads the profile the same way.
        with pytest.raises(ValueError, match=re.escape(message)):
            fitted_prices(arrays, record, [("one", np.array([sample]))])


def test_the_fitted_price_is_in_units_of_the_price_of_the_samples_of_the_fit():
    """Two synthetic samples of base prices ln(m)/2 = 2 and 10, the second
    without its profile: gamma 50.5 is fitted on the first alone, and in
    units of the base price it is 50.5 / 2, not 50.5 over 6, the mean of
    both."""
    arrays, record = _collection(
        ["synthetic", "synthetic", "lab"],
        [[200, 1, 1 + 1e-8, 0], [200, 1, 1 + 1e-8, 0], [10, 5, 7, 6]],
        stability=[1, 1, 1],
        truth=[1, 1, 1],
        profile_failed=[1],
    )
    arrays["price"][:2] = [2.0, 10.0]
    gamma = _table(criteria_tables(arrays, record), GAMMA)
    assert _row(gamma, "synthetic")[1:4] == [1, "50.500", f"{50.5 / 2:.3f}"]


def test_a_kind_without_a_price_fit_fails_that_row_and_keeps_every_table():
    """The stability term failed on one lab sample and the profile on the
    other: the lab has no fitted gamma, its samples are failed runs of
    the fitted price though one of their profiles ran, and every table
    of the collection is still built, the synthetic fit among them."""
    arrays, record = _collection(
        ["synthetic", "lab", "lab"],
        [[10, 5, 7, 6], [10, 5, 7, 6], [10, 5, 7, 6]],
        stability=[1, 1, 1],
        truth=[1, 1, 1],
        profile_failed=[2],
        stability_failed=[1],
    )
    tables = criteria_tables(arrays, record)
    assert len(tables) == 8
    gamma = _table(tables, GAMMA)
    assert _row(gamma, "lab") == [
        "lab",
        0,
        "n/a",
        "n/a",
        "n/a",
        "n/a",
        "0.000 [2 failed]",
    ]
    assert _row(gamma, "synthetic")[1:3] == [1, "0.000"]
    # One gamma, 0, for all samples: the lab sample whose profile ran is
    # priced with it, the truth its unique minimiser as on the synthetic
    # sample; only the sample without a profile fails, 2 of 3.
    assert _row(gamma, "all, one gamma")[1:3] == [1, "0.000"]
    assert _row(gamma, "all, one gamma")[-1] == f"{2 / 3:.3f} [1 failed]"
    assert gamma.notes[-1] == (
        "No gamma is fitted for lab (n/a): no sample there has both the "
        "stability term and the profile. Its samples count as failed runs "
        "of the fitted edge price in the rows with a price per kind, its own "
        "here and those of the other tables of the collection; the row "
        "'all, one gamma' prices them with the gamma fitted to all samples, "
        "and fails only those whose profile failed."
    )
    # gamma 0 is a fit like any other, not a value between two steps.
    assert (
        "gamma is fitted as experiment 1 fits it: of 0, the middles between "
        "two steps of the edge count of the minimisers and 1 beyond the "
        "last step, never at a step, the smallest at which"
    ) in gamma.notes[0]
    recovery = _table(tables, RECOVERY)
    assert _row(recovery, "fitted edge price")[1:] == [
        "1.000",
        "0.000 [2 failed]",
        f"{1 / 3:.3f} [2 failed]",
    ]
    # The other criteria keep the lab samples.
    assert _row(recovery, STABILITY.name)[1:] == [
        "1.000",
        "0.500 [1 failed]",
        f"{2 / 3:.3f} [1 failed]",
    ]


def test_without_any_gamma_every_row_of_the_price_fails():
    """The stability term failed on the synthetic sample and the profile
    on the lab one: no sample can fit gamma, so no row has one, the row
    of one gamma included, and every sample is a failed run in every
    row, which the note says."""
    arrays, record = _collection(
        ["synthetic", "lab"],
        [[10, 5, 7, 6], [10, 5, 7, 6]],
        stability=[1, 1],
        truth=[1, 1],
        profile_failed=[1],
        stability_failed=[0],
    )
    gamma = _table(criteria_tables(arrays, record), GAMMA)
    assert [row[1:3] + row[-1:] for row in gamma.rows] == [
        [0, "n/a", "0.000 [1 failed]"],
        [0, "n/a", "0.000 [1 failed]"],
        [0, "n/a", "0.000 [2 failed]"],
    ]
    assert gamma.notes[-1] == (
        "No gamma is fitted (n/a): no sample has both the stability term "
        "and the profile, and every sample counts as a failed run of the "
        "fitted edge price, in every row."
    )


def test_a_paired_test_counts_each_base_sample_once():
    """Two base samples, each at four levels, the first variant right on
    every copy and the second on none: eight discordant samples but two
    discordant bases, so p = 2 / 2^2 and not 2 / 2^8."""
    arrays = {"model": np.array(["a"] * 8), "base": np.array([0, 1] * 4)}
    first, second = np.ones(8, dtype=bool), np.zeros(8, dtype=bool)
    by_sample = mcnemar(first, second)
    assert by_sample.first_only == 8
    assert by_sample.p_value == pytest.approx(2 / 2**8)
    by_base = mcnemar(*base_wins(arrays, np.arange(8), first, second))
    assert (by_base.first_only, by_base.second_only) == (2, 0)
    assert by_base.p_value == pytest.approx(2 / 2**2)


def test_a_base_sample_goes_to_the_variant_right_on_more_copies():
    """Base (a, 0): the first variant right on two copies, the second on
    one. Base (a, 1): one copy each, a tie. Base (b, 0) shares its number
    with (a, 0) but belongs to another model, so it is a base of its own."""
    arrays = {
        "model": np.array(["a", "a", "a", "a", "a", "b"]),
        "base": np.array([0, 0, 0, 1, 1, 0]),
    }
    first = np.array([1, 1, 0, 1, 0, 0], dtype=bool)
    second = np.array([0, 0, 1, 0, 1, 1], dtype=bool)
    everything = np.arange(6)
    one, two = base_wins(arrays, everything, first, second)
    assert one.tolist() == [True, False, False]
    assert two.tolist() == [False, False, True]
    assert base_count(arrays, everything) == 3
    # Only the members count: copy 2 alone makes (a, 0) a win of the second.
    part = np.array([2, 5])
    one, two = base_wins(arrays, part, first[part], second[part])
    assert one.tolist() == [False, False] and two.tolist() == [True, True]
    values = np.array([1.0, 2.0, 6.0, 3.0, 5.0, 7.0])
    assert base_means(arrays, everything, values).tolist() == [3.0, 4.0, 7.0]


def test_a_failed_run_is_a_wrong_answer_in_mcnemar_whatever_it_holds():
    """Two base samples, the first side right on both by its stored
    outcomes but failed on the first: a tie there and a win on the second,
    1:0 and not 2:0. The column holds three base samples, so the cell
    also says that two were paired."""
    arrays = {"model": np.array(["a", "a"]), "base": np.array([0, 1])}
    members = np.arange(2)
    failed = (np.array([True, False]), np.zeros(2, dtype=bool))
    right, wrong = np.ones(2, dtype=bool), np.zeros(2, dtype=bool)
    assert (
        base_mcnemar_cell(arrays, members, right, wrong, failed, 3)
        == "1:0 p=1 [2] [1 / 0 failed]"
    )
    # The same with the sides swapped: the failure of the second side is
    # its own, and the first side's runs did not fail.
    assert (
        base_mcnemar_cell(arrays, members, wrong, right, failed[::-1], 3)
        == "0:1 p=1 [2] [0 / 1 failed]"
    )
    nothing = (np.zeros(2, dtype=bool),) * 2
    assert base_mcnemar_cell(arrays, members, right, wrong, nothing, 2) == (
        "2:0 p=0.5"
    )
    empty = np.array([], dtype=int)
    assert base_mcnemar_cell(arrays, empty, [], [], ([], []), 2) == (
        "n/a (no pairs)"
    )


def test_the_collection_mcnemar_table_counts_base_samples(criteria_runs):
    """Every sample made a copy of one of two base samples, the stability
    term right on each and the doubled price on none: 2:0 and p = 0.5 over
    all samples, where pairing by sample would give 8:0."""
    _, (arrays, record), _ = criteria_runs
    found = {name: np.array(value) for name, value in arrays.items()}
    count = len(found["row"])
    assert count == 8
    found["model"][:] = found["model"][0]
    found["base"][:] = np.arange(count) % 2
    stability = record["criteria"].index(STABILITY.name)
    doubled = record["criteria"].index(DOUBLED.name)
    found["minimiser"][:, stability] = found["truth"]
    found["minimisers"][:, stability] = 1
    found["minimiser"][:, doubled] = ~found["truth"]
    found["minimisers"][:, doubled] = 1
    (table,) = [
        table
        for table in criteria_tables(found, record)
        if table.title.startswith("Collection: McNemar")
    ]
    row = next(row for row in table.rows if row[0] == DOUBLED.name)
    assert row[-1] == "2:0 p=0.5"
    assert table.notes[-1].endswith("all 2")


# ---------------------------------------------------------------------
# Failed runs and samples without a reference, as in family III


def test_a_failed_run_counts_as_no_success_whatever_it_holds(runs):
    """MH uniform failed on the synthetic sample, where its stored values
    say that it chose the truth: the share counts a miss and marks it, a
    mean leaves the run out and says how many it holds, and McNemar counts
    a wrong answer of its side."""
    config, (arrays, record), _ = runs
    names = row_names(config)
    uniform = names.index("MH uniform")
    informed = names.index("MH lab 3 informed")
    found = _copy(arrays)
    found["measures"][:, 0, uniform, MEASURES.index("exact")] = 1.0
    found["failed"][0, 0, uniform] = True
    tables = equations_tables(found, record, config)
    choice = _table(tables, f"{LABEL}: the final choice is the truth (share)")
    # Columns: synthetic (sample 1), lab (samples 2 and 3), all.
    assert _row(choice, "MH uniform")[1:] == [
        "0.000 [1 failed]",
        "1.000",
        f"{2 / 3:.3f} [1 failed]",
    ]
    hamming = _table(
        tables,
        f"{LABEL}: structural Hamming distance of the final choice to the "
        "truth, mean",
    )
    values = arrays["measures"][1:, 0, uniform, MEASURES.index("hamming")]
    assert _row(hamming, "MH uniform")[1:] == [
        "n/a",
        f"{values.mean():.2f}",
        f"{values.mean():.2f} [2]",
    ]
    against = _table(
        tables,
        f"{LABEL}: McNemar against MH uniform on 'the chosen graph is the "
        "truth'",
    )
    # Three samples of three base samples, MH uniform right on the last
    # two only: the informed chain wins where it is right on the first.
    right = arrays["measures"][:, 0, informed, MEASURES.index("exact")] == 1
    first = int(right[0])
    second = int(np.sum(~right[1:]))
    cell = _row(against, "MH lab 3 informed")[3]
    assert cell.startswith(f"{first}:{second} p=")
    assert cell.endswith("[0 / 1 failed]")


def test_a_sample_without_a_reference_is_out_of_every_row(runs):
    """The enumeration of the J of the build failed on lab09-heat: under
    that criterion the sample is out of every row and counted in the
    notes, so a column of the two samples left shows no mark; the other
    criteria keep it."""
    config, (arrays, record), _ = runs
    found = _copy(arrays)
    found["exact"][2, 0] = np.nan
    found["failed"][2, 0] = True
    tables = equations_tables(found, record, config)
    title = "a minimiser of J is evaluated within the budget (share)"
    hit = _table(tables, f"{LABEL}: {title}")
    assert hit.notes[-1].endswith(
        "left out of every row: lab 1 of 2, all 1 of 3."
    )
    column = MEASURES.index("hit_evaluations")
    within = arrays["measures"][:2, 0, 0, column] <= arrays["budget"][:2]
    assert _row(hit, "MH uniform")[1:] == [
        f"{float(within[0]):.3f}",
        f"{float(within[1]):.3f}",
        f"{within.mean():.3f}",
    ]
    other = _table(tables, f"Equations, {NO_TERM.name}: {title}")
    assert not any("without an exact reference" in n for n in other.notes)


def test_a_failed_run_stays_in_the_denominator_of_a_joined_share(runs):
    """MH uniform made to pick a minimiser of J and the truth by every
    rule, then failed on lab09-heat: on the lab samples each rule holds
    one success in two runs, the failed run counted as no success."""
    config, (arrays, record), _ = runs
    uniform = row_names(config).index("MH uniform")
    found = _copy(arrays)
    for name in ("rule_minimiser", "rule_truth"):
        found[name][:, 0, uniform] = 1.0
    found["failed"][2, 0, uniform] = True
    rules = _table(
        equations_tables(found, record, config), LABEL + RULES_TITLE
    )
    assert (
        _row(rules, "MH uniform, lab")[1:] == ["0.500 / 0.500 [1 failed]"] * 4
    )
    assert _row(rules, "MH uniform, synthetic")[1:] == ["1.000 / 1.000"] * 4


def test_a_calibration_pooled_over_fewer_runs_says_how_many(runs):
    """MH uniform failed on lab09-heat, its edge frequencies 1/2 on every
    edge of lab06-rlc: the lab cell pools that one sample, Brier 1/4 and
    the gap between 1/2 and the share of true edges, and says so."""
    config, (arrays, record), _ = runs
    uniform = row_names(config).index("MH uniform")
    found = _copy(arrays)
    available = arrays["available"][1]
    found["sample_edges"][1, 0, uniform] = np.where(available, 0.5, np.nan)
    found["failed"][2, 0, uniform] = True
    table = _table(
        equations_tables(found, record, config),
        f"{LABEL}: calibration of the sampled edge frequencies against the "
        "true edges",
    )
    gap = abs(0.5 - arrays["truth"][1][available].mean())
    cells = _row(table, "MH uniform")
    assert cells[2] == f"0.2500 / {gap:.4f} [1]"
    assert cells[3].endswith(" [2]") and "[" not in cells[1]


def test_a_paired_share_counts_a_failed_run_as_no_success(runs):
    """MH uniform made to choose the truth under both criteria, then
    failed on the synthetic sample under the J of the build: the share of
    that side counts a miss there, whatever the run holds."""
    config, (arrays, record), _ = runs
    uniform = row_names(config).index("MH uniform")
    found = _copy(arrays)
    found["measures"][:, :2, uniform, MEASURES.index("exact")] = 1.0
    found["failed"][0, 0, uniform] = True
    table = _table(
        equations_tables(found, record, config),
        f"Equations: the choice is the truth with the {STABILITY.name} and "
        f"with the {NO_TERM.name}",
    )
    # Columns: synthetic (sample 1), lab (samples 2 and 3), all.
    cells = _row(table, "MH uniform")[1:]
    assert cells[0] == "0.000 / 1.000, 0:1 p=1 [1 / 0 failed]"
    assert cells[1] == "1.000 / 1.000, 0:0 p=1"
    assert cells[2] == f"{2 / 3:.3f} / 1.000, 0:1 p=1 [1 / 0 failed]"


def test_the_speed_test_says_when_no_pair_differs(runs):
    """MH lab 3 informed made to reach a minimiser exactly when MH uniform
    does: every pair is equal, which the signed-rank test reports itself;
    dropping the equal pairs beforehand would leave no pair at all."""
    config, (arrays, record), _ = runs
    names = row_names(config)
    uniform = names.index("MH uniform")
    informed = names.index("MH lab 3 informed")
    found = _copy(arrays)
    column = MEASURES.index("hit_evaluations")
    found["measures"][:, 0, informed, column] = arrays["measures"][
        :, 0, uniform, column
    ]
    speed = _table(
        equations_tables(found, record, config),
        f"{LABEL}: evaluations to the first minimiser of J / B, median "
        "[Wilcoxon p against MH uniform]",
    )
    assert _row(speed, "MH lab 3 informed")[-1].endswith(
        "[0:0 (ranks 0:0), p=1 (no pair differs), bases: 0 ranked, 3 matched]"
    )


SPEED = (
    f"{LABEL}: evaluations to the first minimiser of J / B, median "
    "[Wilcoxon p against MH uniform]"
)


def test_the_speed_test_says_how_many_base_samples_it_had(runs):
    """eq09 without a reference, MH uniform failed on lab06-rlc, MH lab 3
    informed made to hit at its first evaluation on both lab samples and
    MH uniform at its second on lab09-heat. The median of the informed
    chain is over its two runs, with no mark; its test has one pair, so
    one of the two base samples of the column, where the informed chain
    is ahead, which the cell says."""
    config, (arrays, record), _ = runs
    names = row_names(config)
    uniform = names.index("MH uniform")
    informed = names.index("MH lab 3 informed")
    column = MEASURES.index("hit_evaluations")
    found = _copy(arrays)
    found["exact"][0, 0] = np.nan
    found["failed"][0, 0] = True
    found["failed"][1, 0, uniform] = True
    found["measures"][1:, 0, informed, column] = 1.0
    found["measures"][2, 0, uniform, column] = 2.0
    speed = _table(equations_tables(found, record, config), SPEED)
    median = np.median(1.0 / arrays["budget"][1:])
    # One pair that differs: the exact two-sided p of one sign is 1.
    cell = (
        f"{median:.3f} [1:0 (ranks 1:0), p=1 (exact), bases: 1 ranked, "
        "1 matched of 2]"
    )
    assert _row(speed, "MH lab 3 informed")[1:] == ["n/a", cell, cell]
    assert "Base samples per column: synthetic 0, lab 2, all 2" in (
        speed.notes
    )
    # MH uniform failed on both: no pair, and nothing to count.
    found["failed"][2, 0, uniform] = True
    speed = _table(equations_tables(found, record, config), SPEED)
    cell = f"{median:.3f} [p={NO_PAIRS}]"
    assert _row(speed, "MH lab 3 informed")[1:] == ["n/a", cell, cell]


def test_the_speed_test_counts_the_bases_it_ranks_apart_from_those_matched(
    runs,
):
    """Evaluations to the first hit of MH lab 3 informed / MH uniform: 1 / 2
    on eq09 (B = 4), 1 / 1 on lab06-rlc (B = 8), 2 / 1 on lab09-heat
    (B = 2). Three bases are matched; the equal pair is dropped, so two
    are ranked, one where each chain is ahead. The differences of the
    means, -1/4 and 1/2, take ranks 1 and 2; with two pairs the exact
    two-sided p is 1."""
    config, (arrays, record), _ = runs
    assert arrays["budget"].tolist() == [4, 8, 2]
    names = row_names(config)
    uniform = names.index("MH uniform")
    informed = names.index("MH lab 3 informed")
    column = MEASURES.index("hit_evaluations")
    found = _copy(arrays)
    found["measures"][:, 0, informed, column] = [1.0, 1.0, 2.0]
    found["measures"][:, 0, uniform, column] = [2.0, 1.0, 1.0]
    speed = _table(equations_tables(found, record, config), SPEED)
    # Speeds of the informed chain 1/4, 1/8, 1: median 1/4.
    assert _row(speed, "MH lab 3 informed")[-1] == (
        "0.250 [1:1 (ranks 1:2), p=1 (exact), bases: 2 ranked, 3 matched]"
    )
    # In the lab column the equal pair leaves one ranked base of two.
    assert _row(speed, "MH lab 3 informed")[2] == (
        "0.562 [0:1 (ranks 0:1), p=1 (exact), bases: 1 ranked, 2 matched]"
    )


PAIRS = (
    f"Equations: the choice is the truth with the {STABILITY.name} and "
    f"with the {NO_TERM.name}"
)


def test_a_paired_share_says_how_many_samples_it_holds(runs):
    """lab09-heat made a second copy of the base sample of lab06-rlc, and
    MH uniform refused there under the J of the build: the lab column
    still pairs its one base sample, so the test has no mark, but the
    shares are over one of its two samples and say so. Refused on every
    sample, MH uniform has no pairs."""
    config, (arrays, record), _ = runs
    uniform = row_names(config).index("MH uniform")
    found = _copy(arrays)
    found["model"][2] = arrays["model"][1]
    found["base"][2] = arrays["base"][1]
    found["skipped"][2, 0, uniform] = True
    table = _table(equations_tables(found, record, config), PAIRS)
    right = arrays["measures"][1, :2, uniform, MEASURES.index("exact")] == 1
    one, other = (f"{float(value):.3f}" for value in right)
    test = f"{int(right[0] & ~right[1])}:{int(right[1] & ~right[0])} p=1"
    assert _row(table, "MH uniform")[2] == f"{one} / {other} [1], {test}"
    found["skipped"][:, 0, uniform] = True
    table = _table(equations_tables(found, record, config), PAIRS)
    assert _row(table, "MH uniform")[1:] == [NO_PAIRS] * 3


def test_the_paired_table_names_the_criterion_of_each_lost_reference(
    runs,
):
    """No reference with the stability term on lab06-rlc, none without it
    on lab09-heat: each note names its criterion, and only eq09 has a
    reference with both."""
    config, (arrays, record), _ = runs
    found = _copy(arrays)
    for sample, criterion in [(1, 0), (2, 1)]:
        found["exact"][sample, criterion] = np.nan
        found["failed"][sample, criterion] = True
    table = _table(equations_tables(found, record, config), PAIRS)
    cause = "(the sample could not be rebuilt or its enumeration failed)"
    assert table.notes[-3:] == [
        f"Samples without an exact reference with the {STABILITY.name} "
        f"{cause}, left out of every row: lab 1 of 2, all 1 of 3.",
        f"Samples without an exact reference with the {NO_TERM.name} "
        f"{cause}, left out of every row: lab 1 of 2, all 1 of 3.",
        "Samples with an exact reference with both: synthetic 1, lab 0, "
        "all 1.",
    ]
    assert _row(table, "MH uniform")[2] == NO_PAIRS


def test_a_sampler_refused_everywhere_has_no_pairs_by_its_rules(runs):
    """MH lab 3 informed refused on every sample: no pairs in its rule
    columns as in its final choice; the dash stays for the rules of the
    greedy search, which samples nothing."""
    config, (arrays, record), _ = runs
    informed = row_names(config).index("MH lab 3 informed")
    found = _copy(arrays)
    found["skipped"][:, 0, informed] = True
    tables = equations_tables(found, record, config)
    for against in ("the exact minimiser", "MH uniform"):
        table = _table(
            tables,
            f"{LABEL}: McNemar against {against} on 'the chosen graph is "
            "the truth'",
        )
        assert _row(table, "MH lab 3 informed")[1:] == [NO_PAIRS] * 7
        assert _row(table, "greedy, restarts")[4:] == ["—"] * 4


def test_the_reliability_table_says_how_many_samples_each_row_pools(runs):
    """eq09 without a reference, MH uniform failed on lab06-rlc: the bins
    count edges, so the note gives the samples of each row."""
    config, (arrays, record), _ = runs
    names = row_names(config)
    uniform = names.index("MH uniform")
    found = _copy(arrays)
    found["exact"][0, 0] = np.nan
    found["failed"][0, 0] = True
    found["failed"][1, 0, uniform] = True
    table = _table(
        equations_tables(found, record, config),
        f"{LABEL}: reliability of edge probabilities over all samples, share "
        "of true edges per bin (edges in the bin)",
    )
    pooled = []
    for row in table.rows[1:]:
        column = names.index(row[0])
        ran = (
            ~found["failed"][1:, 0, column] & ~found["skipped"][1:, 0, column]
        )
        pooled.append(f"{row[0]} {int(ran.sum())}")
    assert "MH uniform 1" in pooled
    assert table.notes == [
        "Samples pooled in each row, of 3: exact minimiser 2, "
        + ", ".join(pooled)
        + ". The exact row pools the samples with an exact reference, a "
        "sampler those of them on which it ran to the end; a row with no "
        "sample is not shown.",
        "Samples without an exact reference for this criterion (the sample "
        "could not be rebuilt or its enumeration failed), left out of every "
        "row: all 1 of 3.",
    ]


def test_a_median_above_one_needs_half_of_the_runs_without_a_hit(runs):
    """MH uniform on the lab samples: a hit at the last evaluation on
    lab06-rlc and none on lab09-heat. The median of the two is above 1
    with one run of two without a hit; a median of exactly 1, over all
    samples, is a hit at the last evaluation."""
    config, (arrays, record), _ = runs
    uniform = row_names(config).index("MH uniform")
    found = _copy(arrays)
    hit = MEASURES.index("hit_evaluations")
    assert arrays["kind"].tolist() == ["synthetic", "lab", "lab"]
    assert arrays["measures"][0, 0, uniform, hit] < arrays["budget"][0]
    found["measures"][1, 0, uniform, hit] = found["budget"][1]
    found["measures"][2, 0, uniform, hit] = found["budget"][2] + 1
    table = _table(equations_tables(found, record, config), SPEED)
    assert _row(table, "MH uniform")[2:] == [">1", "1.000"]
    assert table.notes[0].startswith(
        "Evaluations up to the first minimiser of J divided by the budget B; "
        "a run without a hit counts as (B + 1) / B, and '>1', a median above "
        "1, means that at least half of the runs had none. "
    )


DIVERSITY = f"{LABEL}: diversity at the end of the run"
UNFINISHED = (
    "greedy, restarts: no climb finished on {} of {} samples; there its "
    "population is the lowest graph it evaluated."
)


def test_the_diversity_table_counts_the_samples_where_no_climb_finished(
    runs,
):
    """No climb of greedy search finishes within these budgets, so its
    population is one graph: the note says on how many samples, over the
    runs that finished; the other methods climb nothing."""
    config, (arrays, record), _ = runs
    greedy = row_names(config).index("greedy, restarts")
    column = MEASURES.index("finished_climbs")
    climbs = arrays["measures"][..., column]
    assert climbs[:, 0, greedy].tolist() == [0.0] * 3
    assert np.isnan(np.delete(climbs, greedy, axis=2)).all()
    table = _table(equations_tables(arrays, record, config), DIVERSITY)
    assert _row(table, "greedy, restarts")[1:] == ["1.0 / 0.00"] * 3
    assert table.notes[1] == UNFINISHED.format(3, 3)
    found = _copy(arrays)
    found["measures"][1, 0, greedy, column] = 2
    found["failed"][2, 0, greedy] = True
    table = _table(equations_tables(found, record, config), DIVERSITY)
    assert table.notes[1] == UNFINISHED.format(1, 2)
    found["measures"][0, 0, greedy, column] = np.nan
    with pytest.raises(ValueError, match="A value of a variant that ran"):
        equations_tables(found, record, config)


def test_greedy_search_stores_the_climbs_it_finished(stored, rebuilt):
    """eq01, 10 edges and B = 256: the climbs of greedy search finish,
    and the stored count is that of its runner on the same stream; a
    sampler stores none."""
    config, collection = stored
    row = REBUILT[0]
    sample = rebuilt[row]
    task = sample_task(collection, row)
    exact = exact_target(sample, NO_TERM)
    names = row_names(config)
    found = {}
    for name in ("greedy, restarts", "MH uniform"):
        method = config.methods[names.index(name)]
        values = experiment_equations.method_values(
            method,
            sample,
            NO_TERM,
            exact,
            config,
            starts(config, sample.space, task),
            task,
        )
        found[name] = values["measures"][MEASURES.index("finished_climbs")]
    method = config.methods[names.index("greedy, restarts")]
    search = run_search(
        method,
        sample,
        NO_TERM,
        config,
        starts(config, sample.space, task),
        stream(config, task, SEARCH),
    )
    assert search.runner.finished > 1
    assert found["greedy, restarts"] == search.runner.finished
    assert np.isnan(found["MH uniform"])


def test_the_rule_lowest_loss_reads_the_states_after_the_start(
    stored, rebuilt, runs
):
    """eq03: a chain holds one state per step, the states after its start,
    and the rule 'lowest loss' reads those; the note of the rule table
    says so."""
    config, collection = stored
    row = REBUILT[1]
    task = sample_task(collection, row)
    sample = rebuilt[row]
    method = config.methods[row_names(config).index("MH uniform")]
    search = run_search(
        method,
        sample,
        STABILITY,
        config,
        starts(config, sample.space, task),
        stream(config, task, SEARCH),
    )
    assert len(search.runner.samples(0.0)) == search.proposals > 0
    config, (arrays, record), _ = runs
    table = _table(
        equations_tables(arrays, record, config), LABEL + RULES_TITLE
    )
    assert table.notes[1] == (
        "Lowest loss: among the states of each chain after its start, the "
        "burn-in included; the start itself is not among them. The other "
        "rules use the states after the burn-in, the first "
        f"{config.burn_in:g} of each chain."
    )


RECOVERY = "Collection: the true graph is the unique exact minimiser (share)"


def test_a_failed_criterion_is_no_success_and_keeps_the_sample(
    criteria_runs,
):
    """The stability term failed on a sample where its stored minimiser is
    the truth: a miss there, marked, while the other criteria keep the
    sample; McNemar counts the failure on its side."""
    _, (arrays, record), _ = criteria_runs
    stability = record["criteria"].index(STABILITY.name)
    right = np.all(
        arrays["minimiser"][:, stability] == arrays["truth"], axis=1
    )
    right &= arrays["minimisers"][:, stability] == 1
    found = _copy(arrays)
    found["failed"][np.flatnonzero(right)[0], stability] = True
    before = _table(criteria_tables(arrays, record), RECOVERY)
    tables = criteria_tables(found, record)
    after = _table(tables, RECOVERY)
    share = (right.sum() - 1) / len(right)
    assert _row(after, STABILITY.name)[-1] == f"{share:.3f} [1 failed]"
    for name in (NO_TERM.name, DOUBLED.name):
        assert _row(after, name) == _row(before, name)
    (paired,) = [t for t in tables if t.title.startswith("Collection: McN")]
    assert _row(paired, NO_TERM.name)[-1].endswith("[1 / 0 failed]")


def test_a_failed_criterion_never_recovers_the_truth():
    """The rule of every table of the collection, on its own: the graph
    of a failed run may equal the truth and be the only minimiser, and
    still it is no recovery."""
    truth = np.zeros((3, CANDIDATES), dtype=bool)
    truth[:, [0, 7]] = True
    graphs = truth.copy()
    graphs[2, 1] = True
    alone = np.array([True, True, True])
    failed = np.array([True, False, False])
    right = _right({"truth": truth}, (graphs, alone, failed), np.arange(3))
    assert right.tolist() == [False, True, False]
    alone[1] = False
    right = _right({"truth": truth}, (graphs, alone, failed), np.arange(3))
    assert right.tolist() == [False, False, False]


def test_a_sample_not_rebuilt_is_out_of_every_row_of_the_collection(
    criteria_runs,
):
    _, (arrays, record), _ = criteria_runs
    found = _copy(arrays)
    for name in ("sample_failed", "profile_failed"):
        found[name][0] = True
    found["failed"][0] = True
    table = _table(criteria_tables(found, record), RECOVERY)
    kinds = arrays["kind"]
    assert table.columns == ["criterion"] + [
        f"{kind} ({int(np.sum(kinds[1:] == kind))})" for kind in KINDS
    ] + [f"all ({len(kinds) - 1})"]
    assert table.notes[-1] == (
        "Samples that could not be rebuilt, left out of every row: "
        f"{kinds[0]} 1 of {int(np.sum(kinds == kinds[0]))}, all 1 of "
        f"{len(kinds)}."
    )
    column = record["criteria"].index(NO_TERM.name)
    rest = np.arange(1, len(kinds))
    right = np.all(
        arrays["minimiser"][rest, column] == arrays["truth"][rest], axis=1
    )
    right &= arrays["minimisers"][rest, column] == 1
    assert _row(table, NO_TERM.name)[-1] == f"{right.mean():.3f}"


def test_the_edges_table_says_which_of_equal_minimisers_it_counts(
    criteria_runs,
):
    """The fitted price takes the smaller of two numbers of edges whose
    priced losses are equal, though the graph of the larger comes first
    in the order of enumeration; of two that only tie, the lower loss."""
    _, (arrays, record), _ = criteria_runs
    found = _copy(arrays)
    available = found["available"][0]
    places = np.flatnonzero(available)
    one = np.zeros_like(available)
    one[places[0]] = True
    two = np.zeros_like(available)
    two[places[-2:]] = True
    position = [int(mask_index(graph[available])) for graph in (one, two)]
    assert position[1] < position[0]
    found["profile_graph"][0, 1], found["profile_graph"][0, 2] = one, two
    found["profile"][0] = np.inf
    found["profile"][0, 1], found["profile"][0, 2] = 5.0, 4.0
    members = np.array([0])
    np.testing.assert_array_equal(
        priced_minimisers(found, members, 1.0)[0], one
    )
    found["profile"][0, 2] = 4.0 - 1e-12
    assert tied(np.array([found["profile"][0, 2] + 2.0]), 6.0).all()
    np.testing.assert_array_equal(
        priced_minimisers(found, members, 1.0)[0], two
    )
    table = _table(
        criteria_tables(arrays, record),
        "Collection: mean number of edges of the exact minimisers",
    )
    assert table.notes[0] == (
        "The graph of least loss; of graphs whose losses are equal, a "
        "criterion counts the first in the order of enumeration, while the "
        "fitted price counts the smaller number of edges k of least J + "
        "gamma k and, among the graphs of k edges, the first of least J in "
        "that order."
    )


def _discordant(tables, kind):
    return _table(
        tables,
        f"Collection, {kind}: edges where the stability term and the doubled "
        "price disagree",
    )


def test_the_discordant_table_counts_the_samples_lost_by_a_tie(
    criteria_runs,
):
    """On a sample where both criteria give the truth, the doubled price
    made to tie it loses with its first minimiser the truth: no edge
    differs, and the note says why. On another, its minimiser loses a true
    edge, which the table counts. A sample not rebuilt is counted apart."""
    _, (arrays, record), _ = criteria_runs
    stability = record["criteria"].index(STABILITY.name)
    doubled = record["criteria"].index(DOUBLED.name)
    both = np.ones(len(arrays["row"]), dtype=bool)
    for column in (stability, doubled):
        both &= arrays["minimisers"][:, column] == 1
        both &= np.all(
            arrays["minimiser"][:, column] == arrays["truth"], axis=1
        )
    synthetic = np.flatnonzero(both & (arrays["kind"] == "synthetic"))
    assert len(synthetic) == 4
    tied_row, wrong_row, lost_row = synthetic[:3]
    found = _copy(arrays)
    found["minimisers"][tied_row, doubled] = 2
    edge = int(np.flatnonzero(found["truth"][wrong_row])[0])
    found["minimiser"][wrong_row, doubled, edge] = False
    for name in ("sample_failed", "profile_failed"):
        found[name][lost_row] = True
    found["failed"][lost_row] = True
    total = int(np.sum(arrays["kind"] == "synthetic"))
    table = _discordant(criteria_tables(found, record), "synthetic")
    assert table.rows == [[_edge_name(edge), 1, 0, 0, 0]]
    assert table.notes == [
        "2 samples where only the stability term gives the truth, 0 where "
        f"only the doubled price does, among the {total - 1} of {total - 1} "
        "rebuilt samples where both ran; a sample counts once for each edge "
        "in which the wrong minimiser differs from the truth.",
        "Lost by a tie alone, the first minimiser being the truth tied with "
        "another graph, so that no edge differs: 1 of the samples where only "
        "the stability term gives the truth, 0 of those where only the "
        "doubled price does.",
        "These count samples where both ran, not base samples as the McNemar "
        "table does, which also counts a failed run as a wrong answer.",
        "Samples that could not be rebuilt, left out of every row: synthetic "
        f"1 of {total}.",
    ]
    found["failed"][wrong_row, stability] = True
    table = _discordant(criteria_tables(found, record), "synthetic")
    assert table.rows == [["none", 0, 0, 0, 0]]
    assert table.notes[0].startswith(
        "1 samples where only the stability term gives the truth, 0 where "
        f"only the doubled price does, among the {total - 2} of {total - 1} "
        "rebuilt samples where both ran"
    )


# ---------------------------------------------------------------------
# The digest of the weak-form rows


def _with_rows(sample, child, **changed):
    """A stand-in for ``sample`` whose rows of ``child`` take ``changed``."""
    rows = dict(sample.scorer.rows)
    part = rows[child]
    fields = {"edges": part.edges, "X": part.X, "y": part.y, **changed}
    rows[child] = types.SimpleNamespace(**fields)
    return types.SimpleNamespace(scorer=types.SimpleNamespace(rows=rows))


def test_the_digest_follows_the_weak_form_rows(stored, rebuilt):
    """Two rebuilds of a sample agree; one unit in the last place of one
    entry of a child's terms or target changes the digest, and so does a
    target of the same bytes in another shape, another assignment of the
    columns to edges or another sample."""
    _, collection = stored
    digests = {row: rows_digest(sample) for row, sample in rebuilt.items()}
    assert len(set(digests.values())) == len(digests)
    row = REBUILT[2]
    assert rows_digest(rebuild(sample_task(collection, row))) == digests[row]
    sample = rebuilt[row]
    child, part = sorted(sample.scorer.rows.items())[-1]
    assert rows_digest(_with_rows(sample, child)) == digests[row]
    for name in ("X", "y"):
        values = np.array(getattr(part, name))
        values.flat[-1] = np.nextafter(values.flat[-1], np.inf)
        changed = _with_rows(sample, child, **{name: values})
        assert rows_digest(changed) != digests[row], name
    column = np.asarray(part.y).reshape(-1, 1)
    assert column.tobytes() == np.ascontiguousarray(part.y).tobytes()
    assert np.ndim(part.y) == 1
    assert rows_digest(_with_rows(sample, child, y=column)) != digests[row]
    edges = tuple(reversed(part.edges))
    assert len(edges) > 1
    assert rows_digest(_with_rows(sample, child, edges=edges)) != digests[row]


def test_the_edges_of_a_child_name_it_in_the_digest(rebuilt):
    """eq03 has both children. Their names are not hashed, because the
    edges of a child name it; rows whose edges belong to the other child,
    or that stand for no edge, are refused."""
    sample = rebuilt[REBUILT[1]]
    rows = sample.scorer.rows
    assert set(rows) == {"u", "v"}
    swapped = {"u": rows["v"], "v": rows["u"]}
    stand_in = types.SimpleNamespace(
        scorer=types.SimpleNamespace(rows=swapped)
    )
    with pytest.raises(ValueError, match="rows of u_t stand for edges"):
        rows_digest(stand_in)
    with pytest.raises(ValueError, match=r"stand for edges \(\)"):
        rows_digest(_with_rows(sample, "v", edges=()))


def test_the_criteria_part_stores_the_digest_of_its_rows(
    criteria_runs, stored, monkeypatch
):
    _, (arrays, _), _ = criteria_runs
    _, collection = stored
    for number in (0, len(arrays["row"]) - 1):
        task = sample_task(collection, int(arrays["row"][number]))
        assert arrays["rows_digest"][number] == rows_digest(rebuild(task))

    def broken(key, config):
        raise RuntimeError("no such data")

    monkeypatch.setattr(experiment_equations_criteria, "make_samples", broken)
    config = criteria_config(bases=1, models=("lab09-heat",))
    failed, _ = run_criteria(config, 1)
    assert failed["sample_failed"].all()
    assert failed["rows_digest"].tolist() == [""] * len(failed["row"])
