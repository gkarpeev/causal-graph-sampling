### family I, equations: (i) the graph is the true graph (share of samples)

| method | synthetic (2640) | lab (1696) | all (4336) |
|---|---|---|---|
| STLSQ default (threshold 0.1, α 0.05), columns as they are | 0.250 | 0.354 | 0.291 |
| STLSQ default (threshold 0.1, α 0.05), unit-norm columns | 0.508 | 0.453 | 0.487 |
| STLSQ tuned, the model left out, columns as they are | 0.639 | 0.805 | 0.704 |
| STLSQ tuned, the model left out, unit-norm columns | 0.484 | 0.606 | 0.532 |
| criterion stability term | 0.910 | 0.835 | 0.881 |
| criterion no stability term | 0.809 | 0.761 | 0.790 |
| criterion doubled edge price | 0.920 | 0.841 | 0.889 |

STLSQ (pysindy) on the weak-form rows of the criteria, each child apart; its graph is the union over the children of the terms with a nonzero coefficient. Default: pysindy's threshold 0.1 and ridge weight 0.05. Tuned: for the samples of a model, among the settings of the grid that gave a fit on a sample of the other models, the one with the largest share of true graphs on the samples of all other models (then the smallest mean Hamming distance, then the default, then grid order); a failed fit on one of those samples counts as a wrong graph at distance 12, all candidate edges of the family, whatever the number of edges available in that sample; with no such setting the model has no tuned setting and its samples are failed runs. Unit norm: the terms and the target of a child scaled to unit norm, so that the threshold is a share of the target's norm. Criterion: right when the true graph is its unique exact minimiser, a tie with another graph counted as a miss, as in the tables of the exact minimisers of the equations; its distances are those of the first graph of least loss in the order of enumeration. Both sides on the same weak-form rows, sample by sample (their digests agree).
Grid: threshold 0.002, 0.005, 0.01, 0.02, 0.05, 0.1, 0.2, 0.5, 1, 2; ridge weight 0, 0.005, 0.05.
A share of successes counts a failure or timeout as no success, [k failed] their number. Other cells are means over the runs that finished, [k] their number when it is smaller.
Warnings of fits that stayed usable: 0 (0 distinct, kept in the record of the part), the fit of each child apart, also where the fit of another child of the sample failed. A fit fails on an exception, on a warning other than a notice about the interface of a package (DeprecationWarning, PendingDeprecationWarning, FutureWarning: the warnings kept), on a coefficient that is not finite, and on terms with a nonzero coefficient that are not the support of the refit. The warning by which STLSQ says, word for word, that the threshold removed every term of a child is an answer, the empty set of terms.

### family I, equations: (ii) the graph is the true graph, by model

