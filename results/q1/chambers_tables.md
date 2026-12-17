### Family IV: the exact minimum is unique and is the published graph (share of subsamples)

| criterion | main | colours | large | channels |
|---|---|---|---|---|
| observational | 0.565 | 0.580 | 0.220 | 0.000 |
| pooled | 0.535 | 0.130 | 0.000 | 0.000 |
| pooled + 2γ | 0.915 | 0.530 | 0.070 | 0.000 |
| pooled + W | 0.965 | 0.540 | 0.110 | 0.000 |
| regime | 0.490 | 0.110 | 0.000 | 0.000 |
| regime + 2γ | 0.910 | 0.510 | 0.050 | 0.000 |
| regime + W | 0.960 | 0.480 | 0.080 | 0.000 |
| pooled, hidden | 0.000 | 0.000 | 0.000 | 0.000 |
| pooled + W, hidden | 0.000 | 0.000 | 0.000 | 0.000 |
| regime, hidden | 0.485 | 0.090 | 0.000 | 0.000 |
| regime + 2γ, hidden | 0.935 | 0.500 | 0.060 | 0.000 |
| regime + W, hidden | 0.970 | 0.470 | 0.060 | 0.000 |

Cells: main: 6 variables, colours and sensor parameters (21 regimes), 300/100 rows; colours: 6 variables, colours (6 regimes), 300/100 rows; large: 6 variables, colours and sensor parameters (21 regimes), 2000/500 rows; channels: 8 variables, colours and sensor parameters (29 regimes), 300/100 rows.
A share of successes counts a failed run as no success, [k failed] the failed runs; a subsample that could not be drawn is a failed run of every method. Other cells are over the runs that finished, [k] their number when it is smaller.
The subsamples of a cell are drawn from one recording of each experiment and overlap, so they are not independent: their spread says little about another recording of the tunnel.

### Family IV: every edge with an end at a colour is as in the published graph (share, mean over the minimisers)

| criterion | main | colours | large | channels |
|---|---|---|---|---|
| observational | 0.655 | 0.680 | 0.970 | 0.320 |
| pooled | 0.960 | 0.950 | 0.980 | 0.980 |
| pooled + 2γ | 1.000 | 1.000 | 1.000 | 1.000 |
| pooled + W | 1.000 | 1.000 | 1.000 | 1.000 |
| regime | 0.960 | 0.950 | 0.990 | 0.980 |
| regime + 2γ | 1.000 | 1.000 | 1.000 | 1.000 |
| regime + W | 1.000 | 1.000 | 1.000 | 1.000 |
| pooled, hidden | 0.000 | 0.000 | 0.000 | 0.000 |
| pooled + W, hidden | 0.000 | 0.000 | 0.000 | 0.000 |
| regime, hidden | 0.980 | 0.840 | 1.000 | 0.960 |
| regime + 2γ, hidden | 1.000 | 0.990 | 1.000 | 1.000 |
| regime + W, hidden | 1.000 | 0.980 | 1.000 | 1.000 |

Cells: main: 6 variables, colours and sensor parameters (21 regimes), 300/100 rows; colours: 6 variables, colours (6 regimes), 300/100 rows; large: 6 variables, colours and sensor parameters (21 regimes), 2000/500 rows; channels: 8 variables, colours and sensor parameters (29 regimes), 300/100 rows.
A share of successes counts a failed run as no success, [k failed] the failed runs; a subsample that could not be drawn is a failed run of every method. Other cells are over the runs that finished, [k] their number when it is smaller.
The subsamples of a cell are drawn from one recording of each experiment and overlap, so they are not independent: their spread says little about another recording of the tunnel.

### Family IV: paired outcomes, unique minimum = published graph, only the first right : only the second right

| pair | main | colours | large | channels |
|---|---|---|---|---|
| pooled + W vs pooled + 2γ | 10:0 | 3:2 | 4:0 | 0:0 |
| regime + W vs regime + 2γ | 10:0 | 1:4 | 3:0 | 0:0 |
| regime + W, hidden vs regime + 2γ, hidden | 7:0 | 1:4 | 0:0 | 0:0 |
| regime + 2γ, hidden vs pooled, hidden | 187:0 | 50:0 | 6:0 | 0:0 |
| regime + 2γ, hidden vs pooled + 2γ | 8:4 | 5:8 | 1:2 | 0:0 |

Discordant counts over every subsample of the cell, a failure counting as wrong; no p-value, since the subsamples of one recording are not independent. Criteria without “hidden” see the targets.
The subsamples of a cell are drawn from one recording of each experiment and overlap, so they are not independent: their spread says little about another recording of the tunnel.

### Family IV, main: 6 variables, colours and sensor parameters (21 regimes), 300/100 rows: exact minimisers against the published graph, 200 subsamples

| criterion | unique minimum = published graph | published graph among the minimisers | minimisers, mean | SHD | skeleton P | skeleton R | directed P | directed R | edges | colour part right | sensor–sensor edges | J(truth) − min J, mean / median | failed |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| observational | 0.565 | 0.565 | 1.32 | 1.84 | 0.912 | 0.937 | 0.872 | 0.893 | 9.30 | 0.655 | 0.54 | 1.16 / 0.00 | 0 |
| pooled | 0.535 | 0.535 | 1.00 | 0.67 | 0.938 | 1.000 | 0.938 | 1.000 | 9.66 | 0.960 | 0.62 | 1.36 / 0.00 | 0 |
| pooled + 2γ | 0.915 | 0.915 | 1.00 | 0.11 | 0.989 | 1.000 | 0.989 | 1.000 | 9.11 | 1.000 | 0.11 | 0.21 / 0.00 | 0 |
| pooled + W | 0.965 | 0.965 | 1.00 | 0.05 | 0.995 | 1.000 | 0.995 | 1.000 | 9.05 | 1.000 | 0.05 | 0.08 / 0.00 | 0 |
| regime | 0.490 | 0.490 | 1.00 | 0.77 | 0.929 | 1.000 | 0.929 | 1.000 | 9.77 | 0.960 | 0.72 | 1.48 / 0.02 | 0 |
| regime + 2γ | 0.910 | 0.910 | 1.00 | 0.11 | 0.989 | 1.000 | 0.989 | 1.000 | 9.11 | 1.000 | 0.11 | 0.23 / 0.00 | 0 |
| regime + W | 0.960 | 0.960 | 1.00 | 0.05 | 0.995 | 1.000 | 0.995 | 1.000 | 9.05 | 1.000 | 0.05 | 0.10 / 0.00 | 0 |
| pooled, hidden | 0.000 | 0.000 | 5.84 | 11.15 | 0.589 | 0.717 | 0.222 | 0.263 | 10.97 | 0.000 | 2.12 | 84.47 / 83.92 | 0 |
| pooled + W, hidden | 0.000 | 0.000 | 1.00 | 9.20 | 0.618 | 0.716 | 0.381 | 0.425 | 10.46 | 0.000 | 2.33 | 74.28 / 73.58 | 0 |
| regime, hidden | 0.485 | 0.485 | 1.00 | 0.68 | 0.935 | 1.000 | 0.935 | 1.000 | 9.68 | 0.980 | 0.66 | 1.24 / 0.19 | 0 |
| regime + 2γ, hidden | 0.935 | 0.935 | 1.00 | 0.07 | 0.993 | 1.000 | 0.993 | 1.000 | 9.07 | 1.000 | 0.07 | 0.15 / 0.00 | 0 |
| regime + W, hidden | 0.970 | 0.970 | 1.00 | 0.04 | 0.997 | 1.000 | 0.997 | 1.000 | 9.04 | 1.000 | 0.04 | 0.06 / 0.00 | 0 |

Structural measures are means over the minimisers of a subsample, then over the subsamples. The colour part is right when every edge with an end at a colour is as in the published graph; that graph has no edge between two sensors.
A share of successes counts a failed run as no success, [k failed] the failed runs; a subsample that could not be drawn is a failed run of every method. Other cells are over the runs that finished, [k] their number when it is smaller.
The subsamples of a cell are drawn from one recording of each experiment and overlap, so they are not independent: their spread says little about another recording of the tunnel.

