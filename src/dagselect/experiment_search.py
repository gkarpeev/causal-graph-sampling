"""Experiment 3: search methods at an equal number of evaluated graphs.

This module holds the methods, their settings and the run of one method
on one dataset, which the other families of datasets share. The task of
the experiment, every method on one dataset against the exact landscape
of the criterion, is in ``experiment_search_task``: it needs the exact
programmes, and the shared module keeps its imports.

Every method gets the same budget B of distinct graphs whose loss it
evaluates (``search.Tracker.evaluations``), on the same dataset and with
a fresh scorer of its own, so that its work counts from zero. The loss is
that of the criterion with its price (``experiment_criteria.fresh_score``).
The work is counted as local computations (``DagScorer.computation_count``:
fits and instability evaluations), which also charges a proposal that
reads the instability of the edges.

A method runs in short rounds: ``Method.round_steps`` steps of each
chain or of a population, one generation of a genetic algorithm, one
climb of greedy search. It stops when it has evaluated B graphs, or when
it has made ``cap`` times B proposals, which is how a method ends that
keeps returning to graphs it has seen. Every search call gets
``max_evaluations`` = B, which counts every graph the shared Tracker has
evaluated, so the method stops at B exactly: the step, generation or
climb that asks for one more graph is dropped. The chains of MH run one
after another within a call, so rounds keep their shares of the budget
nearly equal.

Measures read from the trace are exact at B: the trace lists the graphs
in the order of their first evaluation, so its first B entries are what
the method had seen when it reached the budget. That gives the best loss
after a given number of evaluations, the first hit of the exact minimum
and the final choice, the graph of the lowest loss among those B graphs.
When several distinct graphs tie that loss (``tied``), the loss cannot
choose between them: ``exact``, ``hamming`` and the precisions and
recalls describe the first of them in the order of evaluation, which
changes with the order of the trace, and ``exact_pick`` and
``hamming_pick`` a uniform pick among the ``chosen_ties`` of them
(``uniform_pick``), as the rule "lowest loss" of the samplers
(``experiment_sampling.rule_outcomes``) and the exact landscape
(``ExactLandscape.pick_success``) count a tie. The state of
a method (chains, population, local minima) is read at the end of the
round in which it reached a checkpoint: its diversity, and how long ago
the lowest loss it held last fell, in its own unit of time
(``UNITS``). The samplers keep the states of each chain, or member of a
population, after its burn-in.

The genetic algorithms are tuned on datasets of their own, drawn with
``TUNING_SEED``, which shares no random stream with ``SEED``. Every
setting of ``CROSSOVER_GRID`` and ``DIFFUSION_GRID`` runs on them next
to MH and greedy search, and ``tuned_methods`` picks the setting of each
algorithm for the datasets of the evaluation. MH is not tuned.
``longer_config`` runs the samplers of ``LONGER_METHODS`` once more on the
datasets of the evaluation with ``LONGER_FACTOR`` times the budget.

The first versions minimise "pooled + W λ=1". The criteria recommended
without W, the price of an edge doubled instead
(``experiment_criteria.PRICED``), are "pooled + γ=ln(m)/2" with the
targets known and "regime + γ=ln(m)/2" with them hidden. They run in
the settings of ``PRICED_SETTINGS`` (``priced_tuning_config``,
``priced_evaluation_config``): those two, where every node is intervened
on, and two where pi spreads over more graphs, one random target with
its place known under the pooled score, and the observational score on
the datasets of the setting with known targets. A method whose proposal
reads the instability of the edges cannot run on a criterion without W,
and its configuration is refused
(``experiment_proposals.refuse_without_stability``).
"""

import inspect
import time
from dataclasses import dataclass, field, replace
from functools import partial
from itertools import islice
from typing import ClassVar

import numpy as np

from .data import NOISE
from .effects import effect_tests
from .experiment import (
    COMMON_SOURCES,
    FAMILIES,
    SCORING,
    SEARCH,
    STARTS,
    Condition,
    dataset_digest,
    stream,
)
from .experiment_criteria import CRITERIA, PRICED, Criterion, fresh_score
from .experiment_metrics import (
    calibration,
    log_covered,
    mean_structure_scores,
    median_graph,
    structure_scores,
    tied,
    weighted_edges,
)
from .experiment_proposals import (
    INFORMED,
    make_proposal,
    refuse_without_stability,
)
from .graphs import random_dag
from .moves import neighbours
from .scoring import DagScorer
from .search import (
    Tracker,
    genetic_crossover_search,
    genetic_diffusion_search,
    greedy_search,
    mh_search,
    population_mh_search,
)
from .selection import population_diversity

SEED = 20261211
# Datasets for tuning the genetic algorithms; no stream is shared with SEED.
TUNING_SEED = 20261212
TUNING_DATASETS = 30
# Steps of each chain, or of a population, per round. A step of the
# locally balanced proposal scores whole neighbourhoods, so its chains
# advance one step per round.
ROUND_STEPS = 16
MEAN_PARENTS = 1.5


