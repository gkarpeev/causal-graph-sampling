### family IV, light tunnel: (a) the answer is the true DAG (share of datasets)

| method | main | colours | large | channels |
|---|---|---|---|---|
| PC, regime 0, α=0.05 (default) | 0.000 | 0.000 | 0.000 | 0.000 |
| PC, all rows, α=0.05 (default) | 0.000 | 0.000 | 0.000 | 0.000 |
| GES, regime 0, BIC (default) | 0.490 | 0.510 | 0.220 | 0.000 |
| GES, regime 0, 2×BIC (declared in advance) | 0.205 | 0.160 | 0.680 | 0.000 |
| GES, all rows, BIC (default) | 0.000 | 0.000 | 0.000 | 0.000 |
| GES, all rows, 2×BIC (declared in advance) | 0.000 | 0.000 | 0.000 | 0.000 |
| NOTEARS, regime 0, λ1=0.1, w=0.3 (default) | 0.000 | 0.000 | 0.000 | 0.000 |
| NOTEARS, all rows, λ1=0.1, w=0.3 (default) | 0.000 | 0.000 | 0.000 | 0.000 |
| GIES, known targets, BIC (default) | 0.305 | 0.300 | 0.000 | 0.000 |
| GIES, known targets, 2×BIC (declared in advance) | 0.680 | 0.670 | 0.020 | 0.000 |
| IGSP, known targets, α=1/n, α_inv=0.05 (default) | 0.275 | 0.260 | 0.520 | 0.000 |
| UT-IGSP, regimes, targets withheld, α=1/n, α_inv=0.05 (default) | 0.275 | 0.250 | 0.550 | 0.000 |
| GnIES, regimes, targets withheld, BIC (default) | 0.000 | 0.250 | 0.000 | 0.000 |
| GnIES, regimes, targets withheld, 2×BIC (declared in advance) | 0.000 | 0.640 | 0.000 | 0.000 |
| GnIES, all variables declared intervened, regimes, targets withheld, BIC (default) | 0.000 | 0.080 | 0.000 | 0.000 |
| GnIES, all variables declared intervened, regimes, targets withheld, 2×BIC (declared in advance) | 0.000 | 0.160 | 0.000 | 0.000 |
| criterion observational: the truth is the unique minimiser | 0.565 | 0.580 | 0.220 | 0.000 |
| criterion pooled: the truth is the unique minimiser | 0.535 | 0.130 | 0.000 | 0.000 |
| criterion pooled + 2γ: the truth is the unique minimiser | 0.915 | 0.530 | 0.070 | 0.000 |
| criterion pooled + W: the truth is the unique minimiser | 0.965 | 0.540 | 0.110 | 0.000 |
| criterion regime: the truth is the unique minimiser | 0.490 | 0.110 | 0.000 | 0.000 |
| criterion regime + 2γ: the truth is the unique minimiser | 0.910 | 0.510 | 0.050 | 0.000 |
| criterion regime + W: the truth is the unique minimiser | 0.960 | 0.480 | 0.080 | 0.000 |
| criterion pooled, hidden: the truth is the unique minimiser | 0.000 | 0.000 | 0.000 | 0.000 |
| criterion pooled + W, hidden: the truth is the unique minimiser | 0.000 | 0.000 | 0.000 | 0.000 |
| criterion regime, hidden: the truth is the unique minimiser | 0.485 | 0.090 | 0.000 | 0.000 |
| criterion regime + 2γ, hidden: the truth is the unique minimiser | 0.935 | 0.500 | 0.060 | 0.000 |
| criterion regime + W, hidden: the truth is the unique minimiser | 0.970 | 0.470 | 0.060 | 0.000 |

'—': the method does not take this design (the targets are hidden).
The answer of a method is the class it stands for under its own notion of equivalence and its own targets, given or estimated (a DAG of IGSP or UT-IGSP stands for its class); NOTEARS, which has no notion of equivalence, answers its DAG. The answer counts only when it has no undirected edge and equals the truth.
A share of successes counts a failure or timeout as no success, [k failed] their number. Other cells are means over the runs that finished, [k] their number when it is smaller.
The headline settings are not tuned on these data: every method runs with its published setting, and each method with a BIC price also with 2×BIC, a second setting declared before the run. Only the price of an edge chosen for a method is tuned, on the tuning subsamples of its cell, which share rows with the evaluation subsamples; it stands in the columns and tables of the chosen price alone.
The subsamples of a cell are drawn from one recording, so they overlap and are not independent.
In every cell the class of the published graph is the graph itself, whatever the notion of equivalence: each edge from a colour to a sensor is in a v-structure. A distance to the class of the truth is a distance to the published graph.
Columns: main: 6 variables, colours and sensor parameters (21 regimes), 300/100 rows, 200 datasets; colours: 6 variables, colours (6 regimes), 300/100 rows, 100 datasets; large: 6 variables, colours and sensor parameters (21 regimes), 2000/500 rows, 100 datasets; channels: 8 variables, colours and sensor parameters (29 regimes), 300/100 rows, 100 datasets. Criteria: the stored parts chambers_main, chambers_colours, chambers_large, chambers_channels, paired with these datasets by number and digest; the Hamming distance of a criterion is between DAGs, its mean over the minimisers.

### family IV, light tunnel: (a) structural Hamming distance between the answer and the true DAG, mean

| method | main | colours | large | channels |
|---|---|---|---|---|
| PC, regime 0, α=0.05 (default) | 9.71 | 9.58 | 6.51 | 16.74 |
| PC, all rows, α=0.05 (default) | 9.73 | 12.56 | 15.00 | 19.22 |
| GES, regime 0, BIC (default) | 1.06 | 1.02 | 1.08 | 6.77 |
| GES, regime 0, 2×BIC (declared in advance) | 2.44 | 2.60 | 0.32 | 8.37 |
| GES, all rows, BIC (default) | 7.36 | 10.78 | 13.88 | 11.02 |
| GES, all rows, 2×BIC (declared in advance) | 6.07 | 10.46 | 11.93 | 9.10 |
| NOTEARS, regime 0, λ1=0.1, w=0.3 (default) | 11.64 | 11.64 | 11.10 | 20.55 |
| NOTEARS, all rows, λ1=0.1, w=0.3 (default) | 11.40 | 14.00 | 11.28 | 21.00 |
| GIES, known targets, BIC (default) | 2.25 | 0.79 | 2.37 | 10.82 |
| GIES, known targets, 2×BIC (declared in advance) | 1.79 | 0.33 | 1.65 | 10.21 |
| IGSP, known targets, α=1/n, α_inv=0.05 (default) | 1.07 | 1.19 | 0.69 | 4.59 |
| UT-IGSP, regimes, targets withheld, α=1/n, α_inv=0.05 (default) | 1.11 | 1.27 | 0.55 | 4.83 |
| GnIES, regimes, targets withheld, BIC (default) | 8.64 | 3.13 | 9.20 | 15.33 |
| GnIES, regimes, targets withheld, 2×BIC (declared in advance) | 9.09 | 0.50 | 8.54 | 13.43 |
| GnIES, all variables declared intervened, regimes, targets withheld, BIC (default) | 10.39 | 11.10 | 11.97 | 20.20 |
| GnIES, all variables declared intervened, regimes, targets withheld, 2×BIC (declared in advance) | 10.04 | 11.06 | 11.37 | 19.35 |
| criterion observational: minimisers | 1.84 | 1.75 | 1.15 | 7.43 |
| criterion pooled: minimisers | 0.67 | 0.95 | 2.24 | 5.89 |
| criterion pooled + 2γ: minimisers | 0.11 | 0.48 | 1.65 | 3.53 |
| criterion pooled + W: minimisers | 0.05 | 0.47 | 1.55 | 3.43 |
| criterion regime: minimisers | 0.77 | 1.01 | 2.05 | 3.97 |
| criterion regime + 2γ: minimisers | 0.11 | 0.50 | 1.70 | 2.40 |
| criterion regime + W: minimisers | 0.05 | 0.53 | 1.63 | 2.29 |
| criterion pooled, hidden: minimisers | 11.15 | 10.24 | 12.95 | 16.33 |
| criterion pooled + W, hidden: minimisers | 9.20 | 8.85 | 11.07 | 16.71 |
| criterion regime, hidden: minimisers | 0.68 | 1.15 | 2.02 | 3.61 |
| criterion regime + 2γ, hidden: minimisers | 0.07 | 0.51 | 1.53 | 2.29 |
| criterion regime + W, hidden: minimisers | 0.04 | 0.55 | 1.56 | 2.23 |

Zero exactly when the answer is the true DAG; an undirected edge of the answer counts as one difference.
A share of successes counts a failure or timeout as no success, [k failed] their number. Other cells are means over the runs that finished, [k] their number when it is smaller.
The headline settings are not tuned on these data: every method runs with its published setting, and each method with a BIC price also with 2×BIC, a second setting declared before the run. Only the price of an edge chosen for a method is tuned, on the tuning subsamples of its cell, which share rows with the evaluation subsamples; it stands in the columns and tables of the chosen price alone.
The subsamples of a cell are drawn from one recording, so they overlap and are not independent.
In every cell the class of the published graph is the graph itself, whatever the notion of equivalence: each edge from a colour to a sensor is in a v-structure. A distance to the class of the truth is a distance to the published graph.
Columns: main: 6 variables, colours and sensor parameters (21 regimes), 300/100 rows, 200 datasets; colours: 6 variables, colours (6 regimes), 300/100 rows, 100 datasets; large: 6 variables, colours and sensor parameters (21 regimes), 2000/500 rows, 100 datasets; channels: 8 variables, colours and sensor parameters (29 regimes), 300/100 rows, 100 datasets. Criteria: the stored parts chambers_main, chambers_colours, chambers_large, chambers_channels, paired with these datasets by number and digest; the Hamming distance of a criterion is between DAGs, its mean over the minimisers.

### family IV, light tunnel: the returned DAG as it is equals the truth (share; methods that return one member of a class)

| method | main | colours | large | channels |
|---|---|---|---|---|
| IGSP, known targets, α=1/n, α_inv=0.05 (default) | 0.275 | 0.260 | 0.520 | 0.000 |
| UT-IGSP, regimes, targets withheld, α=1/n, α_inv=0.05 (default) | 0.275 | 0.250 | 0.550 | 0.000 |

Credits a returned DAG that happens to be the truth even when its class has undirected edges; the comparisons use (a).
A share of successes counts a failure or timeout as no success, [k failed] their number. Other cells are means over the runs that finished, [k] their number when it is smaller.
The headline settings are not tuned on these data: every method runs with its published setting, and each method with a BIC price also with 2×BIC, a second setting declared before the run. Only the price of an edge chosen for a method is tuned, on the tuning subsamples of its cell, which share rows with the evaluation subsamples; it stands in the columns and tables of the chosen price alone.
The subsamples of a cell are drawn from one recording, so they overlap and are not independent.
In every cell the class of the published graph is the graph itself, whatever the notion of equivalence: each edge from a colour to a sensor is in a v-structure. A distance to the class of the truth is a distance to the published graph.
Columns: main: 6 variables, colours and sensor parameters (21 regimes), 300/100 rows, 200 datasets; colours: 6 variables, colours (6 regimes), 300/100 rows, 100 datasets; large: 6 variables, colours and sensor parameters (21 regimes), 2000/500 rows, 100 datasets; channels: 8 variables, colours and sensor parameters (29 regimes), 300/100 rows, 100 datasets. Criteria: the stored parts chambers_main, chambers_colours, chambers_large, chambers_channels, paired with these datasets by number and digest; the Hamming distance of a criterion is between DAGs, its mean over the minimisers.

### family IV, light tunnel: (b) the truth belongs to the returned class (share)

