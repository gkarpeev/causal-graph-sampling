"""Tests of the lumped experiment: collection, conditions, criteria,
reference search, exact minima, the prior learnt from the collection,
tasks and tables."""

import ast
import math
from dataclasses import asdict, replace
from types import SimpleNamespace

import numpy as np
import pytest

from dagselect import (
    experiment_criteria,
    experiment_lumped,
    experiment_lumped_search,
)
from dagselect.exact import ExactMinimum, exact_minimisers
from dagselect.experiment import (
    SCORING,
    SOURCE_ROOT,
    STRUCTURE,
    dataset_digest,
    is_current,
    load_part,
    run_part,
    stream,
)
from dagselect.experiment_criteria import Criterion, scorer_or_refusal
from dagselect.experiment_lumped import (
    CONDITIONS,
    FAMILY,
    MASKS,
    MINIMUM_MEASURES,
    ONE_BODY_EDGES,
    PLAIN_LIMIT,
    PRIOR_MEASURES,
    SELECTION_MEASURES,
    STABLE_LIMIT,
    WITH_PRIOR,
    Collection,
    CollectionConfig,
    ExactConfig,
    ExactRule,
    PriorConfig,
    Reference,
    ScoreTable,
    SelectionConfig,
    against_minimum,
    bodies_of,
    condition_datasets,
    criteria_named,
    criterion_loss,
    edge_charges,
    edge_price,
    edge_prior,
    enumerated_losses,
    enumerated_measures,
    exact_losses,
    exact_outcome,
    exact_task,
    fine_prior_recovers,
    first_lowest,
    fold_of,
    largest_tables,
    lowest_graphs,
    lumped_system,
    mask_space,
    ordered_start,
    planned_minima,
    prior_odds,
    prior_task,
    reading_of,
    reference_search,
    run_collection,
    run_exact,
    run_prior,
    run_selection,
    score_table,
    selection_measures,
    selection_task,
    selects_truth,
    strict_local_minimum,
    table_size,
    training_indices,
    type_probabilities,
)
from dagselect.experiment_lumped_search import (
    AFTER_CLIMB,
    MH_AFTER_CLIMB,
    SEARCH_EXACT,
    SEARCH_MEASURES,
    Run,
    SearchConfig,
    run_method,
    run_search_part,
    run_values,
    search_methods,
    search_task,
)
from dagselect.experiment_lumped_tables import (
    _conditions_note,
    _search_notes,
    calibration_cell,
    collection_tables,
    exact_tables,
    mcnemar_cell,
    mean_cell,
    median_cell,
    prior_tables,
    search_tables,
    selection_tables,
    success_cell,
)
from dagselect.experiment_metrics import (
    TIE_TOLERANCE,
    dag_rows,
    edge_prices,
    enumerated_dags,
    full_space,
    graph_losses,
    local_table,
    minimisers,
    structure_scores,
    tied,
)
from dagselect.experiment_search import (
    GA_CROSSOVER,
    GA_DIFFUSION,
    GREEDY,
    MH_UNIFORM,
    RUNNERS,
    SECOND_METHODS,
    reaches,
)
from dagselect.experiment_tables import markdown
from dagselect.graphs import EdgeSpace, is_acyclic, random_dag
from dagselect.lumped import (
    ALL,
    DAMPER,
    ELECTRICAL,
    LAYERED,
    MECHANICAL,
    NET,
    SPRING,
    STATE,
    random_lumped,
)
from dagselect.moves import neighbours
from dagselect.priors import EdgeProbabilityPrior
from dagselect.scoring import KNOWN, ScoreOptions
from dagselect.search import greedy_search
from dagselect.selection import population_diversity

COLLECTION = Collection()
# The two-body system of the default collection with the smallest local
# table: 14 341 local scores in mask "all".
SMALL_TWO = 1003
# No exact minimum anywhere: the reference search alone.
NEVER = ExactRule(plain=0, stable=0)


def _scorer(dataset, criterion, index, collection=COLLECTION):
    scorer, refusal = scorer_or_refusal(
        dataset,
        criterion.options,
        stream(collection.seed, FAMILY, index, SCORING),
    )
    assert refusal is None
    return scorer


def _dataset(index, collection=COLLECTION, condition=CONDITIONS[0]):
    system, datasets = condition_datasets(collection, index, (condition,))
    return system, datasets[condition.name]


def _text(tables):
    return "\n".join(markdown(table) for table in tables)


def _quiet(_):
    pass


# ----------------------------------------------------------------- collection


def test_each_body_count_keeps_its_own_block_of_indices_and_seeds():
    collection = Collection(systems=((1, 3), (3, 2)))
    assert collection.indices() == [0, 1, 2, 2000, 2001]
    assert collection.indices(3) == [2000, 2001]
    assert [bodies_of(i) for i in collection.indices()] == [1, 1, 1, 3, 3]
    assert [reading_of(i) for i in (0, 1, 2000, 2001)] == [
        MECHANICAL,
        ELECTRICAL,
        MECHANICAL,
        ELECTRICAL,
    ]
    # More systems of one body leave the systems of three bodies as they
    # were: the index, not the position in the list, seeds a system.
    larger = Collection(systems=((1, 7), (3, 2)))
    for index in (2000, 2001):
        one, other = (lumped_system(c, index) for c in (collection, larger))
        assert one.names == other.names
        np.testing.assert_array_equal(one.adjacency, other.adjacency)
        assert one.layout == other.layout


def test_folds_alternate_by_pairs_so_each_holds_both_readings():
    assert [fold_of(i) for i in range(8)] == [0, 0, 1, 1, 0, 0, 1, 1]
    assert [fold_of(1000 + i) for i in range(4)] == [0, 0, 1, 1]
    collection = Collection(systems=((1, 6), (2, 4)))
    assert training_indices(collection, 0) == [2, 3]
    assert training_indices(collection, 3) == [0, 1, 4, 5]
    assert training_indices(collection, 1001) == [1002, 1003]


def test_the_conditions_share_the_rows_of_one_simulation():
    system, datasets = condition_datasets(COLLECTION, 1000)
    every, hidden, nets, hidden_nets = (
        datasets[condition.name] for condition in CONDITIONS
    )
    # A: one noise regime on every node that has parents.
    non_roots = np.flatnonzero(system.adjacency.any(axis=0))
    assert sorted(r.targets for r in every.interventional) == [
        (int(node),) for node in non_roots
    ]
    # C: the observational rows and the regimes on the net forces only,
    # the same rows as in A.
    on_nets = [(int(n),) for n in np.flatnonzero(system.layers == NET)]
    assert sorted(r.targets for r in nets.interventional) == on_nets
    rows = {r.targets: r.samples for r in every.regimes}
    for regime in nets.regimes:
        assert regime.samples is rows[regime.targets]
    # B and D: the same rows with the targets taken away.
    for shown, unknown in ((every, hidden), (nets, hidden_nets)):
        assert len(shown.regimes) == len(unknown.regimes)
        assert unknown.regimes[0] is shown.regimes[0]
        for seen, blind in zip(
            shown.interventional, unknown.interventional, strict=True
        ):
            np.testing.assert_array_equal(blind.samples, seen.samples)
            assert blind.targets == ()
    for dataset in datasets.values():
        assert dataset.space == mask_space(system, ALL)


# ------------------------------------------------------------------ criteria


def _open_mean_price(scorer, system):
    """ln(m_i)/2 averaged over the nodes that can have parents, every node
    but state and drive."""
    return float(edge_prices(scorer)[system.layers != STATE].mean())


def test_one_scorer_serves_both_masks_and_the_price_counts_edges():
    system, datasets = condition_datasets(COLLECTION, 1001, CONDITIONS[:1])
    dataset = datasets[CONDITIONS[0].name]
    layered, every = (mask_space(system, mask) for mask in MASKS)
    plain, priced = criteria_named("pooled", "pooled + γ=ln(m)/2")
    scorer = _scorer(dataset, plain, 1001)
    assert scorer.space == every and layered.size < every.size
    price = _open_mean_price(scorer, system)
    rng = np.random.default_rng(3)
    for space in (layered, every):
        for _ in range(4):
            graph = random_dag(space, rng, 0.2)
            embedded = every.mask(space.adjacency(np.asarray(graph)))
            alone = scorer.loss(embedded)
            assert criterion_loss(plain, scorer, space)(graph) == alone
            assert criterion_loss(priced, scorer, space)(
                graph
            ) == pytest.approx(alone + price * sum(graph), abs=1e-9)
    with pytest.raises(ValueError, match="not part of this experiment"):
        criterion_loss(replace(plain, sparsity="fitted"), scorer, every)


def test_the_doubled_price_is_the_mean_over_nodes_that_can_have_parents():
    system, datasets = condition_datasets(COLLECTION, 1000, CONDITIONS[:1])
    plain, doubled = criteria_named("pooled", "pooled + γ=ln(m)/2")
    scorer = _scorer(datasets[CONDITIONS[0].name], plain, 1000)
    prices = edge_prices(scorer)
    roots = system.layers == STATE
    assert np.all(prices[roots] == 0) and np.all(prices[~roots] > 0)
    # Counted with their price 0, state and drive would lower it.
    assert prices.mean() < prices[~roots].mean()
    assert edge_price(doubled, scorer) == pytest.approx(
        prices[~roots].mean(), rel=1e-15
    )
    assert edge_price(plain, scorer) == 0.0


def test_the_price_of_an_edge_is_the_shared_definition(monkeypatch):
    """The price comes from ``experiment_criteria``, where the random
    family reads it too, not from a copy of its definition here."""
    system, dataset = _dataset(1000)
    plain, doubled = criteria_named("pooled", "pooled + γ=ln(m)/2")
    scorer = _scorer(dataset, plain, 1000)
    space = mask_space(system, ALL)
    graph = space.mask(system.adjacency)
    monkeypatch.setattr(
        experiment_criteria, "mean_edge_price", lambda scorer: 0.375
    )
    assert edge_price(doubled, scorer) == 0.375
    added = criterion_loss(doubled, scorer, space)(graph) - scorer.loss(graph)
    assert added == pytest.approx(0.375 * sum(graph), rel=1e-12)
    charges, constant = edge_charges(doubled, scorer, space)
    assert constant == 0.0
    np.testing.assert_array_equal(
        charges[space.edge_parents, space.edge_children], 0.375
    )


def test_the_regime_likelihood_needs_no_place_of_a_regime():
    """The criteria with a variance by regime score A and B alike; the
    pooled likelihood with one variance does not."""
    system, datasets = condition_datasets(COLLECTION, 1001, CONDITIONS[:2])
    known, hidden = (datasets[c.name] for c in CONDITIONS[:2])
    space = mask_space(system, ALL)
    rng = np.random.default_rng(4)
    graphs = [space.mask(system.adjacency)] + [
        random_dag(space, rng, 0.1) for _ in range(5)
    ]
    for name in ("pooled, variance by regime + γ=ln(m)/2", "pooled"):
        (criterion,) = criteria_named(name)
        a, b = (
            criterion_loss(criterion, _scorer(d, criterion, 1001), space)
            for d in (known, hidden)
        )
        same = [a(graph) == b(graph) for graph in graphs]
        assert all(same) if "regime" in name else not any(same)


def test_the_exact_losses_add_the_doubled_price_per_edge():
    system, datasets = condition_datasets(COLLECTION, 0, CONDITIONS[:1])
    dataset = replace(
        datasets[CONDITIONS[0].name], admissible=system.admissible(LAYERED)
    )
    plain, priced = criteria_named("pooled", "pooled + γ=ln(m)/2")
    scorer = _scorer(dataset, plain, 0)
    dags = enumerated_dags(dataset.space)
    _, alone = exact_losses(plain, scorer, dags)
    _, with_price = exact_losses(priced, scorer, dags)
    np.testing.assert_allclose(
        with_price - alone,
        _open_mean_price(scorer, system) * dags.sum(axis=1),
    )
    rows = np.random.default_rng(5).choice(len(dags), 20, replace=False)
    for row in rows:
        assert alone[row] == pytest.approx(scorer.loss(tuple(dags[row])))


# -------------------------------------------------------------- exact minima


def _graphs(space, system, seed, count=6):
    """The empty graph, the truth and sparse random DAGs of ``space``."""
    rng = np.random.default_rng(seed)
    return [space.empty(), space.mask(system.adjacency)] + [
        random_dag(space, rng, 0.15) for _ in range(count)
    ]


def _learnt_prior(collection, index, system, space):
    prior = edge_prior(system, space, type_probabilities(collection, index))
    # Odds near 1 would hide a wrong sign of the prior.
    assert np.ptp(prior.probabilities) > 0.5
    return prior


def test_a_charged_table_gives_the_loss_of_the_criterion():
    system, dataset = _dataset(SMALL_TWO)
    every = mask_space(system, ALL)
    prior = _learnt_prior(COLLECTION, SMALL_TWO, system, every)
    plain, priced = criteria_named("pooled", "pooled + γ=ln(m)/2")
    scorer = _scorer(dataset, plain, SMALL_TWO)
    table = score_table(every, scorer, None)
    assert table.space == every
    # Mask "layered" reads the table of "all"; the prior is one over the
    # edges of "all".
    cases = (
        (mask_space(system, LAYERED), None),
        (every, None),
        (every, prior),
    )
    for criterion in (plain, priced):
        for space, used in cases:
            charges, constant = edge_charges(criterion, scorer, every, used)
            charged = table.charged(charges)
            loss = criterion_loss(criterion, scorer, space, used)
            for graph in _graphs(space, system, 9):
                assert charged.loss(space, graph) + constant == pytest.approx(
                    loss(graph), rel=1e-12
                )
    with pytest.raises(ValueError, match="not one over these edges"):
        edge_charges(plain, scorer, mask_space(system, LAYERED), prior)


def test_a_large_table_goes_through_fresh_scorers_a_chunk_each(monkeypatch):
    system, dataset = _dataset(SMALL_TWO)
    (criterion,) = criteria_named("pooled")
    space = mask_space(system, LAYERED)
    size = table_size(system, LAYERED)
    whole = score_table(space, _scorer(dataset, criterion, SMALL_TWO), None)
    assert sum(len(t) for t in whole.tables) == size
    chunk = 500
    monkeypatch.setattr(experiment_lumped, "TABLE_CHUNK", chunk)
    made = []

    def fresh():
        made.append(_scorer(dataset, criterion, SMALL_TWO))
        return made[-1]

    own = _scorer(dataset, criterion, SMALL_TWO)
    chunked = score_table(space, own, fresh)
    for one, other in zip(whole.tables, chunked.tables, strict=True):
        np.testing.assert_array_equal(one, other)
    # The task's own scorer keeps none of a large table, and no scorer
    # holds more than a chunk.
    assert own.fit_count == 0
    assert len(made) == math.ceil(size / chunk)
    assert all(0 < scorer.fit_count <= chunk for scorer in made)


def _embedded(space, every, dags):
    """Masks of ``space`` as masks of the larger ``every``."""
    column = {
        edge: k
        for k, edge in enumerate(
            zip(every.edge_parents.tolist(), every.edge_children.tolist())
        )
    }
    found = np.zeros((len(dags), every.size), dtype=bool)
    found[
        :,
        [
            column[edge]
            for edge in zip(
                space.edge_parents.tolist(), space.edge_children.tolist()
            )
        ],
    ] = dags
    return found


@pytest.mark.parametrize("mask", MASKS)
def test_the_exact_minimum_of_a_charged_table_is_the_enumerated_one(mask):
    """One body: every DAG scored from the scorer's own table, against the
    recursion of ``exact`` on the table of mask "all" with the charges;
    the prior is one over the edges of the mask, which in mask "layered"
    are fewer than those of the table."""
    collection = Collection(systems=((1, 4),))
    system, dataset = _dataset(0, collection, CONDITIONS[3])
    every, space = mask_space(system, ALL), mask_space(system, mask)
    truth = space.mask(system.adjacency)
    dags = enumerated_dags(space)
    row = int(dag_rows(dags, truth)[0])
    embedded = _embedded(space, every, dags)
    priors = (None, _learnt_prior(collection, 0, system, space))
    names = ("observational", "pooled", "pooled + γ=ln(m)/2")
    for criterion in criteria_named(*names):
        scorer = _scorer(dataset, criterion, 0, collection)
        table = score_table(every, scorer, None)
        for prior in priors:
            found = exact_outcome(
                criterion, scorer, table, space, truth, prior
            )
            _, losses = exact_losses(criterion, scorer, embedded)
            if prior is not None:
                odds, constant = prior_odds(prior)
                losses = losses + dags @ odds + constant
            best = minimisers(losses)
            assert found["loss"] == pytest.approx(losses.min(), rel=1e-12)
            assert found["minimisers"] == best.sum()
            assert found["among"] == float(best[row])
            assert found["unique"] == float(best[row] and best.sum() == 1)
            for key in ("truth_loss", "truth_table"):
                assert found[key] == pytest.approx(losses[row], rel=1e-12)
            hamming = np.mean(
                [
                    structure_scores(space, graph, truth)["hamming"]
                    for graph in dags[best]
                ]
            )
            assert found["hamming"] == pytest.approx(hamming)
            assert found["edges"] == pytest.approx(
                dags[best].sum(axis=1).mean()
            )