| model | kind | samples | default, as they are | default, unit norm | tuned, as they are | tuned, unit norm | stability term | no stability term | doubled edge price |
|---|---|---|---|---|---|---|---|---|---|
| eq01 | synthetic | 240 | 0.000 | 0.200 | 0.642 | 0.008 | 0.958 | 0.833 | 0.979 |
| eq02 | synthetic | 240 | 0.000 | 0.050 | 0.017 | 0.021 | 0.650 | 0.646 | 0.625 |
| eq03 | synthetic | 240 | 0.658 | 0.354 | 0.988 | 0.454 | 0.996 | 0.896 | 0.996 |
| eq04 | synthetic | 240 | 0.525 | 0.950 | 0.883 | 0.871 | 0.975 | 0.808 | 0.979 |
| eq05 | synthetic | 240 | 0.838 | 0.621 | 0.983 | 0.800 | 0.958 | 0.908 | 0.975 |
| eq06 | synthetic | 240 | 0.254 | 0.171 | 0.679 | 0.275 | 0.887 | 0.846 | 0.887 |
| eq07 | synthetic | 240 | 0.129 | 0.867 | 0.675 | 0.871 | 0.942 | 0.787 | 0.979 |
| eq08 | synthetic | 240 | 0.000 | 0.767 | 0.583 | 0.825 | 0.921 | 0.700 | 0.942 |
| eq09 | synthetic | 240 | 0.000 | 0.463 | 0.542 | 0.196 | 0.904 | 0.867 | 0.900 |
| eq10 | synthetic | 240 | 0.350 | 0.996 | 0.854 | 0.996 | 0.971 | 0.846 | 1.000 |
| eq11 | synthetic | 240 | 0.000 | 0.154 | 0.188 | 0.004 | 0.850 | 0.758 | 0.854 |
| lab01-navier-stokes | lab | 240 | 0.000 | 0.854 | 0.996 | 0.996 | 0.988 | 0.917 | 1.000 |
| lab02-turbine | lab | 80 | 0.037 | 0.050 | 0.062 | 0.062 | 0.200 | 0.200 | 0.050 |
| lab04-maxwell | lab | 240 | 1.000 | 1.000 | 1.000 | 1.000 | 0.963 | 0.842 | 0.988 |
| lab06-rlc | lab | 240 | 0.946 | 0.671 | 1.000 | 0.896 | 1.000 | 0.950 | 1.000 |
| lab08-wave | lab | 240 | 0.000 | 0.000 | 0.975 | 1.000 | 0.929 | 0.838 | 0.963 |
| lab09-heat | lab | 240 | 0.000 | 0.338 | 0.637 | 0.071 | 0.608 | 0.613 | 0.608 |
| lab09-membrane | lab | 240 | 0.000 | 0.000 | 0.613 | 0.000 | 0.933 | 0.842 | 0.938 |
| lab10-maze | lab | 112 | 0.875 | 0.188 | 0.562 | 0.259 | 0.366 | 0.205 | 0.384 |
| lab11-euler | lab | 64 | 0.500 | 0.891 | 0.703 | 0.672 | 0.906 | 0.812 | 0.953 |

Columns as the rows of (i).
A share of successes counts a failure or timeout as no success, [k failed] their number. Other cells are means over the runs that finished, [k] their number when it is smaller.

### family I, equations: (iii) McNemar, tuned STLSQ against each criterion

| STLSQ | criterion | synthetic | lab | all |
|---|---|---|---|---|
| STLSQ tuned, the model left out, columns as they are | criterion stability term | 22:381 p=<1e-4 | 57:76 p=0.12 | 79:457 p=<1e-4 |
| STLSQ tuned, the model left out, columns as they are | criterion no stability term | 113:291 p=<1e-4 | 114:66 p=0.00043 | 227:357 p=<1e-4 |
| STLSQ tuned, the model left out, columns as they are | criterion doubled edge price | 9:392 p=<1e-4 | 45:76 p=0.0062 | 54:468 p=<1e-4 |
| STLSQ tuned, the model left out, unit-norm columns | criterion stability term | 22:399 p=<1e-4 | 28:163 p=<1e-4 | 50:562 p=<1e-4 |
| STLSQ tuned, the model left out, unit-norm columns | criterion no stability term | 114:357 p=<1e-4 | 83:142 p=0.0001 | 197:499 p=<1e-4 |
| STLSQ tuned, the model left out, unit-norm columns | criterion doubled edge price | 8:406 p=<1e-4 | 14:161 p=<1e-4 | 22:567 p=<1e-4 |

a:b = base samples where STLSQ gives the true graph on more copies : where the criterion does; the same samples on both sides.
Paired by base sample, the unit of every paired test here: the copies of a base at its levels share the simulated fields, so they are not independent. A base counts for a variant when the variant recovers the truth on more of its copies than the other does, as a tie when on as many; a:b counts bases. McNemar pairs every sample with a reference on which both rows were run, a failed run counted as a wrong answer: [a / b failed] counts the failed runs of each side, [n] the base samples paired when fewer than the column holds. Numbers are paired as their means over the copies of a base. Base samples of one group still share data. McNemar's p-values are exact two-sided; no p-value is corrected for the number of comparisons.
Base samples per column: synthetic 660, lab 424, all 1084

