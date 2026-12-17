### E2, target observational + W λ=1: distance to the exact distribution

| sampler | steps per chain | TV to own target | TV of exact sampling | TV to π over DAGs | DAG share | visited the minimiser | largest edge error vs π | mean edge error vs π | TV between chains | edge gap between chains |
|---|---|---|---|---|---|---|---|---|---|---|
| MH uniform | 500 | 0.313 | 0.048 | 0.313 | 1.000 | 0.975 | 0.202 | 0.066 | 0.534 | 0.592 |
| MH uniform | 2000 | 0.161 | 0.025 | 0.161 | 1.000 | 0.995 | 0.099 | 0.034 | 0.318 | 0.341 |
| MH uniform | 8000 | 0.091 | 0.013 | 0.091 | 1.000 | 0.995 | 0.056 | 0.019 | 0.191 | 0.194 |
| MH lab 3 informed | 500 | 0.390 | 0.048 | 0.390 | 1.000 | 0.965 | 0.274 | 0.088 | 0.661 | 0.787 |
| MH lab 3 informed | 2000 | 0.212 | 0.025 | 0.212 | 1.000 | 0.980 | 0.147 | 0.047 | 0.410 | 0.490 |
| MH lab 3 informed | 8000 | 0.104 | 0.013 | 0.104 | 1.000 | 1.000 | 0.068 | 0.022 | 0.228 | 0.257 |
| population MH | 500 | 0.351 | 0.048 | 0.351 | 1.000 | 0.965 | 0.234 | 0.080 | 0.345 | 0.306 |
| population MH | 2000 | 0.169 | 0.025 | 0.169 | 1.000 | 0.985 | 0.107 | 0.036 | 0.170 | 0.134 |
| population MH | 8000 | 0.090 | 0.013 | 0.090 | 1.000 | 0.995 | 0.055 | 0.019 | 0.092 | 0.062 |
| MH T=0.5 | 500 | 0.410 | 0.016 | 0.436 | 1.000 | 0.910 | 0.317 | 0.102 | 0.574 | 0.718 |
| MH T=0.5 | 2000 | 0.242 | 0.008 | 0.316 | 1.000 | 0.955 | 0.219 | 0.069 | 0.356 | 0.488 |
| MH T=0.5 | 8000 | 0.149 | 0.004 | 0.269 | 1.000 | 0.970 | 0.174 | 0.056 | 0.218 | 0.320 |
| MH all graphs, soft acyclicity | 500 | 0.605 | 0.045 | 0.601 | 0.986 | 0.745 | 0.437 | 0.151 | 0.819 | 0.906 |
| MH all graphs, soft acyclicity | 2000 | 0.427 | 0.024 | 0.419 [199] | 0.969 | 0.930 | 0.301 [199] | 0.103 [199] | 0.659 | 0.772 |
| MH all graphs, soft acyclicity | 8000 | 0.242 | 0.013 | 0.231 [196] | 0.948 | 0.990 | 0.170 [196] | 0.056 [196] | 0.423 | 0.505 |
| MH locally balanced | 500 | 0.214 | 0.048 | 0.214 | 1.000 | 0.990 | 0.168 | 0.050 | 0.392 | 0.473 |
| MH locally balanced | 2000 | 0.142 | 0.025 | 0.142 | 1.000 | 1.000 | 0.117 | 0.034 | 0.281 | 0.365 |
| MH locally balanced | 8000 | 0.104 | 0.013 | 0.104 | 1.000 | 1.000 | 0.090 | 0.026 | 0.216 | 0.291 |

The soft-acyclicity target puts on DAGs a share of its mass of 0.935 on average (smallest 0.000). Its row is compared with π on DAGs alone: the distance to π, the edge errors, the edge frequencies and the rules by frequency (most frequent, median probability, shortlist) read its kept states that are DAGs, renormalised; the rule 'lowest loss' and the estimate by weights read the DAGs it evaluated, and 'visited the minimiser' the DAGs its chains held. 'TV to own target' and the columns between chains read all its kept states, over all directed graphs, and 'DAG share' is the share of DAGs among them. The tempered sampler's own target is π_T. 'TV of exact sampling' is the mean distance of as many independent draws from the own target.
A share of successes counts a failed run as no success, over the datasets that have an exact reference; [k failed] counts such runs. Other cells are over the runs that finished, [k] their number when it is smaller.

### E2, target observational + W λ=1: moves and cost (cumulative)

| sampler | steps per chain | acceptance | crossover acceptance | median graph acyclic | distinct graphs | local fits | instability fits | seconds |
|---|---|---|---|---|---|---|---|---|
| MH uniform | 500 | 0.107 | n/a | 0.990 | 346.7 | 66.1 | 61.1 | 0.096 |
| MH uniform | 2000 | 0.089 | n/a | 1.000 | 516.7 | 70.8 | 65.8 | 0.179 |
| MH uniform | 8000 | 0.084 | n/a | 1.000 | 742.6 | 73.3 | 68.3 | 0.455 |
| MH lab 3 informed | 500 | 0.078 | n/a | 1.000 | 316.9 | 65.7 | 60.7 | 0.096 |
| MH lab 3 informed | 2000 | 0.061 | n/a | 1.000 | 474.9 | 69.9 | 64.9 | 0.179 |
| MH lab 3 informed | 8000 | 0.055 | n/a | 1.000 | 694.9 | 73.1 | 68.1 | 0.458 |
| population MH | 500 | 0.113 | 0.463 | 0.990 | 352.7 | 65.8 | 60.8 | 0.125 |
| population MH | 2000 | 0.091 | 0.547 | 1.000 | 510.4 | 70.4 | 65.4 | 0.289 |
| population MH | 8000 | 0.084 | 0.590 | 1.000 | 727.3 | 73.1 | 68.1 | 0.893 |
| MH T=0.5 | 500 | 0.075 | n/a | 1.000 | 256.8 | 61.2 | 56.2 | 0.084 |
| MH T=0.5 | 2000 | 0.059 | n/a | 1.000 | 286.2 | 62.2 | 57.2 | 0.150 |
| MH T=0.5 | 8000 | 0.053 | n/a | 1.000 | 313.8 | 63.4 | 58.4 | 0.404 |
| MH all graphs, soft acyclicity | 500 | 0.038 | n/a | 0.990 | 613.9 | 68.3 | 63.3 | 0.253 |
| MH all graphs, soft acyclicity | 2000 | 0.025 | n/a | 0.995 [199] | 1131.7 | 72.5 | 67.5 | 0.839 |
| MH all graphs, soft acyclicity | 8000 | 0.022 | n/a | 0.995 [196] | 1789.6 | 74.7 | 69.7 | 3.108 |
| MH locally balanced | 500 | 0.534 | n/a | 1.000 | 1194.2 | 75.7 | 70.7 | 0.092 |
| MH locally balanced | 2000 | 0.525 | n/a | 1.000 | 1565.9 | 77.6 | 72.6 | 0.166 |
| MH locally balanced | 8000 | 0.522 | n/a | 1.000 | 2075.4 | 78.8 | 73.8 | 0.434 |

### E2, target observational + W λ=1: total variation against steps, evaluated graphs and local computations (cumulative)

| sampler | steps per chain | TV to own target | TV of exact sampling | evaluated graphs | local computations | seconds |
|---|---|---|---|---|---|---|
| MH uniform | 500 | 0.313 | 0.048 | 346.7 | 127.2 | 0.096 |
| MH uniform | 2000 | 0.161 | 0.025 | 516.7 | 136.7 | 0.179 |
| MH uniform | 8000 | 0.091 | 0.013 | 742.6 | 141.6 | 0.455 |
| MH lab 3 informed | 500 | 0.390 | 0.048 | 316.9 | 126.4 | 0.096 |
| MH lab 3 informed | 2000 | 0.212 | 0.025 | 474.9 | 134.9 | 0.179 |
| MH lab 3 informed | 8000 | 0.104 | 0.013 | 694.9 | 141.2 | 0.458 |
| population MH | 500 | 0.351 | 0.048 | 352.7 | 126.6 | 0.125 |
| population MH | 2000 | 0.169 | 0.025 | 510.4 | 135.8 | 0.289 |
| population MH | 8000 | 0.090 | 0.013 | 727.3 | 141.2 | 0.893 |
| MH T=0.5 | 500 | 0.410 | 0.016 | 256.8 | 117.4 | 0.084 |
| MH T=0.5 | 2000 | 0.242 | 0.008 | 286.2 | 119.5 | 0.150 |
| MH T=0.5 | 8000 | 0.149 | 0.004 | 313.8 | 121.7 | 0.404 |
| MH all graphs, soft acyclicity | 500 | 0.605 | 0.045 | 613.9 | 131.6 | 0.253 |
| MH all graphs, soft acyclicity | 2000 | 0.427 | 0.024 | 1131.7 | 139.9 | 0.839 |
| MH all graphs, soft acyclicity | 8000 | 0.242 | 0.013 | 1789.6 | 144.5 | 3.108 |
| MH locally balanced | 500 | 0.214 | 0.048 | 1194.2 | 146.5 | 0.092 |
| MH locally balanced | 2000 | 0.142 | 0.025 | 1565.9 | 150.3 | 0.166 |
| MH locally balanced | 8000 | 0.104 | 0.013 | 2075.4 | 152.7 | 0.434 |

Local computations are fits and instability evaluations (DagScorer.computation_count); five nodes have 80 local models, so they level off early.

### E2, target observational + W λ=1: the frequencies of the kept states against the evaluated DAGs weighted by exp(-J) (cumulative)