def test_a_prior_over_the_mask_reads_the_wider_table():
    """Mask "layered" with a prior over its 17 edges: on the table of the
    24 edges of "all" the outcome is the one on its own table, and J(truth)
    the one the scorer gives."""
    collection = Collection(systems=((1, 1),))
    system, dataset = _dataset(0, collection)
    every, layered = mask_space(system, ALL), mask_space(system, LAYERED)
    assert (layered.size, every.size) == (17, 24)
    (priced,) = criteria_named("pooled + γ=ln(m)/2")
    scorer = _scorer(dataset, priced, 0, collection)
    prior = EdgeProbabilityPrior(np.linspace(0.1, 0.8, layered.size))
    truth = np.asarray(layered.mask(system.adjacency), dtype=bool)
    loss = criterion_loss(priced, scorer, layered, prior)
    own, wide = (
        exact_outcome(
            priced,
            scorer,
            score_table(space, scorer, None),
            layered,
            truth,
            prior,
        )
        for space in (layered, every)
    )
    assert tied(wide["truth_table"], loss(tuple(truth.tolist())))
    assert own.keys() == wide.keys()
    for key, value in own.items():
        assert wide[key] == pytest.approx(value, rel=1e-12), key


class _TableScorer:
    """Local scores read from a ``ScoreTable``: J(G) is their sum."""

    def __init__(self, table):
        self.table, self.space = table, table.space

    def local(self, node, parents):
        return SimpleNamespace(total=self.table.local(node, parents))

    def loss(self, mask):
        return self.table.loss(self.space, mask)


def _toy_table(both):
    """Local scores on the toy space (0 -> 1, 0 -> 2, 1 -> 2): node 1 reads
    5 without its parent and 1 with it, node 2 reads 5, 4, 1 and ``both``
    for the parents {}, {0}, {1}, {0, 1}. J(truth) = 2 for the truth 0 ->
    1 -> 2; the full graph has 1 + ``both``; every other graph is above 4."""
    tables = (np.array([0.0]), np.array([5.0, 1.0]), np.array([5, 4, 1, both]))
    return ScoreTable(
        _toy_space(), tuple(np.asarray(t, float) for t in tables)
    )


def test_the_truth_is_selected_only_as_the_one_minimiser(monkeypatch):
    truth, full = np.array([True, False, True]), np.array([True, True, True])
    (criterion,) = criteria_named("pooled")

    def outcome(both):
        table = _toy_table(both)
        return exact_outcome(
            criterion, _TableScorer(table), table, table.space, truth
        )

    # The full graph ties the truth: two minimisers, SHD 0 and 1, 2 and 3
    # edges.
    tie = outcome(1.0)
    assert tie["loss"] == 2.0 and tie["minimisers"] == 2
    assert tie["among"] == 1 and tie["unique"] == 0
    assert tie["hamming"] == 0.5 and tie["edges"] == 2.5
    alone = outcome(1.5)
    assert alone["minimisers"] == 1 and alone["unique"] == 1
    assert alone["hamming"] == 0 and alone["edges"] == 2
    apart = outcome(0.5)
    assert apart["loss"] == 1.5 and apart["minimisers"] == 1
    assert apart["among"] == 0 and apart["unique"] == 0
    assert apart["hamming"] == 1 and apart["edges"] == 3
    # A list without the truth where J(truth) ties the least J: the
    # enumerator lost a DAG, which no count may hide.
    lost = ExactMinimum(2.0, full[None, :], 0)
    monkeypatch.setattr(
        experiment_lumped, "exact_minimisers", lambda *a, **k: lost
    )
    with pytest.raises(ArithmeticError, match="ties the least J 2.0, but"):
        outcome(1.0)


def test_the_minimisers_are_the_listed_graphs_that_tie_the_least_loss():
    """One candidate edge 0 -> 1 with J(empty) = 1 and J(edge) =
    1.0000000010000003: 1.0000000003e-9 above, past the tolerance 1e-9 of
    ``tied`` but within the margin the enumerator allows for the rounding
    of its sums, so the list holds both graphs. The minimisers are those
    that tie: the empty graph alone, whichever graph is the truth."""
    space = EdgeSpace.from_admissible(np.array([[0, 1], [0, 0]], dtype=bool))
    second = 1.0000000010000003
    table = ScoreTable(space, (np.array([0.0]), np.array([1.0, second])))
    listed = exact_minimisers(space, table.local, tolerance=TIE_TOLERANCE)
    assert len(listed.masks) == 2 and not tied(second, 1.0)
    (criterion,) = criteria_named("pooled")
    for truth, among in ((False, 1.0), (True, 0.0)):
        found = exact_outcome(
            criterion, _TableScorer(table), table, space, np.array([truth])
        )
        assert found["loss"] == 1.0 and found["minimisers"] == 1
        assert found["among"] == among and found["unique"] == among
        # The empty graph against the truth.
        assert found["hamming"] == float(truth) and found["edges"] == 0
    # The least J is that of the minimisers summed in the order of the
    # table, node by node: on four nodes with local(i, S) = a_i + 10 |S|,
    # a = (0.1, 0.1, 0.1, 0.3), the recursion's own sum is 0.6.
    space = full_space(4)
    weights = (0.1, 0.1, 0.1, 0.3)
    table = ScoreTable(
        space,
        tuple(
            np.array([a + 10 * code.bit_count() for code in range(8)])
            for a in weights
        ),
    )
    empty = np.zeros(space.size, dtype=bool)
    found = exact_outcome(criterion, _TableScorer(table), table, space, empty)
    assert found["loss"] == 0.1 + 0.1 + 0.1 + 0.3 != 0.6
    assert found["minimisers"] == 1 and found["unique"] == 1


@pytest.mark.parametrize("step", [1.3e-9, 1.8e-9])
def test_the_minimisers_and_the_search_decide_a_tie_on_one_loss(step):
    """One candidate edge 0 -> 1 with the prior 1/2: odds 0 and -ln p(G) =
    ln 2 for both graphs, so J(empty) = 1 + ln 2 and J(edge) = 1 + step +
    ln 2. A tie is a gap of at most 1e-9 max(1, |J|), 1.69e-9 here: 1.3e-9
    ties and 1.8e-9 does not. J without the constant would draw the line
    at 1e-9, below both."""
    space = EdgeSpace.from_admissible(np.array([[0, 1], [0, 0]], dtype=bool))
    table = ScoreTable(space, (np.array([0.0]), np.array([1.0, 1.0 + step])))
    scorer = _TableScorer(table)
    (criterion,) = criteria_named("pooled")
    prior = EdgeProbabilityPrior(np.array([0.5]))
    truth = np.array([True])
    least = 1.0 + math.log(2.0)
    tie = step <= 1e-9 * least
    outcome = exact_outcome(criterion, scorer, table, space, truth, prior)
    assert outcome["loss"] == pytest.approx(least, rel=1e-15)
    assert outcome["minimisers"] == 1 + tie
    assert outcome["among"] == float(tie) and outcome["unique"] == 0.0
    searched = criterion_loss(criterion, scorer, space, prior)((True,))
    assert searched == pytest.approx(least + step, rel=1e-15)
    assert against_minimum(0, "v", outcome, searched)["reached"] == tie
    # One body, every DAG enumerated: the same tie, so both graphs or the
    # empty one alone are the minimisers.
    dags = enumerated_dags(space)
    losses = enumerated_losses(criterion, scorer, dags, prior)
    found = enumerated_measures(losses, dags, truth, space)
    assert found["edges"] == (0.5 if tie else 0.0)


def test_a_loss_below_the_exact_minimum_is_an_error_naming_the_system():
    outcome = {"loss": 10.0, "truth_loss": 12.0, "truth_table": 12.0}
    alone = against_minimum(1000, "v", outcome)
    assert alone["gap"] == 2.0 and np.isnan(alone["reached"])
    assert against_minimum(1000, "v", outcome, 10.0 + 1e-12)["reached"] == 1
    assert against_minimum(1000, "v", outcome, 11.0)["reached"] == 0
    with pytest.raises(RuntimeError, match="System 1000, v: the search"):
        against_minimum(1000, "v", outcome, 9.0)
    below = {"loss": 10.0, "truth_loss": 9.0, "truth_table": 9.0}
    with pytest.raises(RuntimeError, match=r"System 7, v: J\(truth\) at"):
        against_minimum(7, "v", below)
    apart = {"loss": 10.0, "truth_loss": 12.0, "truth_table": 12.5}
    with pytest.raises(RuntimeError, match="from the local table"):
        against_minimum(1000, "v", apart)


def test_the_rule_takes_a_body_count_whole_by_its_largest_table():
    collection = Collection(systems=((2, 4),))
    sizes = [
        table_size(lumped_system(collection, index), LAYERED)
        for index in collection.indices()
    ]
    largest = max(sizes)
    assert min(sizes) < largest
    plain, stable = (
        c.options for c in criteria_named("pooled", "pooled + W λ=1")
    )
    at = ExactRule(plain=largest, stable=0)
    assert at.applies(collection, 2, LAYERED, plain)
    assert not at.applies(collection, 2, LAYERED, stable)
    # The smaller systems fit the lower limit but go with their group.
    below = ExactRule(plain=largest - 1, stable=largest)
    assert not below.applies(collection, 2, LAYERED, plain)
    assert below.applies(collection, 2, LAYERED, stable)
    config = SelectionConfig(
        collection=collection,
        criteria=criteria_named("pooled", "pooled + W λ=1"),
        exact=at,
    )
    for index in collection.indices():
        np.testing.assert_array_equal(
            planned_minima(config, index), [[True, False], [False, False]]
        )


def test_the_default_limits_split_the_collection_as_planned():
    """Criteria part: two bodies exact in both masks without the stability
    term and in mask "layered" with it, three bodies in mask "layered"
    without it. Search parts, mask "all": two bodies with and without it,
    three bodies neither."""
    plain, stable = (
        c.options for c in criteria_named("pooled", "pooled + W λ=1")
    )
    rule = SelectionConfig().exact
    collection = SelectionConfig().collection
    taken = {
        (bodies, mask, options == stable)
        for bodies in (2, 3)
        for mask in MASKS
        for options in (plain, stable)
        if rule.applies(collection, bodies, mask, options)
    }
    assert taken == {
        (2, LAYERED, False),
        (2, ALL, False),
        (2, LAYERED, True),
        (3, LAYERED, False),
    }
    assert rule == ExactRule(PLAIN_LIMIT, STABLE_LIMIT)
    assert PriorConfig().exact == rule
    search = SearchConfig(methods=(MH_UNIFORM,))
    assert search.exact == SEARCH_EXACT
    taken = {
        (bodies, options == stable)
        for bodies in (2, 3)
        for options in (plain, stable)
        if SEARCH_EXACT.applies(search.collection, bodies, ALL, options)
    }
    assert taken == {(2, False), (2, True)}
    assert largest_tables(collection)[3, LAYERED] <= PLAIN_LIMIT


# --------------------------------------------------------- reference search


def _acyclic(space, graph):
    return is_acyclic(space.adjacency(np.asarray(graph, dtype=bool)))


@pytest.mark.parametrize("index", [1000, 2001])
def test_a_full_start_runs_forward_in_one_order_roots_first(index):
    system = lumped_system(COLLECTION, index)
    rng = np.random.default_rng(6)
    layered = mask_space(system, LAYERED)
    for _ in range(3):
        # Every layered edge runs up the layers: the full layered DAG.
        assert all(ordered_start(layered, system.layers, rng, True))
    space = mask_space(system, ALL)
    candidate = space.adjacency(np.ones(space.size, dtype=bool))
    both = candidate & candidate.T
    from_roots = candidate & (system.layers == STATE)[:, None]
    for _ in range(5):
        graph = ordered_start(space, system.layers, rng, False)
        adjacency = space.adjacency(np.asarray(graph))
        assert _acyclic(space, graph)
        np.testing.assert_array_equal(adjacency[from_roots], True)
        np.testing.assert_array_equal((adjacency | adjacency.T)[both], True)


def _toy_space():
    return EdgeSpace.from_admissible(
        np.array([[0, 1, 1], [0, 0, 1], [0, 0, 0]], dtype=bool)
    )


def _distance_to(target):
    target = np.asarray(target, dtype=bool)
    return lambda graph: float(np.sum(np.asarray(graph) != target))


EMPTY, FULL = (False, False, False), (True, True, True)


def _two_minima(empty, full):
    """A loss on the toy space with local minima at the empty and at the
    full graph and every other graph far above both."""
    depth = {EMPTY: empty, FULL: full}
    return lambda graph: depth.get(tuple(bool(e) for e in graph), 9.0)


def _toy_reference(loss):
    """The reference search on the toy space from the empty graph and one
    ordered start, which the layers 0 < 1 < 2 make the full graph."""
    config = SelectionConfig(
        collection=Collection(systems=((2, 1),)), ordered=1, restarts=0
    )
    layers = np.arange(3)
    return reference_search(config, 1000, _toy_space(), LAYERED, layers, loss)


def test_the_reference_search_keeps_the_deepest_descent():
    loss = _two_minima(empty=1.0, full=0.0)
    found = _toy_reference(loss)
    assert found.graph == FULL and found.loss == 0.0
    # Each start keeps its own minimum: the effort is the sum of both.
    descents = [
        greedy_search(_toy_space(), loss, start=start)
        for start in (EMPTY, FULL)
    ]
    assert [d.best[0] for d in descents] == [EMPTY, FULL]
    assert found.evaluations == sum(d.trace.evaluations for d in descents)
    # The empty start alone finds the deeper minimum the other way round.
    found = _toy_reference(_two_minima(empty=0.0, full=1.0))
    assert found.graph == EMPTY and found.loss == 0.0


def test_the_reference_search_starts_from_the_empty_graph_first():
    # Two equal minima: the first descent keeps its graph, and both are
    # at the lowest loss, where the search cannot choose.
    found = _toy_reference(_two_minima(empty=0.0, full=0.0))
    assert found.graph == EMPTY
    np.testing.assert_array_equal(found.lowest, [EMPTY, FULL])
    measures = selection_measures(
        _toy_space(), _two_minima(0.0, 0.0), np.array(EMPTY), found
    )
    assert measures["exact"] == 0.0 and measures["ties"] == 2.0
    assert measures["hamming"] == 0.0


def test_the_reference_selects_the_first_graph_at_its_lowest_loss():
    """The second descent ends at the full graph, lower by a rounding than
    the empty graph where the first ends: the two tie, so the selected
    graph is the empty one, met first, and the loss is the lowest. Against
    the truth (1, 0, 1) the empty graph has SHD 2 and no edge; the full
    graph, the arg-min, would have SHD 1 and 3 edges."""
    loss = _two_minima(empty=1.0, full=1.0 - 1e-12)
    found = _toy_reference(loss)
    assert found.graph == EMPTY and found.loss == 1.0 - 1e-12
    np.testing.assert_array_equal(found.lowest, [EMPTY, FULL])
    truth = np.array([True, False, True])
    measures = selection_measures(_toy_space(), loss, truth, found)
    assert measures["hamming"] == 2.0 and measures["edges"] == 0.0
    assert measures["ties"] == 2.0 and measures["exact"] == 0.0


def test_a_search_selects_the_truth_only_as_its_one_lowest_graph():
    """With two graphs at the lowest loss the first evaluated is the order
    of the search, so neither counts as selected, in either order."""
    truth = (True, False, True)
    masks = np.array([EMPTY, truth, FULL])
    # Equal, and equal up to rounding (``tied``).
    for losses in ([3.0, 1.0, 1.0], [3.0, 1.0, 1.0 + 1e-12]):
        for order in ([0, 1, 2], [0, 2, 1]):
            lowest = lowest_graphs(masks[order], np.array(losses)[order])
            assert len(lowest) == 2 and not selects_truth(lowest, truth)
    lowest = lowest_graphs(masks, [3.0, 1.0, 1.5])
    assert len(lowest) == 1 and selects_truth(lowest, truth)
    assert not selects_truth(lowest_graphs(masks, [3.0, 1.5, 1.0]), truth)
    # A graph that two descents evaluated counts once.
    lowest = lowest_graphs(masks[[1, 1, 0]], [1.0, 1.0, 3.0])
    assert len(lowest) == 1 and selects_truth(lowest, truth)


def test_a_strict_local_minimum_has_no_lower_or_equal_neighbour():
    space, target = _toy_space(), (True, False, True)
    distance = _distance_to(target)
    assert strict_local_minimum(space, distance, target)
    assert not strict_local_minimum(space, distance, (False, False, True))
    assert not strict_local_minimum(space, lambda graph: 1.0, target)
    # A neighbour within the tolerance of ``tied`` is a tie.
    nearly = lambda graph: 5.0 + 1e-13 * distance(graph)  # noqa: E731
    assert not strict_local_minimum(space, nearly, target)


