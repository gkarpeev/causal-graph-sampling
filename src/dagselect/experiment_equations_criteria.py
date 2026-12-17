"""Criteria on the whole laboratory 4 collection, without search.

On the random structural models of experiment 1 the stability term of
weight 1 recovers as many true graphs as a doubled price of an edge. Is
its gain on the equations, too, only that of a stronger price per edge?
Every sample of the collection with a true graph is rebuilt and all its
graphs are scored by each criterion of ``CRITERIA``
(``experiment_equations``), so the stored minimisers check J at both
stability weights on every sample. A price gamma |G| on J without the
stability term is fitted after the run (``experiment_equations_tables``);
for it every sample keeps its profile: for each number of edges k, the
least J without the stability term among the graphs of k edges, the
first of them in the order of enumeration, and the least J among the
other graphs of k edges. The minimiser of J + gamma |G| is one of these
graphs for every gamma, and it is the only one when one k reaches the
least J + gamma k and the second graph of k edges does not. Both are
ties at the priced loss, which no count made at one price can stand
for: the tolerance of a tie is relative, so two graphs that tie at
J + gamma k need not tie at J.

A task is one base sample with all its levels, which share the simulated
fields, so the fields are made once. Every sample keeps the digest of its
rebuilt weak-form rows (``experiment_equations.rows_digest``), which a
table that joins this part with another compares sample by sample.
"""

from dataclasses import dataclass
from functools import partial
from typing import ClassVar

import numpy as np

from eqgraph.collection import make_samples
from eqgraph.config import DEFAULT_CONFIG as LAB4

from .experiment import (
    Failure,
    TaskResult,
    attempt,
    failure_records,
    run_tasks,
    stack,
)
from .experiment_equations import (
    CANDIDATES,
    COLLECTION,
    CRITERIA,
    NO_TERM,
    EquationsConfig,
    check_criteria,
    checked_exact,
    pinned,
    read_collection,
    rebuild,
    rows_digest,
    sample_task,
)


@dataclass(frozen=True)
class CriteriaConfig:
    """``collection_sha256`` pins the stored collection (``pinned`` fills
    it in). For quick checks, ``bases`` takes only the first base samples
    of each model (None: all of them) and ``models`` only the models named
    (empty: all of them)."""

    collection: str = COLLECTION
    collection_sha256: str = ""
    criteria: tuple = CRITERIA
    bases: int | None = None
    models: tuple = ()
    sources: ClassVar[tuple] = EquationsConfig.sources + (
        "dagselect/experiment_equations_criteria.py",
    )

    def __post_init__(self):
        check_criteria(self.criteria)
        if self.bases is not None and self.bases < 1:
            raise ValueError("Take at least one base sample per model")


def criteria_config(**settings):
    return pinned(CriteriaConfig, **settings)


def base_tasks(config, stored):
    """The samples with a true graph grouped by base sample, in order of
    model and base, each group in order of level. All groups must have the
    same levels, so that their arrays stack."""
    groups = {}
    for row in np.flatnonzero(stored["has_truth"]):
        key = (str(stored["model"][row]), int(stored["base"][row]))
        groups.setdefault(key, []).append(int(row))
    taken, per_model = [], {}
    for model, base in sorted(groups):
        if config.models and model not in config.models:
            continue
        per_model[model] = per_model.get(model, 0) + 1
        if config.bases is None or per_model[model] <= config.bases:
            rows = sorted(
                groups[model, base], key=lambda r: stored["level"][r]
            )
            taken.append(tuple(sample_task(stored, row) for row in rows))
    if not taken:
        raise ValueError("No base sample with a true graph is selected")
    levels = {tuple(task.level for task in group) for group in taken}
    if len(levels) != 1:
        raise ValueError(f"Base samples have different levels: {levels}")
    return taken


