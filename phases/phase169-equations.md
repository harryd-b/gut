# Phase 169 | Which clock does a radial wave read?

[Protocol](phase169-plan.md). Add the Einstein equation with zero
cosmological constant to the minimally coupled [161](phase161-equations.md)
matter sector. This is an extra physical assumption. The uncharged
framework for comparison is [self-gravitating wave maps](https://th.if.uj.edu.pl/~bizon/files/papers/cqg_wmtails.pdf).
Use signature -+++ and positive kinetic energy. In units of
l=|g|/(4 pi f) use areal x=r/l and t normalized at infinity.

    ds^2/l^2 = -A^2 N dt^2 + dx^2/N + x^2 dOmega^2,
    C = 2G m(r)/r,  N=1-C,  a=log A,  B=A N,
    kappa=4 pi G f^2,  y=log x,  V=F_y.

At fixed position proper time in these units runs at A sqrt(N).
The radial light speed in x is B. The two coincide at the center.
A common replacement d tau=alpha(t) dt in a prescribed waveform
leaves its attenuation between phase crossings unchanged since
both log amplitude and phase increments contain the same integral
of alpha. Spatial gradients and field equations can change that result.

## Constraints and charged background

The electric field in a local orthonormal frame is g q/(4 pi r^2)
up to charge orientation. In spherical symmetry the conserved radial
current accounts for its time variation. Its energy density is E^2/2
and radial pressure is -E^2/2. The topological source term is metric
independent. Put

    q=1-(F-sin F cos F)/pi,  U=2 sin^2 F + q^2/x^2,
    S=U_F/2,  W=S_F,  T=x F_t/B.

Using m_r=4 pi r^2 rho and a_r=4 pi G r (rho+p_r)/N, the radial
Einstein constraints and momentum equation become

    C_y=kappa [N(V^2+T^2)+U]-C,
    a_y=kappa (V^2+T^2),     C_t=2 kappa N V F_t.

The electric stress contributes to C_y and cancels out of a_y.
The matter equation after eliminating the longitudinal field is

    partial_t(x^2 F_t/B) - partial_x(x^2 B F_x) + A S = 0.

For a static solution define b=(log B)_y=(C-kappa U)/N. Then

    V_y=S/N-(1+b)V.

At the inner endpoint use V=F-pi and C=kappa V^2 to leading
order. At the outer endpoint take V=-2F and a=0. The normalized
mass M/(|g| f) is half the integral of N V^2+U in dx including
the leading interior and exterior tails of 161. Thus asymptotically
N=1-2 kappa [M/(|g| f)]/x+kappa/x^2+... .

## Metric response to the disturbance

Perturb F by eta in this gauge. The linearized constraints with
regular center and fixed asymptotic time give

    delta C=2 kappa N V eta,     (delta a)_y=2 kappa V eta_y,
    d=delta log B=delta a-2 kappa V eta,    d_y=-2 kappa V_y eta.

The first relation also follows from the momentum equation for
nonzero frequency. In particular the central log clock responds
as -2 kappa integral V eta_y dy. The sign depends on the shape.
An infinitesimal rescaling eta proportional to V gives zero at
the center by integration of the endpoint term. A slower central
clock is not a universal consequence of adding a perturbation.

Linearizing the spatial derivative gives an extra term
-A S d - x B V d_y. The source adds A S delta a. The local
coefficient of eta is therefore A times

    W_live = W + 2 kappa V (S + N V_y).

This eliminates both gravitational constraints. Freezing the metric
during oscillations retains the same curved background and uses W
alone. It is a diagnostic and does not solve the Einstein constraints.

Let psi=x eta and dz/dx=1/B. Then

    psi_tt - psi_zz + B^2 D psi/x^2 = 0,    D=W_live/N + b.

At the origin the regular field is O(x^2). The zero-frequency regular
solution is screened for nodes using psi=x^2 u. A strictly positive
zero-energy solution h on the entire half-line would make the
quadratic form integral h^2 |(psi/h)_z|^2 for compact tests, by
integration by parts. Positivity on a finite mesh is evidence only.

## Outgoing test

Use exp(-i w t) with w=omega-i gamma. In y the equation for u is

    u_yy = [D-2-2b-(w x/B)^2] u - (3+b) u_y.

Initialize u=1 and u_y=0 at the small-radius cutoff. Outside the
matching radius use psi=exp(i w z) g and integrate backwards along
a complex x ray as in [168](phase168-methods.md), continuing the
background on the same ray. Factoring out z includes the gravitational
logarithmic phase. The remaining equation is

    g_xx=D g/x^2 - (b/x+2i w/B)g_x.

Use the leading g=1+i/(w x) and its derivative at the far end.
Match logarithmic behavior via the Wronskian, without division by
psi. Continue in w/A(0) to improve conditioning. This ratio describes
a change of units to central clock time, not a separate local pole.

[Background](../scripts/phase169.py) log domains are [-10,8] and
[-12,10], with collocation tolerances 2e-8 and 1e-9. [Pole](../scripts/phase169_pole.py)
radii are 2 and 3, ray angles 0.9 and 1.1 radians and lengths 32
and 48 divided by the predicted frequency magnitude (floor 0.02).
Relative integration tolerances are 2e-8 and 2e-10.

The [real-frequency check](../scripts/phase169_check.py) starts at
the regular origin and integrates only along the real axis. For fixed
core normalization the inverse of psi^2+(psi_z/w)^2 at large radius
measures squared response per unit asymptotic wave amplitude. Evaluate
at x=100/omega for 25 frequencies within three predicted half widths.
Compare the normalized intensity with 1/(1+offset^2). This tests the
predicted narrow widths without assuming complex continuation, though
the centers and scan scales come from the pole calculation.
