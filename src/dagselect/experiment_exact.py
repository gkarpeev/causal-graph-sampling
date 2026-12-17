"""Everything exact about a criterion on one dataset.

``exact_landscape`` scores every set of candidate parents of every node
once, with the price of the criterion (``experiment_criteria.priced``),
and reads from that one table the least loss and the DAGs tied with it
(``exact.exact_minimisers``) and the distribution pi(G) ~ exp(-J(G)) over
the DAGs (``exact_posterior``): ln Z_rel = ln sum_G exp(-(J(G) - min J)),
the probability of every candidate edge and that of the generating graph.
``exact_of`` gives the same from any source of local scores, with the
loss of the generating graph as the caller sums it; both programmes and
that loss must agree, which it checks.

A criterion on observational data alone ties every graph of a Markov
equivalence class, and a class can hold more DAGs than are worth
listing; a dataset is not lost for it. The minimisers are counted
exactly and listed up to ``exact.exact_minimisers``'s limit, and whether
the generating graph is one of them is decided by its loss, a tie with
the minimum, and checked against the list whenever the list is whole.

The module stands apart from the experiments that use it because the
modules they share with the other families of datasets must keep their
imports: every family hashes the files it imports, and its tests check
that list.
"""

from dataclasses import dataclass, fields

import numpy as np

from .exact import exact_minimisers
from .exact_posterior import exact_distribution
from .experiment_criteria import PricedScore, priced
from .experiment_metrics import (
    TIE_TOLERANCE,
    graph_losses,
    incoming_edges,
    tied,
)


@dataclass(frozen=True, eq=False)
class Exact:
    """The least loss, the DAGs tied with it (one mask per row, in the
    order of ``graphs.all_dags``; all of them unless there are more than
    the listing's limit), ``count``, how many DAGs tie it, and the local
    scores the programme read to find them, ln Z_rel, pi of every
    candidate edge, and the generating graph ``truth`` with its loss
    summed from the local scores, whether it is a minimiser and the
    logarithm of its probability, which stays finite where the
    probability underflows to 0."""

    minimum: float
    minimisers: np.ndarray
    count: int
    local_evaluations: int
    log_relative: float
    edge_probabilities: np.ndarray
    truth: np.ndarray
    truth_loss: float
    truth_among: bool
    log_truth_probability: float

    @property
    def truth_probability(self):
        return float(np.exp(self.log_truth_probability))

    @property
    def truth_unique(self):
        """The generating graph is the only minimiser."""
        return self.truth_among and self.count == 1

    @property
    def pick_success(self):
        """The chance that a uniform pick among the minimisers is the
        generating graph: 1 / ``count`` when it is one of them."""
        return 1.0 / self.count if self.truth_among else 0.0


@dataclass(frozen=True, eq=False)
class ExactLandscape(Exact):
    """``Exact`` for the priced loss of a criterion on one dataset,
    ``score``, with its local scores ``table`` in the layout of
    ``experiment_metrics.local_table``."""

    score: PricedScore
    table: np.ndarray

    def losses(self, masks):
        """The loss of each graph in ``masks``, summed from the table."""
        return graph_losses(self.table, self.score.scorer.space, masks)


def _lookup(space, table):
    """``local(node, parents)`` reading ``table`` at the code of the
    parents among the candidate edges into the node."""
    places = [
        {int(parent): bit for bit, parent in enumerate(space.edge_parents[e])}
        for e in incoming_edges(space)
    ]

    def local(node, parents):
        return table[node, sum(1 << places[node][p] for p in parents)]

    return local


def summed_loss(space, local, mask):
    """The loss of the graph ``mask``: ``local`` summed over the nodes."""
    return float(
        sum(
            local(node, parents)
            for node, parents in enumerate(space.parent_sets(mask))
        )
    )


def exact_of(space, local, truth, truth_loss):
    """``Exact`` for the loss whose local scores ``local(node, parents)``
    gives over ``space``; ``truth_loss`` is the loss of the mask
    ``truth`` as the caller sums it, and it must tie the sum of the same
    local scores the programmes read."""
    found = exact_minimisers(
        space, local, tolerance=TIE_TOLERANCE, capped=True
    )
    distribution = exact_distribution(space, local)
    log_relative = distribution.log_partition + found.loss
    truth = np.asarray(truth, dtype=bool)
    summed = summed_loss(space, local, truth)
    # The minimiser alone gives Z_rel its 1. The two programmes and the
    # loss of the truth add the same local scores in other orders, so
    # they may differ by rounding only, far below the tolerance of a tie.
    if log_relative < 0 and not tied(log_relative, 0.0):
        raise ArithmeticError(f"ln Z_rel = {log_relative!r} is below 0")
    if not tied(float(truth_loss), summed):
        raise ArithmeticError(
            f"The generating graph has the loss {float(truth_loss)!r} as "
            f"the caller sums it and {summed!r} from the local scores"
        )
    among = bool(tied(summed, found.loss))
    listed = bool(np.all(found.masks == truth, axis=1).any())
    if (listed and not among) or (found.complete and among and not listed):
        raise ArithmeticError(
            f"The generating graph, with loss {summed!r}, is "
            f"{'' if listed else 'not '}listed among the minimisers of loss "
            f"{found.loss!r}"
        )
    if summed < found.loss and not among:
        raise ArithmeticError(
            f"The generating graph has the loss {summed!r}, below the "
            f"minimum {found.loss!r}"
        )
    return Exact(
        minimum=found.loss,
        minimisers=found.masks,
        count=found.count,
        local_evaluations=found.local_evaluations,
        log_relative=log_relative,
        edge_probabilities=distribution.edge_probabilities,
        truth=truth,
        truth_loss=summed,
        truth_among=among,
        log_truth_probability=-(summed - found.loss) - log_relative,
    )


def exact_landscape(criterion, scorer, truth):
    """The ``ExactLandscape`` of ``criterion`` on the dataset of
    ``scorer``, whose generating graph is the mask ``truth``."""
    score = priced(criterion, scorer)
    space = scorer.space
    table = score.table()
    truth_loss = graph_losses(table, space, truth)[0]
    found = exact_of(space, _lookup(space, table), truth, truth_loss)
    parts = {field.name: getattr(found, field.name) for field in fields(found)}
    return ExactLandscape(score=score, table=table, **parts)
