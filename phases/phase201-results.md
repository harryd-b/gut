# Phase 201 | Does completing the angular motion remove the box dependence?

[Plan](phase201-plan.md) · [Harmonics](../scripts/phase201_basis.py) · [Response](../scripts/phase201.py) · [Checks](../scripts/phase201_check.py)

**The missing polar partner restores the free vacuum cancellation. The
winding response still depends on the outer radius.** At frequency
cutoff 2, mesh refinement changes the correction by 0.39%, angular
enlargement by 0.055% and radius doubling by 23.1%. The main change
comes from the inertia required to convert rotation rate into spin.

## Which shapes are required?

Keep the same axial symmetry, original winding, fixed classical profile,
instantaneous Maxwell approximation and Gaussian order as
[Phase 200](phase200-results.md). Write $S=\sin F$, $c=\cos F$ and
$\mu=\cos\theta$. Use angular inner product $\langle f\rangle =
(3/4)\int_{-1}^1 f\,d\mu$. Put

$$
Y_j=\sqrt{2(2j+1)/3}\,P_j(\mu),\quad
B_j=\partial_\theta Y_j/\sqrt{j(j+1)},\quad Z_k=-B_k .
$$

Set $B_0=0$. The two polar tangent components are $aY_j$ along the
profile and $bB_j$ in the meridional direction. The twist is $tZ_k$
in the azimuthal direction. The free polar angular matrix has diagonal
$j(j+1)+2,j(j+1)$ and off-diagonal $-2\sqrt{j(j+1)}$. Its lower
eigenvector $(\sqrt j,\sqrt{j+1})/\sqrt{2j+1}$ has orbital order
$j-1$. The orthogonal branch has order $j+1$. The monopole has
only the radial branch of orbital order one.

For each odd orbital order $k$ a rotation connects the twist to the
upper branch at $j=k-1$ and lower branch at $j=k+1$. Their two overlaps
are obtained by projecting $(\sin\theta\,Y_j,\mu B_j)$ onto $Z_k$.

| Orbital order | First overlap | Second overlap | Sum of squares |
|---|---:|---:|---:|
| 1 | 0.816497 | −0.577350 | 1 |
| 3 | 0.755929 | −0.654654 | 1 |

The first projection keeps the radial monopole, axial dipole and
lower quadrupole. The second adds the upper quadrupole, axial order
three and lower order four. Both contain complete free rotation
partners within the retained axisymmetric sector. In each degenerate
free block the direct inertia and pair contribution agree to within
$2\times10^{-15}$ per inverse frequency, with no manual subtraction.
The [vacuum check](../data/phase201/vacuum.csv) uses the Cartesian
rotation norms independently of the pair overlaps. The free magnetic
vertex still vanishes to this order.

**The winding mixes the two polar branches.** The off-diagonal term
contains $\cos F$ and the radial charge coupling, and the two diagonal
potentials change differently. In particular the $\cos F$ part flips
sign between the centre and exterior. No constant free eigenvector
diagonalizes the operator throughout the winding. Closing the free
rotation partners at the top of either projection therefore leaves
out a coupled winding branch. These tests do not establish closure
of the complete interacting theory.

## Field calculation

The [Phase 177 electric operator](phase177-derivation.md) supplies
the polar stiffness for $u=xa,v=xb$. We solve the electric constraint
at zero frequency with kernel
$G_j(x,y)=x_<^{j+1}x_>^{-j}/(2j+1)$, using the decaying exterior.
For $L=\sqrt{j(j+1)}$, $p=q_F$ and $\rho=dq/dx$ the eliminated
coordinate is

$$
z=-G_j(Lpu/x^3)-(\partial_y G_j)(\rho v/(xS)).
$$

The notation denotes radial integration. Substitution gives the
static Schur complement and the leading kinetic correction
$\int z^2dx$, including the exterior $z\propto x^{-j}$ tail.
Use Dirichlet conditions on the matter fluctuations as in Phase 200.
The axial stiffness gains $[k(k+1)-2]/x^2$ relative to its dipole
value, and its magnetic inertia uses $G_k$. Exclude only the common
orientation mode. Project the top polar pair before solving its
generalized eigenproblem.

