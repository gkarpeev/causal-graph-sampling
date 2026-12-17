"""Experiment 2: samplers measured against the exact distribution.

On five nodes the target pi(G) ~ exp(-J(G)) of a criterion is known over
all 29 281 DAGs, so a sampler can be measured against it: how far its
state frequencies are from pi, whether it visited the exact minimiser,
which graph each selection rule picks from its samples, and what that
cost. J is the loss of the criterion with its price
(``experiment_criteria.priced``). The datasets are those of experiment 1
in the condition of the part (same seed and family), and the scorer of
every sampler draws the resampling weights of the exact table, so both
describe one target; every graph a sampler evaluated is checked against
the table.

Next to the frequencies, every checkpoint measures the estimate of pi
from the distinct DAGs V the sampler has evaluated by then, each weighted
by exp(-J) (``experiment_metrics.weighted_edges``): pi renormalised on V,
whose total variation to pi is 1 - pi(V), the mass of pi on the DAGs it
has not evaluated.

The first targets have the term W. ``priced_sampling_config`` takes the
criteria recommended without it (``experiment_criteria.PRICED``), the
pooled score in the base condition and the regime score with the targets
hidden, without the samplers whose proposal reads the instability of the
edges, which such a criterion does not compute; a configuration that
pairs them is refused.

Each sampler runs ``chains`` chains (or a population of that many
members) from the same starts: the empty graph and random DAGs. The run
stops at every checkpoint, a number of steps per chain, to record its
cost; a prefix of a Markov chain is the chain of that length, so one run
gives every checkpoint. At a checkpoint of t steps the first t/4 steps of
each chain are burn-in. Population MH moves one member per step, so it
runs ``chains`` steps for every step of a chain and its members are read
every ``chains`` steps; then each member gives as many states as a chain.
"Visited" means every state some chain or member held up to the
checkpoint, burn-in included.

The rules of ``RULES`` select one graph: "lowest loss" among the DAGs
the sampler evaluated by the checkpoint, rejected proposals and the
neighbourhoods a locally balanced proposal scored included, the others
from the kept states. A rule succeeds when its graph is the truth; the
rule "lowest loss", which cannot choose between the k evaluated DAGs that
tie the lowest J, succeeds with 1 / k when the truth is among them. The
exact minimiser, against which H1 compares the rules, succeeds by the
same rule of a tie: 1 / (number of minimisers) when the truth is one of
them (``exact_pick``); whether the truth is the only minimiser is kept
as well (``exact_unique``). The error of an estimate of the edge
probabilities is stored as the mean and the largest absolute difference
over the edges.

The tempered sampler is measured against its own target pi_T and
against pi. The sampler over all directed graphs has the soft acyclicity
prior gamma h(G); its own target is exp(-J - gamma h) over all 2^20
graphs. Restricted to DAGs, where h = 0, that target is pi itself. Every
comparison with pi reads its kept states that are DAGs, renormalised:
the distance to pi, the edge errors, the rules and the edge frequencies;
the comparison with its own target and between its chains reads all
of them.
"""

import time
from dataclasses import dataclass, field
from functools import partial
from typing import ClassVar

import numpy as np
from scipy.special import gammaln

from graphmh import gibbs_distribution, mask_index, total_variation

from .experiment import (
    COMMON_SOURCES,
    FAMILIES,
    SCORING,
    SEARCH,
    STARTS,
    Condition,
    Failure,
    TaskResult,
    attempt,
    build_dataset,
    dataset_digest,
    failure_records,
    run_tasks,
    stack,
    stream,
)
from .experiment_criteria import (
    CONDITIONS,
    CRITERIA,
    PRICED,
    fresh_score,
    priced,
)
from .experiment_criteria import SEED as CRITERIA_SEED
from .experiment_metrics import (
    BLOCK,
    code_masks,
    dag_rows,
    enumerated_dags,
    every_graph_acyclicity,
    every_graph_losses,
    graph_losses,
    minimisers,
    tied,
    weighted_edges,
)
from .experiment_proposals import (
    INFORMED,
    make_proposal,
    refuse_without_stability,
)
from .graphs import random_dag
from .priors import AcyclicityPrior, penalised
from .scoring import DagScorer
from .search import Tracker, mh_search, population_mh_search
from .selection import (
    median_probability_graph,
    most_frequent,
    shortlist,
)

