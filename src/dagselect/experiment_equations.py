"""Search on the equations of laboratory 4, where every graph is known.

A sample of the laboratory 4 collection is a table of fields whose
generating graph is a set of edges "term -> time derivative" among twelve
candidates, six terms for each of the children u_t and v_t. The terms and
the children are the nodes here, so every graph is bipartite and acyclic,
and the graphs of a sample are all subsets of its available edges, at most
2^10. The criteria (``CRITERIA``) are J(G) of laboratory 3
(``eqgraph.scoring``) with the stability weight of the collection, J with
weight zero, and J with weight zero and the price of an edge doubled: the
last asks whether the stability term acts as a mere price per edge.

A sample is rebuilt from its key with the seeds of the collection, and it
must give the stored truth and, at both weights, the stored minimiser of
J; a sample that does not fails with the cause. All graphs of a sample are
enumerated: exact minimiser, pi(G) ~ exp(-J(G)), its edge marginals, rank
and posterior probability of the truth. The search methods of experiment
3 then get a budget of distinct graphs, a share of all graphs of the
sample, and the stored draws of the laboratory 3 sampler go through the
same selection rules. Those draws are what the sampler of the build kept
of its chains, the states after the burn-in and every tenth; beside them
the new samplers of the same distribution, exp(-J) at temperature 1
(``compared_with_draws``), are judged on states retained the same way
(``retained``), and apart from them on all their states after the start.

The methods, their runners and the proposal cap are those of the second
version of experiment 3 (``experiment_search``): every search call gets
``max_evaluations`` = B, so a method stops at B distinct graphs exactly.
The diffusion algorithm runs without effect tests, which need regimes
that these samples do not have.

The subset draws ``per_stratum`` samples for every model and level of
intervention, taking within a model base samples not yet drawn for
another level while there are any. Samples outside the library have no
truth and are left out.
"""

import hashlib
from dataclasses import dataclass, replace
from functools import lru_cache, partial
from pathlib import Path
from typing import ClassVar

import numpy as np

from eqgraph.collection import SCORING, generator, make_samples, models
from eqgraph.config import DEFAULT_CONFIG as LAB4
from eqgraph.library import CHILDREN, EDGES, TERMS, child_edges
from eqgraph.scoring import SampleScorer
from eqgraph.targets import embed
from graphmh import total_variation

from .experiment import (
    COMMON_SOURCES,
    SEARCH,
    STARTS,
    Failure,
    TaskResult,
    attempt,
    failure_records,
    run_tasks,
    stack,
)
from .experiment_metrics import (
    dag_rows,
    enumerated_dags,
    minimisers,
    structure_scores,
    tied,
)
from .experiment_search import (
    RUNNERS,
    SAMPLING_KINDS,
    SECOND_CAP,
    SECOND_METHODS,
    Setting,
)
from .graphs import EdgeSpace, random_dag
from .search import Tracker, exhaustive_search
from .selection import (
    lowest_loss,
    median_probability_graph,
    most_frequent,
    population_diversity,
    shortlist,
)

SEED = 20261212
# Enters every random stream of this experiment next to the seed; the
# family "random" of ``experiment`` uses 1.
FAMILY_CODE = 2
# The stream of the subset, apart from the STARTS and SEARCH streams of
# each sample, which also carry its key.
SUBSET = 6
ROOT = Path(__file__).resolve().parents[2]
COLLECTION = "results/lab4/collection.npz"
KINDS = ("synthetic", "lab")
CANDIDATES = len(EDGES)

# Nodes: the terms of the library, then the children.
TERM_NODES = tuple(TERMS)
CHILD_NODES = tuple(f"{child}_t" for child in CHILDREN)
NODES = TERM_NODES + CHILD_NODES

# The stored minimiser of J at each stability weight of the build.
STORED_MINIMISERS = {
    LAB4.stability_weight: "minimiser",
    0.0: "minimiser_without_stability",
}


@dataclass(frozen=True)
class Criterion:
    """J of laboratory 3 with stability weight ``weight``, plus ``extra``
    times the price ln(m)/2 that J already charges for an edge into a
    child of m rows: ``extra`` 1 doubles the price of an edge. The J that
    the extra price is added to is checked against the minimiser the
    collection stored for ``weight``."""

    name: str
    weight: float
    extra: float = 0.0

    @property
    def plain(self):
        """The criterion without the extra price."""
        return replace(self, extra=0.0)

    @property
    def of_build(self):
        """Is this the J that the laboratory 3 chains of the build
        sampled?"""
        return self.weight == LAB4.stability_weight and not self.extra


STABILITY = Criterion("stability term", LAB4.stability_weight)
NO_TERM = Criterion("no stability term", 0.0)
DOUBLED = Criterion("doubled edge price", 0.0, extra=1.0)
CRITERIA = (STABILITY, NO_TERM, DOUBLED)


def check_criteria(criteria):
    """Every criterion needs a stored minimiser to check its J, and a
    name of its own, which the tables and failures use."""
    unknown = [c.name for c in criteria if c.weight not in STORED_MINIMISERS]
    if unknown:
        raise ValueError(f"No stored minimiser to check {unknown}")
    names = [criterion.name for criterion in criteria]
    if len(set(names)) != len(names):
        raise ValueError(f"Criteria share a name: {names}")


