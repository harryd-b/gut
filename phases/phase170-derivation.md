# Phase 170 | When does a modular clock confine a signal?

[Protocol](phase170-plan.md). Internal, unrefereed derivation conditional
on the spectral representation in [150](phase150-spectrum.md). Time s
is modular. The two-window clock belongs to the exterior commutant N
of [149](phase149-audit.md), not automatically to the observer's two
local algebras or to a laboratory.

## 1. Speed, state and charge

For the single vacuum interval (a,b), the assumed geometric clock
translates y=log((x-a)/(b-x)) at speed of magnitude 2 pi. Thus
|dx/ds|=2 pi (x-a)(b-x)/(b-a). Endpoints slow the motion in x,
while the profile translates on the full y line with no returning
branch. More generally a single chiral advection law with speed
v(x)>0 straightens by integrating dx/v(x). This statement requires
a complete open characteristic with no feedback boundary. A two-way
wave with a potential, as in 169, is a different dynamical test.

For the coherent operations in [148](phase148-access.md), let W
be a Weyl unitary in the chosen algebra and let omega_W(A) be the
vacuum expectation of W* A W. The modular action for that state is

    sigma_s^W(A) = W sigma_s(W* A W) W*.

Indeed on vectors A W Omega the Tomita operator is W S W*, by
applying it to W (W* A W) Omega. Weyl conjugation shifts a smeared
current by a scalar and a Weyl operator by a phase. The vacuum
current flow acts linearly on Weyl labels in 150. Therefore the
new flow has precisely the same linear map on labels, with a
possible scalar phase. Centered current covariance and current
commutators have unchanged propagation. This applies to the
transfer in N and local displacements within the relevant algebra.
It does not cover arbitrary charged representations, or a new
entangled state outside this family.

In the finite [164](phase164-derivation.md) examples varying joint
coherence changes transition frequencies with fixed marginals.
An isolated finite matrix gives a finite sum of phases and cannot
supply an irreversible radiative width. The [147](phase147-results.md)
equal-charge comparison already leaves different profiles at fixed
erasure. These observations give no map from that scalar cost to
a spatial reflection coefficient.

## 2. A restriction on the exact two-window spectrum

Set 0<z<1, theta=acos(1-2z) and F(w)=P_(iw)(cos theta), the
regular Ferrers solution normalized at the north pole. The signed
gap spectral density per dw in Phase 150 is

    rho(w) = 2 tanh(pi w)/(pi w F(w) F(-w)).

