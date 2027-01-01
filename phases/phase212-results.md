# Phase 212 | Can isotropic shape changes make a second particle?

[Plan](phase212-plan.md) · [Previous current test](phase211-results.md)

**The distorted cores have equal charge, isotropic translational inertia
and higher energy. They fail the static field equation.** A small free
distortion leaves only 0.17% of its initial excess energy within radius
two by time four. This is a transient on the same charged core.

Use the flat [161 sigma and Maxwell action](phase161-equations.md)
with its supplied coupling, stiffness and common length $\ell$.
The field map lives in an internal space. No electron data enter.
Without electric support the positive static gradient energy alone
scales linearly with size and cannot stabilize a finite core.

## A new class beyond axial symmetry

[167](phase167-results.md) found one endpoint in 27 restricted searches.
[211](phase211-results.md) showed that shearing a map at fixed winding
can change a kinetic coefficient differently along different axes.
Here require the proper rotations of a tetrahedron. Half turns about
coordinate axes eliminate off-diagonal entries in any invariant
symmetric rank-two tensor. Cyclic permutation makes the diagonal
entries equal. This applies to the slow translation kinetic tensor
including the covariantly associated electromagnetic response.
An isotropic tensor alone does not establish a stationary rest mass.

Use spatial radius $x=r/\ell$, direction $n$ and a unit map
$U=(\cos F(x),\sin F(x)N(x,n))$. Each angular map preserves oriented
sphere area. Take $N=\Phi_{t(x)}(n)$, the flow of the tangent vector

$$
X=n\times\nabla(n_1n_2n_3)
=(n_1(n_2^2-n_3^2),\ \mathrm{cyclic}).
$$

The sphere divergence vanishes since this is a rotated gradient.
The flow commutes with the tetrahedral rotations above. The volume
pullback is proportional to $\sin^2 F\,dF\wedge N^*\omega$ for
sphere area form $\omega$. Radial derivatives in the last factor
drop out. Every member therefore has the same local density at
fixed $F$ and degree one for $F(0)=\pi,F(\infty)=0$.

## An exact obstruction found after the scan

Assume smooth tetrahedrally equivariant, area-preserving angular maps
and strictly decreasing radial $F$ as above. This argument allows
arbitrary radial changes of shape within these assumptions.

Vary $F$ with an arbitrary angular and radial test function, holding
$N$ fixed. The first variation of the charge form is proportional to
$d(\sin^2 F\,\delta F\,N^*\omega)$. Pair it with the static electric
potential and integrate by parts. Since the background potential
is radial, only the unit angular Jacobian survives. Thus the electric
term in the local profile equation is radial even for this variation.
The full equation requires