### Family IV chambers_main: failures (cause, count)

| variant | cause | count |
|---|---|---|
| none |  | 0 |

### Family IV, colours: 6 variables, colours (6 regimes), 300/100 rows: exact minimisers against the published graph, 100 subsamples

| criterion | unique minimum = published graph | published graph among the minimisers | minimisers, mean | SHD | skeleton P | skeleton R | directed P | directed R | edges | colour part right | sensor–sensor edges | J(truth) − min J, mean / median | failed |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| observational | 0.580 | 0.580 | 1.35 | 1.75 | 0.914 | 0.940 | 0.878 | 0.899 | 9.30 | 0.680 | 0.51 | 1.39 / 0.00 | 0 |
| pooled | 0.130 | 0.130 | 1.88 | 0.95 | 0.906 | 1.000 | 0.906 | 1.000 | 9.95 | 0.950 | 0.90 | 4.66 / 3.09 | 0 |
| pooled + 2γ | 0.530 | 0.530 | 1.48 | 0.48 | 0.952 | 1.000 | 0.952 | 1.000 | 9.48 | 1.000 | 0.48 | 2.34 / 0.00 | 0 |
| pooled + W | 0.540 | 0.540 | 1.00 | 0.47 | 0.953 | 1.000 | 0.953 | 1.000 | 9.47 | 1.000 | 0.47 | 2.43 / 0.00 | 0 |
| regime | 0.110 | 0.110 | 1.00 | 1.01 | 0.901 | 1.000 | 0.901 | 1.000 | 10.01 | 0.950 | 0.96 | 4.73 / 3.66 | 0 |
| regime + 2γ | 0.510 | 0.510 | 1.00 | 0.50 | 0.950 | 1.000 | 0.950 | 1.000 | 9.50 | 1.000 | 0.50 | 2.30 / 0.00 | 0 |
| regime + W | 0.480 | 0.480 | 1.00 | 0.53 | 0.947 | 1.000 | 0.947 | 1.000 | 9.53 | 1.000 | 0.53 | 2.36 / 0.18 | 0 |
| pooled, hidden | 0.000 | 0.000 | 4.27 | 10.24 | 0.624 | 0.808 | 0.272 | 0.349 | 11.65 | 0.000 | 1.38 | 70.19 / 70.57 | 0 |
| pooled + W, hidden | 0.000 | 0.000 | 1.00 | 8.85 | 0.650 | 0.819 | 0.362 | 0.457 | 11.33 | 0.000 | 0.96 | 66.31 / 66.22 | 0 |
| regime, hidden | 0.090 | 0.090 | 1.00 | 1.15 | 0.890 | 1.000 | 0.890 | 1.000 | 10.15 | 0.840 | 0.96 | 4.94 / 3.70 | 0 |
| regime + 2γ, hidden | 0.500 | 0.500 | 1.00 | 0.51 | 0.949 | 1.000 | 0.949 | 1.000 | 9.51 | 0.990 | 0.50 | 2.27 / 0.05 | 0 |
| regime + W, hidden | 0.470 | 0.470 | 1.00 | 0.55 | 0.945 | 1.000 | 0.945 | 1.000 | 9.55 | 0.980 | 0.53 | 2.37 / 0.25 | 0 |

Structural measures are means over the minimisers of a subsample, then over the subsamples. The colour part is right when every edge with an end at a colour is as in the published graph; that graph has no edge between two sensors.
A share of successes counts a failed run as no success, [k failed] the failed runs; a subsample that could not be drawn is a failed run of every method. Other cells are over the runs that finished, [k] their number when it is smaller.
The subsamples of a cell are drawn from one recording of each experiment and overlap, so they are not independent: their spread says little about another recording of the tunnel.

### Family IV chambers_colours: failures (cause, count)

| variant | cause | count |
|---|---|---|
| none |  | 0 |

### Family IV, large: 6 variables, colours and sensor parameters (21 regimes), 2000/500 rows: exact minimisers against the published graph, 100 subsamples

| criterion | unique minimum = published graph | published graph among the minimisers | minimisers, mean | SHD | skeleton P | skeleton R | directed P | directed R | edges | colour part right | sensor–sensor edges | J(truth) − min J, mean / median | failed |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| observational | 0.220 | 0.220 | 1.71 | 1.15 | 0.894 | 0.999 | 0.893 | 0.997 | 10.11 | 0.970 | 1.08 | 3.25 / 2.01 | 0 |
| pooled | 0.000 | 0.000 | 1.00 | 2.24 | 0.802 | 1.000 | 0.802 | 1.000 | 11.24 | 0.980 | 2.22 | 16.35 / 16.52 | 0 |
| pooled + 2γ | 0.070 | 0.070 | 1.00 | 1.65 | 0.848 | 1.000 | 0.848 | 1.000 | 10.65 | 1.000 | 1.65 | 7.30 / 7.47 | 0 |
| pooled + W | 0.110 | 0.110 | 1.00 | 1.55 | 0.857 | 1.000 | 0.857 | 1.000 | 10.55 | 1.000 | 1.55 | 6.17 / 6.56 | 0 |
| regime | 0.000 | 0.000 | 1.00 | 2.05 | 0.815 | 1.000 | 0.815 | 1.000 | 11.05 | 0.990 | 2.04 | 17.30 / 17.32 | 0 |
| regime + 2γ | 0.050 | 0.050 | 1.00 | 1.70 | 0.844 | 1.000 | 0.844 | 1.000 | 10.70 | 1.000 | 1.70 | 8.32 / 8.40 | 0 |
| regime + W | 0.080 | 0.080 | 1.00 | 1.63 | 0.850 | 1.000 | 0.850 | 1.000 | 10.63 | 1.000 | 1.63 | 7.13 / 7.40 | 0 |
| pooled, hidden | 0.000 | 0.000 | 14.59 | 12.95 | 0.556 | 0.778 | 0.133 | 0.185 | 12.62 | 0.000 | 2.62 | 415.46 / 415.57 | 0 |
| pooled + W, hidden | 0.000 | 0.000 | 1.00 | 11.07 | 0.571 | 0.778 | 0.261 | 0.357 | 12.28 | 0.000 | 2.28 | 403.85 / 403.54 | 0 |
| regime, hidden | 0.000 | 0.000 | 1.00 | 2.02 | 0.817 | 1.000 | 0.817 | 1.000 | 11.02 | 1.000 | 2.02 | 16.07 / 16.23 | 0 |
| regime + 2γ, hidden | 0.060 | 0.060 | 1.00 | 1.53 | 0.858 | 1.000 | 0.858 | 1.000 | 10.53 | 1.000 | 1.53 | 7.32 / 7.51 | 0 |
| regime + W, hidden | 0.060 | 0.060 | 1.00 | 1.56 | 0.855 | 1.000 | 0.855 | 1.000 | 10.56 | 1.000 | 1.56 | 6.62 / 6.75 | 0 |

Structural measures are means over the minimisers of a subsample, then over the subsamples. The colour part is right when every edge with an end at a colour is as in the published graph; that graph has no edge between two sensors.
A share of successes counts a failed run as no success, [k failed] the failed runs; a subsample that could not be drawn is a failed run of every method. Other cells are over the runs that finished, [k] their number when it is smaller.
The subsamples of a cell are drawn from one recording of each experiment and overlap, so they are not independent: their spread says little about another recording of the tunnel.

### Family IV chambers_large: failures (cause, count)

| variant | cause | count |
|---|---|---|
| none |  | 0 |

### Family IV, channels: 8 variables, colours and sensor parameters (29 regimes), 300/100 rows: exact minimisers against the published graph, 100 subsamples

