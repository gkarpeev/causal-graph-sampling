### Collection: the true graph is the unique exact minimiser (share)

| criterion | synthetic (2640) | lab (1696) | all (4336) |
|---|---|---|---|
| no stability term | 0.809 | 0.761 | 0.790 |
| stability term | 0.910 | 0.835 | 0.881 |
| doubled edge price | 0.920 | 0.841 | 0.889 |
| fitted edge price | 0.911 | 0.834 | 0.881 |

A tie with the truth counts as a miss here, the truth being right only as the unique exact minimiser, and so it does in the tables of the exact minimisers, of the final choice of a method and of the rule 'lowest loss'. The rules 'most frequent', 'median probability' and 'shortlist' of the samplers return one graph each by their own rule (the first visited of equally frequent states; the edges in more than half of the kept states; among the most frequent states, the lowest J, the more frequent of equal ones), and that graph is right when it is the truth.
Doubled edge price: J without the stability term plus ln(m)/2 per edge, twice the price J charges. Fitted edge price: J without the stability term plus gamma |G|, gamma fitted in each kind of sample.
A share of successes is over the samples that were rebuilt, a failed run of the criterion (its enumeration; for the fitted price, the profile, or the fit of gamma, which a kind lacks when none of its samples has both the stability term and the profile) counted as no success: [k failed] counts such runs. Other cells are over the runs that finished, [k] their number when it is smaller.

### Collection: McNemar of the stability term against each other criterion on 'the exact minimiser is the true graph'

| against | synthetic | lab | all |
|---|---|---|---|
| no stability term | 227:26 p=<1e-4 | 122:19 p=<1e-4 | 349:45 p=<1e-4 |
| doubled edge price | 21:43 p=0.0081 | 14:32 p=0.011 | 35:75 p=0.00017 |
| fitted edge price | 19:20 p=1 | 17:19 p=0.87 | 36:39 p=0.82 |

a:b = base samples where the stability term gives the truth on more copies : where the other criterion does.
Paired by base sample, the unit of every paired test here: the copies of a base at its levels share the simulated fields, so they are not independent. A base counts for a variant when the variant recovers the truth on more of its copies than the other does, as a tie when on as many; a:b counts bases. McNemar pairs every sample with a reference on which both rows were run, a failed run counted as a wrong answer: [a / b failed] counts the failed runs of each side, [n] the base samples paired when fewer than the column holds. Numbers are paired as their means over the copies of a base. Base samples of one group still share data. McNemar's p-values are exact two-sided; no p-value is corrected for the number of comparisons.
Base samples per column: synthetic 660, lab 424, all 1084

### Collection: mean number of edges of the exact minimisers

| graph | synthetic | lab | all |
|---|---|---|---|
| true graph | 2.727 | 2.217 | 2.528 |
| no stability term | 2.872 | 2.370 | 2.676 |
| stability term | 2.715 | 2.229 | 2.525 |
| doubled edge price | 2.684 | 2.192 | 2.492 |
| fitted edge price | 2.715 | 2.229 | 2.525 |

The graph of least loss; of graphs whose losses are equal, a criterion counts the first in the order of enumeration, while the fitted price counts the smaller number of edges k of least J + gamma k and, among the graphs of k edges, the first of least J in that order.
A share of successes is over the samples that were rebuilt, a failed run of the criterion (its enumeration; for the fitted price, the profile, or the fit of gamma, which a kind lacks when none of its samples has both the stability term and the profile) counted as no success: [k failed] counts such runs. Other cells are over the runs that finished, [k] their number when it is smaller.

### Collection: the fitted edge price

| samples | samples of the fit | gamma | gamma / mean ln(m)/2 | edges, stability term | edges, fitted price | the truth is the unique minimiser |
|---|---|---|---|---|---|---|
| synthetic | 2640 | 1.648 | 0.707 | 2.715 | 2.715 | 0.911 |
| lab | 1696 | 1.468 | 0.647 | 2.229 | 2.229 | 0.834 |
| all, one gamma | 4336 | 1.596 | 0.692 | 2.525 | 2.525 | 0.880 |

gamma is added per edge to J without the stability term, which already charges ln(m)/2 per edge; the doubled price is gamma = ln(m)/2. gamma is fitted as experiment 1 fits it: of 0, the middles between two steps of the edge count of the minimisers and 1 beyond the last step, never at a step, the smallest at which the mean edge count of the minimisers comes nearest that of the stability term, on the samples where the stability term and the profile ran, whose number the second column gives; the two mean edge counts and the mean ln(m)/2 are over those samples, the share of the truth over all samples of the row.
A share of successes is over the samples that were rebuilt, a failed run of the criterion (its enumeration; for the fitted price, the profile, or the fit of gamma, which a kind lacks when none of its samples has both the stability term and the profile) counted as no success: [k failed] counts such runs. Other cells are over the runs that finished, [k] their number when it is smaller.

### Collection: the true graph is the unique exact minimiser, by model

| model | kind | samples | no stability term | stability term | doubled edge price | fitted edge price |
|---|---|---|---|---|---|---|
| eq01 | synthetic | 240 | 0.833 | 0.958 | 0.979 | 0.950 |
| eq02 | synthetic | 240 | 0.646 | 0.650 | 0.625 | 0.658 |
| eq03 | synthetic | 240 | 0.896 | 0.996 | 0.996 | 0.996 |
| eq04 | synthetic | 240 | 0.808 | 0.975 | 0.979 | 0.975 |
| eq05 | synthetic | 240 | 0.908 | 0.958 | 0.975 | 0.971 |
| eq06 | synthetic | 240 | 0.846 | 0.887 | 0.887 | 0.892 |
| eq07 | synthetic | 240 | 0.787 | 0.942 | 0.979 | 0.938 |
| eq08 | synthetic | 240 | 0.700 | 0.921 | 0.942 | 0.908 |
| eq09 | synthetic | 240 | 0.867 | 0.904 | 0.900 | 0.900 |
| eq10 | synthetic | 240 | 0.846 | 0.971 | 1.000 | 0.979 |
| eq11 | synthetic | 240 | 0.758 | 0.850 | 0.854 | 0.850 |
| lab01-navier-stokes | lab | 240 | 0.917 | 0.988 | 1.000 | 0.979 |
| lab02-turbine | lab | 80 | 0.200 | 0.200 | 0.050 | 0.150 |
| lab04-maxwell | lab | 240 | 0.842 | 0.963 | 0.988 | 0.971 |
| lab06-rlc | lab | 240 | 0.950 | 1.000 | 1.000 | 0.992 |
| lab08-wave | lab | 240 | 0.838 | 0.929 | 0.963 | 0.946 |
| lab09-heat | lab | 240 | 0.613 | 0.608 | 0.608 | 0.629 |
| lab09-membrane | lab | 240 | 0.842 | 0.933 | 0.938 | 0.929 |
| lab10-maze | lab | 112 | 0.205 | 0.366 | 0.384 | 0.330 |
| lab11-euler | lab | 64 | 0.812 | 0.906 | 0.953 | 0.922 |

A share of successes is over the samples that were rebuilt, a failed run of the criterion (its enumeration; for the fitted price, the profile, or the fit of gamma, which a kind lacks when none of its samples has both the stability term and the profile) counted as no success: [k failed] counts such runs. Other cells are over the runs that finished, [k] their number when it is smaller.

### Collection, synthetic: edges where the stability term and the doubled price disagree

| edge | doubled price wrong: true edge lost | doubled price wrong: edge added | stability term wrong: true edge lost | stability term wrong: edge added |
|---|---|---|---|---|
| v → u_t | 0 | 0 | 0 | 3 |
| u → u_t | 0 | 1 | 0 | 8 |
| u_x → u_t | 0 | 1 | 0 | 4 |
| u_xx → u_t | 14 | 0 | 2 | 3 |
| u*u_x → u_t | 5 | 0 | 0 | 3 |
| v_x → u_t | 1 | 0 | 0 | 1 |
| u → v_t | 0 | 1 | 0 | 4 |
| v → v_t | 3 | 0 | 0 | 7 |
| u_x → v_t | 0 | 0 | 0 | 5 |
| u_xx → v_t | 0 | 0 | 0 | 6 |
| f_t → v_t | 0 | 0 | 0 | 3 |

22 samples where only the stability term gives the truth, 47 where only the doubled price does, among the 2640 of 2640 rebuilt samples where both ran; a sample counts once for each edge in which the wrong minimiser differs from the truth.
Lost by a tie alone, the first minimiser being the truth tied with another graph, so that no edge differs: 0 of the samples where only the stability term gives the truth, 0 of those where only the doubled price does.
These count samples where both ran, not base samples as the McNemar table does, which also counts a failed run as a wrong answer.

### Collection, lab: edges where the stability term and the doubled price disagree

| edge | doubled price wrong: true edge lost | doubled price wrong: edge added | stability term wrong: true edge lost | stability term wrong: edge added |
|---|---|---|---|---|
| v → u_t | 0 | 0 | 0 | 4 |
| u → u_t | 7 | 0 | 4 | 1 |
| u_x → u_t | 0 | 0 | 0 | 9 |
| u_xx → u_t | 12 | 0 | 2 | 2 |
| u → v_t | 0 | 1 | 0 | 7 |
| v → v_t | 2 | 0 | 0 | 4 |
| u_x → v_t | 0 | 1 | 0 | 6 |

23 samples where only the stability term gives the truth, 34 where only the doubled price does, among the 1696 of 1696 rebuilt samples where both ran; a sample counts once for each edge in which the wrong minimiser differs from the truth.
Lost by a tie alone, the first minimiser being the truth tied with another graph, so that no edge differs: 0 of the samples where only the stability term gives the truth, 0 of those where only the doubled price does.
These count samples where both ran, not base samples as the McNemar table does, which also counts a failed run as a wrong answer.

### Collection: failures (variant, cause, count)

| variant | cause | count |
|---|---|---|
| none |  | 0 |

### Equations: the subset, samples per model and level

| model | kind | available edges | level 0 | level 1 | level 2 | level 3 | train | validation | test | base samples |
|---|---|---|---|---|---|---|---|---|---|---|
| eq01 | synthetic | 10 | 8 | 8 | 8 | 8 | 24 | 3 | 5 | 32 |
| eq02 | synthetic | 10 | 8 | 8 | 8 | 8 | 20 | 6 | 6 | 32 |
| eq03 | synthetic | 6 | 8 | 8 | 8 | 8 | 24 | 4 | 4 | 32 |
| eq04 | synthetic | 10 | 8 | 8 | 8 | 8 | 23 | 5 | 4 | 32 |
| eq05 | synthetic | 6 | 8 | 8 | 8 | 8 | 24 | 5 | 3 | 32 |
| eq06 | synthetic | 6 | 8 | 8 | 8 | 8 | 25 | 6 | 1 | 32 |
| eq07 | synthetic | 10 | 8 | 8 | 8 | 8 | 26 | 3 | 3 | 32 |
| eq08 | synthetic | 10 | 8 | 8 | 8 | 8 | 22 | 6 | 4 | 32 |
| eq09 | synthetic | 4 | 8 | 8 | 8 | 8 | 24 | 4 | 4 | 32 |
| eq10 | synthetic | 10 | 8 | 8 | 8 | 8 | 20 | 6 | 6 | 32 |
| eq11 | synthetic | 10 | 8 | 8 | 8 | 8 | 23 | 6 | 3 | 32 |
| lab01-navier-stokes | lab | 5 | 8 | 8 | 8 | 8 | 22 | 4 | 6 | 32 |
| lab02-turbine | lab | 4 | 8 | 8 | 8 | 8 | 26 | 0 | 6 | 20 |
| lab04-maxwell | lab | 9 | 8 | 8 | 8 | 8 | 22 | 7 | 3 | 32 |
| lab06-rlc | lab | 5 | 8 | 8 | 8 | 8 | 24 | 3 | 5 | 32 |
| lab08-wave | lab | 4 | 8 | 8 | 8 | 8 | 22 | 5 | 5 | 32 |
| lab09-heat | lab | 3 | 8 | 8 | 8 | 8 | 20 | 5 | 7 | 32 |
| lab09-membrane | lab | 4 | 8 | 8 | 8 | 8 | 24 | 4 | 4 | 32 |
| lab10-maze | lab | 4 | 8 | 8 | 8 | 8 | 23 | 4 | 5 | 28 |
| lab11-euler | lab | 5 | 8 | 8 | 8 | 8 | 18 | 0 | 14 | 16 |

640 samples. Parts are those of the laboratory 4 split, kept as labels.

### Equations, stability term: the truth among all graphs

| measure | synthetic | lab | all |
|---|---|---|---|
| the truth is the unique minimiser of J | 0.915 | 0.778 | 0.853 |
| the truth is among the minimisers | 0.915 | 0.778 | 0.853 |
| tied minimisers, mean | 1.00 | 1.00 | 1.00 |
| rank of the truth, mean | 1.23 | 1.85 | 1.51 |
| rank of the truth, median / largest | 1 / 18 | 1 / 13 | 1 / 18 |
| π of the truth, mean | 0.813 | 0.720 | 0.771 |
| Hamming distance of the minimiser to the truth | 0.11 | 0.34 | 0.21 |
| exact edge marginals: Brier / ECE | 0.0104 / 0.0131 | 0.0586 / 0.0364 | 0.0257 / 0.0176 |

The rank counts the graphs of lower J than the truth, plus one. ECE: expected calibration error over ten bins.

### Equations, stability term: the truth among all graphs, by level

| measure | level 0, α=0 | level 1, α=1 | level 2, α=2 | level 3, α=4 |
|---|---|---|---|---|
| the truth is the unique minimiser of J | 0.894 | 0.894 | 0.900 | 0.725 |
| the truth is among the minimisers | 0.894 | 0.894 | 0.900 | 0.725 |
| tied minimisers, mean | 1.00 | 1.00 | 1.00 | 1.00 |
| rank of the truth, mean | 1.36 | 1.40 | 1.30 | 1.99 |
| rank of the truth, median / largest | 1 / 9 | 1 / 11 | 1 / 8 | 1 / 18 |
| π of the truth, mean | 0.814 | 0.815 | 0.796 | 0.660 |
| Hamming distance of the minimiser to the truth | 0.18 | 0.13 | 0.16 | 0.37 |
| exact edge marginals: Brier / ECE | 0.0201 / 0.0222 | 0.0164 / 0.0238 | 0.0215 / 0.0202 | 0.0450 / 0.0268 |

The rank counts the graphs of lower J than the truth, plus one. ECE: expected calibration error over ten bins.

### Equations, stability term: a minimiser of J is evaluated within the budget (share)

| method | synthetic | lab | all |
|---|---|---|---|
| MH uniform | 0.852 | 0.427 | 0.661 |
| MH lab 3 informed | 0.932 | 0.469 | 0.723 |
| population MH | 0.747 [320] | 1.000 [32] | 0.770 [352] |
| MH T=0.3 | 0.852 | 0.444 | 0.669 |
| GA crossover | 1.000 [224] | 0.875 [32] | 0.984 [256] |
| GA diffusion, no effect tests | 0.744 [320] | 0.391 [128] | 0.643 [448] |
| greedy, restarts | 0.736 | 0.142 | 0.469 |

A share of successes is over the samples with an exact reference on which the row was run, a failed run counted as no success: [n] is their number when the budget refused the method on some samples of the column, [k failed] the failed runs among them. Other cells are over the runs that finished, [k] their number when it is smaller than the samples of the column with an exact reference.

### Equations, stability term: evaluations to the first minimiser of J / B, median [Wilcoxon p against MH uniform]

| method | synthetic | lab | all |
|---|---|---|---|
| MH uniform | 0.232 | >1 | 0.625 |
| MH lab 3 informed | 0.213 [185:88 (ranks 27553.5:9847.5), p=<1e-4 (normal), bases: 273 ranked, 352 matched] | >1 [53:35 (ranks 2339:1577), p=0.11 (normal), bases: 88 ranked, 256 matched] | 0.531 [238:123 (ranks 45970.5:19370.5), p=<1e-4 (normal), bases: 361 ranked, 608 matched] |
| population MH | 0.311 [320] [77:209 (ranks 7536.5:33504.5), p=<1e-4 (normal), bases: 286 ranked, 320 matched of 352] | 0.320 [32] [7:25 (ranks 107.5:420.5), p=0.0034 (normal), bases: 32 ranked, 32 matched of 256] | 0.312 [352] [84:234 (ranks 9346:41375), p=<1e-4 (normal), bases: 318 ranked, 352 matched of 608] |
| MH T=0.3 | 0.227 [76:13 (ranks 3405:600), p=<1e-4 (normal), bases: 89 ranked, 352 matched] | >1 [15:4 (ranks 127.5:62.5), p=0.19 (normal), bases: 19 ranked, 256 matched] | 0.625 [91:17 (ranks 4812:1074), p=<1e-4 (normal), bases: 108 ranked, 608 matched] |
| GA crossover | 0.420 [224] [25:199 (ranks 1147:24053), p=<1e-4 (normal), bases: 224 ranked, 224 matched of 352] | 0.551 [32] [3:29 (ranks 29:499), p=<1e-4 (normal), bases: 32 ranked, 32 matched of 256] | 0.424 [256] [28:228 (ranks 1585:31311), p=<1e-4 (normal), bases: 256 ranked, 256 matched of 608] |
| GA diffusion, no effect tests | 0.314 [320] [71:219 (ranks 6256:35939), p=<1e-4 (normal), bases: 290 ranked, 320 matched of 352] | >1 [128] [17:58 (ranks 631.5:2218.5), p=<1e-4 (normal), bases: 75 ranked, 112 matched of 256] | 0.422 [448] [88:277 (ranks 10837.5:55957.5), p=<1e-4 (normal), bases: 365 ranked, 432 matched of 608] |
| greedy, restarts | 0.105 [177:137 (ranks 25438.5:24016.5), p=0.66 (normal), bases: 314 ranked, 352 matched] | >1 [23:90 (ranks 728.5:5712.5), p=<1e-4 (normal), bases: 113 ranked, 256 matched] | >1 [200:227 (ranks 34612.5:56765.5), p=<1e-4 (normal), bases: 427 ranked, 608 matched] |

