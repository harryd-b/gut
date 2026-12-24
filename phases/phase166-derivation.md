# Phase 166 | A charge bound and a stability criterion

[Plan](phase166-plan.md). Conditional on the [161 action](phase161-equations.md)
with positive stiffness f, nonzero coupling g and no other charge
sources. Energy below is classical, in units |g| f unless indicated.
Require smooth localized fields on flat space tending to one vacuum
at infinity, with integrable degree density, the usual Coulomb decay
and vanishing boundary terms. No spherical assumption in section 1.

## 1. An energy floor for arbitrary shape

Let U map compactified space to the unit three-sphere with degree N.
Let F be the target distance from the vacuum, between zero and pi.
Gauss's law is div E = g J^0. The normalized target volume pulled
back by U is J^0 d^3x. By the degree identity,

    integral F J^0 d^3x = N average_S3 F = N pi/2.

The last equality follows from the symmetric density 2 sin^2 F/pi.
This remains true with local folds of either orientation. The distance
is Lipschitz with |grad F| <= |grad U| almost everywhere. Equivalently
use arccos((1-delta) cos F) minus its vacuum value and take delta to
zero. These smooth functions have target slope at most one. Using
Gauss's law and integration by parts gives in physical units

    H >= integral (f^2 |grad U|^2 + |E|^2)/2
      >= f |integral E dot grad F|
       = |g| f pi |N|/2.

Time derivatives and magnetic energy only increase this lower bound.
Equality for a smooth nonzero degree would require zero angular
gradient wherever F is regular, incompatible with a rank-three map
on an open set. The estimate need not be sharp for an infimum.

For separated localized fragments each approaching its own vacuum
boundary and with mutual interaction tending to zero, the floor sums
to pi sum |N_i|/2. A partition of +1 into two or more nonzero integer
degrees contains negative degree and has sum |N_i| >= 3. Thus its
limiting energy is at least 3 pi/2. Conjugation covers -1. This
does not address a single charged remnant with neutral radiation,
overlapping fractional regions, additional sources or singular
topology change. Degree cannot change under a smooth history with
the boundary fixed. In particular neutral perturbative waves alone
cannot assemble a net unit charge in this model.

## 2. Independent analytic upper control

Use x and q of 161. For a unit hedgehog F=2 atan(a/x) set t=x/a.
Then dq/dt=16 t^2/[pi (1+t^2)^3]. The gradient integral I2 is
12 a times the integral of t^2/(1+t^2)^2, hence 3 pi a. Twice
integrating by parts gives

    a I_C = integral q^2/t^2 dt
          = (32/pi) integral q t/(1+t^2)^3 dt
          = (128/pi^2) integral t^2/(1+t^2)^5 dt
          = 5/(2 pi).

The last integral is 5 pi/256 by t=tan(theta). Minimizing
(I2+I_C)/2 gives sqrt(15/2) at a=sqrt(5/6)/pi. Consequently

    pi/2 <= inf H_1/(|g| f) <= sqrt(15/2) < 3 pi/2.

This strict separation of thresholds is independent of the radial
solver. It does not prove that the infimum is attained. Smooth
cutoffs at large radius approximate this trial in energy. Gradient
tail and cutoff costs are O(1/R), and the exterior Coulomb energy
is O(1/R) since the enclosed charge is bounded. Translated copies
with disjoint supports of U minus vacuum have additive degree and
gradient energy. Their Coulomb cross terms vanish as separation
tends to infinity. Thus separated unit trials are also competitors
in higher degree.

## 3. Radial windings behave differently

For the same angular map of degree one let F run from N pi to zero,
N positive, with no monotonicity requirement. Now

    q_N = N - (F - sin F cos F)/pi,
    H/(|g| f) >= integral |q_N F'| dx
               >= |integral_0^(N pi) q_N(F) dF| = pi N^2/2.