| criterion | unique minimum = published graph | published graph among the minimisers | minimisers, mean | SHD | skeleton P | skeleton R | directed P | directed R | edges | colour part right | sensor–sensor edges | J(truth) − min J, mean / median | failed |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| observational | 0.000 | 0.000 | 2.73 | 7.43 | 0.762 | 0.890 | 0.675 | 0.785 | 17.56 | 0.320 | 3.60 | 253.63 / 252.96 | 0 |
| pooled | 0.000 | 0.000 | 1.00 | 5.89 | 0.721 | 1.000 | 0.721 | 1.000 | 20.89 | 0.980 | 5.87 | 244.82 / 242.06 | 0 |
| pooled + 2γ | 0.000 | 0.000 | 1.00 | 3.53 | 0.812 | 1.000 | 0.812 | 1.000 | 18.53 | 1.000 | 3.53 | 226.71 / 223.87 | 0 |
| pooled + W | 0.000 | 0.000 | 1.00 | 3.43 | 0.816 | 1.000 | 0.816 | 1.000 | 18.43 | 1.000 | 3.43 | 225.72 / 223.15 | 0 |
| regime | 0.000 | 0.000 | 1.00 | 3.97 | 0.793 | 1.000 | 0.793 | 1.000 | 18.97 | 0.980 | 3.95 | 634.97 / 639.36 | 0 |
| regime + 2γ | 0.000 | 0.000 | 1.00 | 2.40 | 0.863 | 1.000 | 0.863 | 1.000 | 17.40 | 1.000 | 2.40 | 623.33 / 627.95 | 0 |
| regime + W | 0.000 | 0.000 | 1.00 | 2.29 | 0.868 | 1.000 | 0.868 | 1.000 | 17.29 | 1.000 | 2.29 | 622.18 / 627.06 | 0 |
| pooled, hidden | 0.000 | 0.000 | 2.75 | 16.33 | 0.563 | 0.746 | 0.370 | 0.491 | 19.88 | 0.000 | 6.91 | 80.24 / 79.88 | 0 |
| pooled + W, hidden | 0.000 | 0.000 | 1.00 | 16.71 | 0.580 | 0.733 | 0.332 | 0.419 | 18.99 | 0.000 | 5.99 | 60.11 / 58.72 | 0 |
| regime, hidden | 0.000 | 0.000 | 1.00 | 3.61 | 0.809 | 1.000 | 0.809 | 1.000 | 18.61 | 0.960 | 3.57 | 627.29 / 629.85 | 0 |
| regime + 2γ, hidden | 0.000 | 0.000 | 1.00 | 2.29 | 0.868 | 1.000 | 0.868 | 1.000 | 17.29 | 1.000 | 2.29 | 616.08 / 619.83 | 0 |
| regime + W, hidden | 0.000 | 0.000 | 1.00 | 2.23 | 0.871 | 1.000 | 0.871 | 1.000 | 17.23 | 1.000 | 2.23 | 615.39 / 618.62 | 0 |

Structural measures are means over the minimisers of a subsample, then over the subsamples. The colour part is right when every edge with an end at a colour is as in the published graph; that graph has no edge between two sensors.
A share of successes counts a failed run as no success, [k failed] the failed runs; a subsample that could not be drawn is a failed run of every method. Other cells are over the runs that finished, [k] their number when it is smaller.
The subsamples of a cell are drawn from one recording of each experiment and overlap, so they are not independent: their spread says little about another recording of the tunnel.

### Family IV chambers_channels: failures (cause, count)

| variant | cause | count |
|---|---|---|
| none |  | 0 |

### Family IV, search on main: 6 variables, colours and sensor parameters (21 regimes), 300/100 rows, regime + 2γ, hidden: B = 2048 distinct graphs, 100 subsamples

| method | minimum reached within B | evaluations to the first hit, median | choice = published graph, without a tie | ties of the final choice | choice is a minimiser | edge frequencies: Brier / ECE | distinct graphs in the final population, mean | distinct graphs evaluated, median | stopped by the cap | failed |
|---|---|---|---|---|---|---|---|---|---|---|
| exact minimum | — | — | 0.940 | 0.000 | — | — | — | — | — | 0 |
| MH uniform | 1.000 | 244 | 0.940 | 0.000 | 1.000 | 0.0357 / 0.0379 (kept states) | 2.0 | 552.5 | 1.00 | 0 |
| MH locally balanced | 0.150 | >2048 | 0.150 | 0.000 | 0.150 | 0.1805 / 0.0658 (kept states) | 4.0 | 571 | 1.00 | 0 |
| population MH | 1.000 | 405.5 | 0.940 | 0.000 | 1.000 | 0.0294 / 0.0625 (kept states) | 2.8 | 893.5 | 1.00 | 0 |
| GA crossover, tuned | 1.000 | 522.5 | 0.940 | 0.000 | 1.000 | 0.0081 / 0.0441 (final population) | 20.0 | 2048 | 0.00 | 0 |
| GA diffusion, tuned | 1.000 | 536 | 0.940 | 0.000 | 1.000 | 0.0081 / 0.0441 (final population) | 20.0 | 2048 | 0.00 | 0 |
| greedy, restarts | 1.000 | 303 | 0.940 | 0.000 | 1.000 | 0.0184 / 0.0591 (final population) | 2.2 | 2048 | 0.00 | 0 |

The reference is the exact minimum. A subsample where it is not reached counts 2049 evaluations; a median above B says that at least half of the runs missed it. A run stops at B distinct graphs or at 50 B proposals, whichever comes first, so a run stopped by the cap has evaluated fewer than B distinct graphs. The choice is the graph of the lowest loss among the graphs it evaluated, at most B. When k distinct evaluated graphs tie that loss, within the tolerance of the exact minimum, the loss cannot choose between them, so the choice counts as the published graph only when k = 1, as the exact minimum counts only when it is unique. Ties: the share of the runs with k > 1; for the exact minimum, of the subsamples with more than one minimiser over every DAG. Edge frequencies of the samplers come from their states after the first 0.25 of each chain, of the other methods from the final population (members or local minima); Brier score and expected calibration error pool every edge of every subsample against the published graph.
A share of successes counts a failed run as no success, [k failed] the failed runs; a subsample that could not be drawn is a failed run of every method. Other cells are over the runs that finished, [k] their number when it is smaller. Where the exact minimum failed no method ran: a failed run of each.
Methods: MH uniform: 4 chains, uniform proposal; MH locally balanced: 4 chains, locally balanced proposal; population MH: 8 members, crossover 0.2; GA crossover, tuned: population 20, 1 inversion(s), cyclic children repaired; GA diffusion, tuned: 20 kept, 20 candidates, move probabilities ×0.25, cyclic children repaired, effect tests; greedy, restarts: from the empty graph, then from random DAGs.
The subsamples of a cell are drawn from one recording of each experiment and overlap, so they are not independent: their spread says little about another recording of the tunnel.

### Family IV, search on main: 6 variables, colours and sensor parameters (21 regimes), 300/100 rows, pooled + W: B = 2048 distinct graphs, 100 subsamples

| method | minimum reached within B | evaluations to the first hit, median | choice = published graph, without a tie | ties of the final choice | choice is a minimiser | edge frequencies: Brier / ECE | distinct graphs in the final population, mean | distinct graphs evaluated, median | stopped by the cap | failed |
|---|---|---|---|---|---|---|---|---|---|---|
| exact minimum | — | — | 0.970 | 0.000 | — | — | — | — | — | 0 |
| MH uniform | 1.000 | 261 | 0.970 | 0.000 | 1.000 | 0.0030 / 0.0076 (kept states) | 1.3 | 560.5 | 1.00 | 0 |
| MH locally balanced | 0.230 | >2048 | 0.230 | 0.000 | 0.230 | 0.1807 / 0.0659 (kept states) | 4.0 | 610 | 1.00 | 0 |
| population MH | 1.000 | 411.5 | 0.970 | 0.000 | 1.000 | 0.0032 / 0.0108 (kept states) | 1.5 | 917 | 1.00 | 0 |
| GA crossover, tuned | 1.000 | 531.5 | 0.970 | 0.000 | 1.000 | 0.0081 / 0.0443 (final population) | 20.0 | 2048 | 0.00 | 0 |
| GA diffusion, tuned | 1.000 | 196.5 | 0.970 | 0.000 | 1.000 | 0.0067 / 0.0281 (final population) | 5.0 | 2048 | 0.00 | 0 |
| greedy, restarts | 1.000 | 342 | 0.970 | 0.000 | 1.000 | 0.0044 / 0.0146 (final population) | 1.3 | 2048 | 0.00 | 0 |

