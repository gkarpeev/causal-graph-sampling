"""Fits and complete MH paths on individual samples of the equations."""

from dataclasses import dataclass
from typing import ClassVar

import numpy as np

from .experiment import SEARCH
from .experiment_equations import (
    DOUBLED,
    NODES,
    ROOT,
    Criterion,
    EquationsConfig,
    checked_exact,
    read_collection,
    rebuild,
    rows_digest,
    sample_task,
    starts,
    stream,
)
from .experiment_proposals import make_proposal
from .experiment_search import MH_UNIFORM
from .search import Tracker, mh_search

# The first random start follows the chain from the empty graph.
SHOWN = 1


def collection_weights(config):
    """Return the generating and fitted weights from the collection."""
    with np.load(ROOT / config.collection) as archive:
        return {key: archive[key] for key in ("weights", "truth_weights")}


def check_truth_fit(weights, task, stored):
    """Raise ValueError if the generating graph has a different fit."""
    if not np.allclose(
        weights, stored["truth_weights"][task.row], rtol=1e-9, atol=1e-10
    ):
        raise ValueError(f"{task.model}: fit differs from truth_weights")


@dataclass(frozen=True)
class TraceConfig:
    """The row and digest selected from the criteria part and the fixed
    number of proposals per chain. Reject an empty trace.
    """

    row: int
    rows_digest: str
    collection: str
    collection_sha256: str
    seed: int = 20261213
    steps: int = 320
    criterion: Criterion = DOUBLED
    methods: tuple = (MH_UNIFORM,)
    start_probability: float = EquationsConfig.start_probability
    sources: ClassVar[tuple] = EquationsConfig.sources + (
        "dagselect/experiment_examples.py",
    )

    def __post_init__(self):
        if self.steps < 1:
            raise ValueError("A trace needs at least one proposal")


def _paths(config, task, sample, exact):
    """Return all states, losses and acceptance decisions in chain order.

    Keep the rounds of the equations search so each proposal uses the
    same stream position. Raise ValueError if any evaluation differs
    from the enumeration.
    """
    (method,) = config.methods
    counted = sample.counted()
    tracker = Tracker(counted.loss(config.criterion), counted.computations)
    proposal = make_proposal(
        method.proposal, sample.space, counted, tracker, method.temperature
    )
    rng = stream(config, task, SEARCH)
    current = starts(config, sample.space, task)
    shape = (method.members, config.steps + 1)
    states = np.empty((*shape, sample.space.size), dtype=bool)
    losses = np.empty(shape)
    accepted = np.empty((method.members, config.steps), dtype=bool)
    for first in range(0, config.steps, method.round_steps):
        stop = min(first + method.round_steps, config.steps)
        run = mh_search(
            sample.space,
            tracker,
            proposal,
            current,
            stop - first,
            rng,
            temperature=method.temperature,
        )
        # A round starts at the last state of the preceding round.
        for i, chain in enumerate(run.chains):
            states[i, first : stop + 1] = chain.states
            losses[i, first : stop + 1] = chain.losses
            accepted[i, first:stop] = chain.accepted
        current = run.population
    exact.check(tracker.trace())
    return states, losses, accepted


def run_chain_trace(config, workers=1, say=None):
    """Return the landscape, four paths and fits on the damped wave.

    Masks and weights use the available edges in library order. Step zero
    is the start, accepted[:, t] describes the move from t to t + 1.
    Raise ValueError for different sample rows, graphs, fits or losses.
    """
    stored = read_collection(config)
    task = sample_task(stored, config.row)
    sample = rebuild(task)
    digest = rows_digest(sample)
    if digest != config.rows_digest:
        raise ValueError(
            f"{task.model}: different rows_digest, configured "
            f"{config.rows_digest}, rebuilt {digest}"
        )
    exact = checked_exact(sample, config.criterion, task)
    states, losses, accepted = _paths(config, task, sample, exact)
    best = states[SHOWN, np.argmin(losses[SHOWN])]
    weights = collection_weights(config)
    truth_fit = sample.scorer.fit(task.truth)
    check_truth_fit(truth_fit, task, weights)
    best_fit = sample.scorer.fit(sample.graph(best))
    # Both wave equations use the same number of weak-form rows.
    (regression_rows,) = {len(row.y) for row in sample.scorer.rows.values()}
    edges = [(NODES[i], NODES[j]) for i, j in sample.space.edges]
    nodes = [name for name in NODES if any(name in edge for edge in edges)]
    arrays = dict(
        model=task.model,
        row=task.row,
        base=task.key[2],
        level=task.level,
        rows_digest=digest,
        nodes=nodes,
        edges=edges,
        truth=sample.truth,
        graphs=exact.masks,
        graph_losses=exact.losses,
        minimum=exact.minimum,
        minimisers=exact.masks[exact.best],
        states=states,
        losses=losses,
        accepted=accepted,
        best=best,
        weights=weights["weights"][task.row, sample.available],
        truth_weights=truth_fit[sample.available],
        best_weights=best_fit[sample.available],
    )
    return {key: np.asarray(value) for key, value in arrays.items()}, {
        "failures": [],
        "sample": task.label,
        "regression_rows": regression_rows,
    }