def profile(sample, task):
    """For k = 0..12 edges: the least J without the stability term among
    the graphs of k edges (inf where the sample has none), the first such
    graph in the order of enumeration, on all candidate edges, and the
    least J among the other graphs of k edges (inf where there is none),
    which may equal the least."""
    exact = checked_exact(sample, NO_TERM, task)
    counts = exact.masks.sum(axis=1)
    least = np.full(CANDIDATES + 1, np.inf)
    graphs = np.zeros((CANDIDATES + 1, CANDIDATES), dtype=bool)
    second = np.full(CANDIDATES + 1, np.inf)
    for count in range(sample.space.size + 1):
        members = np.flatnonzero(counts == count)
        # A stable sort puts first the graph that np.argmin picks.
        ordered = members[np.argsort(exact.losses[members], kind="stable")]
        least[count] = exact.losses[ordered[0]]
        graphs[count] = sample.graph(exact.masks[ordered[0]])
        if len(ordered) > 1:
            second[count] = exact.losses[ordered[1]]
    return least, graphs, second


def _layout(config):
    count = len(config.criteria)
    return {
        "row": -1,
        "kind": "",
        "model": "",
        "base": -1,
        "level": -1,
        "part": -1,
        "available": np.zeros(CANDIDATES, dtype=bool),
        "truth": np.zeros(CANDIDATES, dtype=bool),
        # Empty for a sample that could not be rebuilt.
        "rows_digest": "",
        "price": np.nan,
        "sample_failed": False,
        "failed": np.zeros(count, dtype=bool),
        "minimiser": np.zeros((count, CANDIDATES), dtype=bool),
        "minimisers": np.full(count, np.nan),
        "profile_failed": False,
        "profile": np.full(CANDIDATES + 1, np.nan),
        "profile_graph": np.zeros((CANDIDATES + 1, CANDIDATES), dtype=bool),
        "profile_second": np.full(CANDIDATES + 1, np.nan),
    }


def sample_values(config, task, made, cause):
    """The minimiser of each criterion, the number of graphs tied with it
    and the profile of one sample; ``made`` is ``make_samples`` of its base,
    or None with the ``cause`` of its failure."""
    values = _layout(config)
    values.update(
        row=task.row,
        kind=task.kind,
        model=task.model,
        base=task.key[2],
        level=task.level,
        part=task.part,
        available=task.available,
        truth=task.truth,
    )
    if cause is None:
        sample, cause = attempt(rebuild, task, made)
    if cause is not None:
        values["sample_failed"] = True
        values["failed"][:] = True
        values["profile_failed"] = True
        return values, [Failure(task.label, "sample", cause)]
    values["rows_digest"] = rows_digest(sample)
    # The mean price ln(m)/2 of an edge, to express a fitted gamma in it.
    values["price"] = float(sample.prices.mean())
    failures = []
    for number, criterion in enumerate(config.criteria):
        exact, cause = attempt(checked_exact, sample, criterion, task)
        if cause is not None:
            values["failed"][number] = True
            failures.append(
                Failure(task.label, f"exact, {criterion.name}", cause)
            )
            continue
        first = exact.masks[int(np.argmin(exact.losses))]
        values["minimiser"][number] = sample.graph(first)
        values["minimisers"][number] = float(exact.best.sum())
    found, cause = attempt(profile, sample, task)
    if cause is not None:
        values["profile_failed"] = True
        failures.append(Failure(task.label, "profile", cause))
    else:
        (
            values["profile"],
            values["profile_graph"],
            values["profile_second"],
        ) = found
    return values, failures


def criteria_task(config, tasks):
    """Every criterion on the samples of one base sample."""
    made, cause = attempt(make_samples, tasks[0].key, LAB4)
    found = [sample_values(config, task, made, cause) for task in tasks]
    values = {
        name: np.stack([np.asarray(item[0][name]) for item in found])
        for name in found[0][0]
    }
    failures = [failure for _, items in found for failure in items]
    return TaskResult(tasks[0].label, values, failures)


def run_criteria(config, workers, say=None):
    """Every sample of the collection with a true graph, one row each."""
    stored = read_collection(config)
    tasks = base_tasks(config, stored)
    results = run_tasks(partial(criteria_task, config), tasks, workers, say)
    arrays = {
        name: value.reshape(-1, *value.shape[2:])
        for name, value in stack(results).items()
    }
    record = {
        "failures": failure_records(results),
        "criteria": [criterion.name for criterion in config.criteria],
    }
    return arrays, record
