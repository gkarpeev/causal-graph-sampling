"""Family IV, part 3: the distribution that the samplers of part 2 target,
weighed exactly.

A sampler of pi(G) ∝ exp(-L(G)), with L = J + gamma |G| the loss of a
criterion at temperature 1 (as the samplers of part 2 run), should
reproduce the edge probabilities of pi, not the published graph: when pi
spreads its mass, a correct sampler is as far from the truth as pi itself.
With six variables and every ordered pair a candidate there are 3 781 503
DAGs, few enough to weigh each one, so the edge probabilities of pi are
exact on the main cell. The losses come from the local scores of the
exact minimum of part 2 (``exact_criterion``), which every loss a search
saw was checked against; the least of them must be that minimum, and the
DAGs that tie it must be its minimisers.

Part 2 stores the edge frequencies of a sampler pooled over its chains.
To tell chains that disagree from chains that agree on a wrong answer,
the samplers run once more with the streams of part 2 and the frequencies
of each chain are kept; the pooled frequencies and the graphs evaluated
must be those of part 2, which ``experiment_chambers_tables`` checks.
"""

import math
from dataclasses import dataclass
from functools import lru_cache, partial
from typing import ClassVar

import numpy as np

from .data import hide_targets
from .experiment import (
    SCORING,
    SEARCH,
    Failure,
    TaskResult,
    attempt,
    dataset_digest,
    failure_records,
    run_tasks,
    stack,
    stream,
)
from .experiment_chambers import (
    FAMILY,
    SOURCES,
    SearchConfig,
    _dataset,
    _record,
    _reference,
    check_data,
    data_directory,
    starts,
)
from .experiment_metrics import tied
from .experiment_search import RUNNERS, SAMPLING_KINDS, Setting
from .scoring import DagScorer
from .search import Tracker

GIBBS_SOURCES = SOURCES + ("dagselect/experiment_chambers_gibbs.py",)
# Seven nodes give 1 138 779 265 DAGs: too many to hold their losses.
MAX_ENUMERATED_NODES = 6
# How concentrated pi is: the fewest DAGs that hold these shares of it.
MASS_LEVELS = (0.5, 0.9, 0.99)


def _layerings(remaining):
    """Ordered partitions of the node bitmask ``remaining`` into nonempty
    layers, as tuples of bitmasks."""
    if not remaining:
        yield ()
        return
    layer = remaining
    while layer:
        for rest in _layerings(remaining & ~layer):
            yield (layer,) + rest
        layer = (layer - 1) & remaining


def _submasks(mask):
    found, subset = [], mask
    while True:
        found.append(subset)
        if subset == 0:
            return found
        subset = (subset - 1) & mask


@lru_cache(maxsize=2)
def layered_dags(count):
    """Every DAG on ``count`` nodes once, as the parent bitmask of each
    node (rows of a read-only array).

    Layer 0 holds the nodes without parents; a node of layer k > 0 takes
    its parents from layers 0..k-1, at least one from layer k-1. The layer
    of a node is then the length of the longest path into it, so every DAG
    has exactly one such description, and no DAG is listed twice.
    ``graphs.all_dags`` would walk all 2^30 masks of six nodes instead.
    """
    if not 1 <= count <= MAX_ENUMERATED_NODES:
        raise ValueError(
            f"{count} nodes: DAGs are enumerated on 1 to "
            f"{MAX_ENUMERATED_NODES} nodes"
        )
    blocks = []
    for layers in _layerings((1 << count) - 1):
        choices, before, last = [None] * count, 0, 0
        for layer in layers:
            options = (
                [s for s in _submasks(before) if s & last] if before else [0]
            )
            for node in range(count):
                if layer >> node & 1:
                    choices[node] = np.array(options, dtype=np.uint8)
            before, last = before | layer, layer
        grids = np.meshgrid(*choices, indexing="ij")
        blocks.append(np.stack([grid.ravel() for grid in grids], axis=1))
    dags = np.concatenate(blocks)
    dags.setflags(write=False)
    return dags


def edge_masks(space, dags):
    """Masks over the edges of ``space`` of DAGs given as parent bitmasks."""
    dags = np.asarray(dags)
    return np.stack(
        [(dags[:, child] >> parent) & 1 for parent, child in space.edges],
        axis=1,
    ).astype(bool)


def _check_complete(space):
    count = space.node_count
    if space.size != count * (count - 1) or count > MAX_ENUMERATED_NODES:
        raise ValueError(
            "pi is weighed over every DAG: every ordered pair of at most "
            f"{MAX_ENUMERATED_NODES} nodes must be a candidate edge"
        )