The reference is the exact minimum. A subsample where it is not reached counts 2049 evaluations; a median above B says that at least half of the runs missed it. A run stops at B distinct graphs or at 50 B proposals, whichever comes first, so a run stopped by the cap has evaluated fewer than B distinct graphs. The choice is the graph of the lowest loss among the graphs it evaluated, at most B. When k distinct evaluated graphs tie that loss, within the tolerance of the exact minimum, the loss cannot choose between them, so the choice counts as the published graph only when k = 1, as the exact minimum counts only when it is unique. Ties: the share of the runs with k > 1; for the exact minimum, of the subsamples with more than one minimiser over every DAG. Edge frequencies of the samplers come from their states after the first 0.25 of each chain, of the other methods from the final population (members or local minima); Brier score and expected calibration error pool every edge of every subsample against the published graph.
A share of successes counts a failed run as no success, [k failed] the failed runs; a subsample that could not be drawn is a failed run of every method. Other cells are over the runs that finished, [k] their number when it is smaller. Where the exact minimum failed no method ran: a failed run of each.
Methods: MH uniform: 4 chains, uniform proposal; MH locally balanced: 4 chains, locally balanced proposal; population MH: 8 members, crossover 0.2; GA crossover, tuned: population 20, 1 inversion(s), cyclic children repaired; GA diffusion, tuned: 5 kept, 20 candidates, move probabilities ×0.25, cyclic children repaired, effect tests; greedy, restarts: from the empty graph, then from random DAGs.
The subsamples of a cell are drawn from one recording of each experiment and overlap, so they are not independent: their spread says little about another recording of the tunnel.

### Family IV search: failures

| variant | cause | count |
|---|---|---|
| none |  | 0 |

### Family IV, pi on main: 6 variables, colours and sensor parameters (21 regimes), 300/100 rows: the distribution the samplers target, over every DAG (100 subsamples)

| criterion | pi(published graph), median | pi(published graph), mean | pi(first minimiser), median | entropy (nats), median | DAGs holding 0.5 / 0.9 / 0.99 of pi, median (largest) | failed |
|---|---|---|---|---|---|---|
| regime + 2γ, hidden | 0.946 | 0.860 | 0.946 | 0.277 | 1 (2) / 1 (3) / 3 (7) | 0 |
| pooled + W | 0.978 | 0.928 | 0.978 | 0.151 | 1 (2) / 1 (3) / 3 (8) | 0 |

pi(G) ∝ exp(-L(G)), L the loss of the criterion with its price gamma |G|, at temperature 1 as the samplers run; every DAG on the six variables is weighed.
A share of successes counts a failed run as no success, [k failed] the failed runs; a subsample that could not be drawn is a failed run of every method. Other cells are over the runs that finished, [k] their number when it is smaller.
The subsamples of a cell are drawn from one recording of each experiment and overlap, so they are not independent: their spread says little about another recording of the tunnel.

### Family IV, pi on main: 6 variables, colours and sensor parameters (21 regimes), 300/100 rows, regime + 2γ, hidden: edge frequencies of each method against the exact edge probabilities of pi

| method | largest \|f − p\|, median | largest \|f − p\|, 90th percentile | mean \|f − p\|, median | share with largest \|f − p\| > 0.1 | frequencies from |
|---|---|---|---|---|---|
| MH uniform | 0.250 | 0.500 | 0.070 | 0.59 | kept states |
| MH locally balanced | 0.999 | 1.000 | 0.313 | 1.00 | kept states |
| population MH | 0.250 | 0.462 | 0.084 | 0.87 | kept states |
| GA crossover, tuned | 0.280 | 0.383 | 0.042 | 0.96 | final population |
| GA diffusion, tuned | 0.280 | 0.383 | 0.042 | 0.96 | final population |
| greedy, restarts | 0.222 | 0.400 | 0.058 | 0.91 | final population |

f: edge frequencies of the method as the search table uses them (samplers: states after the burn-in; the others: final population); p: the probability of the edge under pi. Largest and mean over the 30 edges of a subsample, then median and 90th percentile over the subsamples.
A share of successes counts a failed run as no success, [k failed] the failed runs; a subsample that could not be drawn is a failed run of every method. Other cells are over the runs that finished, [k] their number when it is smaller.
The subsamples of a cell are drawn from one recording of each experiment and overlap, so they are not independent: their spread says little about another recording of the tunnel.

### Family IV, pi on main: 6 variables, colours and sensor parameters (21 regimes), 300/100 rows, pooled + W: edge frequencies of each method against the exact edge probabilities of pi

| method | largest \|f − p\|, median | largest \|f − p\|, 90th percentile | mean \|f − p\|, median | share with largest \|f − p\| > 0.1 | frequencies from |
|---|---|---|---|---|---|
| MH uniform | 0.002 | 0.009 | 0.000 | 0.07 | kept states |
| MH locally balanced | 1.000 | 1.000 | 0.323 | 1.00 | kept states |
| population MH | 0.003 | 0.125 | 0.000 | 0.16 | kept states |
| GA crossover, tuned | 0.298 | 0.383 | 0.043 | 1.00 | final population |
| GA diffusion, tuned | 0.199 | 0.345 | 0.026 | 1.00 | final population |
| greedy, restarts | 0.022 | 0.143 | 0.001 | 0.31 | final population |

f: edge frequencies of the method as the search table uses them (samplers: states after the burn-in; the others: final population); p: the probability of the edge under pi. Largest and mean over the 30 edges of a subsample, then median and 90th percentile over the subsamples.
A share of successes counts a failed run as no success, [k failed] the failed runs; a subsample that could not be drawn is a failed run of every method. Other cells are over the runs that finished, [k] their number when it is smaller.
The subsamples of a cell are drawn from one recording of each experiment and overlap, so they are not independent: their spread says little about another recording of the tunnel.

### Family IV, pi on main: 6 variables, colours and sensor parameters (21 regimes), 300/100 rows: edge probabilities of pi and edge frequencies of the methods against the published graph, Brier / ECE

| edge probabilities of | regime + 2γ, hidden: Brier / ECE | pooled + W: Brier / ECE |
|---|---|---|
| exact pi | 0.0019 / 0.0050 | 0.0012 / 0.0029 |
| MH uniform | 0.0357 / 0.0379 | 0.0030 / 0.0076 |
| MH locally balanced | 0.1805 / 0.0658 | 0.1807 / 0.0659 |
| population MH | 0.0294 / 0.0625 | 0.0032 / 0.0108 |
| GA crossover, tuned | 0.0081 / 0.0441 | 0.0081 / 0.0443 |
| GA diffusion, tuned | 0.0081 / 0.0441 | 0.0067 / 0.0281 |
| greedy, restarts | 0.0184 / 0.0591 | 0.0044 / 0.0146 |

Every edge of every subsample pooled, as in the search tables; a sampler of pi at its best scores as pi does.
A share of successes counts a failed run as no success, [k failed] the failed runs; a subsample that could not be drawn is a failed run of every method. Other cells are over the runs that finished, [k] their number when it is smaller.
The subsamples of a cell are drawn from one recording of each experiment and overlap, so they are not independent: their spread says little about another recording of the tunnel.

### Family IV, pi on main: 6 variables, colours and sensor parameters (21 regimes), 300/100 rows: samplers with an edge frequency more than 0.1 from pi, and their chains (100 subsamples)

