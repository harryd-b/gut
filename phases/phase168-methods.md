# Phase 168 | Scattering, energy transport and complex continuation

[Results](phase168-results.md). The [main computation](../scripts/phase168.py)
uses the dimensionless radial equation from [162](phase162-derivation.md)

    psi_tt - psi_xx + V psi = 0,     V=W/x^2,     psi=x delta F.

Solve the monotone background with the 161 boundary conditions on
log radius [-14,11]. At both ends V has leading term 2/x^2. This
free comparison is the centrifugal channel of order one for the
reduced radial profile. It does not identify a particle spin.

## Regular solution and unit incident normalization

For k>0 the regular mode is proportional to
x^2 [1+(V_regular(0)-k^2)x^2/10+...]. Estimate V_regular at the
first grid point and use that series at the first two nodes.
With a_i=1+h^2(k^2-V_i)/12 and w_i=a_i psi_i the Numerov step is

    w_(i+1) = (12/a_i-10) w_i - w_(i-1).

Match psi and its five-point derivative at R to A J - B N,
with J=sin(z)/z-cos(z), N=-cos(z)/z-sin(z), z=kR. Their Wronskian
in z is one. Unwrap atan2(B,A) and subtract the free numerical
phase at the same grid and matching radius. The ratio of outgoing
to incoming coefficients relative to free propagation is exp(2i delta).
Stationary phase gives delay 2 d(delta)/dk for wave frequency k,
as in the [elastic phase convention](https://arxiv.org/abs/hep-ph/0208197).
Differentiate on the uniform grid. The free delay magnitude is below
0.001 on the coarse grid and 0.000063 on the fine grid.
The core diagnostic integrates psi^2/(A^2+B^2) to x=2. Matching
neglects the residual O(x^-6) potential outside R. Doubling R tests
sensitivity. No artificial outer wall enters this calculation.

## Time domain

Use the centered second difference for both derivatives, fixed zero
endpoints and dt=0.4h. Launch zero displacement with the registered
velocity normalized by h times the sum of squares. The first step is
dt times the velocity. Wall radii 34 and 40 preclude a reflected
signal in the core through t=24 even at the stencil propagation
speed h/dt=2.5. The shortest possible return time is
(2 times 34 - 1.2 - 2)/2.5 = 25.92.

For successive states p,u the conserved reduced energy is

    h sum_i [((u_i-p_i)/dt)^2 + V_i p_i u_i]
      + sum_bonds (p_(i+1)-p_i)(u_(i+1)-u_i)/h.

Include sites through m=2/h and bonds ending there for core energy.
For next state n, multiplying the update by n-p and telescoping
gives outward energy increment -(n_m-p_m)(u_(m+1)-u_m)/h.
Accumulate independently. This convention assigns the gradient
boundary term of the psi transformation to the reduced energy.
It measures transport of perturbations, excluding background rest
energy. Sampling of positive maxima uses every integration step.
The CSV retains every 0.01 and the first step.

## Supplementary complex-frequency calculation

The [root solver](../scripts/phase168_pole.py) uses an exterior
complex ray to impose outgoing conditions. For context see
[complex scaling and outgoing poles](https://arxiv.org/abs/nucl-th/9305001).
At k=omega-i gamma with gamma>0 the outgoing wave grows on the
real spatial axis. For z=R+t exp(i alpha) and Im(k exp(i alpha))>0
it decays along the ray. Continue the background using

    F_z = v/z,    v_z = [sin(2F)+q q_F/z^2-v]/z.

No complex conjugates enter the analytic continuation. Outside R
write psi=exp(i k z) g, so g''=Vg-2ik g'. Initialize g=1+i/(kz)
and g'=-i/(kz^2) at the ray end, exact for the free potential.
Integrate backwards. Inside R use psi=x^2 u and y=log x, so
u_yy=(W-2-k^2 x^2)u-3u_y. Start at y=-13 with u=1 and u_y=0.
The residual is the Wronskian at R divided by exp(i k R).
Solve its real and imaginary parts simultaneously. Check its slope
by centered differences with real increment 1e-5. Finite rays and
numerical continuation provide evidence for a simple outgoing pole,
without a proof of analyticity in the entire sector.

For the [plot](../scripts/phase168_plot.py) and later waveform checks,
fit exp(-gamma t)(a cos(omega t)+b sin(omega t)) by least squares
on [3,6). The absolute magnitudes at its extrema are
sqrt(a^2+b^2) exp(-gamma t) omega/sqrt(omega^2+gamma^2).
Only the first root setting supplies omega and gamma for this test.
All eight CSV files and the chart reproduced byte for byte in a
fresh checkout of d207e02.