@dataclass(frozen=True)
class Method:
    """A search from ``RUNNERS`` with its settings: ``members`` chains,
    members or graphs kept; the ``proposal`` (``experiment_proposals``)
    and ``temperature`` of the MH methods; the ``crossover`` probability
    of population MH; ``inversions`` and ``candidates`` of the genetic
    algorithms; ``rates``, a factor on the move probabilities of the
    diffusion algorithm, and ``effects`` to give it the effect tests; the
    switches of the genetic algorithms (``search``); and ``round_steps``,
    the steps of each chain or of the population per round."""

    name: str
    kind: str
    members: int = 1
    proposal: str = "uniform"
    temperature: float = 1.0
    crossover: float = 0.0
    inversions: int = 1
    candidates: int = 20
    rates: float = 1.0
    effects: bool = False
    distinct: bool = True
    elitist: bool = True
    repair: bool = False
    round_steps: int = ROUND_STEPS


MH_UNIFORM = Method("MH uniform", "mh", members=4)
MH_LOCALLY_BALANCED = Method(
    "MH locally balanced",
    "mh",
    members=4,
    proposal="locally balanced",
    round_steps=1,
)
POPULATION_MH = Method(
    "population MH", "population mh", members=8, crossover=0.2
)
GREEDY = Method("greedy, restarts", "greedy")
GA_CROSSOVER = Method(
    "GA crossover", "genetic crossover", members=20, inversions=1
)
GA_DIFFUSION = Method(
    "GA diffusion", "genetic diffusion", members=5, effects=True
)
# The genetic algorithms as the source texts define them: copies of a
# graph may fill the population, and the diffusion algorithm keeps only
# new candidates.
TEXT_VARIANTS = (
    replace(GA_CROSSOVER, name="GA crossover, copies kept", distinct=False),
    replace(
        GA_DIFFUSION,
        name="GA diffusion, no elitism",
        distinct=False,
        elitist=False,
    ),
)
# The first version of the experiment.
METHODS = (
    MH_UNIFORM,
    POPULATION_MH,
    Method("MH T=0.3", "mh", members=4, temperature=0.3),
    Method("MH T=0.1", "mh", members=4, temperature=0.1),
    GA_CROSSOVER,
    GA_DIFFUSION,
    GREEDY,
) + TEXT_VARIANTS
MH_INFORMED = Method(
    "MH lab 3 informed",
    "mh",
    members=4,
    proposal="lab 3 informed, reversal 1",
)
# The second version adds proposals and the repair of cyclic children;
# ``evaluation_config`` appends the tuned genetic algorithms. The other
# families pick their methods from this list by these names.
SECOND_METHODS = (
    MH_UNIFORM,
    MH_LOCALLY_BALANCED,
    MH_INFORMED,
    POPULATION_MH,
    Method("MH T=0.3", "mh", members=4, temperature=0.3),
    Method("MH T=0.1", "mh", members=4, temperature=0.1),
    GA_CROSSOVER,
    replace(GA_CROSSOVER, name="GA crossover, repair", repair=True),
    GA_DIFFUSION,
    replace(GA_DIFFUSION, name="GA diffusion, repair", repair=True),
    GREEDY,
) + TEXT_VARIANTS
# Experiment 2 has a sampler "MH lab 3 informed" whose proposal weighs a
# reversal as laboratory 3 does; in the parts of experiment 3 the name of
# the informed method states its own proposal.
EVALUATION_METHODS = tuple(
    replace(method, name="MH lab 3 informed, reversal 1")
    if method is MH_INFORMED
    else method
    for method in SECOND_METHODS
)
# A cap of 10 B proposals stopped MH before B on nearly every dataset with
# known targets; at 50 B it stops the methods that keep returning to the
# graphs they have seen.
SECOND_CAP = 50
# The samplers once more with this many times the budget, on the datasets
# of the evaluation: does more search close the gap to the truth?
LONGER_METHODS = (MH_UNIFORM, MH_LOCALLY_BALANCED, POPULATION_MH)
LONGER_FACTOR = 4
# The second version without the methods whose proposal reads the
# instability of the edges, which a criterion of ``PRICED`` does not
# compute.
PRICED_METHODS = tuple(
    method for method in SECOND_METHODS if method.proposal not in INFORMED
)


def _repair(repair):
    return ", repair" if repair else ""


# The grids of the tuning: population size P, inversions Q and repair of
# the crossover algorithm; graphs kept K, candidates N, the move
# probabilities at the text's level and at a quarter of it, and repair of
# the diffusion algorithm, always elitist.
CROSSOVER_GRID = tuple(
    replace(
        GA_CROSSOVER,
        name=f"GA crossover P={size} Q={inversions}{_repair(repair)}",
        members=size,
        inversions=inversions,
        repair=repair,
    )
    for size in (20, 50, 100)
    for inversions in (1, 2, 4)
    for repair in (False, True)
)
DIFFUSION_GRID = tuple(
    replace(
        GA_DIFFUSION,
        name=f"GA diffusion K={kept} N={made} moves×{rates:g}"
        f"{_repair(repair)}",
        members=kept,
        candidates=made,
        rates=rates,
        repair=repair,
    )
    for kept in (5, 20)
    for made in (20, 100)
    for rates in (1.0, 0.25)
    for repair in (False, True)
)
TUNING_METHODS = (MH_UNIFORM, GREEDY) + CROSSOVER_GRID + DIFFUSION_GRID
TUNED = {
    "genetic crossover": "GA crossover, tuned",
    "genetic diffusion": "GA diffusion, tuned",
}
# Methods whose states are samples of pi_T.
SAMPLING_KINDS = ("mh", "population mh")
# The unit in which each kind of method counts its time.
UNITS = {
    "mh": "steps of each chain",
    "population mh": "steps of the population",
    "genetic crossover": "generations",
    "genetic diffusion": "generations",
    "greedy": "climbs",
}
DIFFUSION_MOVES = ("inheritance", "prior", "testing", "complexity")