| sampler | steps per chain | TV to π, frequencies | TV to π, weights = 1 - π(evaluated DAGs) | largest edge error vs π, frequencies | largest edge error vs π, weights | mean edge error vs π, frequencies | mean edge error vs π, weights | distinct graphs evaluated | of them DAGs |
|---|---|---|---|---|---|---|---|---|---|
| MH uniform | 500 | 0.313 | 0.047 | 0.202 | 0.035 | 0.066 | 0.012 | 346.7 | 346.7 |
| MH uniform | 2000 | 0.161 | 0.017 | 0.099 | 0.013 | 0.034 | 0.005 | 516.7 | 516.7 |
| MH uniform | 8000 | 0.091 | 0.010 | 0.056 | 0.008 | 0.019 | 0.003 | 742.6 | 742.6 |
| MH lab 3 informed | 500 | 0.390 | 0.069 | 0.274 | 0.054 | 0.088 | 0.015 | 316.9 | 316.9 |
| MH lab 3 informed | 2000 | 0.212 | 0.031 | 0.147 | 0.023 | 0.047 | 0.008 | 474.9 | 474.9 |
| MH lab 3 informed | 8000 | 0.104 | 0.007 | 0.068 | 0.006 | 0.022 | 0.002 | 694.9 | 694.9 |
| population MH | 500 | 0.351 | 0.044 | 0.234 | 0.033 | 0.080 | 0.011 | 352.7 | 352.7 |
| population MH | 2000 | 0.169 | 0.020 | 0.107 | 0.017 | 0.036 | 0.006 | 510.4 | 510.4 |
| population MH | 8000 | 0.090 | 0.006 | 0.055 | 0.005 | 0.019 | 0.002 | 727.3 | 727.3 |
| MH T=0.5 | 500 | 0.436 | 0.108 | 0.317 | 0.081 | 0.102 | 0.026 | 256.8 | 256.8 |
| MH T=0.5 | 2000 | 0.316 | 0.059 | 0.219 | 0.047 | 0.069 | 0.015 | 286.2 | 286.2 |
| MH T=0.5 | 8000 | 0.269 | 0.045 | 0.174 | 0.034 | 0.056 | 0.012 | 313.8 | 313.8 |
| MH all graphs, soft acyclicity | 500 | 0.601 | 0.307 | 0.437 | 0.243 | 0.151 | 0.066 | 613.9 | 384.9 |
| MH all graphs, soft acyclicity | 2000 | 0.419 [199] | 0.094 | 0.301 [199] | 0.075 | 0.103 [199] | 0.023 | 1131.7 | 682.6 |
| MH all graphs, soft acyclicity | 8000 | 0.231 [196] | 0.027 | 0.170 [196] | 0.022 | 0.056 [196] | 0.007 | 1789.6 | 1040.9 |
| MH locally balanced | 500 | 0.214 | 0.009 | 0.168 | 0.008 | 0.050 | 0.003 | 1194.2 | 1194.2 |
| MH locally balanced | 2000 | 0.142 | 0.003 | 0.117 | 0.003 | 0.034 | 0.001 | 1565.9 | 1565.9 |
| MH locally balanced | 8000 | 0.104 | 0.000 | 0.090 | 0.000 | 0.026 | 0.000 | 2075.4 | 2075.4 |

Weights: π renormalised on the distinct DAGs the sampler evaluated up to the checkpoint, burn-in included; its total variation to π is the mass of π on the DAGs it did not evaluate. Edge error: the largest and the mean absolute difference from the edge probabilities of π over the edges.

### E2, target observational + W λ=1: the chosen graph is an exact minimiser / selects the truth

| sampler | steps per chain | lowest loss | most frequent | median probability | shortlist | the truth is the unique exact minimiser |
|---|---|---|---|---|---|---|
| exact minimiser of J | — | — / 0.840 | — / 0.840 | — / 0.840 | — / 0.840 | 0.840 |
| MH uniform | 500 | 0.975 / 0.835 | 0.695 / 0.630 | 0.540 / 0.525 | 0.960 / 0.820 | — |
| MH uniform | 2000 | 0.995 / 0.840 | 0.880 / 0.810 | 0.660 / 0.645 | 0.975 / 0.845 | — |
| MH uniform | 8000 | 0.995 / 0.840 | 0.940 / 0.845 | 0.685 / 0.670 | 0.990 / 0.845 | — |
| MH lab 3 informed | 500 | 0.965 / 0.820 | 0.540 / 0.520 | 0.415 / 0.400 | 0.920 / 0.800 | — |
| MH lab 3 informed | 2000 | 0.980 / 0.835 | 0.755 / 0.650 | 0.630 / 0.600 | 0.980 / 0.840 | — |
| MH lab 3 informed | 8000 | 1.000 / 0.840 | 0.910 / 0.830 | 0.675 / 0.640 | 0.995 / 0.835 | — |
| population MH | 500 | 0.965 / 0.855 | 0.620 / 0.615 | 0.515 / 0.525 | 0.910 / 0.825 | — |
| population MH | 2000 | 0.985 / 0.840 | 0.865 / 0.805 | 0.640 / 0.615 | 0.970 / 0.845 | — |
| population MH | 8000 | 0.995 / 0.845 | 0.930 / 0.835 | 0.700 / 0.650 | 0.985 / 0.850 | — |
| MH T=0.5 | 500 | 0.910 / 0.810 | 0.655 / 0.645 | 0.520 / 0.520 | 0.870 / 0.770 | — |
| MH T=0.5 | 2000 | 0.955 / 0.845 | 0.845 / 0.780 | 0.645 / 0.635 | 0.950 / 0.840 | — |
| MH T=0.5 | 8000 | 0.970 / 0.845 | 0.875 / 0.800 | 0.710 / 0.695 | 0.955 / 0.840 | — |
| MH all graphs, soft acyclicity | 500 | 0.745 / 0.645 | 0.295 / 0.275 | 0.210 / 0.205 | 0.605 / 0.540 | — |
| MH all graphs, soft acyclicity | 2000 | 0.930 / 0.805 | 0.535 / 0.475 | 0.440 / 0.430 | 0.825 / 0.735 | — |
| MH all graphs, soft acyclicity | 8000 | 0.990 / 0.830 | 0.715 / 0.675 | 0.580 / 0.585 | 0.935 / 0.800 | — |
| MH locally balanced | 500 | 0.995 / 0.835 | 0.775 / 0.680 | 0.535 / 0.520 | 0.990 / 0.840 | — |
| MH locally balanced | 2000 | 1.000 / 0.840 | 0.895 / 0.770 | 0.595 / 0.560 | 0.990 / 0.840 | — |
| MH locally balanced | 8000 | 1.000 / 0.840 | 0.900 / 0.765 | 0.600 / 0.565 | 1.000 / 0.840 | — |

Selecting the truth: the chosen graph is the truth. The rule 'lowest loss' picks among the DAGs the sampler evaluated, and when k of them tie the lowest loss it counts 1/k if the truth is one of them; the first row counts the exact minimiser the same way, 1 / (number of minimisers) when the truth is one of them. The last column is the strict share: the truth is the only minimiser.
A share of successes counts a failed run as no success, over the datasets that have an exact reference; [k failed] counts such runs. Other cells are over the runs that finished, [k] their number when it is smaller.

### E2, target observational + W λ=1: H1, the chosen graph against the exact minimiser on selecting the truth

| sampler | steps per chain | lowest loss | most frequent | median probability | shortlist |
|---|---|---|---|---|---|
| MH uniform | 500 | 1:2 p=1 | 4:46 p=<1e-4 | 4:67 p=<1e-4 | 1:5 p=0.22 |
| MH uniform | 2000 | 0:0 p=1 | 4:10 p=0.18 | 7:46 p=<1e-4 | 2:1 p=1 |
| MH uniform | 8000 | 0:0 p=1 | 4:3 p=1 | 8:42 p=<1e-4 | 1:0 p=1 |
| MH lab 3 informed | 500 | 0:4 p=0.12 | 3:67 p=<1e-4 | 4:92 p=<1e-4 | 1:9 p=0.021 |
| MH lab 3 informed | 2000 | 0:1 p=1 | 2:40 p=<1e-4 | 6:54 p=<1e-4 | 1:1 p=1 |
| MH lab 3 informed | 8000 | 0:0 p=1 | 6:8 p=0.79 | 6:46 p=<1e-4 | 0:1 p=1 |
| population MH | 500 | 4:1 p=0.38 | 9:54 p=<1e-4 | 7:70 p=<1e-4 | 5:8 p=0.58 |
| population MH | 2000 | 1:1 p=1 | 7:14 p=0.19 | 7:52 p=<1e-4 | 3:2 p=1 |
| population MH | 8000 | 1:0 p=1 | 5:6 p=1 | 6:44 p=<1e-4 | 2:0 p=0.5 |
| MH T=0.5 | 500 | 4:10 p=0.18 | 9:48 p=<1e-4 | 8:72 p=<1e-4 | 3:17 p=0.0026 |
| MH T=0.5 | 2000 | 3:2 p=1 | 6:18 p=0.023 | 6:47 p=<1e-4 | 3:3 p=1 |
| MH T=0.5 | 8000 | 2:1 p=1 | 5:13 p=0.096 | 7:36 p=<1e-4 | 2:2 p=1 |
| MH all graphs, soft acyclicity | 500 | 3:42 p=<1e-4 | 1:114 p=<1e-4 | 1:128 p=<1e-4 | 3:63 p=<1e-4 |
| MH all graphs, soft acyclicity | 2000 | 3:10 p=0.092 | 3:76 p=<1e-4 | 4:86 p=<1e-4 | 5:26 p=0.00019 |
| MH all graphs, soft acyclicity | 8000 | 0:2 p=0.5 | 6:39 p=<1e-4 | 8:59 p=<1e-4 | 1:9 p=0.021 |
| MH locally balanced | 500 | 0:1 p=1 | 2:34 p=<1e-4 | 5:69 p=<1e-4 | 1:1 p=1 |
| MH locally balanced | 2000 | 0:0 p=1 | 2:16 p=0.0013 | 5:61 p=<1e-4 | 1:1 p=1 |
| MH locally balanced | 8000 | 0:0 p=1 | 1:16 p=0.00027 | 5:60 p=<1e-4 | 0:0 p=1 |

Both sides count a tie among k graphs as 1/k when the truth is one of them. Where both are 0 or 1 on every dataset: McNemar, a:b = datasets where only the chosen graph is the truth : only the exact minimiser is, on every dataset with an exact target, a failed run a miss. Otherwise the shares are fractional: mean success of the rule vs the exact minimiser and the signed-rank test on the datasets where the run of the sampler finished, [k] their number when it is smaller. A rule without a graph (the soft sampler kept no DAG) is a miss on both tests, as in the table of the rules. p-values are two-sided and not corrected.
Wilcoxon signed-rank: equal pairs are dropped first; p from the exact distribution of the statistic (exact) when no two absolute differences are equal and at most 50 pairs differ, otherwise from its normal approximation with the correction for ties (normal).

### E2, target observational + W λ=1: calibration of edge frequencies against the true edges

