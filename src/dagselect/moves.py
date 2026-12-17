"""Structure moves over DAGs: add, delete or reverse one candidate edge.

``neighbours`` lists the acyclic graphs one move away from a DAG.
``DagProposal`` turns them into a proposal q(G' | G) with the
``distribution(mask)`` interface of ``graphmh.Proposal``, so that
``graphmh.metropolis_hastings``, ``log_acceptance_ratio`` and
``transition_matrix`` use it unchanged. ``LocallyBalancedProposal`` is the
same proposal with weights taken from the target itself.

Every neighbour comes from exactly one move: an addition or a deletion
changes one entry of the mask, a reversal two (j -> i off, i -> j on), and
two moves of the same kind change different entries. The support of q is
symmetric: an addition is undone by a deletion, which never creates a
cycle, and a reversal by the reversal back to the original DAG.

This module needs only an ``EdgeSpace`` and callables; it does not know
how a graph is scored.
"""

from collections import OrderedDict
from dataclasses import dataclass

import numpy as np

ADDITION = "addition"
DELETION = "deletion"
REVERSAL = "reversal"
# Distributions a proposal keeps. A chain needs those of its current and of
# its proposed graph at every step; older ones only save recomputation, and
# at 90 candidate edges each takes about 70 KiB.
CACHE_SIZE = 1024
# Locally balanced weights more than this many e-folds below the largest
# weight of their neighbourhood are raised to that level.
LOG_WEIGHT_RANGE = 700.0


@dataclass(frozen=True)
class Move:
    """``edge`` is the edge added or deleted, or the present edge that a
    reversal turns round; ``graph`` is the resulting mask."""

    kind: str
    edge: int
    graph: tuple


def neighbours(space, mask):
    """Acyclic graphs one addition, deletion or reversal away from a DAG."""
    present = np.array(mask, dtype=bool)
    if present.shape != (space.size,):
        raise ValueError(f"A mask has {space.size} entries")
    if not space.is_acyclic(present):
        raise ValueError("Moves are defined for acyclic graphs only")
    kinds, edges, graphs = [], [], []
    for edge in range(space.size):
        changed = present.copy()
        changed[edge] = not present[edge]
        kinds.append(DELETION if present[edge] else ADDITION)
        edges.append(edge)
        graphs.append(changed)
        # The reverse edge of a present edge is absent in a DAG.
        reverse = space.reverse[edge]
        if present[edge] and reverse >= 0:
            turned = changed.copy()
            turned[reverse] = True
            kinds.append(REVERSAL)
            edges.append(edge)
            graphs.append(turned)
    acyclic = space.is_acyclic(np.array(graphs))
    return [
        Move(kind, edge, tuple(graph.tolist()))
        for kind, edge, graph, keep in zip(kinds, edges, graphs, acyclic)
        if keep
    ]


@dataclass(frozen=True, eq=False)
class MoveWeights:
    """Weight of each kind of move, one entry per candidate edge; only the
    entries of moves that exist from the graph are used."""

    addition: np.ndarray
    deletion: np.ndarray
    reversal: np.ndarray


def uniform_move_weights(mask):
    """Every move equally likely."""
    ones = np.ones(len(mask))
    return MoveWeights(ones, ones, ones)


def informed_move_weights(
    space,
    instability=None,
    effects=None,
    floor=0.1,
    boost=1.0,
    reversal_weight=None,
):
    """Move weights that follow the interventions.

    Deletion of a present edge e: ``floor + u_e(G)`` with
    ``u = instability(mask)`` (laboratory 3: unstable edges are offered for
    change more often; ``floor`` keeps every move possible). Reversal of e:
    the same weight, unless ``reversal_weight`` gives one positive weight to
    every reversal. Addition of j -> i: ``1 + boost`` when ``effects[j, i]``
    says that the intervention on j changed x_i, otherwise 1. Without
    ``instability`` or ``effects`` the corresponding weights stay 1.
    """
    if not floor > 0 or not boost >= 0:
        raise ValueError("Use floor > 0 and boost >= 0")
    if reversal_weight is not None and not (
        np.isfinite(reversal_weight) and reversal_weight > 0
    ):
        raise ValueError("The reversal weight must be positive and finite")
    addition = np.ones(space.size)
    if effects is not None:
        effects = np.asarray(effects, dtype=bool)
        if effects.shape != (space.node_count, space.node_count):
            raise ValueError("Effects must be an n x n table")
        addition += boost * effects[space.edge_parents, space.edge_children]

    def weights(mask):
        change = np.ones(space.size)
        if instability is not None:
            values = np.asarray(instability(mask), dtype=float)
            if values.shape != (space.size,) or not np.all(
                (values >= 0) & (values <= 1)
            ):
                raise ValueError(
                    "Instability must be one value in [0, 1] per edge"
                )
            change = np.where(
                np.asarray(mask, dtype=bool), floor + values, 1.0
            )
        reversal = change
        if reversal_weight is not None:
            reversal = np.full(space.size, float(reversal_weight))
        return MoveWeights(addition, change, reversal)

    return weights