| method | class | main | colours | large | channels |
|---|---|---|---|---|---|
| PC, regime 0, α=0.05 (default) | Markov | 0.000 | 0.000 | 0.000 | 0.000 |
| PC, all rows, α=0.05 (default) | Markov | 0.000 | 0.000 | 0.000 | 0.000 |
| GES, regime 0, BIC (default) | Markov | 0.490 | 0.510 | 0.220 | 0.000 |
| GES, regime 0, 2×BIC (declared in advance) | Markov | 0.205 | 0.160 | 0.680 | 0.000 |
| GES, all rows, BIC (default) | Markov | 0.000 | 0.000 | 0.000 | 0.000 |
| GES, all rows, 2×BIC (declared in advance) | Markov | 0.000 | 0.000 | 0.000 | 0.000 |
| NOTEARS, regime 0, λ1=0.1, w=0.3 (default) | Markov | 0.000 | 0.000 | 0.000 | 0.000 |
| NOTEARS, all rows, λ1=0.1, w=0.3 (default) | Markov | 0.000 | 0.000 | 0.000 | 0.000 |
| GIES, known targets, BIC (default) | targets of each regime | 0.305 | 0.300 | 0.000 | 0.000 |
| GIES, known targets, 2×BIC (declared in advance) | targets of each regime | 0.680 | 0.670 | 0.020 | 0.000 |
| IGSP, known targets, α=1/n, α_inv=0.05 (default) | targets of each regime | 0.275 | 0.260 | 0.520 | 0.000 |
| UT-IGSP, regimes, targets withheld, α=1/n, α_inv=0.05 (default) | targets of each regime | 0.275 | 0.250 | 0.550 | 0.000 |
| GnIES, regimes, targets withheld, BIC (default) | intervened variables | 0.000 | 0.250 | 0.000 | 0.000 |
| GnIES, regimes, targets withheld, 2×BIC (declared in advance) | intervened variables | 0.000 | 0.640 | 0.000 | 0.000 |
| GnIES, all variables declared intervened, regimes, targets withheld, BIC (default) | intervened variables | 0.000 | 0.080 | 0.000 | 0.000 |
| GnIES, all variables declared intervened, regimes, targets withheld, 2×BIC (declared in advance) | intervened variables | 0.000 | 0.160 | 0.000 | 0.000 |

The class of a baseline is that of its notion of equivalence (the column 'class'), under the targets the method used, given or estimated.
A share of successes counts a failure or timeout as no success, [k failed] their number. Other cells are means over the runs that finished, [k] their number when it is smaller.
The headline settings are not tuned on these data: every method runs with its published setting, and each method with a BIC price also with 2×BIC, a second setting declared before the run. Only the price of an edge chosen for a method is tuned, on the tuning subsamples of its cell, which share rows with the evaluation subsamples; it stands in the columns and tables of the chosen price alone.
The subsamples of a cell are drawn from one recording, so they overlap and are not independent.
In every cell the class of the published graph is the graph itself, whatever the notion of equivalence: each edge from a colour to a sensor is in a v-structure. A distance to the class of the truth is a distance to the published graph.
Columns: main: 6 variables, colours and sensor parameters (21 regimes), 300/100 rows, 200 datasets; colours: 6 variables, colours (6 regimes), 300/100 rows, 100 datasets; large: 6 variables, colours and sensor parameters (21 regimes), 2000/500 rows, 100 datasets; channels: 8 variables, colours and sensor parameters (29 regimes), 300/100 rows, 100 datasets. Criteria: the stored parts chambers_main, chambers_colours, chambers_large, chambers_channels, paired with these datasets by number and digest; the Hamming distance of a criterion is between DAGs, its mean over the minimisers.

### family IV, light tunnel: the returned class is the class of the truth under the true targets (share)

| method | class | main | colours | large | channels |
|---|---|---|---|---|---|
| PC, regime 0, α=0.05 (default) | Markov | 0.000 | 0.000 | 0.000 | 0.000 |
| PC, all rows, α=0.05 (default) | Markov | 0.000 | 0.000 | 0.000 | 0.000 |
| GES, regime 0, BIC (default) | Markov | 0.490 | 0.510 | 0.220 | 0.000 |
| GES, regime 0, 2×BIC (declared in advance) | Markov | 0.205 | 0.160 | 0.680 | 0.000 |
| GES, all rows, BIC (default) | Markov | 0.000 | 0.000 | 0.000 | 0.000 |
| GES, all rows, 2×BIC (declared in advance) | Markov | 0.000 | 0.000 | 0.000 | 0.000 |
| NOTEARS, regime 0, λ1=0.1, w=0.3 (default) | Markov | 0.000 | 0.000 | 0.000 | 0.000 |
| NOTEARS, all rows, λ1=0.1, w=0.3 (default) | Markov | 0.000 | 0.000 | 0.000 | 0.000 |
| GIES, known targets, BIC (default) | targets of each regime | 0.305 | 0.300 | 0.000 | 0.000 |
| GIES, known targets, 2×BIC (declared in advance) | targets of each regime | 0.680 | 0.670 | 0.020 | 0.000 |
| IGSP, known targets, α=1/n, α_inv=0.05 (default) | targets of each regime | 0.275 | 0.260 | 0.520 | 0.000 |
| UT-IGSP, regimes, targets withheld, α=1/n, α_inv=0.05 (default) | targets of each regime | 0.275 | 0.250 | 0.550 | 0.000 |
| GnIES, regimes, targets withheld, BIC (default) | intervened variables | 0.000 | 0.250 | 0.000 | 0.000 |
| GnIES, regimes, targets withheld, 2×BIC (declared in advance) | intervened variables | 0.000 | 0.640 | 0.000 | 0.000 |
| GnIES, all variables declared intervened, regimes, targets withheld, BIC (default) | intervened variables | 0.000 | 0.080 | 0.000 | 0.000 |
| GnIES, all variables declared intervened, regimes, targets withheld, 2×BIC (declared in advance) | intervened variables | 0.000 | 0.160 | 0.000 | 0.000 |

Differs from (b) only for methods that estimate the targets (UT-IGSP, GnIES) or declare every variable intervened: here the class must also be the one that the true targets define.
A share of successes counts a failure or timeout as no success, [k failed] their number. Other cells are means over the runs that finished, [k] their number when it is smaller.
The headline settings are not tuned on these data: every method runs with its published setting, and each method with a BIC price also with 2×BIC, a second setting declared before the run. Only the price of an edge chosen for a method is tuned, on the tuning subsamples of its cell, which share rows with the evaluation subsamples; it stands in the columns and tables of the chosen price alone.
The subsamples of a cell are drawn from one recording, so they overlap and are not independent.
In every cell the class of the published graph is the graph itself, whatever the notion of equivalence: each edge from a colour to a sensor is in a v-structure. A distance to the class of the truth is a distance to the published graph.
Columns: main: 6 variables, colours and sensor parameters (21 regimes), 300/100 rows, 200 datasets; colours: 6 variables, colours (6 regimes), 300/100 rows, 100 datasets; large: 6 variables, colours and sensor parameters (21 regimes), 2000/500 rows, 100 datasets; channels: 8 variables, colours and sensor parameters (29 regimes), 300/100 rows, 100 datasets. Criteria: the stored parts chambers_main, chambers_colours, chambers_large, chambers_channels, paired with these datasets by number and digest; the Hamming distance of a criterion is between DAGs, its mean over the minimisers.

### family IV, light tunnel: (c) structural Hamming distance between the returned class and the class of the truth (essential graphs), mean

| method | class | main | colours | large | channels |
|---|---|---|---|---|---|
| PC, regime 0, α=0.05 (default) | Markov | 9.71 | 9.58 | 6.51 | 16.74 |
| PC, all rows, α=0.05 (default) | Markov | 9.73 | 12.56 | 15.00 | 19.22 |
| GES, regime 0, BIC (default) | Markov | 1.06 | 1.02 | 1.08 | 6.77 |
| GES, regime 0, 2×BIC (declared in advance) | Markov | 2.44 | 2.60 | 0.32 | 8.37 |
| GES, all rows, BIC (default) | Markov | 7.36 | 10.78 | 13.88 | 11.02 |
| GES, all rows, 2×BIC (declared in advance) | Markov | 6.07 | 10.46 | 11.93 | 9.10 |
| NOTEARS, regime 0, λ1=0.1, w=0.3 (default) | Markov | 12.06 | 12.06 | 12.01 | 20.62 |
| NOTEARS, all rows, λ1=0.1, w=0.3 (default) | Markov | 14.40 | 14.00 | 14.28 | 21.40 |
| GIES, known targets, BIC (default) | targets of each regime | 2.25 | 0.79 | 2.37 | 10.82 |
| GIES, known targets, 2×BIC (declared in advance) | targets of each regime | 1.79 | 0.33 | 1.65 | 10.21 |
| IGSP, known targets, α=1/n, α_inv=0.05 (default) | targets of each regime | 1.07 | 1.19 | 0.69 | 4.59 |
| UT-IGSP, regimes, targets withheld, α=1/n, α_inv=0.05 (default) | targets of each regime | 1.11 | 1.27 | 0.55 | 4.83 |
| GnIES, regimes, targets withheld, BIC (default) | intervened variables | 8.64 | 3.13 | 9.20 | 15.33 |
| GnIES, regimes, targets withheld, 2×BIC (declared in advance) | intervened variables | 9.09 | 0.50 | 8.54 | 13.43 |
| GnIES, all variables declared intervened, regimes, targets withheld, BIC (default) | intervened variables | 10.39 | 11.10 | 11.97 | 20.20 |
| GnIES, all variables declared intervened, regimes, targets withheld, 2×BIC (declared in advance) | intervened variables | 10.04 | 11.06 | 11.37 | 19.35 |
| criterion observational: minimisers, distance between DAGs | minimisers | 1.84 | 1.75 | 1.15 | 7.43 |
| criterion pooled: minimisers, distance between DAGs | minimisers | 0.67 | 0.95 | 2.24 | 5.89 |
| criterion pooled + 2γ: minimisers, distance between DAGs | minimisers | 0.11 | 0.48 | 1.65 | 3.53 |
| criterion pooled + W: minimisers, distance between DAGs | minimisers | 0.05 | 0.47 | 1.55 | 3.43 |
| criterion regime: minimisers, distance between DAGs | minimisers | 0.77 | 1.01 | 2.05 | 3.97 |
| criterion regime + 2γ: minimisers, distance between DAGs | minimisers | 0.11 | 0.50 | 1.70 | 2.40 |
| criterion regime + W: minimisers, distance between DAGs | minimisers | 0.05 | 0.53 | 1.63 | 2.29 |
| criterion pooled, hidden: minimisers, distance between DAGs | minimisers | 11.15 | 10.24 | 12.95 | 16.33 |
| criterion pooled + W, hidden: minimisers, distance between DAGs | minimisers | 9.20 | 8.85 | 11.07 | 16.71 |
| criterion regime, hidden: minimisers, distance between DAGs | minimisers | 0.68 | 1.15 | 2.02 | 3.61 |
| criterion regime + 2γ, hidden: minimisers, distance between DAGs | minimisers | 0.07 | 0.51 | 1.53 | 2.29 |
| criterion regime + W, hidden: minimisers, distance between DAGs | minimisers | 0.04 | 0.55 | 1.56 | 2.23 |

