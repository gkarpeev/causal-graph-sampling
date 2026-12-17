### E1 main: the truth is the unique minimiser, known against hidden targets

| criterion | base | noise, hidden targets | do | do, hidden targets |
|---|---|---|---|---|
| observational | 0.135 | 0.135 | 0.135 | 0.135 |
| observational + W λ=0.5 | 0.795 | 0.795 | 0.845 | 0.460 |
| observational + W λ=1 | 0.840 | 0.840 | 0.895 | 0.485 |
| observational + W λ=2 | 0.850 | 0.850 | 0.925 | 0.495 |
| observational + W λ=4 | 0.855 | 0.855 | 0.930 | 0.480 |
| observational + W max λ=1 | 0.860 | 0.860 | 0.930 | 0.270 |
| observational + KS λ=1 | 0.730 | 0.730 | 0.770 | 0.405 |
| observational + KS test λ=1 | 0.640 | 0.640 | 0.715 | 0.175 |
| observational + studentised KS λ=1 | 0.755 | 0.755 | 0.785 | 0.345 |
| observational + studentised KS test λ=1 | 0.680 | 0.680 | 0.720 | 0.190 |
| observational + KL λ=1 | 0.745 | 0.745 | 0.700 | 0.410 |
| observational + γ=ln(m)/2 | 0.155 | 0.155 | 0.155 | 0.155 |
| observational + γ fitted | 0.155 | 0.155 | 0.155 | 0.155 |
| pooled | 0.910 | 0.145 | 0.910 | 0.140 |
| pooled + W λ=1 | 0.990 | 0.880 | 0.980 | 0.495 |
| pooled + γ=ln(m)/2 | 0.995 | 0.160 | 0.995 | 0.160 |
| pooled + γ fitted | 0.990 | 0.155 | 0.980 | 0.155 |
| regime | 0.910 | 0.910 | 0.905 | 0.390 |
| regime + W λ=1 | 0.990 | 0.990 | 0.985 | 0.410 |
| regime + γ=ln(m)/2 | 0.995 | 0.995 | 0.990 | 0.415 |
| regime + γ fitted | 0.990 | 0.990 | 0.985 | 0.415 |
| regime, own shift | 0.905 | 0.905 | 0.915 | 0.380 |
| regime, own shift + γ=ln(m)/2 | 0.995 | 0.995 | 0.990 | 0.410 |

A share of successes is over the datasets of the condition that have a true graph and whose design the scorer accepts, a failed run counted as no success: [n] is their number when it is smaller than the datasets of the condition, [k failed] the failed runs among them. Other cells are over the runs that finished, [k] their number when it is smaller.

### E1: the truth is among the minimisers (ties count), known against hidden targets

| criterion | base | noise, hidden targets | do | do, hidden targets |
|---|---|---|---|---|
| observational | 0.750 | 0.750 | 0.750 | 0.750 |
| observational + W λ=0.5 | 0.795 | 0.795 | 0.845 | 0.460 |
| observational + W λ=1 | 0.840 | 0.840 | 0.895 | 0.485 |
| observational + W λ=2 | 0.850 | 0.850 | 0.925 | 0.495 |
| observational + W λ=4 | 0.855 | 0.855 | 0.930 | 0.480 |
| observational + W max λ=1 | 0.870 | 0.870 | 0.930 | 0.580 |
| observational + KS λ=1 | 0.760 | 0.760 | 0.810 | 0.500 |
| observational + KS test λ=1 | 0.800 | 0.800 | 0.815 | 0.685 |
| observational + studentised KS λ=1 | 0.780 | 0.780 | 0.800 | 0.385 |
| observational + studentised KS test λ=1 | 0.790 | 0.790 | 0.800 | 0.675 |
| observational + KL λ=1 | 0.745 | 0.745 | 0.700 | 0.410 |
| observational + γ=ln(m)/2 | 0.860 | 0.860 | 0.860 | 0.860 |
| observational + γ fitted | 0.860 | 0.860 | 0.850 | 0.845 |
| pooled | 0.910 | 0.825 | 0.910 | 0.790 |
| pooled + W λ=1 | 0.990 | 0.880 | 0.980 | 0.495 |
| pooled + γ=ln(m)/2 | 0.995 | 0.900 | 0.995 | 0.880 |
| pooled + γ fitted | 0.990 | 0.900 | 0.980 | 0.860 |
| regime | 0.910 | 0.910 | 0.905 | 0.390 |
| regime + W λ=1 | 0.990 | 0.990 | 0.985 | 0.410 |
| regime + γ=ln(m)/2 | 0.995 | 0.995 | 0.990 | 0.415 |
| regime + γ fitted | 0.990 | 0.990 | 0.985 | 0.415 |
| regime, own shift | 0.905 | 0.905 | 0.915 | 0.380 |
| regime, own shift + γ=ln(m)/2 | 0.995 | 0.995 | 0.990 | 0.410 |

A share of successes is over the datasets of the condition that have a true graph and whose design the scorer accepts, a failed run counted as no success: [n] is their number when it is smaller than the datasets of the condition, [k failed] the failed runs among them. Other cells are over the runs that finished, [k] their number when it is smaller.

### E1: chance that a minimiser drawn at random is the truth (1 / number of minimisers when the truth is among them, else 0)

| criterion | base | noise, hidden targets | do | do, hidden targets |
|---|---|---|---|---|
| observational | 0.334 | 0.334 | 0.334 | 0.334 |
| observational + W λ=0.5 | 0.795 | 0.795 | 0.845 | 0.460 |
| observational + W λ=1 | 0.840 | 0.840 | 0.895 | 0.485 |
| observational + W λ=2 | 0.850 | 0.850 | 0.925 | 0.495 |
| observational + W λ=4 | 0.855 | 0.855 | 0.930 | 0.480 |
| observational + W max λ=1 | 0.865 | 0.865 | 0.930 | 0.393 |
| observational + KS λ=1 | 0.745 | 0.745 | 0.789 | 0.450 |
| observational + KS test λ=1 | 0.718 | 0.718 | 0.765 | 0.364 |
| observational + studentised KS λ=1 | 0.767 | 0.767 | 0.792 | 0.365 |
| observational + studentised KS test λ=1 | 0.734 | 0.734 | 0.760 | 0.371 |
| observational + KL λ=1 | 0.745 | 0.745 | 0.700 | 0.410 |
| observational + γ=ln(m)/2 | 0.389 | 0.389 | 0.389 | 0.389 |
| observational + γ fitted | 0.387 | 0.387 | 0.384 | 0.381 |
| pooled | 0.910 | 0.360 | 0.910 | 0.346 |
| pooled + W λ=1 | 0.990 | 0.880 | 0.980 | 0.495 |
| pooled + γ=ln(m)/2 | 0.995 | 0.396 | 0.995 | 0.393 |
| pooled + γ fitted | 0.990 | 0.390 | 0.980 | 0.382 |
| regime | 0.910 | 0.910 | 0.905 | 0.390 |
| regime + W λ=1 | 0.990 | 0.990 | 0.985 | 0.410 |
| regime + γ=ln(m)/2 | 0.995 | 0.995 | 0.990 | 0.415 |
| regime + γ fitted | 0.990 | 0.990 | 0.985 | 0.415 |
| regime, own shift | 0.905 | 0.905 | 0.915 | 0.380 |
| regime, own shift + γ=ln(m)/2 | 0.995 | 0.995 | 0.990 | 0.410 |

A share of successes is over the datasets of the condition that have a true graph and whose design the scorer accepts, a failed run counted as no success: [n] is their number when it is smaller than the datasets of the condition, [k failed] the failed runs among them. Other cells are over the runs that finished, [k] their number when it is smaller.

### E1: number of tied minimisers, mean