RULES = ("lowest loss", "most frequent", "median probability", "shortlist")


@dataclass(frozen=True)
class Sampler:
    """A proposal of ``experiment_proposals`` at a temperature, either as
    independent chains or as the members of one population MH with
    crossover probability ``crossover``; ``all_graphs`` samples every
    directed graph with the soft acyclicity prior instead of the DAGs."""

    name: str
    proposal: str = "uniform"
    temperature: float = 1.0
    population: bool = False
    crossover: float = 0.0
    all_graphs: bool = False


SAMPLERS = (
    Sampler("MH uniform"),
    Sampler("MH lab 3 informed", proposal="lab 3 informed"),
    Sampler("population MH", population=True, crossover=0.2),
    Sampler("MH T=0.5", temperature=0.5),
    Sampler(
        "MH all graphs, soft acyclicity",
        proposal="flip and swap",
        all_graphs=True,
    ),
    Sampler("MH locally balanced", proposal="locally balanced"),
)
PRICED_SAMPLERS = tuple(
    sampler for sampler in SAMPLERS if sampler.proposal not in INFORMED
)


def _criteria(*names):
    found = {criterion.name: criterion for criterion in CRITERIA}
    return tuple(found[name] for name in names)


@dataclass(frozen=True)
class SamplingConfig:
    """Experiment 2. ``acyclicity_weight`` is gamma of the soft prior:
    h of a 5-cycle is only 0.04, and on these datasets gamma = 100 still
    leaves nearly all the mass of the soft target on cyclic graphs,
    gamma = 1000 nearly none."""

    seed: int = CRITERIA_SEED
    family: str = "random"
    datasets: int = 200
    condition: Condition = field(default_factory=Condition)
    targets: tuple = _criteria("observational + W λ=1", "pooled + W λ=1")
    samplers: tuple = SAMPLERS
    chains: int = 4
    checkpoints: tuple = (500, 2000, 8000)
    burn_in: float = 0.25
    start_probability: float = 0.5
    shortlist: int = 5
    acyclicity_weight: float = 1000.0
    sources: ClassVar[tuple] = COMMON_SOURCES + (
        "dagselect/experiment_criteria.py",
        "dagselect/experiment_proposals.py",
        "dagselect/experiment_sampling.py",
        "dagselect/moves.py",
        "dagselect/priors.py",
        "dagselect/scoring.py",
        "dagselect/search.py",
        "dagselect/selection.py",
        "dagselect/stability.py",
    )

    def __post_init__(self):
        for criterion in self.targets:
            refuse_without_stability(
                criterion,
                [
                    (sampler.name, sampler.proposal)
                    for sampler in self.samplers
                ],
            )

    @property
    def stored_rows(self):
        """One row of a stored part per task."""
        return len(sampling_tasks(self))


def priced_sampling_config(hidden, **settings):
    """Experiment 2 on the criterion of ``PRICED`` for known or hidden
    targets, on the datasets of experiment 1 in the base condition or in
    "noise, hidden targets", with the samplers of ``PRICED_SAMPLERS``."""
    conditions = {condition.name: condition for condition in CONDITIONS}
    settings = {
        "condition": conditions["noise, hidden targets" if hidden else "base"],
        "targets": _criteria(PRICED[hidden]),
        "samplers": PRICED_SAMPLERS,
        **settings,
    }
    return SamplingConfig(**settings)


# Measures of a sampler at one checkpoint, stored in this order.
MEASURES = (
    "tv_own",
    "tv_floor",
    "tv_pi",
    "dag_share",
    "visited_minimiser",
    "edge_error",
    "edge_error_own",
    "chain_tv",
    "chain_edge_gap",
    "acceptance",
    "crossover_acceptance",
    "median_acyclic",
    "evaluated",
    "local_fits",
    "instability_fits",
    "seconds",
    "computations",
    "tv_weights",
    "weights_edge_error",
    "evaluated_dags",
    "edge_error_max",
    "edge_error_own_max",
    "weights_edge_error_max",
)