def test_selection_measures_compare_the_selected_graph_with_the_truth():
    space, truth = _toy_space(), (True, False, True)
    full = (True, True, True)
    # The criterion prefers the full graph: a gap, no search failure.
    prefers_full = _distance_to(full)
    found = selection_measures(
        space, prefers_full, truth, Reference(full, 0.0, 7, np.array([full]))
    )
    assert found["gap"] == 1.0 and found["search_failure"] == 0.0
    assert found["exact"] == 0.0 and found["hamming"] == 1.0
    assert found["edges"] == 3.0 and found["evaluations"] == 7.0
    assert found["strict_minimum"] == 0.0 and found["ties"] == 1.0
    # The truth below the selected graph: a failure of the search.
    prefers_truth = _distance_to(truth)
    found = selection_measures(
        space, prefers_truth, truth, Reference(full, 1.0, 7, np.array([full]))
    )
    assert found["gap"] == -1.0 and found["search_failure"] == 1.0
    assert found["strict_minimum"] == 1.0
    alone = Reference(truth, 0.0, 7, np.array([truth]))
    found = selection_measures(space, prefers_truth, truth, alone)
    assert found["exact"] == 1.0 and found["gap"] == 0.0
    assert found["search_failure"] == 0.0
    # The best graph is the truth, but another ties it: not selected.
    shared = Reference(truth, 0.0, 7, np.array([truth, full]))
    found = selection_measures(space, prefers_truth, truth, shared)
    assert found["exact"] == 0.0 and found["ties"] == 2.0
    assert found["hamming"] == 0.0


# --------------------------------------------------------------------- prior


def test_the_type_prior_adds_one_half_to_present_and_to_absent_edges():
    collection = Collection(systems=((2, 4),))
    present, candidates = np.zeros((4, 4)), np.zeros((4, 4))
    for other in (1002, 1003):
        system = lumped_system(collection, other)
        for parent, child in zip(
            *np.nonzero(system.admissible(ALL)), strict=True
        ):
            kind = system.layers[parent], system.layers[child]
            candidates[kind] += 1
            present[kind] += system.adjacency[parent, child]
    found = type_probabilities(collection, 1000)
    np.testing.assert_allclose(found, (present + 0.5) / (candidates + 1))
    system = lumped_system(collection, 1000)
    space = mask_space(system, ALL)
    prior = edge_prior(system, space, found)
    layers = system.layers
    np.testing.assert_array_equal(
        prior.probabilities,
        found[layers[space.edge_parents], layers[space.edge_children]],
    )


@pytest.mark.parametrize("index", [1000, 2000])
def test_the_roles_of_the_fine_types_follow_the_node_names(index):
    system = lumped_system(COLLECTION, index)
    roles = experiment_lumped._roles(system)
    first = {
        "position": "q",
        "velocity": "v",
        "drive": "f",
        "spring wall": "s",
        "spring coupling": "s",
        "damper wall": "d",
        "damper coupling": "d",
        "net": "F",
        "acceleration": "a",
    }
    assert len(roles) == system.node_count
    for name, (role, bodies) in zip(system.names, roles, strict=True):
        assert name.startswith(first[role]), (name, role)
        if role not in ("drive",):
            assert {int(digit) - 1 for digit in name[1:]} == bodies


def test_the_fine_prior_needs_every_type_seen_and_on_the_right_side(
    monkeypatch,
):
    seen = {
        2: [(("a", "b", True), True), (("c", "d", False), False)],
        3: [(("a", "b", True), True), (("c", "d", False), False)],
    }
    tests = {
        0: [(("a", "b", True), True), (("c", "d", False), False)],
        1: [(("a", "b", True), True), (("e", "f", True), False)],
    }
    monkeypatch.setattr(experiment_lumped, "lumped_system", lambda c, i: i)
    monkeypatch.setattr(
        experiment_lumped, "fine_types", lambda i: {**seen, **tests}[i]
    )
    collection = Collection(systems=((1, 4),))
    assert fine_prior_recovers(collection, 0)
    # A type never seen in training has probability 1/2: a miss.
    assert not fine_prior_recovers(collection, 1)
    tests[0] = [(("a", "b", True), False), (("c", "d", False), False)]
    assert not fine_prior_recovers(collection, 0)
    tests[0] = [(("a", "b", True), True), (("c", "d", False), True)]
    assert not fine_prior_recovers(collection, 0)


def test_the_enumerated_losses_with_a_prior_are_the_searched_ones():
    """The constant of the prior included: a tie is decided relative to
    |J|, so the enumerated path must read the J the search reads."""
    collection = Collection(systems=((1, 4),))
    system, dataset = _dataset(0, collection)
    space = mask_space(system, ALL)
    prior = _learnt_prior(collection, 0, system, space)
    _, constant = prior_odds(prior)
    # Far above the tolerance of the comparison below.
    assert constant > 1.0
    dags = enumerated_dags(space)
    rows = np.random.default_rng(10).choice(len(dags), 300, replace=False)
    for criterion in criteria_named("pooled", "pooled + γ=ln(m)/2"):
        scorer = _scorer(dataset, criterion, 0, collection)
        enumerated = enumerated_losses(criterion, scorer, dags, prior)
        loss = criterion_loss(criterion, scorer, space, prior)
        searched = np.array([loss(tuple(dags[row])) for row in rows])
        np.testing.assert_allclose(
            searched, enumerated[rows], rtol=1e-12, atol=0
        )


def test_the_odds_of_a_tiny_edge_probability_are_finite():
    """The prior accepts p = 1e-310, though (1 - p) / p overflows: its
    odds are -ln(1e-310) = 310 ln 10 = 713.80, and every graph is charged
    what the prior itself charges it. A probability outside (0, 1),
    which the prior refuses, has no finite odds: refused here too."""
    prior = EdgeProbabilityPrior(np.array([1e-310, 0.5, 0.2]))
    odds, constant = prior_odds(prior)
    np.testing.assert_allclose(
        odds, [310 * math.log(10), 0.0, math.log(4)], rtol=1e-12, atol=1e-12
    )
    # The empty graph: -ln(1 - 1e-310) - ln 0.5 - ln 0.8.
    assert constant == pytest.approx(math.log(2) - math.log(0.8))
    for mask in ([1, 1, 1], [1, 0, 1], [0, 1, 0], [0, 0, 0]):
        present = np.array(mask, dtype=bool)
        assert odds @ present + constant == pytest.approx(prior(present))
    with pytest.raises(ValueError, match="without finite odds: \\[0.0\\]"):
        prior_odds(SimpleNamespace(probabilities=np.array([0.5, 0.0])))


def test_a_tie_at_the_minimum_does_not_select_the_truth():
    space = _toy_space()
    dags = enumerated_dags(space)
    truth, other = (True, False, True), (True, True, True)
    at = {g: int(dag_rows(dags, g)[0]) for g in (truth, other)}
    losses = np.full(len(dags), 5.0)
    losses[at[truth]] = losses[at[other]] = 1.0
    found = enumerated_measures(losses, dags, truth, space)
    assert found["exact"] == 0.0 and found["gap"] == 0.0
    assert found["hamming"] == 0.5 and found["edges"] == 2.5
    losses[at[other]] = 1.5
    found = enumerated_measures(losses, dags, truth, space)
    assert found["exact"] == 1.0 and found["hamming"] == 0.0
    losses[at[other]] = 0.5
    found = enumerated_measures(losses, dags, truth, space)
    assert found["exact"] == 0.0 and found["gap"] == 0.5
    # The same rule on more bodies, where the recursion lists the ties.
    tie = {"loss": 1.0, "truth_loss": 1.0, "truth_table": 1.0}
    tie.update(minimisers=2.0, among=1.0, unique=0.0, hamming=0.5, edges=2.5)
    found = experiment_lumped._prior_measures(1000, "v", tie)
    assert found["exact"] == 0.0 and found["gap"] == 0.0
    assert found["hamming"] == 0.5 and found["search_failure"] == 0.0


@pytest.mark.parametrize("systems, index", [((1, 4), 0), ((2, 4), SMALL_TWO)])
def test_the_prior_part_applies_the_prior(systems, index):
    """One body: every DAG enumerated; two bodies: the exact minimum of
    the charged table. On these systems the prior makes the truth the only
    minimiser in condition A, where without it it is not."""
    collection = Collection(systems=(systems,))
    (criterion,) = criteria_named("pooled")
    condition = CONDITIONS[0]
    config = PriorConfig(
        collection=collection, conditions=(condition,), criteria=(criterion,)
    )
    result = prior_task(config, index)
    assert not result.failures
    system, dataset = _dataset(index, collection, condition)
    space = mask_space(system, ALL)
    truth = space.mask(system.adjacency)
    scorer = _scorer(dataset, criterion, index, collection)
    prior = edge_prior(system, space, type_probabilities(collection, index))
    if bodies_of(index) == 1:
        expected = [
            experiment_lumped._enumerated_with_prior(
                criterion, scorer, used, truth
            )
            for used in (None, prior)
        ]
    else:
        table = score_table(space, scorer, None)
        expected = [
            experiment_lumped._prior_measures(
                index,
                "",
                exact_outcome(criterion, scorer, table, space, truth, used),
            )
            for used in (None, prior)
        ]
    found = [
        {name: result.values[name][0, 0, p] for name in PRIOR_MEASURES}
        for p in range(len(WITH_PRIOR))
    ]
    assert found == expected
    # Without this the test could not tell the prior from none.
    assert expected[0] != expected[1]


# --------------------------------------------------------------------- tasks


def _part_configs():
    """Every part of the family on collections with both readings and,
    where the part takes them, two sizes; failures injected below keep the
    searches out."""
    (pooled,) = criteria_named("pooled")
    one = dict(conditions=CONDITIONS[:1], criteria=(pooled,))
    return {
        "collection": (
            CollectionConfig(Collection(systems=((1, 2), (2, 2)))),
            run_collection,
        ),
        "exact": (
            ExactConfig(
                collection=Collection(systems=((1, 2),)), sampled=(), **one
            ),
            run_exact,
        ),
        "criteria": (
            SelectionConfig(
                collection=Collection(systems=((2, 2), (3, 2))),
                exact=NEVER,
                **one,
            ),
            run_selection,
        ),
        "prior": (
            PriorConfig(
                collection=Collection(systems=((1, 2), (2, 2))),
                exact=NEVER,
                **one,
            ),
            run_prior,
        ),
        "search": (
            _search_config(
                collection=Collection(systems=((2, 2), (3, 2))),
                budgets=((2, 256), (3, 256)),
            ),
            run_search_part,
        ),
    }


def _refused(*args):
    raise FloatingPointError("injected")


@pytest.mark.parametrize(
    "part, dataset_fails",
    [("collection", False)]
    + [
        (part, fails)
        for part in ("exact", "criteria", "prior", "search")
        for fails in (False, True)
    ],
)
def test_every_part_stores_the_identity_of_its_systems(
    part, dataset_fails, monkeypatch
):
    """The collection part builds no dataset, so it has no failed one."""
    monkeypatch.setattr(experiment_lumped, "_selection_variant", _refused)
    monkeypatch.setattr(experiment_lumped_search, "reference_search", _refused)
    if dataset_fails:
        for module in (experiment_lumped, experiment_lumped_search):
            monkeypatch.setattr(module, "condition_datasets", _refused)
    config, compute = _part_configs()[part]
    arrays, record = compute(config, 1)
    indices = config.collection.indices()
    np.testing.assert_array_equal(arrays["index"], indices)
    np.testing.assert_array_equal(
        arrays["bodies"], [bodies_of(index) for index in indices]
    )
    np.testing.assert_array_equal(
        arrays["electrical"],
        [reading_of(index) == ELECTRICAL for index in indices],
    )
    assert set(arrays["electrical"].tolist()) == {False, True}
    if dataset_fails:
        assert {item["variant"] for item in record["failures"]} == {"dataset"}


def test_a_system_without_datasets_stores_no_answer_of_the_fine_prior(
    monkeypatch,
):
    """A stored False would read as a miss of the prior."""
    monkeypatch.setattr(experiment_lumped, "condition_datasets", _refused)
    config = PriorConfig(
        collection=Collection(systems=((2, 2),)),
        conditions=CONDITIONS[:1],
        criteria=criteria_named("pooled"),
        exact=NEVER,
    )
    values = prior_task(config, 1000).values
    assert values["digest"][0] == "" and values["failed"].all()
    assert np.isnan(values["fine_prior_recovers"])
    assert np.isnan(values["probabilities"]).all()


def test_the_exact_part_refuses_a_one_body_system_of_another_size(
    monkeypatch,
):
    def two_bodies(collection, index):
        return random_lumped(
            2,
            stream(collection.seed, FAMILY, index, STRUCTURE),
            domain=reading_of(index),
        )

    monkeypatch.setattr(experiment_lumped, "lumped_system", two_bodies)
    config = ExactConfig(
        collection=Collection(systems=((1, 1),)),
        conditions=CONDITIONS[:1],
        criteria=criteria_named("pooled"),
        sampled=(),
    )
    with pytest.raises(ValueError, match="has other candidates"):
        exact_task(config, 0)


@pytest.mark.parametrize("exact", [ExactRule(), NEVER])
def test_the_prior_part_without_a_prior_repeats_the_criteria_part(exact):
    settings = dict(
        collection=Collection(systems=((2, 4),)),
        conditions=CONDITIONS[:1],
        criteria=criteria_named("pooled", "pooled + γ=ln(m)/2"),
        exact=exact,
    )
    selection = selection_task(SelectionConfig(**settings), SMALL_TWO)
    prior = prior_task(PriorConfig(**settings), SMALL_TWO)
    assert not selection.failures and not prior.failures
    w, without = MASKS.index(ALL), WITH_PRIOR.index("without prior")
    planned = selection.values["minimum_planned"][:, :, w]
    np.testing.assert_array_equal(
        prior.values["minimum_planned"][:, :, without], planned
    )
    assert planned.all() == (exact != NEVER) and planned.all() == planned.any()
    # The exact minimiser where it is planned, else the searched graph.
    stored = {"exact": "unique", "hamming": "hamming", "edges": "edges"}
    stored["gap"] = "gap"
    for name in PRIOR_MEASURES:
        if not planned.any():
            expected = selection.values[name][:, :, w]
        elif name in stored:
            expected = selection.values[f"minimum_{stored[name]}"][:, :, w]
        else:
            expected = np.zeros(planned.shape)
        np.testing.assert_array_equal(
            prior.values[name][:, :, without], expected
        )


def test_the_criteria_part_puts_the_exact_minimum_next_to_the_search(
    monkeypatch,
):
    criteria = criteria_named("pooled", "pooled + γ=ln(m)/2")
    settings = dict(
        collection=Collection(systems=((2, 4),)),
        conditions=CONDITIONS[:1],
        criteria=criteria,
    )
    tables = []
    original = experiment_lumped.score_table

    def counted(space, scorer, fresh):
        tables.append(scorer.options)
        return original(space, scorer, fresh)

    monkeypatch.setattr(experiment_lumped, "score_table", counted)
    values = selection_task(SelectionConfig(**settings), SMALL_TWO).values
    # One table for both criteria and both masks.
    assert tables == [criteria[0].options]
    assert values["minimum_planned"].all()
    assert not values["minimum_failed"].any()
    for name in MINIMUM_MEASURES:
        assert not np.isnan(values[f"minimum_{name}"]).any(), name
    least = values["minimum_loss"]
    truth = least + values["minimum_gap"]
    selected = truth - values["gap"]
    at_least = np.array(
        [
            bool(tied(one, other))
            for one, other in zip(selected.ravel(), least.ravel(), strict=True)
        ]
    ).reshape(least.shape)
    assert np.all((selected > least) | at_least)
    np.testing.assert_array_equal(values["minimum_reached"] == 1, at_least)
    # The exact minimum changes nothing of the search.
    searched = selection_task(
        SelectionConfig(**settings, exact=NEVER), SMALL_TWO
    ).values
    assert len(tables) == 1
    assert not searched["minimum_planned"].any()
    for name in MINIMUM_MEASURES:
        assert np.isnan(searched[f"minimum_{name}"]).all()
    for name in SELECTION_MEASURES:
        np.testing.assert_array_equal(searched[name], values[name])


def _raised_minimum(module, monkeypatch):
    """``exact_outcome`` of ``module`` with the minimum far above every
    graph a search can find and J(truth) above it."""
    original = module.exact_outcome

    def raised(*args):
        found = original(*args)
        return {
            **found,
            "loss": found["loss"] + 1e6,
            "truth_loss": found["truth_loss"] + 2e6,
            "truth_table": found["truth_table"] + 2e6,
        }

    monkeypatch.setattr(module, "exact_outcome", raised)


def test_a_failed_exact_minimum_is_counted_and_leaves_the_search(
    monkeypatch,
):
    monkeypatch.setattr(experiment_lumped, "exact_outcome", _refused)
    config = SelectionConfig(
        collection=Collection(systems=((2, 4),)),
        conditions=CONDITIONS[:1],
        criteria=criteria_named("pooled"),
    )
    result = selection_task(config, SMALL_TWO)
    assert [failure.variant for failure in result.failures] == [
        f"exact minimum: pooled | {CONDITIONS[0].name} | {mask}"
        for mask in MASKS
    ]
    values = result.values
    assert values["minimum_planned"].all() and values["minimum_failed"].all()
    for name in MINIMUM_MEASURES:
        assert np.isnan(values[f"minimum_{name}"]).all()
    assert not values["failed"].any()
    for name in SELECTION_MEASURES:
        assert not np.isnan(values[name]).any()