def diffusion_rates(scale):
    """The move probabilities of ``genetic_diffusion_search`` at its
    defaults, which are those of the text, times ``scale``."""
    defaults = inspect.signature(genetic_diffusion_search).parameters
    return {name: scale * defaults[name].default for name in DIFFUSION_MOVES}


def _criterion(name):
    return {criterion.name: criterion for criterion in CRITERIA}[name]


def search_condition(nodes, hidden=False):
    """Every node intervened on by noise, at the base sizes, with the edge
    probability that gives ``MEAN_PARENTS`` parents per node on average:
    p (n - 1) / 2 = 1.5."""
    return Condition(
        name=f"{nodes} nodes" + (", hidden targets" if hidden else ""),
        factor="nodes",
        nodes=nodes,
        edge_probability=2 * MEAN_PARENTS / (nodes - 1),
        kind=NOISE,
        hidden=hidden,
    )


@dataclass(frozen=True)
class SearchConfig:
    """Experiment 3 on one size of graph and one target. ``budget`` is B,
    at which every search stops; the best loss is read after B / 2^k
    evaluations, k < ``checkpoints``; the chains and populations of the
    sampling methods drop the first ``burn_in`` of their steps; ``cap``
    bounds the proposals by cap * B. The cap is checked between rounds,
    so a method may pass it by the proposals of its last round."""

    seed: int = SEED
    family: str = "random"
    datasets: int = 100
    condition: Condition = field(default_factory=lambda: search_condition(5))
    criterion: Criterion = field(
        default_factory=lambda: _criterion("pooled + W λ=1")
    )
    methods: tuple = METHODS
    budget: int = 1024
    checkpoints: int = 7
    burn_in: float = 0.25
    start_probability: float = 0.5
    cap: int = SECOND_CAP
    # The parts are computed by ``experiment_search_task``: its imports.
    sources: ClassVar[tuple] = COMMON_SOURCES + (
        "dagselect/effects.py",
        "dagselect/exact.py",
        "dagselect/exact_posterior.py",
        "dagselect/experiment_criteria.py",
        "dagselect/experiment_exact.py",
        "dagselect/experiment_proposals.py",
        "dagselect/experiment_search.py",
        "dagselect/experiment_search_task.py",
        "dagselect/moves.py",
        "dagselect/scoring.py",
        "dagselect/search.py",
        "dagselect/selection.py",
        "dagselect/stability.py",
    )

    def __post_init__(self):
        refuse_without_stability(
            self.criterion,
            [(method.name, method.proposal) for method in self.methods],
        )

    @property
    def stored_rows(self):
        """One row of a stored part per task, a dataset."""
        return self.datasets

    @property
    def marks(self):
        """Evaluation counts at which the search is read, ending with B."""
        return tuple(
            self.budget >> shift
            for shift in range(self.checkpoints - 1, -1, -1)
        )


def search_config(nodes, budget, hidden=False, **settings):
    """``SearchConfig`` for graphs on ``nodes`` nodes, in the search
    condition of that size unless ``settings`` give another."""
    settings = {"condition": search_condition(nodes, hidden), **settings}
    return SearchConfig(budget=budget, **settings)


def tuning_config(nodes, budget, hidden=False, **settings):
    """The grids of the genetic algorithms on the tuning datasets."""
    settings = {
        "seed": TUNING_SEED,
        "datasets": TUNING_DATASETS,
        "methods": TUNING_METHODS,
        **settings,
    }
    return search_config(nodes, budget, hidden, **settings)


def tuning_choices(arrays, config):
    """For each genetic algorithm in ``TUNED``, the column of the setting
    a tuning part chose, over the datasets whose exact reference exists:
    the highest hit rate, ties broken by the lower median number of
    evaluations to the first hit of the reference (B + 1 on a dataset
    where it was not reached), then by the order of the grid. A dataset
    where a setting failed counts as a miss; a setting that failed on
    every one of them is no candidate; a kind none of whose settings ran
    on any of them has no choice."""
    valid = np.isfinite(arrays["reference"])
    found = arrays["measures"][valid, :, MEASURES.index("hit_evaluations")]
    failed = arrays["failed"][valid]
    chosen = {}
    for kind in TUNED:
        columns = [
            number
            for number, method in enumerate(config.methods)
            if method.kind == kind
        ]
        if not columns:
            raise ValueError(f"The tuning part has no setting of {kind}")
        if failed[:, columns].all():
            raise ValueError(
                f"No setting of {kind} ran on any of the {int(valid.sum())} "
                "datasets with an exact reference in the tuning part"
            )
        keys = []
        for number in columns:
            # Counted as a miss everywhere, a setting that never ran would
            # tie the settings that ran and missed everywhere, and could
            # win by its place in the grid.
            if failed[:, number].all():
                continue
            evaluations = np.where(
                failed[:, number], config.budget + 1, found[:, number]
            )
            hit = float(np.mean(evaluations <= config.budget))
            keys.append((-hit, float(np.median(evaluations)), number))
        chosen[kind] = min(keys)[2]
    return chosen


