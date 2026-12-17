### E4 e4tune_n5: the multiplier c* chosen on 30 tuning datasets of seed 20261230, 5 nodes: share of unique minimiser = truth / mean Hamming distance over the listed minimisers (at most 1024)

| score | targets | c=0.25 | c=0.5 | c=1 | c=2 | c=4 | c* |
|---|---|---|---|---|---|---|---|
| observational | known | 0.000 / 2.82 | 0.000 / 1.95 | 0.033 / 1.26 | 0.033 / 1.21 | 0.033 / 1.24 | 2 |
| pooled | known | 0.067 / 1.80 | 0.400 / 0.83 | 0.867 / 0.17 | 1.000 / 0.00 | 1.000 / 0.00 | 2 |
| regime | known | 0.100 / 1.80 | 0.533 / 0.77 | 0.867 / 0.17 | 0.967 / 0.03 | 0.967 / 0.03 | 2 |
| observational | hidden | 0.000 / 2.82 | 0.000 / 1.95 | 0.033 / 1.26 | 0.033 / 1.21 | 0.033 / 1.24 | 2 |
| pooled | hidden | 0.000 / 2.61 | 0.033 / 1.67 | 0.033 / 1.18 | 0.033 / 1.13 | 0.033 / 1.13 | 2 |
| regime | hidden | 0.100 / 1.80 | 0.533 / 0.77 | 0.867 / 0.17 | 0.967 / 0.03 | 0.967 / 0.03 | 2 |

Rule of the literature baselines: among the multipliers at which the score ran on at least one tuning dataset (one at which it failed on every tuning dataset has no result and is not eligible), the largest share, then the smallest distance, then c = 1, then the first of the grid. A share or a distance ties with the best one when it is equal up to rounding: within 1e-9 times the larger of 1 and the best one. A failure counts as a miss at the largest distance, [k failed] the failed datasets. A tuning dataset that could not be built counts as a failed run of every score at every multiplier, as in the tuning of the baselines, so that every multiplier is judged on the same datasets (the tuning of the genetic algorithms leaves out instead a dataset without an exact reference).

### E4 e4tune_n8: the multiplier c* chosen on 30 tuning datasets of seed 20261230, 8 nodes: share of unique minimiser = truth / mean Hamming distance over the listed minimisers (at most 1024)

| score | targets | c=0.25 | c=0.5 | c=1 | c=2 | c=4 | c* |
|---|---|---|---|---|---|---|---|
| observational | known | 0.000 / 8.16 | 0.000 / 6.07 | 0.033 / 2.48 | 0.033 / 2.44 | 0.033 / 3.05 | 2 |
| pooled | known | 0.000 / 4.43 | 0.333 / 1.40 | 0.833 / 0.20 | 1.000 / 0.00 | 1.000 / 0.00 | 2 |
| regime | known | 0.000 / 4.30 | 0.233 / 1.43 | 0.800 / 0.20 | 1.000 / 0.00 | 0.967 / 0.07 | 2 |
| observational | hidden | 0.000 / 8.16 | 0.000 / 6.07 | 0.033 / 2.48 | 0.033 / 2.44 | 0.033 / 3.05 | 2 |
| pooled | hidden | 0.000 / 4.78 | 0.000 / 2.49 | 0.067 / 1.70 | 0.067 / 1.88 | 0.067 / 2.00 | 1 |
| regime | hidden | 0.000 / 4.30 | 0.233 / 1.43 | 0.800 / 0.20 | 1.000 / 0.00 | 0.967 / 0.07 | 2 |

Rule of the literature baselines: among the multipliers at which the score ran on at least one tuning dataset (one at which it failed on every tuning dataset has no result and is not eligible), the largest share, then the smallest distance, then c = 1, then the first of the grid. A share or a distance ties with the best one when it is equal up to rounding: within 1e-9 times the larger of 1 and the best one. A failure counts as a miss at the largest distance, [k failed] the failed datasets. A tuning dataset that could not be built counts as a failed run of every score at every multiplier, as in the tuning of the baselines, so that every multiplier is judged on the same datasets (the tuning of the genetic algorithms leaves out instead a dataset without an exact reference).

### E4 e4tune_n10: the multiplier c* chosen on 30 tuning datasets of seed 20261230, 10 nodes: share of unique minimiser = truth / mean Hamming distance over the listed minimisers (at most 1024)

| score | targets | c=0.25 | c=0.5 | c=1 | c=2 | c=4 | c* |
|---|---|---|---|---|---|---|---|
| observational | known | 0.000 / 11.00 | 0.000 / 6.24 | 0.033 / 3.23 | 0.033 / 2.49 | 0.033 / 2.85 | 2 |
| pooled | known | 0.000 / 7.17 | 0.067 / 2.67 | 0.733 / 0.27 | 1.000 / 0.00 | 1.000 / 0.00 | 2 |
| regime | known | 0.000 / 7.40 | 0.100 / 2.47 | 0.800 / 0.20 | 0.967 / 0.03 | 0.967 / 0.03 | 2 |
| observational | hidden | 0.000 / 11.00 | 0.000 / 6.24 | 0.033 / 3.23 | 0.033 / 2.49 | 0.033 / 2.85 | 2 |
| pooled | hidden | 0.000 / 7.23 | 0.000 / 3.24 | 0.067 / 1.44 | 0.067 / 1.52 | 0.067 / 2.01 | 1 |
| regime | hidden | 0.000 / 7.40 | 0.100 / 2.47 | 0.800 / 0.20 | 0.967 / 0.03 | 0.967 / 0.03 | 2 |

Rule of the literature baselines: among the multipliers at which the score ran on at least one tuning dataset (one at which it failed on every tuning dataset has no result and is not eligible), the largest share, then the smallest distance, then c = 1, then the first of the grid. A share or a distance ties with the best one when it is equal up to rounding: within 1e-9 times the larger of 1 and the best one. A failure counts as a miss at the largest distance, [k failed] the failed datasets. A tuning dataset that could not be built counts as a failed run of every score at every multiplier, as in the tuning of the baselines, so that every multiplier is judged on the same datasets (the tuning of the genetic algorithms leaves out instead a dataset without an exact reference).

### E4, 5 nodes: the truth is the unique minimiser

| criterion | base | rows 100/33 | rows 1000/333 | 2 random targets | 1 random target | α=0.5 | α=2 | do | noise, hidden targets | rows 100/33, hidden targets | rows 1000/333, hidden targets | 2 random targets, hidden targets | 1 random target, hidden targets | α=0.5, hidden targets | α=2, hidden targets | do, hidden targets |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| observational ×1 | 0.135 | 0.120 | 0.155 | 0.135 | 0.135 | 0.135 | 0.135 | 0.135 | 0.135 | 0.120 | 0.155 | 0.135 | 0.135 | 0.135 | 0.135 | 0.135 |
| observational ×2 | 0.155 | 0.130 | 0.160 | 0.155 | 0.155 | 0.155 | 0.155 | 0.155 | 0.155 | 0.130 | 0.160 | 0.155 | 0.155 | 0.155 | 0.155 | 0.155 |
| observational ×c* (c* = 2 known, 2 hidden) | 0.155 | 0.130 | 0.160 | 0.155 | 0.155 | 0.155 | 0.155 | 0.155 | 0.155 | 0.130 | 0.160 | 0.155 | 0.155 | 0.155 | 0.155 | 0.155 |
| observational + W λ=1 | 0.840 | 0.635 | 0.950 | 0.610 | 0.535 | 0.610 | 0.895 | 0.895 | 0.840 | 0.635 | 0.950 | 0.610 | 0.535 | 0.610 | 0.895 | 0.485 |
| pooled ×1 | 0.910 | 0.800 | 0.960 | 0.445 | 0.295 | 0.825 | 0.900 | 0.910 | 0.145 | 0.145 | 0.165 | 0.145 | 0.140 | 0.155 | 0.135 | 0.140 |
| pooled ×2 | 0.995 | 0.960 | 1.000 | 0.490 | 0.315 | 0.910 | 0.995 | 0.995 | 0.160 | 0.145 | 0.165 | 0.155 | 0.145 | 0.160 | 0.160 | 0.160 |
| pooled ×c* (c* = 2 known, 2 hidden) | 0.995 | 0.960 | 1.000 | 0.490 | 0.315 | 0.910 | 0.995 | 0.995 | 0.160 | 0.145 | 0.165 | 0.155 | 0.145 | 0.160 | 0.160 | 0.160 |
| pooled + W λ=1 | 0.990 | 0.935 | 0.995 | 0.660 | 0.530 | 0.905 | 0.995 | 0.980 | 0.880 | 0.705 | 0.965 | 0.635 | 0.525 | 0.630 | 0.925 | 0.495 |
| regime ×1 | 0.910 | 0.810 | 0.965 | 0.640 | 0.470 | 0.700 | 0.905 | 0.905 | 0.910 | 0.810 | 0.965 | 0.640 | 0.470 | 0.700 | 0.905 | 0.390 |
| regime ×2 | 0.995 | 0.910 | 1.000 | 0.715 | 0.530 | 0.770 | 1.000 | 0.990 | 0.995 | 0.910 | 1.000 | 0.715 | 0.530 | 0.770 | 1.000 | 0.415 |
| regime ×c* (c* = 2 known, 2 hidden) | 0.995 | 0.910 | 1.000 | 0.715 | 0.530 | 0.770 | 1.000 | 0.990 | 0.995 | 0.910 | 1.000 | 0.715 | 0.530 | 0.770 | 1.000 | 0.415 |
| regime + W λ=1 | 0.990 | 0.895 | 0.995 | 0.705 | 0.525 | 0.770 | 0.990 | 0.985 | 0.990 | 0.895 | 0.995 | 0.705 | 0.525 | 0.770 | 0.990 | 0.410 |

A share of successes is over the datasets of the condition that have a true graph and whose design the scorer accepts, a failed run counted as no success: [n] is their number when it is smaller than the datasets of the condition, [k failed] the failed runs among them. Other cells are over the runs that finished, [k] their number when it is smaller.

### E4, 5 nodes: chance that a minimiser drawn at random is the truth (1 / number of minimisers when the truth is among them, else 0), mean

| criterion | base | rows 100/33 | rows 1000/333 | 2 random targets | 1 random target | α=0.5 | α=2 | do | noise, hidden targets | rows 100/33, hidden targets | rows 1000/333, hidden targets | 2 random targets, hidden targets | 1 random target, hidden targets | α=0.5, hidden targets | α=2, hidden targets | do, hidden targets |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| observational ×1 | 0.334 | 0.261 | 0.372 | 0.334 | 0.334 | 0.334 | 0.334 | 0.334 | 0.334 | 0.261 | 0.372 | 0.334 | 0.334 | 0.334 | 0.334 | 0.334 |
| observational ×2 | 0.389 | 0.329 | 0.395 | 0.389 | 0.389 | 0.389 | 0.389 | 0.389 | 0.389 | 0.329 | 0.395 | 0.389 | 0.389 | 0.389 | 0.389 | 0.389 |
| observational ×c* (c* = 2 known, 2 hidden) | 0.389 | 0.329 | 0.395 | 0.389 | 0.389 | 0.389 | 0.389 | 0.389 | 0.389 | 0.329 | 0.395 | 0.389 | 0.389 | 0.389 | 0.389 | 0.389 |
| observational + W λ=1 | 0.840 | 0.635 | 0.950 | 0.610 | 0.535 | 0.610 | 0.895 | 0.895 | 0.840 | 0.635 | 0.950 | 0.610 | 0.535 | 0.610 | 0.895 | 0.485 |
| pooled ×1 | 0.910 | 0.800 | 0.960 | 0.599 | 0.479 | 0.825 | 0.900 | 0.910 | 0.360 | 0.342 | 0.400 | 0.355 | 0.353 | 0.370 | 0.362 | 0.346 |
| pooled ×2 | 0.995 | 0.960 | 1.000 | 0.664 | 0.529 | 0.910 | 0.995 | 0.995 | 0.396 | 0.368 | 0.407 | 0.385 | 0.377 | 0.396 | 0.394 | 0.393 |
| pooled ×c* (c* = 2 known, 2 hidden) | 0.995 | 0.960 | 1.000 | 0.664 | 0.529 | 0.910 | 0.995 | 0.995 | 0.396 | 0.368 | 0.407 | 0.385 | 0.377 | 0.396 | 0.394 | 0.393 |
| pooled + W λ=1 | 0.990 | 0.935 | 0.995 | 0.660 | 0.530 | 0.905 | 0.995 | 0.980 | 0.880 | 0.705 | 0.965 | 0.635 | 0.525 | 0.630 | 0.925 | 0.495 |
| regime ×1 | 0.910 | 0.810 | 0.965 | 0.640 | 0.470 | 0.700 | 0.905 | 0.905 | 0.910 | 0.810 | 0.965 | 0.640 | 0.470 | 0.700 | 0.905 | 0.390 |
| regime ×2 | 0.995 | 0.910 | 1.000 | 0.715 | 0.530 | 0.770 | 1.000 | 0.990 | 0.995 | 0.910 | 1.000 | 0.715 | 0.530 | 0.770 | 1.000 | 0.415 |
| regime ×c* (c* = 2 known, 2 hidden) | 0.995 | 0.910 | 1.000 | 0.715 | 0.530 | 0.770 | 1.000 | 0.990 | 0.995 | 0.910 | 1.000 | 0.715 | 0.530 | 0.770 | 1.000 | 0.415 |
| regime + W λ=1 | 0.990 | 0.895 | 0.995 | 0.705 | 0.525 | 0.770 | 0.990 | 0.985 | 0.990 | 0.895 | 0.995 | 0.705 | 0.525 | 0.770 | 0.990 | 0.410 |

A share of successes is over the datasets of the condition that have a true graph and whose design the scorer accepts, a failed run counted as no success: [n] is their number when it is smaller than the datasets of the condition, [k failed] the failed runs among them. Other cells are over the runs that finished, [k] their number when it is smaller.

### E4, 5 nodes: the truth is among the minimisers (ties count)

| criterion | base | rows 100/33 | rows 1000/333 | 2 random targets | 1 random target | α=0.5 | α=2 | do | noise, hidden targets | rows 100/33, hidden targets | rows 1000/333, hidden targets | 2 random targets, hidden targets | 1 random target, hidden targets | α=0.5, hidden targets | α=2, hidden targets | do, hidden targets |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| observational ×1 | 0.750 | 0.570 | 0.850 | 0.750 | 0.750 | 0.750 | 0.750 | 0.750 | 0.750 | 0.570 | 0.850 | 0.750 | 0.750 | 0.750 | 0.750 | 0.750 |
| observational ×2 | 0.860 | 0.715 | 0.900 | 0.860 | 0.860 | 0.860 | 0.860 | 0.860 | 0.860 | 0.715 | 0.900 | 0.860 | 0.860 | 0.860 | 0.860 | 0.860 |
| observational ×c* (c* = 2 known, 2 hidden) | 0.860 | 0.715 | 0.900 | 0.860 | 0.860 | 0.860 | 0.860 | 0.860 | 0.860 | 0.715 | 0.900 | 0.860 | 0.860 | 0.860 | 0.860 | 0.860 |
| observational + W λ=1 | 0.840 | 0.635 | 0.950 | 0.610 | 0.535 | 0.610 | 0.895 | 0.895 | 0.840 | 0.635 | 0.950 | 0.610 | 0.535 | 0.610 | 0.895 | 0.485 |
| pooled ×1 | 0.910 | 0.800 | 0.960 | 0.775 | 0.760 | 0.825 | 0.900 | 0.910 | 0.825 | 0.755 | 0.920 | 0.820 | 0.800 | 0.830 | 0.840 | 0.790 |
| pooled ×2 | 0.995 | 0.960 | 1.000 | 0.860 | 0.850 | 0.910 | 0.995 | 0.995 | 0.900 | 0.820 | 0.935 | 0.875 | 0.850 | 0.890 | 0.885 | 0.880 |
| pooled ×c* (c* = 2 known, 2 hidden) | 0.995 | 0.960 | 1.000 | 0.860 | 0.850 | 0.910 | 0.995 | 0.995 | 0.900 | 0.820 | 0.935 | 0.875 | 0.850 | 0.890 | 0.885 | 0.880 |
| pooled + W λ=1 | 0.990 | 0.935 | 0.995 | 0.660 | 0.530 | 0.905 | 0.995 | 0.980 | 0.880 | 0.705 | 0.965 | 0.635 | 0.525 | 0.630 | 0.925 | 0.495 |
| regime ×1 | 0.910 | 0.810 | 0.965 | 0.640 | 0.470 | 0.700 | 0.905 | 0.905 | 0.910 | 0.810 | 0.965 | 0.640 | 0.470 | 0.700 | 0.905 | 0.390 |
| regime ×2 | 0.995 | 0.910 | 1.000 | 0.715 | 0.530 | 0.770 | 1.000 | 0.990 | 0.995 | 0.910 | 1.000 | 0.715 | 0.530 | 0.770 | 1.000 | 0.415 |
| regime ×c* (c* = 2 known, 2 hidden) | 0.995 | 0.910 | 1.000 | 0.715 | 0.530 | 0.770 | 1.000 | 0.990 | 0.995 | 0.910 | 1.000 | 0.715 | 0.530 | 0.770 | 1.000 | 0.415 |
| regime + W λ=1 | 0.990 | 0.895 | 0.995 | 0.705 | 0.525 | 0.770 | 0.990 | 0.985 | 0.990 | 0.895 | 0.995 | 0.705 | 0.525 | 0.770 | 0.990 | 0.410 |

A share of successes is over the datasets of the condition that have a true graph and whose design the scorer accepts, a failed run counted as no success: [n] is their number when it is smaller than the datasets of the condition, [k failed] the failed runs among them. Other cells are over the runs that finished, [k] their number when it is smaller.

### E4, 5 nodes: number of tied minimisers, mean

| criterion | base | rows 100/33 | rows 1000/333 | 2 random targets | 1 random target | α=0.5 | α=2 | do | noise, hidden targets | rows 100/33, hidden targets | rows 1000/333, hidden targets | 2 random targets, hidden targets | 1 random target, hidden targets | α=0.5, hidden targets | α=2, hidden targets | do, hidden targets |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| observational ×1 | 3.29 | 3.23 | 3.49 | 3.29 | 3.29 | 3.29 | 3.29 | 3.29 | 3.29 | 3.23 | 3.49 | 3.29 | 3.29 | 3.29 | 3.29 | 3.29 |
| observational ×2 | 3.23 | 3.15 | 3.41 | 3.23 | 3.23 | 3.23 | 3.23 | 3.23 | 3.23 | 3.15 | 3.41 | 3.23 | 3.23 | 3.23 | 3.23 | 3.23 |
| observational ×c* (c* = 2 known, 2 hidden) | 3.23 | 3.15 | 3.41 | 3.23 | 3.23 | 3.23 | 3.23 | 3.23 | 3.23 | 3.15 | 3.41 | 3.23 | 3.23 | 3.23 | 3.23 | 3.23 |
| observational + W λ=1 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 |
| pooled ×1 | 1.00 | 1.00 | 1.00 | 1.49 | 2.12 | 1.00 | 1.00 | 1.00 | 3.44 | 3.22 | 3.55 | 3.47 | 3.42 | 3.37 | 3.46 | 3.37 |
| pooled ×2 | 1.00 | 1.00 | 1.00 | 1.50 | 2.13 | 1.00 | 1.00 | 1.00 | 3.37 | 3.15 | 3.49 | 3.42 | 3.41 | 3.33 | 3.40 | 3.27 |
| pooled ×c* (c* = 2 known, 2 hidden) | 1.00 | 1.00 | 1.00 | 1.50 | 2.13 | 1.00 | 1.00 | 1.00 | 3.37 | 3.15 | 3.49 | 3.42 | 3.41 | 3.33 | 3.40 | 3.27 |
| pooled + W λ=1 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 |
| regime ×1 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 |
| regime ×2 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 |
| regime ×c* (c* = 2 known, 2 hidden) | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 |
| regime + W λ=1 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 |

A share of successes is over the datasets of the condition that have a true graph and whose design the scorer accepts, a failed run counted as no success: [n] is their number when it is smaller than the datasets of the condition, [k failed] the failed runs among them. Other cells are over the runs that finished, [k] their number when it is smaller.

