# Phase 158 | Which rotation is physical?

[Protocol](phase158-plan.md) · [Results and energy tests](phase158-results.md)

The configuration space must be specified before assigning a sign
to a loop. A full turn returns the classical field to its starting
value. The question is whether the entire path shrinks to a point
within the allowed configurations, preserving the boundary data.
An order-two loop permits a minus sign when a nontrivial double-cover
quantization is chosen. It does not choose that quantization or
force the lowest spin to be exactly 1/2.

## The actual curvature resonance

Use [157](phase157-results.md) with a>0, F=1+2aR>0, fixed spatial
topology, one asymptotically flat end, no sources, smooth centre,
no horizon or internal boundary. In the equivalent Einstein frame
the curvature variable χ is real, approaches zero and has potential

    V(χ) = C [1−exp(−bχ)]²,    C>0, b>0.

The full scalar profile space with fixed vacuum is contractible by
χ → tχ, 0≤t≤1. Both the gradient energy and V decrease toward zero.
For an explicit based contraction of a rotated loop χ_θ use
(1−t)χ_θ+tχ_0. Smooth bounded finite-energy decaying profiles stay
admissible. The scalar carries no winding. This is a result about
scalar configurations, not the quotient of all gravitational initial
data by diffeomorphisms or a proof about all spacetime topologies.

There is also a test including metric response. For a time-independent
scalar on a static Einstein-frame geometry with positive lapse N and
spatial metric h, the equation is div_h(N grad_h χ)=N V'(χ).
Multiply by χ and integrate with vanishing surface term to obtain

    ∫ N [ |grad_h χ|² + χ V'(χ) ] dvol_h = 0.

Since χ V'(χ)≥0, only χ=0 survives. The massive small wave of
Phase 157 cannot be a smooth static lump under these hypotheses.
This does not test time-dependent oscillatons. No independent Maxwell
field or spinor was derived. On an ordinary single-ended slice a
smooth source-free Maxwell field would give zero total electric flux
by Stokes' theorem even if supplied separately.

## What about the project's tight plane geometry?

A cooriented plane in a chosen oriented orthonormal frame has a unit
normal. This suggests an S²-valued field, but the admissible plane
fields are strongly constrained. For a localized change inside a ball
with fixed tight contact germ near its boundary the space of tight
extensions, when nonempty, is weakly contractible. See
[Vogel, Theorem 2.4, citing Eliashberg](https://www.mathematik.uni-muenchen.de/~tvogel/preprints/non-loose-unknot-clean.pdf)
and [Eliashberg and Mishachev on the parametric problem](https://arxiv.org/abs/2108.09452).
In particular its fundamental group vanishes. Any rotation loop
that really stays in this space contracts. A rigid turn that moves
the boundary germ is not an allowed loop for this test. This result
does not include independently marked knots, punctures, or a further
quotient by gauge transformations.

The [107 repair](phase107-KNOTQ-bridge.md) inserts torsion along
an essential torus in T¹Σ. Such a torus injects a nontrivial
fundamental group into its carrier and cannot lie inside a ball.
In a product frame its model normal (cos 2πnt,−sin 2πnt,0) traces
an equatorial loop across the collar. As plain normals it contracts
relative to the two ends because π₁(S²)=0. Its pulled-back area
two-form is zero on this collar since only t varies. Neither observation
contracts the contact structure through tight contact structures or
erases its torsion. A global charged decoration needs a specified
physical rotation action and asymptotic measurement. No such action
on this torus was identified. [109](phase109-bridge-uniqueness.md)
also leaves charge normalization conditional. The torus integer
cannot simply be called a local Hopf number.

## Conditional extension to all based unit-vector maps

Drop the contact constraint and use the smooth based map space from
one-point compactified space S³ to S² with n(∞)=+z. This introduces
an order parameter absent from the curvature mode. Components are
indexed by H∈π₃(S²)=ℤ. Each component of the triple loop space has
π₁=π₄(S²)=ℤ₂. This is the topology of based maps, not a claim about
a restricted solution manifold or every weighted kinetic completion.

[Krusch and Speight, section 4](https://arxiv.org/abs/hep-th/0503067)
relate this to the Skyrme configuration space through the Hopf
fibration. For integer full turns s of space and t of the target
about its vacuum axis, the class is

    H(Hs−t) mod 2.

For this use of their equation 4.5 only the separate full turns and
addition of their classes are needed. Reversing the rotation convention
does not change parity. [Loop table](../data/phase158/loops.csv) covers
H from −3 to 3. It tabulates the theorem, not a numerical homotopy proof.

| Action on H=1 | Class of 360° | Class of 720° |
|---|---:|---:|
| Internal components, n(x) → n(R⁻¹x) | 1 | 0 |
| Target turn alone, n(x) → R n(x) | 1 | 0 |
| Spatial normal, n(x) → R n(R⁻¹x) | 0 | 0 |

For a spatial normal, rotations about z preserve the asymptotic value.
Other axes generally move it. The combined axial loop is trivial
for every integer H because H(H−1) is even. For the explicit unit
map below the combined loop is constant point by point. Thus the
usual fermionic option of an odd Hopf texture with an internal target
does not transfer to the literal vector interpretation. A rotating
frame specified as additional independent data would be another model.

## Representative and the contact test

Write D=1+x²+y²+z² and define the normalized pair

    u=(D−2−2iz)/D,    v=2(x+iy)/D,
    n_x+i n_y=2 conjugate(u) v,    n_z=|u|²−|v|².

The pair is an auxiliary parametrization, not an electron spinor.
Under axial rotation u is unchanged and v acquires exp(iθ), proving
n(Rx)=R n(x). Along the z axis the contact density for the Euclidean
dual one-form n·dx is

    n·curl n = 16z/(1+z²)².

It vanishes at the origin and changes sign. It cannot define a
contact structure everywhere, much less a tight one. Nor is it an
integrable plane field wherever that expression is nonzero.
[Direct derivatives](../data/phase158/contact.csv) verify the test.
No change of overall nonzero one-form normalization repairs the zero.

The plotted preimages are the unit circle at z=0 and the circle
(x−1)²+2z²=2, y=−z. The latter meets the spanning unit disk exactly
once, at x=1−√2. This verifies absolute linking one without numerical
integration. The sign convention is fixed by the volume integral.