Evaluations up to the first minimiser of J divided by the budget B; a run without a hit counts as (B + 1) / B, and '>1', a median above 1, means that at least half of the runs had none. In brackets the Wilcoxon signed-rank test against MH uniform on the means over the copies of each base sample, on the samples where both ran: a:b, the bases where the row needed fewer evaluations : where MH uniform did, with the sums of their ranks (ranks x:y); the p-value; then the bases ranked, those whose two means differ (a + b: the test drops equal ones), and the bases matched, where both rows ran, 'of m' when fewer than the m of the column with an exact reference.
Wilcoxon signed-rank: equal pairs are dropped first; p from the exact distribution of the statistic (exact) when no two absolute differences are equal and at most 50 pairs differ, otherwise from its normal approximation with the correction for ties (normal).
Ranks x:y beside the counts a:b of the pairs in which each side is ahead: the sums of the ranks of the absolute differences over those pairs, in the same order, equal pairs left out and equal differences given their mean rank. The signed-rank test reads the ranks, not the counts: a side can be ahead in more pairs and behind by the sums of ranks, and the test then leans to the side of the larger sum.
Paired by base sample, the unit of every paired test here: the copies of a base at its levels share the simulated fields, so they are not independent. A base counts for a variant when the variant recovers the truth on more of its copies than the other does, as a tie when on as many; a:b counts bases. McNemar pairs every sample with a reference on which both rows were run, a failed run counted as a wrong answer: [a / b failed] counts the failed runs of each side, [n] the base samples paired when fewer than the column holds. Numbers are paired as their means over the copies of a base. Base samples of one group still share data. McNemar's p-values are exact two-sided; no p-value is corrected for the number of comparisons.
A share of successes is over the samples with an exact reference on which the row was run, a failed run counted as no success: [n] is their number when the budget refused the method on some samples of the column, [k failed] the failed runs among them. Other cells are over the runs that finished, [k] their number when it is smaller than the samples of the column with an exact reference.
Base samples per column: synthetic 352, lab 256, all 608

### Equations, stability term: the final choice is the truth (share)

| method | synthetic | lab | all |
|---|---|---|---|
| exact minimiser | 0.915 | 0.778 | 0.853 |
| MH uniform | 0.770 | 0.368 | 0.589 |
| MH lab 3 informed | 0.847 | 0.389 | 0.641 |
| population MH | 0.669 [320] | 0.938 [32] | 0.693 [352] |
| MH T=0.3 | 0.770 | 0.368 | 0.589 |
| GA crossover | 0.897 [224] | 0.844 [32] | 0.891 [256] |
| GA diffusion, no effect tests | 0.669 [320] | 0.383 [128] | 0.587 [448] |
| greedy, restarts | 0.656 | 0.104 | 0.408 |

The final choice is the graph of the lowest computed J among the first B evaluated: of equal numbers the first evaluated, of two J tied only up to rounding (within 1e-9 times the larger of 1 and |J|) the smaller number, whichever came first; its distances are those of that graph. It counts as the truth only when no other of those graphs ties its J within that tolerance, since which of tied graphs has the smaller number is an accident of rounding. Runs with more than one graph at the lowest J: none.
A share of successes is over the samples with an exact reference on which the row was run, a failed run counted as no success: [n] is their number when the budget refused the method on some samples of the column, [k failed] the failed runs among them. Other cells are over the runs that finished, [k] their number when it is smaller than the samples of the column with an exact reference.

### Equations, stability term: structural Hamming distance of the final choice to the truth, mean

| method | synthetic | lab | all |
|---|---|---|---|
| exact minimiser | 0.11 | 0.34 | 0.21 |
| MH uniform | 0.33 | 1.18 | 0.72 |
| MH lab 3 informed | 0.20 | 1.07 | 0.60 |
| population MH | 0.62 [320] | 0.06 [32] | 0.57 [352] |
| MH T=0.3 | 0.33 | 1.17 | 0.71 |
| GA crossover | 0.12 [224] | 0.19 [32] | 0.13 [256] |
| GA diffusion, no effect tests | 0.59 [320] | 1.13 [128] | 0.75 [448] |
| greedy, restarts | 0.37 | 1.97 | 1.09 |

The final choice is the graph of the lowest computed J among the first B evaluated: of equal numbers the first evaluated, of two J tied only up to rounding (within 1e-9 times the larger of 1 and |J|) the smaller number, whichever came first; its distances are those of that graph. It counts as the truth only when no other of those graphs ties its J within that tolerance, since which of tied graphs has the smaller number is an accident of rounding. Runs with more than one graph at the lowest J: none.
A share of successes is over the samples with an exact reference on which the row was run, a failed run counted as no success: [n] is their number when the budget refused the method on some samples of the column, [k failed] the failed runs among them. Other cells are over the runs that finished, [k] their number when it is smaller than the samples of the column with an exact reference.

### Equations, stability term: calibration of the sampled edge frequencies against the true edges

| row | synthetic | lab | all |
|---|---|---|---|
| exact minimiser: exact π | 0.0104 / 0.0131 | 0.0586 / 0.0364 | 0.0257 / 0.0176 |
| MH uniform | 0.0472 / 0.0172 | 0.2580 / 0.2358 | 0.1143 / 0.0833 |
| MH lab 3 informed | 0.0320 / 0.0183 | 0.2356 / 0.2094 | 0.0968 / 0.0655 |
| population MH | 0.0816 / 0.0658 [320] | 0.0083 / 0.0296 [32] | 0.0748 / 0.0574 [352] |
| MH T=0.3 | 0.0457 / 0.0303 | 0.2564 / 0.2407 | 0.1128 / 0.0934 |

Brier score / expected calibration error over ten bins.
A share of successes is over the samples with an exact reference on which the row was run, a failed run counted as no success: [n] is their number when the budget refused the method on some samples of the column, [k failed] the failed runs among them. Other cells are over the runs that finished, [k] their number when it is smaller than the samples of the column with an exact reference.

### Equations, stability term, by level: a minimiser of J is evaluated within the budget (share)

| method | level 0, α=0 | level 1, α=1 | level 2, α=2 | level 3, α=4 |
|---|---|---|---|---|
| MH uniform | 0.662 | 0.650 | 0.650 | 0.681 |
| MH lab 3 informed | 0.738 | 0.706 | 0.713 | 0.738 |
| population MH | 0.773 [88] | 0.750 [88] | 0.784 [88] | 0.773 [88] |
| MH T=0.3 | 0.662 | 0.656 | 0.681 | 0.675 |
| GA crossover | 0.984 [64] | 0.984 [64] | 0.969 [64] | 1.000 [64] |
| GA diffusion, no effect tests | 0.670 [112] | 0.634 [112] | 0.616 [112] | 0.652 [112] |
| greedy, restarts | 0.475 | 0.456 | 0.469 | 0.475 |

A share of successes is over the samples with an exact reference on which the row was run, a failed run counted as no success: [n] is their number when the budget refused the method on some samples of the column, [k failed] the failed runs among them. Other cells are over the runs that finished, [k] their number when it is smaller than the samples of the column with an exact reference.

### Equations, stability term, by level: evaluations to the first minimiser of J / B, median [Wilcoxon p against MH uniform]

| method | level 0, α=0 | level 1, α=1 | level 2, α=2 | level 3, α=4 |
|---|---|---|---|---|
| MH uniform | 0.625 | 0.688 | 0.500 | 0.750 |
| MH lab 3 informed | 0.531 [68:32 (ranks 3697.5:1352.5), p=<1e-4 (normal), bases: 100 ranked, 160 matched] | 0.562 [65:29 (ranks 3255:1210), p=0.00011 (normal), bases: 94 ranked, 160 matched] | 0.500 [54:28 (ranks 2377.5:1025.5), p=0.0018 (normal), bases: 82 ranked, 160 matched] | 0.562 [54:35 (ranks 2573:1432), p=0.02 (normal), bases: 89 ranked, 160 matched] |
| population MH | 0.314 [88] [20:58 (ranks 542:2539), p=<1e-4 (normal), bases: 78 ranked, 88 matched of 160] | 0.367 [88] [18:63 (ranks 409:2912), p=<1e-4 (normal), bases: 81 ranked, 88 matched of 160] | 0.268 [88] [24:58 (ranks 802.5:2600.5), p=<1e-4 (normal), bases: 82 ranked, 88 matched of 160] | 0.303 [88] [22:55 (ranks 603:2400), p=<1e-4 (normal), bases: 77 ranked, 88 matched of 160] |
| MH T=0.3 | 0.625 [18:4 (ranks 199.5:53.5), p=0.017 (normal), bases: 22 ranked, 160 matched] | 0.688 [28:3 (ranks 429:67), p=0.00038 (normal), bases: 31 ranked, 160 matched] | 0.500 [23:3 (ranks 311.5:39.5), p=0.00053 (normal), bases: 26 ranked, 160 matched] | 0.750 [22:7 (ranks 315.5:119.5), p=0.034 (normal), bases: 29 ranked, 160 matched] |
| GA crossover | 0.498 [64] [3:61 (ranks 36:2044), p=<1e-4 (normal), bases: 64 ranked, 64 matched of 160] | 0.408 [64] [12:52 (ranks 188:1892), p=<1e-4 (normal), bases: 64 ranked, 64 matched of 160] | 0.418 [64] [5:59 (ranks 97:1983), p=<1e-4 (normal), bases: 64 ranked, 64 matched of 160] | 0.383 [64] [8:56 (ranks 91:1989), p=<1e-4 (normal), bases: 64 ranked, 64 matched of 160] |
| GA diffusion, no effect tests | 0.432 [112] [27:70 (ranks 962.5:3790.5), p=<1e-4 (normal), bases: 97 ranked, 112 matched of 160] | 0.438 [112] [22:71 (ranks 786.5:3584.5), p=<1e-4 (normal), bases: 93 ranked, 112 matched of 160] | 0.361 [112] [18:70 (ranks 493.5:3422.5), p=<1e-4 (normal), bases: 88 ranked, 112 matched of 160] | 0.420 [112] [23:69 (ranks 718:3560), p=<1e-4 (normal), bases: 92 ranked, 112 matched of 160] |
| greedy, restarts | >1 [57:54 (ranks 2409:3807), p=0.04 (normal), bases: 111 ranked, 160 matched] | >1 [51:56 (ranks 2237.5:3540.5), p=0.043 (normal), bases: 107 ranked, 160 matched] | >1 [44:60 (ranks 1812.5:3647.5), p=0.0029 (normal), bases: 104 ranked, 160 matched] | >1 [48:63 (ranks 2262.5:3953.5), p=0.013 (normal), bases: 111 ranked, 160 matched] |

Evaluations up to the first minimiser of J divided by the budget B; a run without a hit counts as (B + 1) / B, and '>1', a median above 1, means that at least half of the runs had none. In brackets the Wilcoxon signed-rank test against MH uniform on the means over the copies of each base sample, on the samples where both ran: a:b, the bases where the row needed fewer evaluations : where MH uniform did, with the sums of their ranks (ranks x:y); the p-value; then the bases ranked, those whose two means differ (a + b: the test drops equal ones), and the bases matched, where both rows ran, 'of m' when fewer than the m of the column with an exact reference.
Wilcoxon signed-rank: equal pairs are dropped first; p from the exact distribution of the statistic (exact) when no two absolute differences are equal and at most 50 pairs differ, otherwise from its normal approximation with the correction for ties (normal).
Ranks x:y beside the counts a:b of the pairs in which each side is ahead: the sums of the ranks of the absolute differences over those pairs, in the same order, equal pairs left out and equal differences given their mean rank. The signed-rank test reads the ranks, not the counts: a side can be ahead in more pairs and behind by the sums of ranks, and the test then leans to the side of the larger sum.
Paired by base sample, the unit of every paired test here: the copies of a base at its levels share the simulated fields, so they are not independent. A base counts for a variant when the variant recovers the truth on more of its copies than the other does, as a tie when on as many; a:b counts bases. McNemar pairs every sample with a reference on which both rows were run, a failed run counted as a wrong answer: [a / b failed] counts the failed runs of each side, [n] the base samples paired when fewer than the column holds. Numbers are paired as their means over the copies of a base. Base samples of one group still share data. McNemar's p-values are exact two-sided; no p-value is corrected for the number of comparisons.
A share of successes is over the samples with an exact reference on which the row was run, a failed run counted as no success: [n] is their number when the budget refused the method on some samples of the column, [k failed] the failed runs among them. Other cells are over the runs that finished, [k] their number when it is smaller than the samples of the column with an exact reference.
Base samples per column: level 0, α=0 160, level 1, α=1 160, level 2, α=2 160, level 3, α=4 160

### Equations, stability term, by level: the final choice is the truth (share)

| method | level 0, α=0 | level 1, α=1 | level 2, α=2 | level 3, α=4 |
|---|---|---|---|---|
| exact minimiser | 0.894 | 0.894 | 0.900 | 0.725 |
| MH uniform | 0.631 | 0.625 | 0.600 | 0.500 |
| MH lab 3 informed | 0.688 | 0.669 | 0.656 | 0.550 |
| population MH | 0.750 [88] | 0.716 [88] | 0.761 [88] | 0.545 [88] |
| MH T=0.3 | 0.619 | 0.619 | 0.619 | 0.500 |
| GA crossover | 0.969 [64] | 0.938 [64] | 0.953 [64] | 0.703 [64] |
| GA diffusion, no effect tests | 0.652 [112] | 0.607 [112] | 0.607 [112] | 0.482 [112] |
| greedy, restarts | 0.438 | 0.431 | 0.438 | 0.325 |

The final choice is the graph of the lowest computed J among the first B evaluated: of equal numbers the first evaluated, of two J tied only up to rounding (within 1e-9 times the larger of 1 and |J|) the smaller number, whichever came first; its distances are those of that graph. It counts as the truth only when no other of those graphs ties its J within that tolerance, since which of tied graphs has the smaller number is an accident of rounding. Runs with more than one graph at the lowest J: none.
A share of successes is over the samples with an exact reference on which the row was run, a failed run counted as no success: [n] is their number when the budget refused the method on some samples of the column, [k failed] the failed runs among them. Other cells are over the runs that finished, [k] their number when it is smaller than the samples of the column with an exact reference.

### Equations, stability term, by level: structural Hamming distance of the final choice to the truth, mean

| method | level 0, α=0 | level 1, α=1 | level 2, α=2 | level 3, α=4 |
|---|---|---|---|---|
| exact minimiser | 0.18 | 0.13 | 0.16 | 0.37 |
| MH uniform | 0.64 | 0.70 | 0.72 | 0.80 |
| MH lab 3 informed | 0.51 | 0.55 | 0.62 | 0.70 |
| population MH | 0.51 [88] | 0.55 [88] | 0.41 [88] | 0.81 [88] |
| MH T=0.3 | 0.64 | 0.70 | 0.69 | 0.79 |
| GA crossover | 0.05 [64] | 0.06 [64] | 0.05 [64] | 0.38 [64] |
| GA diffusion, no effect tests | 0.64 [112] | 0.82 [112] | 0.69 [112] | 0.84 [112] |
| greedy, restarts | 1.06 | 1.07 | 1.06 | 1.18 |

The final choice is the graph of the lowest computed J among the first B evaluated: of equal numbers the first evaluated, of two J tied only up to rounding (within 1e-9 times the larger of 1 and |J|) the smaller number, whichever came first; its distances are those of that graph. It counts as the truth only when no other of those graphs ties its J within that tolerance, since which of tied graphs has the smaller number is an accident of rounding. Runs with more than one graph at the lowest J: none.
A share of successes is over the samples with an exact reference on which the row was run, a failed run counted as no success: [n] is their number when the budget refused the method on some samples of the column, [k failed] the failed runs among them. Other cells are over the runs that finished, [k] their number when it is smaller than the samples of the column with an exact reference.

### Equations, stability term, by level: calibration of the sampled edge frequencies against the true edges

| row | level 0, α=0 | level 1, α=1 | level 2, α=2 | level 3, α=4 |
|---|---|---|---|---|
| exact minimiser: exact π | 0.0201 / 0.0222 | 0.0164 / 0.0238 | 0.0215 / 0.0202 | 0.0450 / 0.0268 |
| MH uniform | 0.1065 / 0.0805 | 0.1138 / 0.0795 | 0.1108 / 0.0867 | 0.1263 / 0.0975 |
| MH lab 3 informed | 0.0855 / 0.0627 | 0.0893 / 0.0570 | 0.0985 / 0.0767 | 0.1141 / 0.0861 |
| population MH | 0.0657 / 0.0643 [88] | 0.0687 / 0.0655 [88] | 0.0700 / 0.0596 [88] | 0.0946 / 0.0723 [88] |
| MH T=0.3 | 0.1048 / 0.0911 | 0.1119 / 0.0884 | 0.1087 / 0.0917 | 0.1259 / 0.1085 |

Brier score / expected calibration error over ten bins.
A share of successes is over the samples with an exact reference on which the row was run, a failed run counted as no success: [n] is their number when the budget refused the method on some samples of the column, [k failed] the failed runs among them. Other cells are over the runs that finished, [k] their number when it is smaller than the samples of the column with an exact reference.

### Equations, stability term, by number of available edges: a minimiser of J is evaluated within the budget

| method | 3 edges, B=2 | 4 edges, B=4 | 5 edges, B=8 | 6 edges, B=16 | 9 edges, B=128 | 10 edges, B=256 |
|---|---|---|---|---|---|---|
| MH uniform | 0.094 | 0.394 | 0.427 | 0.625 | 1.000 | 1.000 |
| MH lab 3 informed | 0.094 | 0.369 | 0.594 | 0.917 | 1.000 | 1.000 |
| population MH | n/a | n/a | n/a | 0.156 | 1.000 | 1.000 |
| MH T=0.3 | 0.094 | 0.431 | 0.427 | 0.615 | 1.000 | 1.000 |
| GA crossover | n/a | n/a | n/a | n/a | 0.875 | 1.000 |
| GA diffusion, no effect tests | n/a | n/a | 0.188 | 0.146 | 1.000 | 1.000 |
| greedy, restarts | 0.000 | 0.256 | 0.000 | 0.031 | 1.000 | 1.000 |

A share of successes is over the samples with an exact reference on which the row was run, a failed run counted as no success: [n] is their number when the budget refused the method on some samples of the column, [k failed] the failed runs among them. Other cells are over the runs that finished, [k] their number when it is smaller than the samples of the column with an exact reference.

### Equations, stability term, by number of available edges: the final choice is the truth

