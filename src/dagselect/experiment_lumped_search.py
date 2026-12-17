"""Part ``search`` of the lumped experiment: search methods at one budget.

Systems of two and three bodies, mask "all", one condition per part. On
two landscapes, J of "pooled + W λ=1" and of the pooled likelihood with a
variance by regime plus the doubled edge price, the methods of the second
version of experiment 3 (``experiment_search``) search with the same
budget B of distinct graphs: every search call stops at B evaluations
(``max_evaluations``), and a run also stops after ``CAP`` B proposals. The
genetic algorithms take the settings the tuning of experiment 3 chose; a
setting equal to another method's runs once.

Two kinds of runs separate the reasons why MH may miss the truth: MH
uniform whose chains all start where one greedy climb from the empty
graph ends (the climb counts against B, and the moves it scanned against
the cap of proposals, as for greedy search), and the samplers of ``LONGER``
with ``LONGER_FACTOR`` B. Every method of a dataset gets the same SCORING,
STARTS and SEARCH streams, so a run with the longer budget repeats the
shorter one over its first B graphs.

The reference of a dataset and landscape is the exact minimum where
``SearchConfig.exact`` takes it (two bodies), and no graph a run or the
reference search evaluated, nor the truth, may lie below it: a task that
finds one stops with an error. Elsewhere (three bodies) it is the lowest
loss of the reference search of part ``criteria``
(``experiment_lumped.reference_search``, which never starts from the
truth) and of every run that finished (the graphs of a run that failed
are lost with it), and the truth can lie below it. A run reaches the
reference when one of its graphs ties it or is lower.
"""

import time
from dataclasses import dataclass, field, replace
from functools import partial
from typing import ClassVar

import numpy as np

from .effects import effect_tests
from .experiment import (
    SEARCH,
    STARTS,
    Failure,
    TaskResult,
    attempt,
    dataset_digest,
    failure_records,
    run_tasks,
    stack,
    stream,
)
from .experiment_lumped import (
    CONDITIONS,
    FAMILY,
    PLAIN_LIMIT,
    Collection,
    ExactRule,
    LumpedCondition,
    against_minimum,
    base_values,
    bodies_of,
    condition_datasets,
    criteria_named,
    criterion_loss,
    exact_outcome,
    failed_dataset,
    first_lowest,
    fresh_scorer,
    heavy_first,
    lowest_graphs,
    mask_space,
    reference_search,
    score_table,
    scorer_for,
    selects_truth,
)
from .experiment_lumped import (
    SOURCES as LUMPED_SOURCES,
)
from .experiment_metrics import structure_scores, tied
from .experiment_search import (
    LONGER_FACTOR,
    MH_UNIFORM,
    POPULATION_MH,
    RUNNERS,
    SAMPLING_KINDS,
    SECOND_METHODS,
    Method,
    Setting,
    climb_moves,
    reaches,
)
from .graphs import random_dag
from .lumped import ALL
from .search import Tracker, greedy_search
from .selection import population_diversity