def test_a_search_below_the_exact_minimum_stops_the_criteria_part(
    monkeypatch,
):
    _raised_minimum(experiment_lumped, monkeypatch)
    config = SelectionConfig(
        collection=Collection(systems=((2, 4),)),
        conditions=CONDITIONS[:1],
        criteria=criteria_named("pooled"),
    )
    with pytest.raises(RuntimeError, match=f"System {SMALL_TWO}, pooled"):
        selection_task(config, SMALL_TWO)


def test_the_observational_criterion_ignores_the_regimes():
    config = SelectionConfig(
        collection=Collection(systems=((2, 1),)),
        conditions=(CONDITIONS[0], CONDITIONS[3]),
        criteria=criteria_named("observational"),
    )
    result = selection_task(config, 1000)
    assert not result.failures
    assert result.values["minimum_planned"].all()
    names = SELECTION_MEASURES + tuple(
        f"minimum_{name}" for name in MINIMUM_MEASURES
    )
    for name in names:
        found = result.values[name]
        np.testing.assert_array_equal(found[:, 0], found[:, 1])


def test_two_workers_give_what_one_gives():
    config = SelectionConfig(
        collection=Collection(systems=((2, 2),)),
        conditions=CONDITIONS[1:2],
        criteria=criteria_named("pooled", "pooled + W λ=1"),
        exact=ExactRule(stable=0),
    )
    one, record_one = run_selection(config, 1)
    two, record_two = run_selection(config, 2)
    assert one["minimum_planned"][:, 0].all()
    assert not one["minimum_planned"][:, 1].any()
    assert record_one == record_two
    assert one.keys() == two.keys()
    for name in one:
        np.testing.assert_array_equal(one[name], two[name])


def test_a_failed_variant_is_counted_and_marked_in_the_tables(
    tmp_path, monkeypatch
):
    config = SelectionConfig(
        collection=Collection(systems=((2, 2),)),
        conditions=CONDITIONS[:1],
        criteria=criteria_named("pooled", "pooled + W λ=1"),
        exact=ExactRule(stable=0),
    )
    original = experiment_lumped._selection_variant

    def broken(config, index, criterion, *rest):
        if criterion.name == "pooled + W λ=1" and index == 1001:
            raise FloatingPointError("injected")
        return original(config, index, criterion, *rest)

    monkeypatch.setattr(experiment_lumped, "_selection_variant", broken)
    run_part(tmp_path, "part", config, run_selection, 1, _quiet)
    assert is_current(tmp_path, "part", config)
    arrays, record = load_part(tmp_path, "part", config)
    assert arrays["failed"].sum() == len(MASKS)
    assert arrays["failed"][1, 1].all() and not arrays["failed"][0].any()
    assert len(record["failures"]) == len(MASKS)
    assert all("injected" in item["cause"] for item in record["failures"])
    tables = selection_tables(arrays, record)
    text = _text(tables)
    for mask in MASKS:
        rows, table = _rows(
            tables, f"2 bodies, mask {mask}: the selected graph"
        )
        row = dict(
            zip(table.columns, rows["pooled + W λ=1", "A"], strict=True)
        )
        assert row["outcome"] == "search"
        # The failed run is a miss of the share and out of the means.
        assert row["selected = truth"].endswith(" [1 failed]")
        assert row["search: selected = truth"].endswith(" [1 failed]")
        assert row["SHD"].endswith(" [1]")
    assert "FloatingPointError: injected" in text


# -------------------------------------------------------------------- tables


def test_mean_cell_marks_partial_rows_and_refuses_missing_values():
    ran = np.array([True, True, False])
    assert mean_cell([1.0, 0.0, np.nan], ran) == "0.500 [2]"
    assert mean_cell([1.0, 0.0, 1.0], np.ones(3, bool)) == "0.667"
    assert mean_cell([1.0, 0.0, 1.0], np.zeros(3, bool)) == "n/a"
    with pytest.raises(ValueError, match="missing"):
        mean_cell([1.0, np.nan, 1.0], ran)


def test_success_cell_counts_a_failed_run_as_no_success():
    values = [1.0, 1.0, np.nan, 0.0]
    failed = np.array([False, False, True, False])
    # Two successes over four systems with a reference, of five in the row.
    assert success_cell(values, failed, 5) == "0.500 [4] [1 failed]"
    assert success_cell(values, failed, 4) == "0.500 [1 failed]"
    # A failed run is a miss whatever value it holds.
    assert success_cell([1.0, 1.0], [False, True], 2) == "0.500 [1 failed]"
    assert success_cell([1.0, 0.0, 1.0], np.zeros(3, bool), 3) == "0.667"
    assert success_cell([], np.zeros(0, bool), 3) == "n/a"
    with pytest.raises(ValueError, match="no value"):
        success_cell([1.0, np.nan], [False, False], 2)


def test_mcnemar_cell_pairs_every_system_and_a_failed_run_is_wrong():
    none = np.zeros(6, dtype=bool)
    first = [1, 1, 1, 0, 1, 1]
    second = [0, 0, 1, 1, 0, 1]
    # 3 : 1 discordant pairs, p = 2 (1 + 4) / 2^4.
    assert mcnemar_cell(first, second, (none, none), 6) == "3:1 p=0.625"
    # Five pairs of six systems; the first side failed on the last two,
    # where one holds a placeholder and one a value: wrong on both, so
    # 2 : 1 and p = 2 (1 + 3) / 2^3, capped at 1.
    lost = np.array([False, False, False, True, True])
    found = mcnemar_cell(
        [1, 1, 1, np.nan, 1], [0, 0, 1, 1, 0], (lost, none[:5]), 6
    )
    assert found == "2:1 p=1 [5] [2 / 0 failed]"
    assert mcnemar_cell([], [], (none[:0], none[:0]), 6) == "n/a (no pairs)"
    with pytest.raises(ValueError, match="no value"):
        mcnemar_cell([1, np.nan], [0, 0], (none[:2], none[:2]), 2)


def test_calibration_cell_pools_probabilities_and_counts_the_systems():
    probabilities = np.array([[0.05, 0.95, np.nan], [0.05, 0.95, np.nan]])
    outcomes = np.array([[0, 1, 1], [0, 1, 0]])
    # Brier (0.05^2 * 4) / 4; each bin's frequency is 0 or 1: ECE 0.05.
    assert calibration_cell(probabilities, outcomes, 2) == "0.003 / 0.050"
    # Two systems of three hold frequencies; then one of two.
    assert calibration_cell(probabilities, outcomes, 3) == (
        "0.003 / 0.050 [2]"
    )
    probabilities[1] = np.nan
    assert calibration_cell(probabilities, outcomes, 2) == (
        "0.003 / 0.050 [1]"
    )
    assert calibration_cell(np.full((3, 2), np.nan), np.ones((3, 2)), 3) == (
        "n/a"
    )


def test_the_collection_tables_count_systems_by_reading():
    config = CollectionConfig(Collection(systems=((1, 3), (2, 2))))
    arrays, record = run_collection(config, 1)
    summary, listing = collection_tables(
        arrays, {**record, "configuration": {}}
    )
    by_row = {tuple(row[:2]): row for row in summary.rows}
    assert by_row[("1", "mechanical")][2] == "2"
    assert by_row[("1", "electrical")][2] == "1"
    assert by_row[("2", "both")][2] == "2"
    assert len(listing.rows) == 5
    assert len(record["systems"]) == 5
    # A layout is one whichever reading names it.
    column = summary.columns.index("distinct layouts")
    for (bodies, reading), row in by_row.items():
        layouts = {
            lumped_system(config.collection, index).layout
            for index in config.collection.indices(int(bodies))
            if reading in (reading_of(index), "both")
        }
        assert row[column] == str(len(layouts)), (bodies, reading)
    # Every body is held by a wall spring and damped by a wall damper.
    assert by_row[("1", "both")][column] == "1"


def test_the_collection_stores_the_true_edges_of_each_system():
    """By the SCM of ``lumped``: an element reads the position or the
    velocity of each body it touches and pushes the net force of each, two
    edges per body (two for a wall element, four for a coupling); the
    drive enters the net force of its body; each net force gives its
    acceleration. System 0, one body with a wall spring and a wall damper,
    has 2 + 2 + 1 + 1 = 6 true edges and 7 nodes."""
    config = CollectionConfig(Collection(systems=((1, 2), (2, 2), (3, 1))))
    arrays, record = run_collection(config, 1)
    expected = [
        sum(2 * len(bodies) for _, *bodies in system["elements"])
        + 1
        + system["bodies"]
        for system in record["systems"]
    ]
    np.testing.assert_array_equal(arrays["true_edges"], expected)
    first = record["systems"][0]
    assert first["elements"] == [["spring", 0], ["damper", 0]]
    assert (expected[0], arrays["nodes"][0]) == (6, 7)


def test_a_layout_is_its_elements_and_driven_body_in_either_reading():
    springs = [["spring", 0], ["spring", 1], ["spring", 0, 1]]

    def system(index, reading, elements, driven):
        return {
            "index": index,
            "bodies": 2,
            "reading": reading,
            "layout": f"named in the {reading} reading",
            "elements": elements,
            "driven": driven,
            "nodes": 12,
            "true_edges": 11,
            "candidates": {LAYERED: 51, ALL: 77},
            "masses": [1.0, 1.0],
            "coefficients": [1.0] * len(elements),
            "spacing": 50,
            "decay_rate": 0.1,
        }

    systems = [
        system(1000, MECHANICAL, springs, 0),
        # The same layout, its elements listed in another order.
        system(1001, ELECTRICAL, springs[::-1], 0),
        # Another driven body is another layout.
        system(1002, MECHANICAL, springs, 1),
    ]
    summary, _ = collection_tables({}, {"systems": systems})
    column = summary.columns.index("distinct layouts")
    found = {row[1]: row[column] for row in summary.rows}
    assert found == {"mechanical": "2", "electrical": "1", "both": "2"}


def test_the_listing_gives_each_element_its_own_coefficient():
    """Each coefficient stands under the name of its element: the names
    are read from the text of the layout, and each is matched with its
    element of the generator by kind and bodies."""
    symbols = {
        MECHANICAL: {SPRING: "k", DAMPER: "c"},
        ELECTRICAL: {SPRING: "C", DAMPER: "R"},
    }
    config = CollectionConfig(Collection(systems=((1, 2), (2, 4), (3, 2))))
    arrays, record = run_collection(config, 1)
    _, listing = collection_tables(arrays, record)
    column = listing.columns.index("coefficients")
    reordered = 0
    for system, row in zip(record["systems"], listing.rows, strict=True):
        assert row[0] == str(system["index"])
        own = {
            symbols[system["reading"]][kind]
            + "".join(str(body + 1) for body in bodies): value
            for (kind, *bodies), value in zip(
                system["elements"], system["coefficients"], strict=True
            )
        }
        # "2 bodies, drive on body 1; wall: k2 c1; coupling: k12 c12"
        named = [
            name
            for part in system["layout"].split("; ")[1:]
            for name in part.split(": ")[1].split()
        ]
        assert sorted(named) == sorted(own)
        assert row[column] == " ".join(f"{own[name]:.3f}" for name in named)
        reordered += named != list(own)
    # Some layouts list a coupling before a wall element.
    assert reordered


def _selection_arrays():
    """Four two-body systems, "pooled + W λ=1" and "pooled", one condition:
    the exact minimum of "pooled" in both masks and of the other in mask
    "layered" only, as the default rule plans them."""
    shape = (4, 2, 1, len(MASKS))
    arrays = {
        "index": np.arange(1000, 1004),
        "digest": np.full((4, 1), "built"),
        "true_edges": np.full(4, 20),
        "failed": np.zeros(shape, dtype=bool),
        "skipped": np.zeros(shape, dtype=bool),
        **{name: np.zeros(shape) for name in SELECTION_MEASURES},
        "minimum_planned": np.ones(shape, dtype=bool),
        "minimum_failed": np.zeros(shape, dtype=bool),
        **{f"minimum_{name}": np.zeros(shape) for name in MINIMUM_MEASURES},
    }
    arrays["minimum_planned"][:, 0, :, MASKS.index(ALL)] = False
    arrays["ties"][:] = 1.0
    for name in MINIMUM_MEASURES:
        arrays[f"minimum_{name}"][~arrays["minimum_planned"]] = np.nan
    arrays["minimum_minimisers"][arrays["minimum_planned"]] = 1.0
    # The searched graph is the truth on systems 0 and 1 for the first
    # criterion, on none for the second; the second's exact minimiser is
    # the truth everywhere, the first's on system 0 only.
    arrays["exact"][:2, 0] = 1.0
    arrays["minimum_unique"][:, 1] = 1.0
    arrays["minimum_unique"][0, 0, :, MASKS.index(LAYERED)] = 1.0
    arrays["minimum_reached"][arrays["minimum_planned"]] = 1.0
    arrays["minimum_reached"][3, 1] = 0.0
    record = {
        "configuration": {
            "criteria": [{"name": "pooled + W λ=1"}, {"name": "pooled"}],
            "conditions": [asdict(CONDITIONS[0])],
        },
        "failures": [],
        "refusals": [],
    }
    return arrays, record


def _rows(tables, title):
    (table,) = [table for table in tables if table.title == title]
    return {tuple(row[:2]): row for row in table.rows}, table


def test_the_selection_tables_say_which_rows_are_exact():
    arrays, record = _selection_arrays()
    tables = selection_tables(arrays, record)
    rows, table = _rows(tables, "2 bodies, mask layered: the selected graph")
    column = {name: k for k, name in enumerate(table.columns)}
    assert {
        "truth strict local min (finished searches)",
        "truth beats all found (finished searches)",
    } <= set(column)
    # Both criteria planned on four systems: eight exact minima.
    assert table.notes[2] == (
        "Truth strict local min: every graph one move from the truth has a "
        "J higher than J(truth) by more than the tie tolerance (1e-9 times "
        "the larger of 1 and |J|). The last three columns are the reference "
        "search in every row; reached the exact minimum: it found a graph "
        "with the least J, over the systems whose exact minimum was "
        "computed (the exact minimum failed on 0 of the 8 (system, "
        "criterion, condition) that have it planned, a true graph and a "
        "design the scorer accepts); truth beats all found: J(truth) is "
        "below every graph it found by more than that tolerance. The two "
        "truth columns are over the searches that finished."
    )
    assert table.notes[1] == (
        "Outcome exact: the minimisers of J over every DAG of the mask "
        "(exact.exact_minimisers); selected = truth when the truth is the "
        "only one, the structure columns are means over them. Outcome "
        "search: the graph of the reference search, the first it evaluated "
        "at its lowest J (tied). J(truth) - lowest J: J(truth) minus the "
        "least J of the outcome, the exact minimum or the lowest J the "
        "reference search found."
    )
    assert "J(truth) - lowest J" in column
    first = rows["pooled + W λ=1", "A"]
    assert first[column["outcome"]] == "exact"
    assert first[column["selected = truth"]] == "0.250"
    assert first[column["search: selected = truth"]] == "0.500"
    assert first[column["minimisers"]] == "1.0"
    second = rows["pooled", "A"]
    assert second[column["selected = truth"]] == "1.000"
    assert second[column["search reached the exact minimum"]] == "0.750"
    rows, _ = _rows(tables, "2 bodies, mask all: the selected graph")
    first = rows["pooled + W λ=1", "A"]
    assert first[column["outcome"]] == "search"
    assert first[column["selected = truth"]] == "0.500"
    assert first[column["minimisers"]] == "-"
    assert first[column["search reached the exact minimum"]] == "-"
    assert rows["pooled", "A"][column["outcome"]] == "exact"
    # McNemar on the exact outcomes where both are exact, else marked.
    rows, _ = _rows(
        tables, "McNemar, selected = truth: pooled + W λ=1 against pooled"
    )
    assert rows["2 bodies", LAYERED][2] == "0:3 p=0.25"
    assert rows["2 bodies", ALL][2] == "search 2:0 p=0.5"
    # An exact minimum that failed on one system is a miss of the exact
    # outcome, and leaves the system out of "reached", whose reference
    # it is.
    for name in MINIMUM_MEASURES:
        arrays[f"minimum_{name}"][3, 1] = np.nan
    arrays["minimum_failed"][3, 1] = True
    tables = selection_tables(arrays, record)
    rows, table = _rows(tables, "2 bodies, mask all: the selected graph")
    second = rows["pooled", "A"]
    assert second[column["selected = truth"]] == "0.750 [1 failed]"
    assert second[column["SHD"]] == "0.000 [3]"
    assert second[column["search reached the exact minimum"]] == "1.000 [3]"
    # In mask "all" only "pooled" is exact: four planned, one failed.
    assert "(the exact minimum failed on 1 of the 4 (system," in table.notes[2]
    _, table = _rows(tables, "2 bodies, mask layered: the selected graph")
    assert "(the exact minimum failed on 1 of the 8 (system," in table.notes[2]
    # A row exact on some systems only would mix the two: an error.
    arrays["minimum_planned"][0, 0, 0, MASKS.index(ALL)] = True
    with pytest.raises(ValueError, match="some systems of a row"):
        selection_tables(arrays, record)