| method | 3 edges, B=2 | 4 edges, B=4 | 5 edges, B=8 | 6 edges, B=16 | 9 edges, B=128 | 10 edges, B=256 |
|---|---|---|---|---|---|---|
| exact minimiser | 0.688 | 0.694 | 0.948 | 0.948 | 0.938 | 0.897 |
| MH uniform | 0.000 | 0.306 | 0.427 | 0.583 | 0.938 | 0.897 |
| MH lab 3 informed | 0.000 | 0.250 | 0.583 | 0.865 | 0.938 | 0.897 |
| population MH | n/a | n/a | n/a | 0.135 | 0.938 | 0.897 |
| MH T=0.3 | 0.000 | 0.312 | 0.427 | 0.573 | 0.938 | 0.897 |
| GA crossover | n/a | n/a | n/a | n/a | 0.844 | 0.897 |
| GA diffusion, no effect tests | n/a | n/a | 0.198 | 0.135 | 0.938 | 0.897 |
| greedy, restarts | 0.000 | 0.188 | 0.000 | 0.000 | 0.938 | 0.897 |

The final choice is the graph of the lowest computed J among the first B evaluated: of equal numbers the first evaluated, of two J tied only up to rounding (within 1e-9 times the larger of 1 and |J|) the smaller number, whichever came first; its distances are those of that graph. It counts as the truth only when no other of those graphs ties its J within that tolerance, since which of tied graphs has the smaller number is an accident of rounding. Runs with more than one graph at the lowest J: none.
A share of successes is over the samples with an exact reference on which the row was run, a failed run counted as no success: [n] is their number when the budget refused the method on some samples of the column, [k failed] the failed runs among them. Other cells are over the runs that finished, [k] their number when it is smaller than the samples of the column with an exact reference.

### Equations, stability term: the rule picks a minimiser of J / the truth (shares)

| sampler, samples | lowest loss | most frequent | median probability | shortlist |
|---|---|---|---|---|
| MH uniform, synthetic | 0.852 / 0.770 | 0.773 / 0.690 | 0.773 / 0.705 | 0.841 / 0.759 |
| MH uniform, lab | 0.427 / 0.368 | 0.319 / 0.253 | 0.299 / 0.243 | 0.427 / 0.368 |
| MH lab 3 informed, synthetic | 0.932 / 0.847 | 0.875 / 0.795 | 0.875 / 0.798 | 0.932 / 0.847 |
| MH lab 3 informed, lab | 0.469 / 0.389 | 0.344 / 0.288 | 0.309 / 0.260 | 0.465 / 0.385 |
| population MH, synthetic | 0.747 / 0.669 [320] | 0.694 / 0.622 [320] | 0.694 / 0.628 [320] | 0.722 / 0.647 [320] |
| population MH, lab | 1.000 / 0.938 [32] | 1.000 / 0.938 [32] | 0.969 / 0.906 [32] | 1.000 / 0.938 [32] |
| MH T=0.3, synthetic | 0.852 / 0.770 | 0.784 / 0.707 | 0.767 / 0.702 | 0.849 / 0.767 |
| MH T=0.3, lab | 0.444 / 0.368 | 0.312 / 0.260 | 0.295 / 0.253 | 0.444 / 0.368 |

The truth is the unique minimiser of J on a share of samples: synthetic 0.915, lab 0.778.
Lowest loss: among the states of each chain after its start, the burn-in included; the start itself is not among them. The other rules use the states after the burn-in, the first 0.25 of each chain.
The rule 'lowest loss' picks the truth only when no other state it reads ties its J. Runs with more than one state at the lowest J: none.
A share of successes is over the samples with an exact reference on which the row was run, a failed run counted as no success: [n] is their number when the budget refused the method on some samples of the column, [k failed] the failed runs among them. Other cells are over the runs that finished, [k] their number when it is smaller than the samples of the column with an exact reference.

### Equations, stability term: McNemar against the exact minimiser on 'the chosen graph is the truth'

| row | final choice, synthetic | final choice, lab | final choice, all | lowest loss | most frequent | median probability | shortlist |
|---|---|---|---|---|---|---|---|
| MH uniform | 0:51 p=<1e-4 | 8:122 p=<1e-4 | 8:173 p=<1e-4 | 8:173 p=<1e-4 | 3:223 p=<1e-4 | 6:224 p=<1e-4 | 8:177 p=<1e-4 |
| MH lab 3 informed | 0:24 p=<1e-4 | 6:112 p=<1e-4 | 6:136 p=<1e-4 | 6:136 p=<1e-4 | 4:179 p=<1e-4 | 6:185 p=<1e-4 | 6:137 p=<1e-4 |
| population MH | 0:78 p=<1e-4 [320] | 0:0 p=1 [32] | 0:78 p=<1e-4 [352] | 0:78 p=<1e-4 [352] | 0:93 p=<1e-4 [352] | 1:93 p=<1e-4 [352] | 0:85 p=<1e-4 [352] |
| MH T=0.3 | 0:51 p=<1e-4 | 8:122 p=<1e-4 | 8:173 p=<1e-4 | 8:173 p=<1e-4 | 7:220 p=<1e-4 | 9:226 p=<1e-4 | 8:174 p=<1e-4 |
| GA crossover | 0:0 p=1 [224] | 0:3 p=0.25 [32] | 0:3 p=0.25 [256] | — | — | — | — |
| GA diffusion, no effect tests | 0:78 p=<1e-4 [320] | 1:65 p=<1e-4 [112] | 1:143 p=<1e-4 [432] | — | — | — | — |
| greedy, restarts | 0:91 p=<1e-4 | 0:179 p=<1e-4 | 0:270 p=<1e-4 | — | — | — | — |

a:b = base samples where the row picks the truth on more copies : where exact minimiser does, by the same rule. The exact minimiser counts as the truth only when it is unique.
The final choice is the graph of the lowest computed J among the first B evaluated: of equal numbers the first evaluated, of two J tied only up to rounding (within 1e-9 times the larger of 1 and |J|) the smaller number, whichever came first; its distances are those of that graph. It counts as the truth only when no other of those graphs ties its J within that tolerance, since which of tied graphs has the smaller number is an accident of rounding. Runs with more than one graph at the lowest J, on the samples paired in each row (the row): none.
The rule 'lowest loss' picks the truth only when no other state it reads ties its J. Runs with more than one state at the lowest J, on the samples paired in each row (the row): none.
Paired by base sample, the unit of every paired test here: the copies of a base at its levels share the simulated fields, so they are not independent. A base counts for a variant when the variant recovers the truth on more of its copies than the other does, as a tie when on as many; a:b counts bases. McNemar pairs every sample with a reference on which both rows were run, a failed run counted as a wrong answer: [a / b failed] counts the failed runs of each side, [n] the base samples paired when fewer than the column holds. Numbers are paired as their means over the copies of a base. Base samples of one group still share data. McNemar's p-values are exact two-sided; no p-value is corrected for the number of comparisons.
Base samples per column: synthetic 352, lab 256, all 608

### Equations, stability term: McNemar against MH uniform on 'the chosen graph is the truth'

| row | final choice, synthetic | final choice, lab | final choice, all | lowest loss | most frequent | median probability | shortlist |
|---|---|---|---|---|---|---|---|
| MH lab 3 informed | 29:2 p=<1e-4 | 24:19 p=0.54 | 53:21 p=0.00026 | 53:21 p=0.00026 | 63:16 p=<1e-4 | 54:16 p=<1e-4 | 56:21 p=<1e-4 |
| population MH | 6:49 p=<1e-4 [320] | 0:0 p=1 [32] | 6:49 p=<1e-4 [352] | 6:49 p=<1e-4 [352] | 0:31 p=<1e-4 [352] | 0:35 p=<1e-4 [352] | 2:48 p=<1e-4 [352] |
| MH T=0.3 | 3:3 p=1 | 4:4 p=1 | 7:7 p=1 | 7:7 p=1 | 11:3 p=0.057 | 6:4 p=0.75 | 10:7 p=0.63 |
| GA crossover | 0:0 p=1 [224] | 0:3 p=0.25 [32] | 0:3 p=0.25 [256] | — | — | — | — |
| GA diffusion, no effect tests | 8:51 p=<1e-4 [320] | 9:29 p=0.0017 [112] | 17:80 p=<1e-4 [432] | — | — | — | — |
| greedy, restarts | 16:56 p=<1e-4 | 0:72 p=<1e-4 | 16:128 p=<1e-4 | — | — | — | — |

a:b = base samples where the row picks the truth on more copies : where MH uniform does, by the same rule. The exact minimiser counts as the truth only when it is unique.
The final choice is the graph of the lowest computed J among the first B evaluated: of equal numbers the first evaluated, of two J tied only up to rounding (within 1e-9 times the larger of 1 and |J|) the smaller number, whichever came first; its distances are those of that graph. It counts as the truth only when no other of those graphs ties its J within that tolerance, since which of tied graphs has the smaller number is an accident of rounding. Runs with more than one graph at the lowest J, on the samples paired in each row (the row / MH uniform): none.
The rule 'lowest loss' picks the truth only when no other state it reads ties its J. Runs with more than one state at the lowest J, on the samples paired in each row (the row / MH uniform): none.
Paired by base sample, the unit of every paired test here: the copies of a base at its levels share the simulated fields, so they are not independent. A base counts for a variant when the variant recovers the truth on more of its copies than the other does, as a tie when on as many; a:b counts bases. McNemar pairs every sample with a reference on which both rows were run, a failed run counted as a wrong answer: [a / b failed] counts the failed runs of each side, [n] the base samples paired when fewer than the column holds. Numbers are paired as their means over the copies of a base. Base samples of one group still share data. McNemar's p-values are exact two-sided; no p-value is corrected for the number of comparisons.
Base samples per column: synthetic 352, lab 256, all 608

### Equations, stability term: total variation between the kept states and π

| row | synthetic | lab | all |
|---|---|---|---|
| MH uniform | 0.266 (6114) | 0.701 (538) | 0.462 (3605) |
| MH lab 3 informed | 0.198 (6115) | 0.676 (538) | 0.413 (3605) |
| population MH | 0.316 (52818) [320] | 0.090 (29616) [32] | 0.296 (50709) [352] |
| MH T=0.3 | 0.342 (6115) | 0.705 (538) | 0.505 (3605) |

Mean total variation; in brackets the mean number of kept states, which bounds how close a sample of that size can be.
A share of successes is over the samples with an exact reference on which the row was run, a failed run counted as no success: [n] is their number when the budget refused the method on some samples of the column, [k failed] the failed runs among them. Other cells are over the runs that finished, [k] their number when it is smaller than the samples of the column with an exact reference.

### Equations, stability term: diversity at the end of the run

| method | synthetic | lab | all |
|---|---|---|---|
| MH uniform | 1.6 / 0.80 | 1.1 / 0.12 | 1.4 / 0.50 |
| MH lab 3 informed | 1.6 / 0.64 | 1.1 / 0.12 | 1.4 / 0.41 |
| population MH | 3.7 / 1.11 [320] | 2.0 / 0.37 [32] | 3.5 / 1.04 [352] |
| MH T=0.3 | 1.3 / 0.59 | 1.0 / 0.12 | 1.2 / 0.38 |
| GA crossover | 20.0 / 2.44 [224] | 20.0 / 2.60 [32] | 20.0 / 2.46 [256] |
| GA diffusion, no effect tests | 5.0 / 1.87 [320] | 4.7 / 2.02 [128] | 4.9 / 1.91 [448] |
| greedy, restarts | 1.1 / 0.04 | 1.0 / 0.00 | 1.0 / 0.02 |

Distinct graphs / mean number of edges in which two members differ, at the end of the run: the members of a population, the last states of the chains that ran, the local minima of the greedy search.
greedy, restarts: no climb finished on 384 of 640 samples; there its population is the lowest graph it evaluated.
A share of successes is over the samples with an exact reference on which the row was run, a failed run counted as no success: [n] is their number when the budget refused the method on some samples of the column, [k failed] the failed runs among them. Other cells are over the runs that finished, [k] their number when it is smaller than the samples of the column with an exact reference.

### Equations, stability term: cost

| method | distinct graphs (≤ B) | stopped by the cap | fits + instabilities up to B | child fits, whole run | child instabilities, whole run |
|---|---|---|---|---|---|
| MH uniform | 56 | 0.40 | 49 | 25 | 24 |
| MH lab 3 informed | 51 | 0.40 | 46 | 24 | 23 |
| population MH | 131 [352] | 0.67 [352] | 92 [352] | 47 [352] | 45 [352] |
| MH T=0.3 | 34 | 0.40 | 40 | 21 | 19 |
| GA crossover | 240 [256] | 0.00 [256] | 127 [256] | 65 [256] | 63 [256] |
| GA diffusion, no effect tests | 142 [448] | 0.00 [448] | 79 [448] | 40 [448] | 38 [448] |
| greedy, restarts | 101 | 0.00 | 59 | 30 | 29 |

Means over the samples. A fit or an instability is counted once per distinct subgraph of one child; an instability is a bootstrap of the fit with the intervened copies. A budget smaller than the starting graphs of a population refuses that method, so its means may cover fewer samples than the others'.
A share of successes is over the samples with an exact reference on which the row was run, a failed run counted as no success: [n] is their number when the budget refused the method on some samples of the column, [k failed] the failed runs among them. Other cells are over the runs that finished, [k] their number when it is smaller than the samples of the column with an exact reference.

### Equations, stability term: reliability of edge probabilities over all samples, share of true edges per bin (edges in the bin)

|  | [0.0, 0.1) | [0.1, 0.2) | [0.2, 0.3) | [0.3, 0.4) | [0.4, 0.5) | [0.5, 0.6) | [0.6, 0.7) | [0.7, 0.8) | [0.8, 0.9) | [0.9, 1.0] |
|---|---|---|---|---|---|---|---|---|---|---|
| exact minimiser: exact π | 0.010 (2556) | 0.159 (107) | 0.293 (41) | 0.190 (21) | 0.227 (22) | 0.381 (21) | 0.700 (20) | 0.632 (19) | 0.562 (16) | 0.976 (1497) |
| MH uniform | 0.069 (2443) | 0.300 (90) | 0.372 (78) | 0.571 (98) | 0.534 (58) | 0.562 (73) | 0.583 (144) | 0.733 (105) | 0.726 (106) | 0.869 (1125) |
| MH lab 3 informed | 0.061 (2427) | 0.186 (102) | 0.299 (77) | 0.446 (101) | 0.257 (35) | 0.586 (70) | 0.534 (163) | 0.802 (81) | 0.836 (122) | 0.901 (1142) |
| population MH | 0.014 (1865) | 0.429 (154) | 0.592 (157) | 0.651 (166) | 0.636 (66) | 0.662 (77) | 0.739 (23) | 0.500 (6) | 0.600 (5) | 0.995 (585) |
| MH T=0.3 | 0.069 (2541) | 0.591 (44) | 0.458 (59) | 0.610 (82) | 0.582 (55) | 0.612 (85) | 0.598 (132) | 0.765 (98) | 0.738 (107) | 0.870 (1117) |

Samples pooled in each row, of 640: exact minimiser 640, MH uniform 640, MH lab 3 informed 640, population MH 352, MH T=0.3 640. The exact row pools the samples with an exact reference, a sampler those of them on which it ran to the end; a row with no sample is not shown.

### Equations, stability term: the samplers against the lab 3 draws (stored), states after the burn-in, every tenth: the rule picks a minimiser of J / the truth (shares)

| sampler, samples | lowest loss | most frequent | median probability | shortlist |
|---|---|---|---|---|
| MH uniform, synthetic | 0.759 / 0.688 | 0.685 / 0.614 | 0.668 / 0.602 | 0.759 / 0.688 |
| MH uniform, lab | 0.229 / 0.205 | 0.184 / 0.156 | 0.184 / 0.156 | 0.229 / 0.205 |
| MH lab 3 informed, synthetic | 0.866 / 0.784 | 0.730 / 0.665 | 0.699 / 0.636 | 0.866 / 0.784 |
| MH lab 3 informed, lab | 0.247 / 0.222 | 0.181 / 0.153 | 0.181 / 0.153 | 0.247 / 0.222 |
| population MH, synthetic | 0.731 / 0.656 [320] | 0.697 / 0.625 [320] | 0.694 / 0.628 [320] | 0.713 / 0.637 [320] |
| population MH, lab | 1.000 / 0.938 [32] | 1.000 / 0.938 [32] | 0.969 / 0.906 [32] | 1.000 / 0.938 [32] |
| lab 3 draws (stored), synthetic | 1.000 / 0.915 | 0.989 / 0.912 | 0.983 / 0.915 | 1.000 / 0.915 |
| lab 3 draws (stored), lab | 1.000 / 0.778 | 0.993 / 0.781 | 0.979 / 0.785 | 1.000 / 0.778 |

The truth is the unique minimiser of J on a share of samples: synthetic 0.915, lab 0.778.
Both sides on the states that the laboratory 3 sampler of the build kept of its chains: of a chain of n steps, every 10th state after the first n·100/1000 (the stored chains ran 1000 steps), the rule 'lowest loss' also among those states alone. The rows are the samplers of exp(−J), the distribution the stored chains sampled, at temperature 1; a chain at another temperature T samples exp(−J/T) and is left out. The rows retain different numbers of states, whose means the table of the total variation prints: chains of other lengths and numbers, and population MH retains the state of each member at every step of the population. The other tables judge the new chains on all their states after the start (lowest loss) and on the states after the burn-in (the other rules), and leave the stored draws out.
The rule 'lowest loss' picks the truth only when no other state it reads ties its J. Runs with more than one state at the lowest J: none.
A share of successes is over the samples with an exact reference on which the row was run, a failed run counted as no success: [n] is their number when the budget refused the method on some samples of the column, [k failed] the failed runs among them. Other cells are over the runs that finished, [k] their number when it is smaller than the samples of the column with an exact reference.

### Equations, stability term: the samplers against the lab 3 draws (stored), states after the burn-in, every tenth: McNemar on 'the chosen graph is the truth'

| sampler | lowest loss | most frequent | median probability | shortlist |
|---|---|---|---|---|
| MH uniform | 6:241 p=<1e-4 | 7:279 p=<1e-4 | 6:283 p=<1e-4 | 6:241 p=<1e-4 |
| MH lab 3 informed | 5:199 p=<1e-4 | 8:263 p=<1e-4 | 6:272 p=<1e-4 | 5:199 p=<1e-4 |
| population MH | 0:82 p=<1e-4 [352] | 2:94 p=<1e-4 [352] | 1:95 p=<1e-4 [352] | 0:88 p=<1e-4 [352] |