A share of successes counts a failure or timeout as no success, [k failed] their number. Other cells are means over the runs that finished, [k] their number when it is smaller.
The headline settings are not tuned on these data: every method runs with its published setting, and each method with a BIC price also with 2×BIC, a second setting declared before the run. Only the price of an edge chosen for a method is tuned, on the tuning subsamples of its cell, which share rows with the evaluation subsamples; it stands in the columns and tables of the chosen price alone.
The subsamples of a cell are drawn from one recording, so they overlap and are not independent.
In every cell the class of the published graph is the graph itself, whatever the notion of equivalence: each edge from a colour to a sensor is in a v-structure. A distance to the class of the truth is a distance to the published graph.
Columns: main: 6 variables, colours and sensor parameters (21 regimes), 300/100 rows, 200 datasets; colours: 6 variables, colours (6 regimes), 300/100 rows, 100 datasets; large: 6 variables, colours and sensor parameters (21 regimes), 2000/500 rows, 100 datasets; channels: 8 variables, colours and sensor parameters (29 regimes), 300/100 rows, 100 datasets. Criteria: the stored parts chambers_main, chambers_colours, chambers_large, chambers_channels, paired with these datasets by number and digest; the Hamming distance of a criterion is between DAGs, its mean over the minimisers.
In the rows of the criteria the distance is between DAGs, as in table (a): each minimiser against the published graph, a mean over the minimisers of a subsample; a minimiser is not replaced by its class.

### family IV, light tunnel: (c) structural Hamming distance between DAGs, mean (methods that return a DAG)

| method | main | colours | large | channels |
|---|---|---|---|---|
| NOTEARS, regime 0, λ1=0.1, w=0.3 (default) | 11.64 | 11.64 | 11.10 | 20.55 |
| NOTEARS, all rows, λ1=0.1, w=0.3 (default) | 11.40 | 14.00 | 11.28 | 21.00 |
| IGSP, known targets, α=1/n, α_inv=0.05 (default) | 1.07 | 1.19 | 0.69 | 4.59 |
| UT-IGSP, regimes, targets withheld, α=1/n, α_inv=0.05 (default) | 1.11 | 1.27 | 0.55 | 4.83 |
| criterion observational: minimisers | 1.84 | 1.75 | 1.15 | 7.43 |
| criterion pooled: minimisers | 0.67 | 0.95 | 2.24 | 5.89 |
| criterion pooled + 2γ: minimisers | 0.11 | 0.48 | 1.65 | 3.53 |
| criterion pooled + W: minimisers | 0.05 | 0.47 | 1.55 | 3.43 |
| criterion regime: minimisers | 0.77 | 1.01 | 2.05 | 3.97 |
| criterion regime + 2γ: minimisers | 0.11 | 0.50 | 1.70 | 2.40 |
| criterion regime + W: minimisers | 0.05 | 0.53 | 1.63 | 2.29 |
| criterion pooled, hidden: minimisers | 11.15 | 10.24 | 12.95 | 16.33 |
| criterion pooled + W, hidden: minimisers | 9.20 | 8.85 | 11.07 | 16.71 |
| criterion regime, hidden: minimisers | 0.68 | 1.15 | 2.02 | 3.61 |
| criterion regime + 2γ, hidden: minimisers | 0.07 | 0.51 | 1.53 | 2.29 |
| criterion regime + W, hidden: minimisers | 0.04 | 0.55 | 1.56 | 2.23 |

A share of successes counts a failure or timeout as no success, [k failed] their number. Other cells are means over the runs that finished, [k] their number when it is smaller.
The headline settings are not tuned on these data: every method runs with its published setting, and each method with a BIC price also with 2×BIC, a second setting declared before the run. Only the price of an edge chosen for a method is tuned, on the tuning subsamples of its cell, which share rows with the evaluation subsamples; it stands in the columns and tables of the chosen price alone.
The subsamples of a cell are drawn from one recording, so they overlap and are not independent.
In every cell the class of the published graph is the graph itself, whatever the notion of equivalence: each edge from a colour to a sensor is in a v-structure. A distance to the class of the truth is a distance to the published graph.
Columns: main: 6 variables, colours and sensor parameters (21 regimes), 300/100 rows, 200 datasets; colours: 6 variables, colours (6 regimes), 300/100 rows, 100 datasets; large: 6 variables, colours and sensor parameters (21 regimes), 2000/500 rows, 100 datasets; channels: 8 variables, colours and sensor parameters (29 regimes), 300/100 rows, 100 datasets. Criteria: the stored parts chambers_main, chambers_colours, chambers_large, chambers_channels, paired with these datasets by number and digest; the Hamming distance of a criterion is between DAGs, its mean over the minimisers.

### family IV, light tunnel: (d) skeleton precision / recall, means

| method | main | colours | large | channels |
|---|---|---|---|---|
| PC, regime 0, α=0.05 (default) | 0.62 / 0.46 | 0.62 / 0.46 | 0.71 / 0.59 | 0.51 / 0.30 |
| PC, all rows, α=0.05 (default) | 0.61 / 0.67 | 0.50 / 0.47 | 0.54 / 0.78 | 0.60 / 0.48 |
| GES, regime 0, BIC (default) | 0.93 / 0.95 | 0.93 / 0.96 | 0.90 / 1.00 | 0.75 / 0.84 |
| GES, regime 0, 2×BIC (declared in advance) | 0.88 / 0.84 | 0.87 / 0.83 | 0.97 / 1.00 | 0.71 / 0.74 |
| GES, all rows, BIC (default) | 0.59 / 0.67 | 0.63 / 0.85 | 0.55 / 0.78 | 0.60 / 0.83 |
| GES, all rows, 2×BIC (declared in advance) | 0.66 / 0.67 | 0.63 / 0.81 | 0.54 / 0.78 | 0.67 / 0.80 |
| NOTEARS, regime 0, λ1=0.1, w=0.3 (default) | 0.56 / 0.44 | 0.56 / 0.43 | 0.62 / 0.55 | 0.46 / 0.32 |
| NOTEARS, all rows, λ1=0.1, w=0.3 (default) | 0.58 / 0.93 | 0.59 / 0.81 | 0.58 / 0.92 | 0.55 / 0.60 |
| GIES, known targets, BIC (default) | 0.88 / 1.00 | 0.92 / 1.00 | 0.81 / 1.00 | 0.66 / 0.89 |
| GIES, known targets, 2×BIC (declared in advance) | 0.93 / 0.99 | 0.97 / 1.00 | 0.87 / 1.00 | 0.69 / 0.83 |
| IGSP, known targets, α=1/n, α_inv=0.05 (default) | 0.97 / 0.91 | 0.97 / 0.90 | 0.94 / 1.00 | 0.85 / 0.86 |
| UT-IGSP, regimes, targets withheld, α=1/n, α_inv=0.05 (default) | 0.97 / 0.91 | 0.97 / 0.90 | 0.95 / 1.00 | 0.84 / 0.85 |
| GnIES, regimes, targets withheld, BIC (default) | 0.64 / 0.98 | 0.86 / 0.96 | 0.60 / 1.00 | 0.64 / 0.97 |
| GnIES, regimes, targets withheld, 2×BIC (declared in advance) | 0.66 / 0.93 | 0.96 / 1.00 | 0.62 / 1.00 | 0.68 / 0.92 |
| GnIES, all variables declared intervened, regimes, targets withheld, BIC (default) | 0.66 / 0.97 | 0.63 / 0.82 | 0.60 / 1.00 | 0.60 / 0.91 |
| GnIES, all variables declared intervened, regimes, targets withheld, 2×BIC (declared in advance) | 0.67 / 0.91 | 0.62 / 0.77 | 0.63 / 1.00 | 0.61 / 0.84 |

A share of successes counts a failure or timeout as no success, [k failed] their number. Other cells are means over the runs that finished, [k] their number when it is smaller.
The headline settings are not tuned on these data: every method runs with its published setting, and each method with a BIC price also with 2×BIC, a second setting declared before the run. Only the price of an edge chosen for a method is tuned, on the tuning subsamples of its cell, which share rows with the evaluation subsamples; it stands in the columns and tables of the chosen price alone.
The subsamples of a cell are drawn from one recording, so they overlap and are not independent.
In every cell the class of the published graph is the graph itself, whatever the notion of equivalence: each edge from a colour to a sensor is in a v-structure. A distance to the class of the truth is a distance to the published graph.
Columns: main: 6 variables, colours and sensor parameters (21 regimes), 300/100 rows, 200 datasets; colours: 6 variables, colours (6 regimes), 300/100 rows, 100 datasets; large: 6 variables, colours and sensor parameters (21 regimes), 2000/500 rows, 100 datasets; channels: 8 variables, colours and sensor parameters (29 regimes), 300/100 rows, 100 datasets. Criteria: the stored parts chambers_main, chambers_colours, chambers_large, chambers_channels, paired with these datasets by number and digest; the Hamming distance of a criterion is between DAGs, its mean over the minimisers.

### family IV, light tunnel: directed edges of the answer: precision / recall, means (an undirected edge counts as no direction)

| method | main | colours | large | channels |
|---|---|---|---|---|
| PC, regime 0, α=0.05 (default) | 0.40 / 0.20 | 0.42 / 0.22 | 0.65 / 0.53 | 0.40 / 0.17 |
| PC, all rows, α=0.05 (default) | 0.64 / 0.35 | 0.09 / 0.06 | 0.00 / 0.00 | 0.07 / 0.05 |
| GES, regime 0, BIC (default) | 0.95 / 0.95 | 0.96 / 0.96 | 0.97 / 1.00 | 0.84 / 0.84 |
| GES, regime 0, 2×BIC (declared in advance) | 0.88 / 0.84 | 0.87 / 0.83 | 1.00 / 1.00 | 0.78 / 0.74 |
| GES, all rows, BIC (default) | 0.67 / 0.66 | 0.32 / 0.30 | 0.09 / 0.10 | 0.61 / 0.82 |
| GES, all rows, 2×BIC (declared in advance) | 0.74 / 0.67 | 0.31 / 0.32 | 0.26 / 0.33 | 0.69 / 0.80 |
| NOTEARS, regime 0, λ1=0.1, w=0.3 (default) | 0.06 / 0.05 | 0.06 / 0.05 | 0.12 / 0.10 | 0.01 / 0.01 |
| NOTEARS, all rows, λ1=0.1, w=0.3 (default) | 0.25 / 0.40 | 0.00 / 0.00 | 0.26 / 0.41 | 0.07 / 0.08 |
| GIES, known targets, BIC (default) | 0.81 / 0.91 | 0.99 / 1.00 | 0.80 / 0.97 | 0.56 / 0.74 |
| GIES, known targets, 2×BIC (declared in advance) | 0.86 / 0.90 | 1.00 / 1.00 | 0.85 / 0.97 | 0.59 / 0.70 |
| IGSP, known targets, α=1/n, α_inv=0.05 (default) | 0.97 / 0.91 | 0.97 / 0.90 | 0.94 / 0.99 | 0.84 / 0.85 |
| UT-IGSP, regimes, targets withheld, α=1/n, α_inv=0.05 (default) | 0.97 / 0.90 | 0.96 / 0.89 | 0.95 / 1.00 | 0.83 / 0.84 |
| GnIES, regimes, targets withheld, BIC (default) | 0.41 / 0.59 | 0.77 / 0.83 | 0.41 / 0.64 | 0.36 / 0.52 |
| GnIES, regimes, targets withheld, 2×BIC (declared in advance) | 0.35 / 0.47 | 0.98 / 0.99 | 0.44 / 0.67 | 0.42 / 0.55 |
| GnIES, all variables declared intervened, regimes, targets withheld, BIC (default) | 0.23 / 0.34 | 0.26 / 0.29 | 0.20 / 0.33 | 0.17 / 0.25 |
| GnIES, all variables declared intervened, regimes, targets withheld, 2×BIC (declared in advance) | 0.25 / 0.34 | 0.26 / 0.28 | 0.21 / 0.34 | 0.18 / 0.25 |

