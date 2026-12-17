"""Search algorithms over graphs with one common result type.

Each algorithm needs only the candidate edges (an ``EdgeSpace``) and a
deterministic ``loss(mask) -> float``. Optional inputs are a proposal or
move weights built from instability values, a table of effect tests and
``fit_count``: a callable that returns how much work the owner of the loss
has done so far, such as ``DagScorer.fit_count`` (local fits) or
``DagScorer.computation_count`` (fits and instability evaluations).
Nothing here knows how a graph is scored.

Every result carries a ``Trace``: the graphs in the order of their first
evaluation, with their losses and the work done up to then, which is what
a plot of the best loss against evaluated graphs or local fits needs.
Samplers target pi_T(G) ~ exp(-loss(G) / T).

With ``max_evaluations`` = N a search evaluates at most N distinct graphs,
counted by its Tracker (a Tracker given as the loss counts the graphs it
had evaluated before the search too). The search stops at the first
request for a graph beyond the N: the step, generation or descent that
made the request is dropped, the result describes the search after the
last completed one and has ``budget_exhausted`` set, and the trace holds
the N graphs, those of the dropped part included. Each search says what
that leaves of its chains or populations. Up to the stop the run is the
run without a budget, so a run that never asks for more than N graphs is
the same, bit for bit.
"""

from contextlib import contextmanager
from dataclasses import dataclass, replace
from itertools import product

import numpy as np

from graphmh import Chain, gibbs_distribution, metropolis_hastings

from .graphs import all_dags, random_dag, repair_cycles
from .moves import DagProposal, LocallyBalancedProposal, neighbours

MUTATION = "mutation"
CROSSOVER = "crossover"
# Each node joins the exchanged set U of a crossover independently with this
# probability; the sampler and the exact kernel both use it.
CROSSOVER_NODE_SHARE = 0.5


def _packed(masks):
    """Rows of masks packed eight edges to a byte: compact, hashable keys."""
    return np.packbits(np.asarray(masks, dtype=bool), axis=-1)


def _positions(masks, name):
    """The position of every row of ``masks``, keyed by its packed bytes;
    the rows must be distinct."""
    position = {}
    for index, row in enumerate(_packed(masks)):
        earlier = position.setdefault(row.tobytes(), index)
        if earlier != index:
            raise ValueError(
                f"The {name} must be distinct: row {index} repeats row "
                f"{earlier}"
            )
    return position


class _BudgetExhausted(Exception):
    """A Tracker was asked for a graph beyond the budget of its search."""


def _check_budget(max_evaluations):
    if max_evaluations is not None and not (
        isinstance(max_evaluations, (int, np.integer)) and max_evaluations >= 1
    ):
        raise ValueError("max_evaluations must be None or a whole number >= 1")


class Tracker:
    """Memoised loss that records each graph at its first evaluation.

    Graphs are kept packed, eight edges to a byte, because a long run over
    many candidate edges evaluates hundreds of thousands of them.

    A search wraps its loss in a new Tracker unless the loss already is
    one; a Tracker it is given is used as it is. That is how the losses a
    proposal evaluates itself (``LocallyBalancedProposal``) are counted:
    give the proposal and the search the same Tracker, and the trace holds
    every graph either of them evaluated, together with whatever the
    Tracker had evaluated before the search began.
    """

    def __init__(self, loss, fit_count=None):
        self._loss = loss
        self._fit_count = fit_count
        self._start = fit_count() if fit_count is not None else 0
        self._size = None
        self._values = {}
        self._fits = []
        self._limit = None

    @property
    def evaluations(self):
        return len(self._values)

    @contextmanager
    def _budget(self, limit):
        """Inside the block, refuse every graph beyond ``limit`` distinct
        evaluations; None leaves the Tracker as it is."""
        previous = self._limit
        if limit is not None:
            self._limit = limit
        try:
            yield
        finally:
            self._limit = previous

    def _key(self, mask):
        mask = np.asarray(mask, dtype=bool)
        if self._size is None and mask.ndim == 1:
            self._size = len(mask)
        # Packing pads the last byte with zeros, so masks of different
        # lengths could share a key: the first mask fixes the length.
        if mask.shape != (self._size,):
            raise ValueError(f"A mask is one row of {self._size} entries")
        return mask, np.packbits(mask).tobytes()

    def __call__(self, mask):
        mask, key = self._key(mask)
        value = self._values.get(key)
        if value is None:
            if self._limit is not None and len(self._values) >= self._limit:
                raise _BudgetExhausted
            graph = tuple(mask.tolist())
            value = float(self._loss(graph))
            if not np.isfinite(value):
                raise ValueError(f"Loss of graph {graph} is not finite")
            self._values[key] = value
            if self._fit_count is not None:
                self._fits.append(self._fit_count() - self._start)
        return value

    def trace(self):
        count = len(self._values)
        size = 0 if self._size is None else self._size
        if count and size:
            packed = np.frombuffer(b"".join(self._values), dtype=np.uint8)
            masks = np.unpackbits(
                packed.reshape(count, -1), axis=1, count=size
            ).astype(bool)
        else:
            masks = np.zeros((count, size), dtype=bool)
        fits = None if self._fit_count is None else np.array(self._fits)
        return Trace(
            masks=masks,
            losses=np.fromiter(self._values.values(), float, count=count),
            fits=fits,
        )