### E4, 5 nodes: the truth is the unique minimiser against the multiplier c of the price of an edge

| score | condition | c=0.25 | c=0.5 | c=1 | c=1.5 | c=2 | c=2.5 | c=3 | c=4 | c=5 | c=7 | W λ=1 | c nearest W |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| observational | base | 0.035 | 0.095 | 0.135 | 0.155 | 0.155 | 0.155 | 0.155 | 0.155 | 0.150 | 0.120 | 0.840 | 1.5/2/2.5/3/4 |
| observational | rows 100/33 | 0.035 | 0.060 | 0.120 | 0.125 | 0.130 | 0.115 | 0.115 | 0.105 | 0.090 | 0.080 | 0.635 | 2 |
| observational | rows 1000/333 | 0.035 | 0.100 | 0.155 | 0.160 | 0.160 | 0.165 | 0.165 | 0.165 | 0.165 | 0.165 | 0.950 | 2.5/3/4/5/7 |
| observational | 2 random targets | 0.035 | 0.095 | 0.135 | 0.155 | 0.155 | 0.155 | 0.155 | 0.155 | 0.150 | 0.120 | 0.610 | 1.5/2/2.5/3/4 |
| observational | 1 random target | 0.035 | 0.095 | 0.135 | 0.155 | 0.155 | 0.155 | 0.155 | 0.155 | 0.150 | 0.120 | 0.535 | 1.5/2/2.5/3/4 |
| observational | α=0.5 | 0.035 | 0.095 | 0.135 | 0.155 | 0.155 | 0.155 | 0.155 | 0.155 | 0.150 | 0.120 | 0.610 | 1.5/2/2.5/3/4 |
| observational | α=2 | 0.035 | 0.095 | 0.135 | 0.155 | 0.155 | 0.155 | 0.155 | 0.155 | 0.150 | 0.120 | 0.895 | 1.5/2/2.5/3/4 |
| observational | do | 0.035 | 0.095 | 0.135 | 0.155 | 0.155 | 0.155 | 0.155 | 0.155 | 0.150 | 0.120 | 0.895 | 1.5/2/2.5/3/4 |
| observational | noise, hidden targets | 0.035 | 0.095 | 0.135 | 0.155 | 0.155 | 0.155 | 0.155 | 0.155 | 0.150 | 0.120 | 0.840 | 1.5/2/2.5/3/4 |
| observational | rows 100/33, hidden targets | 0.035 | 0.060 | 0.120 | 0.125 | 0.130 | 0.115 | 0.115 | 0.105 | 0.090 | 0.080 | 0.635 | 2 |
| observational | rows 1000/333, hidden targets | 0.035 | 0.100 | 0.155 | 0.160 | 0.160 | 0.165 | 0.165 | 0.165 | 0.165 | 0.165 | 0.950 | 2.5/3/4/5/7 |
| observational | 2 random targets, hidden targets | 0.035 | 0.095 | 0.135 | 0.155 | 0.155 | 0.155 | 0.155 | 0.155 | 0.150 | 0.120 | 0.610 | 1.5/2/2.5/3/4 |
| observational | 1 random target, hidden targets | 0.035 | 0.095 | 0.135 | 0.155 | 0.155 | 0.155 | 0.155 | 0.155 | 0.150 | 0.120 | 0.535 | 1.5/2/2.5/3/4 |
| observational | α=0.5, hidden targets | 0.035 | 0.095 | 0.135 | 0.155 | 0.155 | 0.155 | 0.155 | 0.155 | 0.150 | 0.120 | 0.610 | 1.5/2/2.5/3/4 |
| observational | α=2, hidden targets | 0.035 | 0.095 | 0.135 | 0.155 | 0.155 | 0.155 | 0.155 | 0.155 | 0.150 | 0.120 | 0.895 | 1.5/2/2.5/3/4 |
| observational | do, hidden targets | 0.035 | 0.095 | 0.135 | 0.155 | 0.155 | 0.155 | 0.155 | 0.155 | 0.150 | 0.120 | 0.485 | 1.5/2/2.5/3/4 |
| pooled | base | 0.180 | 0.465 | 0.910 | 0.990 | 0.995 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 0.990 | 1.5 |
| pooled | rows 100/33 | 0.095 | 0.335 | 0.800 | 0.920 | 0.960 | 0.960 | 0.950 | 0.935 | 0.910 | 0.830 | 0.935 | 4 |
| pooled | rows 1000/333 | 0.245 | 0.640 | 0.960 | 0.995 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 0.995 | 1.5 |
| pooled | 2 random targets | 0.085 | 0.235 | 0.445 | 0.475 | 0.490 | 0.490 | 0.490 | 0.480 | 0.475 | 0.470 | 0.660 | 2/2.5/3 |
| pooled | 1 random target | 0.055 | 0.155 | 0.295 | 0.315 | 0.315 | 0.320 | 0.320 | 0.325 | 0.320 | 0.290 | 0.530 | 4 |
| pooled | α=0.5 | 0.190 | 0.470 | 0.825 | 0.900 | 0.910 | 0.915 | 0.915 | 0.910 | 0.905 | 0.885 | 0.905 | 5 |
| pooled | α=2 | 0.140 | 0.435 | 0.900 | 0.990 | 0.995 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 0.995 | 2 |
| pooled | do | 0.160 | 0.515 | 0.910 | 0.980 | 0.995 | 1.000 | 1.000 | 1.000 | 1.000 | 0.995 | 0.980 | 1.5 |
| pooled | noise, hidden targets | 0.035 | 0.085 | 0.145 | 0.155 | 0.160 | 0.160 | 0.160 | 0.160 | 0.160 | 0.150 | 0.880 | 2/2.5/3/4/5 |
| pooled | rows 100/33, hidden targets | 0.020 | 0.085 | 0.145 | 0.140 | 0.145 | 0.145 | 0.140 | 0.135 | 0.120 | 0.110 | 0.705 | 1/2/2.5 |
| pooled | rows 1000/333, hidden targets | 0.045 | 0.110 | 0.165 | 0.165 | 0.165 | 0.165 | 0.165 | 0.165 | 0.165 | 0.165 | 0.965 | 1/1.5/2/2.5/3/4/5/7 |
| pooled | 2 random targets, hidden targets | 0.045 | 0.115 | 0.145 | 0.155 | 0.155 | 0.150 | 0.150 | 0.150 | 0.145 | 0.145 | 0.635 | 1.5/2 |
| pooled | 1 random target, hidden targets | 0.035 | 0.080 | 0.140 | 0.145 | 0.145 | 0.150 | 0.150 | 0.150 | 0.150 | 0.135 | 0.525 | 2.5/3/4/5 |
| pooled | α=0.5, hidden targets | 0.030 | 0.095 | 0.155 | 0.160 | 0.160 | 0.165 | 0.165 | 0.165 | 0.165 | 0.160 | 0.630 | 2.5/3/4/5 |
| pooled | α=2, hidden targets | 0.055 | 0.095 | 0.135 | 0.160 | 0.160 | 0.160 | 0.160 | 0.160 | 0.155 | 0.155 | 0.925 | 1.5/2/2.5/3/4 |
| pooled | do, hidden targets | 0.020 | 0.085 | 0.140 | 0.155 | 0.160 | 0.160 | 0.160 | 0.155 | 0.155 | 0.155 | 0.495 | 2/2.5/3 |
| regime | base | 0.185 | 0.525 | 0.910 | 0.985 | 0.995 | 1.000 | 1.000 | 1.000 | 1.000 | 0.985 | 0.990 | 1.5/2/7 |
| regime | rows 100/33 | 0.115 | 0.355 | 0.810 | 0.900 | 0.910 | 0.905 | 0.900 | 0.865 | 0.825 | 0.755 | 0.895 | 1.5/3 |
| regime | rows 1000/333 | 0.245 | 0.685 | 0.965 | 0.995 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 0.995 | 1.5 |
| regime | 2 random targets | 0.115 | 0.330 | 0.640 | 0.710 | 0.715 | 0.715 | 0.700 | 0.690 | 0.685 | 0.670 | 0.705 | 1.5/3 |
| regime | 1 random target | 0.075 | 0.245 | 0.470 | 0.520 | 0.530 | 0.535 | 0.530 | 0.520 | 0.520 | 0.480 | 0.525 | 1.5/2/3/4/5 |
| regime | α=0.5 | 0.145 | 0.410 | 0.700 | 0.760 | 0.770 | 0.765 | 0.760 | 0.760 | 0.760 | 0.730 | 0.770 | 2 |
| regime | α=2 | 0.140 | 0.450 | 0.905 | 0.985 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 0.990 | 1.5 |
| regime | do | 0.150 | 0.480 | 0.905 | 0.985 | 0.990 | 1.000 | 1.000 | 1.000 | 1.000 | 0.995 | 0.985 | 1.5 |
| regime | noise, hidden targets | 0.185 | 0.525 | 0.910 | 0.985 | 0.995 | 1.000 | 1.000 | 1.000 | 1.000 | 0.985 | 0.990 | 1.5/2/7 |
| regime | rows 100/33, hidden targets | 0.115 | 0.355 | 0.810 | 0.900 | 0.910 | 0.905 | 0.900 | 0.865 | 0.825 | 0.755 | 0.895 | 1.5/3 |
| regime | rows 1000/333, hidden targets | 0.245 | 0.685 | 0.965 | 0.995 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 0.995 | 1.5 |
| regime | 2 random targets, hidden targets | 0.115 | 0.330 | 0.640 | 0.710 | 0.715 | 0.715 | 0.700 | 0.690 | 0.685 | 0.670 | 0.705 | 1.5/3 |
| regime | 1 random target, hidden targets | 0.075 | 0.245 | 0.470 | 0.520 | 0.530 | 0.535 | 0.530 | 0.520 | 0.520 | 0.480 | 0.525 | 1.5/2/3/4/5 |
| regime | α=0.5, hidden targets | 0.145 | 0.410 | 0.700 | 0.760 | 0.770 | 0.765 | 0.760 | 0.760 | 0.760 | 0.730 | 0.770 | 2 |
| regime | α=2, hidden targets | 0.140 | 0.450 | 0.905 | 0.985 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 0.990 | 1.5 |
| regime | do, hidden targets | 0.055 | 0.200 | 0.390 | 0.415 | 0.415 | 0.425 | 0.425 | 0.425 | 0.425 | 0.415 | 0.410 | 1.5/2/7 |
| regime, own shift | base | 0.175 | 0.525 | 0.905 | 0.985 | 0.995 | 1.000 | 1.000 | 1.000 | 1.000 | 0.990 | — | — |
| regime, own shift | rows 100/33 | 0.090 | 0.350 | 0.795 | 0.900 | 0.900 | 0.900 | 0.890 | 0.865 | 0.830 | 0.760 | — | — |
| regime, own shift | rows 1000/333 | 0.250 | 0.680 | 0.965 | 0.995 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | — | — |
| regime, own shift | 2 random targets | 0.135 | 0.330 | 0.620 | 0.695 | 0.700 | 0.700 | 0.685 | 0.675 | 0.670 | 0.655 | — | — |
| regime, own shift | 1 random target | 0.070 | 0.240 | 0.480 | 0.540 | 0.550 | 0.550 | 0.545 | 0.535 | 0.535 | 0.495 | — | — |
| regime, own shift | α=0.5 | 0.150 | 0.400 | 0.695 | 0.760 | 0.770 | 0.765 | 0.760 | 0.760 | 0.760 | 0.725 | — | — |
| regime, own shift | α=2 | 0.135 | 0.440 | 0.900 | 0.985 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | — | — |
| regime, own shift | do | 0.150 | 0.490 | 0.915 | 0.985 | 0.990 | 1.000 | 1.000 | 1.000 | 1.000 | 0.995 | — | — |
| regime, own shift | noise, hidden targets | 0.175 | 0.525 | 0.905 | 0.985 | 0.995 | 1.000 | 1.000 | 1.000 | 1.000 | 0.990 | — | — |
| regime, own shift | rows 100/33, hidden targets | 0.090 | 0.350 | 0.795 | 0.900 | 0.900 | 0.900 | 0.890 | 0.865 | 0.830 | 0.760 | — | — |
| regime, own shift | rows 1000/333, hidden targets | 0.250 | 0.680 | 0.965 | 0.995 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | — | — |
| regime, own shift | 2 random targets, hidden targets | 0.135 | 0.330 | 0.620 | 0.695 | 0.700 | 0.700 | 0.685 | 0.675 | 0.670 | 0.655 | — | — |
| regime, own shift | 1 random target, hidden targets | 0.070 | 0.240 | 0.480 | 0.540 | 0.550 | 0.550 | 0.545 | 0.535 | 0.535 | 0.495 | — | — |
| regime, own shift | α=0.5, hidden targets | 0.150 | 0.400 | 0.695 | 0.760 | 0.770 | 0.765 | 0.760 | 0.760 | 0.760 | 0.725 | — | — |
| regime, own shift | α=2, hidden targets | 0.135 | 0.440 | 0.900 | 0.985 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | — | — |
| regime, own shift | do, hidden targets | 0.040 | 0.195 | 0.380 | 0.400 | 0.410 | 0.415 | 0.415 | 0.415 | 0.410 | 0.405 | — | — |

A share of successes is over the datasets of the condition that have a true graph and whose design the scorer accepts, a failed run counted as no success: [n] is their number when it is smaller than the datasets of the condition, [k failed] the failed runs among them. Other cells are over the runs that finished, [k] their number when it is smaller.
regime, own shift: taken at every multiplier but never with W, which experiment 1 does not define for it; a dash under W and no multiplier nearest to it.

### E4, 5 nodes: π of the generating graph, mean

| criterion | base | rows 100/33 | rows 1000/333 | 2 random targets | 1 random target | α=0.5 | α=2 | do | noise, hidden targets | rows 100/33, hidden targets | rows 1000/333, hidden targets | 2 random targets, hidden targets | 1 random target, hidden targets | α=0.5, hidden targets | α=2, hidden targets | do, hidden targets |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| observational ×1 | 0.0942 | 0.0390 | 0.1675 | 0.0942 | 0.0942 | 0.0942 | 0.0942 | 0.0942 | 0.0942 | 0.0390 | 0.1675 | 0.0942 | 0.0942 | 0.0942 | 0.0942 | 0.0942 |
| observational ×2 | 0.3347 | 0.2249 | 0.3838 | 0.3347 | 0.3347 | 0.3347 | 0.3347 | 0.3347 | 0.3347 | 0.2249 | 0.3838 | 0.3347 | 0.3347 | 0.3347 | 0.3347 | 0.3347 |
| observational ×c* (c* = 2 known, 2 hidden) | 0.3347 | 0.2249 | 0.3838 | 0.3347 | 0.3347 | 0.3347 | 0.3347 | 0.3347 | 0.3347 | 0.2249 | 0.3838 | 0.3347 | 0.3347 | 0.3347 | 0.3347 | 0.3347 |
| observational + W λ=1 | 0.3730 | 0.2267 | 0.4804 | 0.3534 | 0.3437 | 0.3146 | 0.4239 | 0.4475 | 0.3730 | 0.2267 | 0.4804 | 0.3534 | 0.3437 | 0.3146 | 0.4239 | 0.3126 |
| pooled ×1 | 0.4515 | 0.2815 | 0.6210 | 0.2624 | 0.1780 | 0.4122 | 0.4415 | 0.4546 | 0.1521 | 0.0905 | 0.2345 | 0.1308 | 0.1139 | 0.1528 | 0.1628 | 0.1385 |
| pooled ×2 | 0.9526 | 0.8334 | 0.9860 | 0.6242 | 0.4865 | 0.8728 | 0.9542 | 0.9533 | 0.3761 | 0.3177 | 0.4034 | 0.3597 | 0.3452 | 0.3782 | 0.3746 | 0.3656 |
| pooled ×c* (c* = 2 known, 2 hidden) | 0.9526 | 0.8334 | 0.9860 | 0.6242 | 0.4865 | 0.8728 | 0.9542 | 0.9533 | 0.3761 | 0.3177 | 0.4034 | 0.3597 | 0.3452 | 0.3782 | 0.3746 | 0.3656 |
| pooled + W λ=1 | 0.9250 | 0.7930 | 0.9712 | 0.5910 | 0.4341 | 0.8442 | 0.9270 | 0.9215 | 0.4447 | 0.3397 | 0.5284 | 0.3916 | 0.3584 | 0.3741 | 0.5081 | 0.3581 |
| regime ×1 | 0.4694 | 0.2847 | 0.6404 | 0.2648 | 0.1747 | 0.3441 | 0.4594 | 0.4511 | 0.4694 | 0.2847 | 0.6404 | 0.2648 | 0.1747 | 0.3441 | 0.4594 | 0.1978 |
| regime ×2 | 0.9552 | 0.7962 | 0.9872 | 0.6409 | 0.4861 | 0.7050 | 0.9584 | 0.9528 | 0.9552 | 0.7962 | 0.9872 | 0.6409 | 0.4861 | 0.7050 | 0.9584 | 0.4071 |
| regime ×c* (c* = 2 known, 2 hidden) | 0.9552 | 0.7962 | 0.9872 | 0.6409 | 0.4861 | 0.7050 | 0.9584 | 0.9528 | 0.9552 | 0.7962 | 0.9872 | 0.6409 | 0.4861 | 0.7050 | 0.9584 | 0.4071 |
| regime + W λ=1 | 0.9290 | 0.7629 | 0.9739 | 0.5970 | 0.4208 | 0.6812 | 0.9324 | 0.9205 | 0.9290 | 0.7629 | 0.9739 | 0.5970 | 0.4208 | 0.6812 | 0.9324 | 0.3942 |

A share of successes is over the datasets of the condition that have a true graph and whose design the scorer accepts, a failed run counted as no success: [n] is their number when it is smaller than the datasets of the condition, [k failed] the failed runs among them. Other cells are over the runs that finished, [k] their number when it is smaller.

### E4, 5 nodes: the graph of the edges with probability above 1/2 + 1e-9 under π is the generating graph

| criterion | base | rows 100/33 | rows 1000/333 | 2 random targets | 1 random target | α=0.5 | α=2 | do | noise, hidden targets | rows 100/33, hidden targets | rows 1000/333, hidden targets | 2 random targets, hidden targets | 1 random target, hidden targets | α=0.5, hidden targets | α=2, hidden targets | do, hidden targets |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| observational ×1 | 0.410 | 0.345 | 0.465 | 0.410 | 0.410 | 0.410 | 0.410 | 0.410 | 0.410 | 0.345 | 0.465 | 0.410 | 0.410 | 0.410 | 0.410 | 0.410 |
| observational ×2 | 0.425 | 0.320 | 0.465 | 0.425 | 0.425 | 0.425 | 0.425 | 0.425 | 0.425 | 0.320 | 0.465 | 0.425 | 0.425 | 0.425 | 0.425 | 0.425 |
| observational ×c* (c* = 2 known, 2 hidden) | 0.425 | 0.320 | 0.465 | 0.425 | 0.425 | 0.425 | 0.425 | 0.425 | 0.425 | 0.320 | 0.465 | 0.425 | 0.425 | 0.425 | 0.425 | 0.425 |
| observational + W λ=1 | 0.645 | 0.500 | 0.825 | 0.565 | 0.535 | 0.505 | 0.770 | 0.835 | 0.645 | 0.500 | 0.825 | 0.565 | 0.535 | 0.505 | 0.770 | 0.460 |
| pooled ×1 | 0.950 | 0.885 | 0.965 | 0.655 | 0.550 | 0.850 | 0.920 | 0.935 | 0.465 | 0.400 | 0.475 | 0.435 | 0.430 | 0.455 | 0.460 | 0.425 |
| pooled ×2 | 0.995 | 0.960 | 1.000 | 0.690 | 0.590 | 0.910 | 0.995 | 0.995 | 0.470 | 0.425 | 0.480 | 0.440 | 0.425 | 0.455 | 0.450 | 0.445 |
| pooled ×c* (c* = 2 known, 2 hidden) | 0.995 | 0.960 | 1.000 | 0.690 | 0.590 | 0.910 | 0.995 | 0.995 | 0.470 | 0.425 | 0.480 | 0.440 | 0.425 | 0.455 | 0.450 | 0.445 |
| pooled + W λ=1 | 0.990 | 0.940 | 0.995 | 0.640 | 0.570 | 0.910 | 0.995 | 0.980 | 0.755 | 0.590 | 0.870 | 0.575 | 0.550 | 0.565 | 0.855 | 0.500 |
| regime ×1 | 0.945 | 0.865 | 0.975 | 0.670 | 0.505 | 0.730 | 0.930 | 0.920 | 0.945 | 0.865 | 0.975 | 0.670 | 0.505 | 0.730 | 0.930 | 0.395 |
| regime ×2 | 0.995 | 0.905 | 1.000 | 0.715 | 0.520 | 0.770 | 1.000 | 0.990 | 0.995 | 0.905 | 1.000 | 0.715 | 0.520 | 0.770 | 1.000 | 0.410 |
| regime ×c* (c* = 2 known, 2 hidden) | 0.995 | 0.905 | 1.000 | 0.715 | 0.520 | 0.770 | 1.000 | 0.990 | 0.995 | 0.905 | 1.000 | 0.715 | 0.520 | 0.770 | 1.000 | 0.410 |
| regime + W λ=1 | 0.995 | 0.900 | 1.000 | 0.705 | 0.525 | 0.770 | 0.990 | 0.985 | 0.995 | 0.900 | 1.000 | 0.705 | 0.525 | 0.770 | 0.990 | 0.410 |

