# Phase 182 | Which clock and which stability?

## A time change alone

Let a mode evolve as $\exp[-(\gamma+i\omega)\tau(t)]$ for a
strictly increasing internal time. Over any complete cycle the
internal time advances by $2\pi/\omega$. The amplitude ratio is
$\exp(-2\pi\gamma/\omega)$ regardless of how nonuniformly the
clock runs. The observed frequency and amplitude decay rate both
acquire the same factor $d\tau/dt$. A clock that nearly stops can
preserve amplitude while nearly stopping the observed oscillation.
It cannot keep the observed frequency fixed and supply extra cycles.

A spatially varying geometry can change propagation independently
of this reparametrization. That is why the [trapping calculation](phase182-trapping.md)
can increase the number of cycles. A slow central clock by itself
does not predict this effect.

## What modular dynamics can fix here

In the existing [two-window calculation](phase170-results.md), the
gap autocorrelation is a positive mixture of decaying Gaussians.
It cannot be a ringing carrier. The [moment argument](phase170-coupling.md)
gives $b_2/b_1\ge\sqrt{2}$ for the first two links generated from
this vector. Rescaling modular time multiplies both by the same
factor. It does not generate a parametrically weak second link.
The [radial covariance calculation](phase171-results.md) also leaves
the retarded propagation unchanged when only the stationary covariance
changes and the quadratic operator stays fixed.

More generally, if a stationary correlation satisfies detailed balance
$S(-\omega)=e^{-\beta\omega} S(\omega)$, the relation alone leaves the
absolute weight unspecified. Multiplication by any positive even
function leaves that ratio unchanged. This algebraic observation is
about the insufficiency of detailed balance alone. A specified algebra,
state and observable can impose further constraints. There is still
no derived map from the project's modular observables to a suppressed
radiative matrix element at fixed physical frequency. No rate was
chosen to compensate for this missing input.

## Infrared and other freely propagating photons

Consider the [161 action](phase161-equations.md) on fixed Minkowski
space without matter excitations. For constant U the winding current
and its first variation vanish, since they contain respectively three
and at least two background derivatives. Therefore constant U and
**any source-free Maxwell solution** solve the full classical matter
equations exactly. In transverse gauge each Fourier component obeys
$\ddot A_\perp+|\mathbf k|^2 A_\perp=0$ in natural units. The two
physical polarizations have real frequencies and conserved oscillator
energy for every nonzero wave vector. A packet can leave a detector
or spread without any intrinsic attenuation of a Fourier mode.
A traveling wave needs no confinement. This is outside the localized
regular outgoing boundary problem of [181](phase181-methods.md).

For the first new quantum decay candidate, cross the
[174 vertex](phase174-derivation.md) to a photon going to three
vacuum sigma waves. For positive-energy null momenta,

$$
0=p^2=(p_1+p_2+p_3)^2
=2\sum_{i<j} E_i E_j(1-\cos\theta_{ij}).
$$

All terms are nonnegative. Every nonzero daughter is collinear,
so $\epsilon(\varepsilon,p_1,p_2,p_3)=0$. A zero momentum also
kills this derivative vertex. The leading vacuum decay amplitude
vanishes even though scattering with another incoming wave can
be nonzero. The [check](../scripts/phase182_check.py) verifies the
determinant on 300 examples and a noncollinear timelike control.
The analytic result is independent of the numerical examples.

This establishes exact classical vacuum propagation and a specific
quantum selection rule. It does not establish a complete interacting
quantum theory or prove stability to all orders. Gauge invariance
alone would not supply all these conclusions. The standard QED
comparison is discussed in [Mattingly](https://arxiv.org/abs/astro-ph/0505267).
There is no intrinsic infrared threshold in this vacuum. A Lorentz
boost changes photon energy. No photon rest frame or proper-time
lifetime was used. A fixed 10 micrometre wavelength over one cosmic
age is a counting illustration. For a redshifting signal the count
uses $\int \nu_{\rm obs}(t)\,dt$ instead. Interactions with matter,
redshift and intrinsic vacuum decay are distinct tests.