def tuned_methods(arrays, config):
    """The settings ``tuning_choices`` picks, under the names in
    ``TUNED``."""
    return tuple(
        replace(config.methods[number], name=TUNED[kind])
        for kind, number in tuning_choices(arrays, config).items()
    )


def evaluation_config(nodes, budget, hidden, tuning, **settings):
    """The second version on the evaluation datasets, with the genetic
    algorithms tuned on ``tuning``, (arrays, config) of the tuning part
    of the same size and target."""
    settings = {
        "methods": EVALUATION_METHODS + tuned_methods(*tuning),
        **settings,
    }
    return search_config(nodes, budget, hidden, **settings)


@dataclass(frozen=True)
class PricedSetting:
    """A setting of the search on a criterion with the doubled price of
    an edge: the search condition of a size with ``targets`` random
    targets in place of every node when given, the targets ``hidden`` or
    known, and the name of the ``criterion`` minimised."""

    name: str
    criterion: str
    hidden: bool = False
    targets: int | None = None

    def condition(self, nodes):
        condition = search_condition(nodes, self.hidden)
        if self.targets is None:
            return condition
        plural = "" if self.targets == 1 else "s"
        return replace(
            condition,
            name=f"{condition.name}, {self.targets} random target{plural}",
            targets=self.targets,
        )


# With every node intervened on, pi of the priced criteria is concentrated
# on few graphs, and the mass a method covers says little more than
# whether it reached the minimum. One random target and the observational
# score, which reads regime 0 alone and ties the graphs of a Markov
# equivalence class, spread it.
PRICED_SETTINGS = (
    PricedSetting("known", PRICED[False]),
    PricedSetting("hidden", PRICED[True], hidden=True),
    PricedSetting("single", PRICED[False], targets=1),
    PricedSetting("observational", "observational + γ=ln(m)/2"),
)


def priced_setting(name):
    """The setting of ``PRICED_SETTINGS`` named ``name``."""
    found = {setting.name: setting for setting in PRICED_SETTINGS}
    if name not in found:
        raise ValueError(
            f"No priced setting {name!r}; the settings are {sorted(found)}"
        )
    return found[name]


def _priced(nodes, setting):
    chosen = priced_setting(setting)
    return chosen.hidden, {
        "condition": chosen.condition(nodes),
        "criterion": _criterion(chosen.criterion),
    }


def priced_tuning_config(nodes, budget, setting, **settings):
    """``tuning_config`` in the setting of ``PRICED_SETTINGS`` named
    ``setting``."""
    hidden, chosen = _priced(nodes, setting)
    return tuning_config(nodes, budget, hidden, **chosen, **settings)


def priced_evaluation_config(nodes, budget, setting, tuning, **settings):
    """``evaluation_config`` in the setting named ``setting``, with the
    methods of ``PRICED_METHODS`` and the genetic algorithms tuned on
    ``tuning``, the (arrays, config) of ``priced_tuning_config`` in the
    same setting."""
    hidden, chosen = _priced(nodes, setting)
    return evaluation_config(
        nodes,
        budget,
        hidden,
        tuning,
        methods=PRICED_METHODS + tuned_methods(*tuning),
        **chosen,
        **settings,
    )


def longer_config(nodes, budget, hidden, **settings):
    """``LONGER_METHODS`` with ``LONGER_FACTOR`` times the budget on the
    datasets of ``evaluation_config``. Two more checkpoints keep the first
    ones, so B itself is a checkpoint: the methods are run with the same
    streams, and up to B evaluations the longer run repeats the shorter."""
    doublings = LONGER_FACTOR.bit_length() - 1
    if 1 << doublings != LONGER_FACTOR:
        raise ValueError("The longer budget must be B times a power of 2")
    checkpoints = settings.pop("checkpoints", SearchConfig.checkpoints)
    settings = {
        "methods": LONGER_METHODS,
        "checkpoints": checkpoints + doublings,
        **settings,
    }
    return search_config(nodes, LONGER_FACTOR * budget, hidden, **settings)


@dataclass(frozen=True, eq=False)
class Setting:
    """What a runner needs besides its method: the scorer (for proposals
    that read the instability), the significant effect tests, the edge
    probability of a random start, and ``limit``, the ``max_evaluations``
    of every search call (None for none)."""

    scorer: DagScorer
    effects: np.ndarray
    start_probability: float
    limit: int | None


