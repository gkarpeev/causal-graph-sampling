### Family I. Equations on the first base sample at level 0

| model | generating | doubled edge price | R² | same graph | minimisers | SINDy tuned | SINDy default | rows |
|---|---|---|---|---|---|---|---|---|
| eq08 | u_t = 1.000 v | u_t = 0.999 v | 0.9976 | yes | 1 | v | v | 128 |
| eq08 | v_t = -0.520 v + 1.450 u_xx | v_t = -0.522 v + 1.434 u_xx | 0.9960 | yes | 1 | v, u_xx | u, u_xx | 128 |
| eq05 | u_t = 1.000 v | u_t = 0.997 v | 0.9947 | yes | 1 | v | v | 64 |
| eq05 | v_t = -0.394 u - 0.258 v + 0.516 f | v_t = -0.394 u - 0.258 v + 0.516 f | 0.9992 | yes | 1 | u, v, f | u, v, f | 64 |
| lab06-rlc | u_t = 1.000 v | u_t = 0.975 v | 0.9558 | yes | 1 | v | v | 64 |
| lab06-rlc | v_t = -1.000 u - 0.316 v + 1.000 f | v_t = -1.018 u - 0.323 v + 1.017 f | 0.9950 | yes | 1 | u, v, f | u, f | 64 |
| lab01-navier-stokes | u_t = 0.063 u_xx - 1.000 u*u_x - 1.000 v_x | u_t = 0.063 u_xx - 0.992 u*u_x - 0.989 v_x | 0.9967 | yes | 1 | u_xx, u*u_x, v_x | 0 | 256 |
| lab09-heat | u_t = -0.100 u + 0.493 u_xx | u_t = -0.017 u_x + 0.542 u_xx | 0.9987 | no | 1 | u_xx | u_xx | 64 |
| lab02-turbine | u_t = 0.001 u_xx - 1.000 u*u_x | u_t = 0.068 u - 0.496 u_x | 0.5896 | no | 1 | u, u_x, u*u_x | u_x, u*u_x | 108 |

The selected graph is the first minimiser in enumeration order. Equality and the number of minimisers refer to the whole graph. R² is 1 − RSS / (yᵀy) for this child.
SINDy uses the original columns and reports terms only (0 for none). Tuning uses all other models. The default uses threshold 0.1 and ridge weight 0.05.
