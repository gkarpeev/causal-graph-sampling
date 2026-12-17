"""The exact distribution pi(G) ~ exp(-J(G)) over the DAGs of a space.

J(G) = sum_i local(i, pa_G(i)) over the DAGs on the candidate edges of an
``EdgeSpace``, as for ``exact.exact_minimisers``. With the weight
exp(-local(i, S)) of a parent set S and, for a set U of nodes,

    alpha_i(U) = the sum of the weights of the candidate parent sets of i
                 within U,

the sum Z(W) of exp(-J) over the DAGs on the nodes W, all parents in W,
follows from the sums over smaller sets by inclusion and exclusion over
the sinks, the nodes without children (J. Tian, R. He, "Computing
posterior probabilities of structural features in Bayesian networks",
UAI 2009, Proposition 2, eq. 24):

    Z(no nodes) = 1,
    Z(W) = sum over the nonempty S within W of
           (-1)^(|S| + 1) Z(W - S) prod_{i in S} alpha_i(W - S).

The term of S sums exp(-J) over the DAGs on W in which every node of S is
a sink: the nodes of S take their parents in W - S, and the rest is any
DAG on W - S. The signs count each DAG once over the nonempty sets of its
sinks. So every term is a part of the positive total, and as every DAG
has a sink, the terms of the single sinks cover all of it: Z(W) lies
between the largest term and |W| times it. The sum is taken in
logarithms, every term relative to the largest one, where it must come to
between 1 and |W|; a result outside that range raises. The cancellation
then costs at most the rounding of 2^|W| terms of size at most 1. A shift
of the weights of each node by its own best local score instead
underflows: the parent sets that the nodes like best rarely form a DAG
together, and the conflict can cost thousands of units of J.

The probability of the edge j -> i under pi is the same sum with alpha_i
restricted to the parent sets that contain j, over Z(V): that sum runs
over the DAGs with the edge. The sums of all edges run in one pass, next
to the unrestricted one. Each costs a term for every pair of a set W and
a subset of it, 3^n pairs. Tian and He reach every edge in O(n 3^n) with
a second pass over the sources (eq. 29-36), but its sums alternate over
terms that are not parts of their result and can cancel, and at the sizes
here the plain pass takes seconds (``MAX_NODES``).
"""

from dataclasses import dataclass

import numpy as np

# The sums of every edge in one pass take about (edges + 1) 3^n terms.
# Measured on 11 December on complete candidate sets, with a table lookup
# for ``local``: 8 nodes 0.007 s, 10 nodes 0.1 s, 12 nodes 1.2 s, each
# within about 200 MB; the time grows about 3.5-fold with each node.
MAX_NODES = 12
# The alternating sums relative to their largest term carry a rounding
# error below n 2^n machine epsilons, under 1e-11 at ``MAX_NODES``; a
# departure from the range [1, |W|] larger than this is an error of the
# recursion, not of rounding.
ROUNDING = 1e-9
# Terms per block of the pass: 2 MB of float64 for each array of a block.
BLOCK = 1 << 18


@dataclass(frozen=True)
class ExactDistribution:
    """ln Z(V), the logarithm of the sum of exp(-J) over the DAGs of the
    space, and pi of each candidate edge, in the order of the space."""

    log_partition: float
    edge_probabilities: np.ndarray


def _check_size(space):
    if space.node_count > MAX_NODES:
        raise ValueError(
            f"{space.node_count} nodes: the exact distribution sums over "
            f"the subsets of at most {MAX_NODES} nodes"
        )


def _log_weights(local, node, candidates, count):
    """-local(node, S) at the set of every S of candidate parents, bit v
    of the set for node v, and -inf at the sets that are not one."""
    found = np.full(1 << count, -np.inf)
    for code in range(1 << len(candidates)):
        chosen = tuple(
            sorted(
                parent
                for bit, parent in enumerate(candidates)
                if code >> bit & 1
            )
        )
        value = float(local(node, chosen))
        if not np.isfinite(value):
            raise ValueError(f"local({node}, {chosen}) = {value}")
        found[sum(1 << parent for parent in chosen)] = -value
    return found


def _subset_sums(log_values):
    """ln of the sum of exp(values) over the subsets of each set, along
    the last axis: a zeta transform, in logarithms so that no weight
    underflows."""
    found = log_values.copy()
    for bit in range(found.shape[-1].bit_length() - 1):
        pairs = found.reshape(found.shape[:-1] + (-1, 2, 1 << bit))
        np.logaddexp(pairs[..., 1, :], pairs[..., 0, :], out=pairs[..., 1, :])
    return found