def _local_array(table, count):
    """The local scores with the price by node and parent bitmask."""
    local = np.full((count, 1 << count), np.nan)
    for (node, parents), value in table.items():
        local[node, sum(1 << parent for parent in parents)] = value
    for node in range(count):
        allowed = [s for s in range(1 << count) if not s >> node & 1]
        if np.isnan(local[node, allowed]).any():
            raise ValueError(f"The local scores of node {node} lack a set")
    return local


def _in_dag_order(masks):
    """Rows in the order of ``graphs.all_dags``, as ``exact`` gives them."""
    return masks[np.lexsort(masks.T[::-1])]


def exact_target(space, exact, truth):
    """pi over every DAG of ``space`` from the local scores of ``exact``
    (an ``experiment_chambers.ExactCriterion``): its least loss and the
    DAGs that tie it, the probability of each edge, of the published graph
    ``truth`` and of the first minimiser, the entropy (nats) and the
    fewest DAGs that hold each share of ``MASS_LEVELS``."""
    _check_complete(space)
    count = space.node_count
    dags = layered_dags(count)
    local = _local_array(exact.table, count)
    losses = sum(local[node][dags[:, node]] for node in range(count))
    minimum = float(losses.min())
    if not tied(minimum, exact.minimum):
        raise RuntimeError(
            f"The least loss over every DAG {minimum!r} is not the exact "
            f"minimum {exact.minimum!r}"
        )
    best = np.flatnonzero(tied(losses, minimum))
    if not np.array_equal(
        _in_dag_order(edge_masks(space, dags[best])),
        _in_dag_order(np.asarray(exact.masks, dtype=bool)),
    ):
        raise RuntimeError(
            f"The enumeration ties {len(best)} DAGs at the minimum, the "
            f"exact minimum {len(exact.masks)} others"
        )
    # Weights relative to the minimum: exp(-L) itself overflows.
    shifted = losses - minimum
    weights = np.exp(-shifted)
    total = float(weights.sum())
    probability = weights / total
    subsets = np.arange(1 << count)
    mass = [
        np.bincount(dags[:, node], weights=probability, minlength=1 << count)
        for node in range(count)
    ]
    edges = np.array(
        [
            mass[child][subsets >> parent & 1 == 1].sum()
            for parent, child in space.edges
        ]
    )
    held = np.cumsum(np.sort(probability)[::-1])

    def relative(masks):
        found = exact.losses(space, masks)[0] - minimum
        return math.exp(-found) / total

    return {
        "minimum": minimum,
        "minimisers": len(best),
        "edge_probability": edges,
        "truth_probability": relative([truth]),
        "minimiser_probability": relative(exact.masks[:1]),
        "entropy": math.log(total) + float(probability @ shifted),
        "holding": [
            int(np.searchsorted(held, level)) + 1 for level in MASS_LEVELS
        ],
    }


@dataclass(frozen=True)
class GibbsConfig:
    """Part 3 on the subsamples and plans of part 2 (``search``), whose
    streams its samplers reuse."""

    search: SearchConfig
    sources: ClassVar[tuple] = GIBBS_SOURCES

    def __post_init__(self):
        _check_complete(self.search.cell.space)
        if not self.samplers:
            raise ValueError("Part 2 has no sampler to compare with pi")

    @property
    def samplers(self):
        return [m.name for m in _samplers(self.search.plans[0])]

    @property
    def chains(self):
        """The most chains or members of a sampler."""
        return max(
            m.members for plan in self.search.plans for m in _samplers(plan)
        )


def _samplers(plan):
    return [m for m in plan.methods if m.kind in SAMPLING_KINDS]


