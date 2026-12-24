# Phase 200 | Does the vacuum remove the exterior response?

[Plan](phase200-plan.md) · [Solver](../scripts/phase200.py) · [Independent checks](../scripts/phase200_check.py)

**Only partial cancellation occurs in this projection.** None of six
frequency cutoffs meets both 1% tests. A large part of the apparent
vacuum inertia comes from omitting an angular fluctuation. The vacuum
itself has zero magnetic vertex through quadratic order. We have no
volume-independent prediction for the electron.

## Correction to the previous phases

Let the common angular speed be $v$ and write its Lagrangian terms as
$Iv^2/2+Mv$, where $M/I=k^T\dot a-l^Ta\dot s$. At fixed
$J=Iv+M$ the reduced expression is

$$
L-Jv= L_{\rm rest}-(J-M)^2/(2I).
$$

The cross term is **positive** $JM/I$. Up to a total derivative it is
$-J(k'+l)^Ta\dot s$. The original [198](phase198-results.md) and
[199](phase199-results.md) calculations used the opposite sign.
Commit 7a6b45c corrects the equations, code and numerical tables.
The quarter-cycle offset changes direction. The nine-twist stationary
coefficient becomes +0.34176. The prescribed loop, loss of core
overlap, large size variance and volume sensitivity are unchanged.
Agreement between covariance and energy derivatives could not catch
a sign common to both Hamiltonians. The separate algebra check now
starts before the elimination.

## What can be compared?

Use the same small rotation rate $\Omega$ and uniform probe $b$ on the
winding and the constant field. The vacuum has no finite collective
orientation inertia to invert at fixed spin. Form the difference first.
In the reduced units of Phase 198 write the effective Lagrangian terms as

$$
\tfrac12(I+\hbar_*\Delta I)\Omega^2+
(m+\hbar_*\Delta m)b\Omega .
$$

Here $I$ and $m$ are the classical inertia and second charge moment.
At fixed reduced momentum the coefficient of the first correction to
the dipole per spin, per $\hbar_*$, is

$$
C=\Delta m/I-m\Delta I/I^2 .
$$

This dimensionless diagnostic is not an electron g factor. It includes
direct and pair terms of the two retained sectors at a fixed classical
background. It excludes relaxation of the background by quantum
fluctuations, other angular sectors and independent Maxwell waves.
In particular the large variance in Phase 199 makes a quantitative
small-fluctuation expansion at the project's coupling unreliable.

## Fields and boundary conditions

Use the [161 action](phase161-equations.md) with instantaneous Maxwell
inertia. At the winding $U=(\cos F,\sin F\,\hat r)$ take a tangent
$\xi=p\,\partial_F U+t\sin\theta\,\hat e_\phi$ and use the geodesic
map $U\cos|\xi|+\xi\,\mathrm{sinc}|\xi|$. The axial component is a
Cartesian displacement, so no inverse background amplitude is needed
to define it at the vacuum. Reduced fields $xp,xt$ vanish at both ends
in both boxes. The background is held at its value at the outer wall.

The radial operator is from [168](phase168-methods.md), with kinetic
weight 3/2. The axial operator is $-\partial_x^2+H''/H$ for
$H=x\sin F$, with the [176](phase176-derivation.md) magnetic inertia
added to its kinetic metric. Use the same second-difference stencil
for $H''$ and the fluctuation. Direct sampling of the continuum
potential gave a spurious negative lowest eigenvalue on coarse grids.
With the consistent stencil the lowest eigenvalue is positive and
approaches zero. Exclude this near-common orientation from the winding
fluctuations. Its normalized overlap with $H$ exceeds 0.995 in the
reported runs. There is no corresponding collective rotation to
exclude in the vacuum. This finite-wall prescription is an approximation.

## Terms in the calculation

Write $S=\sin F$, $c=\cos F$, $dq=-2S^2F'dx/\pi$, and
$G(x,y)=\min(x,y)^2/(3\max(x,y))$. Use the notation
$A=Gdq$ for contraction on the second argument. For each normalized
mode the quadratic coefficient of the dipole-weighted radial charge
integrated against a test function $a$ is

$$
D[a]=\int\left[
\frac{2Sc}{\pi}a'p^2+
\frac{4Sc}{5\pi}a't^2+\frac{2F'}{5\pi}a t^2
\right]dx .
$$

