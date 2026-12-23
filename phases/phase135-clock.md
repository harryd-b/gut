# Phase 135A - A common flow and its limitations

23 December 2026 | Unrefereed | [Registration](phase135-registration.md)

## Elapsed time

On the unit tangent bundle of a connected closed oriented hyperbolic
surface, the tautological contact form alpha has geodesic Reeb field X.
See [Phase 107](phase107-KNOTQ-round2-bridge-definition.md) and
[Contreras and Mazzucchelli, section 4](https://arxiv.org/pdf/2109.10704#page=28).
The flow parameter s is common arc length in curvature units. One
primitive orbit of length L returns after L. It measures elapsed time
along a path. A single-valued real function t of the instantaneous
point cannot satisfy t(flow_s x) = t(x)+s because of those returns.
This does not preclude a shared external evolution parameter.

Write dt = tau r(x) ds with r continuous and strictly positive on the
whole unit tangent bundle and tau a common conversion factor. Then

    T(c) = tau integral_c r ds,   tau min(r) L <= T(c) <= tau max(r) L.

This excludes an equal duration for every primitive orbit of unbounded
length. The conditional [Phase 134](phase134-results.md) decrement
D = Q^2 L/(2 pi) would yield

    G(c) = D/T(c) = Q^2 / (2 pi tau mean_c(r)).

For fixed nonzero Q this is bounded above and away from zero. The
canonical r=1 has no length splitting. Changing tau cannot change
ratios. These conclusions are conditional on the decrement model.
No physical decay or mass has been assumed to exist.

## Rigidity if the contact structure and the orbits are retained

For a positive smooth multiple beta = f alpha every contact form with
the same cooriented plane field is covered. If its Reeb trajectories
are unchanged as oriented curves, normalization gives Y = X/f. For
v in ker alpha, d beta(Y,v) = -df(v)/f. The Reeb equation forces
df to vanish there. Thus df = h alpha. Taking the exterior derivative
and restricting to the contact plane yields h d alpha = 0 there, so
h = 0 by nondegeneracy. Hence f is constant. This uses both restrictions.
General time changes need not be Reeb clocks for the same plane field.
Rigidity of the common speed does not supply an energy unit.

## Is the generator a Hamiltonian for particles?

For the natural pullback representation on L2 of the invariant volume,
let U_s = exp(i s H). Complex conjugation commutes with U_s and sends
H to -H. In fact H has spectrum the entire real line. Take an arbitrarily
long finite segment of a nonperiodic orbit. Such a direction exists
because closed geodesics are countable and do not exhaust the bundle.
The segment admits injective flow coordinates after shrinking the
transverse disk, by local flow boxes and compactness of the embedded
segment. In these coordinates the volume is ds times transverse measure.
For each real w use a smooth compactly supported transverse bump times

    exp(i w s) chi(s/R),   chi smooth with compact support in (-1,1).

On this tube H = -i partial_s. After normalization the residual norm
of H-w is ||chi'||/(R ||chi||), independent of transverse shrinkage.
Letting R grow rules out any bounded inverse for H-w. In particular
no finite shift of H makes it bounded below. This is the generator on
classical observables, not every possible quantization.

Even a nonzero normalizable eigenfrequency is absent on this full space.
On Gamma backslash PSL(2,R) the diagonal flow conjugates the two
horocycle groups by opposite exponential scalings, as in
[Phase 68](phase68-reconstruction-chapter.md). For a flow eigenvector v
the norm of (U_h - 1)v equals that for the conjugated h at every time,
since the eigenphase cancels. Contract h toward the identity in the
appropriate time direction. Strong continuity forces invariance under
both horocycles, which generate PSL(2,R) by elementary triangular
matrices. Right-invariant L2 vectors on this transitive space are
constant (smooth by group convolution). A Fourier frequency on one
periodic orbit concerns a different, singular measure. Absence of
eigenvectors alone would not exclude a continuous one-particle shell.

## Other existing clocks

[Phase 68](phase68-reconstruction-chapter.md) explicitly corrects an
earlier identification of the geodesic and modular flows. The common
scaling relation is insufficient. [JOIN-3c](phase103-JOIN3c-census-closed.md)
limits the constructed boundary flows. The modular generator in a
standard pair has symmetric spectrum under modular conjugation
(J Delta J = Delta inverse), which does not rule out a distinct
positive generator obtained from more structure. A chosen chiral
translation still leaves the opposite translation undetermined as in
[Phase 134A](phase134-bridge.md). None of this forbids physical time
outside the constructions tested here.
