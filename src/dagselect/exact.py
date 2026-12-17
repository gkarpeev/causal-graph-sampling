"""The exact minimum of a criterion that is a sum of local scores.

J(G) = sum_i local(i, pa_G(i)) over the DAGs on the candidate edges of an
``EdgeSpace`` is minimised by dynamic programming over subsets of the
nodes (T. Silander, P. Myllymäki, "A simple approach for finding the
globally optimal Bayesian network structure", UAI 2006):

1. local(i, S) once for every node i and every set S of its candidate
   parents;
2. best(i, U), the least local(i, S) over the sets S within U, for every
   set U of candidate parents of i;
3. F(W), the least J of a DAG on the nodes W with all parents in W. Every
   DAG has a sink, a node without children, so F(W) is the least
   F(W - i) + best(i, W - i) over i in W, and F of no nodes is 0.

A node without candidate parents adds the same local(i, {}) to every DAG
and can stand first in any order of the nodes, so it may be a parent of
any node at any time. Only the other nodes take a place in the subsets of
step 3, and every set U of candidate parents holds such free parents
besides: the cost grows with the nodes that can have parents, not with
all nodes. The minimum is F of the placed nodes plus the local scores of
the free ones.

The DAGs within the tolerance of the minimum are then listed by branch
and bound over the same recursion: sink i of W with parents S is followed
while local(i, S) + F(W - i) keeps J within the tolerance, since F(W - i)
bounds every DAG on W - i from below. A DAG with several sinks would be
reached once through each of them, so the recursion takes its largest
sink only: every node of W above the sink taken must have a child, i
itself if it is one of the parents S, or else a node of W - i, and the
nodes that still owe a child go down the recursion. A free node is never
a child, so the sinks of the placed nodes decide the order alone, and the
free parents of each sink are listed with its other parents.

A branch spends its slack in steps local(i, S) + F(W - i) - F(W). Each
F(W) is a sum taken along the path that step 3 found, while the listing
takes the largest sink first, so it adds the same numbers in another
order: on four nodes with local(i, S) = a_i + 10 |S|, a = (0.1, 0.1, 0.1,
0.3), F(V) is 0.6 through the order 3, 0, 1, 2 and 0.6000000000000001
through the sink 3 taken last, and a comparison without allowance would
lose the empty graph, the only minimiser. Two orders of a sum differ by
at most a few unit roundoffs per term times the sum of the magnitudes of
the terms, not of their total, which can cancel; every comparison allows
that margin (``ROUNDING``). A DAG is within the tolerance when J(G) -
F(V) <= tolerance * max(1, |F(V)|), the rule of
``experiment_metrics.tied``, up to that margin; a minimum without a
minimiser is an error.

The same recursion counts the DAGs without listing them: past the limit
the listing stops, and a part of the recursion seen before (the same
nodes, the same nodes owing a child, the same slack) adds the count it
had then. The count is exact; the list holds every DAG, or the first ones
reached when the caller accepts a list cut at the limit.
"""

from dataclasses import dataclass

import numpy as np

# 2^n subsets of the n nodes with candidate parents and 2^c local scores of
# a node with c candidate parents. Measured on 11 December with a table
# lookup for ``local``, so without the cost of scoring: the largest
# three-body lumped system in mask "layered" (15 of its 22 nodes with
# candidate parents, up to 19 into one node, 1.77 million parent sets)
# takes 3.3 s and 26 MB; 20 nodes with 20 candidate parents each (21
# million parent sets) 38 s and 0.44 GB. A scorer adds about 30 us to
# 3 ms per local score and keeps about 1 KB of each.
MAX_NODES = 20
MAX_CANDIDATE_PARENTS = 20
# Machine epsilons per placed node, times the sum of the magnitudes of the
# local scores of a DAG, that a comparison of the listing allows. A sum of
# m terms in either of two orders lies within (m - 1) unit roundoffs of
# the sum of their magnitudes from the exact sum; a comparison holds two
# such sums and the slack carried down, about 3 m unit roundoffs, and four
# epsilons, eight unit roundoffs, per node cover it.
ROUNDING = 4


@dataclass(frozen=True)
class ExactMinimum:
    """The least loss; the DAGs within the tolerance of it, one mask over
    the candidate edges per row, rows in the order of ``graphs.all_dags``
    (the first edge as the highest bit): all of them, or the first that
    the listing reached when it stopped at the limit; the calls of
    ``local`` made; ``count``, how many DAGs lie within the tolerance,
    the number of rows when not given."""

    loss: float
    masks: np.ndarray
    local_evaluations: int
    count: int | None = None

    def __post_init__(self):
        if self.count is None:
            object.__setattr__(self, "count", len(self.masks))
        if self.count < len(self.masks):
            raise ValueError(
                f"{len(self.masks)} DAGs listed, more than the {self.count} "
                "that lie within the tolerance"
            )

    @property
    def complete(self):
        """Every DAG within the tolerance is listed."""
        return len(self.masks) == self.count


