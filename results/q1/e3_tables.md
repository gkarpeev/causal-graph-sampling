### E3, pooled + W λ=1, known targets, n=5: against the exact landscape, B=1024, 100 datasets

| method | reached the exact minimum | evaluations to reach it, median | final choice = truth, a tie as a uniform pick | final choice = truth, strictly | ties of the final choice | mass of π covered, median [quartiles] | covered ≥ 0.9 | largest difference from π over the edges, median: weights / frequencies / final | mean difference from π over the edges, mean: weights / frequencies / final | Brier against the truth: weights / frequencies / final | graph of the edges above 1/2 + 1e-9 = truth (weights) | largest gap between two chains, median |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| exact π | — | — | — | — | — | 1 | — | 0 | 0 | 0.0003 | 0.990 | — |
| MH uniform | 1.000 | 118 | 0.990 | 0.990 | 0.000 | 1.000 [1.000, 1.000] | 1.000 | 0.000 / 0.002 / 0.005 | 0.000 / 0.006 / 0.006 | 0.0003 / 0.0017 / 0.0017 | 0.990 | 0.009 |
| population MH | 1.000 | 200 | 0.990 | 0.990 | 0.000 | 1.000 [1.000, 1.000] | 1.000 | 0.000 / 0.004 / 0.011 | 0.000 / 0.017 / 0.016 | 0.0003 / 0.0033 / 0.0028 | 0.990 | 0.011 |
| MH T=0.3 | 1.000 | 119 | 0.990 | 0.990 | 0.000 | 1.000 [1.000, 1.000] | 1.000 | 0.000 / 0.010 / 0.008 | 0.000 / 0.026 / 0.024 | 0.0003 / 0.0094 / 0.0085 | 0.990 | 0.000 |
| MH T=0.1 | 1.000 | 119.5 | 0.990 | 0.990 | 0.000 | 1.000 [1.000, 1.000] | 1.000 | 0.000 / 0.011 / 0.011 | 0.000 / 0.036 / 0.036 | 0.0003 / 0.0148 / 0.0148 | 0.990 | 0.000 |
| GA crossover | 0.800 | 299 | 0.790 | 0.790 | 0.000 | 1.000 [1.000, 1.000] | 0.800 | 0.000 / — / 0.499 | 0.039 / — / 0.138 | 0.0381 / — / 0.0713 | 0.790 | — |
| GA diffusion | 1.000 | 151 | 0.990 | 0.990 | 0.000 | 1.000 [1.000, 1.000] | 1.000 | 0.000 / — / 0.297 | 0.000 / — / 0.048 | 0.0003 / — / 0.0150 | 0.990 | — |
| greedy, restarts | 1.000 | 133 | 0.990 | 0.990 | 0.000 | 1.000 [1.000, 1.000] | 1.000 | 0.000 / — / 0.091 | 0.000 / — / 0.043 | 0.0003 / — / 0.0130 | 0.990 | — |
| GA crossover, copies kept | 0.600 | 261.5 | 0.590 | 0.590 | 0.000 | 1.000 [0.000, 1.000] | 0.600 | 0.000 / — / 0.023 | 0.069 / — / 0.070 | 0.0681 / — / 0.0695 | 0.590 | — |
| GA diffusion, no elitism | 0.990 | 171.5 | 0.980 | 0.980 | 0.000 | 1.000 [1.000, 1.000] | 0.990 | 0.000 / — / 0.995 | 0.002 / — / 0.138 | 0.0018 / — / 0.1038 | 0.980 | — |

π(G) ∝ exp(-J(G)) over the DAGs, J the loss of the criterion with its price; its edge probabilities are exact. Weights: the distinct graphs the method evaluated within B, each weighted by exp(-J); its total variation to π is 1 minus the mass covered. Frequencies: the states the chains or members kept after the burn-in, samplers only. Final: the final population (chains, members or local minima).
Differences from π are absolute, edge by edge. A dataset where the exact minimum was not reached counts as B + 1 evaluations. The row of π gives its Brier score and the share of datasets where its graph of the edges above 1/2 + 1e-9 is the truth; π gives the truth itself a mean probability of 0.973.
The graph of the edges above 1/2 keeps an edge whose probability exceeds 1/2 by more than 1e-9: the two orientations of an edge the data cannot orient have probability 1/2 each up to rounding, so an edge within 1e-9 of 1/2 is left out.
Gap between chains: the largest difference of an edge frequency between two chains (members of population MH) that kept states after the burn-in.
The final choice is the graph of the lowest loss among the distinct graphs the run evaluated, at most B. When k of them tie that loss, the loss cannot choose between them, and the choice is scored as a uniform pick among the k: it is the truth with chance 1/k when the truth is one of them, else 0, and its Hamming distance to the truth is the mean over the k. Ties: the share of the runs with k > 1.
Strictly: the k tied graphs are one graph and it is the truth, the strict share of successes beside the share with a tie as a uniform pick.
A share of successes counts a failed run as no success, over the datasets that have an exact reference; [k failed] counts such runs. Other cells are over the runs that finished, [k] their number when it is smaller.

### E3, pooled + W λ=1, known targets, n=8: against the exact landscape, B=4096, 100 datasets

| method | reached the exact minimum | evaluations to reach it, median | final choice = truth, a tie as a uniform pick | final choice = truth, strictly | ties of the final choice | mass of π covered, median [quartiles] | covered ≥ 0.9 | largest difference from π over the edges, median: weights / frequencies / final | mean difference from π over the edges, mean: weights / frequencies / final | Brier against the truth: weights / frequencies / final | graph of the edges above 1/2 + 1e-9 = truth (weights) | largest gap between two chains, median |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| exact π | — | — | — | — | — | 1 | — | 0 | 0 | 0.0003 | 0.990 | — |
| MH uniform | 1.000 | 654.5 | 0.980 | 0.980 | 0.000 | 1.000 [1.000, 1.000] | 1.000 | 0.000 / 0.004 / 0.047 | 0.000 / 0.014 / 0.014 | 0.0003 / 0.0038 / 0.0038 | 0.990 | 0.016 |
| population MH | 1.000 | 1170.5 | 0.980 | 0.980 | 0.000 | 1.000 [1.000, 1.000] | 1.000 | 0.000 / 0.017 / 0.123 | 0.000 / 0.022 / 0.021 | 0.0003 / 0.0044 / 0.0040 | 0.990 | 0.028 |
| MH T=0.3 | 0.960 | 649.5 | 0.940 | 0.940 | 0.000 | 0.998 [0.996, 0.999] | 0.960 | 0.001 / 0.250 / 0.250 | 0.007 / 0.051 / 0.050 | 0.0076 / 0.0171 / 0.0168 | 0.950 | 1.000 |
| MH T=0.1 | 0.950 | 641 | 0.930 | 0.930 | 0.000 | 0.998 [0.995, 0.999] | 0.950 | 0.001 / 0.250 / 0.250 | 0.008 / 0.064 / 0.064 | 0.0081 / 0.0231 / 0.0231 | 0.940 | 1.000 |
| GA crossover | 0.070 | >4096 | 0.070 | 0.070 | 0.000 | 0.000 [0.000, 0.000] | 0.070 | 1.000 / — / 1.000 | 0.194 / — / 0.209 | 0.1912 / — / 0.1905 | 0.070 | — |
| GA diffusion | 0.900 | 2088 | 0.880 | 0.880 | 0.000 | 0.998 [0.990, 1.000] | 0.890 | 0.001 / — / 0.196 | 0.010 / — / 0.024 | 0.0100 / — / 0.0122 | 0.910 | — |
| greedy, restarts | 0.980 | 639.5 | 0.960 | 0.960 | 0.000 | 0.999 [0.997, 0.999] | 0.980 | 0.000 / — / 0.200 | 0.002 / — / 0.043 | 0.0019 / — / 0.0130 | 0.970 | — |
| GA crossover, copies kept | 0.060 | >4096 | 0.060 | 0.060 | 0.000 | 0.000 [0.000, 0.000] | 0.060 | 1.000 / — / 1.000 | 0.181 / — / 0.181 | 0.1787 / — / 0.1800 | 0.060 | — |
| GA diffusion, no elitism | 0.000 | >4096 | 0.000 | 0.000 | 0.000 | 0.000 [0.000, 0.000] | 0.000 | 1.000 / — / 1.000 | 0.219 / — / 0.346 | 0.2142 / — / 0.3062 | 0.000 | — |

π(G) ∝ exp(-J(G)) over the DAGs, J the loss of the criterion with its price; its edge probabilities are exact. Weights: the distinct graphs the method evaluated within B, each weighted by exp(-J); its total variation to π is 1 minus the mass covered. Frequencies: the states the chains or members kept after the burn-in, samplers only. Final: the final population (chains, members or local minima).
Differences from π are absolute, edge by edge. A dataset where the exact minimum was not reached counts as B + 1 evaluations. The row of π gives its Brier score and the share of datasets where its graph of the edges above 1/2 + 1e-9 is the truth; π gives the truth itself a mean probability of 0.888.
The graph of the edges above 1/2 keeps an edge whose probability exceeds 1/2 by more than 1e-9: the two orientations of an edge the data cannot orient have probability 1/2 each up to rounding, so an edge within 1e-9 of 1/2 is left out.
Gap between chains: the largest difference of an edge frequency between two chains (members of population MH) that kept states after the burn-in.
The final choice is the graph of the lowest loss among the distinct graphs the run evaluated, at most B. When k of them tie that loss, the loss cannot choose between them, and the choice is scored as a uniform pick among the k: it is the truth with chance 1/k when the truth is one of them, else 0, and its Hamming distance to the truth is the mean over the k. Ties: the share of the runs with k > 1.
Strictly: the k tied graphs are one graph and it is the truth, the strict share of successes beside the share with a tie as a uniform pick.
A share of successes counts a failed run as no success, over the datasets that have an exact reference; [k failed] counts such runs. Other cells are over the runs that finished, [k] their number when it is smaller.

### E3, pooled + W λ=1, known targets, n=10: against the exact landscape, B=8192, 100 datasets

| method | reached the exact minimum | evaluations to reach it, median | final choice = truth, a tie as a uniform pick | final choice = truth, strictly | ties of the final choice | mass of π covered, median [quartiles] | covered ≥ 0.9 | largest difference from π over the edges, median: weights / frequencies / final | mean difference from π over the edges, mean: weights / frequencies / final | Brier against the truth: weights / frequencies / final | graph of the edges above 1/2 + 1e-9 = truth (weights) | largest gap between two chains, median |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| exact π | — | — | — | — | — | 1 | — | 0 | 0 | 0.0002 | 0.970 | — |
| MH uniform | 1.000 | 1378 | 0.960 | 0.960 | 0.000 | 1.000 [1.000, 1.000] | 1.000 | 0.000 / 0.006 / 0.246 | 0.000 / 0.014 / 0.014 | 0.0002 / 0.0036 / 0.0034 | 0.970 | 0.022 |
| population MH | 1.000 | 2340.5 | 0.960 | 0.960 | 0.000 | 1.000 [0.999, 1.000] | 1.000 | 0.000 / 0.126 / 0.125 | 0.000 / 0.028 / 0.026 | 0.0002 / 0.0055 / 0.0050 | 0.970 | 0.074 |
| MH T=0.3 | 0.990 | 1376 | 0.950 | 0.950 | 0.000 | 0.992 [0.989, 0.997] | 0.990 | 0.002 / 0.250 / 0.250 | 0.001 / 0.048 / 0.047 | 0.0005 / 0.0149 / 0.0148 | 0.960 | 1.000 |
| MH T=0.1 | 0.960 | 1353.5 | 0.920 | 0.920 | 0.000 | 0.992 [0.987, 0.996] | 0.960 | 0.002 / 0.250 / 0.250 | 0.002 / 0.055 / 0.055 | 0.0022 / 0.0176 / 0.0176 | 0.930 | 1.000 |
| GA crossover | 0.000 | >8192 | 0.000 | 0.000 | 0.000 | 0.000 [0.000, 0.000] | 0.000 | 1.000 / — / 1.000 | 0.214 / — / 0.222 | 0.2107 / — / 0.2102 | 0.000 | — |
| GA diffusion | 0.680 | 6679 | 0.640 | 0.640 | 0.000 | 0.914 [0.022, 0.960] | 0.560 | 0.020 / — / 0.198 | 0.021 / — / 0.029 | 0.0196 / — / 0.0205 | 0.690 | — |
| greedy, restarts | 0.950 | 1526 | 0.910 | 0.910 | 0.000 | 0.994 [0.989, 0.997] | 0.950 | 0.001 / — / 0.250 | 0.004 / — / 0.046 | 0.0036 / — / 0.0155 | 0.920 | — |
| GA crossover, copies kept | 0.010 | >8192 | 0.010 | 0.010 | 0.000 | 0.000 [0.000, 0.000] | 0.010 | 1.000 / — / 1.000 | 0.220 / — / 0.221 | 0.2170 / — / 0.2192 | 0.010 | — |
| GA diffusion, no elitism | 0.000 | >8192 | 0.000 | 0.000 | 0.000 | 0.000 [0.000, 0.000] | 0.000 | 1.000 / — / 1.000 | 0.255 / — / 0.352 | 0.2526 / — / 0.3379 | 0.000 | — |

π(G) ∝ exp(-J(G)) over the DAGs, J the loss of the criterion with its price; its edge probabilities are exact. Weights: the distinct graphs the method evaluated within B, each weighted by exp(-J); its total variation to π is 1 minus the mass covered. Frequencies: the states the chains or members kept after the burn-in, samplers only. Final: the final population (chains, members or local minima).
Differences from π are absolute, edge by edge. A dataset where the exact minimum was not reached counts as B + 1 evaluations. The row of π gives its Brier score and the share of datasets where its graph of the edges above 1/2 + 1e-9 is the truth; π gives the truth itself a mean probability of 0.832.
The graph of the edges above 1/2 keeps an edge whose probability exceeds 1/2 by more than 1e-9: the two orientations of an edge the data cannot orient have probability 1/2 each up to rounding, so an edge within 1e-9 of 1/2 is left out.
Gap between chains: the largest difference of an edge frequency between two chains (members of population MH) that kept states after the burn-in.
The final choice is the graph of the lowest loss among the distinct graphs the run evaluated, at most B. When k of them tie that loss, the loss cannot choose between them, and the choice is scored as a uniform pick among the k: it is the truth with chance 1/k when the truth is one of them, else 0, and its Hamming distance to the truth is the mean over the k. Ties: the share of the runs with k > 1.
Strictly: the k tied graphs are one graph and it is the truth, the strict share of successes beside the share with a tie as a uniform pick.
A share of successes counts a failed run as no success, over the datasets that have an exact reference; [k failed] counts such runs. Other cells are over the runs that finished, [k] their number when it is smaller.

### E3, pooled + W λ=1, known targets: MH against the optimisers, reaching the exact minimum (McNemar) and the mass of π covered (Wilcoxon)

| size | pair | reached: first / second | only first : only second | McNemar p | mass covered, median: first / second | covers more: first : second | Wilcoxon p |
|---|---|---|---|---|---|---|---|
| n=5 | MH uniform against greedy, restarts | 1.00 / 1.00 | 0:0 | 1 | 1.000 / 1.000 | 24:34 | 0.31 (normal) |
| n=5 | population MH against greedy, restarts | 1.00 / 1.00 | 0:0 | 1 | 1.000 / 1.000 | 25:32 | 0.26 (normal) |
| n=8 | MH uniform against greedy, restarts | 1.00 / 0.98 | 2:0 | 0.5 | 1.000 / 0.999 | 100:0 | <1e-4 (normal) |
| n=8 | population MH against greedy, restarts | 1.00 / 0.98 | 2:0 | 0.5 | 1.000 / 0.999 | 100:0 | <1e-4 (normal) |
| n=10 | MH uniform against greedy, restarts | 1.00 / 0.95 | 5:0 | 0.062 | 1.000 / 0.994 | 100:0 | <1e-4 (normal) |
| n=10 | population MH against greedy, restarts | 1.00 / 0.95 | 5:0 | 0.062 | 1.000 / 0.994 | 100:0 | <1e-4 (normal) |

Paired by dataset, on the datasets with an exact reference. McNemar: a failed run is a miss, [a / b failed] counts them; Wilcoxon: the datasets where both ran, [k] their number when it is smaller, n/a (no pairs) where there is none, on the logarithm of the mass, which a mass that rounds to 0 keeps. Covers more: the pairs in which the first covers more : the second does, by the logarithms the test reads, equal pairs left out as by the test. p-values are two-sided, not corrected for the number of comparisons; McNemar's is exact.
Wilcoxon signed-rank: equal pairs are dropped first; p from the exact distribution of the statistic (exact) when no two absolute differences are equal and at most 50 pairs differ, otherwise from its normal approximation with the correction for ties (normal).

