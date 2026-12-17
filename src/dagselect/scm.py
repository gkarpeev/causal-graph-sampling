"""Random linear structural causal models with Gaussian noise.

    x_i = sum_j W[j, i] x_j + b_i + s_i e_i,   e ~ N(0, I),

over a DAG; a row x of samples satisfies x = (b + s * e) (I - W)^-1.
Interventions on a node k:

* noise: x_k gets an extra independent N(0, t_k^2) term inside its
  equation, so the change reaches every descendant of k;
* do: the equation of k is replaced by x_k := c_k + t_k e'_k, which is a
  constant when t_k = 0.
"""

from dataclasses import dataclass

import numpy as np

from .data import DO, NOISE, Dataset, Regime
from .graphs import EdgeSpace, is_acyclic, random_dag, topological_order


@dataclass(frozen=True, eq=False)
class LinearSCM:
    """Weights W (W[j, i] for j -> i), noise deviations s, intercepts b."""

    weights: np.ndarray
    noise_std: np.ndarray
    intercepts: np.ndarray | None = None

    def __post_init__(self):
        weights = np.array(self.weights, dtype=float)
        count = len(weights)
        intercepts = (
            np.zeros(count)
            if self.intercepts is None
            else np.array(self.intercepts, dtype=float)
        )
        noise_std = np.array(self.noise_std, dtype=float)
        for name, value in (
            ("weights", weights),
            ("noise_std", noise_std),
            ("intercepts", intercepts),
        ):
            value.setflags(write=False)
            object.__setattr__(self, name, value)
        if weights.shape != (count, count) or not np.all(np.isfinite(weights)):
            raise ValueError("Weights must be a finite square matrix")
        if np.any(np.diag(weights) != 0) or not is_acyclic(weights != 0):
            raise ValueError("The graph of the weights must be a DAG")
        if noise_std.shape != (count,) or not np.all(noise_std > 0):
            raise ValueError("One positive noise deviation per node")
        if intercepts.shape != (count,):
            raise ValueError("One intercept per node")

    @property
    def node_count(self):
        return len(self.weights)

    @property
    def adjacency(self):
        return self.weights != 0


def random_scm(
    node_count,
    edge_probability,
    rng,
    weight_range=(0.5, 2.0),
    noise_range=(0.5, 1.5),
):
    """Random DAG (random order, independent edges), weights of random sign
    with magnitude uniform in ``weight_range``, noise deviations uniform in
    ``noise_range``, zero intercepts."""
    low, high = weight_range
    if not 0 < low <= high:
        raise ValueError("Weight magnitudes must be positive")
    if not 0 < noise_range[0] <= noise_range[1]:
        raise ValueError("Noise deviations must be positive")
    space = EdgeSpace.from_admissible(~np.eye(node_count, dtype=bool))
    adjacency = space.adjacency(random_dag(space, rng, edge_probability))
    magnitude = rng.uniform(low, high, size=(node_count, node_count))
    sign = rng.choice((-1.0, 1.0), size=(node_count, node_count))
    weights = np.where(adjacency, sign * magnitude, 0.0)
    noise_std = rng.uniform(*noise_range, size=node_count)
    return LinearSCM(weights, noise_std)


def _intervened(scm, added_std, do):
    """Weights, noise deviations and intercepts of the intervened model.

    ``added_std`` maps a node to the deviation of the extra noise;
    ``do`` maps a node to (c, t): x_k := c + t e'_k.
    """
    weights = np.array(scm.weights)
    noise_std = np.array(scm.noise_std)
    intercepts = np.array(scm.intercepts)
    for node, extra in (added_std or {}).items():
        if extra < 0:
            raise ValueError("Added noise needs a non-negative deviation")
        # Two independent Gaussian terms in one equation are one Gaussian
        # term with the summed variance.
        noise_std[node] = np.hypot(noise_std[node], extra)
    for node, (value, deviation) in (do or {}).items():
        if node in (added_std or {}):
            raise ValueError(f"Node {node} has two interventions")
        if deviation < 0:
            raise ValueError("A do value needs a non-negative deviation")
        weights[:, node] = 0.0
        noise_std[node] = deviation
        intercepts[node] = value
    return weights, noise_std, intercepts


def means(scm, added_std=None, do=None):
    """Expected value of x, optionally under interventions."""
    weights, _, intercepts = _intervened(scm, added_std, do)
    return intercepts @ np.linalg.inv(np.eye(scm.node_count) - weights)


def covariance(scm, added_std=None, do=None):
    """Cov(x) = (I - W)^-T diag(s^2) (I - W)^-1, optionally intervened."""
    weights, noise_std, _ = _intervened(scm, added_std, do)
    inverse = np.linalg.inv(np.eye(scm.node_count) - weights)
    return inverse.T @ np.diag(noise_std**2) @ inverse


def sample(scm, count, rng, added_std=None, do=None):
    """Ancestral sampling of ``count`` rows, optionally intervened."""
    weights, noise_std, intercepts = _intervened(scm, added_std, do)
    noise = rng.standard_normal((count, scm.node_count))
    samples = np.zeros((count, scm.node_count))
    for node in topological_order(weights != 0):
        parents = np.flatnonzero(weights[:, node])
        samples[:, node] = (
            samples[:, parents] @ weights[parents, node]
            + intercepts[node]
            + noise_std[node] * noise[:, node]
        )
    return samples


def make_dataset(
    scm,
    rng,
    observational=300,
    interventional=100,
    targets=None,
    kind=NOISE,
    alpha=1.0,
    do_value=0.0,
    standardise=True,
    names=None,
):
    """Observational regime and one regime per target node.

    The intervention on k has the deviation t_k = alpha * sd(x_k), with
    sd(x_k) the observational standard deviation of the model. For
    ``kind="do"``, x_k := do_value + t_k e'_k.

    ``standardise`` centres and scales every regime by the mean and the
    standard deviation of regime 0, the way real data would be treated;
    the true weights then become W[j, i] sd_j / sd_i and the noise
    deviations s_i / sd_i, with sd the scales that were used.
    """
    count = scm.node_count
    targets = tuple(range(count)) if targets is None else tuple(targets)
    if alpha < 0:
        raise ValueError("The intervention deviation must be non-negative")
    spread = np.sqrt(np.diag(covariance(scm)))
    regimes = [Regime(sample(scm, observational, rng))]
    for node in targets:
        deviation = alpha * spread[node]
        if kind == NOISE:
            samples = sample(
                scm, interventional, rng, added_std={node: deviation}
            )
        elif kind == DO:
            samples = sample(
                scm, interventional, rng, do={node: (do_value, deviation)}
            )
        else:
            raise ValueError(f"Unknown intervention {kind!r}")
        regimes.append(Regime(samples, (node,), kind))
    weights, noise_std = scm.weights, scm.noise_std
    if standardise:
        centre = regimes[0].samples.mean(axis=0)
        scale = regimes[0].samples.std(axis=0, ddof=1)
        regimes = [
            Regime(
                (regime.samples - centre) / scale, regime.targets, regime.kind
            )
            for regime in regimes
        ]
        weights = weights * scale[:, None] / scale[None, :]
        noise_std = noise_std / scale
    names = (
        tuple(f"x{node}" for node in range(count)) if names is None else names
    )
    return Dataset(
        names=names,
        regimes=tuple(regimes),
        admissible=~np.eye(count, dtype=bool),
        noise_std=noise_std,
        true_adjacency=scm.adjacency,
        true_weights=weights,
    )
