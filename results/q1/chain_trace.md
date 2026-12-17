### Family I. Metropolis–Hastings on the damped wave

| model | row | base | level | regression rows | candidate edges | graphs | minimum loss | minimisers | minimiser is generating | π of minimiser | steps per chain |
|---|---|---|---|---|---|---|---|---|---|---|---|
| eq08 | 1680 | 0 | 0 | 128 | 10 | 1024 | 141.396807 | 1 | yes | 0.933639 | 320 |

### Chains

| chain | start | edges at start | initial loss gap | first step at minimum | share after first quarter | accepted | departures from minimum | drawn |
|---|---|---|---|---|---|---|---|---|
| 1 | empty | 0 | 42472.3 | 45 | 0.975 | 11 | 1 | no |
| 2 | random | 4 | 31414.3 | 41 | 1.000 | 7 | 0 | yes |
| 3 | random | 2 | 15536.4 | 32 | 1.000 | 7 | 0 | no |
| 4 | random | 6 | 871.4 | 11 | 0.825 | 13 | 2 | no |

Step 0 is the start. The loss gap is the loss above the exact minimum. The share counts steps 81 through 320 at the minimum, including repeats.

### Successive lowest losses of chain 2

| step | loss gap | extra edges | missing generating edges | drawn |
|---|---|---|---|---|
| 0 | 31414.3 | u -> u_t, u_x -> u_t, u_x -> v_t | v -> u_t, u_xx -> v_t | yes |
| 5 | 14973.7 | u -> u_t, u_x -> u_t, u_x -> v_t | u_xx -> v_t | yes |
| 8 | 8716.2 | u -> u_t, u_x -> u_t, u -> v_t, u_x -> v_t | u_xx -> v_t | yes |
| 9 | 8711.4 | u -> u_t, u -> v_t, u_x -> v_t | u_xx -> v_t | yes |
| 11 | 8707.3 | u -> v_t, u_x -> v_t | u_xx -> v_t | no |
| 17 | 9.6 | u -> v_t, u_x -> v_t | — | yes |
| 24 | 4.9 | u -> v_t | — | no |
| 41 | 0.0 | — | — | yes |

The figure keeps the start, the last record and up to four other records with the largest drops from the preceding record. Earlier steps win ties.
The axes are linear up to step 5 and loss gap 10, then logarithmic.

### Generating equations and lowest-loss fit of chain 2

| generating | lowest loss, fitted |
|---|---|
| u_t = 1.000 v | u_t = 0.999 v |
| v_t = -0.520 v + 1.450 u_xx | v_t = -0.522 v + 1.434 u_xx |