SOURCES = LUMPED_SOURCES + (
    "dagselect/effects.py",
    "dagselect/experiment_lumped_search.py",
    "dagselect/experiment_search.py",
)
LANDSCAPES = criteria_named(
    "pooled + W λ=1", "pooled, variance by regime + γ=ln(m)/2"
)
# B by body count. One greedy climb from the empty graph evaluated about
# 1700 graphs on two bodies and 6000-7500 on three: B is about 2.5
# climbs, and the longer budget about ten.
BUDGETS = ((2, 4096), (3, 16384))
# Proposals a run may make, in units of its budget. A chain that sits in a
# mode proposes graphs it has scored already: on two bodies MH uniform made
# 4 B proposals for 0.77 B new graphs, at T=0.1 for 0.62 B. Experiment 3
# allows 50 B (``SECOND_CAP``); here that would cost minutes per run on
# three bodies for graphs it has seen, and the share of runs the cap stops
# says how often a run stalls.
CAP = 4
# Candidate edges of mask "all" fit in this many columns (at most 352 on
# three bodies over 1000 random layouts); a larger space fails loudly.
EDGE_ROOM = 400
# The samplers of ``experiment_search.LONGER_METHODS`` but the locally
# balanced one: its chains stop moving long before B (on a two-body system
# all four stood still after six moves; there and on a three-body system
# its best graph stayed about 4900 above J(truth)), so more budget only
# repeats the graphs they hold.
LONGER = (MH_UNIFORM, POPULATION_MH)
AFTER_CLIMB = "mh after a climb"
MH_AFTER_CLIMB = Method(
    "MH uniform from the greedy minimum", AFTER_CLIMB, members=4
)
# The methods of the part, by their names in ``SECOND_METHODS``; the
# tuned genetic algorithms go before the variants with repair, so that a
# variant equal to a tuned setting is the one left out.
BEFORE_TUNED = (
    "MH uniform",
    "MH locally balanced",
    "population MH",
    "MH T=0.3",
    "MH T=0.1",
)
AFTER_TUNED = (
    "GA crossover, repair",
    "GA diffusion, repair",
    "greedy, restarts",
)
SAMPLERS = SAMPLING_KINDS + (AFTER_CLIMB,)
# A part has one table with the stability term per system, where part
# ``criteria`` has twelve (four conditions, three scores): its limit takes
# two bodies in mask "all" (up to 73 733 local scores among the systems of
# the part, 212 s at 2.9 ms each on 11 December; 163 845 in the whole
# collection, about 8 minutes), not three (from 655 367).
SEARCH_EXACT = ExactRule(plain=PLAIN_LIMIT, stable=1 << 18)


def search_methods(tuned):
    """The methods of the part with the tuned genetic algorithms, and the
    names left out because an earlier method has the same settings:
    (methods, ((left out, kept), ...))."""
    found = {method.name: method for method in SECOND_METHODS}
    chosen = (
        [found[name] for name in BEFORE_TUNED]
        + list(tuned)
        + [found[name] for name in AFTER_TUNED]
        + [MH_AFTER_CLIMB]
    )
    kept, aliases = [], []
    for method in chosen:
        settings = replace(method, name="")
        twin = next(
            (other for other in kept if replace(other, name="") == settings),
            None,
        )
        if twin is None:
            kept.append(method)
        else:
            aliases.append((method.name, twin.name))
    return tuple(kept), tuple(aliases)


def scored_first(method):
    """Graphs a method scores before its first move: every member of a
    population, the first start of chains or of a climb."""
    return method.members if method.kind not in ("mh", AFTER_CLIMB) else 1


@dataclass(frozen=True)
class SearchConfig:
    """One condition: ``methods`` with the budget of the body count and
    ``longer`` with ``factor`` times it, on every landscape. ``tuning``
    names the saved part whose choice the tuned genetic algorithms are;
    ``ordered``, ``restarts`` and ``start_probability`` are those of the
    reference search, and the edge probability of a random start;
    ``exact`` says where the reference is the exact minimum."""

    methods: tuple
    collection: Collection = field(
        default_factory=lambda: Collection(systems=((2, 16), (3, 8)))
    )
    condition: LumpedCondition = CONDITIONS[0]
    landscapes: tuple = LANDSCAPES
    longer: tuple = LONGER
    factor: int = LONGER_FACTOR
    budgets: tuple = BUDGETS
    tuning: str = ""
    aliases: tuple = ()
    checkpoints: int = 5
    burn_in: float = 0.25
    cap: int = CAP
    ordered: int = 1
    restarts: int = 2
    start_probability: float = 0.1
    exact: ExactRule = SEARCH_EXACT
    sources: ClassVar[tuple] = SOURCES

    def __post_init__(self):
        names = [method.name for method, _ in self.runs]
        if len(set(names)) != len(names):
            raise ValueError("Two runs share a name")
        budgets = dict(self.budgets)
        for bodies, _ in self.collection.systems:
            if bodies not in budgets:
                raise ValueError(f"No budget for {bodies} bodies")
        for method, factor in self.runs:
            if method.kind not in KINDS:
                raise ValueError(f"No runner for {method.kind!r}")
            if scored_first(method) >= factor * min(budgets.values()):
                raise ValueError(f"B leaves {method.name} no move")
        if 1 << (self.checkpoints - 1) > min(budgets.values()):
            raise ValueError("Every checkpoint needs at least one graph")

    @property
    def runs(self):
        """(method, factor of B) of every run, the longer ones last."""
        longer = tuple(
            replace(method, name=f"{method.name}, {self.factor} B")
            for method in self.longer
        )
        return tuple((method, 1) for method in self.methods) + tuple(
            (method, self.factor) for method in longer
        )

    def budget(self, bodies):
        return dict(self.budgets)[bodies]