| criterion | base | noise, hidden targets | do | do, hidden targets |
|---|---|---|---|---|
| observational | 3.29 | 3.29 | 3.29 | 3.29 |
| observational + W λ=0.5 | 1.00 | 1.00 | 1.00 | 1.00 |
| observational + W λ=1 | 1.00 | 1.00 | 1.00 | 1.00 |
| observational + W λ=2 | 1.00 | 1.00 | 1.00 | 1.00 |
| observational + W λ=4 | 1.00 | 1.00 | 1.00 | 1.00 |
| observational + W max λ=1 | 1.01 | 1.01 | 1.00 | 1.73 |
| observational + KS λ=1 | 1.05 | 1.05 | 1.05 | 1.16 |
| observational + KS test λ=1 | 1.25 | 1.25 | 1.16 | 2.31 |
| observational + studentised KS λ=1 | 1.03 | 1.03 | 1.02 | 1.06 |
| observational + studentised KS test λ=1 | 1.18 | 1.18 | 1.17 | 2.22 |
| observational + KL λ=1 | 1.00 | 1.00 | 1.00 | 1.00 |
| observational + γ=ln(m)/2 | 3.23 | 3.23 | 3.23 | 3.23 |
| observational + γ fitted | 3.29 | 3.29 | 3.23 | 3.23 |
| pooled | 1.00 | 3.44 | 1.00 | 3.37 |
| pooled + W λ=1 | 1.00 | 1.00 | 1.00 | 1.00 |
| pooled + γ=ln(m)/2 | 1.00 | 3.37 | 1.00 | 3.27 |
| pooled + γ fitted | 1.00 | 3.44 | 1.00 | 3.28 |
| regime | 1.00 | 1.00 | 1.00 | 1.00 |
| regime + W λ=1 | 1.00 | 1.00 | 1.00 | 1.00 |
| regime + γ=ln(m)/2 | 1.00 | 1.00 | 1.00 | 1.00 |
| regime + γ fitted | 1.00 | 1.00 | 1.00 | 1.00 |
| regime, own shift | 1.00 | 1.00 | 1.00 | 1.00 |
| regime, own shift + γ=ln(m)/2 | 1.00 | 1.00 | 1.00 | 1.00 |

A share of successes is over the datasets of the condition that have a true graph and whose design the scorer accepts, a failed run counted as no success: [n] is their number when it is smaller than the datasets of the condition, [k failed] the failed runs among them. Other cells are over the runs that finished, [k] their number when it is smaller.

### E1: the truth is the unique minimiser, by condition

| criterion | base | rows 100/33 | rows 1000/333 | 2 random targets | 1 random target | α=0.5 | α=2 | do | noise, hidden targets | do, hidden targets |
|---|---|---|---|---|---|---|---|---|---|---|
| observational | 0.135 | 0.120 | 0.155 | 0.135 | 0.135 | 0.135 | 0.135 | 0.135 | 0.135 | 0.135 |
| observational + W λ=0.5 | 0.795 | 0.600 | 0.920 | 0.585 | 0.530 | 0.585 | 0.835 | 0.845 | 0.795 | 0.460 |
| observational + W λ=1 | 0.840 | 0.635 | 0.950 | 0.610 | 0.535 | 0.610 | 0.895 | 0.895 | 0.840 | 0.485 |
| observational + W λ=2 | 0.850 | 0.650 | 0.960 | 0.615 | 0.545 | 0.620 | 0.900 | 0.925 | 0.850 | 0.495 |
| observational + W λ=4 | 0.855 | 0.615 | 0.970 | 0.610 | 0.545 | 0.615 | 0.900 | 0.930 | 0.855 | 0.480 |
| observational + W max λ=1 | 0.860 | 0.635 | 0.955 | 0.640 | 0.535 | 0.655 | 0.875 | 0.930 | 0.860 | 0.270 |
| observational + KS λ=1 | 0.730 | n/a | 0.915 | 0.500 | 0.385 | 0.535 | 0.835 | 0.770 | 0.730 | 0.405 |
| observational + KS test λ=1 | 0.640 | n/a | 0.900 | 0.260 | 0.210 | 0.260 | 0.810 | 0.715 | 0.640 | 0.175 |
| observational + studentised KS λ=1 | 0.755 | 0.525 | 0.925 | 0.550 | 0.450 | 0.505 | 0.850 | 0.785 | 0.755 | 0.345 |
| observational + studentised KS test λ=1 | 0.680 | 0.345 | 0.885 | 0.345 | 0.205 | 0.310 | 0.795 | 0.720 | 0.680 | 0.190 |
| observational + KL λ=1 | 0.745 | 0.525 | 0.765 | 0.510 | 0.525 | 0.570 | 0.705 | 0.700 | 0.745 | 0.410 |
| observational + γ=ln(m)/2 | 0.155 | 0.130 | 0.160 | 0.155 | 0.155 | 0.155 | 0.155 | 0.155 | 0.155 | 0.155 |
| observational + γ fitted | 0.155 | 0.130 | 0.160 | 0.155 | 0.155 | 0.155 | 0.155 | 0.155 | 0.155 | 0.155 |
| pooled | 0.910 | 0.800 | 0.960 | 0.445 | 0.295 | 0.825 | 0.900 | 0.910 | 0.145 | 0.140 |
| pooled + W λ=1 | 0.990 | 0.935 | 0.995 | 0.660 | 0.530 | 0.905 | 0.995 | 0.980 | 0.880 | 0.495 |
| pooled + γ=ln(m)/2 | 0.995 | 0.960 | 1.000 | 0.490 | 0.315 | 0.910 | 0.995 | 0.995 | 0.160 | 0.160 |
| pooled + γ fitted | 0.990 | 0.930 | 0.995 | 0.485 | 0.315 | 0.900 | 0.995 | 0.980 | 0.155 | 0.155 |
| regime | 0.910 | 0.810 | 0.965 | 0.640 | 0.470 | 0.700 | 0.905 | 0.905 | 0.910 | 0.390 |
| regime + W λ=1 | 0.990 | 0.895 | 0.995 | 0.705 | 0.525 | 0.770 | 0.990 | 0.985 | 0.990 | 0.410 |
| regime + γ=ln(m)/2 | 0.995 | 0.910 | 1.000 | 0.715 | 0.530 | 0.770 | 1.000 | 0.990 | 0.995 | 0.415 |
| regime + γ fitted | 0.990 | 0.905 | 0.995 | 0.710 | 0.520 | 0.760 | 0.990 | 0.985 | 0.990 | 0.415 |
| regime, own shift | 0.905 | 0.795 | 0.965 | 0.620 | 0.480 | 0.695 | 0.900 | 0.915 | 0.905 | 0.380 |
| regime, own shift + γ=ln(m)/2 | 0.995 | 0.900 | 1.000 | 0.700 | 0.550 | 0.770 | 1.000 | 0.990 | 0.995 | 0.410 |

A share of successes is over the datasets of the condition that have a true graph and whose design the scorer accepts, a failed run counted as no success: [n] is their number when it is smaller than the datasets of the condition, [k failed] the failed runs among them. Other cells are over the runs that finished, [k] their number when it is smaller.

### E1: mean structural Hamming distance of the minimisers to the truth, by condition

| criterion | base | rows 100/33 | rows 1000/333 | 2 random targets | 1 random target | α=0.5 | α=2 | do | noise, hidden targets | do, hidden targets |
|---|---|---|---|---|---|---|---|---|---|---|
| observational | 1.23 | 1.66 | 1.12 | 1.23 | 1.23 | 1.23 | 1.23 | 1.23 | 1.23 | 1.23 |
| observational + W λ=0.5 | 0.46 | 0.93 | 0.24 | 0.76 | 0.87 | 0.74 | 0.41 | 0.34 | 0.46 | 1.00 |
| observational + W λ=1 | 0.37 | 0.81 | 0.14 | 0.70 | 0.86 | 0.71 | 0.28 | 0.25 | 0.37 | 0.95 |
| observational + W λ=2 | 0.35 | 0.75 | 0.10 | 0.67 | 0.84 | 0.70 | 0.24 | 0.18 | 0.35 | 0.88 |
| observational + W λ=4 | 0.31 | 0.77 | 0.08 | 0.66 | 0.83 | 0.71 | 0.22 | 0.14 | 0.31 | 0.95 |
| observational + W max λ=1 | 0.31 | 0.75 | 0.10 | 0.66 | 0.86 | 0.62 | 0.28 | 0.14 | 0.31 | 1.18 |
| observational + KS λ=1 | 0.53 | n/a | 0.16 | 0.81 | 0.95 | 0.86 | 0.38 | 0.40 | 0.53 | 1.02 |
| observational + KS test λ=1 | 0.47 | n/a | 0.18 | 0.88 | 1.01 | 0.93 | 0.33 | 0.41 | 0.47 | 1.11 |
| observational + studentised KS λ=1 | 0.47 | 1.01 | 0.18 | 0.77 | 0.96 | 0.88 | 0.34 | 0.40 | 0.47 | 1.11 |
| observational + studentised KS test λ=1 | 0.42 | 1.19 | 0.14 | 0.81 | 1.00 | 0.87 | 0.30 | 0.38 | 0.42 | 1.09 |
| observational + KL λ=1 | 0.54 | 1.05 | 0.37 | 0.89 | 0.91 | 0.78 | 0.56 | 0.55 | 0.54 | 1.06 |
| observational + γ=ln(m)/2 | 1.10 | 1.47 | 1.09 | 1.10 | 1.10 | 1.10 | 1.10 | 1.10 | 1.10 | 1.10 |
| observational + γ fitted | 1.11 | 1.52 | 1.06 | 1.10 | 1.12 | 1.12 | 1.11 | 1.12 | 1.11 | 1.13 |
| pooled | 0.09 | 0.27 | 0.04 | 0.57 | 0.81 | 0.21 | 0.10 | 0.09 | 1.12 | 1.18 |
| pooled + W λ=1 | 0.01 | 0.10 | 0.01 | 0.43 | 0.69 | 0.12 | 0.01 | 0.02 | 0.27 | 0.83 |
| pooled + γ=ln(m)/2 | 0.01 | 0.06 | 0.00 | 0.47 | 0.71 | 0.10 | 0.01 | 0.01 | 1.09 | 1.07 |
| pooled + γ fitted | 0.01 | 0.10 | 0.01 | 0.47 | 0.73 | 0.12 | 0.01 | 0.02 | 1.07 | 1.10 |
| regime | 0.09 | 0.26 | 0.04 | 0.47 | 0.85 | 0.38 | 0.10 | 0.10 | 0.09 | 0.86 |
| regime + W λ=1 | 0.01 | 0.13 | 0.01 | 0.39 | 0.75 | 0.29 | 0.01 | 0.01 | 0.01 | 0.80 |
| regime + γ=ln(m)/2 | 0.01 | 0.11 | 0.00 | 0.37 | 0.72 | 0.29 | 0.00 | 0.01 | 0.01 | 0.79 |
| regime + γ fitted | 0.01 | 0.12 | 0.01 | 0.38 | 0.77 | 0.30 | 0.01 | 0.01 | 0.01 | 0.79 |
| regime, own shift | 0.10 | 0.26 | 0.04 | 0.51 | 0.82 | 0.40 | 0.10 | 0.09 | 0.10 | 0.87 |
| regime, own shift + γ=ln(m)/2 | 0.01 | 0.12 | 0.00 | 0.39 | 0.69 | 0.30 | 0.00 | 0.01 | 0.01 | 0.78 |

