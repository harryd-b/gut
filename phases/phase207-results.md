# Phase 207 | Can relative orientation predict attraction and repulsion?

[Plan](phase207-plan.md) · [Previous sign test](phase206-results.md)

**The pair sign can be read from two winding configurations in a common
internal space. The inverse-square force in this calculation comes from
the Maxwell field.** The sigma field also transmits stress when its
tails overlap, but the leading force depends on continuous orientation
and falls as the fourth power of inverse separation. This fails the
geometry-only criterion.

## Three distinct inputs

| Input | Reversing one object | Exchanging objects | Distance dependence |
|---|---|---|---|
| Directed boundary crossing | Flips sign for a crossing | Flips sign | None |
| Relative winding in a shared target | Flips sign | Unchanged | None by itself |
| Maxwell force from the winding current | Flips radial force | Same radial force | Inverse square for disjoint spheres |

Positive force means increasing separation. The vector force on the
other object reverses by momentum balance. The scalar attraction or
repulsion must be unchanged when the objects are exchanged.

## Boundary test [deduction and example]

Strip the supplied charges from [105](phase105-D12-cross-invariant.md).
The resulting directed crossing is the difference of the indicators
for the two endpoints of the second axis lying in the first oriented
arc. It changes sign under either reversal, survives both and changes
sign under exchange. Taking its absolute value erases the required
single reversal. More generally, a function of this crossing alone
cannot distinguish two operations that act identically on its input.

The [projective-line calculation](../scripts/phase207_cross.py) uses
hyperbolic matrices with rows (5,2),(2,1) and (5,−2),(−2,1).
Order endpoints by repelling then attracting fixed point. Conjugating
both matrices by their reversed-order product preserves the crossing.
Conjugating only the second changes the selected lifted crossing from
+1 to 0. See [the seven cases](../data/phase207/crossing.csv).
This illustrates the dependence on representatives, not a claim about
a specific compact surface. Summing to an oriented intersection number
can remove lift dependence but retains antisymmetry. The earlier
commutator interpretation does not require a symmetric force.

## A relative sign without individual charge labels [conditional]

Use the [161 action](phase161-equations.md) and construct two maps
$U_i=(\cos F_i,A_i\hat r_i\sin F_i)$ around separate centres,
where $A_i$ is orthogonal. Fix the same target and spatial orientation
conventions for both. With a regular decreasing unit profile the
derivative $J_i$ of the triplet at the centre is a positive scalar
times $A_i$. Hence

$$
\chi=\frac{\det(J_1^T J_2)}
{\sqrt{\det(J_1^T J_1)\det(J_2^T J_2)}}=\det(A_1^T A_2).
$$

This uses the derivatives of the two fields only. It is invariant
under a common target reflection, either proper target rotation and
exchange. Inverting one triplet changes it, inverting both preserves
it. A passive relabelling must transport the orientation conventions.
An independent physical inversion of one winding changes the map's
degree. Two independently unmarked internal frames would leave the
comparison ambiguous. For more general maps a single local Jacobian
need not measure total degree.

The [core calculation](../scripts/phase207.py) independently integrates
the pullback density $-\det[U,\partial_1U,\partial_2U,\partial_3U]/(2\pi^2)$
by finite differences and radial quadrature. Its two integrated degrees
have product $\chi$ within 0.001 in all [48 cases](../data/phase207/cores.csv).
No numeric charge was provided to the force routine. The input maps
already carry handedness. Neither their preparation nor the common
internal target follows from the spacetime metric [tested in 205](phase205-results.md).

## Force with disjoint support [exact under the assumed interaction]

Use length $\ell=|g|/(4\pi f)$ and force unit $g^2/(4\pi\ell^2)$.
Take smooth profiles linear in angle near the centre and identically
vacuum outside radius 0.75. For separations $d=2,4,8,16,32$ they
can be joined into a single smooth field through the vacuum. Start at
rest with a purely electrostatic field satisfying Gauss's law. These
are valid initial data, not static two-body solutions.

There is no sigma gradient on the bisecting plane. The electromagnetic
field there is exactly that of the two spherical monopoles. Subtract
the isolated stresses and integrate the normal momentum flux over
the plane. With $a=d/2$ and cylindrical radius $\rho$ this gives

