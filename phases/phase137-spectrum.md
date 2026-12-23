# Phase 137A - Spectral test of the local creation operation

23 December 2026 | Unrefereed | [Registration](phase137-registration.md)

## What the existing operation creates

Use [VAC-1, amendment A.1](phase115-VAC1-vacuum-EM-matter.md).
For smooth same-axis compensated profiles supported inside an interval,
the vector realizing the pair state in the stated convention is
psi = W(h)* Omega. Reversing the sign changes the vector but leaves
the following diagonal probabilities unchanged. This is exact local
unitary orbit membership. It neither assigns a transition rate nor
certifies two separated particles. E4 cancels the total interval rate
for this pair. The individual edge charges are profile data. A single
net charge cannot be produced by this operation. More generally, an
operator commuting with total charge takes a sharp vacuum charge to
the same total sector. A charged field or a compensating system would
require a separate prescription.

## The full rotation-weight distribution

Take the [ZM-1 normalization](phase117-ZM1-round1-construction.md)
with h_k = integral h(theta) exp(-ik theta) dtheta/(2 pi). Work in
the vacuum oscillator sector. Subtract the common frame constant of
[SEC-1](phase118-SEC1-energy-column.md). Write H for the dimensionless
rotation generator above its vacuum value. No physical time is implied.

    H = sum_{k>=1} k N_k
    mu_k = 2 pi k |h_k|^2,   M = sum mu_k.

For each normalized oscillator the displacement exponential acting on
vacuum has expansion exp(-|z|^2/2) sum z^j/sqrt(j!) |j>, by moving
annihilators to the right using the scalar commutator. Here |z_k|^2
is mu_k. Occupations are therefore independent Poisson variables.
Smoothness makes the sums finite in the limit of increasing cutoff.
Consequently

    P(vacuum) = exp(-M),    P(level 1) = exp(-M) mu_1,
    mean H = sum k mu_k = (1/2) integral |h'|^2 dtheta,
    C(t) = <psi, exp(-tH) psi> = exp(sum mu_k (exp(-kt)-1)).

The mean agrees with the [CAS-1 check](phase116-CAS1-execution.md).
The unconnected correlator tends to exp(-M), so its limiting decay
exponent is zero. For nonconstant h let j be the first positive
Fourier index with nonzero coefficient. Then

    C(t) - exp(-M) = exp(-M) mu_j exp(-jt) (1 + O(exp(-t))).

Vacuum subtraction gives exactly j as the limiting exponent. This
equals the spectral threshold of this vector above vacuum. It is not
the mean or a mass measurement. The normalized vacuum-orthogonal
component has mean H divided by 1-exp(-M). Subtracting its vacuum
component in a correlator is not a free physical projection.

## Which thresholds occur?

For one smooth positive edge and one smooth negative edge with
disjoint ordered support arcs and equal nonzero integrated magnitude,
j=1. Indeed i h_1 is the first Fourier coefficient of h'. A chord
through the two gaps strictly separates the respective arc interiors
on the unit circle. The normalized averages of exp(-i theta) against
the two edge magnitudes lie on opposite sides, so they cannot cancel.
This includes arbitrarily narrow edges at fixed separation. It does
not require a particular shape or carrier length.

The one-quantum level at weight one has dimension one in this neutral
oscillator vacuum representation. For any collection of these probes
the matrix of leading connected coefficients is the outer product of
their level-one amplitudes. Its rank is one, even if all the probe
vectors are different. One may construct linear combinations that
miss it. No separated carrier labels follow from that cancellation.

For general local neutral profiles even the probe threshold is mutable.
If b is a smooth nonnegative bump on a sufficiently short arc, take
h = product_{k=1}^{j-1}(partial_theta^2+k^2) b. Its support stays
local, modes 1 through j-1 vanish, and mode j survives if b_j is
nonzero (choose arc width below pi/j). This is a different probe, not
a simple two-edge representative. It skips levels without changing H.

## Minimum in a prescribed preparation class

Scaling h to epsilon h drives the mean to zero while the vacuum
probability tends to one. There is no positive minimum over nonzero
smooth neutral dressings. With a fixed real excursion Q from zero and
back within angular width W, total variation is at least 2|Q|.
Cauchy-Schwarz then gives

    mean H >= 2 Q^2/W.

A triangular pulse approaches this infimum after smoothing, rescaling
its height and keeping its support just inside the interval. Equality
is not attained by a nontrivial smooth compact pulse. If the rise and
fall must fit in individual widths w1,w2 the corresponding sharp bound
is Q^2(1/w1+1/w2)/2. These are localization costs. The coordinate
width is not the translation length of a closed geodesic. The bound
uses a representative constraint, not a superselection rule.

## A different positive generator in the same current theory

Use a real line chart x = tan(theta/2) avoiding the support boundary
at infinity, with Fourier transform F(p) = integral h(x) exp(-ipx) dx.
The one-particle measure is p |F(p)|^2 dp/(2 pi), p positive.
One derivation starts from the circle kernel sum k exp(ik(theta-phi))
with a convergence factor tending to one. Off the diagonal this is
-1/(4 sin^2((theta-phi)/2)). In the norm one can subtract equal-point
terms and use squared profile differences, since constants vanish.
The chord denominator and two Jacobians then give

    M = (1/(4 pi)) integral integral |h(x)-h(y)|^2/(x-y)^2 dx dy.

Parseval and integral (1-cos(pu))/u^2 du = pi |p| give the stated
positive-frequency measure for real h. Translation multiplies each
Fourier amplitude by a phase, so use the positive chiral generator
with one-particle value p. This is the line current setting of
[Longo](https://arxiv.org/abs/1809.03358), with normalization derived
here from the project. It is not a massive spacetime Hamiltonian.

The same exponential formula now uses the integral of exp(-pt)
against that measure. Compact support makes F analytic, so a nonzero
profile cannot vanish throughout a momentum interval. The connected
threshold is zero. If F(0) is nonzero the leading connected term is
exp(-M) |F(0)|^2/(2 pi t^2) by scaling p to p/t. A zero of finite
order r gives t^(-2r-2) instead. Both leave zero exponential gap.
This conclusion is about each fixed smooth probe. No sharp-edge limit
was interchanged with the long-time limit.
