# Phase 182 | Two limits of trapping

## Fixed angular order, increasing compactness

The [radial calculation](../scripts/phase182.py) continues the linear
[169](phase169-equations.md) mode with its spherical Einstein constraints.
The static solve uses additional mesh near the minimum of N above
coupling 0.410. The lapse A is normalized at infinity. At a real
frequency put $a=A(0)$, $u=\omega/a$, $y=\log x$ and $p=\psi_s/a$
with s the optical radial coordinate. Then

$$
\psi_y=(ax/B)p,\qquad p_y=(BD/(ax)-u^2 ax/B)\psi .
$$

Here D is the radial coefficient from 169. Use the regular inner
logarithmic derivative $p/\psi=2B/(ax)$ and integrate outward.
Integrate a unit outgoing dipole from the far exterior inward, using
$\psi=1+i/z$, $p=u(i-1/z-i/z^2)$ at $z=\omega x_{\rm end}$
after removing a constant phase. Beyond the static mesh continue the
leading charged vacuum metric. The exact outgoing current of these
boundary data is $\mathrm{Im}(\bar\psi p)=u$.

Match the real parts of $p/\psi$ at a common radius. Call the inner
minus outer real mismatch F. At its zero the imaginary mismatch is
$-u/|\psi_{\rm out}|^2$. Expanding the complex matching condition
to leading narrow-width order gives

$$
\gamma \simeq -\frac{a u}{|\psi_{\rm out}|^2 F'(u)} .
$$

This uses the conserved current instead of extracting a tiny imaginary
difference numerically. Integrate the u derivative with the same ODE
and additional source $-2u(ax/B)\psi$ in the momentum equation,
including the derivative of the boundary data at fixed end radius.
Check against a centered difference. Vary the joining radius from
0.52 to 0.48, far phase from approximately 90 to 150, profile tolerance,
interpolation grids and radial integration tolerance. Recovery of
the known complex poles checks the approximation in the overlap region.
Numerical uncertainty of the real frequency may exceed a width.
This is a flux estimate, not a direct resolution of the narrow peak.

A finite continuation does not establish an arbitrarily long lifetime
at fixed order. Neither a failed mesh nor an apparent trend establishes
a limiting regular solution. The optical calculation below uses a
different limit and a different perturbation sector.

## Fixed geometry, increasing angular order

There is a conditional route to arbitrarily slow leakage in the
linear **frozen** electric equations. It requires a regular background
with an optical well and arbitrarily fine angular structure. The
argument adapts the stable trapping idea of
[Keir](https://arxiv.org/abs/1404.7036) and
[Cardoso et al.](https://arxiv.org/abs/1406.5510) to the matrix
operator here. Those papers do not establish this model's spectrum.

In the [179 electric form](phase179-methods.md), let
$L=\sqrt{j(j+1)}$, $V=A^2N/x^2$, $D_s=\partial_s+C$. Here D with a
subscript denotes a derivative. The spatial operator is

$$
H_L=D_s^\dagger D_s+L^2 V I+L W_1+W_0.
$$

C is independent of j. The two real symmetric remainder matrices
divided by V are bounded on each fixed regular background. This follows
from the displayed [177 entries](phase177-derivation.md), smooth
origin ($\sin F=O(x)$), $N$ bounded away from zero and the vacuum
tail. Thus $H_L$ is nonnegative for sufficiently large L. The
constants need not be uniform in compactness.

Suppose V has an interior well with bottom $V_0>0$ and higher
shoulders on both sides. Impose temporary Dirichlet endpoints in
those shoulders. The lowest interval eigenvalue satisfies
$\lambda_L=L^2 V_0+O(L)$ by the lower form bound and a trial bump
of width $L^{-1/2}$ at a smooth minimum. Normalize its eigenvector
U in the optical radial norm. On two closed shoulder strips where
$V>V_0+\delta$ choose a scalar weight $\phi$ rising from zero
toward either endpoint with $|\phi'|^2<\delta/2$, constant elsewhere
and zero across the well. Integration by parts gives

$$
0=\|D_s(e^{L\phi}U)\|^2+
\langle e^{L\phi}U,(W_L-\lambda_L-L^2|\phi'|^2)e^{L\phi}U\rangle
$$

where $W_L$ is the full multiplication potential. The weight can
stay positive only in the forbidden shoulders. The negative part
in the unweighted interior is at most order L. Therefore U and its
first derivative are exponentially small, up to polynomial factors,
on strips where the weight is strictly positive. Cut U off smoothly
there before extending by zero. The commutator of $H_L$ with this
cutoff contains only first derivatives and bounded coefficients.
The resulting unit vector v has residual
$\|(H_L-\lambda_L)v\|\le C_1 e^{-cL}$ for some positive c.

The exact free evolution with initial data $(v,0)$ differs from
$v\cos(\sqrt{\lambda_L}t)$ in wave energy norm by at most
$t C_1 e^{-cL}$ by the forced-wave energy estimate. This gives
arbitrarily long **finite** persistence of suitable packets without
a horizon, conditional on the optical well and unlimited L. These
are approximate modes. It neither produces a real bound state
for any finite j nor contradicts [181](phase181-methods.md).
Frequency grows with L. No estimate of a specific required j,
uniform nonlinear stability, physical ultraviolet validity or
survival under metric perturbations follows.

The numerical optical test locates the inner minimum and outer
maximum via $d\log V/dy=b+\kappa F_y^2-2$, then computes the outer
exit at $V=V_0$ and the integral of $\sqrt{V-V_0}\,ds$ between
minimum and exit. This integral is a barrier diagnostic only.
It is not used to assign a lifetime or a finite-j decay exponent.