A share of successes is over the datasets of the condition that have a true graph and whose design the scorer accepts, a failed run counted as no success: [n] is their number when it is smaller than the datasets of the condition, [k failed] the failed runs among them. Other cells are over the runs that finished, [k] their number when it is smaller.
The graph of the edges above 1/2 keeps an edge whose probability exceeds 1/2 by more than 1e-9: the two orientations of an edge the data cannot orient have probability 1/2 each up to rounding, so an edge within 1e-9 of 1/2 is left out.

### E4, 5 nodes: Brier score / expected calibration error of the edge probabilities of π against the generating graph

| criterion | base | rows 100/33 | rows 1000/333 | 2 random targets | 1 random target | α=0.5 | α=2 | do | noise, hidden targets | rows 100/33, hidden targets | rows 1000/333, hidden targets | 2 random targets, hidden targets | 1 random target, hidden targets | α=0.5, hidden targets | α=2, hidden targets | do, hidden targets |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| observational ×1 | 0.0664 / 0.0720 | 0.0828 / 0.0973 | 0.0557 / 0.0537 | 0.0664 / 0.0720 | 0.0664 / 0.0720 | 0.0664 / 0.0720 | 0.0664 / 0.0720 | 0.0664 / 0.0720 | 0.0664 / 0.0720 | 0.0828 / 0.0973 | 0.0557 / 0.0537 | 0.0664 / 0.0720 | 0.0664 / 0.0720 | 0.0664 / 0.0720 | 0.0664 / 0.0720 | 0.0664 / 0.0720 |
| observational ×2 | 0.0603 / 0.0122 | 0.0723 / 0.0123 | 0.0533 / 0.0130 | 0.0603 / 0.0122 | 0.0603 / 0.0122 | 0.0603 / 0.0122 | 0.0603 / 0.0122 | 0.0603 / 0.0122 | 0.0603 / 0.0122 | 0.0723 / 0.0123 | 0.0533 / 0.0130 | 0.0603 / 0.0122 | 0.0603 / 0.0122 | 0.0603 / 0.0122 | 0.0603 / 0.0122 | 0.0603 / 0.0122 |
| observational ×c* (c* = 2 known, 2 hidden) | 0.0603 / 0.0122 | 0.0723 / 0.0123 | 0.0533 / 0.0130 | 0.0603 / 0.0122 | 0.0603 / 0.0122 | 0.0603 / 0.0122 | 0.0603 / 0.0122 | 0.0603 / 0.0122 | 0.0603 / 0.0122 | 0.0723 / 0.0123 | 0.0533 / 0.0130 | 0.0603 / 0.0122 | 0.0603 / 0.0122 | 0.0603 / 0.0122 | 0.0603 / 0.0122 | 0.0603 / 0.0122 |
| observational + W λ=1 | 0.0419 / 0.0377 | 0.0604 / 0.0359 | 0.0274 / 0.0449 | 0.0453 / 0.0257 | 0.0486 / 0.0220 | 0.0524 / 0.0271 | 0.0345 / 0.0414 | 0.0280 / 0.0468 | 0.0419 / 0.0377 | 0.0604 / 0.0359 | 0.0274 / 0.0449 | 0.0453 / 0.0257 | 0.0486 / 0.0220 | 0.0524 / 0.0271 | 0.0345 / 0.0414 | 0.0542 / 0.0194 |
| pooled ×1 | 0.0055 / 0.0385 | 0.0135 / 0.0576 | 0.0027 / 0.0235 | 0.0325 / 0.0457 | 0.0452 / 0.0535 | 0.0134 / 0.0385 | 0.0062 / 0.0393 | 0.0053 / 0.0380 | 0.0578 / 0.0557 | 0.0690 / 0.0682 | 0.0496 / 0.0406 | 0.0582 / 0.0691 | 0.0627 / 0.0669 | 0.0589 / 0.0534 | 0.0576 / 0.0519 | 0.0607 / 0.0589 |
| pooled ×2 | 0.0002 / 0.0024 | 0.0038 / 0.0070 | 0.0000 / 0.0007 | 0.0271 / 0.0140 | 0.0378 / 0.0147 | 0.0074 / 0.0040 | 0.0002 / 0.0023 | 0.0002 / 0.0024 | 0.0537 / 0.0134 | 0.0648 / 0.0132 | 0.0471 / 0.0099 | 0.0540 / 0.0087 | 0.0578 / 0.0171 | 0.0577 / 0.0155 | 0.0544 / 0.0099 | 0.0559 / 0.0165 |
| pooled ×c* (c* = 2 known, 2 hidden) | 0.0002 / 0.0024 | 0.0038 / 0.0070 | 0.0000 / 0.0007 | 0.0271 / 0.0140 | 0.0378 / 0.0147 | 0.0074 / 0.0040 | 0.0002 / 0.0023 | 0.0002 / 0.0024 | 0.0537 / 0.0134 | 0.0648 / 0.0132 | 0.0471 / 0.0099 | 0.0540 / 0.0087 | 0.0578 / 0.0171 | 0.0577 / 0.0155 | 0.0544 / 0.0099 | 0.0559 / 0.0165 |
| pooled + W λ=1 | 0.0004 / 0.0040 | 0.0046 / 0.0094 | 0.0001 / 0.0015 | 0.0271 / 0.0114 | 0.0393 / 0.0117 | 0.0079 / 0.0057 | 0.0003 / 0.0038 | 0.0005 / 0.0041 | 0.0327 / 0.0402 | 0.0514 / 0.0244 | 0.0228 / 0.0436 | 0.0412 / 0.0204 | 0.0443 / 0.0227 | 0.0475 / 0.0189 | 0.0252 / 0.0430 | 0.0479 / 0.0161 |
| regime ×1 | 0.0049 / 0.0363 | 0.0151 / 0.0549 | 0.0022 / 0.0220 | 0.0302 / 0.0433 | 0.0481 / 0.0479 | 0.0239 / 0.0375 | 0.0057 / 0.0373 | 0.0055 / 0.0383 | 0.0049 / 0.0363 | 0.0151 / 0.0549 | 0.0022 / 0.0220 | 0.0302 / 0.0433 | 0.0481 / 0.0479 | 0.0239 / 0.0375 | 0.0057 / 0.0373 | 0.0737 / 0.0459 |
| regime ×2 | 0.0002 / 0.0024 | 0.0067 / 0.0076 | 0.0000 / 0.0006 | 0.0235 / 0.0098 | 0.0398 / 0.0135 | 0.0191 / 0.0052 | 0.0001 / 0.0021 | 0.0002 / 0.0024 | 0.0002 / 0.0024 | 0.0067 / 0.0076 | 0.0000 / 0.0006 | 0.0235 / 0.0098 | 0.0398 / 0.0135 | 0.0191 / 0.0052 | 0.0001 / 0.0021 | 0.0683 / 0.0635 |
| regime ×c* (c* = 2 known, 2 hidden) | 0.0002 / 0.0024 | 0.0067 / 0.0076 | 0.0000 / 0.0006 | 0.0235 / 0.0098 | 0.0398 / 0.0135 | 0.0191 / 0.0052 | 0.0001 / 0.0021 | 0.0002 / 0.0024 | 0.0002 / 0.0024 | 0.0067 / 0.0076 | 0.0000 / 0.0006 | 0.0235 / 0.0098 | 0.0398 / 0.0135 | 0.0191 / 0.0052 | 0.0001 / 0.0021 | 0.0683 / 0.0635 |
| regime + W λ=1 | 0.0004 / 0.0038 | 0.0074 / 0.0097 | 0.0001 / 0.0013 | 0.0255 / 0.0075 | 0.0443 / 0.0126 | 0.0200 / 0.0077 | 0.0003 / 0.0035 | 0.0005 / 0.0042 | 0.0004 / 0.0038 | 0.0074 / 0.0097 | 0.0001 / 0.0013 | 0.0255 / 0.0075 | 0.0443 / 0.0126 | 0.0200 / 0.0077 | 0.0003 / 0.0035 | 0.0691 / 0.0630 |

π(G) ∝ exp(-J(G)) over every DAG, exact. Brier: the mean squared difference between the probability of a candidate edge and whether the generating graph has it; calibration error: the expected calibration error over ten bins of equal width, weighted by their size. Both pool the candidate edges of every dataset on which the criterion ran, [k] their number when it is smaller than the datasets of the condition.

### E4, 5 nodes: Brier score / expected calibration error of the edge probabilities of π against the multiplier c

