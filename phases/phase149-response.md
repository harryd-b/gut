# Phase 149C | A scalar response without reconstructing the full flow

Unrefereed calculation. [Proof conventions](phase149-proof.md).
This is a proposed evaluation of a particular linear functional of
the **exterior commutant** modular action. It is not the kernel of
the algebra generated in the windows.

## Resolvent

Let the ordered line endpoints be a,b,d,e (exponentiate the four
log endpoints). Write B=d−a, P=e−b, z=1−(b−a)(e−d)/(BP),
R(x)=(x−b)(x−e)/((x−a)(x−d)). Denote the real Riesz representative
of the middle constant by v. Use real metric (f,h)=integral f H h'/2,
H the Hilbert transform with symbol −i sign(p) under exp(−ipx)
analysis. The positive-energy ket uses exp(+ipx), so H represents
multiplication by i on the one-particle space. Let D be −i times
its compression on the complexification of real profiles. Then
D=−tanh(log Delta/2) in the sense of the polarizer calculation.
More precisely U_s on complexified real profiles is exp(−2is atanh D).
This sign makes the right half-line centre shift −2 pi s. Pairings
below extend the real metric bilinearly. Thus the response
(v,U_s f) uses exp(+2is atanh D) acting on v.

For nonreal l take h=(D−l)^(−1) v and g=h'. Its weak equation is

    integral k (i g − l H g)/2 = ell(k)

for k in the real subspace of N. The integrand vanishes inside the
windows. On the bounded gap its integral must be one, since k is
constant there. Evaluate first on smooth tests flat across the gap.
For C the Cauchy transform of g as in the proof, the multiplicative
jump is (1−l)/(1+l). Set delta=Log((1−l)/(1+l))/(2 pi i) and
use the branch of R^delta normalized at infinity. Up to normalization,

    C_upper(y) = R(y)^delta / ((y−a)(y−d))   for Im l > 0,
    C_lower(y) = R(y)^delta / ((y−b)(y−e))   for Im l < 0.

Indeed −1/2 < Re delta < 0 in the upper case and 0 < Re delta < 1/2
in the lower. The indicated poles put all endpoint exponents strictly
above −1. These functions are area-square-integrable, decay as y^−2
and have integrable jumps with zero total. Cauchy reconstruction
therefore gives an admissible derivative and primitive. Normalize
each by dividing by i l times its unnormalized gap integral J,
because H g=−2i C there. This solves the weak equation on the dense
smooth profiles and hence the resolvent by uniqueness.

Substitute (x−b)/(d−x)=(b−a)t/[B(1−t)] on the gap. Euler integration
gives

    J_upper = pi (P/B)^delta F(−delta,1+delta;1;z)/(B sin(pi delta)),
    J_lower = −pi (P/B)^delta F(delta,1−delta;1;z)/(P sin(pi delta)).

For f compact inside the left window the metric pairing with h uses
−i(C+ + C−)/2 after normalization. Take upper minus lower boundary
values in l, divide by 2 pi i, and set l=tanh(pi w), delta=iw.
This is ordinary resolvent inversion. The formulas have smooth limits
on compact interior spectral intervals after cancellation at zero.
The denominator F below has positive real part by the Mehler formula.
There are no endpoint atoms by the proof. Thus no singular part is
discarded. For F_w = hypergeometric 2F1(−iw,1+iw;1;z), the result is

    ell(U_s f) = − Re integral_{w>0} integral_{a<x<b}
      exp(iw[log(|R(x)|B/P)+2 pi s]) f(x)
      [ B/((x−a)(x−d) F_w) + P/((x−b)(x−e) conjugate(F_w)) ] dx dw / pi.

A development attempt using a half-power exponent at the spectral
boundary predicted 2.79183289 at s=0 for the central left bump. This
violated exact locality. The half-power belongs to the off-cut limit
at infinity. The boundary exponent is purely imaginary, and the two
resolvents require different endpoint poles. The corrected formula
also fixes the direction using the ket convention above.

## Checks and freeze

Compare the hypergeometric series with the Mehler–Dirichlet integral
([DLMF 14.3](https://dlmf.nist.gov/14.3), [14.12](https://dlmf.nist.gov/14.12))
at angle theta=acos(1−2z), substituting phi=theta(1−y²). Reverse
the quadrature order in the second evaluation. These methods share
the spectral derivation. Independently test zero time and the first
D moment. Indeed H v'=0 in the windows. The Cauchy transform of v'
is −i divided by J0 times the square root of the endpoint polynomial
in the denominator, with branch asymptotic to y². Here
J0=2 K(z)/sqrt(BP) is the gap integral of the inverse absolute square
root, K the complete elliptic integral with parameter z. Its left
jump is 2/(J0 sqrt(|(x−a)(x−b)(x−d)(x−e)|)). Therefore the imaginary
part of (Dv,f) is the integral of f times half that jump. Compare
against the spectral integral weighted by tanh(pi w).

Develop on r=0.10 with unit log bump centre −0.35, half-width 0.05.
Freeze r=0.125 with translated centre −0.32, half-width 0.045.
Predict zero response at zero time, nonzero at the fresh delays
±0.375 and ±0.875 for this probe (a numerical forecast beyond the
existence proof), and the same response for both plateau shapes by
exterior neutrality. Predict negative signs at positive delays and
positive at negative delays by continuation of development behaviour.
Use the O primitive [0] length L and include ±L/(2 pi) as hypothetical
N samples separately from actual half-line translations. The plateau
is tested on the fixed 148 endpoints as well. Controls use both
compensators and a passive offset of 0.625.

Refine spatial, spectral and Mehler Gauss orders 64,128,256 with
independent frequency cutoffs 8,16,24. Fixed physical gaps define
distinct problems. No endpoint excision or lattice is used. Retain all
orders. Apply registered tolerances with the maximum method, last-step,
cutoff and first-moment discrepancy in absolute units plus 1e−10
as empirical uncertainty. These checks do not certify the full spectrum.
The finite matrix comparison uses the [148 densities](phase148-clock.md)
in the left Hilbert–Schmidt representation. Predict dimension 4 for
the product orbit and 8 for classical correlation away from resonance.