$$
F_{\rm EM}=\frac{\chi}{2}\int_0^\infty
\frac{\rho\,d\rho}{(\rho^2+a^2)^2}=\frac{\chi}{d^2}.
$$

The factor $1/2$ includes azimuthal integration and the force unit.
As a second calculation, average the field of the left core over
the actual charge density of the right core. This is an independent
integration of the same electromagnetic law. The [240 comparisons](../data/phase207/compact.csv)
agree within $10^{-9}$ after multiplication by $d^2$. The fine-grid
scaled force is about ±0.999995. Reversing both hand choices preserves
the result. Removing the electromagnetic term leaves zero initial
plane stress for these compact data.

## Does the sigma interaction give the same law?

Use the actual single-winding tail from the [168 solver](../scripts/phase168.py).
At large radius the triplet is $C A_i\mathbf r_i/r_i^3$ to leading
order with $C=0.3090381$. This is a vector of dipoles. Its gradients
scale as $d^{-3}$ on a plane of characteristic area $d^2$. The
quadratic cross stress therefore scales as $d^{-4}$.

More explicitly the cross integrand in reduced units is
$(\partial_z U_1\cdot\partial_z U_2-
\nabla_\perp U_1:\nabla_\perp U_2)/(4\pi)$.
For two unit inverse-radius scalar tails the plane integral is
$-1/d^2$ along the line of centres. Each vector tail is a centre
derivative of such a scalar tail. Taking the two centre derivatives
of the normal component $-d_z/|\mathbf d|^3$ and contracting with
$H=A_1^TA_2$ gives, on the z axis,

$$
F_{\rm sigma}=\frac{3C^2}{d^4}(3H_{zz}-\mathrm{tr}\,H)+o(d^{-4}).
$$

| Relative map | Pair sign | Leading coefficient of the sigma force |
|---|---:|---:|
| Aligned | +1 | 0 |
| Half turn about the separation axis | +1 | +1.14605 |
| Half turn about a transverse axis | +1 | −0.57303 |
| Inverted longitudinal half turn | −1 | −1.14605 |
| Inverted transverse half turn | −1 | +0.57303 |

A proper turn alone can exchange attraction and repulsion. It cannot
exchange electric signs. This is the decisive difference between
ordinary relative rotation and winding reversal.

The [tail solver](../scripts/phase207_tail.py) integrates the exact
gradient stress of two trial combinations on the plane. One normalizes
the sum after subtracting the shared vacuum. The other multiplies
the unit quaternions. The isolated plane stresses are subtracted.
All [sampled distances](../data/phase207/tails.csv) are retained.
For one nearly cancelling generic orientation the product trial gave
an apparent power 4.030 at distances 32–64. Extending to 256–512
reduced the largest [power error](../data/phase207/powers.csv) below
0.0005 for nonzero leading coefficients. The aligned cancellation is
excluded from the power fit. Beyond radius 500 the numerical tail
uses its analytic asymptote.

This is the sigma part of the instantaneous momentum flux. The
overlapping trial maps are not relaxed solutions, and their full
two-body Maxwell problem was not solved. We do not infer a bound
orbit, stability or an experimental electron force from these data.

## Decision

A common internal space gives a relative electric sign without choosing
which hand to call positive. The uniform monopole law still relies on
the independent gauge field, its kinetic term and its coupling to the
degree current. The original geometric crossing carries no distance
law. Neither result derives electromagnetism from spacetime alone.

A useful next test is to look for an independent long-range vector
mode in the earlier geometric constructions with a Gauss constraint
and a source fixed by winding. Require the coupling to survive frame
changes and the removal of the supplied Maxwell action. Reusing the
current as a source by assumption would repeat Phase 161.

## Reproduction

Run with NumPy and SciPy from the repository root.

~~~text
python -B scripts/phase207.py data/phase207
python -B scripts/phase207_tail.py data/phase207
python -B scripts/phase207_cross.py data/phase207
~~~

A clean Git archive reproduced all five tables after line-ending normalization.