def marks(limit, checkpoints):
    """limit / 2^(checkpoints-1), ..., limit / 2, limit."""
    return [limit >> k for k in reversed(range(checkpoints))]


class _AfterClimb:
    """MH chains that all start where one greedy climb from the empty
    graph ends; the climb's evaluations count against the budget, and the
    moves it scanned against the proposals, as for greedy search, so the
    chains get what it leaves of both."""

    def __init__(self, method, space, loss, rng, starts, setting):
        self.method = replace(method, kind="mh")
        self.space, self.loss, self.rng = space, loss, rng
        self.setting = setting
        self.minimum = None
        self.chains = None

    def advance(self):
        if self.chains is not None:
            return self.chains.advance()
        climb = greedy_search(
            self.space,
            self.loss,
            start=self.space.empty(),
            max_evaluations=self.setting.limit,
        )
        self.minimum = np.asarray(climb.best[0], dtype=bool)
        start = tuple(self.minimum.tolist())
        self.chains = RUNNERS["mh"](
            self.method,
            self.space,
            self.loss,
            self.rng,
            [start] * self.method.members,
            self.setting,
        )
        trace = climb.trace
        losses = {
            tuple(mask.tolist()): float(loss)
            for mask, loss in zip(trace.masks, trace.losses, strict=True)
        }
        return climb_moves(self.space, self.space.empty(), losses)

    def population(self):
        if self.chains is None:
            return np.zeros((0, self.space.size), dtype=bool)
        held = self.chains.population()
        return held if len(held) else self.minimum[None, :]

    def samples(self, burn_in):
        if not any(self.chains.started):
            return np.zeros((0, self.space.size), dtype=bool)
        return self.chains.samples(burn_in)


KINDS = {**RUNNERS, AFTER_CLIMB: _AfterClimb}


@dataclass
class Run:
    """One method on one dataset and landscape: every graph it evaluated
    in order with its loss and the local fits made up to it; at each mark
    its population, read at the end of the round in which it reached the
    mark (None for a mark the cap stopped it before); the frequency of each
    edge in its samples after the burn-in (samplers that kept a sample;
    None otherwise), its final population, and its effort. ``price_fits``
    are the local fits of the price of an edge on its scorer, made before
    its counter started: not counted in ``fits``, though a graph that
    needs one of those local scores later finds it computed."""

    masks: np.ndarray
    losses: np.ndarray
    fits: np.ndarray
    populations: list
    sample_edges: np.ndarray | None
    final: np.ndarray
    evaluations: int
    proposals: int
    seconds: float
    price_fits: int


def run_method(method, config, problem, limit, effects):
    """One method with a fresh scorer until it has evaluated ``limit``
    distinct graphs or made ``cap`` times as many proposals. ``problem``
    is (dataset, space, index, criterion, starting graphs)."""
    dataset, space, index, criterion, starting = problem
    seed = config.collection.seed
    scorer = fresh_scorer(dataset, criterion.options, seed, index)
    loss = criterion_loss(criterion, scorer, space)
    price_fits = scorer.fit_count
    tracker = Tracker(loss, lambda: scorer.fit_count)
    runner = KINDS[method.kind](
        method,
        space,
        tracker,
        stream(seed, FAMILY, index, SEARCH),
        starting,
        Setting(scorer, effects, config.start_probability, limit),
    )
    points = marks(limit, config.checkpoints)
    populations = [None] * len(points)
    proposals, begin = 0, time.perf_counter()
    while tracker.evaluations < limit and proposals < config.cap * limit:
        made = runner.advance()
        # A round may end in its first step when the budget ends there;
        # any other round without a proposal would never end.
        if made == 0 and tracker.evaluations < limit:
            raise RuntimeError(f"{method.name} made no proposal in a round")
        proposals += made
        for number, mark in enumerate(points):
            if populations[number] is None and tracker.evaluations >= mark:
                populations[number] = runner.population()
    seconds = time.perf_counter() - begin
    trace = tracker.trace()
    if trace.evaluations > limit:
        raise RuntimeError(
            f"{method.name} evaluated {trace.evaluations} graphs with a "
            f"limit of {limit}"
        )
    # Frequencies rather than the states: a long run holds tens of
    # megabytes of them.
    samples = (
        runner.samples(config.burn_in) if method.kind in SAMPLERS else None
    )
    return Run(
        masks=trace.masks,
        losses=trace.losses,
        fits=trace.fits,
        populations=populations,
        sample_edges=(
            samples.mean(axis=0)
            if samples is not None and len(samples)
            else None
        ),
        final=runner.population(),
        evaluations=trace.evaluations,
        proposals=proposals,
        seconds=seconds,
        price_fits=price_fits,
    )