| sampler | steps per chain | Brier / expected calibration error |
|---|---|---|
| exact π | — | 0.0419 / 0.0377 |
| MH uniform | 500 | 0.0586 / 0.0478 |
| MH uniform | 2000 | 0.0472 / 0.0435 |
| MH uniform | 8000 | 0.0429 / 0.0413 |
| MH lab 3 informed | 500 | 0.0703 / 0.0372 |
| MH lab 3 informed | 2000 | 0.0505 / 0.0455 |
| MH lab 3 informed | 8000 | 0.0447 / 0.0415 |
| population MH | 500 | 0.0628 / 0.0506 |
| population MH | 2000 | 0.0469 / 0.0419 |
| population MH | 8000 | 0.0434 / 0.0420 |
| MH T=0.5 | 500 | 0.0663 / 0.0409 |
| MH T=0.5 | 2000 | 0.0486 / 0.0400 |
| MH T=0.5 | 8000 | 0.0428 / 0.0350 |
| MH all graphs, soft acyclicity | 500 | 0.1154 / 0.0463 |
| MH all graphs, soft acyclicity | 2000 | 0.0813 / 0.0391 [199] |
| MH all graphs, soft acyclicity | 8000 | 0.0585 / 0.0418 [196] |
| MH locally balanced | 500 | 0.0591 / 0.0368 |
| MH locally balanced | 2000 | 0.0521 / 0.0381 |
| MH locally balanced | 8000 | 0.0483 / 0.0397 |

Pooled over the edges of the datasets where the run finished and kept a DAG, [k] their number when it is smaller.

### E2, target pooled + W λ=1: distance to the exact distribution

| sampler | steps per chain | TV to own target | TV of exact sampling | TV to π over DAGs | DAG share | visited the minimiser | largest edge error vs π | mean edge error vs π | TV between chains | edge gap between chains |
|---|---|---|---|---|---|---|---|---|---|---|
| MH uniform | 500 | 0.071 | 0.011 | 0.071 | 1.000 | 1.000 | 0.047 | 0.009 | 0.126 | 0.156 |
| MH uniform | 2000 | 0.042 | 0.006 | 0.042 | 1.000 | 1.000 | 0.025 | 0.005 | 0.082 | 0.089 |
| MH uniform | 8000 | 0.024 | 0.003 | 0.024 | 1.000 | 1.000 | 0.014 | 0.003 | 0.050 | 0.049 |
| MH lab 3 informed | 500 | 0.097 | 0.011 | 0.097 | 1.000 | 0.995 | 0.071 | 0.017 | 0.168 | 0.218 |
| MH lab 3 informed | 2000 | 0.049 | 0.006 | 0.049 | 1.000 | 0.995 | 0.034 | 0.009 | 0.089 | 0.098 |
| MH lab 3 informed | 8000 | 0.027 | 0.003 | 0.027 | 1.000 | 1.000 | 0.019 | 0.005 | 0.048 | 0.049 |
| population MH | 500 | 0.096 | 0.011 | 0.096 | 1.000 | 0.995 | 0.068 | 0.014 | 0.067 | 0.080 |
| population MH | 2000 | 0.060 | 0.006 | 0.060 | 1.000 | 1.000 | 0.043 | 0.010 | 0.036 | 0.034 |
| population MH | 8000 | 0.031 | 0.003 | 0.031 | 1.000 | 1.000 | 0.022 | 0.005 | 0.019 | 0.013 |
| MH T=0.5 | 500 | 0.045 | 0.001 | 0.097 | 1.000 | 1.000 | 0.059 | 0.012 | 0.069 | 0.116 |
| MH T=0.5 | 2000 | 0.036 | 0.001 | 0.093 | 1.000 | 1.000 | 0.054 | 0.010 | 0.053 | 0.087 |
| MH T=0.5 | 8000 | 0.029 | 0.000 | 0.088 | 1.000 | 1.000 | 0.048 | 0.009 | 0.041 | 0.069 |
| MH all graphs, soft acyclicity | 500 | 0.510 | 0.011 | 0.522 | 0.971 | 0.930 | 0.383 | 0.121 | 0.677 | 0.808 |
| MH all graphs, soft acyclicity | 2000 | 0.141 | 0.006 | 0.157 [198] | 0.954 | 0.985 | 0.125 [198] | 0.034 [198] | 0.227 | 0.305 |
| MH all graphs, soft acyclicity | 8000 | 0.056 | 0.003 | 0.048 [190] | 0.950 | 0.985 | 0.038 [190] | 0.011 [190] | 0.082 | 0.099 |
| MH locally balanced | 500 | 0.483 | 0.011 | 0.483 | 1.000 | 0.870 | 0.445 | 0.139 | 0.684 | 0.854 |
| MH locally balanced | 2000 | 0.477 | 0.006 | 0.477 | 1.000 | 0.875 | 0.440 | 0.135 | 0.673 | 0.847 |
| MH locally balanced | 8000 | 0.473 | 0.003 | 0.473 | 1.000 | 0.875 | 0.436 | 0.133 | 0.664 | 0.841 |

The soft-acyclicity target puts on DAGs a share of its mass of 0.955 on average (smallest 0.000). Its row is compared with π on DAGs alone: the distance to π, the edge errors, the edge frequencies and the rules by frequency (most frequent, median probability, shortlist) read its kept states that are DAGs, renormalised; the rule 'lowest loss' and the estimate by weights read the DAGs it evaluated, and 'visited the minimiser' the DAGs its chains held. 'TV to own target' and the columns between chains read all its kept states, over all directed graphs, and 'DAG share' is the share of DAGs among them. The tempered sampler's own target is π_T. 'TV of exact sampling' is the mean distance of as many independent draws from the own target.
A share of successes counts a failed run as no success, over the datasets that have an exact reference; [k failed] counts such runs. Other cells are over the runs that finished, [k] their number when it is smaller.

### E2, target pooled + W λ=1: moves and cost (cumulative)

| sampler | steps per chain | acceptance | crossover acceptance | median graph acyclic | distinct graphs | local fits | instability fits | seconds |
|---|---|---|---|---|---|---|---|---|
| MH uniform | 500 | 0.031 | n/a | 1.000 | 192.9 | 59.5 | 54.5 | 0.077 |
| MH uniform | 2000 | 0.016 | n/a | 1.000 | 238.5 | 62.6 | 57.6 | 0.147 |
| MH uniform | 8000 | 0.012 | n/a | 1.000 | 287.9 | 64.9 | 59.9 | 0.403 |
| MH lab 3 informed | 500 | 0.034 | n/a | 1.000 | 188.1 | 59.8 | 54.8 | 0.079 |
| MH lab 3 informed | 2000 | 0.019 | n/a | 1.000 | 228.6 | 62.7 | 57.7 | 0.149 |
| MH lab 3 informed | 8000 | 0.014 | n/a | 1.000 | 274.2 | 64.7 | 59.7 | 0.406 |
| population MH | 500 | 0.037 | 0.890 | 1.000 | 206.2 | 58.8 | 53.8 | 0.106 |
| population MH | 2000 | 0.017 | 0.951 | 1.000 | 248.5 | 62.0 | 57.0 | 0.259 |
| population MH | 8000 | 0.012 | 0.975 | 1.000 | 299.2 | 64.5 | 59.5 | 0.850 |
| MH T=0.5 | 500 | 0.022 | n/a | 1.000 | 162.0 | 56.7 | 51.7 | 0.072 |
| MH T=0.5 | 2000 | 0.006 | n/a | 1.000 | 163.9 | 56.9 | 51.9 | 0.135 |
| MH T=0.5 | 8000 | 0.002 | n/a | 1.000 | 167.9 | 57.2 | 52.2 | 0.385 |
| MH all graphs, soft acyclicity | 500 | 0.027 | n/a | 0.995 | 520.8 | 66.5 | 61.5 | 0.247 |
| MH all graphs, soft acyclicity | 2000 | 0.013 | n/a | 1.000 [198] | 682.7 | 69.1 | 64.1 | 0.808 |
| MH all graphs, soft acyclicity | 8000 | 0.008 | n/a | 1.000 [190] | 842.5 | 71.0 | 66.0 | 3.025 |
| MH locally balanced | 500 | 0.085 | n/a | 1.000 | 521.0 | 68.3 | 63.3 | 0.074 |
| MH locally balanced | 2000 | 0.081 | n/a | 1.000 | 640.6 | 69.6 | 64.6 | 0.140 |
| MH locally balanced | 8000 | 0.080 | n/a | 1.000 | 824.3 | 71.3 | 66.3 | 0.395 |

### E2, target pooled + W λ=1: total variation against steps, evaluated graphs and local computations (cumulative)

| sampler | steps per chain | TV to own target | TV of exact sampling | evaluated graphs | local computations | seconds |
|---|---|---|---|---|---|---|
| MH uniform | 500 | 0.071 | 0.011 | 192.9 | 113.9 | 0.077 |
| MH uniform | 2000 | 0.042 | 0.006 | 238.5 | 120.2 | 0.147 |
| MH uniform | 8000 | 0.024 | 0.003 | 287.9 | 124.7 | 0.403 |
| MH lab 3 informed | 500 | 0.097 | 0.011 | 188.1 | 114.6 | 0.079 |
| MH lab 3 informed | 2000 | 0.049 | 0.006 | 228.6 | 120.4 | 0.149 |
| MH lab 3 informed | 8000 | 0.027 | 0.003 | 274.2 | 124.4 | 0.406 |
| population MH | 500 | 0.096 | 0.011 | 206.2 | 112.7 | 0.106 |
| population MH | 2000 | 0.060 | 0.006 | 248.5 | 119.1 | 0.259 |
| population MH | 8000 | 0.031 | 0.003 | 299.2 | 124.1 | 0.850 |
| MH T=0.5 | 500 | 0.045 | 0.001 | 162.0 | 108.5 | 0.072 |
| MH T=0.5 | 2000 | 0.036 | 0.001 | 163.9 | 108.8 | 0.135 |
| MH T=0.5 | 8000 | 0.029 | 0.000 | 167.9 | 109.5 | 0.385 |
| MH all graphs, soft acyclicity | 500 | 0.510 | 0.011 | 520.8 | 128.1 | 0.247 |
| MH all graphs, soft acyclicity | 2000 | 0.141 | 0.006 | 682.7 | 133.2 | 0.808 |
| MH all graphs, soft acyclicity | 8000 | 0.056 | 0.003 | 842.5 | 137.1 | 3.025 |
| MH locally balanced | 500 | 0.483 | 0.011 | 521.0 | 131.5 | 0.074 |
| MH locally balanced | 2000 | 0.477 | 0.006 | 640.6 | 134.2 | 0.140 |
| MH locally balanced | 8000 | 0.473 | 0.003 | 824.3 | 137.7 | 0.395 |