def _tracker(loss, fit_count):
    if isinstance(loss, Tracker):
        if fit_count is not None:
            raise ValueError(
                "A Tracker given as the loss counts the work itself: give "
                "fit_count to the Tracker"
            )
        return loss
    return Tracker(loss, fit_count)


def _check_proposal(proposal, tracker):
    """A proposal that evaluates graphs itself must do it through the
    Tracker of the search: through any other callable its evaluations
    escape the trace and the budget (one step from the empty graph on three
    nodes scores 11 graphs, the two neighbourhoods, and traces 2)."""
    if isinstance(proposal, LocallyBalancedProposal) and (
        proposal.loss is not tracker
    ):
        raise ValueError(
            f"The {type(proposal).__name__} evaluates graphs through "
            f"{proposal.loss!r}, not through the Tracker of the search: "
            "give the proposal a Tracker and the search the same Tracker as "
            "its loss"
        )


@dataclass(frozen=True, eq=False)
class Trace:
    """Graphs in the order of their first evaluation and their losses;
    ``fits[k]``: local fits made up to and including graph k (None when
    the search was given no counter)."""

    masks: np.ndarray
    losses: np.ndarray
    fits: np.ndarray | None

    @property
    def evaluations(self):
        return len(self.losses)

    def best_so_far(self):
        return np.minimum.accumulate(self.losses)

    @property
    def best(self):
        """Lowest-loss graph; the first one evaluated among equals."""
        index = int(np.argmin(self.losses))
        return tuple(self.masks[index].tolist()), float(self.losses[index])


@dataclass(frozen=True, eq=False)
class PopulationHistory:
    """Members after every step of population MH, ``states`` (T+1, P, K)
    and ``losses`` (T+1, P), with the kind of each step and its outcome."""

    states: np.ndarray
    losses: np.ndarray
    moves: np.ndarray
    accepted: np.ndarray


@dataclass(frozen=True, eq=False)
class GenerationHistory:
    """Population of a genetic algorithm after every generation:
    ``masks[g]`` (P_g, K) and ``losses[g]`` (P_g,) in increasing loss,
    g = 0 being the starting population.

    P_g can fall below the population size: ``distinct`` removes copies,
    and without elitism fewer candidates than places may be acyclic.
    """

    masks: tuple
    losses: tuple

    @property
    def generations(self):
        return len(self.masks) - 1


@dataclass(frozen=True, eq=False)
class SearchResult:
    """What a search evaluated and what it ended with.

    ``population`` (rows are masks) and ``population_losses`` are the
    final graphs: all DAGs for the exhaustive search, the last state of
    each chain for MH, the members for population MH and the genetic
    algorithms, the local minima for greedy search. ``history`` is a
    ``PopulationHistory`` for population MH and a ``GenerationHistory``
    for the genetic algorithms. ``budget_exhausted`` says that
    ``max_evaluations`` stopped the search. The genetic algorithms count
    ``cyclic_candidates``, the cyclic children or candidates (dropped, or
    repaired with ``repair=True``), and ``empty_generations``, those in
    which none was acyclic, so that the previous graphs were kept. Fields
    that belong to other methods are empty or None.
    """

    method: str
    trace: Trace
    population: np.ndarray
    population_losses: np.ndarray
    chains: tuple = ()
    history: PopulationHistory | GenerationHistory | None = None
    generation_best: np.ndarray | None = None
    probabilities: np.ndarray | None = None
    edge_probabilities: np.ndarray | None = None
    budget_exhausted: bool = False
    cyclic_candidates: int | None = None
    empty_generations: int | None = None

    @property
    def best(self):
        """The graph of lowest loss among those evaluated, with its loss.

        Evaluated is more than visited: a locally balanced proposal scores
        neighbours that no chain enters, and a Tracker given as the loss
        brings the graphs it held before the search. The loss is the one
        the search was given, a prior included when the caller passed a
        penalised loss.
        """
        return self.trace.best