def checked_run(method, config, problem, limit, effects, loss):
    """``run_method``, and the loss of its best graph once more from the
    scorer of the reference: fresh scorers on the same stream must agree,
    or a reference from one would not apply to another."""
    run = run_method(method, config, problem, limit, effects)
    chosen = int(np.argmin(run.losses))
    again = loss(tuple(run.masks[chosen].tolist()))
    if not tied(again, run.losses[chosen]):
        raise RuntimeError(
            f"{method.name} found J = {run.losses[chosen]!r} for a graph "
            f"the reference scorer gives {again!r}"
        )
    return run


# "exact" is ``experiment_lumped.selects_truth`` over every graph the run
# evaluated, "ties" the number of them at its lowest loss; "hamming" is
# the SHD of the first of those in the order of evaluation
# (``experiment_lumped.first_lowest``); "price_fits" is
# ``Run.price_fits``, which "fits" and "hit_fits" leave out.
SEARCH_MEASURES = (
    "evaluations",
    "capped",
    "proposals",
    "reached",
    "hit_evaluations",
    "hit_fits",
    "truth_reached",
    "gap",
    "exact",
    "ties",
    "hamming",
    "fits",
    "price_fits",
    "seconds",
)


def run_values(run, limit, reference, truth_loss, where):
    """Measures of a finished run against the reference and the truth;
    ``where`` is (space, true mask, checkpoints)."""
    space, truth, checkpoints = where
    hits = np.flatnonzero(reaches(run.losses, reference))
    lowest = lowest_graphs(run.masks, run.losses)
    best = np.minimum.accumulate(run.losses)
    scores = structure_scores(
        space, first_lowest(run.masks, run.losses), truth
    )
    measures = {
        "evaluations": run.evaluations,
        "capped": float(run.evaluations < limit),
        "proposals": run.proposals,
        "reached": float(len(hits) > 0),
        # Never reached: censored at the limit + 1.
        "hit_evaluations": hits[0] + 1 if len(hits) else limit + 1,
        "hit_fits": run.fits[hits[0]] if len(hits) else np.nan,
        "truth_reached": float(reaches(run.losses, truth_loss).any()),
        "gap": best[-1] - reference,
        "exact": float(selects_truth(lowest, truth)),
        "ties": len(lowest),
        "hamming": scores["hamming"],
        "fits": run.fits[-1],
        "price_fits": run.price_fits,
        "seconds": run.seconds,
    }
    # A run that stopped before a mark keeps its last best.
    diversity = [
        None if population is None else population_diversity(population)
        for population in run.populations
    ]
    values = {
        "measures": [float(measures[name]) for name in SEARCH_MEASURES],
        "gap_at": [
            best[min(mark, len(best)) - 1] - reference
            for mark in marks(limit, checkpoints)
        ],
        "distinct": [np.nan if d is None else d.distinct for d in diversity],
        "distance": [
            np.nan if d is None else d.mean_distance for d in diversity
        ],
        "final_edges": run.final.mean(axis=0),
    }
    if run.sample_edges is not None:
        values["sample_edges"] = run.sample_edges
    return values


