### E3 v2: settings of the genetic algorithms chosen on the tuning datasets

| size, criterion and targets | GA crossover, tuned | hit share / median evaluations up to the first hit, B + 1 without one / mean evaluated graphs | GA diffusion, tuned | hit share / median evaluations up to the first hit, B + 1 without one / mean evaluated graphs |
|---|---|---|---|---|
| n=5, pooled + γ=ln(m)/2, known targets | GA crossover P=20 Q=1, repair | 1.00 / 347.5 / 1024 | GA diffusion K=5 N=20 moves×1 | 1.00 / 146.5 / 645 |
| n=8, pooled + γ=ln(m)/2, known targets | GA crossover P=20 Q=2, repair | 1.00 / 2014.5 / 4096 | GA diffusion K=5 N=20 moves×0.25, repair | 1.00 / 807 / 4096 |
| n=10, pooled + γ=ln(m)/2, known targets | GA crossover P=20 Q=1, repair | 1.00 / 1908.5 / 8192 | GA diffusion K=5 N=20 moves×0.25, repair | 1.00 / 1777 / 8192 |
| n=5, regime + γ=ln(m)/2, hidden targets | GA crossover P=20 Q=1, repair | 1.00 / 481 / 1024 | GA diffusion K=5 N=20 moves×0.25, repair | 1.00 / 172.5 / 984 |
| n=8, regime + γ=ln(m)/2, hidden targets | GA crossover P=20 Q=1, repair | 0.90 / 2042.5 / 4096 | GA diffusion K=5 N=100 moves×0.25, repair | 1.00 / 1469 / 4096 |
| n=10, regime + γ=ln(m)/2, hidden targets | GA crossover P=20 Q=1, repair | 0.90 / 2810 / 8192 | GA diffusion K=20 N=100 moves×0.25, repair | 0.90 / 4888.5 / 8192 |
| n=5, pooled + γ=ln(m)/2, 1 random target, known | GA crossover P=20 Q=1, repair | 0.83 / 541 / 1024 | GA diffusion K=20 N=20 moves×1 | 0.97 / 330.5 / 1022 |
| n=8, pooled + γ=ln(m)/2, 1 random target, known | GA crossover P=20 Q=1, repair | 0.57 / 3241.5 / 4096 | GA diffusion K=20 N=20 moves×0.25, repair | 0.67 / 2544 / 4096 |
| n=10, pooled + γ=ln(m)/2, 1 random target, known | GA crossover P=20 Q=1, repair | 0.40 / >8192 / 8192 | GA diffusion K=20 N=20 moves×0.25, repair | 0.53 / 7525 / 8192 |
| n=5, observational + γ=ln(m)/2, known targets | GA crossover P=20 Q=1, repair | 0.77 / 479 / 1024 | GA diffusion K=20 N=100 moves×0.25, repair † | 0.90 / 424.5 / 1024 |
| n=8, observational + γ=ln(m)/2, known targets | GA crossover P=20 Q=1, repair | 0.30 / >4096 / 4096 | GA diffusion K=20 N=100 moves×0.25, repair † | 0.53 / 3717 / 4096 |
| n=10, observational + γ=ln(m)/2, known targets | GA crossover P=20 Q=1, repair | 0.33 / >8192 / 8192 | GA diffusion K=20 N=100 moves×0.25, repair † | 0.50 / 7959.5 / 8192 |

Chosen by the hit share, ties broken by the median number of evaluated graphs up to the first hit of the exact minimum (B + 1 without one), then by the order of the grid. The tuning datasets share no seed with the evaluation. moves×s scales the four move probabilities of the diffusion algorithm by s.
A tuning dataset without an exact reference is left out for every setting, so that all are judged on the same datasets (the tuning of the price of an edge counts instead a dataset that could not be built as a failed run at every multiplier). Hit share: the tuning datasets with an exact reference on which the setting reached the exact minimum within B, a failed run counted as a miss, [k failed] the failed runs. The tie-breaker is the median over the same datasets of the number of evaluated graphs up to the first that reaches the exact minimum, counted as B + 1 where none did within B, a failed run included. The mean of the evaluated graphs is over the runs that finished, [k] their number when it is smaller.
†: the method reads the effect tests of the dataset (experiment_search.significant_effects), which are computed from its interventional regimes; the criterion of this setting reads regime 0 alone, so the method has information that the criterion does not use and the other methods do not get.

### E3 v2, H2: at equal budget MH finds the exact minimum no less often than the genetic algorithm

| size, criterion and targets | genetic algorithm | hit MH / GA | only MH : only GA | McNemar p | evaluations to the first hit, median MH / GA | fewer evaluations: MH : GA | Wilcoxon p |
|---|---|---|---|---|---|---|---|
| n=5, pooled + γ=ln(m)/2, known targets | GA crossover, tuned | 1.00 / 1.00 | 0:0 | 1 | 119 / 331 | 97:3 (ranks 5036:14) | <1e-4 (normal) |
| n=5, pooled + γ=ln(m)/2, known targets | GA diffusion, tuned | 1.00 / 1.00 | 0:0 | 1 | 119 / 146.5 | 62:38 (ranks 3689.5:1360.5) | <1e-4 (normal) |
| n=5, pooled + γ=ln(m)/2, known targets | GA crossover | 1.00 / 0.77 | 23:0 | <1e-4 | 119 / 312 | 96:4 (ranks 5025:25) | <1e-4 (normal) |
| n=5, pooled + γ=ln(m)/2, known targets | GA diffusion | 1.00 / 1.00 | 0:0 | 1 | 119 / 146.5 | 62:38 (ranks 3689.5:1360.5) | <1e-4 (normal) |
| n=8, pooled + γ=ln(m)/2, known targets | GA crossover, tuned | 1.00 / 0.99 | 1:0 | 1 | 647.5 / 1855.5 | 100:0 (ranks 5050:0) | <1e-4 (normal) |
| n=8, pooled + γ=ln(m)/2, known targets | GA diffusion, tuned | 1.00 / 0.99 | 1:0 | 1 | 647.5 / 817 | 69:31 (ranks 3847.5:1202.5) | <1e-4 (normal) |
| n=8, pooled + γ=ln(m)/2, known targets | GA crossover | 1.00 / 0.06 | 94:0 | <1e-4 | 647.5 / >4096 | 97:3 (ranks 5039:11) | <1e-4 (normal) |
| n=8, pooled + γ=ln(m)/2, known targets | GA diffusion | 1.00 / 0.91 | 9:0 | 0.0039 | 647.5 / 1926 | 98:2 (ranks 5019:31) | <1e-4 (normal) |
| n=10, pooled + γ=ln(m)/2, known targets | GA crossover, tuned | 1.00 / 0.98 | 2:0 | 0.5 | 1378.5 / 2040 | 91:9 (ranks 4822.5:227.5) | <1e-4 (normal) |
| n=10, pooled + γ=ln(m)/2, known targets | GA diffusion, tuned | 1.00 / 1.00 | 0:0 | 1 | 1378.5 / 1789.5 | 75:25 (ranks 4157:893) | <1e-4 (normal) |
| n=10, pooled + γ=ln(m)/2, known targets | GA crossover | 1.00 / 0.01 | 99:0 | <1e-4 | 1378.5 / >8192 | 100:0 (ranks 5050:0) | <1e-4 (normal) |
| n=10, pooled + γ=ln(m)/2, known targets | GA diffusion | 1.00 / 0.62 | 38:0 | <1e-4 | 1378.5 / 6763 | 99:1 (ranks 5042:8) | <1e-4 (normal) |
| n=5, regime + γ=ln(m)/2, hidden targets | GA crossover, tuned | 1.00 / 0.98 | 2:0 | 0.5 | 127.5 / 463.5 | 100:0 (ranks 5050:0) | <1e-4 (normal) |
| n=5, regime + γ=ln(m)/2, hidden targets | GA diffusion, tuned | 1.00 / 0.99 | 1:0 | 1 | 127.5 / 169.5 | 76:24 (ranks 4054.5:995.5) | <1e-4 (normal) |
| n=5, regime + γ=ln(m)/2, hidden targets | GA crossover | 1.00 / 0.42 | 58:0 | <1e-4 | 127.5 / >1024 | 95:5 (ranks 5018:32) | <1e-4 (normal) |
| n=5, regime + γ=ln(m)/2, hidden targets | GA diffusion | 1.00 / 0.99 | 1:0 | 1 | 127.5 / 237.5 | 81:19 (ranks 4762:288) | <1e-4 (normal) |
| n=8, regime + γ=ln(m)/2, hidden targets | GA crossover, tuned | 0.99 / 0.91 | 8:0 | 0.0078 | 696 / 1631.5 | 94:4 (ranks 4819:32) | <1e-4 (normal) |
| n=8, regime + γ=ln(m)/2, hidden targets | GA diffusion, tuned | 0.99 / 0.96 | 4:1 | 0.38 | 696 / 1486.5 | 97:3 (ranks 4951:99) | <1e-4 (normal) |
| n=8, regime + γ=ln(m)/2, hidden targets | GA crossover | 0.99 / 0.00 | 99:0 | <1e-4 | 696 / >4096 | 99:0 (ranks 4950:0) | <1e-4 (normal) |
| n=8, regime + γ=ln(m)/2, hidden targets | GA diffusion | 0.99 / 0.67 | 32:0 | <1e-4 | 696 / 3043.5 | 97:2 (ranks 4942:8) | <1e-4 (normal) |
| n=10, regime + γ=ln(m)/2, hidden targets | GA crossover, tuned | 0.99 / 0.92 | 7:0 | 0.016 | 1432 / 2957 | 94:5 (ranks 4850:100) | <1e-4 (normal) |
| n=10, regime + γ=ln(m)/2, hidden targets | GA diffusion, tuned | 0.99 / 0.90 | 10:1 | 0.012 | 1432 / 5114.5 | 97:3 (ranks 5004:46) | <1e-4 (normal) |
| n=10, regime + γ=ln(m)/2, hidden targets | GA crossover | 0.99 / 0.00 | 99:0 | <1e-4 | 1432 / >8192 | 99:0 (ranks 4950:0) | <1e-4 (normal) |
| n=10, regime + γ=ln(m)/2, hidden targets | GA diffusion | 0.99 / 0.39 | 60:0 | <1e-4 | 1432 / >8192 | 99:0 (ranks 4950:0) | <1e-4 (normal) |
| n=5, pooled + γ=ln(m)/2, 1 random target, known | GA crossover, tuned | 0.98 / 0.90 | 10:2 | 0.039 | 156.5 / 470 | 91:9 (ranks 4815:235) | <1e-4 (normal) |
| n=5, pooled + γ=ln(m)/2, 1 random target, known | GA diffusion, tuned | 0.98 / 0.98 | 2:2 | 1 | 156.5 / 296 | 82:18 (ranks 4562:488) | <1e-4 (normal) |
| n=5, pooled + γ=ln(m)/2, 1 random target, known | GA crossover | 0.98 / 0.57 | 43:2 | <1e-4 | 156.5 / 433.5 | 87:13 (ranks 4734.5:315.5) | <1e-4 (normal) |
| n=5, pooled + γ=ln(m)/2, 1 random target, known | GA diffusion | 0.98 / 0.81 | 17:0 | <1e-4 | 156.5 / 282 | 68:30 (ranks 4027:824) | <1e-4 (normal) |
| n=8, pooled + γ=ln(m)/2, 1 random target, known | GA crossover, tuned | 0.88 / 0.57 | 34:3 | <1e-4 | 1054.5 / 3152.5 | 79:12 (ranks 3841:345) | <1e-4 (normal) |
| n=8, pooled + γ=ln(m)/2, 1 random target, known | GA diffusion, tuned | 0.88 / 0.62 | 28:2 | <1e-4 | 1054.5 / 2992 | 85:5 (ranks 3945:150) | <1e-4 (normal) |
| n=8, pooled + γ=ln(m)/2, 1 random target, known | GA crossover | 0.88 / 0.05 | 83:0 | <1e-4 | 1054.5 / >4096 | 85:3 (ranks 3900:16) | <1e-4 (normal) |
| n=8, pooled + γ=ln(m)/2, 1 random target, known | GA diffusion | 0.88 / 0.25 | 64:1 | <1e-4 | 1054.5 / >4096 | 85:4 (ranks 3910:95) | <1e-4 (normal) |
| n=10, pooled + γ=ln(m)/2, 1 random target, known | GA crossover, tuned | 0.72 / 0.43 | 32:3 | <1e-4 | 2542 / >8192 | 64:11 (ranks 2627:223) | <1e-4 (normal) |
| n=10, pooled + γ=ln(m)/2, 1 random target, known | GA diffusion, tuned | 0.72 / 0.40 | 38:6 | <1e-4 | 2542 / >8192 | 68:10 (ranks 2785:296) | <1e-4 (normal) |
| n=10, pooled + γ=ln(m)/2, 1 random target, known | GA crossover | 0.72 / 0.00 | 72:0 | <1e-4 | 2542 / >8192 | 72:0 (ranks 2628:0) | <1e-4 (normal) |
| n=10, pooled + γ=ln(m)/2, 1 random target, known | GA diffusion | 0.72 / 0.04 | 68:0 | <1e-4 | 2542 / >8192 | 72:0 (ranks 2628:0) | <1e-4 (normal) |
| n=5, observational + γ=ln(m)/2, known targets | GA crossover, tuned | 1.00 / 0.69 | 31:0 | <1e-4 | 179.5 / 555 | 86:14 (ranks 4726:324) | <1e-4 (normal) |
| n=5, observational + γ=ln(m)/2, known targets | GA diffusion, tuned † | 1.00 / 0.93 | 7:0 | 0.016 | 179.5 / 377.5 | 76:24 (ranks 4357:693) | <1e-4 (normal) |
| n=5, observational + γ=ln(m)/2, known targets | GA crossover | 1.00 / 0.47 | 53:0 | <1e-4 | 179.5 / >1024 | 85:15 (ranks 4795.5:254.5) | <1e-4 (normal) |
| n=5, observational + γ=ln(m)/2, known targets | GA diffusion † | 1.00 / 0.60 | 40:0 | <1e-4 | 179.5 / 428 | 72:28 (ranks 4348:702) | <1e-4 (normal) |
| n=8, observational + γ=ln(m)/2, known targets | GA crossover, tuned | 0.66 / 0.43 | 28:5 | <1e-4 | 1813.5 / >4096 | 58:13 (ranks 2233.5:322.5) | <1e-4 (normal) |
| n=8, observational + γ=ln(m)/2, known targets | GA diffusion, tuned † | 0.66 / 0.45 | 29:8 | 0.00075 | 1813.5 / >4096 | 63:11 (ranks 2459:316) | <1e-4 (normal) |
| n=8, observational + γ=ln(m)/2, known targets | GA crossover | 0.66 / 0.02 | 64:0 | <1e-4 | 1813.5 / >4096 | 64:2 (ranks 2203:8) | <1e-4 (normal) |
| n=8, observational + γ=ln(m)/2, known targets | GA diffusion † | 0.66 / 0.12 | 56:2 | <1e-4 | 1813.5 / >4096 | 64:4 (ranks 2321:25) | <1e-4 (normal) |
| n=10, observational + γ=ln(m)/2, known targets | GA crossover, tuned | 0.64 / 0.32 | 38:6 | <1e-4 | 3387.5 / >8192 | 61:9 (ranks 2236:249) | <1e-4 (normal) |
| n=10, observational + γ=ln(m)/2, known targets | GA diffusion, tuned † | 0.64 / 0.36 | 36:8 | <1e-4 | 3387.5 / >8192 | 63:9 (ranks 2440:188) | <1e-4 (normal) |
| n=10, observational + γ=ln(m)/2, known targets | GA crossover | 0.64 / 0.01 | 63:0 | <1e-4 | 3387.5 / >8192 | 63:1 (ranks 2074:6) | <1e-4 (normal) |
| n=10, observational + γ=ln(m)/2, known targets | GA diffusion † | 0.64 / 0.05 | 59:0 | <1e-4 | 3387.5 / >8192 | 64:0 (ranks 2080:0) | <1e-4 (normal) |

MH is MH with the uniform proposal, 4 chains, T=1, untuned. Evaluations to the first hit count B + 1 where the exact minimum was not reached. Paired by dataset, on the datasets with an exact reference. McNemar: a failed run is a miss, [a / b failed] counts them; Wilcoxon: the datasets where both ran, [k] their number when it is smaller, n/a (no pairs) where there is none. Fewer evaluations: the pairs in which MH needed fewer : the genetic algorithm did, equal pairs (both B + 1 among them) left out as by the test. p-values are two-sided, not corrected for the number of comparisons; McNemar's is exact.
Wilcoxon signed-rank: equal pairs are dropped first; p from the exact distribution of the statistic (exact) when no two absolute differences are equal and at most 50 pairs differ, otherwise from its normal approximation with the correction for ties (normal).
Ranks x:y beside the counts a:b of the pairs in which each side is ahead: the sums of the ranks of the absolute differences over those pairs, in the same order, equal pairs left out and equal differences given their mean rank. The signed-rank test reads the ranks, not the counts: a side can be ahead in more pairs and behind by the sums of ranks, and the test then leans to the side of the larger sum.
†: the method reads the effect tests of the dataset (experiment_search.significant_effects), which are computed from its interventional regimes; the criterion of this setting reads regime 0 alone, so the method has information that the criterion does not use and the other methods do not get.

### E3 with the doubled price, n=5, B=1024: how spread π is in each setting, and the methods against it

| criterion and targets | method | probability of the mode of π, median | minimisers, median | mass of π covered at B, median | covered ≥ 0.9 | largest difference from π over the edges, median: weights / frequencies / final |
|---|---|---|---|---|---|---|
| pooled + γ=ln(m)/2, known targets | π | 0.989 | 1.0 | — | — | — |
| pooled + γ=ln(m)/2, known targets | MH uniform | — | — | 1.000 | 1.000 | 0.000 / 0.002 / 0.004 |
| pooled + γ=ln(m)/2, known targets | MH locally balanced | — | — | 1.000 | 0.700 | 0.000 / 0.750 / 0.750 |
| pooled + γ=ln(m)/2, known targets | population MH | — | — | 1.000 | 1.000 | 0.000 / 0.004 / 0.009 |
| pooled + γ=ln(m)/2, known targets | MH T=0.3 | — | — | 1.000 | 1.000 | 0.000 / 0.007 / 0.005 |
| pooled + γ=ln(m)/2, known targets | MH T=0.1 | — | — | 1.000 | 1.000 | 0.000 / 0.010 / 0.010 |
| pooled + γ=ln(m)/2, known targets | GA crossover | — | — | 1.000 | 0.770 | 0.000 / — / 0.500 |
| pooled + γ=ln(m)/2, known targets | GA crossover, repair | — | — | 1.000 | 1.000 | 0.000 / — / 0.448 |
| pooled + γ=ln(m)/2, known targets | GA diffusion | — | — | 1.000 | 1.000 | 0.000 / — / 0.200 |
| pooled + γ=ln(m)/2, known targets | GA diffusion, repair | — | — | 1.000 | 1.000 | 0.000 / — / 0.200 |
| pooled + γ=ln(m)/2, known targets | greedy, restarts | — | — | 1.000 | 1.000 | 0.000 / — / 0.071 |
| pooled + γ=ln(m)/2, known targets | GA crossover, copies kept | — | — | 1.000 | 0.570 | 0.000 / — / 0.014 |
| pooled + γ=ln(m)/2, known targets | GA diffusion, no elitism | — | — | 1.000 | 0.990 | 0.000 / — / 0.998 |
| pooled + γ=ln(m)/2, known targets | GA crossover, tuned | — | — | 1.000 | 1.000 | 0.000 / — / 0.448 |
| pooled + γ=ln(m)/2, known targets | GA diffusion, tuned | — | — | 1.000 | 1.000 | 0.000 / — / 0.200 |
| regime + γ=ln(m)/2, hidden targets | π | 0.990 | 1.0 | — | — | — |
| regime + γ=ln(m)/2, hidden targets | MH uniform | — | — | 1.000 | 1.000 | 0.000 / 0.002 / 0.005 |
| regime + γ=ln(m)/2, hidden targets | MH locally balanced | — | — | 1.000 | 0.620 | 0.000 / 0.750 / 0.750 |
| regime + γ=ln(m)/2, hidden targets | population MH | — | — | 1.000 | 1.000 | 0.000 / 0.017 / 0.085 |
| regime + γ=ln(m)/2, hidden targets | MH T=0.3 | — | — | 1.000 | 0.960 | 0.000 / 0.250 / 0.250 |
| regime + γ=ln(m)/2, hidden targets | MH T=0.1 | — | — | 1.000 | 0.940 | 0.000 / 0.250 / 0.250 |
| regime + γ=ln(m)/2, hidden targets | GA crossover | — | — | 0.000 | 0.420 | 1.000 / — / 1.000 |
| regime + γ=ln(m)/2, hidden targets | GA crossover, repair | — | — | 1.000 | 0.980 | 0.000 / — / 0.449 |
| regime + γ=ln(m)/2, hidden targets | GA diffusion | — | — | 1.000 | 0.990 | 0.000 / — / 0.200 |
| regime + γ=ln(m)/2, hidden targets | GA diffusion, repair | — | — | 1.000 | 1.000 | 0.000 / — / 0.200 |
| regime + γ=ln(m)/2, hidden targets | greedy, restarts | — | — | 1.000 | 0.990 | 0.000 / — / 0.250 |
| regime + γ=ln(m)/2, hidden targets | GA crossover, copies kept | — | — | 0.000 | 0.180 | 1.000 / — / 1.000 |
| regime + γ=ln(m)/2, hidden targets | GA diffusion, no elitism | — | — | 1.000 | 0.960 | 0.000 / — / 1.000 |
| regime + γ=ln(m)/2, hidden targets | GA crossover, tuned | — | — | 1.000 | 0.980 | 0.000 / — / 0.449 |
| regime + γ=ln(m)/2, hidden targets | GA diffusion, tuned | — | — | 1.000 | 0.990 | 0.000 / — / 0.200 |
| pooled + γ=ln(m)/2, 1 random target, known | π | 0.426 | 2.0 | — | — | — |
| pooled + γ=ln(m)/2, 1 random target, known | MH uniform | — | — | 1.000 | 0.970 | 0.000 / 0.044 / 0.250 |
| pooled + γ=ln(m)/2, 1 random target, known | MH locally balanced | — | — | 1.000 | 0.770 | 0.000 / 0.517 / 0.548 |
| pooled + γ=ln(m)/2, 1 random target, known | population MH | — | — | 1.000 | 1.000 | 0.000 / 0.115 / 0.245 |
| pooled + γ=ln(m)/2, 1 random target, known | MH T=0.3 | — | — | 0.996 | 0.800 | 0.003 / 0.265 / 0.322 |
| pooled + γ=ln(m)/2, 1 random target, known | MH T=0.1 | — | — | 0.993 | 0.730 | 0.006 / 0.320 / 0.423 |
| pooled + γ=ln(m)/2, 1 random target, known | GA crossover | — | — | 0.337 | 0.160 | 0.604 / — / 0.635 |
| pooled + γ=ln(m)/2, 1 random target, known | GA crossover, repair | — | — | 0.997 | 0.780 | 0.003 / — / 0.364 |
| pooled + γ=ln(m)/2, 1 random target, known | GA diffusion | — | — | 0.995 | 0.680 | 0.004 / — / 0.381 |
| pooled + γ=ln(m)/2, 1 random target, known | GA diffusion, repair | — | — | 0.997 | 0.760 | 0.002 / — / 0.342 |
| pooled + γ=ln(m)/2, 1 random target, known | greedy, restarts | — | — | 0.993 | 0.760 | 0.005 / — / 0.510 |
| pooled + γ=ln(m)/2, 1 random target, known | GA crossover, copies kept | — | — | 0.066 | 0.090 | 0.809 / — / 0.809 |
| pooled + γ=ln(m)/2, 1 random target, known | GA diffusion, no elitism | — | — | 0.834 | 0.460 | 0.116 / — / 0.981 |
| pooled + γ=ln(m)/2, 1 random target, known | GA crossover, tuned | — | — | 0.997 | 0.780 | 0.003 / — / 0.364 |
| pooled + γ=ln(m)/2, 1 random target, known | GA diffusion, tuned | — | — | 0.997 | 0.820 | 0.003 / — / 0.345 |
| observational + γ=ln(m)/2, known targets | π | 0.209 | 3.0 | — | — | — |
| observational + γ=ln(m)/2, known targets | MH uniform | — | — | 0.997 | 0.970 | 0.002 / 0.065 / 0.319 |
| observational + γ=ln(m)/2, known targets | MH locally balanced | — | — | 0.973 | 0.640 | 0.023 / 0.443 / 0.493 |
| observational + γ=ln(m)/2, known targets | population MH | — | — | 0.998 | 0.980 | 0.001 / 0.168 / 0.270 |
| observational + γ=ln(m)/2, known targets | MH T=0.3 | — | — | 0.952 | 0.640 | 0.035 / 0.335 / 0.448 |
| observational + γ=ln(m)/2, known targets | MH T=0.1 | — | — | 0.914 | 0.520 | 0.061 / 0.396 / 0.490 |
| observational + γ=ln(m)/2, known targets | GA crossover | — | — | 0.187 | 0.070 | 0.647 / — / 0.642 |
| observational + γ=ln(m)/2, known targets | GA crossover, repair | — | — | 0.721 | 0.350 | 0.208 / — / 0.358 |
| observational + γ=ln(m)/2, known targets | GA diffusion † | — | — | 0.556 | 0.250 | 0.335 / — / 0.510 |
| observational + γ=ln(m)/2, known targets | GA diffusion, repair † | — | — | 0.852 | 0.420 | 0.103 / — / 0.383 |
| observational + γ=ln(m)/2, known targets | greedy, restarts | — | — | 0.740 | 0.310 | 0.134 / — / 0.509 |
| observational + γ=ln(m)/2, known targets | GA crossover, copies kept | — | — | 0.019 | 0.010 | 0.777 / — / 0.886 |
| observational + γ=ln(m)/2, known targets | GA diffusion, no elitism † | — | — | 0.220 | 0.110 | 0.529 / — / 0.968 |
| observational + γ=ln(m)/2, known targets | GA crossover, tuned | — | — | 0.721 | 0.350 | 0.208 / — / 0.358 |
| observational + γ=ln(m)/2, known targets | GA diffusion, tuned † | — | — | 0.968 | 0.710 | 0.024 / — / 0.281 |

π(G) ∝ exp(-J(G)) over the DAGs, J the loss of the criterion with its price; its mode has the probability exp(-ln Z_rel), the share of every minimiser. Weights: the distinct graphs a method evaluated within B, each weighted by exp(-J); frequencies: the states the chains or members kept after the burn-in, samplers only; final: the final population.
A share of successes counts a failed run as no success, over the datasets that have an exact reference; [k failed] counts such runs. Other cells are over the runs that finished, [k] their number when it is smaller.
†: the method reads the effect tests of the dataset (experiment_search.significant_effects), which are computed from its interventional regimes; the criterion of this setting reads regime 0 alone, so the method has information that the criterion does not use and the other methods do not get.

### E3 with the doubled price, n=8, B=4096: how spread π is in each setting, and the methods against it

| criterion and targets | method | probability of the mode of π, median | minimisers, median | mass of π covered at B, median | covered ≥ 0.9 | largest difference from π over the edges, median: weights / frequencies / final |
|---|---|---|---|---|---|---|
| pooled + γ=ln(m)/2, known targets | π | 0.948 | 1.0 | — | — | — |
| pooled + γ=ln(m)/2, known targets | MH uniform | — | — | 1.000 | 1.000 | 0.000 / 0.004 / 0.016 |
| pooled + γ=ln(m)/2, known targets | MH locally balanced | — | — | 0.000 | 0.210 | 1.000 / 0.750 / 0.750 |
| pooled + γ=ln(m)/2, known targets | population MH | — | — | 1.000 | 1.000 | 0.000 / 0.041 / 0.123 |
| pooled + γ=ln(m)/2, known targets | MH T=0.3 | — | — | 0.999 | 0.950 | 0.000 / 0.250 / 0.250 |
| pooled + γ=ln(m)/2, known targets | MH T=0.1 | — | — | 0.999 | 0.950 | 0.000 / 0.250 / 0.250 |
| pooled + γ=ln(m)/2, known targets | GA crossover | — | — | 0.000 | 0.060 | 1.000 / — / 1.000 |
| pooled + γ=ln(m)/2, known targets | GA crossover, repair | — | — | 1.000 | 1.000 | 0.000 / — / 0.049 |
| pooled + γ=ln(m)/2, known targets | GA diffusion | — | — | 0.999 | 0.910 | 0.001 / — / 0.198 |
| pooled + γ=ln(m)/2, known targets | GA diffusion, repair | — | — | 0.992 | 0.960 | 0.002 / — / 0.198 |
| pooled + γ=ln(m)/2, known targets | greedy, restarts | — | — | 0.999 | 0.980 | 0.000 / — / 0.200 |
| pooled + γ=ln(m)/2, known targets | GA crossover, copies kept | — | — | 0.000 | 0.050 | 1.000 / — / 1.000 |
| pooled + γ=ln(m)/2, known targets | GA diffusion, no elitism | — | — | 0.000 | 0.000 | 1.000 / — / 1.000 |
| pooled + γ=ln(m)/2, known targets | GA crossover, tuned | — | — | 0.999 | 0.980 | 0.001 / — / 0.049 |
| pooled + γ=ln(m)/2, known targets | GA diffusion, tuned | — | — | 1.000 | 0.990 | 0.000 / — / 0.197 |
| regime + γ=ln(m)/2, hidden targets | π | 0.952 | 1.0 | — | — | — |
| regime + γ=ln(m)/2, hidden targets | MH uniform | — | — | 1.000 | 0.990 | 0.000 / 0.068 / 0.039 |
| regime + γ=ln(m)/2, hidden targets | MH locally balanced | — | — | 0.000 | 0.220 | 1.000 / 0.751 / 0.750 |
| regime + γ=ln(m)/2, hidden targets | population MH | — | — | 1.000 | 1.000 | 0.000 / 0.144 / 0.125 |
| regime + γ=ln(m)/2, hidden targets | MH T=0.3 | — | — | 0.999 | 0.920 | 0.000 / 0.250 / 0.250 |
| regime + γ=ln(m)/2, hidden targets | MH T=0.1 | — | — | 0.999 | 0.890 | 0.000 / 0.500 / 0.500 |
| regime + γ=ln(m)/2, hidden targets | GA crossover | — | — | 0.000 | 0.000 | 1.000 / — / 1.000 |
| regime + γ=ln(m)/2, hidden targets | GA crossover, repair | — | — | 1.000 | 0.910 | 0.000 / — / 0.049 |
| regime + γ=ln(m)/2, hidden targets | GA diffusion | — | — | 0.996 | 0.650 | 0.001 / — / 0.198 |
| regime + γ=ln(m)/2, hidden targets | GA diffusion, repair | — | — | 0.994 | 0.920 | 0.002 / — / 0.198 |
| regime + γ=ln(m)/2, hidden targets | greedy, restarts | — | — | 0.999 | 0.960 | 0.000 / — / 0.250 |
| regime + γ=ln(m)/2, hidden targets | GA crossover, copies kept | — | — | 0.000 | 0.010 | 1.000 / — / 1.000 |
| regime + γ=ln(m)/2, hidden targets | GA diffusion, no elitism | — | — | 0.000 | 0.000 | 1.000 / — / 1.000 |
| regime + γ=ln(m)/2, hidden targets | GA crossover, tuned | — | — | 1.000 | 0.910 | 0.000 / — / 0.049 |
| regime + γ=ln(m)/2, hidden targets | GA diffusion, tuned | — | — | 1.000 | 0.960 | 0.000 / — / 0.198 |
| pooled + γ=ln(m)/2, 1 random target, known | π | 0.299 | 2.0 | — | — | — |
| pooled + γ=ln(m)/2, 1 random target, known | MH uniform | — | — | 0.988 | 0.790 | 0.004 / 0.397 / 0.496 |
| pooled + γ=ln(m)/2, 1 random target, known | MH locally balanced | — | — | 0.000 | 0.150 | 0.990 / 0.824 / 0.750 |
| pooled + γ=ln(m)/2, 1 random target, known | population MH | — | — | 0.984 | 0.800 | 0.006 / 0.452 / 0.495 |
| pooled + γ=ln(m)/2, 1 random target, known | MH T=0.3 | — | — | 0.962 | 0.610 | 0.016 / 0.509 / 0.500 |
| pooled + γ=ln(m)/2, 1 random target, known | MH T=0.1 | — | — | 0.928 | 0.530 | 0.039 / 0.575 / 0.597 |
| pooled + γ=ln(m)/2, 1 random target, known | GA crossover | — | — | 0.000 | 0.010 | 1.000 / — / 1.000 |
| pooled + γ=ln(m)/2, 1 random target, known | GA crossover, repair | — | — | 0.692 | 0.450 | 0.260 / — / 0.362 |
| pooled + γ=ln(m)/2, 1 random target, known | GA diffusion | — | — | 0.000 | 0.040 | 0.998 / — / 1.000 |
| pooled + γ=ln(m)/2, 1 random target, known | GA diffusion, repair | — | — | 0.011 | 0.130 | 0.949 / — / 0.956 |
| pooled + γ=ln(m)/2, 1 random target, known | greedy, restarts | — | — | 0.059 | 0.200 | 0.645 / — / 0.667 |
| pooled + γ=ln(m)/2, 1 random target, known | GA crossover, copies kept | — | — | 0.000 | 0.030 | 1.000 / — / 1.000 |
| pooled + γ=ln(m)/2, 1 random target, known | GA diffusion, no elitism | — | — | 0.000 | 0.000 | 1.000 / — / 1.000 |
| pooled + γ=ln(m)/2, 1 random target, known | GA crossover, tuned | — | — | 0.692 | 0.450 | 0.260 / — / 0.362 |
| pooled + γ=ln(m)/2, 1 random target, known | GA diffusion, tuned | — | — | 0.749 | 0.420 | 0.207 / — / 0.288 |
| observational + γ=ln(m)/2, known targets | π | 0.186 | 3.0 | — | — | — |
| observational + γ=ln(m)/2, known targets | MH uniform | — | — | 0.899 | 0.500 | 0.058 / 0.563 / 0.536 |
| observational + γ=ln(m)/2, known targets | MH locally balanced | — | — | 0.001 | 0.100 | 0.949 / 0.848 / 0.750 |
| observational + γ=ln(m)/2, known targets | population MH | — | — | 0.873 | 0.460 | 0.065 / 0.593 / 0.562 |
| observational + γ=ln(m)/2, known targets | MH T=0.3 | — | — | 0.307 | 0.330 | 0.633 / 0.736 / 0.748 |
| observational + γ=ln(m)/2, known targets | MH T=0.1 | — | — | 0.075 | 0.270 | 0.744 / 0.745 / 0.748 |
| observational + γ=ln(m)/2, known targets | GA crossover | — | — | 0.000 | 0.000 | 1.000 / — / 1.000 |
| observational + γ=ln(m)/2, known targets | GA crossover, repair | — | — | 0.100 | 0.240 | 0.815 / — / 0.818 |
| observational + γ=ln(m)/2, known targets | GA diffusion † | — | — | 0.000 | 0.020 | 0.997 / — / 0.997 |
| observational + γ=ln(m)/2, known targets | GA diffusion, repair † | — | — | 0.002 | 0.040 | 0.973 / — / 0.978 |
| observational + γ=ln(m)/2, known targets | greedy, restarts | — | — | 0.003 | 0.040 | 0.940 / — / 0.736 |
| observational + γ=ln(m)/2, known targets | GA crossover, copies kept | — | — | 0.000 | 0.010 | 1.000 / — / 1.000 |
| observational + γ=ln(m)/2, known targets | GA diffusion, no elitism † | — | — | 0.000 | 0.000 | 0.996 / — / 1.000 |
| observational + γ=ln(m)/2, known targets | GA crossover, tuned | — | — | 0.100 | 0.240 | 0.815 / — / 0.818 |
| observational + γ=ln(m)/2, known targets | GA diffusion, tuned † | — | — | 0.175 | 0.150 | 0.618 / — / 0.593 |

π(G) ∝ exp(-J(G)) over the DAGs, J the loss of the criterion with its price; its mode has the probability exp(-ln Z_rel), the share of every minimiser. Weights: the distinct graphs a method evaluated within B, each weighted by exp(-J); frequencies: the states the chains or members kept after the burn-in, samplers only; final: the final population.
A share of successes counts a failed run as no success, over the datasets that have an exact reference; [k failed] counts such runs. Other cells are over the runs that finished, [k] their number when it is smaller.
†: the method reads the effect tests of the dataset (experiment_search.significant_effects), which are computed from its interventional regimes; the criterion of this setting reads regime 0 alone, so the method has information that the criterion does not use and the other methods do not get.

### E3 with the doubled price, n=10, B=8192: how spread π is in each setting, and the methods against it

| criterion and targets | method | probability of the mode of π, median | minimisers, median | mass of π covered at B, median | covered ≥ 0.9 | largest difference from π over the edges, median: weights / frequencies / final |
|---|---|---|---|---|---|---|
| pooled + γ=ln(m)/2, known targets | π | 0.908 | 1.0 | — | — | — |
| pooled + γ=ln(m)/2, known targets | MH uniform | — | — | 1.000 | 1.000 | 0.000 / 0.005 / 0.041 |
| pooled + γ=ln(m)/2, known targets | MH locally balanced | — | — | 0.000 | 0.050 | 1.000 / 1.000 / 1.000 |
| pooled + γ=ln(m)/2, known targets | population MH | — | — | 1.000 | 1.000 | 0.000 / 0.125 / 0.125 |
| pooled + γ=ln(m)/2, known targets | MH T=0.3 | — | — | 0.997 | 0.980 | 0.001 / 0.250 / 0.250 |
| pooled + γ=ln(m)/2, known targets | MH T=0.1 | — | — | 0.997 | 0.950 | 0.001 / 0.250 / 0.250 |
| pooled + γ=ln(m)/2, known targets | GA crossover | — | — | 0.000 | 0.010 | 1.000 / — / 1.000 |
| pooled + γ=ln(m)/2, known targets | GA crossover, repair | — | — | 1.000 | 0.980 | 0.000 / — / 0.049 |
| pooled + γ=ln(m)/2, known targets | GA diffusion | — | — | 0.923 | 0.570 | 0.019 / — / 0.198 |
| pooled + γ=ln(m)/2, known targets | GA diffusion, repair | — | — | 0.004 | 0.160 | 0.609 / — / 0.399 |
| pooled + γ=ln(m)/2, known targets | greedy, restarts | — | — | 0.997 | 0.940 | 0.001 / — / 0.250 |
| pooled + γ=ln(m)/2, known targets | GA crossover, copies kept | — | — | 0.000 | 0.020 | 1.000 / — / 1.000 |
| pooled + γ=ln(m)/2, known targets | GA diffusion, no elitism | — | — | 0.000 | 0.000 | 1.000 / — / 1.000 |
| pooled + γ=ln(m)/2, known targets | GA crossover, tuned | — | — | 1.000 | 0.980 | 0.000 / — / 0.049 |
| pooled + γ=ln(m)/2, known targets | GA diffusion, tuned | — | — | 0.999 | 1.000 | 0.000 / — / 0.196 |
| regime + γ=ln(m)/2, hidden targets | π | 0.913 | 1.0 | — | — | — |
| regime + γ=ln(m)/2, hidden targets | MH uniform | — | — | 1.000 | 0.990 | 0.000 / 0.092 / 0.249 |
| regime + γ=ln(m)/2, hidden targets | MH locally balanced | — | — | 0.000 | 0.060 | 1.000 / 1.000 / 1.000 |
| regime + γ=ln(m)/2, hidden targets | population MH | — | — | 1.000 | 1.000 | 0.000 / 0.250 / 0.250 |
| regime + γ=ln(m)/2, hidden targets | MH T=0.3 | — | — | 0.996 | 0.870 | 0.001 / 0.345 / 0.250 |
| regime + γ=ln(m)/2, hidden targets | MH T=0.1 | — | — | 0.996 | 0.840 | 0.001 / 0.500 / 0.500 |
| regime + γ=ln(m)/2, hidden targets | GA crossover | — | — | 0.000 | 0.000 | 1.000 / — / 1.000 |
| regime + γ=ln(m)/2, hidden targets | GA crossover, repair | — | — | 1.000 | 0.920 | 0.000 / — / 0.049 |
| regime + γ=ln(m)/2, hidden targets | GA diffusion | — | — | 0.003 | 0.370 | 0.762 / — / 0.541 |
| regime + γ=ln(m)/2, hidden targets | GA diffusion, repair | — | — | 0.006 | 0.220 | 0.602 / — / 0.486 |
| regime + γ=ln(m)/2, hidden targets | greedy, restarts | — | — | 0.997 | 0.940 | 0.001 / — / 0.333 |
| regime + γ=ln(m)/2, hidden targets | GA crossover, copies kept | — | — | 0.000 | 0.000 | 1.000 / — / 1.000 |
| regime + γ=ln(m)/2, hidden targets | GA diffusion, no elitism | — | — | 0.000 | 0.000 | 1.000 / — / 1.000 |
| regime + γ=ln(m)/2, hidden targets | GA crossover, tuned | — | — | 1.000 | 0.920 | 0.000 / — / 0.049 |
| regime + γ=ln(m)/2, hidden targets | GA diffusion, tuned | — | — | 0.989 | 0.880 | 0.002 / — / 0.049 |
| pooled + γ=ln(m)/2, 1 random target, known | π | 0.195 | 3.5 | — | — | — |
| pooled + γ=ln(m)/2, 1 random target, known | MH uniform | — | — | 0.950 | 0.610 | 0.011 / 0.500 / 0.500 |
| pooled + γ=ln(m)/2, 1 random target, known | MH locally balanced | — | — | 0.000 | 0.040 | 1.000 / 0.997 / 1.000 |
| pooled + γ=ln(m)/2, 1 random target, known | population MH | — | — | 0.924 | 0.540 | 0.019 / 0.608 / 0.536 |
| pooled + γ=ln(m)/2, 1 random target, known | MH T=0.3 | — | — | 0.744 | 0.420 | 0.204 / 0.742 / 0.744 |
| pooled + γ=ln(m)/2, 1 random target, known | MH T=0.1 | — | — | 0.150 | 0.350 | 0.716 / 0.750 / 0.750 |
| pooled + γ=ln(m)/2, 1 random target, known | GA crossover | — | — | 0.000 | 0.000 | 1.000 / — / 1.000 |
| pooled + γ=ln(m)/2, 1 random target, known | GA crossover, repair | — | — | 0.062 | 0.300 | 0.839 / — / 0.840 |
| pooled + γ=ln(m)/2, 1 random target, known | GA diffusion | — | — | 0.000 | 0.000 | 1.000 / — / 1.000 |
| pooled + γ=ln(m)/2, 1 random target, known | GA diffusion, repair | — | — | 0.000 | 0.000 | 0.999 / — / 1.000 |
| pooled + γ=ln(m)/2, 1 random target, known | greedy, restarts | — | — | 0.000 | 0.010 | 0.995 / — / 0.800 |
| pooled + γ=ln(m)/2, 1 random target, known | GA crossover, copies kept | — | — | 0.000 | 0.000 | 1.000 / — / 1.000 |
| pooled + γ=ln(m)/2, 1 random target, known | GA diffusion, no elitism | — | — | 0.000 | 0.000 | 1.000 / — / 1.000 |
| pooled + γ=ln(m)/2, 1 random target, known | GA crossover, tuned | — | — | 0.062 | 0.300 | 0.839 / — / 0.840 |
| pooled + γ=ln(m)/2, 1 random target, known | GA diffusion, tuned | — | — | 0.009 | 0.150 | 0.880 / — / 0.870 |
| observational + γ=ln(m)/2, known targets | π | 0.112 | 4.0 | — | — | — |
| observational + γ=ln(m)/2, known targets | MH uniform | — | — | 0.784 | 0.330 | 0.097 / 0.702 / 0.724 |
| observational + γ=ln(m)/2, known targets | MH locally balanced | — | — | 0.000 | 0.020 | 1.000 / 0.980 / 0.994 |
| observational + γ=ln(m)/2, known targets | population MH | — | — | 0.694 | 0.270 | 0.077 / 0.630 / 0.624 |
| observational + γ=ln(m)/2, known targets | MH T=0.3 | — | — | 0.287 | 0.300 | 0.635 / 0.744 / 0.747 |
| observational + γ=ln(m)/2, known targets | MH T=0.1 | — | — | 0.068 | 0.190 | 0.807 / 0.750 / 0.750 |
| observational + γ=ln(m)/2, known targets | GA crossover | — | — | 0.000 | 0.000 | 1.000 / — / 1.000 |
| observational + γ=ln(m)/2, known targets | GA crossover, repair | — | — | 0.000 | 0.140 | 0.997 / — / 0.999 |
| observational + γ=ln(m)/2, known targets | GA diffusion † | — | — | 0.000 | 0.000 | 1.000 / — / 1.000 |
| observational + γ=ln(m)/2, known targets | GA diffusion, repair † | — | — | 0.000 | 0.000 | 0.997 / — / 0.998 |
| observational + γ=ln(m)/2, known targets | greedy, restarts | — | — | 0.000 | 0.000 | 0.991 / — / 0.800 |
| observational + γ=ln(m)/2, known targets | GA crossover, copies kept | — | — | 0.000 | 0.000 | 1.000 / — / 1.000 |
| observational + γ=ln(m)/2, known targets | GA diffusion, no elitism † | — | — | 0.000 | 0.000 | 1.000 / — / 1.000 |
| observational + γ=ln(m)/2, known targets | GA crossover, tuned | — | — | 0.000 | 0.140 | 0.997 / — / 0.999 |
| observational + γ=ln(m)/2, known targets | GA diffusion, tuned † | — | — | 0.003 | 0.030 | 0.988 / — / 0.988 |

π(G) ∝ exp(-J(G)) over the DAGs, J the loss of the criterion with its price; its mode has the probability exp(-ln Z_rel), the share of every minimiser. Weights: the distinct graphs a method evaluated within B, each weighted by exp(-J); frequencies: the states the chains or members kept after the burn-in, samplers only; final: the final population.
A share of successes counts a failed run as no success, over the datasets that have an exact reference; [k failed] counts such runs. Other cells are over the runs that finished, [k] their number when it is smaller.
†: the method reads the effect tests of the dataset (experiment_search.significant_effects), which are computed from its interventional regimes; the criterion of this setting reads regime 0 alone, so the method has information that the criterion does not use and the other methods do not get.

### E3, pooled + γ=ln(m)/2, known targets, n=5: against the exact landscape, B=1024, 100 datasets

| method | reached the exact minimum | evaluations to reach it, median | final choice = truth, a tie as a uniform pick | final choice = truth, strictly | ties of the final choice | mass of π covered, median [quartiles] | covered ≥ 0.9 | covered ≤ 0.1 | largest difference from π over the edges, median: weights / frequencies / final | mean difference from π over the edges, mean: weights / frequencies / final | Brier against the truth: weights / frequencies / final | graph of the edges above 1/2 + 1e-9 = truth (weights) | largest gap between two chains, median |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| exact π | — | — | — | — | — | 1 | — | — | 0 | 0 | 0.0004 | 0.990 | — |
| MH uniform | 1.000 | 119 | 0.990 | 0.990 | 0.000 | 1.000 [1.000, 1.000] | 1.000 | 0.000 | 0.000 / 0.002 / 0.004 | 0.000 / 0.009 / 0.007 | 0.0004 / 0.0025 / 0.0020 | 0.990 | 0.008 |
| MH locally balanced | 0.700 | 316.5 | 0.690 | 0.690 | 0.000 | 1.000 [0.002, 1.000] | 0.700 | 0.300 | 0.000 / 0.750 / 0.750 | 0.036 / 0.265 / 0.265 | 0.0353 / 0.1356 / 0.1353 | 0.690 | 1.000 |
| population MH | 1.000 | 197.5 | 0.990 | 0.990 | 0.000 | 1.000 [1.000, 1.000] | 1.000 | 0.000 | 0.000 / 0.004 / 0.009 | 0.000 / 0.020 / 0.017 | 0.0004 / 0.0046 / 0.0038 | 0.990 | 0.010 |
| MH T=0.3 | 1.000 | 119 | 0.990 | 0.990 | 0.000 | 1.000 [1.000, 1.000] | 1.000 | 0.000 | 0.000 / 0.007 / 0.005 | 0.000 / 0.031 / 0.030 | 0.0004 / 0.0115 / 0.0111 | 0.990 | 0.000 |
| MH T=0.1 | 1.000 | 119 | 0.990 | 0.990 | 0.000 | 1.000 [1.000, 1.000] | 1.000 | 0.000 | 0.000 / 0.010 / 0.010 | 0.000 / 0.035 / 0.035 | 0.0004 / 0.0138 / 0.0134 | 0.990 | 0.000 |
| GA crossover | 0.770 | 312 | 0.760 | 0.760 | 0.000 | 1.000 [1.000, 1.000] | 0.770 | 0.230 | 0.000 / — / 0.500 | 0.041 / — / 0.140 | 0.0409 / — / 0.0726 | 0.760 | — |
| GA crossover, repair | 1.000 | 331 | 0.990 | 0.990 | 0.000 | 1.000 [1.000, 1.000] | 1.000 | 0.000 | 0.000 / — / 0.448 | 0.000 / — / 0.104 | 0.0004 / — / 0.0371 | 0.990 | — |
| GA diffusion | 1.000 | 146.5 | 0.990 | 0.990 | 0.000 | 1.000 [1.000, 1.000] | 1.000 | 0.000 | 0.000 / — / 0.200 | 0.000 / — / 0.048 | 0.0004 / — / 0.0149 | 0.990 | — |
| GA diffusion, repair | 1.000 | 180.5 | 0.990 | 0.990 | 0.000 | 1.000 [1.000, 1.000] | 1.000 | 0.000 | 0.000 / — / 0.200 | 0.000 / — / 0.048 | 0.0004 / — / 0.0149 | 0.990 | — |
| greedy, restarts | 1.000 | 133 | 0.990 | 0.990 | 0.000 | 1.000 [1.000, 1.000] | 1.000 | 0.000 | 0.000 / — / 0.071 | 0.000 / — / 0.040 | 0.0004 / — / 0.0117 | 0.990 | — |
| GA crossover, copies kept | 0.570 | 274.5 | 0.560 | 0.560 | 0.000 | 1.000 [0.000, 1.000] | 0.570 | 0.430 | 0.000 / — / 0.014 | 0.077 / — / 0.078 | 0.0764 / — / 0.0775 | 0.560 | — |
| GA diffusion, no elitism | 0.990 | 179.5 | 0.980 | 0.980 | 0.000 | 1.000 [1.000, 1.000] | 0.990 | 0.010 | 0.000 / — / 0.998 | 0.001 / — / 0.148 | 0.0014 / — / 0.1066 | 0.980 | — |
| GA crossover, tuned | 1.000 | 331 | 0.990 | 0.990 | 0.000 | 1.000 [1.000, 1.000] | 1.000 | 0.000 | 0.000 / — / 0.448 | 0.000 / — / 0.104 | 0.0004 / — / 0.0371 | 0.990 | — |
| GA diffusion, tuned | 1.000 | 146.5 | 0.990 | 0.990 | 0.000 | 1.000 [1.000, 1.000] | 1.000 | 0.000 | 0.000 / — / 0.200 | 0.000 / — / 0.048 | 0.0004 / — / 0.0149 | 0.990 | — |

π(G) ∝ exp(-J(G)) over the DAGs, J the loss of the criterion with its price; its edge probabilities are exact. Weights: the distinct graphs the method evaluated within B, each weighted by exp(-J); its total variation to π is 1 minus the mass covered. Frequencies: the states the chains or members kept after the burn-in, samplers only. Final: the final population (chains, members or local minima).
Differences from π are absolute, edge by edge. A dataset where the exact minimum was not reached counts as B + 1 evaluations. The row of π gives its Brier score and the share of datasets where its graph of the edges above 1/2 + 1e-9 is the truth; π gives the truth itself a mean probability of 0.976.
The graph of the edges above 1/2 keeps an edge whose probability exceeds 1/2 by more than 1e-9: the two orientations of an edge the data cannot orient have probability 1/2 each up to rounding, so an edge within 1e-9 of 1/2 is left out.
Covered ≤ 0.1: the share of the runs whose mass of π covered is at most 0.1, over the same runs as the median and the quartiles, those that finished, [k] their number when it is smaller. The mass is often near 0 or near 1, and a median between the two describes few runs; covered ≥ 0.9 and covered ≤ 0.1 give the two groups. Covered ≥ 0.9 is a share of successes: a failed run counts as none, over every dataset with a reference, so that the two shares are over different runs when a run failed.
Gap between chains: the largest difference of an edge frequency between two chains (members of population MH) that kept states after the burn-in.
The final choice is the graph of the lowest loss among the distinct graphs the run evaluated, at most B. When k of them tie that loss, the loss cannot choose between them, and the choice is scored as a uniform pick among the k: it is the truth with chance 1/k when the truth is one of them, else 0, and its Hamming distance to the truth is the mean over the k. Ties: the share of the runs with k > 1.
Strictly: the k tied graphs are one graph and it is the truth, the strict share of successes beside the share with a tie as a uniform pick.
A share of successes counts a failed run as no success, over the datasets that have an exact reference; [k failed] counts such runs. Other cells are over the runs that finished, [k] their number when it is smaller.

### E3, pooled + γ=ln(m)/2, known targets, n=8: against the exact landscape, B=4096, 100 datasets

| method | reached the exact minimum | evaluations to reach it, median | final choice = truth, a tie as a uniform pick | final choice = truth, strictly | ties of the final choice | mass of π covered, median [quartiles] | covered ≥ 0.9 | covered ≤ 0.1 | largest difference from π over the edges, median: weights / frequencies / final | mean difference from π over the edges, mean: weights / frequencies / final | Brier against the truth: weights / frequencies / final | graph of the edges above 1/2 + 1e-9 = truth (weights) | largest gap between two chains, median |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| exact π | — | — | — | — | — | 1 | — | — | 0 | 0 | 0.0002 | 0.990 | — |
| MH uniform | 1.000 | 647.5 | 0.990 | 0.990 | 0.000 | 1.000 [1.000, 1.000] | 1.000 | 0.000 | 0.000 / 0.004 / 0.016 | 0.000 / 0.014 / 0.010 | 0.0002 / 0.0036 / 0.0028 | 0.990 | 0.016 |
| MH locally balanced | 0.210 | >4096 | 0.200 | 0.200 | 0.000 | 0.000 [0.000, 0.002] | 0.210 | 0.790 | 1.000 / 0.750 / 0.750 | 0.109 / 0.243 / 0.242 | 0.1077 / 0.1171 / 0.1170 | 0.200 | 1.000 |
| population MH | 1.000 | 1130 | 0.990 | 0.990 | 0.000 | 1.000 [1.000, 1.000] | 1.000 | 0.000 | 0.000 / 0.041 / 0.123 | 0.000 / 0.024 / 0.021 | 0.0002 / 0.0050 / 0.0042 | 0.990 | 0.028 |
| MH T=0.3 | 0.950 | 632.5 | 0.940 | 0.940 | 0.000 | 0.999 [0.998, 0.999] | 0.950 | 0.050 | 0.000 / 0.250 / 0.250 | 0.005 / 0.052 / 0.051 | 0.0055 / 0.0186 / 0.0184 | 0.940 | 1.000 |
| MH T=0.1 | 0.950 | 647.5 | 0.940 | 0.940 | 0.000 | 0.999 [0.998, 0.999] | 0.950 | 0.050 | 0.000 / 0.250 / 0.250 | 0.008 / 0.058 / 0.058 | 0.0075 / 0.0218 / 0.0217 | 0.940 | 1.000 |
| GA crossover | 0.060 | >4096 | 0.060 | 0.060 | 0.000 | 0.000 [0.000, 0.000] | 0.060 | 0.940 | 1.000 / — / 1.000 | 0.187 / — / 0.201 | 0.1845 / — / 0.1834 | 0.060 | — |
| GA crossover, repair | 1.000 | 1273 | 0.990 | 0.990 | 0.000 | 1.000 [1.000, 1.000] | 1.000 | 0.000 | 0.000 / — / 0.049 | 0.000 / — / 0.017 | 0.0002 / — / 0.0011 | 0.990 | — |
| GA diffusion | 0.910 | 1926 | 0.900 | 0.900 | 0.000 | 0.999 [0.995, 1.000] | 0.910 | 0.090 | 0.001 / — / 0.198 | 0.008 / — / 0.022 | 0.0076 / — / 0.0099 | 0.910 | — |
| GA diffusion, repair | 1.000 | 1921 | 0.990 | 0.990 | 0.000 | 0.992 [0.985, 0.997] | 0.960 | 0.000 | 0.002 / — / 0.198 | 0.000 / — / 0.015 | 0.0002 / — / 0.0029 | 0.990 | — |
| greedy, restarts | 0.980 | 628.5 | 0.970 | 0.970 | 0.000 | 0.999 [0.999, 1.000] | 0.980 | 0.020 | 0.000 / — / 0.200 | 0.002 / — / 0.046 | 0.0018 / — / 0.0143 | 0.970 | — |
| GA crossover, copies kept | 0.050 | >4096 | 0.050 | 0.050 | 0.000 | 0.000 [0.000, 0.000] | 0.050 | 0.950 | 1.000 / — / 1.000 | 0.181 / — / 0.181 | 0.1780 / — / 0.1804 | 0.050 | — |
| GA diffusion, no elitism | 0.000 | >4096 | 0.000 | 0.000 | 0.000 | 0.000 [0.000, 0.000] | 0.000 | 1.000 | 1.000 / — / 1.000 | 0.218 / — / 0.364 | 0.2132 / — / 0.3283 | 0.000 | — |
| GA crossover, tuned | 0.990 | 1855.5 | 0.980 | 0.980 | 0.000 | 0.999 [0.997, 1.000] | 0.980 | 0.010 | 0.001 / — / 0.049 | 0.001 / — / 0.018 | 0.0008 / — / 0.0021 | 0.980 | — |
| GA diffusion, tuned | 0.990 | 817 | 0.980 | 0.980 | 0.000 | 1.000 [1.000, 1.000] | 0.990 | 0.010 | 0.000 / — / 0.197 | 0.001 / — / 0.015 | 0.0009 / — / 0.0035 | 0.980 | — |

π(G) ∝ exp(-J(G)) over the DAGs, J the loss of the criterion with its price; its edge probabilities are exact. Weights: the distinct graphs the method evaluated within B, each weighted by exp(-J); its total variation to π is 1 minus the mass covered. Frequencies: the states the chains or members kept after the burn-in, samplers only. Final: the final population (chains, members or local minima).
Differences from π are absolute, edge by edge. A dataset where the exact minimum was not reached counts as B + 1 evaluations. The row of π gives its Brier score and the share of datasets where its graph of the edges above 1/2 + 1e-9 is the truth; π gives the truth itself a mean probability of 0.923.
The graph of the edges above 1/2 keeps an edge whose probability exceeds 1/2 by more than 1e-9: the two orientations of an edge the data cannot orient have probability 1/2 each up to rounding, so an edge within 1e-9 of 1/2 is left out.
Covered ≤ 0.1: the share of the runs whose mass of π covered is at most 0.1, over the same runs as the median and the quartiles, those that finished, [k] their number when it is smaller. The mass is often near 0 or near 1, and a median between the two describes few runs; covered ≥ 0.9 and covered ≤ 0.1 give the two groups. Covered ≥ 0.9 is a share of successes: a failed run counts as none, over every dataset with a reference, so that the two shares are over different runs when a run failed.
Gap between chains: the largest difference of an edge frequency between two chains (members of population MH) that kept states after the burn-in.
The final choice is the graph of the lowest loss among the distinct graphs the run evaluated, at most B. When k of them tie that loss, the loss cannot choose between them, and the choice is scored as a uniform pick among the k: it is the truth with chance 1/k when the truth is one of them, else 0, and its Hamming distance to the truth is the mean over the k. Ties: the share of the runs with k > 1.
Strictly: the k tied graphs are one graph and it is the truth, the strict share of successes beside the share with a tie as a uniform pick.
A share of successes counts a failed run as no success, over the datasets that have an exact reference; [k failed] counts such runs. Other cells are over the runs that finished, [k] their number when it is smaller.

### E3, pooled + γ=ln(m)/2, known targets, n=10: against the exact landscape, B=8192, 100 datasets

| method | reached the exact minimum | evaluations to reach it, median | final choice = truth, a tie as a uniform pick | final choice = truth, strictly | ties of the final choice | mass of π covered, median [quartiles] | covered ≥ 0.9 | covered ≤ 0.1 | largest difference from π over the edges, median: weights / frequencies / final | mean difference from π over the edges, mean: weights / frequencies / final | Brier against the truth: weights / frequencies / final | graph of the edges above 1/2 + 1e-9 = truth (weights) | largest gap between two chains, median |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| exact π | — | — | — | — | — | 1 | — | — | 0 | 0 | 0.0001 | 0.990 | — |
| MH uniform | 1.000 | 1378.5 | 0.990 | 0.990 | 0.000 | 1.000 [1.000, 1.000] | 1.000 | 0.000 | 0.000 / 0.005 / 0.041 | 0.000 / 0.016 / 0.014 | 0.0001 / 0.0042 / 0.0036 | 0.990 | 0.023 |
| MH locally balanced | 0.050 | >8192 | 0.050 | 0.050 | 0.000 | 0.000 [0.000, 0.000] | 0.050 | 0.950 | 1.000 / 1.000 / 1.000 | 0.142 / 0.241 / 0.238 | 0.1395 / 0.1167 / 0.1159 | 0.050 | 1.000 |
| population MH | 1.000 | 2267.5 | 0.990 | 0.990 | 0.000 | 1.000 [1.000, 1.000] | 1.000 | 0.000 | 0.000 / 0.125 / 0.125 | 0.000 / 0.024 / 0.022 | 0.0001 / 0.0043 / 0.0038 | 0.990 | 0.068 |
| MH T=0.3 | 0.980 | 1312.5 | 0.970 | 0.970 | 0.000 | 0.997 [0.995, 0.998] | 0.980 | 0.020 | 0.001 / 0.250 / 0.250 | 0.001 / 0.041 / 0.040 | 0.0008 / 0.0125 / 0.0123 | 0.970 | 1.000 |
| MH T=0.1 | 0.950 | 1323.5 | 0.940 | 0.940 | 0.000 | 0.997 [0.994, 0.998] | 0.950 | 0.050 | 0.001 / 0.250 / 0.250 | 0.004 / 0.053 / 0.052 | 0.0038 / 0.0173 / 0.0170 | 0.940 | 1.000 |
| GA crossover | 0.010 | >8192 | 0.010 | 0.010 | 0.000 | 0.000 [0.000, 0.000] | 0.010 | 0.990 | 1.000 / — / 1.000 | 0.207 / — / 0.215 | 0.2039 / — / 0.2032 | 0.010 | — |
| GA crossover, repair | 0.980 | 2040 | 0.970 | 0.970 | 0.000 | 1.000 [0.999, 1.000] | 0.980 | 0.020 | 0.000 / — / 0.049 | 0.001 / — / 0.011 | 0.0007 / — / 0.0012 | 0.970 | — |
| GA diffusion | 0.620 | 6763 | 0.630 | 0.630 | 0.000 | 0.923 [0.006, 0.966] | 0.570 | 0.370 | 0.019 / — / 0.198 | 0.017 / — / 0.024 | 0.0142 / — / 0.0143 | 0.710 | — |
| GA diffusion, repair | 0.200 | >8192 | 0.200 | 0.200 | 0.000 | 0.004 [0.001, 0.026] | 0.160 | 0.790 | 0.609 / — / 0.399 | 0.013 / — / 0.019 | 0.0080 / — / 0.0075 | 0.420 | — |
| greedy, restarts | 0.940 | 1526 | 0.930 | 0.930 | 0.000 | 0.997 [0.995, 0.998] | 0.940 | 0.060 | 0.001 / — / 0.250 | 0.005 / — / 0.042 | 0.0047 / — / 0.0149 | 0.930 | — |
| GA crossover, copies kept | 0.020 | >8192 | 0.020 | 0.020 | 0.000 | 0.000 [0.000, 0.000] | 0.020 | 0.980 | 1.000 / — / 1.000 | 0.213 / — / 0.213 | 0.2100 / — / 0.2122 | 0.020 | — |
| GA diffusion, no elitism | 0.000 | >8192 | 0.000 | 0.000 | 0.000 | 0.000 [0.000, 0.000] | 0.000 | 1.000 | 1.000 / — / 1.000 | 0.257 / — / 0.345 | 0.2552 / — / 0.3347 | 0.000 | — |
| GA crossover, tuned | 0.980 | 2040 | 0.970 | 0.970 | 0.000 | 1.000 [0.999, 1.000] | 0.980 | 0.020 | 0.000 / — / 0.049 | 0.001 / — / 0.011 | 0.0007 / — / 0.0012 | 0.970 | — |
| GA diffusion, tuned | 1.000 | 1789.5 | 0.990 | 0.990 | 0.000 | 0.999 [0.999, 0.999] | 1.000 | 0.000 | 0.000 / — / 0.196 | 0.000 / — / 0.009 | 0.0001 / — / 0.0019 | 0.990 | — |

π(G) ∝ exp(-J(G)) over the DAGs, J the loss of the criterion with its price; its edge probabilities are exact. Weights: the distinct graphs the method evaluated within B, each weighted by exp(-J); its total variation to π is 1 minus the mass covered. Frequencies: the states the chains or members kept after the burn-in, samplers only. Final: the final population (chains, members or local minima).
Differences from π are absolute, edge by edge. A dataset where the exact minimum was not reached counts as B + 1 evaluations. The row of π gives its Brier score and the share of datasets where its graph of the edges above 1/2 + 1e-9 is the truth; π gives the truth itself a mean probability of 0.886.
The graph of the edges above 1/2 keeps an edge whose probability exceeds 1/2 by more than 1e-9: the two orientations of an edge the data cannot orient have probability 1/2 each up to rounding, so an edge within 1e-9 of 1/2 is left out.
Covered ≤ 0.1: the share of the runs whose mass of π covered is at most 0.1, over the same runs as the median and the quartiles, those that finished, [k] their number when it is smaller. The mass is often near 0 or near 1, and a median between the two describes few runs; covered ≥ 0.9 and covered ≤ 0.1 give the two groups. Covered ≥ 0.9 is a share of successes: a failed run counts as none, over every dataset with a reference, so that the two shares are over different runs when a run failed.
Gap between chains: the largest difference of an edge frequency between two chains (members of population MH) that kept states after the burn-in.
The final choice is the graph of the lowest loss among the distinct graphs the run evaluated, at most B. When k of them tie that loss, the loss cannot choose between them, and the choice is scored as a uniform pick among the k: it is the truth with chance 1/k when the truth is one of them, else 0, and its Hamming distance to the truth is the mean over the k. Ties: the share of the runs with k > 1.
Strictly: the k tied graphs are one graph and it is the truth, the strict share of successes beside the share with a tie as a uniform pick.
A share of successes counts a failed run as no success, over the datasets that have an exact reference; [k failed] counts such runs. Other cells are over the runs that finished, [k] their number when it is smaller.

### E3, pooled + γ=ln(m)/2, known targets: MH against the optimisers, reaching the exact minimum (McNemar) and the mass of π covered (Wilcoxon)

| size | pair | reached: first / second | only first : only second | McNemar p | mass covered, median: first / second | covers more: first : second | Wilcoxon p |
|---|---|---|---|---|---|---|---|
| n=5 | MH uniform against GA crossover, tuned | 1.00 / 1.00 | 0:0 | 1 | 1.000 / 1.000 | 4:51 (ranks 17:1523) | <1e-4 (normal) |
| n=5 | MH uniform against GA diffusion, tuned | 1.00 / 1.00 | 0:0 | 1 | 1.000 / 1.000 | 4:48 (ranks 57:1321) | <1e-4 (normal) |
| n=5 | MH uniform against greedy, restarts | 1.00 / 1.00 | 0:0 | 1 | 1.000 / 1.000 | 22:32 (ranks 862.5:622.5) | 0.3 (normal) |
| n=5 | population MH against GA crossover, tuned | 1.00 / 1.00 | 0:0 | 1 | 1.000 / 1.000 | 2:48 (ranks 7:1268) | <1e-4 (normal) |
| n=5 | population MH against GA diffusion, tuned | 1.00 / 1.00 | 0:0 | 1 | 1.000 / 1.000 | 4:47 (ranks 66.5:1259.5) | <1e-4 (normal) |
| n=5 | population MH against greedy, restarts | 1.00 / 1.00 | 0:0 | 1 | 1.000 / 1.000 | 22:30 (ranks 830:548) | 0.2 (normal) |
| n=8 | MH uniform against GA crossover, tuned | 1.00 / 0.99 | 1:0 | 1 | 1.000 / 0.999 | 100:0 (ranks 5050:0) | <1e-4 (normal) |
| n=8 | MH uniform against GA diffusion, tuned | 1.00 / 0.99 | 1:0 | 1 | 1.000 / 1.000 | 99:1 (ranks 5049:1) | <1e-4 (normal) |
| n=8 | MH uniform against greedy, restarts | 1.00 / 0.98 | 2:0 | 0.5 | 1.000 / 0.999 | 100:0 (ranks 5050:0) | <1e-4 (normal) |
| n=8 | population MH against GA crossover, tuned | 1.00 / 0.99 | 1:0 | 1 | 1.000 / 0.999 | 99:1 (ranks 5049:1) | <1e-4 (normal) |
| n=8 | population MH against GA diffusion, tuned | 1.00 / 0.99 | 1:0 | 1 | 1.000 / 1.000 | 96:4 (ranks 4972:78) | <1e-4 (normal) |
| n=8 | population MH against greedy, restarts | 1.00 / 0.98 | 2:0 | 0.5 | 1.000 / 0.999 | 100:0 (ranks 5050:0) | <1e-4 (normal) |
| n=10 | MH uniform against GA crossover, tuned | 1.00 / 0.98 | 2:0 | 0.5 | 1.000 / 1.000 | 98:2 (ranks 4916:134) | <1e-4 (normal) |
| n=10 | MH uniform against GA diffusion, tuned | 1.00 / 1.00 | 0:0 | 1 | 1.000 / 0.999 | 98:2 (ranks 4964:86) | <1e-4 (normal) |
| n=10 | MH uniform against greedy, restarts | 1.00 / 0.94 | 6:0 | 0.031 | 1.000 / 0.997 | 99:1 (ranks 5049:1) | <1e-4 (normal) |
| n=10 | population MH against GA crossover, tuned | 1.00 / 0.98 | 2:0 | 0.5 | 1.000 / 1.000 | 87:13 (ranks 4582:468) | <1e-4 (normal) |
| n=10 | population MH against GA diffusion, tuned | 1.00 / 1.00 | 0:0 | 1 | 1.000 / 0.999 | 97:3 (ranks 4995:55) | <1e-4 (normal) |
| n=10 | population MH against greedy, restarts | 1.00 / 0.94 | 6:0 | 0.031 | 1.000 / 0.997 | 100:0 (ranks 5050:0) | <1e-4 (normal) |

Paired by dataset, on the datasets with an exact reference. McNemar: a failed run is a miss, [a / b failed] counts them; Wilcoxon: the datasets where both ran, [k] their number when it is smaller, n/a (no pairs) where there is none, on the logarithm of the mass, which a mass that rounds to 0 keeps. Covers more: the pairs in which the first covers more : the second does, by the logarithms the test reads, equal pairs left out as by the test. p-values are two-sided, not corrected for the number of comparisons; McNemar's is exact.
Wilcoxon signed-rank: equal pairs are dropped first; p from the exact distribution of the statistic (exact) when no two absolute differences are equal and at most 50 pairs differ, otherwise from its normal approximation with the correction for ties (normal).
Ranks x:y beside the counts a:b of the pairs in which each side is ahead: the sums of the ranks of the absolute differences over those pairs, in the same order, equal pairs left out and equal differences given their mean rank. The signed-rank test reads the ranks, not the counts: a side can be ahead in more pairs and behind by the sums of ranks, and the test then leans to the side of the larger sum.

### E3, pooled + γ=ln(m)/2, known targets: calibration against the truth, the estimate by weights against that by frequencies, and the diversity of the final population, paired by dataset (Wilcoxon)

| size | measure | pair | first / second | lower (diversity: higher): first : second | Wilcoxon p |
|---|---|---|---|---|---|
| n=5 | Brier against the truth, mean | MH uniform (frequencies) against GA crossover, tuned (final population) | 0.0025 / 0.0371 | 99:1 (ranks 5049:1) | <1e-4 (normal) |
| n=5 | Brier against the truth, mean | MH uniform (frequencies) against GA diffusion, tuned (final population) | 0.0025 / 0.0149 | 94:6 (ranks 4916:134) | <1e-4 (normal) |
| n=5 | Brier against the truth, mean | MH uniform (frequencies) against greedy, restarts (final population) | 0.0025 / 0.0117 | 47:52 (ranks 3467:1483) | 0.00054 (normal) |
| n=5 | Brier against the truth, mean | MH uniform (weights) against GA crossover, tuned (final population) | 0.0004 / 0.0371 | 99:1 (ranks 5049:1) | <1e-4 (normal) |
| n=5 | Brier against the truth, mean | MH uniform (weights) against GA diffusion, tuned (final population) | 0.0004 / 0.0149 | 99:1 (ranks 5049:1) | <1e-4 (normal) |
| n=5 | Brier against the truth, mean | MH uniform (weights) against greedy, restarts (final population) | 0.0004 / 0.0117 | 50:50 (ranks 3775:1275) | <1e-4 (normal) |
| n=5 | Brier against the truth, mean | MH uniform (frequencies) against MH T=0.3 (frequencies) | 0.0025 / 0.0115 | 28:70 (ranks 2366:2485) | 0.83 (normal) |
| n=5 | Brier against the truth, mean | MH uniform (frequencies) against MH T=0.1 (frequencies) | 0.0025 / 0.0138 | 29:69 (ranks 2436:2415) | 0.97 (normal) |
| n=5 | largest difference from π over the edges, median | MH uniform: weights against frequencies | 0.000 / 0.002 | 100:0 (ranks 5050:0) | <1e-4 (normal) |
| n=5 | largest difference from π over the edges, median | MH locally balanced: weights against frequencies | 0.000 / 0.750 | 79:8 (ranks 3697:131) | <1e-4 (normal) |
| n=5 | largest difference from π over the edges, median | population MH: weights against frequencies | 0.000 / 0.004 | 100:0 (ranks 5050:0) | <1e-4 (normal) |
| n=5 | largest difference from π over the edges, median | MH T=0.3: weights against frequencies | 0.000 / 0.007 | 100:0 (ranks 5050:0) | <1e-4 (normal) |
| n=5 | largest difference from π over the edges, median | MH T=0.1: weights against frequencies | 0.000 / 0.010 | 100:0 (ranks 5050:0) | <1e-4 (normal) |
| n=5 | edges in which two members of the final population differ, median | MH uniform against GA crossover, tuned | 0.00 / 2.74 | 2:98 (ranks 27:5023) | <1e-4 (normal) |
| n=5 | edges in which two members of the final population differ, median | MH uniform against GA diffusion, tuned | 0.00 / 1.60 [8] | 0:8 (ranks 0:36) | 0.0047 (normal) |
| n=5 | edges in which two members of the final population differ, median | population MH against GA crossover, tuned | 0.00 / 2.74 | 7:93 (ranks 150:4900) | <1e-4 (normal) |
| n=5 | edges in which two members of the final population differ, median | population MH against GA diffusion, tuned | 0.00 / 1.60 [8] | 0:8 (ranks 0:36) | 0.0067 (normal) |
| n=8 | Brier against the truth, mean | MH uniform (frequencies) against GA crossover, tuned (final population) | 0.0036 / 0.0021 | 72:28 (ranks 2718:2332) | 0.51 (normal) |
| n=8 | Brier against the truth, mean | MH uniform (frequencies) against GA diffusion, tuned (final population) | 0.0036 / 0.0035 | 75:25 (ranks 3222:1828) | 0.017 (normal) |
| n=8 | Brier against the truth, mean | MH uniform (frequencies) against greedy, restarts (final population) | 0.0036 / 0.0143 | 53:47 (ranks 3788:1262) | <1e-4 (normal) |
| n=8 | Brier against the truth, mean | MH uniform (weights) against GA crossover, tuned (final population) | 0.0002 / 0.0021 | 99:1 (ranks 4959:91) | <1e-4 (normal) |
| n=8 | Brier against the truth, mean | MH uniform (weights) against GA diffusion, tuned (final population) | 0.0002 / 0.0035 | 99:1 (ranks 4951:99) | <1e-4 (normal) |
| n=8 | Brier against the truth, mean | MH uniform (weights) against greedy, restarts (final population) | 0.0002 / 0.0143 | 58:42 (ranks 4147:903) | <1e-4 (normal) |
| n=8 | Brier against the truth, mean | MH uniform (frequencies) against MH T=0.3 (frequencies) | 0.0036 / 0.0186 | 56:44 (ranks 4034:1016) | <1e-4 (normal) |
| n=8 | Brier against the truth, mean | MH uniform (frequencies) against MH T=0.1 (frequencies) | 0.0036 / 0.0218 | 61:39 (ranks 4241:809) | <1e-4 (normal) |
| n=8 | largest difference from π over the edges, median | MH uniform: weights against frequencies | 0.000 / 0.004 | 100:0 (ranks 5050:0) | <1e-4 (normal) |
| n=8 | largest difference from π over the edges, median | MH locally balanced: weights against frequencies | 1.000 / 0.750 | 24:41 (ranks 1174:971) | 0.51 (normal) |
| n=8 | largest difference from π over the edges, median | population MH: weights against frequencies | 0.000 / 0.041 | 100:0 (ranks 5050:0) | <1e-4 (normal) |
| n=8 | largest difference from π over the edges, median | MH T=0.3: weights against frequencies | 0.000 / 0.250 | 95:5 (ranks 4743:307) | <1e-4 (normal) |
| n=8 | largest difference from π over the edges, median | MH T=0.1: weights against frequencies | 0.000 / 0.250 | 95:4 (ranks 4660:290) | <1e-4 (normal) |
| n=8 | edges in which two members of the final population differ, median | MH uniform against GA crossover, tuned | 0.00 / 1.90 | 17:83 (ranks 1054:3996) | <1e-4 (normal) |
| n=8 | edges in which two members of the final population differ, median | MH uniform against GA diffusion, tuned | 0.00 / 1.60 | 17:83 (ranks 1132:3918) | <1e-4 (normal) |
| n=8 | edges in which two members of the final population differ, median | population MH against GA crossover, tuned | 0.25 / 1.90 | 35:65 (ranks 2103:2947) | 0.14 (normal) |
| n=8 | edges in which two members of the final population differ, median | population MH against GA diffusion, tuned | 0.25 / 1.60 | 38:62 (ranks 2580:2470) | 0.85 (normal) |
| n=10 | Brier against the truth, mean | MH uniform (frequencies) against GA crossover, tuned (final population) | 0.0042 / 0.0012 | 67:33 (ranks 2618:2432) | 0.75 (normal) |
| n=10 | Brier against the truth, mean | MH uniform (frequencies) against GA diffusion, tuned (final population) | 0.0042 / 0.0019 | 73:27 (ranks 3118:1932) | 0.041 (normal) |
| n=10 | Brier against the truth, mean | MH uniform (frequencies) against greedy, restarts (final population) | 0.0042 / 0.0149 | 56:44 (ranks 3788:1262) | <1e-4 (normal) |
| n=10 | Brier against the truth, mean | MH uniform (weights) against GA crossover, tuned (final population) | 0.0001 / 0.0012 | 99:1 (ranks 5049:1) | <1e-4 (normal) |
| n=10 | Brier against the truth, mean | MH uniform (weights) against GA diffusion, tuned (final population) | 0.0001 / 0.0019 | 100:0 (ranks 5050:0) | <1e-4 (normal) |
| n=10 | Brier against the truth, mean | MH uniform (weights) against greedy, restarts (final population) | 0.0001 / 0.0149 | 61:39 (ranks 4270:780) | <1e-4 (normal) |
| n=10 | Brier against the truth, mean | MH uniform (frequencies) against MH T=0.3 (frequencies) | 0.0042 / 0.0125 | 55:45 (ranks 3838:1212) | <1e-4 (normal) |
| n=10 | Brier against the truth, mean | MH uniform (frequencies) against MH T=0.1 (frequencies) | 0.0042 / 0.0173 | 65:35 (ranks 4327:723) | <1e-4 (normal) |
| n=10 | largest difference from π over the edges, median | MH uniform: weights against frequencies | 0.000 / 0.005 | 100:0 (ranks 5050:0) | <1e-4 (normal) |
| n=10 | largest difference from π over the edges, median | MH locally balanced: weights against frequencies | 1.000 / 1.000 | 9:47 (ranks 384:1212) | 0.00072 (normal) |
| n=10 | largest difference from π over the edges, median | population MH: weights against frequencies | 0.000 / 0.125 | 100:0 (ranks 5050:0) | <1e-4 (normal) |
| n=10 | largest difference from π over the edges, median | MH T=0.3: weights against frequencies | 0.001 / 0.250 | 98:1 (ranks 4874:76) | <1e-4 (normal) |
| n=10 | largest difference from π over the edges, median | MH T=0.1: weights against frequencies | 0.001 / 0.250 | 95:3 (ranks 4635:216) | <1e-4 (normal) |
| n=10 | edges in which two members of the final population differ, median | MH uniform against GA crossover, tuned | 0.00 / 1.90 | 21:79 (ranks 1585:3465) | 0.001 (normal) |
| n=10 | edges in which two members of the final population differ, median | MH uniform against GA diffusion, tuned | 0.00 / 1.60 | 21:79 (ranks 1679:3371) | 0.003 (normal) |
| n=10 | edges in which two members of the final population differ, median | population MH against GA crossover, tuned | 1.77 / 1.90 | 49:51 (ranks 3254:1796) | 0.012 (normal) |
| n=10 | edges in which two members of the final population differ, median | population MH against GA diffusion, tuned | 1.77 / 1.60 | 51:49 (ranks 3547:1503) | 0.00043 (normal) |

Paired by dataset, on the datasets with an exact reference on which both runs finished and both values exist, [k] their number when it is smaller, n/a (no pairs) where there is none; a cell gives the mean or the median of each side over those pairs. Lower (diversity: higher): the pairs in which the first is lower : the second is, for the diversity in which the first is higher : the second is, equal pairs left out as by the test. p-values are two-sided, not corrected for the number of comparisons.
Brier against the truth, per dataset: the mean over the ordered pairs of nodes of (estimated probability of the edge - 1 where the true graph has it, else 0)². Frequencies: the states the chains or members kept after the burn-in; weights: the distinct graphs the method evaluated within B, each weighted by exp(-J); final population: its chains, members or local minima at the end of the run. The largest difference from π, per dataset: the largest absolute difference over the edges between the estimate and the edge probabilities of π, by the weights and by the frequencies of one run, for every sampler of the part (MH and population MH, whose states are samples of π).
Diversity, per dataset: the mean over the pairs of members of the final population, the one the run ended with, of the number of edges in which they differ, a reversed edge counted twice. A run stops in the round in which it reaches B, so for a run that reached B it is the population read at B. A run that the cap on proposals stopped before B has none there, and the table of the diversity after k evaluations leaves it out at B. Here, for MH and population MH, whose every chain or member had its turn in such a run, its diversity is rebuilt from the edge frequencies of its final population (those of the estimate 'final') and the number of chains or members. A genetic algorithm keeps up to P distinct members, and how many it kept is not stored, so its run that the cap stopped before B enters neither the median nor the pairs, [k].
Wilcoxon signed-rank: equal pairs are dropped first; p from the exact distribution of the statistic (exact) when no two absolute differences are equal and at most 50 pairs differ, otherwise from its normal approximation with the correction for ties (normal).
Ranks x:y beside the counts a:b of the pairs in which each side is ahead: the sums of the ranks of the absolute differences over those pairs, in the same order, equal pairs left out and equal differences given their mean rank. The signed-rank test reads the ranks, not the counts: a side can be ahead in more pairs and behind by the sums of ranks, and the test then leans to the side of the larger sum.

### E3, regime + γ=ln(m)/2, hidden targets, n=5: against the exact landscape, B=1024, 100 datasets

| method | reached the exact minimum | evaluations to reach it, median | final choice = truth, a tie as a uniform pick | final choice = truth, strictly | ties of the final choice | mass of π covered, median [quartiles] | covered ≥ 0.9 | covered ≤ 0.1 | largest difference from π over the edges, median: weights / frequencies / final | mean difference from π over the edges, mean: weights / frequencies / final | Brier against the truth: weights / frequencies / final | graph of the edges above 1/2 + 1e-9 = truth (weights) | largest gap between two chains, median |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| exact π | — | — | — | — | — | 1 | — | — | 0 | 0 | 0.0005 | 0.990 | — |
| MH uniform | 1.000 | 127.5 | 0.990 | 0.990 | 0.000 | 1.000 [1.000, 1.000] | 1.000 | 0.000 | 0.000 / 0.002 / 0.005 | 0.000 / 0.032 / 0.024 | 0.0005 / 0.0092 / 0.0072 | 0.990 | 0.012 |
| MH locally balanced | 0.630 | 361.5 | 0.620 | 0.620 | 0.000 | 1.000 [0.000, 1.000] | 0.620 | 0.370 | 0.000 / 0.750 / 0.750 | 0.055 / 0.283 / 0.282 | 0.0543 / 0.1491 / 0.1492 | 0.620 | 1.000 |
| population MH | 1.000 | 219 | 0.990 | 0.990 | 0.000 | 1.000 [1.000, 1.000] | 1.000 | 0.000 | 0.000 / 0.017 / 0.085 | 0.000 / 0.042 / 0.036 | 0.0005 / 0.0117 / 0.0091 | 0.990 | 0.024 |
| MH T=0.3 | 0.960 | 128 | 0.950 | 0.950 | 0.000 | 1.000 [1.000, 1.000] | 0.960 | 0.040 | 0.000 / 0.250 / 0.250 | 0.007 / 0.082 / 0.080 | 0.0071 / 0.0359 / 0.0352 | 0.950 | 1.000 |
| MH T=0.1 | 0.940 | 125 | 0.930 | 0.930 | 0.000 | 1.000 [1.000, 1.000] | 0.940 | 0.060 | 0.000 / 0.250 / 0.250 | 0.011 / 0.093 / 0.092 | 0.0113 / 0.0410 / 0.0406 | 0.930 | 1.000 |
| GA crossover | 0.420 | >1024 | 0.410 | 0.410 | 0.000 | 0.000 [0.000, 1.000] | 0.420 | 0.580 | 1.000 / — / 1.000 | 0.124 / — / 0.223 | 0.1225 / — / 0.1495 | 0.410 | — |
| GA crossover, repair | 0.980 | 463.5 | 0.970 | 0.970 | 0.000 | 1.000 [1.000, 1.000] | 0.980 | 0.020 | 0.000 / — / 0.449 | 0.001 / — / 0.120 | 0.0019 / — / 0.0430 | 0.970 | — |
| GA diffusion | 0.990 | 237.5 | 0.980 | 0.980 | 0.000 | 1.000 [1.000, 1.000] | 0.990 | 0.010 | 0.000 / — / 0.200 | 0.004 / — / 0.056 | 0.0040 / — / 0.0196 | 0.980 | — |
| GA diffusion, repair | 1.000 | 231.5 | 0.990 | 0.990 | 0.000 | 1.000 [1.000, 1.000] | 1.000 | 0.000 | 0.000 / — / 0.200 | 0.000 / — / 0.052 | 0.0005 / — / 0.0161 | 0.990 | — |
| greedy, restarts | 0.990 | 151.5 | 0.980 | 0.980 | 0.000 | 1.000 [1.000, 1.000] | 0.990 | 0.010 | 0.000 / — / 0.250 | 0.002 / — / 0.095 | 0.0018 / — / 0.0325 | 0.980 | — |
| GA crossover, copies kept | 0.180 | >1024 | 0.170 | 0.170 | 0.000 | 0.000 [0.000, 0.000] | 0.180 | 0.820 | 1.000 / — / 1.000 | 0.191 / — / 0.192 | 0.1899 / — / 0.1920 | 0.170 | — |
| GA diffusion, no elitism | 0.960 | 366.5 | 0.950 | 0.950 | 0.000 | 1.000 [1.000, 1.000] | 0.960 | 0.040 | 0.000 / — / 1.000 | 0.004 / — / 0.185 | 0.0045 / — / 0.1503 | 0.950 | — |
| GA crossover, tuned | 0.980 | 463.5 | 0.970 | 0.970 | 0.000 | 1.000 [1.000, 1.000] | 0.980 | 0.020 | 0.000 / — / 0.449 | 0.001 / — / 0.120 | 0.0019 / — / 0.0430 | 0.970 | — |
| GA diffusion, tuned | 0.990 | 169.5 | 0.980 | 0.980 | 0.000 | 1.000 [1.000, 1.000] | 0.990 | 0.010 | 0.000 / — / 0.200 | 0.007 / — / 0.059 | 0.0070 / — / 0.0223 | 0.980 | — |

π(G) ∝ exp(-J(G)) over the DAGs, J the loss of the criterion with its price; its edge probabilities are exact. Weights: the distinct graphs the method evaluated within B, each weighted by exp(-J); its total variation to π is 1 minus the mass covered. Frequencies: the states the chains or members kept after the burn-in, samplers only. Final: the final population (chains, members or local minima).
Differences from π are absolute, edge by edge. A dataset where the exact minimum was not reached counts as B + 1 evaluations. The row of π gives its Brier score and the share of datasets where its graph of the edges above 1/2 + 1e-9 is the truth; π gives the truth itself a mean probability of 0.975.
The graph of the edges above 1/2 keeps an edge whose probability exceeds 1/2 by more than 1e-9: the two orientations of an edge the data cannot orient have probability 1/2 each up to rounding, so an edge within 1e-9 of 1/2 is left out.
Covered ≤ 0.1: the share of the runs whose mass of π covered is at most 0.1, over the same runs as the median and the quartiles, those that finished, [k] their number when it is smaller. The mass is often near 0 or near 1, and a median between the two describes few runs; covered ≥ 0.9 and covered ≤ 0.1 give the two groups. Covered ≥ 0.9 is a share of successes: a failed run counts as none, over every dataset with a reference, so that the two shares are over different runs when a run failed.
Gap between chains: the largest difference of an edge frequency between two chains (members of population MH) that kept states after the burn-in.
The final choice is the graph of the lowest loss among the distinct graphs the run evaluated, at most B. When k of them tie that loss, the loss cannot choose between them, and the choice is scored as a uniform pick among the k: it is the truth with chance 1/k when the truth is one of them, else 0, and its Hamming distance to the truth is the mean over the k. Ties: the share of the runs with k > 1.
Strictly: the k tied graphs are one graph and it is the truth, the strict share of successes beside the share with a tie as a uniform pick.
A share of successes counts a failed run as no success, over the datasets that have an exact reference; [k failed] counts such runs. Other cells are over the runs that finished, [k] their number when it is smaller.

### E3, regime + γ=ln(m)/2, hidden targets, n=8: against the exact landscape, B=4096, 100 datasets

| method | reached the exact minimum | evaluations to reach it, median | final choice = truth, a tie as a uniform pick | final choice = truth, strictly | ties of the final choice | mass of π covered, median [quartiles] | covered ≥ 0.9 | covered ≤ 0.1 | largest difference from π over the edges, median: weights / frequencies / final | mean difference from π over the edges, mean: weights / frequencies / final | Brier against the truth: weights / frequencies / final | graph of the edges above 1/2 + 1e-9 = truth (weights) | largest gap between two chains, median |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| exact π | — | — | — | — | — | 1 | — | — | 0 | 0 | 0.0006 | 0.970 | — |
| MH uniform | 0.990 | 696 | 0.960 | 0.960 | 0.000 | 1.000 [1.000, 1.000] | 0.990 | 0.010 | 0.000 / 0.068 / 0.039 | 0.001 / 0.027 / 0.020 | 0.0011 / 0.0086 / 0.0064 | 0.960 | 0.156 |
| MH locally balanced | 0.230 | >4096 | 0.210 | 0.210 | 0.000 | 0.000 [0.000, 0.002] | 0.220 | 0.770 | 1.000 / 0.751 / 0.750 | 0.127 / 0.247 / 0.245 | 0.1243 / 0.1225 / 0.1217 | 0.220 | 1.000 |
| population MH | 1.000 | 1213.5 | 0.970 | 0.970 | 0.000 | 1.000 [1.000, 1.000] | 1.000 | 0.000 | 0.000 / 0.144 / 0.125 | 0.000 / 0.044 / 0.040 | 0.0006 / 0.0119 / 0.0106 | 0.970 | 0.058 |
| MH T=0.3 | 0.920 | 745 | 0.900 | 0.900 | 0.000 | 0.999 [0.998, 0.999] | 0.920 | 0.080 | 0.000 / 0.250 / 0.250 | 0.010 / 0.068 / 0.067 | 0.0101 / 0.0270 / 0.0267 | 0.900 | 1.000 |
| MH T=0.1 | 0.890 | 732.5 | 0.860 | 0.860 | 0.000 | 0.999 [0.997, 0.999] | 0.890 | 0.110 | 0.000 / 0.500 / 0.500 | 0.011 / 0.082 / 0.081 | 0.0115 / 0.0339 / 0.0339 | 0.860 | 1.000 |
| GA crossover | 0.000 | >4096 | 0.000 | 0.000 | 0.000 | 0.000 [0.000, 0.000] | 0.000 | 1.000 | 1.000 / — / 1.000 | 0.248 / — / 0.262 | 0.2450 / — / 0.2430 | 0.000 | — |
| GA crossover, repair | 0.910 | 1631.5 | 0.880 | 0.880 | 0.000 | 1.000 [1.000, 1.000] | 0.910 | 0.090 | 0.000 / — / 0.049 | 0.017 / — / 0.034 | 0.0175 / — / 0.0186 | 0.880 | — |
| GA diffusion | 0.670 | 3043.5 | 0.640 | 0.640 | 0.000 | 0.996 [0.000, 1.000] | 0.650 | 0.330 | 0.001 / — / 0.198 | 0.053 / — / 0.066 | 0.0512 / — / 0.0533 | 0.670 | — |
| GA diffusion, repair | 0.920 | 2208.5 | 0.890 | 0.890 | 0.000 | 0.994 [0.987, 0.997] | 0.920 | 0.080 | 0.002 / — / 0.198 | 0.008 / — / 0.021 | 0.0075 / — / 0.0099 | 0.910 | — |
| greedy, restarts | 0.960 | 717 | 0.930 | 0.930 | 0.000 | 0.999 [0.999, 1.000] | 0.960 | 0.040 | 0.000 / — / 0.250 | 0.005 / — / 0.067 | 0.0048 / — / 0.0249 | 0.930 | — |
| GA crossover, copies kept | 0.010 | >4096 | 0.010 | 0.010 | 0.000 | 0.000 [0.000, 0.000] | 0.010 | 0.990 | 1.000 / — / 1.000 | 0.262 / — / 0.262 | 0.2577 / — / 0.2609 | 0.010 | — |
| GA diffusion, no elitism | 0.000 | >4096 | 0.000 | 0.000 | 0.000 | 0.000 [0.000, 0.000] | 0.000 | 1.000 | 1.000 / — / 1.000 | 0.284 / — / 0.382 | 0.2798 / — / 0.3315 | 0.000 | — |
| GA crossover, tuned | 0.910 | 1631.5 | 0.880 | 0.880 | 0.000 | 1.000 [1.000, 1.000] | 0.910 | 0.090 | 0.000 / — / 0.049 | 0.017 / — / 0.034 | 0.0175 / — / 0.0186 | 0.880 | — |
| GA diffusion, tuned | 0.960 | 1486.5 | 0.930 | 0.930 | 0.000 | 1.000 [1.000, 1.000] | 0.960 | 0.040 | 0.000 / — / 0.198 | 0.008 / — / 0.023 | 0.0088 / — / 0.0115 | 0.930 | — |

π(G) ∝ exp(-J(G)) over the DAGs, J the loss of the criterion with its price; its edge probabilities are exact. Weights: the distinct graphs the method evaluated within B, each weighted by exp(-J); its total variation to π is 1 minus the mass covered. Frequencies: the states the chains or members kept after the burn-in, samplers only. Final: the final population (chains, members or local minima).
Differences from π are absolute, edge by edge. A dataset where the exact minimum was not reached counts as B + 1 evaluations. The row of π gives its Brier score and the share of datasets where its graph of the edges above 1/2 + 1e-9 is the truth; π gives the truth itself a mean probability of 0.912.
The graph of the edges above 1/2 keeps an edge whose probability exceeds 1/2 by more than 1e-9: the two orientations of an edge the data cannot orient have probability 1/2 each up to rounding, so an edge within 1e-9 of 1/2 is left out.
Covered ≤ 0.1: the share of the runs whose mass of π covered is at most 0.1, over the same runs as the median and the quartiles, those that finished, [k] their number when it is smaller. The mass is often near 0 or near 1, and a median between the two describes few runs; covered ≥ 0.9 and covered ≤ 0.1 give the two groups. Covered ≥ 0.9 is a share of successes: a failed run counts as none, over every dataset with a reference, so that the two shares are over different runs when a run failed.
Gap between chains: the largest difference of an edge frequency between two chains (members of population MH) that kept states after the burn-in.
The final choice is the graph of the lowest loss among the distinct graphs the run evaluated, at most B. When k of them tie that loss, the loss cannot choose between them, and the choice is scored as a uniform pick among the k: it is the truth with chance 1/k when the truth is one of them, else 0, and its Hamming distance to the truth is the mean over the k. Ties: the share of the runs with k > 1.
Strictly: the k tied graphs are one graph and it is the truth, the strict share of successes beside the share with a tie as a uniform pick.
A share of successes counts a failed run as no success, over the datasets that have an exact reference; [k failed] counts such runs. Other cells are over the runs that finished, [k] their number when it is smaller.

### E3, regime + γ=ln(m)/2, hidden targets, n=10: against the exact landscape, B=8192, 100 datasets

| method | reached the exact minimum | evaluations to reach it, median | final choice = truth, a tie as a uniform pick | final choice = truth, strictly | ties of the final choice | mass of π covered, median [quartiles] | covered ≥ 0.9 | covered ≤ 0.1 | largest difference from π over the edges, median: weights / frequencies / final | mean difference from π over the edges, mean: weights / frequencies / final | Brier against the truth: weights / frequencies / final | graph of the edges above 1/2 + 1e-9 = truth (weights) | largest gap between two chains, median |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| exact π | — | — | — | — | — | 1 | — | — | 0 | 0 | 0.0002 | 0.990 | — |
| MH uniform | 0.990 | 1432 | 0.960 | 0.960 | 0.000 | 1.000 [1.000, 1.000] | 0.990 | 0.010 | 0.000 / 0.092 / 0.249 | 0.001 / 0.030 / 0.029 | 0.0011 / 0.0104 / 0.0098 | 0.980 | 0.367 |
| MH locally balanced | 0.060 | >8192 | 0.050 | 0.050 | 0.000 | 0.000 [0.000, 0.000] | 0.060 | 0.940 | 1.000 / 1.000 / 1.000 | 0.166 / 0.253 / 0.249 | 0.1622 / 0.1271 / 0.1253 | 0.050 | 1.000 |
| population MH | 1.000 | 2462.5 | 0.970 | 0.970 | 0.000 | 1.000 [0.999, 1.000] | 1.000 | 0.000 | 0.000 / 0.250 / 0.250 | 0.000 / 0.054 / 0.051 | 0.0002 / 0.0139 / 0.0128 | 0.990 | 0.126 |
| MH T=0.3 | 0.870 | 1439 | 0.840 | 0.840 | 0.000 | 0.996 [0.992, 0.998] | 0.870 | 0.130 | 0.001 / 0.345 / 0.250 | 0.011 / 0.076 / 0.075 | 0.0112 / 0.0297 / 0.0292 | 0.860 | 1.000 |
| MH T=0.1 | 0.840 | 1398.5 | 0.810 | 0.810 | 0.000 | 0.996 [0.991, 0.998] | 0.840 | 0.160 | 0.001 / 0.500 / 0.500 | 0.015 / 0.088 / 0.088 | 0.0147 / 0.0356 / 0.0355 | 0.830 | 1.000 |
| GA crossover | 0.000 | >8192 | 0.000 | 0.000 | 0.000 | 0.000 [0.000, 0.000] | 0.000 | 1.000 | 1.000 / — / 1.000 | 0.249 / — / 0.257 | 0.2459 / — / 0.2447 | 0.000 | — |
| GA crossover, repair | 0.920 | 2957 | 0.900 | 0.900 | 0.000 | 1.000 [0.999, 1.000] | 0.920 | 0.080 | 0.000 / — / 0.049 | 0.013 / — / 0.023 | 0.0124 / — / 0.0129 | 0.920 | — |
| GA diffusion | 0.390 | >8192 | 0.400 | 0.400 | 0.000 | 0.003 [0.000, 0.954] | 0.370 | 0.590 | 0.762 / — / 0.541 | 0.056 / — / 0.063 | 0.0531 / — / 0.0533 | 0.460 | — |
| GA diffusion, repair | 0.270 | >8192 | 0.250 | 0.250 | 0.000 | 0.006 [0.000, 0.832] | 0.220 | 0.710 | 0.602 / — / 0.486 | 0.033 / — / 0.039 | 0.0284 / — / 0.0271 | 0.420 | — |
| greedy, restarts | 0.940 | 1860 | 0.910 | 0.910 | 0.000 | 0.997 [0.993, 0.998] | 0.940 | 0.060 | 0.001 / — / 0.333 | 0.004 / — / 0.069 | 0.0039 / — / 0.0271 | 0.930 | — |
| GA crossover, copies kept | 0.000 | >8192 | 0.000 | 0.000 | 0.000 | 0.000 [0.000, 0.000] | 0.000 | 1.000 | 1.000 / — / 1.000 | 0.248 / — / 0.248 | 0.2443 / — / 0.2471 | 0.000 | — |
| GA diffusion, no elitism | 0.000 | >8192 | 0.000 | 0.000 | 0.000 | 0.000 [0.000, 0.000] | 0.000 | 1.000 | 1.000 / — / 1.000 | 0.313 / — / 0.368 | 0.3113 / — / 0.3556 | 0.000 | — |
| GA crossover, tuned | 0.920 | 2957 | 0.900 | 0.900 | 0.000 | 1.000 [0.999, 1.000] | 0.920 | 0.080 | 0.000 / — / 0.049 | 0.013 / — / 0.023 | 0.0124 / — / 0.0129 | 0.920 | — |
| GA diffusion, tuned | 0.900 | 5114.5 | 0.870 | 0.870 | 0.000 | 0.989 [0.974, 0.996] | 0.880 | 0.100 | 0.002 / — / 0.049 | 0.009 / — / 0.019 | 0.0081 / — / 0.0086 | 0.900 | — |

π(G) ∝ exp(-J(G)) over the DAGs, J the loss of the criterion with its price; its edge probabilities are exact. Weights: the distinct graphs the method evaluated within B, each weighted by exp(-J); its total variation to π is 1 minus the mass covered. Frequencies: the states the chains or members kept after the burn-in, samplers only. Final: the final population (chains, members or local minima).
Differences from π are absolute, edge by edge. A dataset where the exact minimum was not reached counts as B + 1 evaluations. The row of π gives its Brier score and the share of datasets where its graph of the edges above 1/2 + 1e-9 is the truth; π gives the truth itself a mean probability of 0.882.
The graph of the edges above 1/2 keeps an edge whose probability exceeds 1/2 by more than 1e-9: the two orientations of an edge the data cannot orient have probability 1/2 each up to rounding, so an edge within 1e-9 of 1/2 is left out.
Covered ≤ 0.1: the share of the runs whose mass of π covered is at most 0.1, over the same runs as the median and the quartiles, those that finished, [k] their number when it is smaller. The mass is often near 0 or near 1, and a median between the two describes few runs; covered ≥ 0.9 and covered ≤ 0.1 give the two groups. Covered ≥ 0.9 is a share of successes: a failed run counts as none, over every dataset with a reference, so that the two shares are over different runs when a run failed.
Gap between chains: the largest difference of an edge frequency between two chains (members of population MH) that kept states after the burn-in.
The final choice is the graph of the lowest loss among the distinct graphs the run evaluated, at most B. When k of them tie that loss, the loss cannot choose between them, and the choice is scored as a uniform pick among the k: it is the truth with chance 1/k when the truth is one of them, else 0, and its Hamming distance to the truth is the mean over the k. Ties: the share of the runs with k > 1.
Strictly: the k tied graphs are one graph and it is the truth, the strict share of successes beside the share with a tie as a uniform pick.
A share of successes counts a failed run as no success, over the datasets that have an exact reference; [k failed] counts such runs. Other cells are over the runs that finished, [k] their number when it is smaller.

### E3, regime + γ=ln(m)/2, hidden targets: MH against the optimisers, reaching the exact minimum (McNemar) and the mass of π covered (Wilcoxon)

| size | pair | reached: first / second | only first : only second | McNemar p | mass covered, median: first / second | covers more: first : second | Wilcoxon p |
|---|---|---|---|---|---|---|---|
| n=5 | MH uniform against GA crossover, tuned | 1.00 / 0.98 | 2:0 | 0.5 | 1.000 / 1.000 | 10:66 (ranks 446:2480) | <1e-4 (normal) |
| n=5 | MH uniform against GA diffusion, tuned | 1.00 / 0.99 | 1:0 | 1 | 1.000 / 1.000 | 3:71 (ranks 84:2691) | <1e-4 (normal) |
| n=5 | MH uniform against greedy, restarts | 1.00 / 0.99 | 1:0 | 1 | 1.000 / 1.000 | 40:34 (ranks 2005:770) | 0.00088 (normal) |
| n=5 | population MH against GA crossover, tuned | 1.00 / 0.98 | 2:0 | 0.5 | 1.000 / 1.000 | 9:62 (ranks 410:2146) | <1e-4 (normal) |
| n=5 | population MH against GA diffusion, tuned | 1.00 / 0.99 | 1:0 | 1 | 1.000 / 1.000 | 5:67 (ranks 103.5:2524.5) | <1e-4 (normal) |
| n=5 | population MH against greedy, restarts | 1.00 / 0.99 | 1:0 | 1 | 1.000 / 1.000 | 46:30 (ranks 2193:733) | 0.00016 (normal) |
| n=8 | MH uniform against GA crossover, tuned | 0.99 / 0.91 | 8:0 | 0.0078 | 1.000 / 1.000 | 78:22 (ranks 4534:516) | <1e-4 (normal) |
| n=8 | MH uniform against GA diffusion, tuned | 0.99 / 0.96 | 4:1 | 0.38 | 1.000 / 1.000 | 99:1 (ranks 4954:96) | <1e-4 (normal) |
| n=8 | MH uniform against greedy, restarts | 0.99 / 0.96 | 4:1 | 0.38 | 1.000 / 0.999 | 99:1 (ranks 4954:96) | <1e-4 (normal) |
| n=8 | population MH against GA crossover, tuned | 1.00 / 0.91 | 9:0 | 0.0039 | 1.000 / 1.000 | 71:29 (ranks 4024:1026) | <1e-4 (normal) |
| n=8 | population MH against GA diffusion, tuned | 1.00 / 0.96 | 4:0 | 0.12 | 1.000 / 1.000 | 94:6 (ranks 4786:264) | <1e-4 (normal) |
| n=8 | population MH against greedy, restarts | 1.00 / 0.96 | 4:0 | 0.12 | 1.000 / 0.999 | 100:0 (ranks 5050:0) | <1e-4 (normal) |
| n=10 | MH uniform against GA crossover, tuned | 0.99 / 0.92 | 7:0 | 0.016 | 1.000 / 1.000 | 93:7 (ranks 4749:301) | <1e-4 (normal) |
| n=10 | MH uniform against GA diffusion, tuned | 0.99 / 0.90 | 10:1 | 0.012 | 1.000 / 0.989 | 99:1 (ranks 4950:100) | <1e-4 (normal) |
| n=10 | MH uniform against greedy, restarts | 0.99 / 0.94 | 6:1 | 0.12 | 1.000 / 0.997 | 99:1 (ranks 4950:100) | <1e-4 (normal) |
| n=10 | population MH against GA crossover, tuned | 1.00 / 0.92 | 8:0 | 0.0078 | 1.000 / 1.000 | 75:25 (ranks 3700:1350) | <1e-4 (normal) |
| n=10 | population MH against GA diffusion, tuned | 1.00 / 0.90 | 10:0 | 0.002 | 1.000 / 0.989 | 99:1 (ranks 5049:1) | <1e-4 (normal) |
| n=10 | population MH against greedy, restarts | 1.00 / 0.94 | 6:0 | 0.031 | 1.000 / 0.997 | 99:1 (ranks 5033:17) | <1e-4 (normal) |

Paired by dataset, on the datasets with an exact reference. McNemar: a failed run is a miss, [a / b failed] counts them; Wilcoxon: the datasets where both ran, [k] their number when it is smaller, n/a (no pairs) where there is none, on the logarithm of the mass, which a mass that rounds to 0 keeps. Covers more: the pairs in which the first covers more : the second does, by the logarithms the test reads, equal pairs left out as by the test. p-values are two-sided, not corrected for the number of comparisons; McNemar's is exact.
Wilcoxon signed-rank: equal pairs are dropped first; p from the exact distribution of the statistic (exact) when no two absolute differences are equal and at most 50 pairs differ, otherwise from its normal approximation with the correction for ties (normal).
Ranks x:y beside the counts a:b of the pairs in which each side is ahead: the sums of the ranks of the absolute differences over those pairs, in the same order, equal pairs left out and equal differences given their mean rank. The signed-rank test reads the ranks, not the counts: a side can be ahead in more pairs and behind by the sums of ranks, and the test then leans to the side of the larger sum.

### E3, regime + γ=ln(m)/2, hidden targets: calibration against the truth, the estimate by weights against that by frequencies, and the diversity of the final population, paired by dataset (Wilcoxon)

| size | measure | pair | first / second | lower (diversity: higher): first : second | Wilcoxon p |
|---|---|---|---|---|---|
| n=5 | Brier against the truth, mean | MH uniform (frequencies) against GA crossover, tuned (final population) | 0.0092 / 0.0430 | 94:6 (ranks 4874:176) | <1e-4 (normal) |
| n=5 | Brier against the truth, mean | MH uniform (frequencies) against GA diffusion, tuned (final population) | 0.0092 / 0.0223 | 81:19 (ranks 4021:1029) | <1e-4 (normal) |
| n=5 | Brier against the truth, mean | MH uniform (frequencies) against greedy, restarts (final population) | 0.0092 / 0.0325 | 70:30 (ranks 4285:765) | <1e-4 (normal) |
| n=5 | Brier against the truth, mean | MH uniform (weights) against GA crossover, tuned (final population) | 0.0005 / 0.0430 | 99:1 (ranks 5049:1) | <1e-4 (normal) |
| n=5 | Brier against the truth, mean | MH uniform (weights) against GA diffusion, tuned (final population) | 0.0005 / 0.0223 | 99:1 (ranks 5049:1) | <1e-4 (normal) |
| n=5 | Brier against the truth, mean | MH uniform (weights) against greedy, restarts (final population) | 0.0005 / 0.0325 | 78:22 (ranks 4797:253) | <1e-4 (normal) |
| n=5 | Brier against the truth, mean | MH uniform (frequencies) against MH T=0.3 (frequencies) | 0.0092 / 0.0359 | 53:46 (ranks 3811:1139) | <1e-4 (normal) |
| n=5 | Brier against the truth, mean | MH uniform (frequencies) against MH T=0.1 (frequencies) | 0.0092 / 0.0410 | 56:43 (ranks 3953:997) | <1e-4 (normal) |
| n=5 | largest difference from π over the edges, median | MH uniform: weights against frequencies | 0.000 / 0.002 | 99:1 (ranks 5049:1) | <1e-4 (normal) |
| n=5 | largest difference from π over the edges, median | MH locally balanced: weights against frequencies | 0.000 / 0.750 | 76:15 (ranks 3867:319) | <1e-4 (normal) |
| n=5 | largest difference from π over the edges, median | population MH: weights against frequencies | 0.000 / 0.017 | 99:1 (ranks 5049:1) | <1e-4 (normal) |
| n=5 | largest difference from π over the edges, median | MH T=0.3: weights against frequencies | 0.000 / 0.250 | 96:3 (ranks 4877:73) | <1e-4 (normal) |
| n=5 | largest difference from π over the edges, median | MH T=0.1: weights against frequencies | 0.000 / 0.250 | 94:5 (ranks 4749:201) | <1e-4 (normal) |
| n=5 | edges in which two members of the final population differ, median | MH uniform against GA crossover, tuned | 0.00 / 3.31 | 12:88 (ranks 350:4700) | <1e-4 (normal) |
| n=5 | edges in which two members of the final population differ, median | MH uniform against GA diffusion, tuned | 0.00 / 2.00 [50] | 9:41 (ranks 262:1013) | 0.00028 (normal) |
| n=5 | edges in which two members of the final population differ, median | population MH against GA crossover, tuned | 0.25 / 3.31 | 10:90 (ranks 263:4787) | <1e-4 (normal) |
| n=5 | edges in which two members of the final population differ, median | population MH against GA diffusion, tuned | 1.25 / 2.00 [50] | 20:29 (ranks 425.5:799.5) | 0.063 (normal) |
| n=8 | Brier against the truth, mean | MH uniform (frequencies) against GA crossover, tuned (final population) | 0.0086 / 0.0186 | 62:38 (ranks 2424:2626) | 0.73 (normal) |
| n=8 | Brier against the truth, mean | MH uniform (frequencies) against GA diffusion, tuned (final population) | 0.0086 / 0.0115 | 61:39 (ranks 2259:2791) | 0.36 (normal) |
| n=8 | Brier against the truth, mean | MH uniform (frequencies) against greedy, restarts (final population) | 0.0086 / 0.0249 | 62:38 (ranks 3916:1134) | <1e-4 (normal) |
| n=8 | Brier against the truth, mean | MH uniform (weights) against GA crossover, tuned (final population) | 0.0011 / 0.0186 | 99:1 (ranks 4963:87) | <1e-4 (normal) |
| n=8 | Brier against the truth, mean | MH uniform (weights) against GA diffusion, tuned (final population) | 0.0011 / 0.0115 | 97:3 (ranks 4857:193) | <1e-4 (normal) |
| n=8 | Brier against the truth, mean | MH uniform (weights) against greedy, restarts (final population) | 0.0011 / 0.0249 | 75:25 (ranks 4694:356) | <1e-4 (normal) |
| n=8 | Brier against the truth, mean | MH uniform (frequencies) against MH T=0.3 (frequencies) | 0.0086 / 0.0270 | 64:36 (ranks 4228:822) | <1e-4 (normal) |
| n=8 | Brier against the truth, mean | MH uniform (frequencies) against MH T=0.1 (frequencies) | 0.0086 / 0.0339 | 70:30 (ranks 4433:617) | <1e-4 (normal) |
| n=8 | largest difference from π over the edges, median | MH uniform: weights against frequencies | 0.000 / 0.068 | 100:0 (ranks 5050:0) | <1e-4 (normal) |
| n=8 | largest difference from π over the edges, median | MH locally balanced: weights against frequencies | 1.000 / 0.751 | 31:44 (ranks 1562:1288) | 0.47 (normal) |
| n=8 | largest difference from π over the edges, median | population MH: weights against frequencies | 0.000 / 0.144 | 100:0 (ranks 5050:0) | <1e-4 (normal) |
| n=8 | largest difference from π over the edges, median | MH T=0.3: weights against frequencies | 0.000 / 0.250 | 94:4 (ranks 4777:74) | <1e-4 (normal) |
| n=8 | largest difference from π over the edges, median | MH T=0.1: weights against frequencies | 0.000 / 0.500 | 91:7 (ranks 4594:257) | <1e-4 (normal) |
| n=8 | edges in which two members of the final population differ, median | MH uniform against GA crossover, tuned | 0.00 / 1.90 | 31:69 (ranks 1910:3140) | 0.033 (normal) |
| n=8 | edges in which two members of the final population differ, median | MH uniform against GA diffusion, tuned | 0.00 / 1.60 | 32:68 (ranks 2139.5:2910.5) | 0.18 (normal) |
| n=8 | edges in which two members of the final population differ, median | population MH against GA crossover, tuned | 2.71 / 1.90 | 57:43 (ranks 3337:1713) | 0.0052 (normal) |
| n=8 | edges in which two members of the final population differ, median | population MH against GA diffusion, tuned | 2.71 / 1.60 | 57:43 (ranks 3678:1372) | <1e-4 (normal) |
| n=10 | Brier against the truth, mean | MH uniform (frequencies) against GA crossover, tuned (final population) | 0.0104 / 0.0129 | 56:44 (ranks 2085:2965) | 0.13 (normal) |
| n=10 | Brier against the truth, mean | MH uniform (frequencies) against GA diffusion, tuned (final population) | 0.0104 / 0.0086 | 54:46 (ranks 1977:3073) | 0.06 (normal) |
| n=10 | Brier against the truth, mean | MH uniform (frequencies) against greedy, restarts (final population) | 0.0104 / 0.0271 | 66:34 (ranks 4061:989) | <1e-4 (normal) |
| n=10 | Brier against the truth, mean | MH uniform (weights) against GA crossover, tuned (final population) | 0.0011 / 0.0129 | 99:1 (ranks 5048:2) | <1e-4 (normal) |
| n=10 | Brier against the truth, mean | MH uniform (weights) against GA diffusion, tuned (final population) | 0.0011 / 0.0086 | 98:2 (ranks 4865:185) | <1e-4 (normal) |
| n=10 | Brier against the truth, mean | MH uniform (weights) against greedy, restarts (final population) | 0.0011 / 0.0271 | 82:18 (ranks 4830:220) | <1e-4 (normal) |
| n=10 | Brier against the truth, mean | MH uniform (frequencies) against MH T=0.3 (frequencies) | 0.0104 / 0.0297 | 76:24 (ranks 4582:468) | <1e-4 (normal) |
| n=10 | Brier against the truth, mean | MH uniform (frequencies) against MH T=0.1 (frequencies) | 0.0104 / 0.0356 | 80:20 (ranks 4701:349) | <1e-4 (normal) |
| n=10 | largest difference from π over the edges, median | MH uniform: weights against frequencies | 0.000 / 0.092 | 99:1 (ranks 5049:1) | <1e-4 (normal) |
| n=10 | largest difference from π over the edges, median | MH locally balanced: weights against frequencies | 1.000 / 1.000 | 14:36 (ranks 383:892) | 0.014 (normal) |
| n=10 | largest difference from π over the edges, median | population MH: weights against frequencies | 0.000 / 0.250 | 100:0 (ranks 5050:0) | <1e-4 (normal) |
| n=10 | largest difference from π over the edges, median | MH T=0.3: weights against frequencies | 0.001 / 0.345 | 87:11 (ranks 4416:435) | <1e-4 (normal) |
| n=10 | largest difference from π over the edges, median | MH T=0.1: weights against frequencies | 0.001 / 0.500 | 85:13 (ranks 4467:384) | <1e-4 (normal) |
| n=10 | edges in which two members of the final population differ, median | MH uniform against GA crossover, tuned | 1.00 / 1.90 | 42:58 (ranks 3155:1895) | 0.029 (normal) |
| n=10 | edges in which two members of the final population differ, median | MH uniform against GA diffusion, tuned | 1.00 / 1.90 | 42:58 (ranks 3132:1918) | 0.036 (normal) |
| n=10 | edges in which two members of the final population differ, median | population MH against GA crossover, tuned | 7.27 / 1.90 | 76:24 (ranks 4632:418) | <1e-4 (normal) |
| n=10 | edges in which two members of the final population differ, median | population MH against GA diffusion, tuned | 7.27 / 1.90 | 76:24 (ranks 4616:434) | <1e-4 (normal) |

Paired by dataset, on the datasets with an exact reference on which both runs finished and both values exist, [k] their number when it is smaller, n/a (no pairs) where there is none; a cell gives the mean or the median of each side over those pairs. Lower (diversity: higher): the pairs in which the first is lower : the second is, for the diversity in which the first is higher : the second is, equal pairs left out as by the test. p-values are two-sided, not corrected for the number of comparisons.
Brier against the truth, per dataset: the mean over the ordered pairs of nodes of (estimated probability of the edge - 1 where the true graph has it, else 0)². Frequencies: the states the chains or members kept after the burn-in; weights: the distinct graphs the method evaluated within B, each weighted by exp(-J); final population: its chains, members or local minima at the end of the run. The largest difference from π, per dataset: the largest absolute difference over the edges between the estimate and the edge probabilities of π, by the weights and by the frequencies of one run, for every sampler of the part (MH and population MH, whose states are samples of π).
Diversity, per dataset: the mean over the pairs of members of the final population, the one the run ended with, of the number of edges in which they differ, a reversed edge counted twice. A run stops in the round in which it reaches B, so for a run that reached B it is the population read at B. A run that the cap on proposals stopped before B has none there, and the table of the diversity after k evaluations leaves it out at B. Here, for MH and population MH, whose every chain or member had its turn in such a run, its diversity is rebuilt from the edge frequencies of its final population (those of the estimate 'final') and the number of chains or members. A genetic algorithm keeps up to P distinct members, and how many it kept is not stored, so its run that the cap stopped before B enters neither the median nor the pairs, [k].
Wilcoxon signed-rank: equal pairs are dropped first; p from the exact distribution of the statistic (exact) when no two absolute differences are equal and at most 50 pairs differ, otherwise from its normal approximation with the correction for ties (normal).
Ranks x:y beside the counts a:b of the pairs in which each side is ahead: the sums of the ranks of the absolute differences over those pairs, in the same order, equal pairs left out and equal differences given their mean rank. The signed-rank test reads the ranks, not the counts: a side can be ahead in more pairs and behind by the sums of ranks, and the test then leans to the side of the larger sum.

### E3, pooled + γ=ln(m)/2, 1 random target, known, n=5: against the exact landscape, B=1024, 100 datasets

| method | reached the exact minimum | evaluations to reach it, median | final choice = truth, a tie as a uniform pick | final choice = truth, strictly | ties of the final choice | mass of π covered, median [quartiles] | covered ≥ 0.9 | covered ≤ 0.1 | largest difference from π over the edges, median: weights / frequencies / final | mean difference from π over the edges, mean: weights / frequencies / final | Brier against the truth: weights / frequencies / final | graph of the edges above 1/2 + 1e-9 = truth (weights) | largest gap between two chains, median |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| exact π | — | — | — | — | — | 1 | — | — | 0 | 0 | 0.1259 | 0.250 | — |
| MH uniform | 0.980 | 156.5 | 0.249 | 0.120 | 0.570 | 1.000 [1.000, 1.000] | 0.970 | 0.010 | 0.000 / 0.044 / 0.250 | 0.006 / 0.060 / 0.081 | 0.1277 / 0.1318 / 0.1285 | 0.260 | 0.155 |
| MH locally balanced | 0.840 | 361.5 | 0.206 | 0.110 | 0.540 | 1.000 [0.931, 1.000] | 0.770 | 0.120 | 0.000 / 0.517 / 0.548 | 0.035 / 0.214 / 0.228 | 0.1463 / 0.1988 / 0.2075 | 0.190 | 1.000 |
| population MH | 1.000 | 236.5 | 0.249 | 0.120 | 0.580 | 1.000 [1.000, 1.000] | 1.000 | 0.000 | 0.000 / 0.115 / 0.245 | 0.000 / 0.066 / 0.072 | 0.1260 / 0.1258 / 0.1285 | 0.250 | 0.127 |
| MH T=0.3 | 0.900 | 149 | 0.235 | 0.110 | 0.570 | 0.996 [0.980, 0.999] | 0.800 | 0.040 | 0.003 / 0.265 / 0.322 | 0.035 / 0.117 / 0.130 | 0.1443 / 0.1550 / 0.1582 | 0.260 | 1.000 |
| MH T=0.1 | 0.880 | 148.5 | 0.232 | 0.110 | 0.560 | 0.993 [0.894, 0.998] | 0.730 | 0.050 | 0.006 / 0.320 / 0.423 | 0.044 / 0.135 / 0.149 | 0.1492 / 0.1645 / 0.1656 | 0.250 | 1.000 |
| GA crossover | 0.570 | 433.5 | 0.127 | 0.080 | 0.400 | 0.337 [0.005, 0.624] | 0.160 | 0.380 | 0.604 / — / 0.635 | 0.176 / — / 0.228 | 0.2145 / — / 0.2076 | 0.120 | — |
| GA crossover, repair | 0.900 | 470 | 0.243 | 0.120 | 0.580 | 0.997 [0.963, 1.000] | 0.780 | 0.060 | 0.003 / — / 0.364 | 0.034 / — / 0.114 | 0.1326 / — / 0.1279 | 0.230 | — |
| GA diffusion | 0.810 | 282 | 0.226 | 0.110 | 0.580 | 0.995 [0.751, 1.000] | 0.680 | 0.100 | 0.004 / — / 0.381 | 0.068 / — / 0.115 | 0.1466 / — / 0.1432 | 0.240 | — |
| GA diffusion, repair | 0.880 | 250.5 | 0.231 | 0.100 | 0.580 | 0.997 [0.975, 1.000] | 0.760 | 0.030 | 0.002 / — / 0.342 | 0.039 / — / 0.092 | 0.1404 / — / 0.1392 | 0.230 | — |
| greedy, restarts | 0.930 | 194.5 | 0.255 | 0.120 | 0.590 | 0.993 [0.915, 0.999] | 0.760 | 0.010 | 0.005 / — / 0.510 | 0.024 / — / 0.212 | 0.1304 / — / 0.1737 | 0.270 | — |
| GA crossover, copies kept | 0.440 | >1024 | 0.112 | 0.090 | 0.280 | 0.066 [0.000, 0.490] | 0.090 | 0.520 | 0.809 / — / 0.809 | 0.223 / — / 0.241 | 0.2610 / — / 0.2721 | 0.100 | — |
| GA diffusion, no elitism | 0.800 | 453.5 | 0.204 | 0.100 | 0.510 | 0.834 [0.488, 0.999] | 0.460 | 0.140 | 0.116 / — / 0.981 | 0.078 / — / 0.263 | 0.1515 / — / 0.2624 | 0.180 | — |
| GA crossover, tuned | 0.900 | 470 | 0.243 | 0.120 | 0.580 | 0.997 [0.963, 1.000] | 0.780 | 0.060 | 0.003 / — / 0.364 | 0.034 / — / 0.114 | 0.1326 / — / 0.1279 | 0.230 | — |
| GA diffusion, tuned | 0.980 | 296 | 0.253 | 0.130 | 0.570 | 0.997 [0.964, 1.000] | 0.820 | 0.010 | 0.003 / — / 0.345 | 0.017 / — / 0.103 | 0.1316 / — / 0.1307 | 0.260 | — |

π(G) ∝ exp(-J(G)) over the DAGs, J the loss of the criterion with its price; its edge probabilities are exact. Weights: the distinct graphs the method evaluated within B, each weighted by exp(-J); its total variation to π is 1 minus the mass covered. Frequencies: the states the chains or members kept after the burn-in, samplers only. Final: the final population (chains, members or local minima).
Differences from π are absolute, edge by edge. A dataset where the exact minimum was not reached counts as B + 1 evaluations. The row of π gives its Brier score and the share of datasets where its graph of the edges above 1/2 + 1e-9 is the truth; π gives the truth itself a mean probability of 0.240.
The graph of the edges above 1/2 keeps an edge whose probability exceeds 1/2 by more than 1e-9: the two orientations of an edge the data cannot orient have probability 1/2 each up to rounding, so an edge within 1e-9 of 1/2 is left out.
Covered ≤ 0.1: the share of the runs whose mass of π covered is at most 0.1, over the same runs as the median and the quartiles, those that finished, [k] their number when it is smaller. The mass is often near 0 or near 1, and a median between the two describes few runs; covered ≥ 0.9 and covered ≤ 0.1 give the two groups. Covered ≥ 0.9 is a share of successes: a failed run counts as none, over every dataset with a reference, so that the two shares are over different runs when a run failed.
Gap between chains: the largest difference of an edge frequency between two chains (members of population MH) that kept states after the burn-in.
The final choice is the graph of the lowest loss among the distinct graphs the run evaluated, at most B. When k of them tie that loss, the loss cannot choose between them, and the choice is scored as a uniform pick among the k: it is the truth with chance 1/k when the truth is one of them, else 0, and its Hamming distance to the truth is the mean over the k. Ties: the share of the runs with k > 1.
Strictly: the k tied graphs are one graph and it is the truth, the strict share of successes beside the share with a tie as a uniform pick.
A share of successes counts a failed run as no success, over the datasets that have an exact reference; [k failed] counts such runs. Other cells are over the runs that finished, [k] their number when it is smaller.

### E3, pooled + γ=ln(m)/2, 1 random target, known, n=8: against the exact landscape, B=4096, 100 datasets

| method | reached the exact minimum | evaluations to reach it, median | final choice = truth, a tie as a uniform pick | final choice = truth, strictly | ties of the final choice | mass of π covered, median [quartiles] | covered ≥ 0.9 | covered ≤ 0.1 | largest difference from π over the edges, median: weights / frequencies / final | mean difference from π over the edges, mean: weights / frequencies / final | Brier against the truth: weights / frequencies / final | graph of the edges above 1/2 + 1e-9 = truth (weights) | largest gap between two chains, median |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| exact π | — | — | — | — | — | 1 | — | — | 0 | 0 | 0.0344 | 0.390 | — |
| MH uniform | 0.880 | 1054.5 | 0.306 | 0.150 | 0.690 | 0.988 [0.941, 0.995] | 0.790 | 0.090 | 0.004 / 0.397 / 0.496 | 0.022 / 0.105 / 0.110 | 0.0473 / 0.0724 / 0.0716 | 0.360 | 1.000 |
| MH locally balanced | 0.290 | >4096 | 0.086 | 0.040 | 0.420 | 0.000 [0.000, 0.378] | 0.150 | 0.710 | 0.990 / 0.824 / 0.750 | 0.155 / 0.243 / 0.236 | 0.1444 / 0.1397 / 0.1366 | 0.160 | 1.000 |
| population MH | 0.880 | 1391 | 0.335 | 0.160 | 0.710 | 0.984 [0.931, 0.993] | 0.800 | 0.080 | 0.006 / 0.452 / 0.495 | 0.018 / 0.132 / 0.128 | 0.0407 / 0.0708 / 0.0708 | 0.410 | 0.557 |
| MH T=0.3 | 0.710 | 943 | 0.263 | 0.130 | 0.690 | 0.962 [0.214, 0.983] | 0.610 | 0.230 | 0.016 / 0.509 / 0.500 | 0.050 / 0.137 / 0.138 | 0.0631 / 0.0842 / 0.0869 | 0.350 | 1.000 |
| MH T=0.1 | 0.630 | 977 | 0.207 | 0.090 | 0.690 | 0.928 [0.005, 0.977] | 0.530 | 0.320 | 0.039 / 0.575 / 0.597 | 0.066 / 0.150 / 0.155 | 0.0773 / 0.0931 / 0.0968 | 0.320 | 1.000 |
| GA crossover | 0.050 | >4096 | 0.010 | 0.010 | 0.130 | 0.000 [0.000, 0.000] | 0.010 | 0.950 | 1.000 / — / 1.000 | 0.241 / — / 0.250 | 0.2464 / — / 0.2447 | 0.010 | — |
| GA crossover, repair | 0.570 | 3152.5 | 0.212 | 0.090 | 0.640 | 0.692 [0.000, 0.985] | 0.450 | 0.360 | 0.260 / — / 0.362 | 0.086 / — / 0.100 | 0.0952 / — / 0.0956 | 0.270 | — |
| GA diffusion | 0.250 | >4096 | 0.090 | 0.070 | 0.410 | 0.000 [0.000, 0.115] | 0.040 | 0.730 | 0.998 / — / 1.000 | 0.183 / — / 0.190 | 0.1802 / — / 0.1824 | 0.090 | — |
| GA diffusion, repair | 0.410 | >4096 | 0.152 | 0.090 | 0.580 | 0.011 [0.000, 0.643] | 0.130 | 0.570 | 0.949 / — / 0.956 | 0.137 / — / 0.146 | 0.1399 / — / 0.1413 | 0.170 | — |
| greedy, restarts | 0.430 | >4096 | 0.149 | 0.060 | 0.810 | 0.059 [0.001, 0.784] | 0.200 | 0.520 | 0.645 / — / 0.667 | 0.086 / — / 0.193 | 0.0916 / — / 0.1106 | 0.200 | — |
| GA crossover, copies kept | 0.050 | >4096 | 0.030 | 0.030 | 0.080 | 0.000 [0.000, 0.000] | 0.030 | 0.950 | 1.000 / — / 1.000 | 0.257 / — / 0.258 | 0.2616 / — / 0.2665 | 0.030 | — |
| GA diffusion, no elitism | 0.000 | >4096 | 0.000 | 0.000 | 0.000 | 0.000 [0.000, 0.000] | 0.000 | 1.000 | 1.000 / — / 1.000 | 0.306 / — / 0.379 | 0.2979 / — / 0.3433 | 0.000 | — |
| GA crossover, tuned | 0.570 | 3152.5 | 0.212 | 0.090 | 0.640 | 0.692 [0.000, 0.985] | 0.450 | 0.360 | 0.260 / — / 0.362 | 0.086 / — / 0.100 | 0.0952 / — / 0.0956 | 0.270 | — |
| GA diffusion, tuned | 0.620 | 2992 | 0.229 | 0.120 | 0.640 | 0.749 [0.003, 0.967] | 0.420 | 0.320 | 0.207 / — / 0.288 | 0.077 / — / 0.092 | 0.0843 / — / 0.0856 | 0.300 | — |

π(G) ∝ exp(-J(G)) over the DAGs, J the loss of the criterion with its price; its edge probabilities are exact. Weights: the distinct graphs the method evaluated within B, each weighted by exp(-J); its total variation to π is 1 minus the mass covered. Frequencies: the states the chains or members kept after the burn-in, samplers only. Final: the final population (chains, members or local minima).
Differences from π are absolute, edge by edge. A dataset where the exact minimum was not reached counts as B + 1 evaluations. The row of π gives its Brier score and the share of datasets where its graph of the edges above 1/2 + 1e-9 is the truth; π gives the truth itself a mean probability of 0.261.
The graph of the edges above 1/2 keeps an edge whose probability exceeds 1/2 by more than 1e-9: the two orientations of an edge the data cannot orient have probability 1/2 each up to rounding, so an edge within 1e-9 of 1/2 is left out.
Covered ≤ 0.1: the share of the runs whose mass of π covered is at most 0.1, over the same runs as the median and the quartiles, those that finished, [k] their number when it is smaller. The mass is often near 0 or near 1, and a median between the two describes few runs; covered ≥ 0.9 and covered ≤ 0.1 give the two groups. Covered ≥ 0.9 is a share of successes: a failed run counts as none, over every dataset with a reference, so that the two shares are over different runs when a run failed.
Gap between chains: the largest difference of an edge frequency between two chains (members of population MH) that kept states after the burn-in.
The final choice is the graph of the lowest loss among the distinct graphs the run evaluated, at most B. When k of them tie that loss, the loss cannot choose between them, and the choice is scored as a uniform pick among the k: it is the truth with chance 1/k when the truth is one of them, else 0, and its Hamming distance to the truth is the mean over the k. Ties: the share of the runs with k > 1.
Strictly: the k tied graphs are one graph and it is the truth, the strict share of successes beside the share with a tie as a uniform pick.
A share of successes counts a failed run as no success, over the datasets that have an exact reference; [k failed] counts such runs. Other cells are over the runs that finished, [k] their number when it is smaller.

### E3, pooled + γ=ln(m)/2, 1 random target, known, n=10: against the exact landscape, B=8192, 100 datasets

| method | reached the exact minimum | evaluations to reach it, median | final choice = truth, a tie as a uniform pick | final choice = truth, strictly | ties of the final choice | mass of π covered, median [quartiles] | covered ≥ 0.9 | covered ≤ 0.1 | largest difference from π over the edges, median: weights / frequencies / final | mean difference from π over the edges, mean: weights / frequencies / final | Brier against the truth: weights / frequencies / final | graph of the edges above 1/2 + 1e-9 = truth (weights) | largest gap between two chains, median |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| exact π | — | — | — | — | — | 1 | — | — | 0 | 0 | 0.0193 | 0.360 | — |
| MH uniform | 0.720 | 2542 | 0.146 | 0.030 | 0.820 | 0.950 [0.244, 0.971] | 0.610 | 0.230 | 0.011 / 0.500 / 0.500 | 0.039 / 0.112 / 0.112 | 0.0505 / 0.0656 / 0.0679 | 0.250 | 1.000 |
| MH locally balanced | 0.100 | >8192 | 0.023 | 0.010 | 0.520 | 0.000 [0.000, 0.000] | 0.040 | 0.890 | 1.000 / 0.997 / 1.000 | 0.181 / 0.234 / 0.225 | 0.1721 / 0.1332 / 0.1317 | 0.030 | 1.000 |
| population MH | 0.800 | 3924.5 | 0.171 | 0.040 | 0.840 | 0.924 [0.642, 0.968] | 0.540 | 0.170 | 0.019 / 0.608 / 0.536 | 0.033 / 0.136 / 0.129 | 0.0426 / 0.0683 / 0.0661 | 0.260 | 0.886 |
| MH T=0.3 | 0.580 | 2973.5 | 0.109 | 0.020 | 0.850 | 0.744 [0.000, 0.947] | 0.420 | 0.380 | 0.204 / 0.742 / 0.744 | 0.068 / 0.140 / 0.142 | 0.0744 / 0.0827 / 0.0845 | 0.180 | 1.000 |
| MH T=0.1 | 0.460 | >8192 | 0.089 | 0.010 | 0.870 | 0.150 [0.000, 0.938] | 0.350 | 0.500 | 0.716 / 0.750 / 0.750 | 0.078 / 0.154 / 0.156 | 0.0826 / 0.0887 / 0.0900 | 0.140 | 1.000 |
| GA crossover | 0.000 | >8192 | 0.000 | 0.000 | 0.110 | 0.000 [0.000, 0.000] | 0.000 | 1.000 | 1.000 / — / 1.000 | 0.252 / — / 0.257 | 0.2455 / — / 0.2444 | 0.000 | — |
| GA crossover, repair | 0.430 | >8192 | 0.098 | 0.020 | 0.830 | 0.062 [0.000, 0.953] | 0.300 | 0.510 | 0.839 / — / 0.840 | 0.096 / — / 0.103 | 0.0978 / — / 0.0982 | 0.180 | — |
| GA diffusion | 0.040 | >8192 | 0.005 | 0.000 | 0.260 | 0.000 [0.000, 0.000] | 0.000 | 0.970 | 1.000 / — / 1.000 | 0.204 / — / 0.208 | 0.1982 / — / 0.1982 | 0.000 | — |
| GA diffusion, repair | 0.140 | >8192 | 0.025 | 0.010 | 0.180 | 0.000 [0.000, 0.002] | 0.000 | 0.900 | 0.999 / — / 1.000 | 0.143 / — / 0.147 | 0.1353 / — / 0.1344 | 0.040 | — |
| greedy, restarts | 0.230 | >8192 | 0.034 | 0.000 | 0.890 | 0.000 [0.000, 0.051] | 0.010 | 0.780 | 0.995 / — / 0.800 | 0.117 / — / 0.189 | 0.1124 / — / 0.1088 | 0.030 | — |
| GA crossover, copies kept | 0.010 | >8192 | 0.000 | 0.000 | 0.040 | 0.000 [0.000, 0.000] | 0.000 | 0.990 | 1.000 / — / 1.000 | 0.252 / — / 0.253 | 0.2452 / — / 0.2488 | 0.000 | — |
| GA diffusion, no elitism | 0.000 | >8192 | 0.000 | 0.000 | 0.000 | 0.000 [0.000, 0.000] | 0.000 | 1.000 | 1.000 / — / 1.000 | 0.341 / — / 0.374 | 0.3312 / — / 0.3606 | 0.000 | — |
| GA crossover, tuned | 0.430 | >8192 | 0.098 | 0.020 | 0.830 | 0.062 [0.000, 0.953] | 0.300 | 0.510 | 0.839 / — / 0.840 | 0.096 / — / 0.103 | 0.0978 / — / 0.0982 | 0.180 | — |
| GA diffusion, tuned | 0.400 | >8192 | 0.108 | 0.040 | 0.740 | 0.009 [0.000, 0.641] | 0.150 | 0.560 | 0.880 / — / 0.870 | 0.089 / — / 0.097 | 0.0875 / — / 0.0877 | 0.120 | — |

π(G) ∝ exp(-J(G)) over the DAGs, J the loss of the criterion with its price; its edge probabilities are exact. Weights: the distinct graphs the method evaluated within B, each weighted by exp(-J); its total variation to π is 1 minus the mass covered. Frequencies: the states the chains or members kept after the burn-in, samplers only. Final: the final population (chains, members or local minima).
Differences from π are absolute, edge by edge. A dataset where the exact minimum was not reached counts as B + 1 evaluations. The row of π gives its Brier score and the share of datasets where its graph of the edges above 1/2 + 1e-9 is the truth; π gives the truth itself a mean probability of 0.157.
The graph of the edges above 1/2 keeps an edge whose probability exceeds 1/2 by more than 1e-9: the two orientations of an edge the data cannot orient have probability 1/2 each up to rounding, so an edge within 1e-9 of 1/2 is left out.
Covered ≤ 0.1: the share of the runs whose mass of π covered is at most 0.1, over the same runs as the median and the quartiles, those that finished, [k] their number when it is smaller. The mass is often near 0 or near 1, and a median between the two describes few runs; covered ≥ 0.9 and covered ≤ 0.1 give the two groups. Covered ≥ 0.9 is a share of successes: a failed run counts as none, over every dataset with a reference, so that the two shares are over different runs when a run failed.
Gap between chains: the largest difference of an edge frequency between two chains (members of population MH) that kept states after the burn-in.
The final choice is the graph of the lowest loss among the distinct graphs the run evaluated, at most B. When k of them tie that loss, the loss cannot choose between them, and the choice is scored as a uniform pick among the k: it is the truth with chance 1/k when the truth is one of them, else 0, and its Hamming distance to the truth is the mean over the k. Ties: the share of the runs with k > 1.
Strictly: the k tied graphs are one graph and it is the truth, the strict share of successes beside the share with a tie as a uniform pick.
A share of successes counts a failed run as no success, over the datasets that have an exact reference; [k failed] counts such runs. Other cells are over the runs that finished, [k] their number when it is smaller.

### E3, pooled + γ=ln(m)/2, 1 random target, known: MH against the optimisers, reaching the exact minimum (McNemar) and the mass of π covered (Wilcoxon)

| size | pair | reached: first / second | only first : only second | McNemar p | mass covered, median: first / second | covers more: first : second | Wilcoxon p |
|---|---|---|---|---|---|---|---|
| n=5 | MH uniform against GA crossover, tuned | 0.98 / 0.90 | 10:2 | 0.039 | 1.000 / 0.997 | 72:26 (ranks 4245:606) | <1e-4 (normal) |
| n=5 | MH uniform against GA diffusion, tuned | 0.98 / 0.98 | 2:2 | 1 | 1.000 / 0.997 | 61:36 (ranks 3793:960) | <1e-4 (normal) |
| n=5 | MH uniform against greedy, restarts | 0.98 / 0.93 | 6:1 | 0.12 | 1.000 / 0.993 | 97:3 (ranks 4910:140) | <1e-4 (normal) |
| n=5 | population MH against GA crossover, tuned | 1.00 / 0.90 | 10:0 | 0.002 | 1.000 / 0.997 | 78:20 (ranks 4568:283) | <1e-4 (normal) |
| n=5 | population MH against GA diffusion, tuned | 1.00 / 0.98 | 2:0 | 0.5 | 1.000 / 0.997 | 72:25 (ranks 4288:465) | <1e-4 (normal) |
| n=5 | population MH against greedy, restarts | 1.00 / 0.93 | 7:0 | 0.016 | 1.000 / 0.993 | 100:0 (ranks 5050:0) | <1e-4 (normal) |
| n=8 | MH uniform against GA crossover, tuned | 0.88 / 0.57 | 34:3 | <1e-4 | 0.988 / 0.692 | 86:14 (ranks 4539:511) | <1e-4 (normal) |
| n=8 | MH uniform against GA diffusion, tuned | 0.88 / 0.62 | 28:2 | <1e-4 | 0.988 / 0.749 | 92:8 (ranks 4674:376) | <1e-4 (normal) |
| n=8 | MH uniform against greedy, restarts | 0.88 / 0.43 | 48:3 | <1e-4 | 0.988 / 0.059 | 96:4 (ranks 4835:215) | <1e-4 (normal) |
| n=8 | population MH against GA crossover, tuned | 0.88 / 0.57 | 32:1 | <1e-4 | 0.984 / 0.692 | 76:24 (ranks 4464:586) | <1e-4 (normal) |
| n=8 | population MH against GA diffusion, tuned | 0.88 / 0.62 | 28:2 | <1e-4 | 0.984 / 0.749 | 89:11 (ranks 4819:231) | <1e-4 (normal) |
| n=8 | population MH against greedy, restarts | 0.88 / 0.43 | 46:1 | <1e-4 | 0.984 / 0.059 | 97:3 (ranks 4870:180) | <1e-4 (normal) |
| n=10 | MH uniform against GA crossover, tuned | 0.72 / 0.43 | 32:3 | <1e-4 | 0.950 / 0.062 | 81:19 (ranks 4374:676) | <1e-4 (normal) |
| n=10 | MH uniform against GA diffusion, tuned | 0.72 / 0.40 | 38:6 | <1e-4 | 0.950 / 0.009 | 89:11 (ranks 4322:728) | <1e-4 (normal) |
| n=10 | MH uniform against greedy, restarts | 0.72 / 0.23 | 51:2 | <1e-4 | 0.950 / 0.000 | 94:6 (ranks 4717:333) | <1e-4 (normal) |
| n=10 | population MH against GA crossover, tuned | 0.80 / 0.43 | 40:3 | <1e-4 | 0.924 / 0.062 | 72:28 (ranks 4214:836) | <1e-4 (normal) |
| n=10 | population MH against GA diffusion, tuned | 0.80 / 0.40 | 41:1 | <1e-4 | 0.924 / 0.009 | 88:12 (ranks 4591:459) | <1e-4 (normal) |
| n=10 | population MH against greedy, restarts | 0.80 / 0.23 | 57:0 | <1e-4 | 0.924 / 0.000 | 96:4 (ranks 4918:132) | <1e-4 (normal) |

Paired by dataset, on the datasets with an exact reference. McNemar: a failed run is a miss, [a / b failed] counts them; Wilcoxon: the datasets where both ran, [k] their number when it is smaller, n/a (no pairs) where there is none, on the logarithm of the mass, which a mass that rounds to 0 keeps. Covers more: the pairs in which the first covers more : the second does, by the logarithms the test reads, equal pairs left out as by the test. p-values are two-sided, not corrected for the number of comparisons; McNemar's is exact.
Wilcoxon signed-rank: equal pairs are dropped first; p from the exact distribution of the statistic (exact) when no two absolute differences are equal and at most 50 pairs differ, otherwise from its normal approximation with the correction for ties (normal).
Ranks x:y beside the counts a:b of the pairs in which each side is ahead: the sums of the ranks of the absolute differences over those pairs, in the same order, equal pairs left out and equal differences given their mean rank. The signed-rank test reads the ranks, not the counts: a side can be ahead in more pairs and behind by the sums of ranks, and the test then leans to the side of the larger sum.

### E3, pooled + γ=ln(m)/2, 1 random target, known: calibration against the truth, the estimate by weights against that by frequencies, and the diversity of the final population, paired by dataset (Wilcoxon)

| size | measure | pair | first / second | lower (diversity: higher): first : second | Wilcoxon p |
|---|---|---|---|---|---|
| n=5 | Brier against the truth, mean | MH uniform (frequencies) against GA crossover, tuned (final population) | 0.1318 / 0.1279 | 56:44 (ranks 2405:2645) | 0.68 (normal) |
| n=5 | Brier against the truth, mean | MH uniform (frequencies) against GA diffusion, tuned (final population) | 0.1318 / 0.1307 | 56:44 (ranks 2457:2593) | 0.82 (normal) |
| n=5 | Brier against the truth, mean | MH uniform (frequencies) against greedy, restarts (final population) | 0.1318 / 0.1737 | 73:27 (ranks 3870:1180) | <1e-4 (normal) |
| n=5 | Brier against the truth, mean | MH uniform (weights) against GA crossover, tuned (final population) | 0.1277 / 0.1279 | 60:40 (ranks 2794:2256) | 0.36 (normal) |
| n=5 | Brier against the truth, mean | MH uniform (weights) against GA diffusion, tuned (final population) | 0.1277 / 0.1307 | 59:41 (ranks 2813:2237) | 0.32 (normal) |
| n=5 | Brier against the truth, mean | MH uniform (weights) against greedy, restarts (final population) | 0.1277 / 0.1737 | 76:24 (ranks 3994:1056) | <1e-4 (normal) |
| n=5 | Brier against the truth, mean | MH uniform (frequencies) against MH T=0.3 (frequencies) | 0.1318 / 0.1550 | 62:38 (ranks 3731:1319) | <1e-4 (normal) |
| n=5 | Brier against the truth, mean | MH uniform (frequencies) against MH T=0.1 (frequencies) | 0.1318 / 0.1645 | 66:34 (ranks 3984:1066) | <1e-4 (normal) |
| n=5 | largest difference from π over the edges, median | MH uniform: weights against frequencies | 0.000 / 0.044 | 99:0 (ranks 4950:0) | <1e-4 (normal) |
| n=5 | largest difference from π over the edges, median | MH locally balanced: weights against frequencies | 0.000 / 0.517 | 96:3 (ranks 4907:43) | <1e-4 (normal) |
| n=5 | largest difference from π over the edges, median | population MH: weights against frequencies | 0.000 / 0.115 | 100:0 (ranks 5050:0) | <1e-4 (normal) |
| n=5 | largest difference from π over the edges, median | MH T=0.3: weights against frequencies | 0.003 / 0.265 | 98:1 (ranks 4910:40) | <1e-4 (normal) |
| n=5 | largest difference from π over the edges, median | MH T=0.1: weights against frequencies | 0.006 / 0.320 | 95:3 (ranks 4758:93) | <1e-4 (normal) |
| n=5 | edges in which two members of the final population differ, median | MH uniform against GA crossover, tuned | 3.17 / 4.41 | 25:75 (ranks 1150:3900) | <1e-4 (normal) |
| n=5 | edges in which two members of the final population differ, median | MH uniform against GA diffusion, tuned | 3.17 / 4.22 [97] | 25:72 (ranks 1132.5:3620.5) | <1e-4 (normal) |
| n=5 | edges in which two members of the final population differ, median | population MH against GA crossover, tuned | 3.25 / 4.41 | 32:68 (ranks 1110.5:3939.5) | <1e-4 (normal) |
| n=5 | edges in which two members of the final population differ, median | population MH against GA diffusion, tuned | 3.29 / 4.22 [97] | 31:66 (ranks 1157:3596) | <1e-4 (normal) |
| n=8 | Brier against the truth, mean | MH uniform (frequencies) against GA crossover, tuned (final population) | 0.0724 / 0.0956 | 58:42 (ranks 3082:1968) | 0.055 (normal) |
| n=8 | Brier against the truth, mean | MH uniform (frequencies) against GA diffusion, tuned (final population) | 0.0724 / 0.0856 | 53:47 (ranks 2760:2290) | 0.42 (normal) |
| n=8 | Brier against the truth, mean | MH uniform (frequencies) against greedy, restarts (final population) | 0.0724 / 0.1106 | 81:19 (ranks 4400:650) | <1e-4 (normal) |
| n=8 | Brier against the truth, mean | MH uniform (weights) against GA crossover, tuned (final population) | 0.0473 / 0.0956 | 81:19 (ranks 4223:827) | <1e-4 (normal) |
| n=8 | Brier against the truth, mean | MH uniform (weights) against GA diffusion, tuned (final population) | 0.0473 / 0.0856 | 79:21 (ranks 4101:949) | <1e-4 (normal) |
| n=8 | Brier against the truth, mean | MH uniform (weights) against greedy, restarts (final population) | 0.0473 / 0.1106 | 92:8 (ranks 4833:217) | <1e-4 (normal) |
| n=8 | Brier against the truth, mean | MH uniform (frequencies) against MH T=0.3 (frequencies) | 0.0724 / 0.0842 | 70:30 (ranks 3728:1322) | <1e-4 (normal) |
| n=8 | Brier against the truth, mean | MH uniform (frequencies) against MH T=0.1 (frequencies) | 0.0724 / 0.0931 | 74:26 (ranks 4111:939) | <1e-4 (normal) |
| n=8 | largest difference from π over the edges, median | MH uniform: weights against frequencies | 0.004 / 0.397 | 92:8 (ranks 4843:207) | <1e-4 (normal) |
| n=8 | largest difference from π over the edges, median | MH locally balanced: weights against frequencies | 0.990 / 0.824 | 47:50 (ranks 2734:2019) | 0.2 (normal) |
| n=8 | largest difference from π over the edges, median | population MH: weights against frequencies | 0.006 / 0.452 | 91:9 (ranks 4838:212) | <1e-4 (normal) |
| n=8 | largest difference from π over the edges, median | MH T=0.3: weights against frequencies | 0.016 / 0.509 | 78:22 (ranks 4270:780) | <1e-4 (normal) |
| n=8 | largest difference from π over the edges, median | MH T=0.1: weights against frequencies | 0.039 / 0.575 | 73:27 (ranks 4015:1035) | <1e-4 (normal) |
| n=8 | edges in which two members of the final population differ, median | MH uniform against GA crossover, tuned | 9.33 / 3.63 | 80:20 (ranks 4728.5:321.5) | <1e-4 (normal) |
| n=8 | edges in which two members of the final population differ, median | MH uniform against GA diffusion, tuned | 9.33 / 3.89 | 83:17 (ranks 4736:314) | <1e-4 (normal) |
| n=8 | edges in which two members of the final population differ, median | population MH against GA crossover, tuned | 11.36 / 3.63 | 88:12 (ranks 4955:95) | <1e-4 (normal) |
| n=8 | edges in which two members of the final population differ, median | population MH against GA diffusion, tuned | 11.36 / 3.89 | 91:9 (ranks 4965:85) | <1e-4 (normal) |
| n=10 | Brier against the truth, mean | MH uniform (frequencies) against GA crossover, tuned (final population) | 0.0656 / 0.0982 | 60:40 (ranks 3498:1552) | 0.00082 (normal) |
| n=10 | Brier against the truth, mean | MH uniform (frequencies) against GA diffusion, tuned (final population) | 0.0656 / 0.0877 | 60:40 (ranks 3312:1738) | 0.0068 (normal) |
| n=10 | Brier against the truth, mean | MH uniform (frequencies) against greedy, restarts (final population) | 0.0656 / 0.1088 | 88:12 (ranks 4790:260) | <1e-4 (normal) |
| n=10 | Brier against the truth, mean | MH uniform (weights) against GA crossover, tuned (final population) | 0.0505 / 0.0982 | 80:20 (ranks 4244:806) | <1e-4 (normal) |
| n=10 | Brier against the truth, mean | MH uniform (weights) against GA diffusion, tuned (final population) | 0.0505 / 0.0877 | 74:26 (ranks 3932:1118) | <1e-4 (normal) |
| n=10 | Brier against the truth, mean | MH uniform (weights) against greedy, restarts (final population) | 0.0505 / 0.1088 | 87:13 (ranks 4704:346) | <1e-4 (normal) |
| n=10 | Brier against the truth, mean | MH uniform (frequencies) against MH T=0.3 (frequencies) | 0.0656 / 0.0827 | 73:27 (ranks 4119:931) | <1e-4 (normal) |
| n=10 | Brier against the truth, mean | MH uniform (frequencies) against MH T=0.1 (frequencies) | 0.0656 / 0.0887 | 86:14 (ranks 4554:496) | <1e-4 (normal) |
| n=10 | largest difference from π over the edges, median | MH uniform: weights against frequencies | 0.011 / 0.500 | 79:20 (ranks 4473:477) | <1e-4 (normal) |
| n=10 | largest difference from π over the edges, median | MH locally balanced: weights against frequencies | 1.000 / 0.997 | 31:66 (ranks 1719:3034) | 0.018 (normal) |
| n=10 | largest difference from π over the edges, median | population MH: weights against frequencies | 0.019 / 0.608 | 82:18 (ranks 4710:340) | <1e-4 (normal) |
| n=10 | largest difference from π over the edges, median | MH T=0.3: weights against frequencies | 0.204 / 0.742 | 66:30 (ranks 3628:1028) | <1e-4 (normal) |
| n=10 | largest difference from π over the edges, median | MH T=0.1: weights against frequencies | 0.716 / 0.750 | 60:37 (ranks 3365:1388) | 0.00038 (normal) |
| n=10 | edges in which two members of the final population differ, median | MH uniform against GA crossover, tuned | 14.17 / 3.98 | 93:7 (ranks 4975:75) | <1e-4 (normal) |
| n=10 | edges in which two members of the final population differ, median | MH uniform against GA diffusion, tuned | 14.17 / 3.98 | 90:10 (ranks 4955:95) | <1e-4 (normal) |
| n=10 | edges in which two members of the final population differ, median | population MH against GA crossover, tuned | 18.05 / 3.98 | 97:3 (ranks 5041:9) | <1e-4 (normal) |
| n=10 | edges in which two members of the final population differ, median | population MH against GA diffusion, tuned | 18.05 / 3.98 | 97:3 (ranks 5033:17) | <1e-4 (normal) |

Paired by dataset, on the datasets with an exact reference on which both runs finished and both values exist, [k] their number when it is smaller, n/a (no pairs) where there is none; a cell gives the mean or the median of each side over those pairs. Lower (diversity: higher): the pairs in which the first is lower : the second is, for the diversity in which the first is higher : the second is, equal pairs left out as by the test. p-values are two-sided, not corrected for the number of comparisons.
Brier against the truth, per dataset: the mean over the ordered pairs of nodes of (estimated probability of the edge - 1 where the true graph has it, else 0)². Frequencies: the states the chains or members kept after the burn-in; weights: the distinct graphs the method evaluated within B, each weighted by exp(-J); final population: its chains, members or local minima at the end of the run. The largest difference from π, per dataset: the largest absolute difference over the edges between the estimate and the edge probabilities of π, by the weights and by the frequencies of one run, for every sampler of the part (MH and population MH, whose states are samples of π).
Diversity, per dataset: the mean over the pairs of members of the final population, the one the run ended with, of the number of edges in which they differ, a reversed edge counted twice. A run stops in the round in which it reaches B, so for a run that reached B it is the population read at B. A run that the cap on proposals stopped before B has none there, and the table of the diversity after k evaluations leaves it out at B. Here, for MH and population MH, whose every chain or member had its turn in such a run, its diversity is rebuilt from the edge frequencies of its final population (those of the estimate 'final') and the number of chains or members. A genetic algorithm keeps up to P distinct members, and how many it kept is not stored, so its run that the cap stopped before B enters neither the median nor the pairs, [k].
Wilcoxon signed-rank: equal pairs are dropped first; p from the exact distribution of the statistic (exact) when no two absolute differences are equal and at most 50 pairs differ, otherwise from its normal approximation with the correction for ties (normal).
Ranks x:y beside the counts a:b of the pairs in which each side is ahead: the sums of the ranks of the absolute differences over those pairs, in the same order, equal pairs left out and equal differences given their mean rank. The signed-rank test reads the ranks, not the counts: a side can be ahead in more pairs and behind by the sums of ranks, and the test then leans to the side of the larger sum.

### E3, observational + γ=ln(m)/2, known targets, n=5: against the exact landscape, B=1024, 100 datasets

| method | reached the exact minimum | evaluations to reach it, median | final choice = truth, a tie as a uniform pick | final choice = truth, strictly | ties of the final choice | mass of π covered, median [quartiles] | covered ≥ 0.9 | covered ≤ 0.1 | largest difference from π over the edges, median: weights / frequencies / final | mean difference from π over the edges, mean: weights / frequencies / final | Brier against the truth: weights / frequencies / final | graph of the edges above 1/2 + 1e-9 = truth (weights) | largest gap between two chains, median |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| exact π | — | — | — | — | — | 1 | — | — | 0 | 0 | 0.2243 | 0.110 | — |
| MH uniform | 1.000 | 179.5 | 0.117 | 0.050 | 0.840 | 0.997 [0.991, 0.999] | 0.970 | 0.000 | 0.002 / 0.065 / 0.319 | 0.004 / 0.059 / 0.113 | 0.2263 / 0.2222 / 0.2242 | 0.110 | 0.450 |
| MH locally balanced | 0.900 | 360.5 | 0.100 | 0.040 | 0.820 | 0.973 [0.801, 0.997] | 0.640 | 0.030 | 0.023 / 0.443 / 0.493 | 0.045 / 0.184 / 0.206 | 0.2381 / 0.2406 / 0.2507 | 0.090 | 1.000 |
| population MH | 0.990 | 258 | 0.117 | 0.050 | 0.850 | 0.998 [0.992, 1.000] | 0.980 | 0.000 | 0.001 / 0.168 / 0.270 | 0.005 / 0.095 / 0.114 | 0.2257 / 0.2102 / 0.2210 | 0.110 | 0.209 |
| MH T=0.3 | 0.870 | 187 | 0.088 | 0.030 | 0.810 | 0.952 [0.825, 0.990] | 0.640 | 0.060 | 0.035 / 0.335 / 0.448 | 0.061 / 0.145 / 0.172 | 0.2394 / 0.2494 / 0.2597 | 0.100 | 1.000 |
| MH T=0.1 | 0.800 | 174.5 | 0.084 | 0.030 | 0.780 | 0.914 [0.636, 0.983] | 0.520 | 0.080 | 0.061 / 0.396 / 0.490 | 0.079 / 0.165 / 0.188 | 0.2374 / 0.2476 / 0.2580 | 0.080 | 1.000 |
| GA crossover | 0.470 | >1024 | 0.083 | 0.050 | 0.660 | 0.187 [0.010, 0.350] | 0.070 | 0.430 | 0.647 / — / 0.642 | 0.229 / — / 0.261 | 0.3090 / — / 0.2892 | 0.070 | — |
| GA crossover, repair | 0.690 | 555 | 0.102 | 0.060 | 0.730 | 0.721 [0.244, 0.939] | 0.350 | 0.190 | 0.208 / — / 0.358 | 0.141 / — / 0.187 | 0.2801 / — / 0.2755 | 0.120 | — |
| GA diffusion † | 0.600 | 428 | 0.099 | 0.040 | 0.820 | 0.556 [0.188, 0.903] | 0.250 | 0.230 | 0.335 / — / 0.510 | 0.183 / — / 0.220 | 0.2481 / — / 0.2585 | 0.120 | — |
| GA diffusion, repair † | 0.720 | 346 | 0.113 | 0.040 | 0.850 | 0.852 [0.403, 0.973] | 0.420 | 0.080 | 0.103 / — / 0.383 | 0.118 / — / 0.162 | 0.2374 / — / 0.2419 | 0.110 | — |
| greedy, restarts | 0.780 | 284.5 | 0.069 | 0.020 | 0.900 | 0.740 [0.526, 0.930] | 0.310 | 0.120 | 0.134 / — / 0.509 | 0.082 / — / 0.241 | 0.2441 / — / 0.2304 | 0.070 | — |
| GA crossover, copies kept | 0.320 | >1024 | 0.050 | 0.040 | 0.500 | 0.019 [0.002, 0.159] | 0.010 | 0.670 | 0.777 / — / 0.886 | 0.289 / — / 0.317 | 0.3665 / — / 0.3945 | 0.040 | — |
| GA diffusion, no elitism † | 0.520 | 917 | 0.105 | 0.040 | 0.670 | 0.220 [0.045, 0.558] | 0.110 | 0.290 | 0.529 / — / 0.968 | 0.197 / — / 0.361 | 0.2333 / — / 0.3135 | 0.110 | — |
| GA crossover, tuned | 0.690 | 555 | 0.102 | 0.060 | 0.730 | 0.721 [0.244, 0.939] | 0.350 | 0.190 | 0.208 / — / 0.358 | 0.141 / — / 0.187 | 0.2801 / — / 0.2755 | 0.120 | — |
| GA diffusion, tuned † | 0.930 | 377.5 | 0.125 | 0.060 | 0.830 | 0.968 [0.874, 0.991] | 0.710 | 0.000 | 0.024 / — / 0.281 | 0.034 / — / 0.114 | 0.2272 / — / 0.2247 | 0.090 | — |

π(G) ∝ exp(-J(G)) over the DAGs, J the loss of the criterion with its price; its edge probabilities are exact. Weights: the distinct graphs the method evaluated within B, each weighted by exp(-J); its total variation to π is 1 minus the mass covered. Frequencies: the states the chains or members kept after the burn-in, samplers only. Final: the final population (chains, members or local minima).
Differences from π are absolute, edge by edge. A dataset where the exact minimum was not reached counts as B + 1 evaluations. The row of π gives its Brier score and the share of datasets where its graph of the edges above 1/2 + 1e-9 is the truth; π gives the truth itself a mean probability of 0.101.
The graph of the edges above 1/2 keeps an edge whose probability exceeds 1/2 by more than 1e-9: the two orientations of an edge the data cannot orient have probability 1/2 each up to rounding, so an edge within 1e-9 of 1/2 is left out.
Covered ≤ 0.1: the share of the runs whose mass of π covered is at most 0.1, over the same runs as the median and the quartiles, those that finished, [k] their number when it is smaller. The mass is often near 0 or near 1, and a median between the two describes few runs; covered ≥ 0.9 and covered ≤ 0.1 give the two groups. Covered ≥ 0.9 is a share of successes: a failed run counts as none, over every dataset with a reference, so that the two shares are over different runs when a run failed.
Gap between chains: the largest difference of an edge frequency between two chains (members of population MH) that kept states after the burn-in.
The final choice is the graph of the lowest loss among the distinct graphs the run evaluated, at most B. When k of them tie that loss, the loss cannot choose between them, and the choice is scored as a uniform pick among the k: it is the truth with chance 1/k when the truth is one of them, else 0, and its Hamming distance to the truth is the mean over the k. Ties: the share of the runs with k > 1.
Strictly: the k tied graphs are one graph and it is the truth, the strict share of successes beside the share with a tie as a uniform pick.
A share of successes counts a failed run as no success, over the datasets that have an exact reference; [k failed] counts such runs. Other cells are over the runs that finished, [k] their number when it is smaller.
†: the method reads the effect tests of the dataset (experiment_search.significant_effects), which are computed from its interventional regimes; the criterion of this setting reads regime 0 alone, so the method has information that the criterion does not use and the other methods do not get.

### E3, observational + γ=ln(m)/2, known targets, n=8: against the exact landscape, B=4096, 100 datasets

| method | reached the exact minimum | evaluations to reach it, median | final choice = truth, a tie as a uniform pick | final choice = truth, strictly | ties of the final choice | mass of π covered, median [quartiles] | covered ≥ 0.9 | covered ≤ 0.1 | largest difference from π over the edges, median: weights / frequencies / final | mean difference from π over the edges, mean: weights / frequencies / final | Brier against the truth: weights / frequencies / final | graph of the edges above 1/2 + 1e-9 = truth (weights) | largest gap between two chains, median |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| exact π | — | — | — | — | — | 1 | — | — | 0 | 0 | 0.0565 | 0.230 | — |
| MH uniform | 0.660 | 1813.5 | 0.171 | 0.040 | 0.890 | 0.899 [0.113, 0.977] | 0.500 | 0.250 | 0.058 / 0.563 / 0.536 | 0.069 / 0.155 / 0.159 | 0.0918 / 0.1062 / 0.1135 | 0.170 | 1.000 |
| MH locally balanced | 0.240 | >4096 | 0.060 | 0.020 | 0.660 | 0.001 [0.000, 0.179] | 0.100 | 0.740 | 0.949 / 0.848 / 0.750 | 0.161 / 0.236 / 0.228 | 0.1523 / 0.1500 / 0.1469 | 0.070 | 1.000 |
| population MH | 0.720 | 2091 | 0.177 | 0.050 | 0.830 | 0.873 [0.300, 0.962] | 0.460 | 0.190 | 0.065 / 0.593 / 0.562 | 0.054 / 0.174 / 0.168 | 0.0774 / 0.1063 / 0.1052 | 0.190 | 0.826 |
| MH T=0.3 | 0.450 | >4096 | 0.116 | 0.020 | 0.880 | 0.307 [0.005, 0.952] | 0.330 | 0.440 | 0.633 / 0.736 / 0.748 | 0.101 / 0.180 / 0.185 | 0.1124 / 0.1208 / 0.1264 | 0.130 | 1.000 |
| MH T=0.1 | 0.390 | >4096 | 0.110 | 0.030 | 0.910 | 0.075 [0.002, 0.912] | 0.270 | 0.520 | 0.744 / 0.745 / 0.748 | 0.112 / 0.187 / 0.192 | 0.1148 / 0.1236 / 0.1279 | 0.130 | 1.000 |
| GA crossover | 0.020 | >4096 | 0.010 | 0.010 | 0.190 | 0.000 [0.000, 0.000] | 0.000 | 0.980 | 1.000 / — / 1.000 | 0.284 / — / 0.291 | 0.2854 / — / 0.2830 | 0.010 | — |
| GA crossover, repair | 0.430 | >4096 | 0.121 | 0.030 | 0.830 | 0.100 [0.000, 0.879] | 0.240 | 0.500 | 0.815 / — / 0.818 | 0.143 / — / 0.155 | 0.1481 / — / 0.1474 | 0.130 | — |
| GA diffusion † | 0.120 | >4096 | 0.047 | 0.040 | 0.560 | 0.000 [0.000, 0.002] | 0.020 | 0.870 | 0.997 / — / 0.997 | 0.217 / — / 0.223 | 0.2037 / — / 0.2056 | 0.050 | — |
| GA diffusion, repair † | 0.270 | >4096 | 0.085 | 0.050 | 0.610 | 0.002 [0.000, 0.220] | 0.040 | 0.670 | 0.973 / — / 0.978 | 0.180 / — / 0.187 | 0.1718 / — / 0.1736 | 0.080 | — |
| greedy, restarts | 0.290 | >4096 | 0.064 | 0.010 | 0.970 | 0.003 [0.000, 0.321] | 0.040 | 0.700 | 0.940 / — / 0.736 | 0.142 / — / 0.223 | 0.1412 / — / 0.1388 | 0.060 | — |
| GA crossover, copies kept | 0.020 | >4096 | 0.020 | 0.020 | 0.070 | 0.000 [0.000, 0.000] | 0.010 | 0.980 | 1.000 / — / 1.000 | 0.292 / — / 0.295 | 0.2942 / — / 0.3018 | 0.020 | — |
| GA diffusion, no elitism † | 0.000 | >4096 | 0.000 | 0.000 | 0.000 | 0.000 [0.000, 0.000] | 0.000 | 1.000 | 0.996 / — / 1.000 | 0.272 / — / 0.363 | 0.2341 / — / 0.3185 | 0.000 | — |
| GA crossover, tuned | 0.430 | >4096 | 0.121 | 0.030 | 0.830 | 0.100 [0.000, 0.879] | 0.240 | 0.500 | 0.815 / — / 0.818 | 0.143 / — / 0.155 | 0.1481 / — / 0.1474 | 0.130 | — |
| GA diffusion, tuned † | 0.450 | >4096 | 0.118 | 0.040 | 0.790 | 0.175 [0.001, 0.711] | 0.150 | 0.460 | 0.618 / — / 0.593 | 0.121 / — / 0.133 | 0.1221 / — / 0.1223 | 0.200 | — |

π(G) ∝ exp(-J(G)) over the DAGs, J the loss of the criterion with its price; its edge probabilities are exact. Weights: the distinct graphs the method evaluated within B, each weighted by exp(-J); its total variation to π is 1 minus the mass covered. Frequencies: the states the chains or members kept after the burn-in, samplers only. Final: the final population (chains, members or local minima).
Differences from π are absolute, edge by edge. A dataset where the exact minimum was not reached counts as B + 1 evaluations. The row of π gives its Brier score and the share of datasets where its graph of the edges above 1/2 + 1e-9 is the truth; π gives the truth itself a mean probability of 0.138.
The graph of the edges above 1/2 keeps an edge whose probability exceeds 1/2 by more than 1e-9: the two orientations of an edge the data cannot orient have probability 1/2 each up to rounding, so an edge within 1e-9 of 1/2 is left out.
Covered ≤ 0.1: the share of the runs whose mass of π covered is at most 0.1, over the same runs as the median and the quartiles, those that finished, [k] their number when it is smaller. The mass is often near 0 or near 1, and a median between the two describes few runs; covered ≥ 0.9 and covered ≤ 0.1 give the two groups. Covered ≥ 0.9 is a share of successes: a failed run counts as none, over every dataset with a reference, so that the two shares are over different runs when a run failed.
Gap between chains: the largest difference of an edge frequency between two chains (members of population MH) that kept states after the burn-in.
The final choice is the graph of the lowest loss among the distinct graphs the run evaluated, at most B. When k of them tie that loss, the loss cannot choose between them, and the choice is scored as a uniform pick among the k: it is the truth with chance 1/k when the truth is one of them, else 0, and its Hamming distance to the truth is the mean over the k. Ties: the share of the runs with k > 1.
Strictly: the k tied graphs are one graph and it is the truth, the strict share of successes beside the share with a tie as a uniform pick.
A share of successes counts a failed run as no success, over the datasets that have an exact reference; [k failed] counts such runs. Other cells are over the runs that finished, [k] their number when it is smaller.
†: the method reads the effect tests of the dataset (experiment_search.significant_effects), which are computed from its interventional regimes; the criterion of this setting reads regime 0 alone, so the method has information that the criterion does not use and the other methods do not get.

### E3, observational + γ=ln(m)/2, known targets, n=10: against the exact landscape, B=8192, 100 datasets

| method | reached the exact minimum | evaluations to reach it, median | final choice = truth, a tie as a uniform pick | final choice = truth, strictly | ties of the final choice | mass of π covered, median [quartiles] | covered ≥ 0.9 | covered ≤ 0.1 | largest difference from π over the edges, median: weights / frequencies / final | mean difference from π over the edges, mean: weights / frequencies / final | Brier against the truth: weights / frequencies / final | graph of the edges above 1/2 + 1e-9 = truth (weights) | largest gap between two chains, median |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| exact π | — | — | — | — | — | 1 | — | — | 0 | 0 | 0.0254 | 0.260 | — |
| MH uniform | 0.640 | 3387.5 | 0.130 | 0.020 | 0.910 | 0.784 [0.001, 0.940] | 0.330 | 0.320 | 0.097 / 0.702 / 0.724 | 0.064 / 0.137 / 0.140 | 0.0700 / 0.0832 / 0.0874 | 0.170 | 1.000 |
| MH locally balanced | 0.090 | >8192 | 0.018 | 0.010 | 0.530 | 0.000 [0.000, 0.000] | 0.020 | 0.920 | 1.000 / 0.980 / 0.994 | 0.187 / 0.234 / 0.221 | 0.1774 / 0.1411 / 0.1389 | 0.010 | 1.000 |
| population MH | 0.670 | 4886.5 | 0.130 | 0.020 | 0.880 | 0.694 [0.000, 0.903] | 0.270 | 0.300 | 0.077 / 0.630 / 0.624 | 0.054 / 0.160 / 0.153 | 0.0603 / 0.0852 / 0.0829 | 0.160 | 0.977 |
| MH T=0.3 | 0.470 | >8192 | 0.088 | 0.010 | 0.920 | 0.287 [0.000, 0.909] | 0.300 | 0.450 | 0.635 / 0.744 / 0.747 | 0.085 / 0.155 / 0.158 | 0.0860 / 0.0942 / 0.0978 | 0.120 | 1.000 |
| MH T=0.1 | 0.430 | >8192 | 0.092 | 0.010 | 0.900 | 0.068 [0.000, 0.885] | 0.190 | 0.500 | 0.807 / 0.750 / 0.750 | 0.097 / 0.166 / 0.170 | 0.0965 / 0.1017 / 0.1046 | 0.120 | 1.000 |
| GA crossover | 0.010 | >8192 | 0.000 | 0.000 | 0.160 | 0.000 [0.000, 0.000] | 0.000 | 0.990 | 1.000 / — / 1.000 | 0.262 / — / 0.266 | 0.2519 / — / 0.2510 | 0.000 | — |
| GA crossover, repair | 0.320 | >8192 | 0.047 | 0.000 | 0.840 | 0.000 [0.000, 0.707] | 0.140 | 0.660 | 0.997 / — / 0.999 | 0.135 / — / 0.141 | 0.1325 / — / 0.1334 | 0.060 | — |
| GA diffusion † | 0.050 | >8192 | 0.000 | 0.000 | 0.220 | 0.000 [0.000, 0.000] | 0.000 | 0.990 | 1.000 / — / 1.000 | 0.217 / — / 0.220 | 0.2066 / — / 0.2066 | 0.000 | — |
| GA diffusion, repair † | 0.090 | >8192 | 0.000 | 0.000 | 0.140 | 0.000 [0.000, 0.000] | 0.000 | 0.950 | 0.997 / — / 0.998 | 0.164 / — / 0.166 | 0.1534 / — / 0.1498 | 0.000 | — |
| greedy, restarts | 0.160 | >8192 | 0.026 | 0.000 | 0.960 | 0.000 [0.000, 0.015] | 0.000 | 0.800 | 0.991 / — / 0.800 | 0.130 / — / 0.205 | 0.1211 / — / 0.1209 | 0.020 | — |
| GA crossover, copies kept | 0.000 | >8192 | 0.000 | 0.000 | 0.080 | 0.000 [0.000, 0.000] | 0.000 | 1.000 | 1.000 / — / 1.000 | 0.262 / — / 0.264 | 0.2536 / — / 0.2591 | 0.000 | — |
| GA diffusion, no elitism † | 0.000 | >8192 | 0.000 | 0.000 | 0.000 | 0.000 [0.000, 0.000] | 0.000 | 1.000 | 1.000 / — / 1.000 | 0.307 / — / 0.355 | 0.2843 / — / 0.3374 | 0.000 | — |
| GA crossover, tuned | 0.320 | >8192 | 0.047 | 0.000 | 0.840 | 0.000 [0.000, 0.707] | 0.140 | 0.660 | 0.997 / — / 0.999 | 0.135 / — / 0.141 | 0.1325 / — / 0.1334 | 0.060 | — |
| GA diffusion, tuned † | 0.360 | >8192 | 0.061 | 0.010 | 0.770 | 0.003 [0.000, 0.418] | 0.030 | 0.620 | 0.988 / — / 0.988 | 0.123 / — / 0.129 | 0.1194 / — / 0.1195 | 0.110 | — |

π(G) ∝ exp(-J(G)) over the DAGs, J the loss of the criterion with its price; its edge probabilities are exact. Weights: the distinct graphs the method evaluated within B, each weighted by exp(-J); its total variation to π is 1 minus the mass covered. Frequencies: the states the chains or members kept after the burn-in, samplers only. Final: the final population (chains, members or local minima).
Differences from π are absolute, edge by edge. A dataset where the exact minimum was not reached counts as B + 1 evaluations. The row of π gives its Brier score and the share of datasets where its graph of the edges above 1/2 + 1e-9 is the truth; π gives the truth itself a mean probability of 0.106.
The graph of the edges above 1/2 keeps an edge whose probability exceeds 1/2 by more than 1e-9: the two orientations of an edge the data cannot orient have probability 1/2 each up to rounding, so an edge within 1e-9 of 1/2 is left out.
Covered ≤ 0.1: the share of the runs whose mass of π covered is at most 0.1, over the same runs as the median and the quartiles, those that finished, [k] their number when it is smaller. The mass is often near 0 or near 1, and a median between the two describes few runs; covered ≥ 0.9 and covered ≤ 0.1 give the two groups. Covered ≥ 0.9 is a share of successes: a failed run counts as none, over every dataset with a reference, so that the two shares are over different runs when a run failed.
Gap between chains: the largest difference of an edge frequency between two chains (members of population MH) that kept states after the burn-in.
The final choice is the graph of the lowest loss among the distinct graphs the run evaluated, at most B. When k of them tie that loss, the loss cannot choose between them, and the choice is scored as a uniform pick among the k: it is the truth with chance 1/k when the truth is one of them, else 0, and its Hamming distance to the truth is the mean over the k. Ties: the share of the runs with k > 1.
Strictly: the k tied graphs are one graph and it is the truth, the strict share of successes beside the share with a tie as a uniform pick.
A share of successes counts a failed run as no success, over the datasets that have an exact reference; [k failed] counts such runs. Other cells are over the runs that finished, [k] their number when it is smaller.
†: the method reads the effect tests of the dataset (experiment_search.significant_effects), which are computed from its interventional regimes; the criterion of this setting reads regime 0 alone, so the method has information that the criterion does not use and the other methods do not get.

### E3, observational + γ=ln(m)/2, known targets: MH against the optimisers, reaching the exact minimum (McNemar) and the mass of π covered (Wilcoxon)

| size | pair | reached: first / second | only first : only second | McNemar p | mass covered, median: first / second | covers more: first : second | Wilcoxon p |
|---|---|---|---|---|---|---|---|
| n=5 | MH uniform against GA crossover, tuned | 1.00 / 0.69 | 31:0 | <1e-4 | 0.997 / 0.721 | 100:0 (ranks 5050:0) | <1e-4 (normal) |
| n=5 | MH uniform against GA diffusion, tuned † | 1.00 / 0.93 | 7:0 | 0.016 | 0.997 / 0.968 | 90:10 (ranks 4853:197) | <1e-4 (normal) |
| n=5 | MH uniform against greedy, restarts | 1.00 / 0.78 | 22:0 | <1e-4 | 0.997 / 0.740 | 98:2 (ranks 5006:44) | <1e-4 (normal) |
| n=5 | population MH against GA crossover, tuned | 0.99 / 0.69 | 31:1 | <1e-4 | 0.998 / 0.721 | 100:0 (ranks 5050:0) | <1e-4 (normal) |
| n=5 | population MH against GA diffusion, tuned † | 0.99 / 0.93 | 7:1 | 0.07 | 0.998 / 0.968 | 95:5 (ranks 4856:194) | <1e-4 (normal) |
| n=5 | population MH against greedy, restarts | 0.99 / 0.78 | 21:0 | <1e-4 | 0.998 / 0.740 | 99:1 (ranks 5038:12) | <1e-4 (normal) |
| n=8 | MH uniform against GA crossover, tuned | 0.66 / 0.43 | 28:5 | <1e-4 | 0.899 / 0.100 | 81:19 (ranks 4354:696) | <1e-4 (normal) |
| n=8 | MH uniform against GA diffusion, tuned † | 0.66 / 0.45 | 29:8 | 0.00075 | 0.899 / 0.175 | 82:18 (ranks 4114:936) | <1e-4 (normal) |
| n=8 | MH uniform against greedy, restarts | 0.66 / 0.29 | 39:2 | <1e-4 | 0.899 / 0.003 | 93:7 (ranks 4778:272) | <1e-4 (normal) |
| n=8 | population MH against GA crossover, tuned | 0.72 / 0.43 | 33:4 | <1e-4 | 0.873 / 0.100 | 77:23 (ranks 4339:711) | <1e-4 (normal) |
| n=8 | population MH against GA diffusion, tuned † | 0.72 / 0.45 | 32:5 | <1e-4 | 0.873 / 0.175 | 84:16 (ranks 4418:632) | <1e-4 (normal) |
| n=8 | population MH against greedy, restarts | 0.72 / 0.29 | 45:2 | <1e-4 | 0.873 / 0.003 | 96:4 (ranks 4854:196) | <1e-4 (normal) |
| n=10 | MH uniform against GA crossover, tuned | 0.64 / 0.32 | 38:6 | <1e-4 | 0.784 / 0.000 | 84:16 (ranks 4426:624) | <1e-4 (normal) |
| n=10 | MH uniform against GA diffusion, tuned † | 0.64 / 0.36 | 36:8 | <1e-4 | 0.784 / 0.003 | 87:13 (ranks 4294:756) | <1e-4 (normal) |
| n=10 | MH uniform against greedy, restarts | 0.64 / 0.16 | 48:0 | <1e-4 | 0.784 / 0.000 | 92:8 (ranks 4624:426) | <1e-4 (normal) |
| n=10 | population MH against GA crossover, tuned | 0.67 / 0.32 | 39:4 | <1e-4 | 0.694 / 0.000 | 75:25 (ranks 4269:781) | <1e-4 (normal) |
| n=10 | population MH against GA diffusion, tuned † | 0.67 / 0.36 | 37:6 | <1e-4 | 0.694 / 0.003 | 83:17 (ranks 4287:763) | <1e-4 (normal) |
| n=10 | population MH against greedy, restarts | 0.67 / 0.16 | 51:0 | <1e-4 | 0.694 / 0.000 | 97:3 (ranks 4906:144) | <1e-4 (normal) |

Paired by dataset, on the datasets with an exact reference. McNemar: a failed run is a miss, [a / b failed] counts them; Wilcoxon: the datasets where both ran, [k] their number when it is smaller, n/a (no pairs) where there is none, on the logarithm of the mass, which a mass that rounds to 0 keeps. Covers more: the pairs in which the first covers more : the second does, by the logarithms the test reads, equal pairs left out as by the test. p-values are two-sided, not corrected for the number of comparisons; McNemar's is exact.
Wilcoxon signed-rank: equal pairs are dropped first; p from the exact distribution of the statistic (exact) when no two absolute differences are equal and at most 50 pairs differ, otherwise from its normal approximation with the correction for ties (normal).
Ranks x:y beside the counts a:b of the pairs in which each side is ahead: the sums of the ranks of the absolute differences over those pairs, in the same order, equal pairs left out and equal differences given their mean rank. The signed-rank test reads the ranks, not the counts: a side can be ahead in more pairs and behind by the sums of ranks, and the test then leans to the side of the larger sum.
†: the method reads the effect tests of the dataset (experiment_search.significant_effects), which are computed from its interventional regimes; the criterion of this setting reads regime 0 alone, so the method has information that the criterion does not use and the other methods do not get.

### E3, observational + γ=ln(m)/2, known targets: calibration against the truth, the estimate by weights against that by frequencies, and the diversity of the final population, paired by dataset (Wilcoxon)

| size | measure | pair | first / second | lower (diversity: higher): first : second | Wilcoxon p |
|---|---|---|---|---|---|
| n=5 | Brier against the truth, mean | MH uniform (frequencies) against GA crossover, tuned (final population) | 0.2222 / 0.2755 | 67:33 (ranks 3646:1404) | 0.00012 (normal) |
| n=5 | Brier against the truth, mean | MH uniform (frequencies) against GA diffusion, tuned † (final population) | 0.2222 / 0.2247 | 53:47 (ranks 2628:2422) | 0.72 (normal) |
| n=5 | Brier against the truth, mean | MH uniform (frequencies) against greedy, restarts (final population) | 0.2222 / 0.2304 | 66:34 (ranks 2995:2055) | 0.11 (normal) |
| n=5 | Brier against the truth, mean | MH uniform (weights) against GA crossover, tuned (final population) | 0.2263 / 0.2755 | 69:31 (ranks 3635:1415) | 0.00014 (normal) |
| n=5 | Brier against the truth, mean | MH uniform (weights) against GA diffusion, tuned † (final population) | 0.2263 / 0.2247 | 51:49 (ranks 2448:2602) | 0.79 (normal) |
| n=5 | Brier against the truth, mean | MH uniform (weights) against greedy, restarts (final population) | 0.2263 / 0.2304 | 62:38 (ranks 2817:2233) | 0.32 (normal) |
| n=5 | Brier against the truth, mean | MH uniform (frequencies) against MH T=0.3 (frequencies) | 0.2222 / 0.2494 | 71:29 (ranks 3659:1391) | <1e-4 (normal) |
| n=5 | Brier against the truth, mean | MH uniform (frequencies) against MH T=0.1 (frequencies) | 0.2222 / 0.2476 | 65:35 (ranks 3430:1620) | 0.0019 (normal) |
| n=5 | largest difference from π over the edges, median | MH uniform: weights against frequencies | 0.002 / 0.065 | 99:1 (ranks 5048:2) | <1e-4 (normal) |
| n=5 | largest difference from π over the edges, median | MH locally balanced: weights against frequencies | 0.023 / 0.443 | 95:5 (ranks 4965:85) | <1e-4 (normal) |
| n=5 | largest difference from π over the edges, median | population MH: weights against frequencies | 0.001 / 0.168 | 98:2 (ranks 5038:12) | <1e-4 (normal) |
| n=5 | largest difference from π over the edges, median | MH T=0.3: weights against frequencies | 0.035 / 0.335 | 97:3 (ranks 4999:51) | <1e-4 (normal) |
| n=5 | largest difference from π over the edges, median | MH T=0.1: weights against frequencies | 0.061 / 0.396 | 91:9 (ranks 4805:245) | <1e-4 (normal) |
| n=5 | edges in which two members of the final population differ, median | MH uniform against GA crossover, tuned | 5.58 / 5.27 | 48:52 (ranks 2352:2698) | 0.55 (normal) |
| n=5 | edges in which two members of the final population differ, median | MH uniform against GA diffusion, tuned † | 5.58 / 5.64 | 43:57 (ranks 2117:2933) | 0.16 (normal) |
| n=5 | edges in which two members of the final population differ, median | population MH against GA crossover, tuned | 6.09 / 5.27 | 57:43 (ranks 2927:2123) | 0.17 (normal) |
| n=5 | edges in which two members of the final population differ, median | population MH against GA diffusion, tuned † | 6.09 / 5.64 | 54:46 (ranks 2651:2399) | 0.66 (normal) |
| n=8 | Brier against the truth, mean | MH uniform (frequencies) against GA crossover, tuned (final population) | 0.1062 / 0.1474 | 59:41 (ranks 3441:1609) | 0.0016 (normal) |
| n=8 | Brier against the truth, mean | MH uniform (frequencies) against GA diffusion, tuned † (final population) | 0.1062 / 0.1223 | 48:52 (ranks 2776:2274) | 0.39 (normal) |
| n=8 | Brier against the truth, mean | MH uniform (frequencies) against greedy, restarts (final population) | 0.1062 / 0.1388 | 78:22 (ranks 4037:1013) | <1e-4 (normal) |
| n=8 | Brier against the truth, mean | MH uniform (weights) against GA crossover, tuned (final population) | 0.0918 / 0.1474 | 73:27 (ranks 3915:1135) | <1e-4 (normal) |
| n=8 | Brier against the truth, mean | MH uniform (weights) against GA diffusion, tuned † (final population) | 0.0918 / 0.1223 | 65:35 (ranks 3399:1651) | 0.0027 (normal) |
| n=8 | Brier against the truth, mean | MH uniform (weights) against greedy, restarts (final population) | 0.0918 / 0.1388 | 75:25 (ranks 4026:1024) | <1e-4 (normal) |
| n=8 | Brier against the truth, mean | MH uniform (frequencies) against MH T=0.3 (frequencies) | 0.1062 / 0.1208 | 69:31 (ranks 3817:1233) | <1e-4 (normal) |
| n=8 | Brier against the truth, mean | MH uniform (frequencies) against MH T=0.1 (frequencies) | 0.1062 / 0.1236 | 72:28 (ranks 3834:1216) | <1e-4 (normal) |
| n=8 | largest difference from π over the edges, median | MH uniform: weights against frequencies | 0.058 / 0.563 | 79:21 (ranks 4524:526) | <1e-4 (normal) |
| n=8 | largest difference from π over the edges, median | MH locally balanced: weights against frequencies | 0.949 / 0.848 | 51:49 (ranks 3063:1987) | 0.064 (normal) |
| n=8 | largest difference from π over the edges, median | population MH: weights against frequencies | 0.065 / 0.593 | 77:23 (ranks 4584:466) | <1e-4 (normal) |
| n=8 | largest difference from π over the edges, median | MH T=0.3: weights against frequencies | 0.633 / 0.736 | 62:38 (ranks 3682:1368) | <1e-4 (normal) |
| n=8 | largest difference from π over the edges, median | MH T=0.1: weights against frequencies | 0.744 / 0.745 | 54:45 (ranks 3128:1822) | 0.023 (normal) |
| n=8 | edges in which two members of the final population differ, median | MH uniform against GA crossover, tuned | 12.83 / 4.31 | 94:6 (ranks 4998.5:51.5) | <1e-4 (normal) |
| n=8 | edges in which two members of the final population differ, median | MH uniform against GA diffusion, tuned † | 12.83 / 4.13 | 93:7 (ranks 5000:50) | <1e-4 (normal) |
| n=8 | edges in which two members of the final population differ, median | population MH against GA crossover, tuned | 14.36 / 4.31 | 97:3 (ranks 5035:15) | <1e-4 (normal) |
| n=8 | edges in which two members of the final population differ, median | population MH against GA diffusion, tuned † | 14.36 / 4.13 | 98:2 (ranks 5041:9) | <1e-4 (normal) |
| n=10 | Brier against the truth, mean | MH uniform (frequencies) against GA crossover, tuned (final population) | 0.0832 / 0.1334 | 69:31 (ranks 3944:1106) | <1e-4 (normal) |
| n=10 | Brier against the truth, mean | MH uniform (frequencies) against GA diffusion, tuned † (final population) | 0.0832 / 0.1195 | 60:40 (ranks 3405:1645) | 0.0025 (normal) |
| n=10 | Brier against the truth, mean | MH uniform (frequencies) against greedy, restarts (final population) | 0.0832 / 0.1209 | 88:12 (ranks 4693:357) | <1e-4 (normal) |
| n=10 | Brier against the truth, mean | MH uniform (weights) against GA crossover, tuned (final population) | 0.0700 / 0.1334 | 79:21 (ranks 4258:792) | <1e-4 (normal) |
| n=10 | Brier against the truth, mean | MH uniform (weights) against GA diffusion, tuned † (final population) | 0.0700 / 0.1195 | 68:32 (ranks 3877:1173) | <1e-4 (normal) |
| n=10 | Brier against the truth, mean | MH uniform (weights) against greedy, restarts (final population) | 0.0700 / 0.1209 | 84:16 (ranks 4444:606) | <1e-4 (normal) |
| n=10 | Brier against the truth, mean | MH uniform (frequencies) against MH T=0.3 (frequencies) | 0.0832 / 0.0942 | 68:32 (ranks 3644:1406) | 0.00012 (normal) |
| n=10 | Brier against the truth, mean | MH uniform (frequencies) against MH T=0.1 (frequencies) | 0.0832 / 0.1017 | 76:24 (ranks 4107:943) | <1e-4 (normal) |
| n=10 | largest difference from π over the edges, median | MH uniform: weights against frequencies | 0.097 / 0.702 | 71:28 (ranks 4089:861) | <1e-4 (normal) |
| n=10 | largest difference from π over the edges, median | MH locally balanced: weights against frequencies | 1.000 / 0.980 | 29:69 (ranks 1443:3408) | 0.0005 (normal) |
| n=10 | largest difference from π over the edges, median | population MH: weights against frequencies | 0.077 / 0.630 | 67:33 (ranks 4397:653) | <1e-4 (normal) |
| n=10 | largest difference from π over the edges, median | MH T=0.3: weights against frequencies | 0.635 / 0.744 | 55:42 (ranks 3307:1446) | 0.00081 (normal) |
| n=10 | largest difference from π over the edges, median | MH T=0.1: weights against frequencies | 0.807 / 0.750 | 55:43 (ranks 3277:1574) | 0.0025 (normal) |
| n=10 | edges in which two members of the final population differ, median | MH uniform against GA crossover, tuned | 17.33 / 4.22 | 95:5 (ranks 5020:30) | <1e-4 (normal) |
| n=10 | edges in which two members of the final population differ, median | MH uniform against GA diffusion, tuned † | 17.33 / 4.12 | 96:4 (ranks 5022:28) | <1e-4 (normal) |
| n=10 | edges in which two members of the final population differ, median | population MH against GA crossover, tuned | 19.55 / 4.22 | 100:0 (ranks 5050:0) | <1e-4 (normal) |
| n=10 | edges in which two members of the final population differ, median | population MH against GA diffusion, tuned † | 19.55 / 4.12 | 100:0 (ranks 5050:0) | <1e-4 (normal) |

Paired by dataset, on the datasets with an exact reference on which both runs finished and both values exist, [k] their number when it is smaller, n/a (no pairs) where there is none; a cell gives the mean or the median of each side over those pairs. Lower (diversity: higher): the pairs in which the first is lower : the second is, for the diversity in which the first is higher : the second is, equal pairs left out as by the test. p-values are two-sided, not corrected for the number of comparisons.
Brier against the truth, per dataset: the mean over the ordered pairs of nodes of (estimated probability of the edge - 1 where the true graph has it, else 0)². Frequencies: the states the chains or members kept after the burn-in; weights: the distinct graphs the method evaluated within B, each weighted by exp(-J); final population: its chains, members or local minima at the end of the run. The largest difference from π, per dataset: the largest absolute difference over the edges between the estimate and the edge probabilities of π, by the weights and by the frequencies of one run, for every sampler of the part (MH and population MH, whose states are samples of π).
Diversity, per dataset: the mean over the pairs of members of the final population, the one the run ended with, of the number of edges in which they differ, a reversed edge counted twice. A run stops in the round in which it reaches B, so for a run that reached B it is the population read at B. A run that the cap on proposals stopped before B has none there, and the table of the diversity after k evaluations leaves it out at B. Here, for MH and population MH, whose every chain or member had its turn in such a run, its diversity is rebuilt from the edge frequencies of its final population (those of the estimate 'final') and the number of chains or members. A genetic algorithm keeps up to P distinct members, and how many it kept is not stored, so its run that the cap stopped before B enters neither the median nor the pairs, [k].
Wilcoxon signed-rank: equal pairs are dropped first; p from the exact distribution of the statistic (exact) when no two absolute differences are equal and at most 50 pairs differ, otherwise from its normal approximation with the correction for ties (normal).
Ranks x:y beside the counts a:b of the pairs in which each side is ahead: the sums of the ranks of the absolute differences over those pairs, in the same order, equal pairs left out and equal differences given their mean rank. The signed-rank test reads the ranks, not the counts: a side can be ahead in more pairs and behind by the sums of ranks, and the test then leans to the side of the larger sum.
†: the method reads the effect tests of the dataset (experiment_search.significant_effects), which are computed from its interventional regimes; the criterion of this setting reads regime 0 alone, so the method has information that the criterion does not use and the other methods do not get.

### E3, pooled + γ=ln(m)/2, known targets: the exact minimum is reached within the budget (share)

| method | n=5 | n=8 | n=10 |
|---|---|---|---|
| MH uniform | 1.000 | 1.000 | 1.000 |
| MH locally balanced | 0.700 | 0.210 | 0.050 |
| population MH | 1.000 | 1.000 | 1.000 |
| MH T=0.3 | 1.000 | 0.950 | 0.980 |
| MH T=0.1 | 1.000 | 0.950 | 0.950 |
| GA crossover | 0.770 | 0.060 | 0.010 |
| GA crossover, repair | 1.000 | 1.000 | 0.980 |
| GA diffusion | 1.000 | 0.910 | 0.620 |
| GA diffusion, repair | 1.000 | 1.000 | 0.200 |
| greedy, restarts | 1.000 | 0.980 | 0.940 |
| GA crossover, copies kept | 0.570 | 0.050 | 0.020 |
| GA diffusion, no elitism | 0.990 | 0.000 | 0.000 |
| GA crossover, tuned | 1.000 | 0.990 | 0.980 |
| GA diffusion, tuned | 1.000 | 0.990 | 1.000 |

Budgets: n=5: B=1024, 100 datasets, n=8: B=4096, 100 datasets, n=10: B=8192, 100 datasets.
The exact minimum is the least loss of the criterion with its price over every DAG, from its table of local scores.
A share of successes counts a failed run as no success, over the datasets that have an exact reference; [k failed] counts such runs. Other cells are over the runs that finished, [k] their number when it is smaller.

### E3, pooled + γ=ln(m)/2, known targets: evaluations to the first hit of the exact minimum, median [fewer evaluations: the method : MH uniform (ranks), Wilcoxon p against MH uniform]

| method | n=5 | n=8 | n=10 |
|---|---|---|---|
| MH uniform | 119 | 647.5 | 1378.5 |
| MH locally balanced | 316.5 [0:100 (ranks 0:5050), p=<1e-4 (normal)] | >4096 [0:100 (ranks 0:5050), p=<1e-4 (normal)] | >8192 [0:100 (ranks 0:5050), p=<1e-4 (normal)] |
| population MH | 197.5 [11:89 (ranks 241:4809), p=<1e-4 (normal)] | 1130 [6:94 (ranks 52:4998), p=<1e-4 (normal)] | 2267.5 [5:95 (ranks 242:4808), p=<1e-4 (normal)] |
| MH T=0.3 | 119 [32:18 (ranks 824.5:450.5), p=0.07 (normal)] | 632.5 [60:38 (ranks 3051:1800), p=0.027 (normal)] | 1312.5 [60:40 (ranks 3016:2034), p=0.091 (normal)] |
| MH T=0.1 | 119 [36:23 (ranks 1131.5:638.5), p=0.062 (normal)] | 647.5 [64:36 (ranks 3013.5:2036.5), p=0.093 (normal)] | 1323.5 [55:45 (ranks 2695.5:2354.5), p=0.56 (normal)] |
| GA crossover | 312 [4:96 (ranks 25:5025), p=<1e-4 (normal)] | >4096 [3:97 (ranks 11:5039), p=<1e-4 (normal)] | >8192 [0:100 (ranks 0:5050), p=<1e-4 (normal)] |
| GA crossover, repair | 331 [3:97 (ranks 14:5036), p=<1e-4 (normal)] | 1273 [4:96 (ranks 31:5019), p=<1e-4 (normal)] | 2040 [9:91 (ranks 227.5:4822.5), p=<1e-4 (normal)] |
| GA diffusion | 146.5 [38:62 (ranks 1360.5:3689.5), p=<1e-4 (normal)] | 1926 [2:98 (ranks 31:5019), p=<1e-4 (normal)] | 6763 [1:99 (ranks 8:5042), p=<1e-4 (normal)] |
| GA diffusion, repair | 180.5 [23:77 (ranks 503.5:4546.5), p=<1e-4 (normal)] | 1921 [0:100 (ranks 0:5050), p=<1e-4 (normal)] | >8192 [0:100 (ranks 0:5050), p=<1e-4 (normal)] |
| greedy, restarts | 133 [38:62 (ranks 1661.5:3388.5), p=0.003 (normal)] | 628.5 [46:54 (ranks 2062.5:2987.5), p=0.11 (normal)] | 1526 [43:57 (ranks 1752:3298), p=0.0079 (normal)] |
| GA crossover, copies kept | 274.5 [4:96 (ranks 30:5020), p=<1e-4 (normal)] | >4096 [3:97 (ranks 7:5043), p=<1e-4 (normal)] | >8192 [1:99 (ranks 2:5048), p=<1e-4 (normal)] |
| GA diffusion, no elitism | 179.5 [28:72 (ranks 811:4239), p=<1e-4 (normal)] | >4096 [0:100 (ranks 0:5050), p=<1e-4 (normal)] | >8192 [0:100 (ranks 0:5050), p=<1e-4 (normal)] |
| GA crossover, tuned | 331 [3:97 (ranks 14:5036), p=<1e-4 (normal)] | 1855.5 [0:100 (ranks 0:5050), p=<1e-4 (normal)] | 2040 [9:91 (ranks 227.5:4822.5), p=<1e-4 (normal)] |
| GA diffusion, tuned | 146.5 [38:62 (ranks 1360.5:3689.5), p=<1e-4 (normal)] | 817 [31:69 (ranks 1202.5:3847.5), p=<1e-4 (normal)] | 1789.5 [25:75 (ranks 893:4157), p=<1e-4 (normal)] |

Budgets: n=5: B=1024, 100 datasets, n=8: B=4096, 100 datasets, n=10: B=8192, 100 datasets.
A dataset where the exact minimum was not reached counts as B + 1 evaluations. The median is over the runs that finished, [k] their number when it is smaller; the test pairs the datasets where both the method and MH uniform ran, "k pairs" their number when it is smaller than the runs behind the median. Fewer evaluations: the pairs in which the method needed fewer : MH uniform did. Pairs where both count B + 1 are equal and drop out of the counts and of the test, as do other equal pairs.
Wilcoxon signed-rank: equal pairs are dropped first; p from the exact distribution of the statistic (exact) when no two absolute differences are equal and at most 50 pairs differ, otherwise from its normal approximation with the correction for ties (normal).
Ranks x:y beside the counts a:b of the pairs in which each side is ahead: the sums of the ranks of the absolute differences over those pairs, in the same order, equal pairs left out and equal differences given their mean rank. The signed-rank test reads the ranks, not the counts: a side can be ahead in more pairs and behind by the sums of ranks, and the test then leans to the side of the larger sum.

### E3, pooled + γ=ln(m)/2, known targets: local computations up to the first hit, median over the datasets with a hit [their number]

| method | n=5 | n=8 | n=10 |
|---|---|---|---|
| MH uniform | 59 [100] | 302 [100] | 598 [100] |
| MH locally balanced | 63 [70] | 278 [21] | 473 [5] |
| population MH | 71 [100] | 434 [100] | 948.5 [100] |
| MH T=0.3 | 59 [100] | 290 [95] | 585.5 [98] |
| MH T=0.1 | 59 [100] | 289 [95] | 576 [95] |
| GA crossover | 70 [77] | 310 [6] | 559 [1] |
| GA crossover, repair | 74 [100] | 445.5 [100] | 947 [98] |
| GA diffusion | 55 [100] | 381 [91] | 1146 [62] |
| GA diffusion, repair | 67.5 [100] | 548.5 [100] | 1851.5 [20] |
| greedy, restarts | 43 [100] | 126 [98] | 221 [94] |
| GA crossover, copies kept | 68 [57] | 299 [5] | 627.5 [2] |
| GA diffusion, no elitism | 57 [99] | n/a | n/a |
| GA crossover, tuned | 74 [100] | 549 [99] | 947 [98] |
| GA diffusion, tuned | 55 [100] | 314 [99] | 753 [100] |

Budgets: n=5: B=1024, 100 datasets, n=8: B=4096, 100 datasets, n=10: B=8192, 100 datasets.
Local computations are fits and instability evaluations (DagScorer.computation_count) of the method's own scorer.

### E3, pooled + γ=ln(m)/2, known targets: the final choice (the lowest loss among the graphs the run evaluated, at most B) is the truth: a tie among k graphs scored as a uniform pick, strictly, and against MH uniform

| method | n=5: a tie as a uniform pick | n=5: strictly | n=5: against MH uniform | n=8: a tie as a uniform pick | n=8: strictly | n=8: against MH uniform | n=10: a tie as a uniform pick | n=10: strictly | n=10: against MH uniform |
|---|---|---|---|---|---|---|---|---|---|
| MH uniform | 0.990 | 0.990 | — | 0.990 | 0.990 | — | 0.990 | 0.990 | — |
| MH locally balanced | 0.690 | 0.690 | 0:30 p=<1e-4 | 0.200 | 0.200 | 0:79 p=<1e-4 | 0.050 | 0.050 | 0:94 p=<1e-4 |
| population MH | 0.990 | 0.990 | 0:0 p=1 | 0.990 | 0.990 | 0:0 p=1 | 0.990 | 0.990 | 0:0 p=1 |
| MH T=0.3 | 0.990 | 0.990 | 0:0 p=1 | 0.940 | 0.940 | 0:5 p=0.062 | 0.970 | 0.970 | 0:2 p=0.5 |
| MH T=0.1 | 0.990 | 0.990 | 0:0 p=1 | 0.940 | 0.940 | 0:5 p=0.062 | 0.940 | 0.940 | 0:5 p=0.062 |
| GA crossover | 0.760 | 0.760 | 0:23 p=<1e-4 | 0.060 | 0.060 | 0:93 p=<1e-4 | 0.010 | 0.010 | 0:98 p=<1e-4 |
| GA crossover, repair | 0.990 | 0.990 | 0:0 p=1 | 0.990 | 0.990 | 0:0 p=1 | 0.970 | 0.970 | 0:2 p=0.5 |
| GA diffusion | 0.990 | 0.990 | 0:0 p=1 | 0.900 | 0.900 | 0:9 p=0.0039 | 0.630 | 0.630 | 1:37 p=<1e-4 |
| GA diffusion, repair | 0.990 | 0.990 | 0:0 p=1 | 0.990 | 0.990 | 0:0 p=1 | 0.200 | 0.200 | 0:79 p=<1e-4 |
| greedy, restarts | 0.990 | 0.990 | 0:0 p=1 | 0.970 | 0.970 | 0:2 p=0.5 | 0.930 | 0.930 | 0:6 p=0.031 |
| GA crossover, copies kept | 0.560 | 0.560 | 0:43 p=<1e-4 | 0.050 | 0.050 | 0:94 p=<1e-4 | 0.020 | 0.020 | 0:97 p=<1e-4 |
| GA diffusion, no elitism | 0.980 | 0.980 | 0:1 p=1 | 0.000 | 0.000 | 0:99 p=<1e-4 | 0.000 | 0.000 | 0:99 p=<1e-4 |
| GA crossover, tuned | 0.990 | 0.990 | 0:0 p=1 | 0.980 | 0.980 | 0:1 p=1 | 0.970 | 0.970 | 0:2 p=0.5 |
| GA diffusion, tuned | 0.990 | 0.990 | 0:0 p=1 | 0.980 | 0.980 | 0:1 p=1 | 0.990 | 0.990 | 0:0 p=1 |

Budgets: n=5: B=1024, 100 datasets, n=8: B=4096, 100 datasets, n=10: B=8192, 100 datasets.
The final choice is the graph of the lowest loss among the distinct graphs the run evaluated, at most B. When k of them tie that loss, the loss cannot choose between them, and the choice is scored as a uniform pick among the k: it is the truth with chance 1/k when the truth is one of them, else 0, and its Hamming distance to the truth is the mean over the k. Ties: the share of the runs with k > 1.
Strictly: the k tied graphs are one graph and it is the truth, the strict share of successes beside the share with a tie as a uniform pick.
Against MH uniform: where both successes are 0 or 1 on every dataset with an exact reference, McNemar, a:b = datasets where only the method's choice is the truth : only that of MH uniform is, a failed run a miss, [a / b failed] the failed runs of each side; otherwise a success is fractional on some dataset, and the cell is the mean success of the method vs MH uniform, the pairs in which the method's success is higher : that of MH uniform (ranks) and the signed-rank test on the datasets where both finished, [k] their number when it is smaller. p-values are two-sided and not corrected for the number of comparisons.
Wilcoxon signed-rank: equal pairs are dropped first; p from the exact distribution of the statistic (exact) when no two absolute differences are equal and at most 50 pairs differ, otherwise from its normal approximation with the correction for ties (normal).
Ranks x:y beside the counts a:b of the pairs in which each side is ahead: the sums of the ranks of the absolute differences over those pairs, in the same order, equal pairs left out and equal differences given their mean rank. The signed-rank test reads the ranks, not the counts: a side can be ahead in more pairs and behind by the sums of ranks, and the test then leans to the side of the larger sum.
A share of successes counts a failed run as no success, over the datasets that have an exact reference; [k failed] counts such runs. Other cells are over the runs that finished, [k] their number when it is smaller.

### E3, pooled + γ=ln(m)/2, known targets: structural Hamming distance of the final choice to the truth, mean, a tie among k graphs scored as a uniform pick

| method | n=5 | n=8 | n=10 |
|---|---|---|---|
| MH uniform | 0.01 | 0.01 | 0.01 |
| MH locally balanced | 0.56 | 5.01 | 10.48 |
| population MH | 0.01 | 0.01 | 0.01 |
| MH T=0.3 | 0.01 | 0.24 | 0.06 |
| MH T=0.1 | 0.01 | 0.32 | 0.26 |
| GA crossover | 0.53 | 7.11 | 13.42 |
| GA crossover, repair | 0.01 | 0.01 | 0.05 |
| GA diffusion | 0.01 | 0.37 | 1.27 |
| GA diffusion, repair | 0.01 | 0.01 | 1.14 |
| greedy, restarts | 0.01 | 0.07 | 0.33 |
| GA crossover, copies kept | 0.92 | 6.90 | 13.71 |
| GA diffusion, no elitism | 0.02 | 11.19 | 21.33 |
| GA crossover, tuned | 0.01 | 0.04 | 0.05 |
| GA diffusion, tuned | 0.01 | 0.04 | 0.01 |

Budgets: n=5: B=1024, 100 datasets, n=8: B=4096, 100 datasets, n=10: B=8192, 100 datasets.
The final choice is the graph of the lowest loss among the distinct graphs the run evaluated, at most B. When k of them tie that loss, the loss cannot choose between them, and the choice is scored as a uniform pick among the k: it is the truth with chance 1/k when the truth is one of them, else 0, and its Hamming distance to the truth is the mean over the k. Ties: the share of the runs with k > 1.
A share of successes counts a failed run as no success, over the datasets that have an exact reference; [k failed] counts such runs. Other cells are over the runs that finished, [k] their number when it is smaller.

### E3, pooled + γ=ln(m)/2, known targets: the final choice is a tie: share of the runs in which k > 1 distinct evaluated graphs share the lowest loss

| method | n=5 | n=8 | n=10 |
|---|---|---|---|
| MH uniform | 0.000 | 0.000 | 0.000 |
| MH locally balanced | 0.000 | 0.000 | 0.000 |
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

### E3, pooled + γ=ln(m)/2, known targets: calibration of the sampled edge frequencies against the true edges, Brier / expected calibration error

| method | n=5 | n=8 | n=10 |
|---|---|---|---|
| MH uniform | 0.0025 / 0.0088 | 0.0036 / 0.0138 | 0.0042 / 0.0153 |
| MH locally balanced | 0.1356 / 0.0752 | 0.1171 / 0.0808 | 0.1167 / 0.0945 |
| population MH | 0.0046 / 0.0195 | 0.0050 / 0.0231 | 0.0043 / 0.0244 |
| MH T=0.3 | 0.0115 / 0.0178 | 0.0186 / 0.0335 | 0.0125 / 0.0307 |
| MH T=0.1 | 0.0138 / 0.0189 | 0.0218 / 0.0299 | 0.0173 / 0.0384 |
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

### E3, pooled + γ=ln(m)/2, known targets: calibration of the edge frequencies of the final population (chains, members or local minima), Brier / expected calibration error

| method | n=5 | n=8 | n=10 |
|---|---|---|---|
| MH uniform | 0.0020 / 0.0065 | 0.0028 / 0.0084 | 0.0036 / 0.0117 |
| MH locally balanced | 0.1353 / 0.0740 | 0.1170 / 0.0805 | 0.1159 / 0.0948 |
| population MH | 0.0038 / 0.0158 | 0.0042 / 0.0192 | 0.0038 / 0.0206 |
| MH T=0.3 | 0.0111 / 0.0175 | 0.0184 / 0.0329 | 0.0123 / 0.0301 |
| MH T=0.1 | 0.0134 / 0.0185 | 0.0217 / 0.0301 | 0.0170 / 0.0379 |
| GA crossover | 0.0726 / 0.0914 | 0.1834 / 0.1748 | 0.2032 / 0.1985 |
| GA crossover, repair | 0.0371 / 0.0741 | 0.0011 / 0.0176 | 0.0012 / 0.0110 |
| GA diffusion | 0.0149 / 0.0428 | 0.0099 / 0.0217 | 0.0143 / 0.0226 |
| GA diffusion, repair | 0.0149 / 0.0428 | 0.0029 / 0.0143 | 0.0075 / 0.0183 |
| greedy, restarts | 0.0117 / 0.0294 | 0.0143 / 0.0330 | 0.0149 / 0.0284 |
| GA crossover, copies kept | 0.0775 / 0.0775 | 0.1804 / 0.1804 | 0.2122 / 0.2122 |
| GA diffusion, no elitism | 0.1066 / 0.0858 | 0.3283 / 0.3242 | 0.3347 / 0.3360 |
| GA crossover, tuned | 0.0371 / 0.0741 | 0.0021 / 0.0182 | 0.0012 / 0.0110 |
| GA diffusion, tuned | 0.0149 / 0.0428 | 0.0035 / 0.0148 | 0.0019 / 0.0090 |

Budgets: n=5: B=1024, 100 datasets, n=8: B=4096, 100 datasets, n=10: B=8192, 100 datasets.
A share of successes counts a failed run as no success, over the datasets that have an exact reference; [k failed] counts such runs. Other cells are over the runs that finished, [k] their number when it is smaller.

### E3, pooled + γ=ln(m)/2, known targets, n=5: the best loss after k evaluations reaches the exact minimum (share)

| method | 16 | 32 | 64 | 128 | 256 | 512 | 1024 |
|---|---|---|---|---|---|---|---|
| MH uniform | 0.000 | 0.020 | 0.030 | 0.610 | 1.000 | 1.000 | 1.000 |
| MH locally balanced | 0.000 | 0.000 | 0.000 | 0.000 | 0.200 | 0.690 | 0.700 |
| population MH | 0.000 | 0.000 | 0.000 | 0.120 | 0.850 | 1.000 | 1.000 |
| MH T=0.3 | 0.000 | 0.020 | 0.050 | 0.630 | 1.000 | 1.000 | 1.000 |
| MH T=0.1 | 0.000 | 0.020 | 0.050 | 0.660 | 1.000 | 1.000 | 1.000 |
| GA crossover | 0.000 | 0.000 | 0.000 | 0.030 | 0.380 | 0.740 | 0.770 |
| GA crossover, repair | 0.000 | 0.000 | 0.000 | 0.020 | 0.250 | 0.920 | 1.000 |
| GA diffusion | 0.000 | 0.000 | 0.130 | 0.400 | 0.820 | 1.000 | 1.000 |
| GA diffusion, repair | 0.000 | 0.000 | 0.010 | 0.220 | 0.810 | 1.000 | 1.000 |
| greedy, restarts | 0.000 | 0.000 | 0.020 | 0.460 | 0.950 | 0.990 | 1.000 |
| GA crossover, copies kept | 0.000 | 0.000 | 0.000 | 0.060 | 0.470 | 0.570 | 0.570 |
| GA diffusion, no elitism | 0.000 | 0.000 | 0.080 | 0.330 | 0.680 | 0.940 | 0.990 |
| GA crossover, tuned | 0.000 | 0.000 | 0.000 | 0.020 | 0.250 | 0.920 | 1.000 |
| GA diffusion, tuned | 0.000 | 0.000 | 0.130 | 0.400 | 0.820 | 1.000 | 1.000 |

The truth is an exact minimiser on 0.990 of the datasets and the unique one on 0.990.
A share of successes counts a failed run as no success, over the datasets that have an exact reference; [k failed] counts such runs. Other cells are over the runs that finished, [k] their number when it is smaller.
Runs that the cap on proposals stopped before B evaluations keep at every later checkpoint the best loss and the mass they had when they stopped: MH uniform 100 of 100; MH locally balanced 100 of 100; population MH 100 of 100; MH T=0.3 100 of 100; MH T=0.1 100 of 100; GA crossover 100 of 100; GA diffusion 92 of 100; GA crossover, copies kept 100 of 100; GA diffusion, no elitism 27 of 100; GA diffusion, tuned 92 of 100.

### E3, pooled + γ=ln(m)/2, known targets, n=5: mass of π on the graphs evaluated after k evaluations, median [quartiles]

| method | 16 | 32 | 64 | 128 | 256 | 512 | 1024 |
|---|---|---|---|---|---|---|---|
| MH uniform | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.994 [0.000, 1.000] | 1.000 [1.000, 1.000] | 1.000 [1.000, 1.000] | 1.000 [1.000, 1.000] |
| MH locally balanced | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.002] | 1.000 [0.002, 1.000] | 1.000 [0.002, 1.000] |
| population MH | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.998 [0.990, 1.000] | 1.000 [1.000, 1.000] | 1.000 [1.000, 1.000] |
| MH T=0.3 | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.994 [0.000, 1.000] | 1.000 [1.000, 1.000] | 1.000 [1.000, 1.000] | 1.000 [1.000, 1.000] |
| MH T=0.1 | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.995 [0.000, 1.000] | 1.000 [1.000, 1.000] | 1.000 [1.000, 1.000] | 1.000 [1.000, 1.000] |
| GA crossover | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.997] | 1.000 [0.005, 1.000] | 1.000 [1.000, 1.000] |
| GA crossover, repair | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.235] | 1.000 [1.000, 1.000] | 1.000 [1.000, 1.000] |
| GA diffusion | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.002 [0.000, 1.000] | 1.000 [0.998, 1.000] | 1.000 [1.000, 1.000] | 1.000 [1.000, 1.000] |
| GA diffusion, repair | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.001 [0.000, 0.009] | 1.000 [0.995, 1.000] | 1.000 [1.000, 1.000] | 1.000 [1.000, 1.000] |
| greedy, restarts | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 1.000] | 1.000 [1.000, 1.000] | 1.000 [1.000, 1.000] | 1.000 [1.000, 1.000] |
| GA crossover, copies kept | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.001 [0.000, 1.000] | 1.000 [0.000, 1.000] | 1.000 [0.000, 1.000] |
| GA diffusion, no elitism | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.001 [0.000, 0.994] | 1.000 [0.000, 1.000] | 1.000 [1.000, 1.000] | 1.000 [1.000, 1.000] |
| GA crossover, tuned | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.235] | 1.000 [1.000, 1.000] | 1.000 [1.000, 1.000] |
| GA diffusion, tuned | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.002 [0.000, 1.000] | 1.000 [0.998, 1.000] | 1.000 [1.000, 1.000] | 1.000 [1.000, 1.000] |

π(G) ∝ exp(-J(G)) over the DAGs, J the loss of the criterion with its price. The mass of π on the distinct graphs a method evaluated is the accuracy of its weights estimate (each graph weighted by exp(-J)): the total variation of that estimate to π is 1 minus the mass.
Runs that the cap on proposals stopped before B evaluations keep at every later checkpoint the best loss and the mass they had when they stopped: MH uniform 100 of 100; MH locally balanced 100 of 100; population MH 100 of 100; MH T=0.3 100 of 100; MH T=0.1 100 of 100; GA crossover 100 of 100; GA diffusion 92 of 100; GA crossover, copies kept 100 of 100; GA diffusion, no elitism 27 of 100; GA diffusion, tuned 92 of 100.

### E3, pooled + γ=ln(m)/2, known targets, n=5: cost of the whole run

| method | evaluated graphs, smallest | evaluated graphs, mean | stopped by the cap | proposals, mean | local computations, mean | of them fits | seconds, mean | cyclic children |
|---|---|---|---|---|---|---|---|---|
| MH uniform | 125 | 225 | 1.00 | 51200 | 66 | 66 | 0.87 | — |
| MH locally balanced | 207 | 469 | 1.00 | 51200 | 68 | 68 | 1.70 | — |
| population MH | 240 | 390 | 1.00 | 51200 | 75 | 75 | 1.81 | — |
| MH T=0.3 | 123 | 184 | 1.00 | 51200 | 64 | 64 | 0.87 | — |
| MH T=0.1 | 123 | 181 | 1.00 | 51200 | 64 | 64 | 0.87 | — |
| GA crossover | 329 | 542 | 1.00 | 51200 | 71 | 71 | 0.80 | 0.506 |
| GA crossover, repair | 1024 | 1024 | 0.00 | 9387 | 76 | 76 | 0.29 | 0.505 |
| GA diffusion | 466 | 690 | 0.92 | 49852 | 68 | 68 | 0.68 | 0.554 |
| GA diffusion, repair | 1024 | 1024 | 0.00 | 4841 | 76 | 76 | 0.16 | 0.554 |
| greedy, restarts | 1024 | 1024 | 0.00 | 1593 | 78 | 78 | 0.03 | — |
| GA crossover, copies kept | 171 | 263 | 1.00 | 51200 | 68 | 68 | 0.76 | 0.428 |
| GA diffusion, no elitism | 714 | 989 | 0.27 | 34487 | 72 | 72 | 0.48 | 0.559 |
| GA crossover, tuned | 1024 | 1024 | 0.00 | 9387 | 76 | 76 | 0.29 | 0.505 |
| GA diffusion, tuned | 466 | 690 | 0.92 | 49852 | 68 | 68 | 0.67 | 0.554 |

The budget is B=1024 evaluated graphs; a run also stops after 50 B proposals, a cap checked between rounds. Greedy search is charged every move it scanned. Local computations are fits and instability evaluations. Cyclic children: their share among the children of the completed generations of a genetic algorithm, dropped or, with repair, repaired. Every column is over the runs that finished, [k] their number when it is smaller.
The seconds of the methods that read the effect tests of the dataset (GA diffusion; GA diffusion, repair; GA diffusion, no elitism; GA diffusion, tuned) leave the tests out: they are computed once per dataset before the methods run, 0.0053 s on average over 100 datasets.

### E3, pooled + γ=ln(m)/2, known targets, n=5: diversity of the population after k evaluations, distinct graphs / mean edges in which two members differ

| method | 16 | 32 | 64 | 128 | 256 | 512 | 1024 |
|---|---|---|---|---|---|---|---|
| MH uniform | 4.0 / 8.71 | 4.0 / 8.71 | 3.9 / 7.15 | 3.6 / 5.29 [99] | 2.0 / 1.35 [22] | — | — |
| MH locally balanced | 4.0 / 6.85 | 4.0 / 6.85 | 4.0 / 6.85 | 4.0 / 6.85 | 3.9 / 7.29 [98] | 3.6 / 7.36 [28] | — |
| population MH | 8.0 / 7.52 | 8.0 / 8.01 | 8.0 / 8.62 | 8.0 / 8.63 | 7.1 / 6.33 [98] | 2.5 / 1.62 [2] | — |
| MH T=0.3 | 4.0 / 8.70 | 4.0 / 8.70 | 3.9 / 7.12 | 3.6 / 5.26 [98] | 3.5 / 5.25 [2] | — | — |
| MH T=0.1 | 4.0 / 8.72 | 4.0 / 8.72 | 3.9 / 7.12 | 3.6 / 5.24 [98] | — | — | — |
| GA crossover | 20.0 / 7.64 | 20.0 / 7.62 | 20.0 / 7.08 | 20.0 / 5.15 | 20.0 / 3.50 | 20.0 / 3.10 [53] | — |
| GA crossover, repair | 20.0 / 7.68 | 20.0 / 7.68 | 20.0 / 7.17 | 20.0 / 5.79 | 20.0 / 4.12 | 20.0 / 2.93 | 20.0 / 2.86 |
| GA diffusion | 5.0 / 6.01 | 5.0 / 4.31 | 5.0 / 2.45 | 5.0 / 1.95 | 5.0 / 1.78 | 5.0 / 1.72 [88] | 5.0 / 1.60 [8] |
| GA diffusion, repair | 5.0 / 6.60 | 5.0 / 5.81 | 5.0 / 4.21 | 5.0 / 2.67 | 5.0 / 1.83 | 5.0 / 1.71 | 5.0 / 1.71 |
| greedy, restarts | 1.0 / 0.00 | 1.0 / 0.00 | 1.0 / 0.00 | 1.1 / 0.33 | 1.3 / 0.93 | 1.5 / 1.14 | 1.8 / 1.26 |
| GA crossover, copies kept | 19.6 / 7.64 | 19.5 / 7.62 | 18.5 / 6.84 | 16.0 / 4.46 | 9.1 / 2.18 [51] | — | — |
| GA diffusion, no elitism | 4.6 / 6.04 | 4.2 / 3.93 | 3.8 / 2.37 | 3.5 / 1.96 | 3.5 / 1.90 | 3.6 / 1.86 | 4.0 / 2.42 [73] |
| GA crossover, tuned | 20.0 / 7.68 | 20.0 / 7.68 | 20.0 / 7.17 | 20.0 / 5.79 | 20.0 / 4.12 | 20.0 / 2.93 | 20.0 / 2.86 |
| GA diffusion, tuned | 5.0 / 6.01 | 5.0 / 4.31 | 5.0 / 2.45 | 5.0 / 1.95 | 5.0 / 1.78 | 5.0 / 1.72 [88] | 5.0 / 1.60 [8] |

The population is the current state of each chain, the members of population MH and of a genetic algorithm, and the local minima of the climbs of greedy search that finished. A reversed edge counts twice. Read at the end of the round in which the method reached k evaluations, so a population may be that of a few more.
Over the runs that finished and reached k evaluations, [k] their number when it is smaller.
greedy, restarts: no climb finished on 0 of 100 datasets; there its population is the lowest graph it evaluated.

### E3, pooled + γ=ln(m)/2, known targets, n=5: units of time since the lowest loss in the population last fell / units elapsed, medians

| method (unit) | 16 | 32 | 64 | 128 | 256 | 512 | 1024 |
|---|---|---|---|---|---|---|---|
| MH uniform (steps of each chain) | 2 / 16 | 2 / 16 | 4 / 32 | 12 / 48 [99] | 3155 / 3208 [22] | — | — |
| MH locally balanced (steps of each chain) | 0 / 1 | 0 / 1 | 0 / 1 | 0 / 1 | 0 / 4 [98] | 908 / 992 [28] | — |
| population MH (steps of the population) | 7 / 16 | 12 / 32 | 14 / 80 | 30 / 160 | 126 / 416 [98] | 36327 / 36752 [2] | — |
| MH T=0.3 (steps of each chain) | 2 / 16 | 2 / 16 | 5 / 32 | 12 / 48 [98] | 4132 / 4232 [2] | — | — |
| MH T=0.1 (steps of each chain) | 2 / 16 | 2 / 16 | 4 / 32 | 12 / 48 [98] | — | — | — |
| GA crossover (generations) | 1 / 1 | 1 / 2 | 1 / 5 | 2 / 13 | 9 / 33 | 147 / 186 [53] | — |
| GA crossover, repair (generations) | 1 / 1 | 1 / 1 | 0 / 3 | 1 / 7 | 2 / 15 | 20 / 43 | 380 / 396 |
| GA diffusion (generations) | 0 / 2 | 0 / 5 | 3 / 15 | 11 / 44 | 90 / 153 | 902 / 959 [88] | 1526 / 1614 [8] |
| GA diffusion, repair (generations) | 0 / 1 | 0 / 2 | 0 / 4 | 1 / 10 | 8 / 23 | 56 / 71 | 230 / 246 |
| greedy, restarts (climbs) | 0 / 1 | 0 / 1 | 0 / 1 | 0 / 1 | 2 / 3 | 4 / 6 | 11 / 12 |
| GA crossover, copies kept (generations) | 1 / 1 | 1 / 2 | 1 / 5 | 1 / 13 | 7 / 36 [51] | — | — |
| GA diffusion, no elitism (generations) | 0 / 2 | 1 / 5 | 4 / 14 | 12 / 40 | 60 / 116 | 330 / 384 | 1433 / 1520 [73] |
| GA crossover, tuned (generations) | 1 / 1 | 1 / 1 | 0 / 3 | 1 / 7 | 2 / 15 | 20 / 43 | 380 / 396 |
| GA diffusion, tuned (generations) | 0 / 2 | 0 / 5 | 3 / 15 | 11 / 44 | 90 / 153 | 902 / 959 [88] | 1526 / 1614 [8] |

Read at the end of the round in which the method reached k evaluations, so a population may be that of a few more. A loss that ties the lowest one is no improvement. Over the runs that finished and reached k evaluations, [k] their number when it is smaller.

### E3 e3p_n5_known: failures (variant, cause, count)

| variant | cause | count |
|---|---|---|
| none |  | 0 |

### E3, pooled + γ=ln(m)/2, known targets, n=8: the best loss after k evaluations reaches the exact minimum (share)

| method | 64 | 128 | 256 | 512 | 1024 | 2048 | 4096 |
|---|---|---|---|---|---|---|---|
| MH uniform | 0.000 | 0.000 | 0.010 | 0.200 | 0.930 | 1.000 | 1.000 |
| MH locally balanced | 0.000 | 0.000 | 0.000 | 0.000 | 0.010 | 0.180 | 0.210 |
| population MH | 0.000 | 0.000 | 0.000 | 0.010 | 0.340 | 0.990 | 1.000 |
| MH T=0.3 | 0.000 | 0.000 | 0.010 | 0.220 | 0.940 | 0.950 | 0.950 |
| MH T=0.1 | 0.000 | 0.000 | 0.010 | 0.200 | 0.950 | 0.950 | 0.950 |
| GA crossover | 0.000 | 0.000 | 0.000 | 0.020 | 0.060 | 0.060 | 0.060 |
| GA crossover, repair | 0.000 | 0.000 | 0.000 | 0.000 | 0.250 | 0.910 | 1.000 |
| GA diffusion | 0.000 | 0.000 | 0.000 | 0.010 | 0.140 | 0.570 | 0.910 |
| GA diffusion, repair | 0.000 | 0.000 | 0.000 | 0.000 | 0.040 | 0.590 | 1.000 |
| greedy, restarts | 0.000 | 0.000 | 0.000 | 0.210 | 0.790 | 0.930 | 0.980 |
| GA crossover, copies kept | 0.000 | 0.000 | 0.000 | 0.010 | 0.050 | 0.050 | 0.050 |
| GA diffusion, no elitism | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| GA crossover, tuned | 0.000 | 0.000 | 0.000 | 0.000 | 0.050 | 0.600 | 0.990 |
| GA diffusion, tuned | 0.000 | 0.000 | 0.000 | 0.080 | 0.700 | 0.980 | 0.990 |

The truth is an exact minimiser on 0.990 of the datasets and the unique one on 0.990.
A share of successes counts a failed run as no success, over the datasets that have an exact reference; [k failed] counts such runs. Other cells are over the runs that finished, [k] their number when it is smaller.
Runs that the cap on proposals stopped before B evaluations keep at every later checkpoint the best loss and the mass they had when they stopped: MH uniform 100 of 100; MH locally balanced 40 of 100; population MH 85 of 100; MH T=0.3 100 of 100; MH T=0.1 100 of 100; GA crossover 54 of 100; GA crossover, copies kept 100 of 100.

### E3, pooled + γ=ln(m)/2, known targets, n=8: mass of π on the graphs evaluated after k evaluations, median [quartiles]

| method | 64 | 128 | 256 | 512 | 1024 | 2048 | 4096 |
|---|---|---|---|---|---|---|---|
| MH uniform | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.002] | 0.999 [0.997, 0.999] | 1.000 [1.000, 1.000] | 1.000 [1.000, 1.000] |
| MH locally balanced | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.002] |
| population MH | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.001 [0.000, 0.951] | 0.999 [0.999, 1.000] | 1.000 [1.000, 1.000] |
| MH T=0.3 | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.002] | 0.999 [0.997, 0.999] | 0.999 [0.998, 0.999] | 0.999 [0.998, 0.999] |
| MH T=0.1 | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.002] | 0.999 [0.997, 0.999] | 0.999 [0.998, 0.999] | 0.999 [0.998, 0.999] |
| GA crossover | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] |
| GA crossover, repair | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.259] | 1.000 [0.997, 1.000] | 1.000 [1.000, 1.000] |
| GA diffusion | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.951 [0.000, 0.988] | 0.999 [0.995, 1.000] |
| GA diffusion, repair | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.935 [0.009, 0.969] | 0.992 [0.985, 0.997] |
| greedy, restarts | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.998 [0.990, 0.999] | 0.999 [0.998, 0.999] | 0.999 [0.999, 1.000] |
| GA crossover, copies kept | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] |
| GA diffusion, no elitism | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] |
| GA crossover, tuned | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.958 [0.002, 0.978] | 0.999 [0.997, 1.000] |
| GA diffusion, tuned | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.001] | 0.977 [0.011, 0.991] | 1.000 [0.999, 1.000] | 1.000 [1.000, 1.000] |

π(G) ∝ exp(-J(G)) over the DAGs, J the loss of the criterion with its price. The mass of π on the distinct graphs a method evaluated is the accuracy of its weights estimate (each graph weighted by exp(-J)): the total variation of that estimate to π is 1 minus the mass.
Runs that the cap on proposals stopped before B evaluations keep at every later checkpoint the best loss and the mass they had when they stopped: MH uniform 100 of 100; MH locally balanced 40 of 100; population MH 85 of 100; MH T=0.3 100 of 100; MH T=0.1 100 of 100; GA crossover 54 of 100; GA crossover, copies kept 100 of 100.

### E3, pooled + γ=ln(m)/2, known targets, n=8: cost of the whole run

| method | evaluated graphs, smallest | evaluated graphs, mean | stopped by the cap | proposals, mean | local computations, mean | of them fits | seconds, mean | cyclic children |
|---|---|---|---|---|---|---|---|---|
| MH uniform | 983 | 2252 | 1.00 | 204800 | 376 | 376 | 5.79 | — |
| MH locally balanced | 831 | 3275 | 0.40 | 102253 | 343 | 343 | 6.65 | — |
| population MH | 2363 | 3278 | 0.85 | 192980 | 515 | 515 | 12.23 | — |
| MH T=0.3 | 582 | 937 | 1.00 | 204800 | 314 | 314 | 5.24 | — |
| MH T=0.1 | 603 | 894 | 1.00 | 204800 | 311 | 311 | 5.21 | — |
| GA crossover | 1986 | 3725 | 0.54 | 155716 | 370 | 370 | 4.89 | 0.396 |
| GA crossover, repair | 4096 | 4096 | 0.00 | 17817 | 486 | 486 | 0.83 | 0.358 |
| GA diffusion | 4096 | 4096 | 0.00 | 27277 | 426 | 426 | 0.73 | 0.775 |
| GA diffusion, repair | 4096 | 4096 | 0.00 | 4462 | 601 | 601 | 0.39 | 0.765 |
| greedy, restarts | 4096 | 4096 | 0.00 | 4532 | 455 | 455 | 0.11 | — |
| GA crossover, copies kept | 625 | 998 | 1.00 | 204800 | 321 | 321 | 5.26 | 0.358 |
| GA diffusion, no elitism | 4096 | 4096 | 0.00 | 30249 | 928 | 928 | 0.80 | 0.843 |
| GA crossover, tuned | 4096 | 4096 | 0.00 | 4675 | 577 | 577 | 0.34 | 0.616 |
| GA diffusion, tuned | 4096 | 4096 | 0.00 | 18866 | 419 | 419 | 0.71 | 0.287 |

The budget is B=4096 evaluated graphs; a run also stops after 50 B proposals, a cap checked between rounds. Greedy search is charged every move it scanned. Local computations are fits and instability evaluations. Cyclic children: their share among the children of the completed generations of a genetic algorithm, dropped or, with repair, repaired. Every column is over the runs that finished, [k] their number when it is smaller.
The seconds of the methods that read the effect tests of the dataset (GA diffusion; GA diffusion, repair; GA diffusion, no elitism; GA diffusion, tuned) leave the tests out: they are computed once per dataset before the methods run, 0.014 s on average over 100 datasets.

### E3, pooled + γ=ln(m)/2, known targets, n=8: diversity of the population after k evaluations, distinct graphs / mean edges in which two members differ

| method | 64 | 128 | 256 | 512 | 1024 | 2048 | 4096 |
|---|---|---|---|---|---|---|---|
| MH uniform | 4.0 / 21.68 | 4.0 / 21.86 | 4.0 / 19.81 | 4.0 / 14.31 | 2.8 / 5.72 [99] | 2.4 / 3.66 [62] | — |
| MH locally balanced | 4.0 / 18.35 | 4.0 / 18.35 | 4.0 / 18.35 | 4.0 / 18.89 | 4.0 / 20.00 [97] | 4.0 / 18.57 [75] | 4.0 / 17.59 [60] |
| population MH | 8.0 / 21.06 | 8.0 / 22.16 | 8.0 / 22.66 | 8.0 / 20.98 | 7.9 / 15.16 | 4.4 / 5.46 | 4.2 / 5.35 [15] |
| MH T=0.3 | 4.0 / 21.61 | 4.0 / 21.88 | 4.0 / 19.78 | 4.0 / 13.75 | 3.2 / 8.79 [32] | — | — |
| MH T=0.1 | 4.0 / 21.63 | 4.0 / 21.92 | 4.0 / 19.86 | 3.9 / 13.85 | 3.0 / 4.99 [19] | — | — |
| GA crossover | 20.0 / 16.95 | 20.0 / 10.47 | 20.0 / 6.16 | 20.0 / 4.59 | 20.0 / 2.35 | 20.0 / 2.16 [98] | 20.0 / 2.02 [46] |
| GA crossover, repair | 20.0 / 18.15 | 20.0 / 14.09 | 20.0 / 9.05 | 20.0 / 6.14 | 20.0 / 3.80 | 20.0 / 2.13 | 20.0 / 1.94 |
| GA diffusion | 5.0 / 4.75 | 5.0 / 4.22 | 5.0 / 3.53 | 5.0 / 2.94 | 5.0 / 2.44 | 5.0 / 1.98 | 5.0 / 1.68 |
| GA diffusion, repair | 5.0 / 11.59 | 5.0 / 8.27 | 5.0 / 6.25 | 5.0 / 4.61 | 5.0 / 3.33 | 5.0 / 1.89 | 5.0 / 1.60 |
| greedy, restarts | 1.0 / 0.00 | 1.0 / 0.00 | 1.0 / 0.00 | 1.0 / 0.24 | 1.3 / 3.21 | 1.6 / 3.74 | 2.0 / 4.31 |
| GA crossover, copies kept | 18.9 / 16.46 | 18.8 / 10.24 | 18.5 / 5.77 | 17.5 / 3.99 | 9.0 / 1.83 [40] | — | — |
| GA diffusion, no elitism | 3.4 / 7.68 | 3.6 / 6.52 | 3.8 / 7.67 | 3.4 / 6.99 | 3.6 / 6.59 | 3.7 / 6.90 | 3.0 / 6.00 |
| GA crossover, tuned | 20.0 / 18.35 | 20.0 / 15.45 | 20.0 / 11.25 | 20.0 / 8.81 | 20.0 / 5.91 | 20.0 / 3.07 | 20.0 / 2.02 |
| GA diffusion, tuned | 5.0 / 5.67 | 5.0 / 4.66 | 5.0 / 3.77 | 5.0 / 2.90 | 5.0 / 1.84 | 5.0 / 1.61 | 5.0 / 1.61 |

The population is the current state of each chain, the members of population MH and of a genetic algorithm, and the local minima of the climbs of greedy search that finished. A reversed edge counts twice. Read at the end of the round in which the method reached k evaluations, so a population may be that of a few more.
Over the runs that finished and reached k evaluations, [k] their number when it is smaller.
greedy, restarts: no climb finished on 0 of 100 datasets; there its population is the lowest graph it evaluated.

### E3, pooled + γ=ln(m)/2, known targets, n=8: units of time since the lowest loss in the population last fell / units elapsed, medians

| method (unit) | 64 | 128 | 256 | 512 | 1024 | 2048 | 4096 |
|---|---|---|---|---|---|---|---|
| MH uniform (steps of each chain) | 1 / 16 | 2 / 48 | 6 / 80 | 11 / 160 | 953 / 1120 [99] | 21476 / 21664 [62] | — |
| MH locally balanced (steps of each chain) | 0 / 1 | 0 / 1 | 0 / 1 | 0 / 2 | 0 / 6 [97] | 23 / 55 [75] | 1692 / 2204 [60] |
| population MH (steps of the population) | 15 / 80 | 17 / 160 | 27 / 320 | 58 / 680 | 136 / 1424 | 3866 / 5504 | 122266 / 124287 [15] |
| MH T=0.3 (steps of each chain) | 1 / 16 | 2 / 48 | 5 / 80 | 13 / 160 | 373 / 696 [32] | — | — |
| MH T=0.1 (steps of each chain) | 2 / 16 | 2 / 48 | 6 / 80 | 12 / 160 | 224 / 480 [19] | — | — |
| GA crossover (generations) | 2 / 6 | 1 / 14 | 1 / 28 | 2 / 54 | 33 / 112 | 509 / 585 [98] | 4299 / 4400 [46] |
| GA crossover, repair (generations) | 1 / 3 | 1 / 6 | 1 / 13 | 1 / 27 | 2 / 56 | 74 / 146 | 836 / 902 |
| GA diffusion (generations) | 2 / 21 | 3 / 49 | 6 / 102 | 10 / 201 | 19 / 368 | 82 / 670 | 566 / 1282 |
| GA diffusion, repair (generations) | 0 / 4 | 0 / 7 | 0 / 13 | 1 / 27 | 3 / 54 | 20 / 108 | 120 / 224 |
| greedy, restarts (climbs) | 0 / 1 | 0 / 1 | 0 / 1 | 0 / 1 | 1 / 2 | 2 / 3 | 5 / 6 |
| GA crossover, copies kept (generations) | 2 / 6 | 1 / 14 | 1 / 28 | 2 / 55 | 18 / 114 [40] | — | — |
| GA diffusion, no elitism (generations) | 5 / 17 | 14 / 39 | 28 / 85 | 70 / 176 | 213 / 359 | 302 / 732 | 778 / 1474 |
| GA crossover, tuned (generations) | 1 / 3 | 1 / 6 | 0 / 12 | 1 / 26 | 3 / 52 | 13 / 105 | 142 / 235 |
| GA diffusion, tuned (generations) | 0 / 5 | 0 / 11 | 0 / 23 | 2 / 47 | 26 / 102 | 248 / 320 | 890 / 970 |

Read at the end of the round in which the method reached k evaluations, so a population may be that of a few more. A loss that ties the lowest one is no improvement. Over the runs that finished and reached k evaluations, [k] their number when it is smaller.

### E3 e3p_n8_known: failures (variant, cause, count)

| variant | cause | count |
|---|---|---|
| none |  | 0 |

### E3, pooled + γ=ln(m)/2, known targets, n=10: the best loss after k evaluations reaches the exact minimum (share)

| method | 128 | 256 | 512 | 1024 | 2048 | 4096 | 8192 |
|---|---|---|---|---|---|---|---|
| MH uniform | 0.000 | 0.000 | 0.000 | 0.100 | 0.950 | 0.980 | 1.000 |
| MH locally balanced | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.050 | 0.050 |
| population MH | 0.000 | 0.000 | 0.000 | 0.000 | 0.310 | 0.980 | 1.000 |
| MH T=0.3 | 0.000 | 0.000 | 0.000 | 0.160 | 0.950 | 0.980 | 0.980 |
| MH T=0.1 | 0.000 | 0.000 | 0.000 | 0.130 | 0.950 | 0.950 | 0.950 |
| GA crossover | 0.000 | 0.000 | 0.000 | 0.000 | 0.010 | 0.010 | 0.010 |
| GA crossover, repair | 0.000 | 0.000 | 0.000 | 0.010 | 0.510 | 0.960 | 0.980 |
| GA diffusion | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.130 | 0.620 |
| GA diffusion, repair | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.200 |
| greedy, restarts | 0.000 | 0.000 | 0.000 | 0.170 | 0.720 | 0.860 | 0.940 |
| GA crossover, copies kept | 0.000 | 0.000 | 0.000 | 0.010 | 0.020 | 0.020 | 0.020 |
| GA diffusion, no elitism | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| GA crossover, tuned | 0.000 | 0.000 | 0.000 | 0.010 | 0.510 | 0.960 | 0.980 |
| GA diffusion, tuned | 0.000 | 0.000 | 0.000 | 0.060 | 0.680 | 0.990 | 1.000 |

The truth is an exact minimiser on 0.990 of the datasets and the unique one on 0.990.
A share of successes counts a failed run as no success, over the datasets that have an exact reference; [k failed] counts such runs. Other cells are over the runs that finished, [k] their number when it is smaller.
Runs that the cap on proposals stopped before B evaluations keep at every later checkpoint the best loss and the mass they had when they stopped: MH uniform 85 of 100; MH locally balanced 28 of 100; population MH 37 of 100; MH T=0.3 100 of 100; MH T=0.1 100 of 100; GA crossover 58 of 100; GA crossover, copies kept 100 of 100.

### E3, pooled + γ=ln(m)/2, known targets, n=10: mass of π on the graphs evaluated after k evaluations, median [quartiles]

| method | 128 | 256 | 512 | 1024 | 2048 | 4096 | 8192 |
|---|---|---|---|---|---|---|---|
| MH uniform | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.001] | 0.997 [0.995, 0.998] | 0.999 [0.999, 1.000] | 1.000 [1.000, 1.000] |
| MH locally balanced | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] |
| population MH | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.001 [0.000, 0.901] | 0.998 [0.996, 0.998] | 1.000 [1.000, 1.000] |
| MH T=0.3 | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.001] | 0.996 [0.994, 0.998] | 0.997 [0.995, 0.998] | 0.997 [0.995, 0.998] |
| MH T=0.1 | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.001] | 0.996 [0.994, 0.998] | 0.997 [0.994, 0.998] | 0.997 [0.994, 0.998] |
| GA crossover | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] |
| GA crossover, repair | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.746 [0.000, 0.968] | 0.999 [0.998, 0.999] | 1.000 [0.999, 1.000] |
| GA diffusion | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.004] | 0.923 [0.006, 0.966] |
| GA diffusion, repair | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.004 [0.001, 0.026] |
| greedy, restarts | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.994 [0.004, 0.997] | 0.996 [0.992, 0.998] | 0.997 [0.995, 0.998] |
| GA crossover, copies kept | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] |
| GA diffusion, no elitism | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] |
| GA crossover, tuned | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.746 [0.000, 0.968] | 0.999 [0.998, 0.999] | 1.000 [0.999, 1.000] |
| GA diffusion, tuned | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.949 [0.006, 0.968] | 0.998 [0.996, 0.999] | 0.999 [0.999, 0.999] |

π(G) ∝ exp(-J(G)) over the DAGs, J the loss of the criterion with its price. The mass of π on the distinct graphs a method evaluated is the accuracy of its weights estimate (each graph weighted by exp(-J)): the total variation of that estimate to π is 1 minus the mass.
Runs that the cap on proposals stopped before B evaluations keep at every later checkpoint the best loss and the mass they had when they stopped: MH uniform 85 of 100; MH locally balanced 28 of 100; population MH 37 of 100; MH T=0.3 100 of 100; MH T=0.1 100 of 100; GA crossover 58 of 100; GA crossover, copies kept 100 of 100.

### E3, pooled + γ=ln(m)/2, known targets, n=10: cost of the whole run

| method | evaluated graphs, smallest | evaluated graphs, mean | stopped by the cap | proposals, mean | local computations, mean | of them fits | seconds, mean | cyclic children |
|---|---|---|---|---|---|---|---|---|
| MH uniform | 3870 | 6309 | 0.85 | 386599 | 819 | 819 | 17.66 | — |
| MH locally balanced | 1363 | 6767 | 0.28 | 139371 | 632 | 632 | 12.56 | — |
| population MH | 5706 | 7833 | 0.37 | 288317 | 1171 | 1171 | 29.18 | — |
| MH T=0.3 | 1139 | 1900 | 1.00 | 409600 | 634 | 634 | 13.21 | — |
| MH T=0.1 | 1129 | 1764 | 1.00 | 409600 | 621 | 621 | 13.12 | — |
| GA crossover | 3214 | 7096 | 0.58 | 338671 | 653 | 653 | 15.98 | 0.392 |
| GA crossover, repair | 8192 | 8192 | 0.00 | 43011 | 1047 | 1047 | 2.66 | 0.313 |
| GA diffusion | 8192 | 8192 | 0.00 | 101775 | 1265 | 1265 | 3.45 | 0.900 |
| GA diffusion, repair | 8192 | 8192 | 0.00 | 8231 | 1953 | 1953 | 1.16 | 0.886 |
| greedy, restarts | 8192 | 8192 | 0.00 | 8681 | 868 | 868 | 0.25 | — |
| GA crossover, copies kept | 1262 | 1694 | 1.00 | 409600 | 569 | 569 | 13.88 | 0.362 |
| GA diffusion, no elitism | 8192 | 8192 | 0.00 | 165880 | 4229 | 4229 | 5.54 | 0.947 |
| GA crossover, tuned | 8192 | 8192 | 0.00 | 43011 | 1047 | 1047 | 2.67 | 0.313 |
| GA diffusion, tuned | 8192 | 8192 | 0.00 | 18849 | 987 | 987 | 1.12 | 0.372 |

The budget is B=8192 evaluated graphs; a run also stops after 50 B proposals, a cap checked between rounds. Greedy search is charged every move it scanned. Local computations are fits and instability evaluations. Cyclic children: their share among the children of the completed generations of a genetic algorithm, dropped or, with repair, repaired. Every column is over the runs that finished, [k] their number when it is smaller.
The seconds of the methods that read the effect tests of the dataset (GA diffusion; GA diffusion, repair; GA diffusion, no elitism; GA diffusion, tuned) leave the tests out: they are computed once per dataset before the methods run, 0.021 s on average over 100 datasets.

### E3, pooled + γ=ln(m)/2, known targets, n=10: diversity of the population after k evaluations, distinct graphs / mean edges in which two members differ

| method | 128 | 256 | 512 | 1024 | 2048 | 4096 | 8192 |
|---|---|---|---|---|---|---|---|
| MH uniform | 4.0 / 34.19 | 4.0 / 33.45 | 4.0 / 29.89 | 4.0 / 19.76 | 2.9 / 8.23 | 2.6 / 4.95 [98] | 2.9 / 5.89 [15] |
| MH locally balanced | 4.0 / 29.01 | 4.0 / 29.01 | 4.0 / 29.01 | 4.0 / 30.11 | 4.0 / 31.68 [92] | 4.0 / 29.53 [77] | 4.0 / 28.85 [72] |
| population MH | 8.0 / 33.94 | 8.0 / 35.06 | 8.0 / 34.58 | 8.0 / 30.34 | 8.0 / 20.71 | 4.9 / 8.31 | 3.7 / 5.26 [63] |
| MH T=0.3 | 4.0 / 34.15 | 4.0 / 33.47 | 4.0 / 29.73 | 4.0 / 19.50 | 3.3 / 12.50 [30] | — | — |
| MH T=0.1 | 4.0 / 34.20 | 4.0 / 33.48 | 4.0 / 29.58 | 4.0 / 19.55 | 3.4 / 12.06 [14] | — | — |
| GA crossover | 20.0 / 12.85 | 20.0 / 7.24 | 20.0 / 6.01 | 20.0 / 3.88 | 20.0 / 2.24 | 20.0 / 2.21 [93] | 20.0 / 2.05 [42] |
| GA crossover, repair | 20.0 / 22.50 | 20.0 / 13.40 | 20.0 / 7.95 | 20.0 / 6.00 | 20.0 / 3.11 | 20.0 / 1.97 | 20.0 / 1.93 |
| GA diffusion | 5.0 / 5.89 | 5.0 / 5.28 | 5.0 / 5.03 | 5.0 / 4.17 | 5.0 / 3.45 | 5.0 / 2.89 | 5.0 / 1.98 |
| GA diffusion, repair | 5.0 / 14.15 | 5.0 / 10.94 | 5.0 / 9.57 | 5.0 / 7.55 | 5.0 / 5.54 | 5.0 / 3.88 | 5.0 / 2.44 |
| greedy, restarts | 1.0 / 0.00 | 1.0 / 0.00 | 1.0 / 0.00 | 1.0 / 0.00 | 1.3 / 3.67 | 1.6 / 5.43 | 1.9 / 6.28 |
| GA crossover, copies kept | 18.9 / 11.87 | 19.4 / 6.93 | 18.9 / 5.92 | 17.3 / 3.57 | 7.8 / 1.58 [9] | — | — |
| GA diffusion, no elitism | 1.9 / 4.21 | 2.1 / 4.90 | 2.0 / 4.88 | 2.0 / 4.65 | 1.9 / 4.15 | 2.0 / 4.76 | 1.6 / 3.15 |
| GA crossover, tuned | 20.0 / 22.50 | 20.0 / 13.40 | 20.0 / 7.95 | 20.0 / 6.00 | 20.0 / 3.11 | 20.0 / 1.97 | 20.0 / 1.93 |
| GA diffusion, tuned | 5.0 / 6.56 | 5.0 / 5.40 | 5.0 / 4.52 | 5.0 / 3.39 | 5.0 / 1.95 | 5.0 / 1.61 | 5.0 / 1.61 |

The population is the current state of each chain, the members of population MH and of a genetic algorithm, and the local minima of the climbs of greedy search that finished. A reversed edge counts twice. Read at the end of the round in which the method reached k evaluations, so a population may be that of a few more.
Over the runs that finished and reached k evaluations, [k] their number when it is smaller.
greedy, restarts: no climb finished on 0 of 100 datasets; there its population is the lowest graph it evaluated.

### E3, pooled + γ=ln(m)/2, known targets, n=10: units of time since the lowest loss in the population last fell / units elapsed, medians

| method (unit) | 128 | 256 | 512 | 1024 | 2048 | 4096 | 8192 |
|---|---|---|---|---|---|---|---|
| MH uniform (steps of each chain) | 2 / 32 | 3 / 80 | 5 / 144 | 17 / 304 | 1006 / 1448 | 21171 / 21616 [98] | 66575 / 67276 [15] |
| MH locally balanced (steps of each chain) | 0 / 1 | 0 / 1 | 0 / 1 | 0 / 3 | 0 / 9 [92] | 30 / 108 [77] | 1034 / 1702 [72] |
| population MH (steps of the population) | 16 / 160 | 22 / 320 | 26 / 656 | 46 / 1360 | 150 / 2816 | 5721 / 8800 | 196419 / 200080 [63] |
| MH T=0.3 (steps of each chain) | 2 / 32 | 3 / 80 | 5 / 144 | 14 / 304 | 798 / 1648 [30] | — | — |
| MH T=0.1 (steps of each chain) | 2 / 32 | 3 / 80 | 4 / 144 | 14 / 304 | 216 / 792 [14] | — | — |
| GA crossover (generations) | 1 / 17 | 1 / 30 | 1 / 55 | 3 / 104 | 93 / 227 | 1231 / 1386 [93] | 11402 / 11640 [42] |
| GA crossover, repair (generations) | 1 / 6 | 1 / 13 | 1 / 26 | 1 / 54 | 8 / 112 | 230 / 342 | 1939 / 2048 |
| GA diffusion (generations) | 9 / 137 | 16 / 288 | 17 / 554 | 31 / 980 | 56 / 1693 | 144 / 2830 | 588 / 4426 |
| GA diffusion, repair (generations) | 0 / 7 | 0 / 13 | 1 / 26 | 2 / 52 | 6 / 103 | 14 / 206 | 62 / 411 |
| greedy, restarts (climbs) | 0 / 1 | 0 / 1 | 0 / 1 | 0 / 1 | 1 / 2 | 2 / 3 | 4 / 5 |
| GA crossover, copies kept (generations) | 1 / 16 | 1 / 29 | 1 / 55 | 4 / 106 | 55 / 223 [9] | — | — |
| GA diffusion, no elitism (generations) | 40 / 106 | 94 / 230 | 175 / 481 | 520 / 969 | 1018 / 1998 | 2368 / 3964 | 3858 / 7958 |
| GA crossover, tuned (generations) | 1 / 6 | 1 / 13 | 1 / 26 | 1 / 54 | 8 / 112 | 230 / 342 | 1939 / 2048 |
| GA diffusion, tuned (generations) | 0 / 9 | 0 / 18 | 0 / 35 | 1 / 71 | 25 / 147 | 240 / 368 | 828 / 952 |

Read at the end of the round in which the method reached k evaluations, so a population may be that of a few more. A loss that ties the lowest one is no improvement. Over the runs that finished and reached k evaluations, [k] their number when it is smaller.

### E3 e3p_n10_known: failures (variant, cause, count)

| variant | cause | count |
|---|---|---|
| none |  | 0 |

### E3, regime + γ=ln(m)/2, hidden targets: the exact minimum is reached within the budget (share)

| method | n=5 | n=8 | n=10 |
|---|---|---|---|
| MH uniform | 1.000 | 0.990 | 0.990 |
| MH locally balanced | 0.630 | 0.230 | 0.060 |
| population MH | 1.000 | 1.000 | 1.000 |
| MH T=0.3 | 0.960 | 0.920 | 0.870 |
| MH T=0.1 | 0.940 | 0.890 | 0.840 |
| GA crossover | 0.420 | 0.000 | 0.000 |
| GA crossover, repair | 0.980 | 0.910 | 0.920 |
| GA diffusion | 0.990 | 0.670 | 0.390 |
| GA diffusion, repair | 1.000 | 0.920 | 0.270 |
| greedy, restarts | 0.990 | 0.960 | 0.940 |
| GA crossover, copies kept | 0.180 | 0.010 | 0.000 |
| GA diffusion, no elitism | 0.960 | 0.000 | 0.000 |
| GA crossover, tuned | 0.980 | 0.910 | 0.920 |
| GA diffusion, tuned | 0.990 | 0.960 | 0.900 |

Budgets: n=5: B=1024, 100 datasets, n=8: B=4096, 100 datasets, n=10: B=8192, 100 datasets.
The exact minimum is the least loss of the criterion with its price over every DAG, from its table of local scores.
A share of successes counts a failed run as no success, over the datasets that have an exact reference; [k failed] counts such runs. Other cells are over the runs that finished, [k] their number when it is smaller.

### E3, regime + γ=ln(m)/2, hidden targets: evaluations to the first hit of the exact minimum, median [fewer evaluations: the method : MH uniform (ranks), Wilcoxon p against MH uniform]

| method | n=5 | n=8 | n=10 |
|---|---|---|---|
| MH uniform | 127.5 | 696 | 1432 |
| MH locally balanced | 361.5 [0:100 (ranks 0:5050), p=<1e-4 (normal)] | >4096 [1:99 (ranks 4:5046), p=<1e-4 (normal)] | >8192 [0:99 (ranks 0:4950), p=<1e-4 (normal)] |
| population MH | 219 [10:90 (ranks 151.5:4898.5), p=<1e-4 (normal)] | 1213.5 [8:92 (ranks 243.5:4806.5), p=<1e-4 (normal)] | 2462.5 [9:91 (ranks 328:4722), p=<1e-4 (normal)] |
| MH T=0.3 | 128 [30:21 (ranks 652.5:673.5), p=0.92 (normal)] | 745 [59:37 (ranks 2471.5:2184.5), p=0.6 (normal)] | 1439 [50:49 (ranks 2075:2875), p=0.16 (normal)] |
| MH T=0.1 | 125 [32:24 (ranks 709:887), p=0.47 (normal)] | 732.5 [60:37 (ranks 2634:2119), p=0.35 (normal)] | 1398.5 [54:45 (ranks 2450:2500), p=0.93 (normal)] |
| GA crossover | >1024 [5:95 (ranks 32:5018), p=<1e-4 (normal)] | >4096 [0:99 (ranks 0:4950), p=<1e-4 (normal)] | >8192 [0:99 (ranks 0:4950), p=<1e-4 (normal)] |
| GA crossover, repair | 463.5 [0:100 (ranks 0:5050), p=<1e-4 (normal)] | 1631.5 [4:94 (ranks 32:4819), p=<1e-4 (normal)] | 2957 [5:94 (ranks 100:4850), p=<1e-4 (normal)] |
| GA diffusion | 237.5 [19:81 (ranks 288:4762), p=<1e-4 (normal)] | 3043.5 [2:97 (ranks 8:4942), p=<1e-4 (normal)] | >8192 [0:99 (ranks 0:4950), p=<1e-4 (normal)] |
| GA diffusion, repair | 231.5 [8:92 (ranks 82.5:4967.5), p=<1e-4 (normal)] | 2208.5 [3:97 (ranks 57:4993), p=<1e-4 (normal)] | >8192 [1:99 (ranks 1:5049), p=<1e-4 (normal)] |
| greedy, restarts | 151.5 [29:71 (ranks 968.5:4081.5), p=<1e-4 (normal)] | 717 [42:56 (ranks 1391:3460), p=0.00025 (normal)] | 1860 [38:62 (ranks 1274.5:3775.5), p=<1e-4 (normal)] |
| GA crossover, copies kept | >1024 [3:97 (ranks 13:5037), p=<1e-4 (normal)] | >4096 [1:98 (ranks 1:4949), p=<1e-4 (normal)] | >8192 [0:99 (ranks 0:4950), p=<1e-4 (normal)] |
| GA diffusion, no elitism | 366.5 [7:93 (ranks 86:4964), p=<1e-4 (normal)] | >4096 [0:99 (ranks 0:4950), p=<1e-4 (normal)] | >8192 [0:99 (ranks 0:4950), p=<1e-4 (normal)] |
| GA crossover, tuned | 463.5 [0:100 (ranks 0:5050), p=<1e-4 (normal)] | 1631.5 [4:94 (ranks 32:4819), p=<1e-4 (normal)] | 2957 [5:94 (ranks 100:4850), p=<1e-4 (normal)] |
| GA diffusion, tuned | 169.5 [24:76 (ranks 995.5:4054.5), p=<1e-4 (normal)] | 1486.5 [3:97 (ranks 99:4951), p=<1e-4 (normal)] | 5114.5 [3:97 (ranks 46:5004), p=<1e-4 (normal)] |

Budgets: n=5: B=1024, 100 datasets, n=8: B=4096, 100 datasets, n=10: B=8192, 100 datasets.
A dataset where the exact minimum was not reached counts as B + 1 evaluations. The median is over the runs that finished, [k] their number when it is smaller; the test pairs the datasets where both the method and MH uniform ran, "k pairs" their number when it is smaller than the runs behind the median. Fewer evaluations: the pairs in which the method needed fewer : MH uniform did. Pairs where both count B + 1 are equal and drop out of the counts and of the test, as do other equal pairs.
Wilcoxon signed-rank: equal pairs are dropped first; p from the exact distribution of the statistic (exact) when no two absolute differences are equal and at most 50 pairs differ, otherwise from its normal approximation with the correction for ties (normal).
Ranks x:y beside the counts a:b of the pairs in which each side is ahead: the sums of the ranks of the absolute differences over those pairs, in the same order, equal pairs left out and equal differences given their mean rank. The signed-rank test reads the ranks, not the counts: a side can be ahead in more pairs and behind by the sums of ranks, and the test then leans to the side of the larger sum.

### E3, regime + γ=ln(m)/2, hidden targets: local computations up to the first hit, median over the datasets with a hit [their number]

| method | n=5 | n=8 | n=10 |
|---|---|---|---|
| MH uniform | 60.5 [100] | 308 [99] | 611 [99] |
| MH locally balanced | 66 [63] | 290 [23] | 579 [6] |
| population MH | 72 [100] | 453 [100] | 990.5 [100] |
| MH T=0.3 | 60 [96] | 299.5 [92] | 596 [87] |
| MH T=0.1 | 60 [94] | 294 [89] | 581 [84] |
| GA crossover | 70 [42] | n/a | n/a |
| GA crossover, repair | 76 [98] | 468 [91] | 1015.5 [92] |
| GA diffusion | 61 [99] | 403 [67] | 1216 [39] |
| GA diffusion, repair | 72 [100] | 578.5 [92] | 1863 [27] |
| greedy, restarts | 47 [99] | 136.5 [96] | 257 [94] |
| GA crossover, copies kept | 68 [18] | 261 [1] | n/a |
| GA diffusion, no elitism | 66 [96] | n/a | n/a |
| GA crossover, tuned | 76 [98] | 468 [91] | 1015.5 [92] |
| GA diffusion, tuned | 63 [99] | 398 [96] | 1366.5 [90] |

Budgets: n=5: B=1024, 100 datasets, n=8: B=4096, 100 datasets, n=10: B=8192, 100 datasets.
Local computations are fits and instability evaluations (DagScorer.computation_count) of the method's own scorer.

### E3, regime + γ=ln(m)/2, hidden targets: the final choice (the lowest loss among the graphs the run evaluated, at most B) is the truth: a tie among k graphs scored as a uniform pick, strictly, and against MH uniform

| method | n=5: a tie as a uniform pick | n=5: strictly | n=5: against MH uniform | n=8: a tie as a uniform pick | n=8: strictly | n=8: against MH uniform | n=10: a tie as a uniform pick | n=10: strictly | n=10: against MH uniform |
|---|---|---|---|---|---|---|---|---|---|
| MH uniform | 0.990 | 0.990 | — | 0.960 | 0.960 | — | 0.960 | 0.960 | — |
| MH locally balanced | 0.620 | 0.620 | 0:37 p=<1e-4 | 0.210 | 0.210 | 1:76 p=<1e-4 | 0.050 | 0.050 | 0:91 p=<1e-4 |
| population MH | 0.990 | 0.990 | 0:0 p=1 | 0.970 | 0.970 | 1:0 p=1 | 0.970 | 0.970 | 1:0 p=1 |
| MH T=0.3 | 0.950 | 0.950 | 0:4 p=0.12 | 0.900 | 0.900 | 0:6 p=0.031 | 0.840 | 0.840 | 0:12 p=0.00049 |
| MH T=0.1 | 0.930 | 0.930 | 0:6 p=0.031 | 0.860 | 0.860 | 0:10 p=0.002 | 0.810 | 0.810 | 0:15 p=<1e-4 |
| GA crossover | 0.410 | 0.410 | 0:58 p=<1e-4 | 0.000 | 0.000 | 0:96 p=<1e-4 | 0.000 | 0.000 | 0:96 p=<1e-4 |
| GA crossover, repair | 0.970 | 0.970 | 0:2 p=0.5 | 0.880 | 0.880 | 0:8 p=0.0078 | 0.900 | 0.900 | 0:6 p=0.031 |
| GA diffusion | 0.980 | 0.980 | 0:1 p=1 | 0.640 | 0.640 | 0:32 p=<1e-4 | 0.400 | 0.400 | 1:57 p=<1e-4 |
| GA diffusion, repair | 0.990 | 0.990 | 0:0 p=1 | 0.890 | 0.890 | 1:8 p=0.039 | 0.250 | 0.250 | 1:72 p=<1e-4 |
| greedy, restarts | 0.980 | 0.980 | 0:1 p=1 | 0.930 | 0.930 | 1:4 p=0.38 | 0.910 | 0.910 | 1:6 p=0.12 |
| GA crossover, copies kept | 0.170 | 0.170 | 0:82 p=<1e-4 | 0.010 | 0.010 | 0:95 p=<1e-4 | 0.000 | 0.000 | 0:96 p=<1e-4 |
| GA diffusion, no elitism | 0.950 | 0.950 | 0:4 p=0.12 | 0.000 | 0.000 | 0:96 p=<1e-4 | 0.000 | 0.000 | 0:96 p=<1e-4 |
| GA crossover, tuned | 0.970 | 0.970 | 0:2 p=0.5 | 0.880 | 0.880 | 0:8 p=0.0078 | 0.900 | 0.900 | 0:6 p=0.031 |
| GA diffusion, tuned | 0.980 | 0.980 | 0:1 p=1 | 0.930 | 0.930 | 1:4 p=0.38 | 0.870 | 0.870 | 1:10 p=0.012 |

Budgets: n=5: B=1024, 100 datasets, n=8: B=4096, 100 datasets, n=10: B=8192, 100 datasets.
The final choice is the graph of the lowest loss among the distinct graphs the run evaluated, at most B. When k of them tie that loss, the loss cannot choose between them, and the choice is scored as a uniform pick among the k: it is the truth with chance 1/k when the truth is one of them, else 0, and its Hamming distance to the truth is the mean over the k. Ties: the share of the runs with k > 1.
Strictly: the k tied graphs are one graph and it is the truth, the strict share of successes beside the share with a tie as a uniform pick.
Against MH uniform: where both successes are 0 or 1 on every dataset with an exact reference, McNemar, a:b = datasets where only the method's choice is the truth : only that of MH uniform is, a failed run a miss, [a / b failed] the failed runs of each side; otherwise a success is fractional on some dataset, and the cell is the mean success of the method vs MH uniform, the pairs in which the method's success is higher : that of MH uniform (ranks) and the signed-rank test on the datasets where both finished, [k] their number when it is smaller. p-values are two-sided and not corrected for the number of comparisons.
Wilcoxon signed-rank: equal pairs are dropped first; p from the exact distribution of the statistic (exact) when no two absolute differences are equal and at most 50 pairs differ, otherwise from its normal approximation with the correction for ties (normal).
Ranks x:y beside the counts a:b of the pairs in which each side is ahead: the sums of the ranks of the absolute differences over those pairs, in the same order, equal pairs left out and equal differences given their mean rank. The signed-rank test reads the ranks, not the counts: a side can be ahead in more pairs and behind by the sums of ranks, and the test then leans to the side of the larger sum.
A share of successes counts a failed run as no success, over the datasets that have an exact reference; [k failed] counts such runs. Other cells are over the runs that finished, [k] their number when it is smaller.

### E3, regime + γ=ln(m)/2, hidden targets: structural Hamming distance of the final choice to the truth, mean, a tie among k graphs scored as a uniform pick

| method | n=5 | n=8 | n=10 |
|---|---|---|---|
| MH uniform | 0.01 | 0.05 | 0.10 |
| MH locally balanced | 0.75 | 5.50 | 11.73 |
| population MH | 0.01 | 0.03 | 0.03 |
| MH T=0.3 | 0.10 | 0.43 | 0.80 |
| MH T=0.1 | 0.16 | 0.50 | 1.04 |
| GA crossover | 1.47 | 9.37 | 16.09 |
| GA crossover, repair | 0.03 | 0.67 | 0.84 |
| GA diffusion | 0.05 | 2.04 | 3.69 |
| GA diffusion, repair | 0.01 | 0.33 | 2.46 |
| greedy, restarts | 0.03 | 0.21 | 0.29 |
| GA crossover, copies kept | 2.30 | 10.01 | 16.07 |
| GA diffusion, no elitism | 0.08 | 13.22 | 24.25 |
| GA crossover, tuned | 0.03 | 0.67 | 0.84 |
| GA diffusion, tuned | 0.10 | 0.32 | 0.59 |

Budgets: n=5: B=1024, 100 datasets, n=8: B=4096, 100 datasets, n=10: B=8192, 100 datasets.
The final choice is the graph of the lowest loss among the distinct graphs the run evaluated, at most B. When k of them tie that loss, the loss cannot choose between them, and the choice is scored as a uniform pick among the k: it is the truth with chance 1/k when the truth is one of them, else 0, and its Hamming distance to the truth is the mean over the k. Ties: the share of the runs with k > 1.
A share of successes counts a failed run as no success, over the datasets that have an exact reference; [k failed] counts such runs. Other cells are over the runs that finished, [k] their number when it is smaller.

### E3, regime + γ=ln(m)/2, hidden targets: the final choice is a tie: share of the runs in which k > 1 distinct evaluated graphs share the lowest loss

| method | n=5 | n=8 | n=10 |
|---|---|---|---|
| MH uniform | 0.000 | 0.000 | 0.000 |
| MH locally balanced | 0.000 | 0.000 | 0.000 |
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

### E3, regime + γ=ln(m)/2, hidden targets: calibration of the sampled edge frequencies against the true edges, Brier / expected calibration error

| method | n=5 | n=8 | n=10 |
|---|---|---|---|
| MH uniform | 0.0092 / 0.0270 | 0.0086 / 0.0219 | 0.0104 / 0.0207 |
| MH locally balanced | 0.1491 / 0.0492 | 0.1225 / 0.0701 | 0.1271 / 0.1050 |
| population MH | 0.0117 / 0.0350 | 0.0119 / 0.0348 | 0.0139 / 0.0449 |
| MH T=0.3 | 0.0359 / 0.0342 | 0.0270 / 0.0352 | 0.0297 / 0.0395 |
| MH T=0.1 | 0.0410 / 0.0365 | 0.0339 / 0.0385 | 0.0356 / 0.0445 |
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

### E3, regime + γ=ln(m)/2, hidden targets: calibration of the edge frequencies of the final population (chains, members or local minima), Brier / expected calibration error

| method | n=5 | n=8 | n=10 |
|---|---|---|---|
| MH uniform | 0.0072 / 0.0194 | 0.0064 / 0.0153 | 0.0098 / 0.0209 |
| MH locally balanced | 0.1492 / 0.0448 | 0.1217 / 0.0704 | 0.1253 / 0.1026 |
| population MH | 0.0091 / 0.0329 | 0.0106 / 0.0317 | 0.0128 / 0.0423 |
| MH T=0.3 | 0.0352 / 0.0327 | 0.0267 / 0.0366 | 0.0292 / 0.0393 |
| MH T=0.1 | 0.0406 / 0.0358 | 0.0339 / 0.0379 | 0.0355 / 0.0442 |
| GA crossover | 0.1495 / 0.1537 | 0.2430 / 0.2327 | 0.2447 / 0.2409 |
| GA crossover, repair | 0.0430 / 0.0822 | 0.0186 / 0.0215 | 0.0129 / 0.0135 |
| GA diffusion | 0.0196 / 0.0481 | 0.0533 / 0.0622 | 0.0533 / 0.0589 |
| GA diffusion, repair | 0.0161 / 0.0446 | 0.0099 / 0.0202 | 0.0271 / 0.0372 |
| greedy, restarts | 0.0325 / 0.0567 | 0.0249 / 0.0364 | 0.0271 / 0.0370 |
| GA crossover, copies kept | 0.1920 / 0.1920 | 0.2609 / 0.2609 | 0.2471 / 0.2471 |
| GA diffusion, no elitism | 0.1503 / 0.1343 | 0.3315 / 0.3361 | 0.3556 / 0.3584 |
| GA crossover, tuned | 0.0430 / 0.0822 | 0.0186 / 0.0215 | 0.0129 / 0.0135 |
| GA diffusion, tuned | 0.0223 / 0.0503 | 0.0115 / 0.0225 | 0.0086 / 0.0136 |

Budgets: n=5: B=1024, 100 datasets, n=8: B=4096, 100 datasets, n=10: B=8192, 100 datasets.
A share of successes counts a failed run as no success, over the datasets that have an exact reference; [k failed] counts such runs. Other cells are over the runs that finished, [k] their number when it is smaller.

### E3, regime + γ=ln(m)/2, hidden targets, n=5: the best loss after k evaluations reaches the exact minimum (share)

| method | 16 | 32 | 64 | 128 | 256 | 512 | 1024 |
|---|---|---|---|---|---|---|---|
| MH uniform | 0.000 | 0.010 | 0.040 | 0.500 | 1.000 | 1.000 | 1.000 |
| MH locally balanced | 0.000 | 0.000 | 0.000 | 0.000 | 0.170 | 0.630 | 0.630 |
| population MH | 0.000 | 0.000 | 0.000 | 0.100 | 0.700 | 1.000 | 1.000 |
| MH T=0.3 | 0.000 | 0.010 | 0.050 | 0.500 | 0.960 | 0.960 | 0.960 |
| MH T=0.1 | 0.000 | 0.010 | 0.050 | 0.510 | 0.940 | 0.940 | 0.940 |
| GA crossover | 0.000 | 0.000 | 0.010 | 0.050 | 0.160 | 0.350 | 0.420 |
| GA crossover, repair | 0.000 | 0.000 | 0.000 | 0.000 | 0.060 | 0.600 | 0.980 |
| GA diffusion | 0.000 | 0.000 | 0.020 | 0.120 | 0.600 | 0.950 | 0.990 |
| GA diffusion, repair | 0.000 | 0.000 | 0.000 | 0.070 | 0.620 | 0.990 | 1.000 |
| greedy, restarts | 0.000 | 0.000 | 0.020 | 0.290 | 0.840 | 0.950 | 0.990 |
| GA crossover, copies kept | 0.000 | 0.000 | 0.000 | 0.040 | 0.140 | 0.180 | 0.180 |
| GA diffusion, no elitism | 0.000 | 0.000 | 0.020 | 0.080 | 0.320 | 0.670 | 0.960 |
| GA crossover, tuned | 0.000 | 0.000 | 0.000 | 0.000 | 0.060 | 0.600 | 0.980 |
| GA diffusion, tuned | 0.000 | 0.000 | 0.030 | 0.290 | 0.910 | 0.990 | 0.990 |

The truth is an exact minimiser on 0.990 of the datasets and the unique one on 0.990.
A share of successes counts a failed run as no success, over the datasets that have an exact reference; [k failed] counts such runs. Other cells are over the runs that finished, [k] their number when it is smaller.
Runs that the cap on proposals stopped before B evaluations keep at every later checkpoint the best loss and the mass they had when they stopped: MH uniform 100 of 100; MH locally balanced 99 of 100; population MH 100 of 100; MH T=0.3 100 of 100; MH T=0.1 100 of 100; GA crossover 97 of 100; GA diffusion 88 of 100; GA crossover, copies kept 100 of 100; GA diffusion, tuned 50 of 100.

### E3, regime + γ=ln(m)/2, hidden targets, n=5: mass of π on the graphs evaluated after k evaluations, median [quartiles]

| method | 16 | 32 | 64 | 128 | 256 | 512 | 1024 |
|---|---|---|---|---|---|---|---|
| MH uniform | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.461 [0.000, 0.998] | 1.000 [1.000, 1.000] | 1.000 [1.000, 1.000] | 1.000 [1.000, 1.000] |
| MH locally balanced | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 1.000 [0.000, 1.000] | 1.000 [0.000, 1.000] |
| population MH | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.996 [0.002, 0.999] | 1.000 [1.000, 1.000] | 1.000 [1.000, 1.000] |
| MH T=0.3 | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.459 [0.000, 0.999] | 1.000 [1.000, 1.000] | 1.000 [1.000, 1.000] | 1.000 [1.000, 1.000] |
| MH T=0.1 | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.941 [0.000, 0.999] | 1.000 [1.000, 1.000] | 1.000 [1.000, 1.000] | 1.000 [1.000, 1.000] |
| GA crossover | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 1.000] | 0.000 [0.000, 1.000] |
| GA crossover, repair | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.996 [0.000, 1.000] | 1.000 [1.000, 1.000] |
| GA diffusion | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.996 [0.000, 1.000] | 1.000 [1.000, 1.000] | 1.000 [1.000, 1.000] |
| GA diffusion, repair | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.995 [0.001, 1.000] | 1.000 [1.000, 1.000] | 1.000 [1.000, 1.000] |
| greedy, restarts | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.995] | 1.000 [1.000, 1.000] | 1.000 [1.000, 1.000] | 1.000 [1.000, 1.000] |
| GA crossover, copies kept | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] |
| GA diffusion, no elitism | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.998] | 1.000 [0.002, 1.000] | 1.000 [1.000, 1.000] |
| GA crossover, tuned | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.996 [0.000, 1.000] | 1.000 [1.000, 1.000] |
| GA diffusion, tuned | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.992] | 1.000 [1.000, 1.000] | 1.000 [1.000, 1.000] | 1.000 [1.000, 1.000] |

π(G) ∝ exp(-J(G)) over the DAGs, J the loss of the criterion with its price. The mass of π on the distinct graphs a method evaluated is the accuracy of its weights estimate (each graph weighted by exp(-J)): the total variation of that estimate to π is 1 minus the mass.
Runs that the cap on proposals stopped before B evaluations keep at every later checkpoint the best loss and the mass they had when they stopped: MH uniform 100 of 100; MH locally balanced 99 of 100; population MH 100 of 100; MH T=0.3 100 of 100; MH T=0.1 100 of 100; GA crossover 97 of 100; GA diffusion 88 of 100; GA crossover, copies kept 100 of 100; GA diffusion, tuned 50 of 100.

### E3, regime + γ=ln(m)/2, hidden targets, n=5: cost of the whole run

| method | evaluated graphs, smallest | evaluated graphs, mean | stopped by the cap | proposals, mean | local computations, mean | of them fits | seconds, mean | cyclic children |
|---|---|---|---|---|---|---|---|---|
| MH uniform | 147 | 246 | 1.00 | 51200 | 68 | 68 | 0.92 | — |
| MH locally balanced | 240 | 530 | 0.99 | 50886 | 72 | 72 | 1.77 | — |
| population MH | 276 | 417 | 1.00 | 51200 | 76 | 76 | 1.86 | — |
| MH T=0.3 | 127 | 188 | 1.00 | 51200 | 65 | 65 | 0.91 | — |
| MH T=0.1 | 127 | 184 | 1.00 | 51200 | 64 | 64 | 0.90 | — |
| GA crossover | 348 | 608 | 0.97 | 50561 | 71 | 71 | 0.84 | 0.521 |
| GA crossover, repair | 1024 | 1024 | 0.00 | 5289 | 78 | 78 | 0.21 | 0.527 |
| GA diffusion | 498 | 770 | 0.88 | 49102 | 71 | 71 | 0.70 | 0.535 |
| GA diffusion, repair | 1024 | 1024 | 0.00 | 4664 | 77 | 77 | 0.20 | 0.534 |
| greedy, restarts | 1024 | 1024 | 0.00 | 1529 | 79 | 79 | 0.07 | — |
| GA crossover, copies kept | 155 | 272 | 1.00 | 51200 | 69 | 69 | 0.79 | 0.437 |
| GA diffusion, no elitism | 1024 | 1024 | 0.00 | 21686 | 75 | 75 | 0.35 | 0.540 |
| GA crossover, tuned | 1024 | 1024 | 0.00 | 5289 | 78 | 78 | 0.21 | 0.527 |
| GA diffusion, tuned | 708 | 954 | 0.50 | 45133 | 75 | 75 | 0.81 | 0.177 |

The budget is B=1024 evaluated graphs; a run also stops after 50 B proposals, a cap checked between rounds. Greedy search is charged every move it scanned. Local computations are fits and instability evaluations. Cyclic children: their share among the children of the completed generations of a genetic algorithm, dropped or, with repair, repaired. Every column is over the runs that finished, [k] their number when it is smaller.
The seconds of the methods that read the effect tests of the dataset (GA diffusion; GA diffusion, repair; GA diffusion, no elitism; GA diffusion, tuned) leave the tests out: they are computed once per dataset before the methods run, 2.6e-05 s on average over 100 datasets.

### E3, regime + γ=ln(m)/2, hidden targets, n=5: diversity of the population after k evaluations, distinct graphs / mean edges in which two members differ

| method | 16 | 32 | 64 | 128 | 256 | 512 | 1024 |
|---|---|---|---|---|---|---|---|
| MH uniform | 4.0 / 8.82 | 4.0 / 8.82 | 3.9 / 7.68 | 3.7 / 6.14 | 2.5 / 3.01 [40] | — | — |
| MH locally balanced | 4.0 / 7.14 | 4.0 / 7.14 | 4.0 / 7.14 | 4.0 / 7.14 | 4.0 / 8.05 [99] | 3.8 / 7.86 [48] | 4.0 / 7.67 [1] |
| population MH | 8.0 / 7.52 | 8.0 / 8.03 | 8.0 / 8.62 | 8.0 / 8.79 | 7.2 / 7.05 | 4.2 / 4.88 [4] | — |
| MH T=0.3 | 4.0 / 8.72 | 4.0 / 8.72 | 3.9 / 7.59 | 3.7 / 6.16 [99] | 2.3 / 2.33 [3] | — | — |
| MH T=0.1 | 4.0 / 8.73 | 4.0 / 8.73 | 3.9 / 7.57 | 3.7 / 6.14 [99] | 4.0 / 5.00 [1] | — | — |
| GA crossover | 20.0 / 7.67 | 20.0 / 7.71 | 20.0 / 7.44 | 20.0 / 5.87 | 20.0 / 4.14 | 20.0 / 3.27 [72] | 20.0 / 4.78 [3] |
| GA crossover, repair | 20.0 / 7.77 | 20.0 / 7.77 | 20.0 / 7.57 | 20.0 / 6.83 | 20.0 / 5.19 | 20.0 / 3.79 | 20.0 / 3.30 |
| GA diffusion | 5.0 / 6.31 | 5.0 / 4.71 | 5.0 / 2.59 | 5.0 / 2.21 | 5.0 / 1.98 | 5.0 / 1.88 [98] | 5.0 / 1.60 [12] |
| GA diffusion, repair | 5.0 / 6.71 | 5.0 / 5.95 | 5.0 / 4.78 | 5.0 / 3.13 | 5.0 / 2.10 | 5.0 / 1.85 | 5.0 / 1.86 |
| greedy, restarts | 1.0 / 0.00 | 1.0 / 0.00 | 1.0 / 0.00 | 1.1 / 0.69 | 1.6 / 2.44 | 2.2 / 2.84 | 2.7 / 2.77 |
| GA crossover, copies kept | 19.6 / 7.67 | 19.4 / 7.68 | 18.4 / 7.32 | 15.8 / 5.23 | 9.2 / 2.63 [58] | — | — |
| GA diffusion, no elitism | 4.5 / 6.00 | 4.0 / 3.79 | 3.3 / 1.92 | 3.2 / 1.56 | 3.4 / 1.66 | 3.3 / 1.77 | 3.4 / 1.76 |
| GA crossover, tuned | 20.0 / 7.77 | 20.0 / 7.77 | 20.0 / 7.57 | 20.0 / 6.83 | 20.0 / 5.19 | 20.0 / 3.79 | 20.0 / 3.30 |
| GA diffusion, tuned | 5.0 / 5.53 | 5.0 / 4.48 | 5.0 / 3.33 | 5.0 / 2.56 | 5.0 / 1.91 | 5.0 / 1.86 | 5.0 / 2.09 [50] |

The population is the current state of each chain, the members of population MH and of a genetic algorithm, and the local minima of the climbs of greedy search that finished. A reversed edge counts twice. Read at the end of the round in which the method reached k evaluations, so a population may be that of a few more.
Over the runs that finished and reached k evaluations, [k] their number when it is smaller.
greedy, restarts: no climb finished on 0 of 100 datasets; there its population is the lowest graph it evaluated.

### E3, regime + γ=ln(m)/2, hidden targets, n=5: units of time since the lowest loss in the population last fell / units elapsed, medians

| method (unit) | 16 | 32 | 64 | 128 | 256 | 512 | 1024 |
|---|---|---|---|---|---|---|---|
| MH uniform (steps of each chain) | 2 / 16 | 2 / 16 | 4 / 32 | 12 / 48 | 3638 / 3736 [40] | — | — |
| MH locally balanced (steps of each chain) | 0 / 1 | 0 / 1 | 0 / 1 | 0 / 1 | 0 / 4 [99] | 701 / 752 [48] | 4486 / 4943 [1] |
| population MH (steps of the population) | 8 / 16 | 14 / 32 | 18 / 80 | 36 / 176 | 112 / 416 | 25517 / 26200 [4] | — |
| MH T=0.3 (steps of each chain) | 2 / 16 | 2 / 16 | 4 / 32 | 12 / 48 [99] | 77 / 128 [3] | — | — |
| MH T=0.1 (steps of each chain) | 2 / 16 | 2 / 16 | 4 / 32 | 12 / 48 [99] | 39 / 112 [1] | — | — |
| GA crossover (generations) | 1 / 1 | 1 / 2 | 2 / 5 | 2 / 13 | 9 / 34 | 109 / 157 [72] | 1387 / 1470 [3] |
| GA crossover, repair (generations) | 1 / 1 | 1 / 1 | 1 / 3 | 1 / 6 | 2 / 14 | 9 / 36 | 148 / 179 |
| GA diffusion (generations) | 0 / 2 | 0 / 5 | 3 / 14 | 8 / 40 | 28 / 132 | 544 / 642 [98] | 1612 / 1704 [12] |
| GA diffusion, repair (generations) | 0 / 1 | 0 / 2 | 0 / 5 | 1 / 10 | 4 / 22 | 48 / 66 | 218 / 238 |
| greedy, restarts (climbs) | 0 / 1 | 0 / 1 | 0 / 1 | 0 / 1 | 1 / 3 | 4 / 5 | 10 / 11 |
| GA crossover, copies kept (generations) | 1 / 1 | 1 / 2 | 2 / 5 | 2 / 13 | 7 / 37 [58] | — | — |
| GA diffusion, no elitism (generations) | 0 / 2 | 1 / 5 | 3 / 14 | 12 / 40 | 32 / 115 | 154 / 318 | 829 / 1038 |
| GA crossover, tuned (generations) | 1 / 1 | 1 / 1 | 1 / 3 | 1 / 6 | 2 / 14 | 9 / 36 | 148 / 179 |
| GA diffusion, tuned (generations) | 0 / 2 | 0 / 6 | 1 / 13 | 4 / 31 | 42 / 85 | 464 / 508 | 1902 / 1965 [50] |

Read at the end of the round in which the method reached k evaluations, so a population may be that of a few more. A loss that ties the lowest one is no improvement. Over the runs that finished and reached k evaluations, [k] their number when it is smaller.

### E3 e3p_n5_hidden: failures (variant, cause, count)

| variant | cause | count |
|---|---|---|
| none |  | 0 |

### E3, regime + γ=ln(m)/2, hidden targets, n=8: the best loss after k evaluations reaches the exact minimum (share)

| method | 64 | 128 | 256 | 512 | 1024 | 2048 | 4096 |
|---|---|---|---|---|---|---|---|
| MH uniform | 0.000 | 0.000 | 0.020 | 0.150 | 0.880 | 0.990 | 0.990 |
| MH locally balanced | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.140 | 0.230 |
| population MH | 0.000 | 0.000 | 0.000 | 0.010 | 0.170 | 0.950 | 1.000 |
| MH T=0.3 | 0.000 | 0.000 | 0.010 | 0.140 | 0.860 | 0.920 | 0.920 |
| MH T=0.1 | 0.000 | 0.000 | 0.010 | 0.140 | 0.880 | 0.890 | 0.890 |
| GA crossover | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| GA crossover, repair | 0.000 | 0.000 | 0.000 | 0.000 | 0.150 | 0.660 | 0.910 |
| GA diffusion | 0.000 | 0.000 | 0.000 | 0.000 | 0.060 | 0.270 | 0.670 |
| GA diffusion, repair | 0.000 | 0.000 | 0.000 | 0.000 | 0.020 | 0.420 | 0.920 |
| greedy, restarts | 0.000 | 0.000 | 0.000 | 0.180 | 0.620 | 0.850 | 0.960 |
| GA crossover, copies kept | 0.000 | 0.000 | 0.000 | 0.010 | 0.010 | 0.010 | 0.010 |
| GA diffusion, no elitism | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| GA crossover, tuned | 0.000 | 0.000 | 0.000 | 0.000 | 0.150 | 0.660 | 0.910 |
| GA diffusion, tuned | 0.000 | 0.000 | 0.000 | 0.000 | 0.130 | 0.830 | 0.960 |

The truth is an exact minimiser on 0.970 of the datasets and the unique one on 0.970.
A share of successes counts a failed run as no success, over the datasets that have an exact reference; [k failed] counts such runs. Other cells are over the runs that finished, [k] their number when it is smaller.
Runs that the cap on proposals stopped before B evaluations keep at every later checkpoint the best loss and the mass they had when they stopped: MH uniform 99 of 100; MH locally balanced 25 of 100; population MH 76 of 100; MH T=0.3 100 of 100; MH T=0.1 100 of 100; GA crossover 65 of 100; GA crossover, copies kept 100 of 100.

### E3, regime + γ=ln(m)/2, hidden targets, n=8: mass of π on the graphs evaluated after k evaluations, median [quartiles]

| method | 64 | 128 | 256 | 512 | 1024 | 2048 | 4096 |
|---|---|---|---|---|---|---|---|
| MH uniform | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.001] | 0.999 [0.996, 0.999] | 1.000 [1.000, 1.000] | 1.000 [1.000, 1.000] |
| MH locally balanced | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.002] |
| population MH | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.003] | 0.999 [0.998, 1.000] | 1.000 [1.000, 1.000] |
| MH T=0.3 | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.001] | 0.999 [0.997, 0.999] | 0.999 [0.998, 0.999] | 0.999 [0.998, 0.999] |
| MH T=0.1 | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.001] | 0.999 [0.996, 0.999] | 0.999 [0.997, 0.999] | 0.999 [0.997, 0.999] |
| GA crossover | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] |
| GA crossover, repair | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.994 [0.000, 1.000] | 1.000 [1.000, 1.000] |
| GA diffusion | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.942] | 0.996 [0.000, 1.000] |
| GA diffusion, repair | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.009 [0.000, 0.962] | 0.994 [0.987, 0.997] |
| greedy, restarts | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.997 [0.000, 0.999] | 0.999 [0.998, 0.999] | 0.999 [0.999, 1.000] |
| GA crossover, copies kept | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] |
| GA diffusion, no elitism | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] |
| GA crossover, tuned | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.994 [0.000, 1.000] | 1.000 [1.000, 1.000] |
| GA diffusion, tuned | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.998 [0.986, 1.000] | 1.000 [1.000, 1.000] |

π(G) ∝ exp(-J(G)) over the DAGs, J the loss of the criterion with its price. The mass of π on the distinct graphs a method evaluated is the accuracy of its weights estimate (each graph weighted by exp(-J)): the total variation of that estimate to π is 1 minus the mass.
Runs that the cap on proposals stopped before B evaluations keep at every later checkpoint the best loss and the mass they had when they stopped: MH uniform 99 of 100; MH locally balanced 25 of 100; population MH 76 of 100; MH T=0.3 100 of 100; MH T=0.1 100 of 100; GA crossover 65 of 100; GA crossover, copies kept 100 of 100.

### E3, regime + γ=ln(m)/2, hidden targets, n=8: cost of the whole run

| method | evaluated graphs, smallest | evaluated graphs, mean | stopped by the cap | proposals, mean | local computations, mean | of them fits | seconds, mean | cyclic children |
|---|---|---|---|---|---|---|---|---|
| MH uniform | 1006 | 2371 | 0.99 | 204329 | 386 | 386 | 5.90 | — |
| MH locally balanced | 964 | 3618 | 0.25 | 69025 | 368 | 368 | 4.77 | — |
| population MH | 2429 | 3490 | 0.76 | 185835 | 522 | 522 | 11.95 | — |
| MH T=0.3 | 475 | 976 | 1.00 | 204800 | 319 | 319 | 5.30 | — |
| MH T=0.1 | 507 | 902 | 1.00 | 204800 | 313 | 313 | 5.29 | — |
| GA crossover | 2233 | 3629 | 0.65 | 173465 | 359 | 359 | 5.50 | 0.423 |
| GA crossover, repair | 4096 | 4096 | 0.00 | 15125 | 512 | 512 | 0.99 | 0.374 |
| GA diffusion | 4096 | 4096 | 0.00 | 26785 | 439 | 439 | 0.94 | 0.768 |
| GA diffusion, repair | 4096 | 4096 | 0.00 | 4498 | 627 | 627 | 0.74 | 0.749 |
| greedy, restarts | 4096 | 4096 | 0.00 | 4504 | 459 | 459 | 0.37 | — |
| GA crossover, copies kept | 679 | 965 | 1.00 | 204800 | 315 | 315 | 5.34 | 0.387 |
| GA diffusion, no elitism | 4096 | 4096 | 0.00 | 25296 | 991 | 991 | 1.36 | 0.811 |
| GA crossover, tuned | 4096 | 4096 | 0.00 | 15125 | 512 | 512 | 0.99 | 0.374 |
| GA diffusion, tuned | 4096 | 4096 | 0.00 | 16902 | 472 | 472 | 0.68 | 0.279 |

The budget is B=4096 evaluated graphs; a run also stops after 50 B proposals, a cap checked between rounds. Greedy search is charged every move it scanned. Local computations are fits and instability evaluations. Cyclic children: their share among the children of the completed generations of a genetic algorithm, dropped or, with repair, repaired. Every column is over the runs that finished, [k] their number when it is smaller.
The seconds of the methods that read the effect tests of the dataset (GA diffusion; GA diffusion, repair; GA diffusion, no elitism; GA diffusion, tuned) leave the tests out: they are computed once per dataset before the methods run, 2.7e-05 s on average over 100 datasets.

### E3, regime + γ=ln(m)/2, hidden targets, n=8: diversity of the population after k evaluations, distinct graphs / mean edges in which two members differ

| method | 64 | 128 | 256 | 512 | 1024 | 2048 | 4096 |
|---|---|---|---|---|---|---|---|
| MH uniform | 4.0 / 21.70 | 4.0 / 22.19 | 4.0 / 20.38 | 4.0 / 15.56 | 3.1 / 6.88 [99] | 2.7 / 5.34 [69] | 4.0 / 5.50 [1] |
| MH locally balanced | 4.0 / 18.46 | 4.0 / 18.46 | 4.0 / 18.46 | 4.0 / 19.23 | 4.0 / 20.59 [99] | 4.0 / 19.17 [88] | 3.9 / 17.58 [75] |
| population MH | 8.0 / 21.08 | 8.0 / 22.19 | 8.0 / 22.83 | 8.0 / 21.51 | 7.9 / 16.25 | 5.3 / 7.74 | 5.4 / 8.42 [24] |
| MH T=0.3 | 4.0 / 21.73 | 4.0 / 22.23 | 4.0 / 20.14 | 4.0 / 15.24 [99] | 3.2 / 8.90 [39] | — | — |
| MH T=0.1 | 4.0 / 21.71 | 4.0 / 22.27 | 4.0 / 20.09 | 4.0 / 15.23 [99] | 3.0 / 8.01 [18] | — | — |
| GA crossover | 20.0 / 16.93 | 20.0 / 10.44 | 20.0 / 6.28 | 20.0 / 4.34 | 20.0 / 2.47 | 20.0 / 2.25 | 20.0 / 2.03 [35] |
| GA crossover, repair | 20.0 / 18.37 | 20.0 / 15.16 | 20.0 / 9.48 | 20.0 / 6.58 | 20.0 / 4.23 | 20.0 / 2.54 | 20.0 / 2.02 |
| GA diffusion | 5.0 / 5.32 | 5.0 / 3.83 | 5.0 / 3.30 | 5.0 / 2.77 | 5.0 / 2.53 | 5.0 / 2.08 | 5.0 / 1.76 |
| GA diffusion, repair | 5.0 / 10.13 | 5.0 / 7.96 | 5.0 / 6.24 | 5.0 / 4.95 | 5.0 / 3.74 | 5.0 / 2.18 | 5.0 / 1.69 |
| greedy, restarts | 1.0 / 0.00 | 1.0 / 0.00 | 1.0 / 0.00 | 1.0 / 0.18 | 1.4 / 3.90 | 1.8 / 5.16 | 2.4 / 6.00 |
| GA crossover, copies kept | 18.9 / 16.16 | 18.7 / 9.09 | 18.6 / 5.64 | 17.0 / 3.78 | 7.5 / 1.59 [29] | — | — |
| GA diffusion, no elitism | 4.0 / 7.59 | 4.0 / 7.61 | 4.1 / 7.15 | 4.1 / 7.64 | 4.2 / 7.60 | 4.0 / 7.72 | 3.8 / 7.96 |
| GA crossover, tuned | 20.0 / 18.37 | 20.0 / 15.16 | 20.0 / 9.48 | 20.0 / 6.58 | 20.0 / 4.23 | 20.0 / 2.54 | 20.0 / 2.02 |
| GA diffusion, tuned | 5.0 / 8.22 | 5.0 / 7.61 | 5.0 / 5.46 | 5.0 / 4.05 | 5.0 / 3.03 | 5.0 / 1.76 | 5.0 / 1.64 |

The population is the current state of each chain, the members of population MH and of a genetic algorithm, and the local minima of the climbs of greedy search that finished. A reversed edge counts twice. Read at the end of the round in which the method reached k evaluations, so a population may be that of a few more.
Over the runs that finished and reached k evaluations, [k] their number when it is smaller.
greedy, restarts: no climb finished on 0 of 100 datasets; there its population is the lowest graph it evaluated.

### E3, regime + γ=ln(m)/2, hidden targets, n=8: units of time since the lowest loss in the population last fell / units elapsed, medians

| method (unit) | 64 | 128 | 256 | 512 | 1024 | 2048 | 4096 |
|---|---|---|---|---|---|---|---|
| MH uniform (steps of each chain) | 1 / 16 | 2 / 48 | 4 / 80 | 10 / 160 | 558 / 768 [99] | 18561 / 19296 [69] | 39107 / 39440 [1] |
| MH locally balanced (steps of each chain) | 0 / 1 | 0 / 1 | 0 / 1 | 0 / 2 | 0 / 6 [99] | 10 / 56 [88] | 1002 / 2301 [75] |
| population MH (steps of the population) | 20 / 80 | 17 / 160 | 24 / 320 | 54 / 672 | 167 / 1440 | 3303 / 5032 | 134724 / 143320 [24] |
| MH T=0.3 (steps of each chain) | 1 / 16 | 2 / 48 | 4 / 80 | 12 / 160 [99] | 281 / 592 [39] | — | — |
| MH T=0.1 (steps of each chain) | 1 / 16 | 2 / 48 | 4 / 80 | 14 / 160 [99] | 212 / 544 [18] | — | — |
| GA crossover (generations) | 2 / 7 | 2 / 14 | 2 / 28 | 2 / 55 | 31 / 116 | 604 / 686 | 5277 / 5346 [35] |
| GA crossover, repair (generations) | 2 / 3 | 1 / 6 | 1 / 13 | 1 / 27 | 2 / 56 | 36 / 128 | 615 / 716 |
| GA diffusion (generations) | 1 / 17 | 4 / 42 | 7 / 90 | 12 / 179 | 20 / 344 | 46 / 647 | 388 / 1219 |
| GA diffusion, repair (generations) | 0 / 4 | 0 / 7 | 0 / 14 | 1 / 27 | 3 / 54 | 15 / 109 | 110 / 226 |
| greedy, restarts (climbs) | 0 / 1 | 0 / 1 | 0 / 1 | 0 / 1 | 1 / 2 | 2 / 3 | 4 / 6 |
| GA crossover, copies kept (generations) | 1 / 7 | 1 / 14 | 1 / 29 | 2 / 56 | 20 / 123 [29] | — | — |
| GA diffusion, no elitism (generations) | 4 / 15 | 13 / 34 | 29 / 75 | 78 / 156 | 164 / 313 | 355 / 630 | 734 / 1262 |
| GA crossover, tuned (generations) | 2 / 3 | 1 / 6 | 1 / 13 | 1 / 27 | 2 / 56 | 36 / 128 | 615 / 716 |
| GA diffusion, tuned (generations) | 0 / 2 | 0 / 3 | 0 / 5 | 0 / 10 | 0 / 21 | 17 / 48 | 140 / 170 |

Read at the end of the round in which the method reached k evaluations, so a population may be that of a few more. A loss that ties the lowest one is no improvement. Over the runs that finished and reached k evaluations, [k] their number when it is smaller.

### E3 e3p_n8_hidden: failures (variant, cause, count)

| variant | cause | count |
|---|---|---|
| none |  | 0 |

### E3, regime + γ=ln(m)/2, hidden targets, n=10: the best loss after k evaluations reaches the exact minimum (share)

| method | 128 | 256 | 512 | 1024 | 2048 | 4096 | 8192 |
|---|---|---|---|---|---|---|---|
| MH uniform | 0.000 | 0.000 | 0.000 | 0.060 | 0.850 | 0.970 | 0.990 |
| MH locally balanced | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.030 | 0.060 |
| population MH | 0.000 | 0.000 | 0.000 | 0.000 | 0.280 | 0.970 | 1.000 |
| MH T=0.3 | 0.000 | 0.000 | 0.000 | 0.070 | 0.820 | 0.870 | 0.870 |
| MH T=0.1 | 0.000 | 0.000 | 0.000 | 0.110 | 0.830 | 0.840 | 0.840 |
| GA crossover | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| GA crossover, repair | 0.000 | 0.000 | 0.000 | 0.000 | 0.190 | 0.740 | 0.920 |
| GA diffusion | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.070 | 0.390 |
| GA diffusion, repair | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.020 | 0.270 |
| greedy, restarts | 0.000 | 0.000 | 0.000 | 0.140 | 0.580 | 0.780 | 0.940 |
| GA crossover, copies kept | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| GA diffusion, no elitism | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| GA crossover, tuned | 0.000 | 0.000 | 0.000 | 0.000 | 0.190 | 0.740 | 0.920 |
| GA diffusion, tuned | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.150 | 0.900 |

The truth is an exact minimiser on 0.970 of the datasets and the unique one on 0.970.
A share of successes counts a failed run as no success, over the datasets that have an exact reference; [k failed] counts such runs. Other cells are over the runs that finished, [k] their number when it is smaller.
Runs that the cap on proposals stopped before B evaluations keep at every later checkpoint the best loss and the mass they had when they stopped: MH uniform 74 of 100; MH locally balanced 31 of 100; population MH 20 of 100; MH T=0.3 100 of 100; MH T=0.1 100 of 100; GA crossover 72 of 100; GA crossover, copies kept 100 of 100.

### E3, regime + γ=ln(m)/2, hidden targets, n=10: mass of π on the graphs evaluated after k evaluations, median [quartiles]

| method | 128 | 256 | 512 | 1024 | 2048 | 4096 | 8192 |
|---|---|---|---|---|---|---|---|
| MH uniform | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.997 [0.987, 0.998] | 0.999 [0.999, 1.000] | 1.000 [1.000, 1.000] |
| MH locally balanced | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] |
| population MH | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.842] | 0.997 [0.994, 0.999] | 1.000 [0.999, 1.000] |
| MH T=0.3 | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.995 [0.989, 0.998] | 0.996 [0.992, 0.998] | 0.996 [0.992, 0.998] |
| MH T=0.1 | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.995 [0.987, 0.998] | 0.996 [0.991, 0.998] | 0.996 [0.991, 0.998] |
| GA crossover | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] |
| GA crossover, repair | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.001] | 0.997 [0.356, 0.999] | 1.000 [0.999, 1.000] |
| GA diffusion | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.003 [0.000, 0.954] |
| GA diffusion, repair | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.006 [0.000, 0.832] |
| greedy, restarts | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.988 [0.000, 0.996] | 0.996 [0.975, 0.998] | 0.997 [0.993, 0.998] |
| GA crossover, copies kept | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] |
| GA diffusion, no elitism | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] |
| GA crossover, tuned | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.001] | 0.997 [0.356, 0.999] | 1.000 [0.999, 1.000] |
| GA diffusion, tuned | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.003] | 0.989 [0.974, 0.996] |

π(G) ∝ exp(-J(G)) over the DAGs, J the loss of the criterion with its price. The mass of π on the distinct graphs a method evaluated is the accuracy of its weights estimate (each graph weighted by exp(-J)): the total variation of that estimate to π is 1 minus the mass.
Runs that the cap on proposals stopped before B evaluations keep at every later checkpoint the best loss and the mass they had when they stopped: MH uniform 74 of 100; MH locally balanced 31 of 100; population MH 20 of 100; MH T=0.3 100 of 100; MH T=0.1 100 of 100; GA crossover 72 of 100; GA crossover, copies kept 100 of 100.

### E3, regime + γ=ln(m)/2, hidden targets, n=10: cost of the whole run

| method | evaluated graphs, smallest | evaluated graphs, mean | stopped by the cap | proposals, mean | local computations, mean | of them fits | seconds, mean | cyclic children |
|---|---|---|---|---|---|---|---|---|
| MH uniform | 4050 | 6659 | 0.74 | 372268 | 835 | 835 | 18.13 | — |
| MH locally balanced | 1697 | 6655 | 0.31 | 145215 | 650 | 650 | 13.96 | — |
| population MH | 6331 | 8049 | 0.20 | 232149 | 1168 | 1168 | 25.78 | — |
| MH T=0.3 | 1250 | 1939 | 1.00 | 409600 | 634 | 634 | 14.06 | — |
| MH T=0.1 | 1129 | 1739 | 1.00 | 409600 | 613 | 613 | 13.87 | — |
| GA crossover | 3647 | 6906 | 0.72 | 361920 | 650 | 650 | 17.92 | 0.404 |
| GA crossover, repair | 8192 | 8192 | 0.00 | 35020 | 1117 | 1117 | 2.97 | 0.329 |
| GA diffusion | 8192 | 8192 | 0.00 | 80853 | 1257 | 1257 | 3.72 | 0.881 |
| GA diffusion, repair | 8192 | 8192 | 0.00 | 8256 | 2084 | 2084 | 2.59 | 0.874 |
| greedy, restarts | 8192 | 8192 | 0.00 | 8640 | 884 | 884 | 0.81 | — |
| GA crossover, copies kept | 1249 | 1674 | 1.00 | 409600 | 551 | 551 | 14.66 | 0.374 |
| GA diffusion, no elitism | 8192 | 8192 | 0.00 | 114211 | 4628 | 4628 | 7.95 | 0.925 |
| GA crossover, tuned | 8192 | 8192 | 0.00 | 35020 | 1117 | 1117 | 2.97 | 0.329 |
| GA diffusion, tuned | 8192 | 8192 | 0.00 | 12967 | 1474 | 1474 | 1.62 | 0.396 |

The budget is B=8192 evaluated graphs; a run also stops after 50 B proposals, a cap checked between rounds. Greedy search is charged every move it scanned. Local computations are fits and instability evaluations. Cyclic children: their share among the children of the completed generations of a genetic algorithm, dropped or, with repair, repaired. Every column is over the runs that finished, [k] their number when it is smaller.
The seconds of the methods that read the effect tests of the dataset (GA diffusion; GA diffusion, repair; GA diffusion, no elitism; GA diffusion, tuned) leave the tests out: they are computed once per dataset before the methods run, 3.8e-05 s on average over 100 datasets.

### E3, regime + γ=ln(m)/2, hidden targets, n=10: diversity of the population after k evaluations, distinct graphs / mean edges in which two members differ

| method | 128 | 256 | 512 | 1024 | 2048 | 4096 | 8192 |
|---|---|---|---|---|---|---|---|
| MH uniform | 4.0 / 34.26 | 4.0 / 33.57 | 4.0 / 30.51 | 4.0 / 21.23 | 3.2 / 11.14 | 2.9 / 7.01 [99] | 3.4 / 9.83 [26] |
| MH locally balanced | 4.0 / 29.17 | 4.0 / 29.17 | 4.0 / 29.17 | 4.0 / 30.63 | 4.0 / 32.44 [98] | 4.0 / 29.77 [73] | 4.0 / 27.73 [69] |
| population MH | 8.0 / 33.91 | 8.0 / 34.97 | 8.0 / 34.57 | 8.0 / 30.65 | 8.0 / 22.03 | 5.8 / 11.90 | 4.6 / 9.14 [80] |
| MH T=0.3 | 4.0 / 34.09 | 4.0 / 33.56 | 4.0 / 30.31 | 4.0 / 21.32 | 3.4 / 16.97 [30] | — | — |
| MH T=0.1 | 4.0 / 34.03 | 4.0 / 33.47 | 4.0 / 29.94 | 4.0 / 20.83 | 3.6 / 15.50 [9] | — | — |
| GA crossover | 20.0 / 13.96 | 20.0 / 7.18 | 20.0 / 6.09 | 20.0 / 4.05 | 20.0 / 2.22 | 20.0 / 2.20 [94] | 20.0 / 2.03 [28] |
| GA crossover, repair | 20.0 / 23.57 | 20.0 / 13.67 | 20.0 / 8.67 | 20.0 / 6.34 | 20.0 / 3.94 | 20.0 / 2.14 | 20.0 / 2.00 |
| GA diffusion | 5.0 / 6.03 | 5.0 / 5.50 | 5.0 / 4.55 | 5.0 / 3.86 | 5.0 / 3.58 | 5.0 / 2.78 | 5.0 / 1.98 |
| GA diffusion, repair | 5.0 / 13.58 | 5.0 / 10.84 | 5.0 / 9.42 | 5.0 / 6.78 | 5.0 / 6.01 | 5.0 / 3.92 | 5.0 / 2.63 |
| greedy, restarts | 1.0 / 0.00 | 1.0 / 0.00 | 1.0 / 0.00 | 1.0 / 0.00 | 1.4 / 5.04 | 1.9 / 9.38 | 2.4 / 10.21 |
| GA crossover, copies kept | 18.9 / 11.54 | 19.0 / 6.59 | 18.9 / 5.69 | 17.5 / 3.45 | 7.8 / 1.59 [9] | — | — |
| GA diffusion, no elitism | 2.5 / 6.72 | 2.4 / 6.07 | 2.5 / 6.39 | 2.6 / 7.48 | 2.5 / 6.15 | 2.3 / 5.59 | 1.8 / 3.80 |
| GA crossover, tuned | 20.0 / 23.57 | 20.0 / 13.67 | 20.0 / 8.67 | 20.0 / 6.34 | 20.0 / 3.94 | 20.0 / 2.14 | 20.0 / 2.00 |
| GA diffusion, tuned | 20.0 / 23.94 | 20.0 / 17.30 | 20.0 / 13.06 | 20.0 / 9.44 | 20.0 / 7.67 | 20.0 / 4.41 | 20.0 / 2.05 |

The population is the current state of each chain, the members of population MH and of a genetic algorithm, and the local minima of the climbs of greedy search that finished. A reversed edge counts twice. Read at the end of the round in which the method reached k evaluations, so a population may be that of a few more.
Over the runs that finished and reached k evaluations, [k] their number when it is smaller.
greedy, restarts: no climb finished on 0 of 100 datasets; there its population is the lowest graph it evaluated.

### E3, regime + γ=ln(m)/2, hidden targets, n=10: units of time since the lowest loss in the population last fell / units elapsed, medians

| method (unit) | 128 | 256 | 512 | 1024 | 2048 | 4096 | 8192 |
|---|---|---|---|---|---|---|---|
| MH uniform (steps of each chain) | 2 / 32 | 3 / 80 | 5 / 144 | 14 / 304 | 850 / 1312 | 18561 / 19056 [99] | 67484 / 70684 [26] |
| MH locally balanced (steps of each chain) | 0 / 1 | 0 / 1 | 0 / 1 | 0 / 3 | 0 / 8 [98] | 14 / 66 [73] | 619 / 1272 [69] |
| population MH (steps of the population) | 17 / 160 | 22 / 320 | 27 / 656 | 66 / 1360 | 184 / 2848 | 6234 / 9400 | 163388 / 166378 [80] |
| MH T=0.3 (steps of each chain) | 2 / 32 | 3 / 80 | 6 / 144 | 15 / 304 | 1850 / 3848 [30] | — | — |
| MH T=0.1 (steps of each chain) | 2 / 32 | 4 / 80 | 5 / 144 | 15 / 304 | 948 / 1616 [9] | — | — |
| GA crossover (generations) | 1 / 17 | 1 / 30 | 1 / 56 | 3 / 107 | 92 / 231 | 1473 / 1627 [94] | 11741 / 11878 [28] |
| GA crossover, repair (generations) | 1 / 6 | 1 / 13 | 1 / 26 | 1 / 54 | 3 / 111 | 114 / 276 | 1462 / 1642 |
| GA diffusion (generations) | 7 / 91 | 11 / 204 | 18 / 399 | 24 / 760 | 42 / 1365 | 88 / 2296 | 380 / 3804 |
| GA diffusion, repair (generations) | 0 / 7 | 1 / 13 | 1 / 26 | 2 / 52 | 5 / 103 | 12 / 207 | 60 / 413 |
| greedy, restarts (climbs) | 0 / 1 | 0 / 1 | 0 / 1 | 0 / 1 | 1 / 2 | 2 / 3 | 3 / 5 |
| GA crossover, copies kept (generations) | 1 / 16 | 1 / 30 | 1 / 56 | 4 / 105 | 56 / 249 [9] | — | — |
| GA diffusion, no elitism (generations) | 32 / 71 | 66 / 162 | 180 / 342 | 338 / 702 | 772 / 1422 | 1531 / 2853 | 2790 / 5709 |
| GA crossover, tuned (generations) | 1 / 6 | 1 / 13 | 1 / 26 | 1 / 54 | 3 / 111 | 114 / 276 | 1462 / 1642 |
| GA diffusion, tuned (generations) | 0 / 2 | 0 / 4 | 0 / 8 | 0 / 15 | 0 / 30 | 1 / 60 | 55 / 129 |

Read at the end of the round in which the method reached k evaluations, so a population may be that of a few more. A loss that ties the lowest one is no improvement. Over the runs that finished and reached k evaluations, [k] their number when it is smaller.

### E3 e3p_n10_hidden: failures (variant, cause, count)

| variant | cause | count |
|---|---|---|
| none |  | 0 |

### E3, pooled + γ=ln(m)/2, 1 random target, known: the exact minimum is reached within the budget (share)

| method | n=5 | n=8 | n=10 |
|---|---|---|---|
| MH uniform | 0.980 | 0.880 | 0.720 |
| MH locally balanced | 0.840 | 0.290 | 0.100 |
| population MH | 1.000 | 0.880 | 0.800 |
| MH T=0.3 | 0.900 | 0.710 | 0.580 |
| MH T=0.1 | 0.880 | 0.630 | 0.460 |
| GA crossover | 0.570 | 0.050 | 0.000 |
| GA crossover, repair | 0.900 | 0.570 | 0.430 |
| GA diffusion | 0.810 | 0.250 | 0.040 |
| GA diffusion, repair | 0.880 | 0.410 | 0.140 |
| greedy, restarts | 0.930 | 0.430 | 0.230 |
| GA crossover, copies kept | 0.440 | 0.050 | 0.010 |
| GA diffusion, no elitism | 0.800 | 0.000 | 0.000 |
| GA crossover, tuned | 0.900 | 0.570 | 0.430 |
| GA diffusion, tuned | 0.980 | 0.620 | 0.400 |

Budgets: n=5: B=1024, 100 datasets, n=8: B=4096, 100 datasets, n=10: B=8192, 100 datasets.
The exact minimum is the least loss of the criterion with its price over every DAG, from its table of local scores.
A share of successes counts a failed run as no success, over the datasets that have an exact reference; [k failed] counts such runs. Other cells are over the runs that finished, [k] their number when it is smaller.

### E3, pooled + γ=ln(m)/2, 1 random target, known: evaluations to the first hit of the exact minimum, median [fewer evaluations: the method : MH uniform (ranks), Wilcoxon p against MH uniform]

| method | n=5 | n=8 | n=10 |
|---|---|---|---|
| MH uniform | 156.5 | 1054.5 | 2542 |
| MH locally balanced | 361.5 [8:90 (ranks 104:4747), p=<1e-4 (normal)] | >4096 [3:86 (ranks 12:3993), p=<1e-4 (normal)] | >8192 [1:72 (ranks 6:2695), p=<1e-4 (normal)] |
| population MH | 236.5 [23:75 (ranks 894:3957), p=<1e-4 (normal)] | 1391 [29:68 (ranks 1483:3270), p=0.0013 (normal)] | 3924.5 [34:55 (ranks 1564:2441), p=0.073 (normal)] |
| MH T=0.3 | 149 [44:26 (ranks 1385.5:1099.5), p=0.4 (normal)] | 943 [49:41 (ranks 1826.5:2268.5), p=0.37 (normal)] | 2973.5 [34:44 (ranks 1254:1827), p=0.15 (normal)] |
| MH T=0.1 | 148.5 [44:33 (ranks 1577.5:1425.5), p=0.7 (normal)] | 977 [41:47 (ranks 1459.5:2456.5), p=0.038 (normal)] | >8192 [27:48 (ranks 823.5:2026.5), p=0.0015 (normal)] |
| GA crossover | 433.5 [13:87 (ranks 315.5:4734.5), p=<1e-4 (normal)] | >4096 [3:85 (ranks 16:3900), p=<1e-4 (normal)] | >8192 [0:72 (ranks 0:2628), p=<1e-4 (normal)] |
| GA crossover, repair | 470 [9:91 (ranks 235:4815), p=<1e-4 (normal)] | 3152.5 [12:79 (ranks 345:3841), p=<1e-4 (normal)] | >8192 [11:64 (ranks 223:2627), p=<1e-4 (normal)] |
| GA diffusion | 282 [30:68 (ranks 824:4027), p=<1e-4 (normal)] | >4096 [4:85 (ranks 95:3910), p=<1e-4 (normal)] | >8192 [0:72 (ranks 0:2628), p=<1e-4 (normal)] |
| GA diffusion, repair | 250.5 [19:79 (ranks 595.5:4255.5), p=<1e-4 (normal)] | >4096 [4:84 (ranks 70:3846), p=<1e-4 (normal)] | >8192 [1:72 (ranks 4:2697), p=<1e-4 (normal)] |
| greedy, restarts | 194.5 [34:65 (ranks 1294.5:3655.5), p=<1e-4 (normal)] | >4096 [24:66 (ranks 596:3499), p=<1e-4 (normal)] | >8192 [15:59 (ranks 257:2518), p=<1e-4 (normal)] |
| GA crossover, copies kept | >1024 [11:88 (ranks 278:4672), p=<1e-4 (normal)] | >4096 [3:85 (ranks 11:3905), p=<1e-4 (normal)] | >8192 [0:72 (ranks 0:2628), p=<1e-4 (normal)] |
| GA diffusion, no elitism | 453.5 [23:75 (ranks 466.5:4384.5), p=<1e-4 (normal)] | >4096 [0:88 (ranks 0:3916), p=<1e-4 (normal)] | >8192 [0:72 (ranks 0:2628), p=<1e-4 (normal)] |
| GA crossover, tuned | 470 [9:91 (ranks 235:4815), p=<1e-4 (normal)] | 3152.5 [12:79 (ranks 345:3841), p=<1e-4 (normal)] | >8192 [11:64 (ranks 223:2627), p=<1e-4 (normal)] |
| GA diffusion, tuned | 296 [18:82 (ranks 488:4562), p=<1e-4 (normal)] | 2992 [5:85 (ranks 150:3945), p=<1e-4 (normal)] | >8192 [10:68 (ranks 296:2785), p=<1e-4 (normal)] |

Budgets: n=5: B=1024, 100 datasets, n=8: B=4096, 100 datasets, n=10: B=8192, 100 datasets.
A dataset where the exact minimum was not reached counts as B + 1 evaluations. The median is over the runs that finished, [k] their number when it is smaller; the test pairs the datasets where both the method and MH uniform ran, "k pairs" their number when it is smaller than the runs behind the median. Fewer evaluations: the pairs in which the method needed fewer : MH uniform did. Pairs where both count B + 1 are equal and drop out of the counts and of the test, as do other equal pairs.
Wilcoxon signed-rank: equal pairs are dropped first; p from the exact distribution of the statistic (exact) when no two absolute differences are equal and at most 50 pairs differ, otherwise from its normal approximation with the correction for ties (normal).
Ranks x:y beside the counts a:b of the pairs in which each side is ahead: the sums of the ranks of the absolute differences over those pairs, in the same order, equal pairs left out and equal differences given their mean rank. The signed-rank test reads the ranks, not the counts: a side can be ahead in more pairs and behind by the sums of ranks, and the test then leans to the side of the larger sum.

### E3, pooled + γ=ln(m)/2, 1 random target, known: local computations up to the first hit, median over the datasets with a hit [their number]

| method | n=5 | n=8 | n=10 |
|---|---|---|---|
| MH uniform | 64.5 [98] | 326 [88] | 643.5 [72] |
| MH locally balanced | 66 [84] | 330 [29] | 625 [10] |
| population MH | 72.5 [100] | 455.5 [88] | 999.5 [80] |
| MH T=0.3 | 63 [90] | 300 [71] | 584 [58] |
| MH T=0.1 | 62 [88] | 295 [63] | 578.5 [46] |
| GA crossover | 70 [57] | 307 [5] | n/a |
| GA crossover, repair | 75 [90] | 446 [57] | 961 [43] |
| GA diffusion | 60 [81] | 358 [25] | 864.5 [4] |
| GA diffusion, repair | 70.5 [88] | 539 [41] | 1694 [14] |
| greedy, restarts | 53 [93] | 162 [43] | 208 [23] |
| GA crossover, copies kept | 70 [44] | 321 [5] | 488 [1] |
| GA diffusion, no elitism | 64 [80] | n/a | n/a |
| GA crossover, tuned | 75 [90] | 446 [57] | 961 [43] |
| GA diffusion, tuned | 73 [98] | 495.5 [62] | 1180.5 [40] |

Budgets: n=5: B=1024, 100 datasets, n=8: B=4096, 100 datasets, n=10: B=8192, 100 datasets.
Local computations are fits and instability evaluations (DagScorer.computation_count) of the method's own scorer.

### E3, pooled + γ=ln(m)/2, 1 random target, known: the final choice (the lowest loss among the graphs the run evaluated, at most B) is the truth: a tie among k graphs scored as a uniform pick, strictly, and against MH uniform

| method | n=5: a tie as a uniform pick | n=5: strictly | n=5: against MH uniform | n=8: a tie as a uniform pick | n=8: strictly | n=8: against MH uniform | n=10: a tie as a uniform pick | n=10: strictly | n=10: against MH uniform |
|---|---|---|---|---|---|---|---|---|---|
| MH uniform | 0.249 | 0.120 | — | 0.306 | 0.150 | — | 0.146 | 0.030 | — |
| MH locally balanced | 0.206 | 0.110 | 0.206 vs 0.249 2:9 (ranks 8.5:57.5) p=0.027 (normal) | 0.086 | 0.040 | 0.086 vs 0.306 7:44 (ranks 64.5:1261.5) p=<1e-4 (normal) | 0.023 | 0.010 | 0.023 vs 0.146 3:43 (ranks 69.5:1011.5) p=<1e-4 (normal) |
| population MH | 0.249 | 0.120 | 0.249 vs 0.249 0:0 (ranks 0:0) p=1 (no pair differs) | 0.335 | 0.160 | 0.335 vs 0.306 8:2 (ranks 43.5:11.5) p=0.1 (normal) | 0.171 | 0.040 | 0.171 vs 0.146 13:7 (ranks 136.5:73.5) p=0.24 (normal) |
| MH T=0.3 | 0.235 | 0.110 | 0.235 vs 0.249 0:3 (ranks 0:6) p=0.25 (exact) | 0.263 | 0.130 | 0.263 vs 0.306 2:10 (ranks 14:64) p=0.048 (normal) | 0.109 | 0.020 | 0.109 vs 0.146 6:17 (ranks 77.5:198.5) p=0.065 (normal) |
| MH T=0.1 | 0.232 | 0.110 | 0.232 vs 0.249 0:4 (ranks 0:10) p=0.066 (normal) | 0.207 | 0.090 | 0.207 vs 0.306 0:16 (ranks 0:136) p=0.00037 (normal) | 0.089 | 0.010 | 0.089 vs 0.146 4:20 (ranks 58:242) p=0.0084 (normal) |
| GA crossover | 0.127 | 0.080 | 0.127 vs 0.249 11:30 (ranks 195:666) p=0.0021 (normal) | 0.010 | 0.010 | 0.010 vs 0.306 1:60 (ranks 36.5:1854.5) p=<1e-4 (normal) | 0.000 | 0.000 | 0.000 vs 0.146 0:49 (ranks 0:1225) p=<1e-4 (normal) |
| GA crossover, repair | 0.243 | 0.120 | 0.243 vs 0.249 2:3 (ranks 5:10) p=0.49 (normal) | 0.212 | 0.090 | 0.212 vs 0.306 6:22 (ranks 78.5:327.5) p=0.0043 (normal) | 0.098 | 0.020 | 0.098 vs 0.146 9:24 (ranks 124:437) p=0.0051 (normal) |
| GA diffusion | 0.226 | 0.110 | 0.226 vs 0.249 3:6 (ranks 6:39) p=0.05 (normal) | 0.090 | 0.070 | 0.090 vs 0.306 7:51 (ranks 227.5:1483.5) p=<1e-4 (normal) | 0.005 | 0.000 | 0.005 vs 0.146 1:48 (ranks 26.5:1198.5) p=<1e-4 (normal) |
| GA diffusion, repair | 0.231 | 0.100 | 0.231 vs 0.249 2:2 (ranks 3:7) p=0.46 (normal) | 0.152 | 0.090 | 0.152 vs 0.306 9:36 (ranks 105:930) p=<1e-4 (normal) | 0.025 | 0.010 | 0.025 vs 0.146 4:45 (ranks 122.5:1102.5) p=<1e-4 (normal) |
| greedy, restarts | 0.255 | 0.120 | 0.255 vs 0.249 5:2 (ranks 19:9) p=0.47 (exact) | 0.149 | 0.060 | 0.149 vs 0.306 14:33 (ranks 149.5:978.5) p=<1e-4 (normal) | 0.034 | 0.000 | 0.034 vs 0.146 9:37 (ranks 88.5:992.5) p=<1e-4 (normal) |
| GA crossover, copies kept | 0.112 | 0.090 | 0.112 vs 0.249 7:37 (ranks 187:803) p=0.0003 (normal) | 0.030 | 0.030 | 0.030 vs 0.306 1:58 (ranks 36.5:1733.5) p=<1e-4 (normal) | 0.000 | 0.000 | 0.000 vs 0.146 0:49 (ranks 0:1225) p=<1e-4 (normal) |
| GA diffusion, no elitism | 0.204 | 0.100 | 0.204 vs 0.249 9:15 (ranks 86.5:213.5) p=0.069 (normal) | 0.000 | 0.000 | 0.000 vs 0.306 0:61 (ranks 0:1891) p=<1e-4 (normal) | 0.000 | 0.000 | 0.000 vs 0.146 0:49 (ranks 0:1225) p=<1e-4 (normal) |
| GA crossover, tuned | 0.243 | 0.120 | 0.243 vs 0.249 2:3 (ranks 5:10) p=0.49 (normal) | 0.212 | 0.090 | 0.212 vs 0.306 6:22 (ranks 78.5:327.5) p=0.0043 (normal) | 0.098 | 0.020 | 0.098 vs 0.146 9:24 (ranks 124:437) p=0.0051 (normal) |
| GA diffusion, tuned | 0.253 | 0.130 | 0.253 vs 0.249 4:2 (ranks 12:9) p=0.75 (normal) | 0.229 | 0.120 | 0.229 vs 0.306 5:19 (ranks 43.5:256.5) p=0.0023 (normal) | 0.108 | 0.040 | 0.108 vs 0.146 16:29 (ranks 366:669) p=0.086 (normal) |

Budgets: n=5: B=1024, 100 datasets, n=8: B=4096, 100 datasets, n=10: B=8192, 100 datasets.
The final choice is the graph of the lowest loss among the distinct graphs the run evaluated, at most B. When k of them tie that loss, the loss cannot choose between them, and the choice is scored as a uniform pick among the k: it is the truth with chance 1/k when the truth is one of them, else 0, and its Hamming distance to the truth is the mean over the k. Ties: the share of the runs with k > 1.
Strictly: the k tied graphs are one graph and it is the truth, the strict share of successes beside the share with a tie as a uniform pick.
Against MH uniform: where both successes are 0 or 1 on every dataset with an exact reference, McNemar, a:b = datasets where only the method's choice is the truth : only that of MH uniform is, a failed run a miss, [a / b failed] the failed runs of each side; otherwise a success is fractional on some dataset, and the cell is the mean success of the method vs MH uniform, the pairs in which the method's success is higher : that of MH uniform (ranks) and the signed-rank test on the datasets where both finished, [k] their number when it is smaller. p-values are two-sided and not corrected for the number of comparisons.
Wilcoxon signed-rank: equal pairs are dropped first; p from the exact distribution of the statistic (exact) when no two absolute differences are equal and at most 50 pairs differ, otherwise from its normal approximation with the correction for ties (normal).
Ranks x:y beside the counts a:b of the pairs in which each side is ahead: the sums of the ranks of the absolute differences over those pairs, in the same order, equal pairs left out and equal differences given their mean rank. The signed-rank test reads the ranks, not the counts: a side can be ahead in more pairs and behind by the sums of ranks, and the test then leans to the side of the larger sum.
A share of successes counts a failed run as no success, over the datasets that have an exact reference; [k failed] counts such runs. Other cells are over the runs that finished, [k] their number when it is smaller.

### E3, pooled + γ=ln(m)/2, 1 random target, known: structural Hamming distance of the final choice to the truth, mean, a tie among k graphs scored as a uniform pick

| method | n=5 | n=8 | n=10 |
|---|---|---|---|
| MH uniform | 2.20 | 2.20 | 3.96 |
| MH locally balanced | 2.42 | 6.21 | 12.24 |
| population MH | 2.21 | 1.91 | 3.41 |
| MH T=0.3 | 2.38 | 2.89 | 5.47 |
| MH T=0.1 | 2.44 | 3.56 | 6.05 |
| GA crossover | 2.97 | 9.66 | 16.39 |
| GA crossover, repair | 2.26 | 4.11 | 7.08 |
| GA diffusion | 2.45 | 7.25 | 13.25 |
| GA diffusion, repair | 2.31 | 5.68 | 9.26 |
| greedy, restarts | 2.20 | 4.04 | 7.88 |
| GA crossover, copies kept | 3.39 | 10.34 | 16.30 |
| GA diffusion, no elitism | 2.39 | 13.77 | 25.39 |
| GA crossover, tuned | 2.26 | 4.11 | 7.08 |
| GA diffusion, tuned | 2.24 | 3.61 | 6.14 |

Budgets: n=5: B=1024, 100 datasets, n=8: B=4096, 100 datasets, n=10: B=8192, 100 datasets.
The final choice is the graph of the lowest loss among the distinct graphs the run evaluated, at most B. When k of them tie that loss, the loss cannot choose between them, and the choice is scored as a uniform pick among the k: it is the truth with chance 1/k when the truth is one of them, else 0, and its Hamming distance to the truth is the mean over the k. Ties: the share of the runs with k > 1.
A share of successes counts a failed run as no success, over the datasets that have an exact reference; [k failed] counts such runs. Other cells are over the runs that finished, [k] their number when it is smaller.

### E3, pooled + γ=ln(m)/2, 1 random target, known: the final choice is a tie: share of the runs in which k > 1 distinct evaluated graphs share the lowest loss

| method | n=5 | n=8 | n=10 |
|---|---|---|---|
| MH uniform | 0.570 | 0.690 | 0.820 |
| MH locally balanced | 0.540 | 0.420 | 0.520 |
| population MH | 0.580 | 0.710 | 0.840 |
| MH T=0.3 | 0.570 | 0.690 | 0.850 |
| MH T=0.1 | 0.560 | 0.690 | 0.870 |
| GA crossover | 0.400 | 0.130 | 0.110 |
| GA crossover, repair | 0.580 | 0.640 | 0.830 |
| GA diffusion | 0.580 | 0.410 | 0.260 |
| GA diffusion, repair | 0.580 | 0.580 | 0.180 |
| greedy, restarts | 0.590 | 0.810 | 0.890 |
| GA crossover, copies kept | 0.280 | 0.080 | 0.040 |
| GA diffusion, no elitism | 0.510 | 0.000 | 0.000 |
| GA crossover, tuned | 0.580 | 0.640 | 0.830 |
| GA diffusion, tuned | 0.570 | 0.640 | 0.740 |

Budgets: n=5: B=1024, 100 datasets, n=8: B=4096, 100 datasets, n=10: B=8192, 100 datasets.
The final choice is the graph of the lowest loss among the distinct graphs the run evaluated, at most B. When k of them tie that loss, the loss cannot choose between them, and the choice is scored as a uniform pick among the k: it is the truth with chance 1/k when the truth is one of them, else 0, and its Hamming distance to the truth is the mean over the k. Ties: the share of the runs with k > 1.
A share of successes counts a failed run as no success, over the datasets that have an exact reference; [k failed] counts such runs. Other cells are over the runs that finished, [k] their number when it is smaller.

### E3, pooled + γ=ln(m)/2, 1 random target, known: calibration of the sampled edge frequencies against the true edges, Brier / expected calibration error

| method | n=5 | n=8 | n=10 |
|---|---|---|---|
| MH uniform | 0.1318 / 0.0812 | 0.0724 / 0.0297 | 0.0656 / 0.0336 |
| MH locally balanced | 0.1988 / 0.0911 | 0.1397 / 0.0692 | 0.1332 / 0.0892 |
| population MH | 0.1258 / 0.0497 | 0.0708 / 0.0527 | 0.0683 / 0.0509 |
| MH T=0.3 | 0.1550 / 0.0896 | 0.0842 / 0.0425 | 0.0827 / 0.0482 |
| MH T=0.1 | 0.1645 / 0.0922 | 0.0931 / 0.0461 | 0.0887 / 0.0555 |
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

### E3, pooled + γ=ln(m)/2, 1 random target, known: calibration of the edge frequencies of the final population (chains, members or local minima), Brier / expected calibration error

| method | n=5 | n=8 | n=10 |
|---|---|---|---|
| MH uniform | 0.1285 / 0.0759 | 0.0716 / 0.0371 | 0.0679 / 0.0456 |
| MH locally balanced | 0.2075 / 0.0929 | 0.1366 / 0.0712 | 0.1317 / 0.0912 |
| population MH | 0.1285 / 0.0725 | 0.0708 / 0.0513 | 0.0661 / 0.0504 |
| MH T=0.3 | 0.1582 / 0.0882 | 0.0869 / 0.0463 | 0.0845 / 0.0531 |
| MH T=0.1 | 0.1656 / 0.0894 | 0.0968 / 0.0546 | 0.0900 / 0.0595 |
| GA crossover | 0.2076 / 0.1429 | 0.2447 / 0.2345 | 0.2444 / 0.2396 |
| GA crossover, repair | 0.1279 / 0.0430 | 0.0956 / 0.0720 | 0.0982 / 0.0874 |
| GA diffusion | 0.1432 / 0.0934 | 0.1824 / 0.1770 | 0.1982 / 0.1959 |
| GA diffusion, repair | 0.1392 / 0.0837 | 0.1413 / 0.1289 | 0.1344 / 0.1345 |
| greedy, restarts | 0.1737 / 0.0596 | 0.1106 / 0.0565 | 0.1088 / 0.0773 |
| GA crossover, copies kept | 0.2721 / 0.2702 | 0.2665 / 0.2665 | 0.2488 / 0.2489 |
| GA diffusion, no elitism | 0.2624 / 0.2494 | 0.3433 / 0.3410 | 0.3606 / 0.3633 |
| GA crossover, tuned | 0.1279 / 0.0430 | 0.0956 / 0.0720 | 0.0982 / 0.0874 |
| GA diffusion, tuned | 0.1307 / 0.0462 | 0.0856 / 0.0609 | 0.0877 / 0.0746 |

Budgets: n=5: B=1024, 100 datasets, n=8: B=4096, 100 datasets, n=10: B=8192, 100 datasets.
A share of successes counts a failed run as no success, over the datasets that have an exact reference; [k failed] counts such runs. Other cells are over the runs that finished, [k] their number when it is smaller.

### E3, pooled + γ=ln(m)/2, 1 random target, known, n=5: the best loss after k evaluations reaches the exact minimum (share)

| method | 16 | 32 | 64 | 128 | 256 | 512 | 1024 |
|---|---|---|---|---|---|---|---|
| MH uniform | 0.000 | 0.010 | 0.030 | 0.340 | 0.860 | 0.980 | 0.980 |
| MH locally balanced | 0.000 | 0.000 | 0.010 | 0.040 | 0.220 | 0.710 | 0.840 |
| population MH | 0.000 | 0.010 | 0.020 | 0.110 | 0.540 | 0.980 | 1.000 |
| MH T=0.3 | 0.000 | 0.010 | 0.030 | 0.380 | 0.870 | 0.900 | 0.900 |
| MH T=0.1 | 0.000 | 0.010 | 0.030 | 0.370 | 0.860 | 0.880 | 0.880 |
| GA crossover | 0.000 | 0.000 | 0.000 | 0.050 | 0.280 | 0.550 | 0.570 |
| GA crossover, repair | 0.000 | 0.000 | 0.010 | 0.010 | 0.130 | 0.550 | 0.900 |
| GA diffusion | 0.000 | 0.010 | 0.060 | 0.260 | 0.470 | 0.740 | 0.810 |
| GA diffusion, repair | 0.000 | 0.000 | 0.010 | 0.120 | 0.500 | 0.800 | 0.880 |
| greedy, restarts | 0.000 | 0.000 | 0.020 | 0.300 | 0.620 | 0.830 | 0.930 |
| GA crossover, copies kept | 0.000 | 0.000 | 0.000 | 0.020 | 0.370 | 0.440 | 0.440 |
| GA diffusion, no elitism | 0.000 | 0.010 | 0.060 | 0.180 | 0.360 | 0.520 | 0.800 |
| GA crossover, tuned | 0.000 | 0.000 | 0.010 | 0.010 | 0.130 | 0.550 | 0.900 |
| GA diffusion, tuned | 0.000 | 0.000 | 0.000 | 0.070 | 0.410 | 0.760 | 0.980 |

The truth is an exact minimiser on 0.500 of the datasets and the unique one on 0.120.
A share of successes counts a failed run as no success, over the datasets that have an exact reference; [k failed] counts such runs. Other cells are over the runs that finished, [k] their number when it is smaller.
Runs that the cap on proposals stopped before B evaluations keep at every later checkpoint the best loss and the mass they had when they stopped: MH uniform 100 of 100; MH locally balanced 36 of 100; population MH 98 of 100; MH T=0.3 100 of 100; MH T=0.1 100 of 100; GA crossover 83 of 100; GA diffusion 59 of 100; GA crossover, copies kept 100 of 100; GA diffusion, tuned 3 of 100.

### E3, pooled + γ=ln(m)/2, 1 random target, known, n=5: mass of π on the graphs evaluated after k evaluations, median [quartiles]

| method | 16 | 32 | 64 | 128 | 256 | 512 | 1024 |
|---|---|---|---|---|---|---|---|
| MH uniform | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.034 [0.002, 0.372] | 0.988 [0.734, 0.998] | 1.000 [0.999, 1.000] | 1.000 [1.000, 1.000] |
| MH locally balanced | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.002 [0.000, 0.120] | 0.899 [0.214, 0.998] | 1.000 [0.931, 1.000] |
| population MH | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.004] | 0.354 [0.006, 0.809] | 0.999 [0.992, 1.000] | 1.000 [1.000, 1.000] |
| MH T=0.3 | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.019 [0.001, 0.446] | 0.989 [0.858, 0.998] | 0.996 [0.980, 0.999] | 0.996 [0.980, 0.999] |
| MH T=0.1 | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.019 [0.001, 0.454] | 0.988 [0.848, 0.997] | 0.993 [0.894, 0.998] | 0.993 [0.894, 0.998] |
| GA crossover | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.002 [0.000, 0.123] | 0.271 [0.003, 0.522] | 0.337 [0.005, 0.624] |
| GA crossover, repair | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.007] | 0.316 [0.008, 0.859] | 0.997 [0.963, 1.000] |
| GA diffusion | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.001] | 0.004 [0.000, 0.186] | 0.292 [0.004, 0.679] | 0.805 [0.473, 0.999] | 0.995 [0.751, 1.000] |
| GA diffusion, repair | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.001 [0.000, 0.012] | 0.331 [0.029, 0.682] | 0.978 [0.686, 0.998] | 0.997 [0.975, 1.000] |
| greedy, restarts | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.001 [0.000, 0.348] | 0.640 [0.089, 0.968] | 0.944 [0.523, 0.994] | 0.993 [0.915, 0.999] |
| GA crossover, copies kept | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.007 [0.000, 0.331] | 0.066 [0.000, 0.489] | 0.066 [0.000, 0.490] |
| GA diffusion, no elitism | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.001] | 0.000 [0.000, 0.019] | 0.008 [0.000, 0.410] | 0.233 [0.005, 0.741] | 0.834 [0.488, 0.999] |
| GA crossover, tuned | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.007] | 0.316 [0.008, 0.859] | 0.997 [0.963, 1.000] |
| GA diffusion, tuned | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.002] | 0.107 [0.001, 0.338] | 0.652 [0.312, 0.994] | 0.997 [0.964, 1.000] |

π(G) ∝ exp(-J(G)) over the DAGs, J the loss of the criterion with its price. The mass of π on the distinct graphs a method evaluated is the accuracy of its weights estimate (each graph weighted by exp(-J)): the total variation of that estimate to π is 1 minus the mass.
Runs that the cap on proposals stopped before B evaluations keep at every later checkpoint the best loss and the mass they had when they stopped: MH uniform 100 of 100; MH locally balanced 36 of 100; population MH 98 of 100; MH T=0.3 100 of 100; MH T=0.1 100 of 100; GA crossover 83 of 100; GA diffusion 59 of 100; GA crossover, copies kept 100 of 100; GA diffusion, tuned 3 of 100.

### E3, pooled + γ=ln(m)/2, 1 random target, known, n=5: cost of the whole run

| method | evaluated graphs, smallest | evaluated graphs, mean | stopped by the cap | proposals, mean | local computations, mean | of them fits | seconds, mean | cyclic children |
|---|---|---|---|---|---|---|---|---|
| MH uniform | 242 | 476 | 1.00 | 51200 | 73 | 73 | 0.93 | — |
| MH locally balanced | 393 | 930 | 0.36 | 28250 | 76 | 76 | 1.07 | — |
| population MH | 442 | 680 | 0.98 | 50847 | 78 | 78 | 1.90 | — |
| MH T=0.3 | 137 | 273 | 1.00 | 51200 | 69 | 69 | 0.90 | — |
| MH T=0.1 | 137 | 248 | 1.00 | 51200 | 68 | 68 | 0.90 | — |
| GA crossover | 395 | 758 | 0.83 | 46782 | 72 | 72 | 0.76 | 0.533 |
| GA crossover, repair | 1024 | 1024 | 0.00 | 3042 | 78 | 78 | 0.11 | 0.544 |
| GA diffusion | 542 | 902 | 0.59 | 43711 | 72 | 72 | 0.62 | 0.526 |
| GA diffusion, repair | 1024 | 1024 | 0.00 | 4157 | 78 | 78 | 0.14 | 0.525 |
| greedy, restarts | 1024 | 1024 | 0.00 | 1403 | 79 | 79 | 0.02 | — |
| GA crossover, copies kept | 180 | 289 | 1.00 | 51200 | 70 | 70 | 0.78 | 0.445 |
| GA diffusion, no elitism | 1024 | 1024 | 0.00 | 16810 | 75 | 75 | 0.24 | 0.541 |
| GA crossover, tuned | 1024 | 1024 | 0.00 | 3042 | 78 | 78 | 0.11 | 0.544 |
| GA diffusion, tuned | 878 | 1022 | 0.03 | 22888 | 77 | 77 | 0.44 | 0.537 |

The budget is B=1024 evaluated graphs; a run also stops after 50 B proposals, a cap checked between rounds. Greedy search is charged every move it scanned. Local computations are fits and instability evaluations. Cyclic children: their share among the children of the completed generations of a genetic algorithm, dropped or, with repair, repaired. Every column is over the runs that finished, [k] their number when it is smaller.
The seconds of the methods that read the effect tests of the dataset (GA diffusion; GA diffusion, repair; GA diffusion, no elitism; GA diffusion, tuned) leave the tests out: they are computed once per dataset before the methods run, 0.0013 s on average over 100 datasets.

### E3, pooled + γ=ln(m)/2, 1 random target, known, n=5: diversity of the population after k evaluations, distinct graphs / mean edges in which two members differ

| method | 16 | 32 | 64 | 128 | 256 | 512 | 1024 |
|---|---|---|---|---|---|---|---|
| MH uniform | 4.0 / 8.66 | 4.0 / 8.66 | 4.0 / 8.33 | 3.9 / 7.51 | 3.3 / 5.38 [98] | 3.4 / 5.45 [37] | — |
| MH locally balanced | 4.0 / 7.10 | 4.0 / 7.10 | 4.0 / 7.10 | 4.0 / 7.11 | 4.0 / 7.94 | 3.8 / 7.59 [98] | 3.7 / 7.14 [64] |
| population MH | 8.0 / 7.48 | 8.0 / 7.96 | 8.0 / 8.58 | 8.0 / 8.93 | 7.7 / 8.18 | 5.6 / 5.41 [95] | 6.5 / 5.79 [2] |
| MH T=0.3 | 4.0 / 8.72 | 4.0 / 8.72 | 4.0 / 8.28 | 3.8 / 7.47 | 3.4 / 5.96 [59] | — | — |
| MH T=0.1 | 4.0 / 8.67 | 4.0 / 8.67 | 4.0 / 8.15 | 3.8 / 7.40 | 3.5 / 6.27 [39] | — | — |
| GA crossover | 20.0 / 7.69 | 20.0 / 7.65 | 20.0 / 7.14 | 20.0 / 5.75 | 20.0 / 4.21 | 20.0 / 3.69 [93] | 20.0 / 4.75 [17] |
| GA crossover, repair | 20.0 / 7.72 | 20.0 / 7.72 | 20.0 / 7.36 | 20.0 / 6.45 | 20.0 / 5.11 | 20.0 / 4.37 | 20.0 / 4.35 |
| GA diffusion | 5.0 / 6.00 | 5.0 / 4.35 | 5.0 / 2.83 | 5.0 / 2.53 | 5.0 / 2.75 | 5.0 / 2.93 | 5.0 / 3.34 [41] |
| GA diffusion, repair | 5.0 / 6.69 | 5.0 / 5.74 | 5.0 / 4.48 | 5.0 / 3.49 | 5.0 / 3.19 | 5.0 / 3.26 | 5.0 / 3.32 |
| greedy, restarts | 1.0 / 0.00 | 1.0 / 0.00 | 1.0 / 0.00 | 1.2 / 1.49 | 2.3 / 5.97 | 4.0 / 6.06 | 6.0 / 5.98 |
| GA crossover, copies kept | 19.6 / 7.67 | 19.6 / 7.62 | 18.5 / 6.99 | 16.0 / 4.97 | 7.8 / 2.60 [73] | 5.0 / 3.99 [1] | — |
| GA diffusion, no elitism | 4.5 / 5.69 | 4.1 / 4.12 | 3.8 / 2.21 | 3.4 / 1.74 | 3.5 / 1.90 | 3.1 / 1.52 | 3.3 / 1.85 |
| GA crossover, tuned | 20.0 / 7.72 | 20.0 / 7.72 | 20.0 / 7.36 | 20.0 / 6.45 | 20.0 / 5.11 | 20.0 / 4.37 | 20.0 / 4.35 |
| GA diffusion, tuned | 20.0 / 7.85 | 20.0 / 7.97 | 20.0 / 7.64 | 20.0 / 6.03 | 20.0 / 4.49 | 20.0 / 4.19 | 20.0 / 4.34 [97] |

The population is the current state of each chain, the members of population MH and of a genetic algorithm, and the local minima of the climbs of greedy search that finished. A reversed edge counts twice. Read at the end of the round in which the method reached k evaluations, so a population may be that of a few more.
Over the runs that finished and reached k evaluations, [k] their number when it is smaller.
greedy, restarts: no climb finished on 0 of 100 datasets; there its population is the lowest graph it evaluated.

### E3, pooled + γ=ln(m)/2, 1 random target, known, n=5: units of time since the lowest loss in the population last fell / units elapsed, medians

| method (unit) | 16 | 32 | 64 | 128 | 256 | 512 | 1024 |
|---|---|---|---|---|---|---|---|
| MH uniform (steps of each chain) | 3 / 16 | 3 / 16 | 7 / 32 | 13 / 48 | 107 / 160 [98] | 5017 / 5312 [37] | — |
| MH locally balanced (steps of each chain) | 0 / 1 | 0 / 1 | 0 / 1 | 0 / 1 | 0 / 4 | 19 / 32 [98] | 2178 / 3348 [64] |
| population MH (steps of the population) | 8 / 16 | 12 / 32 | 18 / 80 | 34 / 160 | 134 / 384 | 2222 / 2864 [95] | 33157 / 33544 [2] |
| MH T=0.3 (steps of each chain) | 3 / 16 | 3 / 16 | 7 / 32 | 13 / 48 | 112 / 160 [59] | — | — |
| MH T=0.1 (steps of each chain) | 3 / 16 | 3 / 16 | 7 / 32 | 13 / 48 | 74 / 128 [39] | — | — |
| GA crossover (generations) | 1 / 1 | 1 / 2 | 2 / 5 | 3 / 13 | 10 / 34 | 95 / 137 [93] | 1093 / 1148 [17] |
| GA crossover, repair (generations) | 1 / 1 | 1 / 1 | 0 / 3 | 1 / 7 | 3 / 15 | 14 / 36 | 92 / 119 |
| GA diffusion (generations) | 0 / 2 | 0 / 5 | 4 / 14 | 18 / 42 | 83 / 136 | 375 / 486 | 1425 / 1681 [41] |
| GA diffusion, repair (generations) | 0 / 1 | 0 / 2 | 0 / 5 | 2 / 10 | 9 / 23 | 44 / 62 | 187 / 204 |
| greedy, restarts (climbs) | 0 / 1 | 0 / 1 | 0 / 1 | 0 / 1 | 1 / 3 | 4 / 6 | 10 / 12 |
| GA crossover, copies kept (generations) | 1 / 1 | 1 / 2 | 1 / 5 | 2 / 13 | 13 / 39 [73] | 131 / 151 [1] | — |
| GA diffusion, no elitism (generations) | 0 / 2 | 1 / 5 | 4 / 14 | 18 / 43 | 53 / 114 | 164 / 302 | 552 / 777 |
| GA crossover, tuned (generations) | 1 / 1 | 1 / 1 | 0 / 3 | 1 / 7 | 3 / 15 | 14 / 36 | 92 / 119 |
| GA diffusion, tuned (generations) | 1 / 1 | 1 / 2 | 2 / 8 | 6 / 23 | 22 / 67 | 142 / 227 | 840 / 1010 [97] |

Read at the end of the round in which the method reached k evaluations, so a population may be that of a few more. A loss that ties the lowest one is no improvement. Over the runs that finished and reached k evaluations, [k] their number when it is smaller.

### E3 e3p_n5_single: failures (variant, cause, count)

| variant | cause | count |
|---|---|---|
| none |  | 0 |

### E3, pooled + γ=ln(m)/2, 1 random target, known, n=8: the best loss after k evaluations reaches the exact minimum (share)

| method | 64 | 128 | 256 | 512 | 1024 | 2048 | 4096 |
|---|---|---|---|---|---|---|---|
| MH uniform | 0.000 | 0.000 | 0.000 | 0.090 | 0.470 | 0.780 | 0.880 |
| MH locally balanced | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.110 | 0.290 |
| population MH | 0.000 | 0.000 | 0.000 | 0.000 | 0.190 | 0.700 | 0.880 |
| MH T=0.3 | 0.000 | 0.000 | 0.000 | 0.080 | 0.530 | 0.690 | 0.710 |
| MH T=0.1 | 0.000 | 0.000 | 0.000 | 0.090 | 0.520 | 0.630 | 0.630 |
| GA crossover | 0.000 | 0.000 | 0.000 | 0.000 | 0.050 | 0.050 | 0.050 |
| GA crossover, repair | 0.000 | 0.000 | 0.000 | 0.000 | 0.100 | 0.360 | 0.570 |
| GA diffusion | 0.000 | 0.000 | 0.000 | 0.000 | 0.020 | 0.100 | 0.250 |
| GA diffusion, repair | 0.000 | 0.000 | 0.000 | 0.000 | 0.030 | 0.220 | 0.410 |
| greedy, restarts | 0.000 | 0.000 | 0.000 | 0.060 | 0.230 | 0.380 | 0.430 |
| GA crossover, copies kept | 0.000 | 0.000 | 0.000 | 0.000 | 0.050 | 0.050 | 0.050 |
| GA diffusion, no elitism | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| GA crossover, tuned | 0.000 | 0.000 | 0.000 | 0.000 | 0.100 | 0.360 | 0.570 |
| GA diffusion, tuned | 0.000 | 0.000 | 0.000 | 0.000 | 0.010 | 0.300 | 0.620 |

The truth is an exact minimiser on 0.680 of the datasets and the unique one on 0.170.
A share of successes counts a failed run as no success, over the datasets that have an exact reference; [k failed] counts such runs. Other cells are over the runs that finished, [k] their number when it is smaller.
Runs that the cap on proposals stopped before B evaluations keep at every later checkpoint the best loss and the mass they had when they stopped: MH uniform 1 of 100; MH locally balanced 1 of 100; MH T=0.3 100 of 100; MH T=0.1 100 of 100; GA crossover 54 of 100; GA crossover, copies kept 100 of 100.

### E3, pooled + γ=ln(m)/2, 1 random target, known, n=8: mass of π on the graphs evaluated after k evaluations, median [quartiles]

| method | 64 | 128 | 256 | 512 | 1024 | 2048 | 4096 |
|---|---|---|---|---|---|---|---|
| MH uniform | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.136 [0.000, 0.801] | 0.962 [0.546, 0.987] | 0.988 [0.941, 0.995] |
| MH locally balanced | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.378] |
| population MH | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.007] | 0.771 [0.188, 0.957] | 0.984 [0.931, 0.993] |
| MH T=0.3 | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.370 [0.000, 0.864] | 0.946 [0.058, 0.981] | 0.962 [0.214, 0.983] |
| MH T=0.1 | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.266 [0.000, 0.914] | 0.917 [0.005, 0.974] | 0.928 [0.005, 0.977] |
| GA crossover | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] |
| GA crossover, repair | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.006 [0.000, 0.602] | 0.692 [0.000, 0.985] |
| GA diffusion | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.115] |
| GA diffusion, repair | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.021] | 0.011 [0.000, 0.643] |
| greedy, restarts | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.307] | 0.007 [0.000, 0.601] | 0.059 [0.001, 0.784] |
| GA crossover, copies kept | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] |
| GA diffusion, no elitism | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] |
| GA crossover, tuned | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.006 [0.000, 0.602] | 0.692 [0.000, 0.985] |
| GA diffusion, tuned | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.003 [0.000, 0.328] | 0.749 [0.003, 0.967] |

π(G) ∝ exp(-J(G)) over the DAGs, J the loss of the criterion with its price. The mass of π on the distinct graphs a method evaluated is the accuracy of its weights estimate (each graph weighted by exp(-J)): the total variation of that estimate to π is 1 minus the mass.
Runs that the cap on proposals stopped before B evaluations keep at every later checkpoint the best loss and the mass they had when they stopped: MH uniform 1 of 100; MH locally balanced 1 of 100; MH T=0.3 100 of 100; MH T=0.1 100 of 100; GA crossover 54 of 100; GA crossover, copies kept 100 of 100.

### E3, pooled + γ=ln(m)/2, 1 random target, known, n=8: cost of the whole run

| method | evaluated graphs, smallest | evaluated graphs, mean | stopped by the cap | proposals, mean | local computations, mean | of them fits | seconds, mean | cyclic children |
|---|---|---|---|---|---|---|---|---|
| MH uniform | 3454 | 4090 | 0.01 | 44542 | 427 | 427 | 2.18 | — |
| MH locally balanced | 1567 | 4071 | 0.01 | 2732 | 397 | 397 | 0.25 | — |
| population MH | 4096 | 4096 | 0.00 | 20778 | 536 | 536 | 2.14 | — |
| MH T=0.3 | 744 | 1767 | 1.00 | 204800 | 342 | 342 | 5.65 | — |
| MH T=0.1 | 804 | 1449 | 1.00 | 204800 | 329 | 329 | 5.49 | — |
| GA crossover | 1887 | 3691 | 0.54 | 156354 | 359 | 359 | 4.78 | 0.418 |
| GA crossover, repair | 4096 | 4096 | 0.00 | 9061 | 492 | 492 | 0.47 | 0.465 |
| GA diffusion | 4096 | 4096 | 0.00 | 30260 | 390 | 390 | 0.78 | 0.775 |
| GA diffusion, repair | 4096 | 4096 | 0.00 | 4474 | 603 | 603 | 0.37 | 0.762 |
| greedy, restarts | 4096 | 4096 | 0.00 | 4352 | 493 | 493 | 0.10 | — |
| GA crossover, copies kept | 651 | 969 | 1.00 | 204800 | 317 | 317 | 5.08 | 0.382 |
| GA diffusion, no elitism | 4096 | 4096 | 0.00 | 25609 | 980 | 980 | 0.67 | 0.814 |
| GA crossover, tuned | 4096 | 4096 | 0.00 | 9061 | 492 | 492 | 0.47 | 0.465 |
| GA diffusion, tuned | 4096 | 4096 | 0.00 | 9850 | 534 | 534 | 0.49 | 0.300 |

The budget is B=4096 evaluated graphs; a run also stops after 50 B proposals, a cap checked between rounds. Greedy search is charged every move it scanned. Local computations are fits and instability evaluations. Cyclic children: their share among the children of the completed generations of a genetic algorithm, dropped or, with repair, repaired. Every column is over the runs that finished, [k] their number when it is smaller.
The seconds of the methods that read the effect tests of the dataset (GA diffusion; GA diffusion, repair; GA diffusion, no elitism; GA diffusion, tuned) leave the tests out: they are computed once per dataset before the methods run, 0.002 s on average over 100 datasets.

### E3, pooled + γ=ln(m)/2, 1 random target, known, n=8: diversity of the population after k evaluations, distinct graphs / mean edges in which two members differ

| method | 64 | 128 | 256 | 512 | 1024 | 2048 | 4096 |
|---|---|---|---|---|---|---|---|
| MH uniform | 4.0 / 21.23 | 4.0 / 21.50 | 4.0 / 20.64 | 4.0 / 17.67 | 3.9 / 14.12 | 3.7 / 11.71 | 3.6 / 10.02 [99] |
| MH locally balanced | 4.0 / 18.62 | 4.0 / 18.62 | 4.0 / 18.62 | 4.0 / 19.48 | 4.0 / 20.93 | 4.0 / 18.96 [99] | 4.0 / 18.02 [99] |
| population MH | 8.0 / 20.91 | 8.0 / 21.91 | 8.0 / 22.40 | 8.0 / 21.27 | 8.0 / 18.06 | 7.5 / 13.94 | 6.7 / 11.42 |
| MH T=0.3 | 4.0 / 21.18 | 4.0 / 21.53 | 4.0 / 20.64 | 4.0 / 17.70 | 3.8 / 14.56 [96] | 3.9 / 15.30 [22] | — |
| MH T=0.1 | 4.0 / 21.13 | 4.0 / 21.46 | 4.0 / 20.29 | 4.0 / 17.54 | 3.8 / 14.45 [86] | 4.0 / 14.80 [9] | — |
| GA crossover | 20.0 / 17.33 | 20.0 / 10.98 | 20.0 / 6.56 | 20.0 / 4.26 | 20.0 / 2.61 | 20.0 / 2.61 [99] | 20.0 / 2.46 [46] |
| GA crossover, repair | 20.0 / 18.49 | 20.0 / 15.25 | 20.0 / 10.39 | 20.0 / 6.32 | 20.0 / 4.48 | 20.0 / 3.95 | 20.0 / 3.85 |
| GA diffusion | 5.0 / 5.45 | 5.0 / 3.60 | 5.0 / 3.04 | 5.0 / 2.59 | 5.0 / 2.26 | 5.0 / 2.29 | 5.0 / 2.40 |
| GA diffusion, repair | 5.0 / 10.35 | 5.0 / 8.19 | 5.0 / 6.18 | 5.0 / 5.44 | 5.0 / 3.69 | 5.0 / 2.97 | 5.0 / 2.81 |
| greedy, restarts | 1.0 / 0.00 | 1.0 / 0.00 | 1.0 / 0.00 | 1.1 / 0.40 | 2.0 / 13.48 | 3.5 / 14.67 | 5.6 / 15.00 |
| GA crossover, copies kept | 18.7 / 16.46 | 18.6 / 10.36 | 18.4 / 5.53 | 16.4 / 3.67 | 7.6 / 1.67 [35] | — | — |
| GA diffusion, no elitism | 4.2 / 8.31 | 4.1 / 8.31 | 4.2 / 8.35 | 4.0 / 7.43 | 4.1 / 7.63 | 4.1 / 7.97 | 3.5 / 6.75 |
| GA crossover, tuned | 20.0 / 18.49 | 20.0 / 15.25 | 20.0 / 10.39 | 20.0 / 6.32 | 20.0 / 4.48 | 20.0 / 3.95 | 20.0 / 3.85 |
| GA diffusion, tuned | 20.0 / 18.30 | 20.0 / 13.04 | 20.0 / 10.25 | 20.0 / 7.25 | 20.0 / 5.58 | 20.0 / 4.20 | 20.0 / 3.94 |

The population is the current state of each chain, the members of population MH and of a genetic algorithm, and the local minima of the climbs of greedy search that finished. A reversed edge counts twice. Read at the end of the round in which the method reached k evaluations, so a population may be that of a few more.
Over the runs that finished and reached k evaluations, [k] their number when it is smaller.
greedy, restarts: no climb finished on 0 of 100 datasets; there its population is the lowest graph it evaluated.

### E3, pooled + γ=ln(m)/2, 1 random target, known, n=8: units of time since the lowest loss in the population last fell / units elapsed, medians

| method (unit) | 64 | 128 | 256 | 512 | 1024 | 2048 | 4096 |
|---|---|---|---|---|---|---|---|
| MH uniform (steps of each chain) | 1 / 16 | 2 / 48 | 6 / 80 | 17 / 160 | 121 / 368 | 1025 / 1376 | 7061 / 7488 [99] |
| MH locally balanced (steps of each chain) | 0 / 1 | 0 / 1 | 0 / 1 | 0 / 2 | 0 / 6 | 2 / 17 [99] | 30 / 70 [99] |
| population MH (steps of the population) | 16 / 80 | 21 / 160 | 27 / 320 | 56 / 672 | 218 / 1440 | 1558 / 3392 | 14238 / 16784 |
| MH T=0.3 (steps of each chain) | 1 / 16 | 2 / 48 | 7 / 80 | 18 / 160 | 164 / 416 [96] | 4872 / 5568 [22] | — |
| MH T=0.1 (steps of each chain) | 1 / 16 | 3 / 48 | 6 / 80 | 16 / 160 | 156 / 400 [86] | 756 / 1344 [9] | — |
| GA crossover (generations) | 2 / 7 | 2 / 15 | 2 / 28 | 3 / 55 | 31 / 114 | 470 / 550 [99] | 4208 / 4365 [46] |
| GA crossover, repair (generations) | 1 / 3 | 1 / 6 | 1 / 13 | 1 / 27 | 4 / 57 | 29 / 128 | 224 / 371 |
| GA diffusion (generations) | 2 / 18 | 3 / 41 | 8 / 86 | 18 / 172 | 55 / 348 | 208 / 697 | 624 / 1458 |
| GA diffusion, repair (generations) | 0 / 4 | 0 / 7 | 1 / 14 | 2 / 27 | 5 / 54 | 18 / 109 | 110 / 223 |
| greedy, restarts (climbs) | 0 / 1 | 0 / 1 | 0 / 1 | 0 / 1 | 1 / 2 | 2 / 4 | 5 / 7 |
| GA crossover, copies kept (generations) | 2 / 7 | 1 / 15 | 1 / 29 | 2 / 56 | 24 / 124 [35] | — | — |
| GA diffusion, no elitism (generations) | 3 / 14 | 10 / 34 | 35 / 72 | 75 / 154 | 142 / 316 | 272 / 634 | 688 / 1274 |
| GA crossover, tuned (generations) | 1 / 3 | 1 / 6 | 1 / 13 | 1 / 27 | 4 / 57 | 29 / 128 | 224 / 371 |
| GA diffusion, tuned (generations) | 1 / 4 | 1 / 10 | 2 / 22 | 2 / 47 | 5 / 96 | 32 / 201 | 224 / 480 |

Read at the end of the round in which the method reached k evaluations, so a population may be that of a few more. A loss that ties the lowest one is no improvement. Over the runs that finished and reached k evaluations, [k] their number when it is smaller.

### E3 e3p_n8_single: failures (variant, cause, count)

| variant | cause | count |
|---|---|---|
| none |  | 0 |

### E3, pooled + γ=ln(m)/2, 1 random target, known, n=10: the best loss after k evaluations reaches the exact minimum (share)

| method | 128 | 256 | 512 | 1024 | 2048 | 4096 | 8192 |
|---|---|---|---|---|---|---|---|
| MH uniform | 0.000 | 0.000 | 0.000 | 0.050 | 0.330 | 0.620 | 0.720 |
| MH locally balanced | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.030 | 0.100 |
| population MH | 0.000 | 0.000 | 0.000 | 0.000 | 0.130 | 0.540 | 0.800 |
| MH T=0.3 | 0.000 | 0.000 | 0.000 | 0.080 | 0.410 | 0.520 | 0.580 |
| MH T=0.1 | 0.000 | 0.000 | 0.000 | 0.050 | 0.350 | 0.460 | 0.460 |
| GA crossover | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| GA crossover, repair | 0.000 | 0.000 | 0.000 | 0.000 | 0.070 | 0.220 | 0.430 |
| GA diffusion | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.030 | 0.040 |
| GA diffusion, repair | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.140 |
| greedy, restarts | 0.000 | 0.000 | 0.000 | 0.070 | 0.180 | 0.190 | 0.230 |
| GA crossover, copies kept | 0.000 | 0.000 | 0.000 | 0.000 | 0.010 | 0.010 | 0.010 |
| GA diffusion, no elitism | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| GA crossover, tuned | 0.000 | 0.000 | 0.000 | 0.000 | 0.070 | 0.220 | 0.430 |
| GA diffusion, tuned | 0.000 | 0.000 | 0.000 | 0.000 | 0.050 | 0.140 | 0.400 |

The truth is an exact minimiser on 0.660 of the datasets and the unique one on 0.050.
A share of successes counts a failed run as no success, over the datasets that have an exact reference; [k failed] counts such runs. Other cells are over the runs that finished, [k] their number when it is smaller.
Runs that the cap on proposals stopped before B evaluations keep at every later checkpoint the best loss and the mass they had when they stopped: MH locally balanced 4 of 100; MH T=0.3 94 of 100; MH T=0.1 100 of 100; GA crossover 69 of 100; GA crossover, copies kept 100 of 100.

### E3, pooled + γ=ln(m)/2, 1 random target, known, n=10: mass of π on the graphs evaluated after k evaluations, median [quartiles]

| method | 128 | 256 | 512 | 1024 | 2048 | 4096 | 8192 |
|---|---|---|---|---|---|---|---|
| MH uniform | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.002 [0.000, 0.363] | 0.730 [0.000, 0.940] | 0.950 [0.244, 0.971] |
| MH locally balanced | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] |
| population MH | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.001] | 0.315 [0.000, 0.763] | 0.924 [0.642, 0.968] |
| MH T=0.3 | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.002 [0.000, 0.507] | 0.417 [0.000, 0.943] | 0.744 [0.000, 0.947] |
| MH T=0.1 | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.521] | 0.150 [0.000, 0.938] | 0.150 [0.000, 0.938] |
| GA crossover | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] |
| GA crossover, repair | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.166] | 0.062 [0.000, 0.953] |
| GA diffusion | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] |
| GA diffusion, repair | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.002] |
| greedy, restarts | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.001] | 0.000 [0.000, 0.002] | 0.000 [0.000, 0.051] |
| GA crossover, copies kept | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] |
| GA diffusion, no elitism | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] |
| GA crossover, tuned | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.166] | 0.062 [0.000, 0.953] |
| GA diffusion, tuned | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.006] | 0.009 [0.000, 0.641] |

π(G) ∝ exp(-J(G)) over the DAGs, J the loss of the criterion with its price. The mass of π on the distinct graphs a method evaluated is the accuracy of its weights estimate (each graph weighted by exp(-J)): the total variation of that estimate to π is 1 minus the mass.
Runs that the cap on proposals stopped before B evaluations keep at every later checkpoint the best loss and the mass they had when they stopped: MH locally balanced 4 of 100; MH T=0.3 94 of 100; MH T=0.1 100 of 100; GA crossover 69 of 100; GA crossover, copies kept 100 of 100.

### E3, pooled + γ=ln(m)/2, 1 random target, known, n=10: cost of the whole run

| method | evaluated graphs, smallest | evaluated graphs, mean | stopped by the cap | proposals, mean | local computations, mean | of them fits | seconds, mean | cyclic children |
|---|---|---|---|---|---|---|---|---|
| MH uniform | 8192 | 8192 | 0.00 | 29517 | 852 | 852 | 4.85 | — |
| MH locally balanced | 2087 | 7971 | 0.04 | 20531 | 744 | 744 | 2.07 | — |
| population MH | 8192 | 8192 | 0.00 | 20043 | 1176 | 1176 | 5.09 | — |
| MH T=0.3 | 1744 | 4152 | 0.94 | 397654 | 660 | 660 | 22.84 | — |
| MH T=0.1 | 1545 | 2853 | 1.00 | 409600 | 623 | 623 | 19.95 | — |
| GA crossover | 2979 | 6699 | 0.69 | 350326 | 625 | 625 | 16.56 | 0.404 |
| GA crossover, repair | 8192 | 8192 | 0.00 | 18500 | 1031 | 1031 | 1.36 | 0.445 |
| GA diffusion | 8192 | 8192 | 0.00 | 99576 | 977 | 977 | 3.60 | 0.896 |
| GA diffusion, repair | 8192 | 8192 | 0.00 | 8256 | 1888 | 1888 | 1.19 | 0.885 |
| greedy, restarts | 8192 | 8192 | 0.00 | 8494 | 960 | 960 | 0.25 | — |
| GA crossover, copies kept | 1193 | 1743 | 1.00 | 409600 | 555 | 555 | 14.07 | 0.371 |
| GA diffusion, no elitism | 8192 | 8192 | 0.00 | 117135 | 4588 | 4588 | 4.11 | 0.926 |
| GA crossover, tuned | 8192 | 8192 | 0.00 | 18500 | 1031 | 1031 | 1.36 | 0.445 |
| GA diffusion, tuned | 8192 | 8192 | 0.00 | 13123 | 1277 | 1277 | 1.06 | 0.401 |

The budget is B=8192 evaluated graphs; a run also stops after 50 B proposals, a cap checked between rounds. Greedy search is charged every move it scanned. Local computations are fits and instability evaluations. Cyclic children: their share among the children of the completed generations of a genetic algorithm, dropped or, with repair, repaired. Every column is over the runs that finished, [k] their number when it is smaller.
The seconds of the methods that read the effect tests of the dataset (GA diffusion; GA diffusion, repair; GA diffusion, no elitism; GA diffusion, tuned) leave the tests out: they are computed once per dataset before the methods run, 0.0025 s on average over 100 datasets.

### E3, pooled + γ=ln(m)/2, 1 random target, known, n=10: diversity of the population after k evaluations, distinct graphs / mean edges in which two members differ

| method | 128 | 256 | 512 | 1024 | 2048 | 4096 | 8192 |
|---|---|---|---|---|---|---|---|
| MH uniform | 4.0 / 33.52 | 4.0 / 32.98 | 4.0 / 29.99 | 4.0 / 24.47 | 3.9 / 19.97 | 3.9 / 17.95 | 3.9 / 15.44 |
| MH locally balanced | 4.0 / 29.16 | 4.0 / 29.16 | 4.0 / 29.16 | 4.0 / 30.63 | 4.0 / 32.34 | 4.0 / 28.81 [96] | 4.0 / 26.58 [96] |
| population MH | 8.0 / 33.46 | 8.0 / 34.34 | 8.0 / 33.82 | 8.0 / 30.67 | 8.0 / 25.23 | 7.9 / 20.62 | 7.5 / 17.64 |
| MH T=0.3 | 4.0 / 33.47 | 4.0 / 32.30 | 4.0 / 29.62 | 4.0 / 24.30 | 3.9 / 20.60 [96] | 3.9 / 21.92 [39] | 4.0 / 24.17 [6] |
| MH T=0.1 | 4.0 / 33.39 | 4.0 / 32.45 | 4.0 / 29.71 | 4.0 / 24.56 | 4.0 / 21.04 [86] | 4.0 / 23.77 [8] | — |
| GA crossover | 20.0 / 12.77 | 20.0 / 7.29 | 20.0 / 5.96 | 20.0 / 3.77 | 20.0 / 2.52 | 20.0 / 2.61 [95] | 20.0 / 2.65 [31] |
| GA crossover, repair | 20.0 / 23.28 | 20.0 / 13.95 | 20.0 / 7.78 | 20.0 / 5.74 | 20.0 / 3.89 | 20.0 / 3.83 | 20.0 / 3.99 |
| GA diffusion | 5.0 / 5.71 | 5.0 / 5.09 | 5.0 / 4.15 | 5.0 / 3.30 | 5.0 / 2.80 | 5.0 / 2.49 | 5.0 / 2.27 |
| GA diffusion, repair | 5.0 / 12.98 | 5.0 / 10.93 | 5.0 / 8.75 | 5.0 / 6.79 | 5.0 / 5.54 | 5.0 / 4.33 | 5.0 / 3.27 |
| greedy, restarts | 1.0 / 0.00 | 1.0 / 0.00 | 1.0 / 0.00 | 1.0 / 0.26 | 1.9 / 16.83 | 3.0 / 21.47 | 4.8 / 22.42 |
| GA crossover, copies kept | 18.9 / 13.27 | 19.1 / 6.70 | 19.1 / 5.74 | 16.7 / 3.22 | 7.0 / 1.84 [15] | — | — |
| GA diffusion, no elitism | 2.4 / 6.09 | 2.4 / 5.56 | 2.5 / 5.89 | 2.3 / 5.42 | 2.4 / 5.96 | 2.3 / 5.61 | 1.9 / 4.45 |
| GA crossover, tuned | 20.0 / 23.28 | 20.0 / 13.95 | 20.0 / 7.78 | 20.0 / 5.74 | 20.0 / 3.89 | 20.0 / 3.83 | 20.0 / 3.99 |
| GA diffusion, tuned | 20.0 / 18.79 | 20.0 / 12.36 | 20.0 / 10.12 | 20.0 / 8.28 | 20.0 / 5.88 | 20.0 / 4.35 | 20.0 / 4.12 |

The population is the current state of each chain, the members of population MH and of a genetic algorithm, and the local minima of the climbs of greedy search that finished. A reversed edge counts twice. Read at the end of the round in which the method reached k evaluations, so a population may be that of a few more.
Over the runs that finished and reached k evaluations, [k] their number when it is smaller.
greedy, restarts: no climb finished on 0 of 100 datasets; there its population is the lowest graph it evaluated.

### E3, pooled + γ=ln(m)/2, 1 random target, known, n=10: units of time since the lowest loss in the population last fell / units elapsed, medians

| method (unit) | 128 | 256 | 512 | 1024 | 2048 | 4096 | 8192 |
|---|---|---|---|---|---|---|---|
| MH uniform (steps of each chain) | 2 / 32 | 3 / 80 | 6 / 144 | 24 / 288 | 190 / 656 | 1258 / 1904 | 5836 / 6794 |
| MH locally balanced (steps of each chain) | 0 / 1 | 0 / 1 | 0 / 1 | 0 / 3 | 0 / 8 | 1 / 24 [96] | 26 / 76 [96] |
| population MH (steps of the population) | 20 / 160 | 28 / 320 | 38 / 656 | 75 / 1360 | 322 / 2832 | 2112 / 6416 | 13362 / 18867 |
| MH T=0.3 (steps of each chain) | 2 / 32 | 3 / 80 | 7 / 144 | 28 / 304 | 352 / 816 [96] | 5152 / 9104 [39] | 50548 / 51728 [6] |
| MH T=0.1 (steps of each chain) | 2 / 32 | 3 / 80 | 6 / 144 | 22 / 304 | 395 / 864 [86] | 4176 / 5296 [8] | — |
| GA crossover (generations) | 1 / 17 | 1 / 30 | 1 / 54 | 4 / 103 | 87 / 229 | 1236 / 1399 [95] | 10192 / 10388 [31] |
| GA crossover, repair (generations) | 1 / 6 | 1 / 13 | 1 / 27 | 1 / 54 | 9 / 114 | 86 / 259 | 536 / 768 |
| GA diffusion (generations) | 6 / 92 | 12 / 200 | 26 / 390 | 46 / 714 | 130 / 1304 | 468 / 2446 | 1412 / 4713 |
| GA diffusion, repair (generations) | 0 / 7 | 0 / 13 | 2 / 26 | 4 / 52 | 7 / 103 | 12 / 207 | 51 / 413 |
| greedy, restarts (climbs) | 0 / 1 | 0 / 1 | 0 / 1 | 0 / 1 | 1 / 2 | 2 / 3 | 4 / 6 |
| GA crossover, copies kept (generations) | 1 / 16 | 1 / 29 | 2 / 54 | 5 / 103 | 44 / 271 [15] | — | — |
| GA diffusion, no elitism (generations) | 32 / 74 | 86 / 166 | 137 / 349 | 369 / 713 | 703 / 1437 | 1528 / 2920 | 3328 / 5830 |
| GA crossover, tuned (generations) | 1 / 6 | 1 / 13 | 1 / 27 | 1 / 54 | 9 / 114 | 86 / 259 | 536 / 768 |
| GA diffusion, tuned (generations) | 1 / 8 | 2 / 17 | 1 / 35 | 2 / 72 | 6 / 146 | 34 / 300 | 283 / 651 |

Read at the end of the round in which the method reached k evaluations, so a population may be that of a few more. A loss that ties the lowest one is no improvement. Over the runs that finished and reached k evaluations, [k] their number when it is smaller.

### E3 e3p_n10_single: failures (variant, cause, count)

| variant | cause | count |
|---|---|---|
| none |  | 0 |

### E3, observational + γ=ln(m)/2, known targets: the exact minimum is reached within the budget (share)

| method | n=5 | n=8 | n=10 |
|---|---|---|---|
| MH uniform | 1.000 | 0.660 | 0.640 |
| MH locally balanced | 0.900 | 0.240 | 0.090 |
| population MH | 0.990 | 0.720 | 0.670 |
| MH T=0.3 | 0.870 | 0.450 | 0.470 |
| MH T=0.1 | 0.800 | 0.390 | 0.430 |
| GA crossover | 0.470 | 0.020 | 0.010 |
| GA crossover, repair | 0.690 | 0.430 | 0.320 |
| GA diffusion † | 0.600 | 0.120 | 0.050 |
| GA diffusion, repair † | 0.720 | 0.270 | 0.090 |
| greedy, restarts | 0.780 | 0.290 | 0.160 |
| GA crossover, copies kept | 0.320 | 0.020 | 0.000 |
| GA diffusion, no elitism † | 0.520 | 0.000 | 0.000 |
| GA crossover, tuned | 0.690 | 0.430 | 0.320 |
| GA diffusion, tuned † | 0.930 | 0.450 | 0.360 |

Budgets: n=5: B=1024, 100 datasets, n=8: B=4096, 100 datasets, n=10: B=8192, 100 datasets.
The exact minimum is the least loss of the criterion with its price over every DAG, from its table of local scores.
A share of successes counts a failed run as no success, over the datasets that have an exact reference; [k failed] counts such runs. Other cells are over the runs that finished, [k] their number when it is smaller.
†: the method reads the effect tests of the dataset (experiment_search.significant_effects), which are computed from its interventional regimes; the criterion of this setting reads regime 0 alone, so the method has information that the criterion does not use and the other methods do not get.

### E3, observational + γ=ln(m)/2, known targets: evaluations to the first hit of the exact minimum, median [fewer evaluations: the method : MH uniform (ranks), Wilcoxon p against MH uniform]

| method | n=5 | n=8 | n=10 |
|---|---|---|---|
| MH uniform | 179.5 | 1813.5 | 3387.5 |
| MH locally balanced | 360.5 [15:84 (ranks 439.5:4510.5), p=<1e-4 (normal)] | >4096 [2:65 (ranks 4:2274), p=<1e-4 (normal)] | >8192 [2:63 (ranks 18:2127), p=<1e-4 (normal)] |
| population MH | 258 [26:74 (ranks 1236.5:3813.5), p=<1e-4 (normal)] | 2091 [35:44 (ranks 1406:1754), p=0.4 (normal)] | 4886.5 [25:53 (ranks 1028:2053), p=0.011 (normal)] |
| MH T=0.3 | 187 [39:39 (ranks 1269.5:1811.5), p=0.18 (normal)] | >4096 [29:37 (ranks 693:1518), p=0.0084 (normal)] | >8192 [31:37 (ranks 866.5:1479.5), p=0.061 (normal)] |
| MH T=0.1 | 174.5 [40:41 (ranks 1323.5:1997.5), p=0.11 (normal)] | >4096 [25:42 (ranks 634.5:1643.5), p=0.0016 (normal)] | >8192 [26:41 (ranks 664:1614), p=0.003 (normal)] |
| GA crossover | >1024 [15:85 (ranks 254.5:4795.5), p=<1e-4 (normal)] | >4096 [2:64 (ranks 8:2203), p=<1e-4 (normal)] | >8192 [1:63 (ranks 6:2074), p=<1e-4 (normal)] |
| GA crossover, repair | 555 [14:86 (ranks 324:4726), p=<1e-4 (normal)] | >4096 [13:58 (ranks 322.5:2233.5), p=<1e-4 (normal)] | >8192 [9:61 (ranks 249:2236), p=<1e-4 (normal)] |
| GA diffusion † | 428 [28:72 (ranks 702:4348), p=<1e-4 (normal)] | >4096 [4:64 (ranks 25:2321), p=<1e-4 (normal)] | >8192 [0:64 (ranks 0:2080), p=<1e-4 (normal)] |
| GA diffusion, repair † | 346 [25:75 (ranks 722.5:4327.5), p=<1e-4 (normal)] | >4096 [8:61 (ranks 92:2323), p=<1e-4 (normal)] | >8192 [1:64 (ranks 4:2141), p=<1e-4 (normal)] |
| greedy, restarts | 284.5 [30:70 (ranks 1085.5:3964.5), p=<1e-4 (normal)] | >4096 [19:49 (ranks 309.5:2036.5), p=<1e-4 (normal)] | >8192 [11:53 (ranks 122:1958), p=<1e-4 (normal)] |
| GA crossover, copies kept | >1024 [11:89 (ranks 217:4833), p=<1e-4 (normal)] | >4096 [1:65 (ranks 6:2205), p=<1e-4 (normal)] | >8192 [0:64 (ranks 0:2080), p=<1e-4 (normal)] |
| GA diffusion, no elitism † | 917 [15:85 (ranks 332:4718), p=<1e-4 (normal)] | >4096 [0:66 (ranks 0:2211), p=<1e-4 (normal)] | >8192 [0:64 (ranks 0:2080), p=<1e-4 (normal)] |
| GA crossover, tuned | 555 [14:86 (ranks 324:4726), p=<1e-4 (normal)] | >4096 [13:58 (ranks 322.5:2233.5), p=<1e-4 (normal)] | >8192 [9:61 (ranks 249:2236), p=<1e-4 (normal)] |
| GA diffusion, tuned † | 377.5 [24:76 (ranks 693:4357), p=<1e-4 (normal)] | >4096 [11:63 (ranks 316:2459), p=<1e-4 (normal)] | >8192 [9:63 (ranks 188:2440), p=<1e-4 (normal)] |

Budgets: n=5: B=1024, 100 datasets, n=8: B=4096, 100 datasets, n=10: B=8192, 100 datasets.
A dataset where the exact minimum was not reached counts as B + 1 evaluations. The median is over the runs that finished, [k] their number when it is smaller; the test pairs the datasets where both the method and MH uniform ran, "k pairs" their number when it is smaller than the runs behind the median. Fewer evaluations: the pairs in which the method needed fewer : MH uniform did. Pairs where both count B + 1 are equal and drop out of the counts and of the test, as do other equal pairs.
Wilcoxon signed-rank: equal pairs are dropped first; p from the exact distribution of the statistic (exact) when no two absolute differences are equal and at most 50 pairs differ, otherwise from its normal approximation with the correction for ties (normal).
Ranks x:y beside the counts a:b of the pairs in which each side is ahead: the sums of the ranks of the absolute differences over those pairs, in the same order, equal pairs left out and equal differences given their mean rank. The signed-rank test reads the ranks, not the counts: a side can be ahead in more pairs and behind by the sums of ranks, and the test then leans to the side of the larger sum.
†: the method reads the effect tests of the dataset (experiment_search.significant_effects), which are computed from its interventional regimes; the criterion of this setting reads regime 0 alone, so the method has information that the criterion does not use and the other methods do not get.

### E3, observational + γ=ln(m)/2, known targets: local computations up to the first hit, median over the datasets with a hit [their number]

| method | n=5 | n=8 | n=10 |
|---|---|---|---|
| MH uniform | 67.5 [100] | 340 [66] | 684 [64] |
| MH locally balanced | 69.5 [90] | 350.5 [24] | 637 [9] |
| population MH | 74 [99] | 464 [72] | 1011 [67] |
| MH T=0.3 | 63 [87] | 302 [45] | 604 [47] |
| MH T=0.1 | 62.5 [80] | 298 [39] | 580 [43] |
| GA crossover | 72 [47] | 329.5 [2] | 583 [1] |
| GA crossover, repair | 75 [69] | 450 [43] | 953.5 [32] |
| GA diffusion † | 57.5 [60] | 364 [12] | 1005 [5] |
| GA diffusion, repair † | 73 [72] | 566 [27] | 1644 [9] |
| greedy, restarts | 56 [78] | 188 [29] | 205.5 [16] |
| GA crossover, copies kept | 70 [32] | 279.5 [2] | n/a |
| GA diffusion, no elitism † | 65 [52] | n/a | n/a |
| GA crossover, tuned | 75 [69] | 450 [43] | 953.5 [32] |
| GA diffusion, tuned † | 78 [93] | 520 [45] | 1223.5 [36] |

Budgets: n=5: B=1024, 100 datasets, n=8: B=4096, 100 datasets, n=10: B=8192, 100 datasets.
Local computations are fits and instability evaluations (DagScorer.computation_count) of the method's own scorer.
†: the method reads the effect tests of the dataset (experiment_search.significant_effects), which are computed from its interventional regimes; the criterion of this setting reads regime 0 alone, so the method has information that the criterion does not use and the other methods do not get.

### E3, observational + γ=ln(m)/2, known targets: the final choice (the lowest loss among the graphs the run evaluated, at most B) is the truth: a tie among k graphs scored as a uniform pick, strictly, and against MH uniform

| method | n=5: a tie as a uniform pick | n=5: strictly | n=5: against MH uniform | n=8: a tie as a uniform pick | n=8: strictly | n=8: against MH uniform | n=10: a tie as a uniform pick | n=10: strictly | n=10: against MH uniform |
|---|---|---|---|---|---|---|---|---|---|
| MH uniform | 0.117 | 0.050 | — | 0.171 | 0.040 | — | 0.130 | 0.020 | — |
| MH locally balanced | 0.100 | 0.040 | 0.100 vs 0.117 1:3 (ranks 1:9) p=0.25 (exact) | 0.060 | 0.020 | 0.060 vs 0.171 7:31 (ranks 91:650) p=<1e-4 (normal) | 0.018 | 0.010 | 0.018 vs 0.130 2:44 (ranks 70:1011) p=<1e-4 (normal) |
| population MH | 0.117 | 0.050 | 0.117 vs 0.117 0:0 (ranks 0:0) p=1 (no pair differs) | 0.177 | 0.050 | 0.177 vs 0.171 8:6 (ranks 53:52) p=0.97 (normal) | 0.130 | 0.020 | 0.130 vs 0.130 16:9 (ranks 185:140) p=0.54 (normal) |
| MH T=0.3 | 0.088 | 0.030 | 0.088 vs 0.117 1:4 (ranks 1:14) p=0.077 (normal) | 0.116 | 0.020 | 0.116 vs 0.171 0:12 (ranks 0:78) p=0.002 (normal) | 0.088 | 0.010 | 0.088 vs 0.130 2:15 (ranks 11:142) p=0.0019 (normal) |
| MH T=0.1 | 0.084 | 0.030 | 0.084 vs 0.117 2:5 (ranks 3:25) p=0.061 (normal) | 0.110 | 0.030 | 0.110 vs 0.171 1:18 (ranks 18:172) p=0.0019 (normal) | 0.092 | 0.010 | 0.092 vs 0.130 3:15 (ranks 24:147) p=0.0072 (normal) |
| GA crossover | 0.083 | 0.050 | 0.083 vs 0.117 6:18 (ranks 101:199) p=0.16 (normal) | 0.010 | 0.010 | 0.010 vs 0.171 1:44 (ranks 41:994) p=<1e-4 (normal) | 0.000 | 0.000 | 0.000 vs 0.130 0:46 (ranks 0:1081) p=<1e-4 (normal) |
| GA crossover, repair | 0.102 | 0.060 | 0.102 vs 0.117 6:11 (ranks 55:98) p=0.31 (normal) | 0.121 | 0.030 | 0.121 vs 0.171 6:22 (ranks 98.5:307.5) p=0.017 (normal) | 0.047 | 0.000 | 0.047 vs 0.130 4:29 (ranks 40:521) p=<1e-4 (normal) |
| GA diffusion † | 0.099 | 0.040 | 0.099 vs 0.117 8:7 (ranks 45:75) p=0.39 (normal) | 0.047 | 0.040 | 0.047 vs 0.171 4:40 (ranks 127.5:862.5) p=<1e-4 (normal) | 0.000 | 0.000 | 0.000 vs 0.130 0:46 (ranks 0:1081) p=<1e-4 (normal) |
| GA diffusion, repair † | 0.113 | 0.040 | 0.113 vs 0.117 11:5 (ranks 77.5:58.5) p=0.62 (normal) | 0.085 | 0.050 | 0.085 vs 0.171 9:32 (ranks 157:704) p=0.00035 (normal) | 0.000 | 0.000 | 0.000 vs 0.130 0:46 (ranks 0:1081) p=<1e-4 (normal) |
| greedy, restarts | 0.069 | 0.020 | 0.069 vs 0.117 10:9 (ranks 58:132) p=0.14 (normal) | 0.064 | 0.010 | 0.064 vs 0.171 6:32 (ranks 79:662) p=<1e-4 (normal) | 0.026 | 0.000 | 0.026 vs 0.130 8:39 (ranks 131:997) p=<1e-4 (normal) |
| GA crossover, copies kept | 0.050 | 0.040 | 0.050 vs 0.117 3:22 (ranks 55:270) p=0.0037 (normal) | 0.020 | 0.020 | 0.020 vs 0.171 1:43 (ranks 41:949) p=<1e-4 (normal) | 0.000 | 0.000 | 0.000 vs 0.130 0:46 (ranks 0:1081) p=<1e-4 (normal) |
| GA diffusion, no elitism † | 0.105 | 0.040 | 0.105 vs 0.117 17:14 (ranks 242:254) p=0.91 (normal) | 0.000 | 0.000 | 0.000 vs 0.171 0:45 (ranks 0:1035) p=<1e-4 (normal) | 0.000 | 0.000 | 0.000 vs 0.130 0:46 (ranks 0:1081) p=<1e-4 (normal) |
| GA crossover, tuned | 0.102 | 0.060 | 0.102 vs 0.117 6:11 (ranks 55:98) p=0.31 (normal) | 0.121 | 0.030 | 0.121 vs 0.171 6:22 (ranks 98.5:307.5) p=0.017 (normal) | 0.047 | 0.000 | 0.047 vs 0.130 4:29 (ranks 40:521) p=<1e-4 (normal) |
| GA diffusion, tuned † | 0.125 | 0.060 | 0.125 vs 0.117 3:0 (ranks 6:0) p=0.25 (exact) | 0.118 | 0.040 | 0.118 vs 0.171 8:22 (ranks 91.5:373.5) p=0.0036 (normal) | 0.061 | 0.010 | 0.061 vs 0.130 12:26 (ranks 138.5:602.5) p=0.00075 (normal) |

Budgets: n=5: B=1024, 100 datasets, n=8: B=4096, 100 datasets, n=10: B=8192, 100 datasets.
The final choice is the graph of the lowest loss among the distinct graphs the run evaluated, at most B. When k of them tie that loss, the loss cannot choose between them, and the choice is scored as a uniform pick among the k: it is the truth with chance 1/k when the truth is one of them, else 0, and its Hamming distance to the truth is the mean over the k. Ties: the share of the runs with k > 1.
Strictly: the k tied graphs are one graph and it is the truth, the strict share of successes beside the share with a tie as a uniform pick.
Against MH uniform: where both successes are 0 or 1 on every dataset with an exact reference, McNemar, a:b = datasets where only the method's choice is the truth : only that of MH uniform is, a failed run a miss, [a / b failed] the failed runs of each side; otherwise a success is fractional on some dataset, and the cell is the mean success of the method vs MH uniform, the pairs in which the method's success is higher : that of MH uniform (ranks) and the signed-rank test on the datasets where both finished, [k] their number when it is smaller. p-values are two-sided and not corrected for the number of comparisons.
Wilcoxon signed-rank: equal pairs are dropped first; p from the exact distribution of the statistic (exact) when no two absolute differences are equal and at most 50 pairs differ, otherwise from its normal approximation with the correction for ties (normal).
Ranks x:y beside the counts a:b of the pairs in which each side is ahead: the sums of the ranks of the absolute differences over those pairs, in the same order, equal pairs left out and equal differences given their mean rank. The signed-rank test reads the ranks, not the counts: a side can be ahead in more pairs and behind by the sums of ranks, and the test then leans to the side of the larger sum.
A share of successes counts a failed run as no success, over the datasets that have an exact reference; [k failed] counts such runs. Other cells are over the runs that finished, [k] their number when it is smaller.
†: the method reads the effect tests of the dataset (experiment_search.significant_effects), which are computed from its interventional regimes; the criterion of this setting reads regime 0 alone, so the method has information that the criterion does not use and the other methods do not get.

### E3, observational + γ=ln(m)/2, known targets: structural Hamming distance of the final choice to the truth, mean, a tie among k graphs scored as a uniform pick

| method | n=5 | n=8 | n=10 |
|---|---|---|---|
| MH uniform | 3.97 | 4.42 | 5.33 |
| MH locally balanced | 4.12 | 6.65 | 12.34 |
| population MH | 3.99 | 3.88 | 4.87 |
| MH T=0.3 | 4.02 | 5.28 | 6.65 |
| MH T=0.1 | 3.96 | 5.41 | 7.33 |
| GA crossover | 4.45 | 11.46 | 16.91 |
| GA crossover, repair | 4.49 | 6.54 | 9.35 |
| GA diffusion † | 4.02 | 8.31 | 13.88 |
| GA diffusion, repair † | 3.84 | 7.27 | 10.60 |
| greedy, restarts | 4.19 | 6.19 | 8.74 |
| GA crossover, copies kept | 4.96 | 11.78 | 16.82 |
| GA diffusion, no elitism † | 3.71 | 11.73 | 22.78 |
| GA crossover, tuned | 4.49 | 6.54 | 9.35 |
| GA diffusion, tuned † | 3.88 | 5.50 | 8.39 |

Budgets: n=5: B=1024, 100 datasets, n=8: B=4096, 100 datasets, n=10: B=8192, 100 datasets.
The final choice is the graph of the lowest loss among the distinct graphs the run evaluated, at most B. When k of them tie that loss, the loss cannot choose between them, and the choice is scored as a uniform pick among the k: it is the truth with chance 1/k when the truth is one of them, else 0, and its Hamming distance to the truth is the mean over the k. Ties: the share of the runs with k > 1.
A share of successes counts a failed run as no success, over the datasets that have an exact reference; [k failed] counts such runs. Other cells are over the runs that finished, [k] their number when it is smaller.
†: the method reads the effect tests of the dataset (experiment_search.significant_effects), which are computed from its interventional regimes; the criterion of this setting reads regime 0 alone, so the method has information that the criterion does not use and the other methods do not get.

### E3, observational + γ=ln(m)/2, known targets: the final choice is a tie: share of the runs in which k > 1 distinct evaluated graphs share the lowest loss

| method | n=5 | n=8 | n=10 |
|---|---|---|---|
| MH uniform | 0.840 | 0.890 | 0.910 |
| MH locally balanced | 0.820 | 0.660 | 0.530 |
| population MH | 0.850 | 0.830 | 0.880 |
| MH T=0.3 | 0.810 | 0.880 | 0.920 |
| MH T=0.1 | 0.780 | 0.910 | 0.900 |
| GA crossover | 0.660 | 0.190 | 0.160 |
| GA crossover, repair | 0.730 | 0.830 | 0.840 |
| GA diffusion † | 0.820 | 0.560 | 0.220 |
| GA diffusion, repair † | 0.850 | 0.610 | 0.140 |
| greedy, restarts | 0.900 | 0.970 | 0.960 |
| GA crossover, copies kept | 0.500 | 0.070 | 0.080 |
| GA diffusion, no elitism † | 0.670 | 0.000 | 0.000 |
| GA crossover, tuned | 0.730 | 0.830 | 0.840 |
| GA diffusion, tuned † | 0.830 | 0.790 | 0.770 |

Budgets: n=5: B=1024, 100 datasets, n=8: B=4096, 100 datasets, n=10: B=8192, 100 datasets.
The final choice is the graph of the lowest loss among the distinct graphs the run evaluated, at most B. When k of them tie that loss, the loss cannot choose between them, and the choice is scored as a uniform pick among the k: it is the truth with chance 1/k when the truth is one of them, else 0, and its Hamming distance to the truth is the mean over the k. Ties: the share of the runs with k > 1.
A share of successes counts a failed run as no success, over the datasets that have an exact reference; [k failed] counts such runs. Other cells are over the runs that finished, [k] their number when it is smaller.
†: the method reads the effect tests of the dataset (experiment_search.significant_effects), which are computed from its interventional regimes; the criterion of this setting reads regime 0 alone, so the method has information that the criterion does not use and the other methods do not get.

### E3, observational + γ=ln(m)/2, known targets: calibration of the sampled edge frequencies against the true edges, Brier / expected calibration error

| method | n=5 | n=8 | n=10 |
|---|---|---|---|
| MH uniform | 0.2222 / 0.1381 | 0.1062 / 0.0381 | 0.0832 / 0.0395 |
| MH locally balanced | 0.2406 / 0.1353 | 0.1500 / 0.0685 | 0.1411 / 0.0942 |
| population MH | 0.2102 / 0.0940 | 0.1063 / 0.0313 | 0.0852 / 0.0490 |
| MH T=0.3 | 0.2494 / 0.1708 | 0.1208 / 0.0554 | 0.0942 / 0.0544 |
| MH T=0.1 | 0.2476 / 0.1641 | 0.1236 / 0.0597 | 0.1017 / 0.0646 |
| GA crossover | — | — | — |
| GA crossover, repair | — | — | — |
| GA diffusion † | — | — | — |
| GA diffusion, repair † | — | — | — |
| greedy, restarts | — | — | — |
| GA crossover, copies kept | — | — | — |
| GA diffusion, no elitism † | — | — | — |
| GA crossover, tuned | — | — | — |
| GA diffusion, tuned † | — | — | — |

Budgets: n=5: B=1024, 100 datasets, n=8: B=4096, 100 datasets, n=10: B=8192, 100 datasets.
A share of successes counts a failed run as no success, over the datasets that have an exact reference; [k failed] counts such runs. Other cells are over the runs that finished, [k] their number when it is smaller.
†: the method reads the effect tests of the dataset (experiment_search.significant_effects), which are computed from its interventional regimes; the criterion of this setting reads regime 0 alone, so the method has information that the criterion does not use and the other methods do not get.

### E3, observational + γ=ln(m)/2, known targets: calibration of the edge frequencies of the final population (chains, members or local minima), Brier / expected calibration error

| method | n=5 | n=8 | n=10 |
|---|---|---|---|
| MH uniform | 0.2242 / 0.1442 | 0.1135 / 0.0572 | 0.0874 / 0.0559 |
| MH locally balanced | 0.2507 / 0.1549 | 0.1469 / 0.0732 | 0.1389 / 0.0974 |
| population MH | 0.2210 / 0.1274 | 0.1052 / 0.0392 | 0.0829 / 0.0498 |
| MH T=0.3 | 0.2597 / 0.1900 | 0.1264 / 0.0666 | 0.0978 / 0.0634 |
| MH T=0.1 | 0.2580 / 0.1805 | 0.1279 / 0.0681 | 0.1046 / 0.0702 |
| GA crossover | 0.2892 / 0.2109 | 0.2830 / 0.2735 | 0.2510 / 0.2491 |
| GA crossover, repair | 0.2755 / 0.2032 | 0.1474 / 0.1208 | 0.1334 / 0.1195 |
| GA diffusion † | 0.2585 / 0.2109 | 0.2056 / 0.1975 | 0.2066 / 0.2057 |
| GA diffusion, repair † | 0.2419 / 0.1933 | 0.1736 / 0.1607 | 0.1498 / 0.1487 |
| greedy, restarts | 0.2304 / 0.0962 | 0.1388 / 0.0650 | 0.1209 / 0.0819 |
| GA crossover, copies kept | 0.3945 / 0.3900 | 0.3018 / 0.3018 | 0.2591 / 0.2591 |
| GA diffusion, no elitism † | 0.3135 / 0.2995 | 0.3185 / 0.3141 | 0.3374 / 0.3383 |
| GA crossover, tuned | 0.2755 / 0.2032 | 0.1474 / 0.1208 | 0.1334 / 0.1195 |
| GA diffusion, tuned † | 0.2247 / 0.1277 | 0.1223 / 0.0957 | 0.1195 / 0.1056 |

Budgets: n=5: B=1024, 100 datasets, n=8: B=4096, 100 datasets, n=10: B=8192, 100 datasets.
A share of successes counts a failed run as no success, over the datasets that have an exact reference; [k failed] counts such runs. Other cells are over the runs that finished, [k] their number when it is smaller.
†: the method reads the effect tests of the dataset (experiment_search.significant_effects), which are computed from its interventional regimes; the criterion of this setting reads regime 0 alone, so the method has information that the criterion does not use and the other methods do not get.

### E3, observational + γ=ln(m)/2, known targets, n=5: the best loss after k evaluations reaches the exact minimum (share)

| method | 16 | 32 | 64 | 128 | 256 | 512 | 1024 |
|---|---|---|---|---|---|---|---|
| MH uniform | 0.000 | 0.000 | 0.060 | 0.310 | 0.710 | 0.950 | 1.000 |
| MH locally balanced | 0.000 | 0.000 | 0.000 | 0.030 | 0.230 | 0.720 | 0.900 |
| population MH | 0.000 | 0.000 | 0.010 | 0.090 | 0.490 | 0.840 | 0.990 |
| MH T=0.3 | 0.000 | 0.000 | 0.050 | 0.360 | 0.670 | 0.870 | 0.870 |
| MH T=0.1 | 0.000 | 0.000 | 0.060 | 0.360 | 0.660 | 0.800 | 0.800 |
| GA crossover | 0.000 | 0.000 | 0.010 | 0.030 | 0.200 | 0.360 | 0.470 |
| GA crossover, repair | 0.000 | 0.000 | 0.020 | 0.040 | 0.210 | 0.470 | 0.690 |
| GA diffusion † | 0.000 | 0.000 | 0.080 | 0.240 | 0.370 | 0.520 | 0.600 |
| GA diffusion, repair † | 0.000 | 0.000 | 0.030 | 0.100 | 0.380 | 0.600 | 0.720 |
| greedy, restarts | 0.000 | 0.000 | 0.030 | 0.230 | 0.470 | 0.690 | 0.780 |
| GA crossover, copies kept | 0.000 | 0.000 | 0.010 | 0.070 | 0.230 | 0.320 | 0.320 |
| GA diffusion, no elitism † | 0.000 | 0.000 | 0.030 | 0.090 | 0.250 | 0.340 | 0.520 |
| GA crossover, tuned | 0.000 | 0.000 | 0.020 | 0.040 | 0.210 | 0.470 | 0.690 |
| GA diffusion, tuned † | 0.000 | 0.000 | 0.030 | 0.060 | 0.260 | 0.720 | 0.930 |

The truth is an exact minimiser on 0.280 of the datasets and the unique one on 0.050.
A share of successes counts a failed run as no success, over the datasets that have an exact reference; [k failed] counts such runs. Other cells are over the runs that finished, [k] their number when it is smaller.
†: the method reads the effect tests of the dataset (experiment_search.significant_effects), which are computed from its interventional regimes; the criterion of this setting reads regime 0 alone, so the method has information that the criterion does not use and the other methods do not get.
Runs that the cap on proposals stopped before B evaluations keep at every later checkpoint the best loss and the mass they had when they stopped: MH uniform 62 of 100; population MH 37 of 100; MH T=0.3 100 of 100; MH T=0.1 100 of 100; GA crossover 45 of 100; GA diffusion 43 of 100; GA crossover, copies kept 100 of 100.

### E3, observational + γ=ln(m)/2, known targets, n=5: mass of π on the graphs evaluated after k evaluations, median [quartiles]

| method | 16 | 32 | 64 | 128 | 256 | 512 | 1024 |
|---|---|---|---|---|---|---|---|
| MH uniform | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.001] | 0.055 [0.004, 0.226] | 0.627 [0.237, 0.860] | 0.975 [0.908, 0.996] | 0.997 [0.991, 0.999] |
| MH locally balanced | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.007 [0.000, 0.106] | 0.657 [0.219, 0.909] | 0.973 [0.801, 0.997] |
| population MH | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.001 [0.000, 0.009] | 0.216 [0.087, 0.484] | 0.925 [0.622, 0.985] | 0.998 [0.992, 1.000] |
| MH T=0.3 | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.001] | 0.071 [0.003, 0.274] | 0.647 [0.200, 0.917] | 0.952 [0.799, 0.989] | 0.952 [0.825, 0.990] |
| MH T=0.1 | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.001] | 0.074 [0.002, 0.291] | 0.610 [0.235, 0.896] | 0.914 [0.636, 0.983] | 0.914 [0.636, 0.983] |
| GA crossover | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.001] | 0.004 [0.001, 0.069] | 0.063 [0.005, 0.289] | 0.187 [0.010, 0.350] |
| GA crossover, repair | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.001] | 0.002 [0.000, 0.061] | 0.152 [0.007, 0.595] | 0.721 [0.244, 0.939] |
| GA diffusion † | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.005] | 0.008 [0.001, 0.079] | 0.081 [0.005, 0.319] | 0.272 [0.024, 0.707] | 0.556 [0.188, 0.903] |
| GA diffusion, repair † | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.002 [0.000, 0.018] | 0.112 [0.004, 0.359] | 0.556 [0.216, 0.880] | 0.852 [0.403, 0.973] |
| greedy, restarts | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.003 [0.000, 0.128] | 0.177 [0.011, 0.489] | 0.487 [0.206, 0.780] | 0.740 [0.526, 0.930] |
| GA crossover, copies kept | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.001] | 0.006 [0.001, 0.078] | 0.019 [0.002, 0.159] | 0.019 [0.002, 0.159] |
| GA diffusion, no elitism † | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.001] | 0.001 [0.000, 0.012] | 0.017 [0.002, 0.104] | 0.078 [0.006, 0.254] | 0.220 [0.045, 0.558] |
| GA crossover, tuned | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.001] | 0.002 [0.000, 0.061] | 0.152 [0.007, 0.595] | 0.721 [0.244, 0.939] |
| GA diffusion, tuned † | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.001] | 0.011 [0.002, 0.108] | 0.510 [0.313, 0.737] | 0.968 [0.874, 0.991] |

π(G) ∝ exp(-J(G)) over the DAGs, J the loss of the criterion with its price. The mass of π on the distinct graphs a method evaluated is the accuracy of its weights estimate (each graph weighted by exp(-J)): the total variation of that estimate to π is 1 minus the mass.
†: the method reads the effect tests of the dataset (experiment_search.significant_effects), which are computed from its interventional regimes; the criterion of this setting reads regime 0 alone, so the method has information that the criterion does not use and the other methods do not get.
Runs that the cap on proposals stopped before B evaluations keep at every later checkpoint the best loss and the mass they had when they stopped: MH uniform 62 of 100; population MH 37 of 100; MH T=0.3 100 of 100; MH T=0.1 100 of 100; GA crossover 45 of 100; GA diffusion 43 of 100; GA crossover, copies kept 100 of 100.

### E3, observational + γ=ln(m)/2, known targets, n=5: cost of the whole run

| method | evaluated graphs, smallest | evaluated graphs, mean | stopped by the cap | proposals, mean | local computations, mean | of them fits | seconds, mean | cyclic children |
|---|---|---|---|---|---|---|---|---|
| MH uniform | 378 | 856 | 0.62 | 42156 | 77 | 77 | 0.83 | — |
| MH locally balanced | 1024 | 1024 | 0.00 | 2917 | 77 | 77 | 0.13 | — |
| population MH | 422 | 971 | 0.37 | 33836 | 79 | 79 | 1.33 | — |
| MH T=0.3 | 150 | 399 | 1.00 | 51200 | 71 | 71 | 0.93 | — |
| MH T=0.1 | 173 | 348 | 1.00 | 51200 | 70 | 70 | 0.92 | — |
| GA crossover | 314 | 912 | 0.45 | 33026 | 73 | 73 | 0.55 | 0.545 |
| GA crossover, repair | 1024 | 1024 | 0.00 | 2278 | 78 | 78 | 0.09 | 0.566 |
| GA diffusion † | 629 | 959 | 0.43 | 39639 | 73 | 73 | 0.57 | 0.567 |
| GA diffusion, repair † | 1024 | 1024 | 0.00 | 3449 | 78 | 78 | 0.12 | 0.570 |
| greedy, restarts | 1024 | 1024 | 0.00 | 1311 | 79 | 79 | 0.02 | — |
| GA crossover, copies kept | 169 | 295 | 1.00 | 51200 | 69 | 69 | 0.78 | 0.445 |
| GA diffusion, no elitism † | 1024 | 1024 | 0.00 | 13086 | 76 | 76 | 0.19 | 0.572 |
| GA crossover, tuned | 1024 | 1024 | 0.00 | 2278 | 78 | 78 | 0.09 | 0.566 |
| GA diffusion, tuned † | 1024 | 1024 | 0.00 | 9933 | 79 | 79 | 0.14 | 0.201 |

The budget is B=1024 evaluated graphs; a run also stops after 50 B proposals, a cap checked between rounds. Greedy search is charged every move it scanned. Local computations are fits and instability evaluations. Cyclic children: their share among the children of the completed generations of a genetic algorithm, dropped or, with repair, repaired. Every column is over the runs that finished, [k] their number when it is smaller.
The seconds of the methods that read the effect tests of the dataset (GA diffusion; GA diffusion, repair; GA diffusion, no elitism; GA diffusion, tuned) leave the tests out: they are computed once per dataset before the methods run, 0.0054 s on average over 100 datasets.
†: the method reads the effect tests of the dataset (experiment_search.significant_effects), which are computed from its interventional regimes; the criterion of this setting reads regime 0 alone, so the method has information that the criterion does not use and the other methods do not get.

### E3, observational + γ=ln(m)/2, known targets, n=5: diversity of the population after k evaluations, distinct graphs / mean edges in which two members differ

| method | 16 | 32 | 64 | 128 | 256 | 512 | 1024 |
|---|---|---|---|---|---|---|---|
| MH uniform | 4.0 / 8.90 | 4.0 / 8.90 | 4.0 / 8.79 | 3.9 / 8.35 | 3.8 / 7.27 | 3.7 / 6.61 [93] | 3.9 / 7.82 [38] |
| MH locally balanced | 4.0 / 7.18 | 4.0 / 7.18 | 4.0 / 7.18 | 4.0 / 7.18 | 4.0 / 8.33 | 3.9 / 8.01 | 3.8 / 7.28 |
| population MH | 8.0 / 7.49 | 8.0 / 7.96 | 8.0 / 8.66 | 8.0 / 9.06 | 7.8 / 8.80 | 7.1 / 7.62 [99] | 6.7 / 7.08 [63] |
| MH T=0.3 | 4.0 / 8.89 | 4.0 / 8.89 | 4.0 / 8.77 | 3.9 / 8.45 | 3.6 / 7.18 [92] | 3.5 / 7.18 [17] | — |
| MH T=0.1 | 4.0 / 8.88 | 4.0 / 8.88 | 4.0 / 8.71 | 3.9 / 8.49 | 3.8 / 7.29 [84] | 4.0 / 8.22 [3] | — |
| GA crossover | 20.0 / 7.71 | 20.0 / 7.69 | 20.0 / 7.40 | 20.0 / 6.29 | 20.0 / 4.91 | 20.0 / 4.59 [97] | 20.0 / 5.07 [55] |
| GA crossover, repair | 20.0 / 7.75 | 20.0 / 7.75 | 20.0 / 7.51 | 20.0 / 6.71 | 20.0 / 5.56 | 20.0 / 5.21 | 20.0 / 5.42 |
| GA diffusion † | 5.0 / 6.32 | 5.0 / 5.05 | 5.0 / 3.51 | 5.0 / 3.15 | 5.0 / 3.30 | 5.0 / 3.47 | 5.0 / 3.72 [57] |
| GA diffusion, repair † | 5.0 / 6.91 | 5.0 / 6.22 | 5.0 / 5.51 | 5.0 / 4.41 | 5.0 / 3.89 | 5.0 / 3.65 | 5.0 / 3.80 |
| greedy, restarts | 1.0 / 0.00 | 1.0 / 0.00 | 1.0 / 0.00 | 1.3 / 2.32 | 2.7 / 7.86 | 5.1 / 7.84 | 8.6 / 7.86 |
| GA crossover, copies kept | 19.7 / 7.70 | 19.5 / 7.68 | 18.6 / 7.24 | 15.7 / 5.37 | 8.9 / 3.55 [69] | 4.0 / 2.09 [1] | — |
| GA diffusion, no elitism † | 4.6 / 6.14 | 4.4 / 4.69 | 3.8 / 2.47 | 3.6 / 2.22 | 3.6 / 2.14 | 3.6 / 2.19 | 3.6 / 2.14 |
| GA crossover, tuned | 20.0 / 7.75 | 20.0 / 7.75 | 20.0 / 7.51 | 20.0 / 6.71 | 20.0 / 5.56 | 20.0 / 5.21 | 20.0 / 5.42 |
| GA diffusion, tuned † | 20.0 / 7.98 | 20.0 / 7.98 | 20.0 / 7.90 | 20.0 / 7.38 | 20.0 / 6.58 | 20.0 / 5.57 | 20.0 / 5.64 |

The population is the current state of each chain, the members of population MH and of a genetic algorithm, and the local minima of the climbs of greedy search that finished. A reversed edge counts twice. Read at the end of the round in which the method reached k evaluations, so a population may be that of a few more.
Over the runs that finished and reached k evaluations, [k] their number when it is smaller.
greedy, restarts: no climb finished on 0 of 100 datasets; there its population is the lowest graph it evaluated.
†: the method reads the effect tests of the dataset (experiment_search.significant_effects), which are computed from its interventional regimes; the criterion of this setting reads regime 0 alone, so the method has information that the criterion does not use and the other methods do not get.

### E3, observational + γ=ln(m)/2, known targets, n=5: units of time since the lowest loss in the population last fell / units elapsed, medians

| method (unit) | 16 | 32 | 64 | 128 | 256 | 512 | 1024 |
|---|---|---|---|---|---|---|---|
| MH uniform (steps of each chain) | 3 / 16 | 3 / 16 | 8 / 32 | 20 / 48 | 69 / 112 | 986 / 1072 [93] | 6324 / 6776 [38] |
| MH locally balanced (steps of each chain) | 0 / 1 | 0 / 1 | 0 / 1 | 0 / 1 | 0 / 4 | 8 / 14 | 128 / 156 |
| population MH (steps of the population) | 8 / 16 | 16 / 32 | 17 / 80 | 33 / 160 | 158 / 384 | 833 / 1152 [99] | 17585 / 20784 [63] |
| MH T=0.3 (steps of each chain) | 3 / 16 | 3 / 16 | 8 / 32 | 19 / 48 | 78 / 128 [92] | 2703 / 2848 [17] | — |
| MH T=0.1 (steps of each chain) | 3 / 16 | 3 / 16 | 8 / 32 | 19 / 48 | 78 / 128 [84] | 2703 / 2768 [3] | — |
| GA crossover (generations) | 1 / 1 | 1 / 2 | 2 / 5 | 4 / 13 | 12 / 34 | 82 / 113 [97] | 655 / 726 [55] |
| GA crossover, repair (generations) | 1 / 1 | 1 / 1 | 1 / 3 | 2 / 6 | 4 / 15 | 16 / 36 | 72 / 102 |
| GA diffusion † (generations) | 0 / 2 | 1 / 5 | 4 / 16 | 23 / 44 | 102 / 140 | 358 / 458 | 1403 / 1652 [57] |
| GA diffusion, repair † (generations) | 0 / 1 | 0 / 2 | 0 / 4 | 2 / 9 | 9 / 21 | 38 / 54 | 151 / 172 |
| greedy, restarts (climbs) | 0 / 1 | 0 / 1 | 0 / 1 | 0 / 1 | 2 / 3 | 4 / 6 | 10 / 13 |
| GA crossover, copies kept (generations) | 1 / 1 | 1 / 2 | 2 / 5 | 3 / 14 | 14 / 39 [69] | 67 / 140 [1] | — |
| GA diffusion, no elitism † (generations) | 0 / 2 | 1 / 5 | 5 / 15 | 18 / 40 | 62 / 102 | 187 / 253 | 446 / 618 |
| GA crossover, tuned (generations) | 1 / 1 | 1 / 1 | 1 / 3 | 2 / 6 | 4 / 15 | 16 / 36 | 72 / 102 |
| GA diffusion, tuned † (generations) | 0 / 1 | 0 / 1 | 0 / 2 | 1 / 4 | 3 / 10 | 12 / 25 | 74 / 87 |

Read at the end of the round in which the method reached k evaluations, so a population may be that of a few more. A loss that ties the lowest one is no improvement. Over the runs that finished and reached k evaluations, [k] their number when it is smaller.
†: the method reads the effect tests of the dataset (experiment_search.significant_effects), which are computed from its interventional regimes; the criterion of this setting reads regime 0 alone, so the method has information that the criterion does not use and the other methods do not get.

### E3 e3p_n5_observational: failures (variant, cause, count)

| variant | cause | count |
|---|---|---|
| none |  | 0 |

### E3, observational + γ=ln(m)/2, known targets, n=8: the best loss after k evaluations reaches the exact minimum (share)

| method | 64 | 128 | 256 | 512 | 1024 | 2048 | 4096 |
|---|---|---|---|---|---|---|---|
| MH uniform | 0.000 | 0.000 | 0.000 | 0.030 | 0.250 | 0.580 | 0.660 |
| MH locally balanced | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.070 | 0.240 |
| population MH | 0.000 | 0.000 | 0.000 | 0.000 | 0.120 | 0.470 | 0.720 |
| MH T=0.3 | 0.000 | 0.000 | 0.000 | 0.050 | 0.300 | 0.430 | 0.450 |
| MH T=0.1 | 0.000 | 0.000 | 0.000 | 0.060 | 0.250 | 0.390 | 0.390 |
| GA crossover | 0.000 | 0.000 | 0.000 | 0.000 | 0.010 | 0.020 | 0.020 |
| GA crossover, repair | 0.000 | 0.000 | 0.000 | 0.000 | 0.070 | 0.220 | 0.430 |
| GA diffusion † | 0.000 | 0.000 | 0.000 | 0.000 | 0.020 | 0.040 | 0.120 |
| GA diffusion, repair † | 0.000 | 0.000 | 0.000 | 0.000 | 0.010 | 0.120 | 0.270 |
| greedy, restarts | 0.000 | 0.000 | 0.000 | 0.020 | 0.150 | 0.200 | 0.290 |
| GA crossover, copies kept | 0.000 | 0.000 | 0.010 | 0.010 | 0.020 | 0.020 | 0.020 |
| GA diffusion, no elitism † | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| GA crossover, tuned | 0.000 | 0.000 | 0.000 | 0.000 | 0.070 | 0.220 | 0.430 |
| GA diffusion, tuned † | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.150 | 0.450 |

The truth is an exact minimiser on 0.500 of the datasets and the unique one on 0.050.
A share of successes counts a failed run as no success, over the datasets that have an exact reference; [k failed] counts such runs. Other cells are over the runs that finished, [k] their number when it is smaller.
†: the method reads the effect tests of the dataset (experiment_search.significant_effects), which are computed from its interventional regimes; the criterion of this setting reads regime 0 alone, so the method has information that the criterion does not use and the other methods do not get.
Runs that the cap on proposals stopped before B evaluations keep at every later checkpoint the best loss and the mass they had when they stopped: MH T=0.3 92 of 100; MH T=0.1 100 of 100; GA crossover 63 of 100; GA crossover, copies kept 100 of 100.

### E3, observational + γ=ln(m)/2, known targets, n=8: mass of π on the graphs evaluated after k evaluations, median [quartiles]

| method | 64 | 128 | 256 | 512 | 1024 | 2048 | 4096 |
|---|---|---|---|---|---|---|---|
| MH uniform | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.010 [0.000, 0.272] | 0.568 [0.007, 0.920] | 0.899 [0.113, 0.977] |
| MH locally balanced | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.001 [0.000, 0.179] |
| population MH | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.004] | 0.094 [0.006, 0.799] | 0.873 [0.300, 0.962] |
| MH T=0.3 | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.001] | 0.011 [0.000, 0.276] | 0.148 [0.004, 0.944] | 0.307 [0.005, 0.952] |
| MH T=0.1 | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.007 [0.000, 0.229] | 0.063 [0.002, 0.907] | 0.075 [0.002, 0.912] |
| GA crossover | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] |
| GA crossover, repair | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.129] | 0.100 [0.000, 0.879] |
| GA diffusion † | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.001] | 0.000 [0.000, 0.002] |
| GA diffusion, repair † | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.003] | 0.002 [0.000, 0.220] |
| greedy, restarts | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.002] | 0.000 [0.000, 0.022] | 0.003 [0.000, 0.321] |
| GA crossover, copies kept | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] |
| GA diffusion, no elitism † | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] |
| GA crossover, tuned | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.129] | 0.100 [0.000, 0.879] |
| GA diffusion, tuned † | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.016] | 0.175 [0.001, 0.711] |

π(G) ∝ exp(-J(G)) over the DAGs, J the loss of the criterion with its price. The mass of π on the distinct graphs a method evaluated is the accuracy of its weights estimate (each graph weighted by exp(-J)): the total variation of that estimate to π is 1 minus the mass.
†: the method reads the effect tests of the dataset (experiment_search.significant_effects), which are computed from its interventional regimes; the criterion of this setting reads regime 0 alone, so the method has information that the criterion does not use and the other methods do not get.
Runs that the cap on proposals stopped before B evaluations keep at every later checkpoint the best loss and the mass they had when they stopped: MH T=0.3 92 of 100; MH T=0.1 100 of 100; GA crossover 63 of 100; GA crossover, copies kept 100 of 100.

### E3, observational + γ=ln(m)/2, known targets, n=8: cost of the whole run

| method | evaluated graphs, smallest | evaluated graphs, mean | stopped by the cap | proposals, mean | local computations, mean | of them fits | seconds, mean | cyclic children |
|---|---|---|---|---|---|---|---|---|
| MH uniform | 4096 | 4096 | 0.00 | 18179 | 432 | 432 | 1.41 | — |
| MH locally balanced | 4096 | 4096 | 0.00 | 274 | 406 | 406 | 0.10 | — |
| population MH | 4096 | 4096 | 0.00 | 11379 | 541 | 541 | 1.54 | — |
| MH T=0.3 | 1214 | 2288 | 0.92 | 197091 | 349 | 349 | 6.08 | — |
| MH T=0.1 | 899 | 1672 | 1.00 | 204800 | 329 | 329 | 5.91 | — |
| GA crossover | 1955 | 3492 | 0.63 | 163860 | 354 | 354 | 4.90 | 0.432 |
| GA crossover, repair | 4096 | 4096 | 0.00 | 8214 | 485 | 485 | 0.44 | 0.486 |
| GA diffusion † | 4096 | 4096 | 0.00 | 39209 | 386 | 386 | 0.99 | 0.815 |
| GA diffusion, repair † | 4096 | 4096 | 0.00 | 4388 | 610 | 610 | 0.39 | 0.803 |
| greedy, restarts | 4096 | 4096 | 0.00 | 4331 | 500 | 500 | 0.10 | — |
| GA crossover, copies kept | 585 | 984 | 1.00 | 204800 | 317 | 317 | 5.06 | 0.393 |
| GA diffusion, no elitism † | 4096 | 4096 | 0.00 | 30396 | 927 | 927 | 0.77 | 0.844 |
| GA crossover, tuned | 4096 | 4096 | 0.00 | 8214 | 485 | 485 | 0.44 | 0.486 |
| GA diffusion, tuned † | 4096 | 4096 | 0.00 | 8653 | 567 | 567 | 0.29 | 0.343 |

The budget is B=4096 evaluated graphs; a run also stops after 50 B proposals, a cap checked between rounds. Greedy search is charged every move it scanned. Local computations are fits and instability evaluations. Cyclic children: their share among the children of the completed generations of a genetic algorithm, dropped or, with repair, repaired. Every column is over the runs that finished, [k] their number when it is smaller.
The seconds of the methods that read the effect tests of the dataset (GA diffusion; GA diffusion, repair; GA diffusion, no elitism; GA diffusion, tuned) leave the tests out: they are computed once per dataset before the methods run, 0.013 s on average over 100 datasets.
†: the method reads the effect tests of the dataset (experiment_search.significant_effects), which are computed from its interventional regimes; the criterion of this setting reads regime 0 alone, so the method has information that the criterion does not use and the other methods do not get.

### E3, observational + γ=ln(m)/2, known targets, n=8: diversity of the population after k evaluations, distinct graphs / mean edges in which two members differ

| method | 64 | 128 | 256 | 512 | 1024 | 2048 | 4096 |
|---|---|---|---|---|---|---|---|
| MH uniform | 4.0 / 21.10 | 4.0 / 21.48 | 4.0 / 20.62 | 4.0 / 18.75 | 4.0 / 15.69 | 4.0 / 14.43 | 3.9 / 12.97 |
| MH locally balanced | 4.0 / 18.61 | 4.0 / 18.61 | 4.0 / 18.61 | 4.0 / 19.56 | 4.0 / 21.03 | 4.0 / 18.76 | 4.0 / 17.46 |
| population MH | 8.0 / 20.81 | 8.0 / 21.76 | 8.0 / 22.21 | 8.0 / 21.31 | 8.0 / 18.76 | 7.9 / 15.97 | 7.4 / 14.10 |
| MH T=0.3 | 4.0 / 20.92 | 4.0 / 21.48 | 4.0 / 20.57 | 4.0 / 18.47 | 4.0 / 15.65 | 3.9 / 16.27 [51] | 4.0 / 18.79 [8] |
| MH T=0.1 | 4.0 / 21.00 | 4.0 / 21.53 | 4.0 / 20.54 | 4.0 / 18.37 | 3.9 / 16.02 [95] | 4.0 / 16.96 [17] | — |
| GA crossover | 20.0 / 17.14 | 20.0 / 10.96 | 20.0 / 6.52 | 20.0 / 4.29 | 20.0 / 2.64 | 20.0 / 2.72 [98] | 20.0 / 2.72 [37] |
| GA crossover, repair | 20.0 / 18.60 | 20.0 / 14.94 | 20.0 / 9.68 | 20.0 / 6.53 | 20.0 / 4.28 | 20.0 / 4.22 | 20.0 / 4.32 |
| GA diffusion † | 5.0 / 4.71 | 5.0 / 4.05 | 5.0 / 3.48 | 5.0 / 2.68 | 5.0 / 2.54 | 5.0 / 2.59 | 5.0 / 2.85 |
| GA diffusion, repair † | 5.0 / 11.46 | 5.0 / 9.23 | 5.0 / 7.03 | 5.0 / 5.35 | 5.0 / 3.99 | 5.0 / 3.31 | 5.0 / 3.21 |
| greedy, restarts | 1.0 / 0.00 | 1.0 / 0.00 | 1.0 / 0.00 | 1.0 / 0.27 | 2.0 / 15.54 | 3.8 / 17.05 | 6.2 / 17.08 |
| GA crossover, copies kept | 18.9 / 16.49 | 18.7 / 10.10 | 18.5 / 5.93 | 16.7 / 3.76 | 8.3 / 2.12 [37] | — | — |
| GA diffusion, no elitism † | 3.8 / 7.49 | 3.5 / 6.94 | 3.6 / 7.02 | 3.8 / 6.76 | 3.6 / 7.19 | 4.0 / 6.68 | 3.0 / 6.28 |
| GA crossover, tuned | 20.0 / 18.60 | 20.0 / 14.94 | 20.0 / 9.68 | 20.0 / 6.53 | 20.0 / 4.28 | 20.0 / 4.22 | 20.0 / 4.32 |
| GA diffusion, tuned † | 20.0 / 20.18 | 20.0 / 16.53 | 20.0 / 12.92 | 20.0 / 9.68 | 20.0 / 6.78 | 20.0 / 4.88 | 20.0 / 4.39 |

The population is the current state of each chain, the members of population MH and of a genetic algorithm, and the local minima of the climbs of greedy search that finished. A reversed edge counts twice. Read at the end of the round in which the method reached k evaluations, so a population may be that of a few more.
Over the runs that finished and reached k evaluations, [k] their number when it is smaller.
greedy, restarts: no climb finished on 0 of 100 datasets; there its population is the lowest graph it evaluated.
†: the method reads the effect tests of the dataset (experiment_search.significant_effects), which are computed from its interventional regimes; the criterion of this setting reads regime 0 alone, so the method has information that the criterion does not use and the other methods do not get.

### E3, observational + γ=ln(m)/2, known targets, n=8: units of time since the lowest loss in the population last fell / units elapsed, medians

| method (unit) | 64 | 128 | 256 | 512 | 1024 | 2048 | 4096 |
|---|---|---|---|---|---|---|---|
| MH uniform (steps of each chain) | 1 / 16 | 4 / 48 | 6 / 80 | 17 / 160 | 114 / 336 | 650 / 1040 | 3592 / 4043 |
| MH locally balanced (steps of each chain) | 0 / 1 | 0 / 1 | 0 / 1 | 0 / 2 | 0 / 6 | 2 / 16 | 20 / 50 |
| population MH (steps of the population) | 16 / 80 | 20 / 160 | 27 / 320 | 80 / 672 | 202 / 1424 | 1216 / 3256 | 6412 / 9223 |
| MH T=0.3 (steps of each chain) | 1 / 16 | 3 / 48 | 7 / 80 | 23 / 160 | 145 / 400 | 3837 / 4592 [51] | 23904 / 29800 [8] |
| MH T=0.1 (steps of each chain) | 1 / 16 | 3 / 48 | 8 / 80 | 22 / 160 | 188 / 416 [95] | 1358 / 2112 [17] | — |
| GA crossover (generations) | 1 / 7 | 1 / 15 | 2 / 29 | 4 / 56 | 30 / 116 | 508 / 598 [98] | 3664 / 3935 [37] |
| GA crossover, repair (generations) | 1 / 3 | 1 / 6 | 1 / 13 | 2 / 27 | 5 / 57 | 50 / 130 | 228 / 346 |
| GA diffusion † (generations) | 2 / 22 | 5 / 52 | 10 / 110 | 31 / 217 | 81 / 421 | 295 / 796 | 832 / 1620 |
| GA diffusion, repair † (generations) | 0 / 3 | 0 / 7 | 1 / 13 | 3 / 27 | 6 / 54 | 21 / 108 | 90 / 219 |
| greedy, restarts (climbs) | 0 / 1 | 0 / 1 | 0 / 1 | 0 / 1 | 1 / 2 | 2 / 4 | 5 / 7 |
| GA crossover, copies kept (generations) | 2 / 7 | 1 / 15 | 2 / 29 | 3 / 56 | 24 / 134 [37] | — | — |
| GA diffusion, no elitism † (generations) | 6 / 17 | 17 / 42 | 38 / 89 | 88 / 180 | 169 / 367 | 374 / 747 | 857 / 1489 |
| GA crossover, tuned (generations) | 1 / 3 | 1 / 6 | 1 / 13 | 2 / 27 | 5 / 57 | 50 / 130 | 228 / 346 |
| GA diffusion, tuned † (generations) | 0 / 1 | 0 / 2 | 0 / 5 | 0 / 9 | 1 / 19 | 3 / 38 | 38 / 86 |

Read at the end of the round in which the method reached k evaluations, so a population may be that of a few more. A loss that ties the lowest one is no improvement. Over the runs that finished and reached k evaluations, [k] their number when it is smaller.
†: the method reads the effect tests of the dataset (experiment_search.significant_effects), which are computed from its interventional regimes; the criterion of this setting reads regime 0 alone, so the method has information that the criterion does not use and the other methods do not get.

### E3 e3p_n8_observational: failures (variant, cause, count)

| variant | cause | count |
|---|---|---|
| none |  | 0 |

### E3, observational + γ=ln(m)/2, known targets, n=10: the best loss after k evaluations reaches the exact minimum (share)

| method | 128 | 256 | 512 | 1024 | 2048 | 4096 | 8192 |
|---|---|---|---|---|---|---|---|
| MH uniform | 0.000 | 0.000 | 0.000 | 0.030 | 0.260 | 0.550 | 0.640 |
| MH locally balanced | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.020 | 0.090 |
| population MH | 0.000 | 0.000 | 0.000 | 0.000 | 0.090 | 0.440 | 0.670 |
| MH T=0.3 | 0.000 | 0.000 | 0.000 | 0.060 | 0.240 | 0.440 | 0.470 |
| MH T=0.1 | 0.000 | 0.000 | 0.000 | 0.020 | 0.270 | 0.390 | 0.430 |
| GA crossover | 0.000 | 0.000 | 0.000 | 0.000 | 0.010 | 0.010 | 0.010 |
| GA crossover, repair | 0.000 | 0.000 | 0.000 | 0.000 | 0.070 | 0.180 | 0.320 |
| GA diffusion † | 0.000 | 0.000 | 0.000 | 0.000 | 0.010 | 0.030 | 0.050 |
| GA diffusion, repair † | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.020 | 0.090 |
| greedy, restarts | 0.000 | 0.000 | 0.000 | 0.030 | 0.130 | 0.150 | 0.160 |
| GA crossover, copies kept | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| GA diffusion, no elitism † | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| GA crossover, tuned | 0.000 | 0.000 | 0.000 | 0.000 | 0.070 | 0.180 | 0.320 |
| GA diffusion, tuned † | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.120 | 0.360 |

The truth is an exact minimiser on 0.650 of the datasets and the unique one on 0.020.
A share of successes counts a failed run as no success, over the datasets that have an exact reference; [k failed] counts such runs. Other cells are over the runs that finished, [k] their number when it is smaller.
†: the method reads the effect tests of the dataset (experiment_search.significant_effects), which are computed from its interventional regimes; the criterion of this setting reads regime 0 alone, so the method has information that the criterion does not use and the other methods do not get.
Runs that the cap on proposals stopped before B evaluations keep at every later checkpoint the best loss and the mass they had when they stopped: MH locally balanced 1 of 100; MH T=0.3 84 of 100; MH T=0.1 99 of 100; GA crossover 68 of 100; GA diffusion 3 of 100; GA crossover, copies kept 100 of 100.

### E3, observational + γ=ln(m)/2, known targets, n=10: mass of π on the graphs evaluated after k evaluations, median [quartiles]

| method | 128 | 256 | 512 | 1024 | 2048 | 4096 | 8192 |
|---|---|---|---|---|---|---|---|
| MH uniform | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.064] | 0.346 [0.000, 0.834] | 0.784 [0.001, 0.940] |
| MH locally balanced | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] |
| population MH | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.049 [0.000, 0.364] | 0.694 [0.000, 0.903] |
| MH T=0.3 | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.160] | 0.115 [0.000, 0.849] | 0.287 [0.000, 0.909] |
| MH T=0.1 | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.194] | 0.008 [0.000, 0.818] | 0.068 [0.000, 0.885] |
| GA crossover | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] |
| GA crossover, repair | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.006] | 0.000 [0.000, 0.707] |
| GA diffusion † | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] |
| GA diffusion, repair † | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] |
| greedy, restarts | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.001] | 0.000 [0.000, 0.010] | 0.000 [0.000, 0.015] |
| GA crossover, copies kept | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] |
| GA diffusion, no elitism † | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] |
| GA crossover, tuned | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.006] | 0.000 [0.000, 0.707] |
| GA diffusion, tuned † | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.000] | 0.000 [0.000, 0.001] | 0.003 [0.000, 0.418] |

π(G) ∝ exp(-J(G)) over the DAGs, J the loss of the criterion with its price. The mass of π on the distinct graphs a method evaluated is the accuracy of its weights estimate (each graph weighted by exp(-J)): the total variation of that estimate to π is 1 minus the mass.
†: the method reads the effect tests of the dataset (experiment_search.significant_effects), which are computed from its interventional regimes; the criterion of this setting reads regime 0 alone, so the method has information that the criterion does not use and the other methods do not get.
Runs that the cap on proposals stopped before B evaluations keep at every later checkpoint the best loss and the mass they had when they stopped: MH locally balanced 1 of 100; MH T=0.3 84 of 100; MH T=0.1 99 of 100; GA crossover 68 of 100; GA diffusion 3 of 100; GA crossover, copies kept 100 of 100.

### E3, observational + γ=ln(m)/2, known targets, n=10: cost of the whole run

| method | evaluated graphs, smallest | evaluated graphs, mean | stopped by the cap | proposals, mean | local computations, mean | of them fits | seconds, mean | cyclic children |
|---|---|---|---|---|---|---|---|---|
| MH uniform | 8192 | 8192 | 0.00 | 20393 | 868 | 868 | 4.28 | — |
| MH locally balanced | 3473 | 8145 | 0.01 | 4954 | 774 | 774 | 0.64 | — |
| population MH | 8192 | 8192 | 0.00 | 16163 | 1188 | 1188 | 4.58 | — |
| MH T=0.3 | 2025 | 5455 | 0.84 | 366611 | 671 | 671 | 28.62 | — |
| MH T=0.1 | 1931 | 3744 | 0.99 | 406074 | 629 | 629 | 27.52 | — |
| GA crossover | 2718 | 6693 | 0.68 | 333661 | 617 | 617 | 15.60 | 0.412 |
| GA crossover, repair | 8192 | 8192 | 0.00 | 16518 | 1013 | 1013 | 1.25 | 0.472 |
| GA diffusion † | 5723 | 8122 | 0.03 | 149191 | 971 | 971 | 5.19 | 0.925 |
| GA diffusion, repair † | 8192 | 8192 | 0.00 | 8227 | 1932 | 1932 | 1.27 | 0.913 |
| greedy, restarts | 8192 | 8192 | 0.00 | 8490 | 980 | 980 | 0.25 | — |
| GA crossover, copies kept | 1156 | 1707 | 1.00 | 409600 | 554 | 554 | 13.97 | 0.377 |
| GA diffusion, no elitism † | 8192 | 8192 | 0.00 | 166167 | 4229 | 4229 | 5.58 | 0.947 |
| GA crossover, tuned | 8192 | 8192 | 0.00 | 16518 | 1013 | 1013 | 1.25 | 0.472 |
| GA diffusion, tuned † | 8192 | 8192 | 0.00 | 11999 | 1380 | 1380 | 0.69 | 0.458 |

The budget is B=8192 evaluated graphs; a run also stops after 50 B proposals, a cap checked between rounds. Greedy search is charged every move it scanned. Local computations are fits and instability evaluations. Cyclic children: their share among the children of the completed generations of a genetic algorithm, dropped or, with repair, repaired. Every column is over the runs that finished, [k] their number when it is smaller.
The seconds of the methods that read the effect tests of the dataset (GA diffusion; GA diffusion, repair; GA diffusion, no elitism; GA diffusion, tuned) leave the tests out: they are computed once per dataset before the methods run, 0.021 s on average over 100 datasets.
†: the method reads the effect tests of the dataset (experiment_search.significant_effects), which are computed from its interventional regimes; the criterion of this setting reads regime 0 alone, so the method has information that the criterion does not use and the other methods do not get.

### E3, observational + γ=ln(m)/2, known targets, n=10: diversity of the population after k evaluations, distinct graphs / mean edges in which two members differ

| method | 128 | 256 | 512 | 1024 | 2048 | 4096 | 8192 |
|---|---|---|---|---|---|---|---|
| MH uniform | 4.0 / 33.24 | 4.0 / 32.88 | 4.0 / 30.16 | 4.0 / 25.65 | 4.0 / 22.30 | 3.9 / 19.79 | 4.0 / 18.23 |
| MH locally balanced | 4.0 / 29.19 | 4.0 / 29.19 | 4.0 / 29.19 | 4.0 / 30.78 | 4.0 / 32.40 | 4.0 / 29.15 [99] | 4.0 / 25.92 [99] |
| population MH | 8.0 / 33.45 | 8.0 / 34.23 | 8.0 / 33.86 | 8.0 / 30.96 | 8.0 / 26.43 | 8.0 / 22.70 | 7.8 / 20.45 |
| MH T=0.3 | 4.0 / 32.97 | 4.0 / 32.25 | 4.0 / 29.84 | 4.0 / 25.19 | 4.0 / 21.76 [99] | 4.0 / 22.03 [67] | 4.0 / 24.42 [16] |
| MH T=0.1 | 4.0 / 32.94 | 4.0 / 32.42 | 4.0 / 29.92 | 4.0 / 25.17 | 4.0 / 22.05 [96] | 4.0 / 21.84 [31] | 4.0 / 28.50 [1] |
| GA crossover | 20.0 / 12.71 | 20.0 / 7.26 | 20.0 / 5.97 | 20.0 / 3.65 | 20.0 / 2.67 | 20.0 / 2.79 [93] | 20.0 / 2.82 [32] |
| GA crossover, repair | 20.0 / 23.44 | 20.0 / 14.78 | 20.0 / 7.66 | 20.0 / 5.60 | 20.0 / 3.99 | 20.0 / 4.23 | 20.0 / 4.35 |
| GA diffusion † | 5.0 / 6.32 | 5.0 / 5.14 | 5.0 / 4.59 | 5.0 / 3.39 | 5.0 / 2.88 | 5.0 / 2.37 | 5.0 / 2.45 [97] |
| GA diffusion, repair † | 5.0 / 14.81 | 5.0 / 11.86 | 5.0 / 9.54 | 5.0 / 7.44 | 5.0 / 5.91 | 5.0 / 4.54 | 5.0 / 3.89 |
| greedy, restarts | 1.0 / 0.00 | 1.0 / 0.00 | 1.0 / 0.00 | 1.0 / 0.43 | 1.9 / 21.07 | 3.2 / 23.82 | 5.2 / 24.41 |
| GA crossover, copies kept | 18.7 / 12.26 | 19.1 / 7.03 | 18.7 / 5.65 | 15.9 / 3.15 | 6.8 / 1.55 [16] | — | — |
| GA diffusion, no elitism † | 2.3 / 5.68 | 2.0 / 5.07 | 2.2 / 5.40 | 2.0 / 5.09 | 2.1 / 4.80 | 2.1 / 4.85 | 1.6 / 3.04 |
| GA crossover, tuned | 20.0 / 23.44 | 20.0 / 14.78 | 20.0 / 7.66 | 20.0 / 5.60 | 20.0 / 3.99 | 20.0 / 4.23 | 20.0 / 4.35 |
| GA diffusion, tuned † | 20.0 / 24.12 | 20.0 / 17.98 | 20.0 / 14.37 | 20.0 / 10.15 | 20.0 / 7.43 | 20.0 / 4.76 | 20.0 / 4.26 |

The population is the current state of each chain, the members of population MH and of a genetic algorithm, and the local minima of the climbs of greedy search that finished. A reversed edge counts twice. Read at the end of the round in which the method reached k evaluations, so a population may be that of a few more.
Over the runs that finished and reached k evaluations, [k] their number when it is smaller.
greedy, restarts: no climb finished on 0 of 100 datasets; there its population is the lowest graph it evaluated.
†: the method reads the effect tests of the dataset (experiment_search.significant_effects), which are computed from its interventional regimes; the criterion of this setting reads regime 0 alone, so the method has information that the criterion does not use and the other methods do not get.

### E3, observational + γ=ln(m)/2, known targets, n=10: units of time since the lowest loss in the population last fell / units elapsed, medians

| method (unit) | 128 | 256 | 512 | 1024 | 2048 | 4096 | 8192 |
|---|---|---|---|---|---|---|---|
| MH uniform (steps of each chain) | 2 / 32 | 3 / 80 | 8 / 144 | 26 / 288 | 182 / 640 | 891 / 1584 | 3528 / 4520 |
| MH locally balanced (steps of each chain) | 0 / 1 | 0 / 1 | 0 / 1 | 0 / 3 | 0 / 8 | 1 / 21 [99] | 16 / 57 [99] |
| population MH (steps of the population) | 20 / 160 | 26 / 320 | 42 / 656 | 61 / 1360 | 234 / 2832 | 1515 / 6232 | 9355 / 15704 |
| MH T=0.3 (steps of each chain) | 2 / 32 | 4 / 80 | 8 / 144 | 32 / 304 | 323 / 768 [99] | 3095 / 4592 [67] | 27974 / 30360 [16] |
| MH T=0.1 (steps of each chain) | 2 / 32 | 3 / 80 | 8 / 144 | 24 / 304 | 396 / 800 [96] | 6238 / 6624 [31] | 13184 / 14250 [1] |
| GA crossover (generations) | 1 / 16 | 1 / 29 | 1 / 55 | 4 / 104 | 86 / 230 | 1073 / 1227 [93] | 8466 / 8606 [32] |
| GA crossover, repair (generations) | 1 / 6 | 1 / 13 | 1 / 26 | 1 / 54 | 12 / 114 | 80 / 254 | 476 / 693 |
| GA diffusion † (generations) | 8 / 139 | 18 / 297 | 42 / 566 | 80 / 1026 | 279 / 1926 | 568 / 3664 | 1096 / 6816 [97] |
| GA diffusion, repair † (generations) | 0 / 7 | 1 / 13 | 2 / 26 | 3 / 52 | 10 / 103 | 22 / 206 | 50 / 411 |
| greedy, restarts (climbs) | 0 / 1 | 0 / 1 | 0 / 1 | 0 / 1 | 1 / 2 | 2 / 3 | 5 / 6 |
| GA crossover, copies kept (generations) | 1 / 16 | 1 / 29 | 2 / 55 | 6 / 104 | 57 / 262 [16] | — | — |
| GA diffusion, no elitism † (generations) | 41 / 104 | 101 / 233 | 236 / 492 | 472 / 997 | 982 / 1988 | 1985 / 3997 | 3947 / 8030 |
| GA crossover, tuned (generations) | 1 / 6 | 1 / 13 | 1 / 26 | 1 / 54 | 12 / 114 | 80 / 254 | 476 / 693 |
| GA diffusion, tuned † (generations) | 0 / 2 | 0 / 4 | 0 / 7 | 0 / 14 | 1 / 28 | 4 / 57 | 32 / 120 |

Read at the end of the round in which the method reached k evaluations, so a population may be that of a few more. A loss that ties the lowest one is no improvement. Over the runs that finished and reached k evaluations, [k] their number when it is smaller.
†: the method reads the effect tests of the dataset (experiment_search.significant_effects), which are computed from its interventional regimes; the criterion of this setting reads regime 0 alone, so the method has information that the criterion does not use and the other methods do not get.

### E3 e3p_n10_observational: failures (variant, cause, count)

| variant | cause | count |
|---|---|---|
| none |  | 0 |

### E3 v2 tuning, pooled + γ=ln(m)/2, known targets: hit share / median evaluations up to the first hit, B + 1 without one / mean evaluated graphs

| setting | n=5 | n=8 | n=10 |
|---|---|---|---|
| MH uniform | 1.00 / 121 / 216 | 1.00 / 742.5 / 2270 | 1.00 / 1287.5 / 6026 |
| greedy, restarts | 1.00 / 126.5 / 1024 | 1.00 / 675 / 4096 | 0.97 / 1375.5 / 8192 |
| GA crossover P=20 Q=1 | 0.83 / 311 / 534 | 0.03 / >4096 / 3617 | 0.00 / >8192 / 7056 |
| GA crossover P=20 Q=1, repair | 1.00 / 347.5 / 1024 (chosen) | 0.97 / 1292 / 4096 | 1.00 / 1908.5 / 8192 (chosen) |
| GA crossover P=20 Q=2 | 0.97 / 441.5 / 1017 | 0.50 / 4070 / 4096 | 0.23 / >8192 / 8192 |
| GA crossover P=20 Q=2, repair | 1.00 / 449.5 / 1024 | 1.00 / 2014.5 / 4096 (chosen) | 0.97 / 3105.5 / 8192 |
| GA crossover P=20 Q=4 | 0.27 / >1024 / 1024 | 0.00 / >4096 / 4096 | 0.00 / >8192 / 8192 |
| GA crossover P=20 Q=4, repair | 0.37 / >1024 / 1024 | 0.07 / >4096 / 4096 | 0.00 / >8192 / 8192 |
| GA crossover P=50 Q=1 | 1.00 / 625.5 / 1008 | 0.27 / >4096 / 4096 | 0.00 / >8192 / 8192 |
| GA crossover P=50 Q=1, repair | 1.00 / 648 / 1024 | 0.97 / 2527.5 / 4096 | 0.97 / 3715 / 8192 |
| GA crossover P=50 Q=2 | 0.87 / 749 / 1024 | 0.47 / >4096 / 4096 | 0.03 / >8192 / 8192 |
| GA crossover P=50 Q=2, repair | 0.50 / 995.5 / 1024 | 0.63 / 3611.5 / 4096 | 0.83 / 5899 / 8192 |
| GA crossover P=50 Q=4 | 0.17 / >1024 / 1024 | 0.00 / >4096 / 4096 | 0.00 / >8192 / 8192 |
| GA crossover P=50 Q=4, repair | 0.30 / >1024 / 1024 | 0.00 / >4096 / 4096 | 0.00 / >8192 / 8192 |
| GA crossover P=100 Q=1 | 0.57 / 1007.5 / 1024 | 0.23 / >4096 / 4096 | 0.10 / >8192 / 8192 |
| GA crossover P=100 Q=1, repair | 0.30 / >1024 / 1024 | 0.47 / >4096 / 4096 | 0.83 / 6931 / 8192 |
| GA crossover P=100 Q=2 | 0.37 / >1024 / 1024 | 0.13 / >4096 / 4096 | 0.00 / >8192 / 8192 |
| GA crossover P=100 Q=2, repair | 0.10 / >1024 / 1024 | 0.03 / >4096 / 4096 | 0.27 / >8192 / 8192 |
| GA crossover P=100 Q=4 | 0.10 / >1024 / 1024 | 0.00 / >4096 / 4096 | 0.00 / >8192 / 8192 |
| GA crossover P=100 Q=4, repair | 0.00 / >1024 / 1024 | 0.00 / >4096 / 4096 | 0.00 / >8192 / 8192 |
| GA diffusion K=5 N=20 moves×1 | 1.00 / 146.5 / 645 (chosen) | 0.80 / 2388 / 4096 | 0.73 / 6769 / 8192 |
| GA diffusion K=5 N=20 moves×1, repair | 1.00 / 159.5 / 1024 | 0.97 / 1950 / 4096 | 0.27 / >8192 / 8192 |
| GA diffusion K=5 N=20 moves×0.25 | 1.00 / 159 / 353 | 0.60 / 3232 / 4078 | 0.47 / >8192 / 8192 |
| GA diffusion K=5 N=20 moves×0.25, repair | 1.00 / 146.5 / 982 | 1.00 / 807 / 4096 (chosen) | 1.00 / 1777 / 8192 (chosen) |
| GA diffusion K=5 N=100 moves×1 | 1.00 / 186.5 / 692 | 0.83 / 1844 / 4096 | 0.80 / 6338.5 / 8192 |
| GA diffusion K=5 N=100 moves×1, repair | 1.00 / 307.5 / 1024 | 0.97 / 2710 / 4096 | 0.10 / >8192 / 8192 |
| GA diffusion K=5 N=100 moves×0.25 | 1.00 / 169.5 / 361 | 0.70 / 3199 / 4096 | 0.43 / >8192 / 8192 |
| GA diffusion K=5 N=100 moves×0.25, repair | 1.00 / 196.5 / 998 | 1.00 / 1281 / 4096 | 1.00 / 2695 / 8192 |
| GA diffusion K=20 N=20 moves×1 | 1.00 / 270 / 958 | 0.87 / 2926.5 / 4096 | 0.17 / >8192 / 8192 |
| GA diffusion K=20 N=20 moves×1, repair | 1.00 / 315 / 1024 | 0.37 / >4096 / 4096 | 0.00 / >8192 / 8192 |
| GA diffusion K=20 N=20 moves×0.25 | 1.00 / 256 / 546 | 0.67 / 3592.5 / 4096 | 0.53 / 7956.5 / 8192 |
| GA diffusion K=20 N=20 moves×0.25, repair | 1.00 / 267 / 1024 | 1.00 / 1833.5 / 4096 | 1.00 / 3599.5 / 8192 |
| GA diffusion K=20 N=100 moves×1 | 1.00 / 267.5 / 982 | 0.80 / 2878 / 4096 | 0.13 / >8192 / 8192 |
| GA diffusion K=20 N=100 moves×1, repair | 1.00 / 438.5 / 1024 | 0.23 / >4096 / 4096 | 0.03 / >8192 / 8192 |
| GA diffusion K=20 N=100 moves×0.25 | 0.97 / 242 / 548 | 0.67 / 3661.5 / 4096 | 0.37 / >8192 / 8192 |
| GA diffusion K=20 N=100 moves×0.25, repair | 1.00 / 278 / 1024 | 1.00 / 2235.5 / 4096 | 1.00 / 4147.5 / 8192 |

Budgets: n=5: B=1024, 30 datasets, n=8: B=4096, 30 datasets, n=10: B=8192, 30 datasets.
A tuning dataset without an exact reference is left out for every setting, so that all are judged on the same datasets (the tuning of the price of an edge counts instead a dataset that could not be built as a failed run at every multiplier). Hit share: the tuning datasets with an exact reference on which the setting reached the exact minimum within B, a failed run counted as a miss, [k failed] the failed runs. The tie-breaker is the median over the same datasets of the number of evaluated graphs up to the first that reaches the exact minimum, counted as B + 1 where none did within B, a failed run included. The mean of the evaluated graphs is over the runs that finished, [k] their number when it is smaller.

### E3 e3ptune_n5_known: failures (variant, cause, count)

| variant | cause | count |
|---|---|---|
| none |  | 0 |

### E3 e3ptune_n8_known: failures (variant, cause, count)

| variant | cause | count |
|---|---|---|
| none |  | 0 |

### E3 e3ptune_n10_known: failures (variant, cause, count)

| variant | cause | count |
|---|---|---|
| none |  | 0 |

### E3 v2 tuning, regime + γ=ln(m)/2, hidden targets: hit share / median evaluations up to the first hit, B + 1 without one / mean evaluated graphs

| setting | n=5 | n=8 | n=10 |
|---|---|---|---|
| MH uniform | 1.00 / 132 / 246 | 1.00 / 760 / 2367 | 1.00 / 1490.5 / 7053 |
| greedy, restarts | 0.97 / 128.5 / 1024 | 0.93 / 923 / 4096 | 0.90 / 1738 / 8192 |
| GA crossover P=20 Q=1 | 0.37 / >1024 / 655 | 0.00 / >4096 / 3613 | 0.00 / >8192 / 7090 |
| GA crossover P=20 Q=1, repair | 1.00 / 481 / 1024 (chosen) | 0.90 / 2042.5 / 4096 (chosen) | 0.90 / 2810 / 8192 (chosen) |
| GA crossover P=20 Q=2 | 0.77 / 663 / 1024 | 0.17 / >4096 / 4096 | 0.00 / >8192 / 8192 |
| GA crossover P=20 Q=2, repair | 0.77 / 740 / 1024 | 0.80 / 2644 / 4096 | 0.90 / 3855 / 8192 |
| GA crossover P=20 Q=4 | 0.30 / >1024 / 1024 | 0.00 / >4096 / 4096 | 0.00 / >8192 / 8192 |
| GA crossover P=20 Q=4, repair | 0.37 / >1024 / 1024 | 0.07 / >4096 / 4096 | 0.07 / >8192 / 8192 |
| GA crossover P=50 Q=1 | 0.67 / 870.5 / 1024 | 0.03 / >4096 / 4096 | 0.00 / >8192 / 8192 |
| GA crossover P=50 Q=1, repair | 0.53 / 1017 / 1024 | 0.73 / 3356 / 4096 | 0.80 / 4671 / 8192 |
| GA crossover P=50 Q=2 | 0.37 / >1024 / 1024 | 0.20 / >4096 / 4096 | 0.03 / >8192 / 8192 |
| GA crossover P=50 Q=2, repair | 0.23 / >1024 / 1024 | 0.37 / >4096 / 4096 | 0.70 / 6762 / 8192 |
| GA crossover P=50 Q=4 | 0.07 / >1024 / 1024 | 0.00 / >4096 / 4096 | 0.00 / >8192 / 8192 |
| GA crossover P=50 Q=4, repair | 0.00 / >1024 / 1024 | 0.00 / >4096 / 4096 | 0.00 / >8192 / 8192 |
| GA crossover P=100 Q=1 | 0.30 / >1024 / 1024 | 0.03 / >4096 / 4096 | 0.03 / >8192 / 8192 |
| GA crossover P=100 Q=1, repair | 0.13 / >1024 / 1024 | 0.27 / >4096 / 4096 | 0.53 / 8065 / 8192 |
| GA crossover P=100 Q=2 | 0.07 / >1024 / 1024 | 0.03 / >4096 / 4096 | 0.00 / >8192 / 8192 |
| GA crossover P=100 Q=2, repair | 0.07 / >1024 / 1024 | 0.03 / >4096 / 4096 | 0.17 / >8192 / 8192 |
| GA crossover P=100 Q=4 | 0.00 / >1024 / 1024 | 0.00 / >4096 / 4096 | 0.00 / >8192 / 8192 |
| GA crossover P=100 Q=4, repair | 0.03 / >1024 / 1024 | 0.00 / >4096 / 4096 | 0.00 / >8192 / 8192 |
| GA diffusion K=5 N=20 moves×1 | 1.00 / 233.5 / 768 | 0.60 / 3568 / 4096 | 0.53 / 7940 / 8192 |
| GA diffusion K=5 N=20 moves×1, repair | 1.00 / 196.5 / 1024 | 0.93 / 2323 / 4096 | 0.33 / >8192 / 8192 |
| GA diffusion K=5 N=20 moves×0.25 | 0.93 / 259.5 / 391 | 0.47 / >4096 / 4076 | 0.10 / >8192 / 8192 |
| GA diffusion K=5 N=20 moves×0.25, repair | 1.00 / 172.5 / 984 (chosen) | 0.97 / 1018.5 / 4096 | 0.87 / 1944.5 / 8192 |
| GA diffusion K=5 N=100 moves×1 | 1.00 / 271.5 / 770 | 0.63 / 3432.5 / 4096 | 0.43 / >8192 / 8192 |
| GA diffusion K=5 N=100 moves×1, repair | 1.00 / 379.5 / 1024 | 0.77 / 3038.5 / 4096 | 0.17 / >8192 / 8192 |
| GA diffusion K=5 N=100 moves×0.25 | 1.00 / 302.5 / 430 | 0.47 / >4096 / 4078 | 0.23 / >8192 / 8192 |
| GA diffusion K=5 N=100 moves×0.25, repair | 1.00 / 240 / 998 | 1.00 / 1469 / 4096 (chosen) | 0.87 / 3058 / 8192 |
| GA diffusion K=20 N=20 moves×1 | 1.00 / 444 / 1022 | 0.43 / >4096 / 4096 | 0.17 / >8192 / 8192 |
| GA diffusion K=20 N=20 moves×1, repair | 1.00 / 448 / 1024 | 0.30 / >4096 / 4096 | 0.00 / >8192 / 8192 |
| GA diffusion K=20 N=20 moves×0.25 | 0.90 / 414 / 648 | 0.30 / >4096 / 4096 | 0.20 / >8192 / 8192 |
| GA diffusion K=20 N=20 moves×0.25, repair | 1.00 / 346.5 / 1024 | 1.00 / 2058.5 / 4096 | 0.83 / 4177.5 / 8192 |
| GA diffusion K=20 N=100 moves×1 | 1.00 / 441 / 1024 | 0.37 / >4096 / 4096 | 0.23 / >8192 / 8192 |
| GA diffusion K=20 N=100 moves×1, repair | 0.93 / 584 / 1024 | 0.30 / >4096 / 4096 | 0.00 / >8192 / 8192 |
| GA diffusion K=20 N=100 moves×0.25 | 1.00 / 413.5 / 654 | 0.33 / >4096 / 4096 | 0.23 / >8192 / 8192 |
| GA diffusion K=20 N=100 moves×0.25, repair | 1.00 / 390 / 1024 | 0.93 / 2719 / 4096 | 0.90 / 4888.5 / 8192 (chosen) |

Budgets: n=5: B=1024, 30 datasets, n=8: B=4096, 30 datasets, n=10: B=8192, 30 datasets.
A tuning dataset without an exact reference is left out for every setting, so that all are judged on the same datasets (the tuning of the price of an edge counts instead a dataset that could not be built as a failed run at every multiplier). Hit share: the tuning datasets with an exact reference on which the setting reached the exact minimum within B, a failed run counted as a miss, [k failed] the failed runs. The tie-breaker is the median over the same datasets of the number of evaluated graphs up to the first that reaches the exact minimum, counted as B + 1 where none did within B, a failed run included. The mean of the evaluated graphs is over the runs that finished, [k] their number when it is smaller.

### E3 e3ptune_n5_hidden: failures (variant, cause, count)

| variant | cause | count |
|---|---|---|
| none |  | 0 |

### E3 e3ptune_n8_hidden: failures (variant, cause, count)

| variant | cause | count |
|---|---|---|
| none |  | 0 |

### E3 e3ptune_n10_hidden: failures (variant, cause, count)

| variant | cause | count |
|---|---|---|
| none |  | 0 |

### E3 v2 tuning, pooled + γ=ln(m)/2, 1 random target, known: hit share / median evaluations up to the first hit, B + 1 without one / mean evaluated graphs

| setting | n=5 | n=8 | n=10 |
|---|---|---|---|
| MH uniform | 1.00 / 166.5 / 516 | 0.83 / 1066.5 / 4092 | 0.87 / 2213 / 8192 |
| greedy, restarts | 0.90 / 227.5 / 1024 | 0.27 / >4096 / 4096 | 0.20 / >8192 / 8192 |
| GA crossover P=20 Q=1 | 0.43 / >1024 / 816 | 0.00 / >4096 / 3509 | 0.00 / >8192 / 7082 |
| GA crossover P=20 Q=1, repair | 0.83 / 541 / 1024 (chosen) | 0.57 / 3241.5 / 4096 (chosen) | 0.40 / >8192 / 8192 (chosen) |
| GA crossover P=20 Q=2 | 0.67 / 660.5 / 1024 | 0.10 / >4096 / 4096 | 0.03 / >8192 / 8192 |
| GA crossover P=20 Q=2, repair | 0.70 / 676.5 / 1024 | 0.33 / >4096 / 4096 | 0.30 / >8192 / 8192 |
| GA crossover P=20 Q=4 | 0.27 / >1024 / 1024 | 0.00 / >4096 / 4096 | 0.00 / >8192 / 8192 |
| GA crossover P=20 Q=4, repair | 0.33 / >1024 / 1024 | 0.03 / >4096 / 4096 | 0.03 / >8192 / 8192 |
| GA crossover P=50 Q=1 | 0.70 / 732.5 / 1024 | 0.13 / >4096 / 4096 | 0.00 / >8192 / 8192 |
| GA crossover P=50 Q=1, repair | 0.50 / 1019.5 / 1024 | 0.30 / >4096 / 4096 | 0.27 / >8192 / 8192 |
| GA crossover P=50 Q=2 | 0.53 / 921 / 1024 | 0.10 / >4096 / 4096 | 0.00 / >8192 / 8192 |
| GA crossover P=50 Q=2, repair | 0.47 / >1024 / 1024 | 0.27 / >4096 / 4096 | 0.20 / >8192 / 8192 |
| GA crossover P=50 Q=4 | 0.20 / >1024 / 1024 | 0.00 / >4096 / 4096 | 0.00 / >8192 / 8192 |
| GA crossover P=50 Q=4, repair | 0.20 / >1024 / 1024 | 0.00 / >4096 / 4096 | 0.00 / >8192 / 8192 |
| GA crossover P=100 Q=1 | 0.50 / 1005 / 1024 | 0.07 / >4096 / 4096 | 0.00 / >8192 / 8192 |
| GA crossover P=100 Q=1, repair | 0.37 / >1024 / 1024 | 0.27 / >4096 / 4096 | 0.17 / >8192 / 8192 |
| GA crossover P=100 Q=2 | 0.40 / >1024 / 1024 | 0.03 / >4096 / 4096 | 0.03 / >8192 / 8192 |
| GA crossover P=100 Q=2, repair | 0.20 / >1024 / 1024 | 0.07 / >4096 / 4096 | 0.03 / >8192 / 8192 |
| GA crossover P=100 Q=4 | 0.10 / >1024 / 1024 | 0.00 / >4096 / 4096 | 0.00 / >8192 / 8192 |
| GA crossover P=100 Q=4, repair | 0.17 / >1024 / 1024 | 0.00 / >4096 / 4096 | 0.00 / >8192 / 8192 |
| GA diffusion K=5 N=20 moves×1 | 0.87 / 296 / 913 | 0.07 / >4096 / 4096 | 0.03 / >8192 / 8192 |
| GA diffusion K=5 N=20 moves×1, repair | 0.87 / 266.5 / 1024 | 0.20 / >4096 / 4096 | 0.17 / >8192 / 8192 |
| GA diffusion K=5 N=20 moves×0.25 | 0.77 / 278.5 / 448 | 0.23 / >4096 / 4091 | 0.00 / >8192 / 8192 |
| GA diffusion K=5 N=20 moves×0.25, repair | 0.80 / 156 / 985 | 0.50 / 4092.5 / 4096 | 0.37 / >8192 / 8192 |
| GA diffusion K=5 N=100 moves×1 | 0.83 / 339 / 946 | 0.07 / >4096 / 4096 | 0.03 / >8192 / 8192 |
| GA diffusion K=5 N=100 moves×1, repair | 0.83 / 429.5 / 1024 | 0.37 / >4096 / 4096 | 0.10 / >8192 / 8192 |
| GA diffusion K=5 N=100 moves×0.25 | 0.77 / 251.5 / 441 | 0.27 / >4096 / 4065 | 0.03 / >8192 / 8192 |
| GA diffusion K=5 N=100 moves×0.25, repair | 0.87 / 261 / 998 | 0.47 / >4096 / 4096 | 0.33 / >8192 / 8192 |
| GA diffusion K=20 N=20 moves×1 | 0.97 / 330.5 / 1022 (chosen) | 0.10 / >4096 / 4096 | 0.07 / >8192 / 8192 |
| GA diffusion K=20 N=20 moves×1, repair | 0.80 / 448.5 / 1024 | 0.23 / >4096 / 4096 | 0.00 / >8192 / 8192 |
| GA diffusion K=20 N=20 moves×0.25 | 0.77 / 396 / 706 | 0.23 / >4096 / 4096 | 0.00 / >8192 / 8192 |
| GA diffusion K=20 N=20 moves×0.25, repair | 0.97 / 332.5 / 1024 | 0.67 / 2544 / 4096 (chosen) | 0.53 / 7525 / 8192 (chosen) |
| GA diffusion K=20 N=100 moves×1 | 0.90 / 390.5 / 1022 | 0.17 / >4096 / 4096 | 0.03 / >8192 / 8192 |
| GA diffusion K=20 N=100 moves×1, repair | 0.90 / 554.5 / 1024 | 0.20 / >4096 / 4096 | 0.03 / >8192 / 8192 |
| GA diffusion K=20 N=100 moves×0.25 | 0.77 / 308 / 702 | 0.10 / >4096 / 4096 | 0.03 / >8192 / 8192 |
| GA diffusion K=20 N=100 moves×0.25, repair | 0.97 / 421 / 1024 | 0.57 / 3936 / 4096 | 0.40 / >8192 / 8192 |

Budgets: n=5: B=1024, 30 datasets, n=8: B=4096, 30 datasets, n=10: B=8192, 30 datasets.
A tuning dataset without an exact reference is left out for every setting, so that all are judged on the same datasets (the tuning of the price of an edge counts instead a dataset that could not be built as a failed run at every multiplier). Hit share: the tuning datasets with an exact reference on which the setting reached the exact minimum within B, a failed run counted as a miss, [k failed] the failed runs. The tie-breaker is the median over the same datasets of the number of evaluated graphs up to the first that reaches the exact minimum, counted as B + 1 where none did within B, a failed run included. The mean of the evaluated graphs is over the runs that finished, [k] their number when it is smaller.

### E3 e3ptune_n5_single: failures (variant, cause, count)

| variant | cause | count |
|---|---|---|
| none |  | 0 |

### E3 e3ptune_n8_single: failures (variant, cause, count)

| variant | cause | count |
|---|---|---|
| none |  | 0 |

### E3 e3ptune_n10_single: failures (variant, cause, count)

| variant | cause | count |
|---|---|---|
| none |  | 0 |

### E3 v2 tuning, observational + γ=ln(m)/2, known targets: hit share / median evaluations up to the first hit, B + 1 without one / mean evaluated graphs

| setting | n=5 | n=8 | n=10 |
|---|---|---|---|
| MH uniform | 0.97 / 203.5 / 915 | 0.70 / 1642 / 4096 | 0.63 / 3688.5 / 8192 |
| greedy, restarts | 0.73 / 615 / 1024 | 0.23 / >4096 / 4096 | 0.10 / >8192 / 8192 |
| GA crossover P=20 Q=1 | 0.33 / >1024 / 907 | 0.00 / >4096 / 3532 | 0.00 / >8192 / 7202 |
| GA crossover P=20 Q=1, repair | 0.77 / 479 / 1024 (chosen) | 0.30 / >4096 / 4096 (chosen) | 0.33 / >8192 / 8192 (chosen) |
| GA crossover P=20 Q=2 | 0.63 / 478 / 1024 | 0.00 / >4096 / 4096 | 0.00 / >8192 / 8192 |
| GA crossover P=20 Q=2, repair | 0.70 / 628.5 / 1024 | 0.17 / >4096 / 4096 | 0.30 / >8192 / 8192 |
| GA crossover P=20 Q=4 | 0.40 / >1024 / 1024 | 0.00 / >4096 / 4096 | 0.00 / >8192 / 8192 |
| GA crossover P=20 Q=4, repair | 0.37 / >1024 / 1024 | 0.03 / >4096 / 4096 | 0.00 / >8192 / 8192 |
| GA crossover P=50 Q=1 | 0.63 / 803.5 / 1024 | 0.03 / >4096 / 4096 | 0.00 / >8192 / 8192 |
| GA crossover P=50 Q=1, repair | 0.43 / >1024 / 1024 | 0.20 / >4096 / 4096 | 0.13 / >8192 / 8192 |
| GA crossover P=50 Q=2 | 0.37 / >1024 / 1024 | 0.07 / >4096 / 4096 | 0.00 / >8192 / 8192 |
| GA crossover P=50 Q=2, repair | 0.37 / >1024 / 1024 | 0.13 / >4096 / 4096 | 0.17 / >8192 / 8192 |
| GA crossover P=50 Q=4 | 0.20 / >1024 / 1024 | 0.00 / >4096 / 4096 | 0.00 / >8192 / 8192 |
| GA crossover P=50 Q=4, repair | 0.20 / >1024 / 1024 | 0.00 / >4096 / 4096 | 0.00 / >8192 / 8192 |
| GA crossover P=100 Q=1 | 0.37 / >1024 / 1024 | 0.07 / >4096 / 4096 | 0.00 / >8192 / 8192 |
| GA crossover P=100 Q=1, repair | 0.37 / >1024 / 1024 | 0.23 / >4096 / 4096 | 0.17 / >8192 / 8192 |
| GA crossover P=100 Q=2 | 0.03 / >1024 / 1024 | 0.00 / >4096 / 4096 | 0.00 / >8192 / 8192 |
| GA crossover P=100 Q=2, repair | 0.17 / >1024 / 1024 | 0.03 / >4096 / 4096 | 0.03 / >8192 / 8192 |
| GA crossover P=100 Q=4 | 0.03 / >1024 / 1024 | 0.00 / >4096 / 4096 | 0.00 / >8192 / 8192 |
| GA crossover P=100 Q=4, repair | 0.13 / >1024 / 1024 | 0.00 / >4096 / 4096 | 0.00 / >8192 / 8192 |
| GA diffusion K=5 N=20 moves×1 † | 0.53 / 724 / 975 | 0.03 / >4096 / 4096 | 0.07 / >8192 / 8098 |
| GA diffusion K=5 N=20 moves×1, repair † | 0.67 / 396.5 / 1024 | 0.27 / >4096 / 4096 | 0.07 / >8192 / 8192 |
| GA diffusion K=5 N=20 moves×0.25 † | 0.50 / 749.5 / 424 | 0.17 / >4096 / 4096 | 0.13 / >8192 / 8192 |
| GA diffusion K=5 N=20 moves×0.25, repair † | 0.73 / 353 / 1003 | 0.33 / >4096 / 4096 | 0.33 / >8192 / 8192 |
| GA diffusion K=5 N=100 moves×1 † | 0.60 / 471 / 975 | 0.07 / >4096 / 4096 | 0.07 / >8192 / 8111 |
| GA diffusion K=5 N=100 moves×1, repair † | 0.63 / 648.5 / 1024 | 0.20 / >4096 / 4096 | 0.00 / >8192 / 8192 |
| GA diffusion K=5 N=100 moves×0.25 † | 0.47 / >1024 / 458 | 0.20 / >4096 / 4096 | 0.10 / >8192 / 8192 |
| GA diffusion K=5 N=100 moves×0.25, repair † | 0.67 / 450.5 / 1005 | 0.37 / >4096 / 4096 | 0.30 / >8192 / 8192 |
| GA diffusion K=20 N=20 moves×1 † | 0.77 / 571.5 / 1024 | 0.03 / >4096 / 4096 | 0.03 / >8192 / 8192 |
| GA diffusion K=20 N=20 moves×1, repair † | 0.83 / 450.5 / 1024 | 0.17 / >4096 / 4096 | 0.00 / >8192 / 8192 |
| GA diffusion K=20 N=20 moves×0.25 † | 0.87 / 304.5 / 798 | 0.07 / >4096 / 4096 | 0.03 / >8192 / 8192 |
| GA diffusion K=20 N=20 moves×0.25, repair † | 0.83 / 438.5 / 1024 | 0.53 / 4006 / 4096 | 0.47 / >8192 / 8192 |
| GA diffusion K=20 N=100 moves×1 † | 0.80 / 438 / 1024 | 0.17 / >4096 / 4096 | 0.03 / >8192 / 8192 |
| GA diffusion K=20 N=100 moves×1, repair † | 0.83 / 637.5 / 1024 | 0.17 / >4096 / 4096 | 0.00 / >8192 / 8192 |
| GA diffusion K=20 N=100 moves×0.25 † | 0.70 / 466 / 813 | 0.07 / >4096 / 4096 | 0.10 / >8192 / 8192 |
| GA diffusion K=20 N=100 moves×0.25, repair † | 0.90 / 424.5 / 1024 (chosen) | 0.53 / 3717 / 4096 (chosen) | 0.50 / 7959.5 / 8192 (chosen) |

Budgets: n=5: B=1024, 30 datasets, n=8: B=4096, 30 datasets, n=10: B=8192, 30 datasets.
A tuning dataset without an exact reference is left out for every setting, so that all are judged on the same datasets (the tuning of the price of an edge counts instead a dataset that could not be built as a failed run at every multiplier). Hit share: the tuning datasets with an exact reference on which the setting reached the exact minimum within B, a failed run counted as a miss, [k failed] the failed runs. The tie-breaker is the median over the same datasets of the number of evaluated graphs up to the first that reaches the exact minimum, counted as B + 1 where none did within B, a failed run included. The mean of the evaluated graphs is over the runs that finished, [k] their number when it is smaller.
†: the method reads the effect tests of the dataset (experiment_search.significant_effects), which are computed from its interventional regimes; the criterion of this setting reads regime 0 alone, so the method has information that the criterion does not use and the other methods do not get.

### E3 e3ptune_n5_observational: failures (variant, cause, count)

| variant | cause | count |
|---|---|---|
| none |  | 0 |

### E3 e3ptune_n8_observational: failures (variant, cause, count)

| variant | cause | count |
|---|---|---|
| none |  | 0 |

### E3 e3ptune_n10_observational: failures (variant, cause, count)

| variant | cause | count |
|---|---|---|
| none |  | 0 |