### E3, pooled + W λ=1, known targets: calibration against the truth, the estimate by weights against that by frequencies, and the diversity of the final population, paired by dataset (Wilcoxon)

| size | measure | pair | first / second | lower (diversity: higher): first : second | Wilcoxon p |
|---|---|---|---|---|---|
| n=5 | Brier against the truth, mean | MH uniform (frequencies) against greedy, restarts (final population) | 0.0017 / 0.0130 | 52:47 | <1e-4 (normal) |
| n=5 | Brier against the truth, mean | MH uniform (weights) against greedy, restarts (final population) | 0.0003 / 0.0130 | 53:47 | <1e-4 (normal) |
| n=5 | Brier against the truth, mean | MH uniform (frequencies) against MH T=0.3 (frequencies) | 0.0017 / 0.0094 | 26:72 | 0.45 (normal) |
| n=5 | Brier against the truth, mean | MH uniform (frequencies) against MH T=0.1 (frequencies) | 0.0017 / 0.0148 | 31:67 | 0.63 (normal) |
| n=5 | largest difference from π over the edges, median | MH uniform: weights against frequencies | 0.000 / 0.002 | 100:0 | <1e-4 (normal) |
| n=5 | largest difference from π over the edges, median | population MH: weights against frequencies | 0.000 / 0.004 | 100:0 | <1e-4 (normal) |
| n=5 | largest difference from π over the edges, median | MH T=0.3: weights against frequencies | 0.000 / 0.010 | 100:0 | <1e-4 (normal) |
| n=5 | largest difference from π over the edges, median | MH T=0.1: weights against frequencies | 0.000 / 0.011 | 100:0 | <1e-4 (normal) |
| n=8 | Brier against the truth, mean | MH uniform (frequencies) against greedy, restarts (final population) | 0.0038 / 0.0130 | 51:49 | <1e-4 (normal) |
| n=8 | Brier against the truth, mean | MH uniform (weights) against greedy, restarts (final population) | 0.0003 / 0.0130 | 58:42 | <1e-4 (normal) |
| n=8 | Brier against the truth, mean | MH uniform (frequencies) against MH T=0.3 (frequencies) | 0.0038 / 0.0171 | 55:45 | <1e-4 (normal) |
| n=8 | Brier against the truth, mean | MH uniform (frequencies) against MH T=0.1 (frequencies) | 0.0038 / 0.0231 | 63:37 | <1e-4 (normal) |
| n=8 | largest difference from π over the edges, median | MH uniform: weights against frequencies | 0.000 / 0.004 | 100:0 | <1e-4 (normal) |
| n=8 | largest difference from π over the edges, median | population MH: weights against frequencies | 0.000 / 0.017 | 100:0 | <1e-4 (normal) |
| n=8 | largest difference from π over the edges, median | MH T=0.3: weights against frequencies | 0.001 / 0.250 | 96:4 | <1e-4 (normal) |
| n=8 | largest difference from π over the edges, median | MH T=0.1: weights against frequencies | 0.001 / 0.250 | 95:5 | <1e-4 (normal) |
| n=10 | Brier against the truth, mean | MH uniform (frequencies) against greedy, restarts (final population) | 0.0036 / 0.0155 | 61:39 | <1e-4 (normal) |
| n=10 | Brier against the truth, mean | MH uniform (weights) against greedy, restarts (final population) | 0.0002 / 0.0155 | 68:32 | <1e-4 (normal) |
| n=10 | Brier against the truth, mean | MH uniform (frequencies) against MH T=0.3 (frequencies) | 0.0036 / 0.0149 | 65:35 | <1e-4 (normal) |
| n=10 | Brier against the truth, mean | MH uniform (frequencies) against MH T=0.1 (frequencies) | 0.0036 / 0.0176 | 72:28 | <1e-4 (normal) |
| n=10 | largest difference from π over the edges, median | MH uniform: weights against frequencies | 0.000 / 0.006 | 100:0 | <1e-4 (normal) |
| n=10 | largest difference from π over the edges, median | population MH: weights against frequencies | 0.000 / 0.126 | 100:0 | <1e-4 (normal) |
| n=10 | largest difference from π over the edges, median | MH T=0.3: weights against frequencies | 0.002 / 0.250 | 99:0 | <1e-4 (normal) |
| n=10 | largest difference from π over the edges, median | MH T=0.1: weights against frequencies | 0.002 / 0.250 | 96:3 | <1e-4 (normal) |

Paired by dataset, on the datasets with an exact reference on which both runs finished and both values exist, [k] their number when it is smaller, n/a (no pairs) where there is none; a cell gives the mean or the median of each side over those pairs. Lower (diversity: higher): the pairs in which the first is lower : the second is, for the diversity in which the first is higher : the second is, equal pairs left out as by the test. p-values are two-sided, not corrected for the number of comparisons.
Brier against the truth, per dataset: the mean over the ordered pairs of nodes of (estimated probability of the edge - 1 where the true graph has it, else 0)². Frequencies: the states the chains or members kept after the burn-in; weights: the distinct graphs the method evaluated within B, each weighted by exp(-J); final population: its chains, members or local minima at the end of the run. The largest difference from π, per dataset: the largest absolute difference over the edges between the estimate and the edge probabilities of π, by the weights and by the frequencies of one run.
Diversity, per dataset: the mean over the pairs of members of the final population, the one the run ended with, of the number of edges in which they differ, a reversed edge counted twice. A run stops in the round in which it reaches B, so for a run that reached B it is the population read at B; a run that the cap stopped before B has none there, and the table of the diversity after k evaluations leaves it out at B, while here its diversity is rebuilt from the edge frequencies of its final population (those of the estimate 'final') and its number of members.
Wilcoxon signed-rank: equal pairs are dropped first; p from the exact distribution of the statistic (exact) when no two absolute differences are equal and at most 50 pairs differ, otherwise from its normal approximation with the correction for ties (normal).
Pairs left out because the parts hold no such method: MH uniform (frequencies) against GA crossover, tuned (final population); MH uniform (frequencies) against GA diffusion, tuned (final population); MH uniform (weights) against GA crossover, tuned (final population); MH uniform (weights) against GA diffusion, tuned (final population); MH uniform against GA crossover, tuned; MH uniform against GA diffusion, tuned; population MH against GA crossover, tuned; population MH against GA diffusion, tuned.

### E3, pooled + W λ=1, hidden targets, n=5: against the exact landscape, B=1024, 100 datasets

| method | reached the exact minimum | evaluations to reach it, median | final choice = truth, a tie as a uniform pick | final choice = truth, strictly | ties of the final choice | mass of π covered, median [quartiles] | covered ≥ 0.9 | largest difference from π over the edges, median: weights / frequencies / final | mean difference from π over the edges, mean: weights / frequencies / final | Brier against the truth: weights / frequencies / final | graph of the edges above 1/2 + 1e-9 = truth (weights) | largest gap between two chains, median |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| exact π | — | — | — | — | — | 1 | — | 0 | 0 | 0.1157 | 0.380 | — |
| MH uniform | 0.990 | 203 | 0.470 | 0.470 | 0.000 | 0.999 [0.996, 1.000] | 0.960 | 0.001 / 0.052 / 0.300 | 0.007 / 0.053 / 0.102 | 0.1175 / 0.1152 / 0.1358 | 0.370 | 0.273 |
| population MH | 1.000 | 322 | 0.480 | 0.480 | 0.000 | 0.999 [0.996, 1.000] | 0.980 | 0.001 / 0.133 / 0.248 | 0.003 / 0.080 / 0.104 | 0.1155 / 0.1099 / 0.1170 | 0.380 | 0.147 |
| MH T=0.3 | 0.880 | 195.5 | 0.430 | 0.430 | 0.000 | 0.973 [0.793, 0.994] | 0.660 | 0.022 / 0.373 / 0.451 | 0.060 / 0.172 / 0.177 | 0.1294 / 0.1042 / 0.1088 | 0.330 | 1.000 |
| MH T=0.1 | 0.540 | 244 | 0.400 | 0.400 | 0.000 | 0.647 [0.056, 0.933] | 0.310 | 0.269 / 0.579 / 0.573 | 0.138 / 0.235 / 0.235 | 0.1344 / 0.1258 / 0.1273 | 0.270 | 1.000 |
| GA crossover | 0.220 | >1024 | 0.180 | 0.180 | 0.000 | 0.054 [0.004, 0.352] | 0.100 | 0.881 / — / 0.858 | 0.264 / — / 0.299 | 0.2609 / — / 0.2675 | 0.160 | — |
| GA diffusion | 0.660 | 628.5 | 0.340 | 0.340 | 0.000 | 0.805 [0.230, 0.973] | 0.420 | 0.152 / — / 0.378 | 0.138 / — / 0.180 | 0.1883 / — / 0.1914 | 0.260 | — |
| greedy, restarts | 0.750 | 213 | 0.430 | 0.430 | 0.000 | 0.913 [0.618, 0.987] | 0.530 | 0.066 / — / 0.521 | 0.072 / — / 0.227 | 0.1278 / — / 0.1251 | 0.330 | — |
| GA crossover, copies kept | 0.120 | >1024 | 0.060 | 0.060 | 0.000 | 0.004 [0.000, 0.050] | 0.010 | 0.972 / — / 0.980 | 0.336 / — / 0.350 | 0.3482 / — / 0.3650 | 0.050 | — |
| GA diffusion, no elitism | 0.420 | >1024 | 0.320 | 0.320 | 0.000 | 0.322 [0.098, 0.719] | 0.110 | 0.527 / — / 0.968 | 0.184 / — / 0.356 | 0.1928 / — / 0.3317 | 0.260 | — |

π(G) ∝ exp(-J(G)) over the DAGs, J the loss of the criterion with its price; its edge probabilities are exact. Weights: the distinct graphs the method evaluated within B, each weighted by exp(-J); its total variation to π is 1 minus the mass covered. Frequencies: the states the chains or members kept after the burn-in, samplers only. Final: the final population (chains, members or local minima).
Differences from π are absolute, edge by edge. A dataset where the exact minimum was not reached counts as B + 1 evaluations. The row of π gives its Brier score and the share of datasets where its graph of the edges above 1/2 + 1e-9 is the truth; π gives the truth itself a mean probability of 0.235.
The graph of the edges above 1/2 keeps an edge whose probability exceeds 1/2 by more than 1e-9: the two orientations of an edge the data cannot orient have probability 1/2 each up to rounding, so an edge within 1e-9 of 1/2 is left out.
Gap between chains: the largest difference of an edge frequency between two chains (members of population MH) that kept states after the burn-in.
The final choice is the graph of the lowest loss among the distinct graphs the run evaluated, at most B. When k of them tie that loss, the loss cannot choose between them, and the choice is scored as a uniform pick among the k: it is the truth with chance 1/k when the truth is one of them, else 0, and its Hamming distance to the truth is the mean over the k. Ties: the share of the runs with k > 1.
Strictly: the k tied graphs are one graph and it is the truth, the strict share of successes beside the share with a tie as a uniform pick.
A share of successes counts a failed run as no success, over the datasets that have an exact reference; [k failed] counts such runs. Other cells are over the runs that finished, [k] their number when it is smaller.

### E3, pooled + W λ=1, hidden targets, n=8: against the exact landscape, B=4096, 100 datasets

| method | reached the exact minimum | evaluations to reach it, median | final choice = truth, a tie as a uniform pick | final choice = truth, strictly | ties of the final choice | mass of π covered, median [quartiles] | covered ≥ 0.9 | largest difference from π over the edges, median: weights / frequencies / final | mean difference from π over the edges, mean: weights / frequencies / final | Brier against the truth: weights / frequencies / final | graph of the edges above 1/2 + 1e-9 = truth (weights) | largest gap between two chains, median |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| exact π | — | — | — | — | — | 1 | — | 0 | 0 | 0.0277 | 0.520 | — |
| MH uniform | 0.680 | 2711 | 0.580 | 0.580 | 0.000 | 0.940 [0.177, 0.985] | 0.580 | 0.032 / 0.552 / 0.533 | 0.052 / 0.161 / 0.157 | 0.0538 / 0.0925 / 0.0937 | 0.470 | 1.000 |
| population MH | 0.640 | 3217.5 | 0.520 | 0.520 | 0.000 | 0.861 [0.075, 0.977] | 0.480 | 0.081 / 0.623 / 0.616 | 0.052 / 0.201 / 0.187 | 0.0553 / 0.1043 / 0.0974 | 0.410 | 0.869 |
| MH T=0.3 | 0.260 | >4096 | 0.180 | 0.180 | 0.000 | 0.000 [0.000, 0.528] | 0.200 | 0.900 / 0.744 / 0.748 | 0.125 / 0.210 / 0.206 | 0.1089 / 0.1198 / 0.1202 | 0.160 | 1.000 |
| MH T=0.1 | 0.060 | >4096 | 0.050 | 0.050 | 0.000 | 0.000 [0.000, 0.001] | 0.040 | 0.991 / 0.750 / 0.750 | 0.174 / 0.243 / 0.242 | 0.1505 / 0.1386 / 0.1399 | 0.040 | 1.000 |
| GA crossover | 0.000 | >4096 | 0.000 | 0.000 | 0.000 | 0.000 [0.000, 0.000] | 0.000 | 1.000 / — / 1.000 | 0.301 / — / 0.312 | 0.2936 / — / 0.2917 | 0.000 | — |
| GA diffusion | 0.030 | >4096 | 0.040 | 0.040 | 0.000 | 0.000 [0.000, 0.000] | 0.020 | 1.000 / — / 1.000 | 0.242 / — / 0.249 | 0.2314 / — / 0.2330 | 0.040 | — |
| greedy, restarts | 0.410 | >4096 | 0.350 | 0.350 | 0.000 | 0.073 [0.000, 0.713] | 0.110 | 0.746 / — / 0.667 | 0.092 / — / 0.210 | 0.0753 / — / 0.1067 | 0.320 | — |
| GA crossover, copies kept | 0.020 | >4096 | 0.030 | 0.030 | 0.000 | 0.000 [0.000, 0.000] | 0.010 | 1.000 / — / 1.000 | 0.308 / — / 0.308 | 0.3037 / — / 0.3077 | 0.030 | — |
| GA diffusion, no elitism | 0.000 | >4096 | 0.000 | 0.000 | 0.000 | 0.000 [0.000, 0.000] | 0.000 | 1.000 / — / 1.000 | 0.326 / — / 0.378 | 0.3121 / — / 0.3376 | 0.000 | — |

π(G) ∝ exp(-J(G)) over the DAGs, J the loss of the criterion with its price; its edge probabilities are exact. Weights: the distinct graphs the method evaluated within B, each weighted by exp(-J); its total variation to π is 1 minus the mass covered. Frequencies: the states the chains or members kept after the burn-in, samplers only. Final: the final population (chains, members or local minima).
Differences from π are absolute, edge by edge. A dataset where the exact minimum was not reached counts as B + 1 evaluations. The row of π gives its Brier score and the share of datasets where its graph of the edges above 1/2 + 1e-9 is the truth; π gives the truth itself a mean probability of 0.267.
The graph of the edges above 1/2 keeps an edge whose probability exceeds 1/2 by more than 1e-9: the two orientations of an edge the data cannot orient have probability 1/2 each up to rounding, so an edge within 1e-9 of 1/2 is left out.
Gap between chains: the largest difference of an edge frequency between two chains (members of population MH) that kept states after the burn-in.
The final choice is the graph of the lowest loss among the distinct graphs the run evaluated, at most B. When k of them tie that loss, the loss cannot choose between them, and the choice is scored as a uniform pick among the k: it is the truth with chance 1/k when the truth is one of them, else 0, and its Hamming distance to the truth is the mean over the k. Ties: the share of the runs with k > 1.
Strictly: the k tied graphs are one graph and it is the truth, the strict share of successes beside the share with a tie as a uniform pick.
A share of successes counts a failed run as no success, over the datasets that have an exact reference; [k failed] counts such runs. Other cells are over the runs that finished, [k] their number when it is smaller.

### E3, pooled + W λ=1, hidden targets, n=10: against the exact landscape, B=8192, 100 datasets