| criterion | sampler | subsamples with largest \|f − p\| > 0.1 | of these, two chains differ by > 0.1 on an edge | of these, every chain alone > 0.1 from pi | spread between chains, median over these |
|---|---|---|---|---|---|
| regime + 2γ, hidden | MH uniform | 59 of 100 | 59 | 0 | 1.000 |
| regime + 2γ, hidden | MH locally balanced | 100 of 100 | 100 | 85 | 1.000 |
| regime + 2γ, hidden | population MH | 87 of 100 | 41 | 66 | 0.099 |
| pooled + W | MH uniform | 7 of 100 | 7 | 0 | 1.000 |
| pooled + W | MH locally balanced | 100 of 100 | 100 | 77 | 1.000 |
| pooled + W | population MH | 16 of 100 | 7 | 6 | 0.096 |

The samplers ran once more from the streams of part 2, keeping the states of each chain (population MH: of each member) after its burn-in; pooled, they give the frequencies of part 2 exactly. Spread: the largest difference between two chains in the frequency of one edge.
The subsamples of a cell are drawn from one recording of each experiment and overlap, so they are not independent: their spread says little about another recording of the tunnel.

### Family IV pi: failures

| variant | cause | count |
|---|---|---|
| none |  | 0 |

### Family IV, main: 6 variables, colours and sensor parameters (21 regimes), 300/100 rows: the exact minimum is unique and is the published graph, at every total price c of an edge (200 subsamples)

| likelihood | c = 1 | c = 2 | c = 3 | c = 4 | c = 5 | c = 7 | c = 9 | c = 13 | W, c = 1 |
|---|---|---|---|---|---|---|---|---|---|
| observational | 0.565 | 0.730 | 0.690* | 0.515 | 0.250 | 0.030 | 0.000 | 0.000 | 0.855 |
| pooled | 0.535 | 0.915 | 0.985* | 0.995 | 1.000 | 1.000 | 1.000 | 1.000 | 0.965 |
| regime | 0.490 | 0.910 | 0.985* | 0.995 | 1.000 | 1.000 | 1.000 | 1.000 | 0.960 |
| pooled, hidden | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000* | 0.000 |
| regime, hidden | 0.485 | 0.935 | 0.985* | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 0.970 |

Share of subsamples, a failure counting as wrong, [k failed] the failures; * marks the c chosen on the tuning subsamples, other draws from the same recordings. c = 1 is the likelihood as it is (plain BIC), c = 2 the price declared in advance, that of the “+ 2γ” criteria of part 1, and the column W the likelihood with the stability term at c = 1; the columns that are criteria of part 1 repeat it, as checked on every subsample.
The subsamples of a cell are drawn from one recording of each experiment and overlap, so they are not independent: their spread says little about another recording of the tunnel.

### Family IV, main: 6 variables, colours and sensor parameters (21 regimes), 300/100 rows: the tuning subsamples (30)

| likelihood | c = 1 | c = 2 | c = 3 | c = 4 | c = 5 | c = 7 | c = 9 | c = 13 |
|---|---|---|---|---|---|---|---|---|
| observational | 0.467 / 2.58 | 0.767 / 1.60 | 0.833 / 2.00* | 0.600 / 3.49 | 0.300 / 5.35 | 0.033 / 6.17 | 0.000 / 5.69 | 0.000 / 5.33 |
| pooled | 0.400 / 0.83 | 0.933 / 0.07 | 1.000 / 0.00* | 1.000 / 0.00 | 1.000 / 0.00 | 1.000 / 0.00 | 1.000 / 0.00 | 1.000 / 0.00 |
| regime | 0.433 / 0.83 | 0.867 / 0.13 | 1.000 / 0.00* | 1.000 / 0.00 | 1.000 / 0.00 | 1.000 / 0.00 | 1.000 / 0.00 | 1.000 / 0.00 |
| pooled, hidden | 0.000 / 11.65 | 0.000 / 7.91 | 0.000 / 6.00 | 0.000 / 5.63 | 0.000 / 5.10 | 0.000 / 4.63 | 0.000 / 3.87 | 0.000 / 3.00* |
| regime, hidden | 0.433 / 0.67 | 0.900 / 0.10 | 1.000 / 0.00* | 1.000 / 0.00 | 1.000 / 0.00 | 1.000 / 0.00 | 1.000 / 0.00 | 1.000 / 0.00 |

Share of subsamples where the exact minimum is unique and is the published graph / mean structural Hamming distance of the minimisers, [k failed] the failures; * marks the chosen c.
The headline is the total price of an edge declared in advance, c = 2 times the BIC price ln(m)/2. Beside it, the c chosen for each method on the tuning subsamples of its cell: other draws of rows from the same recordings, which share most rows with the evaluation subsamples, so the chosen c is not held out and its share on the evaluation subsamples is optimistic. The rule: the largest share of right answers (the exact minimum is unique and is the published graph), then the smallest mean structural Hamming distance to the published graph, then plain BIC (c = 1), then the smaller c; a failure counts as wrong at the largest distance, and a c at which the method failed on every tuning subsample cannot be chosen; the rule that tunes the literature baselines (baselines.best_setting).

### Family IV, colours: 6 variables, colours (6 regimes), 300/100 rows: the exact minimum is unique and is the published graph, at every total price c of an edge (100 subsamples)

| likelihood | c = 1 | c = 2 | c = 3 | c = 4 | c = 5 | c = 7 | c = 9 | c = 13 | W, c = 1 |
|---|---|---|---|---|---|---|---|---|---|
| observational | 0.580 | 0.740 | 0.720* | 0.520 | 0.290 | 0.020 | 0.000 | 0.000 | 0.800 |
| pooled | 0.130 | 0.530 | 0.760 | 0.830 | 0.940 | 0.990* | 1.000 | 1.000 | 0.540 |
| regime | 0.110 | 0.510 | 0.740 | 0.890 | 0.970 | 0.990* | 1.000 | 1.000 | 0.480 |
| pooled, hidden | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.030* | 0.000 |
| regime, hidden | 0.090 | 0.500 | 0.770 | 0.890 | 0.970 | 0.990* | 1.000 | 1.000 | 0.470 |

Share of subsamples, a failure counting as wrong, [k failed] the failures; * marks the c chosen on the tuning subsamples, other draws from the same recordings. c = 1 is the likelihood as it is (plain BIC), c = 2 the price declared in advance, that of the “+ 2γ” criteria of part 1, and the column W the likelihood with the stability term at c = 1; the columns that are criteria of part 1 repeat it, as checked on every subsample.
The subsamples of a cell are drawn from one recording of each experiment and overlap, so they are not independent: their spread says little about another recording of the tunnel.

### Family IV, colours: 6 variables, colours (6 regimes), 300/100 rows: the tuning subsamples (30)

| likelihood | c = 1 | c = 2 | c = 3 | c = 4 | c = 5 | c = 7 | c = 9 | c = 13 |
|---|---|---|---|---|---|---|---|---|
| observational | 0.467 / 2.58 | 0.767 / 1.60 | 0.833 / 2.00* | 0.600 / 3.49 | 0.300 / 5.35 | 0.033 / 6.17 | 0.000 / 5.69 | 0.000 / 5.33 |
| pooled | 0.133 / 0.97 | 0.433 / 0.57 | 0.800 / 0.20 | 0.833 / 0.17 | 0.967 / 0.03 | 1.000 / 0.00* | 1.000 / 0.00 | 1.000 / 0.00 |
| regime | 0.033 / 1.10 | 0.400 / 0.60 | 0.767 / 0.23 | 0.900 / 0.10 | 0.967 / 0.03 | 1.000 / 0.00* | 1.000 / 0.00 | 1.000 / 0.00 |
| pooled, hidden | 0.000 / 9.79 | 0.000 / 9.24 | 0.000 / 9.02 | 0.000 / 9.02 | 0.000 / 8.82 | 0.000 / 8.46 | 0.000 / 8.31 | 0.033 / 8.27* |
| regime, hidden | 0.033 / 1.20 | 0.400 / 0.60 | 0.767 / 0.23 | 0.900 / 0.10 | 0.967 / 0.03 | 1.000 / 0.00* | 1.000 / 0.00 | 1.000 / 0.00 |

