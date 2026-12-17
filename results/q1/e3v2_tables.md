### E3 v2: settings of the genetic algorithms chosen on the tuning datasets

| size, criterion and targets | GA crossover, tuned | hit share / median evaluations up to the first hit, B + 1 without one / mean evaluated graphs | GA diffusion, tuned | hit share / median evaluations up to the first hit, B + 1 without one / mean evaluated graphs |
|---|---|---|---|---|
| n=5, pooled + W λ=1, known targets | GA crossover P=20 Q=1, repair | 1.00 / 329.5 / 1024 | GA diffusion K=5 N=20 moves×0.25, repair | 1.00 / 141 / 984 |
| n=8, pooled + W λ=1, known targets | GA crossover P=20 Q=1, repair | 1.00 / 1443.5 / 4096 | GA diffusion K=5 N=20 moves×0.25, repair | 1.00 / 777.5 / 4096 |
| n=10, pooled + W λ=1, known targets | GA crossover P=20 Q=2, repair | 1.00 / 3071.5 / 8192 | GA diffusion K=5 N=20 moves×0.25, repair | 1.00 / 1797.5 / 8192 |
| n=5, pooled + W λ=1, hidden targets | GA crossover P=20 Q=1, repair | 0.50 / >1024 / 1024 | GA diffusion K=20 N=20 moves×0.25, repair | 0.93 / 474 / 1024 |
| n=8, pooled + W λ=1, hidden targets | GA crossover P=20 Q=1, repair | 0.30 / >4096 / 4096 | GA diffusion K=20 N=20 moves×0.25, repair | 0.37 / >4096 / 4096 |
| n=10, pooled + W λ=1, hidden targets | GA crossover P=20 Q=1, repair | 0.37 / >8192 / 8192 | GA diffusion K=20 N=100 moves×0.25, repair | 0.30 / >8192 / 8192 |

Chosen by the hit share, ties broken by the median number of evaluated graphs up to the first hit of the exact minimum (B + 1 without one), then by the order of the grid. The tuning datasets share no seed with the evaluation. moves×s scales the four move probabilities of the diffusion algorithm by s.
A tuning dataset without an exact reference is left out for every setting, so that all are judged on the same datasets (the tuning of the price of an edge counts instead a dataset that could not be built as a failed run at every multiplier). Hit share: the tuning datasets with an exact reference on which the setting reached the exact minimum within B, a failed run counted as a miss, [k failed] the failed runs. The tie-breaker is the median over the same datasets of the number of evaluated graphs up to the first that reaches the exact minimum, counted as B + 1 where none did within B, a failed run included. The mean of the evaluated graphs is over the runs that finished, [k] their number when it is smaller.

### E3 v2, H2: at equal budget MH finds the exact minimum no less often than the genetic algorithm

| size, criterion and targets | genetic algorithm | hit MH / GA | only MH : only GA | McNemar p | evaluations to the first hit, median MH / GA | fewer evaluations: MH : GA | Wilcoxon p |
|---|---|---|---|---|---|---|---|
| n=5, pooled + W λ=1, known targets | GA crossover, tuned | 1.00 / 1.00 | 0:0 | 1 | 118 / 329 | 97:3 (ranks 5040:10) | <1e-4 (normal) |
| n=5, pooled + W λ=1, known targets | GA diffusion, tuned | 1.00 / 1.00 | 0:0 | 1 | 118 / 125.5 | 58:42 (ranks 3121.5:1928.5) | 0.04 (normal) |
| n=5, pooled + W λ=1, known targets | GA crossover | 1.00 / 0.80 | 20:0 | <1e-4 | 118 / 299 | 91:9 (ranks 4950:100) | <1e-4 (normal) |
| n=5, pooled + W λ=1, known targets | GA diffusion | 1.00 / 1.00 | 0:0 | 1 | 118 / 151 | 64:36 (ranks 3776.5:1273.5) | <1e-4 (normal) |
| n=8, pooled + W λ=1, known targets | GA crossover, tuned | 1.00 / 0.98 | 2:0 | 0.5 | 654.5 / 1364.5 | 97:3 (ranks 5023:27) | <1e-4 (normal) |
| n=8, pooled + W λ=1, known targets | GA diffusion, tuned | 1.00 / 1.00 | 0:0 | 1 | 654.5 / 815 | 70:30 (ranks 3953.5:1096.5) | <1e-4 (normal) |
| n=8, pooled + W λ=1, known targets | GA crossover | 1.00 / 0.07 | 93:0 | <1e-4 | 654.5 / >4096 | 99:1 (ranks 5048:2) | <1e-4 (normal) |
| n=8, pooled + W λ=1, known targets | GA diffusion | 1.00 / 0.90 | 10:0 | 0.002 | 654.5 / 2088 | 99:1 (ranks 5049:1) | <1e-4 (normal) |
| n=10, pooled + W λ=1, known targets | GA crossover, tuned | 1.00 / 1.00 | 0:0 | 1 | 1378 / 3071.5 | 99:1 (ranks 5049:1) | <1e-4 (normal) |
| n=10, pooled + W λ=1, known targets | GA diffusion, tuned | 1.00 / 0.99 | 1:0 | 1 | 1378 / 1815 | 78:22 (ranks 4347:703) | <1e-4 (normal) |
| n=10, pooled + W λ=1, known targets | GA crossover | 1.00 / 0.00 | 100:0 | <1e-4 | 1378 / >8192 | 100:0 (ranks 5050:0) | <1e-4 (normal) |
| n=10, pooled + W λ=1, known targets | GA diffusion | 1.00 / 0.68 | 32:0 | <1e-4 | 1378 / 6679 | 100:0 (ranks 5050:0) | <1e-4 (normal) |
| n=5, pooled + W λ=1, hidden targets | GA crossover, tuned | 0.99 / 0.63 | 36:0 | <1e-4 | 203 / 855.5 | 96:3 (ranks 4941:9) | <1e-4 (normal) |
| n=5, pooled + W λ=1, hidden targets | GA diffusion, tuned | 0.99 / 0.94 | 5:0 | 0.062 | 203 / 483.5 | 87:12 (ranks 4604:346) | <1e-4 (normal) |
| n=5, pooled + W λ=1, hidden targets | GA crossover | 0.99 / 0.22 | 77:0 | <1e-4 | 203 / >1024 | 93:6 (ranks 4905:45) | <1e-4 (normal) |
| n=5, pooled + W λ=1, hidden targets | GA diffusion | 0.99 / 0.66 | 33:0 | <1e-4 | 203 / 628.5 | 84:14 (ranks 4600:251) | <1e-4 (normal) |
| n=8, pooled + W λ=1, hidden targets | GA crossover, tuned | 0.68 / 0.38 | 36:6 | <1e-4 | 2711 / >4096 | 53:21 (ranks 2257.5:517.5) | <1e-4 (normal) |
| n=8, pooled + W λ=1, hidden targets | GA diffusion, tuned | 0.68 / 0.46 | 35:13 | 0.0021 | 2711 / >4096 | 61:20 (ranks 2686:635) | <1e-4 (normal) |
| n=8, pooled + W λ=1, hidden targets | GA crossover | 0.68 / 0.00 | 68:0 | <1e-4 | 2711 / >4096 | 68:0 (ranks 2346:0) | <1e-4 (normal) |
| n=8, pooled + W λ=1, hidden targets | GA diffusion | 0.68 / 0.03 | 66:1 | <1e-4 | 2711 / >4096 | 67:2 (ranks 2369:46) | <1e-4 (normal) |
| n=10, pooled + W λ=1, hidden targets | GA crossover, tuned | 0.49 / 0.34 | 27:12 | 0.024 | >8192 / >8192 | 39:22 (ranks 1289:602) | 0.014 (normal) |
| n=10, pooled + W λ=1, hidden targets | GA diffusion, tuned | 0.49 / 0.18 | 36:5 | <1e-4 | >8192 / >8192 | 46:8 (ranks 1341:144) | <1e-4 (normal) |
| n=10, pooled + W λ=1, hidden targets | GA crossover | 0.49 / 0.00 | 49:0 | <1e-4 | >8192 / >8192 | 49:0 (ranks 1225:0) | <1e-4 (exact) |
| n=10, pooled + W λ=1, hidden targets | GA diffusion | 0.49 / 0.00 | 49:0 | <1e-4 | >8192 / >8192 | 49:0 (ranks 1225:0) | <1e-4 (exact) |

MH is MH with the uniform proposal, 4 chains, T=1, untuned. Evaluations to the first hit count B + 1 where the exact minimum was not reached. Paired by dataset, on the datasets with an exact reference. McNemar: a failed run is a miss, [a / b failed] counts them; Wilcoxon: the datasets where both ran, [k] their number when it is smaller, n/a (no pairs) where there is none. Fewer evaluations: the pairs in which MH needed fewer : the genetic algorithm did, equal pairs (both B + 1 among them) left out as by the test. p-values are two-sided, not corrected for the number of comparisons; McNemar's is exact.
Wilcoxon signed-rank: equal pairs are dropped first; p from the exact distribution of the statistic (exact) when no two absolute differences are equal and at most 50 pairs differ, otherwise from its normal approximation with the correction for ties (normal).
Ranks x:y beside the counts a:b of the pairs in which each side is ahead: the sums of the ranks of the absolute differences over those pairs, in the same order, equal pairs left out and equal differences given their mean rank. The signed-rank test reads the ranks, not the counts: a side can be ahead in more pairs and behind by the sums of ranks, and the test then leans to the side of the larger sum.

### E3, n=5, B=1024: how spread π is in each setting, and the methods against it

| criterion and targets | method | probability of the mode of π, median | minimisers, median | mass of π covered at B, median | covered ≥ 0.9 | largest difference from π over the edges, median: weights / frequencies / final |
|---|---|---|---|---|---|---|
| pooled + W λ=1, known targets | π | 0.987 | 1.0 | — | — | — |
| pooled + W λ=1, known targets | MH uniform | — | — | 1.000 | 1.000 | 0.000 / 0.002 / 0.005 |
| pooled + W λ=1, known targets | MH locally balanced | — | — | 1.000 | 0.690 | 0.000 / 0.750 / 0.750 |
| pooled + W λ=1, known targets | MH lab 3 informed, reversal 1 | — | — | 1.000 | 1.000 | 0.000 / 0.002 / 0.006 |
| pooled + W λ=1, known targets | population MH | — | — | 1.000 | 1.000 | 0.000 / 0.004 / 0.011 |
| pooled + W λ=1, known targets | MH T=0.3 | — | — | 1.000 | 1.000 | 0.000 / 0.010 / 0.008 |
| pooled + W λ=1, known targets | MH T=0.1 | — | — | 1.000 | 1.000 | 0.000 / 0.011 / 0.011 |
| pooled + W λ=1, known targets | GA crossover | — | — | 1.000 | 0.800 | 0.000 / — / 0.499 |
| pooled + W λ=1, known targets | GA crossover, repair | — | — | 1.000 | 1.000 | 0.000 / — / 0.448 |
| pooled + W λ=1, known targets | GA diffusion | — | — | 1.000 | 1.000 | 0.000 / — / 0.297 |
| pooled + W λ=1, known targets | GA diffusion, repair | — | — | 1.000 | 1.000 | 0.000 / — / 0.297 |
| pooled + W λ=1, known targets | greedy, restarts | — | — | 1.000 | 1.000 | 0.000 / — / 0.091 |
| pooled + W λ=1, known targets | GA crossover, copies kept | — | — | 1.000 | 0.600 | 0.000 / — / 0.023 |
| pooled + W λ=1, known targets | GA diffusion, no elitism | — | — | 1.000 | 0.990 | 0.000 / — / 0.995 |
| pooled + W λ=1, known targets | GA crossover, tuned | — | — | 1.000 | 1.000 | 0.000 / — / 0.448 |
| pooled + W λ=1, known targets | GA diffusion, tuned | — | — | 1.000 | 1.000 | 0.000 / — / 0.297 |
| pooled + W λ=1, hidden targets | π | 0.332 | 1.0 | — | — | — |
| pooled + W λ=1, hidden targets | MH uniform | — | — | 0.999 | 0.960 | 0.001 / 0.052 / 0.300 |
| pooled + W λ=1, hidden targets | MH locally balanced | — | — | 0.996 | 0.790 | 0.003 / 0.477 / 0.495 |
| pooled + W λ=1, hidden targets | MH lab 3 informed, reversal 1 | — | — | 0.999 | 0.970 | 0.001 / 0.051 / 0.330 |
| pooled + W λ=1, hidden targets | population MH | — | — | 0.999 | 0.980 | 0.001 / 0.133 / 0.248 |
| pooled + W λ=1, hidden targets | MH T=0.3 | — | — | 0.973 | 0.660 | 0.022 / 0.373 / 0.451 |
| pooled + W λ=1, hidden targets | MH T=0.1 | — | — | 0.647 | 0.310 | 0.269 / 0.579 / 0.573 |
| pooled + W λ=1, hidden targets | GA crossover | — | — | 0.054 | 0.100 | 0.881 / — / 0.858 |
| pooled + W λ=1, hidden targets | GA crossover, repair | — | — | 0.808 | 0.450 | 0.175 / — / 0.385 |
| pooled + W λ=1, hidden targets | GA diffusion | — | — | 0.805 | 0.420 | 0.152 / — / 0.378 |
| pooled + W λ=1, hidden targets | GA diffusion, repair | — | — | 0.956 | 0.600 | 0.039 / — / 0.319 |
| pooled + W λ=1, hidden targets | greedy, restarts | — | — | 0.913 | 0.530 | 0.066 / — / 0.521 |
| pooled + W λ=1, hidden targets | GA crossover, copies kept | — | — | 0.004 | 0.010 | 0.972 / — / 0.980 |
| pooled + W λ=1, hidden targets | GA diffusion, no elitism | — | — | 0.322 | 0.110 | 0.527 / — / 0.968 |
| pooled + W λ=1, hidden targets | GA crossover, tuned | — | — | 0.808 | 0.450 | 0.175 / — / 0.385 |
| pooled + W λ=1, hidden targets | GA diffusion, tuned | — | — | 0.992 | 0.790 | 0.007 / — / 0.288 |

π(G) ∝ exp(-J(G)) over the DAGs, J the loss of the criterion with its price; its mode has the probability exp(-ln Z_rel), the share of every minimiser. Weights: the distinct graphs a method evaluated within B, each weighted by exp(-J); frequencies: the states the chains or members kept after the burn-in, samplers only; final: the final population.
A share of successes counts a failed run as no success, over the datasets that have an exact reference; [k failed] counts such runs. Other cells are over the runs that finished, [k] their number when it is smaller.

### E3, n=8, B=4096: how spread π is in each setting, and the methods against it

| criterion and targets | method | probability of the mode of π, median | minimisers, median | mass of π covered at B, median | covered ≥ 0.9 | largest difference from π over the edges, median: weights / frequencies / final |
|---|---|---|---|---|---|---|
| pooled + W λ=1, known targets | π | 0.923 | 1.0 | — | — | — |
| pooled + W λ=1, known targets | MH uniform | — | — | 1.000 | 1.000 | 0.000 / 0.004 / 0.047 |
| pooled + W λ=1, known targets | MH locally balanced | — | — | 0.000 | 0.190 | 1.000 / 0.750 / 0.750 |
| pooled + W λ=1, known targets | MH lab 3 informed, reversal 1 | — | — | 1.000 | 1.000 | 0.000 / 0.004 / 0.037 |
| pooled + W λ=1, known targets | population MH | — | — | 1.000 | 1.000 | 0.000 / 0.017 / 0.123 |
| pooled + W λ=1, known targets | MH T=0.3 | — | — | 0.998 | 0.960 | 0.001 / 0.250 / 0.250 |
| pooled + W λ=1, known targets | MH T=0.1 | — | — | 0.998 | 0.950 | 0.001 / 0.250 / 0.250 |
| pooled + W λ=1, known targets | GA crossover | — | — | 0.000 | 0.070 | 1.000 / — / 1.000 |
| pooled + W λ=1, known targets | GA crossover, repair | — | — | 1.000 | 0.980 | 0.000 / — / 0.049 |
| pooled + W λ=1, known targets | GA diffusion | — | — | 0.998 | 0.890 | 0.001 / — / 0.196 |
| pooled + W λ=1, known targets | GA diffusion, repair | — | — | 0.990 | 0.950 | 0.004 / — / 0.196 |
| pooled + W λ=1, known targets | greedy, restarts | — | — | 0.999 | 0.980 | 0.000 / — / 0.200 |
| pooled + W λ=1, known targets | GA crossover, copies kept | — | — | 0.000 | 0.060 | 1.000 / — / 1.000 |
| pooled + W λ=1, known targets | GA diffusion, no elitism | — | — | 0.000 | 0.000 | 1.000 / — / 1.000 |
| pooled + W λ=1, known targets | GA crossover, tuned | — | — | 1.000 | 0.980 | 0.000 / — / 0.049 |
| pooled + W λ=1, known targets | GA diffusion, tuned | — | — | 1.000 | 1.000 | 0.000 / — / 0.196 |
| pooled + W λ=1, hidden targets | π | 0.296 | 1.0 | — | — | — |
| pooled + W λ=1, hidden targets | MH uniform | — | — | 0.940 | 0.580 | 0.032 / 0.552 / 0.533 |
| pooled + W λ=1, hidden targets | MH locally balanced | — | — | 0.000 | 0.090 | 0.965 / 0.786 / 0.750 |
| pooled + W λ=1, hidden targets | MH lab 3 informed, reversal 1 | — | — | 0.972 | 0.690 | 0.015 / 0.500 / 0.500 |
| pooled + W λ=1, hidden targets | population MH | — | — | 0.861 | 0.480 | 0.081 / 0.623 / 0.616 |
| pooled + W λ=1, hidden targets | MH T=0.3 | — | — | 0.000 | 0.200 | 0.900 / 0.744 / 0.748 |
| pooled + W λ=1, hidden targets | MH T=0.1 | — | — | 0.000 | 0.040 | 0.991 / 0.750 / 0.750 |
| pooled + W λ=1, hidden targets | GA crossover | — | — | 0.000 | 0.000 | 1.000 / — / 1.000 |
| pooled + W λ=1, hidden targets | GA crossover, repair | — | — | 0.005 | 0.260 | 0.963 / — / 0.959 |
| pooled + W λ=1, hidden targets | GA diffusion | — | — | 0.000 | 0.020 | 1.000 / — / 1.000 |
| pooled + W λ=1, hidden targets | GA diffusion, repair | — | — | 0.002 | 0.050 | 0.991 / — / 0.988 |
| pooled + W λ=1, hidden targets | greedy, restarts | — | — | 0.073 | 0.110 | 0.746 / — / 0.667 |
| pooled + W λ=1, hidden targets | GA crossover, copies kept | — | — | 0.000 | 0.010 | 1.000 / — / 1.000 |
| pooled + W λ=1, hidden targets | GA diffusion, no elitism | — | — | 0.000 | 0.000 | 1.000 / — / 1.000 |
| pooled + W λ=1, hidden targets | GA crossover, tuned | — | — | 0.005 | 0.260 | 0.963 / — / 0.959 |
| pooled + W λ=1, hidden targets | GA diffusion, tuned | — | — | 0.238 | 0.230 | 0.513 / — / 0.481 |

π(G) ∝ exp(-J(G)) over the DAGs, J the loss of the criterion with its price; its mode has the probability exp(-ln Z_rel), the share of every minimiser. Weights: the distinct graphs a method evaluated within B, each weighted by exp(-J); frequencies: the states the chains or members kept after the burn-in, samplers only; final: the final population.
A share of successes counts a failed run as no success, over the datasets that have an exact reference; [k failed] counts such runs. Other cells are over the runs that finished, [k] their number when it is smaller.

### E3, n=10, B=8192: how spread π is in each setting, and the methods against it

| criterion and targets | method | probability of the mode of π, median | minimisers, median | mass of π covered at B, median | covered ≥ 0.9 | largest difference from π over the edges, median: weights / frequencies / final |
|---|---|---|---|---|---|---|
| pooled + W λ=1, known targets | π | 0.860 | 1.0 | — | — | — |
| pooled + W λ=1, known targets | MH uniform | — | — | 1.000 | 1.000 | 0.000 / 0.006 / 0.246 |
| pooled + W λ=1, known targets | MH locally balanced | — | — | 0.000 | 0.060 | 1.000 / 1.000 / 1.000 |
| pooled + W λ=1, known targets | MH lab 3 informed, reversal 1 | — | — | 1.000 | 1.000 | 0.000 / 0.005 / 0.244 |
| pooled + W λ=1, known targets | population MH | — | — | 1.000 | 1.000 | 0.000 / 0.126 / 0.125 |
| pooled + W λ=1, known targets | MH T=0.3 | — | — | 0.992 | 0.990 | 0.002 / 0.250 / 0.250 |
| pooled + W λ=1, known targets | MH T=0.1 | — | — | 0.992 | 0.960 | 0.002 / 0.250 / 0.250 |
| pooled + W λ=1, known targets | GA crossover | — | — | 0.000 | 0.000 | 1.000 / — / 1.000 |
| pooled + W λ=1, known targets | GA crossover, repair | — | — | 0.999 | 0.980 | 0.000 / — / 0.048 |
| pooled + W λ=1, known targets | GA diffusion | — | — | 0.914 | 0.560 | 0.020 / — / 0.198 |
| pooled + W λ=1, known targets | GA diffusion, repair | — | — | 0.005 | 0.050 | 0.657 / — / 0.555 |
| pooled + W λ=1, known targets | greedy, restarts | — | — | 0.994 | 0.950 | 0.001 / — / 0.250 |
| pooled + W λ=1, known targets | GA crossover, copies kept | — | — | 0.000 | 0.010 | 1.000 / — / 1.000 |
| pooled + W λ=1, known targets | GA diffusion, no elitism | — | — | 0.000 | 0.000 | 1.000 / — / 1.000 |
| pooled + W λ=1, known targets | GA crossover, tuned | — | — | 0.994 | 1.000 | 0.002 / — / 0.048 |
| pooled + W λ=1, known targets | GA diffusion, tuned | — | — | 0.998 | 0.990 | 0.000 / — / 0.195 |
| pooled + W λ=1, hidden targets | π | 0.198 | 1.0 | — | — | — |
| pooled + W λ=1, hidden targets | MH uniform | — | — | 0.513 | 0.370 | 0.362 / 0.711 / 0.743 |
| pooled + W λ=1, hidden targets | MH locally balanced | — | — | 0.000 | 0.030 | 1.000 / 0.990 / 0.999 |
| pooled + W λ=1, hidden targets | MH lab 3 informed, reversal 1 | — | — | 0.047 | 0.360 | 0.694 / 0.704 / 0.745 |
| pooled + W λ=1, hidden targets | population MH | — | — | 0.032 | 0.220 | 0.747 / 0.694 / 0.625 |
| pooled + W λ=1, hidden targets | MH T=0.3 | — | — | 0.000 | 0.090 | 0.999 / 0.759 / 0.750 |
| pooled + W λ=1, hidden targets | MH T=0.1 | — | — | 0.000 | 0.020 | 0.999 / 0.804 / 0.862 |
| pooled + W λ=1, hidden targets | GA crossover | — | — | 0.000 | 0.000 | 1.000 / — / 1.000 |
| pooled + W λ=1, hidden targets | GA crossover, repair | — | — | 0.000 | 0.190 | 0.999 / — / 0.999 |
| pooled + W λ=1, hidden targets | GA diffusion | — | — | 0.000 | 0.000 | 1.000 / — / 1.000 |
| pooled + W λ=1, hidden targets | GA diffusion, repair | — | — | 0.000 | 0.000 | 1.000 / — / 1.000 |
| pooled + W λ=1, hidden targets | greedy, restarts | — | — | 0.000 | 0.020 | 0.993 / — / 0.800 |
| pooled + W λ=1, hidden targets | GA crossover, copies kept | — | — | 0.000 | 0.000 | 1.000 / — / 1.000 |
| pooled + W λ=1, hidden targets | GA diffusion, no elitism | — | — | 0.000 | 0.000 | 1.000 / — / 1.000 |
| pooled + W λ=1, hidden targets | GA crossover, tuned | — | — | 0.000 | 0.190 | 0.999 / — / 0.999 |
| pooled + W λ=1, hidden targets | GA diffusion, tuned | — | — | 0.000 | 0.050 | 0.999 / — / 0.999 |

π(G) ∝ exp(-J(G)) over the DAGs, J the loss of the criterion with its price; its mode has the probability exp(-ln Z_rel), the share of every minimiser. Weights: the distinct graphs a method evaluated within B, each weighted by exp(-J); frequencies: the states the chains or members kept after the burn-in, samplers only; final: the final population.
A share of successes counts a failed run as no success, over the datasets that have an exact reference; [k failed] counts such runs. Other cells are over the runs that finished, [k] their number when it is smaller.

### E3, pooled + W λ=1, known targets, n=5: against the exact landscape, B=1024, 100 datasets

| method | reached the exact minimum | evaluations to reach it, median | final choice = truth, a tie as a uniform pick | final choice = truth, strictly | ties of the final choice | mass of π covered, median [quartiles] | covered ≥ 0.9 | covered ≤ 0.1 | largest difference from π over the edges, median: weights / frequencies / final | mean difference from π over the edges, mean: weights / frequencies / final | Brier against the truth: weights / frequencies / final | graph of the edges above 1/2 + 1e-9 = truth (weights) | largest gap between two chains, median |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| exact π | — | — | — | — | — | 1 | — | — | 0 | 0 | 0.0003 | 0.990 | — |
| MH uniform | 1.000 | 118 | 0.990 | 0.990 | 0.000 | 1.000 [1.000, 1.000] | 1.000 | 0.000 | 0.000 / 0.002 / 0.005 | 0.000 / 0.006 / 0.006 | 0.0003 / 0.0017 / 0.0017 | 0.990 | 0.009 |
| MH locally balanced | 0.690 | 317 | 0.680 | 0.680 | 0.000 | 1.000 [0.002, 1.000] | 0.690 | 0.310 | 0.000 / 0.750 / 0.750 | 0.037 / 0.266 / 0.265 | 0.0369 / 0.1353 / 0.1348 | 0.680 | 1.000 |
| MH lab 3 informed, reversal 1 | 1.000 | 95.5 | 0.990 | 0.990 | 0.000 | 1.000 [1.000, 1.000] | 1.000 | 0.000 | 0.000 / 0.002 / 0.006 | 0.000 / 0.009 / 0.008 | 0.0003 / 0.0023 / 0.0022 | 0.990 | 0.008 |
| population MH | 1.000 | 200 | 0.990 | 0.990 | 0.000 | 1.000 [1.000, 1.000] | 1.000 | 0.000 | 0.000 / 0.004 / 0.011 | 0.000 / 0.017 / 0.016 | 0.0003 / 0.0033 / 0.0028 | 0.990 | 0.011 |
| MH T=0.3 | 1.000 | 119 | 0.990 | 0.990 | 0.000 | 1.000 [1.000, 1.000] | 1.000 | 0.000 | 0.000 / 0.010 / 0.008 | 0.000 / 0.026 / 0.024 | 0.0003 / 0.0094 / 0.0085 | 0.990 | 0.000 |
| MH T=0.1 | 1.000 | 119.5 | 0.990 | 0.990 | 0.000 | 1.000 [1.000, 1.000] | 1.000 | 0.000 | 0.000 / 0.011 / 0.011 | 0.000 / 0.036 / 0.036 | 0.0003 / 0.0148 / 0.0148 | 0.990 | 0.000 |
| GA crossover | 0.800 | 299 | 0.790 | 0.790 | 0.000 | 1.000 [1.000, 1.000] | 0.800 | 0.200 | 0.000 / — / 0.499 | 0.039 / — / 0.138 | 0.0381 / — / 0.0713 | 0.790 | — |
| GA crossover, repair | 1.000 | 329 | 0.990 | 0.990 | 0.000 | 1.000 [1.000, 1.000] | 1.000 | 0.000 | 0.000 / — / 0.448 | 0.000 / — / 0.104 | 0.0003 / — / 0.0371 | 0.990 | — |
| GA diffusion | 1.000 | 151 | 0.990 | 0.990 | 0.000 | 1.000 [1.000, 1.000] | 1.000 | 0.000 | 0.000 / — / 0.297 | 0.000 / — / 0.048 | 0.0003 / — / 0.0150 | 0.990 | — |
| GA diffusion, repair | 1.000 | 185.5 | 0.990 | 0.990 | 0.000 | 1.000 [1.000, 1.000] | 1.000 | 0.000 | 0.000 / — / 0.297 | 0.000 / — / 0.048 | 0.0003 / — / 0.0150 | 0.990 | — |
| greedy, restarts | 1.000 | 133 | 0.990 | 0.990 | 0.000 | 1.000 [1.000, 1.000] | 1.000 | 0.000 | 0.000 / — / 0.091 | 0.000 / — / 0.043 | 0.0003 / — / 0.0130 | 0.990 | — |
| GA crossover, copies kept | 0.600 | 261.5 | 0.590 | 0.590 | 0.000 | 1.000 [0.000, 1.000] | 0.600 | 0.400 | 0.000 / — / 0.023 | 0.069 / — / 0.070 | 0.0681 / — / 0.0695 | 0.590 | — |
| GA diffusion, no elitism | 0.990 | 171.5 | 0.980 | 0.980 | 0.000 | 1.000 [1.000, 1.000] | 0.990 | 0.010 | 0.000 / — / 0.995 | 0.002 / — / 0.138 | 0.0018 / — / 0.1038 | 0.980 | — |
| GA crossover, tuned | 1.000 | 329 | 0.990 | 0.990 | 0.000 | 1.000 [1.000, 1.000] | 1.000 | 0.000 | 0.000 / — / 0.448 | 0.000 / — / 0.104 | 0.0003 / — / 0.0371 | 0.990 | — |
| GA diffusion, tuned | 1.000 | 125.5 | 0.990 | 0.990 | 0.000 | 1.000 [1.000, 1.000] | 1.000 | 0.000 | 0.000 / — / 0.297 | 0.000 / — / 0.048 | 0.0003 / — / 0.0150 | 0.990 | — |

π(G) ∝ exp(-J(G)) over the DAGs, J the loss of the criterion with its price; its edge probabilities are exact. Weights: the distinct graphs the method evaluated within B, each weighted by exp(-J); its total variation to π is 1 minus the mass covered. Frequencies: the states the chains or members kept after the burn-in, samplers only. Final: the final population (chains, members or local minima).
Differences from π are absolute, edge by edge. A dataset where the exact minimum was not reached counts as B + 1 evaluations. The row of π gives its Brier score and the share of datasets where its graph of the edges above 1/2 + 1e-9 is the truth; π gives the truth itself a mean probability of 0.973.
The graph of the edges above 1/2 keeps an edge whose probability exceeds 1/2 by more than 1e-9: the two orientations of an edge the data cannot orient have probability 1/2 each up to rounding, so an edge within 1e-9 of 1/2 is left out.
Covered ≤ 0.1: the share of the runs whose mass of π covered is at most 0.1, over the same runs as the median and the quartiles, those that finished, [k] their number when it is smaller. The mass is often near 0 or near 1, and a median between the two describes few runs; covered ≥ 0.9 and covered ≤ 0.1 give the two groups. Covered ≥ 0.9 is a share of successes: a failed run counts as none, over every dataset with a reference, so that the two shares are over different runs when a run failed.
Gap between chains: the largest difference of an edge frequency between two chains (members of population MH) that kept states after the burn-in.
The final choice is the graph of the lowest loss among the distinct graphs the run evaluated, at most B. When k of them tie that loss, the loss cannot choose between them, and the choice is scored as a uniform pick among the k: it is the truth with chance 1/k when the truth is one of them, else 0, and its Hamming distance to the truth is the mean over the k. Ties: the share of the runs with k > 1.
Strictly: the k tied graphs are one graph and it is the truth, the strict share of successes beside the share with a tie as a uniform pick.
A share of successes counts a failed run as no success, over the datasets that have an exact reference; [k failed] counts such runs. Other cells are over the runs that finished, [k] their number when it is smaller.

### E3, pooled + W λ=1, known targets, n=8: against the exact landscape, B=4096, 100 datasets