A share of successes is over the datasets of the condition that have a true graph and whose design the scorer accepts, a failed run counted as no success: [n] is their number when it is smaller than the datasets of the condition, [k failed] the failed runs among them. Other cells are over the runs that finished, [k] their number when it is smaller.

### E1: exact posterior probability of the true graph, mean

| criterion | base | noise, hidden targets | do | do, hidden targets |
|---|---|---|---|---|
| observational | 0.094 | 0.094 | 0.094 | 0.094 |
| observational + W λ=0.5 | 0.245 | 0.245 | 0.276 | 0.222 |
| observational + W λ=1 | 0.373 | 0.373 | 0.448 | 0.313 |
| observational + W λ=2 | 0.512 | 0.512 | 0.654 | 0.381 |
| observational + W λ=4 | 0.641 | 0.641 | 0.823 | 0.397 |
| observational + W max λ=1 | 0.536 | 0.536 | 0.739 | 0.328 |
| observational + KS λ=1 | 0.276 | 0.276 | 0.289 | 0.232 |
| observational + KS test λ=1 | 0.167 | 0.167 | 0.179 | 0.116 |
| observational + studentised KS λ=1 | 0.240 | 0.240 | 0.247 | 0.198 |
| observational + studentised KS test λ=1 | 0.180 | 0.180 | 0.185 | 0.121 |
| observational + KL λ=1 | 0.334 | 0.334 | 0.324 | 0.265 |
| observational + γ=ln(m)/2 | 0.335 | 0.335 | 0.335 | 0.335 |
| observational + γ fitted | 0.316 | 0.316 | 0.286 | 0.278 |
| pooled | 0.451 | 0.152 | 0.455 | 0.138 |
| pooled + W λ=1 | 0.925 | 0.445 | 0.921 | 0.358 |
| pooled + γ=ln(m)/2 | 0.953 | 0.376 | 0.953 | 0.366 |
| pooled + γ fitted | 0.823 | 0.320 | 0.808 | 0.287 |
| regime | 0.469 | 0.469 | 0.451 | 0.198 |
| regime + W λ=1 | 0.929 | 0.929 | 0.920 | 0.394 |
| regime + γ=ln(m)/2 | 0.955 | 0.955 | 0.953 | 0.407 |
| regime + γ fitted | 0.909 | 0.909 | 0.792 | 0.342 |
| regime, own shift | 0.467 | 0.467 | 0.449 | 0.192 |
| regime, own shift + γ=ln(m)/2 | 0.955 | 0.955 | 0.952 | 0.398 |

A share of successes is over the datasets of the condition that have a true graph and whose design the scorer accepts, a failed run counted as no success: [n] is their number when it is smaller than the datasets of the condition, [k failed] the failed runs among them. Other cells are over the runs that finished, [k] their number when it is smaller.

### E1: edges of the minimiser, mean (the truth has 3.64)

| criterion | base | noise, hidden targets | do | do, hidden targets |
|---|---|---|---|---|
| observational | 3.69 | 3.69 | 3.69 | 3.69 |
| observational + W λ=0.5 | 3.58 | 3.58 | 3.58 | 3.58 |
| observational + W λ=1 | 3.54 | 3.54 | 3.55 | 3.56 |
| observational + W λ=2 | 3.52 | 3.52 | 3.56 | 3.54 |
| observational + W λ=4 | 3.52 | 3.52 | 3.57 | 3.50 |
| observational + W max λ=1 | 3.54 | 3.54 | 3.58 | 3.52 |
| observational + KS λ=1 | 3.56 | 3.56 | 3.57 | 3.57 |
| observational + KS test λ=1 | 3.65 | 3.65 | 3.67 | 3.67 |
| observational + studentised KS λ=1 | 3.58 | 3.58 | 3.58 | 3.59 |
| observational + studentised KS test λ=1 | 3.67 | 3.67 | 3.67 | 3.67 |
| observational + KL λ=1 | 3.54 | 3.54 | 3.55 | 3.54 |
| observational + γ=ln(m)/2 | 3.52 | 3.52 | 3.52 | 3.52 |
| observational + γ fitted | 3.54 | 3.54 | 3.55 | 3.56 |
| pooled | 3.73 | 3.65 | 3.73 | 3.69 |
| pooled + W λ=1 | 3.65 | 3.58 | 3.66 | 3.58 |
| pooled + γ=ln(m)/2 | 3.65 | 3.56 | 3.65 | 3.54 |
| pooled + γ fitted | 3.65 | 3.58 | 3.66 | 3.58 |
| regime | 3.73 | 3.73 | 3.73 | 3.73 |
| regime + W λ=1 | 3.65 | 3.65 | 3.65 | 3.67 |
| regime + γ=ln(m)/2 | 3.65 | 3.65 | 3.65 | 3.65 |
| regime + γ fitted | 3.65 | 3.65 | 3.65 | 3.67 |
| regime, own shift | 3.73 | 3.73 | 3.73 | 3.73 |
| regime, own shift + γ=ln(m)/2 | 3.65 | 3.65 | 3.65 | 3.65 |

A share of successes is over the datasets of the condition that have a true graph and whose design the scorer accepts, a failed run counted as no success: [n] is their number when it is smaller than the datasets of the condition, [k failed] the failed runs among them. Other cells are over the runs that finished, [k] their number when it is smaller.

### E1: McNemar against pooled (unique minimiser = truth); a:b = datasets where only the criterion is right : only pooled is right

