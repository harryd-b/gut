# Phase 162 | Which harmonics have to be supplied?

[Protocol](phase162-plan.md). Assume the closed genus-two surface of
[141](phase141-results.md), its complex structure, and the geodesic
flow of [157](phase157-harmonics.md). Two notions of generation give
different answers even with this same geometry and flow.

## A finite answer inside an infinite spectrum

Take the complex graded algebra R of holomorphic m-differentials,
including constants. Evaluation on a unit tangent v gives a signal
transforming by exp(i m theta) under direction rotation. This is a
faithful map because evaluation at all angles separates the grades.
This choice keeps lowest angular weights. It omits general smooth
signals and does not assert that R is closed under transport.

For the [genus-two canonical double cover](https://web.ma.utexas.edu/users/ikmartin/notes/algebraic-curves-11/)
choose infinity away from the branch values and write y^2=P6(z)
with six distinct roots. Set

    a=dz/y,   b=z a,   c=y a^3.

At a branch point dz/y is regular in the local square-root coordinate.
At either infinity a has a simple zero, b and c are regular. The basis
at weight m is

    a^(m-j) b^j                  for 0 <= j <= m
    c a^(m-3-j) b^j              for 0 <= j <= m-3.

Divide by a^m on the open chart. The two rows are polynomials and
y times polynomials, independent by the deck transformation. They
exhaust the space by Riemann-Roch, since for m>=2 the dual bundle
K^(1-m) has negative degree and h^0(K^m)=2m-1. At m=0,1 the
dimensions are 1,2. The only relation needed is

    c^2 = a^6 P6(b/a).

Reduction of every monomial gives precisely the independent rows.
Thus modulo products of positive degrees there are two directions
at weight one and one at weight three. There is no preferred basis
for the pair. Weight two has dimension three and every element is
a sum of products. Weight five is prime and contributes no generator.
The count survives all smooth genus-two deformations, even though
the sextic coefficients vary. Neither genus nor holomorphicity is
derived here.

## The flow itself produces the third

Write A=a(v), B=b(v), C=c(v,v,v) and X for differentiation along
unit-speed geodesics. Wherever the chart is valid, B=z A, so

    A XB - B XA = A^2 Xz = A^2 dz(v) = C.

Continuity extends the identity over the entire bundle. It uses
one derivative already available in the framework. No choice of
connection coefficient enters. A basis change of the pair multiplies
the result by its determinant. This construction works despite XA
and XB individually leaving the holomorphic algebra.

With products and this antisymmetric operation on weight-one pairs
the pair suffices for every R_m. A single direction fails under
these graded operations since the bracket with itself vanishes.
This minimality claim does not cover arbitrary operations on smooth
signals. The identity is pointwise for prescribed geometric probes.
It does not constrain independently assigned amplitudes in a new
field theory expanded in this basis. Such amplitudes need dynamics.

## Three different spectral questions

For any holomorphic m-differential the disk argument of 157 works
with an arbitrary analytic coefficient in place of a power. The
weight-m projection of its transport is the original probe times
sech(s/2)^(2m). Lower bands vanish. Orthogonal probes of equal
weight therefore have orthogonal translation spans, as do probes
of different weights. This gives multiplicities without assigning
a particle to each span.

Use C_m(s)=integral exp(i w s) rho_m(w) dw. Substituting t=exp(s)
into the inverse transform gives the beta integral

    rho_m(w) = 2^(2m) |Gamma(m+iw)|^2 / (2 pi Gamma(2m)).
    rho_(m+1)/rho_m = 2(m^2+w^2)/(m(2m+1)).

Every density is positive on the whole real axis, peaked at zero
by the triangle inequality, with variance -C_m''(0)=m/2. The
correlation decays asymptotically as 4^m exp(-m |s|). Hence rotation
weight, decay rate per distance and spectral width have distinct
meanings. A universal rescaling of distance cannot create lines.
This statement concerns the specified flow. Even a massive particle
can have continuous energies over varying spatial momentum.

## A physical time test in the added theory

Use [161](phase161-equations.md) with time tau=t/l and x=r/l.
For time-dependent radial F the outward current is minus the time
derivative of enclosed charge divided by sphere area. Gauss and
Ampere are then consistent with the same radial electric field and
zero magnetic field. There is no transverse radial Maxwell degree
of freedom. In radial gauge eliminating A0 gives minus the Coulomb
energy in the reduced action. The kinetic integral is x^2 F_tau^2
in the same units as the static functional. Linearize about the
monotone stationary profile, writing eta for the perturbation.

    H eta = omega^2 x^2 eta,   H = -d_x x^2 d_x + W,
    W = 2 cos(2F) + (q_F^2 + q q_FF)/x^2.
    psi=x eta,   -psi'' + (W/x^2) psi = omega^2 psi.

Regular psi behaves as x^2 near zero. The kinetic norm is now
integral |psi|^2 dx. The earlier log-grid stability eigenvalues
used a different norm. At infinity F=O(x^-2) gives potential
2/x^2 + O(x^-6). Arbitrarily long wave packets translated far out
therefore give continuum down to zero. The positive supersolution
in 161 excludes negative eigenvalues and a normalizable zero mode
for a strictly decreasing solution, since H u/u is strictly positive
in the interior and the form identity extends by cutoff.

For positive k=omega rotate the vector (psi,psi'/k) back by the
free oscillator evolution. Its derivative is a matrix times itself
with norm bound |W/x^2|/k on the matrix. This is integrable at
infinity. The rotated vector converges and its norm stays bounded
below for any nonzero solution by integrating the corresponding
log-norm bound. Thus the oscillation has a nonzero asymptotic
amplitude and cannot be square integrable. This excludes discrete
radial vibrations under the stated profile assumptions. It leaves
open transient scattering resonances, other angular channels and
the separate classical rest energy of the entire charged object.