| method | reached the exact minimum | evaluations to reach it, median | final choice = truth, a tie as a uniform pick | final choice = truth, strictly | ties of the final choice | mass of π covered, median [quartiles] | covered ≥ 0.9 | covered ≤ 0.1 | largest difference from π over the edges, median: weights / frequencies / final | mean difference from π over the edges, mean: weights / frequencies / final | Brier against the truth: weights / frequencies / final | graph of the edges above 1/2 + 1e-9 = truth (weights) | largest gap between two chains, median |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| exact π | — | — | — | — | — | 1 | — | — | 0 | 0 | 0.0003 | 0.990 | — |
| MH uniform | 1.000 | 654.5 | 0.980 | 0.980 | 0.000 | 1.000 [1.000, 1.000] | 1.000 | 0.000 | 0.000 / 0.004 / 0.047 | 0.000 / 0.014 / 0.014 | 0.0003 / 0.0038 / 0.0038 | 0.990 | 0.016 |
| MH locally balanced | 0.210 | >4096 | 0.200 | 0.200 | 0.000 | 0.000 [0.000, 0.002] | 0.190 | 0.790 | 1.000 / 0.750 / 0.750 | 0.112 / 0.243 / 0.244 | 0.1101 / 0.1173 / 0.1179 | 0.200 | 1.000 |
| MH lab 3 informed, reversal 1 | 1.000 | 572 | 0.980 | 0.980 | 0.000 | 1.000 [1.000, 1.000] | 1.000 | 0.000 | 0.000 / 0.004 / 0.037 | 0.000 / 0.012 / 0.012 | 0.0003 / 0.0031 / 0.0031 | 0.990 | 0.017 |
| population MH | 1.000 | 1170.5 | 0.980 | 0.980 | 0.000 | 1.000 [1.000, 1.000] | 1.000 | 0.000 | 0.000 / 0.017 / 0.123 | 0.000 / 0.022 / 0.021 | 0.0003 / 0.0044 / 0.0040 | 0.990 | 0.028 |
| MH T=0.3 | 0.960 | 649.5 | 0.940 | 0.940 | 0.000 | 0.998 [0.996, 0.999] | 0.960 | 0.040 | 0.001 / 0.250 / 0.250 | 0.007 / 0.051 / 0.050 | 0.0076 / 0.0171 / 0.0168 | 0.950 | 1.000 |
| MH T=0.1 | 0.950 | 641 | 0.930 | 0.930 | 0.000 | 0.998 [0.995, 0.999] | 0.950 | 0.050 | 0.001 / 0.250 / 0.250 | 0.008 / 0.064 / 0.064 | 0.0081 / 0.0231 / 0.0231 | 0.940 | 1.000 |
| GA crossover | 0.070 | >4096 | 0.070 | 0.070 | 0.000 | 0.000 [0.000, 0.000] | 0.070 | 0.930 | 1.000 / — / 1.000 | 0.194 / — / 0.209 | 0.1912 / — / 0.1905 | 0.070 | — |
| GA crossover, repair | 0.980 | 1364.5 | 0.960 | 0.960 | 0.000 | 1.000 [1.000, 1.000] | 0.980 | 0.020 | 0.000 / — / 0.049 | 0.002 / — / 0.018 | 0.0022 / — / 0.0031 | 0.980 | — |
| GA diffusion | 0.900 | 2088 | 0.880 | 0.880 | 0.000 | 0.998 [0.990, 1.000] | 0.890 | 0.090 | 0.001 / — / 0.196 | 0.010 / — / 0.024 | 0.0100 / — / 0.0122 | 0.910 | — |
| GA diffusion, repair | 0.970 | 1987.5 | 0.950 | 0.950 | 0.000 | 0.990 [0.979, 0.994] | 0.950 | 0.030 | 0.004 / — / 0.196 | 0.001 / — / 0.015 | 0.0007 / — / 0.0031 | 0.970 | — |
| greedy, restarts | 0.980 | 639.5 | 0.960 | 0.960 | 0.000 | 0.999 [0.997, 0.999] | 0.980 | 0.020 | 0.000 / — / 0.200 | 0.002 / — / 0.043 | 0.0019 / — / 0.0130 | 0.970 | — |
| GA crossover, copies kept | 0.060 | >4096 | 0.060 | 0.060 | 0.000 | 0.000 [0.000, 0.000] | 0.060 | 0.940 | 1.000 / — / 1.000 | 0.181 / — / 0.181 | 0.1787 / — / 0.1800 | 0.060 | — |
| GA diffusion, no elitism | 0.000 | >4096 | 0.000 | 0.000 | 0.000 | 0.000 [0.000, 0.000] | 0.000 | 1.000 | 1.000 / — / 1.000 | 0.219 / — / 0.346 | 0.2142 / — / 0.3062 | 0.000 | — |
| GA crossover, tuned | 0.980 | 1364.5 | 0.960 | 0.960 | 0.000 | 1.000 [1.000, 1.000] | 0.980 | 0.020 | 0.000 / — / 0.049 | 0.002 / — / 0.018 | 0.0022 / — / 0.0031 | 0.980 | — |
| GA diffusion, tuned | 1.000 | 815 | 0.980 | 0.980 | 0.000 | 1.000 [0.999, 1.000] | 1.000 | 0.000 | 0.000 / — / 0.196 | 0.000 / — / 0.014 | 0.0003 / — / 0.0029 | 0.990 | — |

π(G) ∝ exp(-J(G)) over the DAGs, J the loss of the criterion with its price; its edge probabilities are exact. Weights: the distinct graphs the method evaluated within B, each weighted by exp(-J); its total variation to π is 1 minus the mass covered. Frequencies: the states the chains or members kept after the burn-in, samplers only. Final: the final population (chains, members or local minima).
Differences from π are absolute, edge by edge. A dataset where the exact minimum was not reached counts as B + 1 evaluations. The row of π gives its Brier score and the share of datasets where its graph of the edges above 1/2 + 1e-9 is the truth; π gives the truth itself a mean probability of 0.888.
The graph of the edges above 1/2 keeps an edge whose probability exceeds 1/2 by more than 1e-9: the two orientations of an edge the data cannot orient have probability 1/2 each up to rounding, so an edge within 1e-9 of 1/2 is left out.
Covered ≤ 0.1: the share of the runs whose mass of π covered is at most 0.1, over the same runs as the median and the quartiles, those that finished, [k] their number when it is smaller. The mass is often near 0 or near 1, and a median between the two describes few runs; covered ≥ 0.9 and covered ≤ 0.1 give the two groups. Covered ≥ 0.9 is a share of successes: a failed run counts as none, over every dataset with a reference, so that the two shares are over different runs when a run failed.
Gap between chains: the largest difference of an edge frequency between two chains (members of population MH) that kept states after the burn-in.
The final choice is the graph of the lowest loss among the distinct graphs the run evaluated, at most B. When k of them tie that loss, the loss cannot choose between them, and the choice is scored as a uniform pick among the k: it is the truth with chance 1/k when the truth is one of them, else 0, and its Hamming distance to the truth is the mean over the k. Ties: the share of the runs with k > 1.
Strictly: the k tied graphs are one graph and it is the truth, the strict share of successes beside the share with a tie as a uniform pick.
A share of successes counts a failed run as no success, over the datasets that have an exact reference; [k failed] counts such runs. Other cells are over the runs that finished, [k] their number when it is smaller.

### E3, pooled + W λ=1, known targets, n=10: against the exact landscape, B=8192, 100 datasets

| method | reached the exact minimum | evaluations to reach it, median | final choice = truth, a tie as a uniform pick | final choice = truth, strictly | ties of the final choice | mass of π covered, median [quartiles] | covered ≥ 0.9 | covered ≤ 0.1 | largest difference from π over the edges, median: weights / frequencies / final | mean difference from π over the edges, mean: weights / frequencies / final | Brier against the truth: weights / frequencies / final | graph of the edges above 1/2 + 1e-9 = truth (weights) | largest gap between two chains, median |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| exact π | — | — | — | — | — | 1 | — | — | 0 | 0 | 0.0002 | 0.970 | — |
| MH uniform | 1.000 | 1378 | 0.960 | 0.960 | 0.000 | 1.000 [1.000, 1.000] | 1.000 | 0.000 | 0.000 / 0.006 / 0.246 | 0.000 / 0.014 / 0.014 | 0.0002 / 0.0036 / 0.0034 | 0.970 | 0.022 |
| MH locally balanced | 0.060 | >8192 | 0.060 | 0.060 | 0.000 | 0.000 [0.000, 0.000] | 0.060 | 0.940 | 1.000 / 1.000 / 1.000 | 0.144 / 0.242 / 0.240 | 0.1408 / 0.1170 / 0.1160 | 0.070 | 1.000 |
| MH lab 3 informed, reversal 1 | 1.000 | 1102 | 0.960 | 0.960 | 0.000 | 1.000 [1.000, 1.000] | 1.000 | 0.000 | 0.000 / 0.005 / 0.244 | 0.000 / 0.012 / 0.013 | 0.0002 / 0.0032 / 0.0034 | 0.970 | 0.018 |
| population MH | 1.000 | 2340.5 | 0.960 | 0.960 | 0.000 | 1.000 [0.999, 1.000] | 1.000 | 0.000 | 0.000 / 0.126 / 0.125 | 0.000 / 0.028 / 0.026 | 0.0002 / 0.0055 / 0.0050 | 0.970 | 0.074 |
| MH T=0.3 | 0.990 | 1376 | 0.950 | 0.950 | 0.000 | 0.992 [0.989, 0.997] | 0.990 | 0.010 | 0.002 / 0.250 / 0.250 | 0.001 / 0.048 / 0.047 | 0.0005 / 0.0149 / 0.0148 | 0.960 | 1.000 |
| MH T=0.1 | 0.960 | 1353.5 | 0.920 | 0.920 | 0.000 | 0.992 [0.987, 0.996] | 0.960 | 0.040 | 0.002 / 0.250 / 0.250 | 0.002 / 0.055 / 0.055 | 0.0022 / 0.0176 / 0.0176 | 0.930 | 1.000 |
| GA crossover | 0.000 | >8192 | 0.000 | 0.000 | 0.000 | 0.000 [0.000, 0.000] | 0.000 | 1.000 | 1.000 / — / 1.000 | 0.214 / — / 0.222 | 0.2107 / — / 0.2102 | 0.000 | — |
| GA crossover, repair | 0.980 | 2204 | 0.940 | 0.940 | 0.000 | 0.999 [0.999, 1.000] | 0.980 | 0.020 | 0.000 / — / 0.048 | 0.002 / — / 0.012 | 0.0019 / — / 0.0025 | 0.950 | — |
| GA diffusion | 0.680 | 6679 | 0.640 | 0.640 | 0.000 | 0.914 [0.022, 0.960] | 0.560 | 0.320 | 0.020 / — / 0.198 | 0.021 / — / 0.029 | 0.0196 / — / 0.0205 | 0.690 | — |
| GA diffusion, repair | 0.210 | >8192 | 0.200 | 0.200 | 0.000 | 0.005 [0.001, 0.025] | 0.050 | 0.780 | 0.657 / — / 0.555 | 0.018 / — / 0.024 | 0.0127 / — / 0.0116 | 0.380 | — |
| greedy, restarts | 0.950 | 1526 | 0.910 | 0.910 | 0.000 | 0.994 [0.989, 0.997] | 0.950 | 0.050 | 0.001 / — / 0.250 | 0.004 / — / 0.046 | 0.0036 / — / 0.0155 | 0.920 | — |
| GA crossover, copies kept | 0.010 | >8192 | 0.010 | 0.010 | 0.000 | 0.000 [0.000, 0.000] | 0.010 | 0.990 | 1.000 / — / 1.000 | 0.220 / — / 0.221 | 0.2170 / — / 0.2192 | 0.010 | — |
| GA diffusion, no elitism | 0.000 | >8192 | 0.000 | 0.000 | 0.000 | 0.000 [0.000, 0.000] | 0.000 | 1.000 | 1.000 / — / 1.000 | 0.255 / — / 0.352 | 0.2526 / — / 0.3379 | 0.000 | — |
| GA crossover, tuned | 1.000 | 3071.5 | 0.960 | 0.960 | 0.000 | 0.994 [0.991, 0.997] | 1.000 | 0.000 | 0.002 / — / 0.048 | 0.000 / — / 0.010 | 0.0002 / — / 0.0008 | 0.970 | — |
| GA diffusion, tuned | 0.990 | 1815 | 0.950 | 0.950 | 0.000 | 0.998 [0.997, 0.999] | 0.990 | 0.010 | 0.000 / — / 0.195 | 0.002 / — / 0.011 | 0.0025 / — / 0.0042 | 0.960 | — |

π(G) ∝ exp(-J(G)) over the DAGs, J the loss of the criterion with its price; its edge probabilities are exact. Weights: the distinct graphs the method evaluated within B, each weighted by exp(-J); its total variation to π is 1 minus the mass covered. Frequencies: the states the chains or members kept after the burn-in, samplers only. Final: the final population (chains, members or local minima).
Differences from π are absolute, edge by edge. A dataset where the exact minimum was not reached counts as B + 1 evaluations. The row of π gives its Brier score and the share of datasets where its graph of the edges above 1/2 + 1e-9 is the truth; π gives the truth itself a mean probability of 0.832.
The graph of the edges above 1/2 keeps an edge whose probability exceeds 1/2 by more than 1e-9: the two orientations of an edge the data cannot orient have probability 1/2 each up to rounding, so an edge within 1e-9 of 1/2 is left out.
Covered ≤ 0.1: the share of the runs whose mass of π covered is at most 0.1, over the same runs as the median and the quartiles, those that finished, [k] their number when it is smaller. The mass is often near 0 or near 1, and a median between the two describes few runs; covered ≥ 0.9 and covered ≤ 0.1 give the two groups. Covered ≥ 0.9 is a share of successes: a failed run counts as none, over every dataset with a reference, so that the two shares are over different runs when a run failed.
Gap between chains: the largest difference of an edge frequency between two chains (members of population MH) that kept states after the burn-in.
The final choice is the graph of the lowest loss among the distinct graphs the run evaluated, at most B. When k of them tie that loss, the loss cannot choose between them, and the choice is scored as a uniform pick among the k: it is the truth with chance 1/k when the truth is one of them, else 0, and its Hamming distance to the truth is the mean over the k. Ties: the share of the runs with k > 1.
Strictly: the k tied graphs are one graph and it is the truth, the strict share of successes beside the share with a tie as a uniform pick.
A share of successes counts a failed run as no success, over the datasets that have an exact reference; [k failed] counts such runs. Other cells are over the runs that finished, [k] their number when it is smaller.

### E3, pooled + W λ=1, known targets: MH against the optimisers, reaching the exact minimum (McNemar) and the mass of π covered (Wilcoxon)

| size | pair | reached: first / second | only first : only second | McNemar p | mass covered, median: first / second | covers more: first : second | Wilcoxon p |
|---|---|---|---|---|---|---|---|
| n=5 | MH uniform against GA crossover, tuned | 1.00 / 1.00 | 0:0 | 1 | 1.000 / 1.000 | 5:52 (ranks 21.5:1631.5) | <1e-4 (normal) |
| n=5 | MH uniform against GA diffusion, tuned | 1.00 / 1.00 | 0:0 | 1 | 1.000 / 1.000 | 2:51 (ranks 4.5:1426.5) | <1e-4 (normal) |
| n=5 | MH uniform against greedy, restarts | 1.00 / 1.00 | 0:0 | 1 | 1.000 / 1.000 | 24:34 (ranks 986:725) | 0.31 (normal) |
| n=5 | population MH against GA crossover, tuned | 1.00 / 1.00 | 0:0 | 1 | 1.000 / 1.000 | 5:48 (ranks 15:1416) | <1e-4 (normal) |
| n=5 | population MH against GA diffusion, tuned | 1.00 / 1.00 | 0:0 | 1 | 1.000 / 1.000 | 4:50 (ranks 13:1472) | <1e-4 (normal) |
| n=5 | population MH against greedy, restarts | 1.00 / 1.00 | 0:0 | 1 | 1.000 / 1.000 | 25:32 (ranks 968:685) | 0.26 (normal) |
| n=8 | MH uniform against GA crossover, tuned | 1.00 / 0.98 | 2:0 | 0.5 | 1.000 / 1.000 | 72:28 (ranks 4439:611) | <1e-4 (normal) |
| n=8 | MH uniform against GA diffusion, tuned | 1.00 / 1.00 | 0:0 | 1 | 1.000 / 1.000 | 98:2 (ranks 5047:3) | <1e-4 (normal) |
| n=8 | MH uniform against greedy, restarts | 1.00 / 0.98 | 2:0 | 0.5 | 1.000 / 0.999 | 100:0 (ranks 5050:0) | <1e-4 (normal) |
| n=8 | population MH against GA crossover, tuned | 1.00 / 0.98 | 2:0 | 0.5 | 1.000 / 1.000 | 67:33 (ranks 4120:930) | <1e-4 (normal) |
| n=8 | population MH against GA diffusion, tuned | 1.00 / 1.00 | 0:0 | 1 | 1.000 / 1.000 | 96:4 (ranks 5030:20) | <1e-4 (normal) |
| n=8 | population MH against greedy, restarts | 1.00 / 0.98 | 2:0 | 0.5 | 1.000 / 0.999 | 100:0 (ranks 5050:0) | <1e-4 (normal) |
| n=10 | MH uniform against GA crossover, tuned | 1.00 / 1.00 | 0:0 | 1 | 1.000 / 0.994 | 100:0 (ranks 5050:0) | <1e-4 (normal) |
| n=10 | MH uniform against GA diffusion, tuned | 1.00 / 0.99 | 1:0 | 1 | 1.000 / 0.998 | 99:1 (ranks 5028:22) | <1e-4 (normal) |
| n=10 | MH uniform against greedy, restarts | 1.00 / 0.95 | 5:0 | 0.062 | 1.000 / 0.994 | 100:0 (ranks 5050:0) | <1e-4 (normal) |
| n=10 | population MH against GA crossover, tuned | 1.00 / 1.00 | 0:0 | 1 | 1.000 / 0.994 | 100:0 (ranks 5050:0) | <1e-4 (normal) |
| n=10 | population MH against GA diffusion, tuned | 1.00 / 0.99 | 1:0 | 1 | 1.000 / 0.998 | 98:2 (ranks 5034:16) | <1e-4 (normal) |
| n=10 | population MH against greedy, restarts | 1.00 / 0.95 | 5:0 | 0.062 | 1.000 / 0.994 | 100:0 (ranks 5050:0) | <1e-4 (normal) |

Paired by dataset, on the datasets with an exact reference. McNemar: a failed run is a miss, [a / b failed] counts them; Wilcoxon: the datasets where both ran, [k] their number when it is smaller, n/a (no pairs) where there is none, on the logarithm of the mass, which a mass that rounds to 0 keeps. Covers more: the pairs in which the first covers more : the second does, by the logarithms the test reads, equal pairs left out as by the test. p-values are two-sided, not corrected for the number of comparisons; McNemar's is exact.
Wilcoxon signed-rank: equal pairs are dropped first; p from the exact distribution of the statistic (exact) when no two absolute differences are equal and at most 50 pairs differ, otherwise from its normal approximation with the correction for ties (normal).
Ranks x:y beside the counts a:b of the pairs in which each side is ahead: the sums of the ranks of the absolute differences over those pairs, in the same order, equal pairs left out and equal differences given their mean rank. The signed-rank test reads the ranks, not the counts: a side can be ahead in more pairs and behind by the sums of ranks, and the test then leans to the side of the larger sum.

### E3, pooled + W λ=1, known targets: calibration against the truth, the estimate by weights against that by frequencies, and the diversity of the final population, paired by dataset (Wilcoxon)

| size | measure | pair | first / second | lower (diversity: higher): first : second | Wilcoxon p |
|---|---|---|---|---|---|
| n=5 | Brier against the truth, mean | MH uniform (frequencies) against GA crossover, tuned (final population) | 0.0017 / 0.0371 | 100:0 (ranks 5050:0) | <1e-4 (normal) |
| n=5 | Brier against the truth, mean | MH uniform (frequencies) against GA diffusion, tuned (final population) | 0.0017 / 0.0150 | 97:3 (ranks 4907:143) | <1e-4 (normal) |
| n=5 | Brier against the truth, mean | MH uniform (frequencies) against greedy, restarts (final population) | 0.0017 / 0.0130 | 52:47 (ranks 3734:1216) | <1e-4 (normal) |
| n=5 | Brier against the truth, mean | MH uniform (weights) against GA crossover, tuned (final population) | 0.0003 / 0.0371 | 100:0 (ranks 5050:0) | <1e-4 (normal) |
| n=5 | Brier against the truth, mean | MH uniform (weights) against GA diffusion, tuned (final population) | 0.0003 / 0.0150 | 100:0 (ranks 5050:0) | <1e-4 (normal) |
| n=5 | Brier against the truth, mean | MH uniform (weights) against greedy, restarts (final population) | 0.0003 / 0.0130 | 53:47 (ranks 3922:1128) | <1e-4 (normal) |
| n=5 | Brier against the truth, mean | MH uniform (frequencies) against MH T=0.3 (frequencies) | 0.0017 / 0.0094 | 26:72 (ranks 2211:2640) | 0.45 (normal) |
| n=5 | Brier against the truth, mean | MH uniform (frequencies) against MH T=0.1 (frequencies) | 0.0017 / 0.0148 | 31:67 (ranks 2562:2289) | 0.63 (normal) |
| n=5 | largest difference from π over the edges, median | MH uniform: weights against frequencies | 0.000 / 0.002 | 100:0 (ranks 5050:0) | <1e-4 (normal) |
| n=5 | largest difference from π over the edges, median | MH locally balanced: weights against frequencies | 0.000 / 0.750 | 78:9 (ranks 3669:159) | <1e-4 (normal) |
| n=5 | largest difference from π over the edges, median | MH lab 3 informed, reversal 1: weights against frequencies | 0.000 / 0.002 | 100:0 (ranks 5050:0) | <1e-4 (normal) |
| n=5 | largest difference from π over the edges, median | population MH: weights against frequencies | 0.000 / 0.004 | 100:0 (ranks 5050:0) | <1e-4 (normal) |
| n=5 | largest difference from π over the edges, median | MH T=0.3: weights against frequencies | 0.000 / 0.010 | 100:0 (ranks 5050:0) | <1e-4 (normal) |
| n=5 | largest difference from π over the edges, median | MH T=0.1: weights against frequencies | 0.000 / 0.011 | 100:0 (ranks 5050:0) | <1e-4 (normal) |
| n=5 | edges in which two members of the final population differ, median | MH uniform against GA crossover, tuned | 0.00 / 2.74 | 2:98 (ranks 25.5:5024.5) | <1e-4 (normal) |
| n=5 | edges in which two members of the final population differ, median | MH uniform against GA diffusion, tuned | 0.00 / 1.60 [47] | 4:43 (ranks 84:1044) | <1e-4 (normal) |
| n=5 | edges in which two members of the final population differ, median | population MH against GA crossover, tuned | 0.00 / 2.74 | 6:94 (ranks 120:4930) | <1e-4 (normal) |
| n=5 | edges in which two members of the final population differ, median | population MH against GA diffusion, tuned | 0.00 / 1.60 [47] | 9:38 (ranks 270:858) | 0.0018 (normal) |
| n=8 | Brier against the truth, mean | MH uniform (frequencies) against GA crossover, tuned (final population) | 0.0038 / 0.0031 | 75:25 (ranks 3128:1922) | 0.038 (normal) |
| n=8 | Brier against the truth, mean | MH uniform (frequencies) against GA diffusion, tuned (final population) | 0.0038 / 0.0029 | 77:23 (ranks 3449:1601) | 0.0015 (normal) |
| n=8 | Brier against the truth, mean | MH uniform (frequencies) against greedy, restarts (final population) | 0.0038 / 0.0130 | 51:49 (ranks 3681:1369) | <1e-4 (normal) |
| n=8 | Brier against the truth, mean | MH uniform (weights) against GA crossover, tuned (final population) | 0.0003 / 0.0031 | 98:2 (ranks 4955:95) | <1e-4 (normal) |
| n=8 | Brier against the truth, mean | MH uniform (weights) against GA diffusion, tuned (final population) | 0.0003 / 0.0029 | 97:3 (ranks 4946:104) | <1e-4 (normal) |
| n=8 | Brier against the truth, mean | MH uniform (weights) against greedy, restarts (final population) | 0.0003 / 0.0130 | 58:42 (ranks 4144:906) | <1e-4 (normal) |
| n=8 | Brier against the truth, mean | MH uniform (frequencies) against MH T=0.3 (frequencies) | 0.0038 / 0.0171 | 55:45 (ranks 3977:1073) | <1e-4 (normal) |
| n=8 | Brier against the truth, mean | MH uniform (frequencies) against MH T=0.1 (frequencies) | 0.0038 / 0.0231 | 63:37 (ranks 4326:724) | <1e-4 (normal) |
| n=8 | largest difference from π over the edges, median | MH uniform: weights against frequencies | 0.000 / 0.004 | 100:0 (ranks 5050:0) | <1e-4 (normal) |
| n=8 | largest difference from π over the edges, median | MH locally balanced: weights against frequencies | 1.000 / 0.750 | 23:41 (ranks 1142:938) | 0.5 (normal) |
| n=8 | largest difference from π over the edges, median | MH lab 3 informed, reversal 1: weights against frequencies | 0.000 / 0.004 | 100:0 (ranks 5050:0) | <1e-4 (normal) |
| n=8 | largest difference from π over the edges, median | population MH: weights against frequencies | 0.000 / 0.017 | 100:0 (ranks 5050:0) | <1e-4 (normal) |
| n=8 | largest difference from π over the edges, median | MH T=0.3: weights against frequencies | 0.001 / 0.250 | 96:4 (ranks 4756:294) | <1e-4 (normal) |
| n=8 | largest difference from π over the edges, median | MH T=0.1: weights against frequencies | 0.001 / 0.250 | 95:5 (ranks 4715:335) | <1e-4 (normal) |
| n=8 | edges in which two members of the final population differ, median | MH uniform against GA crossover, tuned | 0.00 / 1.90 | 18:82 (ranks 1265:3785) | <1e-4 (normal) |
| n=8 | edges in which two members of the final population differ, median | MH uniform against GA diffusion, tuned | 0.00 / 1.60 | 18:82 (ranks 1362:3688) | <1e-4 (normal) |
| n=8 | edges in which two members of the final population differ, median | population MH against GA crossover, tuned | 0.50 / 1.90 | 41:59 (ranks 2261:2789) | 0.36 (normal) |
| n=8 | edges in which two members of the final population differ, median | population MH against GA diffusion, tuned | 0.50 / 1.60 | 41:59 (ranks 2584:2466) | 0.84 (normal) |
| n=10 | Brier against the truth, mean | MH uniform (frequencies) against GA crossover, tuned (final population) | 0.0036 / 0.0008 | 67:33 (ranks 2386:2664) | 0.63 (normal) |
| n=10 | Brier against the truth, mean | MH uniform (frequencies) against GA diffusion, tuned (final population) | 0.0036 / 0.0042 | 73:27 (ranks 3056:1994) | 0.068 (normal) |
| n=10 | Brier against the truth, mean | MH uniform (frequencies) against greedy, restarts (final population) | 0.0036 / 0.0155 | 61:39 (ranks 4024:1026) | <1e-4 (normal) |
| n=10 | Brier against the truth, mean | MH uniform (weights) against GA crossover, tuned (final population) | 0.0002 / 0.0008 | 100:0 (ranks 5050:0) | <1e-4 (normal) |
| n=10 | Brier against the truth, mean | MH uniform (weights) against GA diffusion, tuned (final population) | 0.0002 / 0.0042 | 100:0 (ranks 5050:0) | <1e-4 (normal) |
| n=10 | Brier against the truth, mean | MH uniform (weights) against greedy, restarts (final population) | 0.0002 / 0.0155 | 68:32 (ranks 4522:528) | <1e-4 (normal) |
| n=10 | Brier against the truth, mean | MH uniform (frequencies) against MH T=0.3 (frequencies) | 0.0036 / 0.0149 | 65:35 (ranks 4300:750) | <1e-4 (normal) |
| n=10 | Brier against the truth, mean | MH uniform (frequencies) against MH T=0.1 (frequencies) | 0.0036 / 0.0176 | 72:28 (ranks 4612:438) | <1e-4 (normal) |
| n=10 | largest difference from π over the edges, median | MH uniform: weights against frequencies | 0.000 / 0.006 | 100:0 (ranks 5050:0) | <1e-4 (normal) |
| n=10 | largest difference from π over the edges, median | MH locally balanced: weights against frequencies | 1.000 / 1.000 | 11:42 (ranks 373:1058) | 0.0024 (normal) |
| n=10 | largest difference from π over the edges, median | MH lab 3 informed, reversal 1: weights against frequencies | 0.000 / 0.005 | 100:0 (ranks 5050:0) | <1e-4 (normal) |
| n=10 | largest difference from π over the edges, median | population MH: weights against frequencies | 0.000 / 0.126 | 100:0 (ranks 5050:0) | <1e-4 (normal) |
| n=10 | largest difference from π over the edges, median | MH T=0.3: weights against frequencies | 0.002 / 0.250 | 99:0 (ranks 4950:0) | <1e-4 (normal) |
| n=10 | largest difference from π over the edges, median | MH T=0.1: weights against frequencies | 0.002 / 0.250 | 96:3 (ranks 4719:231) | <1e-4 (normal) |
| n=10 | edges in which two members of the final population differ, median | MH uniform against GA crossover, tuned | 0.50 / 1.90 | 24:76 (ranks 1845:3205) | 0.019 (normal) |
| n=10 | edges in which two members of the final population differ, median | MH uniform against GA diffusion, tuned | 0.50 / 1.60 | 25:75 (ranks 1966:3084) | 0.053 (normal) |
| n=10 | edges in which two members of the final population differ, median | population MH against GA crossover, tuned | 2.14 / 1.90 | 52:48 (ranks 3601:1449) | 0.00022 (normal) |
| n=10 | edges in which two members of the final population differ, median | population MH against GA diffusion, tuned | 2.14 / 1.60 | 52:48 (ranks 3729:1321) | <1e-4 (normal) |

Paired by dataset, on the datasets with an exact reference on which both runs finished and both values exist, [k] their number when it is smaller, n/a (no pairs) where there is none; a cell gives the mean or the median of each side over those pairs. Lower (diversity: higher): the pairs in which the first is lower : the second is, for the diversity in which the first is higher : the second is, equal pairs left out as by the test. p-values are two-sided, not corrected for the number of comparisons.
Brier against the truth, per dataset: the mean over the ordered pairs of nodes of (estimated probability of the edge - 1 where the true graph has it, else 0)². Frequencies: the states the chains or members kept after the burn-in; weights: the distinct graphs the method evaluated within B, each weighted by exp(-J); final population: its chains, members or local minima at the end of the run. The largest difference from π, per dataset: the largest absolute difference over the edges between the estimate and the edge probabilities of π, by the weights and by the frequencies of one run, for every sampler of the part (MH and population MH, whose states are samples of π).
Diversity, per dataset: the mean over the pairs of members of the final population, the one the run ended with, of the number of edges in which they differ, a reversed edge counted twice. A run stops in the round in which it reaches B, so for a run that reached B it is the population read at B. A run that the cap on proposals stopped before B has none there, and the table of the diversity after k evaluations leaves it out at B. Here, for MH and population MH, whose every chain or member had its turn in such a run, its diversity is rebuilt from the edge frequencies of its final population (those of the estimate 'final') and the number of chains or members. A genetic algorithm keeps up to P distinct members, and how many it kept is not stored, so its run that the cap stopped before B enters neither the median nor the pairs, [k].
Wilcoxon signed-rank: equal pairs are dropped first; p from the exact distribution of the statistic (exact) when no two absolute differences are equal and at most 50 pairs differ, otherwise from its normal approximation with the correction for ties (normal).
Ranks x:y beside the counts a:b of the pairs in which each side is ahead: the sums of the ranks of the absolute differences over those pairs, in the same order, equal pairs left out and equal differences given their mean rank. The signed-rank test reads the ranks, not the counts: a side can be ahead in more pairs and behind by the sums of ranks, and the test then leans to the side of the larger sum.

### E3, pooled + W λ=1, hidden targets, n=5: against the exact landscape, B=1024, 100 datasets