| method | reached the exact minimum | evaluations to reach it, median | final choice = truth, a tie as a uniform pick | final choice = truth, strictly | ties of the final choice | mass of π covered, median [quartiles] | covered ≥ 0.9 | largest difference from π over the edges, median: weights / frequencies / final | mean difference from π over the edges, mean: weights / frequencies / final | Brier against the truth: weights / frequencies / final | graph of the edges above 1/2 + 1e-9 = truth (weights) | largest gap between two chains, median |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| exact π | — | — | — | — | — | 1 | — | 0 | 0 | 0.0138 | 0.580 | — |
| MH uniform | 0.490 | >8192 | 0.400 | 0.400 | 0.000 | 0.513 [0.000, 0.948] | 0.370 | 0.362 / 0.711 / 0.743 | 0.062 / 0.163 / 0.153 | 0.0605 / 0.0840 / 0.0821 | 0.320 | 1.000 |
| population MH | 0.430 | >8192 | 0.360 | 0.360 | 0.000 | 0.032 [0.000, 0.863] | 0.220 | 0.747 / 0.694 / 0.625 | 0.071 / 0.202 / 0.192 | 0.0675 / 0.0977 / 0.0926 | 0.250 | 1.000 |
| MH T=0.3 | 0.120 | >8192 | 0.090 | 0.090 | 0.000 | 0.000 [0.000, 0.000] | 0.090 | 0.999 / 0.759 / 0.750 | 0.128 / 0.207 / 0.206 | 0.1185 / 0.1124 / 0.1132 | 0.090 | 1.000 |
| MH T=0.1 | 0.040 | >8192 | 0.030 | 0.030 | 0.000 | 0.000 [0.000, 0.000] | 0.020 | 0.999 / 0.804 / 0.862 | 0.165 / 0.227 / 0.226 | 0.1520 / 0.1244 / 0.1256 | 0.020 | 1.000 |
| GA crossover | 0.000 | >8192 | 0.000 | 0.000 | 0.000 | 0.000 [0.000, 0.000] | 0.000 | 1.000 / — / 1.000 | 0.282 / — / 0.289 | 0.2764 / — / 0.2759 | 0.000 | — |
| GA diffusion | 0.000 | >8192 | 0.000 | 0.000 | 0.000 | 0.000 [0.000, 0.000] | 0.000 | 1.000 / — / 1.000 | 0.256 / — / 0.260 | 0.2470 / — / 0.2468 | 0.000 | — |
| greedy, restarts | 0.320 | >8192 | 0.280 | 0.280 | 0.000 | 0.000 [0.000, 0.498] | 0.020 | 0.993 / — / 0.800 | 0.088 / — / 0.199 | 0.0743 / — / 0.0991 | 0.260 | — |
| GA crossover, copies kept | 0.000 | >8192 | 0.000 | 0.000 | 0.000 | 0.000 [0.000, 0.000] | 0.000 | 1.000 / — / 1.000 | 0.275 / — / 0.275 | 0.2689 / — / 0.2722 | 0.000 | — |
| GA diffusion, no elitism | 0.000 | >8192 | 0.000 | 0.000 | 0.000 | 0.000 [0.000, 0.000] | 0.000 | 1.000 / — / 1.000 | 0.366 / — / 0.365 | 0.3607 / — / 0.3472 | 0.000 | — |

π(G) ∝ exp(-J(G)) over the DAGs, J the loss of the criterion with its price; its edge probabilities are exact. Weights: the distinct graphs the method evaluated within B, each weighted by exp(-J); its total variation to π is 1 minus the mass covered. Frequencies: the states the chains or members kept after the burn-in, samplers only. Final: the final population (chains, members or local minima).
Differences from π are absolute, edge by edge. A dataset where the exact minimum was not reached counts as B + 1 evaluations. The row of π gives its Brier score and the share of datasets where its graph of the edges above 1/2 + 1e-9 is the truth; π gives the truth itself a mean probability of 0.235.
The graph of the edges above 1/2 keeps an edge whose probability exceeds 1/2 by more than 1e-9: the two orientations of an edge the data cannot orient have probability 1/2 each up to rounding, so an edge within 1e-9 of 1/2 is left out.
Gap between chains: the largest difference of an edge frequency between two chains (members of population MH) that kept states after the burn-in.
The final choice is the graph of the lowest loss among the distinct graphs the run evaluated, at most B. When k of them tie that loss, the loss cannot choose between them, and the choice is scored as a uniform pick among the k: it is the truth with chance 1/k when the truth is one of them, else 0, and its Hamming distance to the truth is the mean over the k. Ties: the share of the runs with k > 1.
Strictly: the k tied graphs are one graph and it is the truth, the strict share of successes beside the share with a tie as a uniform pick.
A share of successes counts a failed run as no success, over the datasets that have an exact reference; [k failed] counts such runs. Other cells are over the runs that finished, [k] their number when it is smaller.

### E3, pooled + W λ=1, hidden targets: MH against the optimisers, reaching the exact minimum (McNemar) and the mass of π covered (Wilcoxon)

| size | pair | reached: first / second | only first : only second | McNemar p | mass covered, median: first / second | covers more: first : second | Wilcoxon p |
|---|---|---|---|---|---|---|---|
| n=5 | MH uniform against greedy, restarts | 0.99 / 0.75 | 25:1 | <1e-4 | 0.999 / 0.913 | 95:5 | <1e-4 (normal) |
| n=5 | population MH against greedy, restarts | 1.00 / 0.75 | 25:0 | <1e-4 | 0.999 / 0.913 | 97:3 | <1e-4 (normal) |
| n=8 | MH uniform against greedy, restarts | 0.68 / 0.41 | 36:9 | <1e-4 | 0.940 / 0.073 | 84:16 | <1e-4 (normal) |
| n=8 | population MH against greedy, restarts | 0.64 / 0.41 | 31:8 | 0.00029 | 0.861 / 0.073 | 85:15 | <1e-4 (normal) |
| n=10 | MH uniform against greedy, restarts | 0.49 / 0.32 | 31:14 | 0.016 | 0.513 / 0.000 | 77:23 | <1e-4 (normal) |
| n=10 | population MH against greedy, restarts | 0.43 / 0.32 | 24:13 | 0.099 | 0.032 / 0.000 | 66:34 | 0.021 (normal) |

Paired by dataset, on the datasets with an exact reference. McNemar: a failed run is a miss, [a / b failed] counts them; Wilcoxon: the datasets where both ran, [k] their number when it is smaller, n/a (no pairs) where there is none, on the logarithm of the mass, which a mass that rounds to 0 keeps. Covers more: the pairs in which the first covers more : the second does, by the logarithms the test reads, equal pairs left out as by the test. p-values are two-sided, not corrected for the number of comparisons; McNemar's is exact.
Wilcoxon signed-rank: equal pairs are dropped first; p from the exact distribution of the statistic (exact) when no two absolute differences are equal and at most 50 pairs differ, otherwise from its normal approximation with the correction for ties (normal).

### E3, pooled + W λ=1, hidden targets: calibration against the truth, the estimate by weights against that by frequencies, and the diversity of the final population, paired by dataset (Wilcoxon)

| size | measure | pair | first / second | lower (diversity: higher): first : second | Wilcoxon p |
|---|---|---|---|---|---|
| n=5 | Brier against the truth, mean | MH uniform (frequencies) against greedy, restarts (final population) | 0.1152 / 0.1251 | 58:42 | 0.096 (normal) |
| n=5 | Brier against the truth, mean | MH uniform (weights) against greedy, restarts (final population) | 0.1175 / 0.1251 | 60:40 | 0.1 (normal) |
| n=5 | Brier against the truth, mean | MH uniform (frequencies) against MH T=0.3 (frequencies) | 0.1152 / 0.1042 | 50:50 | 0.59 (normal) |
| n=5 | Brier against the truth, mean | MH uniform (frequencies) against MH T=0.1 (frequencies) | 0.1152 / 0.1258 | 50:50 | 0.28 (normal) |
| n=5 | largest difference from π over the edges, median | MH uniform: weights against frequencies | 0.001 / 0.052 | 99:1 | <1e-4 (normal) |
| n=5 | largest difference from π over the edges, median | population MH: weights against frequencies | 0.001 / 0.133 | 100:0 | <1e-4 (normal) |
| n=5 | largest difference from π over the edges, median | MH T=0.3: weights against frequencies | 0.022 / 0.373 | 91:9 | <1e-4 (normal) |
| n=5 | largest difference from π over the edges, median | MH T=0.1: weights against frequencies | 0.269 / 0.579 | 76:24 | <1e-4 (normal) |
| n=8 | Brier against the truth, mean | MH uniform (frequencies) against greedy, restarts (final population) | 0.0925 / 0.1067 | 65:35 | 0.0019 (normal) |
| n=8 | Brier against the truth, mean | MH uniform (weights) against greedy, restarts (final population) | 0.0538 / 0.1067 | 84:16 | <1e-4 (normal) |
| n=8 | Brier against the truth, mean | MH uniform (frequencies) against MH T=0.3 (frequencies) | 0.0925 / 0.1198 | 75:25 | <1e-4 (normal) |
| n=8 | Brier against the truth, mean | MH uniform (frequencies) against MH T=0.1 (frequencies) | 0.0925 / 0.1386 | 85:15 | <1e-4 (normal) |
| n=8 | largest difference from π over the edges, median | MH uniform: weights against frequencies | 0.032 / 0.552 | 76:24 | <1e-4 (normal) |
| n=8 | largest difference from π over the edges, median | population MH: weights against frequencies | 0.081 / 0.623 | 71:29 | <1e-4 (normal) |
| n=8 | largest difference from π over the edges, median | MH T=0.3: weights against frequencies | 0.900 / 0.744 | 43:56 | 0.99 (normal) |
| n=8 | largest difference from π over the edges, median | MH T=0.1: weights against frequencies | 0.991 / 0.750 | 30:69 | <1e-4 (normal) |
| n=10 | Brier against the truth, mean | MH uniform (frequencies) against greedy, restarts (final population) | 0.0840 / 0.0991 | 66:34 | <1e-4 (normal) |
| n=10 | Brier against the truth, mean | MH uniform (weights) against greedy, restarts (final population) | 0.0605 / 0.0991 | 81:19 | <1e-4 (normal) |
| n=10 | Brier against the truth, mean | MH uniform (frequencies) against MH T=0.3 (frequencies) | 0.0840 / 0.1124 | 82:18 | <1e-4 (normal) |
| n=10 | Brier against the truth, mean | MH uniform (frequencies) against MH T=0.1 (frequencies) | 0.0840 / 0.1244 | 85:15 | <1e-4 (normal) |
| n=10 | largest difference from π over the edges, median | MH uniform: weights against frequencies | 0.362 / 0.711 | 59:41 | <1e-4 (normal) |
| n=10 | largest difference from π over the edges, median | population MH: weights against frequencies | 0.747 / 0.694 | 47:53 | 0.009 (normal) |
| n=10 | largest difference from π over the edges, median | MH T=0.3: weights against frequencies | 0.999 / 0.759 | 27:71 | 0.0001 (normal) |
| n=10 | largest difference from π over the edges, median | MH T=0.1: weights against frequencies | 0.999 / 0.804 | 23:76 | <1e-4 (normal) |

Paired by dataset, on the datasets with an exact reference on which both runs finished and both values exist, [k] their number when it is smaller, n/a (no pairs) where there is none; a cell gives the mean or the median of each side over those pairs. Lower (diversity: higher): the pairs in which the first is lower : the second is, for the diversity in which the first is higher : the second is, equal pairs left out as by the test. p-values are two-sided, not corrected for the number of comparisons.
Brier against the truth, per dataset: the mean over the ordered pairs of nodes of (estimated probability of the edge - 1 where the true graph has it, else 0)². Frequencies: the states the chains or members kept after the burn-in; weights: the distinct graphs the method evaluated within B, each weighted by exp(-J); final population: its chains, members or local minima at the end of the run. The largest difference from π, per dataset: the largest absolute difference over the edges between the estimate and the edge probabilities of π, by the weights and by the frequencies of one run.
Diversity, per dataset: the mean over the pairs of members of the final population, the one the run ended with, of the number of edges in which they differ, a reversed edge counted twice. A run stops in the round in which it reaches B, so for a run that reached B it is the population read at B; a run that the cap stopped before B has none there, and the table of the diversity after k evaluations leaves it out at B, while here its diversity is rebuilt from the edge frequencies of its final population (those of the estimate 'final') and its number of members.
Wilcoxon signed-rank: equal pairs are dropped first; p from the exact distribution of the statistic (exact) when no two absolute differences are equal and at most 50 pairs differ, otherwise from its normal approximation with the correction for ties (normal).
Pairs left out because the parts hold no such method: MH uniform (frequencies) against GA crossover, tuned (final population); MH uniform (frequencies) against GA diffusion, tuned (final population); MH uniform (weights) against GA crossover, tuned (final population); MH uniform (weights) against GA diffusion, tuned (final population); MH uniform against GA crossover, tuned; MH uniform against GA diffusion, tuned; population MH against GA crossover, tuned; population MH against GA diffusion, tuned.

### E3, pooled + W λ=1, known targets: the exact minimum is reached within the budget (share)

| method | n=5 | n=8 | n=10 |
|---|---|---|---|
| MH uniform | 1.000 | 1.000 | 1.000 |
| population MH | 1.000 | 1.000 | 1.000 |
| MH T=0.3 | 1.000 | 0.960 | 0.990 |
| MH T=0.1 | 1.000 | 0.950 | 0.960 |
| GA crossover | 0.800 | 0.070 | 0.000 |
| GA diffusion | 1.000 | 0.900 | 0.680 |
| greedy, restarts | 1.000 | 0.980 | 0.950 |
| GA crossover, copies kept | 0.600 | 0.060 | 0.010 |
| GA diffusion, no elitism | 0.990 | 0.000 | 0.000 |

Budgets: n=5: B=1024, 100 datasets, n=8: B=4096, 100 datasets, n=10: B=8192, 100 datasets.
The exact minimum is the least loss of the criterion with its price over every DAG, from its table of local scores.
A share of successes counts a failed run as no success, over the datasets that have an exact reference; [k failed] counts such runs. Other cells are over the runs that finished, [k] their number when it is smaller.

### E3, pooled + W λ=1, known targets: evaluations to the first hit of the exact minimum, median [Wilcoxon p against MH uniform]

| method | n=5 | n=8 | n=10 |
|---|---|---|---|
| MH uniform | 118 | 654.5 | 1378 |
| population MH | 200 [p=<1e-4 (normal)] | 1170.5 [p=<1e-4 (normal)] | 2340.5 [p=<1e-4 (normal)] |
| MH T=0.3 | 119 [p=0.74 (normal)] | 649.5 [p=0.091 (normal)] | 1376 [p=0.19 (normal)] |
| MH T=0.1 | 119.5 [p=0.7 (normal)] | 641 [p=0.28 (normal)] | 1353.5 [p=0.25 (normal)] |
| GA crossover | 299 [p=<1e-4 (normal)] | >4096 [p=<1e-4 (normal)] | >8192 [p=<1e-4 (normal)] |
| GA diffusion | 151 [p=<1e-4 (normal)] | 2088 [p=<1e-4 (normal)] | 6679 [p=<1e-4 (normal)] |
| greedy, restarts | 133 [p=0.00097 (normal)] | 639.5 [p=0.31 (normal)] | 1526 [p=0.038 (normal)] |
| GA crossover, copies kept | 261.5 [p=<1e-4 (normal)] | >4096 [p=<1e-4 (normal)] | >8192 [p=<1e-4 (normal)] |
| GA diffusion, no elitism | 171.5 [p=<1e-4 (normal)] | >4096 [p=<1e-4 (normal)] | >8192 [p=<1e-4 (normal)] |

Budgets: n=5: B=1024, 100 datasets, n=8: B=4096, 100 datasets, n=10: B=8192, 100 datasets.
A dataset where the exact minimum was not reached counts as B + 1 evaluations. The median is over the runs that finished, [k] their number when it is smaller; the test pairs the datasets where both the method and MH uniform ran, "k pairs" their number when it is smaller than the runs behind the median. Pairs where both count B + 1 are equal and drop out of the test, as do other equal pairs.
Wilcoxon signed-rank: equal pairs are dropped first; p from the exact distribution of the statistic (exact) when no two absolute differences are equal and at most 50 pairs differ, otherwise from its normal approximation with the correction for ties (normal).

### E3, pooled + W λ=1, known targets: local computations up to the first hit, median over the datasets with a hit [their number]