A share of successes counts a failure or timeout as no success, [k failed] their number. Other cells are means over the runs that finished, [k] their number when it is smaller.
The headline settings are not tuned on these data: every method runs with its published setting, and each method with a BIC price also with 2×BIC, a second setting declared before the run. Only the price of an edge chosen for a method is tuned, on the tuning subsamples of its cell, which share rows with the evaluation subsamples; it stands in the columns and tables of the chosen price alone.
The subsamples of a cell are drawn from one recording, so they overlap and are not independent.
In every cell the class of the published graph is the graph itself, whatever the notion of equivalence: each edge from a colour to a sensor is in a v-structure. A distance to the class of the truth is a distance to the published graph.
Columns: main: 6 variables, colours and sensor parameters (21 regimes), 300/100 rows, 200 datasets; colours: 6 variables, colours (6 regimes), 300/100 rows, 100 datasets; large: 6 variables, colours and sensor parameters (21 regimes), 2000/500 rows, 100 datasets; channels: 8 variables, colours and sensor parameters (29 regimes), 300/100 rows, 100 datasets. Criteria: the stored parts chambers_main, chambers_colours, chambers_large, chambers_channels, paired with these datasets by number and digest; the Hamming distance of a criterion is between DAGs, its mean over the minimisers.

### family IV, light tunnel: intervened variables estimated: precision / recall, means

| method | main | colours | large | channels |
|---|---|---|---|---|
| UT-IGSP, regimes, targets withheld, α=1/n, α_inv=0.05 (default) | 1.00 / 1.00 | 0.51 / 1.00 | 1.00 / 1.00 | 1.00 / 1.00 |
| GnIES, regimes, targets withheld, BIC (default) | 1.00 / 0.54 | 0.10 / 0.04 | 1.00 / 0.51 | 1.00 / 0.61 |
| GnIES, regimes, targets withheld, 2×BIC (declared in advance) | 1.00 / 0.52 | 0.69 / 0.00 | 1.00 / 0.50 | 1.00 / 0.56 |

A share of successes counts a failure or timeout as no success, [k failed] their number. Other cells are means over the runs that finished, [k] their number when it is smaller.
The headline settings are not tuned on these data: every method runs with its published setting, and each method with a BIC price also with 2×BIC, a second setting declared before the run. Only the price of an edge chosen for a method is tuned, on the tuning subsamples of its cell, which share rows with the evaluation subsamples; it stands in the columns and tables of the chosen price alone.
The subsamples of a cell are drawn from one recording, so they overlap and are not independent.
In every cell the class of the published graph is the graph itself, whatever the notion of equivalence: each edge from a colour to a sensor is in a v-structure. A distance to the class of the truth is a distance to the published graph.
Columns: main: 6 variables, colours and sensor parameters (21 regimes), 300/100 rows, 200 datasets; colours: 6 variables, colours (6 regimes), 300/100 rows, 100 datasets; large: 6 variables, colours and sensor parameters (21 regimes), 2000/500 rows, 100 datasets; channels: 8 variables, colours and sensor parameters (29 regimes), 300/100 rows, 100 datasets. Criteria: the stored parts chambers_main, chambers_colours, chambers_large, chambers_channels, paired with these datasets by number and digest; the Hamming distance of a criterion is between DAGs, its mean over the minimisers.

### family IV, light tunnel: intervened variables estimated exactly (share)

| method | main | colours | large | channels |
|---|---|---|---|---|
| UT-IGSP, regimes, targets withheld, α=1/n, α_inv=0.05 (default) | 1.000 | 0.000 | 1.000 | 1.000 |
| GnIES, regimes, targets withheld, BIC (default) | 0.000 | 0.000 | 0.000 | 0.000 |
| GnIES, regimes, targets withheld, 2×BIC (declared in advance) | 0.000 | 0.000 | 0.000 | 0.000 |

A share of successes counts a failure or timeout as no success, [k failed] their number. Other cells are means over the runs that finished, [k] their number when it is smaller.
The headline settings are not tuned on these data: every method runs with its published setting, and each method with a BIC price also with 2×BIC, a second setting declared before the run. Only the price of an edge chosen for a method is tuned, on the tuning subsamples of its cell, which share rows with the evaluation subsamples; it stands in the columns and tables of the chosen price alone.
The subsamples of a cell are drawn from one recording, so they overlap and are not independent.
In every cell the class of the published graph is the graph itself, whatever the notion of equivalence: each edge from a colour to a sensor is in a v-structure. A distance to the class of the truth is a distance to the published graph.
Columns: main: 6 variables, colours and sensor parameters (21 regimes), 300/100 rows, 200 datasets; colours: 6 variables, colours (6 regimes), 300/100 rows, 100 datasets; large: 6 variables, colours and sensor parameters (21 regimes), 2000/500 rows, 100 datasets; channels: 8 variables, colours and sensor parameters (29 regimes), 300/100 rows, 100 datasets. Criteria: the stored parts chambers_main, chambers_colours, chambers_large, chambers_channels, paired with these datasets by number and digest; the Hamming distance of a criterion is between DAGs, its mean over the minimisers.

### family IV, light tunnel: the returned graph is the essential graph of some DAG (share of the runs that returned a graph)

| method | class | main | colours | large | channels |
|---|---|---|---|---|---|
| PC, regime 0, α=0.05 (default) | Markov | 1.000 | 1.000 | 0.980 | 0.980 |
| PC, all rows, α=0.05 (default) | Markov | 1.000 | 1.000 | 1.000 | 0.490 |
| GES, regime 0, BIC (default) | Markov | 1.000 | 1.000 | 1.000 | 1.000 |
| GES, regime 0, 2×BIC (declared in advance) | Markov | 1.000 | 1.000 | 1.000 | 1.000 |
| GES, all rows, BIC (default) | Markov | 1.000 | 1.000 | 1.000 | 1.000 |
| GES, all rows, 2×BIC (declared in advance) | Markov | 1.000 | 1.000 | 1.000 | 1.000 |
| GIES, known targets, BIC (default) | targets of each regime | 1.000 | 1.000 | 1.000 | 1.000 |
| GIES, known targets, 2×BIC (declared in advance) | targets of each regime | 1.000 | 1.000 | 1.000 | 1.000 |
| GnIES, regimes, targets withheld, BIC (default) | intervened variables | 1.000 | 1.000 | 1.000 | 1.000 |
| GnIES, regimes, targets withheld, 2×BIC (declared in advance) | intervened variables | 1.000 | 1.000 | 1.000 | 1.000 |
| GnIES, all variables declared intervened, regimes, targets withheld, BIC (default) | intervened variables | 1.000 | 1.000 | 1.000 | 1.000 |
| GnIES, all variables declared intervened, regimes, targets withheld, 2×BIC (declared in advance) | intervened variables | 1.000 | 1.000 | 1.000 | 1.000 |

Checked by a consistent extension (Dor and Tarsi 1992) whose essential graph must be the returned graph; a returned DAG is always valid.
A failure or timeout returns no graph: unlike a share of successes, this share leaves it out, [k] the runs that returned a graph when they are fewer than the datasets.
A share of successes counts a failure or timeout as no success, [k failed] their number. Other cells are means over the runs that finished, [k] their number when it is smaller.
The headline settings are not tuned on these data: every method runs with its published setting, and each method with a BIC price also with 2×BIC, a second setting declared before the run. Only the price of an edge chosen for a method is tuned, on the tuning subsamples of its cell, which share rows with the evaluation subsamples; it stands in the columns and tables of the chosen price alone.
The subsamples of a cell are drawn from one recording, so they overlap and are not independent.
In every cell the class of the published graph is the graph itself, whatever the notion of equivalence: each edge from a colour to a sensor is in a v-structure. A distance to the class of the truth is a distance to the published graph.
Columns: main: 6 variables, colours and sensor parameters (21 regimes), 300/100 rows, 200 datasets; colours: 6 variables, colours (6 regimes), 300/100 rows, 100 datasets; large: 6 variables, colours and sensor parameters (21 regimes), 2000/500 rows, 100 datasets; channels: 8 variables, colours and sensor parameters (29 regimes), 300/100 rows, 100 datasets. Criteria: the stored parts chambers_main, chambers_colours, chambers_large, chambers_channels, paired with these datasets by number and digest; the Hamming distance of a criterion is between DAGs, its mean over the minimisers.

### family IV, light tunnel: adjacencies in the output, mean

| method | main | colours | large | channels |
|---|---|---|---|---|
| PC, regime 0, α=0.05 (default) | 6.63 | 6.67 | 7.58 | 8.84 |
| PC, all rows, α=0.05 (default) | 9.87 | 8.36 | 13.00 | 12.13 |
| GES, regime 0, BIC (default) | 9.23 | 9.26 | 10.08 | 16.92 |
| GES, regime 0, 2×BIC (declared in advance) | 8.53 | 8.56 | 9.32 | 15.55 |
| GES, all rows, BIC (default) | 10.33 | 12.09 | 12.77 | 20.86 |
| GES, all rows, 2×BIC (declared in advance) | 9.06 | 11.63 | 12.89 | 18.10 |
| NOTEARS, regime 0, λ1=0.1, w=0.3 (default) | 7.02 | 6.97 | 7.92 | 10.52 |
| NOTEARS, all rows, λ1=0.1, w=0.3 (default) | 14.39 | 12.32 | 14.28 | 16.18 |
| GIES, known targets, BIC (default) | 10.40 | 9.79 | 11.12 | 20.15 |
| GIES, known targets, 2×BIC (declared in advance) | 9.82 | 9.33 | 10.40 | 18.24 |
| IGSP, known targets, α=1/n, α_inv=0.05 (default) | 8.40 | 8.37 | 9.61 | 15.30 |
| UT-IGSP, regimes, targets withheld, α=1/n, α_inv=0.05 (default) | 8.40 | 8.37 | 9.55 | 15.27 |
| GnIES, regimes, targets withheld, BIC (default) | 13.77 | 10.24 | 14.99 | 22.68 |
| GnIES, regimes, targets withheld, 2×BIC (declared in advance) | 12.68 | 9.38 | 14.54 | 20.41 |
| GnIES, all variables declared intervened, regimes, targets withheld, BIC (default) | 13.19 | 12.07 | 14.98 | 22.54 |
| GnIES, all variables declared intervened, regimes, targets withheld, 2×BIC (declared in advance) | 12.30 | 11.45 | 14.39 | 20.63 |

A share of successes counts a failure or timeout as no success, [k failed] their number. Other cells are means over the runs that finished, [k] their number when it is smaller.
The headline settings are not tuned on these data: every method runs with its published setting, and each method with a BIC price also with 2×BIC, a second setting declared before the run. Only the price of an edge chosen for a method is tuned, on the tuning subsamples of its cell, which share rows with the evaluation subsamples; it stands in the columns and tables of the chosen price alone.
The subsamples of a cell are drawn from one recording, so they overlap and are not independent.
In every cell the class of the published graph is the graph itself, whatever the notion of equivalence: each edge from a colour to a sensor is in a v-structure. A distance to the class of the truth is a distance to the published graph.
Columns: main: 6 variables, colours and sensor parameters (21 regimes), 300/100 rows, 200 datasets; colours: 6 variables, colours (6 regimes), 300/100 rows, 100 datasets; large: 6 variables, colours and sensor parameters (21 regimes), 2000/500 rows, 100 datasets; channels: 8 variables, colours and sensor parameters (29 regimes), 300/100 rows, 100 datasets. Criteria: the stored parts chambers_main, chambers_colours, chambers_large, chambers_channels, paired with these datasets by number and digest; the Hamming distance of a criterion is between DAGs, its mean over the minimisers.

### family IV, light tunnel: undirected edges of the returned class, mean