def chain_frequencies(
    method, criterion, seen, exact, effects, starting, config, index
):
    """A sampler of part 2 once more, as ``experiment_chambers.run_method``
    runs it and from the same streams: the edge frequencies of each chain
    after its burn-in, the states each kept, the pooled frequencies and the
    graphs evaluated. ``run_method`` keeps only the pooled frequencies, and
    its module is pinned by the hash of the stored parts, so its loop is
    repeated here; the tables check that the repetition gives part 2."""
    scorer = DagScorer(
        seen, criterion.options, stream(config.seed, FAMILY, index, SCORING)
    )
    price, budget = exact.price, config.budget

    def loss(mask):
        return scorer.loss(mask) + price * sum(mask)

    tracker = Tracker(loss, lambda: scorer.computation_count)
    runner = RUNNERS[method.kind](
        method,
        seen.space,
        tracker,
        stream(config.seed, FAMILY, index, SEARCH),
        starting,
        Setting(scorer, effects, config.start_probability, budget),
    )
    proposals = 0
    while tracker.evaluations < budget and proposals < config.cap * budget:
        made = runner.advance()
        if made == 0 and tracker.evaluations < budget:
            raise RuntimeError(f"{method.name} made no proposal in a round")
        proposals += made
    # As ``samples`` cuts them, the burn-in of each chain apart. A chain
    # whose turn came just before the budget ended keeps no state: its
    # frequencies are unknown, not zero.
    size, kept = seen.space.size, []
    for pieces in runner.paths:
        states = np.concatenate(pieces) if pieces else np.zeros((0, size))
        kept.append(states[int(len(states) * config.burn_in) :])
    pooled = runner.samples(config.burn_in).mean(axis=0)
    if not np.array_equal(np.concatenate(kept).mean(axis=0), pooled):
        raise RuntimeError(f"The chains of {method.name} are not its samples")
    return {
        "chain_edges": np.array(
            [s.mean(axis=0) if len(s) else np.full(size, np.nan) for s in kept]
        ),
        "chain_kept": [len(states) for states in kept],
        "pooled_edges": pooled,
        "evaluations": tracker.evaluations,
    }


def _gibbs_layout(config):
    space = config.search.cell.space
    plans, samplers = len(config.search.plans), len(config.samplers)
    return {
        "index": -1,
        "digest": "",
        "true_mask": np.zeros(space.size, dtype=bool),
        "failed": np.zeros(plans, dtype=bool),
        "minimum": np.full(plans, np.nan),
        "minimisers": np.zeros(plans, dtype=int),
        "edge_probability": np.full((plans, space.size), np.nan),
        "truth_probability": np.full(plans, np.nan),
        "minimiser_probability": np.full(plans, np.nan),
        "entropy": np.full(plans, np.nan),
        "holding": np.zeros((plans, len(MASS_LEVELS)), dtype=int),
        "sampler_failed": np.zeros((plans, samplers), dtype=bool),
        "chain_edges": np.full(
            (plans, samplers, config.chains, space.size), np.nan
        ),
        "chain_kept": np.zeros((plans, samplers, config.chains), dtype=int),
        "pooled_edges": np.full((plans, samplers, space.size), np.nan),
        "evaluations": np.zeros((plans, samplers), dtype=int),
    }


def gibbs_task(config, directory, index):
    """pi of every plan and its samplers once more on subsample ``index``."""
    search = config.search
    task = (search.cell.key, index)
    values = _gibbs_layout(config)
    values["index"] = index
    dataset, cause = attempt(_dataset, search, directory, index)
    if cause is not None:
        values["failed"][:] = True
        values["sampler_failed"][:] = True
        return TaskResult(task, values, [Failure(task, "subsample", cause)])
    values["true_mask"][:] = dataset.true_mask
    values["digest"] = dataset_digest(dataset)
    starting = starts(search, dataset.space, index)
    failures = []
    for number, plan in enumerate(search.plans):
        name = plan.criterion.name
        found, cause = attempt(
            _reference, search, dataset, plan.criterion, index
        )
        if cause is None:
            exact, _, effects = found
            target, cause = attempt(
                exact_target, dataset.space, exact, dataset.true_mask
            )
        if cause is not None:
            values["failed"][number] = True
            values["sampler_failed"][number] = True
            failures.append(Failure(task, f"pi, {name}", cause))
            continue
        for key, value in target.items():
            values[key][number] = value
        seen = hide_targets(dataset) if plan.criterion.hidden else dataset
        for column, method in enumerate(_samplers(plan)):
            found, cause = attempt(
                chain_frequencies,
                method,
                plan.criterion,
                seen,
                exact,
                effects,
                starting,
                search,
                index,
            )
            if cause is not None:
                values["sampler_failed"][number, column] = True
                failures.append(Failure(task, f"{method.name}, {name}", cause))
                continue
            chains = len(found["chain_kept"])
            for key, value in found.items():
                if key.startswith("chain_"):
                    values[key][number, column, :chains] = value
                else:
                    values[key][number, column] = value
    return TaskResult(task, values, failures)


def run_gibbs(config, workers, say=None, data=None):
    """Part 3: arrays with a row per subsample of part 2 and a record with
    the failures."""
    directory = data_directory(data)
    check_data(directory, config.search.data_sha256)
    task = partial(gibbs_task, config, directory)
    indices = list(range(config.search.subsamples))
    results = run_tasks(task, indices, workers, say)
    record = {
        **_record(config.search),
        "failures": failure_records(results),
        "criteria": [plan.criterion.name for plan in config.search.plans],
        "samplers": config.samplers,
        "mass_levels": list(MASS_LEVELS),
    }
    return stack(results), record