| criterion | base | rows 100/33 | rows 1000/333 | 2 random targets | 1 random target | α=0.5 | α=2 | do | noise, hidden targets | do, hidden targets |
|---|---|---|---|---|---|---|---|---|---|---|
| observational | 2:157 p=<1e-4 | 3:139 p=<1e-4 | 2:163 p=<1e-4 | 3:65 p=<1e-4 | 2:34 p=<1e-4 | 2:140 p=<1e-4 | 4:157 p=<1e-4 | 2:157 p=<1e-4 | 3:5 p=0.73 | 3:4 p=1 |
| observational + W λ=0.5 | 14:37 p=0.0018 | 21:61 p=<1e-4 | 8:16 p=0.15 | 47:19 p=0.00076 | 56:9 p=<1e-4 | 15:63 p=<1e-4 | 16:29 p=0.072 | 13:26 p=0.053 | 132:2 p=<1e-4 | 64:0 p=<1e-4 |
| observational + W λ=1 | 15:29 p=0.049 | 22:55 p=0.00022 | 8:10 p=0.81 | 50:17 p=<1e-4 | 58:10 p=<1e-4 | 17:60 p=<1e-4 | 18:19 p=1 | 15:18 p=0.73 | 141:2 p=<1e-4 | 69:0 p=<1e-4 |
| observational + W λ=2 | 16:28 p=0.096 | 25:55 p=0.0011 | 8:8 p=1 | 49:15 p=<1e-4 | 60:10 p=<1e-4 | 17:58 p=<1e-4 | 17:17 p=1 | 17:14 p=0.72 | 142:1 p=<1e-4 | 71:0 p=<1e-4 |
| observational + W λ=4 | 16:27 p=0.13 | 24:61 p=<1e-4 | 8:6 p=0.79 | 49:16 p=<1e-4 | 60:10 p=<1e-4 | 17:59 p=<1e-4 | 18:18 p=1 | 16:12 p=0.57 | 143:1 p=<1e-4 | 68:0 p=<1e-4 |
| observational + W max λ=1 | 16:26 p=0.16 | 24:57 p=0.00032 | 8:9 p=1 | 52:13 p=<1e-4 | 58:10 p=<1e-4 | 18:52 p=<1e-4 | 17:22 p=0.52 | 16:12 p=0.57 | 144:1 p=<1e-4 | 26:0 p=<1e-4 |
| observational + KS λ=1 | 13:49 p=<1e-4 | n/a (no pairs) | 8:17 p=0.11 | 35:24 p=0.19 | 29:11 p=0.0064 | 15:73 p=<1e-4 | 17:30 p=0.079 | 12:40 p=0.00013 | 118:1 p=<1e-4 | 53:0 p=<1e-4 |
| observational + KS test λ=1 | 10:64 p=<1e-4 | n/a (no pairs) | 8:20 p=0.036 | 7:44 p=<1e-4 | 2:19 p=0.00022 | 3:116 p=<1e-4 | 16:34 p=0.015 | 10:49 p=<1e-4 | 103:4 p=<1e-4 | 10:3 p=0.092 |
| observational + studentised KS λ=1 | 13:44 p=<1e-4 | 19:74 p=<1e-4 | 8:15 p=0.21 | 40:19 p=0.0086 | 40:9 p=<1e-4 | 14:78 p=<1e-4 | 17:27 p=0.17 | 12:37 p=0.00047 | 123:1 p=<1e-4 | 41:0 p=<1e-4 |
| observational + studentised KS test λ=1 | 10:56 p=<1e-4 | 13:104 p=<1e-4 | 6:21 p=0.0059 | 14:34 p=0.0055 | 3:21 p=0.00028 | 8:111 p=<1e-4 | 15:36 p=0.0046 | 11:49 p=<1e-4 | 110:3 p=<1e-4 | 13:3 p=0.021 |
| observational + KL λ=1 | 16:49 p=<1e-4 | 19:74 p=<1e-4 | 6:45 p=<1e-4 | 41:28 p=0.15 | 57:11 p=<1e-4 | 17:68 p=<1e-4 | 16:55 p=<1e-4 | 11:53 p=<1e-4 | 121:1 p=<1e-4 | 54:0 p=<1e-4 |
| observational + γ=ln(m)/2 | 2:153 p=<1e-4 | 3:137 p=<1e-4 | 2:162 p=<1e-4 | 4:62 p=<1e-4 | 4:32 p=<1e-4 | 3:137 p=<1e-4 | 5:154 p=<1e-4 | 2:153 p=<1e-4 | 4:2 p=0.69 | 3:0 p=0.25 |
| observational + γ fitted | 2:153 p=<1e-4 | 3:137 p=<1e-4 | 2:162 p=<1e-4 | 4:62 p=<1e-4 | 4:32 p=<1e-4 | 3:137 p=<1e-4 | 5:154 p=<1e-4 | 2:153 p=<1e-4 | 4:2 p=0.69 | 3:0 p=0.25 |
| pooled + W λ=1 | 16:0 p=<1e-4 | 27:0 p=<1e-4 | 7:0 p=0.016 | 43:0 p=<1e-4 | 49:2 p=<1e-4 | 16:0 p=<1e-4 | 19:0 p=<1e-4 | 14:0 p=0.00012 | 147:0 p=<1e-4 | 71:0 p=<1e-4 |
| pooled + γ=ln(m)/2 | 17:0 p=<1e-4 | 32:0 p=<1e-4 | 8:0 p=0.0078 | 9:0 p=0.0039 | 4:0 p=0.12 | 17:0 p=<1e-4 | 19:0 p=<1e-4 | 17:0 p=<1e-4 | 3:0 p=0.25 | 4:0 p=0.12 |
| pooled + γ fitted | 16:0 p=<1e-4 | 26:0 p=<1e-4 | 7:0 p=0.016 | 8:0 p=0.0078 | 4:0 p=0.12 | 15:0 p=<1e-4 | 19:0 p=<1e-4 | 14:0 p=0.00012 | 2:0 p=0.5 | 3:0 p=0.25 |
| regime | 4:4 p=1 | 12:10 p=0.83 | 2:1 p=1 | 46:7 p=<1e-4 | 43:8 p=<1e-4 | 11:36 p=0.00035 | 5:4 p=1 | 1:2 p=1 | 155:2 p=<1e-4 | 54:4 p=<1e-4 |
| regime + W λ=1 | 16:0 p=<1e-4 | 28:9 p=0.0026 | 7:0 p=0.016 | 57:5 p=<1e-4 | 54:8 p=<1e-4 | 19:30 p=0.15 | 18:0 p=<1e-4 | 15:0 p=<1e-4 | 169:0 p=<1e-4 | 56:2 p=<1e-4 |
| regime + γ=ln(m)/2 | 17:0 p=<1e-4 | 30:8 p=0.00047 | 8:0 p=0.0078 | 59:5 p=<1e-4 | 54:7 p=<1e-4 | 20:31 p=0.16 | 20:0 p=<1e-4 | 16:0 p=<1e-4 | 170:0 p=<1e-4 | 56:1 p=<1e-4 |
| regime + γ fitted | 16:0 p=<1e-4 | 28:7 p=0.00051 | 7:0 p=0.016 | 58:5 p=<1e-4 | 53:8 p=<1e-4 | 18:31 p=0.085 | 18:0 p=<1e-4 | 15:0 p=<1e-4 | 169:0 p=<1e-4 | 56:1 p=<1e-4 |
| regime, own shift | 3:4 p=1 | 13:14 p=1 | 2:1 p=1 | 43:8 p=<1e-4 | 45:8 p=<1e-4 | 11:37 p=0.00022 | 5:5 p=1 | 2:1 p=1 | 154:2 p=<1e-4 | 51:3 p=<1e-4 |
| regime, own shift + γ=ln(m)/2 | 17:0 p=<1e-4 | 28:8 p=0.0012 | 8:0 p=0.0078 | 56:5 p=<1e-4 | 58:7 p=<1e-4 | 20:31 p=0.16 | 20:0 p=<1e-4 | 16:0 p=<1e-4 | 170:0 p=<1e-4 | 54:0 p=<1e-4 |

McNemar pairs every dataset of the two rows that has a true graph and whose design both scorers accept; a failed run is a wrong answer, [a / b failed] counts them on the first / second side. [n] is the number of pairs when it is smaller than the datasets of the condition; n/a (no pairs) where none is left. p-values are exact two-sided and not corrected for the number of comparisons.
Pairs left out: observational + KS λ=1 in rows 100/33: 200 refused by the scorer; observational + KS test λ=1 in rows 100/33: 200 refused by the scorer.

### E1: McNemar against observational (unique minimiser = truth); a:b = datasets where only the criterion is right : only observational is right