def test_the_selection_notes_count_the_minima_a_task_attempts():
    """Mask "all": the exact minimum of "pooled" is planned on the four
    systems; the scorer refused the design of system 1, and the minimum of
    system 3 failed: one failure among the three minima attempted. With
    every design refused, none is attempted."""
    arrays, record = _selection_arrays()
    every = MASKS.index(ALL)
    arrays["skipped"][1, 1, 0, every] = True
    arrays["minimum_failed"][3, 1, 0, every] = True
    for name in MINIMUM_MEASURES:
        arrays[f"minimum_{name}"][[1, 3], 1, 0, every] = np.nan
    title = "2 bodies, mask all: the selected graph"
    _, table = _rows(selection_tables(arrays, record), title)
    assert (
        "(the exact minimum failed on 1 of the 3 (system, criterion, "
        "condition) that have it planned, a true graph and a design the "
        "scorer accepts)"
    ) in table.notes[2]
    arrays["skipped"][:, 1, 0, every] = True
    _, table = _rows(selection_tables(arrays, record), title)
    assert (
        "(no (system, criterion, condition) of this table has the exact "
        "minimum planned, a true graph and a design the scorer accepts)"
    ) in table.notes[2]


def test_the_gap_of_a_search_subtracts_its_lowest_loss():
    """The truth, evaluated first at J 1e9 + 0.25, ties the other graph at
    1e9 (tolerance 1e-9 x 1e9 = 1): the structure is that of the truth,
    the first at the lowest J, and the gap is J(truth) - 1e9 = 0.25, not
    J(truth) - J(truth) = 0."""
    space = EdgeSpace.from_admissible(np.array([[0, 1], [0, 0]], dtype=bool))
    losses = {(False,): 1e9 + 0.25, (True,): 1e9}
    found = selection_measures(
        space,
        lambda graph: losses[tuple(bool(e) for e in graph)],
        np.array([False]),
        Reference((False,), 1e9, 2, np.array([[False], [True]])),
    )
    assert found["hamming"] == 0.0 and found["ties"] == 2.0
    assert found["gap"] == 0.25
    arrays, record = _selection_arrays()
    _, table = _rows(
        selection_tables(arrays, record),
        "2 bodies, mask layered: the selected graph",
    )
    assert "J(truth) - lowest J" in table.columns
    assert not [c for c in table.columns if "J(selected)" in c]


def test_the_selection_tables_count_the_searches_without_a_choice():
    """Eight runs of the reference search in each table (four systems, two
    criteria, one condition); in mask "layered" two have more than one
    graph at their lowest J and one failed, which the count leaves out."""
    arrays, record = _selection_arrays()
    layered = MASKS.index(LAYERED)
    arrays["ties"][0, 0, 0, layered] = 2.0
    arrays["ties"][1, 1, 0, layered] = 3.0
    arrays["failed"][2, 0, 0, layered] = True
    arrays["ties"][2, 0, 0, layered] = np.nan
    tables = selection_tables(arrays, record)
    rule = (
        "A search selected the truth when the truth is the only graph it "
        "evaluated at its lowest J (tied); "
    )
    for mask, count in ((LAYERED, "2 of the 7"), (ALL, "0 of the 8")):
        _, table = _rows(tables, f"2 bodies, mask {mask}: the selected graph")
        assert (
            f"{rule}{count} runs of the reference search that finished had "
            "more than one graph there."
        ) in table.notes


@pytest.mark.parametrize("third", ["unbuilt", "refused", "searched"])
def test_a_system_outside_the_pairs_leaves_the_outcomes_compared(third):
    """Systems 0 and 1 of two bodies, both criteria exact in mask
    "layered": the exact minimiser is the truth for the first criterion
    on system 0 and for the second on both, the searched graph for the
    first on both and for the second on none. A three-body system planned
    for the search alone joins the pooled row: unbuilt or refused, it
    enters no pair and the pairs keep their exact outcomes, 0 : 1 over two
    pairs of three systems; built and accepted, it brings the searched
    outcomes of all three, 2 : 0 (it is right for neither)."""
    arrays, record = _selection_arrays()
    arrays = {name: value[[0, 1, 1]].copy() for name, value in arrays.items()}
    arrays["index"][2] = 2000
    arrays["minimum_planned"][2] = False
    for name in MINIMUM_MEASURES:
        arrays[f"minimum_{name}"][2] = np.nan
    arrays["exact"][2] = 0.0
    if third == "unbuilt":
        arrays["digest"][2] = ""
        arrays["failed"][2] = True
        for name in SELECTION_MEASURES:
            arrays[name][2] = np.nan
    elif third == "refused":
        arrays["skipped"][2] = True
        for name in SELECTION_MEASURES:
            arrays[name][2] = np.nan
    rows, table = _rows(
        selection_tables(arrays, record),
        "McNemar, selected = truth: pooled + W λ=1 against pooled",
    )
    assert rows["2 bodies", LAYERED][2] == "0:1 p=1"
    if third == "searched":
        assert rows["all", LAYERED][2] == "search 2:0 p=0.5"
        assert rows["3 bodies", LAYERED][2] == "search 0:0 p=1"
    else:
        assert rows["all", LAYERED][2] == "0:1 p=1 [2]"
        assert rows["3 bodies", LAYERED][2] == "n/a (no pairs)"
    # The note counts the systems without datasets: one of the three when
    # the third is unbuilt, else none and no note.
    unbuilt = [note for note in table.notes if "could not be built" in note]
    if third == "unbuilt":
        assert unbuilt == [
            "Systems whose datasets could not be built, so have no true "
            "graph, left out of every row: 1 of 3."
        ]
    else:
        assert not unbuilt


def test_a_system_without_datasets_is_left_out_of_every_selection_summary():
    """One system of 15 true edges and one whose datasets could not be
    built, with the placeholders ``selection_task`` leaves."""
    arrays, record = _selection_arrays()
    arrays = {name: value[[0, 3]] for name, value in arrays.items()}
    arrays["true_edges"] = np.array([15, -1])
    arrays["digest"][1] = ""
    arrays["failed"][1] = arrays["minimum_failed"][1] = True
    for name in SELECTION_MEASURES:
        arrays[name][1] = np.nan
    for name in MINIMUM_MEASURES:
        arrays[f"minimum_{name}"][1] = np.nan
    tables = selection_tables(arrays, record)
    rows, table = _rows(tables, "2 bodies, mask layered: the selected graph")
    column = {name: k for k, name in enumerate(table.columns)}
    assert table.notes[0] == "2 systems, 15.0 [1] true edges on average."
    assert "could not be built" in table.notes[-1]
    assert table.notes[-1].endswith("1 of 2.")
    # System 0: the exact minimiser of "pooled + W λ=1" in mask layered
    # and the searched graph are the truth, that of "pooled" too.
    first = rows["pooled + W λ=1", "A"]
    assert first[column["selected = truth"]] == "1.000 [1]"
    assert first[column["search: selected = truth"]] == "1.000 [1]"
    assert first[column["SHD"]] == "0.000 [1]"
    rows, _ = _rows(
        tables, "McNemar, selected = truth: pooled + W λ=1 against pooled"
    )
    assert rows["2 bodies", LAYERED][2] == "0:0 p=1 [1]"
    # One simulation gives every condition: a system built in some only
    # is a defect.
    arrays["digest"] = np.array([["built", ""], ["", ""]])
    with pytest.raises(ValueError, match="some conditions only"):
        selection_tables(arrays, record)


def _search_arrays(exact):
    count = len(exact)
    return {
        "digest": np.full((count, 1), "built"),
        "skipped": np.zeros((count, 1), dtype=bool),
        "reference_failed": np.zeros((count, 1), dtype=bool),
        "reference_search_failed": np.zeros((count, 1), dtype=bool),
        "reference_exact": np.array(exact, dtype=bool)[:, None],
        "minimisers": np.where(exact, 1.0, np.nan)[:, None],
        "reference": np.full((count, 1), -10.0),
        "reference_search": np.array([[-10.0], [-9.0], [-10.0]][:count]),
        "truth_loss": np.array([[-8.0], [-10.0], [-11.0]][:count]),
        "budget": np.full(count, 256),
        "failed": np.zeros((count, 1, 1), dtype=bool),
        "measures": np.ones((count, 1, 1, len(SEARCH_MEASURES))),
    }


def test_the_search_notes_say_what_the_reference_is():
    group = np.ones(2, dtype=bool)
    notes = _search_notes(_search_arrays([True, True]), group, 0, [1, 4])
    assert notes[1].startswith("Reference: the exact minimum of J")
    assert "1.0 minimisers on average" in notes[1]
    assert notes[1].endswith("reached it on 1 of 2 systems.")
    # The reference search of system 0 failed: its exact minimum stays.
    arrays = _search_arrays([True, True])
    arrays["reference_search_failed"][0] = True
    arrays["reference_search"][0] = np.nan
    notes = _search_notes(arrays, group, 0, [1, 4])
    assert notes[1].endswith("reached it on 0 of 2 systems and failed on 1.")
    # A failed search is flagged and holds no loss, and only the exact
    # minimum can stand in for it.
    arrays["reference_search"][0] = -10.0
    with pytest.raises(ValueError, match="searches that failed"):
        _search_notes(arrays, group, 0, [1, 4])
    arrays = _search_arrays([False, False])
    arrays["reference_search_failed"][0] = True
    arrays["reference_search"][0] = np.nan
    with pytest.raises(ValueError, match="without the exact minimum or"):
        _search_notes(arrays, group, 0, [1, 4])
    group = np.ones(3, dtype=bool)
    notes = _search_notes(_search_arrays([False] * 3), group, 0, [1, 4])
    assert notes[1].startswith(
        "Reference: not exact, the lowest J of the reference search and of "
        "the runs that finished."
    )
    assert (
        "J(truth) is below it by more than the tie tolerance (1e-9 times "
        "the larger of 1 and |J|) on 1 of 3 systems; the reference search "
        "alone ties it on 2."
    ) in notes[1]
    # Every run took one fit of the price before its counter started.
    assert notes[2].endswith(
        "Local fits leave out those of the price of an edge, 1 per run, "
        "made on its scorer before its counter starts; a graph that needs "
        "one of those local scores later finds it computed."
    )
    with pytest.raises(ValueError, match="some systems of a row"):
        _search_notes(_search_arrays([True, False, True]), group, 0, [1, 4])


def test_a_failed_reference_search_is_counted_in_its_own_group():
    """Three systems with exact references in two groups, {0, 1} and {2};
    the reference search of system 0 failed. The note of the first group
    counts it; that of the second, whose search reached the minimum
    (-10 against -10), names no failure."""
    arrays = _search_arrays([True, True, True])
    arrays["reference_search_failed"][0] = True
    arrays["reference_search"][0] = np.nan
    start = (
        "Reference: the exact minimum of J (exact.exact_minimisers). 1.0 "
        "minimisers on average; J(truth) is never below it by more than the "
        "tie tolerance (1e-9 times the larger of 1 and |J|; checked); the "
        "reference search reached it on "
    )
    first = _search_notes(arrays, np.array([True, True, False]), 0, [1, 4])
    assert first[1] == start + "0 of 2 systems and failed on 1."
    second = _search_notes(arrays, np.array([False, False, True]), 0, [1, 4])
    assert second[1] == start + "1 of 1 systems."


def test_a_truth_below_the_reference_is_counted_as_the_runs_see_it():
    """J(truth) 1.8626451482996345 against a searched reference
    1.8626451501622796, 2^-29 higher: within the tolerance of ``tied``
    scaled by the reference, not within it scaled by J(truth). The stored
    diagnostics scale by J(truth): a run at the reference does not reach
    J(truth), so J(truth) is below the reference."""
    truth, reference = 1.8626451482996345, 1.8626451501622796
    assert reference - truth == 2.0**-29
    assert TIE_TOLERANCE * truth < 2.0**-29 <= TIE_TOLERANCE * reference
    assert not reaches([reference], truth)[0]
    arrays = _search_arrays([False])
    arrays["reference"][0] = arrays["reference_search"][0] = reference
    arrays["truth_loss"][0] = truth
    notes = _search_notes(arrays, np.ones(1, dtype=bool), 0, [1, 4])
    assert notes[1].endswith(
        "J(truth) is below it by more than the tie tolerance (1e-9 times the "
        "larger of 1 and |J|) on 1 of 1 systems; the reference search alone "
        "ties it on 1."
    )


def _search_part(runs=("MH uniform", "greedy, restarts"), count=4, steps=3):
    """The arrays and record of a search part: ``count`` two-body systems
    with a searched reference, one landscape, every run at its limit of
    256 graphs and at every mark; a test sets the values it reads."""
    shape = (count, 1, len(runs))
    marked = shape + (steps,)
    measures = np.zeros(shape + (len(SEARCH_MEASURES),))
    measures[..., SEARCH_MEASURES.index("evaluations")] = 256
    measures[..., SEARCH_MEASURES.index("hit_evaluations")] = 257
    measures[..., SEARCH_MEASURES.index("hit_fits")] = np.nan
    measures[..., SEARCH_MEASURES.index("ties")] = 1
    arrays = {
        "index": np.arange(1000, 1000 + count),
        "digest": np.full((count, 1), "built"),
        "budget": np.full(count, 256),
        "skipped": np.zeros((count, 1), dtype=bool),
        "failed": np.zeros(shape, dtype=bool),
        "reference_failed": np.zeros((count, 1), dtype=bool),
        "reference_search_failed": np.zeros((count, 1), dtype=bool),
        "reference_exact": np.zeros((count, 1), dtype=bool),
        "minimisers": np.full((count, 1), np.nan),
        "reference": np.full((count, 1), -10.0),
        "reference_search": np.full((count, 1), -10.0),
        "truth_loss": np.full((count, 1), -9.0),
        "measures": measures,
        "gap_at": np.zeros(marked),
        "distinct": np.ones(marked),
        "distance": np.zeros(marked),
        "sample_edges": np.full(shape + (4,), 0.5),
        "final_edges": np.full(shape + (4,), 0.5),
        "truth_edges": np.tile([1.0, 0.0, 1.0, 0.0], (count, 1)),
    }
    kinds = {"greedy, restarts": "greedy", MH_AFTER_CLIMB.name: AFTER_CLIMB}
    record = {
        "configuration": {
            "condition": asdict(CONDITIONS[0]),
            "landscapes": [{"name": "pooled + W λ=1"}],
            "checkpoints": steps,
            "cap": 4,
            "methods": [
                {"name": name, "kind": kinds.get(name, "mh")} for name in runs
            ],
            "longer": [],
        },
        "runs": list(runs),
        "factors": [1] * len(runs),
        "samplers": [name != "greedy, restarts" for name in runs],
        "failures": [],
        "refusals": [],
    }
    return arrays, record


def _table(tables, start):
    (table,) = [table for table in tables if table.title.startswith(start)]
    return table


def _search_unbuilt(arrays, system):
    """The placeholders a search task leaves for a system whose datasets
    could not be built."""
    arrays["digest"][system] = ""
    arrays["budget"][system] = -1
    arrays["failed"][system] = arrays["reference_failed"][system] = True
    arrays["reference_search_failed"][system] = True
    for name in ("reference", "reference_search", "truth_loss", "measures"):
        arrays[name][system] = np.nan