Share of subsamples where the exact minimum is unique and is the published graph / mean structural Hamming distance of the minimisers, [k failed] the failures; * marks the chosen c.
The headline is the total price of an edge declared in advance, c = 2 times the BIC price ln(m)/2. Beside it, the c chosen for each method on the tuning subsamples of its cell: other draws of rows from the same recordings, which share most rows with the evaluation subsamples, so the chosen c is not held out and its share on the evaluation subsamples is optimistic. The rule: the largest share of right answers (the exact minimum is unique and is the published graph), then the smallest mean structural Hamming distance to the published graph, then plain BIC (c = 1), then the smaller c; a failure counts as wrong at the largest distance, and a c at which the method failed on every tuning subsample cannot be chosen; the rule that tunes the literature baselines (baselines.best_setting).

### Family IV, large: 6 variables, colours and sensor parameters (21 regimes), 2000/500 rows: the exact minimum is unique and is the published graph, at every total price c of an edge (100 subsamples)

| likelihood | c = 1 | c = 2 | c = 3 | c = 4 | c = 5 | c = 7 | c = 9 | c = 13 | W, c = 1 |
|---|---|---|---|---|---|---|---|---|---|
| observational | 0.220 | 0.680 | 0.940 | 0.990* | 0.990 | 0.990 | 0.990 | 0.990 | 0.560 |
| pooled | 0.000 | 0.070 | 0.390 | 0.930 | 1.000 | 1.000* | 1.000 | 1.000 | 0.110 |
| regime | 0.000 | 0.050 | 0.360 | 0.890 | 0.980 | 1.000* | 1.000 | 1.000 | 0.080 |
| pooled, hidden | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000* | 0.000 | 0.000 |
| regime, hidden | 0.000 | 0.060 | 0.470 | 0.890 | 0.980 | 1.000* | 1.000 | 1.000 | 0.060 |

Share of subsamples, a failure counting as wrong, [k failed] the failures; * marks the c chosen on the tuning subsamples, other draws from the same recordings. c = 1 is the likelihood as it is (plain BIC), c = 2 the price declared in advance, that of the “+ 2γ” criteria of part 1, and the column W the likelihood with the stability term at c = 1; the columns that are criteria of part 1 repeat it, as checked on every subsample.
The subsamples of a cell are drawn from one recording of each experiment and overlap, so they are not independent: their spread says little about another recording of the tunnel.

### Family IV, large: 6 variables, colours and sensor parameters (21 regimes), 2000/500 rows: the tuning subsamples (30)

| likelihood | c = 1 | c = 2 | c = 3 | c = 4 | c = 5 | c = 7 | c = 9 | c = 13 |
|---|---|---|---|---|---|---|---|---|
| observational | 0.300 / 1.27 | 0.767 / 0.57 | 0.933 / 0.40 | 1.000 / 0.00* | 1.000 / 0.00 | 1.000 / 0.00 | 1.000 / 0.00 | 1.000 / 0.00 |
| pooled | 0.000 / 2.30 | 0.067 / 1.63 | 0.367 / 0.87 | 0.800 / 0.20 | 0.967 / 0.03 | 1.000 / 0.00* | 1.000 / 0.00 | 1.000 / 0.00 |
| regime | 0.000 / 2.07 | 0.067 / 1.67 | 0.367 / 0.97 | 0.733 / 0.30 | 0.967 / 0.03 | 1.000 / 0.00* | 1.000 / 0.00 | 1.000 / 0.00 |
| pooled, hidden | 0.000 / 12.87 | 0.000 / 12.20 | 0.000 / 11.72 | 0.000 / 10.74 | 0.000 / 10.69 | 0.000 / 6.88 | 0.000 / 6.00* | 0.000 / 6.00 |
| regime, hidden | 0.000 / 2.03 | 0.033 / 1.63 | 0.467 / 0.63 | 0.767 / 0.23 | 0.933 / 0.07 | 1.000 / 0.00* | 1.000 / 0.00 | 1.000 / 0.00 |

Share of subsamples where the exact minimum is unique and is the published graph / mean structural Hamming distance of the minimisers, [k failed] the failures; * marks the chosen c.
The headline is the total price of an edge declared in advance, c = 2 times the BIC price ln(m)/2. Beside it, the c chosen for each method on the tuning subsamples of its cell: other draws of rows from the same recordings, which share most rows with the evaluation subsamples, so the chosen c is not held out and its share on the evaluation subsamples is optimistic. The rule: the largest share of right answers (the exact minimum is unique and is the published graph), then the smallest mean structural Hamming distance to the published graph, then plain BIC (c = 1), then the smaller c; a failure counts as wrong at the largest distance, and a c at which the method failed on every tuning subsample cannot be chosen; the rule that tunes the literature baselines (baselines.best_setting).

### Family IV, channels: 8 variables, colours and sensor parameters (29 regimes), 300/100 rows: the exact minimum is unique and is the published graph, at every total price c of an edge (100 subsamples)

| likelihood | c = 1 | c = 2 | c = 3 | c = 4 | c = 5 | c = 7 | c = 9 | c = 13 | W, c = 1 |
|---|---|---|---|---|---|---|---|---|---|
| observational | 0.000 | 0.000* | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| pooled | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000* | 0.000 | 0.000 | 0.000 |
| regime | 0.000 | 0.000 | 0.000 | 0.000* | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| pooled, hidden | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000* | 0.000 | 0.000 |
| regime, hidden | 0.000 | 0.000 | 0.000* | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |

Share of subsamples, a failure counting as wrong, [k failed] the failures; * marks the c chosen on the tuning subsamples, other draws from the same recordings. c = 1 is the likelihood as it is (plain BIC), c = 2 the price declared in advance, that of the “+ 2γ” criteria of part 1, and the column W the likelihood with the stability term at c = 1; the columns that are criteria of part 1 repeat it, as checked on every subsample.
The subsamples of a cell are drawn from one recording of each experiment and overlap, so they are not independent: their spread says little about another recording of the tunnel.

### Family IV, channels: 8 variables, colours and sensor parameters (29 regimes), 300/100 rows: the tuning subsamples (30)

| likelihood | c = 1 | c = 2 | c = 3 | c = 4 | c = 5 | c = 7 | c = 9 | c = 13 |
|---|---|---|---|---|---|---|---|---|
| observational | 0.000 / 5.92 | 0.000 / 5.63* | 0.000 / 7.73 | 0.000 / 9.91 | 0.000 / 10.51 | 0.000 / 10.51 | 0.000 / 9.94 | 0.000 / 10.20 |
| pooled | 0.000 / 6.07 | 0.000 / 3.63 | 0.000 / 2.33 | 0.000 / 2.13 | 0.000 / 2.03 | 0.000 / 2.00* | 0.000 / 2.00 | 0.000 / 2.00 |
| regime | 0.000 / 3.60 | 0.000 / 2.40 | 0.000 / 2.07 | 0.000 / 2.00* | 0.000 / 2.00 | 0.000 / 2.00 | 0.000 / 2.13 | 0.000 / 2.63 |
| pooled, hidden | 0.000 / 16.62 | 0.000 / 15.99 | 0.000 / 12.87 | 0.000 / 9.17 | 0.000 / 6.43 | 0.000 / 3.50 | 0.000 / 3.00* | 0.000 / 3.00 |
| regime, hidden | 0.000 / 3.70 | 0.000 / 2.27 | 0.000 / 2.00* | 0.000 / 2.00 | 0.000 / 2.00 | 0.000 / 2.00 | 0.000 / 2.13 | 0.000 / 2.67 |

