# Phase 172 | Radial zero-point energy and the missing response

[Protocol](phase172-plan.md). Work in the canonical radial truncation
of [171](phase171-derivation.md), in flat space with a fixed reference
length l and energies in 1/l. Backgrounds are smooth hedgehogs with
fixed endpoints. This is a one-loop test of the static functional.
It excludes neither cancellations from other fields nor a different
ultraviolet completion. Quantizing the radial reduction is not the
same operation as reducing the full quantum theory.

## 1. Bulk logarithm

Use q and U=2 sin^2 F+q^2/x^2 of [161](phase161-equations.md) and
write p=q_F, Z=p^2+q q_FF and W=U_FF/2=2 cos(2F)+Z/x^2. Set

    D_F=-d_x^2+W/x^2,     D_0=-d_x^2+2/x^2,
    V=D_F-D_0=-4 sin^2(F)/x^2 + Z/x^4.

The vacuum-subtracted zero-point energy is half the trace difference
of square roots at a common regulator. For large wave number k the
first correction to sqrt(k^2+V) is V/(2k). With positive standing-wave
density dx dk/pi this gives the coefficient

    L[F] = integral V dx/(4 pi)
    E_loop = L[F] log(Lambda/mu) + finite(mu).

Here Lambda and mu are expressed in the same inverse length units.
Equivalently use the first heat-trace insertion
-tr(t V exp(-t D_0)). The diagonal in the bulk is 1/sqrt(4 pi t)
at leading order. Multiplication by -t^(-3/2)/(4 sqrt(pi)) in the
half-square-root integral from Lambda^(-2) gives the same logarithm.
For the heat-kernel method see [Vassilevich](https://arxiv.org/abs/hep-th/0306138).
The common inverse-square term needs care. At the regular origin
F=pi-k0 x+O(x^3) the difference V tends to
-4 k0^2+20 k0^4/(3 pi^2), which is bounded. The free radial heat
diagonal times sqrt(4 pi t) tends to one at interior points and
is bounded by one by comparison to free diffusion with nonnegative
potential and Dirichlet walls. Thus the leading integrated coefficient
follows by dominated convergence on a finite interval. Higher
insertions of bounded V start at O(t^(3/2)) in the heat trace.
Localized tests below also keep clear of the endpoints.

## 2. Why the original couplings cannot suffice

Hold coordinates and energy units fixed during parameter variation.
The classical static terms are proportional to f^2 and g^2 in
physical coordinates. At reference couplings E_cl=alpha_g(I2+IC)/2
with alpha_g=g^2/(4 pi). Even allowing independent first-order
coefficient shifts gives only a I2+b IC. A change in the determinant
from that running is higher order here. The vacuum subtraction has
already removed the common vacuum energy.

Define F_s(x)=F(x/s). Scale the two parts of L separately:

    I2(s)=s I2,      IC(s)=IC/s,      L(s)=A/s+B/s^3,
    A=-integral sin^2(F)/x^2 dx/pi,   B=integral Z/x^4 dx/(4 pi).

If B is nonzero the log cannot be removed by those two shifts.
A direct check independent of the solved profile takes F=2 atan(1/x).
Here A=-1. The integral of p^2/x^4 equals 10/pi. The q q_FF
part is nonnegative below x=1. Above one its magnitude divided by
x^4 is bounded by 8/(pi x^5), with integral 2/pi. Thus B>=2/pi^2.
The argument uses this profile to test the functional, without
requiring that it be a stationary solution.

For the actual unit solution even allowing the two shifts to hold
both the value and the dilation derivative fixed at s=1 leaves

    a=B/I2,    b=-(A+2B)/IC,
    R(s)=L(s)+a I2(s)+b IC(s)=B (s^2-1)^2/s^3,
    R''(1)=8B.

This diagnostic compares the original two shapes of energy terms.
It grants more freedom than keeping the measured flux g fixed.
Matching the value and derivative in one direction does not match
the full stationary field or the stiffness against other variations.

The directly measurable numerical contrast here is the combination
of three computed energies C[E]=E(.8)-2.05 E(1)+E(1.25). It
annihilates s and 1/s identically. On the infinite domain

    C[L]=B (.8^3+1.25^3-2.05).

Finite walls truncate the integrals. The numerical log coefficient
is also computed separately up to each wall, keeping the inverse
length cutoff h^(-1) the same for all shapes. Endpoint tail effects
are checked by mesh refinement at both walls.

## 3. The stationary profile and barrier are both affected

Under a change mu -> exp(t) mu the subtracted loop at fixed
matching coefficients changes by t L. Physical predictions would
be independent of mu if the full running counterterms were supplied.
For the two-term calibration above the residual change is t R.
Let d=b-a. A compact variation eta about the 161 solution gives

    delta R = integral eta [W_F/(4 pi)+2 d q p]/x^2 dx.

Here delta I2=-delta IC by classical stationarity. The loop term
agrees with the variance source in 171 since W_F=S_FF and the
canonical point variance per log cutoff is 1/(2 pi). With psi=x eta,
the variation of the restoring operator at fixed background also
has to account for inertia. The kinetic normalization changes from
alpha_g to alpha_g+2 t a. Subtracting its effect at first order gives

    alpha_g dV_wave/dt = [W_FF/(4 pi)+2 d Z]/x^4.

Use W_F=-4 sin(2F)+(3 p q_FF+q q_FFF)/x^2 and
W_FF=-8 cos(2F)+(3 q_FF^2+4 p q_FFF+q q_FFFF)/x^2.
The formula is a sensitivity of the frozen profile, not the full
pole shift. A consistent calculation would also solve for the shifted
background and the frequency-dependent quantum response. Near the
center the linearized sensitivity can be singular. Do not propagate
a finite extrapolation of this first-order potential into the origin.

As a supplementary check vary the field on separate annuli using
eta=max(1-((x-c)/.05)^2,0)^5 and take centered differences of
R[F+t eta]. Compare its first derivative and the quotient

    (delta^2 R - 2 a integral psi D_F psi dx)/integral psi^2 dx.

This tests the stated wave sensitivity away from any center issue.
A coordinate-independent direction of change in damping cannot be
read from these signed local variations.

## 4. Numerical conventions

The [trace code](../scripts/phase172.py) uses real tridiagonal
Dirichlet operators with the kinetic difference and potential of
171. Eigenvalues are sorted, square roots paired before summation,
and any nonpositive lowest level rejected. Dilation backgrounds
are held externally to sample the static effective energy. They
are not proposed new stationary states. For the continuous integrals
use Simpson quadrature in log radius and the leading omitted central
term. The trial's 1/x tail uses its own gradient correction 12/x_max.
Wall changes test infrared sensitivity. They cannot fix a finite
ultraviolet matching coefficient.