Local computations are fits and instability evaluations (DagScorer.computation_count); five nodes have 80 local models, so they level off early.

### E2, target pooled + W λ=1: the frequencies of the kept states against the evaluated DAGs weighted by exp(-J) (cumulative)

| sampler | steps per chain | TV to π, frequencies | TV to π, weights = 1 - π(evaluated DAGs) | largest edge error vs π, frequencies | largest edge error vs π, weights | mean edge error vs π, frequencies | mean edge error vs π, weights | distinct graphs evaluated | of them DAGs |
|---|---|---|---|---|---|---|---|---|---|
| MH uniform | 500 | 0.071 | 0.000 | 0.047 | 0.000 | 0.009 | 0.000 | 192.9 | 192.9 |
| MH uniform | 2000 | 0.042 | 0.000 | 0.025 | 0.000 | 0.005 | 0.000 | 238.5 | 238.5 |
| MH uniform | 8000 | 0.024 | 0.000 | 0.014 | 0.000 | 0.003 | 0.000 | 287.9 | 287.9 |
| MH lab 3 informed | 500 | 0.097 | 0.005 | 0.071 | 0.005 | 0.017 | 0.001 | 188.1 | 188.1 |
| MH lab 3 informed | 2000 | 0.049 | 0.005 | 0.034 | 0.005 | 0.009 | 0.001 | 228.6 | 228.6 |
| MH lab 3 informed | 8000 | 0.027 | 0.000 | 0.019 | 0.000 | 0.005 | 0.000 | 274.2 | 274.2 |
| population MH | 500 | 0.096 | 0.005 | 0.068 | 0.005 | 0.014 | 0.001 | 206.2 | 206.2 |
| population MH | 2000 | 0.060 | 0.000 | 0.043 | 0.000 | 0.010 | 0.000 | 248.5 | 248.5 |
| population MH | 8000 | 0.031 | 0.000 | 0.022 | 0.000 | 0.005 | 0.000 | 299.2 | 299.2 |
| MH T=0.5 | 500 | 0.097 | 0.001 | 0.059 | 0.001 | 0.012 | 0.000 | 162.0 | 162.0 |
| MH T=0.5 | 2000 | 0.093 | 0.001 | 0.054 | 0.000 | 0.010 | 0.000 | 163.9 | 163.9 |
| MH T=0.5 | 8000 | 0.088 | 0.001 | 0.048 | 0.000 | 0.009 | 0.000 | 167.9 | 167.9 |
| MH all graphs, soft acyclicity | 500 | 0.522 | 0.066 | 0.383 | 0.062 | 0.121 | 0.009 | 520.8 | 322.0 |
| MH all graphs, soft acyclicity | 2000 | 0.157 [198] | 0.015 | 0.125 [198] | 0.015 | 0.034 [198] | 0.002 | 682.7 | 415.0 |
| MH all graphs, soft acyclicity | 8000 | 0.048 [190] | 0.015 | 0.038 [190] | 0.015 | 0.011 [190] | 0.002 | 842.5 | 508.9 |
| MH locally balanced | 500 | 0.483 | 0.077 | 0.445 | 0.073 | 0.139 | 0.010 | 521.0 | 521.0 |
| MH locally balanced | 2000 | 0.477 | 0.068 | 0.440 | 0.062 | 0.135 | 0.009 | 640.6 | 640.6 |
| MH locally balanced | 8000 | 0.473 | 0.068 | 0.436 | 0.062 | 0.133 | 0.009 | 824.3 | 824.3 |

Weights: π renormalised on the distinct DAGs the sampler evaluated up to the checkpoint, burn-in included; its total variation to π is the mass of π on the DAGs it did not evaluate. Edge error: the largest and the mean absolute difference from the edge probabilities of π over the edges.

### E2, target pooled + W λ=1: the chosen graph is an exact minimiser / selects the truth

| sampler | steps per chain | lowest loss | most frequent | median probability | shortlist | the truth is the unique exact minimiser |
|---|---|---|---|---|---|---|
| exact minimiser of J | — | — / 0.990 | — / 0.990 | — / 0.990 | — / 0.990 | 0.990 |
| MH uniform | 500 | 1.000 / 0.990 | 0.975 / 0.975 | 0.975 / 0.975 | 1.000 / 0.990 | — |
| MH uniform | 2000 | 1.000 / 0.990 | 0.990 / 0.980 | 0.990 / 0.980 | 1.000 / 0.990 | — |
| MH uniform | 8000 | 1.000 / 0.990 | 0.995 / 0.985 | 0.995 / 0.985 | 1.000 / 0.990 | — |
| MH lab 3 informed | 500 | 0.995 / 0.985 | 0.980 / 0.970 | 0.965 / 0.955 | 0.995 / 0.985 | — |
| MH lab 3 informed | 2000 | 0.995 / 0.985 | 0.990 / 0.980 | 0.980 / 0.970 | 0.995 / 0.985 | — |
| MH lab 3 informed | 8000 | 1.000 / 0.990 | 0.995 / 0.985 | 0.985 / 0.975 | 1.000 / 0.990 | — |
| population MH | 500 | 0.995 / 0.985 | 0.960 / 0.950 | 0.960 / 0.950 | 0.995 / 0.985 | — |
| population MH | 2000 | 1.000 / 0.990 | 0.980 / 0.970 | 0.980 / 0.970 | 1.000 / 0.990 | — |
| population MH | 8000 | 1.000 / 0.990 | 0.985 / 0.975 | 0.985 / 0.975 | 1.000 / 0.990 | — |
| MH T=0.5 | 500 | 1.000 / 0.990 | 0.975 / 0.965 | 0.960 / 0.950 | 1.000 / 0.990 | — |
| MH T=0.5 | 2000 | 1.000 / 0.990 | 0.985 / 0.975 | 0.965 / 0.955 | 1.000 / 0.990 | — |
| MH T=0.5 | 8000 | 1.000 / 0.990 | 0.980 / 0.970 | 0.975 / 0.965 | 1.000 / 0.990 | — |
| MH all graphs, soft acyclicity | 500 | 0.935 / 0.925 | 0.740 / 0.730 | 0.625 / 0.620 | 0.885 / 0.875 | — |
| MH all graphs, soft acyclicity | 2000 | 0.985 / 0.975 | 0.930 / 0.920 | 0.905 / 0.905 | 0.975 / 0.965 | — |
| MH all graphs, soft acyclicity | 8000 | 0.985 / 0.975 | 0.935 / 0.925 | 0.920 / 0.910 | 0.940 / 0.930 | — |
| MH locally balanced | 500 | 0.925 / 0.915 | 0.655 / 0.645 | 0.440 / 0.435 | 0.870 / 0.860 | — |
| MH locally balanced | 2000 | 0.935 / 0.925 | 0.650 / 0.640 | 0.445 / 0.440 | 0.875 / 0.865 | — |
| MH locally balanced | 8000 | 0.935 / 0.925 | 0.655 / 0.645 | 0.455 / 0.450 | 0.875 / 0.865 | — |

Selecting the truth: the chosen graph is the truth. The rule 'lowest loss' picks among the DAGs the sampler evaluated, and when k of them tie the lowest loss it counts 1/k if the truth is one of them; the first row counts the exact minimiser the same way, 1 / (number of minimisers) when the truth is one of them. The last column is the strict share: the truth is the only minimiser.
A share of successes counts a failed run as no success, over the datasets that have an exact reference; [k failed] counts such runs. Other cells are over the runs that finished, [k] their number when it is smaller.

### E2, target pooled + W λ=1: H1, the chosen graph against the exact minimiser on selecting the truth

| sampler | steps per chain | lowest loss | most frequent | median probability | shortlist |
|---|---|---|---|---|---|
| MH uniform | 500 | 0:0 p=1 | 1:4 p=0.38 | 1:4 p=0.38 | 0:0 p=1 |
| MH uniform | 2000 | 0:0 p=1 | 0:2 p=0.5 | 0:2 p=0.5 | 0:0 p=1 |
| MH uniform | 8000 | 0:0 p=1 | 0:1 p=1 | 0:1 p=1 | 0:0 p=1 |
| MH lab 3 informed | 500 | 0:1 p=1 | 0:4 p=0.12 | 0:7 p=0.016 | 0:1 p=1 |
| MH lab 3 informed | 2000 | 0:1 p=1 | 0:2 p=0.5 | 0:4 p=0.12 | 0:1 p=1 |
| MH lab 3 informed | 8000 | 0:0 p=1 | 0:1 p=1 | 0:3 p=0.25 | 0:0 p=1 |
| population MH | 500 | 0:1 p=1 | 0:8 p=0.0078 | 0:8 p=0.0078 | 0:1 p=1 |
| population MH | 2000 | 0:0 p=1 | 0:4 p=0.12 | 0:4 p=0.12 | 0:0 p=1 |
| population MH | 8000 | 0:0 p=1 | 0:3 p=0.25 | 0:3 p=0.25 | 0:0 p=1 |
| MH T=0.5 | 500 | 0:0 p=1 | 0:5 p=0.062 | 0:8 p=0.0078 | 0:0 p=1 |
| MH T=0.5 | 2000 | 0:0 p=1 | 0:3 p=0.25 | 0:7 p=0.016 | 0:0 p=1 |
| MH T=0.5 | 8000 | 0:0 p=1 | 0:4 p=0.12 | 0:5 p=0.062 | 0:0 p=1 |
| MH all graphs, soft acyclicity | 500 | 0:13 p=0.00024 | 0:52 p=<1e-4 | 0:74 p=<1e-4 | 0:23 p=<1e-4 |
| MH all graphs, soft acyclicity | 2000 | 0:3 p=0.25 | 0:14 p=0.00012 | 1:18 p=<1e-4 | 0:5 p=0.062 |
| MH all graphs, soft acyclicity | 8000 | 0:3 p=0.25 | 0:13 p=0.00024 | 0:16 p=<1e-4 | 0:12 p=0.00049 |
| MH locally balanced | 500 | 0:15 p=<1e-4 | 0:69 p=<1e-4 | 0:111 p=<1e-4 | 0:26 p=<1e-4 |
| MH locally balanced | 2000 | 0:13 p=0.00024 | 0:70 p=<1e-4 | 0:110 p=<1e-4 | 0:25 p=<1e-4 |
| MH locally balanced | 8000 | 0:13 p=0.00024 | 0:69 p=<1e-4 | 0:108 p=<1e-4 | 0:25 p=<1e-4 |

