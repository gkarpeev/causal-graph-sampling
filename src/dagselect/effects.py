"""Did an intervention on node k visibly change the distribution of x_c?

For every regime with a single target k and every other node c, a
two-sample Kolmogorov-Smirnov test compares x_c in regime 0 with x_c in
that regime. A noise intervention adds zero-mean noise, which leaves the
mean of every descendant in place and widens its distribution, so for it
the test compares spreads: the absolute deviations of each sample from its
own median, which makes the test blind to a shift of location. A do
intervention can move both location and spread, so its test compares the
values themselves.

A significant effect means that k is an ancestor of c, not necessarily a
parent. Regimes with several targets are not used, and an ``"unknown"``
regime names no target, so nothing is tested in it. When several regimes
target the same node, the smallest p-value times their number (Bonferroni)
is kept.
"""

from dataclasses import dataclass

import numpy as np
from scipy.stats import ks_2samp

from .data import NOISE


@dataclass(frozen=True, eq=False)
class EffectTable:
    """p[k, c]: p-value of "the intervention on k changed x_c"; NaN where
    nothing was tested (the diagonal and nodes never intervened on)."""

    p_values: np.ndarray
    level: float

    @property
    def tested(self):
        return ~np.isnan(self.p_values)

    @property
    def significant(self):
        """Pairs (k, c) whose test rejects at ``level``; False if untested."""
        return self.tested & (
            np.nan_to_num(self.p_values, nan=1.0) < self.level
        )


def _spread(values):
    return np.abs(values - np.median(values))


def effect_p_value(before, after, kind):
    """KS p-value for one variable: spreads for noise, values for do."""
    if kind == NOISE:
        before, after = _spread(before), _spread(after)
    return float(ks_2samp(before, after).pvalue)


def effect_tests(dataset, level=0.05):
    """Table of p-values over (intervened node, other node)."""
    if not 0 < level < 1:
        raise ValueError("The test level must lie in (0, 1)")
    count = dataset.node_count
    collected = {}
    reference = dataset.regimes[0].samples
    for regime in dataset.interventional:
        if len(regime.targets) != 1:
            continue
        (target,) = regime.targets
        for node in range(count):
            if node != target:
                collected.setdefault((target, node), []).append(
                    effect_p_value(
                        reference[:, node],
                        regime.samples[:, node],
                        regime.kind,
                    )
                )
    p_values = np.full((count, count), np.nan)
    for pair, values in collected.items():
        p_values[pair] = min(1.0, len(values) * min(values))
    p_values.setflags(write=False)
    return EffectTable(p_values=p_values, level=level)
