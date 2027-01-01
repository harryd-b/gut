# Phase 208 | Does winding generate its own photon?

[Plan](phase208-plan.md) · [Pair test](phase207-results.md)

**A winding core admits a radial flux that mimics Coulomb's law.
Under distortion the same construction fails the static curl test.
The reduced model also lacks photon polarizations in its vacuum.**

## Remove the supplied field

Keep the Einstein term of [169](phase169-equations.md) and the neutral
unit map of [161](phase161-equations.md). Delete the Maxwell field
and its coupling. Winding conservation survives identically. Removing
electrostatic energy loses the radial balance, so we use trial cores
without assuming they remain stationary solutions.

Near a constant map in flat space, stress begins at second order.
The three tangent fluctuations satisfy scalar wave equations. Their
internal axes stay fixed under pure spacetime rotations. A combined
rotation that also turns an individual core would measure a different
symmetry. For the metric, with $p=k^\sharp$, the linearized vacuum
Ricci symbol up to an overall factor is

$$
k^2h_{\mu\nu}+k_\mu k_\nu\,{\rm tr}_\eta h
-k_\mu (hp)_\nu-k_\nu (hp)_\mu .
$$

The [calculation](../scripts/phase208_modes.py) removes
$k_\mu v_\nu+k_\nu v_\mu$ from its kernel, then rotates around the
wave axis by 0.61 radians and divides eigenphases by that angle.
For the vector control use $k^2 A-k(p\cdot A)$ modulo multiples of $k$.

| Null wave | Kernel | Gauge | Physical rotation weights |
|---|---:|---:|---|
| Metric | 6 | 4 | -2, +2 |
| Unit map | 3 | 0 | 0, 0, 0 |
| Maxwell control only | 3 | 1 | -1, +1 |

[Both axes](../data/phase208/modes.csv) agree. At frequency 1.25
and unit spatial wave number all physical kernels are empty. A regular
covariant local composite linearized here can only transmit existing
rotation weights. For instance the connection
$2\,{\rm Im}(Z^\dagger dZ)$ of [158](phase158-results.md) has a pure
gradient at first order about constant $Z$. Its curvature begins at
second order. The neutral grading in [118](phase118-SEC1-energy-column.md)
also supplies no four-dimensional wave equation.

This tests small classical waves in this vacuum. Other backgrounds,
quantum collective poles and additional fields remain open.

## What winding can supply

Let $B$ be the oriented normalized target volume form. If a smooth
global target two-form $P$ satisfied $dP=B$, integration on the closed
three-sphere would give $0=1$. Even higher derivatives of the map
cannot give a regular local flux for all maps on a fixed flat background.
A compact unit core and vacuum agree to all orders on any enclosing
sphere, yet their enclosed degrees differ by one. For dynamical gravity,
the metric alone cannot distinguish the two hands in [205](phase205-results.md).

There is a patch construction. With profile angle $F$, unit triplet
direction $n$ and sphere area form $\omega$ normalized to one,

$$
P=q(F)\omega(n),\quad q=1-(F-\sin F\cos F)/\pi,\quad
dP=q_F\,dF\wedge\omega=B .
$$

This choice is regular at $F=\pi$ and singular at the vacuum $F=0$.
Continue $n$ radially beyond a round core. The spatial flux is then
$D=s q\,\hat r/(4\pi r^2)$ for handedness $s$. The extension carries
information even where the map is constant. Replacing $q$ by $q-1$
moves the singularity to the centre and removes the exterior flux.

## A deformation that separates flux from electricity

Evaluate the compact map of [207](../scripts/phase207.py) at
$y=Sx$, with $S=I$ or $\mathrm{diag}(2,1,1/2)$. Keep the physical
metric Euclidean. Continue $n=A y/|y|$ with $A$ orthogonal and
$s=\det A$. Pulling back the two-form gives, for $\det S=1$,

$$
D(x)=\frac{s\,x\,q(F(|Sx|))}{4\pi |Sx|^3}.
$$

Its divergence equals the signed winding density. Outside the core
$q=1$ and

$$
\nabla\times D=-\frac{3s}{4\pi |Sx|^5}(S^TSx)\times x .
$$

The [test](../scripts/phase208_flux.py) integrates on a radius-two
sphere, compares with independent volume quadrature, checks divergence
at $Sx=(0.3,0,0.4)$ and evaluates curl at $(1.2,0,1.6)$.
All coordinates are dimensionless and flux is normalized to unit winding.

| Finest grid | Degree | Flux | Exterior curl, y component |
|---|---:|---:|---:|
| Round | 0.99999762 | 1 | -9.14 × 10⁻¹¹ |
| Distorted | 0.99999762 | 1 | 0.016587998 |
| Distorted, rotated internally | 0.99999762 | 1 | 0.016587998 |
| Distorted, reversed | -0.99999762 | -1 | -0.016587998 |

[All grids](../data/phase208/flux.csv) show roughly fourfold error
reduction per step halving. The distorted positive curl converges to
0.0165879972. Identifying this flux directly with a static vacuum
electric field violates the curl equation. Other nonlocal extensions
remain possible.

## What extra principle would suffice?

Impose $\nabla\cdot D=\rho$ for localized winding density and minimize
$\int |D|^2/2$ with decay at infinity and regular interior. A multiplier
gives $D=-\nabla\phi$, $-\Delta\phi=\rho$. Any other admissible field
differs by a divergence-free field orthogonal to the gradient by
integration by parts. The excess energy is half its squared norm.
This selects the Coulomb solution. The constraint and energy are
physical inputs, and this static calculation leaves radiation unspecified.

In spacetime introduce an independent flux two-form $G$ with
$dG=g\,U^*B$. Vary a quadratic action proportional to $\int G\wedge *G$
at fixed map by $\delta G=d\lambda$ with compact support. Integration
by parts gives $d*G=0$. With $G=*F_{\rm em}$ these are Maxwell's
equations. Allowing independent variations adds precisely the freedom
missing above. Conservation permits any coupling $g$, including zero.

**Next test.** Seek a reason within the project for a quadratic cost
of flux and independent source-free variations. Compare alternative
costs and check the resulting wave content. Absolute mass and the
[charge-radius constraint](phase196-results.md) remain open.

## Reproduce with NumPy and SciPy

~~~text
python -B scripts/phase208_modes.py data/phase208
python -B scripts/phase208_flux.py data/phase208
~~~