def _alphas(space, local):
    """ln alpha_i(U) of every node at every set U, and for every
    candidate edge j -> i the ln alpha_i(U) of the parent sets with j."""
    count = space.node_count
    sets = np.arange(1 << count)
    alphas = np.empty((count, 1 << count))
    restricted = np.empty((space.size, 1 << count))
    for node in range(count):
        into = np.flatnonzero(space.edge_children == node)
        candidates = space.edge_parents[into].tolist()
        weights = _log_weights(local, node, candidates, count)
        rows = [weights] + [
            np.where((sets >> parent) & 1 == 1, weights, -np.inf)
            for parent in candidates
        ]
        found = _subset_sums(np.array(rows))
        alphas[node] = found[0]
        restricted[into] = found[1:]
    return alphas, restricted


def _alternating(terms, signs, size):
    """ln of the sum over the last axis of signs * exp(terms), where the
    sum is known to lie between the largest term and ``size`` times it;
    -inf where every term is -inf (no DAG)."""
    top = terms.max(axis=-1)
    some = np.isfinite(top)
    shift = np.where(some, top, 0.0)
    ratio = np.sum(signs * np.exp(terms - shift[..., None]), axis=-1)
    wrong = some & ((ratio < 1 - ROUNDING) | (ratio > size + ROUNDING))
    if wrong.any():
        raise ArithmeticError(
            f"A sum over the DAGs on {size} nodes came to "
            f"{ratio[wrong].ravel()[0]!r} times its largest term, outside "
            f"[1, {size}]"
        )
    with np.errstate(divide="ignore"):
        return np.where(
            some, shift + np.log(np.where(some, ratio, 1.0)), -np.inf
        )


def _members(sets, count):
    """The nodes of each set, in increasing order, one row per set."""
    return np.array(
        [[node for node in range(count) if code >> node & 1] for code in sets],
        dtype=np.int64,
    ).reshape(len(sets), -1)


def _log_sums(alphas, restricted, children):
    """ln Z(W) of every set W of nodes: row 0 with every parent set, row
    1 + e with the parent sets of the child of edge e restricted to those
    with its parent (``restricted[e]``)."""
    count = alphas.shape[0]
    sets = np.arange(1 << count)
    sizes = np.zeros(1 << count, dtype=np.int64)
    for node in range(count):
        sizes += (sets >> node) & 1
    sums = np.full((1 + len(children), 1 << count), -np.inf)
    sums[:, 0] = 0.0
    # The child of the edge of each row; row 0 restricts no node.
    child = np.concatenate([[-1], children])
    # Z(W - S) is final before Z(W): the sets go by their size.
    for size in range(1, count + 1):
        # Code c of the nodes of W kept in W - S, bit p for the p-th node;
        # keeping all of them would leave S empty.
        codes = np.arange((1 << size) - 1)
        kept = (codes[:, None] >> np.arange(size)) & 1 == 1
        signs = np.where((size - kept.sum(axis=1)) % 2 == 1, 1.0, -1.0)
        layer = sets[sizes == size]
        step = max(1, BLOCK // (len(child) * len(codes)))
        for start in range(0, len(layer), step):
            within = layer[start : start + step]
            members = _members(within, count)
            rests = (kept[None] * (1 << members)[:, None, :]).sum(axis=-1)
            # prod over the sinks of alpha_k(W - S), as a sum of logs.
            sinks = np.zeros(rests.shape)
            for position in range(size):
                values = alphas[members[:, position][:, None], rests]
                sinks += np.where(kept[:, position], 0.0, values)
            terms = sums[:, rests] + sinks
            # The child of a restricted row, when a sink, takes the
            # restricted alpha in place of its own.
            sink = ((within[:, None] >> child[1:, None, None]) & 1 == 1) & (
                (rests >> child[1:, None, None]) & 1 == 0
            )
            change = (
                restricted[:, rests] - alphas[child[1:, None, None], rests]
            )
            terms[1:] += np.where(sink, change, 0.0)
            sums[:, within] = _alternating(terms, signs, size)
    return sums


def exact_distribution(space, local):
    """ln Z(V) and the edge probabilities of pi(G) ~ exp(-J(G)) over the
    DAGs on the candidate edges of ``space``, J(G) = sum_i local(i,
    pa_G(i)).

    ``local(node, parents)`` returns a number for a sorted tuple of
    parents, as for ``exact.exact_minimisers``; it is called once for
    each set of candidate parents of each node. ln Z_rel, the logarithm
    of the sum of exp(-(J(G) - min J)), is ``log_partition`` + min J.
    """
    _check_size(space)
    alphas, restricted = _alphas(space, local)
    sums = _log_sums(alphas, restricted, space.edge_children)
    log_partition = float(sums[0, -1])
    probabilities = np.exp(sums[1:, -1] - log_partition)
    if np.any(probabilities > 1 + ROUNDING):
        raise ArithmeticError(
            f"An edge has probability {probabilities.max()!r} above 1"
        )
    return ExactDistribution(
        log_partition=log_partition,
        edge_probabilities=np.minimum(probabilities, 1.0),
    )