| method | main | colours | large | channels |
|---|---|---|---|---|
| PC, regime 0, α=0.05 (default) | 2.10 | 1.95 | 0.35 | 2.41 |
| PC, all rows, α=0.05 (default) | 3.86 | 2.00 | 8.00 | 3.02 |
| GES, regime 0, BIC (default) | 0.23 | 0.25 | 0.76 | 1.81 |
| GES, regime 0, 2×BIC (declared in advance) | 0.03 | 0.05 | 0.32 | 1.41 |
| GES, all rows, BIC (default) | 1.35 | 3.18 | 3.46 | 0.41 |
| GES, all rows, 2×BIC (declared in advance) | 1.00 | 1.94 | 1.60 | 0.53 |
| NOTEARS, regime 0, λ1=0.1, w=0.3 (default) | 5.63 | 5.55 | 7.86 | 7.12 |
| NOTEARS, all rows, λ1=0.1, w=0.3 (default) | 8.99 | 2.00 | 7.80 | 8.37 |
| GIES, known targets, BIC (default) | 0.00 | 0.71 | 0.00 | 0.00 |
| GIES, known targets, 2×BIC (declared in advance) | 0.00 | 0.33 | 0.00 | 0.00 |
| IGSP, known targets, α=1/n, α_inv=0.05 (default) | 0.00 | 0.08 | 0.00 | 0.00 |
| UT-IGSP, regimes, targets withheld, α=1/n, α_inv=0.05 (default) | 0.00 | 0.00 | 0.00 | 0.00 |
| GnIES, regimes, targets withheld, BIC (default) | 0.75 | 0.24 | 1.00 | 0.72 |
| GnIES, regimes, targets withheld, 2×BIC (declared in advance) | 0.82 | 0.26 | 1.00 | 0.64 |
| GnIES, all variables declared intervened, regimes, targets withheld, BIC (default) | 0.00 | 0.00 | 0.00 | 0.00 |
| GnIES, all variables declared intervened, regimes, targets withheld, 2×BIC (declared in advance) | 0.00 | 0.00 | 0.00 | 0.00 |

A share of successes counts a failure or timeout as no success, [k failed] their number. Other cells are means over the runs that finished, [k] their number when it is smaller.
The headline settings are not tuned on these data: every method runs with its published setting, and each method with a BIC price also with 2×BIC, a second setting declared before the run. Only the price of an edge chosen for a method is tuned, on the tuning subsamples of its cell, which share rows with the evaluation subsamples; it stands in the columns and tables of the chosen price alone.
The subsamples of a cell are drawn from one recording, so they overlap and are not independent.
In every cell the class of the published graph is the graph itself, whatever the notion of equivalence: each edge from a colour to a sensor is in a v-structure. A distance to the class of the truth is a distance to the published graph.
Columns: main: 6 variables, colours and sensor parameters (21 regimes), 300/100 rows, 200 datasets; colours: 6 variables, colours (6 regimes), 300/100 rows, 100 datasets; large: 6 variables, colours and sensor parameters (21 regimes), 2000/500 rows, 100 datasets; channels: 8 variables, colours and sensor parameters (29 regimes), 300/100 rows, 100 datasets. Criteria: the stored parts chambers_main, chambers_colours, chambers_large, chambers_channels, paired with these datasets by number and digest; the Hamming distance of a criterion is between DAGs, its mean over the minimisers.

### family IV, light tunnel: (e) seconds per dataset, mean / largest

| method | main | colours | large | channels |
|---|---|---|---|---|
| PC, regime 0, α=0.05 (default) | 0.012 / 0.44 | 0.021 / 0.44 | 0.019 / 0.38 | 0.033 / 0.61 |
| PC, all rows, α=0.05 (default) | 0.004 / 0.01 | 0.005 / 0.01 | 0.007 / 0.01 | 0.015 / 0.02 |
| GES, regime 0, BIC (default) | 0.017 / 0.02 | 0.017 / 0.02 | 0.017 / 0.02 | 0.058 / 0.07 |
| GES, regime 0, 2×BIC (declared in advance) | 0.015 / 0.02 | 0.015 / 0.02 | 0.017 / 0.02 | 0.054 / 0.06 |
| GES, all rows, BIC (default) | 0.016 / 0.02 | 0.023 / 0.03 | 0.026 / 0.03 | 0.065 / 0.08 |
| GES, all rows, 2×BIC (declared in advance) | 0.014 / 0.02 | 0.023 / 0.03 | 0.021 / 0.03 | 0.061 / 0.07 |
| NOTEARS, regime 0, λ1=0.1, w=0.3 (default) | 0.072 / 0.14 | 0.074 / 0.14 | 0.149 / 0.18 | 0.159 / 0.38 |
| NOTEARS, all rows, λ1=0.1, w=0.3 (default) | 0.094 / 0.12 | 0.118 / 0.18 | 0.320 / 0.37 | 0.175 / 0.27 |
| GIES, known targets, BIC (default) | 0.017 / 0.03 | 0.015 / 0.02 | 0.016 / 0.03 | 0.055 / 0.08 |
| GIES, known targets, 2×BIC (declared in advance) | 0.016 / 0.03 | 0.015 / 0.02 | 0.016 / 0.03 | 0.052 / 0.08 |
| IGSP, known targets, α=1/n, α_inv=0.05 (default) | 0.010 / 0.35 | 0.017 / 0.36 | 0.016 / 0.31 | 0.025 / 0.52 |
| UT-IGSP, regimes, targets withheld, α=1/n, α_inv=0.05 (default) | 0.050 / 0.10 | 0.016 / 0.03 | 0.077 / 0.12 | 0.144 / 0.26 |
| GnIES, regimes, targets withheld, BIC (default) | 1.055 / 1.24 | 0.418 / 0.59 | 1.061 / 1.30 | 6.024 / 10.78 |
| GnIES, regimes, targets withheld, 2×BIC (declared in advance) | 0.894 / 1.11 | 0.230 / 0.48 | 1.071 / 1.16 | 5.153 / 8.63 |
| GnIES, all variables declared intervened, regimes, targets withheld, BIC (default) | 0.082 / 0.10 | 0.050 / 0.10 | 0.077 / 0.09 | 0.220 / 0.42 |
| GnIES, all variables declared intervened, regimes, targets withheld, 2×BIC (declared in advance) | 0.073 / 0.11 | 0.046 / 0.06 | 0.081 / 0.10 | 0.209 / 0.42 |

Wall time of the method's call alone, one process, over the runs that finished, [k] their number when it is smaller.
The headline settings are not tuned on these data: every method runs with its published setting, and each method with a BIC price also with 2×BIC, a second setting declared before the run. Only the price of an edge chosen for a method is tuned, on the tuning subsamples of its cell, which share rows with the evaluation subsamples; it stands in the columns and tables of the chosen price alone.
The subsamples of a cell are drawn from one recording, so they overlap and are not independent.
In every cell the class of the published graph is the graph itself, whatever the notion of equivalence: each edge from a colour to a sensor is in a v-structure. A distance to the class of the truth is a distance to the published graph.
Columns: main: 6 variables, colours and sensor parameters (21 regimes), 300/100 rows, 200 datasets; colours: 6 variables, colours (6 regimes), 300/100 rows, 100 datasets; large: 6 variables, colours and sensor parameters (21 regimes), 2000/500 rows, 100 datasets; channels: 8 variables, colours and sensor parameters (29 regimes), 300/100 rows, 100 datasets. Criteria: the stored parts chambers_main, chambers_colours, chambers_large, chambers_channels, paired with these datasets by number and digest; the Hamming distance of a criterion is between DAGs, its mean over the minimisers.

### family IV, light tunnel: failures and timeouts (part: variant, cause, count)

| variant | cause | count |
|---|---|---|
| none |  | 0 |

### family IV, light tunnel: not run, the design is refused (part: variant, cause, count)

| variant | cause | count |
|---|---|---|
| none |  | 0 |

### family IV, light tunnel: settings of every method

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

The headline settings are not tuned on these data: every method runs with its published setting, and each method with a BIC price also with 2×BIC, a second setting declared before the run. Only the price of an edge chosen for a method is tuned, on the tuning subsamples of its cell, which share rows with the evaluation subsamples; it stands in the columns and tables of the chosen price alone.

### family IV, light tunnel: price curve on main: 6 variables, colours and sensor parameters (21 regimes), 300/100 rows (200 datasets), exact / class distance

| method | 1×BIC | 2×BIC | 3×BIC | 4×BIC | 5×BIC | 7×BIC | 9×BIC | 13×BIC |
|---|---|---|---|---|---|---|---|---|
| GES, regime 0 | 0.490 / 1.06 | 0.205 / 2.44 | 0.020 / 5.50 | 0.000 / 6.77 | 0.000 / 7.33 | 0.000 / 7.82 | 0.000 / 7.95 | 0.000 / 8.00 |
| GES, all rows | 0.000 / 7.36 | 0.000 / 6.07 | 0.000 / 6.00 | 0.000 / 5.61 | 0.000 / 5.07 | 0.000 / 4.54 | 0.000 / 3.86 | 0.000 / 3.05 |
| GIES, known targets | 0.305 / 2.25 | 0.680 / 1.79 | 0.720 / 1.96 | 0.730 / 2.35 | 0.725 / 2.48 | 0.725 / 2.98 | 0.650 / 3.74 | 0.495 / 4.50 |
| GnIES, regimes, targets withheld | 0.000 / 8.64 | 0.000 / 9.09 | 0.000 / 9.28 | 0.070 / 7.79 | 0.690 / 0.35 | 0.955 / 0.04 | 0.995 / 0.01 | 0.655 / 1.00 |
| GnIES, all variables declared intervened, regimes, targets withheld | 0.000 / 10.39 | 0.000 / 10.04 | 0.000 / 9.99 | 0.000 / 10.03 | 0.000 / 10.26 | 0.000 / 11.58 | 0.000 / 12.82 | 0.000 / 14.02 |

Nothing is chosen on this curve: the methods with a BIC price at multiples of it, the published BIC price and the 2×BIC declared in advance among them (the same columns as in the tables above); the price of each is chosen on the tuning subsamples of the cell, in the tables below. Cell: share of subsamples whose output is the published graph / mean structural Hamming distance between the returned class and the published graph. A share of successes counts a failure or timeout as no success, [k failed] their number. Other cells are means over the runs that finished, [k] their number when it is smaller.

### family IV, light tunnel: price curve on colours: 6 variables, colours (6 regimes), 300/100 rows (100 datasets), exact / class distance

| method | 1×BIC | 2×BIC | 3×BIC | 4×BIC | 5×BIC | 7×BIC | 9×BIC | 13×BIC |
|---|---|---|---|---|---|---|---|---|
| GES, regime 0 | 0.510 / 1.02 | 0.160 / 2.60 | 0.040 / 5.54 | 0.000 / 6.78 | 0.000 / 7.30 | 0.000 / 7.81 | 0.000 / 7.94 | 0.000 / 8.00 |
| GES, all rows | 0.000 / 10.78 | 0.000 / 10.46 | 0.000 / 10.38 | 0.000 / 10.17 | 0.000 / 8.71 | 0.060 / 4.86 | 0.010 / 3.95 | 0.000 / 4.00 |
| GIES, known targets | 0.300 / 0.79 | 0.670 / 0.33 | 0.830 / 0.27 | 0.850 / 0.39 | 0.660 / 0.92 | 0.050 / 4.75 | 0.000 / 6.83 | 0.000 / 7.53 |
| GnIES, regimes, targets withheld | 0.250 / 3.13 | 0.640 / 0.50 | 0.830 / 0.27 | 0.850 / 0.53 | 0.660 / 1.14 | 0.050 / 8.96 | 0.000 / 11.13 | 0.000 / 7.53 |
| GnIES, all variables declared intervened, regimes, targets withheld | 0.080 / 11.10 | 0.160 / 11.06 | 0.190 / 11.11 | 0.180 / 11.11 | 0.100 / 11.15 | 0.010 / 11.60 | 0.000 / 11.74 | 0.000 / 11.72 |

