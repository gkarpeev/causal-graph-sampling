### Settings: published default and the setting tuned on the tuning datasets (share of exact recovery / Hamming distance between the answer and the true DAG, mean)

| tuning part | method, view | default | default on tuning data | tuned | tuned on tuning data | datasets |
|---|---|---|---|---|---|---|
| baselines_tune_n5 | PC, regime 0 | α=0.05 | 0.033 / 2.27 | α=0.05 | 0.033 / 2.27 | 30 |
| baselines_tune_n5 | PC, all rows | α=0.05 | 0.033 / 2.50 | α=0.01 | 0.033 / 2.43 | 30 |
| baselines_tune_n5 | GES, regime 0 | BIC | 0.033 / 2.13 | BIC | 0.033 / 2.13 | 30 |
| baselines_tune_n5 | GES, all rows | BIC | 0.033 / 2.30 | 4×BIC | 0.033 / 2.23 | 30 |
| baselines_tune_n5 | NOTEARS, regime 0 | λ1=0.1, w=0.3 | 0.067 / 3.10 | λ1=0.01, w=0.3 | 0.100 / 3.03 | 30 |
| baselines_tune_n5 | NOTEARS, all rows | λ1=0.1, w=0.3 | 0.200 / 2.27 | λ1=0.3, w=0.1 | 0.233 / 1.93 | 30 |
| baselines_tune_n5 | GIES, known targets | BIC | 0.800 / 0.27 | 2×BIC | 0.933 / 0.13 | 30 |
| baselines_tune_n5 | IGSP, known targets | α=1/n, α_inv=0.05 | 0.633 / 0.67 | α=0.001, α_inv=0.05 | 0.700 / 0.47 | 30 |
| baselines_tune_n5 | UT-IGSP, regimes, targets withheld | α=1/n, α_inv=0.05 | 0.700 / 0.63 | α=0.001, α_inv=0.05 | 0.733 / 0.53 | 30 |
| baselines_tune_n5 | GnIES, regimes, targets withheld | BIC | 0.833 / 0.27 | BIC | 0.833 / 0.27 | 30 |
| baselines_tune_n8 | PC, regime 0 | α=0.05 | 0.000 / 9.50 | α=0.1 | 0.000 / 9.23 | 30 |
| baselines_tune_n8 | PC, all rows | α=0.05 | 0.033 / 6.77 | α=0.05 | 0.033 / 6.77 | 30 |
| baselines_tune_n8 | GES, regime 0 | BIC | 0.000 / 8.43 | 2×BIC | 0.000 / 8.33 | 30 |
| baselines_tune_n8 | GES, all rows | BIC | 0.000 / 5.67 | BIC | 0.000 / 5.67 | 30 |
| baselines_tune_n8 | NOTEARS, regime 0 | λ1=0.1, w=0.3 | 0.000 / 10.47 | λ1=0.3, w=0.1, cycles cut | 0.000 / 9.63 | 30 |
| baselines_tune_n8 | NOTEARS, all rows | λ1=0.1, w=0.3 | 0.000 / 9.60 | λ1=0.3, w=0.1, cycles cut | 0.000 / 8.63 | 30 |
| baselines_tune_n8 | GIES, known targets | BIC | 0.733 / 0.70 | 2×BIC | 0.767 / 0.77 | 30 |
| baselines_tune_n8 | IGSP, known targets | α=1/n, α_inv=0.05 | 0.133 / 4.33 | α=1/n, α_inv=0.05 | 0.133 / 4.33 | 30 |
| baselines_tune_n8 | UT-IGSP, regimes, targets withheld | α=1/n, α_inv=0.05 | 0.067 / 4.90 | α=1/n, α_inv=0.01 | 0.100 / 4.77 | 30 |
| baselines_tune_n8 | GnIES, regimes, targets withheld | BIC | 0.500 / 1.13 | BIC | 0.500 / 1.13 | 30 |
| baselines_tune_n10 | PC, regime 0 | α=0.05 | 0.000 / 10.77 | α=0.1 | 0.000 / 10.53 | 30 |
| baselines_tune_n10 | PC, all rows | α=0.05 | 0.000 / 9.67 | α=0.2 | 0.000 / 9.30 | 30 |
| baselines_tune_n10 | GES, regime 0 | BIC | 0.000 / 10.73 | 4×BIC | 0.000 / 10.07 | 30 |
| baselines_tune_n10 | GES, all rows | BIC | 0.000 / 8.00 | BIC | 0.000 / 8.00 | 30 |
| baselines_tune_n10 | NOTEARS, regime 0 | λ1=0.1, w=0.3 | 0.000 / 15.17 [2 failed] | λ1=0.3, w=0.1, cycles cut | 0.000 / 12.73 | 30 |
| baselines_tune_n10 | NOTEARS, all rows | λ1=0.1, w=0.3 | 0.000 / 12.83 [1 failed] | λ1=0.3, w=0.1, cycles cut | 0.000 / 11.30 | 30 |
| baselines_tune_n10 | GIES, known targets | BIC | 0.667 / 1.50 | 2×BIC | 0.800 / 1.07 | 30 |
| baselines_tune_n10 | IGSP, known targets | α=1/n, α_inv=0.05 | 0.067 / 7.53 | α=0.01, α_inv=0.05 | 0.133 / 5.97 | 30 |
| baselines_tune_n10 | UT-IGSP, regimes, targets withheld | α=1/n, α_inv=0.05 | 0.100 / 7.73 | α=0.001, α_inv=0.05 | 0.100 / 6.60 | 30 |
| baselines_tune_n10 | GnIES, regimes, targets withheld | BIC | 0.333 / 1.63 | BIC | 0.333 / 1.63 | 30 |