| score | condition | c=0.25 | c=0.5 | c=1 | c=1.5 | c=2 | c=2.5 | c=3 | c=4 | c=5 | c=7 | W λ=1 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| observational | base | 0.1252 / 0.2191 | 0.0969 / 0.1670 | 0.0664 / 0.0720 | 0.0600 / 0.0236 | 0.0603 / 0.0122 | 0.0619 / 0.0180 | 0.0639 / 0.0232 | 0.0662 / 0.0267 | 0.0683 / 0.0284 | 0.0763 / 0.0420 | 0.0419 / 0.0377 |
| observational | rows 100/33 | 0.1353 / 0.2207 | 0.1123 / 0.1802 | 0.0828 / 0.0973 | 0.0728 / 0.0355 | 0.0723 / 0.0123 | 0.0749 / 0.0211 | 0.0783 / 0.0298 | 0.0859 / 0.0491 | 0.0919 / 0.0580 | 0.0991 / 0.0684 | 0.0604 / 0.0359 |
| observational | rows 1000/333 | 0.1156 / 0.2143 | 0.0836 / 0.1488 | 0.0557 / 0.0537 | 0.0519 / 0.0109 | 0.0533 / 0.0130 | 0.0549 / 0.0176 | 0.0557 / 0.0191 | 0.0561 / 0.0210 | 0.0562 / 0.0203 | 0.0568 / 0.0194 | 0.0274 / 0.0449 |
| observational | 2 random targets | 0.1252 / 0.2191 | 0.0969 / 0.1670 | 0.0664 / 0.0720 | 0.0600 / 0.0236 | 0.0603 / 0.0122 | 0.0619 / 0.0180 | 0.0639 / 0.0232 | 0.0662 / 0.0267 | 0.0683 / 0.0284 | 0.0763 / 0.0420 | 0.0453 / 0.0257 |
| observational | 1 random target | 0.1252 / 0.2191 | 0.0969 / 0.1670 | 0.0664 / 0.0720 | 0.0600 / 0.0236 | 0.0603 / 0.0122 | 0.0619 / 0.0180 | 0.0639 / 0.0232 | 0.0662 / 0.0267 | 0.0683 / 0.0284 | 0.0763 / 0.0420 | 0.0486 / 0.0220 |
| observational | α=0.5 | 0.1252 / 0.2191 | 0.0969 / 0.1670 | 0.0664 / 0.0720 | 0.0600 / 0.0236 | 0.0603 / 0.0122 | 0.0619 / 0.0180 | 0.0639 / 0.0232 | 0.0662 / 0.0267 | 0.0683 / 0.0284 | 0.0763 / 0.0420 | 0.0524 / 0.0271 |
| observational | α=2 | 0.1252 / 0.2191 | 0.0969 / 0.1670 | 0.0664 / 0.0720 | 0.0600 / 0.0236 | 0.0603 / 0.0122 | 0.0619 / 0.0180 | 0.0639 / 0.0232 | 0.0662 / 0.0267 | 0.0683 / 0.0284 | 0.0763 / 0.0420 | 0.0345 / 0.0414 |
| observational | do | 0.1252 / 0.2191 | 0.0969 / 0.1670 | 0.0664 / 0.0720 | 0.0600 / 0.0236 | 0.0603 / 0.0122 | 0.0619 / 0.0180 | 0.0639 / 0.0232 | 0.0662 / 0.0267 | 0.0683 / 0.0284 | 0.0763 / 0.0420 | 0.0280 / 0.0468 |
| observational | noise, hidden targets | 0.1252 / 0.2191 | 0.0969 / 0.1670 | 0.0664 / 0.0720 | 0.0600 / 0.0236 | 0.0603 / 0.0122 | 0.0619 / 0.0180 | 0.0639 / 0.0232 | 0.0662 / 0.0267 | 0.0683 / 0.0284 | 0.0763 / 0.0420 | 0.0419 / 0.0377 |
| observational | rows 100/33, hidden targets | 0.1353 / 0.2207 | 0.1123 / 0.1802 | 0.0828 / 0.0973 | 0.0728 / 0.0355 | 0.0723 / 0.0123 | 0.0749 / 0.0211 | 0.0783 / 0.0298 | 0.0859 / 0.0491 | 0.0919 / 0.0580 | 0.0991 / 0.0684 | 0.0604 / 0.0359 |
| observational | rows 1000/333, hidden targets | 0.1156 / 0.2143 | 0.0836 / 0.1488 | 0.0557 / 0.0537 | 0.0519 / 0.0109 | 0.0533 / 0.0130 | 0.0549 / 0.0176 | 0.0557 / 0.0191 | 0.0561 / 0.0210 | 0.0562 / 0.0203 | 0.0568 / 0.0194 | 0.0274 / 0.0449 |
| observational | 2 random targets, hidden targets | 0.1252 / 0.2191 | 0.0969 / 0.1670 | 0.0664 / 0.0720 | 0.0600 / 0.0236 | 0.0603 / 0.0122 | 0.0619 / 0.0180 | 0.0639 / 0.0232 | 0.0662 / 0.0267 | 0.0683 / 0.0284 | 0.0763 / 0.0420 | 0.0453 / 0.0257 |
| observational | 1 random target, hidden targets | 0.1252 / 0.2191 | 0.0969 / 0.1670 | 0.0664 / 0.0720 | 0.0600 / 0.0236 | 0.0603 / 0.0122 | 0.0619 / 0.0180 | 0.0639 / 0.0232 | 0.0662 / 0.0267 | 0.0683 / 0.0284 | 0.0763 / 0.0420 | 0.0486 / 0.0220 |
| observational | α=0.5, hidden targets | 0.1252 / 0.2191 | 0.0969 / 0.1670 | 0.0664 / 0.0720 | 0.0600 / 0.0236 | 0.0603 / 0.0122 | 0.0619 / 0.0180 | 0.0639 / 0.0232 | 0.0662 / 0.0267 | 0.0683 / 0.0284 | 0.0763 / 0.0420 | 0.0524 / 0.0271 |
| observational | α=2, hidden targets | 0.1252 / 0.2191 | 0.0969 / 0.1670 | 0.0664 / 0.0720 | 0.0600 / 0.0236 | 0.0603 / 0.0122 | 0.0619 / 0.0180 | 0.0639 / 0.0232 | 0.0662 / 0.0267 | 0.0683 / 0.0284 | 0.0763 / 0.0420 | 0.0345 / 0.0414 |
| observational | do, hidden targets | 0.1252 / 0.2191 | 0.0969 / 0.1670 | 0.0664 / 0.0720 | 0.0600 / 0.0236 | 0.0603 / 0.0122 | 0.0619 / 0.0180 | 0.0639 / 0.0232 | 0.0662 / 0.0267 | 0.0683 / 0.0284 | 0.0763 / 0.0420 | 0.0542 / 0.0194 |
| pooled | base | 0.0580 / 0.1641 | 0.0295 / 0.1115 | 0.0055 / 0.0385 | 0.0009 / 0.0100 | 0.0002 / 0.0024 | 0.0001 / 0.0007 | 0.0000 / 0.0003 | 0.0000 / 0.0001 | 0.0000 / 0.0001 | 0.0001 / 0.0002 | 0.0004 / 0.0040 |
| pooled | rows 100/33 | 0.0660 / 0.1728 | 0.0400 / 0.1281 | 0.0135 / 0.0576 | 0.0058 / 0.0210 | 0.0038 / 0.0070 | 0.0034 / 0.0024 | 0.0036 / 0.0020 | 0.0046 / 0.0039 | 0.0057 / 0.0050 | 0.0095 / 0.0095 | 0.0046 / 0.0094 |
| pooled | rows 1000/333 | 0.0500 / 0.1530 | 0.0212 / 0.0931 | 0.0027 / 0.0235 | 0.0003 / 0.0044 | 0.0000 / 0.0007 | 0.0000 / 0.0001 | 0.0000 / 0.0000 | 0.0000 / 0.0000 | 0.0000 / 0.0000 | 0.0000 / 0.0000 | 0.0001 / 0.0015 |
| pooled | 2 random targets | 0.0868 / 0.1745 | 0.0583 / 0.1198 | 0.0325 / 0.0457 | 0.0276 / 0.0150 | 0.0271 / 0.0140 | 0.0270 / 0.0162 | 0.0271 / 0.0171 | 0.0277 / 0.0173 | 0.0287 / 0.0189 | 0.0307 / 0.0188 | 0.0271 / 0.0114 |
| pooled | 1 random target | 0.1025 / 0.1786 | 0.0735 / 0.1343 | 0.0452 / 0.0535 | 0.0387 / 0.0193 | 0.0378 / 0.0147 | 0.0379 / 0.0185 | 0.0379 / 0.0180 | 0.0378 / 0.0197 | 0.0385 / 0.0204 | 0.0454 / 0.0297 | 0.0393 / 0.0117 |
| pooled | α=0.5 | 0.0648 / 0.1642 | 0.0369 / 0.1108 | 0.0134 / 0.0385 | 0.0084 / 0.0104 | 0.0074 / 0.0040 | 0.0071 / 0.0055 | 0.0071 / 0.0060 | 0.0082 / 0.0073 | 0.0092 / 0.0084 | 0.0110 / 0.0105 | 0.0079 / 0.0057 |
| pooled | α=2 | 0.0612 / 0.1657 | 0.0318 / 0.1132 | 0.0062 / 0.0393 | 0.0009 / 0.0102 | 0.0002 / 0.0023 | 0.0000 / 0.0005 | 0.0000 / 0.0001 | 0.0000 / 0.0000 | 0.0000 / 0.0000 | 0.0000 / 0.0000 | 0.0003 / 0.0038 |
| pooled | do | 0.0568 / 0.1634 | 0.0286 / 0.1109 | 0.0053 / 0.0380 | 0.0010 / 0.0100 | 0.0002 / 0.0024 | 0.0000 / 0.0006 | 0.0000 / 0.0001 | 0.0000 / 0.0000 | 0.0000 / 0.0000 | 0.0002 / 0.0002 | 0.0005 / 0.0041 |
| pooled | noise, hidden targets | 0.1160 / 0.2146 | 0.0853 / 0.1531 | 0.0578 / 0.0557 | 0.0529 / 0.0199 | 0.0537 / 0.0134 | 0.0555 / 0.0222 | 0.0574 / 0.0244 | 0.0605 / 0.0252 | 0.0640 / 0.0323 | 0.0661 / 0.0343 | 0.0327 / 0.0402 |
| pooled | rows 100/33, hidden targets | 0.1250 / 0.2161 | 0.0977 / 0.1612 | 0.0690 / 0.0682 | 0.0634 / 0.0175 | 0.0648 / 0.0132 | 0.0670 / 0.0240 | 0.0690 / 0.0312 | 0.0729 / 0.0328 | 0.0771 / 0.0379 | 0.0847 / 0.0473 | 0.0514 / 0.0244 |
| pooled | rows 1000/333, hidden targets | 0.1076 / 0.2001 | 0.0739 / 0.1322 | 0.0496 / 0.0406 | 0.0471 / 0.0108 | 0.0471 / 0.0099 | 0.0474 / 0.0123 | 0.0479 / 0.0113 | 0.0519 / 0.0188 | 0.0529 / 0.0205 | 0.0540 / 0.0219 | 0.0228 / 0.0436 |
| pooled | 2 random targets, hidden targets | 0.1195 / 0.2197 | 0.0889 / 0.1615 | 0.0582 / 0.0691 | 0.0529 / 0.0202 | 0.0540 / 0.0087 | 0.0556 / 0.0182 | 0.0567 / 0.0171 | 0.0582 / 0.0186 | 0.0616 / 0.0227 | 0.0671 / 0.0324 | 0.0412 / 0.0204 |
| pooled | 1 random target, hidden targets | 0.1221 / 0.2164 | 0.0926 / 0.1606 | 0.0627 / 0.0669 | 0.0573 / 0.0194 | 0.0578 / 0.0171 | 0.0589 / 0.0220 | 0.0600 / 0.0253 | 0.0628 / 0.0276 | 0.0661 / 0.0301 | 0.0727 / 0.0382 | 0.0443 / 0.0227 |
| pooled | α=0.5, hidden targets | 0.1167 / 0.2118 | 0.0860 / 0.1474 | 0.0589 / 0.0534 | 0.0558 / 0.0134 | 0.0577 / 0.0155 | 0.0589 / 0.0228 | 0.0590 / 0.0234 | 0.0588 / 0.0242 | 0.0596 / 0.0261 | 0.0634 / 0.0318 | 0.0475 / 0.0189 |
| pooled | α=2, hidden targets | 0.1131 / 0.2027 | 0.0833 / 0.1438 | 0.0576 / 0.0519 | 0.0538 / 0.0153 | 0.0544 / 0.0099 | 0.0553 / 0.0127 | 0.0569 / 0.0134 | 0.0617 / 0.0233 | 0.0640 / 0.0246 | 0.0663 / 0.0277 | 0.0252 / 0.0430 |
| pooled | do, hidden targets | 0.1201 / 0.2114 | 0.0894 / 0.1509 | 0.0607 / 0.0589 | 0.0553 / 0.0160 | 0.0559 / 0.0165 | 0.0573 / 0.0208 | 0.0596 / 0.0264 | 0.0620 / 0.0289 | 0.0633 / 0.0301 | 0.0672 / 0.0310 | 0.0479 / 0.0161 |
| regime | base | 0.0541 / 0.1618 | 0.0267 / 0.1085 | 0.0049 / 0.0363 | 0.0009 / 0.0095 | 0.0002 / 0.0024 | 0.0000 / 0.0007 | 0.0000 / 0.0004 | 0.0000 / 0.0003 | 0.0000 / 0.0003 | 0.0017 / 0.0016 | 0.0004 / 0.0038 |
| regime | rows 100/33 | 0.0676 / 0.1720 | 0.0413 / 0.1262 | 0.0151 / 0.0549 | 0.0079 / 0.0195 | 0.0067 / 0.0076 | 0.0074 / 0.0035 | 0.0080 / 0.0037 | 0.0110 / 0.0074 | 0.0149 / 0.0117 | 0.0233 / 0.0197 | 0.0074 / 0.0097 |
| regime | rows 1000/333 | 0.0465 / 0.1505 | 0.0190 / 0.0902 | 0.0022 / 0.0220 | 0.0002 / 0.0040 | 0.0000 / 0.0006 | 0.0000 / 0.0001 | 0.0000 / 0.0000 | 0.0000 / 0.0000 | 0.0000 / 0.0000 | 0.0000 / 0.0000 | 0.0001 / 0.0013 |
| regime | 2 random targets | 0.0865 / 0.1674 | 0.0573 / 0.1164 | 0.0302 / 0.0433 | 0.0244 / 0.0165 | 0.0235 / 0.0098 | 0.0231 / 0.0110 | 0.0238 / 0.0117 | 0.0264 / 0.0161 | 0.0277 / 0.0178 | 0.0323 / 0.0203 | 0.0255 / 0.0075 |
| regime | 1 random target | 0.1070 / 0.1751 | 0.0774 / 0.1235 | 0.0481 / 0.0479 | 0.0409 / 0.0162 | 0.0398 / 0.0135 | 0.0402 / 0.0179 | 0.0412 / 0.0221 | 0.0440 / 0.0260 | 0.0454 / 0.0267 | 0.0526 / 0.0348 | 0.0443 / 0.0126 |
| regime | α=0.5 | 0.0727 / 0.1630 | 0.0460 / 0.1086 | 0.0239 / 0.0375 | 0.0193 / 0.0105 | 0.0191 / 0.0052 | 0.0211 / 0.0109 | 0.0230 / 0.0137 | 0.0237 / 0.0146 | 0.0238 / 0.0142 | 0.0286 / 0.0205 | 0.0200 / 0.0077 |
| regime | α=2 | 0.0592 / 0.1643 | 0.0301 / 0.1109 | 0.0057 / 0.0373 | 0.0009 / 0.0095 | 0.0001 / 0.0021 | 0.0000 / 0.0004 | 0.0000 / 0.0001 | 0.0000 / 0.0000 | 0.0000 / 0.0000 | 0.0000 / 0.0000 | 0.0003 / 0.0035 |
| regime | do | 0.0574 / 0.1638 | 0.0291 / 0.1113 | 0.0055 / 0.0383 | 0.0010 / 0.0101 | 0.0002 / 0.0024 | 0.0000 / 0.0005 | 0.0000 / 0.0001 | 0.0000 / 0.0000 | 0.0000 / 0.0000 | 0.0002 / 0.0002 | 0.0005 / 0.0042 |
| regime | noise, hidden targets | 0.0541 / 0.1618 | 0.0267 / 0.1085 | 0.0049 / 0.0363 | 0.0009 / 0.0095 | 0.0002 / 0.0024 | 0.0000 / 0.0007 | 0.0000 / 0.0004 | 0.0000 / 0.0003 | 0.0000 / 0.0003 | 0.0017 / 0.0016 | 0.0004 / 0.0038 |
| regime | rows 100/33, hidden targets | 0.0676 / 0.1720 | 0.0413 / 0.1262 | 0.0151 / 0.0549 | 0.0079 / 0.0195 | 0.0067 / 0.0076 | 0.0074 / 0.0035 | 0.0080 / 0.0037 | 0.0110 / 0.0074 | 0.0149 / 0.0117 | 0.0233 / 0.0197 | 0.0074 / 0.0097 |
| regime | rows 1000/333, hidden targets | 0.0465 / 0.1505 | 0.0190 / 0.0902 | 0.0022 / 0.0220 | 0.0002 / 0.0040 | 0.0000 / 0.0006 | 0.0000 / 0.0001 | 0.0000 / 0.0000 | 0.0000 / 0.0000 | 0.0000 / 0.0000 | 0.0000 / 0.0000 | 0.0001 / 0.0013 |
| regime | 2 random targets, hidden targets | 0.0865 / 0.1674 | 0.0573 / 0.1164 | 0.0302 / 0.0433 | 0.0244 / 0.0165 | 0.0235 / 0.0098 | 0.0231 / 0.0110 | 0.0238 / 0.0117 | 0.0264 / 0.0161 | 0.0277 / 0.0178 | 0.0323 / 0.0203 | 0.0255 / 0.0075 |
| regime | 1 random target, hidden targets | 0.1070 / 0.1751 | 0.0774 / 0.1235 | 0.0481 / 0.0479 | 0.0409 / 0.0162 | 0.0398 / 0.0135 | 0.0402 / 0.0179 | 0.0412 / 0.0221 | 0.0440 / 0.0260 | 0.0454 / 0.0267 | 0.0526 / 0.0348 | 0.0443 / 0.0126 |
| regime | α=0.5, hidden targets | 0.0727 / 0.1630 | 0.0460 / 0.1086 | 0.0239 / 0.0375 | 0.0193 / 0.0105 | 0.0191 / 0.0052 | 0.0211 / 0.0109 | 0.0230 / 0.0137 | 0.0237 / 0.0146 | 0.0238 / 0.0142 | 0.0286 / 0.0205 | 0.0200 / 0.0077 |
| regime | α=2, hidden targets | 0.0592 / 0.1643 | 0.0301 / 0.1109 | 0.0057 / 0.0373 | 0.0009 / 0.0095 | 0.0001 / 0.0021 | 0.0000 / 0.0004 | 0.0000 / 0.0001 | 0.0000 / 0.0000 | 0.0000 / 0.0000 | 0.0000 / 0.0000 | 0.0003 / 0.0035 |
| regime | do, hidden targets | 0.1224 / 0.2121 | 0.0952 / 0.1558 | 0.0737 / 0.0459 | 0.0692 / 0.0558 | 0.0683 / 0.0635 | 0.0683 / 0.0648 | 0.0681 / 0.0652 | 0.0674 / 0.0637 | 0.0684 / 0.0651 | 0.0717 / 0.0687 | 0.0691 / 0.0630 |
| regime, own shift | base | 0.0543 / 0.1620 | 0.0270 / 0.1087 | 0.0050 / 0.0366 | 0.0009 / 0.0096 | 0.0002 / 0.0024 | 0.0000 / 0.0007 | 0.0000 / 0.0003 | 0.0000 / 0.0003 | 0.0000 / 0.0003 | 0.0015 / 0.0012 | — |
| regime, own shift | rows 100/33 | 0.0680 / 0.1726 | 0.0417 / 0.1269 | 0.0153 / 0.0556 | 0.0079 / 0.0211 | 0.0065 / 0.0066 | 0.0073 / 0.0029 | 0.0084 / 0.0045 | 0.0115 / 0.0084 | 0.0148 / 0.0117 | 0.0229 / 0.0201 | — |
| regime, own shift | rows 1000/333 | 0.0464 / 0.1504 | 0.0190 / 0.0901 | 0.0022 / 0.0220 | 0.0002 / 0.0040 | 0.0000 / 0.0007 | 0.0000 / 0.0001 | 0.0000 / 0.0000 | 0.0000 / 0.0000 | 0.0000 / 0.0000 | 0.0000 / 0.0000 | — |
| regime, own shift | 2 random targets | 0.0869 / 0.1674 | 0.0577 / 0.1165 | 0.0305 / 0.0423 | 0.0247 / 0.0148 | 0.0239 / 0.0096 | 0.0236 / 0.0099 | 0.0242 / 0.0119 | 0.0266 / 0.0147 | 0.0279 / 0.0159 | 0.0323 / 0.0203 | — |
| regime, own shift | 1 random target | 0.1069 / 0.1749 | 0.0772 / 0.1237 | 0.0479 / 0.0481 | 0.0407 / 0.0173 | 0.0396 / 0.0110 | 0.0400 / 0.0167 | 0.0412 / 0.0207 | 0.0439 / 0.0244 | 0.0453 / 0.0253 | 0.0523 / 0.0327 | — |
| regime, own shift | α=0.5 | 0.0736 / 0.1636 | 0.0469 / 0.1089 | 0.0245 / 0.0374 | 0.0196 / 0.0119 | 0.0192 / 0.0082 | 0.0212 / 0.0125 | 0.0233 / 0.0164 | 0.0241 / 0.0164 | 0.0242 / 0.0166 | 0.0290 / 0.0208 | — |
| regime, own shift | α=2 | 0.0595 / 0.1645 | 0.0303 / 0.1112 | 0.0058 / 0.0376 | 0.0009 / 0.0096 | 0.0001 / 0.0021 | 0.0000 / 0.0004 | 0.0000 / 0.0001 | 0.0000 / 0.0000 | 0.0000 / 0.0000 | 0.0000 / 0.0000 | — |
| regime, own shift | do | 0.0576 / 0.1640 | 0.0292 / 0.1115 | 0.0056 / 0.0385 | 0.0010 / 0.0102 | 0.0002 / 0.0024 | 0.0000 / 0.0005 | 0.0000 / 0.0001 | 0.0000 / 0.0000 | 0.0000 / 0.0000 | 0.0002 / 0.0002 | — |
| regime, own shift | noise, hidden targets | 0.0543 / 0.1620 | 0.0270 / 0.1087 | 0.0050 / 0.0366 | 0.0009 / 0.0096 | 0.0002 / 0.0024 | 0.0000 / 0.0007 | 0.0000 / 0.0003 | 0.0000 / 0.0003 | 0.0000 / 0.0003 | 0.0015 / 0.0012 | — |
| regime, own shift | rows 100/33, hidden targets | 0.0680 / 0.1726 | 0.0417 / 0.1269 | 0.0153 / 0.0556 | 0.0079 / 0.0211 | 0.0065 / 0.0066 | 0.0073 / 0.0029 | 0.0084 / 0.0045 | 0.0115 / 0.0084 | 0.0148 / 0.0117 | 0.0229 / 0.0201 | — |
| regime, own shift | rows 1000/333, hidden targets | 0.0464 / 0.1504 | 0.0190 / 0.0901 | 0.0022 / 0.0220 | 0.0002 / 0.0040 | 0.0000 / 0.0007 | 0.0000 / 0.0001 | 0.0000 / 0.0000 | 0.0000 / 0.0000 | 0.0000 / 0.0000 | 0.0000 / 0.0000 | — |
| regime, own shift | 2 random targets, hidden targets | 0.0869 / 0.1674 | 0.0577 / 0.1165 | 0.0305 / 0.0423 | 0.0247 / 0.0148 | 0.0239 / 0.0096 | 0.0236 / 0.0099 | 0.0242 / 0.0119 | 0.0266 / 0.0147 | 0.0279 / 0.0159 | 0.0323 / 0.0203 | — |
| regime, own shift | 1 random target, hidden targets | 0.1069 / 0.1749 | 0.0772 / 0.1237 | 0.0479 / 0.0481 | 0.0407 / 0.0173 | 0.0396 / 0.0110 | 0.0400 / 0.0167 | 0.0412 / 0.0207 | 0.0439 / 0.0244 | 0.0453 / 0.0253 | 0.0523 / 0.0327 | — |
| regime, own shift | α=0.5, hidden targets | 0.0736 / 0.1636 | 0.0469 / 0.1089 | 0.0245 / 0.0374 | 0.0196 / 0.0119 | 0.0192 / 0.0082 | 0.0212 / 0.0125 | 0.0233 / 0.0164 | 0.0241 / 0.0164 | 0.0242 / 0.0166 | 0.0290 / 0.0208 | — |
| regime, own shift | α=2, hidden targets | 0.0595 / 0.1645 | 0.0303 / 0.1112 | 0.0058 / 0.0376 | 0.0009 / 0.0096 | 0.0001 / 0.0021 | 0.0000 / 0.0004 | 0.0000 / 0.0001 | 0.0000 / 0.0000 | 0.0000 / 0.0000 | 0.0000 / 0.0000 | — |
| regime, own shift | do, hidden targets | 0.1239 / 0.2149 | 0.0967 / 0.1571 | 0.0750 / 0.0488 | 0.0704 / 0.0573 | 0.0693 / 0.0627 | 0.0694 / 0.0655 | 0.0693 / 0.0659 | 0.0687 / 0.0646 | 0.0701 / 0.0660 | 0.0730 / 0.0695 | — |

π(G) ∝ exp(-J(G)) over every DAG, exact. Brier: the mean squared difference between the probability of a candidate edge and whether the generating graph has it; calibration error: the expected calibration error over ten bins of equal width, weighted by their size. Both pool the candidate edges of every dataset on which the criterion ran, [k] their number when it is smaller than the datasets of the condition.
regime, own shift: taken at every multiplier but never with W, which experiment 1 does not define for it; a dash under W and no multiplier nearest to it.

### E4, 5 nodes: McNemar of W against the price (unique minimiser = truth)

| pair | base | rows 100/33 | rows 1000/333 | 2 random targets | 1 random target | α=0.5 | α=2 | do | noise, hidden targets | rows 100/33, hidden targets | rows 1000/333, hidden targets | 2 random targets, hidden targets | 1 random target, hidden targets | α=0.5, hidden targets | α=2, hidden targets | do, hidden targets |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| observational + W λ=1 against observational ×2 | 137:0 p=<1e-4 | 101:0 p=<1e-4 | 158:0 p=<1e-4 | 91:0 p=<1e-4 | 77:1 p=<1e-4 | 91:0 p=<1e-4 | 148:0 p=<1e-4 | 148:0 p=<1e-4 | 137:0 p=<1e-4 | 101:0 p=<1e-4 | 158:0 p=<1e-4 | 91:0 p=<1e-4 | 77:1 p=<1e-4 | 91:0 p=<1e-4 | 148:0 p=<1e-4 | 66:0 p=<1e-4 |
| observational + W λ=1 against observational ×c* | 137:0 p=<1e-4 | 101:0 p=<1e-4 | 158:0 p=<1e-4 | 91:0 p=<1e-4 | 77:1 p=<1e-4 | 91:0 p=<1e-4 | 148:0 p=<1e-4 | 148:0 p=<1e-4 | 137:0 p=<1e-4 | 101:0 p=<1e-4 | 158:0 p=<1e-4 | 91:0 p=<1e-4 | 77:1 p=<1e-4 | 91:0 p=<1e-4 | 148:0 p=<1e-4 | 66:0 p=<1e-4 |
| pooled + W λ=1 against pooled ×2 | 0:1 p=1 | 0:5 p=0.062 | 0:1 p=1 | 35:1 p=<1e-4 | 45:2 p=<1e-4 | 1:2 p=1 | 0:0 p=1 | 0:3 p=0.25 | 145:1 p=<1e-4 | 113:1 p=<1e-4 | 160:0 p=<1e-4 | 96:0 p=<1e-4 | 78:2 p=<1e-4 | 94:0 p=<1e-4 | 153:0 p=<1e-4 | 67:0 p=<1e-4 |
| pooled + W λ=1 against pooled ×c* | 0:1 p=1 | 0:5 p=0.062 | 0:1 p=1 | 35:1 p=<1e-4 | 45:2 p=<1e-4 | 1:2 p=1 | 0:0 p=1 | 0:3 p=0.25 | 145:1 p=<1e-4 | 113:1 p=<1e-4 | 160:0 p=<1e-4 | 96:0 p=<1e-4 | 78:2 p=<1e-4 | 94:0 p=<1e-4 | 153:0 p=<1e-4 | 67:0 p=<1e-4 |
| regime + W λ=1 against regime ×2 | 0:1 p=1 | 0:3 p=0.25 | 0:1 p=1 | 0:2 p=0.5 | 4:5 p=1 | 2:2 p=1 | 0:2 p=0.5 | 0:1 p=1 | 0:1 p=1 | 0:3 p=0.25 | 0:1 p=1 | 0:2 p=0.5 | 4:5 p=1 | 2:2 p=1 | 0:2 p=0.5 | 2:3 p=1 |
| regime + W λ=1 against regime ×c* | 0:1 p=1 | 0:3 p=0.25 | 0:1 p=1 | 0:2 p=0.5 | 4:5 p=1 | 2:2 p=1 | 0:2 p=0.5 | 0:1 p=1 | 0:1 p=1 | 0:3 p=0.25 | 0:1 p=1 | 0:2 p=0.5 | 4:5 p=1 | 2:2 p=1 | 0:2 p=0.5 | 2:3 p=1 |

a:b = datasets where only W is right : only the price is right.
McNemar pairs every dataset of the two rows that has a true graph and whose design both scorers accept; a failed run is a wrong answer, [a / b failed] counts them on the first / second side. [n] is the number of pairs when it is smaller than the datasets of the condition; n/a (no pairs) where none is left. p-values are exact two-sided and not corrected for the number of comparisons.

### E4, 5 nodes: the regime score with hidden targets against the pooled score with known targets on the same rows, both at c = 2