Nothing is chosen on this curve: the methods with a BIC price at multiples of it, the published BIC price and the 2×BIC declared in advance among them (the same columns as in the tables above); the price of each is chosen on the tuning subsamples of the cell, in the tables below. Cell: share of subsamples whose output is the published graph / mean structural Hamming distance between the returned class and the published graph. A share of successes counts a failure or timeout as no success, [k failed] their number. Other cells are means over the runs that finished, [k] their number when it is smaller.

### family IV, light tunnel: price curve on large: 6 variables, colours and sensor parameters (21 regimes), 2000/500 rows (100 datasets), exact / class distance

| method | 1×BIC | 2×BIC | 3×BIC | 4×BIC | 5×BIC | 7×BIC | 9×BIC | 13×BIC |
|---|---|---|---|---|---|---|---|---|
| GES, regime 0 | 0.220 / 1.08 | 0.680 / 0.32 | 0.940 / 0.06 | 0.980 / 0.04 | 0.960 / 0.08 | 0.740 / 0.52 | 0.310 / 1.38 | 0.020 / 2.82 |
| GES, all rows | 0.000 / 13.88 | 0.000 / 11.93 | 0.000 / 8.79 | 0.000 / 7.02 | 0.000 / 6.09 | 0.000 / 6.00 | 0.000 / 6.00 | 0.000 / 6.00 |
| GIES, known targets | 0.000 / 2.37 | 0.020 / 1.65 | 0.270 / 1.13 | 0.730 / 0.63 | 0.930 / 0.22 | 0.980 / 0.17 | 0.980 / 0.17 | 0.940 / 0.41 |
| GnIES, regimes, targets withheld | 0.000 / 9.20 | 0.000 / 8.54 | 0.000 / 8.13 | 0.000 / 8.14 | 0.000 / 8.27 | 0.000 / 8.87 | 0.000 / 9.16 | 0.000 / 9.42 |
| GnIES, all variables declared intervened, regimes, targets withheld | 0.000 / 11.97 | 0.000 / 11.37 | 0.000 / 10.61 | 0.000 / 10.13 | 0.000 / 10.00 | 0.000 / 10.00 | 0.000 / 10.00 | 0.000 / 10.00 |

Nothing is chosen on this curve: the methods with a BIC price at multiples of it, the published BIC price and the 2×BIC declared in advance among them (the same columns as in the tables above); the price of each is chosen on the tuning subsamples of the cell, in the tables below. Cell: share of subsamples whose output is the published graph / mean structural Hamming distance between the returned class and the published graph. A share of successes counts a failure or timeout as no success, [k failed] their number. Other cells are means over the runs that finished, [k] their number when it is smaller.

### family IV, light tunnel: price curve on channels: 8 variables, colours and sensor parameters (29 regimes), 300/100 rows (100 datasets), exact / class distance

| method | 1×BIC | 2×BIC | 3×BIC | 4×BIC | 5×BIC | 7×BIC | 9×BIC | 13×BIC |
|---|---|---|---|---|---|---|---|---|
| GES, regime 0 | 0.000 / 6.77 | 0.000 / 8.37 | 0.000 / 11.48 | 0.000 / 12.94 | 0.000 / 13.91 | 0.000 / 14.98 | 0.000 / 15.52 | 0.000 / 14.48 |
| GES, all rows | 0.000 / 11.02 | 0.000 / 9.10 | 0.000 / 6.79 | 0.000 / 5.30 | 0.000 / 4.69 | 0.000 / 3.29 | 0.000 / 3.00 | 0.000 / 3.00 |
| GIES, known targets | 0.000 / 10.82 | 0.000 / 10.21 | 0.000 / 10.12 | 0.000 / 11.39 | 0.000 / 12.01 | 0.000 / 13.60 | 0.000 / 13.99 | 0.000 / 14.04 |
| GnIES, regimes, targets withheld | 0.000 / 15.33 | 0.000 / 13.43 | 0.000 / 11.56 | 0.000 / 5.24 | 0.000 / 4.32 | 0.000 / 5.66 | 0.000 / 8.09 | 0.000 / 9.00 |
| GnIES, all variables declared intervened, regimes, targets withheld | 0.000 / 20.20 | 0.000 / 19.35 | 0.000 / 19.17 | 0.000 / 19.35 | 0.000 / 19.50 | 0.000 / 20.63 | 0.000 / 22.90 | 0.000 / 23.83 |

Nothing is chosen on this curve: the methods with a BIC price at multiples of it, the published BIC price and the 2×BIC declared in advance among them (the same columns as in the tables above); the price of each is chosen on the tuning subsamples of the cell, in the tables below. Cell: share of subsamples whose output is the published graph / mean structural Hamming distance between the returned class and the published graph. A share of successes counts a failure or timeout as no success, [k failed] their number. Other cells are means over the runs that finished, [k] their number when it is smaller.

### family IV, light tunnel: price of an edge on main: 6 variables, colours and sensor parameters (21 regimes), 300/100 rows, tuning subsamples (30 datasets), class match / class distance

| method | 1×BIC | 2×BIC | 3×BIC | 4×BIC | 5×BIC | 7×BIC | 9×BIC | 13×BIC |
|---|---|---|---|---|---|---|---|---|
| GES, regime 0 | 0.500 / 0.67* | 0.267 / 2.13 | 0.000 / 5.47 | 0.000 / 6.77 | 0.000 / 7.07 | 0.000 / 7.73 | 0.000 / 8.00 | 0.000 / 8.00 |
| GES, all rows | 0.000 / 7.40 | 0.000 / 6.03 | 0.000 / 6.00 | 0.000 / 5.63 | 0.000 / 5.07 | 0.000 / 4.63 | 0.000 / 3.87 | 0.000 / 3.00* |
| GIES, known targets | 0.400 / 1.53 | 0.667 / 1.53 | 0.800 / 1.77* | 0.800 / 1.97 | 0.800 / 1.97 | 0.800 / 2.27 | 0.800 / 2.63 | 0.733 / 3.07 |
| GnIES, regimes, targets withheld | 0.000 / 8.70 | 0.000 / 9.30 | 0.000 / 9.70 | 0.067 / 9.03 | 0.700 / 0.30 | 1.000 / 0.00* | 1.000 / 0.00 | 0.800 / 0.57 |
| GnIES, all variables declared intervened, regimes, targets withheld | 0.000 / 10.50 | 0.000 / 10.10 | 0.000 / 10.00* | 0.000 / 10.13 | 0.000 / 10.13 | 0.000 / 11.77 | 0.000 / 13.60 | 0.000 / 14.13 |

Share of subsamples whose class matches the class of the published graph / mean structural Hamming distance between the classes, [k failed] the failures; * marks the chosen price.
The headline is the total price of an edge declared in advance, c = 2 times the BIC price ln(m)/2. Beside it, the c chosen for each method on the tuning subsamples of its cell: other draws of rows from the same recordings, which share most rows with the evaluation subsamples, so the chosen c is not held out and its share on the evaluation subsamples is optimistic. The rule: the largest share of right answers (the returned class is the class of the published graph, which in every cell is the published graph itself with every edge directed), then the smallest mean structural Hamming distance to the published graph, then plain BIC (c = 1), then the smaller c; a failure counts as wrong at the largest distance, and a c at which the method failed on every tuning subsample cannot be chosen; the rule that tunes the literature baselines (baselines.best_setting).

### family IV, light tunnel: price of an edge on colours: 6 variables, colours (6 regimes), 300/100 rows, tuning subsamples (30 datasets), class match / class distance

| method | 1×BIC | 2×BIC | 3×BIC | 4×BIC | 5×BIC | 7×BIC | 9×BIC | 13×BIC |
|---|---|---|---|---|---|---|---|---|
| GES, regime 0 | 0.500 / 0.67* | 0.267 / 2.13 | 0.000 / 5.47 | 0.000 / 6.77 | 0.000 / 7.07 | 0.000 / 7.73 | 0.000 / 8.00 | 0.000 / 8.00 |
| GES, all rows | 0.000 / 10.20 | 0.000 / 9.90 | 0.000 / 10.10 | 0.000 / 10.00 | 0.000 / 8.50 | 0.167 / 4.00* | 0.033 / 3.87 | 0.000 / 4.00 |
| GIES, known targets | 0.233 / 0.83 | 0.767 / 0.23 | 0.800 / 0.30 | 0.833 / 0.37* | 0.633 / 0.97 | 0.033 / 4.90 | 0.000 / 6.73 | 0.000 / 7.40 |
| GnIES, regimes, targets withheld | 0.133 / 2.37 | 0.700 / 0.30 | 0.800 / 0.30 | 0.833 / 0.37* | 0.633 / 1.23 | 0.033 / 9.70 | 0.000 / 10.57 | 0.000 / 7.40 |
| GnIES, all variables declared intervened, regimes, targets withheld | 0.067 / 9.63 | 0.167 / 9.43 | 0.233 / 9.37* | 0.200 / 9.47 | 0.100 / 10.30 | 0.000 / 10.67 | 0.000 / 11.03 | 0.000 / 11.03 |

Share of subsamples whose class matches the class of the published graph / mean structural Hamming distance between the classes, [k failed] the failures; * marks the chosen price.
The headline is the total price of an edge declared in advance, c = 2 times the BIC price ln(m)/2. Beside it, the c chosen for each method on the tuning subsamples of its cell: other draws of rows from the same recordings, which share most rows with the evaluation subsamples, so the chosen c is not held out and its share on the evaluation subsamples is optimistic. The rule: the largest share of right answers (the returned class is the class of the published graph, which in every cell is the published graph itself with every edge directed), then the smallest mean structural Hamming distance to the published graph, then plain BIC (c = 1), then the smaller c; a failure counts as wrong at the largest distance, and a c at which the method failed on every tuning subsample cannot be chosen; the rule that tunes the literature baselines (baselines.best_setting).

### family IV, light tunnel: price of an edge on large: 6 variables, colours and sensor parameters (21 regimes), 2000/500 rows, tuning subsamples (30 datasets), class match / class distance

| method | 1×BIC | 2×BIC | 3×BIC | 4×BIC | 5×BIC | 7×BIC | 9×BIC | 13×BIC |
|---|---|---|---|---|---|---|---|---|
| GES, regime 0 | 0.300 / 1.00 | 0.767 / 0.27 | 0.967 / 0.03 | 1.000 / 0.00* | 0.967 / 0.07 | 0.667 / 0.67 | 0.500 / 1.00 | 0.000 / 2.67 |
| GES, all rows | 0.000 / 14.03 | 0.000 / 11.90 | 0.000 / 8.93 | 0.000 / 7.17 | 0.000 / 6.10 | 0.000 / 6.00* | 0.000 / 6.00 | 0.000 / 6.00 |
| GIES, known targets | 0.000 / 2.90 | 0.067 / 2.23 | 0.200 / 1.80 | 0.633 / 1.33 | 0.767 / 1.20 | 0.867 / 1.10* | 0.867 / 1.10 | 0.833 / 1.40 |
| GnIES, regimes, targets withheld | 0.000 / 9.00 | 0.000 / 8.73 | 0.000 / 8.37 | 0.000 / 8.07* | 0.000 / 8.17 | 0.000 / 8.87 | 0.000 / 9.10 | 0.000 / 9.37 |
| GnIES, all variables declared intervened, regimes, targets withheld | 0.000 / 11.83 | 0.000 / 11.47 | 0.000 / 10.70 | 0.000 / 10.20 | 0.000 / 10.03 | 0.000 / 10.00* | 0.000 / 10.00 | 0.000 / 10.00 |