def _candidates(space):
    """Positions of the edges into each node and their parents."""
    into = [
        np.flatnonzero(space.edge_children == node)
        for node in range(space.node_count)
    ]
    return into, [space.edge_parents[edges].tolist() for edges in into]


def _check_size(space, parents):
    placed = sum(1 for found in parents if found)
    if placed > MAX_NODES:
        raise ValueError(
            f"{placed} nodes with candidate parents: the subsets of more "
            f"than {MAX_NODES} nodes are too many"
        )
    wide = {
        node: len(found)
        for node, found in enumerate(parents)
        if len(found) > MAX_CANDIDATE_PARENTS
    }
    if wide:
        raise ValueError(
            f"Candidate parents per node {wide}: more than "
            f"{MAX_CANDIDATE_PARENTS} give too many parent sets"
        )


def _local_scores(local, parents):
    """local(i, S) for every set S of candidate parents of each node, at
    the code of S: bit b set when parents[i][b] is in S."""
    tables = []
    for node, candidates in enumerate(parents):
        table = np.empty(1 << len(candidates))
        for code in range(len(table)):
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
            table[code] = value
        tables.append(table)
    return tables


def _subset_minima(table):
    """best[c]: the least entry of ``table`` over the subsets of code c."""
    best = table.copy()
    for bit in range(len(table).bit_length() - 1):
        pairs = best.reshape(-1, 2, 1 << bit)
        np.minimum(pairs[:, 1], pairs[:, 0], out=pairs[:, 1])
    return best


def _codes(subsets, candidates):
    """Code among ``candidates`` of the nodes in each subset of the nodes
    (bit v for node v): bit b set when node candidates[b] is in it."""
    codes = np.zeros_like(subsets)
    for bit, node in enumerate(candidates):
        codes |= ((subsets >> node) & 1) << bit
    return codes


def _placed(parents):
    """The nodes with candidate parents, the k-th of them at bit k of a
    subset, and for each of them the place of every candidate parent,
    -1 for a parent without candidate parents of its own."""
    placed = [node for node, found in enumerate(parents) if found]
    place = {node: k for k, node in enumerate(placed)}
    places = [
        [place.get(parent, -1) for parent in parents[node]] for node in placed
    ]
    return placed, places


def _within_placed(best, places):
    """``best`` of each placed node indexed by the code among its placed
    candidate parents alone (bit j for the j-th of them): the free parents
    are always at hand, so their bits are set in every code read."""
    found = []
    for table, where in zip(best, places, strict=True):
        free = sum(1 << bit for bit, place in enumerate(where) if place < 0)
        bits = [bit for bit, place in enumerate(where) if place >= 0]
        codes = np.arange(1 << len(bits), dtype=np.int64)
        full = np.full_like(codes, free)
        for j, bit in enumerate(bits):
            full |= ((codes >> j) & 1) << bit
        found.append(table[full])
    return found


def _least_losses(best, parents):
    """F(W) for every subset W of the nodes, bit v for node v; ``best[v]``
    is indexed by the code among ``parents[v]``."""
    count = len(parents)
    subsets = np.arange(1 << count, dtype=np.int64)
    sizes = np.zeros(1 << count, dtype=np.int64)
    for node in range(count):
        sizes += (subsets >> node) & 1
    least = np.full(1 << count, np.inf)
    least[0] = 0.0
    # F(W - i) is final before F(W): the subsets go by their size.
    for size in range(1, count + 1):
        layer = subsets[sizes == size]
        for node in range(count):
            within = layer[(layer >> node) & 1 == 1]
            rest = within ^ (1 << node)
            found = least[rest] + best[node][_codes(rest, parents[node])]
            least[within] = np.minimum(least[within], found)
    return least


def _code(nodes, places):
    """Code of the candidate parents at hand when the placed nodes
    ``nodes`` remain: the free ones (place -1) and those in ``nodes``."""
    return sum(
        1 << bit
        for bit, place in enumerate(places)
        if place < 0 or nodes >> place & 1
    )


def _magnitude(best, placed):
    """A bound on the sum of |local(i, S)| over the placed nodes of a DAG
    that the listing follows: each term is about a least score best(i, U),
    which falls as U grows, so it lies between best(i, all) and best(i, no
    candidate parent) of its node."""
    return sum(
        max(abs(float(best[node][0])), abs(float(best[node][-1])))
        for node in placed
    )