| method | reached the exact minimum | evaluations to reach it, median | final choice = truth, a tie as a uniform pick | final choice = truth, strictly | ties of the final choice | mass of π covered, median [quartiles] | covered ≥ 0.9 | covered ≤ 0.1 | largest difference from π over the edges, median: weights / frequencies / final | mean difference from π over the edges, mean: weights / frequencies / final | Brier against the truth: weights / frequencies / final | graph of the edges above 1/2 + 1e-9 = truth (weights) | largest gap between two chains, median |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| exact π | — | — | — | — | — | 1 | — | — | 0 | 0 | 0.1157 | 0.380 | — |
| MH uniform | 0.990 | 203 | 0.470 | 0.470 | 0.000 | 0.999 [0.996, 1.000] | 0.960 | 0.010 | 0.001 / 0.052 / 0.300 | 0.007 / 0.053 / 0.102 | 0.1175 / 0.1152 / 0.1358 | 0.370 | 0.273 |
| MH locally balanced | 0.880 | 495.5 | 0.480 | 0.480 | 0.000 | 0.996 [0.943, 0.999] | 0.790 | 0.020 | 0.003 / 0.477 / 0.495 | 0.035 / 0.190 / 0.203 | 0.1326 / 0.1499 / 0.1644 | 0.360 | 1.000 |
| MH lab 3 informed, reversal 1 | 1.000 | 170 | 0.480 | 0.480 | 0.000 | 0.999 [0.998, 1.000] | 0.970 | 0.000 | 0.001 / 0.051 / 0.330 | 0.005 / 0.055 / 0.109 | 0.1165 / 0.1170 / 0.1402 | 0.380 | 0.210 |
| population MH | 1.000 | 322 | 0.480 | 0.480 | 0.000 | 0.999 [0.996, 1.000] | 0.980 | 0.000 | 0.001 / 0.133 / 0.248 | 0.003 / 0.080 / 0.104 | 0.1155 / 0.1099 / 0.1170 | 0.380 | 0.147 |
| MH T=0.3 | 0.880 | 195.5 | 0.430 | 0.430 | 0.000 | 0.973 [0.793, 0.994] | 0.660 | 0.090 | 0.022 / 0.373 / 0.451 | 0.060 / 0.172 / 0.177 | 0.1294 / 0.1042 / 0.1088 | 0.330 | 1.000 |
| MH T=0.1 | 0.540 | 244 | 0.400 | 0.400 | 0.000 | 0.647 [0.056, 0.933] | 0.310 | 0.340 | 0.269 / 0.579 / 0.573 | 0.138 / 0.235 / 0.235 | 0.1344 / 0.1258 / 0.1273 | 0.270 | 1.000 |
| GA crossover | 0.220 | >1024 | 0.180 | 0.180 | 0.000 | 0.054 [0.004, 0.352] | 0.100 | 0.540 | 0.881 / — / 0.858 | 0.264 / — / 0.299 | 0.2609 / — / 0.2675 | 0.160 | — |
| GA crossover, repair | 0.630 | 855.5 | 0.390 | 0.390 | 0.000 | 0.808 [0.227, 0.988] | 0.450 | 0.210 | 0.175 / — / 0.385 | 0.126 / — / 0.192 | 0.1762 / — / 0.1867 | 0.290 | — |
| GA diffusion | 0.660 | 628.5 | 0.340 | 0.340 | 0.000 | 0.805 [0.230, 0.973] | 0.420 | 0.170 | 0.152 / — / 0.378 | 0.138 / — / 0.180 | 0.1883 / — / 0.1914 | 0.260 | — |
| GA diffusion, repair | 0.820 | 418 | 0.480 | 0.480 | 0.000 | 0.956 [0.709, 0.989] | 0.600 | 0.060 | 0.039 / — / 0.319 | 0.079 / — / 0.131 | 0.1368 / — / 0.1440 | 0.350 | — |
| greedy, restarts | 0.750 | 213 | 0.430 | 0.430 | 0.000 | 0.913 [0.618, 0.987] | 0.530 | 0.070 | 0.066 / — / 0.521 | 0.072 / — / 0.227 | 0.1278 / — / 0.1251 | 0.330 | — |
| GA crossover, copies kept | 0.120 | >1024 | 0.060 | 0.060 | 0.000 | 0.004 [0.000, 0.050] | 0.010 | 0.780 | 0.972 / — / 0.980 | 0.336 / — / 0.350 | 0.3482 / — / 0.3650 | 0.050 | — |
| GA diffusion, no elitism | 0.420 | >1024 | 0.320 | 0.320 | 0.000 | 0.322 [0.098, 0.719] | 0.110 | 0.250 | 0.527 / — / 0.968 | 0.184 / — / 0.356 | 0.1928 / — / 0.3317 | 0.260 | — |
| GA crossover, tuned | 0.630 | 855.5 | 0.390 | 0.390 | 0.000 | 0.808 [0.227, 0.988] | 0.450 | 0.210 | 0.175 / — / 0.385 | 0.126 / — / 0.192 | 0.1762 / — / 0.1867 | 0.290 | — |
| GA diffusion, tuned | 0.940 | 483.5 | 0.460 | 0.460 | 0.000 | 0.992 [0.916, 0.999] | 0.790 | 0.000 | 0.007 / — / 0.288 | 0.033 / — / 0.127 | 0.1295 / — / 0.1352 | 0.350 | — |

π(G) ∝ exp(-J(G)) over the DAGs, J the loss of the criterion with its price; its edge probabilities are exact. Weights: the distinct graphs the method evaluated within B, each weighted by exp(-J); its total variation to π is 1 minus the mass covered. Frequencies: the states the chains or members kept after the burn-in, samplers only. Final: the final population (chains, members or local minima).
Differences from π are absolute, edge by edge. A dataset where the exact minimum was not reached counts as B + 1 evaluations. The row of π gives its Brier score and the share of datasets where its graph of the edges above 1/2 + 1e-9 is the truth; π gives the truth itself a mean probability of 0.235.
The graph of the edges above 1/2 keeps an edge whose probability exceeds 1/2 by more than 1e-9: the two orientations of an edge the data cannot orient have probability 1/2 each up to rounding, so an edge within 1e-9 of 1/2 is left out.
Covered ≤ 0.1: the share of the runs whose mass of π covered is at most 0.1, over the same runs as the median and the quartiles, those that finished, [k] their number when it is smaller. The mass is often near 0 or near 1, and a median between the two describes few runs; covered ≥ 0.9 and covered ≤ 0.1 give the two groups. Covered ≥ 0.9 is a share of successes: a failed run counts as none, over every dataset with a reference, so that the two shares are over different runs when a run failed.
Gap between chains: the largest difference of an edge frequency between two chains (members of population MH) that kept states after the burn-in.
The final choice is the graph of the lowest loss among the distinct graphs the run evaluated, at most B. When k of them tie that loss, the loss cannot choose between them, and the choice is scored as a uniform pick among the k: it is the truth with chance 1/k when the truth is one of them, else 0, and its Hamming distance to the truth is the mean over the k. Ties: the share of the runs with k > 1.
Strictly: the k tied graphs are one graph and it is the truth, the strict share of successes beside the share with a tie as a uniform pick.
A share of successes counts a failed run as no success, over the datasets that have an exact reference; [k failed] counts such runs. Other cells are over the runs that finished, [k] their number when it is smaller.

### E3, pooled + W λ=1, hidden targets, n=8: against the exact landscape, B=4096, 100 datasets

| method | reached the exact minimum | evaluations to reach it, median | final choice = truth, a tie as a uniform pick | final choice = truth, strictly | ties of the final choice | mass of π covered, median [quartiles] | covered ≥ 0.9 | covered ≤ 0.1 | largest difference from π over the edges, median: weights / frequencies / final | mean difference from π over the edges, mean: weights / frequencies / final | Brier against the truth: weights / frequencies / final | graph of the edges above 1/2 + 1e-9 = truth (weights) | largest gap between two chains, median |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| exact π | — | — | — | — | — | 1 | — | — | 0 | 0 | 0.0277 | 0.520 | — |
| MH uniform | 0.680 | 2711 | 0.580 | 0.580 | 0.000 | 0.940 [0.177, 0.985] | 0.580 | 0.220 | 0.032 / 0.552 / 0.533 | 0.052 / 0.161 / 0.157 | 0.0538 / 0.0925 / 0.0937 | 0.470 | 1.000 |
| MH locally balanced | 0.170 | >4096 | 0.120 | 0.120 | 0.000 | 0.000 [0.000, 0.071] | 0.090 | 0.750 | 0.965 / 0.786 / 0.750 | 0.157 / 0.244 / 0.238 | 0.1395 / 0.1445 / 0.1431 | 0.120 | 1.000 |
| MH lab 3 informed, reversal 1 | 0.830 | 2256.5 | 0.560 | 0.560 | 0.000 | 0.972 [0.799, 0.990] | 0.690 | 0.120 | 0.015 / 0.500 / 0.500 | 0.033 / 0.135 / 0.133 | 0.0437 / 0.0773 / 0.0786 | 0.420 | 1.000 |
| population MH | 0.640 | 3217.5 | 0.520 | 0.520 | 0.000 | 0.861 [0.075, 0.977] | 0.480 | 0.270 | 0.081 / 0.623 / 0.616 | 0.052 / 0.201 / 0.187 | 0.0553 / 0.1043 / 0.0974 | 0.410 | 0.869 |
| MH T=0.3 | 0.260 | >4096 | 0.180 | 0.180 | 0.000 | 0.000 [0.000, 0.528] | 0.200 | 0.700 | 0.900 / 0.744 / 0.748 | 0.125 / 0.210 / 0.206 | 0.1089 / 0.1198 / 0.1202 | 0.160 | 1.000 |
| MH T=0.1 | 0.060 | >4096 | 0.050 | 0.050 | 0.000 | 0.000 [0.000, 0.001] | 0.040 | 0.900 | 0.991 / 0.750 / 0.750 | 0.174 / 0.243 / 0.242 | 0.1505 / 0.1386 / 0.1399 | 0.040 | 1.000 |
| GA crossover | 0.000 | >4096 | 0.000 | 0.000 | 0.000 | 0.000 [0.000, 0.000] | 0.000 | 0.990 | 1.000 / — / 1.000 | 0.301 / — / 0.312 | 0.2936 / — / 0.2917 | 0.000 | — |
| GA crossover, repair | 0.380 | >4096 | 0.300 | 0.300 | 0.000 | 0.005 [0.000, 0.932] | 0.260 | 0.570 | 0.963 / — / 0.959 | 0.162 / — / 0.178 | 0.1561 / — / 0.1557 | 0.280 | — |
| GA diffusion | 0.030 | >4096 | 0.040 | 0.040 | 0.000 | 0.000 [0.000, 0.000] | 0.020 | 0.900 | 1.000 / — / 1.000 | 0.242 / — / 0.249 | 0.2314 / — / 0.2330 | 0.040 | — |
| GA diffusion, repair | 0.260 | >4096 | 0.180 | 0.180 | 0.000 | 0.002 [0.000, 0.409] | 0.050 | 0.670 | 0.991 / — / 0.988 | 0.169 / — / 0.175 | 0.1585 / — / 0.1586 | 0.140 | — |
| greedy, restarts | 0.410 | >4096 | 0.350 | 0.350 | 0.000 | 0.073 [0.000, 0.713] | 0.110 | 0.510 | 0.746 / — / 0.667 | 0.092 / — / 0.210 | 0.0753 / — / 0.1067 | 0.320 | — |
| GA crossover, copies kept | 0.020 | >4096 | 0.030 | 0.030 | 0.000 | 0.000 [0.000, 0.000] | 0.010 | 0.980 | 1.000 / — / 1.000 | 0.308 / — / 0.308 | 0.3037 / — / 0.3077 | 0.030 | — |
| GA diffusion, no elitism | 0.000 | >4096 | 0.000 | 0.000 | 0.000 | 0.000 [0.000, 0.000] | 0.000 | 1.000 | 1.000 / — / 1.000 | 0.326 / — / 0.378 | 0.3121 / — / 0.3376 | 0.000 | — |
| GA crossover, tuned | 0.380 | >4096 | 0.300 | 0.300 | 0.000 | 0.005 [0.000, 0.932] | 0.260 | 0.570 | 0.963 / — / 0.959 | 0.162 / — / 0.178 | 0.1561 / — / 0.1557 | 0.280 | — |
| GA diffusion, tuned | 0.460 | >4096 | 0.320 | 0.320 | 0.000 | 0.238 [0.000, 0.815] | 0.230 | 0.470 | 0.513 / — / 0.481 | 0.115 / — / 0.129 | 0.1110 / — / 0.1069 | 0.280 | — |

π(G) ∝ exp(-J(G)) over the DAGs, J the loss of the criterion with its price; its edge probabilities are exact. Weights: the distinct graphs the method evaluated within B, each weighted by exp(-J); its total variation to π is 1 minus the mass covered. Frequencies: the states the chains or members kept after the burn-in, samplers only. Final: the final population (chains, members or local minima).
Differences from π are absolute, edge by edge. A dataset where the exact minimum was not reached counts as B + 1 evaluations. The row of π gives its Brier score and the share of datasets where its graph of the edges above 1/2 + 1e-9 is the truth; π gives the truth itself a mean probability of 0.267.
The graph of the edges above 1/2 keeps an edge whose probability exceeds 1/2 by more than 1e-9: the two orientations of an edge the data cannot orient have probability 1/2 each up to rounding, so an edge within 1e-9 of 1/2 is left out.
Covered ≤ 0.1: the share of the runs whose mass of π covered is at most 0.1, over the same runs as the median and the quartiles, those that finished, [k] their number when it is smaller. The mass is often near 0 or near 1, and a median between the two describes few runs; covered ≥ 0.9 and covered ≤ 0.1 give the two groups. Covered ≥ 0.9 is a share of successes: a failed run counts as none, over every dataset with a reference, so that the two shares are over different runs when a run failed.
Gap between chains: the largest difference of an edge frequency between two chains (members of population MH) that kept states after the burn-in.
The final choice is the graph of the lowest loss among the distinct graphs the run evaluated, at most B. When k of them tie that loss, the loss cannot choose between them, and the choice is scored as a uniform pick among the k: it is the truth with chance 1/k when the truth is one of them, else 0, and its Hamming distance to the truth is the mean over the k. Ties: the share of the runs with k > 1.
Strictly: the k tied graphs are one graph and it is the truth, the strict share of successes beside the share with a tie as a uniform pick.
A share of successes counts a failed run as no success, over the datasets that have an exact reference; [k failed] counts such runs. Other cells are over the runs that finished, [k] their number when it is smaller.

### E3, pooled + W λ=1, hidden targets, n=10: against the exact landscape, B=8192, 100 datasets

| method | reached the exact minimum | evaluations to reach it, median | final choice = truth, a tie as a uniform pick | final choice = truth, strictly | ties of the final choice | mass of π covered, median [quartiles] | covered ≥ 0.9 | covered ≤ 0.1 | largest difference from π over the edges, median: weights / frequencies / final | mean difference from π over the edges, mean: weights / frequencies / final | Brier against the truth: weights / frequencies / final | graph of the edges above 1/2 + 1e-9 = truth (weights) | largest gap between two chains, median |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| exact π | — | — | — | — | — | 1 | — | — | 0 | 0 | 0.0138 | 0.580 | — |
| MH uniform | 0.490 | >8192 | 0.400 | 0.400 | 0.000 | 0.513 [0.000, 0.948] | 0.370 | 0.450 | 0.362 / 0.711 / 0.743 | 0.062 / 0.163 / 0.153 | 0.0605 / 0.0840 / 0.0821 | 0.320 | 1.000 |
| MH locally balanced | 0.060 | >8192 | 0.050 | 0.050 | 0.000 | 0.000 [0.000, 0.000] | 0.030 | 0.900 | 1.000 / 0.990 / 0.999 | 0.186 / 0.239 / 0.230 | 0.1689 / 0.1352 / 0.1334 | 0.040 | 1.000 |
| MH lab 3 informed, reversal 1 | 0.470 | >8192 | 0.360 | 0.360 | 0.000 | 0.047 [0.000, 0.956] | 0.360 | 0.510 | 0.694 / 0.704 / 0.745 | 0.059 / 0.157 / 0.150 | 0.0592 / 0.0815 / 0.0798 | 0.270 | 1.000 |
| population MH | 0.430 | >8192 | 0.360 | 0.360 | 0.000 | 0.032 [0.000, 0.863] | 0.220 | 0.540 | 0.747 / 0.694 / 0.625 | 0.071 / 0.202 / 0.192 | 0.0675 / 0.0977 / 0.0926 | 0.250 | 1.000 |
| MH T=0.3 | 0.120 | >8192 | 0.090 | 0.090 | 0.000 | 0.000 [0.000, 0.000] | 0.090 | 0.860 | 0.999 / 0.759 / 0.750 | 0.128 / 0.207 / 0.206 | 0.1185 / 0.1124 / 0.1132 | 0.090 | 1.000 |
| MH T=0.1 | 0.040 | >8192 | 0.030 | 0.030 | 0.000 | 0.000 [0.000, 0.000] | 0.020 | 0.950 | 0.999 / 0.804 / 0.862 | 0.165 / 0.227 / 0.226 | 0.1520 / 0.1244 / 0.1256 | 0.020 | 1.000 |
| GA crossover | 0.000 | >8192 | 0.000 | 0.000 | 0.000 | 0.000 [0.000, 0.000] | 0.000 | 1.000 | 1.000 / — / 1.000 | 0.282 / — / 0.289 | 0.2764 / — / 0.2759 | 0.000 | — |
| GA crossover, repair | 0.340 | >8192 | 0.290 | 0.290 | 0.000 | 0.000 [0.000, 0.670] | 0.190 | 0.610 | 0.999 / — / 0.999 | 0.131 / — / 0.140 | 0.1231 / — / 0.1242 | 0.220 | — |
| GA diffusion | 0.000 | >8192 | 0.000 | 0.000 | 0.000 | 0.000 [0.000, 0.000] | 0.000 | 0.990 | 1.000 / — / 1.000 | 0.256 / — / 0.260 | 0.2470 / — / 0.2468 | 0.000 | — |
| GA diffusion, repair | 0.010 | >8192 | 0.010 | 0.010 | 0.000 | 0.000 [0.000, 0.000] | 0.000 | 0.970 | 1.000 / — / 1.000 | 0.192 / — / 0.196 | 0.1823 / — / 0.1800 | 0.030 | — |
| greedy, restarts | 0.320 | >8192 | 0.280 | 0.280 | 0.000 | 0.000 [0.000, 0.498] | 0.020 | 0.630 | 0.993 / — / 0.800 | 0.088 / — / 0.199 | 0.0743 / — / 0.0991 | 0.260 | — |
| GA crossover, copies kept | 0.000 | >8192 | 0.000 | 0.000 | 0.000 | 0.000 [0.000, 0.000] | 0.000 | 1.000 | 1.000 / — / 1.000 | 0.275 / — / 0.275 | 0.2689 / — / 0.2722 | 0.000 | — |
| GA diffusion, no elitism | 0.000 | >8192 | 0.000 | 0.000 | 0.000 | 0.000 [0.000, 0.000] | 0.000 | 1.000 | 1.000 / — / 1.000 | 0.366 / — / 0.365 | 0.3607 / — / 0.3472 | 0.000 | — |
| GA crossover, tuned | 0.340 | >8192 | 0.290 | 0.290 | 0.000 | 0.000 [0.000, 0.670] | 0.190 | 0.610 | 0.999 / — / 0.999 | 0.131 / — / 0.140 | 0.1231 / — / 0.1242 | 0.220 | — |
| GA diffusion, tuned | 0.180 | >8192 | 0.180 | 0.180 | 0.000 | 0.000 [0.000, 0.261] | 0.050 | 0.730 | 0.999 / — / 0.999 | 0.136 / — / 0.144 | 0.1281 / — / 0.1258 | 0.110 | — |

π(G) ∝ exp(-J(G)) over the DAGs, J the loss of the criterion with its price; its edge probabilities are exact. Weights: the distinct graphs the method evaluated within B, each weighted by exp(-J); its total variation to π is 1 minus the mass covered. Frequencies: the states the chains or members kept after the burn-in, samplers only. Final: the final population (chains, members or local minima).
Differences from π are absolute, edge by edge. A dataset where the exact minimum was not reached counts as B + 1 evaluations. The row of π gives its Brier score and the share of datasets where its graph of the edges above 1/2 + 1e-9 is the truth; π gives the truth itself a mean probability of 0.235.
The graph of the edges above 1/2 keeps an edge whose probability exceeds 1/2 by more than 1e-9: the two orientations of an edge the data cannot orient have probability 1/2 each up to rounding, so an edge within 1e-9 of 1/2 is left out.
Covered ≤ 0.1: the share of the runs whose mass of π covered is at most 0.1, over the same runs as the median and the quartiles, those that finished, [k] their number when it is smaller. The mass is often near 0 or near 1, and a median between the two describes few runs; covered ≥ 0.9 and covered ≤ 0.1 give the two groups. Covered ≥ 0.9 is a share of successes: a failed run counts as none, over every dataset with a reference, so that the two shares are over different runs when a run failed.
Gap between chains: the largest difference of an edge frequency between two chains (members of population MH) that kept states after the burn-in.
The final choice is the graph of the lowest loss among the distinct graphs the run evaluated, at most B. When k of them tie that loss, the loss cannot choose between them, and the choice is scored as a uniform pick among the k: it is the truth with chance 1/k when the truth is one of them, else 0, and its Hamming distance to the truth is the mean over the k. Ties: the share of the runs with k > 1.
Strictly: the k tied graphs are one graph and it is the truth, the strict share of successes beside the share with a tie as a uniform pick.
A share of successes counts a failed run as no success, over the datasets that have an exact reference; [k failed] counts such runs. Other cells are over the runs that finished, [k] their number when it is smaller.

### E3, pooled + W λ=1, hidden targets: MH against the optimisers, reaching the exact minimum (McNemar) and the mass of π covered (Wilcoxon)

| size | pair | reached: first / second | only first : only second | McNemar p | mass covered, median: first / second | covers more: first : second | Wilcoxon p |
|---|---|---|---|---|---|---|---|
| n=5 | MH uniform against GA crossover, tuned | 0.99 / 0.63 | 36:0 | <1e-4 | 0.999 / 0.808 | 96:4 (ranks 4977:73) | <1e-4 (normal) |
| n=5 | MH uniform against GA diffusion, tuned | 0.99 / 0.94 | 5:0 | 0.062 | 0.999 / 0.992 | 86:14 (ranks 4606:444) | <1e-4 (normal) |
| n=5 | MH uniform against greedy, restarts | 0.99 / 0.75 | 25:1 | <1e-4 | 0.999 / 0.913 | 95:5 (ranks 4858:192) | <1e-4 (normal) |
| n=5 | population MH against GA crossover, tuned | 1.00 / 0.63 | 37:0 | <1e-4 | 0.999 / 0.808 | 98:2 (ranks 5020:30) | <1e-4 (normal) |
| n=5 | population MH against GA diffusion, tuned | 1.00 / 0.94 | 6:0 | 0.031 | 0.999 / 0.992 | 93:7 (ranks 4834:216) | <1e-4 (normal) |
| n=5 | population MH against greedy, restarts | 1.00 / 0.75 | 25:0 | <1e-4 | 0.999 / 0.913 | 97:3 (ranks 5008:42) | <1e-4 (normal) |
| n=8 | MH uniform against GA crossover, tuned | 0.68 / 0.38 | 36:6 | <1e-4 | 0.940 / 0.005 | 85:15 (ranks 4425:625) | <1e-4 (normal) |
| n=8 | MH uniform against GA diffusion, tuned | 0.68 / 0.46 | 35:13 | 0.0021 | 0.940 / 0.238 | 78:22 (ranks 4006:1044) | <1e-4 (normal) |
| n=8 | MH uniform against greedy, restarts | 0.68 / 0.41 | 36:9 | <1e-4 | 0.940 / 0.073 | 84:16 (ranks 3998:1052) | <1e-4 (normal) |
| n=8 | population MH against GA crossover, tuned | 0.64 / 0.38 | 34:8 | <1e-4 | 0.861 / 0.005 | 83:17 (ranks 4385:665) | <1e-4 (normal) |
| n=8 | population MH against GA diffusion, tuned | 0.64 / 0.46 | 32:14 | 0.011 | 0.861 / 0.238 | 75:25 (ranks 3949:1101) | <1e-4 (normal) |
| n=8 | population MH against greedy, restarts | 0.64 / 0.41 | 31:8 | 0.00029 | 0.861 / 0.073 | 85:15 (ranks 4100:950) | <1e-4 (normal) |
| n=10 | MH uniform against GA crossover, tuned | 0.49 / 0.34 | 27:12 | 0.024 | 0.513 / 0.000 | 71:29 (ranks 4036:1014) | <1e-4 (normal) |
| n=10 | MH uniform against GA diffusion, tuned | 0.49 / 0.18 | 36:5 | <1e-4 | 0.513 / 0.000 | 83:17 (ranks 4194:856) | <1e-4 (normal) |
| n=10 | MH uniform against greedy, restarts | 0.49 / 0.32 | 31:14 | 0.016 | 0.513 / 0.000 | 77:23 (ranks 3683:1367) | <1e-4 (normal) |
| n=10 | population MH against GA crossover, tuned | 0.43 / 0.34 | 23:14 | 0.19 | 0.032 / 0.000 | 61:39 (ranks 3587:1463) | 0.00026 (normal) |
| n=10 | population MH against GA diffusion, tuned | 0.43 / 0.18 | 34:9 | 0.00017 | 0.032 / 0.000 | 74:26 (ranks 3847:1203) | <1e-4 (normal) |
| n=10 | population MH against greedy, restarts | 0.43 / 0.32 | 24:13 | 0.099 | 0.032 / 0.000 | 66:34 (ranks 3197:1853) | 0.021 (normal) |

Paired by dataset, on the datasets with an exact reference. McNemar: a failed run is a miss, [a / b failed] counts them; Wilcoxon: the datasets where both ran, [k] their number when it is smaller, n/a (no pairs) where there is none, on the logarithm of the mass, which a mass that rounds to 0 keeps. Covers more: the pairs in which the first covers more : the second does, by the logarithms the test reads, equal pairs left out as by the test. p-values are two-sided, not corrected for the number of comparisons; McNemar's is exact.
Wilcoxon signed-rank: equal pairs are dropped first; p from the exact distribution of the statistic (exact) when no two absolute differences are equal and at most 50 pairs differ, otherwise from its normal approximation with the correction for ties (normal).
Ranks x:y beside the counts a:b of the pairs in which each side is ahead: the sums of the ranks of the absolute differences over those pairs, in the same order, equal pairs left out and equal differences given their mean rank. The signed-rank test reads the ranks, not the counts: a side can be ahead in more pairs and behind by the sums of ranks, and the test then leans to the side of the larger sum.

### E3, pooled + W λ=1, hidden targets: calibration against the truth, the estimate by weights against that by frequencies, and the diversity of the final population, paired by dataset (Wilcoxon)

| size | measure | pair | first / second | lower (diversity: higher): first : second | Wilcoxon p |
|---|---|---|---|---|---|
| n=5 | Brier against the truth, mean | MH uniform (frequencies) against GA crossover, tuned (final population) | 0.1152 / 0.1867 | 80:20 (ranks 4243:807) | <1e-4 (normal) |
| n=5 | Brier against the truth, mean | MH uniform (frequencies) against GA diffusion, tuned (final population) | 0.1152 / 0.1352 | 70:30 (ranks 3410:1640) | 0.0023 (normal) |
| n=5 | Brier against the truth, mean | MH uniform (frequencies) against greedy, restarts (final population) | 0.1152 / 0.1251 | 58:42 (ranks 3009:2041) | 0.096 (normal) |
| n=5 | Brier against the truth, mean | MH uniform (weights) against GA crossover, tuned (final population) | 0.1175 / 0.1867 | 81:19 (ranks 4345:705) | <1e-4 (normal) |
| n=5 | Brier against the truth, mean | MH uniform (weights) against GA diffusion, tuned (final population) | 0.1175 / 0.1352 | 70:30 (ranks 3493:1557) | 0.00087 (normal) |
| n=5 | Brier against the truth, mean | MH uniform (weights) against greedy, restarts (final population) | 0.1175 / 0.1251 | 60:40 (ranks 3000:2050) | 0.1 (normal) |
| n=5 | Brier against the truth, mean | MH uniform (frequencies) against MH T=0.3 (frequencies) | 0.1152 / 0.1042 | 50:50 (ranks 2370:2680) | 0.59 (normal) |
| n=5 | Brier against the truth, mean | MH uniform (frequencies) against MH T=0.1 (frequencies) | 0.1152 / 0.1258 | 50:50 (ranks 2841:2209) | 0.28 (normal) |
| n=5 | largest difference from π over the edges, median | MH uniform: weights against frequencies | 0.001 / 0.052 | 99:1 (ranks 5048:2) | <1e-4 (normal) |
| n=5 | largest difference from π over the edges, median | MH locally balanced: weights against frequencies | 0.003 / 0.477 | 96:4 (ranks 4968:82) | <1e-4 (normal) |
| n=5 | largest difference from π over the edges, median | MH lab 3 informed, reversal 1: weights against frequencies | 0.001 / 0.051 | 100:0 (ranks 5050:0) | <1e-4 (normal) |
| n=5 | largest difference from π over the edges, median | population MH: weights against frequencies | 0.001 / 0.133 | 100:0 (ranks 5050:0) | <1e-4 (normal) |
| n=5 | largest difference from π over the edges, median | MH T=0.3: weights against frequencies | 0.022 / 0.373 | 91:9 (ranks 4893:157) | <1e-4 (normal) |
| n=5 | largest difference from π over the edges, median | MH T=0.1: weights against frequencies | 0.269 / 0.579 | 76:24 (ranks 4278:772) | <1e-4 (normal) |
| n=5 | edges in which two members of the final population differ, median | MH uniform against GA crossover, tuned | 3.58 / 5.57 | 28:72 (ranks 1106:3944) | <1e-4 (normal) |
| n=5 | edges in which two members of the final population differ, median | MH uniform against GA diffusion, tuned | 3.58 / 5.76 | 25:75 (ranks 862:4188) | <1e-4 (normal) |
| n=5 | edges in which two members of the final population differ, median | population MH against GA crossover, tuned | 4.55 / 5.57 | 38:62 (ranks 1337:3713) | <1e-4 (normal) |
| n=5 | edges in which two members of the final population differ, median | population MH against GA diffusion, tuned | 4.55 / 5.76 | 32:68 (ranks 1082:3968) | <1e-4 (normal) |
| n=8 | Brier against the truth, mean | MH uniform (frequencies) against GA crossover, tuned (final population) | 0.0925 / 0.1557 | 59:41 (ranks 3606:1444) | 0.0002 (normal) |
| n=8 | Brier against the truth, mean | MH uniform (frequencies) against GA diffusion, tuned (final population) | 0.0925 / 0.1069 | 48:52 (ranks 2651:2399) | 0.66 (normal) |
| n=8 | Brier against the truth, mean | MH uniform (frequencies) against greedy, restarts (final population) | 0.0925 / 0.1067 | 65:35 (ranks 3428:1622) | 0.0019 (normal) |
| n=8 | Brier against the truth, mean | MH uniform (weights) against GA crossover, tuned (final population) | 0.0538 / 0.1557 | 83:17 (ranks 4386:664) | <1e-4 (normal) |
| n=8 | Brier against the truth, mean | MH uniform (weights) against GA diffusion, tuned (final population) | 0.0538 / 0.1069 | 77:23 (ranks 3942:1108) | <1e-4 (normal) |
| n=8 | Brier against the truth, mean | MH uniform (weights) against greedy, restarts (final population) | 0.0538 / 0.1067 | 84:16 (ranks 4464:586) | <1e-4 (normal) |
| n=8 | Brier against the truth, mean | MH uniform (frequencies) against MH T=0.3 (frequencies) | 0.0925 / 0.1198 | 75:25 (ranks 4133:917) | <1e-4 (normal) |
| n=8 | Brier against the truth, mean | MH uniform (frequencies) against MH T=0.1 (frequencies) | 0.0925 / 0.1386 | 85:15 (ranks 4548:502) | <1e-4 (normal) |
| n=8 | largest difference from π over the edges, median | MH uniform: weights against frequencies | 0.032 / 0.552 | 76:24 (ranks 4482:568) | <1e-4 (normal) |
| n=8 | largest difference from π over the edges, median | MH locally balanced: weights against frequencies | 0.965 / 0.786 | 46:54 (ranks 2520:2530) | 0.99 (normal) |
| n=8 | largest difference from π over the edges, median | MH lab 3 informed, reversal 1: weights against frequencies | 0.015 / 0.500 | 85:15 (ranks 4658:392) | <1e-4 (normal) |
| n=8 | largest difference from π over the edges, median | population MH: weights against frequencies | 0.081 / 0.623 | 71:29 (ranks 4505:545) | <1e-4 (normal) |
| n=8 | largest difference from π over the edges, median | MH T=0.3: weights against frequencies | 0.900 / 0.744 | 43:56 (ranks 2480:2470) | 0.99 (normal) |
| n=8 | largest difference from π over the edges, median | MH T=0.1: weights against frequencies | 0.991 / 0.750 | 30:69 (ranks 1176:3774) | <1e-4 (normal) |
| n=8 | edges in which two members of the final population differ, median | MH uniform against GA crossover, tuned | 13.83 / 4.73 | 92:8 (ranks 4974:76) | <1e-4 (normal) |
| n=8 | edges in which two members of the final population differ, median | MH uniform against GA diffusion, tuned | 13.83 / 4.75 | 93:7 (ranks 4957:93) | <1e-4 (normal) |
| n=8 | edges in which two members of the final population differ, median | population MH against GA crossover, tuned | 16.52 / 4.73 | 100:0 (ranks 5050:0) | <1e-4 (normal) |
| n=8 | edges in which two members of the final population differ, median | population MH against GA diffusion, tuned | 16.52 / 4.75 | 99:1 (ranks 5049:1) | <1e-4 (normal) |
| n=10 | Brier against the truth, mean | MH uniform (frequencies) against GA crossover, tuned (final population) | 0.0840 / 0.1242 | 53:47 (ranks 3278:1772) | 0.0096 (normal) |
| n=10 | Brier against the truth, mean | MH uniform (frequencies) against GA diffusion, tuned (final population) | 0.0840 / 0.1258 | 64:36 (ranks 3593:1457) | 0.00024 (normal) |
| n=10 | Brier against the truth, mean | MH uniform (frequencies) against greedy, restarts (final population) | 0.0840 / 0.0991 | 66:34 (ranks 3668:1382) | <1e-4 (normal) |
| n=10 | Brier against the truth, mean | MH uniform (weights) against GA crossover, tuned (final population) | 0.0605 / 0.1242 | 69:31 (ranks 3989:1061) | <1e-4 (normal) |
| n=10 | Brier against the truth, mean | MH uniform (weights) against GA diffusion, tuned (final population) | 0.0605 / 0.1258 | 81:19 (ranks 4226:824) | <1e-4 (normal) |
| n=10 | Brier against the truth, mean | MH uniform (weights) against greedy, restarts (final population) | 0.0605 / 0.0991 | 81:19 (ranks 4167:883) | <1e-4 (normal) |
| n=10 | Brier against the truth, mean | MH uniform (frequencies) against MH T=0.3 (frequencies) | 0.0840 / 0.1124 | 82:18 (ranks 4535:515) | <1e-4 (normal) |
| n=10 | Brier against the truth, mean | MH uniform (frequencies) against MH T=0.1 (frequencies) | 0.0840 / 0.1244 | 85:15 (ranks 4836:214) | <1e-4 (normal) |
| n=10 | largest difference from π over the edges, median | MH uniform: weights against frequencies | 0.362 / 0.711 | 59:41 (ranks 3808:1242) | <1e-4 (normal) |
| n=10 | largest difference from π over the edges, median | MH locally balanced: weights against frequencies | 1.000 / 0.990 | 33:61 (ranks 1350:3115) | 0.00088 (normal) |
| n=10 | largest difference from π over the edges, median | MH lab 3 informed, reversal 1: weights against frequencies | 0.694 / 0.704 | 55:45 (ranks 3506:1544) | 0.00074 (normal) |
| n=10 | largest difference from π over the edges, median | population MH: weights against frequencies | 0.747 / 0.694 | 47:53 (ranks 3285:1765) | 0.009 (normal) |
| n=10 | largest difference from π over the edges, median | MH T=0.3: weights against frequencies | 0.999 / 0.759 | 27:71 (ranks 1330.5:3520.5) | 0.0001 (normal) |
| n=10 | largest difference from π over the edges, median | MH T=0.1: weights against frequencies | 0.999 / 0.804 | 23:76 (ranks 832:4118) | <1e-4 (normal) |
| n=10 | edges in which two members of the final population differ, median | MH uniform against GA crossover, tuned | 21.08 / 4.69 | 100:0 (ranks 5050:0) | <1e-4 (normal) |
| n=10 | edges in which two members of the final population differ, median | MH uniform against GA diffusion, tuned | 21.08 / 4.57 | 98:2 (ranks 5043:7) | <1e-4 (normal) |
| n=10 | edges in which two members of the final population differ, median | population MH against GA crossover, tuned | 25.02 / 4.69 | 100:0 (ranks 5050:0) | <1e-4 (normal) |
| n=10 | edges in which two members of the final population differ, median | population MH against GA diffusion, tuned | 25.02 / 4.57 | 100:0 (ranks 5050:0) | <1e-4 (normal) |

