# Phase 197 | Does orientation generate intrinsic magnetism?

[Plan](phase197-plan.md) · [Constrained calculation](../scripts/phase197.py) · [Independent checks](../scripts/phase197_check.py)

**Different layers can change the instantaneous dipole at fixed angular
momentum. The extra term averages to zero for bounded relative twists.**
In the fixed-profile, slow axial sector the permanent magnetic moment
remains the circulation of the original electric source. This leaves
both [Phase 196](phase196-results.md) electron discrepancies unresolved.

## Which current couples to a probe?

Before imposing symmetry the [Phase 161](phase161-equations.md) action
has the field kinetic term, Maxwell term and $-g A_\mu J^\mu[U]$.
The unit field has ordinary derivatives and is neutral under Maxwell
gauge transformations. Varying $A_\mu$ gives
$\partial_\nu F^{\nu\mu}=gJ^\mu$. The generator of a target rotation
$T$ instead has Noether current
$(\partial\mathcal L/\partial(\partial_\mu U))\cdot TU$ including the
interaction contribution. No term couples the probe directly to this
second current. On a stationary classical solution the implicit variation
through the fields drops out of the first derivative of the on-shell
action at fixed boundary data. Higher response and quantum corrections
are separate questions.

The pullback satisfies $J^\mu\partial_\mu U=0$ since it is dual to
the wedge of three independent target differentials wherever rank is
three. Consequently the spatial current is fixed by transport of field
labels wherever the spatial Jacobian is nonsingular. For fixed scale
$s$ use $x=r/(\ell s)$ and an azimuthal shift $\phi-\theta(x,\tau)$,
$\tau=t/\ell$. The radial derivative of the twist drops out of the
spatial volume form. With $\omega=\dot\theta$,

$$
\mathbf j=\rho\,\omega(x)\,\hat z\times\mathbf r/\ell,\qquad
\mu_z=\frac{Q\ell}{3}\int(sx)^2\omega(x)\,dq .
$$

This is transverse and changes no charge density at linear order.
A static twist alone gives zero current. Breathing adds radial transport
with zero magnetic dipole. The [Cartesian check](../data/phase197/cartesian.csv)
takes alternating determinants of the four-component field and its
finite differences for a tilted axis, nonuniform pre-twist, differential
velocity and dilation. At 32 positions the fine-step maximum relative
density error is below $3\times10^{-8}$ and maximum absolute velocity
component error below $1.1\times10^{-8}$ in the sampled units.

A common target phase moves the prescribed vacuum as in
[Phase 184](phase184-rotation.md). Choosing the odd wavefunction on the
double cover changes the rotor spectrum as in [Phase 195](phase195-results.md).
Neither operation adds a Maxwell vertex. The sign of the wavefunction
does not change a bilinear expectation value.

## A permanent moment versus a transient one

Eliminate the magnetostatic field with the [axial Green function](phase176-derivation.md).
Drop the common inertia factor $2\alpha/3$ and write $A$ for the positive
inertia operator in this section. For fractional radial charge $dq$,

$$
u^T A v=s^3\int x^2\sin^2 F\,u v\,dx+
s\iint u(x)\frac{\min(x,y)^2}{3\max(x,y)}v(y)\,dq(x)dq(y).
$$

The second term is positive semidefinite even for signed sources by
Maxwell field energy. Set $e(x)=1$, $I=e^TAe$, $m^Tv=\int(sx)^2v\,dq$,
$J=e^TA\omega$, $\mathcal M=m^T\omega$ and $T=\omega^TA\omega/2$.
Here $J,T,\mathcal M$ are reduced quantities. The ratio $\mathcal M/J$
in the tables omits fixed prefactors and is not the electron g factor.

The following identity holds at fixed profile and inertia:

$$
\mathcal M=\frac{m^Te}{I}J+
\frac{d}{d\tau}\left[(m^T-\frac{m^Te}{I}e^TA)\theta\right].
$$