| pair | base / noise, hidden targets | rows 100/33 / rows 100/33, hidden targets | rows 1000/333 / rows 1000/333, hidden targets | 2 random targets / 2 random targets, hidden targets | 1 random target / 1 random target, hidden targets | α=0.5 / α=0.5, hidden targets | α=2 / α=2, hidden targets | do / do, hidden targets |
|---|---|---|---|---|---|---|---|---|
| regime ×2, hidden targets, against pooled ×2, known: unique minimiser = truth, McNemar | 1:1 p=1 | 1:11 p=0.0063 | 0:0 p=1 | 50:5 p=<1e-4 | 50:7 p=<1e-4 | 5:33 p=<1e-4 | 1:0 p=1 | 0:116 p=<1e-4 |
| random pick, mean, regime ×2 hidden / pooled ×2 known, Wilcoxon | 0.995 / 0.995 1:1 (ranks 1.5:1.5) p=1 (normal) | 0.910 / 0.960 1:11 (ranks 6.5:71.5) p=0.0039 (normal) | 1.000 / 1.000 0:0 (ranks 0:0) p=1 (no pair differs) | 0.715 / 0.664 50:47 (ranks 2944:1809) p=0.034 (normal) | 0.530 / 0.529 50:75 (ranks 4308.5:3566.5) p=0.35 (normal) | 0.770 / 0.910 5:33 (ranks 97.5:643.5) p=<1e-4 (normal) | 1.000 / 0.995 1:0 (ranks 1:0) p=1 (exact) | 0.415 / 0.995 0:116 (ranks 0:6786) p=<1e-4 (normal) |
| Hamming distance over the listed minimisers (at most 1024), mean, regime ×2 hidden / pooled ×2 known, Wilcoxon | 0.01 / 0.01 1:1 (ranks 1.5:1.5) p=1 (normal) | 0.11 / 0.06 1:11 (ranks 11.5:66.5) p=0.021 (normal) | 0.00 / 0.00 0:0 (ranks 0:0) p=1 (no pair differs) | 0.37 / 0.47 55:46 (ranks 3083:2068) p=0.077 (normal) | 0.72 / 0.71 57:66 (ranks 3950:3676) p=0.73 (normal) | 0.29 / 0.10 6:35 (ranks 102:759) p=<1e-4 (normal) | 0.00 / 0.01 1:0 (ranks 1:0) p=1 (exact) | 0.79 / 0.01 0:116 (ranks 0:6786) p=<1e-4 (normal) |

Each column: a condition with known targets / the same rows with the targets hidden. a:b = datasets where only the first criterion is right : only the second is right.
McNemar pairs every dataset of the two rows that has a true graph and whose design both scorers accept; a failed run is a wrong answer, [a / b failed] counts them on the first / second side. [n] is the number of pairs when it is smaller than the datasets of the condition; n/a (no pairs) where none is left. p-values are exact two-sided and not corrected for the number of comparisons.
Random pick: 1 / the number of minimisers when the truth is among them, else 0, every minimiser counted. Wilcoxon: the means, a:b the pairs in which the regime score with hidden targets is ahead (a higher random pick, a smaller Hamming distance) : the pooled score with known targets is, equal pairs left out, and the two-sided signed-rank p-value, over the datasets where both criteria finished, [k] their number when it is smaller, n/a (no pairs) where there is none. The unique outcome counts a tie with the truth as a miss, so it favours a score that never ties exactly, as the regime score with its variance per regime, over one that ties exactly on graphs it cannot tell apart, as the pooled score, which is score-equivalent on the rows its nodes share; the random pick, which counts every minimiser, and the Hamming distance, a mean over the listed minimisers (at most 1024), count a tie by its members.
Wilcoxon signed-rank: equal pairs are dropped first; p from the exact distribution of the statistic (exact) when no two absolute differences are equal and at most 50 pairs differ, otherwise from its normal approximation with the correction for ties (normal).
Ranks x:y beside the counts a:b of the pairs in which each side is ahead: the sums of the ranks of the absolute differences over those pairs, in the same order, equal pairs left out and equal differences given their mean rank. The signed-rank test reads the ranks, not the counts: a side can be ahead in more pairs and behind by the sums of ranks, and the test then leans to the side of the larger sum.

### E4, 5 nodes: root mean square error of the fitted coefficients of the first minimiser, mean

| criterion | base | rows 100/33 | rows 1000/333 | 2 random targets | 1 random target | α=0.5 | α=2 | do | noise, hidden targets | rows 100/33, hidden targets | rows 1000/333, hidden targets | 2 random targets, hidden targets | 1 random target, hidden targets | α=0.5, hidden targets | α=2, hidden targets | do, hidden targets |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| observational ×1 | 0.198 | 0.218 | 0.186 | 0.198 | 0.198 | 0.198 | 0.198 | 0.198 | 0.198 | 0.218 | 0.186 | 0.198 | 0.198 | 0.198 | 0.198 | 0.198 |
| observational ×2 | 0.196 | 0.218 | 0.182 | 0.196 | 0.196 | 0.196 | 0.196 | 0.196 | 0.196 | 0.218 | 0.182 | 0.196 | 0.196 | 0.196 | 0.196 | 0.196 |
| observational ×c* (c* = 2 known, 2 hidden) | 0.196 | 0.218 | 0.182 | 0.196 | 0.196 | 0.196 | 0.196 | 0.196 | 0.196 | 0.218 | 0.182 | 0.196 | 0.196 | 0.196 | 0.196 | 0.196 |
| observational + W λ=1 | 0.055 | 0.104 | 0.023 | 0.119 | 0.145 | 0.114 | 0.044 | 0.041 | 0.055 | 0.104 | 0.023 | 0.119 | 0.145 | 0.114 | 0.044 | 0.157 |
| pooled ×1 | 0.009 | 0.022 | 0.005 | 0.084 | 0.127 | 0.024 | 0.007 | 0.009 | 0.173 | 0.188 | 0.169 | 0.185 | 0.188 | 0.183 | 0.163 | 0.181 |
| pooled ×2 | 0.008 | 0.017 | 0.004 | 0.084 | 0.128 | 0.023 | 0.006 | 0.008 | 0.176 | 0.192 | 0.168 | 0.185 | 0.189 | 0.182 | 0.164 | 0.183 |
| pooled ×c* (c* = 2 known, 2 hidden) | 0.008 | 0.017 | 0.004 | 0.084 | 0.128 | 0.023 | 0.006 | 0.008 | 0.176 | 0.192 | 0.168 | 0.185 | 0.189 | 0.182 | 0.164 | 0.183 |
| pooled + W λ=1 | 0.008 | 0.019 | 0.004 | 0.084 | 0.120 | 0.022 | 0.006 | 0.008 | 0.035 | 0.084 | 0.014 | 0.105 | 0.132 | 0.103 | 0.027 | 0.148 |
| regime ×1 | 0.009 | 0.027 | 0.004 | 0.083 | 0.137 | 0.057 | 0.007 | 0.009 | 0.009 | 0.027 | 0.004 | 0.083 | 0.137 | 0.057 | 0.007 | 0.159 |
| regime ×2 | 0.007 | 0.024 | 0.004 | 0.079 | 0.132 | 0.055 | 0.006 | 0.008 | 0.007 | 0.024 | 0.004 | 0.079 | 0.132 | 0.055 | 0.006 | 0.158 |
| regime ×c* (c* = 2 known, 2 hidden) | 0.007 | 0.024 | 0.004 | 0.079 | 0.132 | 0.055 | 0.006 | 0.008 | 0.007 | 0.024 | 0.004 | 0.079 | 0.132 | 0.055 | 0.006 | 0.158 |
| regime + W λ=1 | 0.008 | 0.025 | 0.004 | 0.081 | 0.132 | 0.054 | 0.006 | 0.008 | 0.008 | 0.025 | 0.004 | 0.081 | 0.132 | 0.054 | 0.006 | 0.158 |

A share of successes is over the datasets of the condition that have a true graph and whose design the scorer accepts, a failed run counted as no success: [n] is their number when it is smaller than the datasets of the condition, [k failed] the failed runs among them. Other cells are over the runs that finished, [k] their number when it is smaller.

### E4, 5 nodes: largest condition number of the Gram matrix of the parents on regime 0, first minimiser, median

| criterion | base | rows 100/33 | rows 1000/333 | 2 random targets | 1 random target | α=0.5 | α=2 | do | noise, hidden targets | rows 100/33, hidden targets | rows 1000/333, hidden targets | 2 random targets, hidden targets | 1 random target, hidden targets | α=0.5, hidden targets | α=2, hidden targets | do, hidden targets |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| observational ×1 | 1.05 | 1.16 | 1.04 | 1.05 | 1.05 | 1.05 | 1.05 | 1.05 | 1.05 | 1.16 | 1.04 | 1.05 | 1.05 | 1.05 | 1.05 | 1.05 |
| observational ×2 | 1.04 | 1.09 | 1.04 | 1.04 | 1.04 | 1.04 | 1.04 | 1.04 | 1.04 | 1.09 | 1.04 | 1.04 | 1.04 | 1.04 | 1.04 | 1.04 |
| observational ×c* (c* = 2 known, 2 hidden) | 1.04 | 1.09 | 1.04 | 1.04 | 1.04 | 1.04 | 1.04 | 1.04 | 1.04 | 1.09 | 1.04 | 1.04 | 1.04 | 1.04 | 1.04 | 1.04 |
| observational + W λ=1 | 1.04 | 1.09 | 1.04 | 1.04 | 1.04 | 1.04 | 1.04 | 1.04 | 1.04 | 1.09 | 1.04 | 1.04 | 1.04 | 1.04 | 1.04 | 1.04 |
| pooled ×1 | 1.06 | 1.23 | 1.05 | 1.05 | 1.06 | 1.06 | 1.06 | 1.06 | 1.06 | 1.18 | 1.04 | 1.05 | 1.05 | 1.06 | 1.05 | 1.09 |
| pooled ×2 | 1.05 | 1.17 | 1.04 | 1.05 | 1.05 | 1.05 | 1.05 | 1.05 | 1.05 | 1.14 | 1.04 | 1.04 | 1.05 | 1.05 | 1.05 | 1.05 |
| pooled ×c* (c* = 2 known, 2 hidden) | 1.05 | 1.17 | 1.04 | 1.05 | 1.05 | 1.05 | 1.05 | 1.05 | 1.05 | 1.14 | 1.04 | 1.04 | 1.05 | 1.05 | 1.05 | 1.05 |
| pooled + W λ=1 | 1.05 | 1.17 | 1.04 | 1.05 | 1.05 | 1.05 | 1.05 | 1.05 | 1.05 | 1.16 | 1.04 | 1.04 | 1.05 | 1.05 | 1.05 | 1.05 |
| regime ×1 | 1.06 | 1.20 | 1.04 | 1.05 | 1.06 | 1.06 | 1.06 | 1.06 | 1.06 | 1.20 | 1.04 | 1.05 | 1.06 | 1.06 | 1.06 | 1.07 |
| regime ×2 | 1.05 | 1.17 | 1.04 | 1.05 | 1.05 | 1.05 | 1.05 | 1.05 | 1.05 | 1.17 | 1.04 | 1.05 | 1.05 | 1.05 | 1.05 | 1.06 |
| regime ×c* (c* = 2 known, 2 hidden) | 1.05 | 1.17 | 1.04 | 1.05 | 1.05 | 1.05 | 1.05 | 1.05 | 1.05 | 1.17 | 1.04 | 1.05 | 1.05 | 1.05 | 1.05 | 1.06 |
| regime + W λ=1 | 1.05 | 1.17 | 1.04 | 1.05 | 1.05 | 1.06 | 1.05 | 1.05 | 1.05 | 1.17 | 1.04 | 1.05 | 1.05 | 1.06 | 1.05 | 1.06 |

A share of successes is over the datasets of the condition that have a true graph and whose design the scorer accepts, a failed run counted as no success: [n] is their number when it is smaller than the datasets of the condition, [k failed] the failed runs among them. Other cells are over the runs that finished, [k] their number when it is smaller.

### E4, 5 nodes: share of SCMs whose minimiser is unique and the same graph under every alpha

| criterion | base / α=0.5 / α=2 | noise, hidden targets / α=0.5, hidden targets / α=2, hidden targets |
|---|---|---|
| observational ×1 | 0.210 | 0.210 |
| observational ×2 | 0.205 | 0.205 |
| observational ×c* (c* = 2 known, 2 hidden) | 0.205 | 0.205 |
| observational + W λ=1 | 0.685 | 0.685 |
| pooled ×1 | 0.820 | 0.155 |
| pooled ×2 | 0.915 | 0.175 |
| pooled ×c* (c* = 2 known, 2 hidden) | 0.915 | 0.175 |
| pooled + W λ=1 | 0.910 | 0.640 |
| regime ×1 | 0.695 | 0.695 |
| regime ×2 | 0.770 | 0.770 |
| regime ×c* (c* = 2 known, 2 hidden) | 0.770 | 0.770 |
| regime + W λ=1 | 0.775 | 0.775 |

A share of successes over the SCMs of the group that were built and whose design the scorer accepts under every alpha, [n] their number when it is smaller: a success when the minimiser is unique under each alpha and is the same graph; a run that failed under any alpha is no success, [k failed] their number.
SCMs on which the criterion finished under every alpha but tied minimisers under one of them, so no success: observational ×1 in base / α=0.5 / α=2: 158 of 200; observational ×1 in noise, hidden targets / α=0.5, hidden targets / α=2, hidden targets: 158 of 200; observational ×2 in base / α=0.5 / α=2: 159 of 200; observational ×2 in noise, hidden targets / α=0.5, hidden targets / α=2, hidden targets: 159 of 200; observational ×c* (c* = 2 known, 2 hidden) in base / α=0.5 / α=2: 159 of 200; observational ×c* (c* = 2 known, 2 hidden) in noise, hidden targets / α=0.5, hidden targets / α=2, hidden targets: 159 of 200; pooled ×1 in noise, hidden targets / α=0.5, hidden targets / α=2, hidden targets: 166 of 200; pooled ×2 in noise, hidden targets / α=0.5, hidden targets / α=2, hidden targets: 162 of 200; pooled ×c* (c* = 2 known, 2 hidden) in noise, hidden targets / α=0.5, hidden targets / α=2, hidden targets: 162 of 200.

### E4 against E1 on 5 nodes: the same runs failed or were refused, and the flags among and minimisers are identical where both ran

| criterion | base | rows 100/33 | rows 1000/333 | 2 random targets | 1 random target | α=0.5 | α=2 | do | noise, hidden targets | do, hidden targets |
|---|---|---|---|---|---|---|---|---|---|---|
| observational ×1 | 200 | 200 | 200 | 200 | 200 | 200 | 200 | 200 | 200 | 200 |
| observational ×2 | 200 | 200 | 200 | 200 | 200 | 200 | 200 | 200 | 200 | 200 |
| pooled ×1 | 200 | 200 | 200 | 200 | 200 | 200 | 200 | 200 | 200 | 200 |
| pooled ×2 | 200 | 200 | 200 | 200 | 200 | 200 | 200 | 200 | 200 | 200 |
| regime ×1 | 200 | 200 | 200 | 200 | 200 | 200 | 200 | 200 | 200 | 200 |
| regime ×2 | 200 | 200 | 200 | 200 | 200 | 200 | 200 | 200 | 200 | 200 |
| observational + W λ=1 | 200 | 200 | 200 | 200 | 200 | 200 | 200 | 200 | 200 | 200 |
| pooled + W λ=1 | 200 | 200 | 200 | 200 | 200 | 200 | 200 | 200 | 200 | 200 |
| regime + W λ=1 | 200 | 200 | 200 | 200 | 200 | 200 | 200 | 200 | 200 | 200 |
| regime, own shift ×1 | 200 | 200 | 200 | 200 | 200 | 200 | 200 | 200 | 200 | 200 |
| regime, own shift ×2 | 200 | 200 | 200 | 200 | 200 | 200 | 200 | 200 | 200 | 200 |

Each cell: the datasets on which the criterion ran in both experiments, whose flags among and minimisers were compared; [k failed] and [k refused] count the datasets on which it failed, or its scorer refused the design, in both. The flags failed and refused are compared one by one, so a run that failed in one experiment and was refused in the other is a difference; any difference is an error.
Criteria of experiment 4 at c = 1 or c = 2 without a counterpart in experiment 1, so not compared: none.

### E4, 8 nodes: the truth is the unique minimiser

| criterion | 8 nodes | 8 nodes, do | 8 nodes, hidden targets | 8 nodes, do, hidden targets |
|---|---|---|---|---|
| observational ×1 | 0.040 | 0.040 | 0.040 | 0.040 |
| observational ×2 | 0.050 | 0.050 | 0.050 | 0.050 |
| observational ×c* (c* = 2 known, 2 hidden) | 0.050 | 0.050 | 0.050 | 0.050 |
| observational + W λ=1 | 0.540 | 0.610 | 0.540 | 0.180 |
| pooled ×1 | 0.860 | 0.850 | 0.030 | 0.050 |
| pooled ×2 | 0.990 | 0.990 | 0.060 | 0.060 |
| pooled ×c* (c* = 2 known, 1 hidden) | 0.990 | 0.990 | 0.030 | 0.050 |
| pooled + W λ=1 | 0.980 | 0.980 | 0.670 | 0.230 |
| regime ×1 | 0.830 | 0.810 | 0.830 | 0.300 |
| regime ×2 | 0.970 | 0.990 | 0.970 | 0.400 |
| regime ×c* (c* = 2 known, 2 hidden) | 0.970 | 0.990 | 0.970 | 0.400 |
| regime + W λ=1 | 0.960 | 0.990 | 0.960 | 0.400 |

A share of successes is over the datasets of the condition that have a true graph and whose design the scorer accepts, a failed run counted as no success: [n] is their number when it is smaller than the datasets of the condition, [k failed] the failed runs among them. Other cells are over the runs that finished, [k] their number when it is smaller.

### E4, 8 nodes: chance that a minimiser drawn at random is the truth (1 / number of minimisers when the truth is among them, else 0), mean

| criterion | 8 nodes | 8 nodes, do | 8 nodes, hidden targets | 8 nodes, do, hidden targets |
|---|---|---|---|---|
| observational ×1 | 0.166 | 0.166 | 0.166 | 0.166 |
| observational ×2 | 0.190 | 0.190 | 0.190 | 0.190 |
| observational ×c* (c* = 2 known, 2 hidden) | 0.190 | 0.190 | 0.190 | 0.190 |
| observational + W λ=1 | 0.540 | 0.610 | 0.540 | 0.180 |
| pooled ×1 | 0.860 | 0.850 | 0.210 | 0.174 |
| pooled ×2 | 0.990 | 0.990 | 0.233 | 0.207 |
| pooled ×c* (c* = 2 known, 1 hidden) | 0.990 | 0.990 | 0.210 | 0.174 |
| pooled + W λ=1 | 0.980 | 0.980 | 0.670 | 0.230 |
| regime ×1 | 0.830 | 0.810 | 0.830 | 0.300 |
| regime ×2 | 0.970 | 0.990 | 0.970 | 0.400 |
| regime ×c* (c* = 2 known, 2 hidden) | 0.970 | 0.990 | 0.970 | 0.400 |
| regime + W λ=1 | 0.960 | 0.990 | 0.960 | 0.400 |

A share of successes is over the datasets of the condition that have a true graph and whose design the scorer accepts, a failed run counted as no success: [n] is their number when it is smaller than the datasets of the condition, [k failed] the failed runs among them. Other cells are over the runs that finished, [k] their number when it is smaller.

### E4, 8 nodes: the truth is among the minimisers (ties count)

| criterion | 8 nodes | 8 nodes, do | 8 nodes, hidden targets | 8 nodes, do, hidden targets |
|---|---|---|---|---|
| observational ×1 | 0.420 | 0.420 | 0.420 | 0.420 |
| observational ×2 | 0.500 | 0.500 | 0.500 | 0.500 |
| observational ×c* (c* = 2 known, 2 hidden) | 0.500 | 0.500 | 0.500 | 0.500 |
| observational + W λ=1 | 0.540 | 0.610 | 0.540 | 0.180 |
| pooled ×1 | 0.860 | 0.850 | 0.630 | 0.510 |
| pooled ×2 | 0.990 | 0.990 | 0.620 | 0.570 |
| pooled ×c* (c* = 2 known, 1 hidden) | 0.990 | 0.990 | 0.630 | 0.510 |
| pooled + W λ=1 | 0.980 | 0.980 | 0.670 | 0.230 |
| regime ×1 | 0.830 | 0.810 | 0.830 | 0.300 |
| regime ×2 | 0.970 | 0.990 | 0.970 | 0.400 |
| regime ×c* (c* = 2 known, 2 hidden) | 0.970 | 0.990 | 0.970 | 0.400 |
| regime + W λ=1 | 0.960 | 0.990 | 0.960 | 0.400 |