Paired by dataset, on the datasets with an exact reference on which both runs finished and both values exist, [k] their number when it is smaller, n/a (no pairs) where there is none; a cell gives the mean or the median of each side over those pairs. Lower (diversity: higher): the pairs in which the first is lower : the second is, for the diversity in which the first is higher : the second is, equal pairs left out as by the test. p-values are two-sided, not corrected for the number of comparisons.
Brier against the truth, per dataset: the mean over the ordered pairs of nodes of (estimated probability of the edge - 1 where the true graph has it, else 0)². Frequencies: the states the chains or members kept after the burn-in; weights: the distinct graphs the method evaluated within B, each weighted by exp(-J); final population: its chains, members or local minima at the end of the run. The largest difference from π, per dataset: the largest absolute difference over the edges between the estimate and the edge probabilities of π, by the weights and by the frequencies of one run, for every sampler of the part (MH and population MH, whose states are samples of π).
Diversity, per dataset: the mean over the pairs of members of the final population, the one the run ended with, of the number of edges in which they differ, a reversed edge counted twice. A run stops in the round in which it reaches B, so for a run that reached B it is the population read at B. A run that the cap on proposals stopped before B has none there, and the table of the diversity after k evaluations leaves it out at B. Here, for MH and population MH, whose every chain or member had its turn in such a run, its diversity is rebuilt from the edge frequencies of its final population (those of the estimate 'final') and the number of chains or members. A genetic algorithm keeps up to P distinct members, and how many it kept is not stored, so its run that the cap stopped before B enters neither the median nor the pairs, [k].
Wilcoxon signed-rank: equal pairs are dropped first; p from the exact distribution of the statistic (exact) when no two absolute differences are equal and at most 50 pairs differ, otherwise from its normal approximation with the correction for ties (normal).
Ranks x:y beside the counts a:b of the pairs in which each side is ahead: the sums of the ranks of the absolute differences over those pairs, in the same order, equal pairs left out and equal differences given their mean rank. The signed-rank test reads the ranks, not the counts: a side can be ahead in more pairs and behind by the sums of ranks, and the test then leans to the side of the larger sum.

### E3, pooled + W λ=1, known targets: the exact minimum is reached within the budget (share)

| method | n=5 | n=8 | n=10 |
|---|---|---|---|
| MH uniform | 1.000 | 1.000 | 1.000 |
| MH locally balanced | 0.690 | 0.210 | 0.060 |
| MH lab 3 informed, reversal 1 | 1.000 | 1.000 | 1.000 |
| population MH | 1.000 | 1.000 | 1.000 |
| MH T=0.3 | 1.000 | 0.960 | 0.990 |
| MH T=0.1 | 1.000 | 0.950 | 0.960 |
| GA crossover | 0.800 | 0.070 | 0.000 |
| GA crossover, repair | 1.000 | 0.980 | 0.980 |
| GA diffusion | 1.000 | 0.900 | 0.680 |
| GA diffusion, repair | 1.000 | 0.970 | 0.210 |
| greedy, restarts | 1.000 | 0.980 | 0.950 |
| GA crossover, copies kept | 0.600 | 0.060 | 0.010 |
| GA diffusion, no elitism | 0.990 | 0.000 | 0.000 |
| GA crossover, tuned | 1.000 | 0.980 | 1.000 |
| GA diffusion, tuned | 1.000 | 1.000 | 0.990 |

Budgets: n=5: B=1024, 100 datasets, n=8: B=4096, 100 datasets, n=10: B=8192, 100 datasets.
The exact minimum is the least loss of the criterion with its price over every DAG, from its table of local scores.
A share of successes counts a failed run as no success, over the datasets that have an exact reference; [k failed] counts such runs. Other cells are over the runs that finished, [k] their number when it is smaller.

### E3, pooled + W λ=1, known targets: evaluations to the first hit of the exact minimum, median [fewer evaluations: the method : MH uniform (ranks), Wilcoxon p against MH uniform]

| method | n=5 | n=8 | n=10 |
|---|---|---|---|
| MH uniform | 118 | 654.5 | 1378 |
| MH locally balanced | 317 [0:100 (ranks 0:5050), p=<1e-4 (normal)] | >4096 [0:100 (ranks 0:5050), p=<1e-4 (normal)] | >8192 [0:100 (ranks 0:5050), p=<1e-4 (normal)] |
| MH lab 3 informed, reversal 1 | 95.5 [69:31 (ranks 3970:1080), p=<1e-4 (normal)] | 572 [70:30 (ranks 3898.5:1151.5), p=<1e-4 (normal)] | 1102 [75:25 (ranks 4069:981), p=<1e-4 (normal)] |
| population MH | 200 [9:91 (ranks 176:4874), p=<1e-4 (normal)] | 1170.5 [5:95 (ranks 33:5017), p=<1e-4 (normal)] | 2340.5 [5:95 (ranks 139:4911), p=<1e-4 (normal)] |
| MH T=0.3 | 119 [24:25 (ranks 579.5:645.5), p=0.74 (normal)] | 649.5 [60:38 (ranks 2902.5:1948.5), p=0.091 (normal)] | 1376 [58:42 (ranks 2902.5:2147.5), p=0.19 (normal)] |
| MH T=0.1 | 119.5 [32:22 (ranks 786.5:698.5), p=0.7 (normal)] | 641 [57:41 (ranks 2733:2118), p=0.28 (normal)] | 1353.5 [57:43 (ranks 2856.5:2193.5), p=0.25 (normal)] |
| GA crossover | 299 [9:91 (ranks 100:4950), p=<1e-4 (normal)] | >4096 [1:99 (ranks 2:5048), p=<1e-4 (normal)] | >8192 [0:100 (ranks 0:5050), p=<1e-4 (normal)] |
| GA crossover, repair | 329 [3:97 (ranks 10:5040), p=<1e-4 (normal)] | 1364.5 [3:97 (ranks 27:5023), p=<1e-4 (normal)] | 2204 [11:89 (ranks 220.5:4829.5), p=<1e-4 (normal)] |
| GA diffusion | 151 [36:64 (ranks 1273.5:3776.5), p=<1e-4 (normal)] | 2088 [1:99 (ranks 1:5049), p=<1e-4 (normal)] | 6679 [0:100 (ranks 0:5050), p=<1e-4 (normal)] |
| GA diffusion, repair | 185.5 [15:85 (ranks 320.5:4729.5), p=<1e-4 (normal)] | 1987.5 [0:100 (ranks 0:5050), p=<1e-4 (normal)] | >8192 [0:100 (ranks 0:5050), p=<1e-4 (normal)] |
| greedy, restarts | 133 [37:62 (ranks 1529.5:3420.5), p=0.00097 (normal)] | 639.5 [52:48 (ranks 2231.5:2818.5), p=0.31 (normal)] | 1526 [45:55 (ranks 1921:3129), p=0.038 (normal)] |
| GA crossover, copies kept | 261.5 [6:94 (ranks 40.5:5009.5), p=<1e-4 (normal)] | >4096 [1:99 (ranks 1:5049), p=<1e-4 (normal)] | >8192 [0:100 (ranks 0:5050), p=<1e-4 (normal)] |
| GA diffusion, no elitism | 171.5 [32:68 (ranks 844:4206), p=<1e-4 (normal)] | >4096 [0:100 (ranks 0:5050), p=<1e-4 (normal)] | >8192 [0:100 (ranks 0:5050), p=<1e-4 (normal)] |
| GA crossover, tuned | 329 [3:97 (ranks 10:5040), p=<1e-4 (normal)] | 1364.5 [3:97 (ranks 27:5023), p=<1e-4 (normal)] | 3071.5 [1:99 (ranks 1:5049), p=<1e-4 (normal)] |
| GA diffusion, tuned | 125.5 [42:58 (ranks 1928.5:3121.5), p=0.04 (normal)] | 815 [30:70 (ranks 1096.5:3953.5), p=<1e-4 (normal)] | 1815 [22:78 (ranks 703:4347), p=<1e-4 (normal)] |

Budgets: n=5: B=1024, 100 datasets, n=8: B=4096, 100 datasets, n=10: B=8192, 100 datasets.
A dataset where the exact minimum was not reached counts as B + 1 evaluations. The median is over the runs that finished, [k] their number when it is smaller; the test pairs the datasets where both the method and MH uniform ran, "k pairs" their number when it is smaller than the runs behind the median. Fewer evaluations: the pairs in which the method needed fewer : MH uniform did. Pairs where both count B + 1 are equal and drop out of the counts and of the test, as do other equal pairs.
Wilcoxon signed-rank: equal pairs are dropped first; p from the exact distribution of the statistic (exact) when no two absolute differences are equal and at most 50 pairs differ, otherwise from its normal approximation with the correction for ties (normal).
Ranks x:y beside the counts a:b of the pairs in which each side is ahead: the sums of the ranks of the absolute differences over those pairs, in the same order, equal pairs left out and equal differences given their mean rank. The signed-rank test reads the ranks, not the counts: a side can be ahead in more pairs and behind by the sums of ranks, and the test then leans to the side of the larger sum.

### E3, pooled + W λ=1, known targets: local computations up to the first hit, median over the datasets with a hit [their number]

| method | n=5 | n=8 | n=10 |
|---|---|---|---|
| MH uniform | 112 [100] | 594 [100] | 1212 [100] |
| MH locally balanced | 119 [69] | 556 [21] | 980 [6] |
| MH lab 3 informed, reversal 1 | 111 [100] | 571 [100] | 1105 [100] |
| population MH | 137 [100] | 882 [100] | 1911 [100] |
| MH T=0.3 | 112 [100] | 589 [96] | 1168 [99] |
| MH T=0.1 | 113 [100] | 576 [95] | 1155 [96] |
| GA crossover | 133 [80] | 654 [7] | n/a |
| GA crossover, repair | 143 [100] | 885 [98] | 1886 [98] |
| GA diffusion | 105 [100] | 751 [90] | 2251 [68] |
| GA diffusion, repair | 131 [100] | 1090 [97] | 3560 [21] |
| greedy, restarts | 81 [100] | 247 [98] | 434 [95] |
| GA crossover, copies kept | 129 [60] | 623 [6] | 1192 [1] |
| GA diffusion, no elitism | 111 [99] | n/a | n/a |
| GA crossover, tuned | 143 [100] | 885 [98] | 2509 [100] |
| GA diffusion, tuned | 113 [100] | 630 [100] | 1512 [99] |

Budgets: n=5: B=1024, 100 datasets, n=8: B=4096, 100 datasets, n=10: B=8192, 100 datasets.
Local computations are fits and instability evaluations (DagScorer.computation_count) of the method's own scorer.

### E3, pooled + W λ=1, known targets: the final choice (the lowest loss among the graphs the run evaluated, at most B) is the truth: a tie among k graphs scored as a uniform pick, strictly, and against MH uniform

| method | n=5: a tie as a uniform pick | n=5: strictly | n=5: against MH uniform | n=8: a tie as a uniform pick | n=8: strictly | n=8: against MH uniform | n=10: a tie as a uniform pick | n=10: strictly | n=10: against MH uniform |
|---|---|---|---|---|---|---|---|---|---|
| MH uniform | 0.990 | 0.990 | — | 0.980 | 0.980 | — | 0.960 | 0.960 | — |
| MH locally balanced | 0.680 | 0.680 | 0:31 p=<1e-4 | 0.200 | 0.200 | 0:78 p=<1e-4 | 0.060 | 0.060 | 0:90 p=<1e-4 |
| MH lab 3 informed, reversal 1 | 0.990 | 0.990 | 0:0 p=1 | 0.980 | 0.980 | 0:0 p=1 | 0.960 | 0.960 | 0:0 p=1 |
| population MH | 0.990 | 0.990 | 0:0 p=1 | 0.980 | 0.980 | 0:0 p=1 | 0.960 | 0.960 | 0:0 p=1 |
| MH T=0.3 | 0.990 | 0.990 | 0:0 p=1 | 0.940 | 0.940 | 0:4 p=0.12 | 0.950 | 0.950 | 0:1 p=1 |
| MH T=0.1 | 0.990 | 0.990 | 0:0 p=1 | 0.930 | 0.930 | 0:5 p=0.062 | 0.920 | 0.920 | 0:4 p=0.12 |
| GA crossover | 0.790 | 0.790 | 0:20 p=<1e-4 | 0.070 | 0.070 | 0:91 p=<1e-4 | 0.000 | 0.000 | 0:96 p=<1e-4 |
| GA crossover, repair | 0.990 | 0.990 | 0:0 p=1 | 0.960 | 0.960 | 0:2 p=0.5 | 0.940 | 0.940 | 0:2 p=0.5 |
| GA diffusion | 0.990 | 0.990 | 0:0 p=1 | 0.880 | 0.880 | 0:10 p=0.002 | 0.640 | 0.640 | 0:32 p=<1e-4 |
| GA diffusion, repair | 0.990 | 0.990 | 0:0 p=1 | 0.950 | 0.950 | 0:3 p=0.25 | 0.200 | 0.200 | 0:76 p=<1e-4 |
| greedy, restarts | 0.990 | 0.990 | 0:0 p=1 | 0.960 | 0.960 | 0:2 p=0.5 | 0.910 | 0.910 | 0:5 p=0.062 |
| GA crossover, copies kept | 0.590 | 0.590 | 0:40 p=<1e-4 | 0.060 | 0.060 | 0:92 p=<1e-4 | 0.010 | 0.010 | 0:95 p=<1e-4 |
| GA diffusion, no elitism | 0.980 | 0.980 | 0:1 p=1 | 0.000 | 0.000 | 0:98 p=<1e-4 | 0.000 | 0.000 | 0:96 p=<1e-4 |
| GA crossover, tuned | 0.990 | 0.990 | 0:0 p=1 | 0.960 | 0.960 | 0:2 p=0.5 | 0.960 | 0.960 | 0:0 p=1 |
| GA diffusion, tuned | 0.990 | 0.990 | 0:0 p=1 | 0.980 | 0.980 | 0:0 p=1 | 0.950 | 0.950 | 0:1 p=1 |

Budgets: n=5: B=1024, 100 datasets, n=8: B=4096, 100 datasets, n=10: B=8192, 100 datasets.
The final choice is the graph of the lowest loss among the distinct graphs the run evaluated, at most B. When k of them tie that loss, the loss cannot choose between them, and the choice is scored as a uniform pick among the k: it is the truth with chance 1/k when the truth is one of them, else 0, and its Hamming distance to the truth is the mean over the k. Ties: the share of the runs with k > 1.
Strictly: the k tied graphs are one graph and it is the truth, the strict share of successes beside the share with a tie as a uniform pick.
Against MH uniform: where both successes are 0 or 1 on every dataset with an exact reference, McNemar, a:b = datasets where only the method's choice is the truth : only that of MH uniform is, a failed run a miss, [a / b failed] the failed runs of each side; otherwise a success is fractional on some dataset, and the cell is the mean success of the method vs MH uniform, the pairs in which the method's success is higher : that of MH uniform (ranks) and the signed-rank test on the datasets where both finished, [k] their number when it is smaller. p-values are two-sided and not corrected for the number of comparisons.
Wilcoxon signed-rank: equal pairs are dropped first; p from the exact distribution of the statistic (exact) when no two absolute differences are equal and at most 50 pairs differ, otherwise from its normal approximation with the correction for ties (normal).
Ranks x:y beside the counts a:b of the pairs in which each side is ahead: the sums of the ranks of the absolute differences over those pairs, in the same order, equal pairs left out and equal differences given their mean rank. The signed-rank test reads the ranks, not the counts: a side can be ahead in more pairs and behind by the sums of ranks, and the test then leans to the side of the larger sum.
A share of successes counts a failed run as no success, over the datasets that have an exact reference; [k failed] counts such runs. Other cells are over the runs that finished, [k] their number when it is smaller.

### E3, pooled + W λ=1, known targets: structural Hamming distance of the final choice to the truth, mean, a tie among k graphs scored as a uniform pick

| method | n=5 | n=8 | n=10 |
|---|---|---|---|
| MH uniform | 0.01 | 0.02 | 0.04 |
| MH locally balanced | 0.58 | 5.13 | 10.60 |
| MH lab 3 informed, reversal 1 | 0.01 | 0.02 | 0.04 |
| population MH | 0.01 | 0.02 | 0.04 |
| MH T=0.3 | 0.01 | 0.32 | 0.07 |
| MH T=0.1 | 0.01 | 0.36 | 0.18 |
| GA crossover | 0.47 | 7.42 | 13.86 |
| GA crossover, repair | 0.01 | 0.08 | 0.15 |
| GA diffusion | 0.01 | 0.42 | 1.53 |
| GA diffusion, repair | 0.01 | 0.05 | 1.45 |
| greedy, restarts | 0.01 | 0.08 | 0.29 |
| GA crossover, copies kept | 0.83 | 6.84 | 14.27 |
| GA diffusion, no elitism | 0.03 | 11.21 | 21.22 |
| GA crossover, tuned | 0.01 | 0.08 | 0.04 |
| GA diffusion, tuned | 0.01 | 0.02 | 0.20 |

Budgets: n=5: B=1024, 100 datasets, n=8: B=4096, 100 datasets, n=10: B=8192, 100 datasets.
The final choice is the graph of the lowest loss among the distinct graphs the run evaluated, at most B. When k of them tie that loss, the loss cannot choose between them, and the choice is scored as a uniform pick among the k: it is the truth with chance 1/k when the truth is one of them, else 0, and its Hamming distance to the truth is the mean over the k. Ties: the share of the runs with k > 1.
A share of successes counts a failed run as no success, over the datasets that have an exact reference; [k failed] counts such runs. Other cells are over the runs that finished, [k] their number when it is smaller.

### E3, pooled + W λ=1, known targets: the final choice is a tie: share of the runs in which k > 1 distinct evaluated graphs share the lowest loss

| method | n=5 | n=8 | n=10 |
|---|---|---|---|
| MH uniform | 0.000 | 0.000 | 0.000 |
| MH locally balanced | 0.000 | 0.000 | 0.000 |
| MH lab 3 informed, reversal 1 | 0.000 | 0.000 | 0.000 |
| population MH | 0.000 | 0.000 | 0.000 |
| MH T=0.3 | 0.000 | 0.000 | 0.000 |
| MH T=0.1 | 0.000 | 0.000 | 0.000 |
| GA crossover | 0.000 | 0.000 | 0.000 |
| GA crossover, repair | 0.000 | 0.000 | 0.000 |
| GA diffusion | 0.000 | 0.000 | 0.000 |
| GA diffusion, repair | 0.000 | 0.000 | 0.000 |
| greedy, restarts | 0.000 | 0.000 | 0.000 |
| GA crossover, copies kept | 0.000 | 0.000 | 0.000 |
| GA diffusion, no elitism | 0.000 | 0.000 | 0.000 |
| GA crossover, tuned | 0.000 | 0.000 | 0.000 |
| GA diffusion, tuned | 0.000 | 0.000 | 0.000 |

Budgets: n=5: B=1024, 100 datasets, n=8: B=4096, 100 datasets, n=10: B=8192, 100 datasets.
The final choice is the graph of the lowest loss among the distinct graphs the run evaluated, at most B. When k of them tie that loss, the loss cannot choose between them, and the choice is scored as a uniform pick among the k: it is the truth with chance 1/k when the truth is one of them, else 0, and its Hamming distance to the truth is the mean over the k. Ties: the share of the runs with k > 1.
A share of successes counts a failed run as no success, over the datasets that have an exact reference; [k failed] counts such runs. Other cells are over the runs that finished, [k] their number when it is smaller.

### E3, pooled + W λ=1, known targets: calibration of the sampled edge frequencies against the true edges, Brier / expected calibration error

| method | n=5 | n=8 | n=10 |
|---|---|---|---|
| MH uniform | 0.0017 / 0.0061 | 0.0038 / 0.0143 | 0.0036 / 0.0142 |
| MH locally balanced | 0.1353 / 0.0730 | 0.1173 / 0.0788 | 0.1170 / 0.0951 |
| MH lab 3 informed, reversal 1 | 0.0023 / 0.0089 | 0.0031 / 0.0120 | 0.0032 / 0.0121 |
| population MH | 0.0033 / 0.0172 | 0.0044 / 0.0225 | 0.0055 / 0.0280 |
| MH T=0.3 | 0.0094 / 0.0191 | 0.0171 / 0.0342 | 0.0149 / 0.0355 |
| MH T=0.1 | 0.0148 / 0.0136 | 0.0231 / 0.0362 | 0.0176 / 0.0403 |
| GA crossover | — | — | — |
| GA crossover, repair | — | — | — |
| GA diffusion | — | — | — |
| GA diffusion, repair | — | — | — |
| greedy, restarts | — | — | — |
| GA crossover, copies kept | — | — | — |
| GA diffusion, no elitism | — | — | — |
| GA crossover, tuned | — | — | — |
| GA diffusion, tuned | — | — | — |

Budgets: n=5: B=1024, 100 datasets, n=8: B=4096, 100 datasets, n=10: B=8192, 100 datasets.
A share of successes counts a failed run as no success, over the datasets that have an exact reference; [k failed] counts such runs. Other cells are over the runs that finished, [k] their number when it is smaller.

### E3, pooled + W λ=1, known targets: calibration of the edge frequencies of the final population (chains, members or local minima), Brier / expected calibration error

| method | n=5 | n=8 | n=10 |
|---|---|---|---|
| MH uniform | 0.0017 / 0.0054 | 0.0038 / 0.0125 | 0.0034 / 0.0124 |
| MH locally balanced | 0.1348 / 0.0722 | 0.1179 / 0.0816 | 0.1160 / 0.0954 |
| MH lab 3 informed, reversal 1 | 0.0022 / 0.0074 | 0.0031 / 0.0105 | 0.0034 / 0.0108 |
| population MH | 0.0028 / 0.0149 | 0.0040 / 0.0200 | 0.0050 / 0.0245 |
| MH T=0.3 | 0.0085 / 0.0168 | 0.0168 / 0.0331 | 0.0148 / 0.0354 |
| MH T=0.1 | 0.0148 / 0.0131 | 0.0231 / 0.0361 | 0.0176 / 0.0403 |
| GA crossover | 0.0713 / 0.0948 | 0.1905 / 0.1833 | 0.2102 / 0.2077 |
| GA crossover, repair | 0.0371 / 0.0743 | 0.0031 / 0.0179 | 0.0025 / 0.0113 |
| GA diffusion | 0.0150 / 0.0429 | 0.0122 / 0.0230 | 0.0205 / 0.0285 |
| GA diffusion, repair | 0.0150 / 0.0429 | 0.0031 / 0.0148 | 0.0116 / 0.0223 |
| greedy, restarts | 0.0130 / 0.0290 | 0.0130 / 0.0303 | 0.0155 / 0.0341 |
| GA crossover, copies kept | 0.0695 / 0.0695 | 0.1800 / 0.1800 | 0.2192 / 0.2192 |
| GA diffusion, no elitism | 0.1038 / 0.0890 | 0.3062 / 0.3020 | 0.3379 / 0.3401 |
| GA crossover, tuned | 0.0371 / 0.0743 | 0.0031 / 0.0179 | 0.0008 / 0.0110 |
| GA diffusion, tuned | 0.0150 / 0.0429 | 0.0029 / 0.0144 | 0.0042 / 0.0113 |

Budgets: n=5: B=1024, 100 datasets, n=8: B=4096, 100 datasets, n=10: B=8192, 100 datasets.
A share of successes counts a failed run as no success, over the datasets that have an exact reference; [k failed] counts such runs. Other cells are over the runs that finished, [k] their number when it is smaller.

### E3, pooled + W λ=1, known targets, n=5: the best loss after k evaluations reaches the exact minimum (share)

| method | 16 | 32 | 64 | 128 | 256 | 512 | 1024 |
|---|---|---|---|---|---|---|---|
| MH uniform | 0.000 | 0.020 | 0.030 | 0.640 | 1.000 | 1.000 | 1.000 |
| MH locally balanced | 0.000 | 0.000 | 0.000 | 0.000 | 0.200 | 0.690 | 0.690 |
| MH lab 3 informed, reversal 1 | 0.000 | 0.050 | 0.130 | 0.920 | 1.000 | 1.000 | 1.000 |
| population MH | 0.000 | 0.000 | 0.000 | 0.120 | 0.850 | 1.000 | 1.000 |
| MH T=0.3 | 0.000 | 0.020 | 0.050 | 0.630 | 1.000 | 1.000 | 1.000 |
| MH T=0.1 | 0.000 | 0.020 | 0.050 | 0.620 | 1.000 | 1.000 | 1.000 |
| GA crossover | 0.000 | 0.000 | 0.010 | 0.090 | 0.430 | 0.780 | 0.800 |
| GA crossover, repair | 0.000 | 0.000 | 0.010 | 0.020 | 0.260 | 0.940 | 1.000 |
| GA diffusion | 0.000 | 0.000 | 0.130 | 0.420 | 0.850 | 1.000 | 1.000 |
| GA diffusion, repair | 0.000 | 0.000 | 0.010 | 0.180 | 0.820 | 1.000 | 1.000 |
| greedy, restarts | 0.000 | 0.000 | 0.020 | 0.460 | 0.930 | 0.990 | 1.000 |
| GA crossover, copies kept | 0.000 | 0.000 | 0.000 | 0.060 | 0.460 | 0.600 | 0.600 |
| GA diffusion, no elitism | 0.000 | 0.000 | 0.060 | 0.310 | 0.690 | 0.960 | 0.990 |
| GA crossover, tuned | 0.000 | 0.000 | 0.010 | 0.020 | 0.260 | 0.940 | 1.000 |
| GA diffusion, tuned | 0.000 | 0.000 | 0.060 | 0.520 | 0.980 | 1.000 | 1.000 |

The truth is an exact minimiser on 0.990 of the datasets and the unique one on 0.990.
A share of successes counts a failed run as no success, over the datasets that have an exact reference; [k failed] counts such runs. Other cells are over the runs that finished, [k] their number when it is smaller.
Runs that the cap on proposals stopped before B evaluations keep at every later checkpoint the best loss and the mass they had when they stopped: MH uniform 100 of 100; MH locally balanced 100 of 100; MH lab 3 informed, reversal 1 100 of 100; population MH 100 of 100; MH T=0.3 100 of 100; MH T=0.1 100 of 100; GA crossover 99 of 100; GA diffusion 93 of 100; GA crossover, copies kept 100 of 100; GA diffusion, no elitism 30 of 100; GA diffusion, tuned 53 of 100.

### E3, pooled + W λ=1, known targets, n=5: mass of π on the graphs evaluated after k evaluations, median [quartiles]

| method | 16 | 32 | 64 | 128 | 256 | 512 | 1024 |
|---|---|---|---|---|---|---|---|
| MH uniform | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.993 [0.000, 1.000] | 1.000 [1.000, 1.000] | 1.000 [1.000, 1.000] | 1.000 [1.000, 1.000] |
| MH locally balanced | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.002] | 1.000 [0.002, 1.000] | 1.000 [0.002, 1.000] |
| MH lab 3 informed, reversal 1 | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 1.000 [0.997, 1.000] | 1.000 [1.000, 1.000] | 1.000 [1.000, 1.000] | 1.000 [1.000, 1.000] |
| population MH | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.999 [0.991, 1.000] | 1.000 [1.000, 1.000] | 1.000 [1.000, 1.000] |
| MH T=0.3 | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.994 [0.000, 1.000] | 1.000 [1.000, 1.000] | 1.000 [1.000, 1.000] | 1.000 [1.000, 1.000] |
| MH T=0.1 | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.992 [0.000, 1.000] | 1.000 [1.000, 1.000] | 1.000 [1.000, 1.000] | 1.000 [1.000, 1.000] |
| GA crossover | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.997] | 1.000 [1.000, 1.000] | 1.000 [1.000, 1.000] |
| GA crossover, repair | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.907] | 1.000 [1.000, 1.000] | 1.000 [1.000, 1.000] |
| GA diffusion | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.001 [0.000, 1.000] | 1.000 [1.000, 1.000] | 1.000 [1.000, 1.000] | 1.000 [1.000, 1.000] |
| GA diffusion, repair | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.007] | 1.000 [0.986, 1.000] | 1.000 [1.000, 1.000] | 1.000 [1.000, 1.000] |
| greedy, restarts | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 1.000] | 1.000 [1.000, 1.000] | 1.000 [1.000, 1.000] | 1.000 [1.000, 1.000] |
| GA crossover, copies kept | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.005 [0.000, 1.000] | 1.000 [0.000, 1.000] | 1.000 [0.000, 1.000] |
| GA diffusion, no elitism | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.001 [0.000, 0.995] | 1.000 [0.004, 1.000] | 1.000 [1.000, 1.000] | 1.000 [1.000, 1.000] |
| GA crossover, tuned | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.907] | 1.000 [1.000, 1.000] | 1.000 [1.000, 1.000] |
| GA diffusion, tuned | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.958 [0.001, 1.000] | 1.000 [1.000, 1.000] | 1.000 [1.000, 1.000] | 1.000 [1.000, 1.000] |