| method | n=5 | n=8 | n=10 |
|---|---|---|---|
| MH uniform | 112 [100] | 594 [100] | 1212 [100] |
| population MH | 137 [100] | 882 [100] | 1911 [100] |
| MH T=0.3 | 112 [100] | 589 [96] | 1168 [99] |
| MH T=0.1 | 113 [100] | 576 [95] | 1155 [96] |
| GA crossover | 133 [80] | 654 [7] | n/a |
| GA diffusion | 105 [100] | 751 [90] | 2251 [68] |
| greedy, restarts | 81 [100] | 247 [98] | 434 [95] |
| GA crossover, copies kept | 129 [60] | 623 [6] | 1192 [1] |
| GA diffusion, no elitism | 111 [99] | n/a | n/a |

Budgets: n=5: B=1024, 100 datasets, n=8: B=4096, 100 datasets, n=10: B=8192, 100 datasets.
Local computations are fits and instability evaluations (DagScorer.computation_count) of the method's own scorer.

### E3, pooled + W λ=1, known targets: the final choice (the lowest loss among the graphs the run evaluated, at most B) is the truth: a tie among k graphs scored as a uniform pick, strictly, and against MH uniform

| method | n=5: a tie as a uniform pick | n=5: strictly | n=5: against MH uniform | n=8: a tie as a uniform pick | n=8: strictly | n=8: against MH uniform | n=10: a tie as a uniform pick | n=10: strictly | n=10: against MH uniform |
|---|---|---|---|---|---|---|---|---|---|
| MH uniform | 0.990 | 0.990 | — | 0.980 | 0.980 | — | 0.960 | 0.960 | — |
| population MH | 0.990 | 0.990 | 0:0 p=1 | 0.980 | 0.980 | 0:0 p=1 | 0.960 | 0.960 | 0:0 p=1 |
| MH T=0.3 | 0.990 | 0.990 | 0:0 p=1 | 0.940 | 0.940 | 0:4 p=0.12 | 0.950 | 0.950 | 0:1 p=1 |
| MH T=0.1 | 0.990 | 0.990 | 0:0 p=1 | 0.930 | 0.930 | 0:5 p=0.062 | 0.920 | 0.920 | 0:4 p=0.12 |
| GA crossover | 0.790 | 0.790 | 0:20 p=<1e-4 | 0.070 | 0.070 | 0:91 p=<1e-4 | 0.000 | 0.000 | 0:96 p=<1e-4 |
| GA diffusion | 0.990 | 0.990 | 0:0 p=1 | 0.880 | 0.880 | 0:10 p=0.002 | 0.640 | 0.640 | 0:32 p=<1e-4 |
| greedy, restarts | 0.990 | 0.990 | 0:0 p=1 | 0.960 | 0.960 | 0:2 p=0.5 | 0.910 | 0.910 | 0:5 p=0.062 |
| GA crossover, copies kept | 0.590 | 0.590 | 0:40 p=<1e-4 | 0.060 | 0.060 | 0:92 p=<1e-4 | 0.010 | 0.010 | 0:95 p=<1e-4 |
| GA diffusion, no elitism | 0.980 | 0.980 | 0:1 p=1 | 0.000 | 0.000 | 0:98 p=<1e-4 | 0.000 | 0.000 | 0:96 p=<1e-4 |

Budgets: n=5: B=1024, 100 datasets, n=8: B=4096, 100 datasets, n=10: B=8192, 100 datasets.
The final choice is the graph of the lowest loss among the distinct graphs the run evaluated, at most B. When k of them tie that loss, the loss cannot choose between them, and the choice is scored as a uniform pick among the k: it is the truth with chance 1/k when the truth is one of them, else 0, and its Hamming distance to the truth is the mean over the k. Ties: the share of the runs with k > 1.
Strictly: the k tied graphs are one graph and it is the truth, the strict share of successes beside the share with a tie as a uniform pick.
Against MH uniform: where both successes are 0 or 1 on every dataset with an exact reference, McNemar, a:b = datasets where only the method's choice is the truth : only that of MH uniform is, a failed run a miss, [a / b failed] the failed runs of each side; otherwise a success is fractional on some dataset, and the cell is the mean success of the method vs MH uniform with the signed-rank test on the datasets where both finished, [k] their number when it is smaller. p-values are two-sided and not corrected for the number of comparisons.
Wilcoxon signed-rank: equal pairs are dropped first; p from the exact distribution of the statistic (exact) when no two absolute differences are equal and at most 50 pairs differ, otherwise from its normal approximation with the correction for ties (normal).
A share of successes counts a failed run as no success, over the datasets that have an exact reference; [k failed] counts such runs. Other cells are over the runs that finished, [k] their number when it is smaller.

### E3, pooled + W λ=1, known targets: structural Hamming distance of the final choice to the truth, mean, a tie among k graphs scored as a uniform pick

| method | n=5 | n=8 | n=10 |
|---|---|---|---|
| MH uniform | 0.01 | 0.02 | 0.04 |
| population MH | 0.01 | 0.02 | 0.04 |
| MH T=0.3 | 0.01 | 0.32 | 0.07 |
| MH T=0.1 | 0.01 | 0.36 | 0.18 |
| GA crossover | 0.47 | 7.42 | 13.86 |
| GA diffusion | 0.01 | 0.42 | 1.53 |
| greedy, restarts | 0.01 | 0.08 | 0.29 |
| GA crossover, copies kept | 0.83 | 6.84 | 14.27 |
| GA diffusion, no elitism | 0.03 | 11.21 | 21.22 |

Budgets: n=5: B=1024, 100 datasets, n=8: B=4096, 100 datasets, n=10: B=8192, 100 datasets.
The final choice is the graph of the lowest loss among the distinct graphs the run evaluated, at most B. When k of them tie that loss, the loss cannot choose between them, and the choice is scored as a uniform pick among the k: it is the truth with chance 1/k when the truth is one of them, else 0, and its Hamming distance to the truth is the mean over the k. Ties: the share of the runs with k > 1.
A share of successes counts a failed run as no success, over the datasets that have an exact reference; [k failed] counts such runs. Other cells are over the runs that finished, [k] their number when it is smaller.

### E3, pooled + W λ=1, known targets: the final choice is a tie: share of the runs in which k > 1 distinct evaluated graphs share the lowest loss

| method | n=5 | n=8 | n=10 |
|---|---|---|---|
| MH uniform | 0.000 | 0.000 | 0.000 |
| population MH | 0.000 | 0.000 | 0.000 |
| MH T=0.3 | 0.000 | 0.000 | 0.000 |
| MH T=0.1 | 0.000 | 0.000 | 0.000 |
| GA crossover | 0.000 | 0.000 | 0.000 |
| GA diffusion | 0.000 | 0.000 | 0.000 |
| greedy, restarts | 0.000 | 0.000 | 0.000 |
| GA crossover, copies kept | 0.000 | 0.000 | 0.000 |
| GA diffusion, no elitism | 0.000 | 0.000 | 0.000 |

Budgets: n=5: B=1024, 100 datasets, n=8: B=4096, 100 datasets, n=10: B=8192, 100 datasets.
The final choice is the graph of the lowest loss among the distinct graphs the run evaluated, at most B. When k of them tie that loss, the loss cannot choose between them, and the choice is scored as a uniform pick among the k: it is the truth with chance 1/k when the truth is one of them, else 0, and its Hamming distance to the truth is the mean over the k. Ties: the share of the runs with k > 1.
A share of successes counts a failed run as no success, over the datasets that have an exact reference; [k failed] counts such runs. Other cells are over the runs that finished, [k] their number when it is smaller.

### E3, pooled + W λ=1, known targets: calibration of the sampled edge frequencies against the true edges, Brier / expected calibration error

| method | n=5 | n=8 | n=10 |
|---|---|---|---|
| MH uniform | 0.0017 / 0.0061 | 0.0038 / 0.0143 | 0.0036 / 0.0142 |
| population MH | 0.0033 / 0.0172 | 0.0044 / 0.0225 | 0.0055 / 0.0280 |
| MH T=0.3 | 0.0094 / 0.0191 | 0.0171 / 0.0342 | 0.0149 / 0.0355 |
| MH T=0.1 | 0.0148 / 0.0136 | 0.0231 / 0.0362 | 0.0176 / 0.0403 |
| GA crossover | — | — | — |
| GA diffusion | — | — | — |
| greedy, restarts | — | — | — |
| GA crossover, copies kept | — | — | — |
| GA diffusion, no elitism | — | — | — |

Budgets: n=5: B=1024, 100 datasets, n=8: B=4096, 100 datasets, n=10: B=8192, 100 datasets.
A share of successes counts a failed run as no success, over the datasets that have an exact reference; [k failed] counts such runs. Other cells are over the runs that finished, [k] their number when it is smaller.

### E3, pooled + W λ=1, known targets: calibration of the edge frequencies of the final population (chains, members or local minima), Brier / expected calibration error

| method | n=5 | n=8 | n=10 |
|---|---|---|---|
| MH uniform | 0.0017 / 0.0054 | 0.0038 / 0.0125 | 0.0034 / 0.0124 |
| population MH | 0.0028 / 0.0149 | 0.0040 / 0.0200 | 0.0050 / 0.0245 |
| MH T=0.3 | 0.0085 / 0.0168 | 0.0168 / 0.0331 | 0.0148 / 0.0354 |
| MH T=0.1 | 0.0148 / 0.0131 | 0.0231 / 0.0361 | 0.0176 / 0.0403 |
| GA crossover | 0.0713 / 0.0948 | 0.1905 / 0.1833 | 0.2102 / 0.2077 |
| GA diffusion | 0.0150 / 0.0429 | 0.0122 / 0.0230 | 0.0205 / 0.0285 |
| greedy, restarts | 0.0130 / 0.0290 | 0.0130 / 0.0303 | 0.0155 / 0.0341 |
| GA crossover, copies kept | 0.0695 / 0.0695 | 0.1800 / 0.1800 | 0.2192 / 0.2192 |
| GA diffusion, no elitism | 0.1038 / 0.0890 | 0.3062 / 0.3020 | 0.3379 / 0.3401 |

Budgets: n=5: B=1024, 100 datasets, n=8: B=4096, 100 datasets, n=10: B=8192, 100 datasets.
A share of successes counts a failed run as no success, over the datasets that have an exact reference; [k failed] counts such runs. Other cells are over the runs that finished, [k] their number when it is smaller.

### E3, pooled + W λ=1, known targets, n=5: the best loss after k evaluations reaches the exact minimum (share)

| method | 16 | 32 | 64 | 128 | 256 | 512 | 1024 |
|---|---|---|---|---|---|---|---|
| MH uniform | 0.000 | 0.020 | 0.030 | 0.640 | 1.000 | 1.000 | 1.000 |
| population MH | 0.000 | 0.000 | 0.000 | 0.120 | 0.850 | 1.000 | 1.000 |
| MH T=0.3 | 0.000 | 0.020 | 0.050 | 0.630 | 1.000 | 1.000 | 1.000 |
| MH T=0.1 | 0.000 | 0.020 | 0.050 | 0.620 | 1.000 | 1.000 | 1.000 |
| GA crossover | 0.000 | 0.000 | 0.010 | 0.090 | 0.430 | 0.780 | 0.800 |
| GA diffusion | 0.000 | 0.000 | 0.130 | 0.420 | 0.850 | 1.000 | 1.000 |
| greedy, restarts | 0.000 | 0.000 | 0.020 | 0.460 | 0.930 | 0.990 | 1.000 |
| GA crossover, copies kept | 0.000 | 0.000 | 0.000 | 0.060 | 0.460 | 0.600 | 0.600 |
| GA diffusion, no elitism | 0.000 | 0.000 | 0.060 | 0.310 | 0.690 | 0.960 | 0.990 |

The truth is an exact minimiser on 0.990 of the datasets and the unique one on 0.990.
A share of successes counts a failed run as no success, over the datasets that have an exact reference; [k failed] counts such runs. Other cells are over the runs that finished, [k] their number when it is smaller.

### E3, pooled + W λ=1, known targets, n=5: mass of π on the graphs evaluated after k evaluations, median [quartiles]

| method | 16 | 32 | 64 | 128 | 256 | 512 | 1024 |
|---|---|---|---|---|---|---|---|
| MH uniform | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.993 [0.000, 1.000] | 1.000 [1.000, 1.000] | 1.000 [1.000, 1.000] | 1.000 [1.000, 1.000] |
| population MH | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.999 [0.991, 1.000] | 1.000 [1.000, 1.000] | 1.000 [1.000, 1.000] |
| MH T=0.3 | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.994 [0.000, 1.000] | 1.000 [1.000, 1.000] | 1.000 [1.000, 1.000] | 1.000 [1.000, 1.000] |
| MH T=0.1 | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.992 [0.000, 1.000] | 1.000 [1.000, 1.000] | 1.000 [1.000, 1.000] | 1.000 [1.000, 1.000] |
| GA crossover | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.997] | 1.000 [1.000, 1.000] | 1.000 [1.000, 1.000] |
| GA diffusion | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.001 [0.000, 1.000] | 1.000 [1.000, 1.000] | 1.000 [1.000, 1.000] | 1.000 [1.000, 1.000] |
| greedy, restarts | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 1.000] | 1.000 [1.000, 1.000] | 1.000 [1.000, 1.000] | 1.000 [1.000, 1.000] |
| GA crossover, copies kept | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.005 [0.000, 1.000] | 1.000 [0.000, 1.000] | 1.000 [0.000, 1.000] |
| GA diffusion, no elitism | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.001 [0.000, 0.995] | 1.000 [0.004, 1.000] | 1.000 [1.000, 1.000] | 1.000 [1.000, 1.000] |

π(G) ∝ exp(-J(G)) over the DAGs, J the loss of the criterion with its price. The mass of π on the distinct graphs a method evaluated is the accuracy of its weights estimate (each graph weighted by exp(-J)): the total variation of that estimate to π is 1 minus the mass.

### E3, pooled + W λ=1, known targets, n=5: cost of the whole run

| method | evaluated graphs, smallest | evaluated graphs, mean | stopped by the cap | proposals, mean | local computations, mean | of them fits | seconds, mean | cyclic children |
|---|---|---|---|---|---|---|---|---|
| MH uniform | 126 | 224 | 1.00 | 51200 | 127 | 66 | 0.93 | — |
| population MH | 240 | 385 | 1.00 | 51200 | 145 | 75 | 1.90 | — |
| MH T=0.3 | 123 | 184 | 1.00 | 51200 | 123 | 64 | 0.94 | — |
| MH T=0.1 | 123 | 181 | 1.00 | 51200 | 123 | 64 | 0.93 | — |
| GA crossover | 336 | 532 | 0.99 | 50891 | 136 | 70 | 0.84 | 0.505 |
| GA diffusion | 466 | 691 | 0.93 | 49810 | 130 | 68 | 0.72 | 0.555 |
| greedy, restarts | 1024 | 1024 | 0.00 | 1589 | 152 | 78 | 0.08 | — |
| GA crossover, copies kept | 176 | 267 | 1.00 | 51200 | 132 | 69 | 0.80 | 0.430 |
| GA diffusion, no elitism | 700 | 986 | 0.30 | 33751 | 139 | 72 | 0.52 | 0.560 |

The budget is B=1024 evaluated graphs; a run also stops after 50 B proposals, a cap checked between rounds. Greedy search is charged every move it scanned. Local computations are fits and instability evaluations. Cyclic children: their share among the children of the completed generations of a genetic algorithm, dropped or, with repair, repaired. Every column is over the runs that finished, [k] their number when it is smaller.
The seconds of the methods that read the effect tests of the dataset (GA diffusion; GA diffusion, no elitism) leave the tests out: they are computed once per dataset before the methods run, 0.0053 s on average over 100 datasets.

### E3, pooled + W λ=1, known targets, n=5: diversity of the population after k evaluations, distinct graphs / mean edges in which two members differ