def expected_total_variation(probabilities, draws):
    """Mean total variation between the frequencies of ``draws``
    independent samples from a distribution and the distribution: what a
    sampler without autocorrelation shows at that sample size. Over
    29 281 DAGs a sample of thousands of states is far from its target
    even when it is exact, and this is the scale of that distance.

    Each count X_g is binomial(N, p_g), and E|X - Np| has a closed form
    (de Moivre): 2 (m + 1) C(N, m + 1) p^(m+1) (1 - p)^(N-m), m = floor(Np).
    """
    p = np.asarray(probabilities, dtype=float)
    n = int(draws)
    if n < 1:
        raise ValueError("Give at least one draw")
    m = np.floor(n * p)
    # p = 0 and p = 1 give a count without spread.
    spread = (p > 0) & (m < n)
    p, m = p[spread], m[spread]
    log_deviation = (
        np.log(2 * (m + 1))
        + gammaln(n + 1)
        - gammaln(m + 2)
        - gammaln(n - m)
        + (m + 1) * np.log(p)
        + (n - m) * np.log1p(-p)
    )
    return float(np.exp(log_deviation).sum() / (2 * n))


class ExactTarget:
    """The loss of every DAG for one dataset and criterion, pi_T over
    the DAGs and, when a sampler needs it, the soft target over every
    directed graph."""

    def __init__(self, dataset, table, acyclicity_weight):
        self.space = dataset.space
        self.table = table
        self.dags = enumerated_dags(self.space)
        self.losses = graph_losses(table, self.space, self.dags)
        self.best = minimisers(self.losses)
        self.truth = int(dag_rows(self.dags, dataset.true_mask)[0])
        self.weight = acyclicity_weight
        self._every = None

    def dag_target(self, temperature=1.0):
        return gibbs_distribution(self.losses / temperature)

    def every_losses(self):
        """J + gamma h of every directed graph (``graphmh.all_masks``)."""
        if self._every is None:
            acyclicity = every_graph_acyclicity(self.space)
            self._every = (
                every_graph_losses(self.table, self.space)
                + self.weight * acyclicity
            )
        return self._every

    def own_target(self, sampler):
        """Probabilities of the sampler's own target and its marginals."""
        if not sampler.all_graphs:
            target = self.dag_target(sampler.temperature)
            return target, target @ self.dags
        target = gibbs_distribution(self.every_losses() / sampler.temperature)
        marginals = np.zeros(self.space.size)
        for start in range(0, len(target), BLOCK):
            codes = np.arange(start, min(start + BLOCK, len(target)))
            marginals += target[codes] @ code_masks(codes, self.space.size)
        return target, marginals

    def score(self, masks):
        """J without the soft prior, of DAGs and cyclic graphs alike."""
        return graph_losses(self.table, self.space, masks)

    def is_minimiser(self, graph):
        graph = np.asarray(graph, dtype=bool)
        if not self.space.is_acyclic(graph):
            return False
        return bool(self.best[dag_rows(self.dags, graph)[0]])

    def check(self, trace, all_graphs):
        """The sampler's loss must equal the exact one on every graph it
        evaluated, or its frequencies are measured against another
        target."""
        expected = self.score(trace.masks)
        if all_graphs:
            acyclicity = every_graph_acyclicity(self.space)
            expected += self.weight * acyclicity[mask_index(trace.masks)]
        wrong = np.flatnonzero(
            [not tied(a, b) for a, b in zip(trace.losses, expected)]
        )
        if len(wrong):
            raise ValueError(
                f"The sampler's loss differs from the exact table on "
                f"{len(wrong)} graphs, first {trace.masks[wrong[0]]}"
            )


@dataclass
class Run:
    """Everything a sampler did. ``paths`` (C, T+1, K) holds the state of
    each chain or member after every step of a chain, ``held`` (S+1, P,
    K) every state of the members of population MH, ``accepted`` and
    ``crossover`` the outcome of each step (NaN for the other kind),
    ``costs`` the cost at each checkpoint, and ``trace`` every graph
    evaluated with its loss, in the order of the first evaluation
    (``search.Tracker.trace``)."""

    paths: np.ndarray
    path_losses: np.ndarray
    accepted: np.ndarray
    crossover: np.ndarray | None
    held: np.ndarray | None
    held_losses: np.ndarray | None
    costs: list
    trace: object


