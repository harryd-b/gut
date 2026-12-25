# Phase 237 | Can vacuum winding fluctuations set the electromagnetic coupling?

Closed currents appear spontaneously in this lattice ensemble. Their local
response depends on how the same winding is represented. The naive refinement
also gives a large longitudinal response. Neither an electromagnetic stiffness
nor a value of alpha follows.

## What was sampled

Phase 236 related a compact loop's response to its projected area. Here we
test the missing statistical weight using one candidate discretization of
Phase 161. Each site has invariant measure on the unit three-sphere, with
periodic Euclidean weight proportional to exp[-beta sum(1-U_x.U_next)] over
positive links, beta=(af)^2. This choice is an assumption. No loops, electric
charge, Maxwell term or measured coupling were inserted.

Eight chains per case used four uniform aligned starts and four random starts,
200 checkerboard Metropolis and overrelaxation sweeps for warmup, then 64
measurements spaced by five sweeps. The beta=0 control used fresh independent
fields. Errors below are delete-one-chain jackknife standard errors. Cold and
hot link means agree within 0.01. Slow global rotations remain a concern.
For example at L=12 the two poles separately give 0.00301 and 0.000415
for the lowest-mode ratio, despite target symmetry. Treat magnitudes as
exploratory. Agreement in local energy cannot establish mixing of rare events.

## What counts as winding

Each oriented three-face is split into six tetrahedra. Count signed crossings
of either target ray (+e0 or -e0) under linear interpolation and radial
projection. The two counts J+ and J- give the same total degree on a closed
regular slice. Their forward lattice divergences agree cell by cell in every
primary sample. A nonzero value is a boundary degree obstructing continuous
extension through that cell. It signals failure of this conserved-current
description. It says nothing about physical violation of charge conservation.

The Phase 207 static texture and its inverse give +1 and -1 on every slice
at both poles after excluding numerically degenerate tetrahedra. The smooth
determinant approximation gives only +/-0.627 and serves as a diagnostic.
Independent random sites give 0.124922 crossings per tetrahedron for either
ray combined, against 1/8 from the eight equally likely relative vertex signs.

## Spectral tests

For J=(J+ + J-)/2 subtract the ensemble mean Fourier amplitude, normalize by
sqrt(volume) and average the variance over 12 transverse or four longitudinal
axial components. Define R=P_T/[4 sin^2(pi n/L)]. A local Maxwell response
would require a stable low-momentum R and vanishing longitudinal power.
These ratios are diagnostics in lattice units.

| L | beta | defective cells (%) | R at n=1 | R at n=2 | P_L/P_T at n=1 |
|---:|---:|---:|---:|---:|---:|
| 6 | 1 | 0.0163 | 0.000555 +/- 0.000138 | 0.000539 | 0.039 |
| 8 | 1 | 0.0212 | 0.000713 +/- 0.000242 | 0.000618 | 0.062 |
| 12 | 1 | 0.0223 | 0.000906 +/- 0.000241 | 0.000830 | 0.118 |
| 8 | 2.25 | 0 observed | 0.00000311 +/- 0.00000202 | 0.00000319 | 0 |
| 16 | 0.5625 | 26.25 | 0.25817 +/- 0.00264 | 0.07275 | 0.986 |
| 8 | 0 | 43.70 | 0.13613 +/- 0.00206 | 0.04539 | 0.956 |

At beta=1 the two momenta look similar, and volume differences in R are
inconclusive. Yet even rare defects contribute appreciable longitudinal
power at long wavelength. At fixed bare L sqrt(beta)=12 the sequence
8,12,16 changes mean magnetization from 0.889 to 0.706 to 0.0165.
It does not hold a measured physical scale fixed. The largest signal
resembles the rough control. This rules out using this sequence as evidence
for convergence and leaves other continuum trajectories open.

## A normalization test independent of the scale problem

D=(J+ - J-)/2 has zero total winding on every regular closed slice and
zero divergence. Nevertheless at L=12, beta=1 its R is 0.000809, comparable
to 0.000906 for J. The exact variance identity

    [R(J+) + R(J-)]/2 = R(J) + R(D)

means that averaging the two single-pole responses gives 1.89 times the
response of the averaged current here. At beta=1 the factors at L=6 and 8
are 1.95 and 1.94. This is a paired comparison on identical fields.
Even when total winding agrees, a conserved addition can change the local
response. A physical coupling prescription must select the current.

## Independent connectivity check

With independent seeds, eight random starts, 300 warmup sweeps and 48
samples spaced by seven sweeps, choose a uniform random target pole and
its antipode per field. Count connected dual-link components separately
at each pole. Require exact balance at every vertex of a closed component.
At beta=1 the fractions of absolute link weight in closed components were
97.2%, 96.0% and 76.6% for L=6,8,12. At L=12, 21,990 of 42,446 closed
components had the minimum four links. All closed components had zero net
wrapping in these runs, including the beta=2.25 check. Components can
contain several cycles. These counts neither measure the fraction of power
from small loops nor establish particle worldlines.

## Next discriminating experiment

Sample with zero boundary degree enforced during updates and test mixing
between allowed configurations. Match an independently measured finite-volume
scale across resolutions. Compare the target-sphere averaged current against
single-pole responses on the same fields. Require a conserved, nonzero
low-momentum limit and a framework-derived choice of source before converting
any response to alpha.

## Reproduction

Run python -B scripts/phase237_summary.py with NumPy to regenerate the three
summary CSVs from data/phase237/case*.npz and clusters.csv. The archives
retain observables and Fourier amplitudes, excluding full fields. To resample,
run scripts/phase237.py and scripts/phase237_clusters.py first with Python,
NumPy, SciPy and PyTorch. The original runs used CUDA. Seeds are in the
scripts and exact random streams can vary with device.