| method | 16 | 32 | 64 | 128 | 256 | 512 | 1024 |
|---|---|---|---|---|---|---|---|
| MH uniform | 4.0 / 8.70 | 4.0 / 8.70 | 3.9 / 7.11 | 3.6 / 5.26 [99] | 2.0 / 1.26 [25] | — | — |
| population MH | 8.0 / 7.53 | 8.0 / 8.02 | 8.0 / 8.65 | 8.0 / 8.65 | 7.1 / 6.41 [97] | — | — |
| MH T=0.3 | 4.0 / 8.69 | 4.0 / 8.69 | 3.9 / 7.15 | 3.6 / 5.32 [99] | 2.0 / 1.50 [1] | — | — |
| MH T=0.1 | 4.0 / 8.71 | 4.0 / 8.71 | 3.9 / 7.13 | 3.6 / 5.31 [99] | 2.0 / 0.50 [1] | — | — |
| GA crossover | 20.0 / 7.64 | 20.0 / 7.62 | 20.0 / 7.05 | 20.0 / 5.17 | 20.0 / 3.44 | 20.0 / 3.02 [54] | 20.0 / 4.59 [1] |
| GA diffusion | 5.0 / 6.01 | 5.0 / 4.26 | 5.0 / 2.44 | 5.0 / 2.01 | 5.0 / 1.81 | 5.0 / 1.72 [88] | 5.0 / 1.60 [7] |
| greedy, restarts | 1.0 / 0.00 | 1.0 / 0.00 | 1.0 / 0.00 | 1.1 / 0.37 | 1.3 / 1.10 | 1.5 / 1.24 | 1.8 / 1.31 |
| GA crossover, copies kept | 19.6 / 7.64 | 19.6 / 7.62 | 18.4 / 6.87 | 16.0 / 4.40 | 10.4 / 2.53 [47] | — | — |
| GA diffusion, no elitism | 4.6 / 6.01 | 4.2 / 3.98 | 3.6 / 2.27 | 3.2 / 1.81 | 3.5 / 1.74 | 3.5 / 1.80 | 3.5 / 1.91 [70] |

The population is the current state of each chain, the members of population MH and of a genetic algorithm, and the local minima of the climbs of greedy search that finished. A reversed edge counts twice. Read at the end of the round in which the method reached k evaluations, so a population may be that of a few more.
Over the runs that finished and reached k evaluations, [k] their number when it is smaller.
greedy, restarts: no climb finished on 0 of 100 datasets; there its population is the lowest graph it evaluated.

### E3, pooled + W λ=1, known targets, n=5: units of time since the lowest loss in the population last fell / units elapsed, medians

| method (unit) | 16 | 32 | 64 | 128 | 256 | 512 | 1024 |
|---|---|---|---|---|---|---|---|
| MH uniform (steps of each chain) | 2 / 16 | 2 / 16 | 5 / 32 | 12 / 48 [99] | 2802 / 2848 [25] | — | — |
| population MH (steps of the population) | 8 / 16 | 12 / 32 | 14 / 80 | 33 / 160 | 134 / 416 [97] | — | — |
| MH T=0.3 (steps of each chain) | 2 / 16 | 2 / 16 | 4 / 32 | 12 / 48 [99] | 177 / 224 [1] | — | — |
| MH T=0.1 (steps of each chain) | 2 / 16 | 2 / 16 | 5 / 32 | 12 / 48 [99] | 385 / 432 [1] | — | — |
| GA crossover (generations) | 1 / 1 | 1 / 2 | 1 / 5 | 2 / 13 | 8 / 33 | 240 / 292 [54] | 876 / 1015 [1] |
| GA diffusion (generations) | 0 / 2 | 0 / 5 | 3 / 15 | 12 / 45 | 86 / 158 | 856 / 937 [88] | 1470 / 1594 [7] |
| greedy, restarts (climbs) | 0 / 1 | 0 / 1 | 0 / 1 | 0 / 1 | 2 / 3 | 4 / 6 | 11 / 12 |
| GA crossover, copies kept (generations) | 1 / 1 | 1 / 2 | 1 / 5 | 2 / 13 | 5 / 35 [47] | — | — |
| GA diffusion, no elitism (generations) | 0 / 2 | 1 / 5 | 4 / 14 | 10 / 41 | 60 / 115 | 335 / 392 | 1153 / 1278 [70] |

Read at the end of the round in which the method reached k evaluations, so a population may be that of a few more. A loss that ties the lowest one is no improvement. Over the runs that finished and reached k evaluations, [k] their number when it is smaller.

### E3 e3_n5_known: failures (variant, cause, count)

| variant | cause | count |
|---|---|---|
| none |  | 0 |

### E3, pooled + W λ=1, known targets, n=8: the best loss after k evaluations reaches the exact minimum (share)

| method | 64 | 128 | 256 | 512 | 1024 | 2048 | 4096 |
|---|---|---|---|---|---|---|---|
| MH uniform | 0.000 | 0.000 | 0.010 | 0.200 | 0.910 | 1.000 | 1.000 |
| population MH | 0.000 | 0.000 | 0.000 | 0.010 | 0.320 | 1.000 | 1.000 |
| MH T=0.3 | 0.000 | 0.000 | 0.010 | 0.170 | 0.930 | 0.960 | 0.960 |
| MH T=0.1 | 0.000 | 0.000 | 0.010 | 0.150 | 0.920 | 0.950 | 0.950 |
| GA crossover | 0.000 | 0.000 | 0.000 | 0.000 | 0.060 | 0.070 | 0.070 |
| GA diffusion | 0.000 | 0.000 | 0.000 | 0.000 | 0.120 | 0.490 | 0.900 |
| greedy, restarts | 0.000 | 0.000 | 0.000 | 0.210 | 0.790 | 0.930 | 0.980 |
| GA crossover, copies kept | 0.000 | 0.000 | 0.000 | 0.000 | 0.050 | 0.060 | 0.060 |
| GA diffusion, no elitism | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |

The truth is an exact minimiser on 0.980 of the datasets and the unique one on 0.980.
A share of successes counts a failed run as no success, over the datasets that have an exact reference; [k failed] counts such runs. Other cells are over the runs that finished, [k] their number when it is smaller.

### E3, pooled + W λ=1, known targets, n=8: mass of π on the graphs evaluated after k evaluations, median [quartiles]

| method | 64 | 128 | 256 | 512 | 1024 | 2048 | 4096 |
|---|---|---|---|---|---|---|---|
| MH uniform | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.003] | 0.998 [0.995, 0.999] | 1.000 [1.000, 1.000] | 1.000 [1.000, 1.000] |
| population MH | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.001 [0.000, 0.905] | 0.999 [0.997, 0.999] | 1.000 [1.000, 1.000] |
| MH T=0.3 | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.003] | 0.998 [0.995, 0.999] | 0.998 [0.996, 0.999] | 0.998 [0.996, 0.999] |
| MH T=0.1 | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.002] | 0.997 [0.993, 0.999] | 0.998 [0.995, 0.999] | 0.998 [0.995, 0.999] |
| GA crossover | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] |
| GA diffusion | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.002] | 0.230 [0.000, 0.976] | 0.998 [0.990, 1.000] |
| greedy, restarts | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.996 [0.981, 0.998] | 0.998 [0.996, 0.999] | 0.999 [0.997, 0.999] |
| GA crossover, copies kept | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] |
| GA diffusion, no elitism | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] |

π(G) ∝ exp(-J(G)) over the DAGs, J the loss of the criterion with its price. The mass of π on the distinct graphs a method evaluated is the accuracy of its weights estimate (each graph weighted by exp(-J)): the total variation of that estimate to π is 1 minus the mass.

### E3, pooled + W λ=1, known targets, n=8: cost of the whole run

| method | evaluated graphs, smallest | evaluated graphs, mean | stopped by the cap | proposals, mean | local computations, mean | of them fits | seconds, mean | cyclic children |
|---|---|---|---|---|---|---|---|---|
| MH uniform | 1129 | 2444 | 0.98 | 204246 | 751 | 380 | 6.23 | — |
| population MH | 2449 | 3448 | 0.77 | 189647 | 1034 | 521 | 12.65 | — |
| MH T=0.3 | 643 | 957 | 1.00 | 204800 | 627 | 317 | 5.54 | — |
| MH T=0.1 | 629 | 890 | 1.00 | 204800 | 614 | 311 | 5.51 | — |
| GA crossover | 1736 | 3633 | 0.58 | 160248 | 716 | 362 | 5.37 | 0.401 |
| GA diffusion | 4096 | 4096 | 0.00 | 27686 | 843 | 426 | 1.29 | 0.779 |
| greedy, restarts | 4096 | 4096 | 0.00 | 4542 | 903 | 456 | 0.70 | — |
| GA crossover, copies kept | 640 | 995 | 1.00 | 204800 | 635 | 322 | 5.51 | 0.356 |
| GA diffusion, no elitism | 4096 | 4096 | 0.00 | 30398 | 1842 | 925 | 2.13 | 0.844 |

The budget is B=4096 evaluated graphs; a run also stops after 50 B proposals, a cap checked between rounds. Greedy search is charged every move it scanned. Local computations are fits and instability evaluations. Cyclic children: their share among the children of the completed generations of a genetic algorithm, dropped or, with repair, repaired. Every column is over the runs that finished, [k] their number when it is smaller.
The seconds of the methods that read the effect tests of the dataset (GA diffusion; GA diffusion, no elitism) leave the tests out: they are computed once per dataset before the methods run, 0.014 s on average over 100 datasets.

### E3, pooled + W λ=1, known targets, n=8: diversity of the population after k evaluations, distinct graphs / mean edges in which two members differ

| method | 64 | 128 | 256 | 512 | 1024 | 2048 | 4096 |
|---|---|---|---|---|---|---|---|
| MH uniform | 4.0 / 21.76 | 4.0 / 22.04 | 4.0 / 20.05 | 4.0 / 14.25 | 2.8 / 5.71 | 2.6 / 3.62 [72] | 3.5 / 9.67 [2] |
| population MH | 8.0 / 21.07 | 8.0 / 22.23 | 8.0 / 22.80 | 8.0 / 21.13 | 8.0 / 15.79 | 4.7 / 5.68 | 4.0 / 4.17 [23] |
| MH T=0.3 | 4.0 / 21.63 | 4.0 / 21.93 | 4.0 / 20.08 | 4.0 / 14.12 | 3.2 / 9.86 [30] | — | — |
| MH T=0.1 | 4.0 / 21.64 | 4.0 / 21.97 | 4.0 / 20.13 | 4.0 / 14.21 | 3.5 / 10.61 [16] | — | — |
| GA crossover | 20.0 / 17.12 | 20.0 / 9.90 | 20.0 / 6.12 | 20.0 / 4.36 | 20.0 / 2.37 | 20.0 / 2.20 [98] | 20.0 / 2.02 [42] |
| GA diffusion | 5.0 / 4.79 | 5.0 / 4.02 | 5.0 / 3.34 | 5.0 / 2.85 | 5.0 / 2.36 | 5.0 / 2.06 | 5.0 / 1.64 |
| greedy, restarts | 1.0 / 0.00 | 1.0 / 0.00 | 1.0 / 0.00 | 1.0 / 0.18 | 1.3 / 2.76 | 1.6 / 3.35 | 2.0 / 4.02 |
| GA crossover, copies kept | 19.0 / 16.37 | 18.7 / 9.69 | 18.5 / 5.48 | 17.2 / 3.90 | 8.6 / 1.68 [39] | — | — |
| GA diffusion, no elitism | 3.5 / 7.30 | 3.7 / 6.70 | 3.8 / 7.14 | 3.7 / 6.94 | 3.6 / 6.96 | 3.6 / 6.50 | 3.1 / 6.53 |

The population is the current state of each chain, the members of population MH and of a genetic algorithm, and the local minima of the climbs of greedy search that finished. A reversed edge counts twice. Read at the end of the round in which the method reached k evaluations, so a population may be that of a few more.
Over the runs that finished and reached k evaluations, [k] their number when it is smaller.
greedy, restarts: no climb finished on 0 of 100 datasets; there its population is the lowest graph it evaluated.

### E3, pooled + W λ=1, known targets, n=8: units of time since the lowest loss in the population last fell / units elapsed, medians

| method (unit) | 64 | 128 | 256 | 512 | 1024 | 2048 | 4096 |
|---|---|---|---|---|---|---|---|
| MH uniform (steps of each chain) | 1 / 16 | 3 / 48 | 6 / 80 | 16 / 160 | 509 / 696 | 14487 / 14888 [72] | 44039 / 44281 [2] |
| population MH (steps of the population) | 17 / 80 | 16 / 160 | 22 / 320 | 46 / 672 | 116 / 1424 | 3646 / 5064 | 148933 / 150656 [23] |
| MH T=0.3 (steps of each chain) | 2 / 16 | 3 / 48 | 5 / 80 | 12 / 160 | 314 / 632 [30] | — | — |
| MH T=0.1 (steps of each chain) | 1 / 16 | 3 / 48 | 6 / 80 | 13 / 160 | 124 / 440 [16] | — | — |
| GA crossover (generations) | 2 / 6 | 1 / 14 | 1 / 28 | 2 / 54 | 26 / 114 | 545 / 644 [98] | 4418 / 4538 [42] |
| GA diffusion (generations) | 2 / 21 | 4 / 50 | 6 / 102 | 14 / 199 | 22 / 370 | 70 / 686 | 537 / 1320 |
| greedy, restarts (climbs) | 0 / 1 | 0 / 1 | 0 / 1 | 0 / 1 | 1 / 2 | 2 / 3 | 5 / 6 |
| GA crossover, copies kept (generations) | 2 / 6 | 1 / 14 | 1 / 28 | 2 / 54 | 16 / 120 [39] | — | — |
| GA diffusion, no elitism (generations) | 4 / 17 | 14 / 41 | 38 / 88 | 90 / 182 | 158 / 368 | 347 / 734 | 654 / 1480 |

Read at the end of the round in which the method reached k evaluations, so a population may be that of a few more. A loss that ties the lowest one is no improvement. Over the runs that finished and reached k evaluations, [k] their number when it is smaller.

### E3 e3_n8_known: failures (variant, cause, count)

| variant | cause | count |
|---|---|---|
| none |  | 0 |

### E3, pooled + W λ=1, known targets, n=10: the best loss after k evaluations reaches the exact minimum (share)

| method | 128 | 256 | 512 | 1024 | 2048 | 4096 | 8192 |
|---|---|---|---|---|---|---|---|
| MH uniform | 0.000 | 0.000 | 0.000 | 0.130 | 0.920 | 0.990 | 1.000 |
| population MH | 0.000 | 0.000 | 0.000 | 0.000 | 0.270 | 1.000 | 1.000 |
| MH T=0.3 | 0.000 | 0.000 | 0.000 | 0.080 | 0.960 | 0.990 | 0.990 |
| MH T=0.1 | 0.000 | 0.000 | 0.000 | 0.120 | 0.950 | 0.960 | 0.960 |
| GA crossover | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| GA diffusion | 0.000 | 0.000 | 0.000 | 0.000 | 0.010 | 0.190 | 0.680 |
| greedy, restarts | 0.000 | 0.000 | 0.000 | 0.170 | 0.770 | 0.910 | 0.950 |
| GA crossover, copies kept | 0.000 | 0.000 | 0.000 | 0.000 | 0.010 | 0.010 | 0.010 |
| GA diffusion, no elitism | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |

The truth is an exact minimiser on 0.960 of the datasets and the unique one on 0.960.
A share of successes counts a failed run as no success, over the datasets that have an exact reference; [k failed] counts such runs. Other cells are over the runs that finished, [k] their number when it is smaller.

### E3, pooled + W λ=1, known targets, n=10: mass of π on the graphs evaluated after k evaluations, median [quartiles]

| method | 128 | 256 | 512 | 1024 | 2048 | 4096 | 8192 |
|---|---|---|---|---|---|---|---|
| MH uniform | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.001] | 0.992 [0.984, 0.996] | 0.999 [0.998, 1.000] | 1.000 [1.000, 1.000] |
| population MH | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.001 [0.000, 0.827] | 0.994 [0.989, 0.997] | 1.000 [0.999, 1.000] |
| MH T=0.3 | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.001] | 0.991 [0.986, 0.996] | 0.992 [0.989, 0.997] | 0.992 [0.989, 0.997] |
| MH T=0.1 | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.991 [0.986, 0.996] | 0.992 [0.987, 0.996] | 0.992 [0.987, 0.996] |
| GA crossover | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] |
| GA diffusion | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.014] | 0.914 [0.022, 0.960] |
| greedy, restarts | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.989 [0.868, 0.995] | 0.992 [0.986, 0.996] | 0.994 [0.989, 0.997] |
| GA crossover, copies kept | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] |
| GA diffusion, no elitism | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] |

π(G) ∝ exp(-J(G)) over the DAGs, J the loss of the criterion with its price. The mass of π on the distinct graphs a method evaluated is the accuracy of its weights estimate (each graph weighted by exp(-J)): the total variation of that estimate to π is 1 minus the mass.

### E3, pooled + W λ=1, known targets, n=10: cost of the whole run