| criterion | base | rows 100/33 | rows 1000/333 | 2 random targets | 1 random target | α=0.5 | α=2 | do | noise, hidden targets | do, hidden targets |
|---|---|---|---|---|---|---|---|---|---|---|
| observational + W λ=0.5 | 132:0 p=<1e-4 | 96:0 p=<1e-4 | 153:0 p=<1e-4 | 90:0 p=<1e-4 | 79:0 p=<1e-4 | 90:0 p=<1e-4 | 140:0 p=<1e-4 | 142:0 p=<1e-4 | 132:0 p=<1e-4 | 65:0 p=<1e-4 |
| observational + W λ=1 | 141:0 p=<1e-4 | 103:0 p=<1e-4 | 159:0 p=<1e-4 | 95:0 p=<1e-4 | 81:1 p=<1e-4 | 95:0 p=<1e-4 | 152:0 p=<1e-4 | 152:0 p=<1e-4 | 141:0 p=<1e-4 | 70:0 p=<1e-4 |
| observational + W λ=2 | 143:0 p=<1e-4 | 106:0 p=<1e-4 | 161:0 p=<1e-4 | 96:0 p=<1e-4 | 83:1 p=<1e-4 | 97:0 p=<1e-4 | 153:0 p=<1e-4 | 158:0 p=<1e-4 | 143:0 p=<1e-4 | 72:0 p=<1e-4 |
| observational + W λ=4 | 144:0 p=<1e-4 | 101:2 p=<1e-4 | 163:0 p=<1e-4 | 96:1 p=<1e-4 | 83:1 p=<1e-4 | 97:1 p=<1e-4 | 153:0 p=<1e-4 | 159:0 p=<1e-4 | 144:0 p=<1e-4 | 69:0 p=<1e-4 |
| observational + W max λ=1 | 145:0 p=<1e-4 | 103:0 p=<1e-4 | 160:0 p=<1e-4 | 101:0 p=<1e-4 | 81:1 p=<1e-4 | 104:0 p=<1e-4 | 148:0 p=<1e-4 | 159:0 p=<1e-4 | 145:0 p=<1e-4 | 27:0 p=<1e-4 |
| observational + KS λ=1 | 119:0 p=<1e-4 | n/a (no pairs) | 152:0 p=<1e-4 | 73:0 p=<1e-4 | 50:0 p=<1e-4 | 80:0 p=<1e-4 | 140:0 p=<1e-4 | 127:0 p=<1e-4 | 119:0 p=<1e-4 | 54:0 p=<1e-4 |
| observational + KS test λ=1 | 101:0 p=<1e-4 | n/a (no pairs) | 149:0 p=<1e-4 | 25:0 p=<1e-4 | 17:2 p=0.00073 | 25:0 p=<1e-4 | 135:0 p=<1e-4 | 116:0 p=<1e-4 | 101:0 p=<1e-4 | 8:0 p=0.0078 |
| observational + studentised KS λ=1 | 124:0 p=<1e-4 | 81:0 p=<1e-4 | 154:0 p=<1e-4 | 83:0 p=<1e-4 | 63:0 p=<1e-4 | 74:0 p=<1e-4 | 143:0 p=<1e-4 | 130:0 p=<1e-4 | 124:0 p=<1e-4 | 42:0 p=<1e-4 |
| observational + studentised KS test λ=1 | 109:0 p=<1e-4 | 45:0 p=<1e-4 | 146:0 p=<1e-4 | 42:0 p=<1e-4 | 17:3 p=0.0026 | 35:0 p=<1e-4 | 132:0 p=<1e-4 | 117:0 p=<1e-4 | 109:0 p=<1e-4 | 11:0 p=0.00098 |
| observational + KL λ=1 | 122:0 p=<1e-4 | 81:0 p=<1e-4 | 122:0 p=<1e-4 | 75:0 p=<1e-4 | 79:1 p=<1e-4 | 87:0 p=<1e-4 | 114:0 p=<1e-4 | 113:0 p=<1e-4 | 122:0 p=<1e-4 | 55:0 p=<1e-4 |
| observational + γ=ln(m)/2 | 4:0 p=0.12 | 2:0 p=0.5 | 1:0 p=1 | 4:0 p=0.12 | 4:0 p=0.12 | 4:0 p=0.12 | 4:0 p=0.12 | 4:0 p=0.12 | 4:0 p=0.12 | 4:0 p=0.12 |
| observational + γ fitted | 4:0 p=0.12 | 2:0 p=0.5 | 1:0 p=1 | 4:0 p=0.12 | 4:0 p=0.12 | 4:0 p=0.12 | 4:0 p=0.12 | 4:0 p=0.12 | 4:0 p=0.12 | 4:0 p=0.12 |
| pooled | 157:2 p=<1e-4 | 139:3 p=<1e-4 | 163:2 p=<1e-4 | 65:3 p=<1e-4 | 34:2 p=<1e-4 | 140:2 p=<1e-4 | 157:4 p=<1e-4 | 157:2 p=<1e-4 | 5:3 p=0.73 | 4:3 p=1 |
| pooled + W λ=1 | 172:1 p=<1e-4 | 164:1 p=<1e-4 | 168:0 p=<1e-4 | 106:1 p=<1e-4 | 81:2 p=<1e-4 | 155:1 p=<1e-4 | 172:0 p=<1e-4 | 170:1 p=<1e-4 | 150:1 p=<1e-4 | 72:0 p=<1e-4 |
| pooled + γ=ln(m)/2 | 172:0 p=<1e-4 | 168:0 p=<1e-4 | 169:0 p=<1e-4 | 72:1 p=<1e-4 | 38:2 p=<1e-4 | 155:0 p=<1e-4 | 172:0 p=<1e-4 | 172:0 p=<1e-4 | 6:1 p=0.12 | 5:0 p=0.062 |
| pooled + γ fitted | 172:1 p=<1e-4 | 163:1 p=<1e-4 | 168:0 p=<1e-4 | 71:1 p=<1e-4 | 38:2 p=<1e-4 | 154:1 p=<1e-4 | 172:0 p=<1e-4 | 170:1 p=<1e-4 | 6:2 p=0.29 | 5:1 p=0.22 |
| regime | 157:2 p=<1e-4 | 140:2 p=<1e-4 | 164:2 p=<1e-4 | 103:2 p=<1e-4 | 68:1 p=<1e-4 | 116:3 p=<1e-4 | 158:4 p=<1e-4 | 156:2 p=<1e-4 | 157:2 p=<1e-4 | 56:5 p=<1e-4 |
| regime + W λ=1 | 172:1 p=<1e-4 | 155:0 p=<1e-4 | 168:0 p=<1e-4 | 114:0 p=<1e-4 | 78:0 p=<1e-4 | 129:2 p=<1e-4 | 172:1 p=<1e-4 | 171:1 p=<1e-4 | 172:1 p=<1e-4 | 58:3 p=<1e-4 |
| regime + γ=ln(m)/2 | 173:1 p=<1e-4 | 158:0 p=<1e-4 | 169:0 p=<1e-4 | 116:0 p=<1e-4 | 79:0 p=<1e-4 | 128:1 p=<1e-4 | 173:0 p=<1e-4 | 172:1 p=<1e-4 | 173:1 p=<1e-4 | 57:1 p=<1e-4 |
| regime + γ fitted | 172:1 p=<1e-4 | 157:0 p=<1e-4 | 168:0 p=<1e-4 | 115:0 p=<1e-4 | 77:0 p=<1e-4 | 127:2 p=<1e-4 | 172:1 p=<1e-4 | 171:1 p=<1e-4 | 172:1 p=<1e-4 | 58:2 p=<1e-4 |
| regime, own shift | 156:2 p=<1e-4 | 137:2 p=<1e-4 | 164:2 p=<1e-4 | 99:2 p=<1e-4 | 70:1 p=<1e-4 | 115:3 p=<1e-4 | 157:4 p=<1e-4 | 158:2 p=<1e-4 | 156:2 p=<1e-4 | 53:4 p=<1e-4 |
| regime, own shift + γ=ln(m)/2 | 173:1 p=<1e-4 | 156:0 p=<1e-4 | 169:0 p=<1e-4 | 113:0 p=<1e-4 | 83:0 p=<1e-4 | 128:1 p=<1e-4 | 173:0 p=<1e-4 | 172:1 p=<1e-4 | 173:1 p=<1e-4 | 55:0 p=<1e-4 |

McNemar pairs every dataset of the two rows that has a true graph and whose design both scorers accept; a failed run is a wrong answer, [a / b failed] counts them on the first / second side. [n] is the number of pairs when it is smaller than the datasets of the condition; n/a (no pairs) where none is left. p-values are exact two-sided and not corrected for the number of comparisons.
Pairs left out: observational + KS λ=1 in rows 100/33: 200 refused by the scorer; observational + KS test λ=1 in rows 100/33: 200 refused by the scorer.

### E1: McNemar against observational + W λ=1 (unique minimiser = truth); a:b = datasets where only the criterion is right : only observational + W λ=1 is right

| criterion | base | rows 100/33 | rows 1000/333 | 2 random targets | 1 random target | α=0.5 | α=2 | do | noise, hidden targets | do, hidden targets |
|---|---|---|---|---|---|---|---|---|---|---|
| observational + W max λ=1 | 5:1 p=0.22 | 13:13 p=1 | 2:1 p=1 | 10:4 p=0.18 | 0:0 p=1 | 16:7 p=0.093 | 2:6 p=0.29 | 8:1 p=0.039 | 5:1 p=0.22 | 11:54 p=<1e-4 |
| observational + KS λ=1 | 3:25 p=<1e-4 | n/a (no pairs) | 1:8 p=0.039 | 15:37 p=0.0032 | 9:39 p=<1e-4 | 14:29 p=0.032 | 0:12 p=0.00049 | 0:25 p=<1e-4 | 3:25 p=<1e-4 | 16:32 p=0.029 |
| observational + KS test λ=1 | 6:46 p=<1e-4 | n/a (no pairs) | 2:12 p=0.013 | 1:71 p=<1e-4 | 0:65 p=<1e-4 | 1:71 p=<1e-4 | 5:22 p=0.0015 | 4:40 p=<1e-4 | 6:46 p=<1e-4 | 3:65 p=<1e-4 |
| observational + studentised KS λ=1 | 3:20 p=0.00049 | 4:26 p=<1e-4 | 1:6 p=0.12 | 13:25 p=0.073 | 15:32 p=0.019 | 7:28 p=0.00051 | 0:9 p=0.0039 | 0:22 p=<1e-4 | 3:20 p=0.00049 | 10:38 p=<1e-4 |
| observational + studentised KS test λ=1 | 7:39 p=<1e-4 | 7:65 p=<1e-4 | 2:15 p=0.0023 | 3:56 p=<1e-4 | 1:67 p=<1e-4 | 7:67 p=<1e-4 | 6:26 p=0.00054 | 5:40 p=<1e-4 | 7:39 p=<1e-4 | 4:63 p=<1e-4 |
| observational + KL λ=1 | 3:22 p=0.00016 | 7:29 p=0.00031 | 0:37 p=<1e-4 | 6:26 p=0.00054 | 6:8 p=0.79 | 9:17 p=0.17 | 0:38 p=<1e-4 | 2:41 p=<1e-4 | 3:22 p=0.00016 | 3:18 p=0.0015 |