Use lambda=nu(nu+1) and H(lambda)=P_nu(cos theta).
The [Mehler-Dirichlet integral](https://dlmf.nist.gov/14.12#E1)
has integrand proportional to cos(t sqrt(lambda+1/4)) divided by
sqrt(cos t-cos theta), for 0<t<theta. It makes H entire of order
at most 1/2, with H(0)=1. At any zero the solution u(t) is regular
at zero and vanishes at theta. Integrating its equation gives

    lambda integral sin(t) |u|^2 dt = integral sin(t) |u'|^2 dt.

The boundary term vanishes at both ends. Every zero lambda_j is
strictly positive and real. Consequently a zero of F requires
iw=nu_j or iw=-1-nu_j, where nu_j>0 and nu_j(nu_j+1)=lambda_j.
All lie on the imaginary w axis.

By [Hadamard factorization, theorem 3.16](https://people.math.harvard.edu/~ctm/home/text/class/harvard/101/16/html/www/math213a/home/course/course.pdf)
the order bound gives H(lambda)=product_j (1-lambda/lambda_j)
with sum 1/lambda_j finite. Pairing opposite real frequencies gives

    F(w) F(-w) = product_j (1+w^2/nu_j^2)(1+w^2/(nu_j+1)^2).

This product supplies more than an absence of off-axis poles.
The [cosh product](https://dlmf.nist.gov/4.36#E2) by logarithmic
differentiation gives

    tanh(pi w)/(pi w) = (2/pi^2) sum_(n>=0) 1/((n+1/2)^2+w^2).

Each normalized reciprocal 1/(1+w^2/a^2) is the Laplace transform
in w^2 of an exponential variable of rate a^2. The last sum is a
probability mixture after assigning weights 2/[pi^2(n+1/2)^2].
Products amount to sums of independent variables, converging almost
surely because the sum of their means is finite. Thus for some
positive random variable T, rho(w)=2 E[exp(-T w^2)].

## 3. No ringing in the gap return, at any separation

The finite spectral mass from 150 permits absolute integration
before the Gaussian transform. For normalized return,

    a(s) = E[T^(-1/2) exp(-pi^2 s^2/T)] / E[T^(-1/2)].

This is positive, strictly decreasing for s>0 and tends to zero.
It cannot revive or oscillate. The nearest positive imaginary
distance of a density singularity is min(1/2,nu_1), with no
cancellation there. The reciprocal scale 1/(2 pi min(1/2,nu_1))
is only a spectral diagnostic. It is not the lifetime of a particle.

As theta approaches pi, nu_1 can approach zero. For example in
the cap Rayleigh quotient take a function equal to one away from
the south pole, dropping logarithmically from one at polar distance
d0 to zero at distance epsilon=pi-theta. Its gradient energy is
O(1/log(d0/epsilon)) with denominator bounded below. The boundary
can therefore give slow decorrelation without an oscillatory pole.

## 4. What if the detector misses a resonance?

In the full interior current response of 150 the equal-sheet channel
is a Fourier transform in y. In the odd channel the numerator
contains Re F and Im F on the real axis. Continue them as
(F(w)+F(-w))/2 and (F(w)-F(-w))/(2i). For smooth real profiles
compactly supported inside the windows, all the y transforms in
that numerator are entire. In the bilinear spectral weight use
the opposite-frequency numerator for the conjugate. The pair of
|F| denominators becomes F(w)F(-w). The remaining factor is
proportional to w coth(pi w) or w for the commutator. All possible
finite poles are therefore imaginary. A half-sided time transform
continued across a real segment adds the spectral jump proportional
to that density by the Cauchy integral boundary formula. The original
Cauchy integral is analytic away from the real axis. Thus there is
no isolated off-axis resonance pole on that continuation either.
This last result uses the full two-channel representation, a stronger
input than the gap test. An engineered narrow wave packet can still
oscillate. Monotonicity was proved only for the gap vector.

## 5. A separate model that can trap a modular signal

Take a finite chain of fermion modes and real symmetric one-body
matrix h with zero diagonal, nearest-neighbor bonds 1,e,1,1,...
starting at site 0. Use the faithful state proportional to
exp(-sum h_ij c_i^dagger c_j). Diagonalizing h gives occupation
matrix (1+exp h)^(-1). Alternating site signs conjugate h to -h,
so every diagonal occupation is exactly 1/2. Gauge invariance
eliminates one-site coherence. Every single-site density is I/2.
These states have a common conserved total number, while the joint
modular flow mixes sites with generator h up to time orientation.
The mean total number is unchanged at fixed size. No claim of
identical total number distributions or identical joint entropy.

Take the semi-infinite limit before long times. For bounded h the
local finite-time dynamics converge by the exponential power series,
as paths reaching the far boundary require diverging order. The
covariance converges by uniform polynomial approximation. At finite
size recurrences remain. In the limit the uniform tail resolvent
at its surface obeys g=1/(Z-g) by removing one site. Eliminate it:

    G00=(Z-e^2 g)/(Z(Z-e^2 g)-1),    Z=g+1/g.

Use g=(Z-i sqrt(4-Z^2))/2 on the upper rim of the band (-2,2).
Continuing that value gives the outgoing sheet. A pole requires

    (1-e^2)(g^4+g^2)+1=0.

Choose g^2=(-1-i sqrt(4/(1-e^2)-1))/2 with Re g>0 and Im g<0.
Then |g|>1, Re Z>0 and Im Z<0. As e goes to zero, Z approaches
1 and -Im Z is sqrt(3) e^2/4 to leading order. Compute the exact
imaginary part as Im(g) times e^2/(1+sqrt(1-e^2)) to avoid
subtraction loss. The site spectral weight is -Im G00/pi. An
initial excess occupation localized on site 0 in an otherwise
uncorrelated preparation propagates with local excess proportional
to |(exp(-i h s))_00|^2. This follows by conjugating the covariance
difference. The conserved number can spread into the tail. The
pole describes the one-body amplitude, with band-edge tails and
an opposite-frequency partner. This is a demonstrator of weak
coupling to a continuum. Neither its graph nor e is derived from
the project, and a one-body pole does not establish a particle mass.