def _check_temperature(temperature):
    if not (np.isfinite(temperature) and temperature > 0):
        raise ValueError("The temperature must be positive and finite")


def _result(method, tracker, population, **specific):
    population = np.array(population, dtype=bool)
    return SearchResult(
        method=method,
        trace=tracker.trace(),
        population=population,
        population_losses=np.array([tracker(mask) for mask in population]),
        **specific,
    )


def exhaustive_search(space, loss, temperature=1.0, dags=None, fit_count=None):
    """Loss of every DAG, the exact target pi_T and its edge marginals.

    ``dags`` can pass a list from ``all_dags`` that was enumerated once.
    pi_T is normalised over its rows, so they must be distinct DAGs: a
    repeated row would count its graph twice, a cyclic one take mass from
    the DAGs.
    """
    _check_temperature(temperature)
    if dags is None:
        dags = all_dags(space)
    else:
        dags = np.asarray(dags, dtype=bool)
        if dags.ndim != 2 or dags.shape[1] != space.size:
            raise ValueError(
                f"The DAGs are rows of {space.size} entries, not an array "
                f"of shape {dags.shape}"
            )
        cyclic = np.flatnonzero(~space.is_acyclic(dags))
        if len(cyclic):
            raise ValueError(f"Row {cyclic[0]} of the DAGs is cyclic")
        _positions(dags, "DAGs")
    tracker = _tracker(loss, fit_count)
    losses = np.array([tracker(mask) for mask in dags.tolist()])
    probabilities = gibbs_distribution(losses / temperature)
    return SearchResult(
        method="exhaustive",
        trace=tracker.trace(),
        population=dags,
        population_losses=losses,
        probabilities=probabilities,
        edge_probabilities=probabilities @ dags,
    )


def state_frequencies(states, graphs):
    """Share of the sampled ``states`` (rows are masks) in each of the
    distinct ``graphs``; every state must be one of them."""
    graphs = np.asarray(graphs, dtype=bool)
    states = np.asarray(states, dtype=bool)
    if graphs.ndim != 2 or states.ndim != 2:
        raise ValueError("States and graphs are arrays of masks")
    if graphs.shape[1] != states.shape[1]:
        raise ValueError("States and graphs must have the same edges")
    if not len(states):
        raise ValueError(
            "The states are empty: an empty sample has no frequencies"
        )
    position = _positions(graphs, "graphs")
    counts = np.zeros(len(graphs))
    for row in _packed(states):
        index = position.get(row.tobytes())
        if index is None:
            raise ValueError("A sampled graph is not in the list")
        counts[index] += 1
    return counts / len(states)


def mh_search(
    space,
    loss,
    proposal,
    starts,
    steps,
    rng,
    temperature=1.0,
    fit_count=None,
    max_evaluations=None,
):
    """Metropolis-Hastings chains, one per start, sharing one loss.

    ``proposal`` is a ``DagProposal`` for the space of DAGs, or a
    ``graphmh.Proposal`` for all directed graphs (then give the loss a soft
    acyclicity prior). The chains keep the untempered loss of each state;
    their ``log_ratio`` is the tempered log acceptance ratio.

    The chains run one after another. With ``max_evaluations`` the chain
    that asks for a graph beyond the budget ends after its last completed
    step, possibly at its start, and the chains after it do not run:
    ``chains`` holds the chains that started, in the order of their
    starts, the last one possibly with fewer than ``steps`` + 1 states, and
    ``population`` their last states. Their states can be pooled for the
    selection rules as they are. To share a budget evenly among chains,
    run them in short rounds.

    ``max_evaluations`` counts distinct graphs, not proposals: a chain that
    keeps proposing graphs evaluated before makes all its ``steps``
    without coming nearer to it. A cap on the proposals of a run, like the
    interleaving of chains, is left to the caller.
    """
    _check_temperature(temperature)
    _check_budget(max_evaluations)
    if len(starts) == 0:
        raise ValueError("Give at least one starting graph")
    tracker = _tracker(loss, fit_count)
    _check_proposal(proposal, tracker)

    def tempered(mask):
        return tracker(mask) / temperature

    chains = []
    exhausted = False
    with tracker._budget(max_evaluations):
        for start in starts:
            if max_evaluations is None:
                chain = metropolis_hastings(
                    tempered, proposal, start, steps, rng
                )
            else:
                chain, exhausted = _limited_chain(
                    tempered, proposal, start, steps, rng
                )
            if chain is not None:
                losses = np.array([tracker(state) for state in chain.states])
                chains.append(replace(chain, losses=losses))
            if exhausted:
                break
    if not chains:
        raise ValueError("The budget ends before the first chain can start")
    return _result(
        "mh",
        tracker,
        [chain.states[-1] for chain in chains],
        chains=tuple(chains),
        budget_exhausted=exhausted,
    )


