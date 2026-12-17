### The library's pooled score with a noise variance per regime against the GnIES likelihood (every node a target): loss of a single-edge reversal minus loss of the true graph, 71 reversals in 20 datasets of the base condition of experiment 1

| pair | median absolute gap | largest absolute gap | same sign |
|---|---|---|---|
| library − GnIES | 6.21e-01 | 7.79e+00 | 1.000 |
| library, centred in each regime − GnIES | 6.82e-13 | 2.43e-07 | 1.000 |
| library, centred in each regime − GnIES, at most 10 000 alternating steps | 6.25e-13 | 3.34e-11 | 1.000 |
| GnIES − GnIES, at most 10 000 alternating steps | 2.27e-13 | 2.43e-07 | 1.000 |

Gaps in nats; the differences themselves (GnIES) range from 2.8 to 581.8.
GnIES centres every environment (an intercept per regime); the library fits one intercept shared by the regimes.
GnIES: the package with its defaults, at most 10 alternating steps of the fit of the coefficients and the noise variances of a node; GnIES, at most 10 000 alternating steps: the same with that limit. The package stops earlier when no value moves by more than 1e-16 and does not record which rule stopped a fit, so neither variant is known to have converged.

### The paper's own-shift criterion against the GnIES score with every variable declared intervened: the library's local score minus the package's, every node and set of parents of the first 20 datasets of each condition of experiment 1 where every regime enters every fit

| condition | price of an edge | local scores | smallest difference | largest difference | package above by more than 1e-06 | the same, GnIES, at most 10 000 alternating steps | largest \|difference\| at the true parents | same best DAG of 5 nodes |
|---|---|---|---|---|---|---|---|---|
| base | 1×BIC | 1600 | -5.15e-03 | 1.43e-11 | 12 of 1600 | 0 of 1600 | 4.3e-12 | 20 of 20 |
| base | 2×BIC | 1600 | -5.15e-03 | 1.42e-11 | 12 of 1600 | 0 of 1600 | 4.3e-12 | 20 of 20 |
| rows 100/33 | 1×BIC | 1600 | -1.11e-02 | 5.27e-12 | 17 of 1600 | 0 of 1600 | 2.2e-12 | 20 of 20 |
| rows 100/33 | 2×BIC | 1600 | -1.11e-02 | 5.29e-12 | 17 of 1600 | 0 of 1600 | 2.2e-12 | 20 of 20 |
| rows 1000/333 | 1×BIC | 1600 | -3.74e-02 | 3.91e-11 | 24 of 1600 | 0 of 1600 | 1.8e-11 | 20 of 20 |
| rows 1000/333 | 2×BIC | 1600 | -3.74e-02 | 3.91e-11 | 24 of 1600 | 0 of 1600 | 1.8e-11 | 20 of 20 |
| 2 random targets | 1×BIC | 1600 | -3.62e+00 | 9.32e-12 | 14 of 1600 | 0 of 1600 | 6.8e-12 | 20 of 20 |
| 2 random targets | 2×BIC | 1600 | -3.62e+00 | 9.44e-12 | 14 of 1600 | 0 of 1600 | 6.8e-12 | 20 of 20 |
| 1 random target | 1×BIC | 1600 | -1.60e-03 | 6.76e-12 | 5 of 1600 | 0 of 1600 | 7.0e-12 | 20 of 20 |
| 1 random target | 2×BIC | 1600 | -1.60e-03 | 6.71e-12 | 5 of 1600 | 0 of 1600 | 7.2e-12 | 20 of 20 |
| α=0.5 | 1×BIC | 1600 | -2.69e-07 | 1.30e-11 | 0 of 1600 | — | 5.2e-12 | 20 of 20 |
| α=0.5 | 2×BIC | 1600 | -2.69e-07 | 1.27e-11 | 0 of 1600 | — | 5.5e-12 | 20 of 20 |
| α=2 | 1×BIC | 1600 | -2.47e+01 | 8.21e-11 | 160 of 1600 | 2 of 1600 | 7.5e-12 | 20 of 20 |
| α=2 | 2×BIC | 1600 | -2.47e+01 | 8.21e-11 | 160 of 1600 | 2 of 1600 | 7.7e-12 | 20 of 20 |
| noise, hidden targets | 1×BIC | 1600 | -5.15e-03 | 1.43e-11 | 12 of 1600 | 0 of 1600 | 4.3e-12 | 20 of 20 |
| noise, hidden targets | 2×BIC | 1600 | -5.15e-03 | 1.42e-11 | 12 of 1600 | 0 of 1600 | 4.3e-12 | 20 of 20 |
| do, hidden targets | 1×BIC | 1600 | -5.90e-01 | 2.11e-11 | 46 of 1600 | 0 of 1600 | 5.7e-12 | 20 of 20 |
| do, hidden targets | 2×BIC | 1600 | -5.90e-01 | 2.11e-11 | 46 of 1600 | 0 of 1600 | 5.7e-12 | 20 of 20 |
| all | 1×BIC | 14400 | -2.47e+01 | 8.21e-11 | 290 of 14400 | 2 of 12800 | 1.8e-11 | 180 of 180 |
| all | 2×BIC | 14400 | -2.47e+01 | 8.21e-11 | 290 of 14400 | 2 of 12800 | 1.8e-11 | 180 of 180 |
| all | both | 28800 | -2.47e+01 | 8.21e-11 | 580 of 28800 | 4 of 25600 | 1.8e-11 | 360 of 360 |

Differences in nats. The criteria “regime, own shift” and “regime, own shift + γ=ln(m)/2” of experiment 1 against GnIESScore(data, every variable, lmbda = c ln(N)/2) with its other settings at their defaults (at most 10 alternating steps, tolerance 1e-16), c the multiple of the BIC price and N the rows of the dataset; the package's local score -1/2 Σ_r n_r (1 + ln ω_r) - λ (|S| + R), R regimes, is negated and less N/2 and λ R to stand on the library's sign and constant.
Package above: local scores where the package exceeds the library by more than 1e-06 nats, a worse fit of the node. GnIES, at most 10 000 alternating steps: the same with that limit, run only on the conditions and prices where the defaults leave such a local score (— elsewhere); in the rows of all conditions, over the conditions and prices where it ran.
At the true parents: the parent set of each node in the true graph. Same best DAG: datasets on which the DAGs of least loss over every DAG of the 5 nodes, the exact enumeration of the library on each table of local scores (minimisers within its tolerance), are the same under both.
Conditions: base, rows 100/33, rows 1000/333, 2 random targets, 1 random target, α=0.5, α=2, noise, hidden targets, do, hidden targets; where every regime enters the fit of every node (hidden targets or noise interventions), the paper's own-shift score and the GnIES score are one likelihood.