class Stagnation:
    """Time since the lowest loss held by a method last fell: the lowest
    loss over its chains, members or local minima after each unit of
    time, against the lowest held so far, from ``start`` (the starting
    graphs) or from the first unit when there is no start. A loss tied
    with the lowest one (``tied``) is no improvement."""

    def __init__(self, start=None):
        self.best = None if start is None else float(start)
        self.units = 0
        self.improved = 0

    def add(self, losses):
        """The lowest loss held after each of the next units of time."""
        for loss in losses:
            self.units += 1
            if self.best is None or (
                loss < self.best and not tied(loss, self.best)
            ):
                self.best = float(loss)
                self.improved = self.units

    @property
    def since(self):
        return self.units - self.improved


def _held(paths):
    """Lowest loss over chains after each step (step 0 first); a chain
    that stopped early holds its last state."""
    longest = max(len(path) for path in paths)
    padded = [
        np.concatenate([path, np.full(longest - len(path), path[-1])])
        for path in paths
    ]
    return np.min(padded, axis=0)


# A runner is built from (method, space, loss, rng, starts, setting);
# ``starts`` is an iterable of graphs, of which a chain, population or
# genetic algorithm takes the first it needs and greedy search one per
# climb. ``advance()`` runs one round and returns the proposals it made,
# ``population()`` is the current chains, members or local minima, and
# ``stagnation`` follows the lowest loss they held. A runner scores
# nothing outside its search calls, so every graph it evaluates counts
# against ``max_evaluations``.


class _Chains:
    def __init__(self, method, space, loss, rng, starts, setting):
        self.method, self.space, self.loss, self.rng = method, space, loss, rng
        self.limit = setting.limit
        self.proposal = make_proposal(
            method.proposal, space, setting.scorer, loss, method.temperature
        )
        self.current = list(islice(starts, method.members))
        # A chain starts in the round in which its turn comes before the
        # budget ends; before that it has no state.
        self.started = [False] * len(self.current)
        self.paths = [[] for _ in self.current]
        self.stagnation = None

    def _follow(self, held):
        """Stagnation from the losses held after step 0, 1, ... of a
        round; step 0 of the first round is the start."""
        if self.stagnation is None:
            self.stagnation = Stagnation(held[0])
        self.stagnation.add(held[1:])

    def advance(self):
        result = mh_search(
            self.space,
            self.loss,
            self.proposal,
            self.current,
            self.method.round_steps,
            self.rng,
            temperature=self.method.temperature,
            max_evaluations=self.limit,
        )
        steps = 0
        for number, chain in enumerate(result.chains):
            self.current[number] = tuple(chain.states[-1].tolist())
            self.started[number] = True
            self.paths[number].append(chain.states[1:])
            steps += len(chain.states) - 1
        self._follow(_held([chain.losses for chain in result.chains]))
        return steps

    def population(self):
        return np.array(
            [state for state, on in zip(self.current, self.started) if on],
            dtype=bool,
        )

    def chain_samples(self, burn_in):
        """States after the burn-in of each chain, or of each member of a
        population; None for a chain whose turn never came."""
        kept = []
        for pieces in self.paths:
            if not pieces:
                kept.append(None)
                continue
            states = np.concatenate(pieces)
            kept.append(states[int(len(states) * burn_in) :])
        return kept

    def samples(self, burn_in):
        """States after the burn-in of each chain, chains one after the
        other."""
        kept = self.chain_samples(burn_in)
        return np.concatenate([part for part in kept if part is not None])


class _Population(_Chains):
    def advance(self):
        result = population_mh_search(
            self.space,
            self.loss,
            self.proposal,
            self.current,
            self.method.round_steps,
            self.rng,
            crossover_probability=self.method.crossover,
            temperature=self.method.temperature,
            max_evaluations=self.limit,
        )
        history = result.history
        self.current = [tuple(row) for row in history.states[-1].tolist()]
        self.started = [True] * len(self.current)
        # One step moves one member; every member gives a state per step.
        for number in range(len(self.current)):
            self.paths[number].append(history.states[1:, number])
        self._follow(history.losses.min(axis=1))
        return len(history.states) - 1