A share of successes is over the datasets of the condition that have a true graph and whose design the scorer accepts, a failed run counted as no success: [n] is their number when it is smaller than the datasets of the condition, [k failed] the failed runs among them. Other cells are over the runs that finished, [k] their number when it is smaller.

### E4, 8 nodes: number of tied minimisers, mean

| criterion | 8 nodes | 8 nodes, do | 8 nodes, hidden targets | 8 nodes, do, hidden targets |
|---|---|---|---|---|
| observational ×1 | 3.89 | 3.89 | 3.89 | 3.89 |
| observational ×2 | 3.93 | 3.93 | 3.93 | 3.93 |
| observational ×c* (c* = 2 known, 2 hidden) | 3.93 | 3.93 | 3.93 | 3.93 |
| observational + W λ=1 | 1.00 | 1.00 | 1.00 | 1.00 |
| pooled ×1 | 1.00 | 1.00 | 4.98 | 4.81 |
| pooled ×2 | 1.00 | 1.00 | 4.39 | 4.24 |
| pooled ×c* (c* = 2 known, 1 hidden) | 1.00 | 1.00 | 4.98 | 4.81 |
| pooled + W λ=1 | 1.00 | 1.00 | 1.00 | 1.00 |
| regime ×1 | 1.00 | 1.00 | 1.00 | 1.00 |
| regime ×2 | 1.00 | 1.00 | 1.00 | 1.00 |
| regime ×c* (c* = 2 known, 2 hidden) | 1.00 | 1.00 | 1.00 | 1.00 |
| regime + W λ=1 | 1.00 | 1.00 | 1.00 | 1.00 |

A share of successes is over the datasets of the condition that have a true graph and whose design the scorer accepts, a failed run counted as no success: [n] is their number when it is smaller than the datasets of the condition, [k failed] the failed runs among them. Other cells are over the runs that finished, [k] their number when it is smaller.

### E4, 8 nodes: the truth is the unique minimiser against the multiplier c of the price of an edge

| score | condition | c=0.25 | c=0.5 | c=1 | c=1.5 | c=2 | c=2.5 | c=3 | c=4 | c=5 | c=7 | W λ=1 | c nearest W |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| observational | 8 nodes | 0.000 | 0.010 | 0.040 | 0.040 | 0.050 | 0.050 | 0.050 | 0.050 | 0.050 | 0.040 | 0.540 | 2/2.5/3/4/5 |
| observational | 8 nodes, do | 0.000 | 0.010 | 0.040 | 0.040 | 0.050 | 0.050 | 0.050 | 0.050 | 0.050 | 0.040 | 0.610 | 2/2.5/3/4/5 |
| observational | 8 nodes, hidden targets | 0.000 | 0.010 | 0.040 | 0.040 | 0.050 | 0.050 | 0.050 | 0.050 | 0.050 | 0.040 | 0.540 | 2/2.5/3/4/5 |
| observational | 8 nodes, do, hidden targets | 0.000 | 0.010 | 0.040 | 0.040 | 0.050 | 0.050 | 0.050 | 0.050 | 0.050 | 0.040 | 0.180 | 2/2.5/3/4/5 |
| pooled | 8 nodes | 0.020 | 0.330 | 0.860 | 0.970 | 0.990 | 0.990 | 0.990 | 0.990 | 0.990 | 0.970 | 0.980 | 1.5/2/2.5/3/4/5/7 |
| pooled | 8 nodes, do | 0.020 | 0.310 | 0.850 | 0.960 | 0.990 | 1.000 | 1.000 | 1.000 | 1.000 | 0.980 | 0.980 | 7 |
| pooled | 8 nodes, hidden targets | 0.010 | 0.020 | 0.030 | 0.060 | 0.060 | 0.060 | 0.060 | 0.060 | 0.060 | 0.060 | 0.670 | 1.5/2/2.5/3/4/5/7 |
| pooled | 8 nodes, do, hidden targets | 0.000 | 0.000 | 0.050 | 0.060 | 0.060 | 0.060 | 0.060 | 0.060 | 0.060 | 0.060 | 0.230 | 1.5/2/2.5/3/4/5/7 |
| regime | 8 nodes | 0.020 | 0.330 | 0.830 | 0.930 | 0.970 | 0.970 | 0.970 | 0.970 | 0.970 | 0.920 | 0.960 | 2/2.5/3/4/5 |
| regime | 8 nodes, do | 0.010 | 0.270 | 0.810 | 0.980 | 0.990 | 0.990 | 1.000 | 1.000 | 0.990 | 0.980 | 0.990 | 2/2.5/5 |
| regime | 8 nodes, hidden targets | 0.020 | 0.330 | 0.830 | 0.930 | 0.970 | 0.970 | 0.970 | 0.970 | 0.970 | 0.920 | 0.960 | 2/2.5/3/4/5 |
| regime | 8 nodes, do, hidden targets | 0.010 | 0.150 | 0.300 | 0.400 | 0.400 | 0.420 | 0.420 | 0.430 | 0.410 | 0.400 | 0.400 | 1.5/2/7 |
| regime, own shift | 8 nodes | 0.020 | 0.360 | 0.850 | 0.940 | 0.970 | 0.970 | 0.970 | 0.970 | 0.970 | 0.940 | — | — |
| regime, own shift | 8 nodes, do | 0.010 | 0.270 | 0.800 | 0.980 | 0.990 | 1.000 | 1.000 | 1.000 | 0.990 | 0.980 | — | — |
| regime, own shift | 8 nodes, hidden targets | 0.020 | 0.360 | 0.850 | 0.940 | 0.970 | 0.970 | 0.970 | 0.970 | 0.970 | 0.940 | — | — |
| regime, own shift | 8 nodes, do, hidden targets | 0.010 | 0.120 | 0.290 | 0.400 | 0.400 | 0.410 | 0.430 | 0.430 | 0.410 | 0.400 | — | — |

A share of successes is over the datasets of the condition that have a true graph and whose design the scorer accepts, a failed run counted as no success: [n] is their number when it is smaller than the datasets of the condition, [k failed] the failed runs among them. Other cells are over the runs that finished, [k] their number when it is smaller.
regime, own shift: taken at every multiplier but never with W, which experiment 1 does not define for it; a dash under W and no multiplier nearest to it.

### E4, 8 nodes: π of the generating graph, mean

| criterion | 8 nodes | 8 nodes, do | 8 nodes, hidden targets | 8 nodes, do, hidden targets |
|---|---|---|---|---|
| observational ×1 | 0.0088 | 0.0088 | 0.0088 | 0.0088 |
| observational ×2 | 0.1376 | 0.1376 | 0.1376 | 0.1376 |
| observational ×c* (c* = 2 known, 2 hidden) | 0.1376 | 0.1376 | 0.1376 | 0.1376 |
| observational + W λ=1 | 0.1499 | 0.1855 | 0.1499 | 0.1262 |
| pooled ×1 | 0.2245 | 0.2205 | 0.0447 | 0.0286 |
| pooled ×2 | 0.9227 | 0.9253 | 0.2084 | 0.1788 |
| pooled ×c* (c* = 2 known, 1 hidden) | 0.9227 | 0.9253 | 0.0447 | 0.0286 |
| pooled + W λ=1 | 0.8882 | 0.8844 | 0.2671 | 0.1874 |
| regime ×1 | 0.2323 | 0.2155 | 0.2323 | 0.0900 |
| regime ×2 | 0.9120 | 0.9241 | 0.9120 | 0.3761 |
| regime ×c* (c* = 2 known, 2 hidden) | 0.9120 | 0.9241 | 0.9120 | 0.3761 |
| regime + W λ=1 | 0.8781 | 0.8836 | 0.8781 | 0.3546 |

A share of successes is over the datasets of the condition that have a true graph and whose design the scorer accepts, a failed run counted as no success: [n] is their number when it is smaller than the datasets of the condition, [k failed] the failed runs among them. Other cells are over the runs that finished, [k] their number when it is smaller.

### E4, 8 nodes: the graph of the edges with probability above 1/2 + 1e-9 under π is the generating graph

| criterion | 8 nodes | 8 nodes, do | 8 nodes, hidden targets | 8 nodes, do, hidden targets |
|---|---|---|---|---|
| observational ×1 | 0.180 | 0.180 | 0.180 | 0.180 |
| observational ×2 | 0.230 | 0.230 | 0.230 | 0.230 |
| observational ×c* (c* = 2 known, 2 hidden) | 0.230 | 0.230 | 0.230 | 0.230 |
| observational + W λ=1 | 0.330 | 0.460 | 0.330 | 0.220 |
| pooled ×1 | 0.890 | 0.880 | 0.310 | 0.230 |
| pooled ×2 | 0.990 | 0.990 | 0.310 | 0.250 |
| pooled ×c* (c* = 2 known, 1 hidden) | 0.990 | 0.990 | 0.310 | 0.230 |
| pooled + W λ=1 | 0.990 | 0.980 | 0.520 | 0.300 |
| regime ×1 | 0.860 | 0.860 | 0.860 | 0.340 |
| regime ×2 | 0.970 | 0.990 | 0.970 | 0.400 |
| regime ×c* (c* = 2 known, 2 hidden) | 0.970 | 0.990 | 0.970 | 0.400 |
| regime + W λ=1 | 0.960 | 0.990 | 0.960 | 0.400 |

A share of successes is over the datasets of the condition that have a true graph and whose design the scorer accepts, a failed run counted as no success: [n] is their number when it is smaller than the datasets of the condition, [k failed] the failed runs among them. Other cells are over the runs that finished, [k] their number when it is smaller.
The graph of the edges above 1/2 keeps an edge whose probability exceeds 1/2 by more than 1e-9: the two orientations of an edge the data cannot orient have probability 1/2 each up to rounding, so an edge within 1e-9 of 1/2 is left out.

### E4, 8 nodes: Brier score / expected calibration error of the edge probabilities of π against the generating graph

| criterion | 8 nodes | 8 nodes, do | 8 nodes, hidden targets | 8 nodes, do, hidden targets |
|---|---|---|---|---|
| observational ×1 | 0.0563 / 0.0518 | 0.0563 / 0.0518 | 0.0563 / 0.0518 | 0.0563 / 0.0518 |
| observational ×2 | 0.0565 / 0.0232 | 0.0565 / 0.0232 | 0.0565 / 0.0232 | 0.0565 / 0.0232 |
| observational ×c* (c* = 2 known, 2 hidden) | 0.0565 / 0.0232 | 0.0565 / 0.0232 | 0.0565 / 0.0232 | 0.0565 / 0.0232 |
| observational + W λ=1 | 0.0408 / 0.0134 | 0.0318 / 0.0132 | 0.0408 / 0.0134 | 0.0460 / 0.0064 |
| pooled ×1 | 0.0031 / 0.0255 | 0.0034 / 0.0257 | 0.0405 / 0.0346 | 0.0456 / 0.0342 |
| pooled ×2 | 0.0002 / 0.0015 | 0.0001 / 0.0014 | 0.0436 / 0.0182 | 0.0482 / 0.0192 |
| pooled ×c* (c* = 2 known, 1 hidden) | 0.0002 / 0.0015 | 0.0001 / 0.0014 | 0.0405 / 0.0346 | 0.0456 / 0.0342 |
| pooled + W λ=1 | 0.0003 / 0.0021 | 0.0002 / 0.0022 | 0.0277 / 0.0147 | 0.0338 / 0.0077 |
| regime ×1 | 0.0034 / 0.0246 | 0.0035 / 0.0261 | 0.0034 / 0.0246 | 0.0365 / 0.0257 |
| regime ×2 | 0.0006 / 0.0016 | 0.0001 / 0.0014 | 0.0006 / 0.0016 | 0.0314 / 0.0296 |
| regime ×c* (c* = 2 known, 2 hidden) | 0.0006 / 0.0016 | 0.0001 / 0.0014 | 0.0006 / 0.0016 | 0.0314 / 0.0296 |
| regime + W λ=1 | 0.0007 / 0.0022 | 0.0002 / 0.0022 | 0.0007 / 0.0022 | 0.0325 / 0.0297 |

π(G) ∝ exp(-J(G)) over every DAG, exact. Brier: the mean squared difference between the probability of a candidate edge and whether the generating graph has it; calibration error: the expected calibration error over ten bins of equal width, weighted by their size. Both pool the candidate edges of every dataset on which the criterion ran, [k] their number when it is smaller than the datasets of the condition.

### E4, 8 nodes: Brier score / expected calibration error of the edge probabilities of π against the multiplier c

| score | condition | c=0.25 | c=0.5 | c=1 | c=1.5 | c=2 | c=2.5 | c=3 | c=4 | c=5 | c=7 | W λ=1 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| observational | 8 nodes | 0.1165 / 0.1916 | 0.0850 / 0.1369 | 0.0563 / 0.0518 | 0.0534 / 0.0116 | 0.0565 / 0.0232 | 0.0606 / 0.0304 | 0.0648 / 0.0380 | 0.0718 / 0.0469 | 0.0805 / 0.0597 | 0.0933 / 0.0760 | 0.0408 / 0.0134 |
| observational | 8 nodes, do | 0.1165 / 0.1916 | 0.0850 / 0.1369 | 0.0563 / 0.0518 | 0.0534 / 0.0116 | 0.0565 / 0.0232 | 0.0606 / 0.0304 | 0.0648 / 0.0380 | 0.0718 / 0.0469 | 0.0805 / 0.0597 | 0.0933 / 0.0760 | 0.0318 / 0.0132 |
| observational | 8 nodes, hidden targets | 0.1165 / 0.1916 | 0.0850 / 0.1369 | 0.0563 / 0.0518 | 0.0534 / 0.0116 | 0.0565 / 0.0232 | 0.0606 / 0.0304 | 0.0648 / 0.0380 | 0.0718 / 0.0469 | 0.0805 / 0.0597 | 0.0933 / 0.0760 | 0.0408 / 0.0134 |
| observational | 8 nodes, do, hidden targets | 0.1165 / 0.1916 | 0.0850 / 0.1369 | 0.0563 / 0.0518 | 0.0534 / 0.0116 | 0.0565 / 0.0232 | 0.0606 / 0.0304 | 0.0648 / 0.0380 | 0.0718 / 0.0469 | 0.0805 / 0.0597 | 0.0933 / 0.0760 | 0.0460 / 0.0064 |
| pooled | 8 nodes | 0.0486 / 0.1355 | 0.0211 / 0.0856 | 0.0031 / 0.0255 | 0.0006 / 0.0061 | 0.0002 / 0.0015 | 0.0001 / 0.0005 | 0.0001 / 0.0003 | 0.0001 / 0.0002 | 0.0003 / 0.0004 | 0.0007 / 0.0008 | 0.0003 / 0.0021 |
| pooled | 8 nodes, do | 0.0483 / 0.1349 | 0.0211 / 0.0854 | 0.0034 / 0.0257 | 0.0006 / 0.0062 | 0.0001 / 0.0014 | 0.0000 / 0.0003 | 0.0000 / 0.0001 | 0.0000 / 0.0000 | 0.0000 / 0.0001 | 0.0004 / 0.0004 | 0.0002 / 0.0022 |
| pooled | 8 nodes, hidden targets | 0.0945 / 0.1827 | 0.0611 / 0.1170 | 0.0405 / 0.0346 | 0.0404 / 0.0096 | 0.0436 / 0.0182 | 0.0461 / 0.0231 | 0.0481 / 0.0280 | 0.0521 / 0.0292 | 0.0592 / 0.0406 | 0.0655 / 0.0487 | 0.0277 / 0.0147 |
| pooled | 8 nodes, do, hidden targets | 0.1008 / 0.1861 | 0.0673 / 0.1204 | 0.0456 / 0.0342 | 0.0450 / 0.0069 | 0.0482 / 0.0192 | 0.0503 / 0.0238 | 0.0516 / 0.0284 | 0.0545 / 0.0305 | 0.0597 / 0.0365 | 0.0734 / 0.0543 | 0.0338 / 0.0077 |
| regime | 8 nodes | 0.0480 / 0.1345 | 0.0208 / 0.0843 | 0.0034 / 0.0246 | 0.0010 / 0.0058 | 0.0006 / 0.0016 | 0.0005 / 0.0009 | 0.0005 / 0.0007 | 0.0005 / 0.0007 | 0.0007 / 0.0007 | 0.0021 / 0.0025 | 0.0007 / 0.0022 |
| regime | 8 nodes, do | 0.0492 / 0.1354 | 0.0219 / 0.0860 | 0.0035 / 0.0261 | 0.0005 / 0.0062 | 0.0001 / 0.0014 | 0.0001 / 0.0004 | 0.0000 / 0.0002 | 0.0000 / 0.0001 | 0.0001 / 0.0002 | 0.0004 / 0.0004 | 0.0002 / 0.0022 |
| regime | 8 nodes, hidden targets | 0.0480 / 0.1345 | 0.0208 / 0.0843 | 0.0034 / 0.0246 | 0.0010 / 0.0058 | 0.0006 / 0.0016 | 0.0005 / 0.0009 | 0.0005 / 0.0007 | 0.0005 / 0.0007 | 0.0007 / 0.0007 | 0.0021 / 0.0025 | 0.0007 / 0.0022 |
| regime | 8 nodes, do, hidden targets | 0.0820 / 0.1526 | 0.0550 / 0.0954 | 0.0365 / 0.0257 | 0.0327 / 0.0261 | 0.0314 / 0.0296 | 0.0304 / 0.0293 | 0.0294 / 0.0291 | 0.0283 / 0.0273 | 0.0294 / 0.0292 | 0.0305 / 0.0301 | 0.0325 / 0.0297 |
| regime, own shift | 8 nodes | 0.0484 / 0.1348 | 0.0211 / 0.0846 | 0.0035 / 0.0247 | 0.0010 / 0.0059 | 0.0006 / 0.0016 | 0.0006 / 0.0006 | 0.0005 / 0.0006 | 0.0006 / 0.0007 | 0.0008 / 0.0010 | 0.0018 / 0.0018 | — |
| regime, own shift | 8 nodes, do | 0.0496 / 0.1358 | 0.0222 / 0.0864 | 0.0037 / 0.0263 | 0.0006 / 0.0065 | 0.0002 / 0.0014 | 0.0001 / 0.0005 | 0.0001 / 0.0003 | 0.0001 / 0.0002 | 0.0001 / 0.0001 | 0.0004 / 0.0006 | — |
| regime, own shift | 8 nodes, hidden targets | 0.0484 / 0.1348 | 0.0211 / 0.0846 | 0.0035 / 0.0247 | 0.0010 / 0.0059 | 0.0006 / 0.0016 | 0.0006 / 0.0006 | 0.0005 / 0.0006 | 0.0006 / 0.0007 | 0.0008 / 0.0010 | 0.0018 / 0.0018 | — |
| regime, own shift | 8 nodes, do, hidden targets | 0.0830 / 0.1524 | 0.0559 / 0.0966 | 0.0370 / 0.0258 | 0.0333 / 0.0270 | 0.0324 / 0.0303 | 0.0313 / 0.0309 | 0.0296 / 0.0289 | 0.0287 / 0.0276 | 0.0295 / 0.0288 | 0.0311 / 0.0301 | — |

π(G) ∝ exp(-J(G)) over every DAG, exact. Brier: the mean squared difference between the probability of a candidate edge and whether the generating graph has it; calibration error: the expected calibration error over ten bins of equal width, weighted by their size. Both pool the candidate edges of every dataset on which the criterion ran, [k] their number when it is smaller than the datasets of the condition.
regime, own shift: taken at every multiplier but never with W, which experiment 1 does not define for it; a dash under W and no multiplier nearest to it.

### E4, 8 nodes: McNemar of W against the price (unique minimiser = truth)