McNemar pairs every dataset of the two rows that has a true graph and whose design both scorers accept; a failed run is a wrong answer, [a / b failed] counts them on the first / second side. [n] is the number of pairs when it is smaller than the datasets of the condition; n/a (no pairs) where none is left. p-values are exact two-sided and not corrected for the number of comparisons.
From observational + W λ=1 to observational + W max λ=1, aggregate mean → max.
From observational + W λ=1 to observational + KS λ=1, distance wasserstein → ks, resampling bootstrap → minibatch, resamples 100 → 10.
From observational + W λ=1 to observational + KS test λ=1, distance wasserstein → ks_test, resampling bootstrap → minibatch, resamples 100 → 10.
From observational + W λ=1 to observational + studentised KS λ=1, distance wasserstein → studentised_ks, resampling bootstrap → minibatch, batch_size None → 10.
From observational + W λ=1 to observational + studentised KS test λ=1, distance wasserstein → studentised_ks_test, resampling bootstrap → minibatch, batch_size None → 10.
From observational + W λ=1 to observational + KL λ=1, distance wasserstein → kl.
Pairs left out: observational + KS λ=1 in rows 100/33: 200 refused by the scorer; observational + KS test λ=1 in rows 100/33: 200 refused by the scorer.

### E1: McNemar of W against the price of an edge (unique minimiser = truth); a:b = datasets where only W is right : only the price is right

| pair | base | rows 100/33 | rows 1000/333 | 2 random targets | 1 random target | α=0.5 | α=2 | do | noise, hidden targets | do, hidden targets |
|---|---|---|---|---|---|---|---|---|---|---|
| observational + W λ=1 against observational + γ=ln(m)/2 | 137:0 p=<1e-4 | 101:0 p=<1e-4 | 158:0 p=<1e-4 | 91:0 p=<1e-4 | 77:1 p=<1e-4 | 91:0 p=<1e-4 | 148:0 p=<1e-4 | 148:0 p=<1e-4 | 137:0 p=<1e-4 | 66:0 p=<1e-4 |
| observational + W λ=1 against observational + γ fitted | 137:0 p=<1e-4 | 101:0 p=<1e-4 | 158:0 p=<1e-4 | 91:0 p=<1e-4 | 77:1 p=<1e-4 | 91:0 p=<1e-4 | 148:0 p=<1e-4 | 148:0 p=<1e-4 | 137:0 p=<1e-4 | 66:0 p=<1e-4 |
| pooled + W λ=1 against pooled + γ=ln(m)/2 | 0:1 p=1 | 0:5 p=0.062 | 0:1 p=1 | 35:1 p=<1e-4 | 45:2 p=<1e-4 | 1:2 p=1 | 0:0 p=1 | 0:3 p=0.25 | 145:1 p=<1e-4 | 67:0 p=<1e-4 |
| pooled + W λ=1 against pooled + γ fitted | 0:0 p=1 | 1:0 p=1 | 0:0 p=1 | 35:0 p=<1e-4 | 45:2 p=<1e-4 | 1:0 p=1 | 0:0 p=1 | 0:0 p=1 | 145:0 p=<1e-4 | 68:0 p=<1e-4 |
| regime + W λ=1 against regime + γ=ln(m)/2 | 0:1 p=1 | 0:3 p=0.25 | 0:1 p=1 | 0:2 p=0.5 | 4:5 p=1 | 2:2 p=1 | 0:2 p=0.5 | 0:1 p=1 | 0:1 p=1 | 2:3 p=1 |
| regime + W λ=1 against regime + γ fitted | 1:1 p=1 | 0:2 p=0.5 | 0:0 p=1 | 0:1 p=1 | 6:5 p=1 | 2:0 p=0.5 | 0:0 p=1 | 0:0 p=1 | 1:1 p=1 | 1:2 p=1 |

McNemar pairs every dataset of the two rows that has a true graph and whose design both scorers accept; a failed run is a wrong answer, [a / b failed] counts them on the first / second side. [n] is the number of pairs when it is smaller than the datasets of the condition; n/a (no pairs) where none is left. p-values are exact two-sided and not corrected for the number of comparisons.

### E1: McNemar of the regime score with hidden targets against the pooled score with known targets (unique minimiser = truth)

| pair | base / noise, hidden targets | do / do, hidden targets |
|---|---|---|
| regime + γ=ln(m)/2, hidden targets, against pooled + γ=ln(m)/2, known | 1:1 p=1 | 0:116 p=<1e-4 |

Each column: a condition with known targets / the same rows with the targets hidden. a:b = datasets where only the first criterion is right : only the second is right.
McNemar pairs every dataset of the two rows that has a true graph and whose design both scorers accept; a failed run is a wrong answer, [a / b failed] counts them on the first / second side. [n] is the number of pairs when it is smaller than the datasets of the condition; n/a (no pairs) where none is left. p-values are exact two-sided and not corrected for the number of comparisons.

### E1: calibration of the exact edge marginals against the true edges: Brier / expected calibration error (10 bins)

| criterion | base | noise, hidden targets | do | do, hidden targets |
|---|---|---|---|---|
| observational | 0.0664 / 0.0720 | 0.0664 / 0.0720 | 0.0664 / 0.0720 | 0.0664 / 0.0720 |
| observational + W λ=0.5 | 0.0506 / 0.0525 | 0.0506 / 0.0525 | 0.0415 / 0.0607 | 0.0576 / 0.0381 |
| observational + W λ=1 | 0.0419 / 0.0377 | 0.0419 / 0.0377 | 0.0280 / 0.0468 | 0.0542 / 0.0194 |
| observational + W λ=2 | 0.0321 / 0.0310 | 0.0321 / 0.0310 | 0.0158 / 0.0255 | 0.0523 / 0.0130 |
| observational + W λ=4 | 0.0235 / 0.0194 | 0.0235 / 0.0194 | 0.0088 / 0.0069 | 0.0549 / 0.0200 |
| observational + W max λ=1 | 0.0251 / 0.0302 | 0.0251 / 0.0302 | 0.0077 / 0.0161 | 0.0649 / 0.0151 |
| observational + KS λ=1 | 0.0436 / 0.0516 | 0.0436 / 0.0516 | 0.0388 / 0.0580 | 0.0547 / 0.0294 |
| observational + KS test λ=1 | 0.0369 / 0.0853 | 0.0369 / 0.0853 | 0.0325 / 0.0858 | 0.0591 / 0.0591 |
| observational + studentised KS λ=1 | 0.0428 / 0.0654 | 0.0428 / 0.0654 | 0.0407 / 0.0639 | 0.0557 / 0.0357 |
| observational + studentised KS test λ=1 | 0.0333 / 0.0825 | 0.0333 / 0.0825 | 0.0316 / 0.0834 | 0.0573 / 0.0576 |
| observational + KL λ=1 | 0.0418 / 0.0342 | 0.0418 / 0.0342 | 0.0398 / 0.0376 | 0.0560 / 0.0184 |
| observational + γ=ln(m)/2 | 0.0603 / 0.0122 | 0.0603 / 0.0122 | 0.0603 / 0.0122 | 0.0603 / 0.0122 |
| observational + γ fitted | 0.0600 / 0.0100 | 0.0600 / 0.0100 | 0.0598 / 0.0135 | 0.0598 / 0.0142 |
| pooled | 0.0055 / 0.0385 | 0.0578 / 0.0557 | 0.0053 / 0.0380 | 0.0607 / 0.0589 |
| pooled + W λ=1 | 0.0004 / 0.0040 | 0.0327 / 0.0402 | 0.0005 / 0.0041 | 0.0479 / 0.0161 |
| pooled + γ=ln(m)/2 | 0.0002 / 0.0024 | 0.0537 / 0.0134 | 0.0002 / 0.0024 | 0.0559 / 0.0165 |
| pooled + γ fitted | 0.0009 / 0.0096 | 0.0528 / 0.0183 | 0.0010 / 0.0106 | 0.0554 / 0.0180 |
| regime | 0.0049 / 0.0363 | 0.0049 / 0.0363 | 0.0055 / 0.0383 | 0.0737 / 0.0459 |
| regime + W λ=1 | 0.0004 / 0.0038 | 0.0004 / 0.0038 | 0.0005 / 0.0042 | 0.0691 / 0.0630 |
| regime + γ=ln(m)/2 | 0.0002 / 0.0024 | 0.0002 / 0.0024 | 0.0002 / 0.0024 | 0.0683 / 0.0635 |
| regime + γ fitted | 0.0004 / 0.0049 | 0.0004 / 0.0049 | 0.0012 / 0.0115 | 0.0694 / 0.0555 |
| regime, own shift | 0.0050 / 0.0366 | 0.0050 / 0.0366 | 0.0056 / 0.0385 | 0.0750 / 0.0488 |
| regime, own shift + γ=ln(m)/2 | 0.0002 / 0.0024 | 0.0002 / 0.0024 | 0.0002 / 0.0024 | 0.0693 / 0.0627 |