class DagProposal:
    """q(G' | G) over the acyclic neighbours of G, proportional to the
    weights of the moves that lead to them.

    The distributions of the last ``cache_size`` graphs asked for are kept
    (None keeps all of them): the sampler asks for the distribution of the
    same graph several times per step. Weights must be a deterministic
    function of the graph anyway, so a distribution computed again is the
    same and the bound changes no result, only memory and time.
    """

    def __init__(
        self, space, weights=uniform_move_weights, cache_size=CACHE_SIZE
    ):
        if space.size == 0:
            raise ValueError("With no candidate edge there is nothing to move")
        if cache_size is not None and cache_size < 1:
            raise ValueError("Keep at least one distribution")
        self.space = space
        self.weights = weights
        self.cache_size = cache_size
        self._distributions = OrderedDict()

    def distribution(self, mask):
        """Every graph that can be proposed from G, with q(G' | G)."""
        key = tuple(bool(value) for value in mask)
        found = self._distributions.get(key)
        if found is not None:
            self._distributions.move_to_end(key)
            return found
        found = self._distribution(key)
        self._distributions[key] = found
        if (
            self.cache_size is not None
            and len(self._distributions) > self.cache_size
        ):
            self._distributions.popitem(last=False)
        return found

    def _distribution(self, mask):
        moves = neighbours(self.space, mask)
        values = np.asarray(self._move_values(mask, moves), dtype=float)
        if not np.all(np.isfinite(values) & (values > 0)):
            raise ValueError("Move weights must be positive and finite")
        values = values / values.sum()
        return {move.graph: float(value) for move, value in zip(moves, values)}

    def _move_values(self, mask, moves):
        weights = self.weights(mask)
        for kind in (ADDITION, DELETION, REVERSAL):
            if np.shape(getattr(weights, kind)) != (self.space.size,):
                raise ValueError(f"One {kind} weight per candidate edge")
        return [getattr(weights, move.kind)[move.edge] for move in moves]


class LocallyBalancedProposal(DagProposal):
    """Locally balanced proposal (Zanella, 2020) with g(t) = sqrt(t):

        q(G' | G) ~ sqrt(pi_T(G') / pi_T(G))
                  = exp(-(loss(G') - loss(G)) / (2 T))

    over the acyclic neighbours G' of G; use the temperature of the chain.
    Metropolis-Hastings with it is exact as with any proposal, because
    ``graphmh`` takes both directions from ``distribution``; the acceptance
    probability becomes min(1, Z(G) / Z(G')), Z being the sum of the
    weights over a neighbourhood.

    Every step needs the losses of all neighbours of the current and of the
    proposed graph. Give this proposal a ``Tracker`` as ``loss`` and pass
    the same Tracker to the search as its loss: the trace then counts these
    evaluations and the local fits behind them.

    A weight more than ``LOG_WEIGHT_RANGE`` e-folds below the largest one
    of its neighbourhood is raised to that level, so that every move keeps
    a positive probability in floating point. Such a move is practically
    never drawn, and the chain stays exact, since both directions of a move
    use the same proposal.
    """

    def __init__(self, space, loss, temperature=1.0, cache_size=CACHE_SIZE):
        super().__init__(space, cache_size=cache_size)
        if not (np.isfinite(temperature) and temperature > 0):
            raise ValueError("The temperature must be positive and finite")
        self.loss = loss
        self.temperature = temperature

    def _move_values(self, mask, moves):
        here = self.loss(mask)
        exponents = np.array(
            [
                (here - self.loss(move.graph)) / (2 * self.temperature)
                for move in moves
            ]
        )
        exponents = np.maximum(exponents - exponents.max(), -LOG_WEIGHT_RANGE)
        return np.exp(exponents)