π(G) ∝ exp(-J(G)) over the DAGs, J the loss of the criterion with its price. The mass of π on the distinct graphs a method evaluated is the accuracy of its weights estimate (each graph weighted by exp(-J)): the total variation of that estimate to π is 1 minus the mass.
Runs that the cap on proposals stopped before B evaluations keep at every later checkpoint the best loss and the mass they had when they stopped: MH uniform 100 of 100; MH locally balanced 100 of 100; MH lab 3 informed, reversal 1 100 of 100; population MH 100 of 100; MH T=0.3 100 of 100; MH T=0.1 100 of 100; GA crossover 99 of 100; GA diffusion 93 of 100; GA crossover, copies kept 100 of 100; GA diffusion, no elitism 30 of 100; GA diffusion, tuned 53 of 100.

### E3, pooled + W λ=1, known targets, n=5: cost of the whole run

| method | evaluated graphs, smallest | evaluated graphs, mean | stopped by the cap | proposals, mean | local computations, mean | of them fits | seconds, mean | cyclic children |
|---|---|---|---|---|---|---|---|---|
| MH uniform | 126 | 224 | 1.00 | 51200 | 127 | 66 | 0.89 | — |
| MH locally balanced | 207 | 472 | 1.00 | 51200 | 132 | 68 | 1.70 | — |
| MH lab 3 informed, reversal 1 | 111 | 190 | 1.00 | 51200 | 125 | 65 | 0.89 | — |
| population MH | 240 | 385 | 1.00 | 51200 | 145 | 75 | 1.80 | — |
| MH T=0.3 | 123 | 184 | 1.00 | 51200 | 123 | 64 | 0.88 | — |
| MH T=0.1 | 123 | 181 | 1.00 | 51200 | 123 | 64 | 0.88 | — |
| GA crossover | 336 | 532 | 0.99 | 50891 | 136 | 70 | 0.81 | 0.505 |
| GA crossover, repair | 1024 | 1024 | 0.00 | 9100 | 147 | 76 | 0.32 | 0.506 |
| GA diffusion | 466 | 691 | 0.93 | 49810 | 130 | 68 | 0.69 | 0.555 |
| GA diffusion, repair | 1024 | 1024 | 0.00 | 4827 | 147 | 76 | 0.20 | 0.554 |
| greedy, restarts | 1024 | 1024 | 0.00 | 1589 | 152 | 78 | 0.07 | — |
| GA crossover, copies kept | 176 | 267 | 1.00 | 51200 | 132 | 69 | 0.78 | 0.430 |
| GA diffusion, no elitism | 700 | 986 | 0.30 | 33751 | 139 | 72 | 0.50 | 0.560 |
| GA crossover, tuned | 1024 | 1024 | 0.00 | 9100 | 147 | 76 | 0.32 | 0.506 |
| GA diffusion, tuned | 748 | 951 | 0.53 | 46417 | 142 | 73 | 0.82 | 0.186 |

The budget is B=1024 evaluated graphs; a run also stops after 50 B proposals, a cap checked between rounds. Greedy search is charged every move it scanned. Local computations are fits and instability evaluations. Cyclic children: their share among the children of the completed generations of a genetic algorithm, dropped or, with repair, repaired. Every column is over the runs that finished, [k] their number when it is smaller.
The seconds of the methods that read the effect tests of the dataset (GA diffusion; GA diffusion, repair; GA diffusion, no elitism; GA diffusion, tuned) leave the tests out: they are computed once per dataset before the methods run, 0.005 s on average over 100 datasets.

### E3, pooled + W λ=1, known targets, n=5: diversity of the population after k evaluations, distinct graphs / mean edges in which two members differ

| method | 16 | 32 | 64 | 128 | 256 | 512 | 1024 |
|---|---|---|---|---|---|---|---|
| MH uniform | 4.0 / 8.70 | 4.0 / 8.70 | 3.9 / 7.11 | 3.6 / 5.26 [99] | 2.0 / 1.26 [25] | — | — |
| MH locally balanced | 4.0 / 6.85 | 4.0 / 6.85 | 4.0 / 6.85 | 4.0 / 6.85 | 3.9 / 7.31 [98] | 3.7 / 7.54 [28] | — |
| MH lab 3 informed, reversal 1 | 4.0 / 8.33 | 4.0 / 8.33 | 3.7 / 5.89 | 2.7 / 3.14 [96] | 2.0 / 0.73 [8] | — | — |
| population MH | 8.0 / 7.53 | 8.0 / 8.02 | 8.0 / 8.65 | 8.0 / 8.65 | 7.1 / 6.41 [97] | — | — |
| MH T=0.3 | 4.0 / 8.69 | 4.0 / 8.69 | 3.9 / 7.15 | 3.6 / 5.32 [99] | 2.0 / 1.50 [1] | — | — |
| MH T=0.1 | 4.0 / 8.71 | 4.0 / 8.71 | 3.9 / 7.13 | 3.6 / 5.31 [99] | 2.0 / 0.50 [1] | — | — |
| GA crossover | 20.0 / 7.64 | 20.0 / 7.62 | 20.0 / 7.05 | 20.0 / 5.17 | 20.0 / 3.44 | 20.0 / 3.02 [54] | 20.0 / 4.59 [1] |
| GA crossover, repair | 20.0 / 7.69 | 20.0 / 7.69 | 20.0 / 7.21 | 20.0 / 5.84 | 20.0 / 4.07 | 20.0 / 3.01 | 20.0 / 2.87 |
| GA diffusion | 5.0 / 6.01 | 5.0 / 4.26 | 5.0 / 2.44 | 5.0 / 2.01 | 5.0 / 1.81 | 5.0 / 1.72 [88] | 5.0 / 1.60 [7] |
| GA diffusion, repair | 5.0 / 6.61 | 5.0 / 5.75 | 5.0 / 4.24 | 5.0 / 2.67 | 5.0 / 1.83 | 5.0 / 1.71 | 5.0 / 1.71 |
| greedy, restarts | 1.0 / 0.00 | 1.0 / 0.00 | 1.0 / 0.00 | 1.1 / 0.37 | 1.3 / 1.10 | 1.5 / 1.24 | 1.8 / 1.31 |
| GA crossover, copies kept | 19.6 / 7.64 | 19.6 / 7.62 | 18.4 / 6.87 | 16.0 / 4.40 | 10.4 / 2.53 [47] | — | — |
| GA diffusion, no elitism | 4.6 / 6.01 | 4.2 / 3.98 | 3.6 / 2.27 | 3.2 / 1.81 | 3.5 / 1.74 | 3.5 / 1.80 | 3.5 / 1.91 [70] |
| GA crossover, tuned | 20.0 / 7.69 | 20.0 / 7.69 | 20.0 / 7.21 | 20.0 / 5.84 | 20.0 / 4.07 | 20.0 / 3.01 | 20.0 / 2.87 |
| GA diffusion, tuned | 5.0 / 5.19 | 5.0 / 4.21 | 5.0 / 3.10 | 5.0 / 2.13 | 5.0 / 1.73 | 5.0 / 1.71 | 5.0 / 1.82 [47] |

The population is the current state of each chain, the members of population MH and of a genetic algorithm, and the local minima of the climbs of greedy search that finished. A reversed edge counts twice. Read at the end of the round in which the method reached k evaluations, so a population may be that of a few more.
Over the runs that finished and reached k evaluations, [k] their number when it is smaller.
greedy, restarts: no climb finished on 0 of 100 datasets; there its population is the lowest graph it evaluated.

### E3, pooled + W λ=1, known targets, n=5: units of time since the lowest loss in the population last fell / units elapsed, medians

| method (unit) | 16 | 32 | 64 | 128 | 256 | 512 | 1024 |
|---|---|---|---|---|---|---|---|
| MH uniform (steps of each chain) | 2 / 16 | 2 / 16 | 5 / 32 | 12 / 48 [99] | 2802 / 2848 [25] | — | — |
| MH locally balanced (steps of each chain) | 0 / 1 | 0 / 1 | 0 / 1 | 0 / 1 | 0 / 4 [98] | 660 / 1148 [28] | — |
| MH lab 3 informed, reversal 1 (steps of each chain) | 1 / 16 | 1 / 16 | 6 / 32 | 22 / 48 [96] | 4223 / 4240 [8] | — | — |
| population MH (steps of the population) | 8 / 16 | 12 / 32 | 14 / 80 | 33 / 160 | 134 / 416 [97] | — | — |
| MH T=0.3 (steps of each chain) | 2 / 16 | 2 / 16 | 4 / 32 | 12 / 48 [99] | 177 / 224 [1] | — | — |
| MH T=0.1 (steps of each chain) | 2 / 16 | 2 / 16 | 5 / 32 | 12 / 48 [99] | 385 / 432 [1] | — | — |
| GA crossover (generations) | 1 / 1 | 1 / 2 | 1 / 5 | 2 / 13 | 8 / 33 | 240 / 292 [54] | 876 / 1015 [1] |
| GA crossover, repair (generations) | 1 / 1 | 1 / 1 | 1 / 3 | 1 / 6 | 2 / 15 | 22 / 42 | 376 / 398 |
| GA diffusion (generations) | 0 / 2 | 0 / 5 | 3 / 15 | 12 / 45 | 86 / 158 | 856 / 937 [88] | 1470 / 1594 [7] |
| GA diffusion, repair (generations) | 0 / 1 | 0 / 2 | 0 / 5 | 1 / 10 | 8 / 23 | 54 / 70 | 226 / 242 |
| greedy, restarts (climbs) | 0 / 1 | 0 / 1 | 0 / 1 | 0 / 1 | 2 / 3 | 4 / 6 | 11 / 12 |
| GA crossover, copies kept (generations) | 1 / 1 | 1 / 2 | 1 / 5 | 2 / 13 | 5 / 35 [47] | — | — |
| GA diffusion, no elitism (generations) | 0 / 2 | 1 / 5 | 4 / 14 | 10 / 41 | 60 / 115 | 335 / 392 | 1153 / 1278 [70] |
| GA crossover, tuned (generations) | 1 / 1 | 1 / 1 | 1 / 3 | 1 / 6 | 2 / 15 | 22 / 42 | 376 / 398 |
| GA diffusion, tuned (generations) | 0 / 2 | 0 / 5 | 1 / 12 | 6 / 28 | 71 / 96 | 534 / 552 | 2151 / 2172 [47] |

Read at the end of the round in which the method reached k evaluations, so a population may be that of a few more. A loss that ties the lowest one is no improvement. Over the runs that finished and reached k evaluations, [k] their number when it is smaller.

### E3 e3v2_n5_known: failures (variant, cause, count)

| variant | cause | count |
|---|---|---|
| none |  | 0 |

### E3, pooled + W λ=1, known targets, n=8: the best loss after k evaluations reaches the exact minimum (share)

| method | 64 | 128 | 256 | 512 | 1024 | 2048 | 4096 |
|---|---|---|---|---|---|---|---|
| MH uniform | 0.000 | 0.000 | 0.010 | 0.200 | 0.910 | 1.000 | 1.000 |
| MH locally balanced | 0.000 | 0.000 | 0.000 | 0.000 | 0.010 | 0.170 | 0.210 |
| MH lab 3 informed, reversal 1 | 0.000 | 0.000 | 0.000 | 0.310 | 0.960 | 1.000 | 1.000 |
| population MH | 0.000 | 0.000 | 0.000 | 0.010 | 0.320 | 1.000 | 1.000 |
| MH T=0.3 | 0.000 | 0.000 | 0.010 | 0.170 | 0.930 | 0.960 | 0.960 |
| MH T=0.1 | 0.000 | 0.000 | 0.010 | 0.150 | 0.920 | 0.950 | 0.950 |
| GA crossover | 0.000 | 0.000 | 0.000 | 0.000 | 0.060 | 0.070 | 0.070 |
| GA crossover, repair | 0.000 | 0.000 | 0.000 | 0.020 | 0.230 | 0.900 | 0.980 |
| GA diffusion | 0.000 | 0.000 | 0.000 | 0.000 | 0.120 | 0.490 | 0.900 |
| GA diffusion, repair | 0.000 | 0.000 | 0.000 | 0.000 | 0.010 | 0.530 | 0.970 |
| greedy, restarts | 0.000 | 0.000 | 0.000 | 0.210 | 0.790 | 0.930 | 0.980 |
| GA crossover, copies kept | 0.000 | 0.000 | 0.000 | 0.000 | 0.050 | 0.060 | 0.060 |
| GA diffusion, no elitism | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| GA crossover, tuned | 0.000 | 0.000 | 0.000 | 0.020 | 0.230 | 0.900 | 0.980 |
| GA diffusion, tuned | 0.000 | 0.000 | 0.000 | 0.050 | 0.790 | 0.980 | 1.000 |

The truth is an exact minimiser on 0.980 of the datasets and the unique one on 0.980.
A share of successes counts a failed run as no success, over the datasets that have an exact reference; [k failed] counts such runs. Other cells are over the runs that finished, [k] their number when it is smaller.
Runs that the cap on proposals stopped before B evaluations keep at every later checkpoint the best loss and the mass they had when they stopped: MH uniform 98 of 100; MH locally balanced 35 of 100; MH lab 3 informed, reversal 1 98 of 100; population MH 77 of 100; MH T=0.3 100 of 100; MH T=0.1 100 of 100; GA crossover 58 of 100; GA crossover, copies kept 100 of 100.

### E3, pooled + W λ=1, known targets, n=8: mass of π on the graphs evaluated after k evaluations, median [quartiles]

| method | 64 | 128 | 256 | 512 | 1024 | 2048 | 4096 |
|---|---|---|---|---|---|---|---|
| MH uniform | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.003] | 0.998 [0.995, 0.999] | 1.000 [1.000, 1.000] | 1.000 [1.000, 1.000] |
| MH locally balanced | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.002] |
| MH lab 3 informed, reversal 1 | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.001 [0.000, 0.920] | 0.999 [0.998, 1.000] | 1.000 [1.000, 1.000] | 1.000 [1.000, 1.000] |
| population MH | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.001 [0.000, 0.905] | 0.999 [0.997, 0.999] | 1.000 [1.000, 1.000] |
| MH T=0.3 | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.003] | 0.998 [0.995, 0.999] | 0.998 [0.996, 0.999] | 0.998 [0.996, 0.999] |
| MH T=0.1 | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.002] | 0.997 [0.993, 0.999] | 0.998 [0.995, 0.999] | 0.998 [0.995, 0.999] |
| GA crossover | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] |
| GA crossover, repair | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.031] | 0.999 [0.992, 1.000] | 1.000 [1.000, 1.000] |
| GA diffusion | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.002] | 0.230 [0.000, 0.976] | 0.998 [0.990, 1.000] |
| GA diffusion, repair | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.001] | 0.863 [0.006, 0.959] | 0.990 [0.979, 0.994] |
| greedy, restarts | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.996 [0.981, 0.998] | 0.998 [0.996, 0.999] | 0.999 [0.997, 0.999] |
| GA crossover, copies kept | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] |
| GA diffusion, no elitism | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] |
| GA crossover, tuned | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.031] | 0.999 [0.992, 1.000] | 1.000 [1.000, 1.000] |
| GA diffusion, tuned | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.972 [0.894, 0.989] | 0.999 [0.999, 1.000] | 1.000 [0.999, 1.000] |

π(G) ∝ exp(-J(G)) over the DAGs, J the loss of the criterion with its price. The mass of π on the distinct graphs a method evaluated is the accuracy of its weights estimate (each graph weighted by exp(-J)): the total variation of that estimate to π is 1 minus the mass.
Runs that the cap on proposals stopped before B evaluations keep at every later checkpoint the best loss and the mass they had when they stopped: MH uniform 98 of 100; MH locally balanced 35 of 100; MH lab 3 informed, reversal 1 98 of 100; population MH 77 of 100; MH T=0.3 100 of 100; MH T=0.1 100 of 100; GA crossover 58 of 100; GA crossover, copies kept 100 of 100.

### E3, pooled + W λ=1, known targets, n=8: cost of the whole run

| method | evaluated graphs, smallest | evaluated graphs, mean | stopped by the cap | proposals, mean | local computations, mean | of them fits | seconds, mean | cyclic children |
|---|---|---|---|---|---|---|---|---|
| MH uniform | 1129 | 2444 | 0.98 | 204246 | 751 | 380 | 6.09 | — |
| MH locally balanced | 879 | 3332 | 0.35 | 93224 | 680 | 344 | 6.18 | — |
| MH lab 3 informed, reversal 1 | 1037 | 2202 | 0.98 | 203927 | 731 | 370 | 6.01 | — |
| population MH | 2449 | 3448 | 0.77 | 189647 | 1034 | 521 | 12.37 | — |
| MH T=0.3 | 643 | 957 | 1.00 | 204800 | 627 | 317 | 5.42 | — |
| MH T=0.1 | 629 | 890 | 1.00 | 204800 | 614 | 311 | 5.39 | — |
| GA crossover | 1736 | 3633 | 0.58 | 160248 | 716 | 362 | 5.26 | 0.401 |
| GA crossover, repair | 4096 | 4096 | 0.00 | 17512 | 971 | 490 | 1.39 | 0.363 |
| GA diffusion | 4096 | 4096 | 0.00 | 27686 | 843 | 426 | 1.26 | 0.779 |
| GA diffusion, repair | 4096 | 4096 | 0.00 | 4461 | 1190 | 599 | 1.13 | 0.766 |
| greedy, restarts | 4096 | 4096 | 0.00 | 4542 | 903 | 456 | 0.68 | — |
| GA crossover, copies kept | 640 | 995 | 1.00 | 204800 | 635 | 322 | 5.41 | 0.356 |
| GA diffusion, no elitism | 4096 | 4096 | 0.00 | 30398 | 1842 | 925 | 2.08 | 0.844 |
| GA crossover, tuned | 4096 | 4096 | 0.00 | 17512 | 971 | 490 | 1.39 | 0.363 |
| GA diffusion, tuned | 4096 | 4096 | 0.00 | 18836 | 830 | 419 | 1.18 | 0.288 |

The budget is B=4096 evaluated graphs; a run also stops after 50 B proposals, a cap checked between rounds. Greedy search is charged every move it scanned. Local computations are fits and instability evaluations. Cyclic children: their share among the children of the completed generations of a genetic algorithm, dropped or, with repair, repaired. Every column is over the runs that finished, [k] their number when it is smaller.
The seconds of the methods that read the effect tests of the dataset (GA diffusion; GA diffusion, repair; GA diffusion, no elitism; GA diffusion, tuned) leave the tests out: they are computed once per dataset before the methods run, 0.013 s on average over 100 datasets.

### E3, pooled + W λ=1, known targets, n=8: diversity of the population after k evaluations, distinct graphs / mean edges in which two members differ

| method | 64 | 128 | 256 | 512 | 1024 | 2048 | 4096 |
|---|---|---|---|---|---|---|---|
| MH uniform | 4.0 / 21.76 | 4.0 / 22.04 | 4.0 / 20.05 | 4.0 / 14.25 | 2.8 / 5.71 | 2.6 / 3.62 [72] | 3.5 / 9.67 [2] |
| MH locally balanced | 4.0 / 18.35 | 4.0 / 18.35 | 4.0 / 18.35 | 4.0 / 18.89 | 4.0 / 20.04 [97] | 4.0 / 18.80 [75] | 4.0 / 17.91 [65] |
| MH lab 3 informed, reversal 1 | 4.0 / 21.71 | 4.0 / 21.59 | 4.0 / 18.86 | 3.9 / 11.60 | 2.5 / 4.13 | 2.7 / 3.47 [53] | 3.5 / 1.58 [2] |
| population MH | 8.0 / 21.07 | 8.0 / 22.23 | 8.0 / 22.80 | 8.0 / 21.13 | 8.0 / 15.79 | 4.7 / 5.68 | 4.0 / 4.17 [23] |
| MH T=0.3 | 4.0 / 21.63 | 4.0 / 21.93 | 4.0 / 20.08 | 4.0 / 14.12 | 3.2 / 9.86 [30] | — | — |
| MH T=0.1 | 4.0 / 21.64 | 4.0 / 21.97 | 4.0 / 20.13 | 4.0 / 14.21 | 3.5 / 10.61 [16] | — | — |
| GA crossover | 20.0 / 17.12 | 20.0 / 9.90 | 20.0 / 6.12 | 20.0 / 4.36 | 20.0 / 2.37 | 20.0 / 2.20 [98] | 20.0 / 2.02 [42] |
| GA crossover, repair | 20.0 / 18.19 | 20.0 / 14.29 | 20.0 / 9.24 | 20.0 / 6.04 | 20.0 / 3.80 | 20.0 / 2.15 | 20.0 / 1.97 |
| GA diffusion | 5.0 / 4.79 | 5.0 / 4.02 | 5.0 / 3.34 | 5.0 / 2.85 | 5.0 / 2.36 | 5.0 / 2.06 | 5.0 / 1.64 |
| GA diffusion, repair | 5.0 / 11.73 | 5.0 / 8.54 | 5.0 / 6.10 | 5.0 / 4.95 | 5.0 / 3.34 | 5.0 / 2.05 | 5.0 / 1.63 |
| greedy, restarts | 1.0 / 0.00 | 1.0 / 0.00 | 1.0 / 0.00 | 1.0 / 0.18 | 1.3 / 2.76 | 1.6 / 3.35 | 2.0 / 4.02 |
| GA crossover, copies kept | 19.0 / 16.37 | 18.7 / 9.69 | 18.5 / 5.48 | 17.2 / 3.90 | 8.6 / 1.68 [39] | — | — |
| GA diffusion, no elitism | 3.5 / 7.30 | 3.7 / 6.70 | 3.8 / 7.14 | 3.7 / 6.94 | 3.6 / 6.96 | 3.6 / 6.50 | 3.1 / 6.53 |
| GA crossover, tuned | 20.0 / 18.19 | 20.0 / 14.29 | 20.0 / 9.24 | 20.0 / 6.04 | 20.0 / 3.80 | 20.0 / 2.15 | 20.0 / 1.97 |
| GA diffusion, tuned | 5.0 / 5.62 | 5.0 / 4.33 | 5.0 / 3.64 | 5.0 / 2.96 | 5.0 / 1.80 | 5.0 / 1.61 | 5.0 / 1.61 |

The population is the current state of each chain, the members of population MH and of a genetic algorithm, and the local minima of the climbs of greedy search that finished. A reversed edge counts twice. Read at the end of the round in which the method reached k evaluations, so a population may be that of a few more.
Over the runs that finished and reached k evaluations, [k] their number when it is smaller.
greedy, restarts: no climb finished on 0 of 100 datasets; there its population is the lowest graph it evaluated.

### E3, pooled + W λ=1, known targets, n=8: units of time since the lowest loss in the population last fell / units elapsed, medians

| method (unit) | 64 | 128 | 256 | 512 | 1024 | 2048 | 4096 |
|---|---|---|---|---|---|---|---|
| MH uniform (steps of each chain) | 1 / 16 | 3 / 48 | 6 / 80 | 16 / 160 | 509 / 696 | 14487 / 14888 [72] | 44039 / 44281 [2] |
| MH locally balanced (steps of each chain) | 0 / 1 | 0 / 1 | 0 / 1 | 0 / 2 | 0 / 6 [97] | 34 / 61 [75] | 1850 / 2191 [65] |
| MH lab 3 informed, reversal 1 (steps of each chain) | 1 / 16 | 2 / 48 | 4 / 80 | 14 / 160 | 1448 / 1696 | 23474 / 23616 [53] | 39904 / 40296 [2] |
| population MH (steps of the population) | 17 / 80 | 16 / 160 | 22 / 320 | 46 / 672 | 116 / 1424 | 3646 / 5064 | 148933 / 150656 [23] |
| MH T=0.3 (steps of each chain) | 2 / 16 | 3 / 48 | 5 / 80 | 12 / 160 | 314 / 632 [30] | — | — |
| MH T=0.1 (steps of each chain) | 1 / 16 | 3 / 48 | 6 / 80 | 13 / 160 | 124 / 440 [16] | — | — |
| GA crossover (generations) | 2 / 6 | 1 / 14 | 1 / 28 | 2 / 54 | 26 / 114 | 545 / 644 [98] | 4418 / 4538 [42] |
| GA crossover, repair (generations) | 1 / 3 | 1 / 6 | 1 / 13 | 1 / 27 | 2 / 56 | 72 / 144 | 756 / 827 |
| GA diffusion (generations) | 2 / 21 | 4 / 50 | 6 / 102 | 14 / 199 | 22 / 370 | 70 / 686 | 537 / 1320 |
| GA diffusion, repair (generations) | 0 / 4 | 0 / 7 | 0 / 13 | 1 / 27 | 3 / 54 | 20 / 108 | 118 / 223 |
| greedy, restarts (climbs) | 0 / 1 | 0 / 1 | 0 / 1 | 0 / 1 | 1 / 2 | 2 / 3 | 5 / 6 |
| GA crossover, copies kept (generations) | 2 / 6 | 1 / 14 | 1 / 28 | 2 / 54 | 16 / 120 [39] | — | — |
| GA diffusion, no elitism (generations) | 4 / 17 | 14 / 41 | 38 / 88 | 90 / 182 | 158 / 368 | 347 / 734 | 654 / 1480 |
| GA crossover, tuned (generations) | 1 / 3 | 1 / 6 | 1 / 13 | 1 / 27 | 2 / 56 | 72 / 144 | 756 / 827 |
| GA diffusion, tuned (generations) | 0 / 5 | 0 / 11 | 0 / 23 | 2 / 47 | 24 / 103 | 238 / 319 | 884 / 966 |

Read at the end of the round in which the method reached k evaluations, so a population may be that of a few more. A loss that ties the lowest one is no improvement. Over the runs that finished and reached k evaluations, [k] their number when it is smaller.

### E3 e3v2_n8_known: failures (variant, cause, count)

| variant | cause | count |
|---|---|---|
| none |  | 0 |

### E3, pooled + W λ=1, known targets, n=10: the best loss after k evaluations reaches the exact minimum (share)

| method | 128 | 256 | 512 | 1024 | 2048 | 4096 | 8192 |
|---|---|---|---|---|---|---|---|
| MH uniform | 0.000 | 0.000 | 0.000 | 0.130 | 0.920 | 0.990 | 1.000 |
| MH locally balanced | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.060 | 0.060 |
| MH lab 3 informed, reversal 1 | 0.000 | 0.000 | 0.000 | 0.370 | 0.980 | 1.000 | 1.000 |
| population MH | 0.000 | 0.000 | 0.000 | 0.000 | 0.270 | 1.000 | 1.000 |
| MH T=0.3 | 0.000 | 0.000 | 0.000 | 0.080 | 0.960 | 0.990 | 0.990 |
| MH T=0.1 | 0.000 | 0.000 | 0.000 | 0.120 | 0.950 | 0.960 | 0.960 |
| GA crossover | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| GA crossover, repair | 0.000 | 0.000 | 0.000 | 0.010 | 0.380 | 0.900 | 0.980 |
| GA diffusion | 0.000 | 0.000 | 0.000 | 0.000 | 0.010 | 0.190 | 0.680 |
| GA diffusion, repair | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.010 | 0.210 |
| greedy, restarts | 0.000 | 0.000 | 0.000 | 0.170 | 0.770 | 0.910 | 0.950 |
| GA crossover, copies kept | 0.000 | 0.000 | 0.000 | 0.000 | 0.010 | 0.010 | 0.010 |
| GA diffusion, no elitism | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| GA crossover, tuned | 0.000 | 0.000 | 0.000 | 0.000 | 0.090 | 0.780 | 1.000 |
| GA diffusion, tuned | 0.000 | 0.000 | 0.000 | 0.010 | 0.630 | 0.980 | 0.990 |

The truth is an exact minimiser on 0.960 of the datasets and the unique one on 0.960.
A share of successes counts a failed run as no success, over the datasets that have an exact reference; [k failed] counts such runs. Other cells are over the runs that finished, [k] their number when it is smaller.
Runs that the cap on proposals stopped before B evaluations keep at every later checkpoint the best loss and the mass they had when they stopped: MH uniform 67 of 100; MH locally balanced 29 of 100; MH lab 3 informed, reversal 1 73 of 100; population MH 23 of 100; MH T=0.3 100 of 100; MH T=0.1 100 of 100; GA crossover 68 of 100; GA crossover, copies kept 100 of 100.

### E3, pooled + W λ=1, known targets, n=10: mass of π on the graphs evaluated after k evaluations, median [quartiles]

| method | 128 | 256 | 512 | 1024 | 2048 | 4096 | 8192 |
|---|---|---|---|---|---|---|---|
| MH uniform | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.001] | 0.992 [0.984, 0.996] | 0.999 [0.998, 1.000] | 1.000 [1.000, 1.000] |
| MH locally balanced | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] |
| MH lab 3 informed, reversal 1 | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.001 [0.000, 0.886] | 0.996 [0.993, 0.998] | 0.999 [0.998, 1.000] | 1.000 [1.000, 1.000] |
| population MH | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.001 [0.000, 0.827] | 0.994 [0.989, 0.997] | 1.000 [0.999, 1.000] |
| MH T=0.3 | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.001] | 0.991 [0.986, 0.996] | 0.992 [0.989, 0.997] | 0.992 [0.989, 0.997] |
| MH T=0.1 | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.991 [0.986, 0.996] | 0.992 [0.987, 0.996] | 0.992 [0.987, 0.996] |
| GA crossover | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] |
| GA crossover, repair | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.003 [0.000, 0.931] | 0.998 [0.993, 0.999] | 0.999 [0.999, 1.000] |
| GA diffusion | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.014] | 0.914 [0.022, 0.960] |
| GA diffusion, repair | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.005 [0.001, 0.025] |
| greedy, restarts | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.989 [0.868, 0.995] | 0.992 [0.986, 0.996] | 0.994 [0.989, 0.997] |
| GA crossover, copies kept | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] |
| GA diffusion, no elitism | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] |
| GA crossover, tuned | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.004] | 0.941 [0.842, 0.963] | 0.994 [0.991, 0.997] |
| GA diffusion, tuned | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.903 [0.009, 0.958] | 0.996 [0.993, 0.998] | 0.998 [0.997, 0.999] |

π(G) ∝ exp(-J(G)) over the DAGs, J the loss of the criterion with its price. The mass of π on the distinct graphs a method evaluated is the accuracy of its weights estimate (each graph weighted by exp(-J)): the total variation of that estimate to π is 1 minus the mass.
Runs that the cap on proposals stopped before B evaluations keep at every later checkpoint the best loss and the mass they had when they stopped: MH uniform 67 of 100; MH locally balanced 29 of 100; MH lab 3 informed, reversal 1 73 of 100; population MH 23 of 100; MH T=0.3 100 of 100; MH T=0.1 100 of 100; GA crossover 68 of 100; GA crossover, copies kept 100 of 100.

### E3, pooled + W λ=1, known targets, n=10: cost of the whole run