def _run_chains(sampler, config, space, loss, proposal, starts, rng, cost):
    current, paths, losses, accepted, costs = list(starts), [], [], [], []
    seconds, done = 0.0, 0
    for checkpoint in config.checkpoints:
        begin = time.perf_counter()
        result = mh_search(
            space,
            loss,
            proposal,
            current,
            checkpoint - done,
            rng,
            temperature=sampler.temperature,
        )
        seconds += time.perf_counter() - begin
        costs.append(cost(seconds))
        # Each later piece starts with the last state of the one before.
        first = 0 if done == 0 else 1
        paths.append(np.stack([c.states[first:] for c in result.chains]))
        losses.append(np.stack([c.losses[first:] for c in result.chains]))
        accepted.append(np.stack([c.accepted for c in result.chains]))
        current = [chain.states[-1] for chain in result.chains]
        done = checkpoint
    return Run(
        paths=np.concatenate(paths, axis=1),
        path_losses=np.concatenate(losses, axis=1),
        accepted=np.concatenate(accepted, axis=1).astype(float),
        crossover=None,
        held=None,
        held_losses=None,
        costs=costs,
        trace=loss.trace(),
    )


def _run_population(sampler, config, space, loss, proposal, starts, rng, cost):
    size = len(starts)
    members, held, losses, moves, accepted, costs = (
        list(starts),
        [],
        [],
        [],
        [],
        [],
    )
    seconds, done = 0.0, 0
    for checkpoint in config.checkpoints:
        begin = time.perf_counter()
        result = population_mh_search(
            space,
            loss,
            proposal,
            members,
            size * (checkpoint - done),
            rng,
            crossover_probability=sampler.crossover,
            temperature=sampler.temperature,
        )
        seconds += time.perf_counter() - begin
        costs.append(cost(seconds))
        history = result.history
        first = 0 if done == 0 else 1
        held.append(history.states[first:])
        losses.append(history.losses[first:])
        moves.append(history.moves)
        accepted.append(history.accepted)
        members = [tuple(row) for row in history.states[-1].tolist()]
        done = checkpoint
    held = np.concatenate(held)
    held_losses = np.concatenate(losses)
    moves = np.concatenate(moves)
    accepted = np.concatenate(accepted).astype(float)
    return Run(
        paths=held[::size].transpose(1, 0, 2),
        path_losses=held_losses[::size].T,
        accepted=np.where(moves == "mutation", accepted, np.nan),
        crossover=np.where(moves == "crossover", accepted, np.nan),
        held=held,
        held_losses=held_losses,
        costs=costs,
        trace=loss.trace(),
    )


def run_sampler(sampler, config, dataset, criterion, exact, index):
    """One sampler on one dataset, with a fresh scorer so that its cost
    counts from zero; it draws the resampling weights of the table."""
    space = dataset.space
    score = fresh_score(
        criterion,
        dataset,
        partial(stream, config.seed, config.family, index, SCORING),
    )
    scorer = score.scorer
    loss = score.loss
    if sampler.all_graphs:
        prior = AcyclicityPrior(space, config.acyclicity_weight)
        loss = penalised(score.loss, prior)
    tracker = Tracker(loss, lambda: scorer.fit_count)

    def cost(seconds):
        return {
            "evaluated": tracker.evaluations,
            "local_fits": scorer.fit_count,
            "instability_fits": scorer.stability_count,
            "seconds": seconds,
            "computations": scorer.computation_count,
        }

    runner = _run_population if sampler.population else _run_chains
    run = runner(
        sampler,
        config,
        space,
        tracker,
        make_proposal(
            sampler.proposal, space, scorer, tracker, sampler.temperature
        ),
        starts(config, space, index),
        stream(config.seed, config.family, index, SEARCH),
        cost,
    )
    exact.check(run.trace, sampler.all_graphs)
    return run, dataset_digest(scorer.dataset)