Tuning maximises the share of exact recovery, the measure of table (a), then minimises the mean distance between the answer and the true DAG, then keeps the default (baselines.best_setting, the rule of the price of an edge of the paper's criteria too); a failure counts as a miss at the largest distance n(n-1)/2, [k failed] their number. A setting under which the method failed on every tuning dataset is never chosen: it has no result to be chosen on.
Tuning datasets: seed 20261230, shared with no evaluated dataset.

### Fixed settings of every method

| method | settings |
|---|---|
| PC | causal-learn pc: Fisher z, stable skeleton, uc_rule=0, uc_priority=2 (existing colliders kept), then Meek's rules |
| GES | ges.fit: forward, backward and turning phases once; Gaussian BIC GaussObsL0Pen, λ = penalty · ln(n)/2 |
| NOTEARS | notears_linear: loss l2, max_iter=100, h_tol=1e-8, rho_max=1e16; edges with \|w\| below the threshold dropped; a cycle left is a failure, unless 'cycles cut': then the weakest edges are dropped until the graph is acyclic |
| GIES | gies.fit: phases repeated until no change; GaussIntL0Pen with each regime centred, λ = penalty · ln(N)/2, N all rows |
| IGSP | igsp: depth 4, 5 runs, initial order from the thresholded partial correlations; partial-correlation tests on regime 0 and Gaussian invariance tests of each regime against regime 0; the experiments with one target set pooled into one regime first, since the package keeps one experiment per target set |
| UT-IGSP | unknown_target_igsp: as IGSP, use_lowest=True, tup_score=True; targets estimated per regime |
| GnIES | gnies.fit: approach=greedy (targets added, then removed), I0 = {}, center=True (only noise variances change), ges_iterate=True, ges_phases forward, backward, turning; λ = penalty · ln(N)/2; never given the targets |
| GnIES, all variables declared intervened | gnies.fit as GnIES, with known_targets = every variable: the greedy search over the targets has nothing to add or remove, so the modified GES runs for I = every variable alone; never tuned, BIC and 2×BIC |

### baselines_e1: (a) the answer is the true DAG (share of datasets)

| method | base | rows 100/33 | rows 1000/333 | 2 random targets | 1 random target | α=0.5 | α=2 | do | noise, hidden targets | do, hidden targets |
|---|---|---|---|---|---|---|---|---|---|---|
| PC, regime 0, α=0.05 (default = tuned) | 0.105 | 0.080 | 0.120 | 0.105 | 0.105 | 0.105 | 0.105 | 0.105 | 0.105 | 0.105 |
| PC, all rows, α=0.05 (default) | 0.115 | 0.105 | 0.125 | 0.105 | 0.105 | 0.125 | 0.110 | 0.120 | 0.115 | 0.120 |
| PC, all rows, α=0.01 (tuned) | 0.125 | 0.110 | 0.145 | 0.110 | 0.100 | 0.115 | 0.125 | 0.125 | 0.125 | 0.125 |
| GES, regime 0, BIC (default = tuned) | 0.120 | 0.100 | 0.150 | 0.120 | 0.120 | 0.120 | 0.120 | 0.120 | 0.120 | 0.120 |
| GES, all rows, BIC (default) | 0.145 | 0.140 | 0.165 | 0.140 | 0.130 | 0.150 | 0.125 | 0.125 | 0.145 | 0.125 |
| GES, all rows, 4×BIC (tuned) | 0.150 | 0.115 | 0.160 | 0.130 | 0.125 | 0.155 | 0.140 | 0.135 | 0.150 | 0.135 |
| NOTEARS, regime 0, λ1=0.1, w=0.3 (default) | 0.050 | 0.070 | 0.035 | 0.050 | 0.050 | 0.050 | 0.050 | 0.050 | 0.050 | 0.050 |
| NOTEARS, regime 0, λ1=0.01, w=0.3 (tuned) | 0.075 | 0.060 | 0.090 | 0.075 | 0.075 | 0.075 | 0.075 | 0.075 | 0.075 | 0.075 |
| NOTEARS, all rows, λ1=0.1, w=0.3 (default) | 0.130 | 0.145 | 0.180 | 0.105 | 0.110 | 0.090 | 0.300 | 0.090 | 0.130 | 0.090 |
| NOTEARS, all rows, λ1=0.3, w=0.1 (tuned) | 0.215 | 0.190 | 0.280 | 0.180 | 0.135 | 0.170 | 0.390 | 0.195 | 0.215 | 0.195 |
| GIES, known targets, BIC (default) | 0.900 | 0.765 | 0.955 | 0.425 | 0.280 | 0.760 | 0.895 | 0.900 | — | — |
| GIES, known targets, 2×BIC (tuned) | 0.975 | 0.910 | 0.990 | 0.445 | 0.295 | 0.815 | 0.995 | 0.975 | — | — |
| IGSP, known targets, α=1/n, α_inv=0.05 (default) | 0.630 | 0.390 | 0.805 | 0.380 | 0.250 | 0.410 | 0.770 | 0.415 | — | — |
| IGSP, known targets, α=0.001, α_inv=0.05 (tuned) | 0.590 | 0.320 | 0.810 | 0.355 | 0.230 | 0.375 | 0.730 | 0.365 | — | — |
| UT-IGSP, regimes, targets withheld, α=1/n, α_inv=0.05 (default) | 0.690 | 0.355 | 0.870 | 0.340 | 0.250 | 0.310 | 0.770 | 0.420 | 0.690 | 0.420 |
| UT-IGSP, regimes, targets withheld, α=0.001, α_inv=0.05 (tuned) | 0.630 | 0.285 | 0.880 | 0.320 | 0.220 | 0.260 | 0.725 | 0.365 | 0.630 | 0.365 |
| GnIES, regimes, targets withheld, BIC (default = tuned) | 0.815 | 0.485 | 0.945 | 0.430 | 0.270 | 0.275 | 0.885 | 0.250 | 0.815 | 0.250 |
| GnIES, all variables declared intervened, regimes, targets withheld, BIC (default) | 0.860 | 0.710 | 0.940 | 0.485 | 0.300 | 0.605 | 0.885 | 0.230 | 0.860 | 0.230 |
| GnIES, all variables declared intervened, regimes, targets withheld, 2×BIC (declared in advance) | 0.945 | 0.795 | 0.970 | 0.530 | 0.355 | 0.675 | 0.975 | 0.245 | 0.945 | 0.245 |
| E4 pooled ×2 (declared in advance), exact minimum: the truth is its only minimiser | 0.995 | 0.960 | 1.000 | 0.490 | 0.315 | 0.910 | 0.995 | 0.995 | 0.160 | 0.160 |
| E4 pooled ×1 (the plain BIC price, the default of the established methods), exact minimum: the truth is its only minimiser | 0.910 | 0.800 | 0.960 | 0.445 | 0.295 | 0.825 | 0.900 | 0.910 | 0.145 | 0.140 |
| E4 pooled ×c* (c* = 2 with known targets, 2 with hidden targets, chosen on e4tune_n5, the datasets on which the established methods were tuned), exact minimum: the truth is its only minimiser | 0.995 | 0.960 | 1.000 | 0.490 | 0.315 | 0.910 | 0.995 | 0.995 | 0.160 | 0.160 |
| E4 regime ×2 (declared in advance), exact minimum: the truth is its only minimiser | 0.995 | 0.910 | 1.000 | 0.715 | 0.530 | 0.770 | 1.000 | 0.990 | 0.995 | 0.415 |
| E4 regime ×1 (the plain BIC price, the default of the established methods), exact minimum: the truth is its only minimiser | 0.910 | 0.810 | 0.965 | 0.640 | 0.470 | 0.700 | 0.905 | 0.905 | 0.910 | 0.390 |
| E4 regime ×c* (c* = 2 with known targets, 2 with hidden targets, chosen on e4tune_n5, the datasets on which the established methods were tuned), exact minimum: the truth is its only minimiser | 0.995 | 0.910 | 1.000 | 0.715 | 0.530 | 0.770 | 1.000 | 0.990 | 0.995 | 0.415 |
| E1 observational: the truth is the unique minimiser | 0.135 | 0.120 | 0.155 | 0.135 | 0.135 | 0.135 | 0.135 | 0.135 | 0.135 | 0.135 |
| E1 observational + W λ=1: the truth is the unique minimiser | 0.840 | 0.635 | 0.950 | 0.610 | 0.535 | 0.610 | 0.895 | 0.895 | 0.840 | 0.485 |
| E1 pooled + W λ=1: the truth is the unique minimiser | 0.990 | 0.935 | 0.995 | 0.660 | 0.530 | 0.905 | 0.995 | 0.980 | 0.880 | 0.495 |

'—': the method does not take this design (the targets are hidden).
The answer of a method is the class it stands for under its own notion of equivalence and its own targets, given or estimated (a DAG of IGSP or UT-IGSP stands for its class); NOTEARS, which has no notion of equivalence, answers its DAG. The answer counts only when it has no undirected edge and equals the truth.
A share of successes counts a failure or timeout as no success, [k failed] their number. Other cells are means over the runs that finished, [k] their number when it is smaller.
E4: the part e4_n5 of experiment 4 on the same datasets, paired by the design of the condition, the index and the digest; c* by the rule that tunes the established methods, on e4tune_n5.
E1: the part e1 of experiment 1 on the same datasets. Its criteria with the stability term W are shown beside the declared ones and enter no paired test.

### baselines_e1: (a) structural Hamming distance between the answer and the true DAG, mean

| method | base | rows 100/33 | rows 1000/333 | 2 random targets | 1 random target | α=0.5 | α=2 | do | noise, hidden targets | do, hidden targets |
|---|---|---|---|---|---|---|---|---|---|---|
| PC, regime 0, α=0.05 (default = tuned) | 2.56 | 2.81 | 2.40 | 2.56 | 2.56 | 2.56 | 2.56 | 2.56 | 2.56 | 2.56 |
| PC, all rows, α=0.05 (default) | 2.40 | 2.60 | 2.23 | 2.49 | 2.48 | 2.39 | 2.48 | 2.39 | 2.40 | 2.39 |
| PC, all rows, α=0.01 (tuned) | 2.37 | 2.62 | 2.17 | 2.50 | 2.56 | 2.40 | 2.40 | 2.38 | 2.37 | 2.38 |
| GES, regime 0, BIC (default = tuned) | 2.52 | 2.71 | 2.25 | 2.52 | 2.52 | 2.52 | 2.52 | 2.52 | 2.52 | 2.52 |
| GES, all rows, BIC (default) | 2.28 | 2.42 | 2.13 | 2.38 | 2.38 | 2.24 | 2.37 | 2.40 | 2.28 | 2.40 |
| GES, all rows, 4×BIC (tuned) | 2.32 | 2.58 | 2.22 | 2.42 | 2.52 | 2.29 | 2.40 | 2.38 | 2.32 | 2.38 |
| NOTEARS, regime 0, λ1=0.1, w=0.3 (default) | 2.94 | 2.85 | 2.98 | 2.94 | 2.94 | 2.94 | 2.94 | 2.94 | 2.94 | 2.94 |
| NOTEARS, regime 0, λ1=0.01, w=0.3 (tuned) | 3.09 | 3.21 | 3.10 | 3.09 | 3.09 | 3.09 | 3.09 | 3.09 | 3.09 | 3.09 |
| NOTEARS, all rows, λ1=0.1, w=0.3 (default) | 2.33 | 2.31 | 2.25 | 2.54 | 2.69 | 2.69 | 1.43 | 2.31 | 2.33 | 2.31 |
| NOTEARS, all rows, λ1=0.3, w=0.1 (tuned) | 1.68 | 2.00 | 1.64 | 2.10 | 2.33 | 2.13 | 1.08 | 1.93 | 1.68 | 1.93 |
| GIES, known targets, BIC (default) | 0.14 | 0.38 | 0.06 | 0.99 | 1.53 | 0.48 | 0.10 | 0.12 | — | — |
| GIES, known targets, 2×BIC (tuned) | 0.06 | 0.20 | 0.02 | 1.00 | 1.54 | 0.42 | 0.01 | 0.04 | — | — |
| IGSP, known targets, α=1/n, α_inv=0.05 (default) | 0.71 | 1.26 | 0.46 | 1.24 | 1.66 | 1.18 | 0.47 | 1.15 | — | — |
| IGSP, known targets, α=0.001, α_inv=0.05 (tuned) | 0.78 | 1.51 | 0.41 | 1.35 | 1.77 | 1.23 | 0.52 | 1.27 | — | — |
| UT-IGSP, regimes, targets withheld, α=1/n, α_inv=0.05 (default) | 0.63 | 1.33 | 0.34 | 1.32 | 1.66 | 1.40 | 0.47 | 1.08 | 0.63 | 1.08 |
| UT-IGSP, regimes, targets withheld, α=0.001, α_inv=0.05 (tuned) | 0.73 | 1.57 | 0.30 | 1.38 | 1.78 | 1.56 | 0.61 | 1.22 | 0.73 | 1.22 |
| GnIES, regimes, targets withheld, BIC (default = tuned) | 0.25 | 0.79 | 0.09 | 0.89 | 1.47 | 1.42 | 0.15 | 1.24 | 0.25 | 1.24 |
| GnIES, all variables declared intervened, regimes, targets withheld, BIC (default) | 0.21 | 0.53 | 0.10 | 1.02 | 1.50 | 0.78 | 0.16 | 2.03 | 0.21 | 2.03 |
| GnIES, all variables declared intervened, regimes, targets withheld, 2×BIC (declared in advance) | 0.14 | 0.44 | 0.09 | 1.02 | 1.49 | 0.69 | 0.07 | 1.98 | 0.14 | 1.98 |
| E4 pooled ×2 (declared in advance), exact minimum: mean over the listed minimisers (at most 1024) | 0.01 | 0.06 | 0.00 | 0.47 | 0.71 | 0.10 | 0.01 | 0.01 | 1.09 | 1.07 |
| E4 pooled ×1 (the plain BIC price, the default of the established methods), exact minimum: mean over the listed minimisers (at most 1024) | 0.09 | 0.27 | 0.04 | 0.57 | 0.81 | 0.21 | 0.10 | 0.09 | 1.12 | 1.18 |
| E4 pooled ×c* (c* = 2 with known targets, 2 with hidden targets, chosen on e4tune_n5, the datasets on which the established methods were tuned), exact minimum: mean over the listed minimisers (at most 1024) | 0.01 | 0.06 | 0.00 | 0.47 | 0.71 | 0.10 | 0.01 | 0.01 | 1.09 | 1.07 |
| E4 regime ×2 (declared in advance), exact minimum: mean over the listed minimisers (at most 1024) | 0.01 | 0.11 | 0.00 | 0.37 | 0.72 | 0.29 | 0.00 | 0.01 | 0.01 | 0.79 |
| E4 regime ×1 (the plain BIC price, the default of the established methods), exact minimum: mean over the listed minimisers (at most 1024) | 0.09 | 0.26 | 0.04 | 0.47 | 0.85 | 0.38 | 0.10 | 0.10 | 0.09 | 0.86 |
| E4 regime ×c* (c* = 2 with known targets, 2 with hidden targets, chosen on e4tune_n5, the datasets on which the established methods were tuned), exact minimum: mean over the listed minimisers (at most 1024) | 0.01 | 0.11 | 0.00 | 0.37 | 0.72 | 0.29 | 0.00 | 0.01 | 0.01 | 0.79 |
| E1 observational: minimisers, mean | 1.23 | 1.66 | 1.12 | 1.23 | 1.23 | 1.23 | 1.23 | 1.23 | 1.23 | 1.23 |
| E1 observational + W λ=1: minimisers, mean | 0.37 | 0.81 | 0.14 | 0.70 | 0.86 | 0.71 | 0.28 | 0.25 | 0.37 | 0.95 |
| E1 pooled + W λ=1: minimisers, mean | 0.01 | 0.10 | 0.01 | 0.43 | 0.69 | 0.12 | 0.01 | 0.02 | 0.27 | 0.83 |

Zero exactly when the answer is the true DAG; an undirected edge of the answer counts as one difference.
A share of successes counts a failure or timeout as no success, [k failed] their number. Other cells are means over the runs that finished, [k] their number when it is smaller.
E4: the part e4_n5 of experiment 4 on the same datasets, paired by the design of the condition, the index and the digest; c* by the rule that tunes the established methods, on e4tune_n5.
E1: the part e1 of experiment 1 on the same datasets. Its criteria with the stability term W are shown beside the declared ones and enter no paired test.

### baselines_e1: the returned DAG as it is equals the truth (share; methods that return one member of a class)

| method | base | rows 100/33 | rows 1000/333 | 2 random targets | 1 random target | α=0.5 | α=2 | do | noise, hidden targets | do, hidden targets |
|---|---|---|---|---|---|---|---|---|---|---|
| IGSP, known targets, α=1/n, α_inv=0.05 (default) | 0.630 | 0.390 | 0.805 | 0.540 | 0.460 | 0.410 | 0.770 | 0.415 | — | — |
| IGSP, known targets, α=0.001, α_inv=0.05 (tuned) | 0.590 | 0.320 | 0.810 | 0.490 | 0.430 | 0.375 | 0.730 | 0.365 | — | — |
| UT-IGSP, regimes, targets withheld, α=1/n, α_inv=0.05 (default) | 0.690 | 0.360 | 0.875 | 0.495 | 0.495 | 0.380 | 0.770 | 0.425 | 0.690 | 0.425 |
| UT-IGSP, regimes, targets withheld, α=0.001, α_inv=0.05 (tuned) | 0.630 | 0.300 | 0.885 | 0.480 | 0.450 | 0.295 | 0.725 | 0.370 | 0.630 | 0.370 |

Credits a returned DAG that happens to be the truth even when its class has undirected edges; the comparisons use (a).
A share of successes counts a failure or timeout as no success, [k failed] their number. Other cells are means over the runs that finished, [k] their number when it is smaller.

### baselines_e1: (b) the truth belongs to the returned class (share)

| method | class | base | rows 100/33 | rows 1000/333 | 2 random targets | 1 random target | α=0.5 | α=2 | do | noise, hidden targets | do, hidden targets |
|---|---|---|---|---|---|---|---|---|---|---|---|
| PC, regime 0, α=0.05 (default = tuned) | Markov | 0.675 | 0.520 | 0.765 | 0.675 | 0.675 | 0.675 | 0.675 | 0.675 | 0.675 | 0.675 |
| PC, all rows, α=0.05 (default) | Markov | 0.725 | 0.655 | 0.790 | 0.685 | 0.700 | 0.735 | 0.750 | 0.710 | 0.725 | 0.710 |
| PC, all rows, α=0.01 (tuned) | Markov | 0.770 | 0.660 | 0.860 | 0.710 | 0.720 | 0.775 | 0.775 | 0.765 | 0.770 | 0.765 |
| GES, regime 0, BIC (default = tuned) | Markov | 0.710 | 0.535 | 0.835 | 0.710 | 0.710 | 0.710 | 0.710 | 0.710 | 0.710 | 0.710 |
| GES, all rows, BIC (default) | Markov | 0.790 | 0.705 | 0.900 | 0.780 | 0.775 | 0.810 | 0.800 | 0.755 | 0.790 | 0.755 |
| GES, all rows, 4×BIC (tuned) | Markov | 0.825 | 0.685 | 0.880 | 0.755 | 0.730 | 0.845 | 0.790 | 0.785 | 0.825 | 0.785 |
| NOTEARS, regime 0, λ1=0.1, w=0.3 (default) | Markov | 0.235 | 0.305 | 0.175 | 0.235 | 0.235 | 0.235 | 0.235 | 0.235 | 0.235 | 0.235 |
| NOTEARS, regime 0, λ1=0.01, w=0.3 (tuned) | Markov | 0.360 | 0.315 | 0.355 | 0.360 | 0.360 | 0.360 | 0.360 | 0.360 | 0.360 | 0.360 |
| NOTEARS, all rows, λ1=0.1, w=0.3 (default) | Markov | 0.330 | 0.340 | 0.335 | 0.330 | 0.325 | 0.330 | 0.455 | 0.350 | 0.330 | 0.350 |
| NOTEARS, all rows, λ1=0.3, w=0.1 (tuned) | Markov | 0.425 | 0.375 | 0.470 | 0.410 | 0.360 | 0.380 | 0.560 | 0.385 | 0.425 | 0.385 |
| GIES, known targets, BIC (default) | targets of each regime | 0.900 | 0.765 | 0.955 | 0.745 | 0.720 | 0.760 | 0.895 | 0.900 | — | — |
| GIES, known targets, 2×BIC (tuned) | targets of each regime | 0.975 | 0.910 | 0.990 | 0.785 | 0.790 | 0.815 | 0.995 | 0.975 | — | — |
| IGSP, known targets, α=1/n, α_inv=0.05 (default) | targets of each regime | 0.630 | 0.390 | 0.805 | 0.630 | 0.690 | 0.410 | 0.770 | 0.415 | — | — |
| IGSP, known targets, α=0.001, α_inv=0.05 (tuned) | targets of each regime | 0.590 | 0.320 | 0.810 | 0.605 | 0.655 | 0.375 | 0.730 | 0.365 | — | — |
| UT-IGSP, regimes, targets withheld, α=1/n, α_inv=0.05 (default) | targets of each regime | 0.705 | 0.415 | 0.880 | 0.650 | 0.715 | 0.500 | 0.790 | 0.435 | 0.705 | 0.435 |
| UT-IGSP, regimes, targets withheld, α=0.001, α_inv=0.05 (tuned) | targets of each regime | 0.650 | 0.350 | 0.890 | 0.630 | 0.675 | 0.400 | 0.745 | 0.380 | 0.650 | 0.380 |
| GnIES, regimes, targets withheld, BIC (default = tuned) | intervened variables | 0.860 | 0.800 | 0.945 | 0.785 | 0.740 | 0.845 | 0.885 | 0.405 | 0.860 | 0.405 |
| GnIES, all variables declared intervened, regimes, targets withheld, BIC (default) | intervened variables | 0.860 | 0.710 | 0.940 | 0.485 | 0.300 | 0.605 | 0.885 | 0.230 | 0.860 | 0.230 |
| GnIES, all variables declared intervened, regimes, targets withheld, 2×BIC (declared in advance) | intervened variables | 0.945 | 0.795 | 0.970 | 0.530 | 0.355 | 0.675 | 0.975 | 0.245 | 0.945 | 0.245 |
| E4 pooled ×2 (declared in advance), exact minimum: the truth is among its minimisers | minimisers | 0.995 | 0.960 | 1.000 | 0.860 | 0.850 | 0.910 | 0.995 | 0.995 | 0.900 | 0.880 |
| E4 pooled ×1 (the plain BIC price, the default of the established methods), exact minimum: the truth is among its minimisers | minimisers | 0.910 | 0.800 | 0.960 | 0.775 | 0.760 | 0.825 | 0.900 | 0.910 | 0.825 | 0.790 |
| E4 pooled ×c* (c* = 2 with known targets, 2 with hidden targets, chosen on e4tune_n5, the datasets on which the established methods were tuned), exact minimum: the truth is among its minimisers | minimisers | 0.995 | 0.960 | 1.000 | 0.860 | 0.850 | 0.910 | 0.995 | 0.995 | 0.900 | 0.880 |
| E4 regime ×2 (declared in advance), exact minimum: the truth is among its minimisers | minimisers | 0.995 | 0.910 | 1.000 | 0.715 | 0.530 | 0.770 | 1.000 | 0.990 | 0.995 | 0.415 |
| E4 regime ×1 (the plain BIC price, the default of the established methods), exact minimum: the truth is among its minimisers | minimisers | 0.910 | 0.810 | 0.965 | 0.640 | 0.470 | 0.700 | 0.905 | 0.905 | 0.910 | 0.390 |
| E4 regime ×c* (c* = 2 with known targets, 2 with hidden targets, chosen on e4tune_n5, the datasets on which the established methods were tuned), exact minimum: the truth is among its minimisers | minimisers | 0.995 | 0.910 | 1.000 | 0.715 | 0.530 | 0.770 | 1.000 | 0.990 | 0.995 | 0.415 |
| E1 observational: the truth is among the minimisers | minimisers | 0.750 | 0.570 | 0.850 | 0.750 | 0.750 | 0.750 | 0.750 | 0.750 | 0.750 | 0.750 |
| E1 observational + W λ=1: the truth is among the minimisers | minimisers | 0.840 | 0.635 | 0.950 | 0.610 | 0.535 | 0.610 | 0.895 | 0.895 | 0.840 | 0.485 |
| E1 pooled + W λ=1: the truth is among the minimisers | minimisers | 0.990 | 0.935 | 0.995 | 0.660 | 0.530 | 0.905 | 0.995 | 0.980 | 0.880 | 0.495 |

The class of a baseline is that of its notion of equivalence (the column 'class'), under the targets the method used, given or estimated.
A share of successes counts a failure or timeout as no success, [k failed] their number. Other cells are means over the runs that finished, [k] their number when it is smaller.
E4: the part e4_n5 of experiment 4 on the same datasets, paired by the design of the condition, the index and the digest; c* by the rule that tunes the established methods, on e4tune_n5.
E1: the part e1 of experiment 1 on the same datasets. Its criteria with the stability term W are shown beside the declared ones and enter no paired test.

### baselines_e1: the returned class is the class of the truth under the true targets (share)

| method | class | base | rows 100/33 | rows 1000/333 | 2 random targets | 1 random target | α=0.5 | α=2 | do | noise, hidden targets | do, hidden targets |
|---|---|---|---|---|---|---|---|---|---|---|---|
| PC, regime 0, α=0.05 (default = tuned) | Markov | 0.675 | 0.520 | 0.765 | 0.675 | 0.675 | 0.675 | 0.675 | 0.675 | 0.675 | 0.675 |
| PC, all rows, α=0.05 (default) | Markov | 0.725 | 0.655 | 0.790 | 0.685 | 0.700 | 0.735 | 0.750 | 0.710 | 0.725 | 0.710 |
| PC, all rows, α=0.01 (tuned) | Markov | 0.770 | 0.660 | 0.860 | 0.710 | 0.720 | 0.775 | 0.775 | 0.765 | 0.770 | 0.765 |
| GES, regime 0, BIC (default = tuned) | Markov | 0.710 | 0.535 | 0.835 | 0.710 | 0.710 | 0.710 | 0.710 | 0.710 | 0.710 | 0.710 |
| GES, all rows, BIC (default) | Markov | 0.790 | 0.705 | 0.900 | 0.780 | 0.775 | 0.810 | 0.800 | 0.755 | 0.790 | 0.755 |
| GES, all rows, 4×BIC (tuned) | Markov | 0.825 | 0.685 | 0.880 | 0.755 | 0.730 | 0.845 | 0.790 | 0.785 | 0.825 | 0.785 |
| NOTEARS, regime 0, λ1=0.1, w=0.3 (default) | Markov | 0.235 | 0.305 | 0.175 | 0.235 | 0.235 | 0.235 | 0.235 | 0.235 | 0.235 | 0.235 |
| NOTEARS, regime 0, λ1=0.01, w=0.3 (tuned) | Markov | 0.360 | 0.315 | 0.355 | 0.360 | 0.360 | 0.360 | 0.360 | 0.360 | 0.360 | 0.360 |
| NOTEARS, all rows, λ1=0.1, w=0.3 (default) | Markov | 0.330 | 0.340 | 0.335 | 0.330 | 0.325 | 0.330 | 0.455 | 0.350 | 0.330 | 0.350 |
| NOTEARS, all rows, λ1=0.3, w=0.1 (tuned) | Markov | 0.425 | 0.375 | 0.470 | 0.410 | 0.360 | 0.380 | 0.560 | 0.385 | 0.425 | 0.385 |
| GIES, known targets, BIC (default) | targets of each regime | 0.900 | 0.765 | 0.955 | 0.745 | 0.720 | 0.760 | 0.895 | 0.900 | — | — |
| GIES, known targets, 2×BIC (tuned) | targets of each regime | 0.975 | 0.910 | 0.990 | 0.785 | 0.790 | 0.815 | 0.995 | 0.975 | — | — |
| IGSP, known targets, α=1/n, α_inv=0.05 (default) | targets of each regime | 0.630 | 0.390 | 0.805 | 0.630 | 0.690 | 0.410 | 0.770 | 0.415 | — | — |
| IGSP, known targets, α=0.001, α_inv=0.05 (tuned) | targets of each regime | 0.590 | 0.320 | 0.810 | 0.605 | 0.655 | 0.375 | 0.730 | 0.365 | — | — |
| UT-IGSP, regimes, targets withheld, α=1/n, α_inv=0.05 (default) | targets of each regime | 0.690 | 0.355 | 0.870 | 0.585 | 0.670 | 0.310 | 0.770 | 0.420 | 0.690 | 0.420 |
| UT-IGSP, regimes, targets withheld, α=0.001, α_inv=0.05 (tuned) | targets of each regime | 0.630 | 0.285 | 0.880 | 0.570 | 0.645 | 0.260 | 0.725 | 0.365 | 0.630 | 0.365 |
| GnIES, regimes, targets withheld, BIC (default = tuned) | intervened variables | 0.815 | 0.485 | 0.945 | 0.745 | 0.725 | 0.275 | 0.885 | 0.250 | 0.815 | 0.250 |
| GnIES, all variables declared intervened, regimes, targets withheld, BIC (default) | intervened variables | 0.860 | 0.710 | 0.940 | 0.345 | 0.145 | 0.605 | 0.885 | 0.230 | 0.860 | 0.230 |
| GnIES, all variables declared intervened, regimes, targets withheld, 2×BIC (declared in advance) | intervened variables | 0.945 | 0.795 | 0.970 | 0.385 | 0.175 | 0.675 | 0.975 | 0.245 | 0.945 | 0.245 |

Differs from (b) only for methods that estimate the targets (UT-IGSP, GnIES) or declare every variable intervened: here the class must also be the one that the true targets define.
A share of successes counts a failure or timeout as no success, [k failed] their number. Other cells are means over the runs that finished, [k] their number when it is smaller.

### baselines_e1: (c) structural Hamming distance between the returned class and the class of the truth (essential graphs), mean

| method | class | base | rows 100/33 | rows 1000/333 | 2 random targets | 1 random target | α=0.5 | α=2 | do | noise, hidden targets | do, hidden targets |
|---|---|---|---|---|---|---|---|---|---|---|---|
| PC, regime 0, α=0.05 (default = tuned) | Markov | 1.04 | 1.42 | 0.77 | 1.04 | 1.04 | 1.04 | 1.04 | 1.04 | 1.04 | 1.04 |
| PC, all rows, α=0.05 (default) | Markov | 0.92 | 1.11 | 0.68 | 0.95 | 0.96 | 0.84 | 0.85 | 0.86 | 0.92 | 0.86 |
| PC, all rows, α=0.01 (tuned) | Markov | 0.83 | 1.08 | 0.55 | 0.94 | 0.97 | 0.78 | 0.74 | 0.81 | 0.83 | 0.81 |
| GES, regime 0, BIC (default = tuned) | Markov | 1.02 | 1.44 | 0.56 | 1.02 | 1.02 | 1.02 | 1.02 | 1.02 | 1.02 | 1.02 |
| GES, all rows, BIC (default) | Markov | 0.77 | 1.01 | 0.35 | 0.72 | 0.82 | 0.69 | 0.77 | 0.81 | 0.77 | 0.81 |
| GES, all rows, 4×BIC (tuned) | Markov | 0.81 | 1.16 | 0.59 | 0.94 | 1.06 | 0.70 | 0.88 | 0.91 | 0.81 | 0.91 |
| NOTEARS, regime 0, λ1=0.1, w=0.3 (default) | Markov | 2.49 | 2.35 | 2.54 | 2.49 | 2.49 | 2.49 | 2.49 | 2.49 | 2.49 | 2.49 |
| NOTEARS, regime 0, λ1=0.01, w=0.3 (tuned) | Markov | 2.60 | 2.69 | 2.62 | 2.60 | 2.60 | 2.60 | 2.60 | 2.60 | 2.60 | 2.60 |
| NOTEARS, all rows, λ1=0.1, w=0.3 (default) | Markov | 2.24 | 2.15 | 2.23 | 2.23 | 2.29 | 2.27 | 1.70 | 1.90 | 2.24 | 1.90 |
| NOTEARS, all rows, λ1=0.3, w=0.1 (tuned) | Markov | 1.62 | 1.82 | 1.55 | 1.74 | 1.89 | 1.88 | 1.14 | 1.73 | 1.62 | 1.73 |
| GIES, known targets, BIC (default) | targets of each regime | 0.14 | 0.38 | 0.06 | 0.59 | 0.74 | 0.48 | 0.10 | 0.12 | — | — |
| GIES, known targets, 2×BIC (tuned) | targets of each regime | 0.06 | 0.20 | 0.02 | 0.60 | 0.74 | 0.42 | 0.01 | 0.04 | — | — |
| IGSP, known targets, α=1/n, α_inv=0.05 (default) | targets of each regime | 0.71 | 1.26 | 0.46 | 0.81 | 0.83 | 1.18 | 0.47 | 1.15 | — | — |
| IGSP, known targets, α=0.001, α_inv=0.05 (tuned) | targets of each regime | 0.78 | 1.51 | 0.41 | 0.94 | 0.95 | 1.23 | 0.52 | 1.27 | — | — |
| UT-IGSP, regimes, targets withheld, α=1/n, α_inv=0.05 (default) | targets of each regime | 0.63 | 1.33 | 0.34 | 0.93 | 0.83 | 1.40 | 0.47 | 1.08 | 0.63 | 1.08 |
| UT-IGSP, regimes, targets withheld, α=0.001, α_inv=0.05 (tuned) | targets of each regime | 0.73 | 1.57 | 0.30 | 0.97 | 0.97 | 1.56 | 0.61 | 1.22 | 0.73 | 1.22 |
| GnIES, regimes, targets withheld, BIC (default = tuned) | intervened variables | 0.25 | 0.79 | 0.09 | 0.43 | 0.64 | 1.42 | 0.15 | 1.24 | 0.25 | 1.24 |
| GnIES, all variables declared intervened, regimes, targets withheld, BIC (default) | intervened variables | 0.21 | 0.53 | 0.10 | 1.24 | 2.04 | 0.78 | 0.16 | 2.03 | 0.21 | 2.03 |
| GnIES, all variables declared intervened, regimes, targets withheld, 2×BIC (declared in advance) | intervened variables | 0.14 | 0.44 | 0.09 | 1.24 | 2.02 | 0.69 | 0.07 | 1.98 | 0.14 | 1.98 |

A share of successes counts a failure or timeout as no success, [k failed] their number. Other cells are means over the runs that finished, [k] their number when it is smaller.

### baselines_e1: (c) structural Hamming distance between DAGs, mean (methods that return a DAG)

| method | base | rows 100/33 | rows 1000/333 | 2 random targets | 1 random target | α=0.5 | α=2 | do | noise, hidden targets | do, hidden targets |
|---|---|---|---|---|---|---|---|---|---|---|
| NOTEARS, regime 0, λ1=0.1, w=0.3 (default) | 2.94 | 2.85 | 2.98 | 2.94 | 2.94 | 2.94 | 2.94 | 2.94 | 2.94 | 2.94 |
| NOTEARS, regime 0, λ1=0.01, w=0.3 (tuned) | 3.09 | 3.21 | 3.10 | 3.09 | 3.09 | 3.09 | 3.09 | 3.09 | 3.09 | 3.09 |
| NOTEARS, all rows, λ1=0.1, w=0.3 (default) | 2.33 | 2.31 | 2.25 | 2.54 | 2.69 | 2.69 | 1.43 | 2.31 | 2.33 | 2.31 |
| NOTEARS, all rows, λ1=0.3, w=0.1 (tuned) | 1.68 | 2.00 | 1.64 | 2.10 | 2.33 | 2.13 | 1.08 | 1.93 | 1.68 | 1.93 |
| IGSP, known targets, α=1/n, α_inv=0.05 (default) | 0.71 | 1.26 | 0.46 | 0.93 | 1.07 | 1.18 | 0.47 | 1.15 | — | — |
| IGSP, known targets, α=0.001, α_inv=0.05 (tuned) | 0.78 | 1.51 | 0.41 | 1.05 | 1.17 | 1.23 | 0.52 | 1.27 | — | — |
| UT-IGSP, regimes, targets withheld, α=1/n, α_inv=0.05 (default) | 0.63 | 1.31 | 0.34 | 1.02 | 1.07 | 1.24 | 0.47 | 1.07 | 0.63 | 1.07 |
| UT-IGSP, regimes, targets withheld, α=0.001, α_inv=0.05 (tuned) | 0.73 | 1.56 | 0.30 | 1.08 | 1.17 | 1.42 | 0.60 | 1.21 | 0.73 | 1.21 |
| E4 pooled ×2 (declared in advance), exact minimum: mean over the listed minimisers (at most 1024) | 0.01 | 0.06 | 0.00 | 0.47 | 0.71 | 0.10 | 0.01 | 0.01 | 1.09 | 1.07 |
| E4 pooled ×1 (the plain BIC price, the default of the established methods), exact minimum: mean over the listed minimisers (at most 1024) | 0.09 | 0.27 | 0.04 | 0.57 | 0.81 | 0.21 | 0.10 | 0.09 | 1.12 | 1.18 |
| E4 pooled ×c* (c* = 2 with known targets, 2 with hidden targets, chosen on e4tune_n5, the datasets on which the established methods were tuned), exact minimum: mean over the listed minimisers (at most 1024) | 0.01 | 0.06 | 0.00 | 0.47 | 0.71 | 0.10 | 0.01 | 0.01 | 1.09 | 1.07 |
| E4 regime ×2 (declared in advance), exact minimum: mean over the listed minimisers (at most 1024) | 0.01 | 0.11 | 0.00 | 0.37 | 0.72 | 0.29 | 0.00 | 0.01 | 0.01 | 0.79 |
| E4 regime ×1 (the plain BIC price, the default of the established methods), exact minimum: mean over the listed minimisers (at most 1024) | 0.09 | 0.26 | 0.04 | 0.47 | 0.85 | 0.38 | 0.10 | 0.10 | 0.09 | 0.86 |
| E4 regime ×c* (c* = 2 with known targets, 2 with hidden targets, chosen on e4tune_n5, the datasets on which the established methods were tuned), exact minimum: mean over the listed minimisers (at most 1024) | 0.01 | 0.11 | 0.00 | 0.37 | 0.72 | 0.29 | 0.00 | 0.01 | 0.01 | 0.79 |
| E1 observational: minimisers, mean | 1.23 | 1.66 | 1.12 | 1.23 | 1.23 | 1.23 | 1.23 | 1.23 | 1.23 | 1.23 |
| E1 observational + W λ=1: minimisers, mean | 0.37 | 0.81 | 0.14 | 0.70 | 0.86 | 0.71 | 0.28 | 0.25 | 0.37 | 0.95 |
| E1 pooled + W λ=1: minimisers, mean | 0.01 | 0.10 | 0.01 | 0.43 | 0.69 | 0.12 | 0.01 | 0.02 | 0.27 | 0.83 |

A share of successes counts a failure or timeout as no success, [k failed] their number. Other cells are means over the runs that finished, [k] their number when it is smaller.
E4: the part e4_n5 of experiment 4 on the same datasets, paired by the design of the condition, the index and the digest; c* by the rule that tunes the established methods, on e4tune_n5.
E1: the part e1 of experiment 1 on the same datasets. Its criteria with the stability term W are shown beside the declared ones and enter no paired test.

### baselines_e1: (d) skeleton precision / recall, means

| method | base | rows 100/33 | rows 1000/333 | 2 random targets | 1 random target | α=0.5 | α=2 | do | noise, hidden targets | do, hidden targets |
|---|---|---|---|---|---|---|---|---|---|---|
| PC, regime 0, α=0.05 (default = tuned) | 0.98 / 0.93 | 0.95 / 0.88 | 0.97 / 0.97 | 0.98 / 0.93 | 0.98 / 0.93 | 0.98 / 0.93 | 0.98 / 0.93 | 0.98 / 0.93 | 0.98 / 0.93 | 0.98 / 0.93 |
| PC, all rows, α=0.05 (default) | 0.97 / 0.96 | 0.97 / 0.93 | 0.97 / 0.98 | 0.97 / 0.94 | 0.98 / 0.94 | 0.97 / 0.96 | 0.97 / 0.97 | 0.96 / 0.97 | 0.97 / 0.96 | 0.96 / 0.97 |
| PC, all rows, α=0.01 (tuned) | 0.99 / 0.96 | 0.98 / 0.92 | 1.00 / 0.98 | 0.99 / 0.93 | 0.99 / 0.93 | 0.99 / 0.95 | 1.00 / 0.96 | 0.99 / 0.96 | 0.99 / 0.96 | 0.99 / 0.96 |
| GES, regime 0, BIC (default = tuned) | 0.94 / 0.97 | 0.88 / 0.95 | 0.97 / 0.98 | 0.94 / 0.97 | 0.94 / 0.97 | 0.94 / 0.97 | 0.94 / 0.97 | 0.94 / 0.97 | 0.94 / 0.97 | 0.94 / 0.97 |
| GES, all rows, BIC (default) | 0.96 / 0.98 | 0.95 / 0.97 | 0.98 / 0.99 | 0.96 / 0.97 | 0.96 / 0.97 | 0.97 / 0.98 | 0.97 / 0.98 | 0.96 / 0.98 | 0.96 / 0.98 | 0.96 / 0.98 |
| GES, all rows, 4×BIC (tuned) | 0.98 / 0.96 | 0.97 / 0.92 | 0.99 / 0.98 | 0.97 / 0.94 | 0.97 / 0.93 | 0.98 / 0.96 | 0.98 / 0.96 | 0.98 / 0.95 | 0.98 / 0.96 | 0.98 / 0.95 |
| NOTEARS, regime 0, λ1=0.1, w=0.3 (default) | 0.91 / 0.77 | 0.92 / 0.83 | 0.91 / 0.70 | 0.91 / 0.77 | 0.91 / 0.77 | 0.91 / 0.77 | 0.91 / 0.77 | 0.91 / 0.77 | 0.91 / 0.77 | 0.91 / 0.77 |
| NOTEARS, regime 0, λ1=0.01, w=0.3 (tuned) | 0.86 / 0.94 | 0.83 / 0.94 | 0.86 / 0.94 | 0.86 / 0.94 | 0.86 / 0.94 | 0.86 / 0.94 | 0.86 / 0.94 | 0.86 / 0.94 | 0.86 / 0.94 | 0.86 / 0.94 |
| NOTEARS, all rows, λ1=0.1, w=0.3 (default) | 0.92 / 0.84 | 0.92 / 0.85 | 0.92 / 0.85 | 0.91 / 0.83 | 0.90 / 0.83 | 0.92 / 0.84 | 0.96 / 0.88 | 0.99 / 0.82 | 0.92 / 0.84 | 0.99 / 0.82 |
| NOTEARS, all rows, λ1=0.3, w=0.1 (tuned) | 0.98 / 0.86 | 0.97 / 0.83 | 0.98 / 0.85 | 0.97 / 0.83 | 0.96 / 0.82 | 0.98 / 0.82 | 0.99 / 0.90 | 0.99 / 0.81 | 0.98 / 0.86 | 0.99 / 0.81 |
| GIES, known targets, BIC (default) | 0.98 / 1.00 | 0.94 / 0.99 | 0.99 / 1.00 | 0.96 / 0.98 | 0.95 / 0.98 | 0.96 / 0.99 | 0.97 / 1.00 | 0.98 / 1.00 | — | — |
| GIES, known targets, 2×BIC (tuned) | 1.00 / 1.00 | 0.99 / 0.99 | 1.00 / 1.00 | 0.98 / 0.98 | 0.98 / 0.97 | 0.98 / 0.98 | 1.00 / 1.00 | 1.00 / 1.00 | — | — |
| IGSP, known targets, α=1/n, α_inv=0.05 (default) | 0.98 / 0.95 | 0.96 / 0.90 | 0.99 / 0.98 | 0.98 / 0.95 | 0.98 / 0.95 | 0.98 / 0.95 | 0.99 / 0.95 | 0.98 / 0.95 | — | — |
| IGSP, known targets, α=0.001, α_inv=0.05 (tuned) | 0.99 / 0.95 | 0.97 / 0.84 | 0.99 / 0.98 | 0.98 / 0.94 | 0.98 / 0.94 | 0.98 / 0.94 | 0.99 / 0.95 | 0.98 / 0.94 | — | — |
| UT-IGSP, regimes, targets withheld, α=1/n, α_inv=0.05 (default) | 0.98 / 0.95 | 0.95 / 0.90 | 0.99 / 0.98 | 0.98 / 0.95 | 0.98 / 0.95 | 0.98 / 0.95 | 0.99 / 0.95 | 0.98 / 0.95 | 0.98 / 0.95 | 0.98 / 0.95 |
| UT-IGSP, regimes, targets withheld, α=0.001, α_inv=0.05 (tuned) | 0.99 / 0.94 | 0.97 / 0.84 | 0.99 / 0.98 | 0.98 / 0.94 | 0.98 / 0.94 | 0.98 / 0.94 | 0.99 / 0.94 | 0.98 / 0.94 | 0.99 / 0.94 | 0.98 / 0.94 |
| GnIES, regimes, targets withheld, BIC (default = tuned) | 0.97 / 0.99 | 0.95 / 0.99 | 0.99 / 1.00 | 0.97 / 0.99 | 0.96 / 0.98 | 0.97 / 0.99 | 0.97 / 1.00 | 0.97 / 1.00 | 0.97 / 0.99 | 0.97 / 1.00 |
| GnIES, all variables declared intervened, regimes, targets withheld, BIC (default) | 0.97 / 0.99 | 0.94 / 0.99 | 0.99 / 1.00 | 0.95 / 0.98 | 0.93 / 0.98 | 0.96 / 0.99 | 0.97 / 1.00 | 0.93 / 0.98 | 0.97 / 0.99 | 0.93 / 0.98 |
| GnIES, all variables declared intervened, regimes, targets withheld, 2×BIC (declared in advance) | 1.00 / 0.99 | 0.98 / 0.98 | 1.00 / 0.99 | 0.97 / 0.97 | 0.95 / 0.97 | 0.98 / 0.98 | 1.00 / 0.99 | 0.95 / 0.97 | 1.00 / 0.99 | 0.95 / 0.97 |
| E4 pooled ×2 (declared in advance), exact minimum: means over the listed minimisers (at most 1024) | 1.00 / 1.00 | 0.99 / 1.00 | 1.00 / 1.00 | 0.99 / 0.99 | 0.99 / 0.99 | 1.00 / 1.00 | 1.00 / 1.00 | 1.00 / 1.00 | 0.99 / 0.98 | 0.99 / 0.98 |
| E4 pooled ×1 (the plain BIC price, the default of the established methods), exact minimum: means over the listed minimisers (at most 1024) | 0.98 / 1.00 | 0.94 / 1.00 | 0.99 / 1.00 | 0.97 / 0.99 | 0.96 / 0.99 | 0.97 / 1.00 | 0.97 / 1.00 | 0.98 / 1.00 | 0.97 / 0.98 | 0.97 / 0.98 |
| E4 pooled ×c* (c* = 2 with known targets, 2 with hidden targets, chosen on e4tune_n5, the datasets on which the established methods were tuned), exact minimum: means over the listed minimisers (at most 1024) | 1.00 / 1.00 | 0.99 / 1.00 | 1.00 / 1.00 | 0.99 / 0.99 | 0.99 / 0.99 | 1.00 / 1.00 | 1.00 / 1.00 | 1.00 / 1.00 | 0.99 / 0.98 | 0.99 / 0.98 |
| E4 regime ×2 (declared in advance), exact minimum: means over the listed minimisers (at most 1024) | 1.00 / 1.00 | 0.99 / 1.00 | 1.00 / 1.00 | 1.00 / 0.99 | 0.99 / 0.99 | 1.00 / 1.00 | 1.00 / 1.00 | 1.00 / 1.00 | 1.00 / 1.00 | 1.00 / 1.00 |
| E4 regime ×1 (the plain BIC price, the default of the established methods), exact minimum: means over the listed minimisers (at most 1024) | 0.98 / 1.00 | 0.95 / 1.00 | 0.99 / 1.00 | 0.98 / 0.99 | 0.96 / 0.99 | 0.97 / 1.00 | 0.98 / 1.00 | 0.98 / 1.00 | 0.98 / 1.00 | 0.98 / 1.00 |
| E4 regime ×c* (c* = 2 with known targets, 2 with hidden targets, chosen on e4tune_n5, the datasets on which the established methods were tuned), exact minimum: means over the listed minimisers (at most 1024) | 1.00 / 1.00 | 0.99 / 1.00 | 1.00 / 1.00 | 1.00 / 0.99 | 0.99 / 0.99 | 1.00 / 1.00 | 1.00 / 1.00 | 1.00 / 1.00 | 1.00 / 1.00 | 1.00 / 1.00 |

A share of successes counts a failure or timeout as no success, [k failed] their number. Other cells are means over the runs that finished, [k] their number when it is smaller.
E4: the part e4_n5 of experiment 4 on the same datasets, paired by the design of the condition, the index and the digest; c* by the rule that tunes the established methods, on e4tune_n5.

### baselines_e1: directed edges of the answer: precision / recall, means (an undirected edge counts as no direction)

| method | base | rows 100/33 | rows 1000/333 | 2 random targets | 1 random target | α=0.5 | α=2 | do | noise, hidden targets | do, hidden targets |
|---|---|---|---|---|---|---|---|---|---|---|
| PC, regime 0, α=0.05 (default = tuned) | 0.89 / 0.31 | 0.88 / 0.26 | 0.91 / 0.35 | 0.89 / 0.31 | 0.89 / 0.31 | 0.89 / 0.31 | 0.89 / 0.31 | 0.89 / 0.31 | 0.89 / 0.31 | 0.89 / 0.31 |
| PC, all rows, α=0.05 (default) | 0.89 / 0.35 | 0.90 / 0.31 | 0.93 / 0.38 | 0.91 / 0.32 | 0.91 / 0.33 | 0.89 / 0.35 | 0.91 / 0.32 | 0.89 / 0.36 | 0.89 / 0.35 | 0.89 / 0.36 |
| PC, all rows, α=0.01 (tuned) | 0.93 / 0.33 | 0.91 / 0.29 | 0.95 / 0.37 | 0.93 / 0.30 | 0.92 / 0.29 | 0.94 / 0.33 | 0.94 / 0.33 | 0.92 / 0.33 | 0.93 / 0.33 | 0.92 / 0.33 |
| GES, regime 0, BIC (default = tuned) | 0.87 / 0.36 | 0.83 / 0.37 | 0.94 / 0.38 | 0.87 / 0.36 | 0.87 / 0.36 | 0.87 / 0.36 | 0.87 / 0.36 | 0.87 / 0.36 | 0.87 / 0.36 | 0.87 / 0.36 |
| GES, all rows, BIC (default) | 0.92 / 0.38 | 0.87 / 0.37 | 0.95 / 0.39 | 0.91 / 0.36 | 0.90 / 0.37 | 0.92 / 0.39 | 0.92 / 0.36 | 0.89 / 0.37 | 0.92 / 0.38 | 0.89 / 0.37 |
| GES, all rows, 4×BIC (tuned) | 0.91 / 0.36 | 0.87 / 0.31 | 0.93 / 0.37 | 0.91 / 0.35 | 0.89 / 0.33 | 0.92 / 0.37 | 0.90 / 0.34 | 0.90 / 0.34 | 0.91 / 0.36 | 0.90 / 0.34 |
| NOTEARS, regime 0, λ1=0.1, w=0.3 (default) | 0.40 / 0.31 | 0.38 / 0.33 | 0.44 / 0.28 | 0.40 / 0.31 | 0.40 / 0.31 | 0.40 / 0.31 | 0.40 / 0.31 | 0.40 / 0.31 | 0.40 / 0.31 | 0.40 / 0.31 |
| NOTEARS, regime 0, λ1=0.01, w=0.3 (tuned) | 0.35 / 0.37 | 0.34 / 0.38 | 0.36 / 0.37 | 0.35 / 0.37 | 0.35 / 0.37 | 0.35 / 0.37 | 0.35 / 0.37 | 0.35 / 0.37 | 0.35 / 0.37 | 0.35 / 0.37 |
| NOTEARS, all rows, λ1=0.1, w=0.3 (default) | 0.55 / 0.50 | 0.56 / 0.50 | 0.58 / 0.52 | 0.47 / 0.42 | 0.46 / 0.40 | 0.44 / 0.40 | 0.77 / 0.70 | 0.49 / 0.40 | 0.55 / 0.50 | 0.49 / 0.40 |
| NOTEARS, all rows, λ1=0.3, w=0.1 (tuned) | 0.69 / 0.60 | 0.61 / 0.53 | 0.73 / 0.63 | 0.55 / 0.48 | 0.53 / 0.45 | 0.58 / 0.49 | 0.82 / 0.76 | 0.61 / 0.50 | 0.69 / 0.60 | 0.61 / 0.50 |
| GIES, known targets, BIC (default) | 0.97 / 0.99 | 0.92 / 0.97 | 0.99 / 1.00 | 0.89 / 0.75 | 0.87 / 0.61 | 0.91 / 0.93 | 0.97 / 1.00 | 0.97 / 0.99 | — | — |
| GIES, known targets, 2×BIC (tuned) | 0.99 / 0.99 | 0.97 / 0.97 | 1.00 / 1.00 | 0.90 / 0.74 | 0.90 / 0.59 | 0.93 / 0.93 | 1.00 / 1.00 | 0.99 / 0.99 | — | — |
| IGSP, known targets, α=1/n, α_inv=0.05 (default) | 0.86 / 0.84 | 0.75 / 0.72 | 0.92 / 0.91 | 0.85 / 0.67 | 0.88 / 0.55 | 0.72 / 0.71 | 0.94 / 0.91 | 0.72 / 0.70 | — | — |
| IGSP, known targets, α=0.001, α_inv=0.05 (tuned) | 0.84 / 0.82 | 0.73 / 0.64 | 0.92 / 0.91 | 0.84 / 0.65 | 0.86 / 0.51 | 0.72 / 0.69 | 0.92 / 0.89 | 0.70 / 0.67 | — | — |
| UT-IGSP, regimes, targets withheld, α=1/n, α_inv=0.05 (default) | 0.91 / 0.88 | 0.76 / 0.68 | 0.95 / 0.94 | 0.86 / 0.65 | 0.90 / 0.55 | 0.75 / 0.62 | 0.95 / 0.91 | 0.74 / 0.72 | 0.91 / 0.88 | 0.74 / 0.72 |
| UT-IGSP, regimes, targets withheld, α=0.001, α_inv=0.05 (tuned) | 0.89 / 0.84 | 0.74 / 0.61 | 0.96 / 0.95 | 0.85 / 0.64 | 0.87 / 0.52 | 0.70 / 0.58 | 0.93 / 0.88 | 0.71 / 0.68 | 0.89 / 0.84 | 0.71 / 0.68 |
| GnIES, regimes, targets withheld, BIC (default = tuned) | 0.96 / 0.97 | 0.93 / 0.81 | 0.98 / 0.99 | 0.93 / 0.76 | 0.89 / 0.62 | 0.94 / 0.60 | 0.97 / 0.99 | 0.72 / 0.66 | 0.96 / 0.97 | 0.72 / 0.66 |
| GnIES, all variables declared intervened, regimes, targets withheld, BIC (default) | 0.96 / 0.98 | 0.90 / 0.94 | 0.98 / 0.99 | 0.77 / 0.80 | 0.65 / 0.69 | 0.83 / 0.85 | 0.97 / 0.99 | 0.56 / 0.57 | 0.96 / 0.98 | 0.56 / 0.57 |
| GnIES, all variables declared intervened, regimes, targets withheld, 2×BIC (declared in advance) | 0.98 / 0.98 | 0.93 / 0.93 | 0.99 / 0.99 | 0.78 / 0.79 | 0.67 / 0.68 | 0.85 / 0.85 | 0.99 / 0.99 | 0.56 / 0.57 | 0.98 / 0.98 | 0.56 / 0.57 |
| E4 pooled ×2 (declared in advance), exact minimum: means over the listed minimisers (at most 1024) | 1.00 / 1.00 | 0.99 / 0.99 | 1.00 / 1.00 | 0.86 / 0.86 | 0.80 / 0.80 | 0.97 / 0.97 | 1.00 / 1.00 | 1.00 / 1.00 | 0.71 / 0.70 | 0.71 / 0.70 |
| E4 pooled ×1 (the plain BIC price, the default of the established methods), exact minimum: means over the listed minimisers (at most 1024) | 0.98 / 1.00 | 0.93 / 0.99 | 0.99 / 1.00 | 0.84 / 0.86 | 0.78 / 0.80 | 0.95 / 0.97 | 0.97 / 1.00 | 0.98 / 1.00 | 0.70 / 0.71 | 0.69 / 0.70 |
| E4 pooled ×c* (c* = 2 with known targets, 2 with hidden targets, chosen on e4tune_n5, the datasets on which the established methods were tuned), exact minimum: means over the listed minimisers (at most 1024) | 1.00 / 1.00 | 0.99 / 0.99 | 1.00 / 1.00 | 0.86 / 0.86 | 0.80 / 0.80 | 0.97 / 0.97 | 1.00 / 1.00 | 1.00 / 1.00 | 0.71 / 0.70 | 0.71 / 0.70 |
| E4 regime ×2 (declared in advance), exact minimum: means over the listed minimisers (at most 1024) | 1.00 / 1.00 | 0.97 / 0.98 | 1.00 / 1.00 | 0.90 / 0.89 | 0.80 / 0.79 | 0.91 / 0.91 | 1.00 / 1.00 | 1.00 / 1.00 | 1.00 / 1.00 | 0.75 / 0.75 |
| E4 regime ×1 (the plain BIC price, the default of the established methods), exact minimum: means over the listed minimisers (at most 1024) | 0.98 / 1.00 | 0.94 / 0.98 | 0.99 / 1.00 | 0.87 / 0.89 | 0.77 / 0.79 | 0.89 / 0.91 | 0.98 / 1.00 | 0.98 / 1.00 | 0.98 / 1.00 | 0.73 / 0.75 |
| E4 regime ×c* (c* = 2 with known targets, 2 with hidden targets, chosen on e4tune_n5, the datasets on which the established methods were tuned), exact minimum: means over the listed minimisers (at most 1024) | 1.00 / 1.00 | 0.97 / 0.98 | 1.00 / 1.00 | 0.90 / 0.89 | 0.80 / 0.79 | 0.91 / 0.91 | 1.00 / 1.00 | 1.00 / 1.00 | 1.00 / 1.00 | 0.75 / 0.75 |

A share of successes counts a failure or timeout as no success, [k failed] their number. Other cells are means over the runs that finished, [k] their number when it is smaller.
E4: the part e4_n5 of experiment 4 on the same datasets, paired by the design of the condition, the index and the digest; c* by the rule that tunes the established methods, on e4tune_n5.

### baselines_e1: intervened variables estimated: precision / recall, means

| method | base | rows 100/33 | rows 1000/333 | 2 random targets | 1 random target | α=0.5 | α=2 | do | noise, hidden targets | do, hidden targets |
|---|---|---|---|---|---|---|---|---|---|---|
| UT-IGSP, regimes, targets withheld, α=1/n, α_inv=0.05 (default) | 1.00 / 0.99 | 1.00 / 0.80 | 1.00 / 1.00 | 0.87 / 0.93 | 0.88 / 0.92 | 1.00 / 0.52 | 1.00 / 1.00 | 1.00 / 0.57 | 1.00 / 0.99 | 1.00 / 0.57 |
| UT-IGSP, regimes, targets withheld, α=0.001, α_inv=0.05 (tuned) | 1.00 / 0.99 | 1.00 / 0.80 | 1.00 / 1.00 | 0.87 / 0.93 | 0.85 / 0.91 | 1.00 / 0.53 | 1.00 / 1.00 | 1.00 / 0.57 | 1.00 / 0.99 | 1.00 / 0.57 |
| GnIES, regimes, targets withheld, BIC (default = tuned) | 1.00 / 0.64 | 1.00 / 0.39 | 1.00 / 0.99 | 0.95 / 0.90 | 0.93 / 0.94 | 1.00 / 0.23 | 1.00 / 1.00 | 1.00 / 0.42 | 1.00 / 0.64 | 1.00 / 0.42 |

A share of successes counts a failure or timeout as no success, [k failed] their number. Other cells are means over the runs that finished, [k] their number when it is smaller.

### baselines_e1: intervened variables estimated exactly (share)

| method | base | rows 100/33 | rows 1000/333 | 2 random targets | 1 random target | α=0.5 | α=2 | do | noise, hidden targets | do, hidden targets |
|---|---|---|---|---|---|---|---|---|---|---|
| UT-IGSP, regimes, targets withheld, α=1/n, α_inv=0.05 (default) | 0.955 | 0.325 | 1.000 | 0.645 | 0.770 | 0.015 | 1.000 | 0.015 | 0.955 | 0.015 |
| UT-IGSP, regimes, targets withheld, α=0.001, α_inv=0.05 (tuned) | 0.945 | 0.340 | 1.000 | 0.630 | 0.730 | 0.030 | 1.000 | 0.015 | 0.945 | 0.015 |
| GnIES, regimes, targets withheld, BIC (default = tuned) | 0.115 | 0.000 | 0.975 | 0.775 | 0.870 | 0.000 | 0.995 | 0.000 | 0.115 | 0.000 |

A share of successes counts a failure or timeout as no success, [k failed] their number. Other cells are means over the runs that finished, [k] their number when it is smaller.

### baselines_e1: the returned graph is the essential graph of some DAG (share of the runs that returned a graph)

| method | class | base | rows 100/33 | rows 1000/333 | 2 random targets | 1 random target | α=0.5 | α=2 | do | noise, hidden targets | do, hidden targets |
|---|---|---|---|---|---|---|---|---|---|---|---|
| PC, regime 0, α=0.05 (default = tuned) | Markov | 0.995 | 0.990 | 1.000 | 0.995 | 0.995 | 0.995 | 0.995 | 0.995 | 0.995 | 0.995 |
| PC, all rows, α=0.05 (default) | Markov | 0.985 | 0.990 | 0.985 | 0.995 | 0.985 | 0.990 | 0.975 | 0.985 | 0.985 | 0.985 |
| PC, all rows, α=0.01 (tuned) | Markov | 0.985 | 0.990 | 0.985 | 0.980 | 0.990 | 0.990 | 0.970 | 0.980 | 0.985 | 0.980 |
| GES, regime 0, BIC (default = tuned) | Markov | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 |
| GES, all rows, BIC (default) | Markov | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 |
| GES, all rows, 4×BIC (tuned) | Markov | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 |
| GIES, known targets, BIC (default) | targets of each regime | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | — | — |
| GIES, known targets, 2×BIC (tuned) | targets of each regime | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | — | — |
| GnIES, regimes, targets withheld, BIC (default = tuned) | intervened variables | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 |
| GnIES, all variables declared intervened, regimes, targets withheld, BIC (default) | intervened variables | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 |
| GnIES, all variables declared intervened, regimes, targets withheld, 2×BIC (declared in advance) | intervened variables | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 |

Checked by a consistent extension (Dor and Tarsi 1992) whose essential graph must be the returned graph; a returned DAG is always valid.
A failure or timeout returns no graph: unlike a share of successes, this share leaves it out, [k] the runs that returned a graph when they are fewer than the datasets.
A share of successes counts a failure or timeout as no success, [k failed] their number. Other cells are means over the runs that finished, [k] their number when it is smaller.

### baselines_e1: adjacencies in the output, mean

| method | base | rows 100/33 | rows 1000/333 | 2 random targets | 1 random target | α=0.5 | α=2 | do | noise, hidden targets | do, hidden targets |
|---|---|---|---|---|---|---|---|---|---|---|
| PC, regime 0, α=0.05 (default = tuned) | 3.38 | 3.19 | 3.58 | 3.38 | 3.38 | 3.38 | 3.38 | 3.38 | 3.38 | 3.38 |
| PC, all rows, α=0.05 (default) | 3.56 | 3.38 | 3.62 | 3.43 | 3.42 | 3.52 | 3.54 | 3.60 | 3.56 | 3.60 |
| PC, all rows, α=0.01 (tuned) | 3.42 | 3.25 | 3.52 | 3.31 | 3.30 | 3.38 | 3.40 | 3.44 | 3.42 | 3.44 |
| GES, regime 0, BIC (default = tuned) | 3.75 | 3.85 | 3.69 | 3.75 | 3.75 | 3.75 | 3.75 | 3.75 | 3.75 | 3.75 |
| GES, all rows, BIC (default) | 3.69 | 3.69 | 3.65 | 3.66 | 3.69 | 3.68 | 3.65 | 3.73 | 3.69 | 3.73 |
| GES, all rows, 4×BIC (tuned) | 3.54 | 3.37 | 3.60 | 3.47 | 3.48 | 3.54 | 3.50 | 3.48 | 3.54 | 3.48 |
| NOTEARS, regime 0, λ1=0.1, w=0.3 (default) | 3.19 | 3.25 | 3.08 | 3.19 | 3.19 | 3.19 | 3.19 | 3.19 | 3.19 | 3.19 |
| NOTEARS, regime 0, λ1=0.01, w=0.3 (tuned) | 4.08 | 4.24 | 4.08 | 4.08 | 4.08 | 4.08 | 4.08 | 4.08 | 4.08 | 4.08 |
| NOTEARS, all rows, λ1=0.1, w=0.3 (default) | 3.30 | 3.27 | 3.31 | 3.29 | 3.29 | 3.33 | 3.29 | 2.90 | 3.30 | 2.90 |
| NOTEARS, all rows, λ1=0.3, w=0.1 (tuned) | 3.04 | 3.01 | 3.01 | 3.00 | 2.96 | 2.94 | 3.25 | 2.83 | 3.04 | 2.83 |
| GIES, known targets, BIC (default) | 3.71 | 3.85 | 3.68 | 3.75 | 3.77 | 3.75 | 3.75 | 3.70 | — | — |
| GIES, known targets, 2×BIC (tuned) | 3.63 | 3.63 | 3.63 | 3.65 | 3.63 | 3.63 | 3.65 | 3.62 | — | — |
| IGSP, known targets, α=1/n, α_inv=0.05 (default) | 3.48 | 3.33 | 3.56 | 3.46 | 3.46 | 3.47 | 3.48 | 3.46 | — | — |
| IGSP, known targets, α=0.001, α_inv=0.05 (tuned) | 3.44 | 3.04 | 3.56 | 3.42 | 3.41 | 3.43 | 3.44 | 3.43 | — | — |
| UT-IGSP, regimes, targets withheld, α=1/n, α_inv=0.05 (default) | 3.46 | 3.33 | 3.55 | 3.45 | 3.46 | 3.45 | 3.46 | 3.45 | 3.46 | 3.45 |
| UT-IGSP, regimes, targets withheld, α=0.001, α_inv=0.05 (tuned) | 3.42 | 3.02 | 3.55 | 3.42 | 3.42 | 3.42 | 3.42 | 3.42 | 3.42 | 3.42 |
| GnIES, regimes, targets withheld, BIC (default = tuned) | 3.72 | 3.77 | 3.67 | 3.70 | 3.73 | 3.71 | 3.73 | 3.77 | 3.72 | 3.77 |
| GnIES, all variables declared intervened, regimes, targets withheld, BIC (default) | 3.71 | 3.82 | 3.67 | 3.78 | 3.88 | 3.80 | 3.73 | 3.90 | 3.71 | 3.90 |
| GnIES, all variables declared intervened, regimes, targets withheld, 2×BIC (declared in advance) | 3.61 | 3.63 | 3.62 | 3.69 | 3.73 | 3.68 | 3.62 | 3.79 | 3.61 | 3.79 |
| E4 pooled ×2 (declared in advance), exact minimum: mean over the listed minimisers (at most 1024) | 3.65 | 3.65 | 3.64 | 3.62 | 3.61 | 3.65 | 3.65 | 3.65 | 3.56 | 3.54 |
| E4 pooled ×1 (the plain BIC price, the default of the established methods), exact minimum: mean over the listed minimisers (at most 1024) | 3.73 | 3.86 | 3.69 | 3.73 | 3.75 | 3.74 | 3.74 | 3.73 | 3.65 | 3.69 |
| E4 pooled ×c* (c* = 2 with known targets, 2 with hidden targets, chosen on e4tune_n5, the datasets on which the established methods were tuned), exact minimum: mean over the listed minimisers (at most 1024) | 3.65 | 3.65 | 3.64 | 3.62 | 3.61 | 3.65 | 3.65 | 3.65 | 3.56 | 3.54 |
| E4 regime ×2 (declared in advance), exact minimum: mean over the listed minimisers (at most 1024) | 3.65 | 3.65 | 3.64 | 3.62 | 3.60 | 3.62 | 3.64 | 3.65 | 3.65 | 3.65 |
| E4 regime ×1 (the plain BIC price, the default of the established methods), exact minimum: mean over the listed minimisers (at most 1024) | 3.73 | 3.81 | 3.68 | 3.71 | 3.72 | 3.74 | 3.73 | 3.73 | 3.73 | 3.73 |
| E4 regime ×c* (c* = 2 with known targets, 2 with hidden targets, chosen on e4tune_n5, the datasets on which the established methods were tuned), exact minimum: mean over the listed minimisers (at most 1024) | 3.65 | 3.65 | 3.64 | 3.62 | 3.60 | 3.62 | 3.64 | 3.65 | 3.65 | 3.65 |
| E1 observational: minimisers, mean | 3.69 | 3.82 | 3.65 | 3.69 | 3.69 | 3.69 | 3.69 | 3.69 | 3.69 | 3.69 |
| E1 observational + W λ=1: minimisers, mean | 3.54 | 3.48 | 3.60 | 3.53 | 3.54 | 3.54 | 3.54 | 3.55 | 3.54 | 3.56 |
| E1 pooled + W λ=1: minimisers, mean | 3.65 | 3.68 | 3.65 | 3.63 | 3.65 | 3.66 | 3.65 | 3.66 | 3.58 | 3.58 |

A share of successes counts a failure or timeout as no success, [k failed] their number. Other cells are means over the runs that finished, [k] their number when it is smaller.
E4: the part e4_n5 of experiment 4 on the same datasets, paired by the design of the condition, the index and the digest; c* by the rule that tunes the established methods, on e4tune_n5.
E1: the part e1 of experiment 1 on the same datasets. Its criteria with the stability term W are shown beside the declared ones and enter no paired test.

### baselines_e1: undirected edges of the returned class, mean

| method | base | rows 100/33 | rows 1000/333 | 2 random targets | 1 random target | α=0.5 | α=2 | do | noise, hidden targets | do, hidden targets |
|---|---|---|---|---|---|---|---|---|---|---|
| PC, regime 0, α=0.05 (default = tuned) | 1.87 | 1.88 | 1.95 | 1.87 | 1.87 | 1.87 | 1.87 | 1.87 | 1.87 | 1.87 |
| PC, all rows, α=0.05 (default) | 1.86 | 1.90 | 1.84 | 1.90 | 1.90 | 1.82 | 1.97 | 1.82 | 1.86 | 1.82 |
| PC, all rows, α=0.01 (tuned) | 1.85 | 1.92 | 1.84 | 1.91 | 1.93 | 1.90 | 1.94 | 1.86 | 1.85 | 1.86 |
| GES, regime 0, BIC (default = tuned) | 1.87 | 1.81 | 1.92 | 1.87 | 1.87 | 1.87 | 1.87 | 1.87 | 1.87 | 1.87 |
| GES, all rows, BIC (default) | 1.79 | 1.75 | 1.90 | 1.91 | 1.86 | 1.79 | 1.91 | 1.91 | 1.79 | 1.91 |
| GES, all rows, 4×BIC (tuned) | 1.74 | 1.74 | 1.78 | 1.77 | 1.78 | 1.76 | 1.80 | 1.78 | 1.74 | 1.78 |
| NOTEARS, regime 0, λ1=0.1, w=0.3 (default) | 2.83 | 2.94 | 2.76 | 2.83 | 2.83 | 2.83 | 2.83 | 2.83 | 2.83 | 2.83 |
| NOTEARS, regime 0, λ1=0.01, w=0.3 (tuned) | 3.60 | 3.72 | 3.70 | 3.60 | 3.60 | 3.60 | 3.60 | 3.60 | 3.60 | 3.60 |
| NOTEARS, all rows, λ1=0.1, w=0.3 (default) | 3.00 | 2.94 | 3.00 | 2.94 | 2.96 | 3.02 | 2.77 | 2.71 | 3.00 | 2.71 |
| NOTEARS, all rows, λ1=0.3, w=0.1 (tuned) | 2.54 | 2.55 | 2.37 | 2.60 | 2.68 | 2.62 | 2.31 | 2.48 | 2.54 | 2.48 |
| GIES, known targets, BIC (default) | 0.00 | 0.00 | 0.00 | 0.47 | 0.97 | 0.00 | 0.00 | 0.00 | — | — |
| GIES, known targets, 2×BIC (tuned) | 0.00 | 0.00 | 0.00 | 0.47 | 0.94 | 0.00 | 0.00 | 0.00 | — | — |
| IGSP, known targets, α=1/n, α_inv=0.05 (default) | 0.00 | 0.00 | 0.00 | 0.52 | 1.05 | 0.00 | 0.00 | 0.00 | — | — |
| IGSP, known targets, α=0.001, α_inv=0.05 (tuned) | 0.00 | 0.00 | 0.00 | 0.53 | 1.08 | 0.00 | 0.00 | 0.00 | — | — |
| UT-IGSP, regimes, targets withheld, α=1/n, α_inv=0.05 (default) | 0.03 | 0.12 | 0.01 | 0.57 | 1.06 | 0.39 | 0.03 | 0.04 | 0.03 | 0.04 |
| UT-IGSP, regimes, targets withheld, α=0.001, α_inv=0.05 (tuned) | 0.03 | 0.10 | 0.01 | 0.56 | 1.05 | 0.39 | 0.03 | 0.04 | 0.03 | 0.04 |
| GnIES, regimes, targets withheld, BIC (default = tuned) | 0.06 | 0.52 | 0.00 | 0.56 | 0.97 | 1.11 | 0.00 | 0.29 | 0.06 | 0.29 |
| GnIES, all variables declared intervened, regimes, targets withheld, BIC (default) | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| GnIES, all variables declared intervened, regimes, targets withheld, 2×BIC (declared in advance) | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |

A share of successes counts a failure or timeout as no success, [k failed] their number. Other cells are means over the runs that finished, [k] their number when it is smaller.

### baselines_e1: (e) seconds per dataset, mean / largest

| method | base | rows 100/33 | rows 1000/333 | 2 random targets | 1 random target | α=0.5 | α=2 | do | noise, hidden targets | do, hidden targets |
|---|---|---|---|---|---|---|---|---|---|---|
| PC, regime 0, α=0.05 (default = tuned) | 0.010 / 0.44 | 0.002 / 0.00 | 0.002 / 0.00 | 0.002 / 0.00 | 0.002 / 0.00 | 0.002 / 0.00 | 0.002 / 0.00 | 0.002 / 0.00 | 0.002 / 0.00 | 0.002 / 0.00 |
| PC, all rows, α=0.05 (default) | 0.002 / 0.00 | 0.002 / 0.00 | 0.002 / 0.00 | 0.002 / 0.00 | 0.002 / 0.00 | 0.002 / 0.00 | 0.002 / 0.00 | 0.002 / 0.00 | 0.002 / 0.00 | 0.002 / 0.00 |
| PC, all rows, α=0.01 (tuned) | 0.001 / 0.00 | 0.001 / 0.00 | 0.002 / 0.00 | 0.001 / 0.00 | 0.001 / 0.00 | 0.001 / 0.00 | 0.001 / 0.00 | 0.001 / 0.00 | 0.001 / 0.00 | 0.001 / 0.00 |
| GES, regime 0, BIC (default = tuned) | 0.007 / 0.01 | 0.007 / 0.01 | 0.007 / 0.01 | 0.007 / 0.01 | 0.007 / 0.01 | 0.007 / 0.01 | 0.007 / 0.01 | 0.007 / 0.01 | 0.007 / 0.01 | 0.007 / 0.01 |
| GES, all rows, BIC (default) | 0.007 / 0.01 | 0.006 / 0.01 | 0.007 / 0.01 | 0.007 / 0.01 | 0.007 / 0.01 | 0.007 / 0.01 | 0.006 / 0.01 | 0.006 / 0.02 | 0.007 / 0.01 | 0.007 / 0.02 |
| GES, all rows, 4×BIC (tuned) | 0.006 / 0.01 | 0.006 / 0.01 | 0.006 / 0.01 | 0.006 / 0.01 | 0.006 / 0.01 | 0.006 / 0.01 | 0.006 / 0.01 | 0.006 / 0.01 | 0.006 / 0.01 | 0.006 / 0.01 |
| NOTEARS, regime 0, λ1=0.1, w=0.3 (default) | 0.035 / 0.12 | 0.034 / 0.11 | 0.042 / 0.14 | 0.034 / 0.12 | 0.035 / 0.12 | 0.034 / 0.12 | 0.034 / 0.12 | 0.035 / 0.12 | 0.034 / 0.12 | 0.034 / 0.12 |
| NOTEARS, regime 0, λ1=0.01, w=0.3 (tuned) | 0.061 / 0.15 | 0.055 / 0.15 | 0.068 / 0.18 | 0.061 / 0.15 | 0.061 / 0.15 | 0.061 / 0.15 | 0.061 / 0.15 | 0.061 / 0.15 | 0.061 / 0.15 | 0.061 / 0.15 |
| NOTEARS, all rows, λ1=0.1, w=0.3 (default) | 0.039 / 0.10 | 0.033 / 0.08 | 0.062 / 0.17 | 0.036 / 0.13 | 0.036 / 0.13 | 0.040 / 0.13 | 0.039 / 0.10 | 0.034 / 0.08 | 0.039 / 0.10 | 0.033 / 0.08 |
| NOTEARS, all rows, λ1=0.3, w=0.1 (tuned) | 0.028 / 0.10 | 0.024 / 0.10 | 0.044 / 0.19 | 0.026 / 0.10 | 0.026 / 0.10 | 0.028 / 0.10 | 0.030 / 0.09 | 0.022 / 0.07 | 0.028 / 0.10 | 0.022 / 0.07 |
| GIES, known targets, BIC (default) | 0.006 / 0.01 | 0.006 / 0.01 | 0.006 / 0.01 | 0.006 / 0.01 | 0.007 / 0.01 | 0.006 / 0.01 | 0.006 / 0.01 | 0.006 / 0.01 | — | — |
| GIES, known targets, 2×BIC (tuned) | 0.006 / 0.01 | 0.006 / 0.01 | 0.006 / 0.01 | 0.006 / 0.01 | 0.006 / 0.01 | 0.006 / 0.01 | 0.006 / 0.01 | 0.006 / 0.01 | — | — |
| IGSP, known targets, α=1/n, α_inv=0.05 (default) | 0.008 / 0.35 | 0.002 / 0.00 | 0.002 / 0.00 | 0.002 / 0.00 | 0.002 / 0.00 | 0.002 / 0.00 | 0.002 / 0.00 | 0.002 / 0.00 | — | — |
| IGSP, known targets, α=0.001, α_inv=0.05 (tuned) | 0.002 / 0.00 | 0.002 / 0.00 | 0.002 / 0.00 | 0.002 / 0.00 | 0.001 / 0.00 | 0.002 / 0.00 | 0.002 / 0.00 | 0.002 / 0.00 | — | — |
| UT-IGSP, regimes, targets withheld, α=1/n, α_inv=0.05 (default) | 0.008 / 0.02 | 0.008 / 0.02 | 0.009 / 0.03 | 0.004 / 0.01 | 0.003 / 0.01 | 0.009 / 0.03 | 0.008 / 0.02 | 0.009 / 0.02 | 0.009 / 0.02 | 0.009 / 0.03 |
| UT-IGSP, regimes, targets withheld, α=0.001, α_inv=0.05 (tuned) | 0.008 / 0.03 | 0.007 / 0.02 | 0.009 / 0.02 | 0.004 / 0.01 | 0.003 / 0.01 | 0.009 / 0.03 | 0.008 / 0.02 | 0.009 / 0.03 | 0.009 / 0.02 | 0.009 / 0.03 |
| GnIES, regimes, targets withheld, BIC (default = tuned) | 0.177 / 0.70 | 0.143 / 0.40 | 0.199 / 0.77 | 0.139 / 0.59 | 0.103 / 0.33 | 0.118 / 0.40 | 0.194 / 0.49 | 0.151 / 0.48 | 0.178 / 0.71 | 0.151 / 0.48 |
| GnIES, all variables declared intervened, regimes, targets withheld, BIC (default) | 0.015 / 0.06 | 0.015 / 0.05 | 0.014 / 0.07 | 0.015 / 0.04 | 0.015 / 0.07 | 0.016 / 0.06 | 0.014 / 0.05 | 0.015 / 0.05 | 0.015 / 0.06 | 0.016 / 0.05 |
| GnIES, all variables declared intervened, regimes, targets withheld, 2×BIC (declared in advance) | 0.015 / 0.06 | 0.014 / 0.05 | 0.014 / 0.07 | 0.014 / 0.04 | 0.014 / 0.07 | 0.016 / 0.06 | 0.014 / 0.05 | 0.015 / 0.04 | 0.015 / 0.06 | 0.015 / 0.04 |

Wall time of the method's call alone, one process, over the runs that finished, [k] their number when it is smaller.

### baselines_e1: NOTEARS on the standardised and on the raw scale, exact recovery (share) / structural Hamming distance between the answer and the true DAG (mean)

| method | base | rows 100/33 | rows 1000/333 | 2 random targets | 1 random target | α=0.5 | α=2 | do | noise, hidden targets | do, hidden targets |
|---|---|---|---|---|---|---|---|---|---|---|
| NOTEARS, regime 0, λ1=0.1, w=0.3 (default) | 0.050 / 2.94 | 0.070 / 2.85 | 0.035 / 2.98 | 0.050 / 2.94 | 0.050 / 2.94 | 0.050 / 2.94 | 0.050 / 2.94 | 0.050 / 2.94 | 0.050 / 2.94 | 0.050 / 2.94 |
| NOTEARS, regime 0, λ1=0.01, w=0.3 (tuned) | 0.075 / 3.09 | 0.060 / 3.21 | 0.090 / 3.10 | 0.075 / 3.09 | 0.075 / 3.09 | 0.075 / 3.09 | 0.075 / 3.09 | 0.075 / 3.09 | 0.075 / 3.09 | 0.075 / 3.09 |
| NOTEARS, all rows, λ1=0.1, w=0.3 (default) | 0.130 / 2.33 | 0.145 / 2.31 | 0.180 / 2.25 | 0.105 / 2.54 | 0.110 / 2.69 | 0.090 / 2.69 | 0.300 / 1.43 | 0.090 / 2.31 | 0.130 / 2.33 | 0.090 / 2.31 |
| NOTEARS, all rows, λ1=0.3, w=0.1 (tuned) | 0.215 / 1.68 | 0.190 / 2.00 | 0.280 / 1.64 | 0.180 / 2.10 | 0.135 / 2.33 | 0.170 / 2.13 | 0.390 / 1.08 | 0.195 / 1.93 | 0.215 / 1.68 | 0.195 / 1.93 |
| NOTEARS, regime 0, raw scale, λ1=0.1, w=0.3 (default) | 0.720 / 0.45 | 0.715 / 0.47 | 0.760 / 0.41 | 0.720 / 0.45 | 0.720 / 0.45 | 0.720 / 0.45 | 0.720 / 0.45 | 0.720 / 0.45 | 0.720 / 0.45 | 0.720 / 0.45 |
| NOTEARS, all rows, raw scale, λ1=0.1, w=0.3 (default) | 0.825 / 0.26 | 0.780 / 0.31 | 0.825 / 0.27 | 0.760 / 0.38 | 0.745 / 0.40 | 0.780 / 0.37 | 0.860 / 0.20 | 0.750 / 0.34 | 0.825 / 0.26 | 0.750 / 0.34 |

Every method sees the rows of each regime centred and scaled by regime 0. The raw scale multiplies them back by the standard deviations of regime 0 before that scaling, so the variances grow along the causal order as the model makes them. The runs on the raw scale show how much of the result of NOTEARS that growth gives; they enter no comparison and no other table but those of failures.
A share of successes counts a failure or timeout as no success, [k failed] their number. Other cells are means over the runs that finished, [k] their number when it is smaller.

### baselines_e1: McNemar on exact recovery against E4 regime ×2, declared in advance (e4_n5: the truth is the only minimiser of its exact minimum)

| method | base | rows 100/33 | rows 1000/333 | 2 random targets | 1 random target | α=0.5 | α=2 | do | noise, hidden targets | do, hidden targets |
|---|---|---|---|---|---|---|---|---|---|---|
| PC, regime 0, α=0.05 (default = tuned) | 1:179 p=<1e-4 | 0:166 p=<1e-4 | 0:176 p=<1e-4 | 0:122 p=<1e-4 | 0:85 p=<1e-4 | 1:134 p=<1e-4 | 0:179 p=<1e-4 | 1:178 p=<1e-4 | 1:179 p=<1e-4 | 0:62 p=<1e-4 |
| PC, all rows, α=0.05 (default) | 0:176 p=<1e-4 | 0:161 p=<1e-4 | 0:175 p=<1e-4 | 0:122 p=<1e-4 | 0:85 p=<1e-4 | 0:129 p=<1e-4 | 0:178 p=<1e-4 | 0:174 p=<1e-4 | 0:176 p=<1e-4 | 1:60 p=<1e-4 |
| PC, all rows, α=0.01 (tuned) | 0:174 p=<1e-4 | 0:160 p=<1e-4 | 0:171 p=<1e-4 | 0:121 p=<1e-4 | 0:86 p=<1e-4 | 0:131 p=<1e-4 | 0:175 p=<1e-4 | 0:173 p=<1e-4 | 0:174 p=<1e-4 | 1:59 p=<1e-4 |
| GES, regime 0, BIC (default = tuned) | 1:176 p=<1e-4 | 0:162 p=<1e-4 | 0:170 p=<1e-4 | 0:119 p=<1e-4 | 0:82 p=<1e-4 | 1:131 p=<1e-4 | 0:176 p=<1e-4 | 1:175 p=<1e-4 | 1:176 p=<1e-4 | 1:60 p=<1e-4 |
| GES, all rows, BIC (default) | 0:170 p=<1e-4 | 0:154 p=<1e-4 | 0:167 p=<1e-4 | 0:115 p=<1e-4 | 1:81 p=<1e-4 | 0:124 p=<1e-4 | 0:175 p=<1e-4 | 0:173 p=<1e-4 | 0:170 p=<1e-4 | 1:59 p=<1e-4 |
| GES, all rows, 4×BIC (tuned) | 1:170 p=<1e-4 | 0:159 p=<1e-4 | 0:168 p=<1e-4 | 0:117 p=<1e-4 | 0:81 p=<1e-4 | 1:124 p=<1e-4 | 0:172 p=<1e-4 | 1:172 p=<1e-4 | 1:170 p=<1e-4 | 1:57 p=<1e-4 |
| NOTEARS, regime 0, λ1=0.1, w=0.3 (default) | 0:189 p=<1e-4 | 1:169 p=<1e-4 | 0:193 p=<1e-4 | 1:134 p=<1e-4 | 5:101 p=<1e-4 | 4:148 p=<1e-4 | 0:190 p=<1e-4 | 0:188 p=<1e-4 | 0:189 p=<1e-4 | 7:80 p=<1e-4 |
| NOTEARS, regime 0, λ1=0.01, w=0.3 (tuned) | 0:184 p=<1e-4 | 0:170 p=<1e-4 | 0:182 p=<1e-4 | 6:134 p=<1e-4 | 8:99 p=<1e-4 | 6:145 p=<1e-4 | 0:185 p=<1e-4 | 1:184 p=<1e-4 | 0:184 p=<1e-4 | 10:78 p=<1e-4 |
| NOTEARS, all rows, λ1=0.1, w=0.3 (default) | 0:173 p=<1e-4 | 3:156 p=<1e-4 | 0:164 p=<1e-4 | 4:126 p=<1e-4 | 10:94 p=<1e-4 | 2:138 p=<1e-4 | 0:140 p=<1e-4 | 0:180 p=<1e-4 | 0:173 p=<1e-4 | 9:74 p=<1e-4 |
| NOTEARS, all rows, λ1=0.3, w=0.1 (tuned) | 1:157 p=<1e-4 | 3:147 p=<1e-4 | 0:144 p=<1e-4 | 9:116 p=<1e-4 | 12:91 p=<1e-4 | 8:128 p=<1e-4 | 0:122 p=<1e-4 | 0:159 p=<1e-4 | 1:157 p=<1e-4 | 24:68 p=<1e-4 |
| GIES, known targets, BIC (default) | 0:19 p=<1e-4 | 8:37 p=<1e-4 | 0:9 p=0.0039 | 4:62 p=<1e-4 | 7:57 p=<1e-4 | 28:30 p=0.9 | 0:21 p=<1e-4 | 0:18 p=<1e-4 | — | — |
| GIES, known targets, 2×BIC (tuned) | 1:5 p=0.22 | 9:9 p=1 | 0:2 p=0.5 | 4:58 p=<1e-4 | 6:53 p=<1e-4 | 30:21 p=0.26 | 0:1 p=1 | 1:4 p=0.38 | — | — |
| IGSP, known targets, α=1/n, α_inv=0.05 (default) | 1:74 p=<1e-4 | 5:109 p=<1e-4 | 0:39 p=<1e-4 | 2:69 p=<1e-4 | 3:59 p=<1e-4 | 9:81 p=<1e-4 | 0:46 p=<1e-4 | 1:116 p=<1e-4 | — | — |
| IGSP, known targets, α=0.001, α_inv=0.05 (tuned) | 1:82 p=<1e-4 | 6:124 p=<1e-4 | 0:38 p=<1e-4 | 2:74 p=<1e-4 | 4:64 p=<1e-4 | 12:91 p=<1e-4 | 0:54 p=<1e-4 | 1:126 p=<1e-4 | — | — |
| UT-IGSP, regimes, targets withheld, α=1/n, α_inv=0.05 (default) | 1:62 p=<1e-4 | 4:115 p=<1e-4 | 0:26 p=<1e-4 | 4:79 p=<1e-4 | 5:61 p=<1e-4 | 7:99 p=<1e-4 | 0:46 p=<1e-4 | 1:115 p=<1e-4 | 1:62 p=<1e-4 | 39:38 p=1 |
| UT-IGSP, regimes, targets withheld, α=0.001, α_inv=0.05 (tuned) | 1:74 p=<1e-4 | 5:130 p=<1e-4 | 0:24 p=<1e-4 | 2:81 p=<1e-4 | 4:66 p=<1e-4 | 6:108 p=<1e-4 | 0:55 p=<1e-4 | 1:126 p=<1e-4 | 1:74 p=<1e-4 | 34:44 p=0.31 |
| GnIES, regimes, targets withheld, BIC (default = tuned) | 0:36 p=<1e-4 | 1:86 p=<1e-4 | 0:11 p=0.00098 | 0:57 p=<1e-4 | 2:54 p=<1e-4 | 0:99 p=<1e-4 | 0:23 p=<1e-4 | 0:148 p=<1e-4 | 0:36 p=<1e-4 | 5:38 p=<1e-4 |
| GnIES, all variables declared intervened, regimes, targets withheld, BIC (default) | 0:27 p=<1e-4 | 2:42 p=<1e-4 | 0:12 p=0.00049 | 0:46 p=<1e-4 | 2:48 p=<1e-4 | 1:34 p=<1e-4 | 0:23 p=<1e-4 | 0:152 p=<1e-4 | 0:27 p=<1e-4 | 2:39 p=<1e-4 |
| GnIES, all variables declared intervened, regimes, targets withheld, 2×BIC (declared in advance) | 0:10 p=0.002 | 1:24 p=<1e-4 | 0:6 p=0.031 | 0:37 p=<1e-4 | 2:37 p=<1e-4 | 1:20 p=<1e-4 | 0:5 p=0.062 | 1:150 p=<1e-4 | 0:10 p=0.002 | 2:36 p=<1e-4 |

a:b = datasets where only the baseline is exact : where only the reference is; exact two-sided McNemar p-value, not corrected for the number of comparisons. A failure counts as no recovery on either side.

### baselines_e1: McNemar on exact recovery against E4 pooled ×2, declared in advance (e4_n5: the truth is the only minimiser of its exact minimum)

| method | base | rows 100/33 | rows 1000/333 | 2 random targets | 1 random target | α=0.5 | α=2 | do | noise, hidden targets | do, hidden targets |
|---|---|---|---|---|---|---|---|---|---|---|
| PC, regime 0, α=0.05 (default = tuned) | 0:178 p=<1e-4 | 0:176 p=<1e-4 | 0:176 p=<1e-4 | 1:78 p=<1e-4 | 1:43 p=<1e-4 | 0:161 p=<1e-4 | 0:178 p=<1e-4 | 0:178 p=<1e-4 | — | — |
| PC, all rows, α=0.05 (default) | 0:176 p=<1e-4 | 0:171 p=<1e-4 | 0:175 p=<1e-4 | 1:78 p=<1e-4 | 1:43 p=<1e-4 | 0:157 p=<1e-4 | 0:177 p=<1e-4 | 0:175 p=<1e-4 | — | — |
| PC, all rows, α=0.01 (tuned) | 0:174 p=<1e-4 | 0:170 p=<1e-4 | 0:171 p=<1e-4 | 1:77 p=<1e-4 | 1:44 p=<1e-4 | 0:159 p=<1e-4 | 0:174 p=<1e-4 | 0:174 p=<1e-4 | — | — |
| GES, regime 0, BIC (default = tuned) | 0:175 p=<1e-4 | 0:172 p=<1e-4 | 0:170 p=<1e-4 | 1:75 p=<1e-4 | 1:40 p=<1e-4 | 0:158 p=<1e-4 | 0:175 p=<1e-4 | 0:175 p=<1e-4 | — | — |
| GES, all rows, BIC (default) | 0:170 p=<1e-4 | 0:164 p=<1e-4 | 0:167 p=<1e-4 | 1:71 p=<1e-4 | 1:38 p=<1e-4 | 0:152 p=<1e-4 | 0:174 p=<1e-4 | 0:174 p=<1e-4 | — | — |
| GES, all rows, 4×BIC (tuned) | 0:169 p=<1e-4 | 0:169 p=<1e-4 | 0:168 p=<1e-4 | 1:73 p=<1e-4 | 2:40 p=<1e-4 | 0:151 p=<1e-4 | 0:171 p=<1e-4 | 0:172 p=<1e-4 | — | — |
| NOTEARS, regime 0, λ1=0.1, w=0.3 (default) | 0:189 p=<1e-4 | 1:179 p=<1e-4 | 0:193 p=<1e-4 | 3:91 p=<1e-4 | 5:58 p=<1e-4 | 1:173 p=<1e-4 | 0:189 p=<1e-4 | 0:189 p=<1e-4 | — | — |
| NOTEARS, regime 0, λ1=0.01, w=0.3 (tuned) | 1:185 p=<1e-4 | 0:180 p=<1e-4 | 0:182 p=<1e-4 | 9:92 p=<1e-4 | 10:58 p=<1e-4 | 1:168 p=<1e-4 | 1:185 p=<1e-4 | 1:185 p=<1e-4 | — | — |
| NOTEARS, all rows, λ1=0.1, w=0.3 (default) | 1:174 p=<1e-4 | 3:166 p=<1e-4 | 0:164 p=<1e-4 | 8:85 p=<1e-4 | 15:56 p=<1e-4 | 1:165 p=<1e-4 | 1:140 p=<1e-4 | 0:181 p=<1e-4 | — | — |
| NOTEARS, all rows, λ1=0.3, w=0.1 (tuned) | 1:157 p=<1e-4 | 2:156 p=<1e-4 | 0:144 p=<1e-4 | 17:79 p=<1e-4 | 18:54 p=<1e-4 | 5:153 p=<1e-4 | 1:122 p=<1e-4 | 0:160 p=<1e-4 | — | — |
| GIES, known targets, BIC (default) | 0:19 p=<1e-4 | 0:39 p=<1e-4 | 0:9 p=0.0039 | 1:14 p=0.00098 | 0:7 p=0.016 | 1:31 p=<1e-4 | 0:20 p=<1e-4 | 0:19 p=<1e-4 | — | — |
| GIES, known targets, 2×BIC (tuned) | 0:4 p=0.12 | 0:10 p=0.002 | 0:2 p=0.5 | 1:10 p=0.012 | 0:4 p=0.12 | 1:20 p=<1e-4 | 0:0 p=1 | 0:4 p=0.12 | — | — |
| IGSP, known targets, α=1/n, α_inv=0.05 (default) | 1:74 p=<1e-4 | 3:117 p=<1e-4 | 0:39 p=<1e-4 | 10:32 p=0.00094 | 4:17 p=0.0072 | 3:103 p=<1e-4 | 1:46 p=<1e-4 | 0:116 p=<1e-4 | — | — |
| IGSP, known targets, α=0.001, α_inv=0.05 (tuned) | 0:81 p=<1e-4 | 2:130 p=<1e-4 | 0:38 p=<1e-4 | 10:37 p=<1e-4 | 4:21 p=0.00091 | 5:112 p=<1e-4 | 0:53 p=<1e-4 | 0:126 p=<1e-4 | — | — |
| UT-IGSP, regimes, targets withheld, α=1/n, α_inv=0.05 (default) | 1:62 p=<1e-4 | 2:123 p=<1e-4 | 0:26 p=<1e-4 | 8:38 p=<1e-4 | 4:17 p=0.0072 | 1:121 p=<1e-4 | 1:46 p=<1e-4 | 0:115 p=<1e-4 | — | — |
| UT-IGSP, regimes, targets withheld, α=0.001, α_inv=0.05 (tuned) | 1:74 p=<1e-4 | 3:138 p=<1e-4 | 0:24 p=<1e-4 | 8:42 p=<1e-4 | 4:23 p=0.00031 | 1:131 p=<1e-4 | 1:55 p=<1e-4 | 0:126 p=<1e-4 | — | — |
| GnIES, regimes, targets withheld, BIC (default = tuned) | 0:36 p=<1e-4 | 0:95 p=<1e-4 | 0:11 p=0.00098 | 9:21 p=0.043 | 3:12 p=0.035 | 0:127 p=<1e-4 | 0:22 p=<1e-4 | 0:149 p=<1e-4 | — | — |
| GnIES, all variables declared intervened, regimes, targets withheld, BIC (default) | 0:27 p=<1e-4 | 0:50 p=<1e-4 | 0:12 p=0.00049 | 35:36 p=1 | 31:34 p=0.8 | 4:65 p=<1e-4 | 0:22 p=<1e-4 | 0:153 p=<1e-4 | — | — |
| GnIES, all variables declared intervened, regimes, targets withheld, 2×BIC (declared in advance) | 1:11 p=0.0063 | 0:33 p=<1e-4 | 0:6 p=0.031 | 38:30 p=0.4 | 38:30 p=0.4 | 4:51 p=<1e-4 | 1:5 p=0.22 | 0:150 p=<1e-4 | — | — |

a:b = datasets where only the baseline is exact : where only the reference is; exact two-sided McNemar p-value, not corrected for the number of comparisons. A failure counts as no recovery on either side.
'—' also where the targets are hidden: pooled is declared for known targets only.

### baselines_e1: H7, the greedy search of GnIES against the exact minimum of the score it searches (share of exact recovery)

| price | row | base | rows 100/33 | rows 1000/333 | 2 random targets | 1 random target | α=0.5 | α=2 | do † | noise, hidden targets | do, hidden targets |
|---|---|---|---|---|---|---|---|---|---|---|---|
| BIC | GnIES, all variables declared intervened: greedy search | 0.860 | 0.710 | 0.940 | 0.485 | 0.300 | 0.605 | 0.885 | 0.230 | 0.860 | 0.230 |
| BIC | the score GnIES searches, each regime centred by its own mean: exact minimum | 0.905 | 0.795 | 0.965 | 0.620 | 0.480 | 0.695 | 0.900 | 0.915 | 0.905 | 0.380 |
| BIC | datasets on which the exact minimum of the score GnIES searches is tied | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| BIC | the paper's regime score, one intercept shared by the regimes: exact minimum | 0.910 | 0.810 | 0.965 | 0.640 | 0.470 | 0.700 | 0.905 | 0.905 | 0.910 | 0.390 |
| BIC | greedy : exact minimum of the same score | 0:9 p=0.0039 | 0:17 p=<1e-4 | 0:5 p=0.062 | 1:28 p=<1e-4 | 0:36 p=<1e-4 | 1:19 p=<1e-4 | 0:3 p=0.25 | 3:140 p=<1e-4 | 0:9 p=0.0039 | 0:30 p=<1e-4 |
| BIC | own means : shared intercept, exact minima | 1:2 p=1 | 5:8 p=0.58 | 0:0 p=1 | 1:5 p=0.22 | 3:1 p=0.62 | 1:2 p=1 | 0:1 p=1 | 2:0 p=0.5 | 1:2 p=1 | 3:5 p=0.73 |
| 2×BIC | GnIES, all variables declared intervened: greedy search | 0.945 | 0.795 | 0.970 | 0.530 | 0.355 | 0.675 | 0.975 | 0.245 | 0.945 | 0.245 |
| 2×BIC | the score GnIES searches, each regime centred by its own mean: exact minimum | 0.995 | 0.900 | 1.000 | 0.700 | 0.550 | 0.770 | 1.000 | 0.990 | 0.995 | 0.410 |
| 2×BIC | datasets on which the exact minimum of the score GnIES searches is tied | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2×BIC | the paper's regime score, one intercept shared by the regimes: exact minimum | 0.995 | 0.910 | 1.000 | 0.715 | 0.530 | 0.770 | 1.000 | 0.990 | 0.995 | 0.415 |
| 2×BIC | greedy : exact minimum of the same score | 0:10 p=0.002 | 0:21 p=<1e-4 | 0:6 p=0.031 | 0:34 p=<1e-4 | 0:39 p=<1e-4 | 1:20 p=<1e-4 | 0:5 p=0.062 | 1:150 p=<1e-4 | 0:10 p=0.002 | 0:33 p=<1e-4 |
| 2×BIC | own means : shared intercept, exact minima | 0:0 p=1 | 1:3 p=0.62 | 0:0 p=1 | 0:3 p=0.25 | 4:0 p=0.12 | 0:0 p=1 | 0:0 p=1 | 0:0 p=1 | 0:0 p=1 | 3:4 p=1 |

With every variable declared intervened GnIES searches the likelihood of the regimes centred by their own means, one noise variance per regime, at a price per edge of c times the BIC price ln(N)/2 (N all rows). Where every regime enters the fit of every node, the loss of the paper's regime score on the same centred rows is minus that score up to a constant, one for all graphs, at a common optimum of the inner fit of the coefficients and the noise variances. The package's inner fit with its default settings, at most 10 alternating steps from the pooled fit, may stop above the minimum, while the paper's runs to convergence; so the first two rows differ by GnIES's search as the package runs it: the greedy search over graphs together with the package's inner fit. A do regime with known targets leaves the fit of its target in the paper's score and stays in GnIES's: in the columns marked † (do), the designs with a do on known targets, the second row is the exact minimum of another likelihood than the one GnIES searches, and its comparison with the first sets two likelihoods against each other.
GnIES is right when its answer, a single DAG with every variable declared intervened, is the truth; a criterion when the truth is its unique minimiser. So an exact minimum that the truth shares with other graphs counts as no recovery, while the greedy answer, one graph, counts whenever it is the truth; the rows of ties count, per column, the datasets where the exact minimum of the score GnIES searches has more than one minimiser, over the runs that finished. A failure counts as no recovery and is counted in brackets.
a:b = datasets where only the first row is right : where only the second is; exact two-sided McNemar p-value, not corrected for the number of comparisons.
Criteria (e1): 'regime, own shift', 'regime', 'regime, own shift + γ=ln(m)/2', 'regime + γ=ln(m)/2'.

### baselines_e1: failures and timeouts (variant, cause, count)

| variant | cause | count |
|---|---|---|
| none |  | 0 |

### baselines_e1: not run, the design is refused (variant, reason, count)

| variant | cause | count |
|---|---|---|
| GIES, known targets, BIC (default) | the targets are hidden | 400 |
| GIES, known targets, 2×BIC (tuned) | the targets are hidden | 400 |
| IGSP, known targets, α=1/n, α_inv=0.05 (default) | the targets are hidden | 400 |
| IGSP, known targets, α=0.001, α_inv=0.05 (tuned) | the targets are hidden | 400 |

### baselines_e3_n8: (a) the answer is the true DAG (share of datasets)

| method | 8 nodes | 8 nodes, hidden targets |
|---|---|---|
| PC, regime 0, α=0.05 (default) | 0.010 | 0.010 |
| PC, regime 0, α=0.1 (tuned) | 0.010 | 0.010 |
| PC, all rows, α=0.05 (default = tuned) | 0.010 | 0.010 |
| GES, regime 0, BIC (default) | 0.020 | 0.020 |
| GES, regime 0, 2×BIC (tuned) | 0.030 | 0.030 |
| GES, all rows, BIC (default = tuned) | 0.020 | 0.020 |
| NOTEARS, regime 0, λ1=0.1, w=0.3 (default) | 0.000 | 0.000 |
| NOTEARS, regime 0, λ1=0.3, w=0.1, cycles cut (tuned) | 0.000 | 0.000 |
| NOTEARS, all rows, λ1=0.1, w=0.3 (default) | 0.000 | 0.000 |
| NOTEARS, all rows, λ1=0.3, w=0.1, cycles cut (tuned) | 0.000 | 0.000 |
| GIES, known targets, BIC (default) | 0.750 | — |
| GIES, known targets, 2×BIC (tuned) | 0.790 | — |
| IGSP, known targets, α=1/n, α_inv=0.05 (default = tuned) | 0.170 | — |
| UT-IGSP, regimes, targets withheld, α=1/n, α_inv=0.05 (default) | 0.180 | 0.180 |
| UT-IGSP, regimes, targets withheld, α=1/n, α_inv=0.01 (tuned) | 0.220 | 0.220 |
| GnIES, regimes, targets withheld, BIC (default = tuned) | 0.470 | 0.470 |
| GnIES, all variables declared intervened, regimes, targets withheld, BIC (default) | 0.580 | 0.580 |
| GnIES, all variables declared intervened, regimes, targets withheld, 2×BIC (declared in advance) | 0.660 | 0.660 |
| E4 pooled ×2 (declared in advance), exact minimum: the truth is its only minimiser | 0.990 | 0.060 |
| E4 pooled ×1 (the plain BIC price, the default of the established methods), exact minimum: the truth is its only minimiser | 0.860 | 0.030 |
| E4 pooled ×c* (c* = 2 with known targets, 1 with hidden targets, chosen on e4tune_n8, the datasets on which the established methods were tuned), exact minimum: the truth is its only minimiser | 0.990 | 0.030 |
| E4 regime ×2 (declared in advance), exact minimum: the truth is its only minimiser | 0.970 | 0.970 |
| E4 regime ×1 (the plain BIC price, the default of the established methods), exact minimum: the truth is its only minimiser | 0.830 | 0.830 |
| E4 regime ×c* (c* = 2 with known targets, 2 with hidden targets, chosen on e4tune_n8, the datasets on which the established methods were tuned), exact minimum: the truth is its only minimiser | 0.970 | 0.970 |
| MH uniform final choice (e3p_n8_known, pooled + γ=ln(m)/2; e3p_n8_hidden, regime + γ=ln(m)/2): the graphs that tie its lowest loss are one, the truth | 0.990 | 0.960 |

'—': the method does not take this design (the targets are hidden).
The answer of a method is the class it stands for under its own notion of equivalence and its own targets, given or estimated (a DAG of IGSP or UT-IGSP stands for its class); NOTEARS, which has no notion of equivalence, answers its DAG. The answer counts only when it has no undirected edge and equals the truth.
A share of successes counts a failure or timeout as no success, [k failed] their number. Other cells are means over the runs that finished, [k] their number when it is smaller.
E4: the part e4_n8 of experiment 4 on the same datasets, paired by the design of the condition, the index and the digest; c* by the rule that tunes the established methods, on e4tune_n8.
MH uniform: its final choice in the second version of experiment 3 on the declared criteria, on the same datasets (checked by digest). It recovers the truth when the evaluated graphs that tie its lowest loss are one graph and that graph is the truth; its distance is the mean over the tied graphs.

### baselines_e3_n8: (a) structural Hamming distance between the answer and the true DAG, mean

| method | 8 nodes | 8 nodes, hidden targets |
|---|---|---|
| PC, regime 0, α=0.05 (default) | 8.75 | 8.75 |
| PC, regime 0, α=0.1 (tuned) | 8.68 | 8.68 |
| PC, all rows, α=0.05 (default = tuned) | 7.61 | 7.61 |
| GES, regime 0, BIC (default) | 7.41 | 7.41 |
| GES, regime 0, 2×BIC (tuned) | 7.87 | 7.87 |
| GES, all rows, BIC (default = tuned) | 6.99 | 6.99 |
| NOTEARS, regime 0, λ1=0.1, w=0.3 (default) | 10.10 | 10.10 |
| NOTEARS, regime 0, λ1=0.3, w=0.1, cycles cut (tuned) | 9.58 | 9.58 |
| NOTEARS, all rows, λ1=0.1, w=0.3 (default) | 8.69 | 8.69 |
| NOTEARS, all rows, λ1=0.3, w=0.1, cycles cut (tuned) | 8.73 | 8.73 |
| GIES, known targets, BIC (default) | 0.83 | — |
| GIES, known targets, 2×BIC (tuned) | 0.88 | — |
| IGSP, known targets, α=1/n, α_inv=0.05 (default = tuned) | 4.26 | — |
| UT-IGSP, regimes, targets withheld, α=1/n, α_inv=0.05 (default) | 4.53 | 4.53 |
| UT-IGSP, regimes, targets withheld, α=1/n, α_inv=0.01 (tuned) | 4.56 | 4.56 |
| GnIES, regimes, targets withheld, BIC (default = tuned) | 1.18 | 1.18 |
| GnIES, all variables declared intervened, regimes, targets withheld, BIC (default) | 2.19 | 2.19 |
| GnIES, all variables declared intervened, regimes, targets withheld, 2×BIC (declared in advance) | 2.31 | 2.31 |
| E4 pooled ×2 (declared in advance), exact minimum: mean over the listed minimisers (at most 1024) | 0.01 | 2.22 |
| E4 pooled ×1 (the plain BIC price, the default of the established methods), exact minimum: mean over the listed minimisers (at most 1024) | 0.14 | 2.11 |
| E4 pooled ×c* (c* = 2 with known targets, 1 with hidden targets, chosen on e4tune_n8, the datasets on which the established methods were tuned), exact minimum: mean over the listed minimisers (at most 1024) | 0.01 | 2.11 |
| E4 regime ×2 (declared in advance), exact minimum: mean over the listed minimisers (at most 1024) | 0.03 | 0.03 |
| E4 regime ×1 (the plain BIC price, the default of the established methods), exact minimum: mean over the listed minimisers (at most 1024) | 0.18 | 0.18 |
| E4 regime ×c* (c* = 2 with known targets, 2 with hidden targets, chosen on e4tune_n8, the datasets on which the established methods were tuned), exact minimum: mean over the listed minimisers (at most 1024) | 0.03 | 0.03 |
| MH uniform final choice (e3p_n8_known, pooled + γ=ln(m)/2; e3p_n8_hidden, regime + γ=ln(m)/2): mean over the graphs that tie its lowest loss | 0.01 | 0.05 |

Zero exactly when the answer is the true DAG; an undirected edge of the answer counts as one difference.
A share of successes counts a failure or timeout as no success, [k failed] their number. Other cells are means over the runs that finished, [k] their number when it is smaller.
E4: the part e4_n8 of experiment 4 on the same datasets, paired by the design of the condition, the index and the digest; c* by the rule that tunes the established methods, on e4tune_n8.
MH uniform: its final choice in the second version of experiment 3 on the declared criteria, on the same datasets (checked by digest). It recovers the truth when the evaluated graphs that tie its lowest loss are one graph and that graph is the truth; its distance is the mean over the tied graphs.

### baselines_e3_n8: the returned DAG as it is equals the truth (share; methods that return one member of a class)

| method | 8 nodes | 8 nodes, hidden targets |
|---|---|---|
| IGSP, known targets, α=1/n, α_inv=0.05 (default = tuned) | 0.170 | — |
| UT-IGSP, regimes, targets withheld, α=1/n, α_inv=0.05 (default) | 0.180 | 0.180 |
| UT-IGSP, regimes, targets withheld, α=1/n, α_inv=0.01 (tuned) | 0.220 | 0.220 |

Credits a returned DAG that happens to be the truth even when its class has undirected edges; the comparisons use (a).
A share of successes counts a failure or timeout as no success, [k failed] their number. Other cells are means over the runs that finished, [k] their number when it is smaller.

### baselines_e3_n8: (b) the truth belongs to the returned class (share)

| method | class | 8 nodes | 8 nodes, hidden targets |
|---|---|---|---|
| PC, regime 0, α=0.05 (default) | Markov | 0.050 | 0.050 |
| PC, regime 0, α=0.1 (tuned) | Markov | 0.060 | 0.060 |
| PC, all rows, α=0.05 (default = tuned) | Markov | 0.070 | 0.070 |
| GES, regime 0, BIC (default) | Markov | 0.260 | 0.260 |
| GES, regime 0, 2×BIC (tuned) | Markov | 0.260 | 0.260 |
| GES, all rows, BIC (default = tuned) | Markov | 0.350 | 0.350 |
| NOTEARS, regime 0, λ1=0.1, w=0.3 (default) | Markov | 0.000 | 0.000 |
| NOTEARS, regime 0, λ1=0.3, w=0.1, cycles cut (tuned) | Markov | 0.010 | 0.010 |
| NOTEARS, all rows, λ1=0.1, w=0.3 (default) | Markov | 0.000 | 0.000 |
| NOTEARS, all rows, λ1=0.3, w=0.1, cycles cut (tuned) | Markov | 0.010 | 0.010 |
| GIES, known targets, BIC (default) | targets of each regime | 0.750 | — |
| GIES, known targets, 2×BIC (tuned) | targets of each regime | 0.790 | — |
| IGSP, known targets, α=1/n, α_inv=0.05 (default = tuned) | targets of each regime | 0.170 | — |
| UT-IGSP, regimes, targets withheld, α=1/n, α_inv=0.05 (default) | targets of each regime | 0.200 | 0.200 |
| UT-IGSP, regimes, targets withheld, α=1/n, α_inv=0.01 (tuned) | targets of each regime | 0.230 | 0.230 |
| GnIES, regimes, targets withheld, BIC (default = tuned) | intervened variables | 0.660 | 0.660 |
| GnIES, all variables declared intervened, regimes, targets withheld, BIC (default) | intervened variables | 0.580 | 0.580 |
| GnIES, all variables declared intervened, regimes, targets withheld, 2×BIC (declared in advance) | intervened variables | 0.660 | 0.660 |
| E4 pooled ×2 (declared in advance), exact minimum: the truth is among its minimisers | minimisers | 0.990 | 0.620 |
| E4 pooled ×1 (the plain BIC price, the default of the established methods), exact minimum: the truth is among its minimisers | minimisers | 0.860 | 0.630 |
| E4 pooled ×c* (c* = 2 with known targets, 1 with hidden targets, chosen on e4tune_n8, the datasets on which the established methods were tuned), exact minimum: the truth is among its minimisers | minimisers | 0.990 | 0.630 |
| E4 regime ×2 (declared in advance), exact minimum: the truth is among its minimisers | minimisers | 0.970 | 0.970 |
| E4 regime ×1 (the plain BIC price, the default of the established methods), exact minimum: the truth is among its minimisers | minimisers | 0.830 | 0.830 |
| E4 regime ×c* (c* = 2 with known targets, 2 with hidden targets, chosen on e4tune_n8, the datasets on which the established methods were tuned), exact minimum: the truth is among its minimisers | minimisers | 0.970 | 0.970 |

The class of a baseline is that of its notion of equivalence (the column 'class'), under the targets the method used, given or estimated.
A share of successes counts a failure or timeout as no success, [k failed] their number. Other cells are means over the runs that finished, [k] their number when it is smaller.
E4: the part e4_n8 of experiment 4 on the same datasets, paired by the design of the condition, the index and the digest; c* by the rule that tunes the established methods, on e4tune_n8.

### baselines_e3_n8: the returned class is the class of the truth under the true targets (share)

| method | class | 8 nodes | 8 nodes, hidden targets |
|---|---|---|---|
| PC, regime 0, α=0.05 (default) | Markov | 0.050 | 0.050 |
| PC, regime 0, α=0.1 (tuned) | Markov | 0.060 | 0.060 |
| PC, all rows, α=0.05 (default = tuned) | Markov | 0.070 | 0.070 |
| GES, regime 0, BIC (default) | Markov | 0.260 | 0.260 |
| GES, regime 0, 2×BIC (tuned) | Markov | 0.260 | 0.260 |
| GES, all rows, BIC (default = tuned) | Markov | 0.350 | 0.350 |
| NOTEARS, regime 0, λ1=0.1, w=0.3 (default) | Markov | 0.000 | 0.000 |
| NOTEARS, regime 0, λ1=0.3, w=0.1, cycles cut (tuned) | Markov | 0.010 | 0.010 |
| NOTEARS, all rows, λ1=0.1, w=0.3 (default) | Markov | 0.000 | 0.000 |
| NOTEARS, all rows, λ1=0.3, w=0.1, cycles cut (tuned) | Markov | 0.010 | 0.010 |
| GIES, known targets, BIC (default) | targets of each regime | 0.750 | — |
| GIES, known targets, 2×BIC (tuned) | targets of each regime | 0.790 | — |
| IGSP, known targets, α=1/n, α_inv=0.05 (default = tuned) | targets of each regime | 0.170 | — |
| UT-IGSP, regimes, targets withheld, α=1/n, α_inv=0.05 (default) | targets of each regime | 0.180 | 0.180 |
| UT-IGSP, regimes, targets withheld, α=1/n, α_inv=0.01 (tuned) | targets of each regime | 0.220 | 0.220 |
| GnIES, regimes, targets withheld, BIC (default = tuned) | intervened variables | 0.470 | 0.470 |
| GnIES, all variables declared intervened, regimes, targets withheld, BIC (default) | intervened variables | 0.580 | 0.580 |
| GnIES, all variables declared intervened, regimes, targets withheld, 2×BIC (declared in advance) | intervened variables | 0.660 | 0.660 |

Differs from (b) only for methods that estimate the targets (UT-IGSP, GnIES) or declare every variable intervened: here the class must also be the one that the true targets define.
A share of successes counts a failure or timeout as no success, [k failed] their number. Other cells are means over the runs that finished, [k] their number when it is smaller.

### baselines_e3_n8: (c) structural Hamming distance between the returned class and the class of the truth (essential graphs), mean

| method | class | 8 nodes | 8 nodes, hidden targets |
|---|---|---|---|
| PC, regime 0, α=0.05 (default) | Markov | 7.99 | 7.99 |
| PC, regime 0, α=0.1 (tuned) | Markov | 8.14 | 8.14 |
| PC, all rows, α=0.05 (default = tuned) | Markov | 7.26 | 7.26 |
| GES, regime 0, BIC (default) | Markov | 6.78 | 6.78 |
| GES, regime 0, 2×BIC (tuned) | Markov | 7.12 | 7.12 |
| GES, all rows, BIC (default = tuned) | Markov | 6.17 | 6.17 |
| NOTEARS, regime 0, λ1=0.1, w=0.3 (default) | Markov | 11.09 | 11.09 |
| NOTEARS, regime 0, λ1=0.3, w=0.1, cycles cut (tuned) | Markov | 10.45 | 10.45 |
| NOTEARS, all rows, λ1=0.1, w=0.3 (default) | Markov | 9.98 | 9.98 |
| NOTEARS, all rows, λ1=0.3, w=0.1, cycles cut (tuned) | Markov | 9.69 | 9.69 |
| GIES, known targets, BIC (default) | targets of each regime | 0.83 | — |
| GIES, known targets, 2×BIC (tuned) | targets of each regime | 0.88 | — |
| IGSP, known targets, α=1/n, α_inv=0.05 (default = tuned) | targets of each regime | 4.26 | — |
| UT-IGSP, regimes, targets withheld, α=1/n, α_inv=0.05 (default) | targets of each regime | 4.53 | 4.53 |
| UT-IGSP, regimes, targets withheld, α=1/n, α_inv=0.01 (tuned) | targets of each regime | 4.56 | 4.56 |
| GnIES, regimes, targets withheld, BIC (default = tuned) | intervened variables | 1.18 | 1.18 |
| GnIES, all variables declared intervened, regimes, targets withheld, BIC (default) | intervened variables | 2.19 | 2.19 |
| GnIES, all variables declared intervened, regimes, targets withheld, 2×BIC (declared in advance) | intervened variables | 2.31 | 2.31 |

A share of successes counts a failure or timeout as no success, [k failed] their number. Other cells are means over the runs that finished, [k] their number when it is smaller.

### baselines_e3_n8: (c) structural Hamming distance between DAGs, mean (methods that return a DAG)

| method | 8 nodes | 8 nodes, hidden targets |
|---|---|---|
| NOTEARS, regime 0, λ1=0.1, w=0.3 (default) | 10.10 | 10.10 |
| NOTEARS, regime 0, λ1=0.3, w=0.1, cycles cut (tuned) | 9.58 | 9.58 |
| NOTEARS, all rows, λ1=0.1, w=0.3 (default) | 8.69 | 8.69 |
| NOTEARS, all rows, λ1=0.3, w=0.1, cycles cut (tuned) | 8.73 | 8.73 |
| IGSP, known targets, α=1/n, α_inv=0.05 (default = tuned) | 4.26 | — |
| UT-IGSP, regimes, targets withheld, α=1/n, α_inv=0.05 (default) | 4.53 | 4.53 |
| UT-IGSP, regimes, targets withheld, α=1/n, α_inv=0.01 (tuned) | 4.55 | 4.55 |
| E4 pooled ×2 (declared in advance), exact minimum: mean over the listed minimisers (at most 1024) | 0.01 | 2.22 |
| E4 pooled ×1 (the plain BIC price, the default of the established methods), exact minimum: mean over the listed minimisers (at most 1024) | 0.14 | 2.11 |
| E4 pooled ×c* (c* = 2 with known targets, 1 with hidden targets, chosen on e4tune_n8, the datasets on which the established methods were tuned), exact minimum: mean over the listed minimisers (at most 1024) | 0.01 | 2.11 |
| E4 regime ×2 (declared in advance), exact minimum: mean over the listed minimisers (at most 1024) | 0.03 | 0.03 |
| E4 regime ×1 (the plain BIC price, the default of the established methods), exact minimum: mean over the listed minimisers (at most 1024) | 0.18 | 0.18 |
| E4 regime ×c* (c* = 2 with known targets, 2 with hidden targets, chosen on e4tune_n8, the datasets on which the established methods were tuned), exact minimum: mean over the listed minimisers (at most 1024) | 0.03 | 0.03 |
| MH uniform final choice (e3p_n8_known, pooled + γ=ln(m)/2; e3p_n8_hidden, regime + γ=ln(m)/2): mean over the graphs that tie its lowest loss | 0.01 | 0.05 |

A share of successes counts a failure or timeout as no success, [k failed] their number. Other cells are means over the runs that finished, [k] their number when it is smaller.
E4: the part e4_n8 of experiment 4 on the same datasets, paired by the design of the condition, the index and the digest; c* by the rule that tunes the established methods, on e4tune_n8.
MH uniform: its final choice in the second version of experiment 3 on the declared criteria, on the same datasets (checked by digest). It recovers the truth when the evaluated graphs that tie its lowest loss are one graph and that graph is the truth; its distance is the mean over the tied graphs.

### baselines_e3_n8: (d) skeleton precision / recall, means

| method | 8 nodes | 8 nodes, hidden targets |
|---|---|---|
| PC, regime 0, α=0.05 (default) | 0.92 / 0.67 | 0.92 / 0.67 |
| PC, regime 0, α=0.1 (tuned) | 0.92 / 0.69 | 0.92 / 0.69 |
| PC, all rows, α=0.05 (default = tuned) | 0.95 / 0.78 | 0.95 / 0.78 |
| GES, regime 0, BIC (default) | 0.84 / 0.91 | 0.84 / 0.91 |
| GES, regime 0, 2×BIC (tuned) | 0.85 / 0.87 | 0.85 / 0.87 |
| GES, all rows, BIC (default = tuned) | 0.87 / 0.94 | 0.87 / 0.94 |
| NOTEARS, regime 0, λ1=0.1, w=0.3 (default) | 0.84 / 0.58 | 0.84 / 0.58 |
| NOTEARS, regime 0, λ1=0.3, w=0.1, cycles cut (tuned) | 0.87 / 0.56 | 0.87 / 0.56 |
| NOTEARS, all rows, λ1=0.1, w=0.3 (default) | 0.89 / 0.64 | 0.89 / 0.64 |
| NOTEARS, all rows, λ1=0.3, w=0.1, cycles cut (tuned) | 0.89 / 0.59 | 0.89 / 0.59 |
| GIES, known targets, BIC (default) | 0.97 / 0.99 | — |
| GIES, known targets, 2×BIC (tuned) | 0.98 / 0.98 | — |
| IGSP, known targets, α=1/n, α_inv=0.05 (default = tuned) | 0.91 / 0.89 | — |
| UT-IGSP, regimes, targets withheld, α=1/n, α_inv=0.05 (default) | 0.91 / 0.88 | 0.91 / 0.88 |
| UT-IGSP, regimes, targets withheld, α=1/n, α_inv=0.01 (tuned) | 0.91 / 0.88 | 0.91 / 0.88 |
| GnIES, regimes, targets withheld, BIC (default = tuned) | 0.97 / 0.99 | 0.97 / 0.99 |
| GnIES, all variables declared intervened, regimes, targets withheld, BIC (default) | 0.94 / 0.97 | 0.94 / 0.97 |
| GnIES, all variables declared intervened, regimes, targets withheld, 2×BIC (declared in advance) | 0.94 / 0.96 | 0.94 / 0.96 |
| E4 pooled ×2 (declared in advance), exact minimum: means over the listed minimisers (at most 1024) | 1.00 / 1.00 | 0.99 / 0.96 |
| E4 pooled ×1 (the plain BIC price, the default of the established methods), exact minimum: means over the listed minimisers (at most 1024) | 0.99 / 1.00 | 0.98 / 0.97 |
| E4 pooled ×c* (c* = 2 with known targets, 1 with hidden targets, chosen on e4tune_n8, the datasets on which the established methods were tuned), exact minimum: means over the listed minimisers (at most 1024) | 1.00 / 1.00 | 0.98 / 0.97 |
| E4 regime ×2 (declared in advance), exact minimum: means over the listed minimisers (at most 1024) | 1.00 / 1.00 | 1.00 / 1.00 |
| E4 regime ×1 (the plain BIC price, the default of the established methods), exact minimum: means over the listed minimisers (at most 1024) | 0.99 / 1.00 | 0.99 / 1.00 |
| E4 regime ×c* (c* = 2 with known targets, 2 with hidden targets, chosen on e4tune_n8, the datasets on which the established methods were tuned), exact minimum: means over the listed minimisers (at most 1024) | 1.00 / 1.00 | 1.00 / 1.00 |
| MH uniform final choice (e3p_n8_known, pooled + γ=ln(m)/2; e3p_n8_hidden, regime + γ=ln(m)/2): the first of the graphs that tie its lowest loss | 1.00 / 1.00 | 1.00 / 1.00 |

A share of successes counts a failure or timeout as no success, [k failed] their number. Other cells are means over the runs that finished, [k] their number when it is smaller.
E4: the part e4_n8 of experiment 4 on the same datasets, paired by the design of the condition, the index and the digest; c* by the rule that tunes the established methods, on e4tune_n8.
MH uniform: its final choice in the second version of experiment 3 on the declared criteria, on the same datasets (checked by digest). It recovers the truth when the evaluated graphs that tie its lowest loss are one graph and that graph is the truth; its distance is the mean over the tied graphs.
MH uniform: precision and recall of the first, in the order of evaluation, of the graphs that tie its lowest loss.

### baselines_e3_n8: directed edges of the answer: precision / recall, means (an undirected edge counts as no direction)

| method | 8 nodes | 8 nodes, hidden targets |
|---|---|---|
| PC, regime 0, α=0.05 (default) | 0.67 / 0.34 | 0.67 / 0.34 |
| PC, regime 0, α=0.1 (tuned) | 0.67 / 0.35 | 0.67 / 0.35 |
| PC, all rows, α=0.05 (default = tuned) | 0.68 / 0.42 | 0.68 / 0.42 |
| GES, regime 0, BIC (default) | 0.67 / 0.59 | 0.67 / 0.59 |
| GES, regime 0, 2×BIC (tuned) | 0.65 / 0.53 | 0.65 / 0.53 |
| GES, all rows, BIC (default = tuned) | 0.71 / 0.60 | 0.71 / 0.60 |
| NOTEARS, regime 0, λ1=0.1, w=0.3 (default) | 0.40 / 0.27 | 0.40 / 0.27 |
| NOTEARS, regime 0, λ1=0.3, w=0.1, cycles cut (tuned) | 0.45 / 0.29 | 0.45 / 0.29 |
| NOTEARS, all rows, λ1=0.1, w=0.3 (default) | 0.50 / 0.36 | 0.50 / 0.36 |
| NOTEARS, all rows, λ1=0.3, w=0.1, cycles cut (tuned) | 0.54 / 0.36 | 0.54 / 0.36 |
| GIES, known targets, BIC (default) | 0.95 / 0.97 | — |
| GIES, known targets, 2×BIC (tuned) | 0.95 / 0.96 | — |
| IGSP, known targets, α=1/n, α_inv=0.05 (default = tuned) | 0.77 / 0.75 | — |
| UT-IGSP, regimes, targets withheld, α=1/n, α_inv=0.05 (default) | 0.77 / 0.74 | 0.77 / 0.74 |
| UT-IGSP, regimes, targets withheld, α=1/n, α_inv=0.01 (tuned) | 0.76 / 0.73 | 0.76 / 0.73 |
| GnIES, regimes, targets withheld, BIC (default = tuned) | 0.94 / 0.94 | 0.94 / 0.94 |
| GnIES, all variables declared intervened, regimes, targets withheld, BIC (default) | 0.88 / 0.91 | 0.88 / 0.91 |
| GnIES, all variables declared intervened, regimes, targets withheld, 2×BIC (declared in advance) | 0.88 / 0.89 | 0.88 / 0.89 |
| E4 pooled ×2 (declared in advance), exact minimum: means over the listed minimisers (at most 1024) | 1.00 / 1.00 | 0.86 / 0.84 |
| E4 pooled ×1 (the plain BIC price, the default of the established methods), exact minimum: means over the listed minimisers (at most 1024) | 0.99 / 1.00 | 0.85 / 0.85 |
| E4 pooled ×c* (c* = 2 with known targets, 1 with hidden targets, chosen on e4tune_n8, the datasets on which the established methods were tuned), exact minimum: means over the listed minimisers (at most 1024) | 1.00 / 1.00 | 0.85 / 0.85 |
| E4 regime ×2 (declared in advance), exact minimum: means over the listed minimisers (at most 1024) | 1.00 / 1.00 | 1.00 / 1.00 |
| E4 regime ×1 (the plain BIC price, the default of the established methods), exact minimum: means over the listed minimisers (at most 1024) | 0.99 / 1.00 | 0.99 / 1.00 |
| E4 regime ×c* (c* = 2 with known targets, 2 with hidden targets, chosen on e4tune_n8, the datasets on which the established methods were tuned), exact minimum: means over the listed minimisers (at most 1024) | 1.00 / 1.00 | 1.00 / 1.00 |
| MH uniform final choice (e3p_n8_known, pooled + γ=ln(m)/2; e3p_n8_hidden, regime + γ=ln(m)/2): the first of the graphs that tie its lowest loss | 1.00 / 1.00 | 1.00 / 1.00 |

A share of successes counts a failure or timeout as no success, [k failed] their number. Other cells are means over the runs that finished, [k] their number when it is smaller.
E4: the part e4_n8 of experiment 4 on the same datasets, paired by the design of the condition, the index and the digest; c* by the rule that tunes the established methods, on e4tune_n8.
MH uniform: its final choice in the second version of experiment 3 on the declared criteria, on the same datasets (checked by digest). It recovers the truth when the evaluated graphs that tie its lowest loss are one graph and that graph is the truth; its distance is the mean over the tied graphs.
MH uniform: precision and recall of the first, in the order of evaluation, of the graphs that tie its lowest loss.

### baselines_e3_n8: intervened variables estimated: precision / recall, means

| method | 8 nodes | 8 nodes, hidden targets |
|---|---|---|
| UT-IGSP, regimes, targets withheld, α=1/n, α_inv=0.05 (default) | 1.00 / 0.99 | 1.00 / 0.99 |
| UT-IGSP, regimes, targets withheld, α=1/n, α_inv=0.01 (tuned) | 1.00 / 0.97 | 1.00 / 0.97 |
| GnIES, regimes, targets withheld, BIC (default = tuned) | 1.00 / 0.67 | 1.00 / 0.67 |

A share of successes counts a failure or timeout as no success, [k failed] their number. Other cells are means over the runs that finished, [k] their number when it is smaller.

### baselines_e3_n8: intervened variables estimated exactly (share)

| method | 8 nodes | 8 nodes, hidden targets |
|---|---|---|
| UT-IGSP, regimes, targets withheld, α=1/n, α_inv=0.05 (default) | 0.920 | 0.920 |
| UT-IGSP, regimes, targets withheld, α=1/n, α_inv=0.01 (tuned) | 0.750 | 0.750 |
| GnIES, regimes, targets withheld, BIC (default = tuned) | 0.010 | 0.010 |

A share of successes counts a failure or timeout as no success, [k failed] their number. Other cells are means over the runs that finished, [k] their number when it is smaller.

### baselines_e3_n8: the returned graph is the essential graph of some DAG (share of the runs that returned a graph)

| method | class | 8 nodes | 8 nodes, hidden targets |
|---|---|---|---|
| PC, regime 0, α=0.05 (default) | Markov | 0.940 | 0.940 |
| PC, regime 0, α=0.1 (tuned) | Markov | 0.950 | 0.950 |
| PC, all rows, α=0.05 (default = tuned) | Markov | 0.880 | 0.880 |
| GES, regime 0, BIC (default) | Markov | 1.000 | 1.000 |
| GES, regime 0, 2×BIC (tuned) | Markov | 1.000 | 1.000 |
| GES, all rows, BIC (default = tuned) | Markov | 1.000 | 1.000 |
| GIES, known targets, BIC (default) | targets of each regime | 1.000 | — |
| GIES, known targets, 2×BIC (tuned) | targets of each regime | 1.000 | — |
| GnIES, regimes, targets withheld, BIC (default = tuned) | intervened variables | 1.000 | 1.000 |
| GnIES, all variables declared intervened, regimes, targets withheld, BIC (default) | intervened variables | 1.000 | 1.000 |
| GnIES, all variables declared intervened, regimes, targets withheld, 2×BIC (declared in advance) | intervened variables | 1.000 | 1.000 |

Checked by a consistent extension (Dor and Tarsi 1992) whose essential graph must be the returned graph; a returned DAG is always valid.
A failure or timeout returns no graph: unlike a share of successes, this share leaves it out, [k] the runs that returned a graph when they are fewer than the datasets.
A share of successes counts a failure or timeout as no success, [k failed] their number. Other cells are means over the runs that finished, [k] their number when it is smaller.

### baselines_e3_n8: adjacencies in the output, mean

| method | 8 nodes | 8 nodes, hidden targets |
|---|---|---|
| PC, regime 0, α=0.05 (default) | 8.26 | 8.26 |
| PC, regime 0, α=0.1 (tuned) | 8.64 | 8.64 |
| PC, all rows, α=0.05 (default = tuned) | 9.55 | 9.55 |
| GES, regime 0, BIC (default) | 13.11 | 13.11 |
| GES, regime 0, 2×BIC (tuned) | 12.35 | 12.35 |
| GES, all rows, BIC (default = tuned) | 13.14 | 13.14 |
| NOTEARS, regime 0, λ1=0.1, w=0.3 (default) | 7.96 | 7.96 |
| NOTEARS, regime 0, λ1=0.3, w=0.1, cycles cut (tuned) | 7.34 | 7.34 |
| NOTEARS, all rows, λ1=0.1, w=0.3 (default) | 8.28 | 8.28 |
| NOTEARS, all rows, λ1=0.3, w=0.1, cycles cut (tuned) | 7.69 | 7.69 |
| GIES, known targets, BIC (default) | 12.08 | — |
| GIES, known targets, 2×BIC (tuned) | 11.94 | — |
| IGSP, known targets, α=1/n, α_inv=0.05 (default = tuned) | 11.60 | — |
| UT-IGSP, regimes, targets withheld, α=1/n, α_inv=0.05 (default) | 11.53 | 11.53 |
| UT-IGSP, regimes, targets withheld, α=1/n, α_inv=0.01 (tuned) | 11.44 | 11.44 |
| GnIES, regimes, targets withheld, BIC (default = tuned) | 12.16 | 12.16 |
| GnIES, all variables declared intervened, regimes, targets withheld, BIC (default) | 12.46 | 12.46 |
| GnIES, all variables declared intervened, regimes, targets withheld, 2×BIC (declared in advance) | 12.28 | 12.28 |
| E4 pooled ×2 (declared in advance), exact minimum: mean over the listed minimisers (at most 1024) | 11.88 | 11.49 |
| E4 pooled ×1 (the plain BIC price, the default of the established methods), exact minimum: mean over the listed minimisers (at most 1024) | 12.01 | 11.77 |
| E4 pooled ×c* (c* = 2 with known targets, 1 with hidden targets, chosen on e4tune_n8, the datasets on which the established methods were tuned), exact minimum: mean over the listed minimisers (at most 1024) | 11.88 | 11.77 |
| E4 regime ×2 (declared in advance), exact minimum: mean over the listed minimisers (at most 1024) | 11.88 | 11.88 |
| E4 regime ×1 (the plain BIC price, the default of the established methods), exact minimum: mean over the listed minimisers (at most 1024) | 12.03 | 12.03 |
| E4 regime ×c* (c* = 2 with known targets, 2 with hidden targets, chosen on e4tune_n8, the datasets on which the established methods were tuned), exact minimum: mean over the listed minimisers (at most 1024) | 11.88 | 11.88 |

A share of successes counts a failure or timeout as no success, [k failed] their number. Other cells are means over the runs that finished, [k] their number when it is smaller.
E4: the part e4_n8 of experiment 4 on the same datasets, paired by the design of the condition, the index and the digest; c* by the rule that tunes the established methods, on e4tune_n8.

### baselines_e3_n8: undirected edges of the returned class, mean

| method | 8 nodes | 8 nodes, hidden targets |
|---|---|---|
| PC, regime 0, α=0.05 (default) | 2.57 | 2.57 |
| PC, regime 0, α=0.1 (tuned) | 2.49 | 2.49 |
| PC, all rows, α=0.05 (default = tuned) | 2.20 | 2.20 |
| GES, regime 0, BIC (default) | 1.87 | 1.87 |
| GES, regime 0, 2×BIC (tuned) | 2.07 | 2.07 |
| GES, all rows, BIC (default = tuned) | 2.33 | 2.33 |
| NOTEARS, regime 0, λ1=0.1, w=0.3 (default) | 5.55 | 5.55 |
| NOTEARS, regime 0, λ1=0.3, w=0.1, cycles cut (tuned) | 5.82 | 5.82 |
| NOTEARS, all rows, λ1=0.1, w=0.3 (default) | 5.51 | 5.51 |
| NOTEARS, all rows, λ1=0.3, w=0.1, cycles cut (tuned) | 5.28 | 5.28 |
| GIES, known targets, BIC (default) | 0.00 | — |
| GIES, known targets, 2×BIC (tuned) | 0.00 | — |
| IGSP, known targets, α=1/n, α_inv=0.05 (default = tuned) | 0.00 | — |
| UT-IGSP, regimes, targets withheld, α=1/n, α_inv=0.05 (default) | 0.05 | 0.05 |
| UT-IGSP, regimes, targets withheld, α=1/n, α_inv=0.01 (tuned) | 0.05 | 0.05 |
| GnIES, regimes, targets withheld, BIC (default = tuned) | 0.25 | 0.25 |
| GnIES, all variables declared intervened, regimes, targets withheld, BIC (default) | 0.00 | 0.00 |
| GnIES, all variables declared intervened, regimes, targets withheld, 2×BIC (declared in advance) | 0.00 | 0.00 |

A share of successes counts a failure or timeout as no success, [k failed] their number. Other cells are means over the runs that finished, [k] their number when it is smaller.

### baselines_e3_n8: (e) seconds per dataset, mean / largest

| method | 8 nodes | 8 nodes, hidden targets |
|---|---|---|
| PC, regime 0, α=0.05 (default) | 0.023 / 0.41 | 0.007 / 0.01 |
| PC, regime 0, α=0.1 (tuned) | 0.008 / 0.01 | 0.007 / 0.01 |
| PC, all rows, α=0.05 (default = tuned) | 0.008 / 0.02 | 0.008 / 0.01 |
| GES, regime 0, BIC (default) | 0.054 / 0.09 | 0.053 / 0.09 |
| GES, regime 0, 2×BIC (tuned) | 0.050 / 0.09 | 0.050 / 0.08 |
| GES, all rows, BIC (default = tuned) | 0.055 / 0.10 | 0.054 / 0.10 |
| NOTEARS, regime 0, λ1=0.1, w=0.3 (default) | 0.174 / 0.89 | 0.173 / 0.91 |
| NOTEARS, regime 0, λ1=0.3, w=0.1, cycles cut (tuned) | 0.112 / 0.56 | 0.112 / 0.55 |
| NOTEARS, all rows, λ1=0.1, w=0.3 (default) | 0.191 / 0.91 | 0.189 / 0.90 |
| NOTEARS, all rows, λ1=0.3, w=0.1, cycles cut (tuned) | 0.152 / 0.88 | 0.150 / 0.90 |
| GIES, known targets, BIC (default) | 0.040 / 0.06 | — |
| GIES, known targets, 2×BIC (tuned) | 0.039 / 0.06 | — |
| IGSP, known targets, α=1/n, α_inv=0.05 (default = tuned) | 0.018 / 0.36 | — |
| UT-IGSP, regimes, targets withheld, α=1/n, α_inv=0.05 (default) | 0.034 / 0.06 | 0.035 / 0.06 |
| UT-IGSP, regimes, targets withheld, α=1/n, α_inv=0.01 (tuned) | 0.035 / 0.07 | 0.035 / 0.07 |
| GnIES, regimes, targets withheld, BIC (default = tuned) | 3.657 / 10.01 | 3.677 / 9.99 |
| GnIES, all variables declared intervened, regimes, targets withheld, BIC (default) | 0.135 / 0.42 | 0.134 / 0.42 |
| GnIES, all variables declared intervened, regimes, targets withheld, 2×BIC (declared in advance) | 0.125 / 0.33 | 0.125 / 0.37 |

Wall time of the method's call alone, one process, over the runs that finished, [k] their number when it is smaller.

### baselines_e3_n8: NOTEARS on the standardised and on the raw scale, exact recovery (share) / structural Hamming distance between the answer and the true DAG (mean)

| method | 8 nodes | 8 nodes, hidden targets |
|---|---|---|
| NOTEARS, regime 0, λ1=0.1, w=0.3 (default) | 0.000 / 10.10 | 0.000 / 10.10 |
| NOTEARS, regime 0, λ1=0.3, w=0.1, cycles cut (tuned) | 0.000 / 9.58 | 0.000 / 9.58 |
| NOTEARS, all rows, λ1=0.1, w=0.3 (default) | 0.000 / 8.69 | 0.000 / 8.69 |
| NOTEARS, all rows, λ1=0.3, w=0.1, cycles cut (tuned) | 0.000 / 8.73 | 0.000 / 8.73 |
| NOTEARS, regime 0, raw scale, λ1=0.1, w=0.3 (default) | 0.260 / 2.29 | 0.260 / 2.29 |
| NOTEARS, all rows, raw scale, λ1=0.1, w=0.3 (default) | 0.440 / 1.17 | 0.440 / 1.17 |

Every method sees the rows of each regime centred and scaled by regime 0. The raw scale multiplies them back by the standard deviations of regime 0 before that scaling, so the variances grow along the causal order as the model makes them. The runs on the raw scale show how much of the result of NOTEARS that growth gives; they enter no comparison and no other table but those of failures.
A share of successes counts a failure or timeout as no success, [k failed] their number. Other cells are means over the runs that finished, [k] their number when it is smaller.

### baselines_e3_n8: McNemar on exact recovery against E4 regime ×2, declared in advance (e4_n8: the truth is the only minimiser of its exact minimum)

| method | 8 nodes | 8 nodes, hidden targets |
|---|---|---|
| PC, regime 0, α=0.05 (default) | 0:96 p=<1e-4 | 0:96 p=<1e-4 |
| PC, regime 0, α=0.1 (tuned) | 0:96 p=<1e-4 | 0:96 p=<1e-4 |
| PC, all rows, α=0.05 (default = tuned) | 0:96 p=<1e-4 | 0:96 p=<1e-4 |
| GES, regime 0, BIC (default) | 0:95 p=<1e-4 | 0:95 p=<1e-4 |
| GES, regime 0, 2×BIC (tuned) | 0:94 p=<1e-4 | 0:94 p=<1e-4 |
| GES, all rows, BIC (default = tuned) | 0:95 p=<1e-4 | 0:95 p=<1e-4 |
| NOTEARS, regime 0, λ1=0.1, w=0.3 (default) | 0:97 p=<1e-4 | 0:97 p=<1e-4 |
| NOTEARS, regime 0, λ1=0.3, w=0.1, cycles cut (tuned) | 0:97 p=<1e-4 | 0:97 p=<1e-4 |
| NOTEARS, all rows, λ1=0.1, w=0.3 (default) | 0:97 p=<1e-4 | 0:97 p=<1e-4 |
| NOTEARS, all rows, λ1=0.3, w=0.1, cycles cut (tuned) | 0:97 p=<1e-4 | 0:97 p=<1e-4 |
| GIES, known targets, BIC (default) | 2:24 p=<1e-4 | — |
| GIES, known targets, 2×BIC (tuned) | 2:20 p=0.00012 | — |
| IGSP, known targets, α=1/n, α_inv=0.05 (default = tuned) | 1:81 p=<1e-4 | — |
| UT-IGSP, regimes, targets withheld, α=1/n, α_inv=0.05 (default) | 1:80 p=<1e-4 | 1:80 p=<1e-4 |
| UT-IGSP, regimes, targets withheld, α=1/n, α_inv=0.01 (tuned) | 1:76 p=<1e-4 | 1:76 p=<1e-4 |
| GnIES, regimes, targets withheld, BIC (default = tuned) | 0:50 p=<1e-4 | 0:50 p=<1e-4 |
| GnIES, all variables declared intervened, regimes, targets withheld, BIC (default) | 0:39 p=<1e-4 | 0:39 p=<1e-4 |
| GnIES, all variables declared intervened, regimes, targets withheld, 2×BIC (declared in advance) | 0:31 p=<1e-4 | 0:31 p=<1e-4 |

a:b = datasets where only the baseline is exact : where only the reference is; exact two-sided McNemar p-value, not corrected for the number of comparisons. A failure counts as no recovery on either side.

### baselines_e3_n8: McNemar on exact recovery against E4 pooled ×2, declared in advance (e4_n8: the truth is the only minimiser of its exact minimum)

| method | 8 nodes | 8 nodes, hidden targets |
|---|---|---|
| PC, regime 0, α=0.05 (default) | 0:98 p=<1e-4 | — |
| PC, regime 0, α=0.1 (tuned) | 0:98 p=<1e-4 | — |
| PC, all rows, α=0.05 (default = tuned) | 0:98 p=<1e-4 | — |
| GES, regime 0, BIC (default) | 0:97 p=<1e-4 | — |
| GES, regime 0, 2×BIC (tuned) | 0:96 p=<1e-4 | — |
| GES, all rows, BIC (default = tuned) | 0:97 p=<1e-4 | — |
| NOTEARS, regime 0, λ1=0.1, w=0.3 (default) | 0:99 p=<1e-4 | — |
| NOTEARS, regime 0, λ1=0.3, w=0.1, cycles cut (tuned) | 0:99 p=<1e-4 | — |
| NOTEARS, all rows, λ1=0.1, w=0.3 (default) | 0:99 p=<1e-4 | — |
| NOTEARS, all rows, λ1=0.3, w=0.1, cycles cut (tuned) | 0:99 p=<1e-4 | — |
| GIES, known targets, BIC (default) | 0:24 p=<1e-4 | — |
| GIES, known targets, 2×BIC (tuned) | 0:20 p=<1e-4 | — |
| IGSP, known targets, α=1/n, α_inv=0.05 (default = tuned) | 1:83 p=<1e-4 | — |
| UT-IGSP, regimes, targets withheld, α=1/n, α_inv=0.05 (default) | 1:82 p=<1e-4 | — |
| UT-IGSP, regimes, targets withheld, α=1/n, α_inv=0.01 (tuned) | 1:78 p=<1e-4 | — |
| GnIES, regimes, targets withheld, BIC (default = tuned) | 0:52 p=<1e-4 | — |
| GnIES, all variables declared intervened, regimes, targets withheld, BIC (default) | 0:41 p=<1e-4 | — |
| GnIES, all variables declared intervened, regimes, targets withheld, 2×BIC (declared in advance) | 0:33 p=<1e-4 | — |

a:b = datasets where only the baseline is exact : where only the reference is; exact two-sided McNemar p-value, not corrected for the number of comparisons. A failure counts as no recovery on either side.
'—' also where the targets are hidden: pooled is declared for known targets only.

### baselines_e3_n8: McNemar on exact recovery against the final choice of MH uniform (e3p_n8_known, pooled + γ=ln(m)/2; e3p_n8_hidden, regime + γ=ln(m)/2: the graphs that tie its lowest loss are one, the truth)

| method | 8 nodes | 8 nodes, hidden targets |
|---|---|---|
| PC, regime 0, α=0.05 (default) | 0:98 p=<1e-4 | 0:95 p=<1e-4 |
| PC, regime 0, α=0.1 (tuned) | 0:98 p=<1e-4 | 0:95 p=<1e-4 |
| PC, all rows, α=0.05 (default = tuned) | 0:98 p=<1e-4 | 0:95 p=<1e-4 |
| GES, regime 0, BIC (default) | 0:97 p=<1e-4 | 0:94 p=<1e-4 |
| GES, regime 0, 2×BIC (tuned) | 0:96 p=<1e-4 | 0:93 p=<1e-4 |
| GES, all rows, BIC (default = tuned) | 0:97 p=<1e-4 | 0:94 p=<1e-4 |
| NOTEARS, regime 0, λ1=0.1, w=0.3 (default) | 0:99 p=<1e-4 | 0:96 p=<1e-4 |
| NOTEARS, regime 0, λ1=0.3, w=0.1, cycles cut (tuned) | 0:99 p=<1e-4 | 0:96 p=<1e-4 |
| NOTEARS, all rows, λ1=0.1, w=0.3 (default) | 0:99 p=<1e-4 | 0:96 p=<1e-4 |
| NOTEARS, all rows, λ1=0.3, w=0.1, cycles cut (tuned) | 0:99 p=<1e-4 | 0:96 p=<1e-4 |
| GIES, known targets, BIC (default) | 0:24 p=<1e-4 | — |
| GIES, known targets, 2×BIC (tuned) | 0:20 p=<1e-4 | — |
| IGSP, known targets, α=1/n, α_inv=0.05 (default = tuned) | 1:83 p=<1e-4 | — |
| UT-IGSP, regimes, targets withheld, α=1/n, α_inv=0.05 (default) | 1:82 p=<1e-4 | 1:79 p=<1e-4 |
| UT-IGSP, regimes, targets withheld, α=1/n, α_inv=0.01 (tuned) | 1:78 p=<1e-4 | 1:75 p=<1e-4 |
| GnIES, regimes, targets withheld, BIC (default = tuned) | 0:52 p=<1e-4 | 0:49 p=<1e-4 |
| GnIES, all variables declared intervened, regimes, targets withheld, BIC (default) | 0:41 p=<1e-4 | 0:38 p=<1e-4 |
| GnIES, all variables declared intervened, regimes, targets withheld, 2×BIC (declared in advance) | 0:33 p=<1e-4 | 0:30 p=<1e-4 |

a:b = datasets where only the baseline is exact : where only the reference is; exact two-sided McNemar p-value, not corrected for the number of comparisons. A failure counts as no recovery on either side.

### baselines_e3_n8: H7, the greedy search of GnIES against the exact minimum of the score it searches (share of exact recovery)

| price | row | 8 nodes | 8 nodes, hidden targets |
|---|---|---|---|
| BIC | GnIES, all variables declared intervened: greedy search | 0.580 | 0.580 |
| BIC | the score GnIES searches, each regime centred by its own mean: exact minimum | 0.850 | 0.850 |
| BIC | datasets on which the exact minimum of the score GnIES searches is tied | 0 | 0 |
| BIC | the paper's regime score, one intercept shared by the regimes: exact minimum | 0.830 | 0.830 |
| BIC | greedy : exact minimum of the same score | 0:27 p=<1e-4 | 0:27 p=<1e-4 |
| BIC | own means : shared intercept, exact minima | 2:0 p=0.5 | 2:0 p=0.5 |
| 2×BIC | GnIES, all variables declared intervened: greedy search | 0.660 | 0.660 |
| 2×BIC | the score GnIES searches, each regime centred by its own mean: exact minimum | 0.970 | 0.970 |
| 2×BIC | datasets on which the exact minimum of the score GnIES searches is tied | 0 | 0 |
| 2×BIC | the paper's regime score, one intercept shared by the regimes: exact minimum | 0.970 | 0.970 |
| 2×BIC | greedy : exact minimum of the same score | 0:31 p=<1e-4 | 0:31 p=<1e-4 |
| 2×BIC | own means : shared intercept, exact minima | 0:0 p=1 | 0:0 p=1 |

With every variable declared intervened GnIES searches the likelihood of the regimes centred by their own means, one noise variance per regime, at a price per edge of c times the BIC price ln(N)/2 (N all rows). Where every regime enters the fit of every node, the loss of the paper's regime score on the same centred rows is minus that score up to a constant, one for all graphs, at a common optimum of the inner fit of the coefficients and the noise variances. The package's inner fit with its default settings, at most 10 alternating steps from the pooled fit, may stop above the minimum, while the paper's runs to convergence; so the first two rows differ by GnIES's search as the package runs it: the greedy search over graphs together with the package's inner fit. In every condition here every regime enters the fit of every node, so the second row is the exact minimum of the likelihood that GnIES searches.
GnIES is right when its answer, a single DAG with every variable declared intervened, is the truth; a criterion when the truth is its unique minimiser. So an exact minimum that the truth shares with other graphs counts as no recovery, while the greedy answer, one graph, counts whenever it is the truth; the rows of ties count, per column, the datasets where the exact minimum of the score GnIES searches has more than one minimiser, over the runs that finished. A failure counts as no recovery and is counted in brackets.
a:b = datasets where only the first row is right : where only the second is; exact two-sided McNemar p-value, not corrected for the number of comparisons.
Criteria (e4_n8): 'regime, own shift ×1', 'regime ×1', 'regime, own shift ×2', 'regime ×2'.

### baselines_e3_n8: failures and timeouts (variant, cause, count)

| variant | cause | count |
|---|---|---|
| none |  | 0 |

### baselines_e3_n8: not run, the design is refused (variant, reason, count)

| variant | cause | count |
|---|---|---|
| GIES, known targets, BIC (default) | the targets are hidden | 100 |
| GIES, known targets, 2×BIC (tuned) | the targets are hidden | 100 |
| IGSP, known targets, α=1/n, α_inv=0.05 (default = tuned) | the targets are hidden | 100 |

### baselines_e3_n10: (a) the answer is the true DAG (share of datasets)

| method | 10 nodes | 10 nodes, hidden targets |
|---|---|---|
| PC, regime 0, α=0.05 (default) | 0.000 | 0.000 |
| PC, regime 0, α=0.1 (tuned) | 0.000 | 0.000 |
| PC, all rows, α=0.05 (default) | 0.000 | 0.000 |
| PC, all rows, α=0.2 (tuned) | 0.000 | 0.000 |
| GES, regime 0, BIC (default) | 0.000 | 0.000 |
| GES, regime 0, 4×BIC (tuned) | 0.000 | 0.000 |
| GES, all rows, BIC (default = tuned) | 0.000 | 0.000 |
| NOTEARS, regime 0, λ1=0.1, w=0.3 (default) | 0.000 [5 failed] | 0.000 [5 failed] |
| NOTEARS, regime 0, λ1=0.3, w=0.1, cycles cut (tuned) | 0.000 | 0.000 |
| NOTEARS, all rows, λ1=0.1, w=0.3 (default) | 0.000 [1 failed] | 0.000 [1 failed] |
| NOTEARS, all rows, λ1=0.3, w=0.1, cycles cut (tuned) | 0.000 | 0.000 |
| GIES, known targets, BIC (default) | 0.690 | — |
| GIES, known targets, 2×BIC (tuned) | 0.820 | — |
| IGSP, known targets, α=1/n, α_inv=0.05 (default) | 0.130 | — |
| IGSP, known targets, α=0.01, α_inv=0.05 (tuned) | 0.150 | — |
| UT-IGSP, regimes, targets withheld, α=1/n, α_inv=0.05 (default) | 0.160 | 0.160 |
| UT-IGSP, regimes, targets withheld, α=0.001, α_inv=0.05 (tuned) | 0.110 | 0.110 |
| GnIES, regimes, targets withheld, BIC (default = tuned) | 0.400 | 0.400 |
| GnIES, all variables declared intervened, regimes, targets withheld, BIC (default) | 0.570 | 0.570 |
| GnIES, all variables declared intervened, regimes, targets withheld, 2×BIC (declared in advance) | 0.690 | 0.690 |
| E4 pooled ×2 (declared in advance), exact minimum: the truth is its only minimiser | 0.990 | 0.040 |
| E4 pooled ×1 (the plain BIC price, the default of the established methods), exact minimum: the truth is its only minimiser | 0.780 | 0.050 |
| E4 pooled ×c* (c* = 2 with known targets, 1 with hidden targets, chosen on e4tune_n10, the datasets on which the established methods were tuned), exact minimum: the truth is its only minimiser | 0.990 | 0.050 |
| E4 regime ×2 (declared in advance), exact minimum: the truth is its only minimiser | 0.970 | 0.970 |
| E4 regime ×1 (the plain BIC price, the default of the established methods), exact minimum: the truth is its only minimiser | 0.750 | 0.750 |
| E4 regime ×c* (c* = 2 with known targets, 2 with hidden targets, chosen on e4tune_n10, the datasets on which the established methods were tuned), exact minimum: the truth is its only minimiser | 0.970 | 0.970 |
| MH uniform final choice (e3p_n10_known, pooled + γ=ln(m)/2; e3p_n10_hidden, regime + γ=ln(m)/2): the graphs that tie its lowest loss are one, the truth | 0.990 | 0.960 |

'—': the method does not take this design (the targets are hidden).
The answer of a method is the class it stands for under its own notion of equivalence and its own targets, given or estimated (a DAG of IGSP or UT-IGSP stands for its class); NOTEARS, which has no notion of equivalence, answers its DAG. The answer counts only when it has no undirected edge and equals the truth.
A share of successes counts a failure or timeout as no success, [k failed] their number. Other cells are means over the runs that finished, [k] their number when it is smaller.
E4: the part e4_n10 of experiment 4 on the same datasets, paired by the design of the condition, the index and the digest; c* by the rule that tunes the established methods, on e4tune_n10.
MH uniform: its final choice in the second version of experiment 3 on the declared criteria, on the same datasets (checked by digest). It recovers the truth when the evaluated graphs that tie its lowest loss are one graph and that graph is the truth; its distance is the mean over the tied graphs.

### baselines_e3_n10: (a) structural Hamming distance between the answer and the true DAG, mean

| method | 10 nodes | 10 nodes, hidden targets |
|---|---|---|
| PC, regime 0, α=0.05 (default) | 11.62 | 11.62 |
| PC, regime 0, α=0.1 (tuned) | 11.32 | 11.32 |
| PC, all rows, α=0.05 (default) | 9.51 | 9.51 |
| PC, all rows, α=0.2 (tuned) | 9.45 | 9.45 |
| GES, regime 0, BIC (default) | 11.24 | 11.24 |
| GES, regime 0, 4×BIC (tuned) | 11.25 | 11.25 |
| GES, all rows, BIC (default = tuned) | 9.43 | 9.43 |
| NOTEARS, regime 0, λ1=0.1, w=0.3 (default) | 13.07 [95] | 13.07 [95] |
| NOTEARS, regime 0, λ1=0.3, w=0.1, cycles cut (tuned) | 12.81 | 12.81 |
| NOTEARS, all rows, λ1=0.1, w=0.3 (default) | 12.10 [99] | 12.10 [99] |
| NOTEARS, all rows, λ1=0.3, w=0.1, cycles cut (tuned) | 11.68 | 11.68 |
| GIES, known targets, BIC (default) | 0.73 | — |
| GIES, known targets, 2×BIC (tuned) | 0.82 | — |
| IGSP, known targets, α=1/n, α_inv=0.05 (default) | 6.66 | — |
| IGSP, known targets, α=0.01, α_inv=0.05 (tuned) | 6.06 | — |
| UT-IGSP, regimes, targets withheld, α=1/n, α_inv=0.05 (default) | 6.43 | 6.43 |
| UT-IGSP, regimes, targets withheld, α=0.001, α_inv=0.05 (tuned) | 6.95 | 6.95 |
| GnIES, regimes, targets withheld, BIC (default = tuned) | 2.01 | 2.01 |
| GnIES, all variables declared intervened, regimes, targets withheld, BIC (default) | 2.30 | 2.30 |
| GnIES, all variables declared intervened, regimes, targets withheld, 2×BIC (declared in advance) | 2.19 | 2.19 |
| E4 pooled ×2 (declared in advance), exact minimum: mean over the listed minimisers (at most 1024) | 0.01 | 1.81 |
| E4 pooled ×1 (the plain BIC price, the default of the established methods), exact minimum: mean over the listed minimisers (at most 1024) | 0.27 | 1.98 |
| E4 pooled ×c* (c* = 2 with known targets, 1 with hidden targets, chosen on e4tune_n10, the datasets on which the established methods were tuned), exact minimum: mean over the listed minimisers (at most 1024) | 0.01 | 1.98 |
| E4 regime ×2 (declared in advance), exact minimum: mean over the listed minimisers (at most 1024) | 0.03 | 0.03 |
| E4 regime ×1 (the plain BIC price, the default of the established methods), exact minimum: mean over the listed minimisers (at most 1024) | 0.30 | 0.30 |
| E4 regime ×c* (c* = 2 with known targets, 2 with hidden targets, chosen on e4tune_n10, the datasets on which the established methods were tuned), exact minimum: mean over the listed minimisers (at most 1024) | 0.03 | 0.03 |
| MH uniform final choice (e3p_n10_known, pooled + γ=ln(m)/2; e3p_n10_hidden, regime + γ=ln(m)/2): mean over the graphs that tie its lowest loss | 0.01 | 0.10 |

Zero exactly when the answer is the true DAG; an undirected edge of the answer counts as one difference.
A share of successes counts a failure or timeout as no success, [k failed] their number. Other cells are means over the runs that finished, [k] their number when it is smaller.
E4: the part e4_n10 of experiment 4 on the same datasets, paired by the design of the condition, the index and the digest; c* by the rule that tunes the established methods, on e4tune_n10.
MH uniform: its final choice in the second version of experiment 3 on the declared criteria, on the same datasets (checked by digest). It recovers the truth when the evaluated graphs that tie its lowest loss are one graph and that graph is the truth; its distance is the mean over the tied graphs.

### baselines_e3_n10: the returned DAG as it is equals the truth (share; methods that return one member of a class)

| method | 10 nodes | 10 nodes, hidden targets |
|---|---|---|
| IGSP, known targets, α=1/n, α_inv=0.05 (default) | 0.130 | — |
| IGSP, known targets, α=0.01, α_inv=0.05 (tuned) | 0.150 | — |
| UT-IGSP, regimes, targets withheld, α=1/n, α_inv=0.05 (default) | 0.160 | 0.160 |
| UT-IGSP, regimes, targets withheld, α=0.001, α_inv=0.05 (tuned) | 0.110 | 0.110 |

Credits a returned DAG that happens to be the truth even when its class has undirected edges; the comparisons use (a).
A share of successes counts a failure or timeout as no success, [k failed] their number. Other cells are means over the runs that finished, [k] their number when it is smaller.

### baselines_e3_n10: (b) the truth belongs to the returned class (share)

| method | class | 10 nodes | 10 nodes, hidden targets |
|---|---|---|---|
| PC, regime 0, α=0.05 (default) | Markov | 0.010 | 0.010 |
| PC, regime 0, α=0.1 (tuned) | Markov | 0.010 | 0.010 |
| PC, all rows, α=0.05 (default) | Markov | 0.060 | 0.060 |
| PC, all rows, α=0.2 (tuned) | Markov | 0.040 | 0.040 |
| GES, regime 0, BIC (default) | Markov | 0.110 | 0.110 |
| GES, regime 0, 4×BIC (tuned) | Markov | 0.140 | 0.140 |
| GES, all rows, BIC (default = tuned) | Markov | 0.300 | 0.300 |
| NOTEARS, regime 0, λ1=0.1, w=0.3 (default) | Markov | 0.000 [5 failed] | 0.000 [5 failed] |
| NOTEARS, regime 0, λ1=0.3, w=0.1, cycles cut (tuned) | Markov | 0.000 | 0.000 |
| NOTEARS, all rows, λ1=0.1, w=0.3 (default) | Markov | 0.000 [1 failed] | 0.000 [1 failed] |
| NOTEARS, all rows, λ1=0.3, w=0.1, cycles cut (tuned) | Markov | 0.010 | 0.010 |
| GIES, known targets, BIC (default) | targets of each regime | 0.690 | — |
| GIES, known targets, 2×BIC (tuned) | targets of each regime | 0.820 | — |
| IGSP, known targets, α=1/n, α_inv=0.05 (default) | targets of each regime | 0.130 | — |
| IGSP, known targets, α=0.01, α_inv=0.05 (tuned) | targets of each regime | 0.150 | — |
| UT-IGSP, regimes, targets withheld, α=1/n, α_inv=0.05 (default) | targets of each regime | 0.160 | 0.160 |
| UT-IGSP, regimes, targets withheld, α=0.001, α_inv=0.05 (tuned) | targets of each regime | 0.110 | 0.110 |
| GnIES, regimes, targets withheld, BIC (default = tuned) | intervened variables | 0.620 | 0.620 |
| GnIES, all variables declared intervened, regimes, targets withheld, BIC (default) | intervened variables | 0.570 | 0.570 |
| GnIES, all variables declared intervened, regimes, targets withheld, 2×BIC (declared in advance) | intervened variables | 0.690 | 0.690 |
| E4 pooled ×2 (declared in advance), exact minimum: the truth is among its minimisers | minimisers | 0.990 | 0.770 |
| E4 pooled ×1 (the plain BIC price, the default of the established methods), exact minimum: the truth is among its minimisers | minimisers | 0.780 | 0.650 |
| E4 pooled ×c* (c* = 2 with known targets, 1 with hidden targets, chosen on e4tune_n10, the datasets on which the established methods were tuned), exact minimum: the truth is among its minimisers | minimisers | 0.990 | 0.650 |
| E4 regime ×2 (declared in advance), exact minimum: the truth is among its minimisers | minimisers | 0.970 | 0.970 |
| E4 regime ×1 (the plain BIC price, the default of the established methods), exact minimum: the truth is among its minimisers | minimisers | 0.750 | 0.750 |
| E4 regime ×c* (c* = 2 with known targets, 2 with hidden targets, chosen on e4tune_n10, the datasets on which the established methods were tuned), exact minimum: the truth is among its minimisers | minimisers | 0.970 | 0.970 |

The class of a baseline is that of its notion of equivalence (the column 'class'), under the targets the method used, given or estimated.
A share of successes counts a failure or timeout as no success, [k failed] their number. Other cells are means over the runs that finished, [k] their number when it is smaller.
E4: the part e4_n10 of experiment 4 on the same datasets, paired by the design of the condition, the index and the digest; c* by the rule that tunes the established methods, on e4tune_n10.

### baselines_e3_n10: the returned class is the class of the truth under the true targets (share)

| method | class | 10 nodes | 10 nodes, hidden targets |
|---|---|---|---|
| PC, regime 0, α=0.05 (default) | Markov | 0.010 | 0.010 |
| PC, regime 0, α=0.1 (tuned) | Markov | 0.010 | 0.010 |
| PC, all rows, α=0.05 (default) | Markov | 0.060 | 0.060 |
| PC, all rows, α=0.2 (tuned) | Markov | 0.040 | 0.040 |
| GES, regime 0, BIC (default) | Markov | 0.110 | 0.110 |
| GES, regime 0, 4×BIC (tuned) | Markov | 0.140 | 0.140 |
| GES, all rows, BIC (default = tuned) | Markov | 0.300 | 0.300 |
| NOTEARS, regime 0, λ1=0.1, w=0.3 (default) | Markov | 0.000 [5 failed] | 0.000 [5 failed] |
| NOTEARS, regime 0, λ1=0.3, w=0.1, cycles cut (tuned) | Markov | 0.000 | 0.000 |
| NOTEARS, all rows, λ1=0.1, w=0.3 (default) | Markov | 0.000 [1 failed] | 0.000 [1 failed] |
| NOTEARS, all rows, λ1=0.3, w=0.1, cycles cut (tuned) | Markov | 0.010 | 0.010 |
| GIES, known targets, BIC (default) | targets of each regime | 0.690 | — |
| GIES, known targets, 2×BIC (tuned) | targets of each regime | 0.820 | — |
| IGSP, known targets, α=1/n, α_inv=0.05 (default) | targets of each regime | 0.130 | — |
| IGSP, known targets, α=0.01, α_inv=0.05 (tuned) | targets of each regime | 0.150 | — |
| UT-IGSP, regimes, targets withheld, α=1/n, α_inv=0.05 (default) | targets of each regime | 0.160 | 0.160 |
| UT-IGSP, regimes, targets withheld, α=0.001, α_inv=0.05 (tuned) | targets of each regime | 0.110 | 0.110 |
| GnIES, regimes, targets withheld, BIC (default = tuned) | intervened variables | 0.400 | 0.400 |
| GnIES, all variables declared intervened, regimes, targets withheld, BIC (default) | intervened variables | 0.570 | 0.570 |
| GnIES, all variables declared intervened, regimes, targets withheld, 2×BIC (declared in advance) | intervened variables | 0.690 | 0.690 |

Differs from (b) only for methods that estimate the targets (UT-IGSP, GnIES) or declare every variable intervened: here the class must also be the one that the true targets define.
A share of successes counts a failure or timeout as no success, [k failed] their number. Other cells are means over the runs that finished, [k] their number when it is smaller.

### baselines_e3_n10: (c) structural Hamming distance between the returned class and the class of the truth (essential graphs), mean

| method | class | 10 nodes | 10 nodes, hidden targets |
|---|---|---|---|
| PC, regime 0, α=0.05 (default) | Markov | 10.47 | 10.47 |
| PC, regime 0, α=0.1 (tuned) | Markov | 10.24 | 10.24 |
| PC, all rows, α=0.05 (default) | Markov | 8.48 | 8.48 |
| PC, all rows, α=0.2 (tuned) | Markov | 8.49 | 8.49 |
| GES, regime 0, BIC (default) | Markov | 10.83 | 10.83 |
| GES, regime 0, 4×BIC (tuned) | Markov | 10.53 | 10.53 |
| GES, all rows, BIC (default = tuned) | Markov | 8.21 | 8.21 |
| NOTEARS, regime 0, λ1=0.1, w=0.3 (default) | Markov | 14.15 [95] | 14.15 [95] |
| NOTEARS, regime 0, λ1=0.3, w=0.1, cycles cut (tuned) | Markov | 13.79 | 13.79 |
| NOTEARS, all rows, λ1=0.1, w=0.3 (default) | Markov | 13.48 [99] | 13.48 [99] |
| NOTEARS, all rows, λ1=0.3, w=0.1, cycles cut (tuned) | Markov | 13.04 | 13.04 |
| GIES, known targets, BIC (default) | targets of each regime | 0.73 | — |
| GIES, known targets, 2×BIC (tuned) | targets of each regime | 0.82 | — |
| IGSP, known targets, α=1/n, α_inv=0.05 (default) | targets of each regime | 6.66 | — |
| IGSP, known targets, α=0.01, α_inv=0.05 (tuned) | targets of each regime | 6.06 | — |
| UT-IGSP, regimes, targets withheld, α=1/n, α_inv=0.05 (default) | targets of each regime | 6.43 | 6.43 |
| UT-IGSP, regimes, targets withheld, α=0.001, α_inv=0.05 (tuned) | targets of each regime | 6.95 | 6.95 |
| GnIES, regimes, targets withheld, BIC (default = tuned) | intervened variables | 2.01 | 2.01 |
| GnIES, all variables declared intervened, regimes, targets withheld, BIC (default) | intervened variables | 2.30 | 2.30 |
| GnIES, all variables declared intervened, regimes, targets withheld, 2×BIC (declared in advance) | intervened variables | 2.19 | 2.19 |

A share of successes counts a failure or timeout as no success, [k failed] their number. Other cells are means over the runs that finished, [k] their number when it is smaller.

### baselines_e3_n10: (c) structural Hamming distance between DAGs, mean (methods that return a DAG)

| method | 10 nodes | 10 nodes, hidden targets |
|---|---|---|
| NOTEARS, regime 0, λ1=0.1, w=0.3 (default) | 13.07 [95] | 13.07 [95] |
| NOTEARS, regime 0, λ1=0.3, w=0.1, cycles cut (tuned) | 12.81 | 12.81 |
| NOTEARS, all rows, λ1=0.1, w=0.3 (default) | 12.10 [99] | 12.10 [99] |
| NOTEARS, all rows, λ1=0.3, w=0.1, cycles cut (tuned) | 11.68 | 11.68 |
| IGSP, known targets, α=1/n, α_inv=0.05 (default) | 6.66 | — |
| IGSP, known targets, α=0.01, α_inv=0.05 (tuned) | 6.06 | — |
| UT-IGSP, regimes, targets withheld, α=1/n, α_inv=0.05 (default) | 6.43 | 6.43 |
| UT-IGSP, regimes, targets withheld, α=0.001, α_inv=0.05 (tuned) | 6.95 | 6.95 |
| E4 pooled ×2 (declared in advance), exact minimum: mean over the listed minimisers (at most 1024) | 0.01 | 1.81 |
| E4 pooled ×1 (the plain BIC price, the default of the established methods), exact minimum: mean over the listed minimisers (at most 1024) | 0.27 | 1.98 |
| E4 pooled ×c* (c* = 2 with known targets, 1 with hidden targets, chosen on e4tune_n10, the datasets on which the established methods were tuned), exact minimum: mean over the listed minimisers (at most 1024) | 0.01 | 1.98 |
| E4 regime ×2 (declared in advance), exact minimum: mean over the listed minimisers (at most 1024) | 0.03 | 0.03 |
| E4 regime ×1 (the plain BIC price, the default of the established methods), exact minimum: mean over the listed minimisers (at most 1024) | 0.30 | 0.30 |
| E4 regime ×c* (c* = 2 with known targets, 2 with hidden targets, chosen on e4tune_n10, the datasets on which the established methods were tuned), exact minimum: mean over the listed minimisers (at most 1024) | 0.03 | 0.03 |
| MH uniform final choice (e3p_n10_known, pooled + γ=ln(m)/2; e3p_n10_hidden, regime + γ=ln(m)/2): mean over the graphs that tie its lowest loss | 0.01 | 0.10 |

A share of successes counts a failure or timeout as no success, [k failed] their number. Other cells are means over the runs that finished, [k] their number when it is smaller.
E4: the part e4_n10 of experiment 4 on the same datasets, paired by the design of the condition, the index and the digest; c* by the rule that tunes the established methods, on e4tune_n10.
MH uniform: its final choice in the second version of experiment 3 on the declared criteria, on the same datasets (checked by digest). It recovers the truth when the evaluated graphs that tie its lowest loss are one graph and that graph is the truth; its distance is the mean over the tied graphs.

### baselines_e3_n10: (d) skeleton precision / recall, means

| method | 10 nodes | 10 nodes, hidden targets |
|---|---|---|
| PC, regime 0, α=0.05 (default) | 0.90 / 0.63 | 0.90 / 0.63 |
| PC, regime 0, α=0.1 (tuned) | 0.90 / 0.66 | 0.90 / 0.66 |
| PC, all rows, α=0.05 (default) | 0.94 / 0.76 | 0.94 / 0.76 |
| PC, all rows, α=0.2 (tuned) | 0.91 / 0.80 | 0.91 / 0.80 |
| GES, regime 0, BIC (default) | 0.77 / 0.91 | 0.77 / 0.91 |
| GES, regime 0, 4×BIC (tuned) | 0.80 / 0.81 | 0.80 / 0.81 |
| GES, all rows, BIC (default = tuned) | 0.83 / 0.95 | 0.83 / 0.95 |
| NOTEARS, regime 0, λ1=0.1, w=0.3 (default) | 0.81 [95] / 0.59 [95] | 0.81 [95] / 0.59 [95] |
| NOTEARS, regime 0, λ1=0.3, w=0.1, cycles cut (tuned) | 0.84 / 0.53 | 0.84 / 0.53 |
| NOTEARS, all rows, λ1=0.1, w=0.3 (default) | 0.85 [99] / 0.60 [99] | 0.85 [99] / 0.60 [99] |
| NOTEARS, all rows, λ1=0.3, w=0.1, cycles cut (tuned) | 0.87 / 0.58 | 0.87 / 0.58 |
| GIES, known targets, BIC (default) | 0.97 / 0.99 | — |
| GIES, known targets, 2×BIC (tuned) | 0.98 / 0.99 | — |
| IGSP, known targets, α=1/n, α_inv=0.05 (default) | 0.87 / 0.89 | — |
| IGSP, known targets, α=0.01, α_inv=0.05 (tuned) | 0.87 / 0.91 | — |
| UT-IGSP, regimes, targets withheld, α=1/n, α_inv=0.05 (default) | 0.87 / 0.88 | 0.87 / 0.88 |
| UT-IGSP, regimes, targets withheld, α=0.001, α_inv=0.05 (tuned) | 0.87 / 0.87 | 0.87 / 0.87 |
| GnIES, regimes, targets withheld, BIC (default = tuned) | 0.96 / 0.99 | 0.96 / 0.99 |
| GnIES, all variables declared intervened, regimes, targets withheld, BIC (default) | 0.93 / 0.98 | 0.93 / 0.98 |
| GnIES, all variables declared intervened, regimes, targets withheld, 2×BIC (declared in advance) | 0.95 / 0.97 | 0.95 / 0.97 |
| E4 pooled ×2 (declared in advance), exact minimum: means over the listed minimisers (at most 1024) | 1.00 / 1.00 | 0.99 / 0.98 |
| E4 pooled ×1 (the plain BIC price, the default of the established methods), exact minimum: means over the listed minimisers (at most 1024) | 0.98 / 1.00 | 0.97 / 0.99 |
| E4 pooled ×c* (c* = 2 with known targets, 1 with hidden targets, chosen on e4tune_n10, the datasets on which the established methods were tuned), exact minimum: means over the listed minimisers (at most 1024) | 1.00 / 1.00 | 0.97 / 0.99 |
| E4 regime ×2 (declared in advance), exact minimum: means over the listed minimisers (at most 1024) | 1.00 / 1.00 | 1.00 / 1.00 |
| E4 regime ×1 (the plain BIC price, the default of the established methods), exact minimum: means over the listed minimisers (at most 1024) | 0.98 / 1.00 | 0.98 / 1.00 |
| E4 regime ×c* (c* = 2 with known targets, 2 with hidden targets, chosen on e4tune_n10, the datasets on which the established methods were tuned), exact minimum: means over the listed minimisers (at most 1024) | 1.00 / 1.00 | 1.00 / 1.00 |
| MH uniform final choice (e3p_n10_known, pooled + γ=ln(m)/2; e3p_n10_hidden, regime + γ=ln(m)/2): the first of the graphs that tie its lowest loss | 1.00 / 1.00 | 1.00 / 1.00 |

A share of successes counts a failure or timeout as no success, [k failed] their number. Other cells are means over the runs that finished, [k] their number when it is smaller.
E4: the part e4_n10 of experiment 4 on the same datasets, paired by the design of the condition, the index and the digest; c* by the rule that tunes the established methods, on e4tune_n10.
MH uniform: its final choice in the second version of experiment 3 on the declared criteria, on the same datasets (checked by digest). It recovers the truth when the evaluated graphs that tie its lowest loss are one graph and that graph is the truth; its distance is the mean over the tied graphs.
MH uniform: precision and recall of the first, in the order of evaluation, of the graphs that tie its lowest loss.

### baselines_e3_n10: directed edges of the answer: precision / recall, means (an undirected edge counts as no direction)

| method | 10 nodes | 10 nodes, hidden targets |
|---|---|---|
| PC, regime 0, α=0.05 (default) | 0.68 / 0.32 | 0.68 / 0.32 |
| PC, regime 0, α=0.1 (tuned) | 0.68 / 0.35 | 0.68 / 0.35 |
| PC, all rows, α=0.05 (default) | 0.71 / 0.44 | 0.71 / 0.44 |
| PC, all rows, α=0.2 (tuned) | 0.69 / 0.47 | 0.69 / 0.47 |
| GES, regime 0, BIC (default) | 0.59 / 0.58 | 0.59 / 0.58 |
| GES, regime 0, 4×BIC (tuned) | 0.59 / 0.49 | 0.59 / 0.49 |
| GES, all rows, BIC (default = tuned) | 0.70 / 0.63 | 0.70 / 0.63 |
| NOTEARS, regime 0, λ1=0.1, w=0.3 (default) | 0.39 [95] / 0.28 [95] | 0.39 [95] / 0.28 [95] |
| NOTEARS, regime 0, λ1=0.3, w=0.1, cycles cut (tuned) | 0.43 / 0.27 | 0.43 / 0.27 |
| NOTEARS, all rows, λ1=0.1, w=0.3 (default) | 0.46 [99] / 0.33 [99] | 0.46 [99] / 0.33 [99] |
| NOTEARS, all rows, λ1=0.3, w=0.1, cycles cut (tuned) | 0.51 / 0.34 | 0.51 / 0.34 |
| GIES, known targets, BIC (default) | 0.96 / 0.98 | — |
| GIES, known targets, 2×BIC (tuned) | 0.97 / 0.97 | — |
| IGSP, known targets, α=1/n, α_inv=0.05 (default) | 0.73 / 0.74 | — |
| IGSP, known targets, α=0.01, α_inv=0.05 (tuned) | 0.75 / 0.78 | — |
| UT-IGSP, regimes, targets withheld, α=1/n, α_inv=0.05 (default) | 0.75 / 0.75 | 0.75 / 0.75 |
| UT-IGSP, regimes, targets withheld, α=0.001, α_inv=0.05 (tuned) | 0.72 / 0.72 | 0.72 / 0.72 |
| GnIES, regimes, targets withheld, BIC (default = tuned) | 0.93 / 0.92 | 0.93 / 0.92 |
| GnIES, all variables declared intervened, regimes, targets withheld, BIC (default) | 0.90 / 0.93 | 0.90 / 0.93 |
| GnIES, all variables declared intervened, regimes, targets withheld, 2×BIC (declared in advance) | 0.91 / 0.93 | 0.91 / 0.93 |
| E4 pooled ×2 (declared in advance), exact minimum: means over the listed minimisers (at most 1024) | 1.00 / 1.00 | 0.90 / 0.89 |
| E4 pooled ×1 (the plain BIC price, the default of the established methods), exact minimum: means over the listed minimisers (at most 1024) | 0.98 / 1.00 | 0.88 / 0.89 |
| E4 pooled ×c* (c* = 2 with known targets, 1 with hidden targets, chosen on e4tune_n10, the datasets on which the established methods were tuned), exact minimum: means over the listed minimisers (at most 1024) | 1.00 / 1.00 | 0.88 / 0.89 |
| E4 regime ×2 (declared in advance), exact minimum: means over the listed minimisers (at most 1024) | 1.00 / 1.00 | 1.00 / 1.00 |
| E4 regime ×1 (the plain BIC price, the default of the established methods), exact minimum: means over the listed minimisers (at most 1024) | 0.98 / 1.00 | 0.98 / 1.00 |
| E4 regime ×c* (c* = 2 with known targets, 2 with hidden targets, chosen on e4tune_n10, the datasets on which the established methods were tuned), exact minimum: means over the listed minimisers (at most 1024) | 1.00 / 1.00 | 1.00 / 1.00 |
| MH uniform final choice (e3p_n10_known, pooled + γ=ln(m)/2; e3p_n10_hidden, regime + γ=ln(m)/2): the first of the graphs that tie its lowest loss | 1.00 / 1.00 | 0.99 / 1.00 |

A share of successes counts a failure or timeout as no success, [k failed] their number. Other cells are means over the runs that finished, [k] their number when it is smaller.
E4: the part e4_n10 of experiment 4 on the same datasets, paired by the design of the condition, the index and the digest; c* by the rule that tunes the established methods, on e4tune_n10.
MH uniform: its final choice in the second version of experiment 3 on the declared criteria, on the same datasets (checked by digest). It recovers the truth when the evaluated graphs that tie its lowest loss are one graph and that graph is the truth; its distance is the mean over the tied graphs.
MH uniform: precision and recall of the first, in the order of evaluation, of the graphs that tie its lowest loss.

### baselines_e3_n10: intervened variables estimated: precision / recall, means

| method | 10 nodes | 10 nodes, hidden targets |
|---|---|---|
| UT-IGSP, regimes, targets withheld, α=1/n, α_inv=0.05 (default) | 1.00 / 1.00 | 1.00 / 1.00 |
| UT-IGSP, regimes, targets withheld, α=0.001, α_inv=0.05 (tuned) | 1.00 / 1.00 | 1.00 / 1.00 |
| GnIES, regimes, targets withheld, BIC (default = tuned) | 1.00 / 0.63 | 1.00 / 0.63 |

A share of successes counts a failure or timeout as no success, [k failed] their number. Other cells are means over the runs that finished, [k] their number when it is smaller.

### baselines_e3_n10: intervened variables estimated exactly (share)

| method | 10 nodes | 10 nodes, hidden targets |
|---|---|---|
| UT-IGSP, regimes, targets withheld, α=1/n, α_inv=0.05 (default) | 0.960 | 0.960 |
| UT-IGSP, regimes, targets withheld, α=0.001, α_inv=0.05 (tuned) | 0.960 | 0.960 |
| GnIES, regimes, targets withheld, BIC (default = tuned) | 0.000 | 0.000 |

A share of successes counts a failure or timeout as no success, [k failed] their number. Other cells are means over the runs that finished, [k] their number when it is smaller.

### baselines_e3_n10: the returned graph is the essential graph of some DAG (share of the runs that returned a graph)

| method | class | 10 nodes | 10 nodes, hidden targets |
|---|---|---|---|
| PC, regime 0, α=0.05 (default) | Markov | 0.970 | 0.970 |
| PC, regime 0, α=0.1 (tuned) | Markov | 0.960 | 0.960 |
| PC, all rows, α=0.05 (default) | Markov | 0.900 | 0.900 |
| PC, all rows, α=0.2 (tuned) | Markov | 0.890 | 0.890 |
| GES, regime 0, BIC (default) | Markov | 1.000 | 1.000 |
| GES, regime 0, 4×BIC (tuned) | Markov | 1.000 | 1.000 |
| GES, all rows, BIC (default = tuned) | Markov | 1.000 | 1.000 |
| GIES, known targets, BIC (default) | targets of each regime | 1.000 | — |
| GIES, known targets, 2×BIC (tuned) | targets of each regime | 1.000 | — |
| GnIES, regimes, targets withheld, BIC (default = tuned) | intervened variables | 1.000 | 1.000 |
| GnIES, all variables declared intervened, regimes, targets withheld, BIC (default) | intervened variables | 1.000 | 1.000 |
| GnIES, all variables declared intervened, regimes, targets withheld, 2×BIC (declared in advance) | intervened variables | 1.000 | 1.000 |

Checked by a consistent extension (Dor and Tarsi 1992) whose essential graph must be the returned graph; a returned DAG is always valid.
A failure or timeout returns no graph: unlike a share of successes, this share leaves it out, [k] the runs that returned a graph when they are fewer than the datasets.
A share of successes counts a failure or timeout as no success, [k failed] their number. Other cells are means over the runs that finished, [k] their number when it is smaller.

### baselines_e3_n10: adjacencies in the output, mean

| method | 10 nodes | 10 nodes, hidden targets |
|---|---|---|
| PC, regime 0, α=0.05 (default) | 10.32 | 10.32 |
| PC, regime 0, α=0.1 (tuned) | 10.89 | 10.89 |
| PC, all rows, α=0.05 (default) | 12.07 | 12.07 |
| PC, all rows, α=0.2 (tuned) | 13.06 | 13.06 |
| GES, regime 0, BIC (default) | 18.57 | 18.57 |
| GES, regime 0, 4×BIC (tuned) | 15.34 | 15.34 |
| GES, all rows, BIC (default = tuned) | 18.04 | 18.04 |
| NOTEARS, regime 0, λ1=0.1, w=0.3 (default) | 10.64 [95] | 10.64 [95] |
| NOTEARS, regime 0, λ1=0.3, w=0.1, cycles cut (tuned) | 9.19 | 9.19 |
| NOTEARS, all rows, λ1=0.1, w=0.3 (default) | 10.57 [99] | 10.57 [99] |
| NOTEARS, all rows, λ1=0.3, w=0.1, cycles cut (tuned) | 9.84 | 9.84 |
| GIES, known targets, BIC (default) | 15.59 | — |
| GIES, known targets, 2×BIC (tuned) | 15.41 | — |
| IGSP, known targets, α=1/n, α_inv=0.05 (default) | 15.84 | — |
| IGSP, known targets, α=0.01, α_inv=0.05 (tuned) | 16.11 | — |
| UT-IGSP, regimes, targets withheld, α=1/n, α_inv=0.05 (default) | 15.50 | 15.50 |
| UT-IGSP, regimes, targets withheld, α=0.001, α_inv=0.05 (tuned) | 15.38 | 15.38 |
| GnIES, regimes, targets withheld, BIC (default = tuned) | 15.82 | 15.82 |
| GnIES, all variables declared intervened, regimes, targets withheld, BIC (default) | 16.09 | 16.09 |
| GnIES, all variables declared intervened, regimes, targets withheld, 2×BIC (declared in advance) | 15.80 | 15.80 |
| E4 pooled ×2 (declared in advance), exact minimum: mean over the listed minimisers (at most 1024) | 15.21 | 15.01 |
| E4 pooled ×1 (the plain BIC price, the default of the established methods), exact minimum: mean over the listed minimisers (at most 1024) | 15.47 | 15.40 |
| E4 pooled ×c* (c* = 2 with known targets, 1 with hidden targets, chosen on e4tune_n10, the datasets on which the established methods were tuned), exact minimum: mean over the listed minimisers (at most 1024) | 15.21 | 15.40 |
| E4 regime ×2 (declared in advance), exact minimum: mean over the listed minimisers (at most 1024) | 15.22 | 15.22 |
| E4 regime ×1 (the plain BIC price, the default of the established methods), exact minimum: mean over the listed minimisers (at most 1024) | 15.49 | 15.49 |
| E4 regime ×c* (c* = 2 with known targets, 2 with hidden targets, chosen on e4tune_n10, the datasets on which the established methods were tuned), exact minimum: mean over the listed minimisers (at most 1024) | 15.22 | 15.22 |

A share of successes counts a failure or timeout as no success, [k failed] their number. Other cells are means over the runs that finished, [k] their number when it is smaller.
E4: the part e4_n10 of experiment 4 on the same datasets, paired by the design of the condition, the index and the digest; c* by the rule that tunes the established methods, on e4tune_n10.

### baselines_e3_n10: undirected edges of the returned class, mean

| method | 10 nodes | 10 nodes, hidden targets |
|---|---|---|
| PC, regime 0, α=0.05 (default) | 3.18 | 3.18 |
| PC, regime 0, α=0.1 (tuned) | 2.96 | 2.96 |
| PC, all rows, α=0.05 (default) | 2.74 | 2.74 |
| PC, all rows, α=0.2 (tuned) | 2.69 | 2.69 |
| GES, regime 0, BIC (default) | 2.15 | 2.15 |
| GES, regime 0, 4×BIC (tuned) | 2.08 | 2.08 |
| GES, all rows, BIC (default = tuned) | 2.56 | 2.56 |
| NOTEARS, regime 0, λ1=0.1, w=0.3 (default) | 6.54 [95] | 6.54 [95] |
| NOTEARS, regime 0, λ1=0.3, w=0.1, cycles cut (tuned) | 7.23 | 7.23 |
| NOTEARS, all rows, λ1=0.1, w=0.3 (default) | 6.94 [99] | 6.94 [99] |
| NOTEARS, all rows, λ1=0.3, w=0.1, cycles cut (tuned) | 6.54 | 6.54 |
| GIES, known targets, BIC (default) | 0.00 | — |
| GIES, known targets, 2×BIC (tuned) | 0.00 | — |
| IGSP, known targets, α=1/n, α_inv=0.05 (default) | 0.00 | — |
| IGSP, known targets, α=0.01, α_inv=0.05 (tuned) | 0.00 | — |
| UT-IGSP, regimes, targets withheld, α=1/n, α_inv=0.05 (default) | 0.06 | 0.06 |
| UT-IGSP, regimes, targets withheld, α=0.001, α_inv=0.05 (tuned) | 0.05 | 0.05 |
| GnIES, regimes, targets withheld, BIC (default = tuned) | 0.52 | 0.52 |
| GnIES, all variables declared intervened, regimes, targets withheld, BIC (default) | 0.00 | 0.00 |
| GnIES, all variables declared intervened, regimes, targets withheld, 2×BIC (declared in advance) | 0.00 | 0.00 |

A share of successes counts a failure or timeout as no success, [k failed] their number. Other cells are means over the runs that finished, [k] their number when it is smaller.

### baselines_e3_n10: (e) seconds per dataset, mean / largest

| method | 10 nodes | 10 nodes, hidden targets |
|---|---|---|
| PC, regime 0, α=0.05 (default) | 0.030 / 0.46 | 0.012 / 0.02 |
| PC, regime 0, α=0.1 (tuned) | 0.013 / 0.02 | 0.013 / 0.02 |
| PC, all rows, α=0.05 (default) | 0.015 / 0.03 | 0.016 / 0.03 |
| PC, all rows, α=0.2 (tuned) | 0.019 / 0.03 | 0.019 / 0.03 |
| GES, regime 0, BIC (default) | 0.125 / 0.20 | 0.127 / 0.22 |
| GES, regime 0, 4×BIC (tuned) | 0.105 / 0.19 | 0.107 / 0.20 |
| GES, all rows, BIC (default = tuned) | 0.131 / 0.27 | 0.131 / 0.24 |
| NOTEARS, regime 0, λ1=0.1, w=0.3 (default) | 0.287 / 1.64 [95] | 0.286 / 1.64 [95] |
| NOTEARS, regime 0, λ1=0.3, w=0.1, cycles cut (tuned) | 0.205 / 0.95 | 0.206 / 0.96 |
| NOTEARS, all rows, λ1=0.1, w=0.3 (default) | 0.440 / 3.49 [99] | 0.440 / 3.44 [99] |
| NOTEARS, all rows, λ1=0.3, w=0.1, cycles cut (tuned) | 0.344 / 1.73 | 0.345 / 1.78 |
| GIES, known targets, BIC (default) | 0.093 / 0.16 | — |
| GIES, known targets, 2×BIC (tuned) | 0.092 / 0.15 | — |
| IGSP, known targets, α=1/n, α_inv=0.05 (default) | 0.019 / 0.40 | — |
| IGSP, known targets, α=0.01, α_inv=0.05 (tuned) | 0.006 / 0.01 | — |
| UT-IGSP, regimes, targets withheld, α=1/n, α_inv=0.05 (default) | 0.052 / 0.08 | 0.052 / 0.10 |
| UT-IGSP, regimes, targets withheld, α=0.001, α_inv=0.05 (tuned) | 0.049 / 0.09 | 0.049 / 0.09 |
| GnIES, regimes, targets withheld, BIC (default = tuned) | 11.508 / 29.35 | 11.490 / 29.45 |
| GnIES, all variables declared intervened, regimes, targets withheld, BIC (default) | 0.306 / 1.13 | 0.308 / 1.04 |
| GnIES, all variables declared intervened, regimes, targets withheld, 2×BIC (declared in advance) | 0.288 / 0.74 | 0.293 / 0.77 |

Wall time of the method's call alone, one process, over the runs that finished, [k] their number when it is smaller.

### baselines_e3_n10: NOTEARS on the standardised and on the raw scale, exact recovery (share) / structural Hamming distance between the answer and the true DAG (mean)

| method | 10 nodes | 10 nodes, hidden targets |
|---|---|---|
| NOTEARS, regime 0, λ1=0.1, w=0.3 (default) | 0.000 [5 failed] / 13.07 [95] | 0.000 [5 failed] / 13.07 [95] |
| NOTEARS, regime 0, λ1=0.3, w=0.1, cycles cut (tuned) | 0.000 / 12.81 | 0.000 / 12.81 |
| NOTEARS, all rows, λ1=0.1, w=0.3 (default) | 0.000 [1 failed] / 12.10 [99] | 0.000 [1 failed] / 12.10 [99] |
| NOTEARS, all rows, λ1=0.3, w=0.1, cycles cut (tuned) | 0.000 / 11.68 | 0.000 / 11.68 |
| NOTEARS, regime 0, raw scale, λ1=0.1, w=0.3 (default) | 0.120 / 3.68 | 0.120 / 3.68 |
| NOTEARS, all rows, raw scale, λ1=0.1, w=0.3 (default) | 0.420 / 1.83 | 0.420 / 1.83 |

Every method sees the rows of each regime centred and scaled by regime 0. The raw scale multiplies them back by the standard deviations of regime 0 before that scaling, so the variances grow along the causal order as the model makes them. The runs on the raw scale show how much of the result of NOTEARS that growth gives; they enter no comparison and no other table but those of failures.
A share of successes counts a failure or timeout as no success, [k failed] their number. Other cells are means over the runs that finished, [k] their number when it is smaller.

### baselines_e3_n10: McNemar on exact recovery against E4 regime ×2, declared in advance (e4_n10: the truth is the only minimiser of its exact minimum)

| method | 10 nodes | 10 nodes, hidden targets |
|---|---|---|
| PC, regime 0, α=0.05 (default) | 0:97 p=<1e-4 | 0:97 p=<1e-4 |
| PC, regime 0, α=0.1 (tuned) | 0:97 p=<1e-4 | 0:97 p=<1e-4 |
| PC, all rows, α=0.05 (default) | 0:97 p=<1e-4 | 0:97 p=<1e-4 |
| PC, all rows, α=0.2 (tuned) | 0:97 p=<1e-4 | 0:97 p=<1e-4 |
| GES, regime 0, BIC (default) | 0:97 p=<1e-4 | 0:97 p=<1e-4 |
| GES, regime 0, 4×BIC (tuned) | 0:97 p=<1e-4 | 0:97 p=<1e-4 |
| GES, all rows, BIC (default = tuned) | 0:97 p=<1e-4 | 0:97 p=<1e-4 |
| NOTEARS, regime 0, λ1=0.1, w=0.3 (default) | 0:97 p=<1e-4 | 0:97 p=<1e-4 |
| NOTEARS, regime 0, λ1=0.3, w=0.1, cycles cut (tuned) | 0:97 p=<1e-4 | 0:97 p=<1e-4 |
| NOTEARS, all rows, λ1=0.1, w=0.3 (default) | 0:97 p=<1e-4 | 0:97 p=<1e-4 |
| NOTEARS, all rows, λ1=0.3, w=0.1, cycles cut (tuned) | 0:97 p=<1e-4 | 0:97 p=<1e-4 |
| GIES, known targets, BIC (default) | 1:29 p=<1e-4 | — |
| GIES, known targets, 2×BIC (tuned) | 2:17 p=0.00073 | — |
| IGSP, known targets, α=1/n, α_inv=0.05 (default) | 0:84 p=<1e-4 | — |
| IGSP, known targets, α=0.01, α_inv=0.05 (tuned) | 0:82 p=<1e-4 | — |
| UT-IGSP, regimes, targets withheld, α=1/n, α_inv=0.05 (default) | 0:81 p=<1e-4 | 0:81 p=<1e-4 |
| UT-IGSP, regimes, targets withheld, α=0.001, α_inv=0.05 (tuned) | 1:87 p=<1e-4 | 1:87 p=<1e-4 |
| GnIES, regimes, targets withheld, BIC (default = tuned) | 0:57 p=<1e-4 | 0:57 p=<1e-4 |
| GnIES, all variables declared intervened, regimes, targets withheld, BIC (default) | 0:40 p=<1e-4 | 0:40 p=<1e-4 |
| GnIES, all variables declared intervened, regimes, targets withheld, 2×BIC (declared in advance) | 0:28 p=<1e-4 | 0:28 p=<1e-4 |

a:b = datasets where only the baseline is exact : where only the reference is; exact two-sided McNemar p-value, not corrected for the number of comparisons. A failure counts as no recovery on either side.

### baselines_e3_n10: McNemar on exact recovery against E4 pooled ×2, declared in advance (e4_n10: the truth is the only minimiser of its exact minimum)

| method | 10 nodes | 10 nodes, hidden targets |
|---|---|---|
| PC, regime 0, α=0.05 (default) | 0:99 p=<1e-4 | — |
| PC, regime 0, α=0.1 (tuned) | 0:99 p=<1e-4 | — |
| PC, all rows, α=0.05 (default) | 0:99 p=<1e-4 | — |
| PC, all rows, α=0.2 (tuned) | 0:99 p=<1e-4 | — |
| GES, regime 0, BIC (default) | 0:99 p=<1e-4 | — |
| GES, regime 0, 4×BIC (tuned) | 0:99 p=<1e-4 | — |
| GES, all rows, BIC (default = tuned) | 0:99 p=<1e-4 | — |
| NOTEARS, regime 0, λ1=0.1, w=0.3 (default) | 0:99 p=<1e-4 | — |
| NOTEARS, regime 0, λ1=0.3, w=0.1, cycles cut (tuned) | 0:99 p=<1e-4 | — |
| NOTEARS, all rows, λ1=0.1, w=0.3 (default) | 0:99 p=<1e-4 | — |
| NOTEARS, all rows, λ1=0.3, w=0.1, cycles cut (tuned) | 0:99 p=<1e-4 | — |
| GIES, known targets, BIC (default) | 0:30 p=<1e-4 | — |
| GIES, known targets, 2×BIC (tuned) | 0:17 p=<1e-4 | — |
| IGSP, known targets, α=1/n, α_inv=0.05 (default) | 0:86 p=<1e-4 | — |
| IGSP, known targets, α=0.01, α_inv=0.05 (tuned) | 0:84 p=<1e-4 | — |
| UT-IGSP, regimes, targets withheld, α=1/n, α_inv=0.05 (default) | 0:83 p=<1e-4 | — |
| UT-IGSP, regimes, targets withheld, α=0.001, α_inv=0.05 (tuned) | 0:88 p=<1e-4 | — |
| GnIES, regimes, targets withheld, BIC (default = tuned) | 0:59 p=<1e-4 | — |
| GnIES, all variables declared intervened, regimes, targets withheld, BIC (default) | 0:42 p=<1e-4 | — |
| GnIES, all variables declared intervened, regimes, targets withheld, 2×BIC (declared in advance) | 1:31 p=<1e-4 | — |

a:b = datasets where only the baseline is exact : where only the reference is; exact two-sided McNemar p-value, not corrected for the number of comparisons. A failure counts as no recovery on either side.
'—' also where the targets are hidden: pooled is declared for known targets only.

### baselines_e3_n10: McNemar on exact recovery against the final choice of MH uniform (e3p_n10_known, pooled + γ=ln(m)/2; e3p_n10_hidden, regime + γ=ln(m)/2: the graphs that tie its lowest loss are one, the truth)

| method | 10 nodes | 10 nodes, hidden targets |
|---|---|---|
| PC, regime 0, α=0.05 (default) | 0:99 p=<1e-4 | 0:96 p=<1e-4 |
| PC, regime 0, α=0.1 (tuned) | 0:99 p=<1e-4 | 0:96 p=<1e-4 |
| PC, all rows, α=0.05 (default) | 0:99 p=<1e-4 | 0:96 p=<1e-4 |
| PC, all rows, α=0.2 (tuned) | 0:99 p=<1e-4 | 0:96 p=<1e-4 |
| GES, regime 0, BIC (default) | 0:99 p=<1e-4 | 0:96 p=<1e-4 |
| GES, regime 0, 4×BIC (tuned) | 0:99 p=<1e-4 | 0:96 p=<1e-4 |
| GES, all rows, BIC (default = tuned) | 0:99 p=<1e-4 | 0:96 p=<1e-4 |
| NOTEARS, regime 0, λ1=0.1, w=0.3 (default) | 0:99 p=<1e-4 | 0:96 p=<1e-4 |
| NOTEARS, regime 0, λ1=0.3, w=0.1, cycles cut (tuned) | 0:99 p=<1e-4 | 0:96 p=<1e-4 |
| NOTEARS, all rows, λ1=0.1, w=0.3 (default) | 0:99 p=<1e-4 | 0:96 p=<1e-4 |
| NOTEARS, all rows, λ1=0.3, w=0.1, cycles cut (tuned) | 0:99 p=<1e-4 | 0:96 p=<1e-4 |
| GIES, known targets, BIC (default) | 0:30 p=<1e-4 | — |
| GIES, known targets, 2×BIC (tuned) | 0:17 p=<1e-4 | — |
| IGSP, known targets, α=1/n, α_inv=0.05 (default) | 0:86 p=<1e-4 | — |
| IGSP, known targets, α=0.01, α_inv=0.05 (tuned) | 0:84 p=<1e-4 | — |
| UT-IGSP, regimes, targets withheld, α=1/n, α_inv=0.05 (default) | 0:83 p=<1e-4 | 0:80 p=<1e-4 |
| UT-IGSP, regimes, targets withheld, α=0.001, α_inv=0.05 (tuned) | 0:88 p=<1e-4 | 1:86 p=<1e-4 |
| GnIES, regimes, targets withheld, BIC (default = tuned) | 0:59 p=<1e-4 | 0:56 p=<1e-4 |
| GnIES, all variables declared intervened, regimes, targets withheld, BIC (default) | 0:42 p=<1e-4 | 1:40 p=<1e-4 |
| GnIES, all variables declared intervened, regimes, targets withheld, 2×BIC (declared in advance) | 1:31 p=<1e-4 | 1:28 p=<1e-4 |

a:b = datasets where only the baseline is exact : where only the reference is; exact two-sided McNemar p-value, not corrected for the number of comparisons. A failure counts as no recovery on either side.

### baselines_e3_n10: H7, the greedy search of GnIES against the exact minimum of the score it searches (share of exact recovery)

| price | row | 10 nodes | 10 nodes, hidden targets |
|---|---|---|---|
| BIC | GnIES, all variables declared intervened: greedy search | 0.570 | 0.570 |
| BIC | the score GnIES searches, each regime centred by its own mean: exact minimum | 0.760 | 0.760 |
| BIC | datasets on which the exact minimum of the score GnIES searches is tied | 0 | 0 |
| BIC | the paper's regime score, one intercept shared by the regimes: exact minimum | 0.750 | 0.750 |
| BIC | greedy : exact minimum of the same score | 0:19 p=<1e-4 | 0:19 p=<1e-4 |
| BIC | own means : shared intercept, exact minima | 2:1 p=1 | 2:1 p=1 |
| 2×BIC | GnIES, all variables declared intervened: greedy search | 0.690 | 0.690 |
| 2×BIC | the score GnIES searches, each regime centred by its own mean: exact minimum | 0.970 | 0.970 |
| 2×BIC | datasets on which the exact minimum of the score GnIES searches is tied | 0 | 0 |
| 2×BIC | the paper's regime score, one intercept shared by the regimes: exact minimum | 0.970 | 0.970 |
| 2×BIC | greedy : exact minimum of the same score | 0:28 p=<1e-4 | 0:28 p=<1e-4 |
| 2×BIC | own means : shared intercept, exact minima | 0:0 p=1 | 0:0 p=1 |

With every variable declared intervened GnIES searches the likelihood of the regimes centred by their own means, one noise variance per regime, at a price per edge of c times the BIC price ln(N)/2 (N all rows). Where every regime enters the fit of every node, the loss of the paper's regime score on the same centred rows is minus that score up to a constant, one for all graphs, at a common optimum of the inner fit of the coefficients and the noise variances. The package's inner fit with its default settings, at most 10 alternating steps from the pooled fit, may stop above the minimum, while the paper's runs to convergence; so the first two rows differ by GnIES's search as the package runs it: the greedy search over graphs together with the package's inner fit. In every condition here every regime enters the fit of every node, so the second row is the exact minimum of the likelihood that GnIES searches.
GnIES is right when its answer, a single DAG with every variable declared intervened, is the truth; a criterion when the truth is its unique minimiser. So an exact minimum that the truth shares with other graphs counts as no recovery, while the greedy answer, one graph, counts whenever it is the truth; the rows of ties count, per column, the datasets where the exact minimum of the score GnIES searches has more than one minimiser, over the runs that finished. A failure counts as no recovery and is counted in brackets.
a:b = datasets where only the first row is right : where only the second is; exact two-sided McNemar p-value, not corrected for the number of comparisons.
Criteria (e4_n10): 'regime, own shift ×1', 'regime ×1', 'regime, own shift ×2', 'regime ×2'.

### baselines_e3_n10: failures and timeouts (variant, cause, count)

| variant | cause | count |
|---|---|---|
| NOTEARS, regime 0, λ1=0.1, w=0.3 (default) | ValueError: NOTEARS left a cycle at threshold 0.3 [baselines.py:586] | 10 |
| NOTEARS, all rows, λ1=0.1, w=0.3 (default) | ValueError: NOTEARS left a cycle at threshold 0.3 [baselines.py:586] | 2 |

### baselines_e3_n10: not run, the design is refused (variant, reason, count)

| variant | cause | count |
|---|---|---|
| GIES, known targets, BIC (default) | the targets are hidden | 100 |
| GIES, known targets, 2×BIC (tuned) | the targets are hidden | 100 |
| IGSP, known targets, α=1/n, α_inv=0.05 (default) | the targets are hidden | 100 |
| IGSP, known targets, α=0.01, α_inv=0.05 (tuned) | the targets are hidden | 100 |
