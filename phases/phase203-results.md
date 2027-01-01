# Phase 203 | Does a short observation remove the dependence on distant modes?

[Plan](phase203-plan.md) · [Response](../scripts/phase203.py) · [Checks](../scripts/phase203_check.py) · [Figure](../scripts/phase203_plot.py)

**No fixed observation window passed the 1% radius test.** Imposing a
small change in the common angular velocity acts on fluctuations already
present across the whole box. Much of the volume dependence appears in
the immediate response. Measuring for less time suppresses only the
delayed part. A local disturbance with finite propagation time remains
an open question.

![Duration dependence at upper scale 2](../data/phase203/duration.png)

## What was measured

Use the projected [201](phase201-results.md) modes, background and
[202](phase202-results.md) upper frequency weights. No lower frequency
filter is used. The initial state is the oscillator ground state in
each box. Impose a weak angular velocity step from zero and compute the
Gaussian fluctuation correction to angular momentum per imposed angular
velocity, in the same reduced units as before. Retain the global
collective coordinate outside the oscillator sum. This is a prescribed
drive, not a calculation of free spin or rest mass.

The probe can read the magnetic response uniformly or with the Phase
202 width-2 envelope. Only the readout is localized. The Maxwell kernel
is still instantaneous and the finite-box matter modes are standing
waves. Retardation here applies to the oscillator response. We have not
solved a radiating initial-value problem with outgoing boundaries.

## The time-dependent vertices

Let $y,z$ be unit-mass polar and axial coordinates of frequencies
$w,\nu$. The angular velocity multiplies $D y\dot z+E z\dot y$.
The static calculation fixes $T=D-E$ but dropping a total derivative
for a time-dependent rotation would miss a term proportional to its
time derivative. Use Cartesian geodesic displacements in the rotating
frame and reconstruct the coefficient of $y\dot z$ before integrating
by parts in time.

In the [201 notation](phase201-results.md) let $X=\alpha ca+\beta b$,
$\delta\rho=(pa)'-L\rho b/S$ and
$U=(\alpha\delta\rho-\rho X/S)/S$. The second term accounts for
the change of transverse field amplitude in converting Cartesian
velocity to angular speed. With $t$ the axial mode profile,

$$
D=\int t[x^2X+A U+\alpha\rho G_k\delta\rho/S]\,dx,\quad
D_g=\int t g U\,dx .
$$

Then $E=D-T$ and $E_g=D_g-Q_g$, where $Q_g$ is the static probe
vertex. As a sensitivity check the columns labelled skew use the
alternative drive $D=-E=T/2$. It has the same static response but
changes the finite-time coupling.

## Delayed and immediate contributions

Write $s=w+\nu$ and $P=(\nu D+w E)^2/(2w\nu s)$. This spectral
weight follows from the matrix element of $D y p_z+E z p_y$ between
the vacuum and the one-quantum pair. The canonical momentum shifts give

$$
P-\frac{D^2}{2w}-\frac{E^2}{2\nu}=-\frac{T^2}{2s}.
$$

The code checks this identity for every pair and the corresponding
bilinear identity for each magnetic probe. For the latter replace the
second factor in the numerator of $P$ by $\nu D_g+w E_g$.
Equal-frequency free rotation partners have $D=-E$, hence no delayed
term. The direct and contact terms cancel in the complete free blocks.

For complex frequency $\zeta$ in the upper half-plane, the retarded
susceptibility in this projection is

$$
\chi(\zeta)=\chi_{\rm static}+
\sum P\,\frac{\zeta^2}{s^2-\zeta^2}.
$$

The sum includes the same upper weights on both legs as Phase 202.
For a step at time zero the response is $\chi_{\rm static}-\sum P\cos(st)$.
Averaging the step gives $\chi_{\rm static}-\sum P K(s,T)$, with

* $K=\sin(sT)/(sT)$ for a rectangular exposure from 0 to $T$.
* $K=1/(1+s^2T^2)$ for normalized exponential weighting with mean $T$.

The immediate value is $\chi_{\rm static}-\sum P$. The static result
agrees with Phase 202 within the registered numerical checks. Independent
[canonical covariance evolution](../data/phase203/covariance.csv) verifies
the delayed step averages for two unequal-frequency pairs and a free
rotation pair to absolute tolerance $10^{-10}$.

## Numerical results

At upper scale 2, spacing 0.1, the static increase from radii 64 to 128
is 0.10395. The immediate part contributes 0.08001, or 77.0%. The skew
drive gives 0.08133. This is a property of the globally prepared state and
drive. It does not demonstrate faster-than-light propagation.

| Observation | Radius 64 | Radius 128 | Share of static increase |
|---|---:|---:|---:|
| Immediate | 0.38000 | 0.46000 | 77.0% |
| Rectangular, 0.25 | 0.38220 | 0.46258 | 77.3% |
| Rectangular, 1 | 0.40446 | 0.48958 | 81.9% |
| Exponential, 1 | 0.41970 | 0.51080 | 87.6% |
| Rectangular, 4 | 0.44263 | 0.54340 | 96.9% |
| Rectangular, 16 | 0.44439 | 0.54823 | 99.9% |
| Static | 0.44432 | 0.54827 | 100% |

[All time windows](../data/phase203/time.csv) · [Stability](../data/phase203/stability.csv)

Nine fixed durations from 0.25 to 64, two window shapes and three
upper scales give 54 tests. Halving spacing at radius 64 changes the
results by 0.53–0.95%. Doubling radius at spacing 0.1 changes them by
15.8–22.1%, relative to the larger result. Scaling the duration as
$R/4$ retains 99.96% of the static increase at upper scale 2.
At rectangular duration 1 the uniform and local magnetic corrections
change by −0.00670 and −0.00719 respectively. A localized readout
still sees the box dependence of this global drive.

## Is there an internal clock?

The [lowest retained pair frequency](../data/phase203/clocks.csv)
times radius falls from 9.086 to 9.000. Its inverse grows with the
box. At upper scale 2 the exponential window needed to capture 90%
of the delayed part grows from approximately 1.92 to 3.62 model time
units. At radius 128 it varies from 5.74 to 2.37 as the upper scale
moves from 1 to 4. These are log-time interpolations between sampled
windows, not lifetimes.

At the real part of the [168 radial pole](phase168-results.md),
frequency 1.3944381, upper scale 2 and resolution 0.1, the
[complex correction](../data/phase203/complex.csv) changes from
$0.41655+0.06734i$ at radius 64 to $0.49844+0.08968i$ at 128.
The imaginary part is resolution-broadened spectral weight, not
an outgoing radiation rate. The sampled response supplies no
boundary-independent clock. A finite scan cannot rule out all other
time scales or determine an infinite-volume limit.

## Decision

The low-frequency filter in Phase 202 removed components of the
prepared state from the sum. A short observation leaves their
immediate contribution intact. The next distinct experiment is to
apply a spatially compact torque and measure a local current using
propagating fields. Compare identical interior initial data before
a signal can return from either wall. That would separate causal
participation from the choice of a global ground state.

The earlier limits on angular projection, [quantum spread](phase199-results.md)
and [electric size](phase196-results.md) remain.

## Reproduction

Run from the repository root with NumPy, SciPy and Matplotlib.

~~~text
python -B scripts/phase203.py data/phase203
python -B scripts/phase203_check.py data/phase203
python -B scripts/phase203_plot.py data/phase203
~~~

A clean Git archive reproduced all five numerical tables after line-ending normalization.
