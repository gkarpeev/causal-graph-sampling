"""Priors over graphs as penalties -ln p(G) + const, and the loss they form.

A prior is a callable ``prior(mask) -> float``. The whole-graph loss is the
score plus the penalties of the priors; the samplers target
pi_T(G) ~ exp(-loss(G) / T).
"""

from dataclasses import dataclass

import numpy as np

from .graphs import EdgeSpace, notears_h


def uniform_prior(mask):
    """Every graph equally likely: no penalty."""
    return 0.0


@dataclass(frozen=True)
class SparsityPrior:
    """p(G) ~ exp(-gamma |G|)."""

    weight: float

    def __post_init__(self):
        if not (np.isfinite(self.weight) and self.weight >= 0):
            raise ValueError("The sparsity weight must be finite and >= 0")

    def __call__(self, mask):
        return self.weight * float(np.count_nonzero(mask))


@dataclass(frozen=True, eq=False)
class EdgeProbabilityPrior:
    """Independent edges: edge e is present with probability pi_e."""

    probabilities: np.ndarray

    def __post_init__(self):
        probabilities = np.array(self.probabilities, dtype=float)
        probabilities.setflags(write=False)
        object.__setattr__(self, "probabilities", probabilities)
        # pi_e = 0 or 1 would give some graphs an infinite penalty, and
        # Metropolis-Hastings needs pi(G) > 0 for every graph.
        if probabilities.ndim != 1 or not np.all(
            (probabilities > 0) & (probabilities < 1)
        ):
            raise ValueError("Edge probabilities must lie strictly in (0, 1)")

    def __call__(self, mask):
        present = np.asarray(mask, dtype=bool)
        if present.shape != self.probabilities.shape:
            raise ValueError("One probability per candidate edge")
        return -float(
            np.sum(
                np.where(
                    present,
                    np.log(self.probabilities),
                    np.log1p(-self.probabilities),
                )
            )
        )


@dataclass(frozen=True)
class AcyclicityPrior:
    """p(G) ~ exp(-gamma h(G)), h(G) = tr(exp(A)) - n: a soft penalty on
    cycles for a search over all directed graphs."""

    space: EdgeSpace
    weight: float

    def __post_init__(self):
        if not (np.isfinite(self.weight) and self.weight >= 0):
            raise ValueError("The acyclicity weight must be finite and >= 0")

    def __call__(self, mask):
        return self.weight * notears_h(self.space.adjacency(mask))


def penalised(score, *priors):
    """Loss of a graph: ``score(mask)`` plus the penalty of every prior."""

    def loss(mask):
        return score(mask) + sum(prior(mask) for prior in priors)

    return loss
