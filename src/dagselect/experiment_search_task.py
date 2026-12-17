"""Experiment 3: every method on one dataset against the exact landscape.

The reference of every method is the exact landscape of the criterion on
the dataset (``experiment_exact``): the least loss and the graphs tied
with it, ln Z_rel, the probability of every edge under pi(G) ~ exp(-J(G))
and that of the generating graph, all read from one table of local scores
with the price of the criterion. It is exact at every size the exact
distribution takes (``exact_posterior.MAX_NODES`` nodes), and a part with
larger graphs is refused before its first dataset: there is no other
reference. Every loss a method saw must be the table's.

The methods, the run of one method and its measures are in
``experiment_search``, which the other families of datasets share.
"""

import time
from functools import partial

import numpy as np

from .exact_posterior import MAX_NODES
from .experiment import (
    FAMILIES,
    SCORING,
    Failure,
    TaskResult,
    attempt,
    build_dataset,
    failure_records,
    run_tasks,
    stack,
    stream,
)
from .experiment_exact import exact_landscape
from .experiment_metrics import calibration, median_graph, tied
from .experiment_search import (
    MEASURES,
    chain_slots,
    method_values,
    run_search,
    significant_effects,
)
from .scoring import DagScorer


def _space(config):
    return FAMILIES[config.family].space(config.condition)


def check_size(config):
    """Refuse a part whose graphs the exact distribution cannot take."""
    nodes = _space(config).node_count
    if nodes > MAX_NODES:
        raise ValueError(
            f"Graphs of {nodes} nodes: the exact landscape, the only "
            f"reference of experiment 3, takes at most {MAX_NODES}"
        )


def _layout(config):
    """The arrays of one dataset. Per method: ``measures`` (``MEASURES``),
    and at each checkpoint of ``config.marks`` the best loss, the mass of
    pi covered and its logarithm, the diversity of the population
    (``distinct``, ``distance``) and its stagnation (``stagnation``,
    ``elapsed``). The trace is exact at a checkpoint, but the population
    is the one at the end of the round in which the method reached it, so
    it may have evaluated more graphs by then. ``effects_seconds`` is the
    time of the effect tests of the dataset, which no method's seconds
    include; NaN when no method reads them."""
    space = _space(config)
    methods, marks = len(config.methods), len(config.marks)
    return {
        "index": -1,
        "true_mask": np.zeros(space.size, dtype=bool),
        "reference": np.nan,
        "truth_loss": np.nan,
        "exact_unique": np.nan,
        "exact_minimisers": np.nan,
        "log_relative": np.nan,
        "truth_probability": np.nan,
        "log_truth_probability": np.nan,
        "exact_edges": np.full(space.size, np.nan),
        "pi_brier": np.nan,
        "pi_median_exact": np.nan,
        "effects_seconds": np.nan,
        "failed": np.zeros(methods, dtype=bool),
        "digest": np.full(methods, "", dtype="<U16"),
        "measures": np.full((methods, len(MEASURES)), np.nan),
        "best": np.full((methods, marks), np.nan),
        "covered": np.full((methods, marks), np.nan),
        "log_covered": np.full((methods, marks), np.nan),
        "distinct": np.full((methods, marks), np.nan),
        "distance": np.full((methods, marks), np.nan),
        "stagnation": np.full((methods, marks), np.nan),
        "elapsed": np.full((methods, marks), np.nan),
        "sample_edges": np.full((methods, space.size), np.nan),
        "final_edges": np.full((methods, space.size), np.nan),
        "weighted_edges": np.full((methods, space.size), np.nan),
        "chain_edges": np.full(
            (methods, chain_slots(config), space.size), np.nan
        ),
    }


def exact_reference(config, dataset, index):
    """The exact landscape of the criterion on the dataset, from a scorer
    with the resampling weights every method's scorer draws."""
    scorer = DagScorer(
        dataset,
        config.criterion.options,
        stream(config.seed, config.family, index, SCORING),
    )
    return exact_landscape(config.criterion, scorer, dataset.true_mask)


def check_losses(landscape, search, where):
    """The loss a method saw of every graph must be the table's, or its
    measures would be of another landscape."""
    expected = landscape.losses(search.masks)
    wrong = [
        number
        for number, (seen, exact) in enumerate(zip(search.losses, expected))
        if not tied(seen, exact)
    ]
    if wrong:
        raise ValueError(
            f"{where}: the loss differs from the exact table on {len(wrong)} "
            f"graphs, first {search.masks[wrong[0]].astype(int)}"
        )


def _measured(method, config, dataset, index, effects, landscape, where):
    search, digest = run_search(method, config, dataset, index, effects)
    check_losses(landscape, search, where)
    return method_values(search, config, landscape, where), digest


def search_tasks(config):
    check_size(config)
    return [(index,) for index in range(config.stored_rows)]


def search_task(config, task):
    """Every method on one dataset."""
    (index,) = task
    where = f"{config.criterion.name}, dataset {index}"
    values = _layout(config)
    values["index"] = index
    stage = "dataset"
    dataset, cause = attempt(
        build_dataset, config.family, config.seed, index, config.condition
    )
    if cause is None:
        values["true_mask"][:] = dataset.true_mask
        stage = "exact reference"
        landscape, cause = attempt(exact_reference, config, dataset, index)
    if cause is not None:
        values["failed"][:] = True
        return TaskResult(task, values, [Failure(task, stage, cause)])
    # Only the diffusion algorithm reads the effect tests; their failure
    # is that of the methods that read them.
    effects = unread = None
    if any(method.effects for method in config.methods):
        begin = time.perf_counter()
        effects, unread = attempt(significant_effects, dataset)
        values["effects_seconds"] = time.perf_counter() - begin
    truth, edges = landscape.truth, landscape.edge_probabilities
    values.update(
        reference=landscape.minimum,
        truth_loss=landscape.truth_loss,
        exact_unique=float(landscape.truth_unique),
        exact_minimisers=float(landscape.count),
        log_relative=landscape.log_relative,
        truth_probability=landscape.truth_probability,
        log_truth_probability=landscape.log_truth_probability,
        exact_edges=edges,
        pi_brier=calibration(edges, truth).brier,
        pi_median_exact=float(np.array_equal(median_graph(edges), truth)),
    )
    failures = []
    for number, method in enumerate(config.methods):
        if method.effects and unread is not None:
            values["failed"][number] = True
            failures.append(Failure(task, method.name, unread))
            continue
        found, cause = attempt(
            _measured,
            method,
            config,
            dataset,
            index,
            effects,
            landscape,
            where,
        )
        if cause is not None:
            values["failed"][number] = True
            failures.append(Failure(task, method.name, cause))
            continue
        measured, digest = found
        values["digest"][number] = digest
        for name, value in measured.items():
            values[name][number] = value
    return TaskResult(task, values, failures)


def run_search_experiment(config, workers, say=None):
    """All datasets of one part of experiment 3."""
    results = run_tasks(
        partial(search_task, config), search_tasks(config), workers, say
    )
    return stack(results), {"failures": failure_records(results)}