def _limited_chain(loss, proposal, start, steps, rng):
    """(chain, stopped) for a chain made one step at a time, so that a step
    stopped by the budget leaves the steps before it; the chain is None
    when even its start is beyond the budget. A call of
    ``metropolis_hastings`` per step draws the same numbers as one call for
    all the steps."""
    try:
        first = metropolis_hastings(loss, proposal, start, 0, rng)
    except _BudgetExhausted:
        return None, True
    size = first.states.shape[1]
    states = np.empty((steps + 1, size), dtype=bool)
    losses = np.empty(steps + 1)
    proposed = np.empty((steps, size), dtype=bool)
    accepted = np.zeros(steps, dtype=bool)
    log_ratio = np.zeros(steps)
    states[0], losses[0] = first.states[0], first.losses[0]
    done = 0
    while done < steps:
        try:
            step = metropolis_hastings(loss, proposal, states[done], 1, rng)
        except _BudgetExhausted:
            break
        states[done + 1], losses[done + 1] = step.states[1], step.losses[1]
        proposed[done], accepted[done] = step.proposed[0], step.accepted[0]
        log_ratio[done] = step.log_ratio[0]
        done += 1
    chain = Chain(
        states[: done + 1],
        losses[: done + 1],
        proposed[:done],
        accepted[:done],
        log_ratio[:done],
    )
    return chain, done < steps


def swap_parents(space, first, second, nodes):
    """Exchange the parent sets of the nodes marked in ``nodes`` (a boolean
    vector over the nodes) between two graphs.

    The parent set of node i is the set of edges with child i, so the swap
    exchanges exactly those entries of the two masks.
    """
    first = np.array(first, dtype=bool)
    second = np.array(second, dtype=bool)
    nodes = np.asarray(nodes, dtype=bool)
    if nodes.shape != (space.node_count,):
        raise ValueError("Mark the exchanged nodes with one flag per node")
    exchanged = nodes[space.edge_children]
    child_first = np.where(exchanged, second, first)
    child_second = np.where(exchanged, first, second)
    return tuple(child_first.tolist()), tuple(child_second.tolist())


def crossover_log_ratio(
    space, loss, first, second, child_first, child_second, acyclic=True
):
    """Log acceptance ratio of a crossover for the target prod_p pi(G_p).

    The proposal is symmetric: the same pair of members and the same node
    set undo the swap, and they are drawn with the same probability in
    both directions. The ratio is therefore pi(G1') pi(G2') / (pi(G1)
    pi(G2)), with ``loss`` already divided by the temperature. On the space
    of DAGs a cyclic child has pi = 0 and the move is rejected.

    For a decomposable score with a modular prior (a sum over nodes of a
    function of the node's parent set) the swap only moves terms between
    the two members, so the ratio is 1: every acyclic crossover is accepted.
    """
    if acyclic and not np.all(
        space.is_acyclic(np.array([child_first, child_second]))
    ):
        return -np.inf
    return loss(first) + loss(second) - loss(child_first) - loss(child_second)


def crossover_transition_matrix(
    space, loss, states, temperature=1.0, acyclic=True
):
    """Exact kernel of one crossover step for a population of two members.

    Rows and columns are the pairs (G1, G2) of graphs from ``states``,
    numbered first * len(states) + second. The kernel is built from
    ``swap_parents`` and ``crossover_log_ratio``, which the sampler uses,
    over all 2^n node sets with their probabilities.
    """
    _check_temperature(temperature)
    states = [tuple(bool(value) for value in state) for state in states]
    position = {state: index for index, state in enumerate(states)}
    size = len(states)
    node_sets = [
        np.array(flags)
        for flags in product((False, True), repeat=space.node_count)
    ]
    weights = [
        CROSSOVER_NODE_SHARE ** flags.sum()
        * (1 - CROSSOVER_NODE_SHARE) ** (len(flags) - flags.sum())
        for flags in node_sets
    ]

    def tempered(mask):
        value = float(loss(mask))
        # min(0, NaN) is 0, so a NaN ratio would pass for a sure move, and
        # an infinite loss for a cyclic child.
        if not np.isfinite(value):
            raise ValueError(f"Loss of graph {mask} is not finite")
        return value / temperature

    matrix = np.zeros((size * size, size * size))
    for row, (first, second) in enumerate(product(states, repeat=2)):
        for nodes, weight in zip(node_sets, weights):
            children = swap_parents(space, first, second, nodes)
            if children == (first, second):
                continue
            ratio = crossover_log_ratio(
                space, tempered, first, second, *children, acyclic=acyclic
            )
            if ratio == -np.inf:
                continue
            if children[0] not in position or children[1] not in position:
                raise ValueError("A crossover leaves the given states")
            column = position[children[0]] * size + position[children[1]]
            matrix[row, column] += weight * np.exp(min(0.0, ratio))
        matrix[row, row] = 1.0 - matrix[row].sum()
    return matrix


