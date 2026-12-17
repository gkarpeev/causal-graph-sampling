"""The new criterion on the silica dispersion task of laboratory 3.

Of the laboratory 3 tasks only the dispersion ones are linear: n^2 - 1 =
sum_k theta_k phi_k(x), with seven term columns for silica (three
Sellmeier resonances, four polynomial terms) and a noise scale s(x) per
row. Dividing every row by s(x) turns the weighted fit into an ordinary
one without intercept, so the task becomes a ``Dataset`` of eight
variables (seven terms, one target) with term -> target edges only, known
noise sigma = 1, and the score with ``noise="known"``, ``center=False``.
The coupled circuits (the task with 32 graphs) cannot be written this
way: the current is a nonlinear function of the circuit parameters (the
solution of an ODE), so no linear SCM reproduces its J(G).

With lambda = 0 the local score of the target equals the laboratory 3
J(G) = chi2/2 + ln(m)/2 |G| on every graph whose least-squares estimate
lies inside the laboratory 3 parameter bounds. On the others laboratory 3
stops at a bound and its chi2 is larger. The whole-graph loss adds the
scores of the seven term nodes, which have no admissible parents and are
the same constant for every graph. Eleven graphs have regressors so close
to collinear that the moment form refuses them; none of them is interior.

With lambda > 0 the two criteria differ in definition, not in rounding:

* laboratory 3 intervenes by adding noise alpha s(x) xi to the response at
  the same inputs (three realisations of xi); here an intervention is a
  separate regime with its own rows;
* laboratory 3 resamples residuals around the fit of the graph at a fixed
  design; here rows are resampled together with their inputs, separately
  in each regime;
* laboratory 3 fits within parameter bounds and declares an edge unstable
  (u = 1) when its estimates stick to a bound or do not vary; here there
  are no bounds and no such rule;
* laboratory 3 measures the way to deletion from the ablation value of
  the edge (R2 = 1e-6 ohm in the circuits), here from zero;
* laboratory 3 averages W1 over the realisations before dividing and
  clipping, u = min(1, mean_r W1_r / W1_0); here each regime is divided
  and clipped first, u = mean_r min(1, W1_r / W1_0).
"""

from types import SimpleNamespace

import numpy as np
import pytest

from dagselect import (
    DagScorer,
    Dataset,
    Regime,
    ScoreOptions,
    bipartite_admissible,
)
from dagselect.scoring import RANK_TOLERANCE
from emlab import lab2_config as material
from emlab.intervention import Regression
from emlab.lab3_config import (
    DEFAULT_CONFIG,
    POLYNOMIAL_BOUNDS,
    POLYNOMIAL_POWERS,
)
from emlab.lab3_scoring import GraphScorer
from graphmh import all_masks

# Fused silica, wavelength in micrometres. Malitson (1965),
# https://doi.org/10.1364/JOSA.55.001205 (refractiveindex.info, CC0).
AMPLITUDES = np.array([0.6961663, 0.4079426, 0.8974794])
RESONANCES = np.array([0.0684043, 0.1162414, 9.896161])


class SilicaPredictor:
    """Three Sellmeier terms and four candidate polynomial terms."""

    def design(self, x):
        squared = x[:, None] ** 2
        sellmeier = squared / (squared - RESONANCES**2)
        return np.column_stack(
            [sellmeier, *(x ** float(p) for p in POLYNOMIAL_POWERS)]
        )

    def __call__(self, x, theta):
        return self.design(x) @ theta


@pytest.fixture(scope="module")
def silica():
    config = material.DEFAULT_CONFIG
    name, limits = material.MATERIAL_SPECS[0]
    assert name == "silica"
    x = np.linspace(*limits, config.material_train_points)
    # Preserve the order of operations in the published index formula.
    n2 = np.ones_like(x)
    for a, b in zip(AMPLITUDES, RESONANCES):
        n2 += a * x * x / (x * x - b**2)
    truth = np.sqrt(n2) ** 2 - 1
    scale = material.MATERIAL_NOISE_SCALE * (1 + x / x.max())
    rng = np.random.default_rng(config.seed + material.MATERIAL_SEED_OFFSET)
    powers = POLYNOMIAL_POWERS
    model = Regression(
        x=x,
        y=truth + rng.normal(size=len(x)) * scale,
        scale=scale,
        names=("a1", "a2", "a3", *(f"c{p}" for p in powers)),
        predict=SilicaPredictor(),
        initial=np.r_[AMPLITUDES, np.zeros(len(powers))],
        bounds=tuple(
            np.r_[np.full(len(AMPLITUDES), a), np.full(len(powers), b)]
            for a, b in zip(
                material.MATERIAL_AMPLITUDE_BOUNDS, POLYNOMIAL_BOUNDS
            )
        ),
    )
    subscripts = str.maketrans("-0123456789", "₋₀₁₂₃₄₅₆₇₈₉")
    problem = SimpleNamespace(
        dataset=SimpleNamespace(model=model),
        edges=tuple(
            SimpleNamespace(label=key.translate(subscripts), ablation=0.0)
            for key in model.names
        ),
    )
    terms = model.predict.design(model.x) / model.scale[:, None]
    target = model.y / model.scale
    count = terms.shape[1]
    dataset = Dataset(
        names=tuple(edge.label for edge in problem.edges) + ("n² − 1",),
        regimes=(Regime(np.column_stack([terms, target])),),
        admissible=bipartite_admissible(count + 1, range(count), (count,)),
        noise_std=np.ones(count + 1),
    )
    return problem, dataset, terms, target


def test_lab3_criterion_without_intervention_is_the_new_one(silica):
    problem, dataset, terms, target = silica
    count = terms.shape[1]
    # Candidate edges keep the order of the laboratory 3 edges.
    assert dataset.space.edges == tuple((k, count) for k in range(count))
    lab3 = GraphScorer(problem, DEFAULT_CONFIG)
    scorer = DagScorer(
        dataset,
        ScoreOptions(noise="known", center=False),
        np.random.default_rng(0),
    )
    constant = sum(scorer.local(k, ()).total for k in range(count))
    lower, upper = (np.asarray(b, float) for b in problem.dataset.model.bounds)
    outcome = {"interior": 0, "bounded": 0, "refused": 0}
    for mask in all_masks(count):
        free = np.array(mask)
        expected = lab3.parts(mask, weight=0.0).total
        columns = terms[:, free]
        norms = np.linalg.norm(columns, axis=0)
        cosines = (columns / norms).T @ (columns / norms)
        if free.any() and np.linalg.eigvalsh(cosines)[0] < RANK_TOLERANCE:
            outcome["refused"] += 1
            with pytest.raises(ValueError, match="collinear"):
                scorer.loss(mask)
            continue
        estimate = np.linalg.lstsq(columns, target, rcond=None)[0]
        inside = np.all((estimate > lower[free]) & (estimate < upper[free]))
        value = scorer.local(count, tuple(np.flatnonzero(free))).total
        assert scorer.loss(mask) - value == pytest.approx(constant, rel=1e-12)
        if inside:
            outcome["interior"] += 1
            # The moments lose log10(y'y / RSS) ~ 9 digits by cancellation;
            # the laboratory 3 optimiser stops at a relative 1e-10.
            assert value == pytest.approx(expected, rel=1e-5)
        else:
            outcome["bounded"] += 1
            assert expected > value * (1 + 1e-3)
    assert outcome == {"interior": 46, "bounded": 71, "refused": 11}