| method | evaluated graphs, smallest | evaluated graphs, mean | stopped by the cap | proposals, mean | local computations, mean | of them fits | seconds, mean | cyclic children |
|---|---|---|---|---|---|---|---|---|
| MH uniform | 4085 | 7051 | 0.67 | 347413 | 1662 | 836 | 19.97 | — |
| population MH | 5683 | 8023 | 0.23 | 221422 | 2345 | 1178 | 27.99 | — |
| MH T=0.3 | 1211 | 1934 | 1.00 | 409600 | 1266 | 638 | 15.28 | — |
| MH T=0.1 | 1133 | 1798 | 1.00 | 409600 | 1239 | 625 | 15.12 | — |
| GA crossover | 3532 | 7030 | 0.68 | 355899 | 1308 | 659 | 19.27 | 0.394 |
| GA diffusion | 8192 | 8192 | 0.00 | 99218 | 2491 | 1250 | 6.25 | 0.899 |
| greedy, restarts | 8192 | 8192 | 0.00 | 8683 | 1736 | 873 | 1.94 | — |
| GA crossover, copies kept | 1248 | 1694 | 1.00 | 409600 | 1128 | 569 | 15.84 | 0.363 |
| GA diffusion, no elitism | 8192 | 8192 | 0.00 | 165719 | 8424 | 4217 | 15.84 | 0.947 |

The budget is B=8192 evaluated graphs; a run also stops after 50 B proposals, a cap checked between rounds. Greedy search is charged every move it scanned. Local computations are fits and instability evaluations. Cyclic children: their share among the children of the completed generations of a genetic algorithm, dropped or, with repair, repaired. Every column is over the runs that finished, [k] their number when it is smaller.
The seconds of the methods that read the effect tests of the dataset (GA diffusion; GA diffusion, no elitism) leave the tests out: they are computed once per dataset before the methods run, 0.023 s on average over 100 datasets.

### E3, pooled + W λ=1, known targets, n=10: diversity of the population after k evaluations, distinct graphs / mean edges in which two members differ

| method | 128 | 256 | 512 | 1024 | 2048 | 4096 | 8192 |
|---|---|---|---|---|---|---|---|
| MH uniform | 4.0 / 34.20 | 4.0 / 33.65 | 4.0 / 30.12 | 4.0 / 20.47 | 3.0 / 8.88 | 2.7 / 5.26 [99] | 3.0 / 4.44 [33] |
| population MH | 8.0 / 34.01 | 8.0 / 35.17 | 8.0 / 34.81 | 8.0 / 30.69 | 8.0 / 21.42 | 5.5 / 9.07 | 4.0 / 5.21 [77] |
| MH T=0.3 | 4.0 / 34.22 | 4.0 / 33.72 | 4.0 / 29.98 | 4.0 / 20.43 | 3.2 / 11.14 [32] | — | — |
| MH T=0.1 | 4.0 / 34.28 | 4.0 / 33.75 | 4.0 / 30.05 | 4.0 / 20.41 | 3.1 / 8.68 [15] | — | — |
| GA crossover | 20.0 / 14.11 | 20.0 / 7.16 | 20.0 / 6.17 | 20.0 / 3.98 | 20.0 / 2.30 | 20.0 / 2.23 [97] | 20.0 / 2.09 [32] |
| GA diffusion | 5.0 / 6.22 | 5.0 / 5.26 | 5.0 / 4.53 | 5.0 / 4.32 | 5.0 / 3.66 | 5.0 / 2.75 | 5.0 / 1.90 |
| greedy, restarts | 1.0 / 0.00 | 1.0 / 0.00 | 1.0 / 0.00 | 1.0 / 0.00 | 1.3 / 4.18 | 1.6 / 5.71 | 2.0 / 7.01 |
| GA crossover, copies kept | 18.9 / 12.93 | 19.2 / 7.10 | 19.0 / 5.71 | 17.5 / 3.55 | 8.2 / 1.73 [10] | — | — |
| GA diffusion, no elitism | 1.9 / 4.08 | 2.1 / 4.99 | 1.9 / 4.62 | 2.1 / 4.97 | 2.0 / 4.59 | 2.0 / 4.95 | 1.7 / 4.08 |

The population is the current state of each chain, the members of population MH and of a genetic algorithm, and the local minima of the climbs of greedy search that finished. A reversed edge counts twice. Read at the end of the round in which the method reached k evaluations, so a population may be that of a few more.
Over the runs that finished and reached k evaluations, [k] their number when it is smaller.
greedy, restarts: no climb finished on 0 of 100 datasets; there its population is the lowest graph it evaluated.

### E3, pooled + W λ=1, known targets, n=10: units of time since the lowest loss in the population last fell / units elapsed, medians

| method (unit) | 128 | 256 | 512 | 1024 | 2048 | 4096 | 8192 |
|---|---|---|---|---|---|---|---|
| MH uniform (steps of each chain) | 2 / 32 | 3 / 80 | 5 / 144 | 14 / 296 | 712 / 1176 | 13855 / 14208 [99] | 51496 / 52224 [33] |
| population MH (steps of the population) | 16 / 160 | 20 / 320 | 28 / 656 | 54 / 1360 | 214 / 2832 | 5000 / 7976 | 141723 / 145824 [77] |
| MH T=0.3 (steps of each chain) | 2 / 32 | 3 / 80 | 5 / 144 | 16 / 304 | 557 / 1232 [32] | — | — |
| MH T=0.1 (steps of each chain) | 2 / 32 | 4 / 80 | 5 / 144 | 16 / 304 | 563 / 944 [15] | — | — |
| GA crossover (generations) | 1 / 16 | 0 / 30 | 1 / 56 | 4 / 105 | 95 / 230 | 1370 / 1505 [97] | 11854 / 12130 [32] |
| GA diffusion (generations) | 8 / 138 | 15 / 297 | 22 / 564 | 29 / 1053 | 48 / 1806 | 175 / 2940 | 772 / 4509 |
| greedy, restarts (climbs) | 0 / 1 | 0 / 1 | 0 / 1 | 0 / 1 | 1 / 2 | 2 / 3 | 4 / 5 |
| GA crossover, copies kept (generations) | 1 / 16 | 1 / 29 | 1 / 55 | 4 / 104 | 36 / 240 [10] | — | — |
| GA diffusion, no elitism (generations) | 38 / 106 | 97 / 232 | 220 / 485 | 518 / 983 | 968 / 1972 | 2052 / 3982 | 3806 / 7942 |

Read at the end of the round in which the method reached k evaluations, so a population may be that of a few more. A loss that ties the lowest one is no improvement. Over the runs that finished and reached k evaluations, [k] their number when it is smaller.

### E3 e3_n10_known: failures (variant, cause, count)

| variant | cause | count |
|---|---|---|
| none |  | 0 |

### E3, pooled + W λ=1, hidden targets: the exact minimum is reached within the budget (share)

| method | n=5 | n=8 | n=10 |
|---|---|---|---|
| MH uniform | 0.990 | 0.680 | 0.490 |
| population MH | 1.000 | 0.640 | 0.430 |
| MH T=0.3 | 0.880 | 0.260 | 0.120 |
| MH T=0.1 | 0.540 | 0.060 | 0.040 |
| GA crossover | 0.220 | 0.000 | 0.000 |
| GA diffusion | 0.660 | 0.030 | 0.000 |
| greedy, restarts | 0.750 | 0.410 | 0.320 |
| GA crossover, copies kept | 0.120 | 0.020 | 0.000 |
| GA diffusion, no elitism | 0.420 | 0.000 | 0.000 |

Budgets: n=5: B=1024, 100 datasets, n=8: B=4096, 100 datasets, n=10: B=8192, 100 datasets.
The exact minimum is the least loss of the criterion with its price over every DAG, from its table of local scores.
A share of successes counts a failed run as no success, over the datasets that have an exact reference; [k failed] counts such runs. Other cells are over the runs that finished, [k] their number when it is smaller.

### E3, pooled + W λ=1, hidden targets: evaluations to the first hit of the exact minimum, median [Wilcoxon p against MH uniform]

| method | n=5 | n=8 | n=10 |
|---|---|---|---|
| MH uniform | 203 | 2711 | >8192 |
| population MH | 322 [p=<1e-4 (normal)] | 3217.5 [p=0.044 (normal)] | >8192 [p=0.3 (normal)] |
| MH T=0.3 | 195.5 [p=0.24 (normal)] | >4096 [p=<1e-4 (normal)] | >8192 [p=<1e-4 (exact)] |
| MH T=0.1 | 244 [p=<1e-4 (normal)] | >4096 [p=<1e-4 (normal)] | >8192 [p=<1e-4 (exact)] |
| GA crossover | >1024 [p=<1e-4 (normal)] | >4096 [p=<1e-4 (normal)] | >8192 [p=<1e-4 (exact)] |
| GA diffusion | 628.5 [p=<1e-4 (normal)] | >4096 [p=<1e-4 (normal)] | >8192 [p=<1e-4 (exact)] |
| greedy, restarts | 213 [p=0.0036 (normal)] | >4096 [p=0.32 (normal)] | >8192 [p=0.24 (normal)] |
| GA crossover, copies kept | >1024 [p=<1e-4 (normal)] | >4096 [p=<1e-4 (normal)] | >8192 [p=<1e-4 (exact)] |
| GA diffusion, no elitism | >1024 [p=<1e-4 (normal)] | >4096 [p=<1e-4 (normal)] | >8192 [p=<1e-4 (exact)] |

Budgets: n=5: B=1024, 100 datasets, n=8: B=4096, 100 datasets, n=10: B=8192, 100 datasets.
A dataset where the exact minimum was not reached counts as B + 1 evaluations. The median is over the runs that finished, [k] their number when it is smaller; the test pairs the datasets where both the method and MH uniform ran, "k pairs" their number when it is smaller than the runs behind the median. Pairs where both count B + 1 are equal and drop out of the test, as do other equal pairs.
Wilcoxon signed-rank: equal pairs are dropped first; p from the exact distribution of the statistic (exact) when no two absolute differences are equal and at most 50 pairs differ, otherwise from its normal approximation with the correction for ties (normal).

### E3, pooled + W λ=1, hidden targets: local computations up to the first hit, median over the datasets with a hit [their number]

| method | n=5 | n=8 | n=10 |
|---|---|---|---|
| MH uniform | 133 [99] | 725 [68] | 1474 [49] |
| population MH | 147 [100] | 982 [64] | 2046 [43] |
| MH T=0.3 | 125 [88] | 676 [26] | 1133 [12] |
| MH T=0.1 | 119 [54] | 519 [6] | 974 [4] |
| GA crossover | 139 [22] | n/a | n/a |
| GA diffusion | 130 [66] | 812 [3] | n/a |
| greedy, restarts | 87 [75] | 230 [41] | 379 [32] |
| GA crossover, copies kept | 129 [12] | 637 [2] | n/a |
| GA diffusion, no elitism | 129 [42] | n/a | n/a |

Budgets: n=5: B=1024, 100 datasets, n=8: B=4096, 100 datasets, n=10: B=8192, 100 datasets.
Local computations are fits and instability evaluations (DagScorer.computation_count) of the method's own scorer.

### E3, pooled + W λ=1, hidden targets: the final choice (the lowest loss among the graphs the run evaluated, at most B) is the truth: a tie among k graphs scored as a uniform pick, strictly, and against MH uniform

| method | n=5: a tie as a uniform pick | n=5: strictly | n=5: against MH uniform | n=8: a tie as a uniform pick | n=8: strictly | n=8: against MH uniform | n=10: a tie as a uniform pick | n=10: strictly | n=10: against MH uniform |
|---|---|---|---|---|---|---|---|---|---|
| MH uniform | 0.470 | 0.470 | — | 0.580 | 0.580 | — | 0.400 | 0.400 | — |
| population MH | 0.480 | 0.480 | 1:0 p=1 | 0.520 | 0.520 | 7:13 p=0.26 | 0.360 | 0.360 | 11:15 p=0.56 |
| MH T=0.3 | 0.430 | 0.430 | 2:6 p=0.29 | 0.180 | 0.180 | 0:40 p=<1e-4 | 0.090 | 0.090 | 0:31 p=<1e-4 |
| MH T=0.1 | 0.400 | 0.400 | 13:20 p=0.3 | 0.050 | 0.050 | 1:54 p=<1e-4 | 0.030 | 0.030 | 0:37 p=<1e-4 |
| GA crossover | 0.180 | 0.180 | 2:31 p=<1e-4 | 0.000 | 0.000 | 0:58 p=<1e-4 | 0.000 | 0.000 | 0:40 p=<1e-4 |
| GA diffusion | 0.340 | 0.340 | 2:15 p=0.0023 | 0.040 | 0.040 | 2:56 p=<1e-4 | 0.000 | 0.000 | 0:40 p=<1e-4 |
| greedy, restarts | 0.430 | 0.430 | 3:7 p=0.34 | 0.350 | 0.350 | 9:32 p=0.00043 | 0.280 | 0.280 | 13:25 p=0.073 |
| GA crossover, copies kept | 0.060 | 0.060 | 1:42 p=<1e-4 | 0.030 | 0.030 | 1:56 p=<1e-4 | 0.000 | 0.000 | 0:40 p=<1e-4 |
| GA diffusion, no elitism | 0.320 | 0.320 | 4:19 p=0.0026 | 0.000 | 0.000 | 0:58 p=<1e-4 | 0.000 | 0.000 | 0:40 p=<1e-4 |

Budgets: n=5: B=1024, 100 datasets, n=8: B=4096, 100 datasets, n=10: B=8192, 100 datasets.
The final choice is the graph of the lowest loss among the distinct graphs the run evaluated, at most B. When k of them tie that loss, the loss cannot choose between them, and the choice is scored as a uniform pick among the k: it is the truth with chance 1/k when the truth is one of them, else 0, and its Hamming distance to the truth is the mean over the k. Ties: the share of the runs with k > 1.
Strictly: the k tied graphs are one graph and it is the truth, the strict share of successes beside the share with a tie as a uniform pick.
Against MH uniform: where both successes are 0 or 1 on every dataset with an exact reference, McNemar, a:b = datasets where only the method's choice is the truth : only that of MH uniform is, a failed run a miss, [a / b failed] the failed runs of each side; otherwise a success is fractional on some dataset, and the cell is the mean success of the method vs MH uniform with the signed-rank test on the datasets where both finished, [k] their number when it is smaller. p-values are two-sided and not corrected for the number of comparisons.
Wilcoxon signed-rank: equal pairs are dropped first; p from the exact distribution of the statistic (exact) when no two absolute differences are equal and at most 50 pairs differ, otherwise from its normal approximation with the correction for ties (normal).
A share of successes counts a failed run as no success, over the datasets that have an exact reference; [k failed] counts such runs. Other cells are over the runs that finished, [k] their number when it is smaller.

### E3, pooled + W λ=1, hidden targets: structural Hamming distance of the final choice to the truth, mean, a tie among k graphs scored as a uniform pick

| method | n=5 | n=8 | n=10 |
|---|---|---|---|
| MH uniform | 1.73 | 1.96 | 3.92 |
| population MH | 1.69 | 2.16 | 4.45 |
| MH T=0.3 | 1.85 | 4.68 | 8.15 |
| MH T=0.1 | 1.81 | 6.51 | 10.47 |
| GA crossover | 3.29 | 11.46 | 18.30 |
| GA diffusion | 2.55 | 9.11 | 16.40 |
| greedy, restarts | 1.93 | 3.14 | 5.07 |
| GA crossover, copies kept | 4.40 | 11.78 | 17.81 |
| GA diffusion, no elitism | 2.55 | 14.08 | 26.63 |

Budgets: n=5: B=1024, 100 datasets, n=8: B=4096, 100 datasets, n=10: B=8192, 100 datasets.
The final choice is the graph of the lowest loss among the distinct graphs the run evaluated, at most B. When k of them tie that loss, the loss cannot choose between them, and the choice is scored as a uniform pick among the k: it is the truth with chance 1/k when the truth is one of them, else 0, and its Hamming distance to the truth is the mean over the k. Ties: the share of the runs with k > 1.
A share of successes counts a failed run as no success, over the datasets that have an exact reference; [k failed] counts such runs. Other cells are over the runs that finished, [k] their number when it is smaller.

### E3, pooled + W λ=1, hidden targets: the final choice is a tie: share of the runs in which k > 1 distinct evaluated graphs share the lowest loss

