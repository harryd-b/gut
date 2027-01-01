# Phase 250 | When do modular translations give a causal wave?

[Registration](phase250-plan.md) · [Phase 249](phase249-results.md)

**The full wave and a uniform continuum of translated line profiles
give the same causal response.** The construction uses a common line
scale, Euclidean directions and a particular embedding of local probes.
The line generators by themselves do not determine these inputs.
Within the smooth angular-weight family below, locality fixes the
weight uniquely up to an overall normalization.

## A. Evolve before restricting

[Calculation](../scripts/phase250a.py) · [Responses](../data/phase250/field.csv)

Use Phase 249's equal-prior displacement bit and radial receiver. Let
f be the same L2-normalized radius 1/2 bump and H(r) its spatial
autocorrelation. Thus H(0)=1 and H vanishes for r>=1. The spatial
Fourier multiplier sin(kt)/k is the outgoing spherical kernel in
three dimensions for t>0. Averaging H on the sphere gives the smeared
real commutator kernel (up to the conventional overall sign)

    E(d,t) = integral from |d-t| to d+t of r H(r) dr / (2d).

This follows directly by setting r^2=d^2+t^2-2dt cos(theta) in
t times the spherical mean. At d>1 the upper endpoint is outside the
support. For a unit position shift and zero momentum, with r=|d-t|,

    q = E_t = (d-t) H(r)/(2d)
    p = E_tt = -(H(r)+r H'(r))/(2d).

Both vanish identically through t=d-1. At t=d the zero position
response coexists with p=-1/(2d). The receiver measures a single
quadrature as in 249B. Its success is Phi(sqrt(q^2 + X00 p^2/Y00)).
The full vacuum is stationary under the wave dynamics.

| d=8, wave time | Full wave success | Joint modular success |
|---:|---:|---:|
| 0.1 | 50% | 50.02647% |
| 4 | 50% | 50.44717% |
| 7 | 50% | 51.86979% |
| 7.75 | 50.29348% | 53.09794% |
| 8 | 50.34314% | 53.71514% |

The overlap is computed in cylindrical coordinates on the intersection
of two balls, independently of the Fourier integral. Across 48 rows
the largest absolute discrepancy is 1.56e-14 or less. At d=8, t=4,
k<8 contributes p=-0.00039584519 and the complementary band contributes
+0.00039584519 on the finer grid. These are nonlocal spectral pieces.
Their sum is local. The low band is not the Phase 249 modular system.

There is a distinct control available exactly. Project the ordinary
wave generator onto both profiles at every site before evolving.
The kinetic matrix is the identity. The stiffness integral of grad f_i
dot grad f_j vanishes between sites by disjoint interiors, and within
a site between even and odd by parity. This projected generator has
zero transfer at *all* times, even during contact. The missing field
modes matter for propagation. Changing to the compressed state's modular
generator introduces a different dynamics. A does not demonstrate that
adding probes to the Phase 249 clock repairs it.

## B. Differences of continuum generators

[Calculation](../scripts/phase250bc.py) · [Packets](../data/phase250/translations.csv)

Use the known vacuum half-line dilation action as in Phase 249C.
See [geometric modular action, Proposition 1](https://arxiv.org/abs/0912.1106)
and [half-sided inclusions](https://www.lqp2.org/node/825). This is an
explicit positive-frequency representation, not a proof that the GUT
algebras satisfy the hypotheses of those results.

On L2 of positive k with measure dk take U(x)f(k)=exp(i k x) f(k).
For R=exp(-2 pi u), use the cut a action

    D_a(u)f(k) = sqrt(R) exp(i a (1-R) k) f(R k).

The square root preserves the norm. On smooth packets with adequate
decay, K_a=i D'_a(0) gives

    K_a = -2 pi i (k d/dk + 1/2) - 2 pi a k,
    (K_a - K_(a+h))/(2 pi h) = k = P >= 0.

On compactly supported smooth packets this multiplication operator
has the standard positive self-adjoint closure. The finite check is
D_(a+h)(u) D_a(-u) = U(h(1-R)). Thus the common dilation cancels.
The result is independent of the origin and normalized cut separation.
The numerical test used three packet shapes, three origins, three
offsets and three finite-difference steps. Worst relative errors fell
from 1.76e-4 to 1.76e-6 to 1.76e-8. The finite composition residual
was below 2.6e-15. Rescaling the line coordinate rescales P inversely.
Positivity and affine covariance alone do not set a physical clock.

## C. Combining directions

[Directional checks](../data/phase250/directions.csv)

Give each unit direction n its own copy of B. On their direct integral
choose the translation

    U(t,x) f(n,k) = exp(i k (t-n dot x)) f(n,k).

The two antipodal components are independent propagation channels.
They are not identical shifts of opposite projections of one density
(the Phase 210 obstruction). Use a common positive k for the time
generator and k n for momentum. The translations commute and compose
by addition. The generator in displacement (t,x) is nonnegative in
every direction exactly when t >= |x|, since the minimum of t-n dot x
is t-|x|. This is the future Lorentz cone. Its boundary and the
massless dispersion follow from the chosen directional identification.
Replacing n dot x by v n dot x with any v>0 retains the line algebra
and changes the boundary to t=v|x|. A common metric calibration is essential.

### Locality of the assembled observable

The cone of positive generators need not be the support boundary of
commutators. To test both, let g be the plane integral of the radial
f from A, proportional to (1-z^2/b^2)^6 on |z|<b. Write J for its
one-dimensional autocorrelation. Integrating H over the transverse
plane gives J(z)=2 pi integral from |z| to infinity of r H(r) dr.
Use the line current commutator (derivative of a delta function)
with the following chosen normalization and uniform angular measure:

    E_uniform = -average_n J'(t-n dot x)/(2 pi)
              = [J(t-d)-J(t+d)]/(4 pi d),    d=|x|.

This is precisely A, including its sign and contact interval. Direct
quadrature differentiating the polynomial line profiles recovers q
and p with maximum absolute error 8.9e-16 or less. The match of the
overall coefficient uses the specified embedding and normalization.

Keep the line translations fixed but weight directions by
1+lambda P2(n dot e), with P2(u)=(3u^2-1)/2, lambda=+/-1/2 and a
fixed unit axis e. These weights are strictly positive and normalized.
For x parallel to e and 0<t<d-1 an integration by parts gives

    E_weighted = -3 lambda t (integral f)^2 / (4 pi d^3).

At d=8, t=4 and lambda=1/2 the result is -0.000100662 versus zero
for uniform weighting. Both have the same positive-generator cone.
The unequal weighting changes the local observable embedding and
also changes the equal-time field-momentum bracket. It is not a
counterexample with the same canonical local field algebra.

### What locality fixes

For a point probe J becomes delta. For any smooth angular weight w
let W_e(mu) be its azimuthal average at n dot e=mu. Away from the
front, integrating the delta derivative gives

    E_w(d e,t) = -W_e'(t/d)/(4 pi d^2),    |t|<d.

Vanishing for all spacelike displacements forces every W_e to be
constant on (-1,1). Normalized angular mean fixes that constant to
one. Continuity at mu=1 then gives w(e)=1 for every e. Conversely
uniform weight leaves only the two null fronts. This uniqueness
argument assumes a smooth direction-only weight, common scale,
the specified line kernel and point-locality for all orientations.
It does not select a general modular state or a coupling strength.

## Decision

The construction passes the causal response test conditionally.
The open step is deriving the common directional embedding from
the project's own observable algebra. A next test is to use general
nonradial initial data, determine whether the line map preserves the
full symplectic form and vacuum covariance, and identify any redundant
or missing degrees of freedom. Check this before interpreting the
line dynamics as a physical clock for winding. No value of alpha follows.

Run python -B scripts/phase250a.py and python -B scripts/phase250bc.py
from the root with NumPy and SciPy. A reads Phase 249 bit data. C uses
two quadrature orders. Blank comparisons marked nan are anisotropic
contact cases outside the interior formula.