a:b = base samples where the sampler picks the truth on more copies : where the lab 3 draws (stored) do, by the same rule.
Both sides on the states that the laboratory 3 sampler of the build kept of its chains: of a chain of n steps, every 10th state after the first n·100/1000 (the stored chains ran 1000 steps), the rule 'lowest loss' also among those states alone. The rows are the samplers of exp(−J), the distribution the stored chains sampled, at temperature 1; a chain at another temperature T samples exp(−J/T) and is left out. The rows retain different numbers of states, whose means the table of the total variation prints: chains of other lengths and numbers, and population MH retains the state of each member at every step of the population. The other tables judge the new chains on all their states after the start (lowest loss) and on the states after the burn-in (the other rules), and leave the stored draws out.
The rule 'lowest loss' picks the truth only when no other state it reads ties its J. Runs with more than one state at the lowest J, on the samples paired in each row (the sampler / the lab 3 draws (stored)): none.
Paired by base sample, the unit of every paired test here: the copies of a base at its levels share the simulated fields, so they are not independent. A base counts for a variant when the variant recovers the truth on more of its copies than the other does, as a tie when on as many; a:b counts bases. McNemar pairs every sample with a reference on which both rows were run, a failed run counted as a wrong answer: [a / b failed] counts the failed runs of each side, [n] the base samples paired when fewer than the column holds. Numbers are paired as their means over the copies of a base. Base samples of one group still share data. McNemar's p-values are exact two-sided; no p-value is corrected for the number of comparisons.
Base samples per column: all 608

### Equations, stability term: the samplers against the lab 3 draws (stored), states after the burn-in, every tenth: total variation to π and calibration

| row | total variation (kept), synthetic | total variation (kept), lab | total variation (kept), all | Brier / ECE, synthetic | Brier / ECE, lab | Brier / ECE, all |
|---|---|---|---|---|---|---|
| MH uniform | 0.318 (734) | 0.809 (65) | 0.539 (433) | 0.0678 / 0.0547 | 0.3456 / 0.3456 | 0.1563 / 0.1471 |
| MH lab 3 informed | 0.275 (734) | 0.802 (65) | 0.512 (433) | 0.0567 / 0.0521 | 0.3413 / 0.3423 | 0.1473 / 0.1445 |
| population MH | 0.316 (6339) [320] | 0.102 (3556) [32] | 0.296 (6086) [352] | 0.0877 / 0.0725 [320] | 0.0093 / 0.0382 [32] | 0.0804 / 0.0626 [352] |
| lab 3 draws (stored) | 0.036 (270) | 0.024 (270) | 0.031 (270) | 0.0105 / 0.0119 | 0.0586 / 0.0364 | 0.0258 / 0.0179 |

Mean total variation between the frequencies of the retained states and π, in brackets the mean number of retained states; Brier score / expected calibration error of the edge frequencies over ten bins.
Both sides on the states that the laboratory 3 sampler of the build kept of its chains: of a chain of n steps, every 10th state after the first n·100/1000 (the stored chains ran 1000 steps), the rule 'lowest loss' also among those states alone. The rows are the samplers of exp(−J), the distribution the stored chains sampled, at temperature 1; a chain at another temperature T samples exp(−J/T) and is left out. The rows retain different numbers of states, whose means the table of the total variation prints: chains of other lengths and numbers, and population MH retains the state of each member at every step of the population. The other tables judge the new chains on all their states after the start (lowest loss) and on the states after the burn-in (the other rules), and leave the stored draws out.
A share of successes is over the samples with an exact reference on which the row was run, a failed run counted as no success: [n] is their number when the budget refused the method on some samples of the column, [k failed] the failed runs among them. Other cells are over the runs that finished, [k] their number when it is smaller than the samples of the column with an exact reference.

### Equations, no stability term: the truth among all graphs

| measure | synthetic | lab | all |
|---|---|---|---|
| the truth is the unique minimiser of J | 0.812 | 0.705 | 0.764 |
| the truth is among the minimisers | 0.812 | 0.705 | 0.764 |
| tied minimisers, mean | 1.00 | 1.00 | 1.00 |
| rank of the truth, mean | 2.31 | 2.07 | 2.20 |
| rank of the truth, median / largest | 1 / 98 | 1 / 13 | 1 / 98 |
| π of the truth, mean | 0.422 | 0.496 | 0.455 |
| Hamming distance of the minimiser to the truth | 0.22 | 0.42 | 0.31 |
| exact edge marginals: Brier / ECE | 0.0286 / 0.0964 | 0.0754 / 0.0951 | 0.0435 / 0.0960 |

The rank counts the graphs of lower J than the truth, plus one. ECE: expected calibration error over ten bins.

### Equations, no stability term: the truth among all graphs, by level

| measure | level 0, α=0 | level 1, α=1 | level 2, α=2 | level 3, α=4 |
|---|---|---|---|---|
| the truth is the unique minimiser of J | 0.787 | 0.800 | 0.794 | 0.675 |
| the truth is among the minimisers | 0.787 | 0.800 | 0.794 | 0.675 |
| tied minimisers, mean | 1.00 | 1.00 | 1.00 | 1.00 |
| rank of the truth, mean | 1.57 | 1.61 | 1.64 | 3.99 |
| rank of the truth, median / largest | 1 / 10 | 1 / 11 | 1 / 14 | 1 / 98 |
| π of the truth, mean | 0.472 | 0.475 | 0.475 | 0.399 |
| Hamming distance of the minimiser to the truth | 0.30 | 0.23 | 0.27 | 0.44 |
| exact edge marginals: Brier / ECE | 0.0405 / 0.0935 | 0.0360 / 0.0987 | 0.0381 / 0.0924 | 0.0595 / 0.0995 |

The rank counts the graphs of lower J than the truth, plus one. ECE: expected calibration error over ten bins.

### Equations, no stability term: a minimiser of J is evaluated within the budget (share)

| method | synthetic | lab | all |
|---|---|---|---|
| MH uniform | 0.844 | 0.420 | 0.653 |
| MH lab 3 informed | 0.940 | 0.455 | 0.722 |
| population MH | 0.747 [320] | 1.000 [32] | 0.770 [352] |
| MH T=0.3 | 0.844 | 0.434 | 0.659 |
| GA crossover | 1.000 [224] | 0.906 [32] | 0.988 [256] |
| GA diffusion, no effect tests | 0.744 [320] | 0.383 [128] | 0.641 [448] |
| greedy, restarts | 0.727 | 0.142 | 0.464 |

A share of successes is over the samples with an exact reference on which the row was run, a failed run counted as no success: [n] is their number when the budget refused the method on some samples of the column, [k failed] the failed runs among them. Other cells are over the runs that finished, [k] their number when it is smaller than the samples of the column with an exact reference.

### Equations, no stability term: evaluations to the first minimiser of J / B, median [Wilcoxon p against MH uniform]

| method | synthetic | lab | all |
|---|---|---|---|
| MH uniform | 0.297 | >1 | 0.688 |
| MH lab 3 informed | 0.240 [197:89 (ranks 31150.5:9890.5), p=<1e-4 (normal), bases: 286 ranked, 352 matched] | >1 [51:40 (ranks 2224:1962), p=0.6 (normal), bases: 91 ranked, 256 matched] | 0.562 [248:129 (ranks 50003.5:21249.5), p=<1e-4 (normal), bases: 377 ranked, 608 matched] |
| population MH | 0.357 [320] [95:191 (ranks 9818.5:31222.5), p=<1e-4 (normal), bases: 286 ranked, 320 matched of 352] | 0.352 [32] [9:23 (ranks 106:422), p=0.0031 (normal), bases: 32 ranked, 32 matched of 256] | 0.357 [352] [104:214 (ranks 11875.5:38845.5), p=<1e-4 (normal), bases: 318 ranked, 352 matched of 608] |
| MH T=0.3 | 0.240 [154:14 (ranks 13015.5:1180.5), p=<1e-4 (normal), bases: 168 ranked, 352 matched] | >1 [25:5 (ranks 390.5:74.5), p=0.0011 (normal), bases: 30 ranked, 256 matched] | 0.688 [179:19 (ranks 17838.5:1862.5), p=<1e-4 (normal), bases: 198 ranked, 608 matched] |
| GA crossover | 0.422 [224] [36:185 (ranks 2283.5:22247.5), p=<1e-4 (normal), bases: 221 ranked, 224 matched of 352] | 0.453 [32] [3:29 (ranks 46:482), p=<1e-4 (normal), bases: 32 ranked, 32 matched of 256] | 0.422 [256] [39:214 (ranks 2992:29139), p=<1e-4 (normal), bases: 253 ranked, 256 matched of 608] |
| GA diffusion, no effect tests | 0.342 [320] [89:199 (ranks 9570:32046), p=<1e-4 (normal), bases: 288 ranked, 320 matched of 352] | >1 [128] [17:57 (ranks 625:2150), p=<1e-4 (normal), bases: 74 ranked, 112 matched of 256] | 0.422 [448] [106:256 (ranks 14691.5:51011.5), p=<1e-4 (normal), bases: 362 ranked, 432 matched of 608] |
| greedy, restarts | 0.105 [190:121 (ranks 27574:20942), p=0.037 (normal), bases: 311 ranked, 352 matched] | >1 [25:87 (ranks 814.5:5513.5), p=<1e-4 (normal), bases: 112 ranked, 256 matched] | >1 [215:208 (ranks 38704.5:50971.5), p=0.015 (normal), bases: 423 ranked, 608 matched] |

Evaluations up to the first minimiser of J divided by the budget B; a run without a hit counts as (B + 1) / B, and '>1', a median above 1, means that at least half of the runs had none. In brackets the Wilcoxon signed-rank test against MH uniform on the means over the copies of each base sample, on the samples where both ran: a:b, the bases where the row needed fewer evaluations : where MH uniform did, with the sums of their ranks (ranks x:y); the p-value; then the bases ranked, those whose two means differ (a + b: the test drops equal ones), and the bases matched, where both rows ran, 'of m' when fewer than the m of the column with an exact reference.
Wilcoxon signed-rank: equal pairs are dropped first; p from the exact distribution of the statistic (exact) when no two absolute differences are equal and at most 50 pairs differ, otherwise from its normal approximation with the correction for ties (normal).
Ranks x:y beside the counts a:b of the pairs in which each side is ahead: the sums of the ranks of the absolute differences over those pairs, in the same order, equal pairs left out and equal differences given their mean rank. The signed-rank test reads the ranks, not the counts: a side can be ahead in more pairs and behind by the sums of ranks, and the test then leans to the side of the larger sum.
Paired by base sample, the unit of every paired test here: the copies of a base at its levels share the simulated fields, so they are not independent. A base counts for a variant when the variant recovers the truth on more of its copies than the other does, as a tie when on as many; a:b counts bases. McNemar pairs every sample with a reference on which both rows were run, a failed run counted as a wrong answer: [a / b failed] counts the failed runs of each side, [n] the base samples paired when fewer than the column holds. Numbers are paired as their means over the copies of a base. Base samples of one group still share data. McNemar's p-values are exact two-sided; no p-value is corrected for the number of comparisons.
A share of successes is over the samples with an exact reference on which the row was run, a failed run counted as no success: [n] is their number when the budget refused the method on some samples of the column, [k failed] the failed runs among them. Other cells are over the runs that finished, [k] their number when it is smaller than the samples of the column with an exact reference.
Base samples per column: synthetic 352, lab 256, all 608

### Equations, no stability term: the final choice is the truth (share)

| method | synthetic | lab | all |
|---|---|---|---|
| exact minimiser | 0.812 | 0.705 | 0.764 |
| MH uniform | 0.670 | 0.347 | 0.525 |
| MH lab 3 informed | 0.756 | 0.358 | 0.577 |
| population MH | 0.578 [320] | 0.906 [32] | 0.608 [352] |
| MH T=0.3 | 0.676 | 0.358 | 0.533 |
| GA crossover | 0.768 [224] | 0.812 [32] | 0.773 [256] |
| GA diffusion, no effect tests | 0.578 [320] | 0.383 [128] | 0.522 [448] |
| greedy, restarts | 0.571 | 0.101 | 0.359 |

The final choice is the graph of the lowest computed J among the first B evaluated: of equal numbers the first evaluated, of two J tied only up to rounding (within 1e-9 times the larger of 1 and |J|) the smaller number, whichever came first; its distances are those of that graph. It counts as the truth only when no other of those graphs ties its J within that tolerance, since which of tied graphs has the smaller number is an accident of rounding. Runs with more than one graph at the lowest J: none.
A share of successes is over the samples with an exact reference on which the row was run, a failed run counted as no success: [n] is their number when the budget refused the method on some samples of the column, [k failed] the failed runs among them. Other cells are over the runs that finished, [k] their number when it is smaller than the samples of the column with an exact reference.

### Equations, no stability term: structural Hamming distance of the final choice to the truth, mean

| method | synthetic | lab | all |
|---|---|---|---|
| exact minimiser | 0.22 | 0.42 | 0.31 |
| MH uniform | 0.46 | 1.22 | 0.80 |
| MH lab 3 informed | 0.31 | 1.12 | 0.68 |
| population MH | 0.73 [320] | 0.12 [32] | 0.68 [352] |
| MH T=0.3 | 0.45 | 1.20 | 0.78 |
| GA crossover | 0.28 [224] | 0.22 [32] | 0.27 [256] |
| GA diffusion, no effect tests | 0.71 [320] | 1.16 [128] | 0.84 [448] |
| greedy, restarts | 0.47 | 1.99 | 1.15 |

The final choice is the graph of the lowest computed J among the first B evaluated: of equal numbers the first evaluated, of two J tied only up to rounding (within 1e-9 times the larger of 1 and |J|) the smaller number, whichever came first; its distances are those of that graph. It counts as the truth only when no other of those graphs ties its J within that tolerance, since which of tied graphs has the smaller number is an accident of rounding. Runs with more than one graph at the lowest J: none.
A share of successes is over the samples with an exact reference on which the row was run, a failed run counted as no success: [n] is their number when the budget refused the method on some samples of the column, [k failed] the failed runs among them. Other cells are over the runs that finished, [k] their number when it is smaller than the samples of the column with an exact reference.

### Equations, no stability term: calibration of the sampled edge frequencies against the true edges

| row | synthetic | lab | all |
|---|---|---|---|
| exact minimiser: exact π | 0.0286 / 0.0964 | 0.0754 / 0.0951 | 0.0435 / 0.0960 |
| MH uniform | 0.0657 / 0.0773 | 0.2669 / 0.2203 | 0.1298 / 0.0974 |
| MH lab 3 informed | 0.0501 / 0.0883 | 0.2464 / 0.2001 | 0.1126 / 0.0901 |
| population MH | 0.1039 / 0.0467 [320] | 0.0590 / 0.1614 [32] | 0.0997 / 0.0427 [352] |
| MH T=0.3 | 0.0565 / 0.0308 | 0.2638 / 0.2460 | 0.1225 / 0.0959 |

Brier score / expected calibration error over ten bins.
A share of successes is over the samples with an exact reference on which the row was run, a failed run counted as no success: [n] is their number when the budget refused the method on some samples of the column, [k failed] the failed runs among them. Other cells are over the runs that finished, [k] their number when it is smaller than the samples of the column with an exact reference.

### Equations, no stability term, by level: a minimiser of J is evaluated within the budget (share)

| method | level 0, α=0 | level 1, α=1 | level 2, α=2 | level 3, α=4 |
|---|---|---|---|---|
| MH uniform | 0.656 | 0.631 | 0.644 | 0.681 |
| MH lab 3 informed | 0.725 | 0.713 | 0.713 | 0.738 |
| population MH | 0.773 [88] | 0.750 [88] | 0.784 [88] | 0.773 [88] |
| MH T=0.3 | 0.644 | 0.644 | 0.669 | 0.681 |
| GA crossover | 0.984 [64] | 0.984 [64] | 0.984 [64] | 1.000 [64] |
| GA diffusion, no effect tests | 0.661 [112] | 0.625 [112] | 0.625 [112] | 0.652 [112] |
| greedy, restarts | 0.475 | 0.456 | 0.456 | 0.469 |

A share of successes is over the samples with an exact reference on which the row was run, a failed run counted as no success: [n] is their number when the budget refused the method on some samples of the column, [k failed] the failed runs among them. Other cells are over the runs that finished, [k] their number when it is smaller than the samples of the column with an exact reference.

### Equations, no stability term, by level: evaluations to the first minimiser of J / B, median [Wilcoxon p against MH uniform]

| method | level 0, α=0 | level 1, α=1 | level 2, α=2 | level 3, α=4 |
|---|---|---|---|---|
| MH uniform | 0.625 | 0.750 | 0.562 | 0.750 |
| MH lab 3 informed | 0.531 [68:32 (ranks 3557:1493), p=0.00039 (normal), bases: 100 ranked, 160 matched] | 0.562 [66:30 (ranks 3528.5:1127.5), p=<1e-4 (normal), bases: 96 ranked, 160 matched] | 0.500 [58:31 (ranks 2777.5:1227.5), p=0.0015 (normal), bases: 89 ranked, 160 matched] | 0.562 [57:37 (ranks 2839.5:1625.5), p=0.022 (normal), bases: 94 ranked, 160 matched] |
| population MH | 0.334 [88] [28:53 (ranks 784:2537), p=<1e-4 (normal), bases: 81 ranked, 88 matched of 160] | 0.381 [88] [25:54 (ranks 592.5:2567.5), p=<1e-4 (normal), bases: 79 ranked, 88 matched of 160] | 0.320 [88] [29:52 (ranks 1029:2292), p=0.0029 (normal), bases: 81 ranked, 88 matched of 160] | 0.367 [88] [22:55 (ranks 615:2388), p=<1e-4 (normal), bases: 77 ranked, 88 matched of 160] |
| MH T=0.3 | 0.625 [44:7 (ranks 1161:165), p=<1e-4 (normal), bases: 51 ranked, 160 matched] | 0.719 [42:6 (ranks 1058:118), p=<1e-4 (normal), bases: 48 ranked, 160 matched] | 0.531 [51:1 (ranks 1326:52), p=<1e-4 (normal), bases: 52 ranked, 160 matched] | 0.750 [42:5 (ranks 991.5:136.5), p=<1e-4 (normal), bases: 47 ranked, 160 matched] |
| GA crossover | 0.496 [64] [5:59 (ranks 66.5:2013.5), p=<1e-4 (normal), bases: 64 ranked, 64 matched of 160] | 0.414 [64] [14:47 (ranks 340:1551), p=<1e-4 (normal), bases: 61 ranked, 64 matched of 160] | 0.416 [64] [9:55 (ranks 153:1927), p=<1e-4 (normal), bases: 64 ranked, 64 matched of 160] | 0.383 [64] [11:53 (ranks 190.5:1889.5), p=<1e-4 (normal), bases: 64 ranked, 64 matched of 160] |
| GA diffusion, no effect tests | 0.439 [112] [27:69 (ranks 1076.5:3579.5), p=<1e-4 (normal), bases: 96 ranked, 112 matched of 160] | 0.430 [112] [31:60 (ranks 1147:3039), p=0.00018 (normal), bases: 91 ranked, 112 matched of 160] | 0.350 [112] [27:61 (ranks 926.5:2989.5), p=<1e-4 (normal), bases: 88 ranked, 112 matched of 160] | 0.459 [112] [22:69 (ranks 712.5:3473.5), p=<1e-4 (normal), bases: 91 ranked, 112 matched of 160] |
| greedy, restarts | >1 [61:49 (ranks 2673:3432), p=0.26 (normal), bases: 110 ranked, 160 matched] | >1 [51:53 (ranks 2393:3067), p=0.27 (normal), bases: 104 ranked, 160 matched] | >1 [52:52 (ranks 2127.5:3332.5), p=0.051 (normal), bases: 104 ranked, 160 matched] | >1 [51:59 (ranks 2496:3609), p=0.097 (normal), bases: 110 ranked, 160 matched] |

