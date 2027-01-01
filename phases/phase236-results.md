# Phase 236 | Can a neutral winding pair generate electromagnetic stiffness?

[Plan](phase236-plan.md) | [Loop calculation](../scripts/phase236_loop.py) |
[Action and spectral tests](../scripts/phase236_action.py)

**Conditional result.** A compact winding pair that forms and annihilates
in ordinary space couples to magnetic flux. Opposite orientations cancel
the mean phase and retain its variance. An ensemble can therefore supply
a positive Maxwell-shaped response without elementary charged tangent
waves. The historical action does not give a normalized quantum ensemble
in this calculation. No absolute alpha or independent photon is derived.

## 1. Return to the neutral model

Use the [Phase 161 action](phase161-equations.md) in flat spacetime.
All map components are electromagnetically neutral. Only the degree
current sources the field. Write the external compact connection as
B=g A in canonical Phase 161 notation. Then the source has unit
coefficient and the original Maxwell term has Z_bare=1/g^2. The
question here is the *additional* response with B held external.
Supplying the original Maxwell term would already introduce a free g.
No Phase 227 minimal matter coupling, gap potential, geometric mode
multiplicity or measured electromagnetic constant enters.

[Phase 216](phase216-results.md) carried a winding around a periodic
direction. [Phase 218](phase218-results.md) distinguished a driven
current from vacuum noise. Here a loop fits inside a finite region of
ordinary space and requires no periodic identification.

## 2. A closed history with nonzero flux response

Use the smooth unit quaternion C of [Phase 207](../scripts/phase207.py),
identity outside radius 0.75. With Euclidean time tau form

    U(tau,x) = C(x-d(tau)) C(x)^(-1).

Move d from zero out along x to R>1.5, around a circle of radius R
in the xy plane centered at the origin, then back on the same radial
path. Speeds can be switched off smoothly at joins. This path can
contract by reducing d to zero. Spatial degree stays zero by continuity.
On the circle the supports are disjoint, with local degrees +1 and -1.
The initial and final fields are exactly vacuum.

For a static probe B_y=H sin(kx)/k the two radial legs cancel because
the current is linear in velocity. On the circle the stationary factor
has zero spatial current. The translating factor has J^y=d'_y rho_C.
Integrating the radial density gives the phase per unit H,

    A(k) = +/- pi R^2 [2 J1(kR)/(kR)] F_C(k),
    F_C(k) = integral sinc(kr) dQ_C(r),   sinc(x)=sin(x)/x.

At k=0 the result is the signed area of the orbit, independent of
the radial profile and the duration. This is a response of one
prescribed history. It makes no claim about spontaneous production.

| R | Current determinant, k=0 | Area |
|---:|---:|---:|
| 2 | 12.56636858 | 12.56637061 |
| 3 | 28.27432930 | 28.27433388 |

The [flux test](../data/phase236/flux.csv) integrates the signed
determinant with the time derivative replacing the y column and checks
the form-factor result at five momenta, both orientations and three
resolutions. It uses radial symmetry for the angular average. The
[leg control](../data/phase236/legs.csv) reuses the Phase 216 section
at x=1 where the periodic images do not affect the outward and inward
paths. At R=2 each transports about one unit with opposite signs.
The reverse circle reverses the phase. A purely retraced history has
zero phase even though a pair exists in the middle.

## 3. What determines how often the vacuum samples a loop?

Write the total signed projected area of a Euclidean history as X.
For a positive, orientation-symmetric zero-field measure and coupling
exp(i H X), the quadratic term in minus log of its normalized expectation
per four-volume is H^2 Var(X)/(2 V4). Thus the stiffness contribution
is the connected area variance per four-volume if the limit exists.
The derivative at zero field must precede any uncontrolled large-volume
or continuum limit. This formula requires neither net charge nor a
nonzero mean current.

For a diagnostic Poisson gas with total event density nu, isotropically
rotated in four dimensions, six orthogonal area components share the
squared area equally. A single projected field sees

    Delta Z = nu pi^2 R^4 / 6.