def starts(config, space, index):
    """The empty graph and random DAGs, the same for every sampler."""
    rng = stream(config.seed, config.family, index, STARTS)
    return [space.empty()] + [
        random_dag(space, rng, config.start_probability)
        for _ in range(config.chains - 1)
    ]


def _frequencies(codes, size):
    return np.bincount(codes, minlength=size) / len(codes)


def chain_disagreement(kept):
    """Mean total variation between the state frequencies of two chains,
    over all pairs, and the largest spread of an edge frequency between
    chains; ``kept`` is (C, T, K)."""
    codes = [mask_index(chain) for chain in kept]
    distances = []
    for first in range(len(kept)):
        for second in range(first + 1, len(kept)):
            union, inverse = np.unique(
                np.concatenate([codes[first], codes[second]]),
                return_inverse=True,
            )
            split = len(codes[first])
            distances.append(
                total_variation(
                    _frequencies(inverse[:split], len(union)),
                    _frequencies(inverse[split:], len(union)),
                )
            )
    edges = kept.mean(axis=1)
    spread = float(np.max(edges.max(axis=0) - edges.min(axis=0)))
    return (float(np.mean(distances)) if distances else 0.0), spread


def evaluated_rows(exact, trace, evaluated):
    """Rows in ``exact.dags`` of the distinct DAGs among the first
    ``evaluated`` graphs of the trace, those a sampler had evaluated by a
    checkpoint."""
    seen = trace.masks[:evaluated]
    return dag_rows(exact.dags, seen[exact.space.is_acyclic(seen)])


def lowest_evaluated(exact, rows):
    """The rows among ``rows`` whose J ties the lowest of them (``tied``),
    in the order of ``graphs.all_dags``: the graphs between which the
    rule "lowest loss" cannot choose by the loss."""
    losses = exact.losses[rows]
    return np.unique(rows[tied(losses, losses.min())])


def chosen_graphs(kept, lowest, exact, size):
    """The graph of each rule in ``RULES``: the first of the evaluated
    DAGs ``lowest`` that tie the lowest J, the most frequent kept state,
    the median probability graph of the kept states with whether it is
    acyclic, and the lowest J among the ``size`` most frequent kept
    states. Without kept states the rules that read them have no graph
    (None)."""
    chosen = {rule: None for rule in RULES}
    chosen["lowest loss"] = exact.dags[lowest[0]]
    acyclic = None
    if len(kept):
        chosen["median probability"], acyclic = median_probability_graph(
            exact.space, kept
        )
        chosen["most frequent"] = most_frequent(kept)[0]
        chosen["shortlist"] = shortlist(
            kept, lambda mask: float(exact.score(mask)[0]), size
        )
    return [chosen[rule] for rule in RULES], acyclic


def rule_outcomes(chosen, lowest, exact):
    """Whether the graph of each rule is an exact minimiser, and its
    success at selecting the truth. The rule "lowest loss" cannot choose
    between the k evaluated DAGs that tie the lowest J, so it succeeds
    with 1 / k when the truth is one of them, the chance of a uniform
    pick, as the exact minimiser does among its ties; the other rules
    succeed when their graph is the truth. NaN for a rule without a
    graph."""
    truth = exact.dags[exact.truth]
    minimiser, success = [], []
    for rule, graph in zip(RULES, chosen, strict=True):
        if graph is None:
            minimiser.append(np.nan)
            success.append(np.nan)
            continue
        minimiser.append(float(exact.is_minimiser(graph)))
        if rule == "lowest loss":
            success.append(float(exact.truth in lowest) / len(lowest))
        else:
            success.append(float(np.array_equal(graph, truth)))
    return minimiser, success


def _visited(run, step):
    """States held up to ``step`` (burn-in included) and the outcomes of
    mutations and crossovers up to then."""
    size = run.paths.shape[2]
    if run.held is None:
        return (
            run.paths[:, : step + 1].reshape(-1, size),
            run.accepted[:, :step],
            np.array([np.nan]),
        )
    last = len(run.paths) * step
    return (
        run.held[: last + 1].reshape(-1, size),
        run.accepted[:last],
        run.crossover[:last],
    )