### family I, equations: (iii) Hamming distance / precision / recall of the edges, means

| method | synthetic (2640) | lab (1696) | all (4336) |
|---|---|---|---|
| STLSQ default (threshold 0.1, α 0.05), columns as they are | 1.33 / 0.915 / 0.566 | 1.17 / 0.836 / 0.651 | 1.26 / 0.884 / 0.599 |
| STLSQ default (threshold 0.1, α 0.05), unit-norm columns | 0.86 / 0.860 / 0.923 | 0.75 / 0.769 / 0.907 | 0.82 / 0.824 / 0.917 |
| STLSQ tuned, the model left out, columns as they are | 0.75 / 0.884 / 0.924 | 0.25 / 0.923 / 0.982 | 0.55 / 0.899 / 0.947 |
| STLSQ tuned, the model left out, unit-norm columns | 1.43 / 0.782 / 0.961 | 0.48 / 0.937 / 0.851 | 1.06 / 0.843 / 0.918 |
| criterion stability term | 0.10 / 0.985 / 0.977 | 0.23 / 0.939 / 0.943 | 0.15 / 0.967 / 0.963 |
| criterion no stability term | 0.23 / 0.947 / 0.982 | 0.31 / 0.903 / 0.959 | 0.26 / 0.930 / 0.973 |
| criterion doubled edge price | 0.09 / 0.991 / 0.973 | 0.21 / 0.948 / 0.937 | 0.14 / 0.974 / 0.959 |

Over the 12 candidate edges; precision is 1 when no edge is returned, recall 1 when the truth has none.
A share of successes counts a failure or timeout as no success, [k failed] their number. Other cells are means over the runs that finished, [k] their number when it is smaller.

### family I, equations: (iv) the setting chosen for each model, on the samples of the other models

| model | kind | tuned, columns as they are | tuned, unit-norm columns |
|---|---|---|---|
| eq01 | synthetic | threshold 0.05, α 0 | threshold 0.05, α 0 |
| eq02 | synthetic | threshold 0.05, α 0 | threshold 0.05, α 0 |
| eq03 | synthetic | threshold 0.05, α 0 | threshold 0.1, α 0.005 |
| eq04 | synthetic | threshold 0.05, α 0 | threshold 0.05, α 0 |
| eq05 | synthetic | threshold 0.05, α 0 | threshold 0.1, α 0.005 |
| eq06 | synthetic | threshold 0.05, α 0 | threshold 0.1, α 0.005 |
| eq07 | synthetic | threshold 0.05, α 0 | threshold 0.05, α 0 |
| eq08 | synthetic | threshold 0.05, α 0 | threshold 0.05, α 0 |
| eq09 | synthetic | threshold 0.05, α 0 | threshold 0.05, α 0 |
| eq10 | synthetic | threshold 0.05, α 0 | threshold 0.1, α 0.005 |
| eq11 | synthetic | threshold 0.05, α 0 | threshold 0.05, α 0 |
| lab01-navier-stokes | lab | threshold 0.05, α 0 | threshold 0.1, α 0.005 |
| lab02-turbine | lab | threshold 0.05, α 0 | threshold 0.1, α 0.005 |
| lab04-maxwell | lab | threshold 0.05, α 0 | threshold 0.1, α 0.005 |
| lab06-rlc | lab | threshold 0.05, α 0 | threshold 0.05, α 0 |
| lab08-wave | lab | threshold 0.05, α 0 | threshold 0.1, α 0.005 |
| lab09-heat | lab | threshold 0.05, α 0 | threshold 0.2, α 0 |
| lab09-membrane | lab | threshold 0.05, α 0 | threshold 0.1, α 0.005 |
| lab10-maze | lab | threshold 0.05, α 0 | threshold 0.1, α 0.005 |
| lab11-euler | lab | threshold 0.05, α 0 | threshold 0.05, α 0 |

Default: threshold 0.1, α 0.05.

### family I, equations: failures (variant, cause, count)

| variant | cause | count |
|---|---|---|
| none |  | 0 |
