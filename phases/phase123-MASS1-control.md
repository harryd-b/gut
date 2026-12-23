# Phase 123 — Stronger control using MASS-1

23 December 2026 · Unrefereed follow-up after [U](phase123-U-universality.md) · No change to the [MASS-1 registration](phase106-MASS1-conjecture.md)

The doubled pants example compares all carriers. MASS-1(b) asks for primitive carriers of the same homology, charge and spin data. Can variable geometry still change the ratio within that more restrictive class? Yes, even for the two lowest available rates.

## At most one short carrier per class in genus two

Keep the U conventions, orient a carrier to represent a fixed nonzero primitive integral class h, and take the same Q ≠ 0 and framing. Below or at r* = asinh(1)/π all primitive carriers are simple and pairwise disjoint. Two distinct ones representing h would be nonseparating and jointly separating. Otherwise a dual loop in the connected cut surface could cross just one once, contradicting equal homology. Cutting along both therefore produces two components with two boundary circles each. Euler characteristic gives the sum of their genera as one. One is an annulus, so the curves would be isotopic, and the geodesic representatives identical. This proves the count is at most one. Opposite orientations do not add candidates.

## An unbounded ratio without choosing labels

Choose a simple nonseparating curve α on a genus-two surface, h = [α]. There are infinitely many primitive representatives. For example take a separating curve δ between the handles and choose α crossing δ twice by joining essential arcs on the two sides, with nonzero homology on each handle. Its twists βₖ about δ keep class h since [δ] = 0, and their intersection numbers with α are 4|k| by the [Dehn twist identity](https://arxiv.org/abs/math/0601137). Positive k suffice.

Make ℓα = ε small by varying its pants coordinate. The shortest rate in h is then Q² ε/(2π). Every other primitive representative in h, including nonsimple ones, has rate greater than Q² r*. Thus

    D₂(h)/D₁(h) > 2 asinh(1)/ε.

The second rate exists because there are infinitely many candidates and finitely many geodesics up to each length on a fixed compact hyperbolic surface. Taking ε to zero makes the ratio unbounded. This is an ordered result inside one class with no overall scale dependence. The topological class and charge unit have not changed. It applies also to the first two distinct rate values since the shortest is unique in this regime.

## Fixed labelled pair

For α and β₁, E7 gives identical pairings against every fixed probe. Pinching α forces ℓβ₁ to diverge by the crossing inequality, and pinching β₁ reverses the roles. The ratio of their rates ranges over all positive numbers by continuity along paths in marked hyperbolic space ([length and twist coordinates](https://arxiv.org/pdf/gr-qc/9408007#page=5)). Their length ordering can reverse. Homological equality does not imply the absence of local geometric crossings.

**Scope.** These are tests across allowed genus-two metrics before selecting Bolza. The project has no rule requiring these carriers to be populated. The result excludes fixed universal ratios of available erasure rates under those hypotheses. It neither computes physical mass ratios nor rejects a monotone mass assignment on one chosen surface. The genus-two proof uses the annulus and does not transfer unchanged to higher genus.
