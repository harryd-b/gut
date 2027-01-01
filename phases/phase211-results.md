# Phase 211 | Can the current supply the missing motion?

[Plan](phase211-plan.md) · [Previous ambiguity](phase210-results.md)

**Adding normal current saves the translation signal when opposite
views are combined. It misses rigid spin. Even full vector current
and density together leave the kinetic energy and canonical response
undetermined.** The missing data in the regular core include how much
the map stretches in each direction. These tests use the classical
[161 unit map](phase161-equations.md) with the independent photon
removed. The trial maps need not be stationary solutions.

## Opposite views now agree on translation

Write $R_n$ for integration on the plane $n\cdot x=s$. Set
$p_n=R_n\rho$, $H_n(s)=\int_{-\infty}^s p_n(u)du$ and
$K_n=R_n(n\cdot J)$. For a localized conserved current,

$$
\partial_t p_n=-\partial_s K_n,\qquad \partial_t H_n=-K_n.
$$

The tangential divergence integrates to zero. At fixed total winding
$Q$, $H_{-n}(s)=Q-H_n(-s)$ and $K_{-n}(s)=-K_n(-s)$.
Thus both variations change sign. The trial antisymmetric form

$$
\int ds\,(\delta_1 H_n\,\delta_2 K_n-\delta_2 H_n\,\delta_1 K_n)
$$

adds across opposite views. At rest, translate the core by an
infinitesimal displacement along $V$ in variation one and give it
velocity along $V$ in variation two. The result per axis is
$-(n\cdot V)^2\int p_n^2 ds$. For a round core the directional
average replaces the squared projection by $|V|^2/3$. This tests
visibility of motion. It does not establish a canonical normalization.

For a round density translating and rotating instantaneously,
$J=\rho(V+\Omega\times x)$ by the volume pullback. Therefore

$$
R_n J=p_n(s)(V+s\,\Omega\times n),\qquad K_n=p_n(s)n\cdot V.
$$

Rotation contributes zero normal current on every plane. Equivalently
the Fourier transform in $s$ gives only $n\cdot\widehat J(kn)$.
All localized divergence-free currents are invisible to that reading.
Measuring all vector components would recover $J$ componentwise.
This matters for the rotational dipole in [161](phase161-moment.md).

[Plane code](../scripts/phase211_planes.py) · [All grids](../data/phase211/planes.csv)

The code differentiates the moving [207 core](../scripts/phase207.py)
and integrates its spacetime determinants over disks. It uses the
reflection identities to assemble the opposite pairing. On the finest
grid the axial pairing is -0.109016 for either view. The peak magnitude
of the projected rotation current is 0.16078 on this axis. The residual
normal component divided by peak density is below 0.00000032 on both
axes. The tilted axis gives pairing -0.084422.

## What fixes the actual bracket?

Let $D_i=\partial_i U$ and $G_{ij}=D_i\cdot D_j$ be the pullback
metric in physical spatial coordinates. Define the tangent covectors
$B_i$ by $J_i=B_i\cdot\dot U$, replacing column $D_i$ by $-\dot U$
in the signed volume determinant for $\rho$. Then
$B_i\cdot D_j=-\rho\,\delta_{ij}$. Replacing $\dot U$ by any variation
gives $\delta\rho=-\partial_i(B_i\cdot\delta U)$ by continuity
along the variation. For smeared observables with compact tests,
$\rho[u]=\int u\rho$ and $J[v]=\int v_i J_i$, sigma momentum
$\Pi=f^2\dot U$ gives

$$
\{\rho[u],J[v]\}=\frac{1}{f^2}\int
\partial_i u\,(B_i\cdot B_j)\,v_j\,d^3x,\qquad
B_i\cdot B_j=\frac{\mathrm{adj}(G)_{ij}}{(2\pi^2)^2}.
$$

The unit-sphere tangent projector acts trivially on $B$. The second
identity follows by taking the Gram matrix of the cofactors, or by
using $\rho^2=\det G/(2\pi^2)^2$ at full rank and continuity elsewhere.
In particular a diagonal bracket measures the squared area stretch
in the two perpendicular directions. Density fixes just the volume.

Where $\rho\ne0$, the three spatial derivatives span the target
tangent space. Consequently $\dot U=-D_i J_i/\rho$ and the kinetic
energy density is $f^2 J^tGJ/(2\rho^2)$. This is an exact local
relation. At zero density the inversion can fail, including in vacuum.

## Identical winding, different mechanics

Rotate $U_1+iU_2$ by phase $aU_3+b$, holding $U_0,U_3$ fixed.
In polar coordinates for that pair the volume element on the unit
sphere is proportional to $dU_0\,dU_3\,d\phi$. The shift
$\phi\mapsto\phi+aU_3+b$ preserves it and extends smoothly across
the axis. Thus the entire winding three-form, including the current,
is identical for any prescribed history and its transformed history.
For nonzero $a$ this is generally not an isometry. The histories need
not both solve the dynamical equations. Their instantaneous data are
admissible, which suffices to test a universal equal-time bracket.

[Bracket code](../scripts/phase211_bracket.py) · [Data](../data/phase211/bracket.csv)

Use $f=1$ and $u=x_i$, $v=e_i$ on the core with a cutoff outside.
Inertia means twice the kinetic energy per squared infinitesimal
translation speed. Ratios below compare with the undeformed core.

| Map | Axis | Bracket ratio | Inertia ratio |
|---|---|---:|---:|
| Constant rotation, b = 0.7 | z or x | 1 | 1 |
| Shear, a = 2 | z | 1.000000 | 1.349690 |
| Shear, a = 2 | x | 2.248445 | 1.082940 |

The initial z test contradicted the expectation that both quantities
would change. We retained it and added x. In the round map changing
target azimuth at fixed $U_0,U_3$ moves along a circle of constant
physical z. The inverse z coordinate is unchanged by the shear, so
its gradient norm and the z bracket are protected. The x coordinate
has no such protection. Both kinetic costs change.

On the finest grid the integrated absolute density and longitudinal
current differences are below $3\times10^{-8}$. All last-grid relative
changes of positive integrals are below 0.001. The determinant and
transverse area computations agree pointwise to within $10^{-10}$
in the tested units. The directional response difference precludes
a universal Poisson bracket depending only on $\rho,J$ for these maps.

## Radiation and coupling

Around the constant vacuum the winding three-form starts at third
order in perturbations. Observing its current adds no independent
initial data or linear wave mode. The [208 spectrum](phase208-results.md)
still contains three scalar fluctuations and two metric polarizations.
The rotating core has transverse matter current. This alone gives no
source-free photon. A different vacuum or collective quantum states
would require a separate analysis.

At fixed sigma kinetic term, adding any positive multiple of the
[209 static functional](phase209-results.md) to a Hamiltonian leaves
the equal-time density-current bracket unchanged. The added term
depends only on configuration. It commutes with density, leaves
continuity intact and starts at sixth order around the vacuum. Thus
the free reference wave and both current readings for fixed initial
data admit exactly the [210 coupling ambiguity](phase210-results.md).
Accelerations can differ. No value of the fine-structure constant
has been predicted.

A useful next test is dynamical. Start the original and sheared cores
with the same winding readings and compute their initial current
acceleration under the original sigma equations. Determine whether
time-resolved measurements distinguish shape from a change in the
interaction coefficient. Any inference from measured acceleration
would be parameter estimation unless an independent law fixes it.

## Reproduce with NumPy and SciPy

~~~text
python -B scripts/phase211_planes.py data/phase211
python -B scripts/phase211_bracket.py data/phase211
~~~