| method | evaluated graphs, smallest | evaluated graphs, mean | stopped by the cap | proposals, mean | local computations, mean | of them fits | seconds, mean | cyclic children |
|---|---|---|---|---|---|---|---|---|
| MH uniform | 4085 | 7051 | 0.67 | 347413 | 1662 | 836 | 18.80 | — |
| MH locally balanced | 1363 | 6704 | 0.29 | 138789 | 1246 | 628 | 13.33 | — |
| MH lab 3 informed, reversal 1 | 3373 | 6643 | 0.73 | 373170 | 1568 | 789 | 19.76 | — |
| population MH | 5683 | 8023 | 0.23 | 221422 | 2345 | 1178 | 25.97 | — |
| MH T=0.3 | 1211 | 1934 | 1.00 | 409600 | 1266 | 638 | 14.49 | — |
| MH T=0.1 | 1133 | 1798 | 1.00 | 409600 | 1239 | 625 | 14.36 | — |
| GA crossover | 3532 | 7030 | 0.68 | 355899 | 1308 | 659 | 18.19 | 0.394 |
| GA crossover, repair | 8192 | 8192 | 0.00 | 41486 | 2072 | 1041 | 4.39 | 0.317 |
| GA diffusion | 8192 | 8192 | 0.00 | 99218 | 2491 | 1250 | 5.85 | 0.899 |
| GA diffusion, repair | 8192 | 8192 | 0.00 | 8232 | 3928 | 1969 | 4.83 | 0.887 |
| greedy, restarts | 8192 | 8192 | 0.00 | 8683 | 1736 | 873 | 1.83 | — |
| GA crossover, copies kept | 1248 | 1694 | 1.00 | 409600 | 1128 | 569 | 15.03 | 0.363 |
| GA diffusion, no elitism | 8192 | 8192 | 0.00 | 165719 | 8424 | 4217 | 14.87 | 0.947 |
| GA crossover, tuned | 8192 | 8192 | 0.00 | 9183 | 2695 | 1352 | 3.21 | 0.562 |
| GA diffusion, tuned | 8192 | 8192 | 0.00 | 18780 | 1956 | 983 | 2.80 | 0.375 |

The budget is B=8192 evaluated graphs; a run also stops after 50 B proposals, a cap checked between rounds. Greedy search is charged every move it scanned. Local computations are fits and instability evaluations. Cyclic children: their share among the children of the completed generations of a genetic algorithm, dropped or, with repair, repaired. Every column is over the runs that finished, [k] their number when it is smaller.
The seconds of the methods that read the effect tests of the dataset (GA diffusion; GA diffusion, repair; GA diffusion, no elitism; GA diffusion, tuned) leave the tests out: they are computed once per dataset before the methods run, 0.021 s on average over 100 datasets.

### E3, pooled + W λ=1, known targets, n=10: diversity of the population after k evaluations, distinct graphs / mean edges in which two members differ

| method | 128 | 256 | 512 | 1024 | 2048 | 4096 | 8192 |
|---|---|---|---|---|---|---|---|
| MH uniform | 4.0 / 34.20 | 4.0 / 33.65 | 4.0 / 30.12 | 4.0 / 20.47 | 3.0 / 8.88 | 2.7 / 5.26 [99] | 3.0 / 4.44 [33] |
| MH locally balanced | 4.0 / 29.01 | 4.0 / 29.01 | 4.0 / 29.01 | 4.0 / 30.13 | 4.0 / 31.77 [91] | 4.0 / 29.76 [76] | 4.0 / 29.03 [71] |
| MH lab 3 informed, reversal 1 | 4.0 / 34.18 | 4.0 / 33.01 | 4.0 / 27.87 | 4.0 / 16.68 | 3.0 / 7.16 | 2.7 / 4.49 [95] | 2.8 / 4.18 [27] |
| population MH | 8.0 / 34.01 | 8.0 / 35.17 | 8.0 / 34.81 | 8.0 / 30.69 | 8.0 / 21.42 | 5.5 / 9.07 | 4.0 / 5.21 [77] |
| MH T=0.3 | 4.0 / 34.22 | 4.0 / 33.72 | 4.0 / 29.98 | 4.0 / 20.43 | 3.2 / 11.14 [32] | — | — |
| MH T=0.1 | 4.0 / 34.28 | 4.0 / 33.75 | 4.0 / 30.05 | 4.0 / 20.41 | 3.1 / 8.68 [15] | — | — |
| GA crossover | 20.0 / 14.11 | 20.0 / 7.16 | 20.0 / 6.17 | 20.0 / 3.98 | 20.0 / 2.30 | 20.0 / 2.23 [97] | 20.0 / 2.09 [32] |
| GA crossover, repair | 20.0 / 21.60 | 20.0 / 13.36 | 20.0 / 7.99 | 20.0 / 6.12 | 20.0 / 3.24 | 20.0 / 2.02 | 20.0 / 1.93 |
| GA diffusion | 5.0 / 6.22 | 5.0 / 5.26 | 5.0 / 4.53 | 5.0 / 4.32 | 5.0 / 3.66 | 5.0 / 2.75 | 5.0 / 1.90 |
| GA diffusion, repair | 5.0 / 13.89 | 5.0 / 10.69 | 5.0 / 9.06 | 5.0 / 7.52 | 5.0 / 5.62 | 5.0 / 3.85 | 5.0 / 2.51 |
| greedy, restarts | 1.0 / 0.00 | 1.0 / 0.00 | 1.0 / 0.00 | 1.0 / 0.00 | 1.3 / 4.18 | 1.6 / 5.71 | 2.0 / 7.01 |
| GA crossover, copies kept | 18.9 / 12.93 | 19.2 / 7.10 | 19.0 / 5.71 | 17.5 / 3.55 | 8.2 / 1.73 [10] | — | — |
| GA diffusion, no elitism | 1.9 / 4.08 | 2.1 / 4.99 | 1.9 / 4.62 | 2.1 / 4.97 | 2.0 / 4.59 | 2.0 / 4.95 | 1.7 / 4.08 |
| GA crossover, tuned | 20.0 / 23.60 | 20.0 / 16.43 | 20.0 / 11.88 | 20.0 / 9.11 | 20.0 / 5.57 | 20.0 / 2.60 | 20.0 / 1.93 |
| GA diffusion, tuned | 5.0 / 6.56 | 5.0 / 5.14 | 5.0 / 4.46 | 5.0 / 3.45 | 5.0 / 1.89 | 5.0 / 1.63 | 5.0 / 1.62 |

The population is the current state of each chain, the members of population MH and of a genetic algorithm, and the local minima of the climbs of greedy search that finished. A reversed edge counts twice. Read at the end of the round in which the method reached k evaluations, so a population may be that of a few more.
Over the runs that finished and reached k evaluations, [k] their number when it is smaller.
greedy, restarts: no climb finished on 0 of 100 datasets; there its population is the lowest graph it evaluated.

### E3, pooled + W λ=1, known targets, n=10: units of time since the lowest loss in the population last fell / units elapsed, medians

| method (unit) | 128 | 256 | 512 | 1024 | 2048 | 4096 | 8192 |
|---|---|---|---|---|---|---|---|
| MH uniform (steps of each chain) | 2 / 32 | 3 / 80 | 5 / 144 | 14 / 296 | 712 / 1176 | 13855 / 14208 [99] | 51496 / 52224 [33] |
| MH locally balanced (steps of each chain) | 0 / 1 | 0 / 1 | 0 / 1 | 0 / 3 | 0 / 9 [91] | 20 / 104 [76] | 639 / 1155 [71] |
| MH lab 3 informed, reversal 1 (steps of each chain) | 1 / 32 | 3 / 80 | 6 / 144 | 23 / 304 | 1701 / 2048 | 19132 / 19696 [95] | 76922 / 77280 [27] |
| population MH (steps of the population) | 16 / 160 | 20 / 320 | 28 / 656 | 54 / 1360 | 214 / 2832 | 5000 / 7976 | 141723 / 145824 [77] |
| MH T=0.3 (steps of each chain) | 2 / 32 | 3 / 80 | 5 / 144 | 16 / 304 | 557 / 1232 [32] | — | — |
| MH T=0.1 (steps of each chain) | 2 / 32 | 4 / 80 | 5 / 144 | 16 / 304 | 563 / 944 [15] | — | — |
| GA crossover (generations) | 1 / 16 | 0 / 30 | 1 / 56 | 4 / 105 | 95 / 230 | 1370 / 1505 [97] | 11854 / 12130 [32] |
| GA crossover, repair (generations) | 1 / 6 | 0 / 13 | 1 / 26 | 1 / 54 | 5 / 112 | 213 / 324 | 1782 / 1926 |
| GA diffusion (generations) | 8 / 138 | 15 / 297 | 22 / 564 | 29 / 1053 | 48 / 1806 | 175 / 2940 | 772 / 4509 |
| GA diffusion, repair (generations) | 0 / 7 | 0 / 13 | 1 / 26 | 2 / 52 | 8 / 103 | 12 / 206 | 58 / 412 |
| greedy, restarts (climbs) | 0 / 1 | 0 / 1 | 0 / 1 | 0 / 1 | 1 / 2 | 2 / 3 | 4 / 5 |
| GA crossover, copies kept (generations) | 1 / 16 | 1 / 29 | 1 / 55 | 4 / 104 | 36 / 240 [10] | — | — |
| GA diffusion, no elitism (generations) | 38 / 106 | 97 / 232 | 220 / 485 | 518 / 983 | 968 / 1972 | 2052 / 3982 | 3806 / 7942 |
| GA crossover, tuned (generations) | 1 / 6 | 0 / 12 | 1 / 25 | 2 / 51 | 4 / 104 | 56 / 212 | 310 / 461 |
| GA diffusion, tuned (generations) | 0 / 9 | 0 / 18 | 1 / 35 | 1 / 71 | 28 / 148 | 242 / 365 | 819 / 947 |

Read at the end of the round in which the method reached k evaluations, so a population may be that of a few more. A loss that ties the lowest one is no improvement. Over the runs that finished and reached k evaluations, [k] their number when it is smaller.

### E3 e3v2_n10_known: failures (variant, cause, count)

| variant | cause | count |
|---|---|---|
| none |  | 0 |

### E3, pooled + W λ=1, hidden targets: the exact minimum is reached within the budget (share)

| method | n=5 | n=8 | n=10 |
|---|---|---|---|
| MH uniform | 0.990 | 0.680 | 0.490 |
| MH locally balanced | 0.880 | 0.170 | 0.060 |
| MH lab 3 informed, reversal 1 | 1.000 | 0.830 | 0.470 |
| population MH | 1.000 | 0.640 | 0.430 |
| MH T=0.3 | 0.880 | 0.260 | 0.120 |
| MH T=0.1 | 0.540 | 0.060 | 0.040 |
| GA crossover | 0.220 | 0.000 | 0.000 |
| GA crossover, repair | 0.630 | 0.380 | 0.340 |
| GA diffusion | 0.660 | 0.030 | 0.000 |
| GA diffusion, repair | 0.820 | 0.260 | 0.010 |
| greedy, restarts | 0.750 | 0.410 | 0.320 |
| GA crossover, copies kept | 0.120 | 0.020 | 0.000 |
| GA diffusion, no elitism | 0.420 | 0.000 | 0.000 |
| GA crossover, tuned | 0.630 | 0.380 | 0.340 |
| GA diffusion, tuned | 0.940 | 0.460 | 0.180 |

Budgets: n=5: B=1024, 100 datasets, n=8: B=4096, 100 datasets, n=10: B=8192, 100 datasets.
The exact minimum is the least loss of the criterion with its price over every DAG, from its table of local scores.
A share of successes counts a failed run as no success, over the datasets that have an exact reference; [k failed] counts such runs. Other cells are over the runs that finished, [k] their number when it is smaller.

### E3, pooled + W λ=1, hidden targets: evaluations to the first hit of the exact minimum, median [fewer evaluations: the method : MH uniform (ranks), Wilcoxon p against MH uniform]

| method | n=5 | n=8 | n=10 |
|---|---|---|---|
| MH uniform | 203 | 2711 | >8192 |
| MH locally balanced | 495.5 [9:90 (ranks 283:4667), p=<1e-4 (normal)] | >4096 [4:65 (ranks 95:2320), p=<1e-4 (normal)] | >8192 [1:48 (ranks 14:1211), p=<1e-4 (exact)] |
| MH lab 3 informed, reversal 1 | 170 [64:34 (ranks 3450.5:1400.5), p=0.00028 (normal)] | 2256.5 [53:38 (ranks 2618:1568), p=0.038 (normal)] | >8192 [31:33 (ranks 1165:915), p=0.4 (normal)] |
| population MH | 322 [26:74 (ranks 1124:3926), p=<1e-4 (normal)] | 3217.5 [33:47 (ranks 1201:2039), p=0.044 (normal)] | >8192 [25:37 (ranks 830:1123), p=0.3 (normal)] |
| MH T=0.3 | 195.5 [49:45 (ranks 1922:2543), p=0.24 (normal)] | >4096 [8:64 (ranks 286:2342), p=<1e-4 (normal)] | >8192 [6:43 (ranks 88:1137), p=<1e-4 (exact)] |
| MH T=0.1 | 244 [39:56 (ranks 1025.5:3534.5), p=<1e-4 (normal)] | >4096 [5:65 (ranks 248:2237), p=<1e-4 (normal)] | >8192 [2:47 (ranks 33:1192), p=<1e-4 (exact)] |
| GA crossover | >1024 [6:93 (ranks 45:4905), p=<1e-4 (normal)] | >4096 [0:68 (ranks 0:2346), p=<1e-4 (normal)] | >8192 [0:49 (ranks 0:1225), p=<1e-4 (exact)] |
| GA crossover, repair | 855.5 [3:96 (ranks 9:4941), p=<1e-4 (normal)] | >4096 [21:53 (ranks 517.5:2257.5), p=<1e-4 (normal)] | >8192 [22:39 (ranks 602:1289), p=0.014 (normal)] |
| GA diffusion | 628.5 [14:84 (ranks 251:4600), p=<1e-4 (normal)] | >4096 [2:67 (ranks 46:2369), p=<1e-4 (normal)] | >8192 [0:49 (ranks 0:1225), p=<1e-4 (exact)] |
| GA diffusion, repair | 418 [15:84 (ranks 465:4485), p=<1e-4 (normal)] | >4096 [7:64 (ranks 151.5:2404.5), p=<1e-4 (normal)] | >8192 [1:48 (ranks 20:1205), p=<1e-4 (exact)] |
| greedy, restarts | 213 [47:52 (ranks 1641.5:3308.5), p=0.0036 (normal)] | >4096 [35:42 (ranks 1305:1698), p=0.32 (normal)] | >8192 [30:33 (ranks 1181:835), p=0.24 (normal)] |
| GA crossover, copies kept | >1024 [3:96 (ranks 26:4924), p=<1e-4 (normal)] | >4096 [2:66 (ranks 51:2295), p=<1e-4 (normal)] | >8192 [0:49 (ranks 0:1225), p=<1e-4 (exact)] |
| GA diffusion, no elitism | >1024 [4:95 (ranks 21:4929), p=<1e-4 (normal)] | >4096 [0:68 (ranks 0:2346), p=<1e-4 (normal)] | >8192 [0:49 (ranks 0:1225), p=<1e-4 (exact)] |
| GA crossover, tuned | 855.5 [3:96 (ranks 9:4941), p=<1e-4 (normal)] | >4096 [21:53 (ranks 517.5:2257.5), p=<1e-4 (normal)] | >8192 [22:39 (ranks 602:1289), p=0.014 (normal)] |
| GA diffusion, tuned | 483.5 [12:87 (ranks 346:4604), p=<1e-4 (normal)] | >4096 [20:61 (ranks 635:2686), p=<1e-4 (normal)] | >8192 [8:46 (ranks 144:1341), p=<1e-4 (normal)] |

Budgets: n=5: B=1024, 100 datasets, n=8: B=4096, 100 datasets, n=10: B=8192, 100 datasets.
A dataset where the exact minimum was not reached counts as B + 1 evaluations. The median is over the runs that finished, [k] their number when it is smaller; the test pairs the datasets where both the method and MH uniform ran, "k pairs" their number when it is smaller than the runs behind the median. Fewer evaluations: the pairs in which the method needed fewer : MH uniform did. Pairs where both count B + 1 are equal and drop out of the counts and of the test, as do other equal pairs.
Wilcoxon signed-rank: equal pairs are dropped first; p from the exact distribution of the statistic (exact) when no two absolute differences are equal and at most 50 pairs differ, otherwise from its normal approximation with the correction for ties (normal).
Ranks x:y beside the counts a:b of the pairs in which each side is ahead: the sums of the ranks of the absolute differences over those pairs, in the same order, equal pairs left out and equal differences given their mean rank. The signed-rank test reads the ranks, not the counts: a side can be ahead in more pairs and behind by the sums of ranks, and the test then leans to the side of the larger sum.

### E3, pooled + W λ=1, hidden targets: local computations up to the first hit, median over the datasets with a hit [their number]

| method | n=5 | n=8 | n=10 |
|---|---|---|---|
| MH uniform | 133 [99] | 725 [68] | 1474 [49] |
| MH locally balanced | 137 [88] | 648 [17] | 1452 [6] |
| MH lab 3 informed, reversal 1 | 130 [100] | 738 [83] | 1406 [47] |
| population MH | 147 [100] | 982 [64] | 2046 [43] |
| MH T=0.3 | 125 [88] | 676 [26] | 1133 [12] |
| MH T=0.1 | 119 [54] | 519 [6] | 974 [4] |
| GA crossover | 139 [22] | n/a | n/a |
| GA crossover, repair | 149 [63] | 905 [38] | 2021 [34] |
| GA diffusion | 130 [66] | 812 [3] | n/a |
| GA diffusion, repair | 146 [82] | 1140 [26] | 3454 [1] |
| greedy, restarts | 87 [75] | 230 [41] | 379 [32] |
| GA crossover, copies kept | 129 [12] | 637 [2] | n/a |
| GA diffusion, no elitism | 129 [42] | n/a | n/a |
| GA crossover, tuned | 149 [63] | 905 [38] | 2021 [34] |
| GA diffusion, tuned | 152 [94] | 1011 [46] | 2661 [18] |

Budgets: n=5: B=1024, 100 datasets, n=8: B=4096, 100 datasets, n=10: B=8192, 100 datasets.
Local computations are fits and instability evaluations (DagScorer.computation_count) of the method's own scorer.

### E3, pooled + W λ=1, hidden targets: the final choice (the lowest loss among the graphs the run evaluated, at most B) is the truth: a tie among k graphs scored as a uniform pick, strictly, and against MH uniform

| method | n=5: a tie as a uniform pick | n=5: strictly | n=5: against MH uniform | n=8: a tie as a uniform pick | n=8: strictly | n=8: against MH uniform | n=10: a tie as a uniform pick | n=10: strictly | n=10: against MH uniform |
|---|---|---|---|---|---|---|---|---|---|
| MH uniform | 0.470 | 0.470 | — | 0.580 | 0.580 | — | 0.400 | 0.400 | — |
| MH locally balanced | 0.480 | 0.480 | 3:2 p=1 | 0.120 | 0.120 | 1:47 p=<1e-4 | 0.050 | 0.050 | 1:36 p=<1e-4 |
| MH lab 3 informed, reversal 1 | 0.480 | 0.480 | 1:0 p=1 | 0.560 | 0.560 | 8:10 p=0.81 | 0.360 | 0.360 | 12:16 p=0.57 |
| population MH | 0.480 | 0.480 | 1:0 p=1 | 0.520 | 0.520 | 7:13 p=0.26 | 0.360 | 0.360 | 11:15 p=0.56 |
| MH T=0.3 | 0.430 | 0.430 | 2:6 p=0.29 | 0.180 | 0.180 | 0:40 p=<1e-4 | 0.090 | 0.090 | 0:31 p=<1e-4 |
| MH T=0.1 | 0.400 | 0.400 | 13:20 p=0.3 | 0.050 | 0.050 | 1:54 p=<1e-4 | 0.030 | 0.030 | 0:37 p=<1e-4 |
| GA crossover | 0.180 | 0.180 | 2:31 p=<1e-4 | 0.000 | 0.000 | 0:58 p=<1e-4 | 0.000 | 0.000 | 0:40 p=<1e-4 |
| GA crossover, repair | 0.390 | 0.390 | 4:12 p=0.077 | 0.300 | 0.300 | 4:32 p=<1e-4 | 0.290 | 0.290 | 11:22 p=0.08 |
| GA diffusion | 0.340 | 0.340 | 2:15 p=0.0023 | 0.040 | 0.040 | 2:56 p=<1e-4 | 0.000 | 0.000 | 0:40 p=<1e-4 |
| GA diffusion, repair | 0.480 | 0.480 | 6:5 p=1 | 0.180 | 0.180 | 1:41 p=<1e-4 | 0.010 | 0.010 | 0:39 p=<1e-4 |
| greedy, restarts | 0.430 | 0.430 | 3:7 p=0.34 | 0.350 | 0.350 | 9:32 p=0.00043 | 0.280 | 0.280 | 13:25 p=0.073 |
| GA crossover, copies kept | 0.060 | 0.060 | 1:42 p=<1e-4 | 0.030 | 0.030 | 1:56 p=<1e-4 | 0.000 | 0.000 | 0:40 p=<1e-4 |
| GA diffusion, no elitism | 0.320 | 0.320 | 4:19 p=0.0026 | 0.000 | 0.000 | 0:58 p=<1e-4 | 0.000 | 0.000 | 0:40 p=<1e-4 |
| GA crossover, tuned | 0.390 | 0.390 | 4:12 p=0.077 | 0.300 | 0.300 | 4:32 p=<1e-4 | 0.290 | 0.290 | 11:22 p=0.08 |
| GA diffusion, tuned | 0.460 | 0.460 | 0:1 p=1 | 0.320 | 0.320 | 7:33 p=<1e-4 | 0.180 | 0.180 | 7:29 p=0.00031 |

Budgets: n=5: B=1024, 100 datasets, n=8: B=4096, 100 datasets, n=10: B=8192, 100 datasets.
The final choice is the graph of the lowest loss among the distinct graphs the run evaluated, at most B. When k of them tie that loss, the loss cannot choose between them, and the choice is scored as a uniform pick among the k: it is the truth with chance 1/k when the truth is one of them, else 0, and its Hamming distance to the truth is the mean over the k. Ties: the share of the runs with k > 1.
Strictly: the k tied graphs are one graph and it is the truth, the strict share of successes beside the share with a tie as a uniform pick.
Against MH uniform: where both successes are 0 or 1 on every dataset with an exact reference, McNemar, a:b = datasets where only the method's choice is the truth : only that of MH uniform is, a failed run a miss, [a / b failed] the failed runs of each side; otherwise a success is fractional on some dataset, and the cell is the mean success of the method vs MH uniform, the pairs in which the method's success is higher : that of MH uniform (ranks) and the signed-rank test on the datasets where both finished, [k] their number when it is smaller. p-values are two-sided and not corrected for the number of comparisons.
Wilcoxon signed-rank: equal pairs are dropped first; p from the exact distribution of the statistic (exact) when no two absolute differences are equal and at most 50 pairs differ, otherwise from its normal approximation with the correction for ties (normal).
Ranks x:y beside the counts a:b of the pairs in which each side is ahead: the sums of the ranks of the absolute differences over those pairs, in the same order, equal pairs left out and equal differences given their mean rank. The signed-rank test reads the ranks, not the counts: a side can be ahead in more pairs and behind by the sums of ranks, and the test then leans to the side of the larger sum.
A share of successes counts a failed run as no success, over the datasets that have an exact reference; [k failed] counts such runs. Other cells are over the runs that finished, [k] their number when it is smaller.

### E3, pooled + W λ=1, hidden targets: structural Hamming distance of the final choice to the truth, mean, a tie among k graphs scored as a uniform pick

| method | n=5 | n=8 | n=10 |
|---|---|---|---|
| MH uniform | 1.73 | 1.96 | 3.92 |
| MH locally balanced | 1.83 | 6.04 | 11.53 |
| MH lab 3 informed, reversal 1 | 1.69 | 1.60 | 3.87 |
| population MH | 1.69 | 2.16 | 4.45 |
| MH T=0.3 | 1.85 | 4.68 | 8.15 |
| MH T=0.1 | 1.81 | 6.51 | 10.47 |
| GA crossover | 3.29 | 11.46 | 18.30 |
| GA crossover, repair | 2.35 | 6.09 | 8.11 |
| GA diffusion | 2.55 | 9.11 | 16.40 |
| GA diffusion, repair | 1.73 | 6.02 | 11.99 |
| greedy, restarts | 1.93 | 3.14 | 5.07 |
| GA crossover, copies kept | 4.40 | 11.78 | 17.81 |
| GA diffusion, no elitism | 2.55 | 14.08 | 26.63 |
| GA crossover, tuned | 2.35 | 6.09 | 8.11 |
| GA diffusion, tuned | 1.81 | 4.33 | 8.26 |

Budgets: n=5: B=1024, 100 datasets, n=8: B=4096, 100 datasets, n=10: B=8192, 100 datasets.
The final choice is the graph of the lowest loss among the distinct graphs the run evaluated, at most B. When k of them tie that loss, the loss cannot choose between them, and the choice is scored as a uniform pick among the k: it is the truth with chance 1/k when the truth is one of them, else 0, and its Hamming distance to the truth is the mean over the k. Ties: the share of the runs with k > 1.
A share of successes counts a failed run as no success, over the datasets that have an exact reference; [k failed] counts such runs. Other cells are over the runs that finished, [k] their number when it is smaller.

### E3, pooled + W λ=1, hidden targets: the final choice is a tie: share of the runs in which k > 1 distinct evaluated graphs share the lowest loss

| method | n=5 | n=8 | n=10 |
|---|---|---|---|
| MH uniform | 0.000 | 0.000 | 0.000 |
| MH locally balanced | 0.000 | 0.000 | 0.000 |
| MH lab 3 informed, reversal 1 | 0.000 | 0.000 | 0.000 |
| population MH | 0.000 | 0.000 | 0.000 |
| MH T=0.3 | 0.000 | 0.000 | 0.000 |
| MH T=0.1 | 0.000 | 0.000 | 0.000 |
| GA crossover | 0.000 | 0.000 | 0.000 |
| GA crossover, repair | 0.000 | 0.000 | 0.000 |
| GA diffusion | 0.000 | 0.000 | 0.000 |
| GA diffusion, repair | 0.000 | 0.000 | 0.000 |
| greedy, restarts | 0.000 | 0.000 | 0.000 |
| GA crossover, copies kept | 0.000 | 0.000 | 0.000 |
| GA diffusion, no elitism | 0.000 | 0.000 | 0.000 |
| GA crossover, tuned | 0.000 | 0.000 | 0.000 |
| GA diffusion, tuned | 0.000 | 0.000 | 0.000 |

Budgets: n=5: B=1024, 100 datasets, n=8: B=4096, 100 datasets, n=10: B=8192, 100 datasets.
The final choice is the graph of the lowest loss among the distinct graphs the run evaluated, at most B. When k of them tie that loss, the loss cannot choose between them, and the choice is scored as a uniform pick among the k: it is the truth with chance 1/k when the truth is one of them, else 0, and its Hamming distance to the truth is the mean over the k. Ties: the share of the runs with k > 1.
A share of successes counts a failed run as no success, over the datasets that have an exact reference; [k failed] counts such runs. Other cells are over the runs that finished, [k] their number when it is smaller.

### E3, pooled + W λ=1, hidden targets: calibration of the sampled edge frequencies against the true edges, Brier / expected calibration error

| method | n=5 | n=8 | n=10 |
|---|---|---|---|
| MH uniform | 0.1152 / 0.0343 | 0.0925 / 0.0447 | 0.0840 / 0.0591 |
| MH locally balanced | 0.1499 / 0.0433 | 0.1445 / 0.0702 | 0.1352 / 0.0961 |
| MH lab 3 informed, reversal 1 | 0.1170 / 0.0405 | 0.0773 / 0.0476 | 0.0815 / 0.0566 |
| population MH | 0.1099 / 0.0581 | 0.1043 / 0.0749 | 0.0977 / 0.0782 |
| MH T=0.3 | 0.1042 / 0.0474 | 0.1198 / 0.0761 | 0.1124 / 0.0918 |
| MH T=0.1 | 0.1258 / 0.0730 | 0.1386 / 0.0986 | 0.1244 / 0.1056 |
| GA crossover | — | — | — |
| GA crossover, repair | — | — | — |
| GA diffusion | — | — | — |
| GA diffusion, repair | — | — | — |
| greedy, restarts | — | — | — |
| GA crossover, copies kept | — | — | — |
| GA diffusion, no elitism | — | — | — |
| GA crossover, tuned | — | — | — |
| GA diffusion, tuned | — | — | — |

Budgets: n=5: B=1024, 100 datasets, n=8: B=4096, 100 datasets, n=10: B=8192, 100 datasets.
A share of successes counts a failed run as no success, over the datasets that have an exact reference; [k failed] counts such runs. Other cells are over the runs that finished, [k] their number when it is smaller.

### E3, pooled + W λ=1, hidden targets: calibration of the edge frequencies of the final population (chains, members or local minima), Brier / expected calibration error

| method | n=5 | n=8 | n=10 |
|---|---|---|---|
| MH uniform | 0.1358 / 0.0620 | 0.0938 / 0.0550 | 0.0821 / 0.0614 |
| MH locally balanced | 0.1644 / 0.0424 | 0.1431 / 0.0769 | 0.1334 / 0.0993 |
| MH lab 3 informed, reversal 1 | 0.1402 / 0.0863 | 0.0786 / 0.0498 | 0.0798 / 0.0637 |
| population MH | 0.1170 / 0.0452 | 0.0974 / 0.0679 | 0.0926 / 0.0752 |
| MH T=0.3 | 0.1088 / 0.0384 | 0.1202 / 0.0810 | 0.1132 / 0.0950 |
| MH T=0.1 | 0.1273 / 0.0581 | 0.1399 / 0.1021 | 0.1256 / 0.1080 |
| GA crossover | 0.2675 / 0.1781 | 0.2917 / 0.2851 | 0.2759 / 0.2731 |
| GA crossover, repair | 0.1867 / 0.0685 | 0.1557 / 0.1303 | 0.1242 / 0.1132 |
| GA diffusion | 0.1914 / 0.1213 | 0.2330 / 0.2278 | 0.2468 / 0.2483 |
| GA diffusion, repair | 0.1440 / 0.0882 | 0.1586 / 0.1422 | 0.1800 / 0.1771 |
| greedy, restarts | 0.1251 / 0.0889 | 0.1067 / 0.0785 | 0.0991 / 0.0830 |
| GA crossover, copies kept | 0.3650 / 0.3650 | 0.3077 / 0.3077 | 0.2722 / 0.2722 |
| GA diffusion, no elitism | 0.3317 / 0.3174 | 0.3376 / 0.3397 | 0.3472 / 0.3525 |
| GA crossover, tuned | 0.1867 / 0.0685 | 0.1557 / 0.1303 | 0.1242 / 0.1132 |
| GA diffusion, tuned | 0.1352 / 0.0222 | 0.1069 / 0.0796 | 0.1258 / 0.1123 |

Budgets: n=5: B=1024, 100 datasets, n=8: B=4096, 100 datasets, n=10: B=8192, 100 datasets.
A share of successes counts a failed run as no success, over the datasets that have an exact reference; [k failed] counts such runs. Other cells are over the runs that finished, [k] their number when it is smaller.

### E3, pooled + W λ=1, hidden targets, n=5: the best loss after k evaluations reaches the exact minimum (share)

| method | 16 | 32 | 64 | 128 | 256 | 512 | 1024 |
|---|---|---|---|---|---|---|---|
| MH uniform | 0.000 | 0.020 | 0.040 | 0.180 | 0.640 | 0.930 | 0.990 |
| MH locally balanced | 0.000 | 0.000 | 0.000 | 0.010 | 0.110 | 0.530 | 0.880 |
| MH lab 3 informed, reversal 1 | 0.000 | 0.030 | 0.050 | 0.310 | 0.780 | 0.980 | 1.000 |
| population MH | 0.000 | 0.000 | 0.000 | 0.020 | 0.310 | 0.840 | 1.000 |
| MH T=0.3 | 0.000 | 0.020 | 0.040 | 0.220 | 0.620 | 0.870 | 0.880 |
| MH T=0.1 | 0.000 | 0.020 | 0.040 | 0.210 | 0.510 | 0.540 | 0.540 |
| GA crossover | 0.000 | 0.000 | 0.000 | 0.050 | 0.060 | 0.140 | 0.220 |
| GA crossover, repair | 0.000 | 0.000 | 0.000 | 0.000 | 0.050 | 0.210 | 0.630 |
| GA diffusion | 0.000 | 0.000 | 0.000 | 0.030 | 0.210 | 0.390 | 0.660 |
| GA diffusion, repair | 0.000 | 0.000 | 0.000 | 0.040 | 0.190 | 0.650 | 0.820 |
| greedy, restarts | 0.000 | 0.000 | 0.020 | 0.290 | 0.570 | 0.670 | 0.750 |
| GA crossover, copies kept | 0.000 | 0.000 | 0.000 | 0.020 | 0.110 | 0.120 | 0.120 |
| GA diffusion, no elitism | 0.000 | 0.000 | 0.000 | 0.020 | 0.080 | 0.220 | 0.420 |
| GA crossover, tuned | 0.000 | 0.000 | 0.000 | 0.000 | 0.050 | 0.210 | 0.630 |
| GA diffusion, tuned | 0.000 | 0.000 | 0.020 | 0.030 | 0.140 | 0.530 | 0.940 |

