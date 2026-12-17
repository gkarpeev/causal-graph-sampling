# What the light tunnel measures

**Visual supplement to “Causal graph selection as an inverse problem”**

At one end of a long chamber, a source emits red, green and blue light.
Two rotatable polarisers lie across the beam. The first selects a
polarisation direction. Rotating the second relative to the first
changes the intensity beyond the pair. Three sensors sample the light
at different points along its path.

![The apparatus and six selected variables](../results/q1/physics/en/tunnel.png)

The six nodes are the brightness commands R, G and B, a current reading
at the source, and infrared readings before and between the polarisers.
The grey sensor beyond both polarisers lies outside the selected graph.
These six variables let us study the response to source commands.
Testing the transmission law for the pair of polarisers would require
other variables.

## One vertical line marks one measurement

![First 20 measurements of the reference recording in order](../results/q1/physics/en/tunnel.gif)

In the first frame the commands are 72, 18 and 60. The three
instruments read 72, 14,377 and 1,767. These are raw counts.
Converting them to physical units would require calibration.
Each new frame shows a new configuration. The first 20 rows of
`uniform_reference.csv` span about 7.6 seconds and play at half speed.

## Two ways of changing a reading

We compare medians from three complete recordings. One experiment
shifts the range of red commands. The other changes the exposure of
IR 1. The sampling protocol for the other controls stays the same.

| Setting | Rows | Red range | IR 1 exposure code | Current | IR 1 | IR 2 |
|:---|---:|---:|---:|---:|---:|---:|
| Reference | 10,000 | 0–85 | 3 | 73 | 9,837 | 1,464.5 |
| Brighter red | 1,000 | 86–170 | 3 | 84 | 22,456 | 3,300.5 |
| Shorter exposure | 1,000 | 0–85 | 1 | 73 | 2,367 | 1,455.5 |

All three medians rise with the brighter red range. In the second
experiment we shortened the exposure of IR 1. Its readings changed
the most. If the intervention target (IR 1) is known, we exclude that
regime from the regression for IR 1. If the target is unknown, we use
all rows and fit a separate residual variance in each regime. The medians describe separate series of measurements.
Rows from different series are unpaired.

## From the apparatus to the graph

![Reference and extra edges in two choices of sensors](../results/q1/figures/en/chambers_graph.png)

On the left, nine black arrows connect the three commands to three
readouts. Line width represents the fraction of subsamples in which
the method selected an edge. On the right we also use the visible
channel of each of the first two sensors. Extra links appear between channels
of the same sensor. The channels share light sources, including local
LEDs whose settings lie outside the graph. The additional edge alone
cannot establish that one instrument influences another.

## From a wave to its equation

![A moving time slice and the corresponding wave profile](../results/q1/physics/en/wave.gif)

This is the wave before measurement noise. Colour on the left encodes
displacement on a periodic interval. The right panel shows the spatial
profile at the highlighted time. We display every fourth time slice out
of 257. This is the first realisation of `eq08`, used to trace graph
search in the paper.

The algorithm receives noisy displacements and velocities. The selected
graph recovers both contributions to acceleration. It estimates the
coefficient of velocity as −0.522 (true value −0.520) and that of
curvature as 1.434 (true value 1.450). The initial profile contains
several spatial harmonics, making displacement and curvature
distinguishable in this recording.

## How to read the two trajectories

![Wave and two coupled masses after the initial transient](../results/q1/physics/en/mechanisms.png)

An external force drives the first mass. The coupling spring responds
to the difference in displacement and the damper to the difference in
velocity. These forces act with opposite signs on the two masses.
Lines show motion after the transient in system 1000, with integration
step 0.02. Circles and squares denote observations spaced 5.4 model
time units apart. The graph links simultaneous measurements.

## Sources and reproduction

The diagram and plots use the
[apparatus description](https://doi.org/10.1038/s42256-024-00964-x)
and [recordings by Gamella, Peters and Bühlmann](https://github.com/juangamella/causal-chamber/tree/main/datasets/lt_interventions_standard_v1)
from `lt_interventions_standard_v1`,
[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
A [photograph of the instrument](https://proceedings.mlr.press/v267/gamella25a.html)
appears on page two of the paper by Gamella, Bing and Runge.
In the accompanying code, `scripts/make_q1_physics.py` reproduces the
physical illustrations, animations and `tunnel_medians.csv`.