Evaluations up to the first minimiser of J divided by the budget B; a run without a hit counts as (B + 1) / B, and '>1', a median above 1, means that at least half of the runs had none. In brackets the Wilcoxon signed-rank test against MH uniform on the means over the copies of each base sample, on the samples where both ran: a:b, the bases where the row needed fewer evaluations : where MH uniform did, with the sums of their ranks (ranks x:y); the p-value; then the bases ranked, those whose two means differ (a + b: the test drops equal ones), and the bases matched, where both rows ran, 'of m' when fewer than the m of the column with an exact reference.
Wilcoxon signed-rank: equal pairs are dropped first; p from the exact distribution of the statistic (exact) when no two absolute differences are equal and at most 50 pairs differ, otherwise from its normal approximation with the correction for ties (normal).
Ranks x:y beside the counts a:b of the pairs in which each side is ahead: the sums of the ranks of the absolute differences over those pairs, in the same order, equal pairs left out and equal differences given their mean rank. The signed-rank test reads the ranks, not the counts: a side can be ahead in more pairs and behind by the sums of ranks, and the test then leans to the side of the larger sum.
Paired by base sample, the unit of every paired test here: the copies of a base at its levels share the simulated fields, so they are not independent. A base counts for a variant when the variant recovers the truth on more of its copies than the other does, as a tie when on as many; a:b counts bases. McNemar pairs every sample with a reference on which both rows were run, a failed run counted as a wrong answer: [a / b failed] counts the failed runs of each side, [n] the base samples paired when fewer than the column holds. Numbers are paired as their means over the copies of a base. Base samples of one group still share data. McNemar's p-values are exact two-sided; no p-value is corrected for the number of comparisons.
A share of successes is over the samples with an exact reference on which the row was run, a failed run counted as no success: [n] is their number when the budget refused the method on some samples of the column, [k failed] the failed runs among them. Other cells are over the runs that finished, [k] their number when it is smaller than the samples of the column with an exact reference.
Base samples per column: level 0, α=0 160, level 1, α=1 160, level 2, α=2 160, level 3, α=4 160

### Equations, no stability term, by level: the final choice is the truth (share)

| method | level 0, α=0 | level 1, α=1 | level 2, α=2 | level 3, α=4 |
|---|---|---|---|---|
| exact minimiser | 0.787 | 0.800 | 0.794 | 0.675 |
| MH uniform | 0.575 | 0.544 | 0.500 | 0.481 |
| MH lab 3 informed | 0.613 | 0.606 | 0.575 | 0.512 |
| population MH | 0.648 [88] | 0.636 [88] | 0.636 [88] | 0.511 [88] |
| MH T=0.3 | 0.562 | 0.556 | 0.531 | 0.481 |
| GA crossover | 0.812 [64] | 0.828 [64] | 0.797 [64] | 0.656 [64] |
| GA diffusion, no effect tests | 0.571 [112] | 0.545 [112] | 0.509 [112] | 0.464 [112] |
| greedy, restarts | 0.381 | 0.388 | 0.369 | 0.300 |

The final choice is the graph of the lowest computed J among the first B evaluated: of equal numbers the first evaluated, of two J tied only up to rounding (within 1e-9 times the larger of 1 and |J|) the smaller number, whichever came first; its distances are those of that graph. It counts as the truth only when no other of those graphs ties its J within that tolerance, since which of tied graphs has the smaller number is an accident of rounding. Runs with more than one graph at the lowest J: none.
A share of successes is over the samples with an exact reference on which the row was run, a failed run counted as no success: [n] is their number when the budget refused the method on some samples of the column, [k failed] the failed runs among them. Other cells are over the runs that finished, [k] their number when it is smaller than the samples of the column with an exact reference.

### Equations, no stability term, by level: structural Hamming distance of the final choice to the truth, mean

| method | level 0, α=0 | level 1, α=1 | level 2, α=2 | level 3, α=4 |
|---|---|---|---|---|
| exact minimiser | 0.30 | 0.23 | 0.27 | 0.44 |
| MH uniform | 0.74 | 0.79 | 0.82 | 0.85 |
| MH lab 3 informed | 0.61 | 0.62 | 0.72 | 0.76 |
| population MH | 0.64 [88] | 0.62 [88] | 0.56 [88] | 0.89 [88] |
| MH T=0.3 | 0.72 | 0.78 | 0.80 | 0.83 |
| GA crossover | 0.22 [64] | 0.17 [64] | 0.23 [64] | 0.45 [64] |
| GA diffusion, no effect tests | 0.74 [112] | 0.90 [112] | 0.80 [112] | 0.91 [112] |
| greedy, restarts | 1.12 | 1.11 | 1.15 | 1.23 |

The final choice is the graph of the lowest computed J among the first B evaluated: of equal numbers the first evaluated, of two J tied only up to rounding (within 1e-9 times the larger of 1 and |J|) the smaller number, whichever came first; its distances are those of that graph. It counts as the truth only when no other of those graphs ties its J within that tolerance, since which of tied graphs has the smaller number is an accident of rounding. Runs with more than one graph at the lowest J: none.
A share of successes is over the samples with an exact reference on which the row was run, a failed run counted as no success: [n] is their number when the budget refused the method on some samples of the column, [k failed] the failed runs among them. Other cells are over the runs that finished, [k] their number when it is smaller than the samples of the column with an exact reference.

### Equations, no stability term, by level: calibration of the sampled edge frequencies against the true edges

| row | level 0, α=0 | level 1, α=1 | level 2, α=2 | level 3, α=4 |
|---|---|---|---|---|
| exact minimiser: exact π | 0.0405 / 0.0935 | 0.0360 / 0.0987 | 0.0381 / 0.0924 | 0.0595 / 0.0995 |
| MH uniform | 0.1211 / 0.0941 | 0.1320 / 0.1150 | 0.1268 / 0.1039 | 0.1391 / 0.0870 |
| MH lab 3 informed | 0.1025 / 0.0932 | 0.1069 / 0.0927 | 0.1121 / 0.0935 | 0.1290 / 0.0994 |
| population MH | 0.0929 / 0.0491 [88] | 0.0973 / 0.0431 [88] | 0.0927 / 0.0648 [88] | 0.1161 / 0.0412 [88] |
| MH T=0.3 | 0.1151 / 0.0925 | 0.1218 / 0.0945 | 0.1190 / 0.1005 | 0.1340 / 0.1067 |

Brier score / expected calibration error over ten bins.
A share of successes is over the samples with an exact reference on which the row was run, a failed run counted as no success: [n] is their number when the budget refused the method on some samples of the column, [k failed] the failed runs among them. Other cells are over the runs that finished, [k] their number when it is smaller than the samples of the column with an exact reference.

### Equations, no stability term, by number of available edges: a minimiser of J is evaluated within the budget

| method | 3 edges, B=2 | 4 edges, B=4 | 5 edges, B=8 | 6 edges, B=16 | 9 edges, B=128 | 10 edges, B=256 |
|---|---|---|---|---|---|---|
| MH uniform | 0.031 | 0.400 | 0.427 | 0.583 | 1.000 | 1.000 |
| MH lab 3 informed | 0.031 | 0.369 | 0.573 | 0.948 | 1.000 | 1.000 |
| population MH | n/a | n/a | n/a | 0.156 | 1.000 | 1.000 |
| MH T=0.3 | 0.031 | 0.412 | 0.438 | 0.594 | 1.000 | 1.000 |
| GA crossover | n/a | n/a | n/a | n/a | 0.906 | 1.000 |
| GA diffusion, no effect tests | n/a | n/a | 0.177 | 0.146 | 1.000 | 1.000 |
| greedy, restarts | 0.000 | 0.244 | 0.000 | 0.021 | 1.000 | 1.000 |

A share of successes is over the samples with an exact reference on which the row was run, a failed run counted as no success: [n] is their number when the budget refused the method on some samples of the column, [k failed] the failed runs among them. Other cells are over the runs that finished, [k] their number when it is smaller than the samples of the column with an exact reference.

### Equations, no stability term, by number of available edges: the final choice is the truth

| method | 3 edges, B=2 | 4 edges, B=4 | 5 edges, B=8 | 6 edges, B=16 | 9 edges, B=128 | 10 edges, B=256 |
|---|---|---|---|---|---|---|
| exact minimiser | 0.562 | 0.625 | 0.875 | 0.896 | 0.906 | 0.768 |
| MH uniform | 0.000 | 0.281 | 0.406 | 0.531 | 0.906 | 0.768 |
| MH lab 3 informed | 0.000 | 0.231 | 0.521 | 0.844 | 0.906 | 0.768 |
| population MH | n/a | n/a | n/a | 0.135 | 0.906 | 0.768 |
| MH T=0.3 | 0.000 | 0.300 | 0.417 | 0.542 | 0.906 | 0.768 |
| GA crossover | n/a | n/a | n/a | n/a | 0.812 | 0.768 |
| GA diffusion, no effect tests | n/a | n/a | 0.208 | 0.135 | 0.906 | 0.768 |
| greedy, restarts | 0.000 | 0.181 | 0.000 | 0.000 | 0.906 | 0.768 |

The final choice is the graph of the lowest computed J among the first B evaluated: of equal numbers the first evaluated, of two J tied only up to rounding (within 1e-9 times the larger of 1 and |J|) the smaller number, whichever came first; its distances are those of that graph. It counts as the truth only when no other of those graphs ties its J within that tolerance, since which of tied graphs has the smaller number is an accident of rounding. Runs with more than one graph at the lowest J: none.
A share of successes is over the samples with an exact reference on which the row was run, a failed run counted as no success: [n] is their number when the budget refused the method on some samples of the column, [k failed] the failed runs among them. Other cells are over the runs that finished, [k] their number when it is smaller than the samples of the column with an exact reference.

### Equations, no stability term: the rule picks a minimiser of J / the truth (shares)

| sampler, samples | lowest loss | most frequent | median probability | shortlist |
|---|---|---|---|---|
| MH uniform, synthetic | 0.844 / 0.670 | 0.736 / 0.591 | 0.736 / 0.622 | 0.835 / 0.668 |
| MH uniform, lab | 0.420 / 0.347 | 0.281 / 0.233 | 0.271 / 0.229 | 0.417 / 0.347 |
| MH lab 3 informed, synthetic | 0.940 / 0.756 | 0.821 / 0.676 | 0.832 / 0.688 | 0.935 / 0.750 |
| MH lab 3 informed, lab | 0.451 / 0.358 | 0.302 / 0.253 | 0.267 / 0.243 | 0.438 / 0.354 |
| population MH, synthetic | 0.747 / 0.578 [320] | 0.634 / 0.522 [320] | 0.631 / 0.528 [320] | 0.719 / 0.556 [320] |
| population MH, lab | 1.000 / 0.906 [32] | 0.719 / 0.625 [32] | 0.688 / 0.594 [32] | 1.000 / 0.906 [32] |
| MH T=0.3, synthetic | 0.844 / 0.676 | 0.767 / 0.625 | 0.759 / 0.625 | 0.841 / 0.673 |
| MH T=0.3, lab | 0.434 / 0.358 | 0.288 / 0.233 | 0.271 / 0.229 | 0.434 / 0.358 |

The truth is the unique minimiser of J on a share of samples: synthetic 0.812, lab 0.705.
Lowest loss: among the states of each chain after its start, the burn-in included; the start itself is not among them. The other rules use the states after the burn-in, the first 0.25 of each chain.
The rule 'lowest loss' picks the truth only when no other state it reads ties its J. Runs with more than one state at the lowest J: none.
A share of successes is over the samples with an exact reference on which the row was run, a failed run counted as no success: [n] is their number when the budget refused the method on some samples of the column, [k failed] the failed runs among them. Other cells are over the runs that finished, [k] their number when it is smaller than the samples of the column with an exact reference.

### Equations, no stability term: McNemar against the exact minimiser on 'the chosen graph is the truth'

| row | final choice, synthetic | final choice, lab | final choice, all | lowest loss | most frequent | median probability | shortlist |
|---|---|---|---|---|---|---|---|
| MH uniform | 1:51 p=<1e-4 | 9:107 p=<1e-4 | 10:158 p=<1e-4 | 10:158 p=<1e-4 | 8:213 p=<1e-4 | 14:209 p=<1e-4 | 11:160 p=<1e-4 |
| MH lab 3 informed | 0:20 p=<1e-4 | 8:101 p=<1e-4 | 8:121 p=<1e-4 | 8:121 p=<1e-4 | 9:177 p=<1e-4 | 14:181 p=<1e-4 | 9:125 p=<1e-4 |
| population MH | 0:73 p=<1e-4 [320] | 0:0 p=1 [32] | 0:73 p=<1e-4 [352] | 0:73 p=<1e-4 [352] | 6:106 p=<1e-4 [352] | 6:105 p=<1e-4 [352] | 0:80 p=<1e-4 [352] |
| MH T=0.3 | 2:50 p=<1e-4 | 10:107 p=<1e-4 | 12:157 p=<1e-4 | 12:157 p=<1e-4 | 9:202 p=<1e-4 | 11:205 p=<1e-4 | 12:158 p=<1e-4 |
| GA crossover | 0:0 p=1 [224] | 0:3 p=0.25 [32] | 0:3 p=0.25 [256] | — | — | — | — |
| GA diffusion, no effect tests | 1:74 p=<1e-4 [320] | 2:59 p=<1e-4 [112] | 3:133 p=<1e-4 [432] | — | — | — | — |
| greedy, restarts | 1:86 p=<1e-4 | 0:160 p=<1e-4 | 1:246 p=<1e-4 | — | — | — | — |

a:b = base samples where the row picks the truth on more copies : where exact minimiser does, by the same rule. The exact minimiser counts as the truth only when it is unique.
The final choice is the graph of the lowest computed J among the first B evaluated: of equal numbers the first evaluated, of two J tied only up to rounding (within 1e-9 times the larger of 1 and |J|) the smaller number, whichever came first; its distances are those of that graph. It counts as the truth only when no other of those graphs ties its J within that tolerance, since which of tied graphs has the smaller number is an accident of rounding. Runs with more than one graph at the lowest J, on the samples paired in each row (the row): none.
The rule 'lowest loss' picks the truth only when no other state it reads ties its J. Runs with more than one state at the lowest J, on the samples paired in each row (the row): none.
Paired by base sample, the unit of every paired test here: the copies of a base at its levels share the simulated fields, so they are not independent. A base counts for a variant when the variant recovers the truth on more of its copies than the other does, as a tie when on as many; a:b counts bases. McNemar pairs every sample with a reference on which both rows were run, a failed run counted as a wrong answer: [a / b failed] counts the failed runs of each side, [n] the base samples paired when fewer than the column holds. Numbers are paired as their means over the copies of a base. Base samples of one group still share data. McNemar's p-values are exact two-sided; no p-value is corrected for the number of comparisons.
Base samples per column: synthetic 352, lab 256, all 608

### Equations, no stability term: McNemar against MH uniform on 'the chosen graph is the truth'

| row | final choice, synthetic | final choice, lab | final choice, all | lowest loss | most frequent | median probability | shortlist |
|---|---|---|---|---|---|---|---|
| MH lab 3 informed | 32:2 p=<1e-4 | 21:18 p=0.75 | 53:20 p=0.00014 | 53:20 p=0.00014 | 62:26 p=0.00016 | 49:22 p=0.0018 | 53:22 p=0.00045 |
| population MH | 6:44 p=<1e-4 [320] | 0:0 p=1 [32] | 6:44 p=<1e-4 [352] | 6:44 p=<1e-4 [352] | 6:44 p=<1e-4 [352] | 3:52 p=<1e-4 [352] | 2:46 p=<1e-4 [352] |
| MH T=0.3 | 4:2 p=0.69 | 5:2 p=0.45 | 9:4 p=0.27 | 9:4 p=0.27 | 17:5 p=0.017 | 7:6 p=1 | 10:5 p=0.3 |
| GA crossover | 0:0 p=1 [224] | 0:3 p=0.25 [32] | 0:3 p=0.25 [256] | — | — | — | — |
| GA diffusion, no effect tests | 9:47 p=<1e-4 [320] | 9:27 p=0.0039 [112] | 18:74 p=<1e-4 [432] | — | — | — | — |
| greedy, restarts | 16:51 p=<1e-4 | 0:68 p=<1e-4 | 16:119 p=<1e-4 | — | — | — | — |