Pooled over the datasets of the condition on which the criterion ran, [k] their number when it is smaller.

### E1: reliability of the exact edge marginals, base: share of true edges (pairs) per bin of the marginal

|  | [0.0, 0.1) | [0.1, 0.2) | [0.2, 0.3) | [0.3, 0.4) | [0.4, 0.5) | [0.5, 0.6) | [0.6, 0.7) | [0.7, 0.8) | [0.8, 0.9) | [0.9, 1.0] |
|---|---|---|---|---|---|---|---|---|---|---|
| observational | 0.004 (1997) | 0.022 (634) | 0.109 (267) | 0.264 (197) | 0.419 (210) | 0.564 (195) | 0.699 (146) | 0.846 (130) | 0.942 (120) | 0.981 (104) |
| observational + W λ=0.5 | 0.005 (2599) | 0.046 (240) | 0.153 (150) | 0.286 (126) | 0.274 (190) | 0.729 (181) | 0.709 (110) | 0.888 (107) | 0.937 (95) | 0.985 (202) |
| observational + W λ=1 | 0.006 (2795) | 0.100 (120) | 0.109 (119) | 0.175 (126) | 0.336 (146) | 0.705 (139) | 0.811 (111) | 0.930 (100) | 0.924 (79) | 0.985 (265) |
| observational + W λ=2 | 0.007 (2899) | 0.073 (109) | 0.083 (108) | 0.135 (111) | 0.395 (76) | 0.671 (70) | 0.879 (107) | 0.941 (102) | 0.944 (89) | 0.985 (329) |
| observational + W λ=4 | 0.008 (3016) | 0.112 (107) | 0.078 (115) | 0.273 (44) | 0.500 (18) | 0.588 (17) | 0.800 (40) | 0.916 (119) | 0.938 (97) | 0.986 (427) |
| observational + W max λ=1 | 0.007 (2933) | 0.052 (116) | 0.067 (135) | 0.122 (74) | 0.400 (40) | 0.639 (36) | 0.903 (72) | 0.945 (128) | 0.978 (90) | 0.987 (376) |
| observational + KS λ=1 | 0.006 (2717) | 0.076 (198) | 0.120 (125) | 0.194 (129) | 0.261 (134) | 0.754 (126) | 0.809 (115) | 0.884 (95) | 0.929 (84) | 0.978 (277) |
| observational + KS test λ=1 | 0.003 (2310) | 0.007 (545) | 0.091 (209) | 0.102 (137) | 0.370 (92) | 0.625 (88) | 0.904 (104) | 0.917 (120) | 0.983 (119) | 0.993 (276) |
| observational + studentised KS λ=1 | 0.004 (2656) | 0.062 (242) | 0.098 (123) | 0.156 (128) | 0.252 (151) | 0.750 (148) | 0.852 (108) | 0.939 (82) | 0.915 (94) | 0.993 (268) |
| observational + studentised KS test λ=1 | 0.002 (2360) | 0.015 (531) | 0.046 (196) | 0.169 (130) | 0.338 (74) | 0.597 (67) | 0.884 (95) | 0.950 (120) | 0.966 (117) | 0.994 (310) |
| observational + KL λ=1 | 0.007 (2801) | 0.102 (147) | 0.107 (121) | 0.184 (125) | 0.427 (110) | 0.587 (104) | 0.829 (117) | 0.910 (100) | 0.915 (82) | 0.973 (293) |
| observational + γ=ln(m)/2 | 0.014 (2835) | 0.123 (57) | 0.243 (115) | 0.286 (126) | 0.478 (180) | 0.512 (164) | 0.729 (118) | 0.765 (102) | 0.909 (22) | 0.936 (281) |
| observational + γ fitted | 0.014 (2813) | 0.110 (73) | 0.239 (117) | 0.287 (129) | 0.470 (181) | 0.518 (166) | 0.724 (116) | 0.777 (103) | 0.917 (24) | 0.935 (278) |
| pooled | 0.000 (2981) | 0.000 (196) | 0.000 (42) | 0.000 (30) | 0.000 (13) | 0.000 (5) | 0.000 (3) | — | 1.000 (1) | 0.997 (729) |
| pooled + W λ=1 | 0.000 (3256) | 0.000 (9) | 0.000 (5) | — | — | 0.000 (1) | — | 0.000 (1) | 1.000 (1) | 1.000 (727) |
| pooled + γ=ln(m)/2 | 0.000 (3265) | 0.000 (4) | 0.000 (1) | 0.000 (1) | — | — | — | 0.500 (2) | — | 1.000 (727) |
| pooled + γ fitted | 0.000 (3231) | 0.000 (29) | 0.000 (8) | 0.000 (2) | — | — | — | 0.500 (2) | — | 0.999 (728) |
| regime | 0.000 (3025) | 0.000 (158) | 0.000 (50) | 0.000 (19) | 0.000 (9) | 0.000 (6) | 0.000 (2) | 0.000 (1) | 1.000 (1) | 0.997 (729) |
| regime + W λ=1 | 0.000 (3257) | 0.000 (8) | 0.000 (4) | 0.000 (1) | 0.000 (1) | — | — | 0.000 (1) | 1.000 (1) | 1.000 (727) |
| regime + γ=ln(m)/2 | 0.000 (3264) | 0.000 (5) | 0.000 (1) | 0.000 (1) | — | 0.000 (1) | — | — | 1.000 (2) | 1.000 (726) |
| regime + γ fitted | 0.000 (3253) | 0.000 (14) | 0.000 (3) | — | — | 0.000 (1) | — | 0.000 (1) | 1.000 (2) | 1.000 (726) |
| regime, own shift | 0.000 (3014) | 0.000 (165) | 0.000 (47) | 0.000 (24) | 0.000 (11) | 0.000 (6) | 0.000 (3) | — | 1.000 (1) | 0.997 (729) |
| regime, own shift + γ=ln(m)/2 | 0.000 (3266) | 0.000 (3) | 0.000 (1) | 0.000 (1) | — | — | 0.000 (1) | — | 1.000 (1) | 1.000 (727) |

### E1: reliability of the exact edge marginals, noise, hidden targets: share of true edges (pairs) per bin of the marginal