| method | n=5 | n=8 | n=10 |
|---|---|---|---|
| MH uniform | 0.000 | 0.000 | 0.000 |
| population MH | 0.000 | 0.000 | 0.000 |
| MH T=0.3 | 0.000 | 0.000 | 0.000 |
| MH T=0.1 | 0.000 | 0.000 | 0.000 |
| GA crossover | 0.000 | 0.000 | 0.000 |
| GA diffusion | 0.000 | 0.000 | 0.000 |
| greedy, restarts | 0.000 | 0.000 | 0.000 |
| GA crossover, copies kept | 0.000 | 0.000 | 0.000 |
| GA diffusion, no elitism | 0.000 | 0.000 | 0.000 |

Budgets: n=5: B=1024, 100 datasets, n=8: B=4096, 100 datasets, n=10: B=8192, 100 datasets.
The final choice is the graph of the lowest loss among the distinct graphs the run evaluated, at most B. When k of them tie that loss, the loss cannot choose between them, and the choice is scored as a uniform pick among the k: it is the truth with chance 1/k when the truth is one of them, else 0, and its Hamming distance to the truth is the mean over the k. Ties: the share of the runs with k > 1.
A share of successes counts a failed run as no success, over the datasets that have an exact reference; [k failed] counts such runs. Other cells are over the runs that finished, [k] their number when it is smaller.

### E3, pooled + W λ=1, hidden targets: calibration of the sampled edge frequencies against the true edges, Brier / expected calibration error

| method | n=5 | n=8 | n=10 |
|---|---|---|---|
| MH uniform | 0.1152 / 0.0343 | 0.0925 / 0.0447 | 0.0840 / 0.0591 |
| population MH | 0.1099 / 0.0581 | 0.1043 / 0.0749 | 0.0977 / 0.0782 |
| MH T=0.3 | 0.1042 / 0.0474 | 0.1198 / 0.0761 | 0.1124 / 0.0918 |
| MH T=0.1 | 0.1258 / 0.0730 | 0.1386 / 0.0986 | 0.1244 / 0.1056 |
| GA crossover | — | — | — |
| GA diffusion | — | — | — |
| greedy, restarts | — | — | — |
| GA crossover, copies kept | — | — | — |
| GA diffusion, no elitism | — | — | — |

Budgets: n=5: B=1024, 100 datasets, n=8: B=4096, 100 datasets, n=10: B=8192, 100 datasets.
A share of successes counts a failed run as no success, over the datasets that have an exact reference; [k failed] counts such runs. Other cells are over the runs that finished, [k] their number when it is smaller.

### E3, pooled + W λ=1, hidden targets: calibration of the edge frequencies of the final population (chains, members or local minima), Brier / expected calibration error

| method | n=5 | n=8 | n=10 |
|---|---|---|---|
| MH uniform | 0.1358 / 0.0620 | 0.0938 / 0.0550 | 0.0821 / 0.0614 |
| population MH | 0.1170 / 0.0452 | 0.0974 / 0.0679 | 0.0926 / 0.0752 |
| MH T=0.3 | 0.1088 / 0.0384 | 0.1202 / 0.0810 | 0.1132 / 0.0950 |
| MH T=0.1 | 0.1273 / 0.0581 | 0.1399 / 0.1021 | 0.1256 / 0.1080 |
| GA crossover | 0.2675 / 0.1781 | 0.2917 / 0.2851 | 0.2759 / 0.2731 |
| GA diffusion | 0.1914 / 0.1213 | 0.2330 / 0.2278 | 0.2468 / 0.2483 |
| greedy, restarts | 0.1251 / 0.0889 | 0.1067 / 0.0785 | 0.0991 / 0.0830 |
| GA crossover, copies kept | 0.3650 / 0.3650 | 0.3077 / 0.3077 | 0.2722 / 0.2722 |
| GA diffusion, no elitism | 0.3317 / 0.3174 | 0.3376 / 0.3397 | 0.3472 / 0.3525 |

Budgets: n=5: B=1024, 100 datasets, n=8: B=4096, 100 datasets, n=10: B=8192, 100 datasets.
A share of successes counts a failed run as no success, over the datasets that have an exact reference; [k failed] counts such runs. Other cells are over the runs that finished, [k] their number when it is smaller.

### E3, pooled + W λ=1, hidden targets, n=5: the best loss after k evaluations reaches the exact minimum (share)

| method | 16 | 32 | 64 | 128 | 256 | 512 | 1024 |
|---|---|---|---|---|---|---|---|
| MH uniform | 0.000 | 0.020 | 0.040 | 0.180 | 0.640 | 0.930 | 0.990 |
| population MH | 0.000 | 0.000 | 0.000 | 0.020 | 0.310 | 0.840 | 1.000 |
| MH T=0.3 | 0.000 | 0.020 | 0.040 | 0.220 | 0.620 | 0.870 | 0.880 |
| MH T=0.1 | 0.000 | 0.020 | 0.040 | 0.210 | 0.510 | 0.540 | 0.540 |
| GA crossover | 0.000 | 0.000 | 0.000 | 0.050 | 0.060 | 0.140 | 0.220 |
| GA diffusion | 0.000 | 0.000 | 0.000 | 0.030 | 0.210 | 0.390 | 0.660 |
| greedy, restarts | 0.000 | 0.000 | 0.020 | 0.290 | 0.570 | 0.670 | 0.750 |
| GA crossover, copies kept | 0.000 | 0.000 | 0.000 | 0.020 | 0.110 | 0.120 | 0.120 |
| GA diffusion, no elitism | 0.000 | 0.000 | 0.000 | 0.020 | 0.080 | 0.220 | 0.420 |

The truth is an exact minimiser on 0.480 of the datasets and the unique one on 0.480.
A share of successes counts a failed run as no success, over the datasets that have an exact reference; [k failed] counts such runs. Other cells are over the runs that finished, [k] their number when it is smaller.

### E3, pooled + W λ=1, hidden targets, n=5: mass of π on the graphs evaluated after k evaluations, median [quartiles]

| method | 16 | 32 | 64 | 128 | 256 | 512 | 1024 |
|---|---|---|---|---|---|---|---|
| MH uniform | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.001] | 0.016 [0.001, 0.307] | 0.675 [0.159, 0.969] | 0.994 [0.948, 0.999] | 0.999 [0.996, 1.000] |
| population MH | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.004] | 0.131 [0.010, 0.424] | 0.953 [0.812, 0.994] | 0.999 [0.996, 1.000] |
| MH T=0.3 | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.001] | 0.030 [0.002, 0.263] | 0.767 [0.089, 0.961] | 0.972 [0.786, 0.993] | 0.973 [0.793, 0.994] |
| MH T=0.1 | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.001] | 0.031 [0.002, 0.285] | 0.549 [0.048, 0.910] | 0.647 [0.056, 0.933] | 0.647 [0.056, 0.933] |
| GA crossover | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.002 [0.000, 0.023] | 0.024 [0.003, 0.168] | 0.054 [0.004, 0.352] |
| GA diffusion | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.001] | 0.001 [0.000, 0.016] | 0.023 [0.002, 0.249] | 0.276 [0.026, 0.711] | 0.805 [0.230, 0.973] |
| greedy, restarts | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.048 [0.000, 0.446] | 0.594 [0.072, 0.851] | 0.804 [0.309, 0.916] | 0.913 [0.618, 0.987] |
| GA crossover, copies kept | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.002 [0.000, 0.037] | 0.004 [0.000, 0.050] | 0.004 [0.000, 0.050] |
| GA diffusion, no elitism | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.008] | 0.004 [0.000, 0.060] | 0.070 [0.004, 0.307] | 0.322 [0.098, 0.719] |

π(G) ∝ exp(-J(G)) over the DAGs, J the loss of the criterion with its price. The mass of π on the distinct graphs a method evaluated is the accuracy of its weights estimate (each graph weighted by exp(-J)): the total variation of that estimate to π is 1 minus the mass.

### E3, pooled + W λ=1, hidden targets, n=5: cost of the whole run

| method | evaluated graphs, smallest | evaluated graphs, mean | stopped by the cap | proposals, mean | local computations, mean | of them fits | seconds, mean | cyclic children |
|---|---|---|---|---|---|---|---|---|
| MH uniform | 340 | 703 | 0.92 | 49851 | 149 | 77 | 0.98 | — |
| population MH | 452 | 856 | 0.76 | 45119 | 153 | 79 | 1.76 | — |
| MH T=0.3 | 195 | 360 | 1.00 | 51200 | 137 | 71 | 0.96 | — |
| MH T=0.1 | 161 | 244 | 1.00 | 51200 | 131 | 68 | 0.94 | — |
| GA crossover | 447 | 903 | 0.54 | 35730 | 141 | 73 | 0.64 | 0.555 |
| GA diffusion | 758 | 990 | 0.31 | 35979 | 143 | 74 | 0.56 | 0.518 |
| greedy, restarts | 1024 | 1024 | 0.00 | 1384 | 153 | 79 | 0.07 | — |
| GA crossover, copies kept | 147 | 294 | 1.00 | 51200 | 134 | 70 | 0.81 | 0.447 |
| GA diffusion, no elitism | 1024 | 1024 | 0.00 | 13557 | 148 | 76 | 0.25 | 0.543 |

The budget is B=1024 evaluated graphs; a run also stops after 50 B proposals, a cap checked between rounds. Greedy search is charged every move it scanned. Local computations are fits and instability evaluations. Cyclic children: their share among the children of the completed generations of a genetic algorithm, dropped or, with repair, repaired. Every column is over the runs that finished, [k] their number when it is smaller.
The seconds of the methods that read the effect tests of the dataset (GA diffusion; GA diffusion, no elitism) leave the tests out: they are computed once per dataset before the methods run, 2.5e-05 s on average over 100 datasets.

### E3, pooled + W λ=1, hidden targets, n=5: diversity of the population after k evaluations, distinct graphs / mean edges in which two members differ

| method | 16 | 32 | 64 | 128 | 256 | 512 | 1024 |
|---|---|---|---|---|---|---|---|
| MH uniform | 4.0 / 9.15 | 4.0 / 9.15 | 4.0 / 8.96 | 3.9 / 8.48 | 3.7 / 7.33 | 3.6 / 6.38 [84] | 3.9 / 7.67 [8] |
| population MH | 8.0 / 7.54 | 8.0 / 8.01 | 8.0 / 8.71 | 8.0 / 9.15 | 7.8 / 8.92 | 6.9 / 7.30 [99] | 6.3 / 6.75 [24] |
| MH T=0.3 | 4.0 / 9.20 | 4.0 / 9.20 | 3.9 / 8.83 | 3.9 / 8.45 | 3.6 / 6.94 [90] | 3.8 / 8.33 [5] | — |
| MH T=0.1 | 4.0 / 9.23 | 4.0 / 9.23 | 4.0 / 8.87 | 3.9 / 8.34 | 3.5 / 7.08 [37] | — | — |
| GA crossover | 20.0 / 7.67 | 20.0 / 7.70 | 20.0 / 7.44 | 20.0 / 6.29 | 20.0 / 5.24 | 20.0 / 4.62 [99] | 20.0 / 5.31 [46] |
| GA diffusion | 5.0 / 6.01 | 5.0 / 4.73 | 5.0 / 3.52 | 5.0 / 3.16 | 5.0 / 3.32 | 5.0 / 3.71 | 5.0 / 4.00 [69] |
| greedy, restarts | 1.0 / 0.00 | 1.0 / 0.00 | 1.0 / 0.00 | 1.2 / 1.77 | 2.4 / 6.10 | 4.3 / 7.08 | 6.5 / 6.92 |
| GA crossover, copies kept | 19.5 / 7.68 | 19.4 / 7.69 | 18.2 / 7.23 | 15.6 / 5.49 | 7.5 / 3.39 [68] | 4.0 / 4.82 [1] | — |
| GA diffusion, no elitism | 4.4 / 5.88 | 4.2 / 4.04 | 3.6 / 2.57 | 3.2 / 1.69 | 3.3 / 1.88 | 3.4 / 1.90 | 3.4 / 1.92 |

The population is the current state of each chain, the members of population MH and of a genetic algorithm, and the local minima of the climbs of greedy search that finished. A reversed edge counts twice. Read at the end of the round in which the method reached k evaluations, so a population may be that of a few more.
Over the runs that finished and reached k evaluations, [k] their number when it is smaller.
greedy, restarts: no climb finished on 0 of 100 datasets; there its population is the lowest graph it evaluated.

### E3, pooled + W λ=1, hidden targets, n=5: units of time since the lowest loss in the population last fell / units elapsed, medians

| method (unit) | 16 | 32 | 64 | 128 | 256 | 512 | 1024 |
|---|---|---|---|---|---|---|---|
| MH uniform (steps of each chain) | 2 / 16 | 2 / 16 | 6 / 32 | 12 / 48 | 74 / 144 | 1798 / 1968 [84] | 10329 / 10392 [8] |
| population MH (steps of the population) | 8 / 16 | 13 / 32 | 18 / 80 | 40 / 160 | 113 / 400 | 829 / 1344 [99] | 26408 / 28648 [24] |
| MH T=0.3 (steps of each chain) | 2 / 16 | 2 / 16 | 5 / 32 | 14 / 48 | 212 / 288 [90] | 2966 / 3840 [5] | — |
| MH T=0.1 (steps of each chain) | 2 / 16 | 2 / 16 | 5 / 32 | 15 / 48 | 2561 / 4160 [37] | — | — |
| GA crossover (generations) | 1 / 1 | 1 / 2 | 2 / 5 | 3 / 13 | 12 / 34 | 68 / 123 [99] | 520 / 779 [46] |
| GA diffusion (generations) | 0 / 2 | 1 / 5 | 4 / 14 | 16 / 43 | 48 / 134 | 220 / 410 | 915 / 1430 [69] |
| greedy, restarts (climbs) | 0 / 1 | 0 / 1 | 0 / 1 | 0 / 1 | 1 / 3 | 4 / 6 | 10 / 13 |
| GA crossover, copies kept (generations) | 1 / 1 | 1 / 2 | 2 / 5 | 3 / 14 | 16 / 40 [68] | 113 / 134 [1] | — |
| GA diffusion, no elitism (generations) | 0 / 2 | 0 / 5 | 5 / 14 | 18 / 42 | 60 / 113 | 124 / 278 | 372 / 659 |

Read at the end of the round in which the method reached k evaluations, so a population may be that of a few more. A loss that ties the lowest one is no improvement. Over the runs that finished and reached k evaluations, [k] their number when it is smaller.

### E3 e3_n5_hidden: failures (variant, cause, count)

| variant | cause | count |
|---|---|---|
| none |  | 0 |

### E3, pooled + W λ=1, hidden targets, n=8: the best loss after k evaluations reaches the exact minimum (share)

| method | 64 | 128 | 256 | 512 | 1024 | 2048 | 4096 |
|---|---|---|---|---|---|---|---|
| MH uniform | 0.000 | 0.000 | 0.000 | 0.020 | 0.130 | 0.400 | 0.680 |
| population MH | 0.000 | 0.000 | 0.000 | 0.000 | 0.060 | 0.280 | 0.640 |
| MH T=0.3 | 0.000 | 0.000 | 0.000 | 0.010 | 0.070 | 0.160 | 0.260 |
| MH T=0.1 | 0.000 | 0.000 | 0.000 | 0.010 | 0.060 | 0.060 | 0.060 |
| GA crossover | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| GA diffusion | 0.000 | 0.000 | 0.000 | 0.000 | 0.010 | 0.010 | 0.030 |
| greedy, restarts | 0.000 | 0.000 | 0.000 | 0.140 | 0.310 | 0.360 | 0.410 |
| GA crossover, copies kept | 0.000 | 0.000 | 0.000 | 0.000 | 0.020 | 0.020 | 0.020 |
| GA diffusion, no elitism | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |

The truth is an exact minimiser on 0.670 of the datasets and the unique one on 0.670.
A share of successes counts a failed run as no success, over the datasets that have an exact reference; [k failed] counts such runs. Other cells are over the runs that finished, [k] their number when it is smaller.

### E3, pooled + W λ=1, hidden targets, n=8: mass of π on the graphs evaluated after k evaluations, median [quartiles]

| method | 64 | 128 | 256 | 512 | 1024 | 2048 | 4096 |
|---|---|---|---|---|---|---|---|
| MH uniform | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.009] | 0.032 [0.000, 0.895] | 0.940 [0.177, 0.985] |
| population MH | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.009 [0.000, 0.476] | 0.861 [0.075, 0.977] |
| MH T=0.3 | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.002] | 0.000 [0.000, 0.027] | 0.000 [0.000, 0.528] |
| MH T=0.1 | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.001] | 0.000 [0.000, 0.001] |
| GA crossover | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] |
| GA diffusion | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] |
| greedy, restarts | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.001 [0.000, 0.539] | 0.013 [0.000, 0.628] | 0.073 [0.000, 0.713] |
| GA crossover, copies kept | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] |
| GA diffusion, no elitism | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] |

