# Phase 161 | Supplementary angular stability screen

[Script](../scripts/phase161_angular.py) · [Data](../data/phase161/angular.csv).
This finite-dimensional test extends the registered radial and affine checks.

Use a spherical harmonic Y of mean square one and L=l(l+1).
Vary F by ε A(x)Y and the angular unit vector by the sphere
exponential of ε B(x) grad Y. The enclosed charge fraction is the
mean of q(F) times the angular Jacobian. The first Jacobian variation
is −L B Y. Its integrated second variation vanishes by fixed degree.
The ε² coefficient of the enclosed monopole is
q_FF A²/2 − L q_F A B. The linear charge multipole per log radius
y=log x is ρ=∂y(q_F A)−L B ∂y q.

Using mean |grad Y|²=L and mean |Hess Y|²=L(L−1), the local
coefficient of ε² including the monopole change is the integral in dx of

    x² A'² + (L+2 cos(2F)+q q_FF/x²) A²
    + L sin²F [x² B'²+(L−2)B²]
    − 2L [sin(2F)+q q_F/x²] A B.

Add the nonlocal Coulomb double integral in dy dy' of
ρ(y)ρ(y') x_<^l / [(2l+1) x_>^(l+1)]. Divergence-free angular
variations replace grad Y by its tangent-plane quarter turn. They
have no linear charge or cross term and retain the nonnegative B
form, with constant l=1 rotations as zero modes.

For the coupled sector use the norm ∫(A²+L sin²F B²)dx. Expand
√x A and √(Lx) sin F B in independent Gaussian bases in log radius,
with an endpoint window. Use 12, 24, 40 centres from −6 to 3 and
4001 or 8001 grid points on x from 1e−7 to 1000. The finer grid
and 40 centres give lowest static Rayleigh quotients of 0.00357,
2.089, 5.979, 11.774, 29.173 and 54.408 for l=1,2,3,4,6,8.
These basis-dependent values are not oscillation frequencies.

Translation is a stringent control at l=1. With A=F' and B=1/x,
local and Coulomb pieces are about −20.41578 and +20.41579,
giving normalized residual 1.43e−7 on the fine grid. The exact
translation is a zero mode on all space. For basis size zero the
two check columns give the unnormalized contributions for this
particular vector. Otherwise they give the lowest eigenvalues of
each term separately, which need not add to the combined minimum.
Dropping the field response would give a false negative direction.
This does not exclude negative directions outside the trial spaces
or establish nonlinear stability.