|  | [0.0, 0.1) | [0.1, 0.2) | [0.2, 0.3) | [0.3, 0.4) | [0.4, 0.5) | [0.5, 0.6) | [0.6, 0.7) | [0.7, 0.8) | [0.8, 0.9) | [0.9, 1.0] |
|---|---|---|---|---|---|---|---|---|---|---|
| observational | 0.004 (1997) | 0.022 (634) | 0.109 (267) | 0.264 (197) | 0.419 (210) | 0.564 (195) | 0.699 (146) | 0.846 (130) | 0.942 (120) | 0.981 (104) |
| observational + W λ=0.5 | 0.005 (2599) | 0.046 (240) | 0.153 (150) | 0.286 (126) | 0.274 (190) | 0.729 (181) | 0.709 (110) | 0.888 (107) | 0.937 (95) | 0.985 (202) |
| observational + W λ=1 | 0.006 (2795) | 0.100 (120) | 0.109 (119) | 0.175 (126) | 0.336 (146) | 0.705 (139) | 0.811 (111) | 0.930 (100) | 0.924 (79) | 0.985 (265) |
| observational + W λ=2 | 0.007 (2899) | 0.073 (109) | 0.083 (108) | 0.135 (111) | 0.395 (76) | 0.671 (70) | 0.879 (107) | 0.941 (102) | 0.944 (89) | 0.985 (329) |
| observational + W λ=4 | 0.008 (3016) | 0.112 (107) | 0.078 (115) | 0.273 (44) | 0.500 (18) | 0.588 (17) | 0.800 (40) | 0.916 (119) | 0.938 (97) | 0.986 (427) |
| observational + W max λ=1 | 0.007 (2933) | 0.052 (116) | 0.067 (135) | 0.122 (74) | 0.400 (40) | 0.639 (36) | 0.903 (72) | 0.945 (128) | 0.978 (90) | 0.987 (376) |
| observational + KS λ=1 | 0.006 (2717) | 0.076 (198) | 0.120 (125) | 0.194 (129) | 0.261 (134) | 0.754 (126) | 0.809 (115) | 0.884 (95) | 0.929 (84) | 0.978 (277) |
| observational + KS test λ=1 | 0.003 (2310) | 0.007 (545) | 0.091 (209) | 0.102 (137) | 0.370 (92) | 0.625 (88) | 0.904 (104) | 0.917 (120) | 0.983 (119) | 0.993 (276) |
| observational + studentised KS λ=1 | 0.004 (2656) | 0.062 (242) | 0.098 (123) | 0.156 (128) | 0.252 (151) | 0.750 (148) | 0.852 (108) | 0.939 (82) | 0.915 (94) | 0.993 (268) |
| observational + studentised KS test λ=1 | 0.002 (2360) | 0.015 (531) | 0.046 (196) | 0.169 (130) | 0.338 (74) | 0.597 (67) | 0.884 (95) | 0.950 (120) | 0.966 (117) | 0.994 (310) |
| observational + KL λ=1 | 0.007 (2801) | 0.102 (147) | 0.107 (121) | 0.184 (125) | 0.427 (110) | 0.587 (104) | 0.829 (117) | 0.910 (100) | 0.915 (82) | 0.973 (293) |
| observational + γ=ln(m)/2 | 0.014 (2835) | 0.123 (57) | 0.243 (115) | 0.286 (126) | 0.478 (180) | 0.512 (164) | 0.729 (118) | 0.765 (102) | 0.909 (22) | 0.936 (281) |
| observational + γ fitted | 0.014 (2813) | 0.110 (73) | 0.239 (117) | 0.287 (129) | 0.470 (181) | 0.518 (166) | 0.724 (116) | 0.777 (103) | 0.917 (24) | 0.935 (278) |
| pooled | 0.002 (2371) | 0.039 (362) | 0.106 (188) | 0.231 (173) | 0.462 (195) | 0.527 (186) | 0.752 (141) | 0.815 (124) | 0.947 (95) | 0.994 (165) |
| pooled + W λ=1 | 0.004 (2864) | 0.012 (84) | 0.043 (92) | 0.167 (114) | 0.286 (133) | 0.725 (131) | 0.845 (110) | 0.976 (84) | 1.000 (72) | 0.987 (316) |
| pooled + γ=ln(m)/2 | 0.009 (2855) | 0.229 (35) | 0.191 (115) | 0.316 (117) | 0.450 (171) | 0.562 (169) | 0.676 (111) | 0.793 (111) | 0.696 (23) | 0.973 (293) |
| pooled + γ fitted | 0.006 (2796) | 0.130 (69) | 0.176 (125) | 0.292 (120) | 0.429 (182) | 0.581 (172) | 0.701 (117) | 0.814 (118) | 0.759 (29) | 0.982 (272) |
| regime | 0.000 (3025) | 0.000 (158) | 0.000 (50) | 0.000 (19) | 0.000 (9) | 0.000 (6) | 0.000 (2) | 0.000 (1) | 1.000 (1) | 0.997 (729) |
| regime + W λ=1 | 0.000 (3257) | 0.000 (8) | 0.000 (4) | 0.000 (1) | 0.000 (1) | — | — | 0.000 (1) | 1.000 (1) | 1.000 (727) |
| regime + γ=ln(m)/2 | 0.000 (3264) | 0.000 (5) | 0.000 (1) | 0.000 (1) | — | 0.000 (1) | — | — | 1.000 (2) | 1.000 (726) |
| regime + γ fitted | 0.000 (3253) | 0.000 (14) | 0.000 (3) | — | — | 0.000 (1) | — | 0.000 (1) | 1.000 (2) | 1.000 (726) |
| regime, own shift | 0.000 (3014) | 0.000 (165) | 0.000 (47) | 0.000 (24) | 0.000 (11) | 0.000 (6) | 0.000 (3) | — | 1.000 (1) | 0.997 (729) |
| regime, own shift + γ=ln(m)/2 | 0.000 (3266) | 0.000 (3) | 0.000 (1) | 0.000 (1) | — | — | 0.000 (1) | — | 1.000 (1) | 1.000 (727) |

### E1: fitted sparsity weight γ per condition

| criterion | condition | γ | target mean edges | achieved | fitted on | datasets |
|---|---|---|---|---|---|---|
| observational + γ fitted | base | 2.43 | 3.54 | 3.54 | 200 | 200 |
| observational + γ fitted | rows 100/33 | 1.57 | 3.48 | 3.48 | 200 | 200 |
| observational + γ fitted | rows 1000/333 | 0.56 | 3.60 | 3.60 | 200 | 200 |
| observational + γ fitted | 2 random targets | 2.61 | 3.53 | 3.53 | 200 | 200 |
| observational + γ fitted | 1 random target | 1.93 | 3.54 | 3.54 | 200 | 200 |
| observational + γ fitted | α=0.5 | 2.11 | 3.54 | 3.54 | 200 | 200 |
| observational + γ fitted | α=2 | 2.43 | 3.54 | 3.54 | 200 | 200 |
| observational + γ fitted | do | 1.92 | 3.55 | 3.55 | 200 | 200 |
| observational + γ fitted | noise, hidden targets | 2.43 | 3.54 | 3.54 | 200 | 200 |
| observational + γ fitted | do, hidden targets | 1.82 | 3.56 | 3.56 | 200 | 200 |
| pooled + γ fitted | base | 1.69 | 3.65 | 3.65 | 200 | 200 |
| pooled + γ fitted | rows 100/33 | 1.56 | 3.68 | 3.68 | 200 | 200 |
| pooled + γ fitted | rows 1000/333 | 2.21 | 3.65 | 3.65 | 200 | 200 |
| pooled + γ fitted | 2 random targets | 2.63 | 3.63 | 3.63 | 200 | 200 |
| pooled + γ fitted | 1 random target | 1.38 | 3.65 | 3.65 | 200 | 200 |
| pooled + γ fitted | α=0.5 | 1.49 | 3.66 | 3.66 | 200 | 200 |
| pooled + γ fitted | α=2 | 2.16 | 3.65 | 3.65 | 200 | 200 |
| pooled + γ fitted | do | 1.57 | 3.66 | 3.66 | 200 | 200 |
| pooled + γ fitted | noise, hidden targets | 1.79 | 3.58 | 3.58 | 200 | 200 |
| pooled + γ fitted | do, hidden targets | 1.50 | 3.58 | 3.58 | 200 | 200 |
| regime + γ fitted | base | 2.48 | 3.65 | 3.65 | 200 | 200 |
| regime + γ fitted | rows 100/33 | 1.83 | 3.67 | 3.67 | 200 | 200 |
| regime + γ fitted | rows 1000/333 | 1.33 | 3.65 | 3.65 | 200 | 200 |
| regime + γ fitted | 2 random targets | 1.14 | 3.62 | 3.62 | 200 | 200 |
| regime + γ fitted | 1 random target | 1.33 | 3.64 | 3.64 | 200 | 200 |
| regime + γ fitted | α=0.5 | 1.10 | 3.65 | 3.65 | 200 | 200 |
| regime + γ fitted | α=2 | 1.99 | 3.65 | 3.65 | 200 | 200 |
| regime + γ fitted | do | 1.48 | 3.65 | 3.65 | 200 | 200 |
| regime + γ fitted | noise, hidden targets | 2.48 | 3.65 | 3.65 | 200 | 200 |
| regime + γ fitted | do, hidden targets | 1.53 | 3.67 | 3.67 | 200 | 200 |

γ is fitted on the datasets where the criterion it is fitted to has values (fitted on); the target and the achieved mean edge count are over them, the edges of tied minimisers averaged as in the tables above. γ applies to every dataset of the criterion (datasets).

### Failures (variant, cause, datasets)

| variant | cause | count |
|---|---|---|
| none |  | 0 |

### Skipped: the scorer refuses the options for this design (variant, reason, datasets)

| variant | cause | count |
|---|---|---|
| observational + KS λ=1 | 10 batches of 33 rows leave no more rows than the 5 coefficients of the largest local model | 200 |
| observational + KS test λ=1 | 10 batches of 33 rows leave no more rows than the 5 coefficients of the largest local model | 200 |