Both sides count a tie among k graphs as 1/k when the truth is one of them. Where both are 0 or 1 on every dataset: McNemar, a:b = datasets where only the chosen graph is the truth : only the exact minimiser is, on every dataset with an exact target, a failed run a miss. Otherwise the shares are fractional: mean success of the rule vs the exact minimiser and the signed-rank test on the datasets where the run of the sampler finished, [k] their number when it is smaller. A rule without a graph (the soft sampler kept no DAG) is a miss on both tests, as in the table of the rules. p-values are two-sided and not corrected.
Wilcoxon signed-rank: equal pairs are dropped first; p from the exact distribution of the statistic (exact) when no two absolute differences are equal and at most 50 pairs differ, otherwise from its normal approximation with the correction for ties (normal).

### E2, target pooled + W λ=1: calibration of edge frequencies against the true edges

| sampler | steps per chain | Brier / expected calibration error |
|---|---|---|
| exact π | — | 0.0004 / 0.0040 |
| MH uniform | 500 | 0.0028 / 0.0070 |
| MH uniform | 2000 | 0.0017 / 0.0056 |
| MH uniform | 8000 | 0.0011 / 0.0051 |
| MH lab 3 informed | 500 | 0.0052 / 0.0125 |
| MH lab 3 informed | 2000 | 0.0031 / 0.0078 |
| MH lab 3 informed | 8000 | 0.0024 / 0.0057 |
| population MH | 500 | 0.0052 / 0.0056 |
| population MH | 2000 | 0.0042 / 0.0053 |
| population MH | 8000 | 0.0023 / 0.0054 |
| MH T=0.5 | 500 | 0.0037 / 0.0040 |
| MH T=0.5 | 2000 | 0.0033 / 0.0027 |
| MH T=0.5 | 8000 | 0.0029 / 0.0025 |
| MH all graphs, soft acyclicity | 500 | 0.0482 / 0.0539 |
| MH all graphs, soft acyclicity | 2000 | 0.0120 / 0.0192 [198] |
| MH all graphs, soft acyclicity | 8000 | 0.0048 / 0.0099 [190] |
| MH locally balanced | 500 | 0.0609 / 0.0501 |
| MH locally balanced | 2000 | 0.0593 / 0.0493 |
| MH locally balanced | 8000 | 0.0582 / 0.0483 |

Pooled over the edges of the datasets where the run finished and kept a DAG, [k] their number when it is smaller.

### Failures (variant, cause, datasets)

| variant | cause | count |
|---|---|---|
| none |  | 0 |

### E2, target pooled + γ=ln(m)/2: distance to the exact distribution

| sampler | steps per chain | TV to own target | TV of exact sampling | TV to π over DAGs | DAG share | visited the minimiser | largest edge error vs π | mean edge error vs π | TV between chains | edge gap between chains |
|---|---|---|---|---|---|---|---|---|---|---|
| MH uniform | 500 | 0.060 | 0.009 | 0.060 | 1.000 | 1.000 | 0.042 | 0.009 | 0.102 | 0.139 |
| MH uniform | 2000 | 0.040 | 0.005 | 0.040 | 1.000 | 1.000 | 0.027 | 0.006 | 0.075 | 0.094 |
| MH uniform | 8000 | 0.024 | 0.002 | 0.024 | 1.000 | 1.000 | 0.016 | 0.004 | 0.047 | 0.053 |
| population MH | 500 | 0.082 | 0.009 | 0.082 | 1.000 | 1.000 | 0.060 | 0.013 | 0.057 | 0.072 |
| population MH | 2000 | 0.054 | 0.005 | 0.054 | 1.000 | 1.000 | 0.040 | 0.010 | 0.030 | 0.031 |
| population MH | 8000 | 0.030 | 0.002 | 0.030 | 1.000 | 1.000 | 0.022 | 0.005 | 0.016 | 0.013 |
| MH T=0.5 | 500 | 0.040 | 0.001 | 0.074 | 1.000 | 1.000 | 0.048 | 0.010 | 0.059 | 0.101 |
| MH T=0.5 | 2000 | 0.033 | 0.000 | 0.071 | 1.000 | 1.000 | 0.044 | 0.009 | 0.048 | 0.083 |
| MH T=0.5 | 8000 | 0.028 | 0.000 | 0.066 | 1.000 | 1.000 | 0.039 | 0.008 | 0.040 | 0.072 |
| MH all graphs, soft acyclicity | 500 | 0.497 | 0.009 | 0.508 | 0.971 | 0.930 | 0.371 | 0.116 | 0.653 | 0.799 |
| MH all graphs, soft acyclicity | 2000 | 0.135 | 0.005 | 0.155 [198] | 0.953 | 0.985 | 0.129 [198] | 0.034 [198] | 0.215 | 0.309 |
| MH all graphs, soft acyclicity | 8000 | 0.058 | 0.002 | 0.048 [190] | 0.949 | 0.985 | 0.040 [190] | 0.012 [190] | 0.079 | 0.103 |
| MH locally balanced | 500 | 0.482 | 0.009 | 0.482 | 1.000 | 0.870 | 0.444 | 0.138 | 0.678 | 0.852 |
| MH locally balanced | 2000 | 0.477 | 0.005 | 0.477 | 1.000 | 0.875 | 0.440 | 0.136 | 0.668 | 0.842 |
| MH locally balanced | 8000 | 0.471 | 0.002 | 0.471 | 1.000 | 0.875 | 0.434 | 0.133 | 0.660 | 0.836 |

The soft-acyclicity target puts on DAGs a share of its mass of 0.955 on average (smallest 0.000). Its row is compared with π on DAGs alone: the distance to π, the edge errors, the edge frequencies and the rules by frequency (most frequent, median probability, shortlist) read its kept states that are DAGs, renormalised; the rule 'lowest loss' and the estimate by weights read the DAGs it evaluated, and 'visited the minimiser' the DAGs its chains held. 'TV to own target' and the columns between chains read all its kept states, over all directed graphs, and 'DAG share' is the share of DAGs among them. The tempered sampler's own target is π_T. 'TV of exact sampling' is the mean distance of as many independent draws from the own target.
A share of successes counts a failed run as no success, over the datasets that have an exact reference; [k failed] counts such runs. Other cells are over the runs that finished, [k] their number when it is smaller.

### E2, target pooled + γ=ln(m)/2: moves and cost (cumulative)

| sampler | steps per chain | acceptance | crossover acceptance | median graph acyclic | distinct graphs | local fits | instability fits | seconds |
|---|---|---|---|---|---|---|---|---|
| MH uniform | 500 | 0.027 | n/a | 1.000 | 183.6 | 58.8 | 0.0 | 0.042 |
| MH uniform | 2000 | 0.012 | n/a | 1.000 | 223.0 | 61.7 | 0.0 | 0.110 |
| MH uniform | 8000 | 0.008 | n/a | 1.000 | 268.5 | 64.2 | 0.0 | 0.368 |
| population MH | 500 | 0.033 | 0.887 | 1.000 | 198.6 | 58.0 | 0.0 | 0.071 |
| population MH | 2000 | 0.013 | 0.946 | 1.000 | 233.5 | 60.8 | 0.0 | 0.224 |
| population MH | 8000 | 0.008 | 0.970 | 1.000 | 280.5 | 63.8 | 0.0 | 0.825 |
| MH T=0.5 | 500 | 0.021 | n/a | 1.000 | 161.6 | 56.7 | 0.0 | 0.040 |
| MH T=0.5 | 2000 | 0.006 | n/a | 1.000 | 162.7 | 56.8 | 0.0 | 0.103 |
| MH T=0.5 | 8000 | 0.002 | n/a | 1.000 | 165.5 | 57.0 | 0.0 | 0.356 |
| MH all graphs, soft acyclicity | 500 | 0.026 | n/a | 1.000 | 503.2 | 66.0 | 0.0 | 0.209 |
| MH all graphs, soft acyclicity | 2000 | 0.010 | n/a | 1.000 [198] | 640.4 | 68.3 | 0.0 | 0.774 |
| MH all graphs, soft acyclicity | 8000 | 0.006 | n/a | 1.000 [190] | 779.0 | 70.4 | 0.0 | 3.012 |
| MH locally balanced | 500 | 0.058 | n/a | 1.000 | 484.9 | 67.8 | 0.0 | 0.032 |
| MH locally balanced | 2000 | 0.054 | n/a | 1.000 | 577.8 | 68.9 | 0.0 | 0.098 |
| MH locally balanced | 8000 | 0.052 | n/a | 1.000 | 732.8 | 70.4 | 0.0 | 0.354 |

### E2, target pooled + γ=ln(m)/2: total variation against steps, evaluated graphs and local computations (cumulative)

| sampler | steps per chain | TV to own target | TV of exact sampling | evaluated graphs | local computations | seconds |
|---|---|---|---|---|---|---|
| MH uniform | 500 | 0.060 | 0.009 | 183.6 | 58.8 | 0.042 |
| MH uniform | 2000 | 0.040 | 0.005 | 223.0 | 61.7 | 0.110 |
| MH uniform | 8000 | 0.024 | 0.002 | 268.5 | 64.2 | 0.368 |
| population MH | 500 | 0.082 | 0.009 | 198.6 | 58.0 | 0.071 |
| population MH | 2000 | 0.054 | 0.005 | 233.5 | 60.8 | 0.224 |
| population MH | 8000 | 0.030 | 0.002 | 280.5 | 63.8 | 0.825 |
| MH T=0.5 | 500 | 0.040 | 0.001 | 161.6 | 56.7 | 0.040 |
| MH T=0.5 | 2000 | 0.033 | 0.000 | 162.7 | 56.8 | 0.103 |
| MH T=0.5 | 8000 | 0.028 | 0.000 | 165.5 | 57.0 | 0.356 |
| MH all graphs, soft acyclicity | 500 | 0.497 | 0.009 | 503.2 | 66.0 | 0.209 |
| MH all graphs, soft acyclicity | 2000 | 0.135 | 0.005 | 640.4 | 68.3 | 0.774 |
| MH all graphs, soft acyclicity | 8000 | 0.058 | 0.002 | 779.0 | 70.4 | 3.012 |
| MH locally balanced | 500 | 0.482 | 0.009 | 484.9 | 67.8 | 0.032 |
| MH locally balanced | 2000 | 0.477 | 0.005 | 577.8 | 68.9 | 0.098 |
| MH locally balanced | 8000 | 0.471 | 0.002 | 732.8 | 70.4 | 0.354 |