def reference_is_exact(config, index):
    """Per landscape: is the reference of system ``index`` the exact
    minimum?"""
    return np.array(
        [
            config.exact.applies(
                config.collection, bodies_of(index), ALL, criterion.options
            )
            for criterion in config.landscapes
        ],
        dtype=bool,
    )


def _layout(config, index):
    """The arrays of one system. Per landscape and run: ``measures``
    (``SEARCH_MEASURES``), and at each mark of ``marks`` the lowest J found
    minus the reference (``gap_at``; past the end of a run, its last) and
    the diversity of the population (``distinct``, ``distance``; NaN at a
    mark the run did not reach); the frequency of each candidate edge in
    the samples and in the final population (``sample_edges``,
    ``final_edges``, the first ``candidates`` entries). The trace is exact
    at a mark, but the population is the one at the end of the round in
    which the run reached it, so it may have evaluated more graphs by then:
    up to a round of a few steps of each chain or one generation, and for
    greedy search and the chains after a climb up to a whole climb.

    Per landscape, ``reference_failed`` marks one without a reference,
    where every run is out, and ``reference_search_failed`` one whose
    reference search failed: a landscape with an exact minimum keeps it as
    its reference (``reference_search`` NaN), any other has none."""
    landscapes, runs = len(config.landscapes), len(config.runs)
    shape, marked = (landscapes, runs), (landscapes, runs, config.checkpoints)
    values = base_values(index, (config.condition,))
    values.update(
        nodes=-1,
        true_edges=-1,
        candidates=-1,
        budget=-1,
        skipped=np.zeros(landscapes, dtype=bool),
        failed=np.zeros(shape, dtype=bool),
        reference_failed=np.zeros(landscapes, dtype=bool),
        reference_search_failed=np.zeros(landscapes, dtype=bool),
        reference_exact=reference_is_exact(config, index),
        minimisers=np.full(landscapes, np.nan),
        reference=np.full(landscapes, np.nan),
        reference_search=np.full(landscapes, np.nan),
        truth_loss=np.full(landscapes, np.nan),
        measures=np.full(shape + (len(SEARCH_MEASURES),), np.nan),
        gap_at=np.full(marked, np.nan),
        distinct=np.full(marked, np.nan),
        distance=np.full(marked, np.nan),
        sample_edges=np.full(shape + (EDGE_ROOM,), np.nan),
        final_edges=np.full(shape + (EDGE_ROOM,), np.nan),
        truth_edges=np.full(EDGE_ROOM, np.nan),
    )
    return values


def _store(values, at, found):
    for name, value in found.items():
        value = np.asarray(value, dtype=float)
        if name.endswith("_edges"):
            values[name][at][: len(value)] = value
        else:
            values[name][at] = value


def _lose(values, failures, at, step, cause):
    """A landscape left without a reference by ``step``: every run of it
    is out."""
    task, number, criterion = at
    values["reference_failed"][number] = True
    values["failed"][number] = True
    failures.append(Failure(task, f"{criterion.name} | {step}", cause))


def _exact_reference(criterion, scorer, space, truth, fresh):
    """``exact_outcome`` of a landscape from its local table on mask
    "all", which goes through the landscape's own scorer when it is small
    enough, so that the reference search reads it there."""
    table = score_table(space, scorer, fresh)
    return exact_outcome(criterion, scorer, table, space, truth)


