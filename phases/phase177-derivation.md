# Phase 177 | Constrained electric multipoles

Use [161](phase161-equations.md) and the dimensionless conventions of
[176](phase176-derivation.md). Let Y be a real unit-normalized spherical
harmonic of degree j, $L=\sqrt{j(j+1)}$, $T=\nabla_\Omega Y/L$ and
$H=x\sin F$. Perturb the radial angle by $aY$ and move the target
direction along the sphere by $dT$. Define $u=xa$, $v=Hd$.
For j = 2 these span the two polar sigma waves. The axial wave has
opposite parity. The choices of magnetic quantum number are degenerate.

## Charge constraint

Use electric fields in units $f/\ell$ so the background is $q/x^2$.
Write $p=q_F=-2\sin^2 F/\pi$, $b=q'/H$. The displacement of the
winding distribution has radial component $-aY/F'$ and tangential
component $-xdT$. Multiplying by $q'/x^2$ gives the polarization

$$
P_r=-paY/x^2,\qquad P_t=-q'dT/x.
$$

The linear source is $(-\mathrm{div}\,P,\dot P)$ by pullback of the
volume form. Hence $D=\delta E+P$ is divergence free. Set
$D_r=LzY/x^2$, $D_t=z'T/x$, $\delta B=-\dot z\,\hat x\times T/x$.
This solves Gauss and Ampere identically. The linear Maxwell energy
integrated over angles and radius is half the integral of

$$
\dot z^2+(Lz/x+pu/x^2)^2+(z'+bv)^2.
$$

Faraday gives the z equation below. The source work on a displacement
is $\delta E\cdot\delta P$ in virtual-work notation, giving the same
couplings by varying the electric squares at fixed D. No independent
longitudinal photon is added.

The background electric field also couples to the second-order
density. The degree inside a sphere is the angular average of q of
the perturbed angle times the angular Jacobian of the displaced
direction. This follows by writing the volume form as the exterior
derivative of q times the target area form with the fixed origin
contribution understood. The Jacobian varies by $-LdY$ and integrates
to a constant. Thus its quadratic contribution to the electric energy
after angular integration is $q(q_{FF}a^2/2-Lpad)/x^2$.
This term is needed even though the fluctuating electric field has
already been squared.

## Quadratic operator

The angular identity map on the unit sphere has second variation
$\int(|\nabla T|^2-|T|^2)=L^2-2$ by commuting sphere derivatives.
Expansion of the target factor $\sin^2 F$ gives the sigma cross term
$-2L\cos F\,uv/x^2$. Integrating the d gradient by parts contributes
$H''/H$. With $X=(u,v,z)^t$, $B_{32}=b$ as the only nonzero entry,
the reduced action up to the common factor $f^2\ell^2$ is

$$
\frac12\int d\tau\,dx\left[|\dot X|^2-|X'+BX|^2-X^t W X\right].
$$

The symmetric matrix has entries

$$
\begin{aligned}
W_{11}&=(L^2+2\cos 2F)/x^2+(p^2+q q_{FF})/x^4,\\
W_{22}&=H''/H+(L^2-2)/x^2, \quad W_{33}=L^2/x^2,\\
W_{12}&=-2L\cos F/x^2-Lqp/(x^4\sin F),\\
W_{13}&=Lp/x^3,\quad W_{23}=0 .
\end{aligned}
$$

The $b^2$ term is inside the gradient square. The background equation
gives $H''/H=(2\cos^2 F-(xF')^2)/x^2-q\sin(2F)/(\pi x^4)$.
For frequency k and canonical radial momentum $M=X'+BX$,

$$
X'=M-BX,\qquad M'=(W-k^2 I)X+B^t M .
$$

Dropping v and z at j = 0 recovers the radial potential. At j = 1
a unit translation gives $X=(-xF',-L\sin F,Lq/x)$ and
$M_3=-Lq/x^2$. The [scan](../scripts/phase177.py) checks all six
first-order equations by finite differences, with maximum log-radius
residual below 6.1e-8. In the far field the sigma block of $x^2W$
has diagonal $L^2+2,L^2$ and off diagonal $-2L$.
At the origin the sign reverses. Both limits give orbital orders
j minus one and j plus one. Maxwell has order j.

## Scattering and complex frequency

For j = 2 start the three regular columns in the inner eigenbasis
with powers $x^2,x^4,x^3$ and leading canonical momenta. For the
outgoing basis use free Riccati-Hankel functions of orders 1, 3, 2
normalized to $\exp(ikx)$ at infinity in the outer eigenbasis.
The bilinear Wronskian $A=X_G^t M_U-M_G^t X_U$ of outgoing G
and regular U is conserved by the canonical system. At real k,
$S=-\overline A A^{-1}$. Its free diagonal is $(1,1,-1)$ because
the regular sine phases depend on orbital order. The initial free
comparison with identity gave a spurious error of two for order two.
The corrected reference affects neither conversion nor phase derivatives.

The [pole search](../scripts/phase177_poles.py) uses the complex rays
of [176](phase176-derivation.md). Each free Wronskian is
$(2l+1)!!(i/k)^l$ for regular normalization $x^{l+1}$.
Use $-k^6\det A/4725$ so the free control approaches one.
Count its phase turns, then solve for the real and imaginary parts
of a zero. The deeper rectangle and initial guess were chosen after
the delay scan. The [adaptive check](../scripts/phase177_check.py)
uses DOP853 with log radius inside, a different complex ray and a
smaller inner cutoff. It shares the equations with the RK4 solver.

The static test integrates the gradient square and potential at element
midpoints using continuous piecewise linear X with zero endpoints.
Positive successive block Schur complements certify positivity of
each discrete matrix. Their pivot values depend on mesh normalization
and are not eigenfrequencies or a continuum gap.