The truth is an exact minimiser on 0.480 of the datasets and the unique one on 0.480.
A share of successes counts a failed run as no success, over the datasets that have an exact reference; [k failed] counts such runs. Other cells are over the runs that finished, [k] their number when it is smaller.
Runs that the cap on proposals stopped before B evaluations keep at every later checkpoint the best loss and the mass they had when they stopped: MH uniform 92 of 100; MH locally balanced 6 of 100; MH lab 3 informed, reversal 1 97 of 100; population MH 76 of 100; MH T=0.3 100 of 100; MH T=0.1 100 of 100; GA crossover 54 of 100; GA diffusion 31 of 100; GA crossover, copies kept 100 of 100.

### E3, pooled + W λ=1, hidden targets, n=5: mass of π on the graphs evaluated after k evaluations, median [quartiles]

| method | 16 | 32 | 64 | 128 | 256 | 512 | 1024 |
|---|---|---|---|---|---|---|---|
| MH uniform | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.001] | 0.016 [0.001, 0.307] | 0.675 [0.159, 0.969] | 0.994 [0.948, 0.999] | 0.999 [0.996, 1.000] |
| MH locally balanced | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.003 [0.000, 0.084] | 0.536 [0.088, 0.964] | 0.996 [0.943, 0.999] |
| MH lab 3 informed, reversal 1 | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.007] | 0.143 [0.015, 0.546] | 0.921 [0.516, 0.983] | 0.998 [0.989, 0.999] | 0.999 [0.998, 1.000] |
| population MH | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.004] | 0.131 [0.010, 0.424] | 0.953 [0.812, 0.994] | 0.999 [0.996, 1.000] |
| MH T=0.3 | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.001] | 0.030 [0.002, 0.263] | 0.767 [0.089, 0.961] | 0.972 [0.786, 0.993] | 0.973 [0.793, 0.994] |
| MH T=0.1 | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.001] | 0.031 [0.002, 0.285] | 0.549 [0.048, 0.910] | 0.647 [0.056, 0.933] | 0.647 [0.056, 0.933] |
| GA crossover | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.002 [0.000, 0.023] | 0.024 [0.003, 0.168] | 0.054 [0.004, 0.352] |
| GA crossover, repair | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.001 [0.000, 0.013] | 0.065 [0.001, 0.349] | 0.808 [0.227, 0.988] |
| GA diffusion | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.001] | 0.001 [0.000, 0.016] | 0.023 [0.002, 0.249] | 0.276 [0.026, 0.711] | 0.805 [0.230, 0.973] |
| GA diffusion, repair | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.006] | 0.046 [0.004, 0.397] | 0.725 [0.319, 0.942] | 0.956 [0.709, 0.989] |
| greedy, restarts | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.048 [0.000, 0.446] | 0.594 [0.072, 0.851] | 0.804 [0.309, 0.916] | 0.913 [0.618, 0.987] |
| GA crossover, copies kept | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.002 [0.000, 0.037] | 0.004 [0.000, 0.050] | 0.004 [0.000, 0.050] |
| GA diffusion, no elitism | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.008] | 0.004 [0.000, 0.060] | 0.070 [0.004, 0.307] | 0.322 [0.098, 0.719] |
| GA crossover, tuned | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.001 [0.000, 0.013] | 0.065 [0.001, 0.349] | 0.808 [0.227, 0.988] |
| GA diffusion, tuned | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.002] | 0.012 [0.001, 0.114] | 0.574 [0.104, 0.880] | 0.992 [0.916, 0.999] |

π(G) ∝ exp(-J(G)) over the DAGs, J the loss of the criterion with its price. The mass of π on the distinct graphs a method evaluated is the accuracy of its weights estimate (each graph weighted by exp(-J)): the total variation of that estimate to π is 1 minus the mass.
Runs that the cap on proposals stopped before B evaluations keep at every later checkpoint the best loss and the mass they had when they stopped: MH uniform 92 of 100; MH locally balanced 6 of 100; MH lab 3 informed, reversal 1 97 of 100; population MH 76 of 100; MH T=0.3 100 of 100; MH T=0.1 100 of 100; GA crossover 54 of 100; GA diffusion 31 of 100; GA crossover, copies kept 100 of 100.

### E3, pooled + W λ=1, hidden targets, n=5: cost of the whole run

| method | evaluated graphs, smallest | evaluated graphs, mean | stopped by the cap | proposals, mean | local computations, mean | of them fits | seconds, mean | cyclic children |
|---|---|---|---|---|---|---|---|---|
| MH uniform | 340 | 703 | 0.92 | 49851 | 149 | 77 | 0.94 | — |
| MH locally balanced | 548 | 1014 | 0.06 | 7419 | 150 | 78 | 0.34 | — |
| MH lab 3 informed, reversal 1 | 345 | 626 | 0.97 | 50666 | 148 | 76 | 0.96 | — |
| population MH | 452 | 856 | 0.76 | 45119 | 153 | 79 | 1.68 | — |
| MH T=0.3 | 195 | 360 | 1.00 | 51200 | 137 | 71 | 0.92 | — |
| MH T=0.1 | 161 | 244 | 1.00 | 51200 | 131 | 68 | 0.90 | — |
| GA crossover | 447 | 903 | 0.54 | 35730 | 141 | 73 | 0.61 | 0.555 |
| GA crossover, repair | 1024 | 1024 | 0.00 | 2098 | 152 | 79 | 0.13 | 0.573 |
| GA diffusion | 758 | 990 | 0.31 | 35979 | 143 | 74 | 0.54 | 0.518 |
| GA diffusion, repair | 1024 | 1024 | 0.00 | 3670 | 152 | 79 | 0.16 | 0.514 |
| greedy, restarts | 1024 | 1024 | 0.00 | 1384 | 153 | 79 | 0.07 | — |
| GA crossover, copies kept | 147 | 294 | 1.00 | 51200 | 134 | 70 | 0.78 | 0.447 |
| GA diffusion, no elitism | 1024 | 1024 | 0.00 | 13557 | 148 | 76 | 0.24 | 0.543 |
| GA crossover, tuned | 1024 | 1024 | 0.00 | 2098 | 152 | 79 | 0.13 | 0.573 |
| GA diffusion, tuned | 1024 | 1024 | 0.00 | 11165 | 154 | 79 | 0.29 | 0.173 |

The budget is B=1024 evaluated graphs; a run also stops after 50 B proposals, a cap checked between rounds. Greedy search is charged every move it scanned. Local computations are fits and instability evaluations. Cyclic children: their share among the children of the completed generations of a genetic algorithm, dropped or, with repair, repaired. Every column is over the runs that finished, [k] their number when it is smaller.
The seconds of the methods that read the effect tests of the dataset (GA diffusion; GA diffusion, repair; GA diffusion, no elitism; GA diffusion, tuned) leave the tests out: they are computed once per dataset before the methods run, 2.2e-05 s on average over 100 datasets.

### E3, pooled + W λ=1, hidden targets, n=5: diversity of the population after k evaluations, distinct graphs / mean edges in which two members differ

| method | 16 | 32 | 64 | 128 | 256 | 512 | 1024 |
|---|---|---|---|---|---|---|---|
| MH uniform | 4.0 / 9.15 | 4.0 / 9.15 | 4.0 / 8.96 | 3.9 / 8.48 | 3.7 / 7.33 | 3.6 / 6.38 [84] | 3.9 / 7.67 [8] |
| MH locally balanced | 4.0 / 7.23 | 4.0 / 7.23 | 4.0 / 7.23 | 4.0 / 7.24 | 4.0 / 8.26 | 3.9 / 7.99 | 3.7 / 7.08 [94] |
| MH lab 3 informed, reversal 1 | 4.0 / 9.00 | 4.0 / 9.00 | 4.0 / 8.91 | 3.9 / 8.36 | 3.7 / 6.82 | 3.5 / 6.30 [73] | 4.0 / 10.06 [3] |
| population MH | 8.0 / 7.54 | 8.0 / 8.01 | 8.0 / 8.71 | 8.0 / 9.15 | 7.8 / 8.92 | 6.9 / 7.30 [99] | 6.3 / 6.75 [24] |
| MH T=0.3 | 4.0 / 9.20 | 4.0 / 9.20 | 3.9 / 8.83 | 3.9 / 8.45 | 3.6 / 6.94 [90] | 3.8 / 8.33 [5] | — |
| MH T=0.1 | 4.0 / 9.23 | 4.0 / 9.23 | 4.0 / 8.87 | 3.9 / 8.34 | 3.5 / 7.08 [37] | — | — |
| GA crossover | 20.0 / 7.67 | 20.0 / 7.70 | 20.0 / 7.44 | 20.0 / 6.29 | 20.0 / 5.24 | 20.0 / 4.62 [99] | 20.0 / 5.31 [46] |
| GA crossover, repair | 20.0 / 7.76 | 20.0 / 7.76 | 20.0 / 7.47 | 20.0 / 6.85 | 20.0 / 5.79 | 20.0 / 5.47 | 20.0 / 5.59 |
| GA diffusion | 5.0 / 6.01 | 5.0 / 4.73 | 5.0 / 3.52 | 5.0 / 3.16 | 5.0 / 3.32 | 5.0 / 3.71 | 5.0 / 4.00 [69] |
| GA diffusion, repair | 5.0 / 6.64 | 5.0 / 5.91 | 5.0 / 4.88 | 5.0 / 4.09 | 5.0 / 4.11 | 5.0 / 3.78 | 5.0 / 3.89 |
| greedy, restarts | 1.0 / 0.00 | 1.0 / 0.00 | 1.0 / 0.00 | 1.2 / 1.77 | 2.4 / 6.10 | 4.3 / 7.08 | 6.5 / 6.92 |
| GA crossover, copies kept | 19.5 / 7.68 | 19.4 / 7.69 | 18.2 / 7.23 | 15.6 / 5.49 | 7.5 / 3.39 [68] | 4.0 / 4.82 [1] | — |
| GA diffusion, no elitism | 4.4 / 5.88 | 4.2 / 4.04 | 3.6 / 2.57 | 3.2 / 1.69 | 3.3 / 1.88 | 3.4 / 1.90 | 3.4 / 1.92 |
| GA crossover, tuned | 20.0 / 7.76 | 20.0 / 7.76 | 20.0 / 7.47 | 20.0 / 6.85 | 20.0 / 5.79 | 20.0 / 5.47 | 20.0 / 5.59 |
| GA diffusion, tuned | 20.0 / 7.77 | 20.0 / 7.93 | 20.0 / 7.56 | 20.0 / 6.84 | 20.0 / 6.49 | 20.0 / 5.98 | 20.0 / 5.76 |

The population is the current state of each chain, the members of population MH and of a genetic algorithm, and the local minima of the climbs of greedy search that finished. A reversed edge counts twice. Read at the end of the round in which the method reached k evaluations, so a population may be that of a few more.
Over the runs that finished and reached k evaluations, [k] their number when it is smaller.
greedy, restarts: no climb finished on 0 of 100 datasets; there its population is the lowest graph it evaluated.

### E3, pooled + W λ=1, hidden targets, n=5: units of time since the lowest loss in the population last fell / units elapsed, medians

| method (unit) | 16 | 32 | 64 | 128 | 256 | 512 | 1024 |
|---|---|---|---|---|---|---|---|
| MH uniform (steps of each chain) | 2 / 16 | 2 / 16 | 6 / 32 | 12 / 48 | 74 / 144 | 1798 / 1968 [84] | 10329 / 10392 [8] |
| MH locally balanced (steps of each chain) | 0 / 1 | 0 / 1 | 0 / 1 | 0 / 1 | 0 / 4 | 6 / 16 | 178 / 249 [94] |
| MH lab 3 informed, reversal 1 (steps of each chain) | 4 / 16 | 4 / 16 | 6 / 32 | 17 / 48 | 105 / 176 | 2804 / 2976 [73] | 9695 / 9760 [3] |
| population MH (steps of the population) | 8 / 16 | 13 / 32 | 18 / 80 | 40 / 160 | 113 / 400 | 829 / 1344 [99] | 26408 / 28648 [24] |
| MH T=0.3 (steps of each chain) | 2 / 16 | 2 / 16 | 5 / 32 | 14 / 48 | 212 / 288 [90] | 2966 / 3840 [5] | — |
| MH T=0.1 (steps of each chain) | 2 / 16 | 2 / 16 | 5 / 32 | 15 / 48 | 2561 / 4160 [37] | — | — |
| GA crossover (generations) | 1 / 1 | 1 / 2 | 2 / 5 | 3 / 13 | 12 / 34 | 68 / 123 [99] | 520 / 779 [46] |
| GA crossover, repair (generations) | 1 / 1 | 1 / 1 | 1 / 3 | 1 / 6 | 4 / 15 | 12 / 34 | 37 / 94 |
| GA diffusion (generations) | 0 / 2 | 1 / 5 | 4 / 14 | 16 / 43 | 48 / 134 | 220 / 410 | 915 / 1430 [69] |
| GA diffusion, repair (generations) | 0 / 1 | 0 / 2 | 0 / 5 | 2 / 10 | 5 / 23 | 27 / 57 | 146 / 180 |
| greedy, restarts (climbs) | 0 / 1 | 0 / 1 | 0 / 1 | 0 / 1 | 1 / 3 | 4 / 6 | 10 / 13 |
| GA crossover, copies kept (generations) | 1 / 1 | 1 / 2 | 2 / 5 | 3 / 14 | 16 / 40 [68] | 113 / 134 [1] | — |
| GA diffusion, no elitism (generations) | 0 / 2 | 0 / 5 | 5 / 14 | 18 / 42 | 60 / 113 | 124 / 278 | 372 / 659 |
| GA crossover, tuned (generations) | 1 / 1 | 1 / 1 | 1 / 3 | 1 / 6 | 4 / 15 | 12 / 34 | 37 / 94 |
| GA diffusion, tuned (generations) | 1 / 1 | 2 / 3 | 3 / 9 | 4 / 23 | 12 / 55 | 46 / 140 | 400 / 524 |

Read at the end of the round in which the method reached k evaluations, so a population may be that of a few more. A loss that ties the lowest one is no improvement. Over the runs that finished and reached k evaluations, [k] their number when it is smaller.

### E3 e3v2_n5_hidden: failures (variant, cause, count)

| variant | cause | count |
|---|---|---|
| none |  | 0 |

### E3, pooled + W λ=1, hidden targets, n=8: the best loss after k evaluations reaches the exact minimum (share)

| method | 64 | 128 | 256 | 512 | 1024 | 2048 | 4096 |
|---|---|---|---|---|---|---|---|
| MH uniform | 0.000 | 0.000 | 0.000 | 0.020 | 0.130 | 0.400 | 0.680 |
| MH locally balanced | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.040 | 0.170 |
| MH lab 3 informed, reversal 1 | 0.000 | 0.000 | 0.000 | 0.010 | 0.140 | 0.450 | 0.830 |
| population MH | 0.000 | 0.000 | 0.000 | 0.000 | 0.060 | 0.280 | 0.640 |
| MH T=0.3 | 0.000 | 0.000 | 0.000 | 0.010 | 0.070 | 0.160 | 0.260 |
| MH T=0.1 | 0.000 | 0.000 | 0.000 | 0.010 | 0.060 | 0.060 | 0.060 |
| GA crossover | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| GA crossover, repair | 0.000 | 0.000 | 0.000 | 0.000 | 0.060 | 0.170 | 0.380 |
| GA diffusion | 0.000 | 0.000 | 0.000 | 0.000 | 0.010 | 0.010 | 0.030 |
| GA diffusion, repair | 0.000 | 0.000 | 0.000 | 0.000 | 0.010 | 0.070 | 0.260 |
| greedy, restarts | 0.000 | 0.000 | 0.000 | 0.140 | 0.310 | 0.360 | 0.410 |
| GA crossover, copies kept | 0.000 | 0.000 | 0.000 | 0.000 | 0.020 | 0.020 | 0.020 |
| GA diffusion, no elitism | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| GA crossover, tuned | 0.000 | 0.000 | 0.000 | 0.000 | 0.060 | 0.170 | 0.380 |
| GA diffusion, tuned | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.140 | 0.460 |

The truth is an exact minimiser on 0.670 of the datasets and the unique one on 0.670.
A share of successes counts a failed run as no success, over the datasets that have an exact reference; [k failed] counts such runs. Other cells are over the runs that finished, [k] their number when it is smaller.
Runs that the cap on proposals stopped before B evaluations keep at every later checkpoint the best loss and the mass they had when they stopped: MH lab 3 informed, reversal 1 3 of 100; MH T=0.3 95 of 100; MH T=0.1 100 of 100; GA crossover 67 of 100; GA crossover, copies kept 100 of 100.

### E3, pooled + W λ=1, hidden targets, n=8: mass of π on the graphs evaluated after k evaluations, median [quartiles]

| method | 64 | 128 | 256 | 512 | 1024 | 2048 | 4096 |
|---|---|---|---|---|---|---|---|
| MH uniform | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.009] | 0.032 [0.000, 0.895] | 0.940 [0.177, 0.985] |
| MH locally balanced | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.071] |
| MH lab 3 informed, reversal 1 | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.019] | 0.229 [0.000, 0.952] | 0.972 [0.799, 0.990] |
| population MH | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.009 [0.000, 0.476] | 0.861 [0.075, 0.977] |
| MH T=0.3 | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.002] | 0.000 [0.000, 0.027] | 0.000 [0.000, 0.528] |
| MH T=0.1 | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.001] | 0.000 [0.000, 0.001] |
| GA crossover | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] |
| GA crossover, repair | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.009] | 0.005 [0.000, 0.932] |
| GA diffusion | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] |
| GA diffusion, repair | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.002] | 0.002 [0.000, 0.409] |
| greedy, restarts | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.001 [0.000, 0.539] | 0.013 [0.000, 0.628] | 0.073 [0.000, 0.713] |
| GA crossover, copies kept | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] |
| GA diffusion, no elitism | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] |
| GA crossover, tuned | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.009] | 0.005 [0.000, 0.932] |
| GA diffusion, tuned | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.017] | 0.238 [0.000, 0.815] |

π(G) ∝ exp(-J(G)) over the DAGs, J the loss of the criterion with its price. The mass of π on the distinct graphs a method evaluated is the accuracy of its weights estimate (each graph weighted by exp(-J)): the total variation of that estimate to π is 1 minus the mass.
Runs that the cap on proposals stopped before B evaluations keep at every later checkpoint the best loss and the mass they had when they stopped: MH lab 3 informed, reversal 1 3 of 100; MH T=0.3 95 of 100; MH T=0.1 100 of 100; GA crossover 67 of 100; GA crossover, copies kept 100 of 100.

### E3, pooled + W λ=1, hidden targets, n=8: cost of the whole run

| method | evaluated graphs, smallest | evaluated graphs, mean | stopped by the cap | proposals, mean | local computations, mean | of them fits | seconds, mean | cyclic children |
|---|---|---|---|---|---|---|---|---|
| MH uniform | 4096 | 4096 | 0.00 | 36024 | 860 | 434 | 2.48 | — |
| MH locally balanced | 4096 | 4096 | 0.00 | 886 | 810 | 409 | 0.66 | — |
| MH lab 3 informed, reversal 1 | 3728 | 4089 | 0.03 | 44352 | 864 | 436 | 2.79 | — |
| population MH | 4096 | 4096 | 0.00 | 12910 | 1094 | 551 | 2.41 | — |
| MH T=0.3 | 936 | 2471 | 0.95 | 201759 | 703 | 356 | 6.20 | — |
| MH T=0.1 | 724 | 1190 | 1.00 | 204800 | 619 | 313 | 5.56 | — |
| GA crossover | 1794 | 3423 | 0.67 | 171559 | 698 | 353 | 5.58 | 0.441 |
| GA crossover, repair | 4096 | 4096 | 0.00 | 7272 | 984 | 496 | 1.02 | 0.505 |
| GA diffusion | 4096 | 4096 | 0.00 | 34739 | 731 | 369 | 1.37 | 0.791 |
| GA diffusion, repair | 4096 | 4096 | 0.00 | 4463 | 1218 | 613 | 1.17 | 0.771 |
| greedy, restarts | 4096 | 4096 | 0.00 | 4338 | 996 | 502 | 0.76 | — |
| GA crossover, copies kept | 659 | 898 | 1.00 | 204800 | 618 | 313 | 5.42 | 0.391 |
| GA diffusion, no elitism | 4096 | 4096 | 0.00 | 25253 | 1969 | 988 | 2.08 | 0.811 |
| GA crossover, tuned | 4096 | 4096 | 0.00 | 7272 | 984 | 496 | 1.02 | 0.505 |
| GA diffusion, tuned | 4096 | 4096 | 0.00 | 9541 | 1090 | 549 | 1.18 | 0.307 |

The budget is B=4096 evaluated graphs; a run also stops after 50 B proposals, a cap checked between rounds. Greedy search is charged every move it scanned. Local computations are fits and instability evaluations. Cyclic children: their share among the children of the completed generations of a genetic algorithm, dropped or, with repair, repaired. Every column is over the runs that finished, [k] their number when it is smaller.
The seconds of the methods that read the effect tests of the dataset (GA diffusion; GA diffusion, repair; GA diffusion, no elitism; GA diffusion, tuned) leave the tests out: they are computed once per dataset before the methods run, 2.6e-05 s on average over 100 datasets.

### E3, pooled + W λ=1, hidden targets, n=8: diversity of the population after k evaluations, distinct graphs / mean edges in which two members differ

| method | 64 | 128 | 256 | 512 | 1024 | 2048 | 4096 |
|---|---|---|---|---|---|---|---|
| MH uniform | 4.0 / 21.77 | 4.0 / 22.53 | 4.0 / 22.24 | 4.0 / 20.29 | 4.0 / 18.21 | 4.0 / 16.27 | 3.9 / 13.52 |
| MH locally balanced | 4.0 / 18.70 | 4.0 / 18.70 | 4.0 / 18.70 | 4.0 / 19.65 | 4.0 / 21.59 | 4.0 / 19.35 | 4.0 / 18.45 |
| MH lab 3 informed, reversal 1 | 4.0 / 22.01 | 4.0 / 23.01 | 4.0 / 21.72 | 4.0 / 19.62 | 4.0 / 17.71 | 4.0 / 15.58 | 3.8 / 12.59 [97] |
| population MH | 8.0 / 21.14 | 8.0 / 22.26 | 8.0 / 22.98 | 8.0 / 22.55 | 8.0 / 20.38 | 7.9 / 18.30 | 7.7 / 16.23 |
| MH T=0.3 | 4.0 / 21.69 | 4.0 / 22.49 | 4.0 / 22.13 | 4.0 / 20.48 | 4.0 / 18.88 [99] | 4.0 / 17.73 [65] | 4.0 / 18.03 [5] |
| MH T=0.1 | 4.0 / 21.66 | 4.0 / 22.58 | 4.0 / 22.17 | 4.0 / 20.55 | 3.9 / 19.32 [75] | 4.0 / 17.58 [2] | — |
| GA crossover | 20.0 / 17.46 | 20.0 / 10.78 | 20.0 / 6.56 | 20.0 / 4.37 | 20.0 / 2.65 | 20.0 / 2.49 [94] | 20.0 / 2.38 [33] |
| GA crossover, repair | 20.0 / 18.51 | 20.0 / 15.19 | 20.0 / 9.65 | 20.0 / 6.56 | 20.0 / 4.57 | 20.0 / 4.39 | 20.0 / 4.72 |
| GA diffusion | 5.0 / 4.91 | 5.0 / 4.01 | 5.0 / 3.13 | 5.0 / 2.50 | 5.0 / 2.36 | 5.0 / 2.61 | 5.0 / 2.90 |
| GA diffusion, repair | 5.0 / 10.74 | 5.0 / 8.67 | 5.0 / 6.30 | 5.0 / 4.72 | 5.0 / 3.95 | 5.0 / 3.54 | 5.0 / 3.46 |
| greedy, restarts | 1.0 / 0.00 | 1.0 / 0.00 | 1.0 / 0.00 | 1.1 / 0.89 | 2.0 / 15.38 | 3.6 / 16.71 | 5.9 / 17.35 |
| GA crossover, copies kept | 18.9 / 16.37 | 18.6 / 10.04 | 18.4 / 5.62 | 16.4 / 3.61 | 5.4 / 1.35 [14] | — | — |
| GA diffusion, no elitism | 4.2 / 8.21 | 4.1 / 7.77 | 4.1 / 7.80 | 4.0 / 7.76 | 4.0 / 7.56 | 4.1 / 7.45 | 3.7 / 7.81 |
| GA crossover, tuned | 20.0 / 18.51 | 20.0 / 15.19 | 20.0 / 9.65 | 20.0 / 6.56 | 20.0 / 4.57 | 20.0 / 4.39 | 20.0 / 4.72 |
| GA diffusion, tuned | 20.0 / 18.65 | 20.0 / 13.32 | 20.0 / 10.49 | 20.0 / 8.13 | 20.0 / 5.85 | 20.0 / 4.92 | 20.0 / 4.96 |

The population is the current state of each chain, the members of population MH and of a genetic algorithm, and the local minima of the climbs of greedy search that finished. A reversed edge counts twice. Read at the end of the round in which the method reached k evaluations, so a population may be that of a few more.
Over the runs that finished and reached k evaluations, [k] their number when it is smaller.
greedy, restarts: no climb finished on 0 of 100 datasets; there its population is the lowest graph it evaluated.

### E3, pooled + W λ=1, hidden targets, n=8: units of time since the lowest loss in the population last fell / units elapsed, medians

| method (unit) | 64 | 128 | 256 | 512 | 1024 | 2048 | 4096 |
|---|---|---|---|---|---|---|---|
| MH uniform (steps of each chain) | 1 / 16 | 2 / 48 | 4 / 80 | 22 / 160 | 134 / 384 | 593 / 1304 | 4948 / 6656 |
| MH locally balanced (steps of each chain) | 0 / 1 | 0 / 1 | 0 / 1 | 0 / 2 | 0 / 6 | 1 / 16 | 24 / 62 |
| MH lab 3 informed, reversal 1 (steps of each chain) | 1 / 16 | 3 / 48 | 6 / 80 | 27 / 160 | 144 / 408 | 628 / 1352 | 6173 / 7920 [97] |
| population MH (steps of the population) | 14 / 80 | 16 / 160 | 22 / 320 | 52 / 672 | 170 / 1472 | 994 / 3600 | 6764 / 11626 |
| MH T=0.3 (steps of each chain) | 1 / 16 | 3 / 48 | 8 / 80 | 26 / 160 | 359 / 656 [99] | 4380 / 9888 [65] | 154 / 34992 [5] |
| MH T=0.1 (steps of each chain) | 2 / 16 | 3 / 48 | 8 / 80 | 30 / 176 | 4851 / 5472 [75] | 30018 / 30328 [2] | — |
| GA crossover (generations) | 2 / 7 | 1 / 15 | 1 / 29 | 3 / 57 | 36 / 122 | 611 / 690 [94] | 4677 / 4759 [33] |
| GA crossover, repair (generations) | 1 / 3 | 1 / 6 | 1 / 13 | 1 / 27 | 5 / 57 | 18 / 126 | 117 / 302 |
| GA diffusion (generations) | 2 / 18 | 4 / 43 | 8 / 93 | 30 / 188 | 101 / 386 | 258 / 813 | 453 / 1640 |
| GA diffusion, repair (generations) | 0 / 4 | 0 / 7 | 1 / 14 | 2 / 27 | 4 / 54 | 14 / 109 | 63 / 223 |
| greedy, restarts (climbs) | 0 / 1 | 0 / 1 | 0 / 1 | 0 / 1 | 1 / 2 | 2 / 4 | 6 / 7 |
| GA crossover, copies kept (generations) | 2 / 7 | 1 / 15 | 1 / 29 | 4 / 57 | 38 / 123 [14] | — | — |
| GA diffusion, no elitism (generations) | 4 / 14 | 13 / 34 | 30 / 74 | 75 / 153 | 169 / 311 | 290 / 627 | 552 / 1268 |
| GA crossover, tuned (generations) | 1 / 3 | 1 / 6 | 1 / 13 | 1 / 27 | 5 / 57 | 18 / 126 | 117 / 302 |
| GA diffusion, tuned (generations) | 1 / 5 | 1 / 11 | 2 / 23 | 3 / 47 | 6 / 97 | 31 / 205 | 134 / 463 |

Read at the end of the round in which the method reached k evaluations, so a population may be that of a few more. A loss that ties the lowest one is no improvement. Over the runs that finished and reached k evaluations, [k] their number when it is smaller.

### E3 e3v2_n8_hidden: failures (variant, cause, count)

| variant | cause | count |
|---|---|---|
| none |  | 0 |

### E3, pooled + W λ=1, hidden targets, n=10: the best loss after k evaluations reaches the exact minimum (share)

| method | 128 | 256 | 512 | 1024 | 2048 | 4096 | 8192 |
|---|---|---|---|---|---|---|---|
| MH uniform | 0.000 | 0.000 | 0.000 | 0.010 | 0.080 | 0.250 | 0.490 |
| MH locally balanced | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.060 |
| MH lab 3 informed, reversal 1 | 0.000 | 0.000 | 0.000 | 0.000 | 0.070 | 0.210 | 0.470 |
| population MH | 0.000 | 0.000 | 0.000 | 0.000 | 0.020 | 0.160 | 0.430 |
| MH T=0.3 | 0.000 | 0.000 | 0.000 | 0.010 | 0.040 | 0.090 | 0.120 |
| MH T=0.1 | 0.000 | 0.000 | 0.000 | 0.010 | 0.040 | 0.040 | 0.040 |
| GA crossover | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| GA crossover, repair | 0.000 | 0.000 | 0.000 | 0.000 | 0.020 | 0.120 | 0.340 |
| GA diffusion | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| GA diffusion, repair | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.010 |
| greedy, restarts | 0.000 | 0.000 | 0.000 | 0.120 | 0.290 | 0.300 | 0.320 |
| GA crossover, copies kept | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| GA diffusion, no elitism | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| GA crossover, tuned | 0.000 | 0.000 | 0.000 | 0.000 | 0.020 | 0.120 | 0.340 |
| GA diffusion, tuned | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.180 |

The truth is an exact minimiser on 0.790 of the datasets and the unique one on 0.790.
A share of successes counts a failed run as no success, over the datasets that have an exact reference; [k failed] counts such runs. Other cells are over the runs that finished, [k] their number when it is smaller.
Runs that the cap on proposals stopped before B evaluations keep at every later checkpoint the best loss and the mass they had when they stopped: MH locally balanced 4 of 100; MH T=0.3 91 of 100; MH T=0.1 100 of 100; GA crossover 77 of 100; GA crossover, copies kept 100 of 100.

### E3, pooled + W λ=1, hidden targets, n=10: mass of π on the graphs evaluated after k evaluations, median [quartiles]

| method | 128 | 256 | 512 | 1024 | 2048 | 4096 | 8192 |
|---|---|---|---|---|---|---|---|
| MH uniform | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.340] | 0.513 [0.000, 0.948] |
| MH locally balanced | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] |
| MH lab 3 informed, reversal 1 | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.053] | 0.047 [0.000, 0.956] |
| population MH | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.044] | 0.032 [0.000, 0.863] |
| MH T=0.3 | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] |
| MH T=0.1 | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] |
| GA crossover | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] |
| GA crossover, repair | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.001] | 0.000 [0.000, 0.670] |
| GA diffusion | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] |
| GA diffusion, repair | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] |
| greedy, restarts | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.389] | 0.000 [0.000, 0.452] | 0.000 [0.000, 0.498] |
| GA crossover, copies kept | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] |
| GA diffusion, no elitism | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] |
| GA crossover, tuned | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.001] | 0.000 [0.000, 0.670] |
| GA diffusion, tuned | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.261] |