def weights_estimate(exact, trace, evaluated):
    """The estimate of pi from the distinct DAGs V among the first
    ``evaluated`` graphs of the trace, those evaluated by a checkpoint:
    the edge probabilities of pi renormalised on V, its total variation
    to pi, which is pi of the DAGs outside V, summed there rather than
    taken from 1 so that it keeps its digits near 0, and the size of V."""
    rows = evaluated_rows(exact, trace, evaluated)
    pi = exact.dag_target()
    outside = np.ones(len(pi), dtype=bool)
    outside[rows] = False
    edges = weighted_edges(exact.dags[rows], exact.losses[rows])
    return edges, float(pi[outside].sum()), len(rows)


def _errors(estimate, reference):
    """Mean and largest absolute difference over the edges; NaN without
    an estimate."""
    if estimate is None:
        return np.nan, np.nan
    gap = np.abs(estimate - reference)
    return float(gap.mean()), float(gap.max())


def checkpoint_measures(sampler, config, exact, own, run, number):
    """Measures, rule outcomes and edge frequencies of a run at
    checkpoint ``number``; ``own`` is the sampler's own target and its
    edge marginals.

    pi has no mass on a cyclic graph, so everything compared with pi (its
    total variation, the edge errors, the rules and the stored edge
    frequencies) reads the kept states that are DAGs, and the estimate by
    weights and the rule "lowest loss" the evaluated DAGs. Only the
    sampler over every directed graph keeps or evaluates others: it is
    compared with its own target on all its states, and the share of its
    kept states that are DAGs is a measure of its own."""
    space, step = exact.space, config.checkpoints[number]
    burn = int(step * config.burn_in)
    kept_chains = run.paths[:, burn + 1 : step + 1]
    kept = kept_chains.reshape(-1, space.size)
    visited, accepted, crossover = _visited(run, step)
    evaluated = run.costs[number]["evaluated"]
    acyclic = space.is_acyclic(kept)
    if not sampler.all_graphs and not (
        acyclic.all() and space.is_acyclic(run.trace.masks[:evaluated]).all()
    ):
        raise ValueError(f"{sampler.name} sampled or evaluated a cyclic graph")
    pi = exact.dag_target()
    sampled_dags = kept[acyclic]
    dag_frequency = (
        _frequencies(dag_rows(exact.dags, sampled_dags), len(exact.dags))
        if len(sampled_dags)
        else None
    )
    target, marginals = own
    if sampler.all_graphs:
        frequency = _frequencies(mask_index(kept), 1 << space.size)
    else:
        frequency = dag_frequency
    dag_edges = sampled_dags.mean(axis=0) if len(sampled_dags) else None
    rows = evaluated_rows(exact, run.trace, evaluated)
    lowest = lowest_evaluated(exact, rows)
    chosen, median_acyclic = chosen_graphs(
        sampled_dags, lowest, exact, config.shortlist
    )
    chain_tv, edge_spread = chain_disagreement(kept_chains)
    visited_dags = visited[space.is_acyclic(visited)]
    weighted, outside, evaluated_dags = weights_estimate(
        exact, run.trace, evaluated
    )
    marginals_pi = pi @ exact.dags
    error, largest = _errors(dag_edges, marginals_pi)
    own_error, own_largest = _errors(kept.mean(axis=0), marginals)
    weights_error, weights_largest = _errors(weighted, marginals_pi)
    measures = {
        "tv_own": total_variation(frequency, target),
        "tv_floor": expected_total_variation(target, len(kept)),
        "tv_pi": np.nan
        if dag_frequency is None
        else total_variation(dag_frequency, pi),
        "dag_share": float(acyclic.mean()),
        "visited_minimiser": float(
            exact.best[dag_rows(exact.dags, visited_dags)].any()
        ),
        "edge_error": error,
        "edge_error_own": own_error,
        "chain_tv": chain_tv,
        "chain_edge_gap": edge_spread,
        "acceptance": float(np.nanmean(accepted)),
        "crossover_acceptance": float(np.nanmean(crossover))
        if np.isfinite(crossover).any()
        else np.nan,
        "median_acyclic": np.nan
        if median_acyclic is None
        else float(median_acyclic),
        **run.costs[number],
        "tv_weights": outside,
        "weights_edge_error": weights_error,
        "evaluated_dags": evaluated_dags,
        "edge_error_max": largest,
        "edge_error_own_max": own_largest,
        "weights_edge_error_max": weights_largest,
    }
    minimiser, success = rule_outcomes(chosen, lowest, exact)
    return (
        [measures[name] for name in MEASURES],
        minimiser,
        success,
        np.full(space.size, np.nan) if dag_edges is None else dag_edges,
    )