Share of subsamples whose class matches the class of the published graph / mean structural Hamming distance between the classes, [k failed] the failures; * marks the chosen price.
The headline is the total price of an edge declared in advance, c = 2 times the BIC price ln(m)/2. Beside it, the c chosen for each method on the tuning subsamples of its cell: other draws of rows from the same recordings, which share most rows with the evaluation subsamples, so the chosen c is not held out and its share on the evaluation subsamples is optimistic. The rule: the largest share of right answers (the returned class is the class of the published graph, which in every cell is the published graph itself with every edge directed), then the smallest mean structural Hamming distance to the published graph, then plain BIC (c = 1), then the smaller c; a failure counts as wrong at the largest distance, and a c at which the method failed on every tuning subsample cannot be chosen; the rule that tunes the literature baselines (baselines.best_setting).

### family IV, light tunnel: price of an edge on channels: 8 variables, colours and sensor parameters (29 regimes), 300/100 rows, tuning subsamples (30 datasets), class match / class distance

| method | 1×BIC | 2×BIC | 3×BIC | 4×BIC | 5×BIC | 7×BIC | 9×BIC | 13×BIC |
|---|---|---|---|---|---|---|---|---|
| GES, regime 0 | 0.000 / 7.40* | 0.000 / 7.97 | 0.000 / 11.43 | 0.000 / 13.13 | 0.000 / 14.33 | 0.000 / 15.50 | 0.000 / 15.60 | 0.000 / 14.40 |
| GES, all rows | 0.000 / 10.87 | 0.000 / 9.57 | 0.000 / 7.13 | 0.000 / 5.30 | 0.000 / 4.73 | 0.000 / 3.50 | 0.000 / 3.00* | 0.000 / 3.00 |
| GIES, known targets | 0.000 / 10.43 | 0.000 / 9.90* | 0.000 / 10.17 | 0.000 / 11.90 | 0.000 / 12.10 | 0.000 / 13.00 | 0.000 / 13.33 | 0.000 / 13.53 |
| GnIES, regimes, targets withheld | 0.000 / 15.63 | 0.000 / 13.17 | 0.000 / 10.53 | 0.000 / 4.60 | 0.000 / 3.80* | 0.000 / 5.47 | 0.000 / 8.50 | 0.000 / 9.00 |
| GnIES, all variables declared intervened, regimes, targets withheld | 0.000 / 19.80 | 0.000 / 19.10 | 0.000 / 18.87 | 0.000 / 18.77 | 0.000 / 18.73* | 0.000 / 20.10 | 0.000 / 23.03 | 0.000 / 23.33 |

Share of subsamples whose class matches the class of the published graph / mean structural Hamming distance between the classes, [k failed] the failures; * marks the chosen price.
The headline is the total price of an edge declared in advance, c = 2 times the BIC price ln(m)/2. Beside it, the c chosen for each method on the tuning subsamples of its cell: other draws of rows from the same recordings, which share most rows with the evaluation subsamples, so the chosen c is not held out and its share on the evaluation subsamples is optimistic. The rule: the largest share of right answers (the returned class is the class of the published graph, which in every cell is the published graph itself with every edge directed), then the smallest mean structural Hamming distance to the published graph, then plain BIC (c = 1), then the smaller c; a failure counts as wrong at the largest distance, and a c at which the method failed on every tuning subsample cannot be chosen; the rule that tunes the literature baselines (baselines.best_setting).

### family IV, light tunnel: each baseline at the price declared in advance, and at the price chosen on the tuning subsamples

| cell | method | right at c = 2, declared in advance | right at c = 1, plain BIC | c chosen on other subsamples of the same recording | right at that c, on those subsamples | right at that c, evaluation subsamples (sharing rows with those) |
|---|---|---|---|---|---|---|
| main | GES, regime 0 | 0.205 | 0.490 | 1 | 0.500 | 0.490 |
| main | GES, all rows | 0.000 | 0.000 | 13 | 0.000 | 0.000 |
| main | GIES, known targets | 0.680 | 0.305 | 3 | 0.800 | 0.720 |
| main | GnIES, regimes, targets withheld | 0.000 | 0.000 | 7 | 1.000 | 0.955 |
| main | GnIES, all variables declared intervened, regimes, targets withheld | 0.000 | 0.000 | 3 | 0.000 | 0.000 |
| colours | GES, regime 0 | 0.160 | 0.510 | 1 | 0.500 | 0.510 |
| colours | GES, all rows | 0.000 | 0.000 | 7 | 0.167 | 0.060 |
| colours | GIES, known targets | 0.670 | 0.300 | 4 | 0.833 | 0.850 |
| colours | GnIES, regimes, targets withheld | 0.640 | 0.250 | 4 | 0.833 | 0.850 |
| colours | GnIES, all variables declared intervened, regimes, targets withheld | 0.160 | 0.080 | 3 | 0.233 | 0.190 |
| large | GES, regime 0 | 0.680 | 0.220 | 4 | 1.000 | 0.980 |
| large | GES, all rows | 0.000 | 0.000 | 7 | 0.000 | 0.000 |
| large | GIES, known targets | 0.020 | 0.000 | 7 | 0.867 | 0.980 |
| large | GnIES, regimes, targets withheld | 0.000 | 0.000 | 4 | 0.000 | 0.000 |
| large | GnIES, all variables declared intervened, regimes, targets withheld | 0.000 | 0.000 | 7 | 0.000 | 0.000 |
| channels | GES, regime 0 | 0.000 | 0.000 | 1 | 0.000 | 0.000 |
| channels | GES, all rows | 0.000 | 0.000 | 9 | 0.000 | 0.000 |
| channels | GIES, known targets | 0.000 | 0.000 | 2 | 0.000 | 0.000 |
| channels | GnIES, regimes, targets withheld | 0.000 | 0.000 | 5 | 0.000 | 0.000 |
| channels | GnIES, all variables declared intervened, regimes, targets withheld | 0.000 | 0.000 | 5 | 0.000 | 0.000 |

The headline is the total price of an edge declared in advance, c = 2 times the BIC price ln(m)/2. Beside it, the c chosen for each method on the tuning subsamples of its cell: other draws of rows from the same recordings, which share most rows with the evaluation subsamples, so the chosen c is not held out and its share on the evaluation subsamples is optimistic. The rule: the largest share of right answers (the returned class is the class of the published graph, which in every cell is the published graph itself with every edge directed), then the smallest mean structural Hamming distance to the published graph, then plain BIC (c = 1), then the smaller c; a failure counts as wrong at the largest distance, and a c at which the method failed on every tuning subsample cannot be chosen; the rule that tunes the literature baselines (baselines.best_setting).
Answers: a criterion is right when its exact minimum is unique and is the published graph (“unique minimiser”); a baseline when the class it returns is the class of the published graph (“class”), which in every cell is the published graph with every edge directed, so both answers are that graph; a class match is checked to be exact recovery on every subsample.
A share of successes counts a failure or timeout as no success, [k failed] their number. Other cells are means over the runs that finished, [k] their number when it is smaller.
The subsamples of a cell are drawn from one recording, so they overlap and are not independent.

### family IV, light tunnel, the paper's criteria and the baselines: every method at every price of an edge, c = 2 declared in advance, and the price chosen on other subsamples of the same recording

| cell | method | answer | c = 1 | c = 2 | c = 3 | c = 4 | c = 5 | c = 7 | c = 9 | c = 13 | c chosen on other subsamples of the same recording | right at that c, on those subsamples | right at that c, evaluation subsamples (sharing rows with those) | pooled : this method, c = 2 | regime, hidden : this method, c = 2 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| main | observational | unique minimiser | 0.565 | 0.730 | 0.690* | 0.515 | 0.250 | 0.030 | 0.000 | 0.000 | 3 | 0.833 | 0.690 | 50:13 | 51:10 |
| main | pooled | unique minimiser | 0.535 | 0.915 | 0.985* | 0.995 | 1.000 | 1.000 | 1.000 | 1.000 | 3 | 1.000 | 0.985 | — | 8:4 |
| main | regime | unique minimiser | 0.490 | 0.910 | 0.985* | 0.995 | 1.000 | 1.000 | 1.000 | 1.000 | 3 | 1.000 | 0.985 | 4:3 | 9:4 |
| main | pooled, hidden | unique minimiser | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000* | 13 | 0.000 | 0.000 | 183:0 | 187:0 |
| main | regime, hidden | unique minimiser | 0.485 | 0.935 | 0.985* | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 3 | 1.000 | 0.985 | 4:8 | — |
| main | GES, regime 0 | class | 0.490* | 0.205 | 0.020 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 1 | 0.500 | 0.490 | 147:5 | 150:4 |
| main | GES, all rows | class | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000* | 13 | 0.000 | 0.000 | 183:0 | 187:0 |
| main | GIES, known targets | class | 0.305 | 0.680 | 0.720* | 0.730 | 0.725 | 0.725 | 0.650 | 0.495 | 3 | 0.800 | 0.720 | 60:13 | 58:7 |
| main | GnIES, regimes, targets withheld | class | 0.000 | 0.000 | 0.000 | 0.070 | 0.690 | 0.955* | 0.995 | 0.655 | 7 | 1.000 | 0.955 | 183:0 | 187:0 |
| main | GnIES, all variables declared intervened, regimes, targets withheld | class | 0.000 | 0.000 | 0.000* | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 3 | 0.000 | 0.000 | 183:0 | 187:0 |
| colours | observational | unique minimiser | 0.580 | 0.740 | 0.720* | 0.520 | 0.290 | 0.020 | 0.000 | 0.000 | 3 | 0.833 | 0.720 | 15:36 | 17:41 |
| colours | pooled | unique minimiser | 0.130 | 0.530 | 0.760 | 0.830 | 0.940 | 0.990* | 1.000 | 1.000 | 7 | 1.000 | 0.990 | — | 5:8 |
| colours | regime | unique minimiser | 0.110 | 0.510 | 0.740 | 0.890 | 0.970 | 0.990* | 1.000 | 1.000 | 7 | 1.000 | 0.990 | 8:6 | 0:1 |
| colours | pooled, hidden | unique minimiser | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.030* | 13 | 0.033 | 0.030 | 53:0 | 50:0 |
| colours | regime, hidden | unique minimiser | 0.090 | 0.500 | 0.770 | 0.890 | 0.970 | 0.990* | 1.000 | 1.000 | 7 | 1.000 | 0.990 | 8:5 | — |
| colours | GES, regime 0 | class | 0.510* | 0.160 | 0.040 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 1 | 0.500 | 0.510 | 45:8 | 42:8 |
| colours | GES, all rows | class | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.060* | 0.010 | 0.000 | 7 | 0.167 | 0.060 | 53:0 | 50:0 |
| colours | GIES, known targets | class | 0.300 | 0.670 | 0.830 | 0.850* | 0.660 | 0.050 | 0.000 | 0.000 | 4 | 0.833 | 0.850 | 0:14 | 1:18 |
| colours | GnIES, regimes, targets withheld | class | 0.250 | 0.640 | 0.830 | 0.850* | 0.660 | 0.050 | 0.000 | 0.000 | 4 | 0.833 | 0.850 | 1:12 | 1:15 |
| colours | GnIES, all variables declared intervened, regimes, targets withheld | class | 0.080 | 0.160 | 0.190* | 0.180 | 0.100 | 0.010 | 0.000 | 0.000 | 3 | 0.233 | 0.190 | 39:2 | 38:4 |
| large | observational | unique minimiser | 0.220 | 0.680 | 0.940 | 0.990* | 0.990 | 0.990 | 0.990 | 0.990 | 4 | 1.000 | 0.990 | 1:62 | 0:62 |
| large | pooled | unique minimiser | 0.000 | 0.070 | 0.390 | 0.930 | 1.000 | 1.000* | 1.000 | 1.000 | 7 | 1.000 | 1.000 | — | 1:2 |
| large | regime | unique minimiser | 0.000 | 0.050 | 0.360 | 0.890 | 0.980 | 1.000* | 1.000 | 1.000 | 7 | 1.000 | 1.000 | 2:0 | 2:1 |
| large | pooled, hidden | unique minimiser | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000* | 0.000 | 9 | 0.000 | 0.000 | 7:0 | 6:0 |
| large | regime, hidden | unique minimiser | 0.000 | 0.060 | 0.470 | 0.890 | 0.980 | 1.000* | 1.000 | 1.000 | 7 | 1.000 | 1.000 | 2:1 | — |
| large | GES, regime 0 | class | 0.220 | 0.680 | 0.940 | 0.980* | 0.960 | 0.740 | 0.310 | 0.020 | 4 | 1.000 | 0.980 | 1:62 | 0:62 |
| large | GES, all rows | class | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000* | 0.000 | 0.000 | 7 | 0.000 | 0.000 | 7:0 | 6:0 |
| large | GIES, known targets | class | 0.000 | 0.020 | 0.270 | 0.730 | 0.930 | 0.980* | 0.980 | 0.940 | 7 | 0.867 | 0.980 | 7:2 | 6:2 |
| large | GnIES, regimes, targets withheld | class | 0.000 | 0.000 | 0.000 | 0.000* | 0.000 | 0.000 | 0.000 | 0.000 | 4 | 0.000 | 0.000 | 7:0 | 6:0 |
| large | GnIES, all variables declared intervened, regimes, targets withheld | class | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000* | 0.000 | 0.000 | 7 | 0.000 | 0.000 | 7:0 | 6:0 |
| channels | observational | unique minimiser | 0.000 | 0.000* | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 2 | 0.000 | 0.000 | 0:0 | 0:0 |
| channels | pooled | unique minimiser | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000* | 0.000 | 0.000 | 7 | 0.000 | 0.000 | — | 0:0 |
| channels | regime | unique minimiser | 0.000 | 0.000 | 0.000 | 0.000* | 0.000 | 0.000 | 0.000 | 0.000 | 4 | 0.000 | 0.000 | 0:0 | 0:0 |
| channels | pooled, hidden | unique minimiser | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000* | 0.000 | 9 | 0.000 | 0.000 | 0:0 | 0:0 |
| channels | regime, hidden | unique minimiser | 0.000 | 0.000 | 0.000* | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 3 | 0.000 | 0.000 | 0:0 | — |
| channels | GES, regime 0 | class | 0.000* | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 1 | 0.000 | 0.000 | 0:0 | 0:0 |
| channels | GES, all rows | class | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000* | 0.000 | 9 | 0.000 | 0.000 | 0:0 | 0:0 |
| channels | GIES, known targets | class | 0.000 | 0.000* | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 2 | 0.000 | 0.000 | 0:0 | 0:0 |
| channels | GnIES, regimes, targets withheld | class | 0.000 | 0.000 | 0.000 | 0.000 | 0.000* | 0.000 | 0.000 | 0.000 | 5 | 0.000 | 0.000 | 0:0 | 0:0 |
| channels | GnIES, all variables declared intervened, regimes, targets withheld | class | 0.000 | 0.000 | 0.000 | 0.000 | 0.000* | 0.000 | 0.000 | 0.000 | 5 | 0.000 | 0.000 | 0:0 | 0:0 |