STORED = (
    "available",
    "truth",
    "has_truth",
    "minimiser",
    "minimiser_without_stability",
    "draws",
    "total_variation",
    "sampler_found_minimiser",
    "kind",
    "model",
    "base",
    "level",
    "alpha",
    "part",
    "group",
)

POPULATION_KINDS = ("population mh", "genetic crossover", "genetic diffusion")
STORED_DRAWS = "lab 3 draws (stored)"
RULES = ("lowest loss", "most frequent", "median probability", "shortlist")


def edge_nodes(edge):
    """(term node, child node) of candidate edge ``edge`` of the library."""
    term = TERM_NODES.index(EDGES[edge].term)
    child = len(TERM_NODES) + CHILDREN.index(EDGES[edge].child)
    return term, child


# The methods of the second version of experiment 3 that apply here.
METHOD_NAMES = (
    "MH uniform",
    "MH lab 3 informed",
    "population MH",
    "MH T=0.3",
    "GA crossover",
    "GA diffusion",
    "greedy, restarts",
)


def _methods():
    """The methods of ``METHOD_NAMES``; the diffusion algorithm without
    effect tests and named so. Experiment 3 names the informed proposal
    "lab 3 informed, reversal 1"; with no reversible edge here it is the
    proposal of laboratory 3 as it is."""
    found = {method.name: method for method in SECOND_METHODS}
    methods = []
    for name in METHOD_NAMES:
        method = found[name]
        if method.effects:
            method = replace(
                method, name=f"{name}, no effect tests", effects=False
            )
        methods.append(method)
    return tuple(methods)


METHODS = _methods()


@dataclass(frozen=True)
class EquationsConfig:
    """The experiment on the laboratory 4 collection.

    ``collection_sha256`` pins the stored collection, from which the
    subset, the stored minimisers and the laboratory 3 draws are read
    (``equations_config`` fills it in). ``per_stratum`` samples are drawn
    for every model and level; ``rows`` names collection rows to run
    instead, for checks on a few samples. Every method runs on every
    sample under each of ``criteria``.
    A method may evaluate ``budget_share`` of the graphs of a sample and
    make at most ``cap`` times as many proposals; burn-in, start
    probability and shortlist size are those of experiments 2 and 3.
    """

    seed: int = SEED
    collection: str = COLLECTION
    collection_sha256: str = ""
    per_stratum: int = 8
    rows: tuple = ()
    criteria: tuple = CRITERIA
    methods: tuple = METHODS
    budget_share: float = 0.25
    cap: int = SECOND_CAP
    burn_in: float = 0.25
    start_probability: float = 0.5
    shortlist: int = 5
    sources: ClassVar[tuple] = COMMON_SOURCES + (
        "dagselect/effects.py",
        "dagselect/experiment_criteria.py",
        "dagselect/experiment_equations.py",
        "dagselect/experiment_proposals.py",
        "dagselect/experiment_search.py",
        "dagselect/moves.py",
        "dagselect/scoring.py",
        "dagselect/search.py",
        "dagselect/selection.py",
        "dagselect/stability.py",
        "emlab/intervention.py",
        "emlab/lab2_config.py",
        "emlab/lab2_experiment.py",
        "emlab/lab3_config.py",
        "emlab/lab3_scoring.py",
        "eqgraph/collection.py",
        "eqgraph/config.py",
        "eqgraph/equations.py",
        "eqgraph/lab_elastic.py",
        "eqgraph/lab_flows.py",
        "eqgraph/lab_generated.py",
        "eqgraph/lab_maze.py",
        "eqgraph/labdata.py",
        "eqgraph/labs.py",
        "eqgraph/library.py",
        "eqgraph/operators.py",
        "eqgraph/regression.py",
        "eqgraph/sample.py",
        "eqgraph/scoring.py",
        "eqgraph/simulate.py",
        "eqgraph/synthetic.py",
        "eqgraph/table.py",
        "eqgraph/targets.py",
        "eqgraph/weakform.py",
    )

    def __post_init__(self):
        check_criteria(self.criteria)
        if not 0 < self.budget_share < 1:
            raise ValueError("The budget must be a share of the graphs")
        # The tables find the column of a row by its name.
        names = row_names(self)
        if len(set(names)) != len(names):
            raise ValueError(
                f"Two rows have the same name among {names}: a name "
                "identifies the column of a row"
            )