For clarity, the following specifies the added probe vertices. Let
$\alpha=\langle Z_k\sin\theta\,Y_j\rangle$,
$\beta=\langle Z_k\mu B_j\rangle$, $A=G_1\rho$ and
$\delta\rho=(pa)'-L\rho b/S$. The transport contribution with a
radial test function $g$ is
$D[g]=-\alpha g'pa-2\beta g\rho b/S$.
The pair vertices in the conventions of Phase 200 are

$$
Q=\int (t/S)D[x^2]dx,\quad
T=\int t\left[2x^2(\alpha ca+\beta b)+
(D[A]+\alpha\rho G_k\delta\rho)/S\right]dx .
$$

The direct magnetic term uses the second variation of the charge
weighted by $\sin^2\theta$. With $A_2=\langle\sin^2\theta Y_j^2\rangle$,
$B_2=\langle\sin^2\theta B_j^2\rangle$ and
$E=\langle\sin\theta\,\mu Y_j B_j\rangle$, that density is
$\partial_x U+V$ for a polar mode, where

$$
U=-2Sc A_2 a^2/\pi+p c B_2 b^2/(2S)-L A_2 pa b/S,
$$
$$
V=L(A_2-B_2)pa(b/S)' +\rho[2cEab-(1-B_2)b^2]/S^2.
$$

The $-B_2$ derivative term comes from the off-diagonal Jacobian of
the profile and polar angle. For a pure twist omit the terms in $a$
and the derivative in $V$, and replace $b$ by $t$ with $j=k$.
Test this density against $x^2$ for the dipole and $2A$ for the
magnetic inertia. The latter also contains
$\sum_k\alpha^2\int\delta\rho G_k\delta\rho\,dx$, including the
contact part of the twice-differentiated Green function. The sigma
inertia follows by expanding the squared transverse Cartesian field.
Apply the same direct and pair frequency weights as Phase 200.

## Numerical decision

Switching off the new polar modes recovers the original two-sector
direct-minus-pair values before vacuum subtraction to relative
tolerance $10^{-6}$ plus $10^{-8}$ absolute. Independent Cartesian
charge integration on mixed polar test fields agrees with the analytic
dipole coefficient to absolute error below $5\times10^{-6}$ for
both orders [2 and 4](../data/phase201/charge.csv).

[Results](../data/phase201/response.csv) at spacing 0.05 and cutoff 2
for the larger angular projection are in reduced units per effective
Planck constant. The correction is $C=\Delta m/I-m\Delta I/I^2$.

| Radius | Inertia correction | Dipole correction | C |
|---:|---:|---:|---:|
| 8 | 0.16102 | 0.01540 | −0.36334 |
| 16 | 0.25042 | 0.01078 | −0.58743 |
| 32 | 0.34599 | 0.00691 | −0.82274 |
| 64 | 0.44672 | 0.00369 | −1.06976 |

[Stability tests](../data/phase201/stability.csv) use the finer, larger
or more complete result in each denominator. Mesh steps are 0.05 and
0.025 at radius 32. Angular tests use radius 32 and step 0.025.
The final radius comparison uses 32 and 64 at step 0.05.

| Cutoff | Mesh change | Angular change | Radius change |
|---:|---:|---:|---:|
| 0.5 | 0.36% | 0.009% | 37.1% |
| 1 | 0.36% | 0.006% | 27.3% |
| 2 | 0.39% | 0.055% | 23.1% |
| 4 | 0.49% | 6.19% | 23.6% |
| 8 | 0.44% | 16.77% | 24.0% |

None passes all three 1% criteria. At low bandwidth the missing free
partner matters, yet adding a second complete set barely changes the
residual. At higher bandwidth even the angular sum is unresolved.
The sampled growth does not prove infinite-volume divergence. There
is no prediction of the electron magnetic moment. Finite angular
projection, the excluded orientation mode, the quasistatic treatment
of radiation, fixed background and the [large quantum fluctuations](phase199-results.md)
all limit interpretation.

## Next physical question

Does the inertia change come from arbitrarily soft modes as the box
grows? Separate contributions by frequency with a common lower cutoff
before increasing the radius. Track the near-zero orientation mode
and compare the projected rotation with a response to a localized
probe. A cutoff used for diagnosis cannot be retained as a fitted
physical scale. The independent [electric constraint](phase196-results.md)
still applies.

## Reproduction

Run from the repository root with NumPy and SciPy.

~~~text
python -B scripts/phase201.py data/phase201
python -B scripts/phase201_check.py data/phase201
~~~