Columns c: share of the evaluation subsamples with a right answer, a failure counting as wrong, [k failed] the failures; a subsample that could not be drawn is a failed run of every method. * marks the c chosen on the tuning subsamples. c is the multiple of the BIC price: c γ per edge for a criterion, the BIC penalty times c for a baseline.
The headline is the total price of an edge declared in advance, c = 2 times the BIC price ln(m)/2. Beside it, the c chosen for each method on the tuning subsamples of its cell: other draws of rows from the same recordings, which share most rows with the evaluation subsamples, so the chosen c is not held out and its share on the evaluation subsamples is optimistic. The rule: the largest share of right answers (each method's own answer, see the notes), then the smallest mean structural Hamming distance to the published graph, then plain BIC (c = 1), then the smaller c; a failure counts as wrong at the largest distance, and a c at which the method failed on every tuning subsample cannot be chosen; the rule that tunes the literature baselines (baselines.best_setting).
Last columns: evaluation subsamples where only the proposed criterion is right : where only this method is, both at the declared price, a subsample of one method paired with the same subsample of the other; discordant counts without a p-value, since the subsamples of one recording are not independent.
Answers: a criterion is right when its exact minimum is unique and is the published graph (“unique minimiser”); a baseline when the class it returns is the class of the published graph (“class”), which in every cell is the published graph with every edge directed, so both answers are that graph; a class match is checked to be exact recovery on every subsample.
The subsamples of a cell are drawn from one recording, so they overlap and are not independent.

### family IV, light tunnel: the greedy search of GnIES with every variable declared intervened against the exact minimum of its likelihood, the regime likelihood with the targets hidden and an intercept per regime (own shift)

| cell | c | greedy answer = published graph | exact minimum unique = published graph | only exact right : only greedy right | greedy answer is a minimiser | J(greedy) − min J, median / smallest / largest (nats) | greedy answers with an undirected edge | failed, greedy / exact |
|---|---|---|---|---|---|---|---|---|
| main | 1 | 0.000 | 0.000 | 0:0 | 0.000 | 250.58 / 180.20 / 314.41 | 0 | 0 / 0 |
| main | 2 | 0.000 | 0.000 | 0:0 | 0.000 | 250.82 / 181.17 / 318.31 | 0 | 0 / 0 |
| main | 3 | 0.000 | 0.000 | 0:0 | 0.000 | 251.16 / 181.17 / 321.16 | 0 | 0 / 0 |
| main | 4 | 0.000 | 0.000 | 0:0 | 0.000 | 251.29 / 181.17 / 507.72 | 0 | 0 / 0 |
| main | 5 | 0.000 | 0.000 | 0:0 | 0.000 | 252.62 / 181.17 / 507.72 | 0 | 0 / 0 |
| main | 7 | 0.000 | 0.000 | 0:0 | 0.000 | 270.92 / 181.17 / 517.76 | 0 | 0 / 0 |
| main | 9 | 0.000 | 0.000 | 0:0 | 0.000 | 414.18 / 180.45 / 519.83 | 0 | 0 / 0 |
| main | 13 | 0.000 | 0.000 | 0:0 | 0.000 | 416.11 / 188.11 / 507.98 | 0 | 0 / 0 |
| colours | 1 | 0.080 | 0.200 | 13:1 | 0.190 | 11.48 / 0.00 / 26.47 | 0 | 0 / 0 |
| colours | 2 | 0.160 | 0.610 | 45:0 | 0.200 | 21.71 / 0.00 / 38.92 | 0 | 0 / 0 |
| colours | 3 | 0.190 | 0.840 | 65:0 | 0.190 | 30.25 / 0.00 / 48.08 | 0 | 0 / 0 |
| colours | 4 | 0.180 | 0.970 | 79:0 | 0.180 | 36.68 / 0.00 / 64.98 | 0 | 0 / 0 |
| colours | 5 | 0.100 | 0.980 | 88:0 | 0.100 | 38.93 / 0.00 / 243.10 | 0 | 0 / 0 |
| colours | 7 | 0.010 | 0.970 | 96:0 | 0.010 | 40.91 / 0.00 / 251.28 | 0 | 0 / 0 |
| colours | 9 | 0.000 | 0.920 | 92:0 | 0.000 | 39.47 / 7.51 / 230.87 | 0 | 0 / 0 |
| colours | 13 | 0.000 | 0.430 | 43:0 | 0.000 | 32.90 / 5.05 / 190.06 | 0 | 0 / 0 |
| large | 1 | 0.000 | 0.000 | 0:0 | 0.000 | 1253.10 / 1168.52 / 1323.89 | 0 | 0 / 0 |
| large | 2 | 0.000 | 0.000 | 0:0 | 0.000 | 1257.81 / 1173.23 / 1328.61 | 0 | 0 / 0 |
| large | 3 | 0.000 | 0.000 | 0:0 | 0.000 | 1261.86 / 1176.68 / 1333.32 | 0 | 0 / 0 |
| large | 4 | 0.000 | 0.000 | 0:0 | 0.000 | 1263.21 / 1181.40 / 1338.04 | 0 | 0 / 0 |
| large | 5 | 0.000 | 0.000 | 0:0 | 0.000 | 1263.37 / 1186.11 / 1342.76 | 0 | 0 / 0 |
| large | 7 | 0.000 | 0.000 | 0:0 | 0.000 | 1261.94 / 1190.01 / 1352.19 | 0 | 0 / 0 |
| large | 9 | 0.000 | 0.000 | 0:0 | 0.000 | 1261.81 / 1190.01 / 1355.20 | 0 | 0 / 0 |
| large | 13 | 0.000 | 0.000 | 0:0 | 0.000 | 1261.81 / 1190.01 / 1355.20 | 0 | 0 / 0 |
| channels | 1 | 0.000 | 0.000 | 0:0 | 0.000 | 1005.29 / 27.25 / 1149.96 | 0 | 0 / 0 |
| channels | 2 | 0.000 | 0.000 | 0:0 | 0.000 | 1017.50 / 31.29 / 1149.96 | 0 | 0 / 0 |
| channels | 3 | 0.000 | 0.000 | 0:0 | 0.000 | 1017.97 / 35.32 / 1148.65 | 0 | 0 / 0 |
| channels | 4 | 0.000 | 0.000 | 0:0 | 0.000 | 1021.43 / 290.94 / 1142.47 | 0 | 0 / 0 |
| channels | 5 | 0.000 | 0.000 | 0:0 | 0.000 | 1019.37 / 278.83 / 1189.76 | 0 | 0 / 0 |
| channels | 7 | 0.000 | 0.000 | 0:0 | 0.000 | 1030.97 / 254.62 / 1225.51 | 0 | 0 / 0 |
| channels | 9 | 0.000 | 0.000 | 0:0 | 0.000 | 1130.20 / 237.45 / 1276.92 | 0 | 0 / 0 |
| channels | 13 | 0.000 | 0.000 | 0:0 | 0.000 | 1122.19 / 486.73 / 1270.28 | 0 | 0 / 0 |

Both losses are this library's fit of the likelihood (the alternation of the coefficients and the noise variances from several starts until convergence), not the values that the package computed during its search: J of the greedy answer comes from the local scores that part 5 stores, at the c of the row. The price of an edge is c · ln(N)/2 on both sides, N all rows of the subsample, as checked against the rows that GnIES saw.
The greedy answer is a minimiser when its J ties the exact minimum within the tolerance of the exact minimum; a greedy answer below the exact minimum beyond it is an error. An answer with an undirected edge stands for several DAGs: it is not a minimiser and has no J; such answers are counted over every subsample where GnIES answered, whether or not the exact minimum ran. The gap is over the subsamples where both ran and the answer is a DAG, [k] their number when it is smaller.
Shares count a failed run as no success, [k failed] the failures: of GnIES, of the exact minimum, and of either for “is a minimiser”. Discordant counts: subsamples where only the exact minimum is unique and is the published graph : where only the greedy answer is that graph, a subsample paired with itself by number and digest; no p-value, since the subsamples of one recording are not independent.
The subsamples of a cell are drawn from one recording, so they overlap and are not independent.

### family IV, light tunnel, tuning subsamples: failures and timeouts (part: variant, cause, count)

| variant | cause | count |
|---|---|---|
| none |  | 0 |

### family IV, light tunnel, tuning subsamples: not run, the design is refused (part: variant, cause, count)

| variant | cause | count |
|---|---|---|
| none |  | 0 |