a:b = base samples where the row picks the truth on more copies : where MH uniform does, by the same rule. The exact minimiser counts as the truth only when it is unique.
The final choice is the graph of the lowest computed J among the first B evaluated: of equal numbers the first evaluated, of two J tied only up to rounding (within 1e-9 times the larger of 1 and |J|) the smaller number, whichever came first; its distances are those of that graph. It counts as the truth only when no other of those graphs ties its J within that tolerance, since which of tied graphs has the smaller number is an accident of rounding. Runs with more than one graph at the lowest J, on the samples paired in each row (the row / MH uniform): none.
The rule 'lowest loss' picks the truth only when no other state it reads ties its J. Runs with more than one state at the lowest J, on the samples paired in each row (the row / MH uniform): none.
Paired by base sample, the unit of every paired test here: the copies of a base at its levels share the simulated fields, so they are not independent. A base counts for a variant when the variant recovers the truth on more of its copies than the other does, as a tie when on as many; a:b counts bases. McNemar pairs every sample with a reference on which both rows were run, a failed run counted as a wrong answer: [a / b failed] counts the failed runs of each side, [n] the base samples paired when fewer than the column holds. Numbers are paired as their means over the copies of a base. Base samples of one group still share data. McNemar's p-values are exact two-sided; no p-value is corrected for the number of comparisons.
Base samples per column: synthetic 352, lab 256, all 608

### Equations, no stability term: total variation between the kept states and π

| row | synthetic | lab | all |
|---|---|---|---|
| MH uniform | 0.341 (1858) | 0.735 (95) | 0.518 (1064) |
| MH lab 3 informed | 0.241 (3666) | 0.695 (221) | 0.445 (2116) |
| population MH | 0.453 (9041) [320] | 0.455 (2485) [32] | 0.453 (8445) [352] |
| MH T=0.3 | 0.614 (6115) | 0.770 (538) | 0.684 (3605) |

Mean total variation; in brackets the mean number of kept states, which bounds how close a sample of that size can be.
A share of successes is over the samples with an exact reference on which the row was run, a failed run counted as no success: [n] is their number when the budget refused the method on some samples of the column, [k failed] the failed runs among them. Other cells are over the runs that finished, [k] their number when it is smaller than the samples of the column with an exact reference.

### Equations, no stability term: diversity at the end of the run

| method | synthetic | lab | all |
|---|---|---|---|
| MH uniform | 2.9 / 2.08 | 1.3 / 0.30 | 2.2 / 1.28 |
| MH lab 3 informed | 2.8 / 1.89 | 1.3 / 0.27 | 2.1 / 1.16 |
| population MH | 6.5 / 2.31 [320] | 5.8 / 1.91 [32] | 6.4 / 2.27 [352] |
| MH T=0.3 | 1.5 / 0.70 | 1.1 / 0.12 | 1.3 / 0.44 |
| GA crossover | 20.0 / 2.44 [224] | 20.0 / 2.59 [32] | 20.0 / 2.46 [256] |
| GA diffusion, no effect tests | 5.0 / 1.88 [320] | 4.8 / 2.03 [128] | 4.9 / 1.92 [448] |
| greedy, restarts | 1.0 / 0.02 | 1.0 / 0.00 | 1.0 / 0.02 |

Distinct graphs / mean number of edges in which two members differ, at the end of the run: the members of a population, the last states of the chains that ran, the local minima of the greedy search.
greedy, restarts: no climb finished on 384 of 640 samples; there its population is the lowest graph it evaluated.
A share of successes is over the samples with an exact reference on which the row was run, a failed run counted as no success: [n] is their number when the budget refused the method on some samples of the column, [k failed] the failed runs among them. Other cells are over the runs that finished, [k] their number when it is smaller than the samples of the column with an exact reference.

### Equations, no stability term: cost

| method | distinct graphs (≤ B) | stopped by the cap | fits + instabilities up to B | child fits, whole run | child instabilities, whole run |
|---|---|---|---|---|---|
| MH uniform | 101 | 0.00 | 30 | 30 | 0 |
| MH lab 3 informed | 99 | 0.08 | 55 | 28 | 27 |
| population MH | 179 [352] | 0.00 [352] | 51 [352] | 51 [352] | 0 [352] |
| MH T=0.3 | 43 | 0.40 | 23 | 23 | 0 |
| GA crossover | 240 [256] | 0.00 [256] | 65 [256] | 65 [256] | 0 [256] |
| GA diffusion, no effect tests | 142 [448] | 0.00 [448] | 40 [448] | 40 [448] | 0 [448] |
| greedy, restarts | 101 | 0.00 | 30 | 30 | 0 |

Means over the samples. A fit or an instability is counted once per distinct subgraph of one child; an instability is a bootstrap of the fit with the intervened copies. A budget smaller than the starting graphs of a population refuses that method, so its means may cover fewer samples than the others'.
A share of successes is over the samples with an exact reference on which the row was run, a failed run counted as no success: [n] is their number when the budget refused the method on some samples of the column, [k failed] the failed runs among them. Other cells are over the runs that finished, [k] their number when it is smaller than the samples of the column with an exact reference.

### Equations, no stability term: reliability of edge probabilities over all samples, share of true edges per bin (edges in the bin)

|  | [0.0, 0.1) | [0.1, 0.2) | [0.2, 0.3) | [0.3, 0.4) | [0.4, 0.5) | [0.5, 0.6) | [0.6, 0.7) | [0.7, 0.8) | [0.8, 0.9) | [0.9, 1.0] |
|---|---|---|---|---|---|---|---|---|---|---|
| exact minimiser: exact π | 0.004 (1014) | 0.018 (1249) | 0.035 (231) | 0.142 (120) | 0.102 (59) | 0.118 (34) | 0.188 (32) | 0.400 (25) | 0.528 (36) | 0.968 (1520) |
| MH uniform | 0.117 (1334) | 0.035 (860) | 0.124 (242) | 0.318 (176) | 0.380 (100) | 0.473 (93) | 0.517 (147) | 0.694 (111) | 0.677 (124) | 0.862 (1133) |
| MH lab 3 informed | 0.101 (1343) | 0.023 (834) | 0.072 (221) | 0.291 (189) | 0.175 (80) | 0.505 (97) | 0.424 (170) | 0.684 (95) | 0.794 (131) | 0.896 (1160) |
| population MH | 0.029 (699) | 0.073 (854) | 0.251 (382) | 0.388 (291) | 0.352 (122) | 0.490 (102) | 0.444 (36) | 0.583 (24) | 0.809 (47) | 0.987 (547) |
| MH T=0.3 | 0.070 (2414) | 0.361 (72) | 0.346 (78) | 0.520 (100) | 0.550 (60) | 0.561 (82) | 0.574 (141) | 0.720 (107) | 0.686 (105) | 0.848 (1161) |

Samples pooled in each row, of 640: exact minimiser 640, MH uniform 640, MH lab 3 informed 640, population MH 352, MH T=0.3 640. The exact row pools the samples with an exact reference, a sampler those of them on which it ran to the end; a row with no sample is not shown.

### Equations, doubled edge price: the truth among all graphs

| measure | synthetic | lab | all |
|---|---|---|---|
| the truth is the unique minimiser of J | 0.909 | 0.778 | 0.850 |
| the truth is among the minimisers | 0.909 | 0.778 | 0.850 |
| tied minimisers, mean | 1.00 | 1.00 | 1.00 |
| rank of the truth, mean | 1.18 | 1.75 | 1.44 |
| rank of the truth, median / largest | 1 / 9 | 1 / 13 | 1 / 13 |
| π of the truth, mean | 0.820 | 0.724 | 0.777 |
| Hamming distance of the minimiser to the truth | 0.11 | 0.32 | 0.20 |
| exact edge marginals: Brier / ECE | 0.0103 / 0.0101 | 0.0597 / 0.0417 | 0.0260 / 0.0111 |

The rank counts the graphs of lower J than the truth, plus one. ECE: expected calibration error over ten bins.

### Equations, doubled edge price: the truth among all graphs, by level

| measure | level 0, α=0 | level 1, α=1 | level 2, α=2 | level 3, α=4 |
|---|---|---|---|---|
| the truth is the unique minimiser of J | 0.919 | 0.894 | 0.869 | 0.719 |
| the truth is among the minimisers | 0.919 | 0.894 | 0.869 | 0.719 |
| tied minimisers, mean | 1.00 | 1.00 | 1.00 | 1.00 |
| rank of the truth, mean | 1.26 | 1.35 | 1.31 | 1.82 |
| rank of the truth, median / largest | 1 / 7 | 1 / 9 | 1 / 7 | 1 / 13 |
| π of the truth, mean | 0.833 | 0.823 | 0.795 | 0.657 |
| Hamming distance of the minimiser to the truth | 0.16 | 0.13 | 0.18 | 0.34 |
| exact edge marginals: Brier / ECE | 0.0200 / 0.0109 | 0.0165 / 0.0150 | 0.0227 / 0.0129 | 0.0448 / 0.0280 |

The rank counts the graphs of lower J than the truth, plus one. ECE: expected calibration error over ten bins.

### Equations, doubled edge price: a minimiser of J is evaluated within the budget (share)

| method | synthetic | lab | all |
|---|---|---|---|
| MH uniform | 0.864 | 0.458 | 0.681 |
| MH lab 3 informed | 0.946 | 0.490 | 0.741 |
| population MH | 0.747 [320] | 1.000 [32] | 0.770 [352] |
| MH T=0.3 | 0.878 | 0.476 | 0.697 |
| GA crossover | 1.000 [224] | 0.938 [32] | 0.992 [256] |
| GA diffusion, no effect tests | 0.753 [320] | 0.391 [128] | 0.650 [448] |
| greedy, restarts | 0.736 | 0.146 | 0.470 |

A share of successes is over the samples with an exact reference on which the row was run, a failed run counted as no success: [n] is their number when the budget refused the method on some samples of the column, [k failed] the failed runs among them. Other cells are over the runs that finished, [k] their number when it is smaller than the samples of the column with an exact reference.

### Equations, doubled edge price: evaluations to the first minimiser of J / B, median [Wilcoxon p against MH uniform]

| method | synthetic | lab | all |
|---|---|---|---|
| MH uniform | 0.227 | >1 | 0.562 |
| MH lab 3 informed | 0.213 [171:91 (ranks 24973:9480), p=<1e-4 (normal), bases: 262 ranked, 352 matched] | >1 [49:36 (ranks 2155.5:1499.5), p=0.15 (normal), bases: 85 ranked, 256 matched] | 0.500 [220:127 (ranks 41606:18772), p=<1e-4 (normal), bases: 347 ranked, 608 matched] |
| population MH | 0.309 [320] [70:213 (ranks 6695.5:33490.5), p=<1e-4 (normal), bases: 283 ranked, 320 matched of 352] | 0.320 [32] [6:25 (ranks 67.5:428.5), p=0.0004 (normal), bases: 31 ranked, 32 matched of 256] | 0.312 [352] [76:238 (ranks 8034.5:41420.5), p=<1e-4 (normal), bases: 314 ranked, 352 matched of 608] |
| MH T=0.3 | 0.221 [77:12 (ranks 3482:523), p=<1e-4 (normal), bases: 89 ranked, 352 matched] | >1 [5:1 (ranks 15.5:5.5), p=0.29 (normal), bases: 6 ranked, 256 matched] | 0.562 [82:13 (ranks 3941.5:618.5), p=<1e-4 (normal), bases: 95 ranked, 608 matched] |
| GA crossover | 0.414 [224] [24:200 (ranks 1042.5:24157.5), p=<1e-4 (normal), bases: 224 ranked, 224 matched of 352] | 0.469 [32] [2:30 (ranks 30:498), p=<1e-4 (normal), bases: 32 ranked, 32 matched of 256] | 0.414 [256] [26:230 (ranks 1437.5:31458.5), p=<1e-4 (normal), bases: 256 ranked, 256 matched of 608] |
| GA diffusion, no effect tests | 0.322 [320] [68:221 (ranks 6181:35724), p=<1e-4 (normal), bases: 289 ranked, 320 matched of 352] | >1 [128] [18:57 (ranks 646.5:2203.5), p=<1e-4 (normal), bases: 75 ranked, 112 matched of 256] | 0.434 [448] [86:278 (ranks 11007:55423), p=<1e-4 (normal), bases: 364 ranked, 432 matched of 608] |
| greedy, restarts | 0.094 [170:140 (ranks 24332:23873), p=0.88 (normal), bases: 310 ranked, 352 matched] | >1 [22:97 (ranks 746:6394), p=<1e-4 (normal), bases: 119 ranked, 256 matched] | >1 [192:237 (ranks 33534.5:58700.5), p=<1e-4 (normal), bases: 429 ranked, 608 matched] |

Evaluations up to the first minimiser of J divided by the budget B; a run without a hit counts as (B + 1) / B, and '>1', a median above 1, means that at least half of the runs had none. In brackets the Wilcoxon signed-rank test against MH uniform on the means over the copies of each base sample, on the samples where both ran: a:b, the bases where the row needed fewer evaluations : where MH uniform did, with the sums of their ranks (ranks x:y); the p-value; then the bases ranked, those whose two means differ (a + b: the test drops equal ones), and the bases matched, where both rows ran, 'of m' when fewer than the m of the column with an exact reference.
Wilcoxon signed-rank: equal pairs are dropped first; p from the exact distribution of the statistic (exact) when no two absolute differences are equal and at most 50 pairs differ, otherwise from its normal approximation with the correction for ties (normal).
Ranks x:y beside the counts a:b of the pairs in which each side is ahead: the sums of the ranks of the absolute differences over those pairs, in the same order, equal pairs left out and equal differences given their mean rank. The signed-rank test reads the ranks, not the counts: a side can be ahead in more pairs and behind by the sums of ranks, and the test then leans to the side of the larger sum.
Paired by base sample, the unit of every paired test here: the copies of a base at its levels share the simulated fields, so they are not independent. A base counts for a variant when the variant recovers the truth on more of its copies than the other does, as a tie when on as many; a:b counts bases. McNemar pairs every sample with a reference on which both rows were run, a failed run counted as a wrong answer: [a / b failed] counts the failed runs of each side, [n] the base samples paired when fewer than the column holds. Numbers are paired as their means over the copies of a base. Base samples of one group still share data. McNemar's p-values are exact two-sided; no p-value is corrected for the number of comparisons.
A share of successes is over the samples with an exact reference on which the row was run, a failed run counted as no success: [n] is their number when the budget refused the method on some samples of the column, [k failed] the failed runs among them. Other cells are over the runs that finished, [k] their number when it is smaller than the samples of the column with an exact reference.
Base samples per column: synthetic 352, lab 256, all 608

### Equations, doubled edge price: the final choice is the truth (share)

| method | synthetic | lab | all |
|---|---|---|---|
| exact minimiser | 0.909 | 0.778 | 0.850 |
| MH uniform | 0.776 | 0.368 | 0.592 |
| MH lab 3 informed | 0.855 | 0.396 | 0.648 |
| population MH | 0.666 [320] | 1.000 [32] | 0.696 [352] |
| MH T=0.3 | 0.790 | 0.382 | 0.606 |
| GA crossover | 0.893 [224] | 0.938 [32] | 0.898 [256] |
| GA diffusion, no effect tests | 0.672 [320] | 0.398 [128] | 0.594 [448] |
| greedy, restarts | 0.648 | 0.111 | 0.406 |

The final choice is the graph of the lowest computed J among the first B evaluated: of equal numbers the first evaluated, of two J tied only up to rounding (within 1e-9 times the larger of 1 and |J|) the smaller number, whichever came first; its distances are those of that graph. It counts as the truth only when no other of those graphs ties its J within that tolerance, since which of tied graphs has the smaller number is an accident of rounding. Runs with more than one graph at the lowest J: none.
A share of successes is over the samples with an exact reference on which the row was run, a failed run counted as no success: [n] is their number when the budget refused the method on some samples of the column, [k failed] the failed runs among them. Other cells are over the runs that finished, [k] their number when it is smaller than the samples of the column with an exact reference.

### Equations, doubled edge price: structural Hamming distance of the final choice to the truth, mean

| method | synthetic | lab | all |
|---|---|---|---|
| exact minimiser | 0.11 | 0.32 | 0.20 |
| MH uniform | 0.32 | 1.17 | 0.70 |
| MH lab 3 informed | 0.18 | 1.06 | 0.58 |
| population MH | 0.61 [320] | 0.00 [32] | 0.55 [352] |
| MH T=0.3 | 0.30 | 1.16 | 0.69 |
| GA crossover | 0.12 [224] | 0.06 [32] | 0.11 [256] |
| GA diffusion, no effect tests | 0.57 [320] | 1.12 [128] | 0.73 [448] |
| greedy, restarts | 0.37 | 1.96 | 1.09 |

The final choice is the graph of the lowest computed J among the first B evaluated: of equal numbers the first evaluated, of two J tied only up to rounding (within 1e-9 times the larger of 1 and |J|) the smaller number, whichever came first; its distances are those of that graph. It counts as the truth only when no other of those graphs ties its J within that tolerance, since which of tied graphs has the smaller number is an accident of rounding. Runs with more than one graph at the lowest J: none.
A share of successes is over the samples with an exact reference on which the row was run, a failed run counted as no success: [n] is their number when the budget refused the method on some samples of the column, [k failed] the failed runs among them. Other cells are over the runs that finished, [k] their number when it is smaller than the samples of the column with an exact reference.

### Equations, doubled edge price: calibration of the sampled edge frequencies against the true edges

| row | synthetic | lab | all |
|---|---|---|---|
| exact minimiser: exact π | 0.0103 / 0.0101 | 0.0597 / 0.0417 | 0.0260 / 0.0111 |
| MH uniform | 0.0446 / 0.0216 | 0.2544 / 0.2346 | 0.1114 / 0.0864 |
| MH lab 3 informed | 0.0292 / 0.0193 | 0.2370 / 0.2153 | 0.0954 / 0.0693 |
| population MH | 0.0815 / 0.0698 [320] | 0.0024 / 0.0155 [32] | 0.0742 / 0.0620 [352] |
| MH T=0.3 | 0.0441 / 0.0339 | 0.2539 / 0.2382 | 0.1109 / 0.0944 |

Brier score / expected calibration error over ten bins.
A share of successes is over the samples with an exact reference on which the row was run, a failed run counted as no success: [n] is their number when the budget refused the method on some samples of the column, [k failed] the failed runs among them. Other cells are over the runs that finished, [k] their number when it is smaller than the samples of the column with an exact reference.

### Equations, doubled edge price, by level: a minimiser of J is evaluated within the budget (share)