def _parent_codes(tables, best, least, placed, places, slack, rule):
    """The parent codes of the DAGs within ``slack`` of the least loss, up
    to the rounding margin ``rule.margin``, each DAG once (a tuple of one
    code per node, 0 for the free nodes), and how many there are. Past
    ``rule.limit`` DAGs the listing stops: an error, or with
    ``rule.capped`` only the count goes on. ``least`` is F over the
    subsets of the placed nodes."""
    count = len(placed)
    children = [0] * count
    for k, where in enumerate(places):
        for place in where:
            if place >= 0:
                children[place] |= 1 << k
    found, chosen, counted = [], [0] * len(tables), {}

    def descend(nodes, owing, slack):
        if not nodes:
            if len(found) == rule.limit and not rule.capped:
                raise ValueError(
                    f"More than {rule.limit} DAGs lie within the tolerance "
                    "of the minimum"
                )
            if len(found) < rule.limit:
                found.append(tuple(chosen))
            return 1
        key = (nodes, owing, slack)
        # The DAGs below depend on these three alone; once nothing more is
        # listed, their count is all that is needed of them.
        if rule.capped and len(found) == rule.limit and key in counted:
            return counted[key]
        total = 0
        allowed = slack + rule.margin
        target = least[nodes]
        for k in range(count):
            bit = 1 << k
            if not nodes & bit or owing & bit:
                continue
            rest = nodes ^ bit
            node = placed[k]
            code = _code(rest, places[k])
            if (best[node][code] + least[rest]) - target > allowed:
                continue
            above = nodes & ~((bit << 1) - 1)
            subset = code
            while True:
                gap = (tables[node][subset] + least[rest]) - target
                if gap <= allowed:
                    members = sum(
                        1 << place
                        for b, place in enumerate(places[k])
                        if place >= 0 and subset >> b & 1
                    )
                    debt = (owing | above) & ~members
                    # A node that owes a child needs a candidate child left.
                    if all(
                        children[other] & rest
                        for other in range(count)
                        if debt >> other & 1
                    ):
                        chosen[node] = subset
                        total += descend(rest, debt, slack - gap)
                if subset == 0:
                    break
                subset = (subset - 1) & code
        counted[key] = total
        return total

    total = descend(len(least) - 1, 0, slack)
    return found, total


def _masks(found, into, size):
    masks = np.zeros((len(found), size), dtype=bool)
    for row, codes in enumerate(found):
        for node, code in enumerate(codes):
            for bit, edge in enumerate(into[node]):
                if code >> bit & 1:
                    masks[row, edge] = True
    if size:
        masks = masks[np.lexsort(masks.T[::-1])]
    if len(np.unique(masks, axis=0)) != len(masks):
        raise RuntimeError("A DAG was listed twice")
    return masks


@dataclass(frozen=True)
class _Listing:
    """How the listing compares and stops: the rounding margin of a
    comparison, the most DAGs it lists, and whether it may stop listing
    there and only count."""

    margin: float
    limit: int
    capped: bool


def exact_minimisers(space, local, tolerance=1e-9, limit=1024, capped=False):
    """The least J(G) = sum_i local(i, pa_G(i)) over the DAGs on the
    candidate edges of ``space`` and the DAGs within ``tolerance`` of it
    (relative, see the module docstring), with their count.

    ``local(node, parents)`` returns a number for a sorted tuple of
    parents; it is called once for each set of candidate parents of each
    node. More than ``limit`` DAGs within the tolerance are an error, or
    with ``capped`` the first ``limit`` the listing reaches are returned
    with the count of all of them.
    """
    if not (np.isfinite(tolerance) and tolerance >= 0):
        raise ValueError("The tolerance must be finite and >= 0")
    if not (isinstance(limit, (int, np.integer)) and limit >= 1):
        raise ValueError("The limit must be a whole number >= 1")
    into, parents = _candidates(space)
    _check_size(space, parents)
    tables = _local_scores(local, parents)
    best = [_subset_minima(table) for table in tables]
    placed, places = _placed(parents)
    least = _least_losses(
        _within_placed([best[node] for node in placed], places),
        [[place for place in where if place >= 0] for where in places],
    )
    free = sum(
        float(table[0])
        for table, found in zip(tables, parents, strict=True)
        if not found
    )
    loss = float(least[-1]) + free
    slack = tolerance * max(1.0, abs(loss))
    margin = (
        ROUNDING
        * np.finfo(float).eps
        * len(placed)
        * (_magnitude(best, placed) + slack)
    )
    found, count = _parent_codes(
        tables,
        best,
        least,
        placed,
        places,
        slack,
        _Listing(margin, int(limit), bool(capped)),
    )
    if not count:
        raise ArithmeticError(
            f"No DAG lies at the least loss {loss!r}, which every minimum "
            "has: the listing lost it by more than the rounding of its sums"
        )
    return ExactMinimum(
        loss=loss,
        masks=_masks(found, into, space.size),
        local_evaluations=sum(len(table) for table in tables),
        count=count,
    )