π(G) ∝ exp(-J(G)) over the DAGs, J the loss of the criterion with its price. The mass of π on the distinct graphs a method evaluated is the accuracy of its weights estimate (each graph weighted by exp(-J)): the total variation of that estimate to π is 1 minus the mass.

### E3, pooled + W λ=1, hidden targets, n=8: cost of the whole run

| method | evaluated graphs, smallest | evaluated graphs, mean | stopped by the cap | proposals, mean | local computations, mean | of them fits | seconds, mean | cyclic children |
|---|---|---|---|---|---|---|---|---|
| MH uniform | 4096 | 4096 | 0.00 | 36024 | 860 | 434 | 2.55 | — |
| population MH | 4096 | 4096 | 0.00 | 12910 | 1094 | 551 | 2.47 | — |
| MH T=0.3 | 936 | 2471 | 0.95 | 201759 | 703 | 356 | 6.34 | — |
| MH T=0.1 | 724 | 1190 | 1.00 | 204800 | 619 | 313 | 5.68 | — |
| GA crossover | 1794 | 3423 | 0.67 | 171559 | 698 | 353 | 5.65 | 0.441 |
| GA diffusion | 4096 | 4096 | 0.00 | 34739 | 731 | 369 | 1.40 | 0.791 |
| greedy, restarts | 4096 | 4096 | 0.00 | 4338 | 996 | 502 | 0.77 | — |
| GA crossover, copies kept | 659 | 898 | 1.00 | 204800 | 618 | 313 | 5.49 | 0.391 |
| GA diffusion, no elitism | 4096 | 4096 | 0.00 | 25253 | 1969 | 988 | 2.12 | 0.811 |

The budget is B=4096 evaluated graphs; a run also stops after 50 B proposals, a cap checked between rounds. Greedy search is charged every move it scanned. Local computations are fits and instability evaluations. Cyclic children: their share among the children of the completed generations of a genetic algorithm, dropped or, with repair, repaired. Every column is over the runs that finished, [k] their number when it is smaller.
The seconds of the methods that read the effect tests of the dataset (GA diffusion; GA diffusion, no elitism) leave the tests out: they are computed once per dataset before the methods run, 3.8e-05 s on average over 100 datasets.

### E3, pooled + W λ=1, hidden targets, n=8: diversity of the population after k evaluations, distinct graphs / mean edges in which two members differ

| method | 64 | 128 | 256 | 512 | 1024 | 2048 | 4096 |
|---|---|---|---|---|---|---|---|
| MH uniform | 4.0 / 21.77 | 4.0 / 22.53 | 4.0 / 22.24 | 4.0 / 20.29 | 4.0 / 18.21 | 4.0 / 16.27 | 3.9 / 13.52 |
| population MH | 8.0 / 21.14 | 8.0 / 22.26 | 8.0 / 22.98 | 8.0 / 22.55 | 8.0 / 20.38 | 7.9 / 18.30 | 7.7 / 16.23 |
| MH T=0.3 | 4.0 / 21.69 | 4.0 / 22.49 | 4.0 / 22.13 | 4.0 / 20.48 | 4.0 / 18.88 [99] | 4.0 / 17.73 [65] | 4.0 / 18.03 [5] |
| MH T=0.1 | 4.0 / 21.66 | 4.0 / 22.58 | 4.0 / 22.17 | 4.0 / 20.55 | 3.9 / 19.32 [75] | 4.0 / 17.58 [2] | — |
| GA crossover | 20.0 / 17.46 | 20.0 / 10.78 | 20.0 / 6.56 | 20.0 / 4.37 | 20.0 / 2.65 | 20.0 / 2.49 [94] | 20.0 / 2.38 [33] |
| GA diffusion | 5.0 / 4.91 | 5.0 / 4.01 | 5.0 / 3.13 | 5.0 / 2.50 | 5.0 / 2.36 | 5.0 / 2.61 | 5.0 / 2.90 |
| greedy, restarts | 1.0 / 0.00 | 1.0 / 0.00 | 1.0 / 0.00 | 1.1 / 0.89 | 2.0 / 15.38 | 3.6 / 16.71 | 5.9 / 17.35 |
| GA crossover, copies kept | 18.9 / 16.37 | 18.6 / 10.04 | 18.4 / 5.62 | 16.4 / 3.61 | 5.4 / 1.35 [14] | — | — |
| GA diffusion, no elitism | 4.2 / 8.21 | 4.1 / 7.77 | 4.1 / 7.80 | 4.0 / 7.76 | 4.0 / 7.56 | 4.1 / 7.45 | 3.7 / 7.81 |

The population is the current state of each chain, the members of population MH and of a genetic algorithm, and the local minima of the climbs of greedy search that finished. A reversed edge counts twice. Read at the end of the round in which the method reached k evaluations, so a population may be that of a few more.
Over the runs that finished and reached k evaluations, [k] their number when it is smaller.
greedy, restarts: no climb finished on 0 of 100 datasets; there its population is the lowest graph it evaluated.

### E3, pooled + W λ=1, hidden targets, n=8: units of time since the lowest loss in the population last fell / units elapsed, medians

| method (unit) | 64 | 128 | 256 | 512 | 1024 | 2048 | 4096 |
|---|---|---|---|---|---|---|---|
| MH uniform (steps of each chain) | 1 / 16 | 2 / 48 | 4 / 80 | 22 / 160 | 134 / 384 | 593 / 1304 | 4948 / 6656 |
| population MH (steps of the population) | 14 / 80 | 16 / 160 | 22 / 320 | 52 / 672 | 170 / 1472 | 994 / 3600 | 6764 / 11626 |
| MH T=0.3 (steps of each chain) | 1 / 16 | 3 / 48 | 8 / 80 | 26 / 160 | 359 / 656 [99] | 4380 / 9888 [65] | 154 / 34992 [5] |
| MH T=0.1 (steps of each chain) | 2 / 16 | 3 / 48 | 8 / 80 | 30 / 176 | 4851 / 5472 [75] | 30018 / 30328 [2] | — |
| GA crossover (generations) | 2 / 7 | 1 / 15 | 1 / 29 | 3 / 57 | 36 / 122 | 611 / 690 [94] | 4677 / 4759 [33] |
| GA diffusion (generations) | 2 / 18 | 4 / 43 | 8 / 93 | 30 / 188 | 101 / 386 | 258 / 813 | 453 / 1640 |
| greedy, restarts (climbs) | 0 / 1 | 0 / 1 | 0 / 1 | 0 / 1 | 1 / 2 | 2 / 4 | 6 / 7 |
| GA crossover, copies kept (generations) | 2 / 7 | 1 / 15 | 1 / 29 | 4 / 57 | 38 / 123 [14] | — | — |
| GA diffusion, no elitism (generations) | 4 / 14 | 13 / 34 | 30 / 74 | 75 / 153 | 169 / 311 | 290 / 627 | 552 / 1268 |

Read at the end of the round in which the method reached k evaluations, so a population may be that of a few more. A loss that ties the lowest one is no improvement. Over the runs that finished and reached k evaluations, [k] their number when it is smaller.

### E3 e3_n8_hidden: failures (variant, cause, count)

| variant | cause | count |
|---|---|---|
| none |  | 0 |

### E3, pooled + W λ=1, hidden targets, n=10: the best loss after k evaluations reaches the exact minimum (share)

| method | 128 | 256 | 512 | 1024 | 2048 | 4096 | 8192 |
|---|---|---|---|---|---|---|---|
| MH uniform | 0.000 | 0.000 | 0.000 | 0.010 | 0.080 | 0.250 | 0.490 |
| population MH | 0.000 | 0.000 | 0.000 | 0.000 | 0.020 | 0.160 | 0.430 |
| MH T=0.3 | 0.000 | 0.000 | 0.000 | 0.010 | 0.040 | 0.090 | 0.120 |
| MH T=0.1 | 0.000 | 0.000 | 0.000 | 0.010 | 0.040 | 0.040 | 0.040 |
| GA crossover | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| GA diffusion | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| greedy, restarts | 0.000 | 0.000 | 0.000 | 0.120 | 0.290 | 0.300 | 0.320 |
| GA crossover, copies kept | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| GA diffusion, no elitism | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |

The truth is an exact minimiser on 0.790 of the datasets and the unique one on 0.790.
A share of successes counts a failed run as no success, over the datasets that have an exact reference; [k failed] counts such runs. Other cells are over the runs that finished, [k] their number when it is smaller.

### E3, pooled + W λ=1, hidden targets, n=10: mass of π on the graphs evaluated after k evaluations, median [quartiles]

| method | 128 | 256 | 512 | 1024 | 2048 | 4096 | 8192 |
|---|---|---|---|---|---|---|---|
| MH uniform | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.340] | 0.513 [0.000, 0.948] |
| population MH | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.044] | 0.032 [0.000, 0.863] |
| MH T=0.3 | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] |
| MH T=0.1 | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] |
| GA crossover | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] |
| GA diffusion | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] |
| greedy, restarts | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.389] | 0.000 [0.000, 0.452] | 0.000 [0.000, 0.498] |
| GA crossover, copies kept | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] |
| GA diffusion, no elitism | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] |

π(G) ∝ exp(-J(G)) over the DAGs, J the loss of the criterion with its price. The mass of π on the distinct graphs a method evaluated is the accuracy of its weights estimate (each graph weighted by exp(-J)): the total variation of that estimate to π is 1 minus the mass.

### E3, pooled + W λ=1, hidden targets, n=10: cost of the whole run

| method | evaluated graphs, smallest | evaluated graphs, mean | stopped by the cap | proposals, mean | local computations, mean | of them fits | seconds, mean | cyclic children |
|---|---|---|---|---|---|---|---|---|
| MH uniform | 8192 | 8192 | 0.00 | 38432 | 1696 | 853 | 7.47 | — |
| population MH | 8192 | 8192 | 0.00 | 20825 | 2382 | 1196 | 8.15 | — |
| MH T=0.3 | 1894 | 5066 | 0.91 | 395170 | 1317 | 664 | 25.74 | — |
| MH T=0.1 | 1224 | 2411 | 1.00 | 409600 | 1163 | 587 | 16.20 | — |
| GA crossover | 2624 | 6618 | 0.77 | 374966 | 1251 | 631 | 19.75 | 0.419 |
| GA diffusion | 8192 | 8192 | 0.00 | 113019 | 1769 | 889 | 6.11 | 0.906 |
| greedy, restarts | 8192 | 8192 | 0.00 | 8493 | 1950 | 980 | 2.18 | — |
| GA crossover, copies kept | 1164 | 1621 | 1.00 | 409600 | 1095 | 552 | 15.73 | 0.381 |
| GA diffusion, no elitism | 8192 | 8192 | 0.00 | 114475 | 9258 | 4634 | 15.02 | 0.925 |

The budget is B=8192 evaluated graphs; a run also stops after 50 B proposals, a cap checked between rounds. Greedy search is charged every move it scanned. Local computations are fits and instability evaluations. Cyclic children: their share among the children of the completed generations of a genetic algorithm, dropped or, with repair, repaired. Every column is over the runs that finished, [k] their number when it is smaller.
The seconds of the methods that read the effect tests of the dataset (GA diffusion; GA diffusion, no elitism) leave the tests out: they are computed once per dataset before the methods run, 3.8e-05 s on average over 100 datasets.

### E3, pooled + W λ=1, hidden targets, n=10: diversity of the population after k evaluations, distinct graphs / mean edges in which two members differ

| method | 128 | 256 | 512 | 1024 | 2048 | 4096 | 8192 |
|---|---|---|---|---|---|---|---|
| MH uniform | 4.0 / 34.71 | 4.0 / 34.52 | 4.0 / 33.13 | 4.0 / 30.07 | 4.0 / 27.48 | 4.0 / 24.81 | 4.0 / 21.41 |
| population MH | 8.0 / 34.10 | 8.0 / 35.44 | 8.0 / 35.56 | 8.0 / 33.35 | 8.0 / 29.64 | 8.0 / 27.15 | 8.0 / 24.94 |
| MH T=0.3 | 4.0 / 34.60 | 4.0 / 34.61 | 4.0 / 32.65 | 4.0 / 29.48 | 4.0 / 27.81 [99] | 4.0 / 26.66 [68] | 4.0 / 21.50 [9] |
| MH T=0.1 | 4.0 / 34.61 | 4.0 / 34.49 | 4.0 / 32.60 | 4.0 / 29.23 | 4.0 / 27.10 [72] | — | — |
| GA crossover | 20.0 / 13.43 | 20.0 / 7.59 | 20.0 / 6.12 | 20.0 / 3.77 | 20.0 / 2.47 | 20.0 / 2.48 [92] | 20.0 / 2.06 [23] |
| GA diffusion | 5.0 / 5.90 | 5.0 / 4.99 | 5.0 / 4.04 | 5.0 / 3.02 | 5.0 / 2.49 | 5.0 / 2.49 | 5.0 / 2.51 |
| greedy, restarts | 1.0 / 0.00 | 1.0 / 0.00 | 1.0 / 0.00 | 1.1 / 0.98 | 1.9 / 18.58 | 3.2 / 23.98 | 5.0 / 25.09 |
| GA crossover, copies kept | 18.8 / 12.16 | 19.1 / 7.35 | 18.9 / 5.49 | 16.4 / 3.24 | 4.0 / 1.85 [3] | — | — |
| GA diffusion, no elitism | 2.5 / 6.08 | 2.5 / 6.39 | 2.4 / 6.50 | 2.7 / 6.28 | 2.3 / 6.12 | 2.4 / 6.16 | 2.1 / 5.44 |

The population is the current state of each chain, the members of population MH and of a genetic algorithm, and the local minima of the climbs of greedy search that finished. A reversed edge counts twice. Read at the end of the round in which the method reached k evaluations, so a population may be that of a few more.
Over the runs that finished and reached k evaluations, [k] their number when it is smaller.
greedy, restarts: no climb finished on 0 of 100 datasets; there its population is the lowest graph it evaluated.

### E3, pooled + W λ=1, hidden targets, n=10: units of time since the lowest loss in the population last fell / units elapsed, medians

| method (unit) | 128 | 256 | 512 | 1024 | 2048 | 4096 | 8192 |
|---|---|---|---|---|---|---|---|
| MH uniform (steps of each chain) | 2 / 32 | 4 / 80 | 7 / 144 | 28 / 304 | 228 / 736 | 752 / 2040 | 4526 / 7496 |
| population MH (steps of the population) | 17 / 160 | 22 / 320 | 30 / 656 | 86 / 1360 | 261 / 2912 | 1671 / 6992 | 8701 / 19740 |
| MH T=0.3 (steps of each chain) | 2 / 32 | 3 / 80 | 8 / 144 | 36 / 320 | 794 / 1440 [99] | 8686 / 19152 [68] | 66013 / 72256 [9] |
| MH T=0.1 (steps of each chain) | 2 / 32 | 3 / 80 | 9 / 144 | 52 / 336 | 6036 / 8800 [72] | — | — |
| GA crossover (generations) | 1 / 16 | 1 / 30 | 2 / 56 | 4 / 106 | 94 / 240 | 1468 / 1583 [92] | 13151 / 13335 [23] |
| GA diffusion (generations) | 7 / 91 | 12 / 206 | 32 / 408 | 71 / 770 | 223 / 1410 | 666 / 2720 | 1480 / 5509 |
| greedy, restarts (climbs) | 0 / 1 | 0 / 1 | 0 / 1 | 0 / 1 | 1 / 2 | 2 / 3 | 5 / 6 |
| GA crossover, copies kept (generations) | 1 / 16 | 1 / 30 | 1 / 56 | 5 / 107 | 83 / 299 [3] | — | — |
| GA diffusion, no elitism (generations) | 24 / 72 | 58 / 162 | 166 / 342 | 336 / 702 | 726 / 1426 | 1516 / 2849 | 3061 / 5722 |

Read at the end of the round in which the method reached k evaluations, so a population may be that of a few more. A loss that ties the lowest one is no improvement. Over the runs that finished and reached k evaluations, [k] their number when it is smaller.

### E3 e3_n10_hidden: failures (variant, cause, count)

| variant | cause | count |
|---|---|---|
| none |  | 0 |