| method | level 0, α=0 | level 1, α=1 | level 2, α=2 | level 3, α=4 |
|---|---|---|---|---|
| MH uniform | 0.675 | 0.681 | 0.669 | 0.700 |
| MH lab 3 informed | 0.744 | 0.738 | 0.719 | 0.762 |
| population MH | 0.773 [88] | 0.750 [88] | 0.784 [88] | 0.773 [88] |
| MH T=0.3 | 0.688 | 0.688 | 0.700 | 0.713 |
| GA crossover | 1.000 [64] | 0.984 [64] | 0.984 [64] | 1.000 [64] |
| GA diffusion, no effect tests | 0.670 [112] | 0.643 [112] | 0.616 [112] | 0.670 [112] |
| greedy, restarts | 0.475 | 0.456 | 0.469 | 0.481 |

A share of successes is over the samples with an exact reference on which the row was run, a failed run counted as no success: [n] is their number when the budget refused the method on some samples of the column, [k failed] the failed runs among them. Other cells are over the runs that finished, [k] their number when it is smaller than the samples of the column with an exact reference.

### Equations, doubled edge price, by level: evaluations to the first minimiser of J / B, median [Wilcoxon p against MH uniform]

| method | level 0, α=0 | level 1, α=1 | level 2, α=2 | level 3, α=4 |
|---|---|---|---|---|
| MH uniform | 0.562 | 0.688 | 0.500 | 0.531 |
| MH lab 3 informed | 0.500 [61:33 (ranks 3213.5:1251.5), p=0.00022 (normal), bases: 94 ranked, 160 matched] | 0.562 [61:30 (ranks 2965.5:1220.5), p=0.00055 (normal), bases: 91 ranked, 160 matched] | 0.500 [49:27 (ranks 2051.5:874.5), p=0.0023 (normal), bases: 76 ranked, 160 matched] | 0.500 [51:38 (ranks 2519:1486), p=0.034 (normal), bases: 89 ranked, 160 matched] |
| population MH | 0.314 [88] [17:61 (ranks 463:2618), p=<1e-4 (normal), bases: 78 ranked, 88 matched of 160] | 0.363 [88] [15:65 (ranks 328.5:2911.5), p=<1e-4 (normal), bases: 80 ranked, 88 matched of 160] | 0.256 [88] [24:57 (ranks 761.5:2559.5), p=<1e-4 (normal), bases: 81 ranked, 88 matched of 160] | 0.303 [88] [20:55 (ranks 475:2375), p=<1e-4 (normal), bases: 75 ranked, 88 matched of 160] |
| MH T=0.3 | 0.531 [18:3 (ranks 203:28), p=0.0021 (normal), bases: 21 ranked, 160 matched] | 0.688 [19:4 (ranks 222:54), p=0.01 (normal), bases: 23 ranked, 160 matched] | 0.500 [20:1 (ranks 227.5:3.5), p=<1e-4 (normal), bases: 21 ranked, 160 matched] | 0.531 [25:5 (ranks 375.5:89.5), p=0.003 (normal), bases: 30 ranked, 160 matched] |
| GA crossover | 0.510 [64] [3:61 (ranks 21.5:2058.5), p=<1e-4 (normal), bases: 64 ranked, 64 matched of 160] | 0.363 [64] [14:50 (ranks 234:1846), p=<1e-4 (normal), bases: 64 ranked, 64 matched of 160] | 0.412 [64] [5:59 (ranks 114:1966), p=<1e-4 (normal), bases: 64 ranked, 64 matched of 160] | 0.418 [64] [4:60 (ranks 49:2031), p=<1e-4 (normal), bases: 64 ranked, 64 matched of 160] |
| GA diffusion, no effect tests | 0.430 [112] [25:73 (ranks 920:3931), p=<1e-4 (normal), bases: 98 ranked, 112 matched of 160] | 0.482 [112] [21:71 (ranks 720:3558), p=<1e-4 (normal), bases: 92 ranked, 112 matched of 160] | 0.377 [112] [18:70 (ranks 579.5:3336.5), p=<1e-4 (normal), bases: 88 ranked, 112 matched of 160] | 0.445 [112] [25:67 (ranks 780.5:3497.5), p=<1e-4 (normal), bases: 92 ranked, 112 matched of 160] |
| greedy, restarts | >1 [54:59 (ranks 2376.5:4064.5), p=0.016 (normal), bases: 113 ranked, 160 matched] | >1 [48:62 (ranks 2106.5:3998.5), p=0.0048 (normal), bases: 110 ranked, 160 matched] | >1 [44:62 (ranks 1884.5:3786.5), p=0.0027 (normal), bases: 106 ranked, 160 matched] | >1 [46:64 (ranks 2100:4005), p=0.0045 (normal), bases: 110 ranked, 160 matched] |

Evaluations up to the first minimiser of J divided by the budget B; a run without a hit counts as (B + 1) / B, and '>1', a median above 1, means that at least half of the runs had none. In brackets the Wilcoxon signed-rank test against MH uniform on the means over the copies of each base sample, on the samples where both ran: a:b, the bases where the row needed fewer evaluations : where MH uniform did, with the sums of their ranks (ranks x:y); the p-value; then the bases ranked, those whose two means differ (a + b: the test drops equal ones), and the bases matched, where both rows ran, 'of m' when fewer than the m of the column with an exact reference.
Wilcoxon signed-rank: equal pairs are dropped first; p from the exact distribution of the statistic (exact) when no two absolute differences are equal and at most 50 pairs differ, otherwise from its normal approximation with the correction for ties (normal).
Ranks x:y beside the counts a:b of the pairs in which each side is ahead: the sums of the ranks of the absolute differences over those pairs, in the same order, equal pairs left out and equal differences given their mean rank. The signed-rank test reads the ranks, not the counts: a side can be ahead in more pairs and behind by the sums of ranks, and the test then leans to the side of the larger sum.
Paired by base sample, the unit of every paired test here: the copies of a base at its levels share the simulated fields, so they are not independent. A base counts for a variant when the variant recovers the truth on more of its copies than the other does, as a tie when on as many; a:b counts bases. McNemar pairs every sample with a reference on which both rows were run, a failed run counted as a wrong answer: [a / b failed] counts the failed runs of each side, [n] the base samples paired when fewer than the column holds. Numbers are paired as their means over the copies of a base. Base samples of one group still share data. McNemar's p-values are exact two-sided; no p-value is corrected for the number of comparisons.
A share of successes is over the samples with an exact reference on which the row was run, a failed run counted as no success: [n] is their number when the budget refused the method on some samples of the column, [k failed] the failed runs among them. Other cells are over the runs that finished, [k] their number when it is smaller than the samples of the column with an exact reference.
Base samples per column: level 0, α=0 160, level 1, α=1 160, level 2, α=2 160, level 3, α=4 160

### Equations, doubled edge price, by level: the final choice is the truth (share)

| method | level 0, α=0 | level 1, α=1 | level 2, α=2 | level 3, α=4 |
|---|---|---|---|---|
| exact minimiser | 0.919 | 0.894 | 0.869 | 0.719 |
| MH uniform | 0.644 | 0.637 | 0.588 | 0.500 |
| MH lab 3 informed | 0.713 | 0.694 | 0.631 | 0.556 |
| population MH | 0.773 [88] | 0.727 [88] | 0.716 [88] | 0.568 [88] |
| MH T=0.3 | 0.656 | 0.644 | 0.613 | 0.512 |
| GA crossover | 1.000 [64] | 0.953 [64] | 0.906 [64] | 0.734 [64] |
| GA diffusion, no effect tests | 0.670 [112] | 0.625 [112] | 0.571 [112] | 0.509 [112] |
| greedy, restarts | 0.450 | 0.438 | 0.412 | 0.325 |

The final choice is the graph of the lowest computed J among the first B evaluated: of equal numbers the first evaluated, of two J tied only up to rounding (within 1e-9 times the larger of 1 and |J|) the smaller number, whichever came first; its distances are those of that graph. It counts as the truth only when no other of those graphs ties its J within that tolerance, since which of tied graphs has the smaller number is an accident of rounding. Runs with more than one graph at the lowest J: none.
A share of successes is over the samples with an exact reference on which the row was run, a failed run counted as no success: [n] is their number when the budget refused the method on some samples of the column, [k failed] the failed runs among them. Other cells are over the runs that finished, [k] their number when it is smaller than the samples of the column with an exact reference.

### Equations, doubled edge price, by level: structural Hamming distance of the final choice to the truth, mean

| method | level 0, α=0 | level 1, α=1 | level 2, α=2 | level 3, α=4 |
|---|---|---|---|---|
| exact minimiser | 0.16 | 0.13 | 0.18 | 0.34 |
| MH uniform | 0.63 | 0.68 | 0.72 | 0.78 |
| MH lab 3 informed | 0.48 | 0.53 | 0.64 | 0.68 |
| population MH | 0.49 [88] | 0.53 [88] | 0.43 [88] | 0.75 [88] |
| MH T=0.3 | 0.60 | 0.68 | 0.69 | 0.78 |
| GA crossover | 0.00 [64] | 0.05 [64] | 0.09 [64] | 0.31 [64] |
| GA diffusion, no effect tests | 0.64 [112] | 0.79 [112] | 0.69 [112] | 0.80 [112] |
| greedy, restarts | 1.04 | 1.06 | 1.08 | 1.16 |

The final choice is the graph of the lowest computed J among the first B evaluated: of equal numbers the first evaluated, of two J tied only up to rounding (within 1e-9 times the larger of 1 and |J|) the smaller number, whichever came first; its distances are those of that graph. It counts as the truth only when no other of those graphs ties its J within that tolerance, since which of tied graphs has the smaller number is an accident of rounding. Runs with more than one graph at the lowest J: none.
A share of successes is over the samples with an exact reference on which the row was run, a failed run counted as no success: [n] is their number when the budget refused the method on some samples of the column, [k failed] the failed runs among them. Other cells are over the runs that finished, [k] their number when it is smaller than the samples of the column with an exact reference.

### Equations, doubled edge price, by level: calibration of the sampled edge frequencies against the true edges

| row | level 0, α=0 | level 1, α=1 | level 2, α=2 | level 3, α=4 |
|---|---|---|---|---|
| exact minimiser: exact π | 0.0200 / 0.0109 | 0.0165 / 0.0150 | 0.0227 / 0.0129 | 0.0448 / 0.0280 |
| MH uniform | 0.1028 / 0.0803 | 0.1096 / 0.0832 | 0.1116 / 0.0893 | 0.1218 / 0.0980 |
| MH lab 3 informed | 0.0830 / 0.0676 | 0.0848 / 0.0594 | 0.0985 / 0.0783 | 0.1150 / 0.0927 |
| population MH | 0.0641 / 0.0693 [88] | 0.0689 / 0.0676 [88] | 0.0705 / 0.0641 [88] | 0.0931 / 0.0748 [88] |
| MH T=0.3 | 0.1005 / 0.0871 | 0.1093 / 0.0909 | 0.1090 / 0.0952 | 0.1248 / 0.1128 |

Brier score / expected calibration error over ten bins.
A share of successes is over the samples with an exact reference on which the row was run, a failed run counted as no success: [n] is their number when the budget refused the method on some samples of the column, [k failed] the failed runs among them. Other cells are over the runs that finished, [k] their number when it is smaller than the samples of the column with an exact reference.

### Equations, doubled edge price, by number of available edges: a minimiser of J is evaluated within the budget

| method | 3 edges, B=2 | 4 edges, B=4 | 5 edges, B=8 | 6 edges, B=16 | 9 edges, B=128 | 10 edges, B=256 |
|---|---|---|---|---|---|---|
| MH uniform | 0.062 | 0.475 | 0.427 | 0.635 | 1.000 | 1.000 |
| MH lab 3 informed | 0.062 | 0.431 | 0.594 | 0.938 | 1.000 | 1.000 |
| population MH | n/a | n/a | n/a | 0.156 | 1.000 | 1.000 |
| MH T=0.3 | 0.062 | 0.487 | 0.469 | 0.677 | 1.000 | 1.000 |
| GA crossover | n/a | n/a | n/a | n/a | 0.938 | 1.000 |
| GA diffusion, no effect tests | n/a | n/a | 0.188 | 0.177 | 1.000 | 1.000 |
| greedy, restarts | 0.000 | 0.263 | 0.000 | 0.031 | 1.000 | 1.000 |

A share of successes is over the samples with an exact reference on which the row was run, a failed run counted as no success: [n] is their number when the budget refused the method on some samples of the column, [k failed] the failed runs among them. Other cells are over the runs that finished, [k] their number when it is smaller than the samples of the column with an exact reference.

### Equations, doubled edge price, by number of available edges: the final choice is the truth

| method | 3 edges, B=2 | 4 edges, B=4 | 5 edges, B=8 | 6 edges, B=16 | 9 edges, B=128 | 10 edges, B=256 |
|---|---|---|---|---|---|---|
| exact minimiser | 0.719 | 0.650 | 0.969 | 0.958 | 1.000 | 0.893 |
| MH uniform | 0.000 | 0.306 | 0.417 | 0.604 | 1.000 | 0.893 |
| MH lab 3 informed | 0.000 | 0.256 | 0.583 | 0.896 | 1.000 | 0.893 |
| population MH | n/a | n/a | n/a | 0.135 | 1.000 | 0.893 |
| MH T=0.3 | 0.000 | 0.312 | 0.458 | 0.646 | 1.000 | 0.893 |
| GA crossover | n/a | n/a | n/a | n/a | 0.938 | 0.893 |
| GA diffusion, no effect tests | n/a | n/a | 0.198 | 0.156 | 1.000 | 0.893 |
| greedy, restarts | 0.000 | 0.175 | 0.000 | 0.000 | 1.000 | 0.893 |

The final choice is the graph of the lowest computed J among the first B evaluated: of equal numbers the first evaluated, of two J tied only up to rounding (within 1e-9 times the larger of 1 and |J|) the smaller number, whichever came first; its distances are those of that graph. It counts as the truth only when no other of those graphs ties its J within that tolerance, since which of tied graphs has the smaller number is an accident of rounding. Runs with more than one graph at the lowest J: none.
A share of successes is over the samples with an exact reference on which the row was run, a failed run counted as no success: [n] is their number when the budget refused the method on some samples of the column, [k failed] the failed runs among them. Other cells are over the runs that finished, [k] their number when it is smaller than the samples of the column with an exact reference.

### Equations, doubled edge price: the rule picks a minimiser of J / the truth (shares)

| sampler, samples | lowest loss | most frequent | median probability | shortlist |
|---|---|---|---|---|
| MH uniform, synthetic | 0.864 / 0.776 | 0.787 / 0.702 | 0.784 / 0.702 | 0.858 / 0.773 |
| MH uniform, lab | 0.458 / 0.368 | 0.333 / 0.264 | 0.319 / 0.260 | 0.458 / 0.368 |
| MH lab 3 informed, synthetic | 0.946 / 0.855 | 0.892 / 0.801 | 0.884 / 0.795 | 0.940 / 0.849 |
| MH lab 3 informed, lab | 0.490 / 0.396 | 0.368 / 0.306 | 0.326 / 0.274 | 0.490 / 0.396 |
| population MH, synthetic | 0.747 / 0.666 [320] | 0.691 / 0.616 [320] | 0.694 / 0.619 [320] | 0.722 / 0.644 [320] |
| population MH, lab | 1.000 / 1.000 [32] | 1.000 / 1.000 [32] | 1.000 / 1.000 [32] | 1.000 / 1.000 [32] |
| MH T=0.3, synthetic | 0.878 / 0.790 | 0.795 / 0.707 | 0.787 / 0.702 | 0.875 / 0.787 |
| MH T=0.3, lab | 0.476 / 0.382 | 0.333 / 0.264 | 0.319 / 0.260 | 0.476 / 0.382 |

The truth is the unique minimiser of J on a share of samples: synthetic 0.909, lab 0.778.
Lowest loss: among the states of each chain after its start, the burn-in included; the start itself is not among them. The other rules use the states after the burn-in, the first 0.25 of each chain.
The rule 'lowest loss' picks the truth only when no other state it reads ties its J. Runs with more than one state at the lowest J: none.
A share of successes is over the samples with an exact reference on which the row was run, a failed run counted as no success: [n] is their number when the budget refused the method on some samples of the column, [k failed] the failed runs among them. Other cells are over the runs that finished, [k] their number when it is smaller than the samples of the column with an exact reference.

### Equations, doubled edge price: McNemar against the exact minimiser on 'the chosen graph is the truth'

| row | final choice, synthetic | final choice, lab | final choice, all | lowest loss | most frequent | median probability | shortlist |
|---|---|---|---|---|---|---|---|
| MH uniform | 0:47 p=<1e-4 | 6:120 p=<1e-4 | 6:167 p=<1e-4 | 6:167 p=<1e-4 | 5:218 p=<1e-4 | 6:220 p=<1e-4 | 6:168 p=<1e-4 |
| MH lab 3 informed | 0:19 p=<1e-4 | 6:112 p=<1e-4 | 6:131 p=<1e-4 | 6:131 p=<1e-4 | 5:174 p=<1e-4 | 6:183 p=<1e-4 | 6:133 p=<1e-4 |
| population MH | 0:79 p=<1e-4 [320] | 0:0 p=1 [32] | 0:79 p=<1e-4 [352] | 0:79 p=<1e-4 [352] | 0:95 p=<1e-4 [352] | 0:94 p=<1e-4 [352] | 0:86 p=<1e-4 [352] |
| MH T=0.3 | 0:42 p=<1e-4 | 6:117 p=<1e-4 | 6:159 p=<1e-4 | 6:159 p=<1e-4 | 5:217 p=<1e-4 | 6:221 p=<1e-4 | 6:160 p=<1e-4 |
| GA crossover | 0:0 p=1 [224] | 0:2 p=0.5 [32] | 0:2 p=0.5 [256] | — | — | — | — |
| GA diffusion, no effect tests | 0:77 p=<1e-4 [320] | 1:66 p=<1e-4 [112] | 1:143 p=<1e-4 [432] | — | — | — | — |
| greedy, restarts | 0:92 p=<1e-4 | 0:178 p=<1e-4 | 0:270 p=<1e-4 | — | — | — | — |

