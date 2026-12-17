"""Data of a selection task: the same variables observed in several regimes.

Regime 0 is observational. Every other regime is an experiment, of one of
three kinds:

* ``"noise"``: independent noise was added inside the system at each of
  the ``targets`` and propagated to its descendants; every mechanism, the
  targets' own included, is unchanged;
* ``"do"``: each of the ``targets`` was set from outside, so its own
  mechanism is cut;
* ``"unknown"``: the system was disturbed, but neither where nor how is
  known to the method, so the regime has no targets. ``hide_targets``
  turns every experiment of a dataset into such a regime.

Candidate edges are the admissible pairs in row-major order of the
``admissible`` matrix (by parent, then child); a graph is a mask over them.
"""

from dataclasses import dataclass, replace
from functools import cached_property

import numpy as np

from .graphs import EdgeSpace, is_acyclic

OBSERVATIONAL = "observational"
NOISE = "noise"
DO = "do"
UNKNOWN = "unknown"
KINDS = (OBSERVATIONAL, NOISE, DO, UNKNOWN)
# The kinds of experiment that name the nodes they act on.
TARGETED = (NOISE, DO)


def _frozen(values, dtype):
    array = np.array(values, dtype=dtype)
    array.setflags(write=False)
    return array


@dataclass(frozen=True, eq=False)
class Regime:
    """Samples (m_r x n) of one experimental condition."""

    samples: np.ndarray
    targets: tuple = ()
    kind: str = OBSERVATIONAL

    def __post_init__(self):
        samples = _frozen(self.samples, float)
        object.__setattr__(self, "samples", samples)
        object.__setattr__(
            self, "targets", tuple(int(node) for node in self.targets)
        )
        if samples.ndim != 2:
            raise ValueError("Samples must be a matrix: rows x variables")
        # Two rows are the least that gives a spread of anything.
        if samples.shape[0] < 2:
            raise ValueError("A regime needs at least two rows")
        if not np.all(np.isfinite(samples)):
            raise ValueError("Samples must be finite")
        if self.kind not in KINDS:
            raise ValueError(f"Unknown kind of regime {self.kind!r}")
        if (self.kind in TARGETED) != bool(self.targets):
            raise ValueError(
                "An observational or unknown regime has no targets; a noise "
                "or do intervention has at least one"
            )
        if len(set(self.targets)) != len(self.targets):
            raise ValueError("Targets of a regime must be distinct")
        if any(not 0 <= node < samples.shape[1] for node in self.targets):
            raise ValueError("A target is not a variable of the samples")

    @property
    def size(self):
        return self.samples.shape[0]


@dataclass(frozen=True, eq=False)
class Dataset:
    """Variables, regimes, admissible edges and, if known, the truth.

    ``noise_std`` is the known noise standard deviation of every node;
    ``true_adjacency`` and ``true_weights`` describe the generating graph.
    """

    names: tuple
    regimes: tuple
    admissible: np.ndarray
    noise_std: np.ndarray | None = None
    true_adjacency: np.ndarray | None = None
    true_weights: np.ndarray | None = None

    def __post_init__(self):
        names = tuple(str(name) for name in self.names)
        object.__setattr__(self, "names", names)
        object.__setattr__(self, "regimes", tuple(self.regimes))
        count = len(names)
        if count == 0 or len(set(names)) != count:
            raise ValueError("Variable names must be distinct and not empty")
        self._check_regimes(count)
        admissible = _frozen(self.admissible, bool)
        object.__setattr__(self, "admissible", admissible)
        if admissible.shape != (count, count):
            raise ValueError("The admissible matrix must be n x n")
        if np.any(np.diag(admissible)):
            raise ValueError("Self-loops cannot be admissible")
        if self.noise_std is not None:
            noise_std = _frozen(self.noise_std, float)
            object.__setattr__(self, "noise_std", noise_std)
            if noise_std.shape != (count,):
                raise ValueError("One noise standard deviation per node")
            if not np.all(np.isfinite(noise_std) & (noise_std > 0)):
                raise ValueError("Noise standard deviations must be positive")
        self._check_truth(count)

    def _check_regimes(self, count):
        if not self.regimes:
            raise ValueError("A dataset needs the observational regime")
        for index, regime in enumerate(self.regimes):
            if not isinstance(regime, Regime):
                raise TypeError("Regimes must be Regime objects")
            if regime.samples.shape[1] != count:
                raise ValueError(f"Regime {index} has the wrong variables")
            if (index == 0) != (regime.kind == OBSERVATIONAL):
                raise ValueError(
                    "Regime 0, and only regime 0, is observational"
                )

    def _check_truth(self, count):
        if self.true_adjacency is None:
            if self.true_weights is not None:
                raise ValueError("True weights need the true graph")
            return
        truth = _frozen(self.true_adjacency, bool)
        object.__setattr__(self, "true_adjacency", truth)
        if truth.shape != (count, count):
            raise ValueError("The true graph must be n x n")
        if np.any(truth & ~self.admissible):
            raise ValueError("The true graph uses an inadmissible edge")
        if not is_acyclic(truth):
            raise ValueError("The true graph has a cycle")
        if self.true_weights is not None:
            weights = _frozen(self.true_weights, float)
            object.__setattr__(self, "true_weights", weights)
            if weights.shape != (count, count):
                raise ValueError("True weights must be n x n")
            if not np.all(np.isfinite(weights)):
                raise ValueError("True weights must be finite")
            if not np.array_equal(weights != 0, truth):
                raise ValueError("True weights must be non-zero on the edges")

    @property
    def node_count(self):
        return len(self.names)

    @cached_property
    def space(self):
        return EdgeSpace.from_admissible(self.admissible)

    @property
    def interventional(self):
        """Regimes 1, 2, ...: the experiments."""
        return self.regimes[1:]

    @property
    def true_mask(self):
        if self.true_adjacency is None:
            raise ValueError("The dataset has no ground truth")
        return self.space.mask(self.true_adjacency)


def hide_targets(dataset):
    """The same rows and truth with every experiment relabelled as an
    ``"unknown"`` regime: what a method sees when it is not told where, or
    how, the system was disturbed."""
    hidden = tuple(
        Regime(regime.samples, (), UNKNOWN)
        for regime in dataset.interventional
    )
    return replace(dataset, regimes=dataset.regimes[:1] + hidden)


def bipartite_admissible(node_count, sources, sinks):
    """Admissible matrix of a bipartite task: only source -> sink edges.
    ``sources`` and ``sinks`` are any iterables of node numbers."""
    # Every source runs over all the sinks, and an iterator of sinks would
    # be spent on the first one.
    sources, sinks = tuple(sources), tuple(sinks)
    for node in sources + sinks:
        # A negative number would index a node from the end.
        if not 0 <= node < node_count:
            raise ValueError(f"Node {node} is not one of {node_count} nodes")
    admissible = np.zeros((node_count, node_count), dtype=bool)
    for source in sources:
        for sink in sinks:
            if source != sink:
                admissible[source, sink] = True
    return admissible