$$
(x^2 F')'=\sin F\cos F\,D(x,n)+q q_F/x^2,\qquad
D=x^2|\partial_x N|^2+|\nabla_{S^2}N|^2 .
$$

Except at $F=\pi/2$, $D$ must be constant on each sphere. Continuity
covers that shell. At a vertex $n=(1,1,1)/\sqrt3$, a 120 degree
rotation fixes only the two poles. The image must stay at one of
them, hence $\partial_x N=0$ there. The angular derivative intertwines
the rotations, so its squared stretch matrix commutes with a planar
120 degree rotation and is scalar. Area preservation sets both
singular values to one. Therefore $D=2$ at the vertex and everywhere.

At every point the angular singular values multiply to one. Their
squared sum is at least two, with equality only for an isometry.
Consequently $\partial_x N=0$ and the map is a single sphere rotation
(the orientation-preserving local isometry covers the sphere once).
For the explicit flow the two stretches at the first coordinate axis
are $e^{t}$ and $e^{-t}$, so every nonzero flow time fails this test.

This excludes a second static shape in this class even beyond the
sampled amplitudes. It does not prove uniqueness of radial profiles,
exclude angular redistribution of charge, or rule out time-dependent
bound states.

## Static energy and size

[Flow code](../scripts/phase212.py) · [Angular samples](../data/phase212/angular.csv) ·
[Size optimization](../data/phase212/static.csv)

Write $A(t)=\langle|d\Phi_t|^2\rangle$ and
$K=\langle |X|^2\rangle=4/35$ using uniform spherical means. The
latter follows by integrating the squared cubic components. Area
preservation fixes the mean squared flow speed at every time.
Exchanging two axes reverses time and makes $A$ even. In units
$|g|f$ the rise at fixed size is

$$
\Delta E=\frac12\int\sin^2 F\,[A(t)-2+K x^2(t')^2]\,dx .
$$

At each positive sample spaced by 0.05 through 3, $A'$ was positive.
The two finest quadratures differed by less than 0.000092 in slope.
The largest fine area error was below $2.4\times10^{-11}$. This scan
supports decreasing amplitude for general envelopes in range.
The exact local test above avoids extrapolating slopes between nodes.

For $t=a\sin^2 F$ use the [168 profile](../scripts/phase168.py).
Under enlargement by $s$, the energy becomes
$[s(I_2+2\Delta E)+I_C/s]/2$ with the original gradient and Coulomb
integrals. Minimize analytically over positive $s$.

| Amplitude | Fixed size energy | Preferred scale | Energy after resizing |
|---:|---:|---:|---:|
| 0 | 2.35189 | 1.00000 | 2.35189 |
| 0.5 | 2.39355 | 0.98274 | 2.39319 |
| 1 | 2.52486 | 0.93368 | 2.51893 |
| 2 | 3.17818 | 0.76637 | 3.06888 |
| 3 | 4.89066 | 0.56264 | 4.18009 |

These are continuous trial energies. The same odd rotation sign
of [195](phase195-results.md) can be imposed throughout the smooth
deformation by homotopy. The static maps have zero classical angular
momentum. No pair of quantized spin-half eigenstates has been obtained.

## Free evolution of a small distortion

[Wave code](../scripts/phase212_wave.py) · [Time series](../data/phase212/pulse.csv)

The harmonic polynomial $n_1n_2n_3$ gives angular order three.
For its divergence-free vector harmonic the rough gradient eigenvalue
is $3(3+1)-1=11$ by commuting the gradient with the sphere Laplacian.
The unit-target constraint subtracts one more in the angular second
variation (the extrinsic gradient adds one and enforcing unit norm
subtracts two). Thus $A''(0)=20K$. The angular current couples to the
same transverse vector harmonic with no linear density change.
In the [176 convention](phase176-derivation.md), set $H=x\sin F$,
$u=Ht$, $b=q'/H$ and use the magnetic amplitude $v$. With time
in $\ell/c$ and the sign of $v$ chosen for the stated coupling,

$$
\ddot u=u''-(H''/H+10/x^2)u-b\dot v,\qquad
\ddot v=v''-12v/x^2+b\dot u .
$$

The toroidal Maxwell angular barrier is $12/x^2$ and the current
mixing is unchanged after dividing out the common angular norm.
The opposite velocity terms cancel in the energy derivative.
Integration by parts gives a nonnegative static quadratic form
with terms $H^2|(u/H)'|^2+10u^2/x^2+v'^2+12v^2/x^2$.
There is no static zero mode in this channel.

Start from $u=x\sin^3 F$ per infinitesimal amplitude, all velocities
and $v$ zero. The quadratic energy coefficient from static strain is
0.16478373, versus 0.16478144 from the finest evolution grid with
angular weight included. The table tracks both fields together.

| Time | Excess energy inside radius 2 as fraction of initial total |
|---:|---:|
| 0 | 0.9999995 |
| 1 | 0.9999423 |
| 2 | 0.5486269 |
| 3 | 0.0304122 |
| 4 | 0.0016931 |
| 8 | 0.0000000145 |

Peak drift at sampled times was below 0.0000018. Coarse to medium
retention changed by 0.00164, motivating the third grid. Medium to
fine changed by at most 0.000409. Moving the wall from 14 to 18
changed the medium retention by less than $3\times10^{-13}$.
This is a finite-time linear initial-value test. It measures neither
a spontaneous particle decay rate nor nonlinear stability at large
amplitude. The charged background remains.

## Next physical question

Allow the density to rearrange with tetrahedral symmetry. The leading
candidate is an angular perturbation of $F$ proportional to
$n_1n_2n_3$, coupled to an angular displacement and the resulting
electric multipoles. Test the constrained second variation and search
for finite-amplitude stationary solutions. The radial electric
potential used in the obstruction would then cease to be available.

## Reproduction

Run with NumPy and SciPy, preferably with one BLAS thread.

~~~text
python -B scripts/phase212.py data/phase212
python -B scripts/phase212_wave.py data/phase212
~~~