def population_mh_search(
    space,
    loss,
    proposal,
    starts,
    steps,
    rng,
    crossover_probability=0.2,
    temperature=1.0,
    acyclic=True,
    fit_count=None,
    max_evaluations=None,
):
    """Metropolis-Hastings on a population: MH working as a genetic
    algorithm with a known stationary distribution, prod_p pi_T(G_p).

    Each step is, with ``crossover_probability``, a crossover: two members
    drawn without replacement exchange the parent sets of a random node
    set, accepted by ``crossover_log_ratio``. Otherwise it is a mutation:
    one MH step of a uniformly chosen member with ``proposal``. Both
    kernels leave the product target invariant, so their mixture does too,
    and every member is a sample of pi_T. With ``acyclic`` the target lives
    on DAGs, and a mutation that proposes a cyclic graph raises before the
    graph is evaluated.

    With ``max_evaluations`` the step that asks for a graph beyond the
    budget is dropped and the search ends: ``history`` holds the completed
    steps and ``population`` the members after the last of them. The
    budget counts distinct graphs, not steps, so a cap on the steps of a
    run is left to the caller, as in ``mh_search``.
    """
    _check_temperature(temperature)
    _check_budget(max_evaluations)
    if not 0 <= crossover_probability <= 1:
        raise ValueError("The crossover probability must lie in [0, 1]")
    members = [tuple(bool(value) for value in start) for start in starts]
    if not members:
        raise ValueError("Give at least one starting graph")
    if crossover_probability > 0 and len(members) < 2:
        raise ValueError("A crossover needs at least two members")
    if acyclic and not np.all(space.is_acyclic(np.array(members))):
        raise ValueError("Members must start acyclic")
    tracker = _tracker(loss, fit_count)
    _check_proposal(proposal, tracker)
    # A DagProposal over this space moves to acyclic neighbours only
    # (moves.neighbours), and checking its every mutation cost 6 to 8 % of
    # a 10-node run with the profile loss. A subclass can override
    # ``distribution``, so it is checked, as is any other proposal.
    checked = acyclic and not (
        type(proposal) is DagProposal and proposal.space == space
    )

    def tempered(mask):
        return tracker(mask) / temperature

    states = np.empty((steps + 1, len(members), space.size), dtype=bool)
    losses = np.empty((steps + 1, len(members)))
    kinds = np.empty(steps, dtype=object)
    accepted = np.zeros(steps, dtype=bool)
    states[0] = members
    done, exhausted = steps, False
    with tracker._budget(max_evaluations):
        try:
            losses[0] = [tracker(member) for member in members]
        except _BudgetExhausted:
            raise ValueError("The budget ends before the members are scored")
        for step in range(steps):
            try:
                _population_step(
                    space,
                    tempered,
                    proposal,
                    members,
                    rng,
                    crossover_probability,
                    acyclic,
                    checked,
                    step,
                    kinds,
                    accepted,
                )
            except _BudgetExhausted:
                done, exhausted = step, True
                break
            states[step + 1] = members
            losses[step + 1] = [tracker(member) for member in members]
    history = PopulationHistory(
        states[: done + 1], losses[: done + 1], kinds[:done], accepted[:done]
    )
    return _result(
        "population_mh",
        tracker,
        members,
        history=history,
        budget_exhausted=exhausted,
    )