def search_task(config, index):
    """Every run on every landscape of one system. A step that serves part
    of the work fails that part alone, under its own name: the effect
    tests fail the methods that read them; the price of an edge, the exact
    minimum or J(truth) fail their landscape; the reference search fails
    alone where the exact minimum is the reference, else its landscape."""
    task = (index,)
    values = _layout(config, index)
    built, cause = attempt(
        condition_datasets, config.collection, index, (config.condition,)
    )
    if cause is None:
        system, datasets = built
        dataset = datasets[config.condition.name]
        space = mask_space(system, ALL)
        if space.size > EDGE_ROOM:
            cause = f"ValueError: {space.size} edges exceed {EDGE_ROOM}"
    if cause is not None:
        return failed_dataset(task, values, cause)
    truth = np.asarray(space.mask(system.adjacency), dtype=bool)
    limit = config.budget(bodies_of(index))
    values.update(
        nodes=system.node_count,
        true_edges=int(truth.sum()),
        candidates=space.size,
        budget=limit,
    )
    values["digest"][0] = dataset_digest(dataset)
    values["truth_edges"][: space.size] = truth
    failures, refusals = [], []
    effects, no_effects = None, None
    if any(method.effects for method, _ in config.runs):
        tests, no_effects = attempt(effect_tests, dataset)
        if no_effects is None:
            effects = tests.significant
        else:
            failures.append(Failure(task, "effect tests", no_effects))
    most = max(method.members for method, _ in config.runs)
    rng = stream(config.collection.seed, FAMILY, index, STARTS)
    starting = [space.empty()] + [
        random_dag(space, rng, config.start_probability)
        for _ in range(most - 1)
    ]
    seed = config.collection.seed
    for number, criterion in enumerate(config.landscapes):
        at = (task, number, criterion)
        scorer, refusal = scorer_for(dataset, criterion.options, seed, index)
        if refusal is not None:
            values["skipped"][number] = True
            refusals.append(Failure(task, criterion.name, refusal))
            continue
        # The price of an edge is fitted on the data, so it may fail.
        loss, cause = attempt(criterion_loss, criterion, scorer, space)
        if cause is not None:
            _lose(values, failures, at, "price of an edge", cause)
            continue
        exact = None
        if values["reference_exact"][number]:
            fresh = partial(
                fresh_scorer, dataset, criterion.options, seed, index
            )
            exact, cause = attempt(
                _exact_reference, criterion, scorer, space, truth, fresh
            )
            if cause is not None:
                _lose(values, failures, at, "exact minimum", cause)
                continue
        truth_loss, cause = attempt(loss, tuple(truth.tolist()))
        if cause is not None:
            _lose(values, failures, at, "J(truth)", cause)
            continue
        reference, cause = attempt(
            reference_search, config, index, space, ALL, system.layers, loss
        )
        if cause is not None:
            values["reference_search_failed"][number] = True
            if exact is None:
                _lose(values, failures, at, "reference search", cause)
                continue
            variant = f"{criterion.name} | reference search"
            failures.append(Failure(task, variant, cause))
        problem = (dataset, space, index, criterion, starting)
        runs = []
        for method, factor in config.runs:
            if method.effects and no_effects is not None:
                run, cause = None, "the effect tests of its dataset failed"
            else:
                run, cause = attempt(
                    checked_run,
                    method,
                    config,
                    problem,
                    factor * limit,
                    effects,
                    loss,
                )
            if cause is not None:
                variant = f"{criterion.name} | {method.name}"
                failures.append(Failure(task, variant, cause))
            runs.append(run)
        found = [float(run.losses.min()) for run in runs if run is not None]
        if reference is not None:
            found.append(reference.loss)
        if exact is None:
            lowest = min(found)
        else:
            against_minimum(
                index,
                f"{criterion.name} | every run",
                exact,
                min(found) if found else None,
            )
            lowest = exact["loss"]
            values["minimisers"][number] = exact["minimisers"]
        values["reference"][number] = lowest
        if reference is not None:
            values["reference_search"][number] = reference.loss
        values["truth_loss"][number] = truth_loss
        for column, (run, (_, factor)) in enumerate(
            zip(runs, config.runs, strict=True)
        ):
            if run is None:
                values["failed"][number, column] = True
                continue
            _store(
                values,
                (number, column),
                run_values(
                    run,
                    factor * limit,
                    lowest,
                    truth_loss,
                    (space, truth, config.checkpoints),
                ),
            )
    return TaskResult(task, values, failures, refusals)


def run_search_part(config, workers, say=None):
    tasks = heavy_first(config.collection.indices())
    results = run_tasks(partial(search_task, config), tasks, workers, say)
    results.sort(key=lambda result: result.task)
    return stack(results), {
        "failures": failure_records(results),
        "refusals": failure_records(results, "refusals"),
        "runs": [method.name for method, _ in config.runs],
        "factors": [factor for _, factor in config.runs],
        "samplers": [method.kind in SAMPLERS for method, _ in config.runs],
    }