def file_sha256(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def pinned(kind, **settings):
    """A configuration of class ``kind`` pinned to the collection file as
    it is now."""
    path = settings.get("collection", COLLECTION)
    return kind(collection_sha256=file_sha256(ROOT / path), **settings)


def equations_config(**settings):
    return pinned(EquationsConfig, **settings)


def read_collection(config):
    """The arrays this experiment reads from the stored collection; an
    error if the file is not the one the configuration was made for."""
    path = ROOT / config.collection
    found = file_sha256(path)
    if found != config.collection_sha256:
        raise ValueError(
            f"{path} has sha256 {found}, the configuration expects "
            f"{config.collection_sha256 or 'none'}"
        )
    with np.load(path, allow_pickle=False) as stored:
        return {name: stored[name] for name in STORED}


def draw_subset(stored, config):
    """Collection rows of the subset, sorted.

    For each model with a true graph (in order of name) and each level (in
    increasing order), ``per_stratum`` rows are drawn without replacement:
    first among base samples of the model not yet drawn for another level,
    then, if too few are left, among the others. A stratum with fewer rows
    than ``per_stratum`` is an error.
    """
    rng = np.random.default_rng([config.seed, FAMILY_CODE, SUBSET])
    has_truth = stored["has_truth"]
    levels = sorted(set(stored["level"].tolist()))
    chosen = []
    for model in sorted(set(stored["model"][has_truth].tolist())):
        used = set()
        for level in levels:
            stratum = np.flatnonzero(
                has_truth
                & (stored["model"] == model)
                & (stored["level"] == level)
            )
            if len(stratum) < config.per_stratum:
                raise ValueError(
                    f"{model} has {len(stratum)} samples at level {level}, "
                    f"fewer than {config.per_stratum}"
                )
            fresh = [r for r in stratum if stored["base"][r] not in used]
            taken = list(rng.permutation(fresh)[: config.per_stratum])
            rest = [r for r in stratum if r not in set(taken)]
            missing = config.per_stratum - len(taken)
            if missing:
                taken += list(rng.permutation(rest)[:missing])
            used.update(int(stored["base"][r]) for r in taken)
            chosen += taken
    return np.sort(np.array(chosen, dtype=int))


@lru_cache(maxsize=1)
def model_keys():
    """(kind, name) of each model -> its index among the models of the
    kind, which is the second entry of a sample key."""
    return {(kind, name): index for kind, index, name, *_ in models(LAB4)}


@dataclass(frozen=True, eq=False)
class SampleTask:
    """What a task needs of one stored sample, read in the main process so
    that a worker reads nothing but its arguments. ``minimisers`` maps
    each stability weight of ``STORED_MINIMISERS`` to the stored
    minimiser of J; ``total_variation`` is that of the stored ``draws``
    to pi of the J the build sampled, as the collection stores it."""

    row: int
    key: tuple
    level: int
    alpha: float
    kind: str
    model: str
    part: int
    group: int
    available: np.ndarray
    truth: np.ndarray
    minimisers: dict
    draws: np.ndarray
    total_variation: float
    found_minimiser: bool

    @property
    def label(self):
        return (self.row, self.model, self.key[2], self.level)


def sample_task(stored, row):
    kind, model = str(stored["kind"][row]), str(stored["model"][row])
    if not stored["has_truth"][row]:
        raise ValueError(f"Row {row} ({model}) has no true graph")
    return SampleTask(
        row=int(row),
        key=(kind, model_keys()[kind, model], int(stored["base"][row])),
        level=int(stored["level"][row]),
        alpha=float(stored["alpha"][row]),
        kind=kind,
        model=model,
        part=int(stored["part"][row]),
        group=int(stored["group"][row]),
        available=stored["available"][row].copy(),
        truth=stored["truth"][row].copy(),
        minimisers={
            weight: stored[name][row].copy()
            for weight, name in STORED_MINIMISERS.items()
        },
        draws=stored["draws"][row].copy(),
        total_variation=float(stored["total_variation"][row]),
        found_minimiser=bool(stored["sampler_found_minimiser"][row]),
    )


class EquationSample:
    """One sample as a search task over its available edges.

    ``space`` lists the available edges in the order of the library, so a
    mask over the space is the sub-mask that ``eqgraph.targets.embed``
    places on the twelve candidate edges, and enumeration goes in the order
    of ``graphmh.all_masks`` as the build did. ``truth`` is a mask over the
    space; ``scorer`` is the rebuilt ``SampleScorer``, shared by every
    search on the sample, since J is a deterministic function of the graph.
    ``prices`` holds the price ln(m)/2 that J charges for each edge of the
    space.
    """

    def __init__(self, scorer, truth):
        self.scorer = scorer
        self.available = np.array(scorer.available, dtype=bool)
        edges = np.flatnonzero(self.available)
        self.space = EdgeSpace(
            len(NODES), tuple(edge_nodes(edge) for edge in edges)
        )
        self.prices = np.array(
            [scorer.edge_price[EDGES[edge].child] for edge in edges]
        )
        truth = np.asarray(truth, dtype=bool)
        if np.any(truth & ~self.available):
            raise ValueError("The truth has an edge the sample lacks")
        self.truth = tuple(truth[self.available].tolist())

    def graph(self, mask):
        """The graph on all candidate edges."""
        return embed(self.available, mask)

    def counted(self):
        """The loss and instability of this sample with a fresh count."""
        return CountedScorer(self)


class CountedScorer:
    """Loss and instability of one sample for one search, which counts the
    child subgraphs it makes the scorer fit.

    The scorer fits each child on the edges of the graph that enter it and
    caches the fit and the instability by that subgraph. ``fits`` counts
    the distinct child subgraphs whose regression the search needed, the
    empty one included; ``instabilities`` those with at least one edge
    whose bootstrap instability it needed, for the stability term or for
    the laboratory 3 proposal. Values computed for an earlier search are
    reused, but each search counts its own work from zero.
    """

    def __init__(self, sample):
        self.sample = sample
        self._fitted = set()
        self._unstable = set()

    @property
    def fits(self):
        return len(self._fitted)

    @property
    def instabilities(self):
        return len(self._unstable)

    def computations(self):
        return self.fits + self.instabilities

    def _subgraphs(self, graph):
        return [
            (child, tuple(e for e in child_edges(child) if graph[e]))
            for child in self.sample.scorer.rows
        ]

    def loss(self, criterion):
        """The loss of ``criterion`` on masks over the space."""
        full = self.sample.scorer.loss(criterion.weight)
        extra = criterion.extra * self.sample.prices

        def loss(mask):
            graph = self.sample.graph(mask)
            subgraphs = self._subgraphs(graph)
            self._fitted.update(subgraphs)
            if criterion.weight > 0:
                self._unstable.update(s for s in subgraphs if s[1])
            # Without an extra price this adds zero, so J stays that of
            # the scorer to the last bit.
            return full(graph) + float(extra[np.asarray(mask, bool)].sum())

        return loss

    def instability(self, mask):
        """u_e of the available edges, zero for absent ones: what the
        informed proposal of laboratory 3 reads (``experiment_proposals``)
        to weigh the deletion of a present edge by floor + u_e."""
        graph = self.sample.graph(mask)
        self._unstable.update(s for s in self._subgraphs(graph) if s[1])
        return self.sample.scorer.instability(graph)[self.sample.available]


def rebuild(task, made=None):
    """The sample of ``task`` rebuilt from its seeds as
    ``eqgraph.collection.build_base`` made it: the base sample, its copies
    and the scorer drawn from the SCORING stream of its level. ``made`` is
    ``make_samples`` of the key, when the caller has it already."""
    if made is None:
        made = make_samples(task.key, LAB4)
    truth, _, samples = made
    if truth is None:
        raise ValueError("The rebuilt sample has no true graph")
    rng = generator(LAB4, task.key, task.level, SCORING)
    sample = EquationSample(
        SampleScorer(samples[task.level], LAB4, rng), truth
    )
    if not np.array_equal(sample.available, task.available):
        raise ValueError("The rebuilt sample has other available edges")
    if not np.array_equal(sample.graph(sample.truth), task.truth):
        raise ValueError("The rebuilt sample has another true graph")
    return sample


def rows_digest(sample):
    """Short hash of the weak-form rows of every child of a rebuilt
    sample, the regressions that the criteria and STLSQ receive.

    The fingerprint of a part pins the stored collection, but a rebuild
    also reads the raw files of the laboratory projects; two parts saw
    the same rows of a sample exactly when their digests agree. The hash
    covers, child after child, the edges that its columns stand for, the
    shapes and types of its terms and target, and their bytes. The name
    of a child is left out: its edges name it, since every candidate
    edge enters one child and every child of a sample has one
    (``eqgraph.sample.Sample`` checks its recipe so), and two samples
    cannot differ in the name alone. That is checked here again, as the
    digest rests on it."""
    digest = hashlib.sha256()
    for child, part in sorted(sample.scorer.rows.items()):
        if not part.edges or not set(part.edges) <= set(child_edges(child)):
            raise ValueError(
                f"The rows of {child}_t stand for edges {part.edges}, not "
                f"for edges of {child}_t alone"
            )
        digest.update(
            f"{part.edges} {part.X.shape} {part.y.shape} {part.X.dtype.str} "
            f"{part.y.dtype.str}".encode()
        )
        digest.update(np.ascontiguousarray(part.X).tobytes())
        digest.update(np.ascontiguousarray(part.y).tobytes())
    return digest.hexdigest()[:16]


@dataclass(frozen=True, eq=False)
class ExactTarget:
    """The loss of one criterion on every graph of a sample, in the order of
    ``graphmh.all_masks``; pi ~ exp(-J), its edge marginals and the row
    of the true graph."""

    masks: np.ndarray
    losses: np.ndarray
    probabilities: np.ndarray
    marginals: np.ndarray
    truth: int

    @property
    def minimum(self):
        return float(self.losses.min())

    @property
    def best(self):
        """Graphs whose J ties the minimum."""
        return minimisers(self.losses)

    def rows(self, masks):
        return dag_rows(self.masks, masks)

    def loss_of(self, mask):
        return float(self.losses[self.rows(mask)[0]])

    def check(self, trace):
        """The losses a search saw must be those of the enumeration."""
        expected = self.losses[self.rows(trace.masks)]
        wrong = [not tied(a, b) for a, b in zip(trace.losses, expected)]
        if any(wrong):
            raise ValueError(
                f"The search loss differs from the enumeration on "
                f"{sum(wrong)} graphs"
            )


def exact_target(sample, criterion):
    """Every graph of the sample scored by ``criterion``."""
    masks = enumerated_dags(sample.space)
    if len(masks) != 1 << sample.space.size:
        raise ValueError("A bipartite graph cannot have a cycle")
    found = exhaustive_search(
        sample.space, sample.counted().loss(criterion), dags=masks
    )
    return ExactTarget(
        masks=masks,
        losses=found.population_losses,
        probabilities=found.probabilities,
        marginals=found.edge_probabilities,
        truth=int(dag_rows(masks, sample.truth)[0]),
    )


def check_minimiser(sample, exact, stored):
    """The build took the first graph of least J (``np.argmin``) as the
    minimiser; the rebuilt J must give the same graph."""
    first = exact.masks[int(np.argmin(exact.losses))]
    if not np.array_equal(sample.graph(first), stored):
        raise ValueError(
            "The rebuilt J has another minimiser than the collection"
        )


EXACT_MEASURES = (
    "minimum",
    "truth_loss",
    "truth_rank",
    "truth_probability",
    "minimisers",
    "unique",
    "among",
    "hamming",
)


def exact_values(sample, exact):
    """The truth against the enumeration. The rank counts the graphs of
    lower J than the truth, plus one; a graph that ties it is not lower.
    ``unique``: the truth is the only minimiser; ``hamming``: distance of
    the first minimiser to the truth."""
    best = exact.best
    truth_loss = float(exact.losses[exact.truth])
    lower = (exact.losses < truth_loss) & ~tied(exact.losses, truth_loss)
    first = exact.masks[int(np.argmin(exact.losses))]
    measures = {
        "minimum": exact.minimum,
        "truth_loss": truth_loss,
        "truth_rank": float(lower.sum() + 1),
        "truth_probability": float(exact.probabilities[exact.truth]),
        "minimisers": float(best.sum()),
        "unique": float(best[exact.truth] and best.sum() == 1),
        "among": float(best[exact.truth]),
        "hamming": structure_scores(sample.space, first, sample.truth)[
            "hamming"
        ],
    }
    return [measures[name] for name in EXACT_MEASURES], first


def budget(edges, config):
    """Distinct graphs a method may evaluate on a sample with ``edges``
    available edges: a share of all 2^edges graphs."""
    return max(1, int(config.budget_share * (1 << edges)))


def stream(config, task, purpose):
    """The random generator of one purpose for the sample of ``task``."""
    kind, index, base = task.key
    return np.random.default_rng(
        [config.seed, FAMILY_CODE, KINDS.index(kind), index, base]
        + [task.level, purpose]
    )


def starts(config, space, task):
    """The empty graph and random graphs, as many as the largest method
    needs; every method takes the first ones it needs."""
    rng = stream(config, task, STARTS)
    most = max(method.members for method in config.methods)
    return [space.empty()] + [
        random_dag(space, rng, config.start_probability)
        for _ in range(most - 1)
    ]


@dataclass
class Search:
    """One method on one sample: what it evaluated, its runner at the end,
    the proposals it made and the child fits and instabilities it needed.

    No time is kept: the enumeration fills the caches of the scorer before
    any search, so the seconds of a search would leave out the very
    regressions and bootstraps that ``fits`` and ``instabilities`` charge
    to it."""

    trace: object
    runner: object
    proposals: int
    fits: int
    instabilities: int


def run_search(method, sample, criterion, config, starting, rng):
    """One method on one sample with the runner of experiment 3, until it
    has evaluated the budget of distinct graphs or made ``cap`` times as
    many proposals. Every search call gets ``max_evaluations`` = B."""
    counted = sample.counted()
    tracker = Tracker(counted.loss(criterion), counted.computations)
    limit = budget(sample.space.size, config)
    runner = RUNNERS[method.kind](
        method,
        sample.space,
        tracker,
        rng,
        starting,
        Setting(counted, None, config.start_probability, limit),
    )
    proposals = 0
    while tracker.evaluations < limit and proposals < config.cap * limit:
        made = runner.advance()
        # A round may end in its first step when the budget ends there;
        # any other round without a proposal would never end.
        if made == 0 and tracker.evaluations < limit:
            raise RuntimeError(f"{method.name} made no proposal in a round")
        proposals += made
    trace = tracker.trace()
    if trace.evaluations > limit:
        raise RuntimeError(
            f"{method.name} evaluated {trace.evaluations} graphs with a "
            f"limit of {limit}"
        )
    return Search(
        trace=trace,
        runner=runner,
        proposals=proposals,
        fits=counted.fits,
        instabilities=counted.instabilities,
    )


MEASURES = (
    "evaluations",
    "capped",
    "proposals",
    "hit_evaluations",
    "hit_computations",
    "computations",
    "fits",
    "instabilities",
    "exact",
    "hamming",
    "precision",
    "recall",
    "distinct",
    "distance",
    "kept",
    "total_variation",
    # Graphs among the first B evaluated whose J ties the lowest of them.
    "chosen_ties",
    # Climbs of greedy search that reached a local minimum within the
    # budget; without one its population is the lowest graph it evaluated.
    "finished_climbs",
)


def chosen_graphs(kept, held, space, exact, size):
    """The graph of each rule in ``RULES``, as in experiment 2: the lowest
    computed J among the distinct held states (``lowest_loss`` over them
    in the order of their codes: of equal numbers the smallest code, of
    two J tied only up to rounding the smaller number), the most frequent
    kept state, the median probability graph of the kept states, and the
    lowest J among the ``size`` most frequent kept states; and how many
    distinct held states tie that lowest J (``tied``).
    A new chain holds its states after its start, burn-in included (the
    start is not among them), and keeps the states after the burn-in;
    retained states are both held and kept."""
    _, first = np.unique(exact.rows(held), return_index=True)
    held = held[first]
    losses = exact.losses[exact.rows(held)]
    best, _ = lowest_loss(held, losses)
    median, _ = median_probability_graph(space, kept)
    graphs = [
        best,
        most_frequent(kept)[0],
        median,
        shortlist(kept, exact.loss_of, size),
    ]
    return graphs, int(minimisers(losses).sum())


def sample_values(kept, held, sample, exact, config):
    """Rules, distance to pi and edge frequencies of sampled states. The
    rule "lowest loss" picks the truth only when no other held state ties
    its J: which of tied states it takes is an accident of rounding or of
    their codes (``chosen_graphs``), so a tie is no success
    (``lowest_ties`` counts the states)."""
    if not len(kept):
        raise ValueError("No state is left after the burn-in")
    chosen, ties = chosen_graphs(
        kept, held, sample.space, exact, config.shortlist
    )
    frequencies = np.bincount(
        exact.rows(kept), minlength=len(exact.losses)
    ) / len(kept)
    truth = np.array(sample.truth)
    right = [float(np.array_equal(graph, truth)) for graph in chosen]
    right[0] = float(right[0] == 1 and ties == 1)
    return {
        "rule_minimiser": [
            float(exact.best[exact.rows(graph)[0]]) for graph in chosen
        ],
        "rule_truth": right,
        "sample_edges": on_candidates(sample, kept.mean(axis=0)),
        "kept": float(len(kept)),
        "total_variation": total_variation(frequencies, exact.probabilities),
        "lowest_ties": float(ties),
    }


def on_candidates(sample, values):
    """Values of the available edges on all candidate edges, NaN for the
    edges the sample lacks."""
    found = np.full(CANDIDATES, np.nan)
    found[sample.available] = values
    return found


def retained(paths):
    """The states of chains kept as the laboratory 3 sampler of the build
    kept its draws (``eqgraph.targets.sample_targets``): of a path of n
    states after its start, the states from n burn_in / steps on, every
    ``thin``-th, chains one after the other. On a chain of the build's
    length these are exactly its stored draws. ``paths`` holds the path of
    each chain, None for a chain whose turn never came."""
    kept = [
        states[len(states) * LAB4.burn_in // LAB4.steps :: LAB4.thin]
        for states in paths
        if states is not None
    ]
    return np.concatenate(kept)


# The arrays of the comparison with the stored draws, which ``sample_values``
# fills under the names of the other tables.
RETAINED = {
    "rule_minimiser": "retained_minimiser",
    "rule_truth": "retained_truth",
    "sample_edges": "retained_edges",
    "kept": "retained_kept",
    "total_variation": "retained_total_variation",
    "lowest_ties": "retained_lowest_ties",
}


def retained_values(states, sample, exact, config):
    """``sample_values`` of states retained as the stored draws were, every
    rule on those states alone: the rule "lowest loss" too, since the
    stored draws hold nothing of the burn-in."""
    found = sample_values(states, states, sample, exact, config)
    return {RETAINED[name]: value for name, value in found.items()}


def compared_with_draws(method):
    """Whether the retained states of ``method`` are compared with the
    stored draws: a sampler of exp(-J), the distribution the laboratory 3
    sampler of the build sampled. A chain at another temperature samples
    exp(-J/T), so its distance to pi is not that of a sampler of pi."""
    return method.kind in SAMPLING_KINDS and method.temperature == 1


def method_values(method, sample, criterion, exact, config, starting, task):
    """Measures of one method on one sample by one criterion. The trace lists
    graphs in the order of their first evaluation, so its first B entries
    are what the method had seen at the budget: the first hit of a
    minimiser of J and the final choice are exact at B.

    The final choice is the graph of the lowest computed J among those B
    (``selection.lowest_loss``, ``np.argmin``): of graphs with equal
    numbers the first evaluated, but of two whose J tie only up to
    rounding (``tied``) the one with the smaller number, whichever came
    first. Its distances (``hamming``, ``precision``, ``recall``) are
    those of that graph. The count of graphs at the lowest J
    (``chosen_ties``) and the success (``exact``) go by the tolerance of
    ``tied`` instead: the choice is the truth only when no other of those
    graphs ties its J, since which of tied graphs has the smaller number
    is an accident of rounding.

    The states and the population are those after the last step,
    generation or climb that the budget let complete; greedy search with
    no finished climb (``finished_climbs``) has the lowest graph it
    evaluated as its population."""
    # Every criterion gets the same stream: the runs are paired.
    search = run_search(
        method,
        sample,
        criterion,
        config,
        starting,
        stream(config, task, SEARCH),
    )
    exact.check(search.trace)
    limit = budget(sample.space.size, config)
    seen = slice(0, limit)
    losses = search.trace.losses[seen]
    hits = np.flatnonzero(tied(losses, exact.minimum))
    choice, _ = lowest_loss(search.trace.masks[seen], losses)
    scores = structure_scores(sample.space, choice, sample.truth)
    ties = int(minimisers(losses).sum())
    population = search.runner.population()
    diversity = population_diversity(population)
    measures = {
        "evaluations": min(search.trace.evaluations, limit),
        "capped": float(search.trace.evaluations < limit),
        "proposals": search.proposals,
        # Never reached within the budget: censored at B + 1.
        "hit_evaluations": hits[0] + 1 if len(hits) else limit + 1,
        "hit_computations": search.trace.fits[hits[0]]
        if len(hits)
        else np.nan,
        "computations": search.trace.fits[seen][-1],
        "fits": search.fits,
        "instabilities": search.instabilities,
        "exact": float(scores["exact"] == 1 and ties == 1),
        "hamming": scores["hamming"],
        "precision": scores["orientation_precision"],
        "recall": scores["orientation_recall"],
        "distinct": diversity.distinct,
        "distance": diversity.mean_distance,
        "kept": np.nan,
        "total_variation": np.nan,
        "chosen_ties": ties,
        "finished_climbs": search.runner.finished
        if method.kind == "greedy"
        else np.nan,
    }
    found = {"final_edges": on_candidates(sample, population.mean(axis=0))}
    if method.kind in SAMPLING_KINDS:
        sampled = sample_values(
            search.runner.samples(config.burn_in),
            search.runner.samples(0.0),
            sample,
            exact,
            config,
        )
        measures.update(
            kept=sampled.pop("kept"),
            total_variation=sampled.pop("total_variation"),
        )
        found.update(sampled)
        # The stored chains sampled the J of the build, so only under it
        # is there something to compare the retained states with.
        if criterion.of_build and compared_with_draws(method):
            states = retained(search.runner.chain_samples(0.0))
            found.update(retained_values(states, sample, exact, config))
    found["measures"] = [float(measures[name]) for name in MEASURES]
    return found


# Absolute tolerance on the total variation of the stored draws to pi.
# Chains that sampled another criterion or option are off in the second
# or third decimal; a J that differs in its last digits (1e-9 to 1e-7
# nats, as another linear algebra library rounds) moves the distance by
# as much, more than a tie (``tied``) allows.
DRAWS_TOLERANCE = 1e-6


def check_draws_distance(distance, stored):
    """The total variation of the stored draws to pi of the rebuilt J,
    ``distance``, must be the one the collection stores, to within
    ``DRAWS_TOLERANCE``. A distance that is not finite is refused first,
    with its own cause: NaN would pass the comparison below, and an
    infinite one would fail it as if the chains had sampled another
    distribution."""
    distance, stored = float(distance), float(stored)
    if not (np.isfinite(distance) and np.isfinite(stored)):
        raise ValueError(
            "The total variation of the stored draws is not finite: "
            f"{distance!r} from pi of the rebuilt J, {stored!r} in the "
            "collection"
        )
    if abs(distance - stored) > DRAWS_TOLERANCE:
        raise ValueError(
            f"The stored draws are at total variation {distance!r} from pi "
            f"of the rebuilt J, the collection stores {stored!r}"
            ": the stored chains sampled another distribution"
        )


def stored_values(task, sample, exact, config):
    """The stored draws of the laboratory 3 sampler through the rules, on
    their own: they are the retained states of its chains.

    Their total variation to pi of the rebuilt J must be the one the
    collection stores (``check_draws_distance``): this checks that the
    rebuilt criterion is the distribution the stored chains sampled. The
    stored minimiser alone does not: two criteria with one minimiser can
    give the draws very different probabilities."""
    draws = np.asarray(task.draws, dtype=bool)
    if np.any(draws[:, ~sample.available]):
        raise ValueError("A stored draw has an edge the sample lacks")
    found = retained_values(draws[:, sample.available], sample, exact, config)
    check_draws_distance(
        found["retained_total_variation"], task.total_variation
    )
    return found


def row_names(config):
    """Methods, then the stored draws: the rows of the stored arrays."""
    return [method.name for method in config.methods] + [STORED_DRAWS]


def _layout(config):
    criteria, rows = len(config.criteria), len(row_names(config))
    return {
        "row": -1,
        "kind": "",
        "model": "",
        "base": -1,
        "level": -1,
        "alpha": np.nan,
        "part": -1,
        "group": -1,
        "edges": -1,
        "budget": -1,
        "available": np.zeros(CANDIDATES, dtype=bool),
        "truth": np.zeros(CANDIDATES, dtype=bool),
        "stored_found_minimiser": False,
        "sample_failed": False,
        "exact": np.full((criteria, len(EXACT_MEASURES)), np.nan),
        "exact_minimiser": np.zeros((criteria, CANDIDATES), dtype=bool),
        "exact_marginals": np.full((criteria, CANDIDATES), np.nan),
        "failed": np.zeros((criteria, rows), dtype=bool),
        "skipped": np.zeros((criteria, rows), dtype=bool),
        "measures": np.full((criteria, rows, len(MEASURES)), np.nan),
        "rule_minimiser": np.full((criteria, rows, len(RULES)), np.nan),
        "rule_truth": np.full((criteria, rows, len(RULES)), np.nan),
        "sample_edges": np.full((criteria, rows, CANDIDATES), np.nan),
        "lowest_ties": np.full((criteria, rows), np.nan),
        "final_edges": np.full((criteria, rows, CANDIDATES), np.nan),
        "retained_minimiser": np.full((criteria, rows, len(RULES)), np.nan),
        "retained_truth": np.full((criteria, rows, len(RULES)), np.nan),
        "retained_edges": np.full((criteria, rows, CANDIDATES), np.nan),
        "retained_kept": np.full((criteria, rows), np.nan),
        "retained_total_variation": np.full((criteria, rows), np.nan),
        "retained_lowest_ties": np.full((criteria, rows), np.nan),
    }


def checked_exact(sample, criterion, task):
    """The enumeration of ``criterion``, once J without its extra price
    has given the minimiser stored for the sample of ``task``."""
    plain = exact_target(sample, criterion.plain)
    check_minimiser(sample, plain, task.minimisers[criterion.weight])
    if criterion == criterion.plain:
        return plain
    return exact_target(sample, criterion)


def equations_task(config, task):
    """Enumeration, every method and the stored draws on one sample, by
    every criterion."""
    values = _layout(config)
    values.update(
        row=task.row,
        kind=task.kind,
        model=task.model,
        base=task.key[2],
        level=task.level,
        alpha=task.alpha,
        part=task.part,
        group=task.group,
        available=task.available,
        truth=task.truth,
        stored_found_minimiser=task.found_minimiser,
    )
    sample, cause = attempt(rebuild, task)
    if cause is not None:
        values["sample_failed"] = True
        values["failed"][:] = True
        failure = Failure(task.label, "sample", cause)
        return TaskResult(task.label, values, [failure])
    size = sample.space.size
    values.update(edges=size, budget=budget(size, config))
    starting = starts(config, sample.space, task)
    failures, refusals = [], []
    for number in range(len(config.criteria)):
        failed, refused = _criterion_values(
            config, task, sample, starting, number, values
        )
        failures += failed
        refusals += refused
    return TaskResult(task.label, values, failures, refusals)


def starting_graphs(method):
    """Graphs a method scores before its first move: every member of a
    population, the first start of chains that run one after another or
    of a climb."""
    return method.members if method.kind in POPULATION_KINDS else 1


def refusal(method, limit):
    """Why a method cannot run within the budget, or None. A method that
    cannot score one graph beyond its starting graphs never moves; the
    library refuses a budget below them."""
    needs = starting_graphs(method)
    if needs < limit:
        return None
    return f"B = {limit} leaves no graph beyond the {needs} starting graphs"


def _criterion_values(config, task, sample, starting, number, values):
    """Enumeration, methods and stored draws by criterion ``number``:
    fills its entries of ``values`` and returns the failures and the
    methods refused, each with the cause."""
    criterion = config.criteria[number]
    exact, cause = attempt(checked_exact, sample, criterion, task)
    if cause is not None:
        values["failed"][number] = True
        return [Failure(task.label, f"exact, {criterion.name}", cause)], []
    values["exact"][number], first = exact_values(sample, exact)
    values["exact_minimiser"][number] = sample.graph(first)
    values["exact_marginals"][number] = on_candidates(sample, exact.marginals)
    failures, refusals = [], []
    for column, method in enumerate(config.methods):
        variant = f"{method.name}, {criterion.name}"
        reason = refusal(method, values["budget"])
        if reason is not None:
            values["skipped"][number, column] = True
            refusals.append(Failure(task.label, variant, reason))
            continue
        found, cause = attempt(
            method_values,
            method,
            sample,
            criterion,
            exact,
            config,
            starting,
            task,
        )
        _store(values, number, column, found)
        if cause is not None:
            values["failed"][number, column] = True
            failures.append(Failure(task.label, variant, cause))
    column = len(config.methods)
    # The stored chains sampled the J of the build only.
    if not criterion.of_build:
        values["skipped"][number, column] = True
        return failures, refusals
    found, cause = attempt(stored_values, task, sample, exact, config)
    _store(values, number, column, found)
    if cause is not None:
        values["failed"][number, column] = True
        failures.append(
            Failure(task.label, f"{STORED_DRAWS}, {criterion.name}", cause)
        )
    return failures, refusals


def _store(values, number, column, found):
    for key, value in (found or {}).items():
        values[key][number, column] = value


def subset_tasks(config, stored):
    rows = config.rows if config.rows else draw_subset(stored, config)
    return [sample_task(stored, row) for row in rows]


def run_equations(config, workers, say=None):
    """Every sample of the subset: the stored arrays and a record with the
    failures."""
    stored = read_collection(config)
    tasks = subset_tasks(config, stored)
    results = run_tasks(partial(equations_task, config), tasks, workers, say)
    record = {
        "failures": failure_records(results),
        "refusals": failure_records(results, "refusals"),
        "rows": row_names(config),
        "rules": list(RULES),
        "exact_measures": list(EXACT_MEASURES),
        "measures": list(MEASURES),
    }
    return stack(results), record