def test_the_search_tables_count_a_failed_run_as_a_miss_over_the_reference():
    """Systems 0-2 have a reference, system 3 could not be built; greedy
    search failed on system 2."""
    arrays, record = _search_part()
    _search_unbuilt(arrays, 3)
    reached = SEARCH_MEASURES.index("reached")
    gap = SEARCH_MEASURES.index("gap")
    arrays["measures"][:3, 0, 0, reached] = [1.0, 1.0, 0.0]
    arrays["measures"][:3, 0, 1, reached] = [1.0, 0.0, np.nan]
    arrays["measures"][:3, 0, 0, gap] = [0.0, 0.0, 2.0]
    arrays["measures"][:3, 0, 1, gap] = [0.0, 3.0, np.nan]
    for name, values in (("hit_evaluations", 100.0), ("hit_fits", 900.0)):
        at = SEARCH_MEASURES.index(name)
        arrays["measures"][:2, 0, 0, at] = [values, 2 * values]
        arrays["measures"][0, 0, 1, at] = values
    # The price of an edge took 6 fits on systems 0 and 1, 7 on system 2.
    price_fits = SEARCH_MEASURES.index("price_fits")
    arrays["measures"][:3, 0, :, price_fits] = [[6], [6], [7]]
    arrays["measures"][2, 0, 1] = np.nan
    arrays["failed"][2, 0, 1] = True
    # MH on system 1 holds two graphs at its lowest J.
    arrays["measures"][1, 0, 0, SEARCH_MEASURES.index("ties")] = 2
    tables = search_tables(arrays, record)
    table = _table(tables, "Search, pooled + W λ=1")
    assert table.notes[2].endswith(
        "Local fits leave out those of the price of an edge, 6-7 per run, "
        "made on its scorer before its counter starts; a graph that needs "
        "one of those local scores later finds it computed."
    )
    assert table.notes[3] == (
        "A search selected the truth when the truth is the only graph it "
        "evaluated at its lowest J (tied); 1 of the 5 runs that finished had "
        "more than one graph there."
    )
    column = {name: k for k, name in enumerate(table.columns)}
    rows = {row[0]: row for row in table.rows}
    assert rows["MH uniform"][column["reached"]] == "0.667"
    assert rows["greedy, restarts"][column["reached"]] == "0.333 [1 failed]"
    assert rows["MH uniform"][column["gap"]] == "0.7"
    assert rows["greedy, restarts"][column["gap"]] == "1.5 [2]"
    # Medians over the runs that reached: two of MH, one of greedy.
    assert rows["MH uniform"][column["evaluations to reach"]] == "150 [2]"
    assert rows["MH uniform"][column["fits to reach"]] == "1350 [2]"
    assert rows["greedy, restarts"][column["fits to reach"]] == "900 [1]"
    assert table.notes[0] == "4 systems, B = [256]."
    assert table.notes[-1] == (
        "Systems without a reference, left out of every run alike: 1 could "
        "not be built, of 4."
    )
    # Greedy is right on system 0 only, MH on 0 and 1.
    table = _table(tables, "McNemar, reached the reference")
    assert table.rows == [["greedy, restarts", "0:1 p=1 [1 / 0 failed]"]]
    table = _table(tables, "Diversity over time")
    rows = {row[0]: row for row in table.rows}
    assert rows["greedy, restarts"][1] == "1.0 [2] / 0.0 [2]"
    assert rows["MH uniform"][1] == "1.0 / 0.0"
    # The calibration pools the states kept after the burn-in, over the
    # systems with a reference.
    table = _table(tables, "Calibration of edge frequencies")
    assert "the pool holds only the runs that kept some" in table.notes[0]
    assert table.notes[1:] == [
        CONDITION_A,
        "2 bodies: Systems without a reference, left out of every run "
        "alike: 1 could not be built, of 4.",
    ]


def test_the_search_table_gives_the_mean_shd_of_the_best_graphs():
    """The cell "SHD of best" is the mean SHD over the runs that finished,
    apart from the gap: MH uniform has SHD 1, 2 and 4 on systems 0-2
    (7/3), gap 0.5 on each; greedy has SHD 3 and 6 and failed on system 2
    (4.5 over two), gap 1 on each. System 3 could not be built."""
    arrays, record = _search_part()
    _search_unbuilt(arrays, 3)
    hamming = SEARCH_MEASURES.index("hamming")
    gap = SEARCH_MEASURES.index("gap")
    arrays["measures"][:3, 0, 0, hamming] = [1.0, 2.0, 4.0]
    arrays["measures"][:3, 0, 0, gap] = 0.5
    arrays["measures"][:2, 0, 1, hamming] = [3.0, 6.0]
    arrays["measures"][:2, 0, 1, gap] = 1.0
    arrays["failed"][2, 0, 1] = True
    arrays["measures"][2, 0, 1] = np.nan
    table = _table(search_tables(arrays, record), "Search, pooled + W λ=1")
    cells = {
        row[0]: dict(zip(table.columns, row, strict=True))
        for row in table.rows
    }
    assert cells["MH uniform"]["SHD of best"] == "2.3"
    assert cells["MH uniform"]["gap"] == "0.5"
    assert cells["greedy, restarts"]["SHD of best"] == "4.5 [2]"
    assert cells["greedy, restarts"]["gap"] == "1.0 [2]"


# The note of condition A in the words of its record: its name says
# "every node", its targets are every non-root node.
CONDITION_A = (
    "Condition (targets of the noise regimes, whether a method sees them): "
    "A every non-root node, known."
)


def test_the_tables_give_the_targets_of_a_condition_from_its_record():
    """Every table that names a condition prints the targets of its noise
    regimes from the record, and whether a method sees them; the tables
    that name none do not."""
    assert _conditions_note([asdict(c) for c in CONDITIONS]) == (
        "Conditions (targets of the noise regimes, whether a method sees "
        "them): A every non-root node, known; B every non-root node, "
        "hidden; C net forces, known; D net forces, hidden."
    )
    arrays, record = _search_part()
    for table in search_tables(arrays, record):
        assert CONDITION_A in table.notes, table.title
    # The words come from the record, not from the name.
    record["configuration"]["condition"] = {
        "name": CONDITIONS[0].name,
        "targets": "net forces",
        "hidden": True,
    }
    main = _table(search_tables(arrays, record), "Search, pooled + W λ=1")
    assert (
        "Condition (targets of the noise regimes, whether a method sees "
        "them): A net forces, hidden."
    ) in main.notes
    unnamed = ("failures (", "refused by the scorer", "Learnt", "A prior of")
    for tables in (
        exact_tables(*_exact_part_arrays()),
        selection_tables(*_selection_arrays()),
        prior_tables(*_prior_arrays()),
    ):
        for table in tables:
            names = not any(part in table.title for part in unnamed)
            assert (CONDITION_A in table.notes) == names, table.title


def test_the_chains_after_a_climb_say_when_the_climb_took_the_whole_limit():
    """MH from the greedy minimum, systems 0-2 with a reference: on system 1
    the climb used all 256 evaluations, so no chain made a step and no
    sample was kept; the run on system 2 failed and is not counted. Every
    table that holds the run says so; a run without a sample that left
    part of its limit unused would be another case, an error."""
    arrays, record = _search_part(
        runs=("MH uniform", "greedy, restarts", MH_AFTER_CLIMB.name)
    )
    _search_unbuilt(arrays, 3)
    climb = 2
    arrays["sample_edges"][1:3, 0, climb] = np.nan
    arrays["failed"][2, 0, climb] = True
    arrays["measures"][2, 0, climb] = np.nan
    note = (
        f"{MH_AFTER_CLIMB.name}: on 1 of the 2 runs that finished, the climb "
        "used the whole limit, so no chain made a step and no state was "
        "kept; the population of such a run, at every mark and at the end, "
        "is the graph of lowest J the climb evaluated."
    )
    tables = search_tables(arrays, record)
    for start in (
        "Search, pooled + W λ=1",
        "Lowest J found - reference over time",
        "Diversity over time",
    ):
        assert note in _table(tables, start).notes, start
    for start in (
        "McNemar, reached the reference",
        "Calibration of edge frequencies",
    ):
        assert f"2 bodies: {note}" in _table(tables, start).notes, start
    plain = search_tables(*_search_part())
    assert not [n for t in plain for n in t.notes if "the climb used" in n]
    arrays["measures"][1, 0, climb, SEARCH_MEASURES.index("evaluations")] = 200
    with pytest.raises(ValueError, match="kept no state before its limit"):
        search_tables(arrays, record)


def test_the_search_table_says_what_its_cap_counts():
    """The main table prints the share of runs stopped by the cap on
    proposals: its note gives the cap of the record and how proposals are
    counted at the limit of evaluations; no other table prints either."""

    def cap_note(cap):
        return (
            "Stopped by the cap: share of the runs that finished which made "
            f"{cap} L proposals before they evaluated L graphs, L the run's "
            "limit of evaluations (B, or the longer budget); the cap is "
            "checked between rounds. Proposals count the steps of chains "
            "and the children of generations that were completed, and the "
            "moves a greedy climb scanned: the step or the generation that "
            "the limit cut short is not counted, while a climb counts the "
            "neighbour the limit denied. Such a round ends the run at L "
            "evaluations, so this does not change the share."
        )

    arrays, record = _search_part()
    tables = search_tables(arrays, record)
    main = _table(tables, "Search, pooled + W λ=1")
    assert "stopped by the cap" in main.columns
    assert main.notes[5] == cap_note(4)
    others = [t for t in tables if not t.title.startswith("Search, pooled")]
    assert not [n for t in others for n in t.notes if "proposals" in n]
    record["configuration"]["cap"] = 2
    main = _table(search_tables(arrays, record), "Search, pooled + W λ=1")
    assert main.notes[5] == cap_note(2)


def test_every_search_table_counts_the_systems_without_a_reference():
    """Every table of a landscape is over the systems with a reference:
    each says how many of the group have none and why (system 3 could not
    be built; the reference search of system 2 failed where no exact
    minimum stood in, so it lost its reference). A part without a longer
    run says nothing of one."""
    arrays, record = _search_part()
    _search_unbuilt(arrays, 3)
    arrays["reference_failed"][2] = arrays["failed"][2] = True
    arrays["reference_search_failed"][2] = True
    for name in ("reference", "reference_search", "truth_loss", "measures"):
        arrays[name][2] = np.nan
    left_out = (
        "Systems without a reference, left out of every run alike: 1 could "
        "not be built, 1 lost their reference, of 4."
    )
    tables = search_tables(arrays, record)
    for start in (
        "Search, pooled + W λ=1",
        "Lowest J found - reference over time",
        "Diversity over time",
    ):
        assert left_out in _table(tables, start).notes, start
    for start in (
        "McNemar, reached the reference",
        "Calibration of edge frequencies",
    ):
        assert f"2 bodies: {left_out}" in _table(tables, start).notes, start
    main = _table(tables, "Search, pooled + W λ=1")
    assert main.notes[0] == "4 systems, B = [256]."
    assert main.notes[4] == (
        "A share of successes is over the systems with a reference, a failed "
        "run counted as no success, [k failed] the failed runs. Other cells "
        "are over the runs that finished, [k] their number when it is "
        "smaller than the systems with a reference."
    )
    arrays, record = _search_part(runs=("MH uniform", "MH uniform, 4 B"))
    record["factors"] = [1, 4]
    main = _table(search_tables(arrays, record), "Search, pooled + W λ=1")
    assert main.notes[0] == "4 systems, B = [256]; the longer runs have 4 B."


def test_a_search_part_without_the_baseline_builds_its_other_tables():
    """Without MH uniform no run has its partner: the McNemar tables are
    left out, a note says so, and every other table is built."""
    arrays, record = _search_part(runs=("greedy, restarts", "MH T=0.3"))
    tables = search_tables(arrays, record)
    assert not [t for t in tables if t.title.startswith("McNemar")]
    main = _table(tables, "Search, pooled + W λ=1")
    assert [row[0] for row in main.rows] == ["greedy, restarts", "MH T=0.3"]
    assert main.notes[-1] == (
        "No run of MH uniform in this part: the comparisons of each run "
        "with it are left out."
    )
    for start in (
        "Lowest J found - reference over time",
        "Diversity over time",
        "Calibration of edge frequencies",
    ):
        assert _table(tables, start).rows
    # With it the comparison is there, and no such note.
    tables = search_tables(*_search_part())
    assert _table(tables, "McNemar, reached the reference").rows
    notes = _table(tables, "Search, pooled + W λ=1").notes
    assert not [note for note in notes if note.startswith("No run of")]


def test_the_diversity_table_says_when_a_population_is_read():
    table = _table(search_tables(*_search_part()), "Diversity over time")
    assert (
        "Read at the end of the round in which the run reached the mark, so "
        "a population may be that of a few more evaluations; for greedy "
        "search and the chains after a climb a round is a whole climb"
    ) in " ".join(table.notes)


def test_the_exact_part_and_its_tables(tmp_path):
    config = ExactConfig(
        collection=Collection(systems=((1, 1),)),
        conditions=CONDITIONS[:1],
        criteria=criteria_named("pooled", "pooled + W λ=1"),
        sampled=criteria_named("pooled + W λ=1"),
        checkpoints=(50, 200),
    )
    run_part(tmp_path, "exact", config, run_exact, 1, _quiet)
    arrays, record = load_part(tmp_path, "exact", config)
    assert not record["failures"]
    text = _text(exact_tables(arrays, record))
    for name in ("pooled", "pooled + W λ=1"):
        assert f"| {name} |" in text
    # P(truth) in [0, 1]; the truth is among the minimisers when unique.
    p_truth = arrays["p_truth"]
    assert np.all((p_truth >= 0) & (p_truth <= 1))
    among, unique = arrays["among"], arrays["minimisers"] == 1
    assert np.all(among[unique & (among == 1)] == 1)


def test_the_exact_marginals_are_the_mass_of_each_edge():
    """The edge marginals the exact part stores are those of pi(G) ∝
    exp(-J(G)) over every DAG of the mask, here with J from the scorer
    graph by graph rather than from the table."""
    collection = Collection(systems=((1, 1),))
    (pooled,) = criteria_named("pooled")
    config = ExactConfig(
        collection=collection,
        conditions=CONDITIONS[:1],
        criteria=(pooled,),
        sampled=(),
    )
    result = exact_task(config, 0)
    assert not result.failures and not result.refusals
    system, dataset = _dataset(0, collection)
    dataset = replace(dataset, admissible=system.admissible(LAYERED))
    scorer = _scorer(dataset, pooled, 0, collection)
    dags = enumerated_dags(dataset.space)
    losses = np.array([scorer.loss(tuple(dag.tolist())) for dag in dags])
    weights = np.exp(-(losses - losses.min()))
    expected = weights @ dags / weights.sum()
    stored = result.values[f"marginals_{LAYERED}"][0, 0]
    np.testing.assert_allclose(stored, expected, rtol=0, atol=1e-9)


def test_the_sampler_check_targets_the_criterion_with_its_price():
    """The exact table of a priced criterion holds the price of each edge,
    so the target of the sampler is the J the sampler reads, and its check
    finishes."""
    collection = Collection(systems=((1, 1),))
    (priced,) = criteria_named("pooled + γ=ln(m)/2")
    system, dataset = _dataset(0, collection)
    dataset = replace(dataset, admissible=system.admissible(LAYERED))
    space = dataset.space
    scorer = _scorer(dataset, priced, 0, collection)
    dags = enumerated_dags(space)
    table, losses = exact_losses(priced, scorer, dags)
    np.testing.assert_array_equal(graph_losses(table, space, dags), losses)
    price = _open_mean_price(scorer, system)
    score = graph_losses(local_table(scorer), space, dags)
    np.testing.assert_allclose(
        losses - score, price * dags.sum(axis=1), rtol=0, atol=1e-8
    )
    truth = int(dag_rows(dags, dataset.true_mask)[0])
    loss = criterion_loss(priced, scorer, space)
    assert tied(losses[truth], loss(tuple(dags[truth].tolist())))
    # The six edges of the truth: 6 times the price, 19.19 nats.
    assert dags[truth].sum() == 6
    assert losses[truth] - score[truth] == pytest.approx(6 * price)
    config = ExactConfig(
        collection=collection,
        conditions=CONDITIONS[:1],
        criteria=(priced,),
        sampled=(priced,),
        checkpoints=(50, 200),
    )
    result = exact_task(config, 0)
    assert not result.failures and not result.refusals
    values = result.values
    assert not values["sampler_failed"].any()
    assert not values["sampler_skipped"].any()
    measures = list(experiment_lumped.SAMPLER_MEASURES)
    for name in ("tv_own", "tv_floor"):
        assert np.isfinite(values["sampler"][..., measures.index(name)]).all()


def test_a_sampled_criterion_the_scorer_refuses_is_an_exclusion():
    """No noise deviations are supplied, so the known-noise score refuses
    every dataset: its exact table and its sampler check are both left
    out, and nothing failed."""
    known = Criterion(
        "known noise + W λ=1", ScoreOptions(noise=KNOWN, stability_weight=1.0)
    )
    config = ExactConfig(
        collection=Collection(systems=((1, 1),)),
        conditions=CONDITIONS[:1],
        criteria=(known,),
        sampled=(known,),
        checkpoints=(50, 200),
    )
    result = exact_task(config, 0)
    assert not result.failures
    condition = CONDITIONS[0].name
    assert sorted(item.variant for item in result.refusals) == sorted(
        f"{start}{known.name} | {condition} | {mask}"
        for start in ("", "sampler: ")
        for mask in MASKS
    )
    values = result.values
    assert values["skipped"].all() and values["sampler_skipped"].all()
    assert not values["sampler_failed"].any()
    # A sampler check reads the exact table of its criterion.
    with pytest.raises(ValueError, match="Sampled without an exact table"):
        ExactConfig(
            criteria=criteria_named("pooled"),
            sampled=criteria_named("pooled + W λ=1"),
        )


@pytest.mark.parametrize(
    "exact, outcome", [(ExactRule(), "exact"), (NEVER, "search")]
)
def test_the_prior_part_and_its_tables(tmp_path, exact, outcome):
    config = PriorConfig(
        collection=Collection(systems=((2, 4),)),
        conditions=CONDITIONS[:1],
        criteria=criteria_named("pooled"),
        exact=exact,
    )
    run_part(tmp_path, "prior", config, run_prior, 1, _quiet)
    arrays, record = load_part(tmp_path, "prior", config)
    assert not record["failures"]
    assert arrays["probabilities"].shape == (4, 4, 4)
    text = _text(prior_tables(arrays, record))
    assert f"| 2 | pooled | {outcome} |" in text and "->" in text