def _layout(config):
    space = FAMILIES[config.family].space(config.condition)
    shape = (len(config.samplers), len(config.checkpoints))
    return {
        "index": -1,
        "target": -1,
        "true_mask": np.zeros(space.size, dtype=bool),
        "exact_unique": np.nan,
        "exact_among": np.nan,
        "exact_pick": np.nan,
        "exact_minimisers": np.nan,
        "exact_marginals": np.full(space.size, np.nan),
        "soft_dag_mass": np.nan,
        "failed": np.zeros(len(config.samplers), dtype=bool),
        "digest": np.full(len(config.samplers), "", dtype="<U16"),
        "measures": np.full(shape + (len(MEASURES),), np.nan),
        "rule_minimiser": np.full(shape + (len(RULES),), np.nan),
        "rule_truth": np.full(shape + (len(RULES),), np.nan),
        "edge_frequencies": np.full(shape + (space.size,), np.nan),
    }


def _exact(config, dataset, criterion, index):
    scorer = DagScorer(
        dataset,
        criterion.options,
        stream(config.seed, config.family, index, SCORING),
    )
    table = priced(criterion, scorer).table()
    return ExactTarget(dataset, table, config.acyclicity_weight)


def sampling_tasks(config):
    return [
        (index, target)
        for index in range(config.datasets)
        for target in range(len(config.targets))
    ]


def sampling_task(config, task):
    """Every sampler on one dataset for one target criterion."""
    index, target_number = task
    values = _layout(config)
    values.update(index=index, target=target_number)
    criterion = config.targets[target_number]
    dataset, cause = attempt(
        build_dataset, config.family, config.seed, index, config.condition
    )
    exact = None
    if cause is None:
        exact, cause = attempt(_exact, config, dataset, criterion, index)
    if cause is not None:
        values["failed"][:] = True
        return TaskResult(task, values, [Failure(task, "exact target", cause)])
    best = exact.best
    values.update(
        true_mask=dataset.true_mask,
        exact_unique=float(best[exact.truth] and best.sum() == 1),
        exact_among=float(best[exact.truth]),
        # A uniform pick among the tied minimisers is the truth with this
        # chance: the success of the exact side, by the rule of a tie.
        exact_pick=float(best[exact.truth]) / float(best.sum()),
        exact_minimisers=float(best.sum()),
        exact_marginals=exact.dag_target() @ exact.dags,
    )
    failures = []
    for number, sampler in enumerate(config.samplers):
        found, cause = attempt(
            _sampler_values, sampler, config, dataset, criterion, exact, index
        )
        if cause is not None:
            values["failed"][number] = True
            failures.append(Failure(task, sampler.name, cause))
            continue
        for name, value in found.items():
            if name == "soft_dag_mass":
                values[name] = value
            else:
                values[name][number] = value
    return TaskResult(task, values, failures)


def _sampler_values(sampler, config, dataset, criterion, exact, index):
    run, digest = run_sampler(
        sampler, config, dataset, criterion, exact, index
    )
    own = exact.own_target(sampler)
    found = {"digest": digest}
    columns = list(
        zip(
            *[
                checkpoint_measures(sampler, config, exact, own, run, number)
                for number in range(len(config.checkpoints))
            ]
        )
    )
    for name, column in zip(
        ("measures", "rule_minimiser", "rule_truth", "edge_frequencies"),
        columns,
    ):
        found[name] = np.array(column)
    if sampler.all_graphs:
        found["soft_dag_mass"] = float(own[0][mask_index(exact.dags)].sum())
    return found


def run_sampling(config, workers, say=None):
    """All tasks of experiment 2."""
    results = run_tasks(
        partial(sampling_task, config), sampling_tasks(config), workers, say
    )
    return stack(results), {"failures": failure_records(results)}