This uses only the radial gradient and electric terms. For every
N>=2 this exceeds N sqrt(15/2). Even the analytic competitors can
beat every such radial winding by separating into N unit objects.
There is no global binding in this ansatz. No decay path or absence
of a barrier is implied. Angular degree N with a single radial turn
and general nonspherical maps are outside the quadratic bound.

At the *same* unit charge a full extra excursion through both poles
and back costs at least two more integrals of |q_1| between zero
and pi, giving at least 3 pi/2 for a pi to zero to pi to zero path.
This excludes that particular excitation as a lower-energy state.
It does not exclude small excursions or metastable excited solutions.

## 4. From all angular perturbations to a local spectral test

Use the [161 angular form](phase161-angular.md) for a smooth monotone
stationary hedgehog. Scalar harmonics for the radial change and
gradient and rotated-gradient harmonics for the angular change span
smooth perturbations on annuli. The target polar chart is regular
there. For regular bounded Cartesian variations, excising an origin
ball of radius epsilon costs O(epsilon) in gradient norm with a
standard cutoff. The linearized charge is a divergence of a term
linear in the variation times two bounded background derivatives
(by varying the pulled-back volume form), so its Coulomb norm is
controlled by that term's L2 norm via integration by parts. Work
with the finite-energy form closure of compact variations. The
radial form has the positive supersolution of 161. Rotated-gradient
channels are nonnegative, with rotations at l=1. At fixed configuration
free divergence-free electric variations are orthogonal to the
longitudinal field and magnetic terms are nonnegative.

For a coupled channel define y=log x, V=dF/dy, L=l(l+1),
u=sqrt(x) A, v=sqrt(L x) sin(F) B, and

    S = sin(2F)+q q_F/x^2,     W = 2 cos(2F)+q q_FF/x^2.

The local quadratic form becomes the two-component operator
-d_y^2 + M_L with

    M11 = L + 1/4 + W,
    M22 = L - 2 + 1/4 + S cot(F) - V^2,
    M12 = -sqrt(L) S/sin(F).

Indeed the v derivative square is |v'-(1/2+V cot F)v|^2.
Integrate the cross term by parts and use V'+V=S. The remaining
linear charge response adds a nonnegative Coulomb form C. Both ends
of the line have limiting smaller matrix eigenvalue (l-1/2)^2
using the regular and decaying powers in 161. For L>=6 the smallest
eigenvalue of M_L-M_6 is

    (sqrt(L)-sqrt(6)) (sqrt(L)+sqrt(6)-|S/sin F|).

Thus a uniform |S/sin F| <= sqrt(12)+sqrt(6) suffices to compare
all l>=3 with l=2. Sampling this condition is a numerical check.

## 5. Why one negative local dipole need not be an instability

Write Q=H_local+C in one dipole harmonic. Translation T has
A=F', B=1/x. Exact translation invariance at stationarity implies
Q(T,w)=0 for all variations w. Also C(T,T)>0 since translating
the localized nonconstant charge density changes it to first order.
Hence H_local(T,T)<0. If Q had a negative direction w, its span
with T would have Q nonpositive and strictly negative away from
the T line. Subtracting C makes H_local strictly negative on this
entire two-plane. Therefore **local negative index one suffices**
to exclude a negative full dipole direction. The same argument with
a second null vector and strictly positive second local level excludes
an extra null direction, since H_local would be nonpositive on a plane.

For an independent normalization check, the translation density
is the derivative along a spatial axis times sqrt(3) for normalized
Y. In Fourier variables the inverse Laplacian contributes 1/k^2,
while the derivative pair contributes 3 k_z^2. Its angular average
cancels the denominator for radial density. In the normalization
I_C=integral q^2/x^2 dx the resulting C(T,T) is
integral (dq/dx)^2/x^2 dx. Equivalently the radial field q/x^2
has divergence (dq/dx)/x^2. Compare this with the negative of the
local translation form, without a multipole kernel discretization.

The index criterion is exact under its hypotheses. The following
finite-difference tests estimate those hypotheses only. They do
not certify continuum eigenvalue enclosures or nonlinear stability.
