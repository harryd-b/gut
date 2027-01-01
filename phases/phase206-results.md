# Phase 206 | Can geometry supply the sign of electric charge?

[Plan](phase206-plan.md) · [Local test](phase206-followup.md) · [Phase 205 criterion](phase205-review.md)

**The full modular displacement distinguishes conjugates. The tested
geometric inputs do not select which conjugate is present.** There is
a conditional map from a signed interval state to an integer electric
flux. It needs an angular alignment, a radial map and the supplied
Maxwell coupling. Requiring it to preserve the entire local charge
profile exposes a finite-energy obstruction for some smooth states.

## What geometry actually fixes [deduction from earlier assumptions]

[Phase 107](phase107-KNOTQ-round2-bridge-definition.md) uses a torus
layer with contact form
$\alpha_n=\cos(2\pi nt)dx-\sin(2\pi nt)dy$.
In its chosen orientation $\alpha_n\wedge d\alpha_n=2\pi n\,dt\wedge dx\wedge dy$.
Changing $\alpha_n$ to $-\alpha_n$ leaves this volume unchanged.
Changing the sign of $n$ instead reverses contact positivity on a fixed
oriented layer. It is not a second positive insertion of the same type.
The two endpoints of an unoriented axis are also unchanged by reversing
its traversal. Ordering them marks additional information. The current
assignment to an oriented traversal in that phase is explicit about this
convention. [109](phase109-bridge-uniqueness.md) still permits a choice
of integer multiplier per orbit under its stated assumptions.

The normal of that layer depends on one coordinate only. Its two-area
Jacobian vanishes. In particular using it as the angular direction in a
three-component texture cannot supply the missing oriented two-area.
This test concerns that specific normal, not every contact invariant.

A single global choice of which sign is called positive is harmless.
The unresolved datum is whether two independently prepared objects have
equal or opposite sign with the probe held fixed. Assigning each axis
its own arbitrary direction cannot settle that question.

## A signed modular measurement [derived in the interval model]

Use the oriented logarithmic coordinate from
[138](phase138-comparison.md). Let $p$ be a smooth primitive constant
outside a compact transition and $Q=p(+\infty)-p(-\infty)$. Its
state-dependent Weyl displacement relative to the vacuum is
$k_s(y)=p(y-s)-p(y)$. For any known nonzero shift,

$$
\int k_s(y)\,dy=-\int_0^s du\int p'(y-u)\,dy=-sQ .
$$

Thus **one signed displacement suffices**. The profile need not be
known by the decoder. In the stated Weyl convention choose a smooth
compact test $f$ with $f'=1$ on the displacement support. Then
$-B(k_s,f)/s=Q$ for $B(k,f)=\int k f'$. The linear pairing can be
read from the derivative of a Weyl phase at zero test amplitude. A
single phase measured modulo a full turn need not suffice. This
requires a calibrated oriented test and support coverage. The experiment
is synthetic and uses the full displacement, not the modular spectrum.

[Phase 105](phase105-Dconj-antimatter.md) reflects to the complementary
interval and conjugates the charge. In coordinates increasing along
the oriented intervals use $p(-y)$ up to an irrelevant constant.
The linear conjugate $-p(y)$ also reverses the jump. They are different
profiles for our asymmetric example. Both preserve the squared
displacement norm, as follows by reflection and translation.
The norm here is a simple quadratic control. It is not a modular energy.

[Decoder](../scripts/phase206.py) · [42 tests](../data/phase206/modular.csv)

| Input at shift 1.25 | Decoded jump | Squared displacement norm |
|---|---:|---:|
| Original | +1 | 0.83078 |
| Internal conjugate | −1 | 0.83078 |
| Modular mirror | −1 | 0.83078 |
| Reshaped | +1 | 0.72470 |
| Neutral | 0 | 0.91073 |
| Double | +2 | 3.32312 |

Two grids and three signed steps pass the decoder check. The state
already contains the jump. A common clock with no state-dependent
displacement gives zero. Reversing both the current convention and
its reference leaves relative signs unchanged.

## A conditional three-dimensional construction

Introduce $y=\log(r/r_0)$, $z=p(+\infty)-p(y)$ and an angular map
$n:S^2\to S^2$. These are additional identifications. Put

$$
U=(\cos F,n\sin F),\qquad F=\pi z+\tfrac12\epsilon\sin(2\pi z).
$$