def _prior_arrays():
    """Two two-body systems, criterion "pooled", one condition, the outcome
    of the reference search. The truth is selected on system 0 with the
    prior and not without; the datasets of system 1 could not be built,
    which leaves the placeholders of ``prior_task``."""
    shape = (2, 1, 1, len(WITH_PRIOR))
    arrays = {
        "index": np.array([1000, 1001]),
        "digest": np.array([["built"], [""]]),
        "failed": np.zeros(shape, dtype=bool),
        "skipped": np.zeros(shape, dtype=bool),
        "minimum_planned": np.zeros(shape, dtype=bool),
        **{name: np.full(shape, np.nan) for name in PRIOR_MEASURES},
        "probabilities": np.full((2, 4, 4), np.nan),
        "fine_prior_recovers": np.array([1.0, np.nan]),
    }
    arrays["failed"][1] = True
    arrays["exact"][0, 0, 0] = [0.0, 1.0]
    arrays["probabilities"][0] = np.arange(16).reshape(4, 4) / 20
    record = {
        "configuration": {
            "criteria": [{"name": "pooled"}],
            "conditions": [asdict(CONDITIONS[0])],
        },
        "failures": [],
        "refusals": [],
    }
    return arrays, record


def test_a_system_without_datasets_is_left_out_of_the_prior_summaries():
    arrays, record = _prior_arrays()
    tables = prior_tables(arrays, record)
    learnt = _table(tables, "Learnt probability")
    # State and drive to element force, net force, acceleration: 1, 2, 3
    # twentieths on system 0, the only one built.
    assert learnt.rows[0] == ["2", "state and drive"] + [
        "0.050 [1]",
        "0.100 [1]",
        "0.150 [1]",
    ]
    fine = _table(tables, "A prior of the fine type alone")
    assert fine.rows == [["2", "2", "1.000 [1]"]]
    shares = _table(tables, "Prior from the collection, mask all")
    assert shares.rows == [["2", "pooled", "search", "0.000 [1] -> 1.000 [1]"]]
    assert shares.notes[-1].endswith("left out of every row: 1 of 2.")
    tests = _table(tables, "Prior from the collection: McNemar")
    assert tests.rows == [["2", "pooled", "search", "1:0 p=1 [1]"]]
    # With the prior the run failed: no success, and a wrong answer.
    arrays["failed"][0, 0, 0, WITH_PRIOR.index("with prior")] = True
    arrays["exact"][0, 0, 0, WITH_PRIOR.index("with prior")] = np.nan
    tables = prior_tables(arrays, record)
    shares = _table(tables, "Prior from the collection, mask all")
    assert shares.rows[0][3] == "0.000 [1] -> 0.000 [1] [1 failed]"
    tests = _table(tables, "Prior from the collection: McNemar")
    assert tests.rows[0][3] == "0:0 p=1 [1] [1 / 0 failed]"


def test_the_prior_tables_give_the_strict_rule_of_a_searched_outcome():
    """The truth first of two graphs at the lowest J: the graph of the
    reference search is the truth (SHD 0), yet the stored outcome, the one
    the prior part keeps, is no success; the note says the rule that
    holds."""
    found = selection_measures(
        _toy_space(),
        lambda graph: 1.0,
        np.array(EMPTY),
        Reference(EMPTY, 1.0, 2, np.array([EMPTY, FULL])),
    )
    assert found["hamming"] == 0.0 and found["exact"] == 0.0
    rule = (
        "Outcome exact: selected = truth when the truth is the only "
        "minimiser of J (one body: every DAG enumerated; more: "
        "exact.exact_minimisers). Outcome search: selected = truth when the "
        "truth is the only graph the reference search evaluated at its "
        "lowest J (tied)."
    )
    tables = prior_tables(*_prior_arrays())
    for start in (
        "Prior from the collection, mask all",
        "Prior from the collection: McNemar",
    ):
        assert rule in _table(tables, start).notes


def _exact_part_arrays():
    """Three one-body systems, criterion "pooled", one condition, both
    masks, a sampler check of two checkpoints (total variation 0.25,
    floor 0.125). In mask "layered" the truth is the unique minimiser on
    systems 0 and 1 and the variant failed on system 2; in mask "all" it
    is among two minimisers on every system."""
    shape = (3, 1, 1, len(MASKS))
    arrays = {
        "index": np.arange(3),
        "digest": np.full((3, 1), "built"),
        "failed": np.zeros(shape, dtype=bool),
        "skipped": np.zeros(shape, dtype=bool),
        "among": np.ones(shape),
        "minimisers": np.ones(shape),
        "hamming": np.zeros(shape),
        "p_truth": np.full(shape, 0.5),
        "sampler_failed": np.zeros(shape, dtype=bool),
        "sampler_skipped": np.zeros(shape, dtype=bool),
        "sampler": np.full(shape + (2, 2), 0.25),
    }
    # The last axis follows "sampler_measures": tv_own, tv_floor.
    arrays["sampler"][..., 1] = 0.125
    layered, every = MASKS.index(LAYERED), MASKS.index(ALL)
    arrays["minimisers"][..., every] = 2.0
    arrays["failed"][2, 0, 0, layered] = True
    arrays["sampler_failed"][2, 0, 0, layered] = True
    for name in ("among", "minimisers", "hamming", "p_truth"):
        arrays[name][2, 0, 0, layered] = np.nan
    arrays["sampler"][2, 0, 0, layered] = np.nan
    for mask, size in ONE_BODY_EDGES.items():
        arrays[f"truth_{mask}"] = np.zeros((3, size), dtype=bool)
        arrays[f"marginals_{mask}"] = np.zeros((3, 1, 1, size))
    arrays[f"marginals_{LAYERED}"][2] = np.nan
    record = {
        "configuration": {
            "criteria": [{"name": "pooled"}],
            "conditions": [asdict(CONDITIONS[0])],
            "sampled": [{"name": "pooled"}],
            "checkpoints": [50, 200],
            "chains": 4,
        },
        "sampler_measures": ["tv_own", "tv_floor"],
        "failures": [],
        "refusals": [],
    }
    return arrays, record


def test_the_exact_tables_count_a_failed_variant_as_a_miss():
    tables = exact_tables(*_exact_part_arrays())
    layered = f"{CONDITIONS[0].name[:1]}, {LAYERED}"
    every = f"{CONDITIONS[0].name[:1]}, {ALL}"
    for start, expected in (
        (
            "One body, exact: truth is the unique",
            ("0.667 [1 failed]", "0.000"),
        ),
        ("One body, exact: truth is among", ("0.667 [1 failed]", "1.000")),
        ("One body, exact: mean SHD", ("0.000 [2]", "0.000")),
        ("One body, exact: posterior", ("0.500 [2]", "0.500")),
        ("One body, exact: calibration", ("0.000 / 0.000 [2]", None)),
        ("One body: uniform MH", ("0.250 [2] / 0.125 [2]", None)),
    ):
        table = _table(tables, start)
        cells = dict(zip(table.columns, table.rows[0], strict=True))
        assert cells[layered] == expected[0], start
        if expected[1] is not None:
            assert cells[every] == expected[1], start
    # The scorer refused the design of system 1 in mask "all": its sampler
    # check holds no value and is left out, as a refusal.
    arrays, record = _exact_part_arrays()
    at = (1, 0, 0, MASKS.index(ALL))
    arrays["sampler_skipped"][at] = True
    arrays["sampler"][at] = np.nan
    table = _table(exact_tables(arrays, record), "One body: uniform MH")
    cells = dict(zip(table.columns, table.rows[0], strict=True))
    assert cells[every] == "0.250 [2] / 0.125 [2]"
    arrays["sampler_failed"][at] = True
    with pytest.raises(ValueError, match="refused and failed"):
        exact_tables(arrays, record)


def test_the_total_variation_counts_the_checks_without_a_target():
    """Six checks (three systems, two masks); the exact table of system 2
    in mask "layered" failed, so its check had no target. A system without
    datasets and a refused design leave both counts; a failed table whose
    check is not marked failed is an error."""

    def note(arrays, record):
        table = _table(exact_tables(arrays, record), "One body: uniform MH")
        (found,) = [n for n in table.notes if n.startswith("A check of")]
        return found

    rule = (
        "A check of a criterion whose exact table failed has no target, so "
        "no chain ran; it is stored as failed and left out: "
    )
    accepted = (
        " checks (system, criterion, condition, mask) with a true graph and "
        "a design the scorer accepts."
    )
    arrays, record = _exact_part_arrays()
    assert note(arrays, record) == rule + "1 of the 6" + accepted
    # System 0 has no datasets: every flag of its row says failed.
    arrays["digest"][0] = ""
    for name in ("failed", "sampler_failed"):
        arrays[name][0] = True
    assert note(arrays, record) == rule + "1 of the 4" + accepted
    arrays["sampler_skipped"][1, 0, 0, MASKS.index(ALL)] = True
    assert note(arrays, record) == rule + "1 of the 3" + accepted
    # A check that holds values as if it ran beside the failed table.
    at = (2, 0, 0, MASKS.index(LAYERED))
    arrays["sampler_failed"][at] = False
    arrays["sampler"][at] = 0.25
    with pytest.raises(ValueError, match="without the exact table it reads"):
        exact_tables(arrays, record)


# --------------------------------------------------------------- part search

# The settings the tuning of experiment 3 chose on 8 nodes, known targets.
TUNED = (
    replace(GA_CROSSOVER, name="GA crossover, tuned", repair=True),
    replace(GA_DIFFUSION, name="GA diffusion, tuned", rates=0.25, repair=True),
)
CHEAP = criteria_named("pooled, variance by regime + γ=ln(m)/2")


def test_a_tuned_setting_equal_to_a_variant_runs_once():
    methods, aliases = search_methods(TUNED)
    assert [method.name for method in methods] == [
        "MH uniform",
        "MH locally balanced",
        "population MH",
        "MH T=0.3",
        "MH T=0.1",
        "GA crossover, tuned",
        "GA diffusion, tuned",
        "GA diffusion, repair",
        "greedy, restarts",
        "MH uniform from the greedy minimum",
    ]
    assert aliases == (("GA crossover, repair", "GA crossover, tuned"),)
    theirs = {method.name: method for method in SECOND_METHODS}
    for method in methods:
        assert method == theirs.get(method.name, method)


def _search_config(**settings):
    settings = {
        "methods": (MH_UNIFORM,),
        "collection": Collection(systems=((2, 2),)),
        "landscapes": CHEAP,
        "longer": (MH_UNIFORM,),
        "budgets": ((2, 256),),
        "checkpoints": 3,
        "exact": NEVER,
        **settings,
    }
    return SearchConfig(**settings)


def _problem(config, index=1000):
    system, datasets = condition_datasets(
        config.collection, index, (config.condition,)
    )
    space = mask_space(system, ALL)
    starting = [space.empty()] + [
        random_dag(space, np.random.default_rng(8), 0.1) for _ in range(3)
    ]
    dataset = datasets[config.condition.name]
    return dataset, space, index, config.landscapes[0], starting


def test_the_longer_run_repeats_the_shorter_over_its_first_graphs():
    config = _search_config()
    problem = _problem(config)
    short = run_method(MH_UNIFORM, config, problem, 256, None)
    longer = run_method(MH_UNIFORM, config, problem, 1024, None)
    assert short.evaluations == 256 < longer.evaluations
    np.testing.assert_array_equal(longer.masks[:256], short.masks)
    np.testing.assert_array_equal(longer.losses[:256], short.losses)


def test_a_run_counts_the_fits_of_the_price_apart():
    """The price of an edge fits one parent at each node that can have
    one, on the run's scorer before its counter starts; "pooled" has no
    price and fits nothing before."""
    config = _search_config()
    dataset, space, index, criterion, starting = _problem(config)
    assert criterion.name == "pooled, variance by regime + γ=ln(m)/2"
    opened = len(np.unique(space.edge_children))
    assert 0 < opened < space.node_count
    for loss, expected in (
        (criterion, opened),
        (*criteria_named("pooled"), 0),
    ):
        problem = (dataset, space, index, loss, starting)
        run = run_method(MH_UNIFORM, config, problem, 64, None)
        assert run.price_fits == expected, loss.name
        # The counter starts after them: the empty graph, evaluated first,
        # takes one fit per node.
        assert run.fits[0] == space.node_count


def test_the_chains_after_a_climb_start_at_its_minimum():
    config = _search_config()
    problem = _problem(config)
    dataset, space, index, criterion, _ = problem
    scorer = _scorer(dataset, criterion, index)
    climb = greedy_search(
        space, criterion_loss(criterion, scorer, space), start=space.empty()
    )
    count = climb.trace.evaluations
    run = run_method(MH_AFTER_CLIMB, config, problem, count + 200, None)
    np.testing.assert_array_equal(run.masks[:count], climb.trace.masks)
    # The first graph after the climb is one move from its minimum.
    minimum = np.asarray(climb.best[0])
    assert np.sum(run.masks[count] != minimum) in (1, 2)
    assert run.evaluations == count + 200
    assert run.sample_edges.shape == (space.size,)


def test_the_chains_after_a_climb_are_charged_the_moves_it_scanned():
    """As greedy search: a cap of proposals that the climb's scan spends
    stops the run where the climb ends."""
    config = _search_config()
    problem = _problem(config)
    dataset, space, index, criterion, _ = problem
    loss = criterion_loss(criterion, _scorer(dataset, criterion, index), space)
    # The climb by hand: it scans every neighbour of each graph it stands
    # on and moves to the first of the lowest while that is lower.
    current, path = space.empty(), []
    while True:
        path.append(current)
        around = [move.graph for move in neighbours(space, current)]
        losses = [loss(graph) for graph in around]
        best = int(np.argmin(losses))
        if not losses[best] < loss(current):
            break
        current = around[best]
    scanned = sum(len(list(neighbours(space, graph))) for graph in path)
    climb = greedy_search(space, loss, start=space.empty())
    count = climb.trace.evaluations
    assert tuple(np.asarray(climb.best[0]).tolist()) == tuple(current)
    assert len(path) > 2 and count < scanned
    run = run_method(
        MH_AFTER_CLIMB, replace(config, cap=1), problem, scanned, None
    )
    assert run.proposals == scanned
    assert run.evaluations == count
    np.testing.assert_array_equal(run.masks, climb.trace.masks)


def test_run_values_measure_against_the_reference_and_the_truth():
    space, truth = _toy_space(), np.array([True, False, True])
    masks = np.array([[0, 0, 0], [1, 0, 0], [1, 0, 1], [1, 1, 1]], bool)
    run = Run(
        masks=masks,
        losses=np.array([5.0, 3.0, 1.0, 2.0]),
        fits=np.array([1, 2, 4, 6]),
        populations=[masks[:1], masks[:3], None],
        sample_edges=masks[1:].mean(axis=0),
        final=masks[2:],
        evaluations=4,
        proposals=9,
        seconds=0.5,
        price_fits=5,
    )
    found = run_values(run, 8, 1.0, 1.0, (space, truth, 3))
    measures = dict(zip(SEARCH_MEASURES, found["measures"], strict=True))
    assert measures["reached"] == 1.0 and measures["hit_evaluations"] == 3
    assert measures["hit_fits"] == 4 and measures["fits"] == 6
    assert measures["capped"] == 1.0 and measures["gap"] == 0.0
    assert measures["exact"] == 1.0 and measures["truth_reached"] == 1.0
    assert measures["proposals"] == 9 and measures["evaluations"] == 4
    assert measures["ties"] == 1.0 and measures["price_fits"] == 5
    # Marks 2, 4 and 8 of a limit of 8: past its end a run keeps its best.
    assert found["gap_at"] == [2.0, 0.0, 0.0]
    assert found["distinct"][:2] == [1, 3] and np.isnan(found["distinct"][2])
    # Mean Hamming distance over the pairs of a population: none for one
    # member; 1, 2 and 1 between the first three masks, so 4/3.
    assert found["distance"][:2] == pytest.approx([0.0, 4 / 3])
    assert np.isnan(found["distance"][2])
    np.testing.assert_allclose(found["sample_edges"], [1, 1 / 3, 2 / 3])
    np.testing.assert_allclose(found["final_edges"], [1, 0.5, 1])
    # Never reached: censored at the limit + 1, no fits to count.
    found = run_values(run, 8, 0.5, 2.5, (space, truth, 3))
    measures = dict(zip(SEARCH_MEASURES, found["measures"], strict=True))
    assert measures["reached"] == 0.0 and measures["hit_evaluations"] == 9
    assert np.isnan(measures["hit_fits"]) and measures["gap"] == 0.5
    assert measures["truth_reached"] == 1.0
    # The full graph ties the truth at the lowest loss: the truth is not
    # selected, whichever of the two the run evaluated first.
    for order in ([0, 1, 2, 3], [0, 1, 3, 2]):
        tie = replace(
            run, masks=masks[order], losses=np.array([5.0, 3.0, 1.0, 1.0])
        )
        found = run_values(tie, 8, 1.0, 1.0, (space, truth, 3))
        measures = dict(zip(SEARCH_MEASURES, found["measures"], strict=True))
        assert measures["exact"] == 0.0 and measures["ties"] == 2.0
    # Tied by rounding, the later graph lower: "hamming" is the SHD of the
    # first at the lowest loss, one of the graphs there, not of the
    # arg-min: 0 for the truth, 1 for the full graph (one edge more).
    near = np.array([5.0, 3.0, 1.0, 1.0 - 1e-12])
    for order, shd in (([0, 1, 2, 3], 0.0), ([0, 1, 3, 2], 1.0)):
        tie = replace(run, masks=masks[order], losses=near)
        found = run_values(tie, 8, 1.0, 1.0, (space, truth, 3))
        measures = dict(zip(SEARCH_MEASURES, found["measures"], strict=True))
        assert measures["hamming"] == shd and measures["ties"] == 2.0
        first = first_lowest(tie.masks, near)
        assert any(
            np.array_equal(first, graph)
            for graph in lowest_graphs(tie.masks, near)
        )