π(G) ∝ exp(-J(G)) over the DAGs, J the loss of the criterion with its price. The mass of π on the distinct graphs a method evaluated is the accuracy of its weights estimate (each graph weighted by exp(-J)): the total variation of that estimate to π is 1 minus the mass.
Runs that the cap on proposals stopped before B evaluations keep at every later checkpoint the best loss and the mass they had when they stopped: MH locally balanced 4 of 100; MH T=0.3 91 of 100; MH T=0.1 100 of 100; GA crossover 77 of 100; GA crossover, copies kept 100 of 100.

### E3, pooled + W λ=1, hidden targets, n=10: cost of the whole run

| method | evaluated graphs, smallest | evaluated graphs, mean | stopped by the cap | proposals, mean | local computations, mean | of them fits | seconds, mean | cyclic children |
|---|---|---|---|---|---|---|---|---|
| MH uniform | 8192 | 8192 | 0.00 | 38432 | 1696 | 853 | 6.88 | — |
| MH locally balanced | 1929 | 7980 | 0.04 | 17048 | 1511 | 761 | 2.91 | — |
| MH lab 3 informed, reversal 1 | 8192 | 8192 | 0.00 | 40478 | 1663 | 837 | 7.49 | — |
| population MH | 8192 | 8192 | 0.00 | 20825 | 2382 | 1196 | 7.52 | — |
| MH T=0.3 | 1894 | 5066 | 0.91 | 395170 | 1317 | 664 | 23.80 | — |
| MH T=0.1 | 1224 | 2411 | 1.00 | 409600 | 1163 | 587 | 15.19 | — |
| GA crossover | 2624 | 6618 | 0.77 | 374966 | 1251 | 631 | 18.80 | 0.419 |
| GA crossover, repair | 8192 | 8192 | 0.00 | 14220 | 2126 | 1068 | 2.96 | 0.485 |
| GA diffusion | 8192 | 8192 | 0.00 | 113019 | 1769 | 889 | 5.83 | 0.906 |
| GA diffusion, repair | 8192 | 8192 | 0.00 | 8259 | 3835 | 1923 | 4.84 | 0.895 |
| greedy, restarts | 8192 | 8192 | 0.00 | 8493 | 1950 | 980 | 2.07 | — |
| GA crossover, copies kept | 1164 | 1621 | 1.00 | 409600 | 1095 | 552 | 14.98 | 0.381 |
| GA diffusion, no elitism | 8192 | 8192 | 0.00 | 114475 | 9258 | 4634 | 14.23 | 0.925 |
| GA crossover, tuned | 8192 | 8192 | 0.00 | 14220 | 2126 | 1068 | 2.96 | 0.485 |
| GA diffusion, tuned | 8192 | 8192 | 0.00 | 12662 | 2805 | 1408 | 3.27 | 0.423 |

The budget is B=8192 evaluated graphs; a run also stops after 50 B proposals, a cap checked between rounds. Greedy search is charged every move it scanned. Local computations are fits and instability evaluations. Cyclic children: their share among the children of the completed generations of a genetic algorithm, dropped or, with repair, repaired. Every column is over the runs that finished, [k] their number when it is smaller.
The seconds of the methods that read the effect tests of the dataset (GA diffusion; GA diffusion, repair; GA diffusion, no elitism; GA diffusion, tuned) leave the tests out: they are computed once per dataset before the methods run, 3.2e-05 s on average over 100 datasets.

### E3, pooled + W λ=1, hidden targets, n=10: diversity of the population after k evaluations, distinct graphs / mean edges in which two members differ

| method | 128 | 256 | 512 | 1024 | 2048 | 4096 | 8192 |
|---|---|---|---|---|---|---|---|
| MH uniform | 4.0 / 34.71 | 4.0 / 34.52 | 4.0 / 33.13 | 4.0 / 30.07 | 4.0 / 27.48 | 4.0 / 24.81 | 4.0 / 21.41 |
| MH locally balanced | 4.0 / 29.27 | 4.0 / 29.27 | 4.0 / 29.27 | 4.0 / 30.82 | 4.0 / 33.05 [99] | 4.0 / 29.77 [96] | 4.0 / 27.25 [96] |
| MH lab 3 informed, reversal 1 | 4.0 / 34.31 | 4.0 / 34.74 | 4.0 / 32.14 | 4.0 / 28.30 | 4.0 / 26.13 | 4.0 / 23.52 | 4.0 / 20.48 |
| population MH | 8.0 / 34.10 | 8.0 / 35.44 | 8.0 / 35.56 | 8.0 / 33.35 | 8.0 / 29.64 | 8.0 / 27.15 | 8.0 / 24.94 |
| MH T=0.3 | 4.0 / 34.60 | 4.0 / 34.61 | 4.0 / 32.65 | 4.0 / 29.48 | 4.0 / 27.81 [99] | 4.0 / 26.66 [68] | 4.0 / 21.50 [9] |
| MH T=0.1 | 4.0 / 34.61 | 4.0 / 34.49 | 4.0 / 32.60 | 4.0 / 29.23 | 4.0 / 27.10 [72] | — | — |
| GA crossover | 20.0 / 13.43 | 20.0 / 7.59 | 20.0 / 6.12 | 20.0 / 3.77 | 20.0 / 2.47 | 20.0 / 2.48 [92] | 20.0 / 2.06 [23] |
| GA crossover, repair | 20.0 / 23.47 | 20.0 / 13.51 | 20.0 / 8.40 | 20.0 / 6.07 | 20.0 / 4.14 | 20.0 / 4.37 | 20.0 / 4.58 |
| GA diffusion | 5.0 / 5.90 | 5.0 / 4.99 | 5.0 / 4.04 | 5.0 / 3.02 | 5.0 / 2.49 | 5.0 / 2.49 | 5.0 / 2.51 |
| GA diffusion, repair | 5.0 / 13.80 | 5.0 / 12.20 | 5.0 / 9.30 | 5.0 / 6.88 | 5.0 / 5.35 | 5.0 / 4.16 | 5.0 / 3.70 |
| greedy, restarts | 1.0 / 0.00 | 1.0 / 0.00 | 1.0 / 0.00 | 1.1 / 0.98 | 1.9 / 18.58 | 3.2 / 23.98 | 5.0 / 25.09 |
| GA crossover, copies kept | 18.8 / 12.16 | 19.1 / 7.35 | 18.9 / 5.49 | 16.4 / 3.24 | 4.0 / 1.85 [3] | — | — |
| GA diffusion, no elitism | 2.5 / 6.08 | 2.5 / 6.39 | 2.4 / 6.50 | 2.7 / 6.28 | 2.3 / 6.12 | 2.4 / 6.16 | 2.1 / 5.44 |
| GA crossover, tuned | 20.0 / 23.47 | 20.0 / 13.51 | 20.0 / 8.40 | 20.0 / 6.07 | 20.0 / 4.14 | 20.0 / 4.37 | 20.0 / 4.58 |
| GA diffusion, tuned | 20.0 / 23.73 | 20.0 / 18.17 | 20.0 / 14.41 | 20.0 / 10.31 | 20.0 / 7.73 | 20.0 / 4.78 | 20.0 / 4.84 |

The population is the current state of each chain, the members of population MH and of a genetic algorithm, and the local minima of the climbs of greedy search that finished. A reversed edge counts twice. Read at the end of the round in which the method reached k evaluations, so a population may be that of a few more.
Over the runs that finished and reached k evaluations, [k] their number when it is smaller.
greedy, restarts: no climb finished on 0 of 100 datasets; there its population is the lowest graph it evaluated.

### E3, pooled + W λ=1, hidden targets, n=10: units of time since the lowest loss in the population last fell / units elapsed, medians

| method (unit) | 128 | 256 | 512 | 1024 | 2048 | 4096 | 8192 |
|---|---|---|---|---|---|---|---|
| MH uniform (steps of each chain) | 2 / 32 | 4 / 80 | 7 / 144 | 28 / 304 | 228 / 736 | 752 / 2040 | 4526 / 7496 |
| MH locally balanced (steps of each chain) | 0 / 1 | 0 / 1 | 0 / 1 | 0 / 3 | 0 / 7 [99] | 0 / 22 [96] | 15 / 72 [96] |
| MH lab 3 informed, reversal 1 (steps of each chain) | 1 / 32 | 3 / 80 | 9 / 144 | 36 / 304 | 246 / 760 | 986 / 2200 | 5452 / 8348 |
| population MH (steps of the population) | 17 / 160 | 22 / 320 | 30 / 656 | 86 / 1360 | 261 / 2912 | 1671 / 6992 | 8701 / 19740 |
| MH T=0.3 (steps of each chain) | 2 / 32 | 3 / 80 | 8 / 144 | 36 / 320 | 794 / 1440 [99] | 8686 / 19152 [68] | 66013 / 72256 [9] |
| MH T=0.1 (steps of each chain) | 2 / 32 | 3 / 80 | 9 / 144 | 52 / 336 | 6036 / 8800 [72] | — | — |
| GA crossover (generations) | 1 / 16 | 1 / 30 | 2 / 56 | 4 / 106 | 94 / 240 | 1468 / 1583 [92] | 13151 / 13335 [23] |
| GA crossover, repair (generations) | 1 / 6 | 1 / 13 | 1 / 26 | 1 / 54 | 8 / 113 | 37 / 251 | 358 / 648 |
| GA diffusion (generations) | 7 / 91 | 12 / 206 | 32 / 408 | 71 / 770 | 223 / 1410 | 666 / 2720 | 1480 / 5509 |
| GA diffusion, repair (generations) | 0 / 7 | 1 / 13 | 2 / 26 | 3 / 52 | 8 / 103 | 21 / 207 | 50 / 413 |
| greedy, restarts (climbs) | 0 / 1 | 0 / 1 | 0 / 1 | 0 / 1 | 1 / 2 | 2 / 3 | 5 / 6 |
| GA crossover, copies kept (generations) | 1 / 16 | 1 / 30 | 1 / 56 | 5 / 107 | 83 / 299 [3] | — | — |
| GA diffusion, no elitism (generations) | 24 / 72 | 58 / 162 | 166 / 342 | 336 / 702 | 726 / 1426 | 1516 / 2849 | 3061 / 5722 |
| GA crossover, tuned (generations) | 1 / 6 | 1 / 13 | 1 / 26 | 1 / 54 | 8 / 113 | 37 / 251 | 358 / 648 |
| GA diffusion, tuned (generations) | 0 / 2 | 0 / 4 | 0 / 8 | 0 / 15 | 0 / 30 | 3 / 60 | 13 / 126 |

Read at the end of the round in which the method reached k evaluations, so a population may be that of a few more. A loss that ties the lowest one is no improvement. Over the runs that finished and reached k evaluations, [k] their number when it is smaller.

### E3 e3v2_n10_hidden: failures (variant, cause, count)

| variant | cause | count |
|---|---|---|
| none |  | 0 |

### E3 v2, pooled + W λ=1, hidden targets, n=10: the samplers with B=8192 and with 32768 evaluated graphs

| method | reaches the exact minimum at 8192 | at 32768 | only at 32768 : only at 8192 | truth below the method's best at 8192 | at 32768 |
|---|---|---|---|---|---|
| MH uniform | 0.490 | 0.830 | 34:0 p=<1e-4 | 0.490 | 0.130 |
| MH locally balanced | 0.060 | 0.270 | 21:0 p=<1e-4 | 0.930 | 0.690 |
| population MH | 0.430 | 0.910 | 48:0 p=<1e-4 | 0.560 | 0.090 |

A hit is a hit of the exact minimum of the criterion; the truth is an exact minimiser on 79 of 100 datasets.
The columns at 8192 are those of the run with that budget. Up to 8192 evaluations the longer run repeats it, so it has the same best loss there on the datasets where that run reached 8192: MH uniform 100 of 100, MH locally balanced 96 of 96, population MH 100 of 100 datasets.
McNemar on every dataset with an exact reference in both runs, a failed run a miss; the truth below the best is over the runs that finished. A share of successes counts a failed run as no success, over the datasets that have an exact reference; [k failed] counts such runs. Other cells are over the runs that finished, [k] their number when it is smaller.

### E3, pooled + W λ=1, hidden targets, 32768 evaluations, n=10: the best loss after k evaluations reaches the exact minimum (share)

| method | 128 | 256 | 512 | 1024 | 2048 | 4096 | 8192 | 16384 | 32768 |
|---|---|---|---|---|---|---|---|---|---|
| MH uniform | 0.000 | 0.000 | 0.000 | 0.010 | 0.080 | 0.250 | 0.490 | 0.670 | 0.830 |
| MH locally balanced | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.060 | 0.160 | 0.270 |
| population MH | 0.000 | 0.000 | 0.000 | 0.000 | 0.020 | 0.160 | 0.430 | 0.700 | 0.910 |

The truth is an exact minimiser on 0.790 of the datasets and the unique one on 0.790.
A share of successes counts a failed run as no success, over the datasets that have an exact reference; [k failed] counts such runs. Other cells are over the runs that finished, [k] their number when it is smaller.
Runs that the cap on proposals stopped before B evaluations keep at every later checkpoint the best loss and the mass they had when they stopped: MH uniform 11 of 100; MH locally balanced 3 of 100; population MH 1 of 100.

### E3, pooled + W λ=1, hidden targets, 32768 evaluations, n=10: mass of π on the graphs evaluated after k evaluations, median [quartiles]

| method | 128 | 256 | 512 | 1024 | 2048 | 4096 | 8192 | 16384 | 32768 |
|---|---|---|---|---|---|---|---|---|---|
| MH uniform | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.340] | 0.513 [0.000, 0.948] | 0.957 [0.001, 0.986] | 0.992 [0.954, 0.998] |
| MH locally balanced | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.820] |
| population MH | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.044] | 0.032 [0.000, 0.863] | 0.935 [0.021, 0.980] | 0.988 [0.972, 0.994] |

π(G) ∝ exp(-J(G)) over the DAGs, J the loss of the criterion with its price. The mass of π on the distinct graphs a method evaluated is the accuracy of its weights estimate (each graph weighted by exp(-J)): the total variation of that estimate to π is 1 minus the mass.
Runs that the cap on proposals stopped before B evaluations keep at every later checkpoint the best loss and the mass they had when they stopped: MH uniform 11 of 100; MH locally balanced 3 of 100; population MH 1 of 100.

### E3, pooled + W λ=1, hidden targets, 32768 evaluations, n=10: cost of the whole run

| method | evaluated graphs, smallest | evaluated graphs, mean | stopped by the cap | proposals, mean | local computations, mean | of them fits | seconds, mean | cyclic children |
|---|---|---|---|---|---|---|---|---|
| MH uniform | 17312 | 32278 | 0.11 | 674734 | 2291 | 1151 | 79.89 | — |
| MH locally balanced | 1929 | 31893 | 0.03 | 63049 | 2104 | 1057 | 10.44 | — |
| population MH | 31616 | 32756 | 0.01 | 342002 | 3013 | 1512 | 96.34 | — |

The budget is B=32768 evaluated graphs; a run also stops after 50 B proposals, a cap checked between rounds. Greedy search is charged every move it scanned. Local computations are fits and instability evaluations. Cyclic children: their share among the children of the completed generations of a genetic algorithm, dropped or, with repair, repaired. Every column is over the runs that finished, [k] their number when it is smaller.

### E3, pooled + W λ=1, hidden targets, 32768 evaluations, n=10: diversity of the population after k evaluations, distinct graphs / mean edges in which two members differ

| method | 128 | 256 | 512 | 1024 | 2048 | 4096 | 8192 | 16384 | 32768 |
|---|---|---|---|---|---|---|---|---|---|
| MH uniform | 4.0 / 34.71 | 4.0 / 34.52 | 4.0 / 33.13 | 4.0 / 30.07 | 4.0 / 27.48 | 4.0 / 24.81 | 3.9 / 21.40 | 3.9 / 17.90 | 3.8 / 14.36 [89] |
| MH locally balanced | 4.0 / 29.27 | 4.0 / 29.27 | 4.0 / 29.27 | 4.0 / 30.82 | 4.0 / 33.05 [99] | 4.0 / 29.79 [98] | 4.0 / 27.27 [97] | 4.0 / 26.18 [97] | 4.0 / 24.57 [97] |
| population MH | 8.0 / 34.10 | 8.0 / 35.44 | 8.0 / 35.56 | 8.0 / 33.35 | 8.0 / 29.64 | 8.0 / 27.15 | 8.0 / 24.94 | 7.8 / 22.11 | 7.4 / 18.33 [99] |

The population is the current state of each chain, the members of population MH and of a genetic algorithm, and the local minima of the climbs of greedy search that finished. A reversed edge counts twice. Read at the end of the round in which the method reached k evaluations, so a population may be that of a few more.
Over the runs that finished and reached k evaluations, [k] their number when it is smaller.

### E3, pooled + W λ=1, hidden targets, 32768 evaluations, n=10: units of time since the lowest loss in the population last fell / units elapsed, medians

| method (unit) | 128 | 256 | 512 | 1024 | 2048 | 4096 | 8192 | 16384 | 32768 |
|---|---|---|---|---|---|---|---|---|---|
| MH uniform (steps of each chain) | 2 / 32 | 4 / 80 | 7 / 144 | 28 / 304 | 228 / 736 | 752 / 2040 | 4531 / 7496 | 25898 / 32296 | 101587 / 116848 [89] |
| MH locally balanced (steps of each chain) | 0 / 1 | 0 / 1 | 0 / 1 | 0 / 3 | 0 / 7 [99] | 0 / 22 [98] | 15 / 72 [97] | 63 / 229 [97] | 251 / 735 [97] |
| population MH (steps of the population) | 17 / 160 | 22 / 320 | 30 / 656 | 86 / 1360 | 261 / 2912 | 1671 / 6992 | 8708 / 19744 | 47784 / 70288 | 251904 / 289696 [99] |

Read at the end of the round in which the method reached k evaluations, so a population may be that of a few more. A loss that ties the lowest one is no improvement. Over the runs that finished and reached k evaluations, [k] their number when it is smaller.

### E3 e3v2_n10_hidden_4x: failures (variant, cause, count)

| variant | cause | count |
|---|---|---|
| none |  | 0 |

### E3 v2 tuning, pooled + W λ=1, known targets: hit share / median evaluations up to the first hit, B + 1 without one / mean evaluated graphs

| setting | n=5 | n=8 | n=10 |
|---|---|---|---|
| MH uniform | 1.00 / 123 / 220 | 1.00 / 754 / 2455 | 1.00 / 1385.5 / 7127 |
| greedy, restarts | 1.00 / 126.5 / 1024 | 1.00 / 660 / 4096 | 0.97 / 1375.5 / 8192 |
| GA crossover P=20 Q=1 | 0.77 / 330 / 565 | 0.07 / >4096 / 3574 | 0.03 / >8192 / 7295 |
| GA crossover P=20 Q=1, repair | 1.00 / 329.5 / 1024 (chosen) | 1.00 / 1443.5 / 4096 (chosen) | 0.93 / 2190 / 8192 |
| GA crossover P=20 Q=2 | 1.00 / 402 / 1015 | 0.40 / >4096 / 4096 | 0.17 / >8192 / 8192 |
| GA crossover P=20 Q=2, repair | 0.97 / 485.5 / 1024 | 1.00 / 2030.5 / 4096 | 1.00 / 3071.5 / 8192 (chosen) |
| GA crossover P=20 Q=4 | 0.37 / >1024 / 1024 | 0.00 / >4096 / 4096 | 0.00 / >8192 / 8192 |
| GA crossover P=20 Q=4, repair | 0.47 / >1024 / 1024 | 0.13 / >4096 / 4096 | 0.03 / >8192 / 8192 |
| GA crossover P=50 Q=1 | 0.90 / 610 / 1007 | 0.13 / >4096 / 4096 | 0.03 / >8192 / 8192 |
| GA crossover P=50 Q=1, repair | 0.97 / 673 / 1024 | 0.97 / 2447.5 / 4096 | 0.93 / 3885 / 8192 |
| GA crossover P=50 Q=2 | 0.80 / 700 / 1024 | 0.33 / >4096 / 4096 | 0.17 / >8192 / 8192 |
| GA crossover P=50 Q=2, repair | 0.60 / 929.5 / 1024 | 0.67 / 3712 / 4096 | 0.83 / 6188 / 8192 |
| GA crossover P=50 Q=4 | 0.20 / >1024 / 1024 | 0.00 / >4096 / 4096 | 0.00 / >8192 / 8192 |
| GA crossover P=50 Q=4, repair | 0.13 / >1024 / 1024 | 0.00 / >4096 / 4096 | 0.00 / >8192 / 8192 |
| GA crossover P=100 Q=1 | 0.50 / 1018 / 1024 | 0.33 / >4096 / 4096 | 0.10 / >8192 / 8192 |
| GA crossover P=100 Q=1, repair | 0.40 / >1024 / 1024 | 0.53 / 3947 / 4096 | 0.80 / 6136 / 8192 |
| GA crossover P=100 Q=2 | 0.50 / 1001.5 / 1024 | 0.07 / >4096 / 4096 | 0.10 / >8192 / 8192 |
| GA crossover P=100 Q=2, repair | 0.20 / >1024 / 1024 | 0.07 / >4096 / 4096 | 0.20 / >8192 / 8192 |
| GA crossover P=100 Q=4 | 0.17 / >1024 / 1024 | 0.00 / >4096 / 4096 | 0.00 / >8192 / 8192 |
| GA crossover P=100 Q=4, repair | 0.10 / >1024 / 1024 | 0.00 / >4096 / 4096 | 0.00 / >8192 / 8192 |
| GA diffusion K=5 N=20 moves×1 | 1.00 / 181.5 / 656 | 0.87 / 1979.5 / 4096 | 0.80 / 6750.5 / 8192 |
| GA diffusion K=5 N=20 moves×1, repair | 1.00 / 156.5 / 1024 | 0.93 / 2187 / 4096 | 0.30 / >8192 / 8192 |
| GA diffusion K=5 N=20 moves×0.25 | 1.00 / 156.5 / 350 | 0.67 / 3047 / 4079 | 0.57 / 7874.5 / 8192 |
| GA diffusion K=5 N=20 moves×0.25, repair | 1.00 / 141 / 984 (chosen) | 1.00 / 777.5 / 4096 (chosen) | 1.00 / 1797.5 / 8192 (chosen) |
| GA diffusion K=5 N=100 moves×1 | 1.00 / 192 / 698 | 0.90 / 2006.5 / 4096 | 0.73 / 6838 / 8192 |
| GA diffusion K=5 N=100 moves×1, repair | 1.00 / 333.5 / 1024 | 0.80 / 2580 / 4096 | 0.23 / >8192 / 8192 |
| GA diffusion K=5 N=100 moves×0.25 | 0.97 / 173.5 / 358 | 0.77 / 3067 / 4096 | 0.57 / 8096.5 / 8192 |
| GA diffusion K=5 N=100 moves×0.25, repair | 1.00 / 202.5 / 996 | 1.00 / 1312.5 / 4096 | 1.00 / 2664.5 / 8192 |
| GA diffusion K=20 N=20 moves×1 | 1.00 / 228.5 / 961 | 0.80 / 3184 / 4096 | 0.13 / >8192 / 8192 |
| GA diffusion K=20 N=20 moves×1, repair | 1.00 / 355.5 / 1024 | 0.37 / >4096 / 4096 | 0.00 / >8192 / 8192 |
| GA diffusion K=20 N=20 moves×0.25 | 1.00 / 258 / 553 | 0.47 / >4096 / 4096 | 0.27 / >8192 / 8192 |
| GA diffusion K=20 N=20 moves×0.25, repair | 1.00 / 313 / 1024 | 1.00 / 1986 / 4096 | 1.00 / 3551.5 / 8192 |
| GA diffusion K=20 N=100 moves×1 | 1.00 / 276.5 / 987 | 0.80 / 2932.5 / 4096 | 0.07 / >8192 / 8192 |
| GA diffusion K=20 N=100 moves×1, repair | 1.00 / 474.5 / 1024 | 0.20 / >4096 / 4096 | 0.00 / >8192 / 8192 |
| GA diffusion K=20 N=100 moves×0.25 | 1.00 / 300.5 / 563 | 0.53 / 4083.5 / 4096 | 0.40 / >8192 / 8192 |
| GA diffusion K=20 N=100 moves×0.25, repair | 1.00 / 309.5 / 1024 | 1.00 / 2239 / 4096 | 1.00 / 4206.5 / 8192 |

Budgets: n=5: B=1024, 30 datasets, n=8: B=4096, 30 datasets, n=10: B=8192, 30 datasets.
A tuning dataset without an exact reference is left out for every setting, so that all are judged on the same datasets (the tuning of the price of an edge counts instead a dataset that could not be built as a failed run at every multiplier). Hit share: the tuning datasets with an exact reference on which the setting reached the exact minimum within B, a failed run counted as a miss, [k failed] the failed runs. The tie-breaker is the median over the same datasets of the number of evaluated graphs up to the first that reaches the exact minimum, counted as B + 1 where none did within B, a failed run included. The mean of the evaluated graphs is over the runs that finished, [k] their number when it is smaller.

### E3 e3tune_n5_known: failures (variant, cause, count)

| variant | cause | count |
|---|---|---|
| none |  | 0 |

### E3 e3tune_n8_known: failures (variant, cause, count)

| variant | cause | count |
|---|---|---|
| none |  | 0 |

### E3 e3tune_n10_known: failures (variant, cause, count)

| variant | cause | count |
|---|---|---|
| none |  | 0 |

### E3 v2 tuning, pooled + W λ=1, hidden targets: hit share / median evaluations up to the first hit, B + 1 without one / mean evaluated graphs

| setting | n=5 | n=8 | n=10 |
|---|---|---|---|
| MH uniform | 0.93 / 212.5 / 718 | 0.77 / 2384.5 / 4096 | 0.63 / 6464.5 / 8192 |
| greedy, restarts | 0.83 / 411.5 / 1024 | 0.33 / >4096 / 4096 | 0.40 / >8192 / 8192 |
| GA crossover P=20 Q=1 | 0.30 / >1024 / 904 | 0.00 / >4096 / 3418 | 0.00 / >8192 / 6842 |
| GA crossover P=20 Q=1, repair | 0.50 / >1024 / 1024 (chosen) | 0.30 / >4096 / 4096 (chosen) | 0.37 / >8192 / 8192 (chosen) |
| GA crossover P=20 Q=2 | 0.23 / >1024 / 1024 | 0.03 / >4096 / 4096 | 0.00 / >8192 / 8192 |
| GA crossover P=20 Q=2, repair | 0.20 / >1024 / 1024 | 0.07 / >4096 / 4096 | 0.30 / >8192 / 8192 |
| GA crossover P=20 Q=4 | 0.03 / >1024 / 1024 | 0.00 / >4096 / 4096 | 0.00 / >8192 / 8192 |
| GA crossover P=20 Q=4, repair | 0.13 / >1024 / 1024 | 0.03 / >4096 / 4096 | 0.03 / >8192 / 8192 |
| GA crossover P=50 Q=1 | 0.17 / >1024 / 1024 | 0.03 / >4096 / 4096 | 0.00 / >8192 / 8192 |
| GA crossover P=50 Q=1, repair | 0.30 / >1024 / 1024 | 0.27 / >4096 / 4096 | 0.17 / >8192 / 8192 |
| GA crossover P=50 Q=2 | 0.10 / >1024 / 1024 | 0.03 / >4096 / 4096 | 0.00 / >8192 / 8192 |
| GA crossover P=50 Q=2, repair | 0.17 / >1024 / 1024 | 0.03 / >4096 / 4096 | 0.07 / >8192 / 8192 |
| GA crossover P=50 Q=4 | 0.13 / >1024 / 1024 | 0.00 / >4096 / 4096 | 0.00 / >8192 / 8192 |
| GA crossover P=50 Q=4, repair | 0.03 / >1024 / 1024 | 0.00 / >4096 / 4096 | 0.00 / >8192 / 8192 |
| GA crossover P=100 Q=1 | 0.23 / >1024 / 1024 | 0.03 / >4096 / 4096 | 0.00 / >8192 / 8192 |
| GA crossover P=100 Q=1, repair | 0.07 / >1024 / 1024 | 0.07 / >4096 / 4096 | 0.10 / >8192 / 8192 |
| GA crossover P=100 Q=2 | 0.03 / >1024 / 1024 | 0.03 / >4096 / 4096 | 0.00 / >8192 / 8192 |
| GA crossover P=100 Q=2, repair | 0.07 / >1024 / 1024 | 0.03 / >4096 / 4096 | 0.03 / >8192 / 8192 |
| GA crossover P=100 Q=4 | 0.07 / >1024 / 1024 | 0.00 / >4096 / 4096 | 0.00 / >8192 / 8192 |
| GA crossover P=100 Q=4, repair | 0.03 / >1024 / 1024 | 0.00 / >4096 / 4096 | 0.00 / >8192 / 8192 |
| GA diffusion K=5 N=20 moves×1 | 0.57 / 865 / 990 | 0.00 / >4096 / 4096 | 0.00 / >8192 / 8192 |
| GA diffusion K=5 N=20 moves×1, repair | 0.77 / 427.5 / 1024 | 0.20 / >4096 / 4096 | 0.03 / >8192 / 8192 |
| GA diffusion K=5 N=20 moves×0.25 | 0.40 / >1024 / 419 | 0.03 / >4096 / 4096 | 0.00 / >8192 / 8192 |
| GA diffusion K=5 N=20 moves×0.25, repair | 0.73 / 289.5 / 1017 | 0.33 / >4096 / 4096 | 0.23 / >8192 / 8192 |
| GA diffusion K=5 N=100 moves×1 | 0.60 / 708 / 973 | 0.00 / >4096 / 4096 | 0.03 / >8192 / 8192 |
| GA diffusion K=5 N=100 moves×1, repair | 0.73 / 676 / 1024 | 0.07 / >4096 / 4096 | 0.00 / >8192 / 8192 |
| GA diffusion K=5 N=100 moves×0.25 | 0.37 / >1024 / 440 | 0.00 / >4096 / 4087 | 0.07 / >8192 / 8192 |
| GA diffusion K=5 N=100 moves×0.25, repair | 0.80 / 333 / 1021 | 0.30 / >4096 / 4096 | 0.17 / >8192 / 8192 |
| GA diffusion K=20 N=20 moves×1 | 0.80 / 689 / 1024 | 0.00 / >4096 / 4096 | 0.00 / >8192 / 8192 |
| GA diffusion K=20 N=20 moves×1, repair | 0.63 / 874.5 / 1024 | 0.03 / >4096 / 4096 | 0.00 / >8192 / 8192 |
| GA diffusion K=20 N=20 moves×0.25 | 0.47 / >1024 / 764 | 0.07 / >4096 / 4096 | 0.00 / >8192 / 8192 |
| GA diffusion K=20 N=20 moves×0.25, repair | 0.93 / 474 / 1024 (chosen) | 0.37 / >4096 / 4096 (chosen) | 0.23 / >8192 / 8192 |
| GA diffusion K=20 N=100 moves×1 | 0.67 / 865 / 1024 | 0.00 / >4096 / 4096 | 0.00 / >8192 / 8192 |
| GA diffusion K=20 N=100 moves×1, repair | 0.70 / 676.5 / 1024 | 0.00 / >4096 / 4096 | 0.00 / >8192 / 8192 |
| GA diffusion K=20 N=100 moves×0.25 | 0.63 / 707.5 / 802 | 0.00 / >4096 / 4096 | 0.00 / >8192 / 8192 |
| GA diffusion K=20 N=100 moves×0.25, repair | 0.87 / 612 / 1024 | 0.37 / >4096 / 4096 | 0.30 / >8192 / 8192 (chosen) |

Budgets: n=5: B=1024, 30 datasets, n=8: B=4096, 30 datasets, n=10: B=8192, 30 datasets.
A tuning dataset without an exact reference is left out for every setting, so that all are judged on the same datasets (the tuning of the price of an edge counts instead a dataset that could not be built as a failed run at every multiplier). Hit share: the tuning datasets with an exact reference on which the setting reached the exact minimum within B, a failed run counted as a miss, [k failed] the failed runs. The tie-breaker is the median over the same datasets of the number of evaluated graphs up to the first that reaches the exact minimum, counted as B + 1 where none did within B, a failed run included. The mean of the evaluated graphs is over the runs that finished, [k] their number when it is smaller.

### E3 e3tune_n5_hidden: failures (variant, cause, count)

| variant | cause | count |
|---|---|---|
| none |  | 0 |

### E3 e3tune_n8_hidden: failures (variant, cause, count)

| variant | cause | count |
|---|---|---|
| none |  | 0 |

### E3 e3tune_n10_hidden: failures (variant, cause, count)

| variant | cause | count |
|---|---|---|
| none |  | 0 |