For integer $Q$ the ends are $F=\pi Q,0$. Integrating the normalized
three-sphere volume with the [161 convention](phase161-equations.md)
gives degree $Q\deg n$. The electromagnetic flux is $gQ\deg n$ only
after adopting the Phase 161 action. The sign reverses under a target
reflection at fixed spatial orientation. A proper target rotation
preserves it. A passive coordinate change does not change the degree
when orientations are transformed consistently. Physical parity in
Phase 161 reverses both space and the pseudoscalar triplet, preserving
electric charge. It cannot by itself implement the modular mirror.

The [angular check](../data/phase206/angular.csv) gives degrees
+0.99995, +0.99995 and −0.99995 for the identity, proper rotation
and target reflection on the fine mesh. The one-coordinate wall control
gives zero. Identifying the direction sphere with an internal sphere
still requires precisely the alignment missing in Phase 205.

[Lift calculation](../scripts/phase206_lift.py) · [Energy and flux](../data/phase206/lift.csv) · [Shell profiles](../data/phase206/shells.csv)

For degree-one angular alignment the enclosed flux fraction is
$q=Q-(F-\sin F\cos F)/\pi$. For the original positive profile we
obtain the following after optimizing the radius. Energies are in
units of $|g|f$.

| Deformation ε | Total flux in charge units | Maximum local mismatch | Energy |
|---:|---:|---:|---:|
| 0 | 1.00000 | 0.15916 | 2.85669 |
| +0.5 | 1.00000 | 0.09081 | 2.91838 |
| −0.5 | 1.00000 | 0.23281 | 3.07614 |

At zero deformation the internal conjugate has the same energy and
opposite density pointwise. The mirror has energy 2.88683, since
reflection of log radius inverts the radial coordinate. The mirror
alone does not reproduce pointwise conjugation of this asymmetric
configuration. A choice of identification between intervals matters.

The integrated degree is robust. The enclosed profile and energy
are not fixed by it. Writing $I_2,I_C$ as in 161, a dilation by $s$
gives energy $(sI_2+I_C/s)/2$. The minimizer $s=\sqrt{I_C/I_2}$
does not enforce the local equation. In fact every nonconstant smooth
compact transition here fails exact static equilibrium. At its finite
outer edge both $F$ and $F'$ vanish. The regular second-order static
equation there has the unique zero solution for these initial data,
including for the generalized flux with integer $Q$. The actual 161
solution has a tail. Compactly supported current profiles are not
automatically stationary particle profiles.

## Can one enforce local agreement?

[Exact inverse](../scripts/phase206_exact.py) · [Unit charge](../data/phase206/exact.csv) · [Double crossing](../data/phase206/crossing.csv)

Set $q=p-p(-\infty)$ by inverting $H(F)=(F-\sin F\cos F)/\pi=z$.
The smooth unit example matches to below $2\times10^{-15}$ on the
fine grid. Its flat exponential endpoints remain finite-energy after
taking a cube root. The gradient integral changes by about 0.007%
on grid doubling. This match was imposed by the inverse.

At an interior integer, $H(k\pi+u)=k+2u^3/(3\pi)+O(u^5)$.
If $z$ crosses that integer with nonzero slope, then
$|F_y|\propto|y-y_*|^{-2/3}$. The radial gradient energy on a shell
of log distances $[\delta,2\delta]$ grows as $\delta^{-1/3}$.
The observed exponent reaches 0.33327. Local agreement therefore
costs infinite gradient energy for the smooth double profile tested.
This excludes a universal finite-energy radial identification of this
form. Separated cores and crossings with a sufficiently flat derivative
are outside the obstruction.

## Decision

The interval construction can read a relative sign and transport it
conditionally to total flux. It does not generate the sign of a
Phase 205 solution from geometry. In particular the signed state,
the target alignment, the radial identification and the interaction
have not been derived. The Maxwell source and its dynamics cannot
be inferred from equality of two integers.

The next useful test is relational. Starting from two independently
specified geometric defects, ask whether a single common orientation
fixes a pair observable that changes sign under reversal of just one
defect. Check invariance under changes of lifts and frames. The
[115 audit](phase115-VAC1-vacuum-EM-matter.md) already records that
a product of charges in the boundary model supplies no spatial Coulomb
law. A successful test must distinguish attraction from repulsion
without putting the signs into the initial labels. Absolute mass and
the [electric size constraint](phase196-results.md) remain open.

## Reproduce

Run with NumPy and SciPy from the repository root.

~~~text
python -B scripts/phase206.py data/phase206
python -B scripts/phase206_lift.py data/phase206
python -B scripts/phase206_exact.py data/phase206
~~~

A clean Git archive reproduced all six numerical tables after line-ending normalization.