def test_the_search_task_takes_the_lowest_loss_as_the_reference():
    config = _search_config(
        methods=(MH_UNIFORM, GREEDY, MH_AFTER_CLIMB),
        budgets=((2, 2048),),
    )
    result = search_task(config, 1000)
    assert not result.failures and not result.refusals
    values = result.values
    assert not values["reference_exact"].any()
    reference = values["reference"][0]
    gaps = values["measures"][0, :, SEARCH_MEASURES.index("gap")]
    reached = values["measures"][0, :, SEARCH_MEASURES.index("reached")]
    assert reference <= values["reference_search"][0]
    assert np.all(gaps >= 0)
    np.testing.assert_array_equal(
        reached == 1, tied(gaps + reference, reference)
    )
    held = tied(values["reference_search"][0], reference) or reached.any()
    assert held
    ties = values["measures"][0, :, SEARCH_MEASURES.index("ties")]
    exact = values["measures"][0, :, SEARCH_MEASURES.index("exact")]
    assert np.all(ties >= 1) and np.all(ties[exact == 1] == 1)
    size = values["candidates"]
    assert values["truth_edges"][:size].sum() == values["true_edges"]
    assert np.isnan(values["truth_edges"][size:]).all()
    assert np.isnan(values["sample_edges"][0, 1]).all()  # greedy samples none
    assert not np.isnan(values["sample_edges"][0, 0, :size]).any()


def test_the_search_task_stores_the_edge_frequencies_of_the_samples(
    monkeypatch,
):
    """The frequencies a run gives are stored as they are, each in the
    column of its candidate edge, the columns past the candidates empty;
    a method that keeps no sample stores none. MH runs as it does; only
    its frequencies are set by hand, 1/8, 2/8, 3/8, 1/8, ..., so that no
    value is its own complement."""
    run = experiment_lumped_search.run_method

    def patterned(method, config, problem, limit, effects):
        found = run(method, config, problem, limit, effects)
        if found.sample_edges is None:
            return found
        size = len(found.sample_edges)
        return replace(found, sample_edges=(np.arange(size) % 3 + 1) / 8)

    monkeypatch.setattr(experiment_lumped_search, "run_method", patterned)
    config = _search_config(methods=(MH_UNIFORM, GREEDY), longer=())
    result = search_task(config, 1000)
    assert not result.failures
    values = result.values
    size = int(values["candidates"])
    stored = values["sample_edges"][0, 0]
    np.testing.assert_array_equal(stored[:size], (np.arange(size) % 3 + 1) / 8)
    assert stored[:3].tolist() == [0.125, 0.25, 0.375]
    assert np.isnan(stored[size:]).all()
    assert np.isnan(values["sample_edges"][0, 1]).all()


def _exact_search_config():
    return _search_config(
        collection=Collection(systems=((2, 4),)),
        landscapes=criteria_named("pooled + γ=ln(m)/2"),
        methods=(MH_UNIFORM, GREEDY),
        exact=SEARCH_EXACT,
    )


def _exact_arguments(config):
    """The arguments of ``exact_outcome`` for the landscape of ``config``
    on SMALL_TWO, as the search part builds them."""
    system, dataset = _dataset(SMALL_TWO, config.collection, config.condition)
    space = mask_space(system, ALL)
    (criterion,) = config.landscapes
    scorer = _scorer(dataset, criterion, SMALL_TWO)
    table = score_table(space, scorer, None)
    return criterion, scorer, table, space, space.mask(system.adjacency)


def test_the_exact_minimum_is_the_reference_on_two_bodies():
    config = _exact_search_config()
    result = search_task(config, SMALL_TWO)
    assert not result.failures
    values = result.values
    found = exact_outcome(*_exact_arguments(config))
    assert values["reference_exact"].all()
    assert values["reference"][0] == found["loss"]
    assert values["minimisers"][0] == found["minimisers"]
    reference = values["reference"][0]
    for loss in (values["reference_search"][0], values["truth_loss"][0]):
        assert loss > reference or tied(loss, reference)
    gaps = values["measures"][0, :, SEARCH_MEASURES.index("gap")]
    reached = values["measures"][0, :, SEARCH_MEASURES.index("reached")]
    assert np.all((gaps > 0) | tied(gaps + reference, reference))
    np.testing.assert_array_equal(
        reached == 1, tied(gaps + reference, reference)
    )


def test_the_exact_reference_is_the_minimum_not_the_lowest_run(monkeypatch):
    """A minimum below every graph the runs find: the reference is it, so
    no run reaches it."""
    original = experiment_lumped_search.exact_outcome

    def lowered(*args):
        found = original(*args)
        return {**found, "loss": found["loss"] - 5.0}

    monkeypatch.setattr(experiment_lumped_search, "exact_outcome", lowered)
    values = search_task(_exact_search_config(), SMALL_TWO).values
    found = original(*_exact_arguments(_exact_search_config()))
    assert values["reference"][0] == found["loss"] - 5.0
    reached = values["measures"][0, :, SEARCH_MEASURES.index("reached")]
    assert not reached.any()


def test_a_run_below_an_exact_reference_stops_the_search_part(monkeypatch):
    _raised_minimum(experiment_lumped_search, monkeypatch)
    with pytest.raises(
        RuntimeError, match=rf"System {SMALL_TWO}, pooled \+ γ=ln\(m\)/2"
    ):
        search_task(_exact_search_config(), SMALL_TWO)


def test_the_reference_search_counts_when_no_run_gets_as_low():
    # 64 graphs take MH nowhere near the minimum the climbs reach.
    config = _search_config(budgets=((2, 64),), longer=())
    values = search_task(config, 1000).values
    assert values["reference"][0] == values["reference_search"][0]
    reached = values["measures"][0, :, SEARCH_MEASURES.index("reached")]
    gaps = values["measures"][0, :, SEARCH_MEASURES.index("gap")]
    assert not reached.any() and np.all(gaps > 0)


def _causes(result):
    """(variant, cause without the line that raised) of each failure."""
    return [(f.variant, f.cause.split(" [")[0]) for f in result.failures]


def _same_runs(values, other, at):
    """The stored outcomes of the runs ``at`` agree, but for the clock."""
    untimed = [
        n for n, name in enumerate(SEARCH_MEASURES) if name != "seconds"
    ]
    np.testing.assert_array_equal(
        values["measures"][at][..., untimed],
        other["measures"][at][..., untimed],
    )
    for name in ("gap_at", "distinct", "distance", "final_edges"):
        np.testing.assert_array_equal(values[name][at], other[name][at])


def test_a_failed_reference_search_leaves_the_exact_reference(monkeypatch):
    """The exact minimum is the reference without the search: every run
    goes on against it, and the failure is the search's alone."""
    config = _exact_search_config()
    whole = search_task(config, SMALL_TWO).values
    monkeypatch.setattr(experiment_lumped_search, "reference_search", _refused)
    result = search_task(config, SMALL_TWO)
    assert _causes(result) == [
        (
            "pooled + γ=ln(m)/2 | reference search",
            "FloatingPointError: injected",
        )
    ]
    values = result.values
    found = exact_outcome(*_exact_arguments(config))
    assert values["reference"][0] == found["loss"]
    assert values["minimisers"][0] == found["minimisers"]
    assert values["reference_search_failed"][0]
    assert np.isnan(values["reference_search"][0])
    assert not values["reference_failed"].any() and not values["failed"].any()
    assert not whole["reference_search_failed"].any()
    assert values["truth_loss"][0] == whole["truth_loss"][0]
    _same_runs(values, whole, 0)


def test_failed_effect_tests_fail_only_the_methods_that_read_them(
    monkeypatch,
):
    """MH reads no effect test: it runs as on a part without the genetic
    algorithm, and the dataset keeps its digest and budget."""
    config = _search_config(methods=(MH_UNIFORM, GA_DIFFUSION), longer=())
    monkeypatch.setattr(experiment_lumped_search, "effect_tests", _refused)
    result = search_task(config, 1000)
    (landscape,) = config.landscapes
    assert _causes(result) == [
        ("effect tests", "FloatingPointError: injected"),
        (
            f"{landscape.name} | GA diffusion",
            "the effect tests of its dataset failed",
        ),
    ]
    values = result.values
    _, datasets = condition_datasets(
        config.collection, 1000, (config.condition,)
    )
    assert values["digest"][0] == dataset_digest(
        datasets[config.condition.name]
    )
    assert values["budget"] == 256
    np.testing.assert_array_equal(values["failed"], [[False, True]])
    assert np.isnan(values["measures"][0, 1]).all()
    assert not values["reference_failed"].any()
    alone = search_task(_search_config(longer=()), 1000).values
    assert values["reference"][0] == alone["reference"][0]
    _same_runs(values, alone, (0, 0))


@pytest.mark.parametrize("exact", [False, True])
def test_a_failed_price_of_an_edge_loses_its_landscape_alone(
    monkeypatch, exact
):
    """The price is fitted on the data; "pooled" has none and runs as on
    its own."""
    priced = ["pooled + γ=ln(m)/2"] if exact else [CHEAP[0].name]
    config = _search_config(
        landscapes=criteria_named("pooled", *priced),
        longer=(),
        collection=Collection(systems=((2, 4),)),
        exact=SEARCH_EXACT if exact else NEVER,
    )
    index = SMALL_TWO
    assert (
        config.exact.applies(
            config.collection, 2, ALL, config.landscapes[1].options
        )
        == exact
    )
    monkeypatch.setattr(experiment_criteria, "mean_edge_price", _refused)
    result = search_task(config, index)
    assert _causes(result) == [
        (f"{priced[0]} | price of an edge", "FloatingPointError: injected")
    ]
    values = result.values
    np.testing.assert_array_equal(values["reference_failed"], [False, True])
    np.testing.assert_array_equal(values["failed"], [[False], [True]])
    assert np.isnan(values["reference"][1])
    assert not values["reference_search_failed"].any()
    monkeypatch.undo()
    alone = search_task(
        replace(config, landscapes=config.landscapes[:1]), index
    )
    assert values["reference"][0] == alone.values["reference"][0]
    _same_runs(values, alone.values, 0)


def test_a_failed_run_is_counted_and_marked_in_the_search_tables(
    tmp_path, monkeypatch
):
    config = _search_config(methods=(MH_UNIFORM, GREEDY))
    original = experiment_lumped_search.checked_run

    def broken(method, config, problem, *rest):
        if method.name == "greedy, restarts" and problem[2] == 1001:
            raise FloatingPointError("injected")
        return original(method, config, problem, *rest)

    monkeypatch.setattr(experiment_lumped_search, "checked_run", broken)
    run_part(tmp_path, "search", config, run_search_part, 1, _quiet)
    arrays, record = load_part(tmp_path, "search", config)
    assert arrays["failed"].sum() == 1 and arrays["failed"][1, 0, 1]
    assert record["runs"] == [
        "MH uniform",
        "greedy, restarts",
        "MH uniform, 4 B",
    ]
    tables = search_tables(arrays, record)
    text = _text(tables)
    rows = [
        line
        for line in text.splitlines()
        if line.startswith("| greedy, restarts |")
    ]
    # The shares count the failed run as a miss, McNemar as a wrong
    # answer; the other cells are over the one run that finished.
    assert len(rows) == 5
    main, paired, *others = rows
    assert main.count(" [1 failed]") == 3 and "[1]" in main
    assert paired.endswith(" [1 / 0 failed] |")
    assert all("[1]" in row for row in others)
    assert "FloatingPointError: injected" in text
    assert "each run against MH uniform" in text
    assert "2 bodies: Reference: not exact" in text


def test_a_run_counts_at_a_mark_only_when_it_got_there():
    from dagselect.experiment_lumped_tables import _held_at_marks

    measures = np.zeros((2, 1, 2, len(SEARCH_MEASURES)))
    evaluations = SEARCH_MEASURES.index("evaluations")
    # System 0 has B = 8, system 1 B = 16; run 1 has four times B.
    measures[:, 0, :, evaluations] = [[8, 9], [3, 64]]
    arrays = {"budget": np.array([8, 16]), "measures": measures}
    record = {"factors": [1, 4]}
    np.testing.assert_array_equal(
        _held_at_marks(arrays, record, (0, 0), 3),
        [[True, True, True], [False, False, False]],
    )
    np.testing.assert_array_equal(
        _held_at_marks(arrays, record, (0, 1), 3),
        [[True, False, False], [True, True, True]],
    )


def test_a_population_at_a_mark_is_the_one_at_the_end_of_its_round(
    monkeypatch,
):
    """Four chains of 16 steps a round: the first round of MH uniform
    evaluates far more than 16 graphs, so the population read at mark 16
    holds every chain, where the same run stopped at 16 holds one."""
    rounds = []

    class Recorded(RUNNERS["mh"]):
        def advance(self):
            made = super().advance()
            rounds.append((self.loss.evaluations, self.population()))
            return made

    monkeypatch.setitem(experiment_lumped_search.KINDS, "mh", Recorded)
    config = _search_config(budgets=((2, 128),), checkpoints=4, longer=())
    problem = _problem(config)
    run = run_method(MH_UNIFORM, config, problem, 128, None)
    ends = [count for count, _ in rounds]
    for mark, held in zip((16, 32, 64, 128), run.populations, strict=True):
        first = next(k for k, count in enumerate(ends) if count >= mark)
        np.testing.assert_array_equal(held, rounds[first][1])
    # The rule matters here: the first round ends past mark 16, and the
    # run moves on after it.
    assert ends[0] > 16 and len(ends) > 1
    assert not np.array_equal(run.populations[0], run.final)
    assert population_diversity(run.populations[0]).distinct == 4
    stopped = run_method(MH_UNIFORM, config, problem, 16, None)
    assert stopped.evaluations == 16
    assert population_diversity(stopped.final).distinct == 1


def test_median_cell_keeps_only_the_chosen_runs():
    kept = np.array([True, False, True])
    assert median_cell([1.0, np.nan, 4.0], kept, 1) == "2.5 [2]"
    assert median_cell([1.0, 2.0, 4.0], np.ones(3, bool)) == "2"
    assert median_cell([1.0, 2.0, 4.0], np.zeros(3, bool)) == "n/a"
    with pytest.raises(ValueError, match="no value"):
        median_cell([1.0, 2.0, np.nan], kept)


# ---------------------------------------------------------------- fingerprint


def _imported(path):
    """Files of this repository that one module imports."""
    found = set()
    for node in ast.walk(ast.parse(path.read_text(encoding="utf-8"))):
        if not isinstance(node, ast.ImportFrom):
            continue
        if node.level == 1:
            stem = [path.parent.name] + (node.module or "").split(".")
        elif node.module.split(".")[0] in ("dagselect", "graphmh"):
            stem = node.module.split(".")
        else:
            continue
        for parts in [stem] + [stem + [alias.name] for alias in node.names]:
            module = SOURCE_ROOT.joinpath(*[p for p in parts if p])
            if module.with_suffix(".py").is_file():
                found.add(module.with_suffix(".py"))
            elif (module / "__init__.py").is_file():
                found.add(module / "__init__.py")
    return found


def import_closure(module):
    """Every file a module imports at any depth; a package's __init__ is
    followed but not hashed."""
    seen, waiting = set(), [SOURCE_ROOT / f"dagselect/{module}.py"]
    while waiting:
        current = waiting.pop()
        if current not in seen:
            seen.add(current)
            waiting.extend(_imported(current))
    return {
        str(path.relative_to(SOURCE_ROOT))
        for path in seen
        if path.name != "__init__.py"
    }


def test_the_fingerprint_hashes_every_imported_source():
    found = import_closure("experiment_lumped")
    assert found == set(experiment_lumped.SOURCES)
    assert "dagselect/experiment_lumped_tables.py" not in found
    assert "dagselect/experiment_lumped_search.py" not in found
    found = import_closure("experiment_lumped_search")
    assert found == set(SearchConfig.sources)
    assert "dagselect/experiment_lumped_tables.py" not in found