def _population_step(
    space,
    tempered,
    proposal,
    members,
    rng,
    crossover_probability,
    acyclic,
    checked,
    step,
    kinds,
    accepted,
):
    """One step of population MH; ``members`` changes only once the step
    has evaluated every graph it needs. ``checked``: whether a mutation
    must be checked for a cyclic proposal."""
    if rng.random() < crossover_probability:
        kinds[step] = CROSSOVER
        pair = rng.choice(len(members), size=2, replace=False)
        nodes = rng.random(space.node_count) < CROSSOVER_NODE_SHARE
        parents = [members[index] for index in pair]
        children = swap_parents(space, *parents, nodes)
        ratio = crossover_log_ratio(
            space, tempered, *parents, *children, acyclic=acyclic
        )
        if np.log(rng.uniform()) < ratio:
            accepted[step] = True
            for index, child in zip(pair, children):
                members[index] = child
    else:
        kinds[step] = MUTATION
        member = int(rng.integers(len(members)))
        loss = tempered
        if checked:
            loss = _refusing_cycles(space, tempered, proposal, members[member])
        chain = metropolis_hastings(loss, proposal, members[member], 1, rng)
        accepted[step] = chain.accepted[0]
        members[member] = tuple(chain.states[1].tolist())


def _refusing_cycles(space, loss, proposal, member):
    """``loss`` for one mutation of ``member`` that raises for a cyclic
    graph instead of evaluating it.

    A proposal over all directed graphs, such as graphmh.Proposal, proposes
    cyclic graphs. On DAGs they have pi = 0 and must be rejected, but the
    loss gives them a finite value and MH can accept one; so the first one
    proposed raises, accepted or not. It raises before the loss sees it:
    once in the Tracker, which a later search can share, a cyclic graph
    could become that search's best. ``member``, acyclic, is not checked
    again.
    """

    def checked(mask):
        if mask != member and not space.is_acyclic(mask):
            graph = tuple(bool(value) for value in mask)
            raise ValueError(
                f"The mutation proposal {type(proposal).__name__} proposed "
                f"the cyclic graph {graph} in a search on DAGs "
                "(acyclic=True): give a proposal over DAGs, such as a "
                "DagProposal over the space of the search"
            )
        return loss(mask)

    return checked


def _starting_population(space, size, rng, starts, probability):
    if starts is None:
        return [random_dag(space, rng, probability) for _ in range(size)]
    members = [tuple(bool(value) for value in start) for start in starts]
    if not members:
        raise ValueError("Give at least one starting graph")
    if not np.all(space.is_acyclic(np.array(members))):
        raise ValueError("Starting graphs must be acyclic")
    return members


def _survivors(tracker, pool, size, distinct=True):
    """The ``size`` graphs of lowest loss, distinct ones if ``distinct``;
    the earlier one in the pool wins a tie, so parents beat equal
    children."""
    if distinct:
        pool = list(dict.fromkeys(pool))
    ranked = sorted(range(len(pool)), key=lambda k: tracker(pool[k]))
    return [pool[k] for k in ranked[:size]]


def _first_survivors(tracker, population, size, distinct):
    try:
        return _survivors(tracker, population, size, distinct)
    except _BudgetExhausted:
        raise ValueError("The budget ends before the start is scored")


def _acyclic_candidates(space, candidates, rng, repair):
    """The acyclic candidates in their order, each cyclic one dropped or
    repaired by ``repair_cycles``, and the number of cyclic ones."""
    acyclic = space.is_acyclic(np.array(candidates))
    if repair:
        kept = [
            graph if keep else repair_cycles(space, graph, rng)
            for graph, keep in zip(candidates, acyclic)
        ]
    else:
        kept = [graph for graph, keep in zip(candidates, acyclic) if keep]
    return kept, int(np.sum(~acyclic))


class _Generations:
    """Collects the population after every generation."""

    def __init__(self, tracker):
        self._tracker = tracker
        self.masks = []
        self.losses = []
        self.best = []

    def add(self, population):
        losses = np.array([self._tracker(member) for member in population])
        self.masks.append(
            np.array(population, dtype=bool).reshape(len(population), -1)
        )
        self.losses.append(losses)
        # Survivors come sorted by loss, so the first one is the best.
        self.best.append(float(losses[0]))

    def history(self):
        return GenerationHistory(tuple(self.masks), tuple(self.losses))