class _Crossover:
    def __init__(self, method, space, loss, rng, starts, setting):
        self.method, self.space, self.loss, self.rng = method, space, loss, rng
        self.limit = setting.limit
        self.current = list(islice(starts, method.members))
        self.stagnation = None
        # Children of the completed generations, and the cyclic ones among
        # them (dropped, or repaired with ``repair``).
        self.children = self.cyclic = 0

    def _generation(self):
        return genetic_crossover_search(
            self.space,
            self.loss,
            self.method.members,
            self.method.inversions,
            1,
            self.rng,
            starts=self.current,
            distinct=self.method.distinct,
            repair=self.method.repair,
            max_evaluations=self.limit,
        )

    def advance(self):
        result = self._generation()
        self.current = [tuple(row) for row in result.population.tolist()]
        held = [losses.min() for losses in result.history.losses]
        if self.stagnation is None:
            self.stagnation = Stagnation(held[0])
        self.stagnation.add(held[1:])
        made = result.history.generations * self._children()
        self.children += made
        self.cyclic += result.cyclic_candidates
        return made

    def _children(self):
        return 2 * (self.method.members // 2)

    def population(self):
        return np.array(self.current, dtype=bool)


class _Diffusion(_Crossover):
    def __init__(self, method, space, loss, rng, starts, setting):
        super().__init__(method, space, loss, rng, starts, setting)
        self.effects = setting.effects if method.effects else None

    def _generation(self):
        return genetic_diffusion_search(
            self.space,
            self.loss,
            self.method.members,
            self.method.candidates,
            1,
            self.rng,
            effects=self.effects,
            starts=self.current,
            distinct=self.method.distinct,
            elitist=self.method.elitist,
            repair=self.method.repair,
            max_evaluations=self.limit,
            **diffusion_rates(self.method.rates),
        )

    def _children(self):
        return self.method.candidates


def climb_moves(space, start, losses):
    """The candidate moves a climb of ``search.greedy_search`` from
    ``start`` considered, replayed from ``losses``, a mapping from every
    graph the search has evaluated (a tuple of booleans) to its loss. The
    climb scans every neighbour of the graph it stands on and moves to the
    first one of the lowest loss while that is strictly lower. A neighbour
    without a loss is the one at which the budget stopped the climb: it
    was asked for, so it counts."""
    current, moves = tuple(bool(edge) for edge in start), 0
    while current in losses:
        lowest, best = losses[current], None
        for move in neighbours(space, current):
            moves += 1
            loss = losses.get(move.graph)
            if loss is None:
                return moves
            if loss < lowest:
                lowest, best = loss, move.graph
        if best is None:
            return moves
        current = best
    return moves


class _Greedy:
    """One hill climb per round, from the next of the starts: the empty
    graph, then random DAGs; past the starts given, from random DAGs of
    its own stream. A climb the budget stopped ends on a graph that need
    not be a local minimum, so the population is the local minima of the
    climbs that finished, or the lowest graph evaluated when none did;
    ``finished`` counts those climbs."""

    def __init__(self, method, space, loss, rng, starts, setting):
        self.space, self.loss, self.rng = space, loss, rng
        self.limit = setting.limit
        self.start_probability = setting.start_probability
        self.starts = iter(starts)
        self.minima = []
        self.lowest = None
        self.losses = {}
        self.stagnation = Stagnation()

    @property
    def finished(self):
        return len(self.minima)

    def advance(self):
        start = next(self.starts, None)
        if start is None:
            start = random_dag(self.space, self.rng, self.start_probability)
        result = greedy_search(
            self.space, self.loss, start=start, max_evaluations=self.limit
        )
        trace = result.trace
        known = len(self.losses)
        for mask, loss in zip(trace.masks[known:], trace.losses[known:]):
            self.losses[tuple(mask.tolist())] = float(loss)
        if not result.budget_exhausted:
            self.minima.append(tuple(result.population[0].tolist()))
        self.lowest = trace.masks[int(np.argmin(trace.losses))].copy()
        self.stagnation.add([min(self.loss(m) for m in self.population())])
        return climb_moves(self.space, start, self.losses)

    def population(self):
        if not self.minima:
            return self.lowest[None, :]
        return np.array(self.minima, dtype=bool)


RUNNERS = {
    "mh": _Chains,
    "population mh": _Population,
    "genetic crossover": _Crossover,
    "genetic diffusion": _Diffusion,
    "greedy": _Greedy,
}


def starts(config, space, index):
    """The empty graph, then random DAGs without end, the same for every
    method: each takes the first ones it needs, greedy search one per
    climb."""
    yield space.empty()
    rng = stream(config.seed, config.family, index, STARTS)
    while True:
        yield random_dag(space, rng, config.start_probability)


@dataclass
class Search:
    """One method on one dataset: the first B entries of its trace with
    the local computations made up to each; at the checkpoints (None
    where it stopped earlier) the population, the units of time since
    the lowest loss it held last fell and the units elapsed, all read at
    the end of the round in which the method reached the checkpoint; the
    sampled states, of all chains together and of each chain apart (None
    for a chain whose turn never came), and the final population; at the
    end the evaluations, proposals, work and seconds, for a genetic
    algorithm the share of cyclic children in its completed generations,
    and for greedy search the number of climbs that finished."""

    masks: np.ndarray
    losses: np.ndarray
    computations: np.ndarray
    populations: list
    stagnation: list
    elapsed: list
    samples: np.ndarray | None
    chains: list | None
    final: np.ndarray
    evaluations: int
    proposals: int
    work: dict
    seconds: float
    cyclic_share: float
    climbs: int | None = None


def significant_effects(dataset):
    """The effect tests that a method with ``Method.effects`` reads: the
    significant ones on ``dataset``."""
    return effect_tests(dataset).significant


def run_search(method, config, dataset, index, effects):
    """One method on one dataset with a fresh scorer, until the budget or
    the cap; returns the ``Search`` and the digest of the data it saw.
    ``effects`` are the significant effect tests of the dataset."""
    scoring = partial(stream, config.seed, config.family, index, SCORING)
    score = fresh_score(config.criterion, dataset, scoring)
    scorer = score.scorer
    tracker = Tracker(score.loss, lambda: scorer.computation_count)
    limit = config.budget
    runner = RUNNERS[method.kind](
        method,
        dataset.space,
        tracker,
        stream(config.seed, config.family, index, SEARCH),
        starts(config, dataset.space, index),
        Setting(scorer, effects, config.start_probability, limit),
    )
    marks = config.marks
    populations = [None] * len(marks)
    stagnation = [None] * len(marks)
    elapsed = [None] * len(marks)
    proposals, begin = 0, time.perf_counter()
    while (
        tracker.evaluations < config.budget
        and proposals < config.cap * config.budget
    ):
        made = runner.advance()
        # A round may end in its first step or generation when the budget
        # ends there; any other round without a proposal would never end.
        if made == 0 and tracker.evaluations < config.budget:
            raise RuntimeError(f"{method.name} made no proposal in a round")
        proposals += made
        for number, mark in enumerate(marks):
            if populations[number] is None and tracker.evaluations >= mark:
                populations[number] = runner.population()
                stagnation[number] = runner.stagnation.since
                elapsed[number] = runner.stagnation.units
    seconds = time.perf_counter() - begin
    trace = tracker.trace()
    if trace.evaluations > config.budget:
        raise RuntimeError(
            f"{method.name} evaluated {trace.evaluations} graphs with a "
            f"limit of {config.budget}"
        )
    kept = slice(0, config.budget)
    sampled = method.kind in SAMPLING_KINDS
    genetic = isinstance(runner, _Crossover) and runner.children > 0
    return Search(
        masks=trace.masks[kept],
        losses=trace.losses[kept],
        computations=trace.fits[kept],
        populations=populations,
        stagnation=stagnation,
        elapsed=elapsed,
        samples=runner.samples(config.burn_in) if sampled else None,
        chains=runner.chain_samples(config.burn_in) if sampled else None,
        final=runner.population(),
        evaluations=trace.evaluations,
        proposals=proposals,
        work={
            "computations": scorer.computation_count,
            "fits": scorer.fit_count,
            "instability_fits": scorer.stability_count,
        },
        seconds=seconds,
        cyclic_share=runner.cyclic / runner.children if genetic else np.nan,
        climbs=runner.finished if isinstance(runner, _Greedy) else None,
    ), dataset_digest(scorer.dataset)


MEASURES = (
    "evaluations",
    "capped",
    "proposals",
    "best_loss",
    "chosen_loss",
    "hit_evaluations",
    "hit_computations",
    "computations",
    "fits",
    "instability_fits",
    "seconds",
    "cyclic_share",
    "exact",
    "hamming",
    "skeleton_precision",
    "skeleton_recall",
    "orientation_precision",
    "orientation_recall",
    "covered",
    "weights_max_error",
    "weights_mean_error",
    "frequencies_max_error",
    "frequencies_mean_error",
    "final_max_error",
    "final_mean_error",
    "weights_brier",
    "frequencies_brier",
    "final_brier",
    "weights_median_exact",
    "chain_gap",
    "finished_climbs",
    "log_covered",
    "chosen_ties",
    "exact_pick",
    "hamming_pick",
)
# The three estimates of the edge probabilities of pi that a method gives:
# its evaluated graphs weighted by exp(-J), the frequencies of the states
# its chains or members kept after the burn-in (samplers only), and its
# final population.
ESTIMATES = ("weights", "frequencies", "final")


def reaches(losses, reference):
    """True where a loss is below the reference or ties it."""
    losses = np.asarray(losses, dtype=float)
    return (losses < reference) | tied(losses, reference)


def uniform_pick(space, masks, losses, truth):
    """The final choice as a uniform pick among the k distinct graphs of
    ``masks`` whose loss ties the lowest of ``losses`` (``tied``): k
    (``chosen_ties``), the chance that the pick is the truth, 1 / k when
    the truth is one of them and 0 otherwise (``exact_pick``), and the
    mean structural Hamming distance of the k graphs to the truth
    (``hamming_pick``). Both are the means of ``exact`` and ``hamming``
    over the k graphs, so with k = 1 they are those of the final
    choice."""
    losses = np.asarray(losses, dtype=float)
    lowest = np.asarray(masks, dtype=bool)[tied(losses, losses.min())]
    # A graph listed twice would weigh twice in the pick.
    lowest = np.unique(lowest, axis=0)
    scores = mean_structure_scores(space, lowest, truth)
    return {
        "chosen_ties": float(len(lowest)),
        "exact_pick": scores["exact"],
        "hamming_pick": scores["hamming"],
    }


def chain_slots(config):
    """Rows kept for the chains of one method: the most chains or members
    of a sampler among the methods."""
    return max(
        (m.members for m in config.methods if m.kind in SAMPLING_KINDS),
        default=0,
    )


def chain_edges(chains, slots, size):
    """Edge frequencies of each chain, or member of a population, over
    the states it kept after the burn-in, in ``slots`` rows of ``size``;
    NaN for a chain that kept none, which has no frequency rather than a
    frequency of 0, and in the rows beyond the method's chains."""
    if len(chains) > slots:
        raise ValueError(f"{len(chains)} chains do not fit {slots} rows")
    found = np.full((slots, size), np.nan)
    for number, states in enumerate(chains):
        if states is not None and len(states):
            found[number] = states.mean(axis=0)
    return found


def chain_gap(edges):
    """The largest difference of an edge frequency between two chains
    that kept states, from ``chain_edges``; NaN with fewer than two."""
    kept = edges[~np.isnan(edges).any(axis=1)]
    if len(kept) < 2:
        return np.nan
    return float(np.max(kept.max(axis=0) - kept.min(axis=0)))


def _against_pi(estimate, exact, truth):
    """Largest and mean absolute difference from the edge probabilities
    of pi, and the Brier score against the generating graph."""
    if estimate is None:
        return np.nan, np.nan, np.nan
    gap = np.abs(estimate - exact)
    brier = calibration(estimate, truth).brier
    return float(gap.max()), float(gap.mean()), brier


def method_values(search, config, landscape, where):
    """Measures of one finished search against the exact landscape of the
    criterion on its dataset, ``experiment_exact.ExactLandscape``: its
    least loss, ln Z_rel, pi of every edge and the generating graph.
    ``where`` names the dataset in an error."""
    space = FAMILIES[config.family].space(config.condition)
    # pi lives on the DAGs: a cyclic graph in the trace would be weighted
    # as if it had mass.
    if not np.all(space.is_acyclic(search.masks)):
        raise ValueError(f"{where}: a method evaluated a cyclic graph")
    truth, exact = landscape.truth, landscape.edge_probabilities
    best_so_far = np.minimum.accumulate(search.losses)
    hits = np.flatnonzero(reaches(search.losses, landscape.minimum))
    # The first of the graphs of the lowest loss in the order of the trace;
    # ``uniform_pick`` does not depend on that order.
    chosen = int(np.argmin(search.losses))
    # The first k entries of the trace are the graphs evaluated by the
    # time the method had evaluated k; one that stopped earlier keeps all.
    # The logarithm is kept beside the mass, which underflows to 0 on
    # graphs far above the minimum and would tie them in a paired test.
    log_mass = [
        log_covered(
            search.losses[:mark],
            landscape.minimum,
            landscape.log_relative,
            where,
        )
        for mark in config.marks
    ]
    mass = np.exp(log_mass)
    estimates = {
        "weights": weighted_edges(search.masks, search.losses),
        "frequencies": None
        if search.samples is None
        else search.samples.mean(axis=0),
        "final": search.final.mean(axis=0),
    }
    measures = {
        "evaluations": min(search.evaluations, config.budget),
        "capped": float(search.evaluations < config.budget),
        "proposals": search.proposals,
        "best_loss": float(best_so_far[-1]),
        "chosen_loss": float(search.losses[chosen]),
        # Never reached within the budget: censored at B + 1.
        "hit_evaluations": hits[0] + 1 if len(hits) else config.budget + 1,
        "hit_computations": (
            search.computations[hits[0]] if len(hits) else np.nan
        ),
        **search.work,
        "seconds": search.seconds,
        "cyclic_share": search.cyclic_share,
        **structure_scores(space, search.masks[chosen], truth),
        **uniform_pick(space, search.masks, search.losses, truth),
        "covered": mass[-1],
        "log_covered": log_mass[-1],
        "weights_median_exact": float(
            np.array_equal(median_graph(estimates["weights"]), truth)
        ),
    }
    for name, estimate in estimates.items():
        largest, mean, brier = _against_pi(estimate, exact, truth)
        measures[f"{name}_max_error"] = largest
        measures[f"{name}_mean_error"] = mean
        measures[f"{name}_brier"] = brier
    chains = None
    if search.chains is not None:
        chains = chain_edges(search.chains, chain_slots(config), space.size)
    measures["chain_gap"] = np.nan if chains is None else chain_gap(chains)
    measures["finished_climbs"] = (
        np.nan if search.climbs is None else search.climbs
    )
    # A method that stopped before a checkpoint keeps its last best.
    best = [
        best_so_far[min(mark, len(best_so_far)) - 1] for mark in config.marks
    ]
    diversity = [
        population_diversity(population) if population is not None else None
        for population in search.populations
    ]
    values = {
        "measures": [float(measures[name]) for name in MEASURES],
        "best": best,
        "covered": mass,
        "log_covered": log_mass,
        "distinct": [np.nan if d is None else d.distinct for d in diversity],
        "distance": [
            np.nan if d is None else d.mean_distance for d in diversity
        ],
        "stagnation": [
            np.nan if units is None else units for units in search.stagnation
        ],
        "elapsed": [
            np.nan if units is None else units for units in search.elapsed
        ],
        "final_edges": estimates["final"],
        "weighted_edges": estimates["weights"],
    }
    if estimates["frequencies"] is not None:
        values["sample_edges"] = estimates["frequencies"]
    if chains is not None:
        values["chain_edges"] = chains
    return values