Local computations are fits and instability evaluations (DagScorer.computation_count); five nodes have 80 local models, so they level off early.

### E2, target pooled + γ=ln(m)/2: the frequencies of the kept states against the evaluated DAGs weighted by exp(-J) (cumulative)

| sampler | steps per chain | TV to π, frequencies | TV to π, weights = 1 - π(evaluated DAGs) | largest edge error vs π, frequencies | largest edge error vs π, weights | mean edge error vs π, frequencies | mean edge error vs π, weights | distinct graphs evaluated | of them DAGs |
|---|---|---|---|---|---|---|---|---|---|
| MH uniform | 500 | 0.060 | 0.000 | 0.042 | 0.000 | 0.009 | 0.000 | 183.6 | 183.6 |
| MH uniform | 2000 | 0.040 | 0.000 | 0.027 | 0.000 | 0.006 | 0.000 | 223.0 | 223.0 |
| MH uniform | 8000 | 0.024 | 0.000 | 0.016 | 0.000 | 0.004 | 0.000 | 268.5 | 268.5 |
| population MH | 500 | 0.082 | 0.000 | 0.060 | 0.000 | 0.013 | 0.000 | 198.6 | 198.6 |
| population MH | 2000 | 0.054 | 0.000 | 0.040 | 0.000 | 0.010 | 0.000 | 233.5 | 233.5 |
| population MH | 8000 | 0.030 | 0.000 | 0.022 | 0.000 | 0.005 | 0.000 | 280.5 | 280.5 |
| MH T=0.5 | 500 | 0.074 | 0.001 | 0.048 | 0.000 | 0.010 | 0.000 | 161.6 | 161.6 |
| MH T=0.5 | 2000 | 0.071 | 0.000 | 0.044 | 0.000 | 0.009 | 0.000 | 162.7 | 162.7 |
| MH T=0.5 | 8000 | 0.066 | 0.000 | 0.039 | 0.000 | 0.008 | 0.000 | 165.5 | 165.5 |
| MH all graphs, soft acyclicity | 500 | 0.508 | 0.065 | 0.371 | 0.064 | 0.116 | 0.009 | 503.2 | 312.0 |
| MH all graphs, soft acyclicity | 2000 | 0.155 [198] | 0.015 | 0.129 [198] | 0.015 | 0.034 [198] | 0.002 | 640.4 | 390.0 |
| MH all graphs, soft acyclicity | 8000 | 0.048 [190] | 0.015 | 0.040 [190] | 0.015 | 0.012 [190] | 0.002 | 779.0 | 473.4 |
| MH locally balanced | 500 | 0.482 | 0.076 | 0.444 | 0.072 | 0.138 | 0.010 | 484.9 | 484.9 |
| MH locally balanced | 2000 | 0.477 | 0.067 | 0.440 | 0.061 | 0.136 | 0.009 | 577.8 | 577.8 |
| MH locally balanced | 8000 | 0.471 | 0.067 | 0.434 | 0.061 | 0.133 | 0.009 | 732.8 | 732.8 |

Weights: π renormalised on the distinct DAGs the sampler evaluated up to the checkpoint, burn-in included; its total variation to π is the mass of π on the DAGs it did not evaluate. Edge error: the largest and the mean absolute difference from the edge probabilities of π over the edges.

### E2, target pooled + γ=ln(m)/2: the chosen graph is an exact minimiser / selects the truth

| sampler | steps per chain | lowest loss | most frequent | median probability | shortlist | the truth is the unique exact minimiser |
|---|---|---|---|---|---|---|
| exact minimiser of J | — | — / 0.995 | — / 0.995 | — / 0.995 | — / 0.995 | 0.995 |
| MH uniform | 500 | 1.000 / 0.995 | 0.990 / 0.985 | 0.980 / 0.975 | 1.000 / 0.995 | — |
| MH uniform | 2000 | 1.000 / 0.995 | 0.990 / 0.985 | 0.990 / 0.985 | 1.000 / 0.995 | — |
| MH uniform | 8000 | 1.000 / 0.995 | 0.990 / 0.985 | 0.990 / 0.985 | 1.000 / 0.995 | — |
| population MH | 500 | 1.000 / 0.995 | 0.980 / 0.975 | 0.960 / 0.955 | 1.000 / 0.995 | — |
| population MH | 2000 | 1.000 / 0.995 | 0.990 / 0.985 | 0.975 / 0.970 | 1.000 / 0.995 | — |
| population MH | 8000 | 1.000 / 0.995 | 1.000 / 0.995 | 0.990 / 0.985 | 1.000 / 0.995 | — |
| MH T=0.5 | 500 | 1.000 / 0.995 | 0.980 / 0.975 | 0.970 / 0.965 | 1.000 / 0.995 | — |
| MH T=0.5 | 2000 | 1.000 / 0.995 | 0.980 / 0.975 | 0.970 / 0.965 | 1.000 / 0.995 | — |
| MH T=0.5 | 8000 | 1.000 / 0.995 | 0.980 / 0.975 | 0.975 / 0.970 | 1.000 / 0.995 | — |
| MH all graphs, soft acyclicity | 500 | 0.935 / 0.930 | 0.735 / 0.730 | 0.660 / 0.655 | 0.895 / 0.890 | — |
| MH all graphs, soft acyclicity | 2000 | 0.985 / 0.980 | 0.925 / 0.920 | 0.910 / 0.905 | 0.970 / 0.965 | — |
| MH all graphs, soft acyclicity | 8000 | 0.985 / 0.980 | 0.930 / 0.925 | 0.920 / 0.915 | 0.940 / 0.935 | — |
| MH locally balanced | 500 | 0.925 / 0.920 | 0.655 / 0.650 | 0.445 / 0.440 | 0.870 / 0.865 | — |
| MH locally balanced | 2000 | 0.935 / 0.930 | 0.650 / 0.645 | 0.440 / 0.435 | 0.875 / 0.870 | — |
| MH locally balanced | 8000 | 0.935 / 0.930 | 0.655 / 0.650 | 0.455 / 0.450 | 0.875 / 0.870 | — |

Selecting the truth: the chosen graph is the truth. The rule 'lowest loss' picks among the DAGs the sampler evaluated, and when k of them tie the lowest loss it counts 1/k if the truth is one of them; the first row counts the exact minimiser the same way, 1 / (number of minimisers) when the truth is one of them. The last column is the strict share: the truth is the only minimiser.
A share of successes counts a failed run as no success, over the datasets that have an exact reference; [k failed] counts such runs. Other cells are over the runs that finished, [k] their number when it is smaller.

### E2, target pooled + γ=ln(m)/2: H1, the chosen graph against the exact minimiser on selecting the truth

| sampler | steps per chain | lowest loss | most frequent | median probability | shortlist |
|---|---|---|---|---|---|
| MH uniform | 500 | 0:0 p=1 | 0:2 p=0.5 | 0:4 p=0.12 | 0:0 p=1 |
| MH uniform | 2000 | 0:0 p=1 | 0:2 p=0.5 | 0:2 p=0.5 | 0:0 p=1 |
| MH uniform | 8000 | 0:0 p=1 | 0:2 p=0.5 | 0:2 p=0.5 | 0:0 p=1 |
| population MH | 500 | 0:0 p=1 | 0:4 p=0.12 | 0:8 p=0.0078 | 0:0 p=1 |
| population MH | 2000 | 0:0 p=1 | 0:2 p=0.5 | 0:5 p=0.062 | 0:0 p=1 |
| population MH | 8000 | 0:0 p=1 | 0:0 p=1 | 0:2 p=0.5 | 0:0 p=1 |
| MH T=0.5 | 500 | 0:0 p=1 | 0:4 p=0.12 | 0:6 p=0.031 | 0:0 p=1 |
| MH T=0.5 | 2000 | 0:0 p=1 | 0:4 p=0.12 | 0:6 p=0.031 | 0:0 p=1 |
| MH T=0.5 | 8000 | 0:0 p=1 | 0:4 p=0.12 | 0:5 p=0.062 | 0:0 p=1 |
| MH all graphs, soft acyclicity | 500 | 0:13 p=0.00024 | 0:53 p=<1e-4 | 0:68 p=<1e-4 | 0:21 p=<1e-4 |
| MH all graphs, soft acyclicity | 2000 | 0:3 p=0.25 | 0:15 p=<1e-4 | 0:18 p=<1e-4 | 0:6 p=0.031 |
| MH all graphs, soft acyclicity | 8000 | 0:3 p=0.25 | 0:14 p=0.00012 | 0:16 p=<1e-4 | 0:12 p=0.00049 |
| MH locally balanced | 500 | 0:15 p=<1e-4 | 0:69 p=<1e-4 | 0:111 p=<1e-4 | 0:26 p=<1e-4 |
| MH locally balanced | 2000 | 0:13 p=0.00024 | 0:70 p=<1e-4 | 0:112 p=<1e-4 | 0:25 p=<1e-4 |
| MH locally balanced | 8000 | 0:13 p=0.00024 | 0:69 p=<1e-4 | 0:109 p=<1e-4 | 0:25 p=<1e-4 |

Both sides count a tie among k graphs as 1/k when the truth is one of them. Where both are 0 or 1 on every dataset: McNemar, a:b = datasets where only the chosen graph is the truth : only the exact minimiser is, on every dataset with an exact target, a failed run a miss. Otherwise the shares are fractional: mean success of the rule vs the exact minimiser and the signed-rank test on the datasets where the run of the sampler finished, [k] their number when it is smaller. A rule without a graph (the soft sampler kept no DAG) is a miss on both tests, as in the table of the rules. p-values are two-sided and not corrected.
Wilcoxon signed-rank: equal pairs are dropped first; p from the exact distribution of the statistic (exact) when no two absolute differences are equal and at most 50 pairs differ, otherwise from its normal approximation with the correction for ties (normal).

### E2, target pooled + γ=ln(m)/2: calibration of edge frequencies against the true edges