def genetic_crossover_search(
    space,
    loss,
    population_size,
    inversions,
    generations,
    rng,
    starts=None,
    start_probability=0.5,
    fit_count=None,
    distinct=True,
    repair=False,
    max_evaluations=None,
):
    """Genetic algorithm with one-point crossover and inversions.

    The "genetic sampling algorithm" of the text on DAG likelihood: P/2
    times take two uniformly random members (with replacement), cut both
    at a random position v in 1..K-1 and exchange the tails, then invert the
    same Q distinct random positions in both children; evaluate, and keep
    the best P graphs of parents and children. A cyclic child is dropped
    before evaluation, so a cyclic graph is never kept; with
    ``repair=True`` it is repaired instead by ``graphs.repair_cycles``,
    which deletes edges on directed cycles at random until it is acyclic
    (Larrañaga et al., 1996).

    ``distinct=True`` keeps the best P distinct graphs, so copies never
    fill the population. ``distinct=False`` keeps the best P vectors as
    the text does, copies included, which lets the population collapse
    onto a few graphs and stagnate. ``generation_best[g]`` is the best loss
    after generation g (g = 0 is the starting population) and ``history``
    the population after each generation.

    With ``max_evaluations`` the generation that asks for a graph beyond
    the budget is dropped and the search ends: ``history``,
    ``generation_best`` and the counts cover the completed generations,
    ``population`` is the last of them, and the children scored in the
    dropped generation are in the trace only. The budget counts distinct
    graphs, not children: a population whose children were all evaluated
    before makes all its ``generations`` without coming nearer to it. A
    cap on the children made is left to the caller.
    """
    if space.size < 2:
        raise ValueError("A one-point crossover needs two or more edges")
    if not 0 <= inversions <= space.size:
        raise ValueError("Invert between 0 and K positions")
    if population_size < 2:
        raise ValueError("A population needs two or more members")
    _check_budget(max_evaluations)
    tracker = _tracker(loss, fit_count)
    population = _starting_population(
        space, population_size, rng, starts, start_probability
    )
    cyclic = empty = 0
    exhausted = False
    with tracker._budget(max_evaluations):
        population = _first_survivors(
            tracker, population, population_size, distinct
        )
        record = _Generations(tracker)
        record.add(population)
        for _ in range(generations):
            children = []
            for _ in range(population_size // 2):
                first, second = (
                    population[k]
                    for k in rng.integers(len(population), size=2)
                )
                cut = int(rng.integers(1, space.size))
                positions = rng.choice(
                    space.size, size=inversions, replace=False
                )
                for child in (
                    first[:cut] + second[cut:],
                    second[:cut] + first[cut:],
                ):
                    child = np.array(child)
                    child[positions] = ~child[positions]
                    children.append(tuple(child.tolist()))
            fresh, found = _acyclic_candidates(space, children, rng, repair)
            try:
                population = _survivors(
                    tracker, population + fresh, population_size, distinct
                )
            except _BudgetExhausted:
                exhausted = True
                break
            record.add(population)
            cyclic += found
            empty += not fresh
    return _result(
        "genetic_crossover",
        tracker,
        population,
        generation_best=np.array(record.best),
        history=record.history(),
        budget_exhausted=exhausted,
        cyclic_candidates=cyclic,
        empty_generations=empty,
    )


def _diffuse(space, mask, rng, rates, edge_probabilities, tested):
    """One candidate from one graph by the four moves of the diffusion
    algorithm, applied in turn."""
    inheritance, prior, testing, complexity = rates
    graph = np.array(mask, dtype=bool)
    for node in range(space.node_count):
        if rng.random() < inheritance:
            absent = np.flatnonzero((space.edge_children == node) & ~graph)
            if absent.size:
                graph[rng.choice(absent)] = True
    if edge_probabilities is not None:
        redraw = rng.random(space.size) < prior
        graph[redraw] = (rng.random(space.size) < edge_probabilities)[redraw]
    if tested is not None:
        graph[tested & (rng.random(space.size) < testing)] = True
    graph ^= rng.random(space.size) < complexity
    return tuple(graph.tolist())


def genetic_diffusion_search(
    space,
    loss,
    kept,
    candidates,
    generations,
    rng,
    inheritance=0.1,
    prior=0.1,
    testing=0.1,
    complexity=0.05,
    edge_probabilities=None,
    effects=None,
    starts=None,
    start_probability=0.5,
    fit_count=None,
    distinct=True,
    elitist=True,
    repair=False,
    max_evaluations=None,
):
    """Genetic version of the diffusion algorithm: four moves, no crossover.

    Each generation makes ``candidates`` graphs, candidate c from kept
    graph c mod K, with the moves of the text on linear diffusion applied
    entry by entry with small probabilities:

    * inheritance (``inheritance``): each node gets one random absent
      candidate parent;
    * prior (``prior``, only with ``edge_probabilities``): an entry is
      redrawn from its edge probability;
    * testing (``testing``, only with ``effects``): an entry whose effect
      test is significant (``effects[parent, child]``) is set to 1;
    * complexity (``complexity``): an entry is inverted.

    Acyclic candidates are evaluated; cyclic ones are dropped, or repaired
    with ``repair=True``, as in ``genetic_crossover_search``. With
    ``elitist=True`` the best ``kept`` graphs among the candidates and the
    current population survive, so the best loss never grows.
    ``elitist=False`` keeps the best ``kept`` candidates only, as the text
    does; then the best loss can grow from one generation to the next, and
    ``generation_best`` shows it. A generation without an acyclic candidate
    keeps the previous graphs in both cases; ``empty_generations`` counts
    such generations. ``distinct``, ``history``, ``max_evaluations`` and
    the cap on the candidates made as in ``genetic_crossover_search``.
    """
    rates = (inheritance, prior, testing, complexity)
    if not all(0 <= rate <= 1 for rate in rates):
        raise ValueError("Move probabilities must lie in [0, 1]")
    if kept < 1 or candidates < 1:
        raise ValueError("Keep at least one graph and make one candidate")
    if edge_probabilities is not None:
        edge_probabilities = np.asarray(edge_probabilities, dtype=float)
        if edge_probabilities.shape != (space.size,):
            raise ValueError("One edge probability per candidate edge")
        # A draw u < p makes NaN an absent edge and 1.3 a present one.
        outside = np.flatnonzero(
            ~((edge_probabilities >= 0) & (edge_probabilities <= 1))
        )
        if len(outside):
            raise ValueError(
                f"The probability of edge {outside[0]} is "
                f"{edge_probabilities[outside[0]]}, not one in [0, 1]"
            )
    tested = None
    if effects is not None:
        effects = np.asarray(effects, dtype=bool)
        if effects.shape != (space.node_count, space.node_count):
            raise ValueError("Effects must be an n x n table")
        tested = effects[space.edge_parents, space.edge_children]
    _check_budget(max_evaluations)
    tracker = _tracker(loss, fit_count)
    population = _starting_population(
        space, kept, rng, starts, start_probability
    )
    cyclic = empty = 0
    exhausted = False
    with tracker._budget(max_evaluations):
        population = _first_survivors(tracker, population, kept, distinct)
        record = _Generations(tracker)
        record.add(population)
        for _ in range(generations):
            made = [
                _diffuse(
                    space,
                    population[index % len(population)],
                    rng,
                    rates,
                    edge_probabilities,
                    tested,
                )
                for index in range(candidates)
            ]
            fresh, found = _acyclic_candidates(space, made, rng, repair)
            # Without an acyclic candidate even the text-faithful variant
            # has nothing new to keep, so the previous graphs stay.
            pool = population + fresh if elitist or not fresh else fresh
            try:
                population = _survivors(tracker, pool, kept, distinct)
            except _BudgetExhausted:
                exhausted = True
                break
            record.add(population)
            cyclic += found
            empty += not fresh
    return _result(
        "genetic_diffusion",
        tracker,
        population,
        generation_best=np.array(record.best),
        history=record.history(),
        budget_exhausted=exhausted,
        cyclic_candidates=cyclic,
        empty_generations=empty,
    )


def greedy_search(
    space,
    loss,
    start=None,
    restarts=0,
    rng=None,
    start_probability=0.5,
    fit_count=None,
    max_evaluations=None,
):
    """Best-improvement hill climbing over additions, deletions and
    reversals of edges.

    From ``start`` (the empty graph by default), and then from ``restarts``
    random DAGs, move to the best neighbour while it is strictly better.
    ``population`` holds the local minima reached.

    With ``max_evaluations`` the descent that asks for a graph beyond the
    budget stops where it stands and no further descent starts:
    ``population`` then ends with the graph that descent had reached,
    which need not be a local minimum (nothing, if even its start was
    beyond the budget).
    """
    if restarts and rng is None:
        raise ValueError("Random restarts need a random generator")
    _check_budget(max_evaluations)
    tracker = _tracker(loss, fit_count)
    first = space.empty() if start is None else tuple(bool(v) for v in start)
    minima = []
    exhausted = False
    with tracker._budget(max_evaluations):
        for attempt in range(restarts + 1):
            if attempt == 0:
                current = first
            else:
                current = random_dag(space, rng, start_probability)
            reached = None
            try:
                while True:
                    value = tracker(current)
                    reached = current
                    options = [
                        move.graph for move in neighbours(space, current)
                    ]
                    best = min(options, key=tracker) if options else current
                    if not tracker(best) < value:
                        break
                    current = best
            except _BudgetExhausted:
                exhausted = True
                if reached is not None:
                    minima.append(reached)
                break
            minima.append(current)
    if not minima:
        raise ValueError("The budget ends before the first descent can start")
    return _result("greedy", tracker, minima, budget_exhausted=exhausted)