Share of subsamples where the exact minimum is unique and is the published graph / mean structural Hamming distance of the minimisers, [k failed] the failures; * marks the chosen c.
The headline is the total price of an edge declared in advance, c = 2 times the BIC price ln(m)/2. Beside it, the c chosen for each method on the tuning subsamples of its cell: other draws of rows from the same recordings, which share most rows with the evaluation subsamples, so the chosen c is not held out and its share on the evaluation subsamples is optimistic. The rule: the largest share of right answers (the exact minimum is unique and is the published graph), then the smallest mean structural Hamming distance to the published graph, then plain BIC (c = 1), then the smaller c; a failure counts as wrong at the largest distance, and a c at which the method failed on every tuning subsample cannot be chosen; the rule that tunes the literature baselines (baselines.best_setting).

### Family IV: the price of an edge declared in advance, and the price chosen on the tuning subsamples

| cell | likelihood | right at c = 2, declared in advance | right at c = 1, plain BIC | c chosen on other subsamples of the same recording | right at that c, on those subsamples | right at that c, evaluation subsamples (sharing rows with those) | W, c = 1 |
|---|---|---|---|---|---|---|---|
| main | observational | 0.730 | 0.565 | 3 | 0.833 | 0.690 | 0.855 |
| main | pooled | 0.915 | 0.535 | 3 | 1.000 | 0.985 | 0.965 |
| main | regime | 0.910 | 0.490 | 3 | 1.000 | 0.985 | 0.960 |
| main | pooled, hidden | 0.000 | 0.000 | 13 | 0.000 | 0.000 | 0.000 |
| main | regime, hidden | 0.935 | 0.485 | 3 | 1.000 | 0.985 | 0.970 |
| colours | observational | 0.740 | 0.580 | 3 | 0.833 | 0.720 | 0.800 |
| colours | pooled | 0.530 | 0.130 | 7 | 1.000 | 0.990 | 0.540 |
| colours | regime | 0.510 | 0.110 | 7 | 1.000 | 0.990 | 0.480 |
| colours | pooled, hidden | 0.000 | 0.000 | 13 | 0.033 | 0.030 | 0.000 |
| colours | regime, hidden | 0.500 | 0.090 | 7 | 1.000 | 0.990 | 0.470 |
| large | observational | 0.680 | 0.220 | 4 | 1.000 | 0.990 | 0.560 |
| large | pooled | 0.070 | 0.000 | 7 | 1.000 | 1.000 | 0.110 |
| large | regime | 0.050 | 0.000 | 7 | 1.000 | 1.000 | 0.080 |
| large | pooled, hidden | 0.000 | 0.000 | 9 | 0.000 | 0.000 | 0.000 |
| large | regime, hidden | 0.060 | 0.000 | 7 | 1.000 | 1.000 | 0.060 |
| channels | observational | 0.000 | 0.000 | 2 | 0.000 | 0.000 | 0.000 |
| channels | pooled | 0.000 | 0.000 | 7 | 0.000 | 0.000 | 0.000 |
| channels | regime | 0.000 | 0.000 | 4 | 0.000 | 0.000 | 0.000 |
| channels | pooled, hidden | 0.000 | 0.000 | 9 | 0.000 | 0.000 | 0.000 |
| channels | regime, hidden | 0.000 | 0.000 | 3 | 0.000 | 0.000 | 0.000 |

The headline is the total price of an edge declared in advance, c = 2 times the BIC price ln(m)/2. Beside it, the c chosen for each method on the tuning subsamples of its cell: other draws of rows from the same recordings, which share most rows with the evaluation subsamples, so the chosen c is not held out and its share on the evaluation subsamples is optimistic. The rule: the largest share of right answers (the exact minimum is unique and is the published graph), then the smallest mean structural Hamming distance to the published graph, then plain BIC (c = 1), then the smaller c; a failure counts as wrong at the largest distance, and a c at which the method failed on every tuning subsample cannot be chosen; the rule that tunes the literature baselines (baselines.best_setting).
A share of successes counts a failed run as no success, [k failed] the failed runs; a subsample that could not be drawn is a failed run of every method. Other cells are over the runs that finished, [k] their number when it is smaller.
The subsamples of a cell are drawn from one recording of each experiment and overlap, so they are not independent: their spread says little about another recording of the tunnel.

### Family IV prices, main, tuning: failures (cause, count)

| variant | cause | count |
|---|---|---|
| none |  | 0 |

### Family IV prices, main, evaluation: failures (cause, count)

| variant | cause | count |
|---|---|---|
| none |  | 0 |

### Family IV prices, colours, tuning: failures (cause, count)

| variant | cause | count |
|---|---|---|
| none |  | 0 |

### Family IV prices, colours, evaluation: failures (cause, count)

| variant | cause | count |
|---|---|---|
| none |  | 0 |

### Family IV prices, large, tuning: failures (cause, count)

| variant | cause | count |
|---|---|---|
| none |  | 0 |

### Family IV prices, large, evaluation: failures (cause, count)

| variant | cause | count |
|---|---|---|
| none |  | 0 |

### Family IV prices, channels, tuning: failures (cause, count)

| variant | cause | count |
|---|---|---|
| none |  | 0 |

### Family IV prices, channels, evaluation: failures (cause, count)

| variant | cause | count |
|---|---|---|
| none |  | 0 |

### Family IV: what an experiment changes in its target, the shift of the mean and the ratio of the standard deviation to the reference, smallest / median / largest over the experiments of a kind

| cell | kind of experiment | experiments | targets | (mean − reference mean) / reference sd | sd / reference sd |
|---|---|---|---|---|---|
| main | colour | 6 | red, green, blue | 3.42 / 5.16 / 6.85 | 0.97 / 0.99 / 1.00 |
| main | sensor parameter | 15 | current, ir_1, ir_2 | -1.93 / -1.08 / 40.16 | 0.14 / 0.50 / 4.56 |
| colours | colour | 6 | red, green, blue | 3.42 / 5.15 / 6.89 | 0.98 / 0.99 / 1.00 |
| large | colour | 6 | red, green, blue | 3.42 / 5.16 / 6.85 | 0.97 / 0.99 / 1.00 |
| large | sensor parameter | 15 | current, ir_1, ir_2 | -1.94 / -1.09 / 40.22 | 0.13 / 0.50 / 4.55 |
| channels | colour | 6 | red, green, blue | 3.42 / 5.15 / 6.89 | 0.98 / 0.99 / 1.00 |
| channels | sensor parameter | 23 | current, ir_1, vis_1, ir_2, vis_2 | -1.93 / -1.25 / 40.23 | 0.13 / 0.40 / 4.55 |

Per experiment, the mean over the subsamples of the shift of the target's mean from its mean in the reference, in standard deviations of the reference, and of the ratio of the target's standard deviation to the one in the reference (n − 1 in the denominator); then the smallest, the median and the largest over the experiments of the kind. The target of an experiment on a colour is that colour, of an experiment on a sensor parameter the sensor that the parameter acts on. The moments are those of the rows of each subsample standardised by the reference, every regime centred and scaled by the mean and the standard deviation of the reference rows of the subsample, before the own shift of a regime is removed: the shared shift reads these rows, the own shift reads them with every regime centred by its own mean.
Cells: main: 6 variables, colours and sensor parameters (21 regimes), 300/100 rows; colours: 6 variables, colours (6 regimes), 300/100 rows; large: 6 variables, colours and sensor parameters (21 regimes), 2000/500 rows; channels: 8 variables, colours and sensor parameters (29 regimes), 300/100 rows. The regimes that a label counts are the experiments of each cell (21, 6, 21, 29); with the reference regime every fit holds one more (22, 7, 22, 30). A subsample that could not be drawn is left out, [k] the number drawn when it is smaller.
The subsamples of a cell are drawn from one recording of each experiment and overlap, so they are not independent: their spread says little about another recording of the tunnel.

### Family IV: the exact minimum of the regime likelihood with the targets hidden is unique and is the published graph, shared and own shift of each regime, at every total price c of an edge