| pair | 8 nodes | 8 nodes, do | 8 nodes, hidden targets | 8 nodes, do, hidden targets |
|---|---|---|---|---|
| observational + W λ=1 against observational ×2 | 49:0 p=<1e-4 | 56:0 p=<1e-4 | 49:0 p=<1e-4 | 13:0 p=0.00024 |
| observational + W λ=1 against observational ×c* | 49:0 p=<1e-4 | 56:0 p=<1e-4 | 49:0 p=<1e-4 | 13:0 p=0.00024 |
| pooled + W λ=1 against pooled ×2 | 0:1 p=1 | 0:1 p=1 | 61:0 p=<1e-4 | 17:0 p=<1e-4 |
| pooled + W λ=1 against pooled ×c* | 0:1 p=1 | 0:1 p=1 | 64:0 p=<1e-4 | 18:0 p=<1e-4 |
| regime + W λ=1 against regime ×2 | 0:1 p=1 | 0:0 p=1 | 0:1 p=1 | 0:0 p=1 |
| regime + W λ=1 against regime ×c* | 0:1 p=1 | 0:0 p=1 | 0:1 p=1 | 0:0 p=1 |

a:b = datasets where only W is right : only the price is right.
McNemar pairs every dataset of the two rows that has a true graph and whose design both scorers accept; a failed run is a wrong answer, [a / b failed] counts them on the first / second side. [n] is the number of pairs when it is smaller than the datasets of the condition; n/a (no pairs) where none is left. p-values are exact two-sided and not corrected for the number of comparisons.

### E4, 8 nodes: the regime score with hidden targets against the pooled score with known targets on the same rows, both at c = 2

| pair | 8 nodes / 8 nodes, hidden targets | 8 nodes, do / 8 nodes, do, hidden targets |
|---|---|---|
| regime ×2, hidden targets, against pooled ×2, known: unique minimiser = truth, McNemar | 0:2 p=0.5 | 0:59 p=<1e-4 |
| random pick, mean, regime ×2 hidden / pooled ×2 known, Wilcoxon | 0.970 / 0.990 0:2 (ranks 0:3) p=0.16 (normal) | 0.400 / 0.990 0:59 (ranks 0:1770) p=<1e-4 (normal) |
| Hamming distance over the listed minimisers (at most 1024), mean, regime ×2 hidden / pooled ×2 known, Wilcoxon | 0.03 / 0.01 0:2 (ranks 0:3) p=0.16 (normal) | 1.05 / 0.01 0:60 (ranks 0:1830) p=<1e-4 (normal) |

Each column: a condition with known targets / the same rows with the targets hidden. a:b = datasets where only the first criterion is right : only the second is right.
McNemar pairs every dataset of the two rows that has a true graph and whose design both scorers accept; a failed run is a wrong answer, [a / b failed] counts them on the first / second side. [n] is the number of pairs when it is smaller than the datasets of the condition; n/a (no pairs) where none is left. p-values are exact two-sided and not corrected for the number of comparisons.
Random pick: 1 / the number of minimisers when the truth is among them, else 0, every minimiser counted. Wilcoxon: the means, a:b the pairs in which the regime score with hidden targets is ahead (a higher random pick, a smaller Hamming distance) : the pooled score with known targets is, equal pairs left out, and the two-sided signed-rank p-value, over the datasets where both criteria finished, [k] their number when it is smaller, n/a (no pairs) where there is none. The unique outcome counts a tie with the truth as a miss, so it favours a score that never ties exactly, as the regime score with its variance per regime, over one that ties exactly on graphs it cannot tell apart, as the pooled score, which is score-equivalent on the rows its nodes share; the random pick, which counts every minimiser, and the Hamming distance, a mean over the listed minimisers (at most 1024), count a tie by its members.
Wilcoxon signed-rank: equal pairs are dropped first; p from the exact distribution of the statistic (exact) when no two absolute differences are equal and at most 50 pairs differ, otherwise from its normal approximation with the correction for ties (normal).
Ranks x:y beside the counts a:b of the pairs in which each side is ahead: the sums of the ranks of the absolute differences over those pairs, in the same order, equal pairs left out and equal differences given their mean rank. The signed-rank test reads the ranks, not the counts: a side can be ahead in more pairs and behind by the sums of ranks, and the test then leans to the side of the larger sum.

### E4, 8 nodes: root mean square error of the fitted coefficients of the first minimiser, mean

| criterion | 8 nodes | 8 nodes, do | 8 nodes, hidden targets | 8 nodes, do, hidden targets |
|---|---|---|---|---|
| observational ×1 | 0.182 | 0.182 | 0.182 | 0.182 |
| observational ×2 | 0.202 | 0.202 | 0.202 | 0.202 |
| observational ×c* (c* = 2 known, 2 hidden) | 0.202 | 0.202 | 0.202 | 0.202 |
| observational + W λ=1 | 0.113 | 0.090 | 0.113 | 0.190 |
| pooled ×1 | 0.007 | 0.007 | 0.153 | 0.173 |
| pooled ×2 | 0.007 | 0.006 | 0.154 | 0.169 |
| pooled ×c* (c* = 2 known, 1 hidden) | 0.007 | 0.006 | 0.153 | 0.173 |
| pooled + W λ=1 | 0.007 | 0.007 | 0.073 | 0.148 |
| regime ×1 | 0.009 | 0.007 | 0.009 | 0.115 |
| regime ×2 | 0.008 | 0.007 | 0.008 | 0.110 |
| regime ×c* (c* = 2 known, 2 hidden) | 0.008 | 0.007 | 0.008 | 0.110 |
| regime + W λ=1 | 0.008 | 0.007 | 0.008 | 0.111 |

A share of successes is over the datasets of the condition that have a true graph and whose design the scorer accepts, a failed run counted as no success: [n] is their number when it is smaller than the datasets of the condition, [k failed] the failed runs among them. Other cells are over the runs that finished, [k] their number when it is smaller.

### E4, 8 nodes: largest condition number of the Gram matrix of the parents on regime 0, first minimiser, median

| criterion | 8 nodes | 8 nodes, do | 8 nodes, hidden targets | 8 nodes, do, hidden targets |
|---|---|---|---|---|
| observational ×1 | 21.88 | 21.88 | 21.88 | 21.88 |
| observational ×2 | 19.71 | 19.71 | 19.71 | 19.71 |
| observational ×c* (c* = 2 known, 2 hidden) | 19.71 | 19.71 | 19.71 | 19.71 |
| observational + W λ=1 | 21.33 | 21.32 | 21.33 | 21.33 |
| pooled ×1 | 21.89 | 21.89 | 21.58 | 21.58 |
| pooled ×2 | 21.58 | 21.58 | 21.58 | 21.33 |
| pooled ×c* (c* = 2 known, 1 hidden) | 21.58 | 21.58 | 21.58 | 21.58 |
| pooled + W λ=1 | 21.58 | 21.58 | 21.58 | 22.26 |
| regime ×1 | 21.89 | 21.89 | 21.89 | 21.96 |
| regime ×2 | 21.58 | 21.58 | 21.58 | 21.58 |
| regime ×c* (c* = 2 known, 2 hidden) | 21.58 | 21.58 | 21.58 | 21.58 |
| regime + W λ=1 | 21.58 | 21.58 | 21.58 | 21.58 |

A share of successes is over the datasets of the condition that have a true graph and whose design the scorer accepts, a failed run counted as no success: [n] is their number when it is smaller than the datasets of the condition, [k failed] the failed runs among them. Other cells are over the runs that finished, [k] their number when it is smaller.

### E4, 10 nodes: the truth is the unique minimiser

| criterion | 10 nodes | 10 nodes, do | 10 nodes, hidden targets | 10 nodes, do, hidden targets |
|---|---|---|---|---|
| observational ×1 | 0.020 | 0.020 | 0.020 | 0.020 |
| observational ×2 | 0.020 | 0.020 | 0.020 | 0.020 |
| observational ×c* (c* = 2 known, 2 hidden) | 0.020 | 0.020 | 0.020 | 0.020 |
| observational + W λ=1 | 0.590 | 0.670 | 0.590 | 0.200 |
| pooled ×1 | 0.780 | 0.740 | 0.050 | 0.040 |
| pooled ×2 | 0.990 | 0.980 | 0.040 | 0.020 |
| pooled ×c* (c* = 2 known, 1 hidden) | 0.990 | 0.980 | 0.050 | 0.040 |
| pooled + W λ=1 | 0.960 | 0.960 | 0.790 | 0.250 |
| regime ×1 | 0.750 | 0.720 | 0.750 | 0.230 |
| regime ×2 | 0.970 | 0.990 | 0.970 | 0.330 |
| regime ×c* (c* = 2 known, 2 hidden) | 0.970 | 0.990 | 0.970 | 0.330 |
| regime + W λ=1 | 0.960 | 0.970 | 0.960 | 0.300 |

A share of successes is over the datasets of the condition that have a true graph and whose design the scorer accepts, a failed run counted as no success: [n] is their number when it is smaller than the datasets of the condition, [k failed] the failed runs among them. Other cells are over the runs that finished, [k] their number when it is smaller.

### E4, 10 nodes: chance that a minimiser drawn at random is the truth (1 / number of minimisers when the truth is among them, else 0), mean

| criterion | 10 nodes | 10 nodes, do | 10 nodes, hidden targets | 10 nodes, do, hidden targets |
|---|---|---|---|---|
| observational ×1 | 0.099 | 0.099 | 0.099 | 0.099 |
| observational ×2 | 0.178 | 0.178 | 0.178 | 0.178 |
| observational ×c* (c* = 2 known, 2 hidden) | 0.178 | 0.178 | 0.178 | 0.178 |
| observational + W λ=1 | 0.590 | 0.670 | 0.590 | 0.200 |
| pooled ×1 | 0.780 | 0.740 | 0.189 | 0.133 |
| pooled ×2 | 0.990 | 0.980 | 0.213 | 0.162 |
| pooled ×c* (c* = 2 known, 1 hidden) | 0.990 | 0.980 | 0.189 | 0.133 |
| pooled + W λ=1 | 0.960 | 0.960 | 0.790 | 0.250 |
| regime ×1 | 0.750 | 0.720 | 0.750 | 0.230 |
| regime ×2 | 0.970 | 0.990 | 0.970 | 0.330 |
| regime ×c* (c* = 2 known, 2 hidden) | 0.970 | 0.990 | 0.970 | 0.330 |
| regime + W λ=1 | 0.960 | 0.970 | 0.960 | 0.300 |

A share of successes is over the datasets of the condition that have a true graph and whose design the scorer accepts, a failed run counted as no success: [n] is their number when it is smaller than the datasets of the condition, [k failed] the failed runs among them. Other cells are over the runs that finished, [k] their number when it is smaller.

### E4, 10 nodes: the truth is among the minimisers (ties count)

| criterion | 10 nodes | 10 nodes, do | 10 nodes, hidden targets | 10 nodes, do, hidden targets |
|---|---|---|---|---|
| observational ×1 | 0.360 | 0.360 | 0.360 | 0.360 |
| observational ×2 | 0.650 | 0.650 | 0.650 | 0.650 |
| observational ×c* (c* = 2 known, 2 hidden) | 0.650 | 0.650 | 0.650 | 0.650 |
| observational + W λ=1 | 0.590 | 0.670 | 0.590 | 0.200 |
| pooled ×1 | 0.780 | 0.740 | 0.650 | 0.470 |
| pooled ×2 | 0.990 | 0.980 | 0.770 | 0.670 |
| pooled ×c* (c* = 2 known, 1 hidden) | 0.990 | 0.980 | 0.650 | 0.470 |
| pooled + W λ=1 | 0.960 | 0.960 | 0.790 | 0.250 |
| regime ×1 | 0.750 | 0.720 | 0.750 | 0.230 |
| regime ×2 | 0.970 | 0.990 | 0.970 | 0.330 |
| regime ×c* (c* = 2 known, 2 hidden) | 0.970 | 0.990 | 0.970 | 0.330 |
| regime + W λ=1 | 0.960 | 0.970 | 0.960 | 0.300 |

A share of successes is over the datasets of the condition that have a true graph and whose design the scorer accepts, a failed run counted as no success: [n] is their number when it is smaller than the datasets of the condition, [k failed] the failed runs among them. Other cells are over the runs that finished, [k] their number when it is smaller.

### E4, 10 nodes: number of tied minimisers, mean

| criterion | 10 nodes | 10 nodes, do | 10 nodes, hidden targets | 10 nodes, do, hidden targets |
|---|---|---|---|---|
| observational ×1 | 5.18 | 5.18 | 5.18 | 5.18 |
| observational ×2 | 5.93 | 5.93 | 5.93 | 5.93 |
| observational ×c* (c* = 2 known, 2 hidden) | 5.93 | 5.93 | 5.93 | 5.93 |
| observational + W λ=1 | 1.00 | 1.00 | 1.00 | 1.00 |
| pooled ×1 | 1.00 | 1.00 | 6.53 | 6.08 |
| pooled ×2 | 1.00 | 1.00 | 6.90 | 6.49 |
| pooled ×c* (c* = 2 known, 1 hidden) | 1.00 | 1.00 | 6.53 | 6.08 |
| pooled + W λ=1 | 1.00 | 1.00 | 1.00 | 1.00 |
| regime ×1 | 1.00 | 1.00 | 1.00 | 1.00 |
| regime ×2 | 1.00 | 1.00 | 1.00 | 1.00 |
| regime ×c* (c* = 2 known, 2 hidden) | 1.00 | 1.00 | 1.00 | 1.00 |
| regime + W λ=1 | 1.00 | 1.00 | 1.00 | 1.00 |

A share of successes is over the datasets of the condition that have a true graph and whose design the scorer accepts, a failed run counted as no success: [n] is their number when it is smaller than the datasets of the condition, [k failed] the failed runs among them. Other cells are over the runs that finished, [k] their number when it is smaller.

### E4, 10 nodes: the truth is the unique minimiser against the multiplier c of the price of an edge

| score | condition | c=0.25 | c=0.5 | c=1 | c=1.5 | c=2 | c=2.5 | c=3 | c=4 | c=5 | c=7 | W λ=1 | c nearest W |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| observational | 10 nodes | 0.000 | 0.020 | 0.020 | 0.020 | 0.020 | 0.010 | 0.020 | 0.020 | 0.020 | 0.020 | 0.590 | 0.5/1/1.5/2/3/4/5/7 |
| observational | 10 nodes, do | 0.000 | 0.020 | 0.020 | 0.020 | 0.020 | 0.010 | 0.020 | 0.020 | 0.020 | 0.020 | 0.670 | 0.5/1/1.5/2/3/4/5/7 |
| observational | 10 nodes, hidden targets | 0.000 | 0.020 | 0.020 | 0.020 | 0.020 | 0.010 | 0.020 | 0.020 | 0.020 | 0.020 | 0.590 | 0.5/1/1.5/2/3/4/5/7 |
| observational | 10 nodes, do, hidden targets | 0.000 | 0.020 | 0.020 | 0.020 | 0.020 | 0.010 | 0.020 | 0.020 | 0.020 | 0.020 | 0.200 | 0.5/1/1.5/2/3/4/5/7 |
| pooled | 10 nodes | 0.000 | 0.180 | 0.780 | 0.940 | 0.990 | 1.000 | 1.000 | 1.000 | 1.000 | 0.920 | 0.960 | 1.5 |
| pooled | 10 nodes, do | 0.000 | 0.100 | 0.740 | 0.940 | 0.980 | 1.000 | 1.000 | 1.000 | 1.000 | 0.950 | 0.960 | 7 |
| pooled | 10 nodes, hidden targets | 0.000 | 0.030 | 0.050 | 0.050 | 0.040 | 0.040 | 0.040 | 0.030 | 0.030 | 0.020 | 0.790 | 1/1.5 |
| pooled | 10 nodes, do, hidden targets | 0.000 | 0.000 | 0.040 | 0.030 | 0.020 | 0.020 | 0.020 | 0.020 | 0.010 | 0.010 | 0.250 | 1 |
| regime | 10 nodes | 0.000 | 0.150 | 0.750 | 0.940 | 0.970 | 0.990 | 0.990 | 0.990 | 0.990 | 0.900 | 0.960 | 2 |
| regime | 10 nodes, do | 0.000 | 0.110 | 0.720 | 0.950 | 0.990 | 1.000 | 1.000 | 1.000 | 1.000 | 0.950 | 0.970 | 1.5/2/7 |
| regime | 10 nodes, hidden targets | 0.000 | 0.150 | 0.750 | 0.940 | 0.970 | 0.990 | 0.990 | 0.990 | 0.990 | 0.900 | 0.960 | 2 |
| regime | 10 nodes, do, hidden targets | 0.000 | 0.060 | 0.230 | 0.290 | 0.330 | 0.340 | 0.340 | 0.340 | 0.330 | 0.320 | 0.300 | 1.5 |
| regime, own shift | 10 nodes | 0.000 | 0.170 | 0.760 | 0.940 | 0.970 | 0.990 | 0.990 | 0.990 | 0.970 | 0.900 | — | — |
| regime, own shift | 10 nodes, do | 0.000 | 0.100 | 0.700 | 0.940 | 0.990 | 1.000 | 1.000 | 1.000 | 1.000 | 0.950 | — | — |
| regime, own shift | 10 nodes, hidden targets | 0.000 | 0.170 | 0.760 | 0.940 | 0.970 | 0.990 | 0.990 | 0.990 | 0.970 | 0.900 | — | — |
| regime, own shift | 10 nodes, do, hidden targets | 0.000 | 0.050 | 0.270 | 0.330 | 0.360 | 0.370 | 0.370 | 0.370 | 0.360 | 0.350 | — | — |

A share of successes is over the datasets of the condition that have a true graph and whose design the scorer accepts, a failed run counted as no success: [n] is their number when it is smaller than the datasets of the condition, [k failed] the failed runs among them. Other cells are over the runs that finished, [k] their number when it is smaller.
regime, own shift: taken at every multiplier but never with W, which experiment 1 does not define for it; a dash under W and no multiplier nearest to it.

### E4, 10 nodes: π of the generating graph, mean

| criterion | 10 nodes | 10 nodes, do | 10 nodes, hidden targets | 10 nodes, do, hidden targets |
|---|---|---|---|---|
| observational ×1 | 0.0016 | 0.0016 | 0.0016 | 0.0016 |
| observational ×2 | 0.1059 | 0.1059 | 0.1059 | 0.1059 |
| observational ×c* (c* = 2 known, 2 hidden) | 0.1059 | 0.1059 | 0.1059 | 0.1059 |
| observational + W λ=1 | 0.1044 | 0.1237 | 0.1044 | 0.0897 |
| pooled ×1 | 0.0824 | 0.0792 | 0.0208 | 0.0117 |
| pooled ×2 | 0.8856 | 0.8823 | 0.1984 | 0.1526 |
| pooled ×c* (c* = 2 known, 1 hidden) | 0.8856 | 0.8823 | 0.0208 | 0.0117 |
| pooled + W λ=1 | 0.8316 | 0.8208 | 0.2354 | 0.1661 |
| regime ×1 | 0.0869 | 0.0766 | 0.0869 | 0.0346 |
| regime ×2 | 0.8825 | 0.8818 | 0.8825 | 0.2968 |
| regime ×c* (c* = 2 known, 2 hidden) | 0.8825 | 0.8818 | 0.8825 | 0.2968 |
| regime + W λ=1 | 0.8302 | 0.8195 | 0.8302 | 0.2727 |

A share of successes is over the datasets of the condition that have a true graph and whose design the scorer accepts, a failed run counted as no success: [n] is their number when it is smaller than the datasets of the condition, [k failed] the failed runs among them. Other cells are over the runs that finished, [k] their number when it is smaller.

### E4, 10 nodes: the graph of the edges with probability above 1/2 + 1e-9 under π is the generating graph