This follows by expanding the target volume in the coordinates
$(U_0,U_3,\phi)$ and integrating with the dipole weight
$3\sin^2\theta/2$. The axial displacement changes the polar angle
at second order. Dropping that change loses the last term.
[Direct integration](../data/phase200/tangent.csv) of the Cartesian
map for smooth test fields verifies both coefficients and the scalar
inertia to relative error below $10^{-6}$.

The direct dipole coefficient is $D[x^2]$. The direct inertia is

$$
\int x^2[\cos(2F)p^2+(1-4S^2/5)t^2]dx+
2D[A]+\int u'(x)G(x,y)u'(y)\,dx\,dy,
\quad u=-2S^2p/\pi .
$$

The last term uses $\partial_x\partial_y G=\delta(x-y)-2G/(xy)$.
Each direct term is weighted by the mode variance $1/(2w)$ per
$\hbar_*$ and the squared frequency regulator.

For a radial and axial pair let $v=t/S$ on the nonzero winding
interior and $d=-u$. The angular velocity and probe couplings, up to
a shared sign, are

$$
T=\int [2x^2Sc\,p v + d\, (v A'+(G(v\,dq))')]dx,\qquad
Q=\int 2xdv\,dx .
$$

They are the unreduced versions of the Phase 199 vertices. Subtract
$T^2/[2(w+\nu)]$ from the inertia and $TQ/[2(w+\nu)]$ from the
dipole, using one factor $\exp[-(w/\Lambda)^2]$ on each mode.
These sums include the canonical momentum shift. The expansion is a
static derivative at zero rotation in each finite box.

## Vacuum control

The pullback current starts at third order about constant $U$.
Consequently both direct and pair magnetic terms vanish at this order.
The free radial and axial spectra coincide with potential $2/x^2$.
For each matched frequency the projected direct inertia is $5/(6w)$,
and the pair term is $2/(3w)$. Their difference $1/(6w)$ is subtracted
with the same regulator.

This residual has a useful explanation. Rotating the axial tangent
produces a component outside the radial subspace. The normalized radial
overlap squared is $2/3$, leaving $1/3$ in the missing polar direction.
Including that partner in the free vacuum adds $1/(6w)$ directly and
subtracts $1/(3w)$ through the pair. The full free response vanishes.
The independent Cartesian oscillator check also gives frequencies
$w\pm\Omega$ with unchanged zero-point sum. There is no justification
for interpreting the projected vacuum remainder as physical magnetism.

## Results

[Matched data](../data/phase200/matched.csv) at cutoff 2 and spacing 0.025,
in reduced units per $\hbar_*$.

| Radius | Direct inertia | Pair subtraction | Vacuum subtraction | Remaining inertia | Remaining dipole | C |
|---:|---:|---:|---:|---:|---:|---:|
| 16 | 7.010 | 5.469 | 1.447 | 0.0929 | 0.01946 | −0.1602 |
| 32 | 19.979 | 15.793 | 4.058 | 0.1283 | 0.01562 | −0.2571 |
| 64 | 51.915 | 41.286 | 10.462 | 0.1675 | 0.01236 | −0.3612 |

[Refinement checks](../data/phase200/stability.csv) divide absolute
differences by the magnitude of the larger-box or finer-grid result.
At cutoff 2 the mesh change is 0.53% and the domain change is 28.82%.
Across all cutoffs the domain changes range from 28.82% to 84.73%.
The calculations show a residual dependence over the sampled range.
They do not prove divergence in an infinite domain.

## Decision

Keep the common probe comparison. Complete the angular sector on the
winding side before assigning significance to the residual. Start with
the polar partner required by rotation and check closure under the
winding Hessian, including any other coupled harmonics. Require the free
response to vanish without manual subtraction of an incomplete multiplet.
A successful cancellation would still leave the small-motion and
[hydrogen](phase196-results.md) problems.

Run from the repository root with NumPy and SciPy.

~~~text
python -B scripts/phase200.py data/phase200
python -B scripts/phase200_check.py data/phase200
~~~