| sampler | steps per chain | Brier / expected calibration error |
|---|---|---|
| exact π | — | 0.0002 / 0.0024 |
| MH uniform | 500 | 0.0026 / 0.0054 |
| MH uniform | 2000 | 0.0018 / 0.0049 |
| MH uniform | 8000 | 0.0011 / 0.0044 |
| population MH | 500 | 0.0042 / 0.0072 |
| population MH | 2000 | 0.0032 / 0.0061 |
| population MH | 8000 | 0.0016 / 0.0056 |
| MH T=0.5 | 500 | 0.0034 / 0.0041 |
| MH T=0.5 | 2000 | 0.0031 / 0.0032 |
| MH T=0.5 | 8000 | 0.0028 / 0.0025 |
| MH all graphs, soft acyclicity | 500 | 0.0464 / 0.0488 |
| MH all graphs, soft acyclicity | 2000 | 0.0125 / 0.0170 [198] |
| MH all graphs, soft acyclicity | 8000 | 0.0054 / 0.0072 [190] |
| MH locally balanced | 500 | 0.0608 / 0.0510 |
| MH locally balanced | 2000 | 0.0596 / 0.0496 |
| MH locally balanced | 8000 | 0.0584 / 0.0477 |

Pooled over the edges of the datasets where the run finished and kept a DAG, [k] their number when it is smaller.

### Failures (variant, cause, datasets)

| variant | cause | count |
|---|---|---|
| none |  | 0 |

### E2, target regime + γ=ln(m)/2 (noise, hidden targets): distance to the exact distribution

| sampler | steps per chain | TV to own target | TV of exact sampling | TV to π over DAGs | DAG share | visited the minimiser | largest edge error vs π | mean edge error vs π | TV between chains | edge gap between chains |
|---|---|---|---|---|---|---|---|---|---|---|
| MH uniform | 500 | 0.100 | 0.009 | 0.100 | 1.000 | 0.995 | 0.079 | 0.022 | 0.153 | 0.208 |
| MH uniform | 2000 | 0.067 | 0.004 | 0.067 | 1.000 | 0.995 | 0.052 | 0.015 | 0.106 | 0.135 |
| MH uniform | 8000 | 0.043 | 0.002 | 0.043 | 1.000 | 1.000 | 0.035 | 0.009 | 0.073 | 0.092 |
| population MH | 500 | 0.095 | 0.009 | 0.095 | 1.000 | 0.995 | 0.075 | 0.018 | 0.058 | 0.072 |
| population MH | 2000 | 0.061 | 0.004 | 0.061 | 1.000 | 1.000 | 0.047 | 0.012 | 0.028 | 0.030 |
| population MH | 8000 | 0.040 | 0.002 | 0.040 | 1.000 | 1.000 | 0.032 | 0.008 | 0.016 | 0.013 |
| MH T=0.5 | 500 | 0.078 | 0.001 | 0.108 | 1.000 | 0.995 | 0.083 | 0.023 | 0.114 | 0.177 |
| MH T=0.5 | 2000 | 0.064 | 0.000 | 0.098 | 1.000 | 0.995 | 0.074 | 0.020 | 0.093 | 0.146 |
| MH T=0.5 | 8000 | 0.058 | 0.000 | 0.093 | 1.000 | 0.995 | 0.068 | 0.018 | 0.083 | 0.131 |
| MH all graphs, soft acyclicity | 500 | 0.536 | 0.008 | 0.543 [198] | 0.899 | 0.865 | 0.432 [198] | 0.134 [198] | 0.672 | 0.795 |
| MH all graphs, soft acyclicity | 2000 | 0.220 | 0.004 | 0.174 [187] | 0.879 | 0.955 | 0.147 [187] | 0.042 [187] | 0.302 | 0.418 |
| MH all graphs, soft acyclicity | 8000 | 0.143 | 0.002 | 0.065 [182] | 0.873 | 0.965 | 0.057 [182] | 0.018 [182] | 0.181 | 0.246 |
| MH locally balanced | 500 | 0.418 | 0.009 | 0.418 | 1.000 | 0.905 | 0.389 | 0.116 | 0.592 | 0.773 |
| MH locally balanced | 2000 | 0.391 | 0.004 | 0.391 | 1.000 | 0.915 | 0.365 | 0.108 | 0.553 | 0.718 |
| MH locally balanced | 8000 | 0.366 | 0.002 | 0.366 | 1.000 | 0.925 | 0.341 | 0.101 | 0.519 | 0.684 |

The soft-acyclicity target puts on DAGs a share of its mass of 0.840 on average (smallest 0.000). Its row is compared with π on DAGs alone: the distance to π, the edge errors, the edge frequencies and the rules by frequency (most frequent, median probability, shortlist) read its kept states that are DAGs, renormalised; the rule 'lowest loss' and the estimate by weights read the DAGs it evaluated, and 'visited the minimiser' the DAGs its chains held. 'TV to own target' and the columns between chains read all its kept states, over all directed graphs, and 'DAG share' is the share of DAGs among them. The tempered sampler's own target is π_T. 'TV of exact sampling' is the mean distance of as many independent draws from the own target.
A share of successes counts a failed run as no success, over the datasets that have an exact reference; [k failed] counts such runs. Other cells are over the runs that finished, [k] their number when it is smaller.

### E2, target regime + γ=ln(m)/2 (noise, hidden targets): moves and cost (cumulative)

| sampler | steps per chain | acceptance | crossover acceptance | median graph acyclic | distinct graphs | local fits | instability fits | seconds |
|---|---|---|---|---|---|---|---|---|
| MH uniform | 500 | 0.027 | n/a | 1.000 | 185.8 | 59.0 | 0.0 | 0.060 |
| MH uniform | 2000 | 0.012 | n/a | 1.000 | 225.5 | 61.9 | 0.0 | 0.129 |
| MH uniform | 8000 | 0.008 | n/a | 1.000 | 273.1 | 64.7 | 0.0 | 0.391 |
| population MH | 500 | 0.034 | 0.874 | 1.000 | 200.5 | 58.5 | 0.0 | 0.090 |
| population MH | 2000 | 0.013 | 0.942 | 1.000 | 232.3 | 61.0 | 0.0 | 0.243 |
| population MH | 8000 | 0.008 | 0.966 | 1.000 | 279.5 | 64.0 | 0.0 | 0.844 |
| MH T=0.5 | 500 | 0.021 | n/a | 1.000 | 163.7 | 57.0 | 0.0 | 0.058 |
| MH T=0.5 | 2000 | 0.006 | n/a | 1.000 | 165.3 | 57.1 | 0.0 | 0.122 |
| MH T=0.5 | 8000 | 0.002 | n/a | 1.000 | 168.3 | 57.3 | 0.0 | 0.376 |
| MH all graphs, soft acyclicity | 500 | 0.025 | n/a | 0.995 [198] | 507.8 | 66.0 | 0.0 | 0.232 |
| MH all graphs, soft acyclicity | 2000 | 0.010 | n/a | 1.000 [187] | 659.9 | 68.3 | 0.0 | 0.802 |
| MH all graphs, soft acyclicity | 8000 | 0.006 | n/a | 1.000 [182] | 805.5 | 70.5 | 0.0 | 3.058 |
| MH locally balanced | 500 | 0.067 | n/a | 1.000 | 519.8 | 69.2 | 0.0 | 0.054 |
| MH locally balanced | 2000 | 0.062 | n/a | 1.000 | 605.0 | 70.2 | 0.0 | 0.120 |
| MH locally balanced | 8000 | 0.062 | n/a | 0.995 | 738.5 | 71.6 | 0.0 | 0.378 |

### E2, target regime + γ=ln(m)/2 (noise, hidden targets): total variation against steps, evaluated graphs and local computations (cumulative)

| sampler | steps per chain | TV to own target | TV of exact sampling | evaluated graphs | local computations | seconds |
|---|---|---|---|---|---|---|
| MH uniform | 500 | 0.100 | 0.009 | 185.8 | 59.0 | 0.060 |
| MH uniform | 2000 | 0.067 | 0.004 | 225.5 | 61.9 | 0.129 |
| MH uniform | 8000 | 0.043 | 0.002 | 273.1 | 64.7 | 0.391 |
| population MH | 500 | 0.095 | 0.009 | 200.5 | 58.5 | 0.090 |
| population MH | 2000 | 0.061 | 0.004 | 232.3 | 61.0 | 0.243 |
| population MH | 8000 | 0.040 | 0.002 | 279.5 | 64.0 | 0.844 |
| MH T=0.5 | 500 | 0.078 | 0.001 | 163.7 | 57.0 | 0.058 |
| MH T=0.5 | 2000 | 0.064 | 0.000 | 165.3 | 57.1 | 0.122 |
| MH T=0.5 | 8000 | 0.058 | 0.000 | 168.3 | 57.3 | 0.376 |
| MH all graphs, soft acyclicity | 500 | 0.536 | 0.008 | 507.8 | 66.0 | 0.232 |
| MH all graphs, soft acyclicity | 2000 | 0.220 | 0.004 | 659.9 | 68.3 | 0.802 |
| MH all graphs, soft acyclicity | 8000 | 0.143 | 0.002 | 805.5 | 70.5 | 3.058 |
| MH locally balanced | 500 | 0.418 | 0.009 | 519.8 | 69.2 | 0.054 |
| MH locally balanced | 2000 | 0.391 | 0.004 | 605.0 | 70.2 | 0.120 |
| MH locally balanced | 8000 | 0.366 | 0.002 | 738.5 | 71.6 | 0.378 |

Local computations are fits and instability evaluations (DagScorer.computation_count); five nodes have 80 local models, so they level off early.

### E2, target regime + γ=ln(m)/2 (noise, hidden targets): the frequencies of the kept states against the evaluated DAGs weighted by exp(-J) (cumulative)