a:b = base samples where the row picks the truth on more copies : where exact minimiser does, by the same rule. The exact minimiser counts as the truth only when it is unique.
The final choice is the graph of the lowest computed J among the first B evaluated: of equal numbers the first evaluated, of two J tied only up to rounding (within 1e-9 times the larger of 1 and |J|) the smaller number, whichever came first; its distances are those of that graph. It counts as the truth only when no other of those graphs ties its J within that tolerance, since which of tied graphs has the smaller number is an accident of rounding. Runs with more than one graph at the lowest J, on the samples paired in each row (the row): none.
The rule 'lowest loss' picks the truth only when no other state it reads ties its J. Runs with more than one state at the lowest J, on the samples paired in each row (the row): none.
Paired by base sample, the unit of every paired test here: the copies of a base at its levels share the simulated fields, so they are not independent. A base counts for a variant when the variant recovers the truth on more of its copies than the other does, as a tie when on as many; a:b counts bases. McNemar pairs every sample with a reference on which both rows were run, a failed run counted as a wrong answer: [a / b failed] counts the failed runs of each side, [n] the base samples paired when fewer than the column holds. Numbers are paired as their means over the copies of a base. Base samples of one group still share data. McNemar's p-values are exact two-sided; no p-value is corrected for the number of comparisons.
Base samples per column: synthetic 352, lab 256, all 608

### Equations, doubled edge price: McNemar against MH uniform on 'the chosen graph is the truth'

| row | final choice, synthetic | final choice, lab | final choice, all | lowest loss | most frequent | median probability | shortlist |
|---|---|---|---|---|---|---|---|
| MH lab 3 informed | 29:1 p=<1e-4 | 25:18 p=0.36 | 54:19 p=<1e-4 | 54:19 p=<1e-4 | 61:14 p=<1e-4 | 52:15 p=<1e-4 | 54:20 p=<1e-4 |
| population MH | 5:50 p=<1e-4 [320] | 0:0 p=1 [32] | 5:50 p=<1e-4 [352] | 5:50 p=<1e-4 [352] | 0:36 p=<1e-4 [352] | 0:35 p=<1e-4 [352] | 2:53 p=<1e-4 [352] |
| MH T=0.3 | 5:0 p=0.062 | 4:0 p=0.12 | 9:0 p=0.0039 | 9:0 p=0.0039 | 5:3 p=0.73 | 2:2 p=1 | 9:0 p=0.0039 |
| GA crossover | 0:0 p=1 [224] | 0:2 p=0.5 [32] | 0:2 p=0.5 [256] | — | — | — | — |
| GA diffusion, no effect tests | 7:50 p=<1e-4 [320] | 11:30 p=0.0043 [112] | 18:80 p=<1e-4 [432] | — | — | — | — |
| greedy, restarts | 13:58 p=<1e-4 | 0:70 p=<1e-4 | 13:128 p=<1e-4 | — | — | — | — |

a:b = base samples where the row picks the truth on more copies : where MH uniform does, by the same rule. The exact minimiser counts as the truth only when it is unique.
The final choice is the graph of the lowest computed J among the first B evaluated: of equal numbers the first evaluated, of two J tied only up to rounding (within 1e-9 times the larger of 1 and |J|) the smaller number, whichever came first; its distances are those of that graph. It counts as the truth only when no other of those graphs ties its J within that tolerance, since which of tied graphs has the smaller number is an accident of rounding. Runs with more than one graph at the lowest J, on the samples paired in each row (the row / MH uniform): none.
The rule 'lowest loss' picks the truth only when no other state it reads ties its J. Runs with more than one state at the lowest J, on the samples paired in each row (the row / MH uniform): none.
Paired by base sample, the unit of every paired test here: the copies of a base at its levels share the simulated fields, so they are not independent. A base counts for a variant when the variant recovers the truth on more of its copies than the other does, as a tie when on as many; a:b counts bases. McNemar pairs every sample with a reference on which both rows were run, a failed run counted as a wrong answer: [a / b failed] counts the failed runs of each side, [n] the base samples paired when fewer than the column holds. Numbers are paired as their means over the copies of a base. Base samples of one group still share data. McNemar's p-values are exact two-sided; no p-value is corrected for the number of comparisons.
Base samples per column: synthetic 352, lab 256, all 608

### Equations, doubled edge price: total variation between the kept states and π

| row | synthetic | lab | all |
|---|---|---|---|
| MH uniform | 0.261 (6115) | 0.686 (538) | 0.452 (3605) |
| MH lab 3 informed | 0.190 (6115) | 0.658 (538) | 0.401 (3605) |
| population MH | 0.315 (53436) [320] | 0.049 (35463) [32] | 0.291 (51802) [352] |
| MH T=0.3 | 0.329 (6115) | 0.687 (538) | 0.490 (3605) |

Mean total variation; in brackets the mean number of kept states, which bounds how close a sample of that size can be.
A share of successes is over the samples with an exact reference on which the row was run, a failed run counted as no success: [n] is their number when the budget refused the method on some samples of the column, [k failed] the failed runs among them. Other cells are over the runs that finished, [k] their number when it is smaller than the samples of the column with an exact reference.

### Equations, doubled edge price: diversity at the end of the run

| method | synthetic | lab | all |
|---|---|---|---|
| MH uniform | 1.6 / 0.76 | 1.1 / 0.11 | 1.4 / 0.46 |
| MH lab 3 informed | 1.6 / 0.62 | 1.1 / 0.12 | 1.3 / 0.40 |
| population MH | 3.6 / 1.05 [320] | 1.8 / 0.23 [32] | 3.4 / 0.98 [352] |
| MH T=0.3 | 1.3 / 0.56 | 1.0 / 0.10 | 1.2 / 0.35 |
| GA crossover | 20.0 / 2.43 [224] | 20.0 / 2.59 [32] | 20.0 / 2.45 [256] |
| GA diffusion, no effect tests | 5.0 / 1.85 [320] | 4.8 / 2.02 [128] | 4.9 / 1.90 [448] |
| greedy, restarts | 1.0 / 0.02 | 1.0 / 0.00 | 1.0 / 0.01 |

Distinct graphs / mean number of edges in which two members differ, at the end of the run: the members of a population, the last states of the chains that ran, the local minima of the greedy search.
greedy, restarts: no climb finished on 384 of 640 samples; there its population is the lowest graph it evaluated.
A share of successes is over the samples with an exact reference on which the row was run, a failed run counted as no success: [n] is their number when the budget refused the method on some samples of the column, [k failed] the failed runs among them. Other cells are over the runs that finished, [k] their number when it is smaller than the samples of the column with an exact reference.

### Equations, doubled edge price: cost

| method | distinct graphs (≤ B) | stopped by the cap | fits + instabilities up to B | child fits, whole run | child instabilities, whole run |
|---|---|---|---|---|---|
| MH uniform | 55 | 0.40 | 25 | 25 | 0 |
| MH lab 3 informed | 50 | 0.40 | 45 | 24 | 22 |
| population MH | 127 [352] | 0.71 [352] | 47 [352] | 47 [352] | 0 [352] |
| MH T=0.3 | 34 | 0.40 | 21 | 21 | 0 |
| GA crossover | 240 [256] | 0.00 [256] | 65 [256] | 65 [256] | 0 [256] |
| GA diffusion, no effect tests | 142 [448] | 0.00 [448] | 40 [448] | 40 [448] | 0 [448] |
| greedy, restarts | 101 | 0.00 | 30 | 30 | 0 |

Means over the samples. A fit or an instability is counted once per distinct subgraph of one child; an instability is a bootstrap of the fit with the intervened copies. A budget smaller than the starting graphs of a population refuses that method, so its means may cover fewer samples than the others'.
A share of successes is over the samples with an exact reference on which the row was run, a failed run counted as no success: [n] is their number when the budget refused the method on some samples of the column, [k failed] the failed runs among them. Other cells are over the runs that finished, [k] their number when it is smaller than the samples of the column with an exact reference.

### Equations, doubled edge price: reliability of edge probabilities over all samples, share of true edges per bin (edges in the bin)

|  | [0.0, 0.1) | [0.1, 0.2) | [0.2, 0.3) | [0.3, 0.4) | [0.4, 0.5) | [0.5, 0.6) | [0.6, 0.7) | [0.7, 0.8) | [0.8, 0.9) | [0.9, 1.0] |
|---|---|---|---|---|---|---|---|---|---|---|
| exact minimiser: exact π | 0.019 (2647) | 0.131 (61) | 0.107 (28) | 0.423 (26) | 0.471 (17) | 0.500 (6) | 0.667 (15) | 0.688 (16) | 0.667 (15) | 0.977 (1489) |
| MH uniform | 0.070 (2516) | 0.419 (74) | 0.370 (73) | 0.598 (92) | 0.596 (57) | 0.630 (81) | 0.586 (128) | 0.810 (100) | 0.743 (101) | 0.877 (1098) |
| MH lab 3 informed | 0.064 (2496) | 0.238 (84) | 0.269 (67) | 0.490 (96) | 0.372 (43) | 0.647 (68) | 0.517 (143) | 0.871 (70) | 0.867 (120) | 0.905 (1133) |
| population MH | 0.015 (1911) | 0.507 (136) | 0.626 (147) | 0.671 (164) | 0.662 (74) | 0.730 (63) | 0.733 (15) | 0.800 (5) | 0.500 (4) | 0.993 (585) |
| MH T=0.3 | 0.072 (2579) | 0.592 (49) | 0.515 (66) | 0.582 (79) | 0.627 (51) | 0.614 (83) | 0.619 (126) | 0.825 (97) | 0.729 (96) | 0.880 (1094) |

Samples pooled in each row, of 640: exact minimiser 640, MH uniform 640, MH lab 3 informed 640, population MH 352, MH T=0.3 640. The exact row pools the samples with an exact reference, a sampler those of them on which it ran to the end; a row with no sample is not shown.

### Equations: the choice is the truth with the stability term and with the no stability term

| row | synthetic | lab | all |
|---|---|---|---|
| exact minimiser | 0.915 / 0.812, 38:2 p=<1e-4 | 0.778 / 0.705, 23:2 p=<1e-4 | 0.853 / 0.764, 61:4 p=<1e-4 |
| MH uniform | 0.770 / 0.670, 38:3 p=<1e-4 | 0.368 / 0.347, 7:1 p=0.07 | 0.589 / 0.525, 45:4 p=<1e-4 |
| MH lab 3 informed | 0.847 / 0.756, 37:5 p=<1e-4 | 0.389 / 0.358, 10:1 p=0.012 | 0.641 / 0.577, 47:6 p=<1e-4 |
| population MH | 0.669 / 0.578 [320], 31:2 p=<1e-4 [320] | 0.938 / 0.906 [32], 1:0 p=1 [32] | 0.693 / 0.608 [352], 32:2 p=<1e-4 [352] |
| MH T=0.3 | 0.770 / 0.676, 36:3 p=<1e-4 | 0.368 / 0.358, 6:3 p=0.51 | 0.589 / 0.533, 42:6 p=<1e-4 |
| GA crossover | 0.897 / 0.768 [224], 31:2 p=<1e-4 [224] | 0.844 / 0.812 [32], 2:1 p=1 [32] | 0.891 / 0.773 [256], 33:3 p=<1e-4 [256] |
| GA diffusion, no effect tests | 0.669 / 0.578 [320], 31:2 p=<1e-4 [320] | 0.383 / 0.383 [128], 1:1 p=1 [112] | 0.587 / 0.522 [448], 32:3 p=<1e-4 [432] |
| greedy, restarts | 0.656 / 0.571, 32:2 p=<1e-4 | 0.104 / 0.101, 1:0 p=1 | 0.408 / 0.359, 33:2 p=<1e-4 |

share of samples where the choice is the truth with the stability term / with the no stability term, a failed run counted as no success, [n] the samples when the budget refused the method on some of the column; then McNemar: a:b = base samples where the stability term gives the truth on more copies : where the no stability term does.
The final choice is the graph of the lowest computed J among the first B evaluated: of equal numbers the first evaluated, of two J tied only up to rounding (within 1e-9 times the larger of 1 and |J|) the smaller number, whichever came first; its distances are those of that graph. It counts as the truth only when no other of those graphs ties its J within that tolerance, since which of tied graphs has the smaller number is an accident of rounding. Runs with more than one graph at the lowest J, on the samples paired in each row (with the stability term / with the no stability term): none.
Paired by base sample, the unit of every paired test here: the copies of a base at its levels share the simulated fields, so they are not independent. A base counts for a variant when the variant recovers the truth on more of its copies than the other does, as a tie when on as many; a:b counts bases. McNemar pairs every sample with a reference on which both rows were run, a failed run counted as a wrong answer: [a / b failed] counts the failed runs of each side, [n] the base samples paired when fewer than the column holds. Numbers are paired as their means over the copies of a base. Base samples of one group still share data. McNemar's p-values are exact two-sided; no p-value is corrected for the number of comparisons.
Base samples per column: synthetic 352, lab 256, all 608

### Equations: the choice is the truth with the stability term and with the doubled edge price

| row | synthetic | lab | all |
|---|---|---|---|
| exact minimiser | 0.915 / 0.909, 9:7 p=0.8 | 0.778 / 0.778, 3:6 p=0.51 | 0.853 / 0.850, 12:13 p=1 |
| MH uniform | 0.770 / 0.776, 9:11 p=0.82 | 0.368 / 0.368, 6:7 p=1 | 0.589 / 0.592, 15:18 p=0.73 |
| MH lab 3 informed | 0.847 / 0.855, 7:10 p=0.63 | 0.389 / 0.396, 3:5 p=0.73 | 0.641 / 0.648, 10:15 p=0.42 |
| population MH | 0.669 / 0.666 [320], 7:6 p=1 [320] | 0.938 / 1.000 [32], 0:2 p=0.5 [32] | 0.693 / 0.696 [352], 7:8 p=1 [352] |
| MH T=0.3 | 0.770 / 0.790, 7:14 p=0.19 | 0.368 / 0.382, 2:7 p=0.18 | 0.589 / 0.606, 9:21 p=0.043 |
| GA crossover | 0.897 / 0.893 [224], 7:6 p=1 [224] | 0.844 / 0.938 [32], 1:4 p=0.38 [32] | 0.891 / 0.898 [256], 8:10 p=0.81 [256] |
| GA diffusion, no effect tests | 0.669 / 0.672 [320], 7:8 p=1 [320] | 0.383 / 0.398 [128], 0:2 p=0.5 [112] | 0.587 / 0.594 [448], 7:10 p=0.63 [432] |
| greedy, restarts | 0.656 / 0.648, 9:6 p=0.61 | 0.104 / 0.111, 0:2 p=0.5 | 0.408 / 0.406, 9:8 p=1 |

share of samples where the choice is the truth with the stability term / with the doubled edge price, a failed run counted as no success, [n] the samples when the budget refused the method on some of the column; then McNemar: a:b = base samples where the stability term gives the truth on more copies : where the doubled edge price does.
The final choice is the graph of the lowest computed J among the first B evaluated: of equal numbers the first evaluated, of two J tied only up to rounding (within 1e-9 times the larger of 1 and |J|) the smaller number, whichever came first; its distances are those of that graph. It counts as the truth only when no other of those graphs ties its J within that tolerance, since which of tied graphs has the smaller number is an accident of rounding. Runs with more than one graph at the lowest J, on the samples paired in each row (with the stability term / with the doubled edge price): none.
Paired by base sample, the unit of every paired test here: the copies of a base at its levels share the simulated fields, so they are not independent. A base counts for a variant when the variant recovers the truth on more of its copies than the other does, as a tie when on as many; a:b counts bases. McNemar pairs every sample with a reference on which both rows were run, a failed run counted as a wrong answer: [a / b failed] counts the failed runs of each side, [n] the base samples paired when fewer than the column holds. Numbers are paired as their means over the copies of a base. Base samples of one group still share data. McNemar's p-values are exact two-sided; no p-value is corrected for the number of comparisons.
Base samples per column: synthetic 352, lab 256, all 608

### Equations: failures (variant, cause, count)

| variant | cause | count |
|---|---|---|
| none |  | 0 |

### Equations: methods not run, the budget being too small (variant, cause, count)

| variant | cause | count |
|---|---|---|
| GA crossover, stability term | B = 16 leaves no graph beyond the 20 starting graphs | 96 |
| GA crossover, no stability term | B = 16 leaves no graph beyond the 20 starting graphs | 96 |
| GA crossover, doubled edge price | B = 16 leaves no graph beyond the 20 starting graphs | 96 |
| population MH, stability term | B = 4 leaves no graph beyond the 8 starting graphs | 160 |
| GA crossover, stability term | B = 4 leaves no graph beyond the 20 starting graphs | 160 |
| GA diffusion, no effect tests, stability term | B = 4 leaves no graph beyond the 5 starting graphs | 160 |
| population MH, no stability term | B = 4 leaves no graph beyond the 8 starting graphs | 160 |
| GA crossover, no stability term | B = 4 leaves no graph beyond the 20 starting graphs | 160 |
| GA diffusion, no effect tests, no stability term | B = 4 leaves no graph beyond the 5 starting graphs | 160 |
| population MH, doubled edge price | B = 4 leaves no graph beyond the 8 starting graphs | 160 |
| GA crossover, doubled edge price | B = 4 leaves no graph beyond the 20 starting graphs | 160 |
| GA diffusion, no effect tests, doubled edge price | B = 4 leaves no graph beyond the 5 starting graphs | 160 |
| population MH, stability term | B = 8 leaves no graph beyond the 8 starting graphs | 96 |
| GA crossover, stability term | B = 8 leaves no graph beyond the 20 starting graphs | 96 |
| population MH, no stability term | B = 8 leaves no graph beyond the 8 starting graphs | 96 |
| GA crossover, no stability term | B = 8 leaves no graph beyond the 20 starting graphs | 96 |
| population MH, doubled edge price | B = 8 leaves no graph beyond the 8 starting graphs | 96 |
| GA crossover, doubled edge price | B = 8 leaves no graph beyond the 20 starting graphs | 96 |
| population MH, stability term | B = 2 leaves no graph beyond the 8 starting graphs | 32 |
| GA crossover, stability term | B = 2 leaves no graph beyond the 20 starting graphs | 32 |
| GA diffusion, no effect tests, stability term | B = 2 leaves no graph beyond the 5 starting graphs | 32 |
| population MH, no stability term | B = 2 leaves no graph beyond the 8 starting graphs | 32 |
| GA crossover, no stability term | B = 2 leaves no graph beyond the 20 starting graphs | 32 |
| GA diffusion, no effect tests, no stability term | B = 2 leaves no graph beyond the 5 starting graphs | 32 |
| population MH, doubled edge price | B = 2 leaves no graph beyond the 8 starting graphs | 32 |
| GA crossover, doubled edge price | B = 2 leaves no graph beyond the 20 starting graphs | 32 |
| GA diffusion, no effect tests, doubled edge price | B = 2 leaves no graph beyond the 5 starting graphs | 32 |