| cell | shift | c = 1 | c = 2 | c = 3 | c = 4 | c = 5 | c = 7 | c = 9 | c = 13 |
|---|---|---|---|---|---|---|---|---|---|
| main | shared: one intercept per node | 0.485 / 0.68 | 0.935 / 0.07 | 0.985 / 0.01 | 1.000 / 0.00 | 1.000 / 0.00 | 1.000 / 0.00 | 1.000 / 0.00 | 1.000 / 0.00 |
| main | own: an intercept per regime | 0.000 / 6.95 | 0.000 / 6.26 | 0.000 / 6.08 | 0.000 / 6.01 | 0.000 / 6.00 | 0.000 / 5.87 | 0.000 / 5.54 | 0.000 / 5.05 |
| colours | shared: one intercept per node | 0.090 / 1.15 | 0.500 / 0.51 | 0.770 / 0.23 | 0.890 / 0.11 | 0.970 / 0.03 | 0.990 / 0.01 | 1.000 / 0.00 | 1.000 / 0.00 |
| colours | own: an intercept per regime | 0.200 / 2.19 | 0.610 / 0.48 | 0.840 / 0.16 | 0.970 / 0.03 | 0.980 / 0.02 | 0.970 / 0.07 | 0.920 / 0.26 | 0.430 / 2.08 |
| large | shared: one intercept per node | 0.000 / 2.02 | 0.060 / 1.53 | 0.470 / 0.62 | 0.890 / 0.11 | 0.980 / 0.02 | 1.000 / 0.00 | 1.000 / 0.00 | 1.000 / 0.00 |
| large | own: an intercept per regime | 0.000 / 8.40 | 0.000 / 7.47 | 0.000 / 6.93 | 0.000 / 6.63 | 0.000 / 6.43 | 0.000 / 6.08 | 0.000 / 6.00 | 0.000 / 6.00 |
| channels | shared: one intercept per node | 0.000 / 3.61 | 0.000 / 2.29 | 0.000 / 2.03 | 0.000 / 2.00 | 0.000 / 2.00 | 0.000 / 2.07 | 0.000 / 2.20 | 0.000 / 2.78 |
| channels | own: an intercept per regime | 0.000 / 11.89 | 0.000 / 10.59 | 0.000 / 10.33 | 0.000 / 10.25 | 0.000 / 10.24 | 0.000 / 10.17 | 0.000 / 10.24 | 0.000 / 10.25 |

Share of subsamples / mean structural Hamming distance between the minimisers and the published graph (a mean over the minimisers of a subsample, then over the subsamples that finished); c = 1 is plain BIC, c = 2 the price declared in advance.
The regime likelihood with the targets hidden: a noise variance per regime and coefficients that the regimes share; no regime is said to act on any node, so every regime enters the fit of every node. Shared shift: one intercept per node for all regimes, the criterion “regime, hidden” of part 4. Own shift: an intercept per regime, the same score on the rows with every regime centred by its own mean, the likelihood of GnIES with every variable declared intervened. c multiplies the BIC price of an edge, ln(N)/2 with N all rows of the subsample.
On every subsample of main, colours, large, channels, paired with part 4 by number and digest, the shared shift repeats the column “regime ×c, hidden” of part 4 at each c of its grid (c = 1, 2, 3, 4, 5, 7, 9, 13), as checked before these tables: the same failure flag, the same bytes of each of the 15 measures that both store (the exact minimum and J(truth) among them; a missing value only in a run that both mark failed) and the same first minimiser.
Cells: main: 6 variables, colours and sensor parameters (21 regimes), 300/100 rows, 200 subsamples; colours: 6 variables, colours (6 regimes), 300/100 rows, 100 subsamples; large: 6 variables, colours and sensor parameters (21 regimes), 2000/500 rows, 100 subsamples; channels: 8 variables, colours and sensor parameters (29 regimes), 300/100 rows, 100 subsamples.
A share of successes counts a failed run as no success, [k failed] the failed runs; a subsample that could not be drawn is a failed run of every method. Other cells are over the runs that finished, [k] their number when it is smaller.
The subsamples of a cell are drawn from one recording of each experiment and overlap, so they are not independent: their spread says little about another recording of the tunnel.

### Family IV: the shared against the own shift of each regime, regime likelihood with the targets hidden, at c = 1 (plain BIC) and c = 2 (declared in advance)

| cell | c | unique minimum = published graph, shared : own | shared: colour part right | shared: sensor–sensor edges | shared: J(truth) − min J, mean / median | shared: edges | own: colour part right | own: sensor–sensor edges | own: J(truth) − min J, mean / median | own: edges |
|---|---|---|---|---|---|---|---|---|---|---|
| main | 1 | 97:0 | 0.980 | 0.66 | 1.24 / 0.19 | 9.68 | 0.000 | 0.94 | 492.08 / 491.72 | 12.95 |
| main | 2 | 187:0 | 1.000 | 0.07 | 0.15 / 0.00 | 9.07 | 0.000 | 0.26 | 478.33 / 478.28 | 12.26 |
| colours | 1 | 2:13 | 0.840 | 0.96 | 4.94 / 3.70 | 10.15 | 0.800 | 0.86 | 3.74 / 3.42 | 10.24 |
| colours | 2 | 1:12 | 0.990 | 0.50 | 2.27 / 0.05 | 9.51 | 0.990 | 0.39 | 1.31 / 0.00 | 9.41 |
| large | 1 | 0:0 | 1.000 | 2.02 | 16.07 / 16.23 | 11.02 | 0.000 | 2.40 | 2462.63 / 2461.99 | 14.40 |
| large | 2 | 6:0 | 1.000 | 1.53 | 7.32 / 7.51 | 10.53 | 0.000 | 1.47 | 2439.12 / 2438.24 | 13.47 |
| channels | 1 | 0:0 | 0.960 | 3.57 | 627.29 / 629.85 | 18.61 | 0.000 | 3.70 | 1735.40 / 1738.33 | 21.70 |
| channels | 2 | 0:0 | 1.000 | 2.29 | 616.08 / 619.83 | 17.29 | 0.000 | 2.49 | 1711.39 / 1712.19 | 20.49 |

Discordant counts: subsamples where only the shared shift has the published graph as its unique exact minimum : where only the own shift has, a subsample paired with itself, a failure counting as wrong; no p-value, since the subsamples of one recording are not independent. The colour part is right when every edge with an end at a colour is as in the published graph, which has no edge between two sensors; structural measures are means over the minimisers of a subsample, then over the subsamples. The price of J is the one of its row.
The regime likelihood with the targets hidden: a noise variance per regime and coefficients that the regimes share; no regime is said to act on any node, so every regime enters the fit of every node. Shared shift: one intercept per node for all regimes, the criterion “regime, hidden” of part 4. Own shift: an intercept per regime, the same score on the rows with every regime centred by its own mean, the likelihood of GnIES with every variable declared intervened. c multiplies the BIC price of an edge, ln(N)/2 with N all rows of the subsample.
On every subsample of main, colours, large, channels, paired with part 4 by number and digest, the shared shift repeats the column “regime ×c, hidden” of part 4 at each c of its grid (c = 1, 2, 3, 4, 5, 7, 9, 13), as checked before these tables: the same failure flag, the same bytes of each of the 15 measures that both store (the exact minimum and J(truth) among them; a missing value only in a run that both mark failed) and the same first minimiser.
A share of successes counts a failed run as no success, [k failed] the failed runs; a subsample that could not be drawn is a failed run of every method. Other cells are over the runs that finished, [k] their number when it is smaller.
The subsamples of a cell are drawn from one recording of each experiment and overlap, so they are not independent: their spread says little about another recording of the tunnel.

### Family IV chambers_shift_main: failures (cause, count)

| variant | cause | count |
|---|---|---|
| none |  | 0 |

### Family IV chambers_shift_colours: failures (cause, count)

| variant | cause | count |
|---|---|---|
| none |  | 0 |

### Family IV chambers_shift_large: failures (cause, count)

| variant | cause | count |
|---|---|---|
| none |  | 0 |

### Family IV chambers_shift_channels: failures (cause, count)

| variant | cause | count |
|---|---|---|
| none |  | 0 |