The [variance control](../data/phase236/variance.csv) checks the second
derivative for equally weighted coordinate planes and both signs. The
density is supplied here. Correlated events also have cross terms.
Rescaling nu changes Delta Z even at fixed winding. This example tests
the response formula and is not an ensemble derived from Phase 161.

### Action test

For the rigid displacement family the Euclidean matter action reduces to

    S = integral [I |d'|^2/2 + V(|d|)] d tau.

Right multiplication by a unit quaternion preserves the norm of the
time derivative. Spherical symmetry gives I=2 E_C/3 with E_C the isolated
sigma gradient energy. For spatial derivatives rotate the derivative
of the product back to the difference of the two left currents.
The cross term in their squared difference vanishes above separation
1.5. In the Phase 207 shape units with f=1, [quadrature](../data/phase236/action.csv)
gives E_C=20.19913, I=13.46609 and V=40.39826 on the separated plateau.
These are trial shape costs, not the relaxed Phase 161 mass.

There is no centripetal force on the plateau. More generally a smooth
free trajectory starting at d=0 has zero conserved angular momentum
in this central potential and cannot trace the imposed orbit. In the
unrestricted source-free two-derivative matter theory a smooth compact
four-dimensional Euclidean history dilated by b has S_2(b)=b^2 S_2(1).
Stationarity under dilation would require S_2=0. Thus no nonconstant
compact classical saddle fixes a loop size here. This does not exclude
quantum fluctuations. A pre-existing dynamical Maxwell action would
require a distinct calculation. The electrostatic stabilization of
[Phase 161](phase161-results.md) already used that supplied interaction.

## 4. Low-energy screening and alpha

For a positive spectral density rho the subtracted spacelike change is

    Z(0)-Z(Q^2) = integral rho(s) Q^2/[s(s+Q^2)] ds

when the integral converges and no higher polynomial terms are added.
A massive pair continuum starting at 4m^2 with finite inverse-square
moment contributes O(Q^2), even if the absolute constant needs matching.
As a normalization check only, one pointlike complex scalar pair with
rho=(1-4m^2/s)^(3/2)/(48 pi^2) gives slope 1/(480 pi^2 m^2).
This is not a spin assignment, a timelike form factor for C, or an extra
loop to add to the map theory. A static spatial profile cannot supply
the vacuum-to-pair transition amplitude.

The neutral tangents still couple through the cubic determinant current.
Three massless derivatives give a squared amplitude of order s^3,
three-body phase space scales as s and the transverse tensor removes
one power of s. Thus rho is proportional to s^3 near zero at this
order. With unit coefficient through s=1, the subtracted contribution
is Q^2[1/2-Q^2+Q^4 log(1+1/Q^2)]. The [two checks](../data/phase236/spectral.csv)
recover the small-Q slopes. Neither channel forces the massless
charged-scalar logarithm of Phase 228. Bound states, the actual pair
threshold and nonperturbative matrix elements remain uncomputed.

**Decision.** The flux coupling survives in the winding-only model.
The coefficient of F^2 still depends on the quantum measure and local
matching. Neither a finite positive continuum value nor the absence
of a bare contribution has been proved. A useful next test is a
regulated zero-field measurement of the connected transverse current
correlator at several volumes and spacings. Use a conserved geometric
current, check rotation symmetry and the Ward identity, and compare
changes with spacing at fixed physical scales. Count a Maxwell term
only if the transverse coefficient survives those tests. Do not assign
a trial loop density or fit alpha.

## Reproduction

Run python -B scripts/phase236_loop.py and python -B scripts/phase236_action.py
with NumPy and SciPy from the Windows project root. Both scripts reuse
earlier repository files. Assertions check the endpoint, orientations,
net transport, spatial action, variance and spectral limits. The
assumptions of a prescribed history, diagnostic ensemble and gapped
point-pair control are separate.
