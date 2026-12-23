# Phase 150B | Spectral measure and receiver

Unrefereed derivation extending [149](phase149-response.md). Everything
here concerns its two-interval exterior commutant clock in the current
vacuum. Use its endpoints a,b,d,e, cross-ratio variable z, gap Riesz
vector v, R, B, P, polarizer D and modular coordinate s. Write
lambda=tanh(pi w), F(w)=2F1(−iw,1+iw;1;z), theta=acos(1−2z).
Below inner products of real vectors are extended bilinearly unless
a conjugate is explicit. Phase 149's endpoint powers and sign give
the initial and moment checks. Its failed half-power trial is excluded.

## Measure of the gap vector

For h=(D−l)^(−1)v, the scalar resolvent is the gap value of h,
the integral of h' over the left interval. For Im l positive integrate
the jump of the normalized upper solution of 149. In that integral
put t=(x−a)(d−b)/((d−x)(b−a)). Then dx/((x−a)(x−d))=−dt/(B t)
and |R|B/P=(1−t)(z+(1−z)t)/t. Euler integration and Pfaff's transform
give

    (v,h) = 2 sin(pi delta)/l F_delta(1−z)/F_delta(z),
    F_delta(z) = 2F1(−delta,1+delta;1;z).

The lower value is the conjugate at conjugate l. Taking the jump as
in 149 gives the even density per signed dw

    rho = 2 sech(pi w) Re[F_delta(1−z)/F_delta(z)]
        = 2 tanh(pi w)/(pi w |F(w)|²),    delta=iw.

For the second equality differentiate the real part of
F_delta(1−z) conjugate(F_delta(z)) using the Legendre recurrence
(1−x²)P'_nu=nu(P_{nu−1}−xP_nu) at x=1−2z.
The derivative of the real product vanishes. At z→0 the real part
is sinh(pi w)/(pi w) by the zero-balanced hypergeometric expansion
or the Legendre connection formula. The recurrence in z explicitly is

    2z(1−z) F_delta'(z)=delta[(1−2z)F_delta(z)−F_−delta(z)].

The mass is ||v||²=2 K(1−z)/K(z) from the primitive of the inverse
square root in 149. K uses parameter, not modulus. The Mehler integral
has its large-|w| contribution at theta, giving
|F| asymptotic to exp(theta |w|)/sqrt(2 pi |w| sin theta).
Thus rho is asymptotic to 4 sin(theta) exp(−2 theta |w|).
For each fixed separated geometry all spectral moments exist.

Put m2=integral (2 pi w)² rho dw. With q=1/4,

    ||v||²(1−a(s)) = integral 2 sin²(pi w s) rho dw,
    C(s) = q / (sqrt(m2) |s|) (1+O(s²)).

This is the input norm of the delayed part for fixed gap response.
The initial correcting pulse for the full endpoint has the same
leading norm by the triangle inequality and unitarity. A fixed
nonzero displacement has constant vacuum overlap exp(−||h||²/2)
irrespective of how it is decomposed. If only a fixed overlap is
required, a fixed local pulse suffices with no transfer at all.

## The other window

Use y=log(|R|B/P), decreasing from infinity to minus infinity on
each window. Let f_L,f_R be the two pullbacks. Define

    A_f = integral exp(iwy) (f_L+f_R) dy,
    Q_f = integral exp(iwy) (f_L−f_R)
          [tanh(y/2) Re F − i Im F] / (|F| d(y)) dy,
    d(y)² = 1−(1−z) sech²(y/2).

The 149 mixed spectral measure is (E(dw)v,f)=Q_f dw/(2 pi |F|)
by substitution on the two roots of R. The factors of opposite
sign follow from the two denominators. In particular ell(U_s f)
uses exp(+2 pi i w s) times this measure. Dividing the two mixed
densities by rho gives the projection onto the cyclic part of v.
It contributes w conjugate(Q_f) Q_g/(8 pi lambda) to (E(dw)f,g).

The equal-sheet subspace is orthogonal to that cyclic part. It is
obtained by pulling a single current back by the real rational map
R, a degree-two upper half-plane self-map (both residues negative).
For compact equal profiles use log of minus R up to a constant.
Dirichlet energy of the harmonic extension doubles by change of
variables counting both sheets. The symplectic form doubles too.
The ambient Hilbert transform commutes with this pullback by harmonic
conjugation. To verify reduction, exchange the two roots by the
order-two real Möbius deck map. It preserves the region and its
complement. The fixed profiles descend. Their two exterior constants
agree, since the deck map exchanges the gaps. Interior compact
approximants can be symmetrized. Thus the even part is a reversed
half-line clock with density w conjugate(A_f) A_g/(8 pi lambda).
The sign also follows from y decreasing with x.

For completeness there is an at-most-two multiplicity check. For
compact smooth interior data f solve (D−l)h=f as in 149. With C_f
the Cauchy transform of f', W=C_h+C_f/l obeys W+−c W− =
f'/(l(1+l)), c=(1−l)/(1+l). Divide by X=R^delta to get an
ordinary Cauchy integral, plus simple poles at a,d for upper l
or b,e for lower l. Choose residues by cancellation of the 1/x
term and the zero gap integral of W. The determinant is the nonzero
gap integral J of 149. Interior spectral limits exist off zero:
the endpoint integrals continue by subtracting the constant smooth
factor at each endpoint before integrating the power. The resulting
simple powers have denominators delta or −delta, away from zero.
On compact interior spectral segments these boundary values are
smooth against interior tests. Taking their difference cancels
the inhomogeneous jump. Dividing by X leaves at most four simple
poles, with one relation at infinity and one independent gap relation
(the upper J is nonzero). Hence the spectral density matrix on
interior tests has rank at most two. The same argument includes v
using the homogeneous solution with prescribed gap integral. These
tests and v span densely. There is no atom at zero by [149](phase149-proof.md).
This yields the two components used here. The numerical norm and
commutator checks independently test saturation on the chosen pulses.

For disjoint sender and receiver profiles the finite signed phase is

    L_s = integral_0^infty w Im{exp(−2 pi i w s)
          [conjugate(A_f) A_g + conjugate(Q_f) Q_g]} dw/(2 pi).

Indeed (D h,g)=i integral h' g /2. Apply the [audit](phase150-audit.md)
effects to that phase. A nonzero value is a commutator with an
effective operation that has spread outside the sender's algebra.