| criterion | 10 nodes | 10 nodes, do | 10 nodes, hidden targets | 10 nodes, do, hidden targets |
|---|---|---|---|---|
| observational ×1 | 0.250 | 0.250 | 0.250 | 0.250 |
| observational ×2 | 0.260 | 0.260 | 0.260 | 0.260 |
| observational ×c* (c* = 2 known, 2 hidden) | 0.260 | 0.260 | 0.260 | 0.260 |
| observational + W λ=1 | 0.390 | 0.480 | 0.390 | 0.280 |
| pooled ×1 | 0.860 | 0.800 | 0.310 | 0.270 |
| pooled ×2 | 0.990 | 0.980 | 0.300 | 0.260 |
| pooled ×c* (c* = 2 known, 1 hidden) | 0.990 | 0.980 | 0.310 | 0.270 |
| pooled + W λ=1 | 0.970 | 0.960 | 0.580 | 0.370 |
| regime ×1 | 0.830 | 0.800 | 0.830 | 0.280 |
| regime ×2 | 0.990 | 0.990 | 0.990 | 0.330 |
| regime ×c* (c* = 2 known, 2 hidden) | 0.990 | 0.990 | 0.990 | 0.330 |
| regime + W λ=1 | 0.960 | 0.980 | 0.960 | 0.300 |

A share of successes is over the datasets of the condition that have a true graph and whose design the scorer accepts, a failed run counted as no success: [n] is their number when it is smaller than the datasets of the condition, [k failed] the failed runs among them. Other cells are over the runs that finished, [k] their number when it is smaller.
The graph of the edges above 1/2 keeps an edge whose probability exceeds 1/2 by more than 1e-9: the two orientations of an edge the data cannot orient have probability 1/2 each up to rounding, so an edge within 1e-9 of 1/2 is left out.

### E4, 10 nodes: Brier score / expected calibration error of the edge probabilities of π against the generating graph

| criterion | 10 nodes | 10 nodes, do | 10 nodes, hidden targets | 10 nodes, do, hidden targets |
|---|---|---|---|---|
| observational ×1 | 0.0306 / 0.0611 | 0.0306 / 0.0611 | 0.0306 / 0.0611 | 0.0306 / 0.0611 |
| observational ×2 | 0.0254 / 0.0070 | 0.0254 / 0.0070 | 0.0254 / 0.0070 | 0.0254 / 0.0070 |
| observational ×c* (c* = 2 known, 2 hidden) | 0.0254 / 0.0070 | 0.0254 / 0.0070 | 0.0254 / 0.0070 | 0.0254 / 0.0070 |
| observational + W λ=1 | 0.0191 / 0.0218 | 0.0152 / 0.0233 | 0.0191 / 0.0218 | 0.0210 / 0.0176 |
| pooled ×1 | 0.0032 / 0.0273 | 0.0038 / 0.0280 | 0.0204 / 0.0365 | 0.0233 / 0.0385 |
| pooled ×2 | 0.0001 / 0.0014 | 0.0001 / 0.0014 | 0.0191 / 0.0088 | 0.0227 / 0.0092 |
| pooled ×c* (c* = 2 known, 1 hidden) | 0.0001 / 0.0014 | 0.0001 / 0.0014 | 0.0204 / 0.0365 | 0.0233 / 0.0385 |
| pooled + W λ=1 | 0.0002 / 0.0021 | 0.0003 / 0.0023 | 0.0138 / 0.0167 | 0.0171 / 0.0106 |
| regime ×1 | 0.0033 / 0.0268 | 0.0039 / 0.0284 | 0.0033 / 0.0268 | 0.0262 / 0.0275 |
| regime ×2 | 0.0002 / 0.0014 | 0.0001 / 0.0014 | 0.0002 / 0.0014 | 0.0210 / 0.0183 |
| regime ×c* (c* = 2 known, 2 hidden) | 0.0002 / 0.0014 | 0.0001 / 0.0014 | 0.0002 / 0.0014 | 0.0210 / 0.0183 |
| regime + W λ=1 | 0.0003 / 0.0021 | 0.0002 / 0.0023 | 0.0003 / 0.0021 | 0.0221 / 0.0190 |

π(G) ∝ exp(-J(G)) over every DAG, exact. Brier: the mean squared difference between the probability of a candidate edge and whether the generating graph has it; calibration error: the expected calibration error over ten bins of equal width, weighted by their size. Both pool the candidate edges of every dataset on which the criterion ran, [k] their number when it is smaller than the datasets of the condition.

### E4, 10 nodes: Brier score / expected calibration error of the edge probabilities of π against the multiplier c

| score | condition | c=0.25 | c=0.5 | c=1 | c=1.5 | c=2 | c=2.5 | c=3 | c=4 | c=5 | c=7 | W λ=1 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| observational | 10 nodes | 0.0923 / 0.1958 | 0.0601 / 0.1400 | 0.0306 / 0.0611 | 0.0252 / 0.0215 | 0.0254 / 0.0070 | 0.0270 / 0.0130 | 0.0286 / 0.0164 | 0.0310 / 0.0212 | 0.0347 / 0.0212 | 0.0493 / 0.0413 | 0.0191 / 0.0218 |
| observational | 10 nodes, do | 0.0923 / 0.1958 | 0.0601 / 0.1400 | 0.0306 / 0.0611 | 0.0252 / 0.0215 | 0.0254 / 0.0070 | 0.0270 / 0.0130 | 0.0286 / 0.0164 | 0.0310 / 0.0212 | 0.0347 / 0.0212 | 0.0493 / 0.0413 | 0.0152 / 0.0233 |
| observational | 10 nodes, hidden targets | 0.0923 / 0.1958 | 0.0601 / 0.1400 | 0.0306 / 0.0611 | 0.0252 / 0.0215 | 0.0254 / 0.0070 | 0.0270 / 0.0130 | 0.0286 / 0.0164 | 0.0310 / 0.0212 | 0.0347 / 0.0212 | 0.0493 / 0.0413 | 0.0191 / 0.0218 |
| observational | 10 nodes, do, hidden targets | 0.0923 / 0.1958 | 0.0601 / 0.1400 | 0.0306 / 0.0611 | 0.0252 / 0.0215 | 0.0254 / 0.0070 | 0.0270 / 0.0130 | 0.0286 / 0.0164 | 0.0310 / 0.0212 | 0.0347 / 0.0212 | 0.0493 / 0.0413 | 0.0210 / 0.0176 |
| pooled | 10 nodes | 0.0526 / 0.1504 | 0.0219 / 0.0932 | 0.0032 / 0.0273 | 0.0006 / 0.0063 | 0.0001 / 0.0014 | 0.0000 / 0.0003 | 0.0000 / 0.0001 | 0.0000 / 0.0000 | 0.0000 / 0.0001 | 0.0007 / 0.0008 | 0.0002 / 0.0021 |
| pooled | 10 nodes, do | 0.0540 / 0.1512 | 0.0230 / 0.0941 | 0.0038 / 0.0280 | 0.0008 / 0.0067 | 0.0001 / 0.0014 | 0.0000 / 0.0003 | 0.0000 / 0.0001 | 0.0000 / 0.0000 | 0.0000 / 0.0000 | 0.0004 / 0.0004 | 0.0003 / 0.0023 |
| pooled | 10 nodes, hidden targets | 0.0731 / 0.1769 | 0.0399 / 0.1117 | 0.0204 / 0.0365 | 0.0187 / 0.0118 | 0.0191 / 0.0088 | 0.0195 / 0.0111 | 0.0201 / 0.0126 | 0.0232 / 0.0142 | 0.0250 / 0.0150 | 0.0291 / 0.0184 | 0.0138 / 0.0167 |
| pooled | 10 nodes, do, hidden targets | 0.0799 / 0.1789 | 0.0451 / 0.1159 | 0.0233 / 0.0385 | 0.0216 / 0.0107 | 0.0227 / 0.0092 | 0.0243 / 0.0123 | 0.0256 / 0.0143 | 0.0273 / 0.0160 | 0.0306 / 0.0181 | 0.0354 / 0.0242 | 0.0171 / 0.0106 |
| regime | 10 nodes | 0.0519 / 0.1498 | 0.0217 / 0.0924 | 0.0033 / 0.0268 | 0.0006 / 0.0062 | 0.0002 / 0.0014 | 0.0001 / 0.0005 | 0.0001 / 0.0003 | 0.0001 / 0.0002 | 0.0003 / 0.0006 | 0.0015 / 0.0016 | 0.0003 / 0.0021 |
| regime | 10 nodes, do | 0.0550 / 0.1521 | 0.0236 / 0.0949 | 0.0039 / 0.0284 | 0.0007 / 0.0068 | 0.0001 / 0.0014 | 0.0000 / 0.0003 | 0.0000 / 0.0001 | 0.0000 / 0.0000 | 0.0000 / 0.0000 | 0.0004 / 0.0005 | 0.0002 / 0.0023 |
| regime | 10 nodes, hidden targets | 0.0519 / 0.1498 | 0.0217 / 0.0924 | 0.0033 / 0.0268 | 0.0006 / 0.0062 | 0.0002 / 0.0014 | 0.0001 / 0.0005 | 0.0001 / 0.0003 | 0.0001 / 0.0002 | 0.0003 / 0.0006 | 0.0015 / 0.0016 | 0.0003 / 0.0021 |
| regime | 10 nodes, do, hidden targets | 0.0768 / 0.1608 | 0.0461 / 0.0947 | 0.0262 / 0.0275 | 0.0227 / 0.0164 | 0.0210 / 0.0183 | 0.0201 / 0.0182 | 0.0199 / 0.0189 | 0.0199 / 0.0190 | 0.0202 / 0.0190 | 0.0213 / 0.0204 | 0.0221 / 0.0190 |
| regime, own shift | 10 nodes | 0.0522 / 0.1500 | 0.0219 / 0.0927 | 0.0034 / 0.0269 | 0.0006 / 0.0063 | 0.0002 / 0.0014 | 0.0001 / 0.0005 | 0.0001 / 0.0003 | 0.0001 / 0.0002 | 0.0003 / 0.0004 | 0.0015 / 0.0016 | — |
| regime, own shift | 10 nodes, do | 0.0553 / 0.1524 | 0.0237 / 0.0952 | 0.0039 / 0.0285 | 0.0008 / 0.0069 | 0.0001 / 0.0014 | 0.0000 / 0.0003 | 0.0000 / 0.0001 | 0.0000 / 0.0000 | 0.0000 / 0.0000 | 0.0005 / 0.0006 | — |
| regime, own shift | 10 nodes, hidden targets | 0.0522 / 0.1500 | 0.0219 / 0.0927 | 0.0034 / 0.0269 | 0.0006 / 0.0063 | 0.0002 / 0.0014 | 0.0001 / 0.0005 | 0.0001 / 0.0003 | 0.0001 / 0.0002 | 0.0003 / 0.0004 | 0.0015 / 0.0016 | — |
| regime, own shift | 10 nodes, do, hidden targets | 0.0772 / 0.1610 | 0.0463 / 0.0941 | 0.0260 / 0.0276 | 0.0220 / 0.0148 | 0.0202 / 0.0172 | 0.0197 / 0.0181 | 0.0196 / 0.0183 | 0.0196 / 0.0183 | 0.0198 / 0.0185 | 0.0211 / 0.0196 | — |

π(G) ∝ exp(-J(G)) over every DAG, exact. Brier: the mean squared difference between the probability of a candidate edge and whether the generating graph has it; calibration error: the expected calibration error over ten bins of equal width, weighted by their size. Both pool the candidate edges of every dataset on which the criterion ran, [k] their number when it is smaller than the datasets of the condition.
regime, own shift: taken at every multiplier but never with W, which experiment 1 does not define for it; a dash under W and no multiplier nearest to it.

### E4, 10 nodes: McNemar of W against the price (unique minimiser = truth)

| pair | 10 nodes | 10 nodes, do | 10 nodes, hidden targets | 10 nodes, do, hidden targets |
|---|---|---|---|---|
| observational + W λ=1 against observational ×2 | 58:1 p=<1e-4 | 66:1 p=<1e-4 | 58:1 p=<1e-4 | 19:1 p=<1e-4 |
| observational + W λ=1 against observational ×c* | 58:1 p=<1e-4 | 66:1 p=<1e-4 | 58:1 p=<1e-4 | 19:1 p=<1e-4 |
| pooled + W λ=1 against pooled ×2 | 0:3 p=0.25 | 0:2 p=0.5 | 75:0 p=<1e-4 | 23:0 p=<1e-4 |
| pooled + W λ=1 against pooled ×c* | 0:3 p=0.25 | 0:2 p=0.5 | 74:0 p=<1e-4 | 21:0 p=<1e-4 |
| regime + W λ=1 against regime ×2 | 0:1 p=1 | 0:2 p=0.5 | 0:1 p=1 | 1:4 p=0.38 |
| regime + W λ=1 against regime ×c* | 0:1 p=1 | 0:2 p=0.5 | 0:1 p=1 | 1:4 p=0.38 |

a:b = datasets where only W is right : only the price is right.
McNemar pairs every dataset of the two rows that has a true graph and whose design both scorers accept; a failed run is a wrong answer, [a / b failed] counts them on the first / second side. [n] is the number of pairs when it is smaller than the datasets of the condition; n/a (no pairs) where none is left. p-values are exact two-sided and not corrected for the number of comparisons.

### E4, 10 nodes: the regime score with hidden targets against the pooled score with known targets on the same rows, both at c = 2

| pair | 10 nodes / 10 nodes, hidden targets | 10 nodes, do / 10 nodes, do, hidden targets |
|---|---|---|
| regime ×2, hidden targets, against pooled ×2, known: unique minimiser = truth, McNemar | 1:3 p=0.62 | 1:66 p=<1e-4 |
| random pick, mean, regime ×2 hidden / pooled ×2 known, Wilcoxon | 0.970 / 0.990 1:3 (ranks 2.5:7.5) p=0.32 (normal) | 0.330 / 0.980 1:66 (ranks 34:2244) p=<1e-4 (normal) |
| Hamming distance over the listed minimisers (at most 1024), mean, regime ×2 hidden / pooled ×2 known, Wilcoxon | 0.03 / 0.01 1:3 (ranks 2.5:7.5) p=0.32 (normal) | 1.13 / 0.02 1:67 (ranks 19:2327) p=<1e-4 (normal) |

Each column: a condition with known targets / the same rows with the targets hidden. a:b = datasets where only the first criterion is right : only the second is right.
McNemar pairs every dataset of the two rows that has a true graph and whose design both scorers accept; a failed run is a wrong answer, [a / b failed] counts them on the first / second side. [n] is the number of pairs when it is smaller than the datasets of the condition; n/a (no pairs) where none is left. p-values are exact two-sided and not corrected for the number of comparisons.
Random pick: 1 / the number of minimisers when the truth is among them, else 0, every minimiser counted. Wilcoxon: the means, a:b the pairs in which the regime score with hidden targets is ahead (a higher random pick, a smaller Hamming distance) : the pooled score with known targets is, equal pairs left out, and the two-sided signed-rank p-value, over the datasets where both criteria finished, [k] their number when it is smaller, n/a (no pairs) where there is none. The unique outcome counts a tie with the truth as a miss, so it favours a score that never ties exactly, as the regime score with its variance per regime, over one that ties exactly on graphs it cannot tell apart, as the pooled score, which is score-equivalent on the rows its nodes share; the random pick, which counts every minimiser, and the Hamming distance, a mean over the listed minimisers (at most 1024), count a tie by its members.
Wilcoxon signed-rank: equal pairs are dropped first; p from the exact distribution of the statistic (exact) when no two absolute differences are equal and at most 50 pairs differ, otherwise from its normal approximation with the correction for ties (normal).
Ranks x:y beside the counts a:b of the pairs in which each side is ahead: the sums of the ranks of the absolute differences over those pairs, in the same order, equal pairs left out and equal differences given their mean rank. The signed-rank test reads the ranks, not the counts: a side can be ahead in more pairs and behind by the sums of ranks, and the test then leans to the side of the larger sum.

### E4, 10 nodes: root mean square error of the fitted coefficients of the first minimiser, mean

| criterion | 10 nodes | 10 nodes, do | 10 nodes, hidden targets | 10 nodes, do, hidden targets |
|---|---|---|---|---|
| observational ×1 | 0.149 | 0.149 | 0.149 | 0.149 |
| observational ×2 | 0.147 | 0.147 | 0.147 | 0.147 |
| observational ×c* (c* = 2 known, 2 hidden) | 0.147 | 0.147 | 0.147 | 0.147 |
| observational + W λ=1 | 0.065 | 0.051 | 0.065 | 0.131 |
| pooled ×1 | 0.006 | 0.007 | 0.123 | 0.131 |
| pooled ×2 | 0.005 | 0.005 | 0.123 | 0.132 |
| pooled ×c* (c* = 2 known, 1 hidden) | 0.005 | 0.005 | 0.123 | 0.131 |
| pooled + W λ=1 | 0.006 | 0.006 | 0.035 | 0.115 |
| regime ×1 | 0.007 | 0.007 | 0.007 | 0.101 |
| regime ×2 | 0.006 | 0.005 | 0.006 | 0.097 |
| regime ×c* (c* = 2 known, 2 hidden) | 0.006 | 0.005 | 0.006 | 0.097 |
| regime + W λ=1 | 0.006 | 0.005 | 0.006 | 0.098 |

A share of successes is over the datasets of the condition that have a true graph and whose design the scorer accepts, a failed run counted as no success: [n] is their number when it is smaller than the datasets of the condition, [k failed] the failed runs among them. Other cells are over the runs that finished, [k] their number when it is smaller.

### E4, 10 nodes: largest condition number of the Gram matrix of the parents on regime 0, first minimiser, median

| criterion | 10 nodes | 10 nodes, do | 10 nodes, hidden targets | 10 nodes, do, hidden targets |
|---|---|---|---|---|
| observational ×1 | 25.81 | 25.81 | 25.81 | 25.81 |
| observational ×2 | 22.64 | 22.64 | 22.64 | 22.64 |
| observational ×c* (c* = 2 known, 2 hidden) | 22.64 | 22.64 | 22.64 | 22.64 |
| observational + W λ=1 | 23.43 | 23.43 | 23.43 | 23.43 |
| pooled ×1 | 28.83 | 28.83 | 25.70 | 25.10 |
| pooled ×2 | 26.93 | 26.93 | 25.50 | 22.22 |
| pooled ×c* (c* = 2 known, 1 hidden) | 26.93 | 26.93 | 25.70 | 25.10 |
| pooled + W λ=1 | 26.93 | 27.13 | 25.50 | 22.64 |
| regime ×1 | 28.83 | 28.83 | 28.83 | 28.83 |
| regime ×2 | 26.93 | 26.93 | 26.93 | 26.93 |
| regime ×c* (c* = 2 known, 2 hidden) | 26.93 | 26.93 | 26.93 | 26.93 |
| regime + W λ=1 | 26.93 | 26.93 | 26.93 | 26.93 |

A share of successes is over the datasets of the condition that have a true graph and whose design the scorer accepts, a failed run counted as no success: [n] is their number when it is smaller than the datasets of the condition, [k failed] the failed runs among them. Other cells are over the runs that finished, [k] their number when it is smaller.

### E4 e4tune_n5: failures (variant, cause)

| variant | cause | count |
|---|---|---|
| none |  | 0 |

### E4 e4tune_n5: skipped, the scorer refuses the design (variant, reason)

| variant | cause | count |
|---|---|---|
| none |  | 0 |

### E4 e4tune_n8: failures (variant, cause)

| variant | cause | count |
|---|---|---|
| none |  | 0 |

### E4 e4tune_n8: skipped, the scorer refuses the design (variant, reason)

| variant | cause | count |
|---|---|---|
| none |  | 0 |

### E4 e4tune_n10: failures (variant, cause)

| variant | cause | count |
|---|---|---|
| none |  | 0 |

### E4 e4tune_n10: skipped, the scorer refuses the design (variant, reason)

| variant | cause | count |
|---|---|---|
| none |  | 0 |

### E4 e4_n5: failures (variant, cause)

| variant | cause | count |
|---|---|---|
| none |  | 0 |

### E4 e4_n5: skipped, the scorer refuses the design (variant, reason)

| variant | cause | count |
|---|---|---|
| none |  | 0 |

### E4 e4_n8: failures (variant, cause)

| variant | cause | count |
|---|---|---|
| none |  | 0 |

### E4 e4_n8: skipped, the scorer refuses the design (variant, reason)

| variant | cause | count |
|---|---|---|
| none |  | 0 |

### E4 e4_n10: failures (variant, cause)

| variant | cause | count |
|---|---|---|
| none |  | 0 |

### E4 e4_n10: skipped, the scorer refuses the design (variant, reason)

| variant | cause | count |
|---|---|---|
| none |  | 0 |