The bracket ignores common rotation. For a bounded, single-valued
relative twist functional its average derivative tends to zero. This
also holds for any periodic small twist. A state with persistent
differential velocity would build a gradient
$\theta'=\theta'_0+\tau\omega'$ and pay a positive energy growing as
$\tau^2 s\int x^2\sin^2F\,(\omega')^2dx/2$ in the same reduced units.
The [gradient diagnostic](../data/phase197/response.csv) is positive
in every nonuniform optimum. It is not a lifetime calculation.

For a quantized linear twist with well-defined relative coordinate the
same derivative is a Hamiltonian commutator with vanishing diagonal
matrix elements in stationary states. This argument requires a common
operator domain and a bounded expectation of the relative coordinate.
It does not cover phase slips, changing inertia, unrestricted nonlinear
motion, or full quantum field theory.

## What does an imposed dipole cost?

At fixed $J$ the minimum has $\omega=eJ/I$. The least-cost change
$\Delta$ to its reduced moment lies along the projection
$z=A^{-1}m-e(m^Te)/I$. Completing the square gives

$$
\chi=m^Tz,\qquad
\omega=eJ/I+z\Delta/\chi,\qquad
T_{\min}=\frac{J^2}{2I}+\frac{\Delta^2}{2\chi}.
$$

Compare an added moment equal to the original rigid moment at the
same scale and angular momentum. All ratios are small-speed limits.

| Source and fixed scale | Rigid reduced moment per spin | Minimum extra rotational energy |
|---|---:|---:|
| Original, 1 | 0.652603 | 204.0% |
| Original, 26 | 0.033635 | 85.7% |
| Signed zero-slope control, 26 | 0 within numerical precision | 33.4% |

The first two rows double the respective dipoles. The last restores
the original scale-26 dipole starting from zero, using the signed
coupling introduced as a diagnostic in Phase 196. Percentages are
relative to each row's own rigid kinetic energy at fixed spin. Scale
26 approximates the earlier mean size. These are constrained snapshots,
not a new eigenstate, and the chosen change is independent of electron
data. The [velocity profiles](../data/phase197/speeds.csv) show the
inner layers moving faster than the exterior.

## Weak-field test

Absorb constants into a dimensionless axial probe $b$ so the added
Lagrangian term is $b m^T\omega$. At fixed canonical spin $e^Tp=J$,
minimizing $(p-bm)^TA^{-1}(p-bm)/2$ gives
$(J-bm^Te)^2/(2I)$. The linear moment is exactly the rigid result.
Holding every internal momentum fixed instead can change quadratic
response. It cannot add a permanent moment in the zero-field minimum.
An [independent dense calculation](../data/phase197/probe.csv) using
400 shells and two field steps agrees with the rigid coefficient to
better than $10^{-10}$ in absolute reduced units.

## Limits and next test

The quasistatic elimination omits independent radiation. [Phase 176](phase176-results.md)
separately examined linear axial waves on the original static profile.
This phase says nothing universal about all magnetization currents.
An extra coupling of field strength to an antisymmetric tensor could
supply a conserved current, but its coefficient would require derivation.

The fixed-size condition matters. If a breathing cycle changes the
relative weights of the layers, the derivative identity acquires a
term from the time-dependent coefficients. A useful next test is a
closed cycle of dilation and twist at fixed angular momentum. Derive
the full transported current including radial advection, compute the
cycle integral and check whether the equations sustain a preferred
cycle without an external drive. A hand-imposed phase lag would show
kinematic possibility only. Any magnetic result would still need a
separate explanation of the hydrogen response.

## Reproduction

Run from the repository root with NumPy and SciPy.

~~~text
python -B scripts/phase197.py data/phase197
python -B scripts/phase197_check.py data/phase197
~~~

The first solver uses the tridiagonal inverse of the exponential kernel
on a logarithmic grid, checked by direct inner and outer radial sums.
It verifies both constraints and a further independent perturbation.
Two outer radii (40 and 80) and 6,000 to 24,000 cells meet the registered
0.1% tolerance with absolute tolerance $10^{-7}$ near zero. The rigid
Maxwell term agrees with the previous independent inertia integral to
within 0.01%. A clean Git archive reproduced all four tables after
normalizing line endings.