| sampler | steps per chain | TV to π, frequencies | TV to π, weights = 1 - π(evaluated DAGs) | largest edge error vs π, frequencies | largest edge error vs π, weights | mean edge error vs π, frequencies | mean edge error vs π, weights | distinct graphs evaluated | of them DAGs |
|---|---|---|---|---|---|---|---|---|---|
| MH uniform | 500 | 0.100 | 0.006 | 0.079 | 0.006 | 0.022 | 0.001 | 185.8 | 185.8 |
| MH uniform | 2000 | 0.067 | 0.005 | 0.052 | 0.005 | 0.015 | 0.001 | 225.5 | 225.5 |
| MH uniform | 8000 | 0.043 | 0.000 | 0.035 | 0.000 | 0.009 | 0.000 | 273.1 | 273.1 |
| population MH | 500 | 0.095 | 0.005 | 0.075 | 0.005 | 0.018 | 0.001 | 200.5 | 200.5 |
| population MH | 2000 | 0.061 | 0.000 | 0.047 | 0.000 | 0.012 | 0.000 | 232.3 | 232.3 |
| population MH | 8000 | 0.040 | 0.000 | 0.032 | 0.000 | 0.008 | 0.000 | 279.5 | 279.5 |
| MH T=0.5 | 500 | 0.108 | 0.005 | 0.083 | 0.005 | 0.023 | 0.002 | 163.7 | 163.7 |
| MH T=0.5 | 2000 | 0.098 | 0.005 | 0.074 | 0.005 | 0.020 | 0.001 | 165.3 | 165.3 |
| MH T=0.5 | 8000 | 0.093 | 0.005 | 0.068 | 0.005 | 0.018 | 0.001 | 168.3 | 168.3 |
| MH all graphs, soft acyclicity | 500 | 0.543 [198] | 0.131 | 0.432 [198] | 0.130 | 0.134 [198] | 0.020 | 507.8 | 304.2 |
| MH all graphs, soft acyclicity | 2000 | 0.174 [187] | 0.040 | 0.147 [187] | 0.036 | 0.042 [187] | 0.006 | 659.9 | 385.7 |
| MH all graphs, soft acyclicity | 8000 | 0.065 [182] | 0.030 | 0.057 [182] | 0.026 | 0.018 [182] | 0.004 | 805.5 | 467.1 |
| MH locally balanced | 500 | 0.418 | 0.066 | 0.389 | 0.063 | 0.116 | 0.007 | 519.8 | 519.8 |
| MH locally balanced | 2000 | 0.391 | 0.056 | 0.365 | 0.051 | 0.108 | 0.005 | 605.0 | 605.0 |
| MH locally balanced | 8000 | 0.366 | 0.045 | 0.341 | 0.038 | 0.101 | 0.003 | 738.5 | 738.5 |

Weights: π renormalised on the distinct DAGs the sampler evaluated up to the checkpoint, burn-in included; its total variation to π is the mass of π on the DAGs it did not evaluate. Edge error: the largest and the mean absolute difference from the edge probabilities of π over the edges.

### E2, target regime + γ=ln(m)/2 (noise, hidden targets): the chosen graph is an exact minimiser / selects the truth

| sampler | steps per chain | lowest loss | most frequent | median probability | shortlist | the truth is the unique exact minimiser |
|---|---|---|---|---|---|---|
| exact minimiser of J | — | — / 0.995 | — / 0.995 | — / 0.995 | — / 0.995 | 0.995 |
| MH uniform | 500 | 0.995 / 0.990 | 0.960 / 0.955 | 0.935 / 0.930 | 0.985 / 0.980 | — |
| MH uniform | 2000 | 0.995 / 0.990 | 0.965 / 0.960 | 0.955 / 0.950 | 0.995 / 0.990 | — |
| MH uniform | 8000 | 1.000 / 0.995 | 0.975 / 0.970 | 0.970 / 0.965 | 1.000 / 0.995 | — |
| population MH | 500 | 0.995 / 0.990 | 0.955 / 0.950 | 0.935 / 0.930 | 0.995 / 0.990 | — |
| population MH | 2000 | 1.000 / 0.995 | 0.970 / 0.965 | 0.960 / 0.955 | 1.000 / 0.995 | — |
| population MH | 8000 | 1.000 / 0.995 | 0.980 / 0.975 | 0.970 / 0.965 | 1.000 / 0.995 | — |
| MH T=0.5 | 500 | 0.995 / 0.990 | 0.945 / 0.940 | 0.915 / 0.910 | 0.990 / 0.985 | — |
| MH T=0.5 | 2000 | 0.995 / 0.990 | 0.950 / 0.945 | 0.930 / 0.925 | 0.995 / 0.990 | — |
| MH T=0.5 | 8000 | 0.995 / 0.990 | 0.960 / 0.955 | 0.950 / 0.945 | 0.995 / 0.990 | — |
| MH all graphs, soft acyclicity | 500 | 0.870 / 0.865 | 0.635 / 0.630 | 0.550 / 0.550 | 0.820 / 0.815 | — |
| MH all graphs, soft acyclicity | 2000 | 0.960 / 0.955 | 0.865 / 0.860 | 0.845 / 0.840 | 0.915 / 0.910 | — |
| MH all graphs, soft acyclicity | 8000 | 0.970 / 0.965 | 0.870 / 0.865 | 0.855 / 0.850 | 0.905 / 0.900 | — |
| MH locally balanced | 500 | 0.935 / 0.930 | 0.705 / 0.700 | 0.530 / 0.535 | 0.905 / 0.900 | — |
| MH locally balanced | 2000 | 0.945 / 0.940 | 0.725 / 0.720 | 0.535 / 0.535 | 0.915 / 0.910 | — |
| MH locally balanced | 8000 | 0.955 / 0.950 | 0.745 / 0.740 | 0.575 / 0.580 | 0.920 / 0.915 | — |

Selecting the truth: the chosen graph is the truth. The rule 'lowest loss' picks among the DAGs the sampler evaluated, and when k of them tie the lowest loss it counts 1/k if the truth is one of them; the first row counts the exact minimiser the same way, 1 / (number of minimisers) when the truth is one of them. The last column is the strict share: the truth is the only minimiser.
A share of successes counts a failed run as no success, over the datasets that have an exact reference; [k failed] counts such runs. Other cells are over the runs that finished, [k] their number when it is smaller.

### E2, target regime + γ=ln(m)/2 (noise, hidden targets): H1, the chosen graph against the exact minimiser on selecting the truth

| sampler | steps per chain | lowest loss | most frequent | median probability | shortlist |
|---|---|---|---|---|---|
| MH uniform | 500 | 0:1 p=1 | 0:8 p=0.0078 | 0:13 p=0.00024 | 0:3 p=0.25 |
| MH uniform | 2000 | 0:1 p=1 | 0:7 p=0.016 | 0:9 p=0.0039 | 0:1 p=1 |
| MH uniform | 8000 | 0:0 p=1 | 0:5 p=0.062 | 0:6 p=0.031 | 0:0 p=1 |
| population MH | 500 | 0:1 p=1 | 0:9 p=0.0039 | 0:13 p=0.00024 | 0:1 p=1 |
| population MH | 2000 | 0:0 p=1 | 0:6 p=0.031 | 0:8 p=0.0078 | 0:0 p=1 |
| population MH | 8000 | 0:0 p=1 | 0:4 p=0.12 | 0:6 p=0.031 | 0:0 p=1 |
| MH T=0.5 | 500 | 0:1 p=1 | 0:11 p=0.00098 | 0:17 p=<1e-4 | 0:2 p=0.5 |
| MH T=0.5 | 2000 | 0:1 p=1 | 0:10 p=0.002 | 0:14 p=0.00012 | 0:1 p=1 |
| MH T=0.5 | 8000 | 0:1 p=1 | 0:8 p=0.0078 | 0:10 p=0.002 | 0:1 p=1 |
| MH all graphs, soft acyclicity | 500 | 0:26 p=<1e-4 | 0:73 p=<1e-4 | 0:89 p=<1e-4 | 0:36 p=<1e-4 |
| MH all graphs, soft acyclicity | 2000 | 0:8 p=0.0078 | 0:27 p=<1e-4 | 0:31 p=<1e-4 | 0:17 p=<1e-4 |
| MH all graphs, soft acyclicity | 8000 | 0:6 p=0.031 | 0:26 p=<1e-4 | 0:29 p=<1e-4 | 0:19 p=<1e-4 |
| MH locally balanced | 500 | 0:13 p=0.00024 | 0:59 p=<1e-4 | 1:93 p=<1e-4 | 0:19 p=<1e-4 |
| MH locally balanced | 2000 | 0:11 p=0.00098 | 0:55 p=<1e-4 | 0:92 p=<1e-4 | 0:17 p=<1e-4 |
| MH locally balanced | 8000 | 0:9 p=0.0039 | 0:51 p=<1e-4 | 1:84 p=<1e-4 | 0:16 p=<1e-4 |

Both sides count a tie among k graphs as 1/k when the truth is one of them. Where both are 0 or 1 on every dataset: McNemar, a:b = datasets where only the chosen graph is the truth : only the exact minimiser is, on every dataset with an exact target, a failed run a miss. Otherwise the shares are fractional: mean success of the rule vs the exact minimiser and the signed-rank test on the datasets where the run of the sampler finished, [k] their number when it is smaller. A rule without a graph (the soft sampler kept no DAG) is a miss on both tests, as in the table of the rules. p-values are two-sided and not corrected.
Wilcoxon signed-rank: equal pairs are dropped first; p from the exact distribution of the statistic (exact) when no two absolute differences are equal and at most 50 pairs differ, otherwise from its normal approximation with the correction for ties (normal).

### E2, target regime + γ=ln(m)/2 (noise, hidden targets): calibration of edge frequencies against the true edges

| sampler | steps per chain | Brier / expected calibration error |
|---|---|---|
| exact π | — | 0.0002 / 0.0024 |
| MH uniform | 500 | 0.0087 / 0.0101 |
| MH uniform | 2000 | 0.0056 / 0.0066 |
| MH uniform | 8000 | 0.0032 / 0.0075 |
| population MH | 500 | 0.0072 / 0.0052 |
| population MH | 2000 | 0.0047 / 0.0045 |
| population MH | 8000 | 0.0035 / 0.0050 |
| MH T=0.5 | 500 | 0.0087 / 0.0076 |
| MH T=0.5 | 2000 | 0.0075 / 0.0067 |
| MH T=0.5 | 8000 | 0.0067 / 0.0065 |
| MH all graphs, soft acyclicity | 500 | 0.0646 / 0.0394 [198] |
| MH all graphs, soft acyclicity | 2000 | 0.0162 / 0.0179 [187] |
| MH all graphs, soft acyclicity | 8000 | 0.0087 / 0.0064 [182] |
| MH locally balanced | 500 | 0.0512 / 0.0464 |
| MH locally balanced | 2000 | 0.0475 / 0.0416 |
| MH locally balanced | 8000 | 0.0435 / 0.0402 |

Pooled over the edges of the datasets where the run finished and kept a DAG, [k] their number when it is smaller.

### Failures (variant, cause, datasets)

| variant | cause | count |
|---|---|---|
| none |  | 0 |
