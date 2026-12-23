# Phase 121 — What can select a smooth structure?

23 December 2026 · Unrefereed mathematical analysis following phase 120 · No change to the physics ledger

**Decision.** Several rules select the ordinary sphere, even without fixing the topology. Under the actual phase 120 boundary condition, minimising Weyl curvature selects the ordinary ball up to diffeomorphism. Adding any positive penalty for traceless Ricci curvature removes the minimiser altogether. No rule tested forces an exotic filling or derives the phase 118 energy scale.

The selection criteria below are trial postulates. Agreement of conditional mathematical conclusions does not establish a law of physics. This is an exploratory analysis, with no claim of priority or preregistration.

## SEL-1 — Candidates and what counts as selection

Work in Riemannian signature. Compare (i) closed connected smooth manifolds homeomorphic to S⁴, (ii) all closed connected smooth four-manifolds, with simple connectivity specified where needed, and (iii) smooth compact contractible fillings of a parametrised round S³ with an exact product collar. In (iii) fix radius 1 and collar length L > 0, measured in radius units. Finite positive length is an explicit refinement of phase 120. Also consider an unspecified positive length below.

A smooth type wins only if a metric realises the optimum and every realiser has that type. A metric win also needs uniqueness up to diffeomorphism and stated scale freedom. An infimum, a stationary solution and a unique quantum state are different outputs. Comparison (i) fixes χ = 2, signature zero, trivial fundamental group and zero second cohomology. These data tie every candidate.

The December [Lean scope](https://github.com/openai/math/blob/main/lean/docs/381.md) concerns existence. The [polynomial paper](https://github.com/openai/math/tree/main/preprints/Polynomial-monopole-degrees-and-infinitely-many-exotic-four-spheres-December-4-2026) reports infinitely many examples with Yamabe invariant at most −8√2 π. The [exact value](https://github.com/openai/math/tree/main/preprints/The-exact-Yamabe-invariant-of-an-exotic-four-sphere-December-4-2026) concerns one example. Use that numerical input conditionally only in §2d. No classification of exotic spheres or equivalence between the papers' examples is assumed.

## SEL-2 — Geometric tests

### 2a. Symmetry and construction complexity

* Maximise the dimension of the isometry group. The bound is 4·5/2 = 10. Equality on a closed simply connected manifold forces round S⁴ up to scale by [maximal symmetry](https://www2.math.upenn.edu/~wziller/math661/LectureNotesLee.pdf), theorem 1.2.1. Without simple connectivity or orientation constraints, round RP⁴ also attains 10.
* Minimise the critical point count over Morse functions on closed connected four-manifolds. A minimum and maximum are necessary. Equality glues two standard balls along S³. [Cerf's extension theorem](https://arxiv.org/abs/1007.3606) makes the result standard S⁴. Its height function attains two. This argument selects topology and smoothing even in (ii), leaving the metric free. In (i) the count is 2 + 2(c₁+c₃) by the Euler relation for critical point counts cᵢ. Any exotic therefore needs at least four. This complexity measure is one explicit choice.

### 2b. A family of curvature actions

Let E = Ric − (R/4)g and use Weyl norm as a curvature operator on two-forms. Define

    J(a,b) = ∫ (a |W|² + b |E|²) dV,     a,b > 0.

[Derived] The standard round sphere scores zero. Equality requires conformal flatness and Einstein curvature, so the curvature decomposition and contracted Bianchi identity give constant sectional curvature. Compactness and simple connectivity force the round sphere. This is global minimisation, with no assertion about time evolution or attraction.

The conclusion survives varying coefficients. By [four-dimensional Gauss–Bonnet](https://www.math.stonybrook.edu/~claude/irvine24.pdf), with the same norm convention,

    ∫ (A |W|² + B |E|² + C R²) dV
      = J(A − 24C, B + 12C) + 192π² C χ.

For A > 24C, B > −12C and C ≥ 0 the round sphere still wins among all closed simply connected four-manifolds, since χ = 2 + b₂ ≥ 2. This sufficient region is not a classification. With arbitrary topology a flat torus ties at C = 0 and beats the sphere when C > 0. The Euler term is consequential when topology varies. Even positive coefficients alone do not imply spherical selection. On unit round S² × S² the Einstein product has ∫R² = 256π² and ∫|W|² = 64π²/3 by Gauss–Bonnet. Round S⁴ has ∫R² = 384π². Thus for 0 < A < 6C and B > 0 the product beats the sphere. No global winner is inferred from that comparison.

With b = 0 and a > 0, [Kuiper's theorem](https://people.math.sc.edu/howard/Notes/conformal.pdf) makes every closed simply connected zero conformally equivalent to the standard sphere. Nonconstant conformal rescalings generally give inequivalent minimising metrics. The argument gives no uniform positive Weyl gap for exotic smoothings.

### 2c. Return to the actual filling

**Weyl alone selects the standard ball.** A round cylinder closed with a smooth rotationally symmetric cap is conformally flat and achieves zero. Conversely glue such a standard cap to any zero filling. Product collars ensure smooth matching. The union is simply connected by van Kampen and conformally flat, hence conformally diffeomorphic to round S⁴ by Kuiper. The seam is totally geodesic in the product metric, hence totally umbilic after conformal change. In a round sphere a connected closed embedded totally umbilic hypersurface of dimension three is a round subsphere. Indeed Codazzi makes the principal curvature constant, and the normal plus an appropriate constant multiple of the position vector is constant in ambient Euclidean space. Both complementary closures are standard balls. Any boundary parametrisation discrepancy extends by Cerf. This argument uses the seam geometry and requires no general smooth Schoenflies conjecture.

**Both positive penalties give a sharp unattained bound.** For the unit cylinder the Ricci eigenvalues are (0,2,2,2), so |E|² = 3 and W = 0. Its compulsory cost is 6π² b L. Equality would require E = 0 throughout the open region beyond the collar, contradicting continuity at its inner edge. Take the collar as an embedded closed band with interior beyond it.

To prove sharpness even on the ordinary ball, measure s inward from that edge. Use ds² + f(s)² g_round on the cap with

    f(s) = 1 + h(s/ε)(cos s − 1),      0 ≤ s ≤ π/2,

where h is smooth, zero for x ≤ 0 and one for x ≥ 1. The cap matches the cylinder to all orders and becomes a round hemisphere beyond ε. In the layer f = 1 + O(ε²), f′ = O(ε), f″ = O(1). Radial and tangential sectional curvatures are k = −f″/f and q = (1−f′²)/f². The Ricci eigenvalues 3k and k+2q (three times) give |E|² = 3(k−q)², and W = 0 by curvature decomposition. The layer costs O(ε). Thus the infimum is the cylinder cost and no smooth filling achieves it. Allowing any positive collar length sends the infimum to zero, still unattained. Fixing just the induced metric instead admits the hemisphere with zero cost.

[Numerical cross-check](../scripts/phase121_collar.py) for b = L = 1. The excess falls from 18.40282 at ε = 1/4 to 0.14572 at 1/512. Two midpoint grids agree to 10⁻⁹. The estimates above establish the limit. The calculation tests one sequence and does not survey exotic metrics.

### 2d. A conditional bound that survives the collar

If capping a filling yields X with Y(X) ≤ −8√2 π, then **every** such filling metric obeys

    ∫_filling max(−R,0)² dV ≥ 128π².

Choose a smooth rotational cap with nonnegative scalar curvature, cylindrical near the seam. For example start at a Euclidean pole with f(r)=r and smoothly decrease f′ from 1 to 0 monotonically, then keep f constant. Rescale to final radius 1. Both k and q are nonnegative. On the glued metric the four-dimensional Yamabe quotient has numerator ∫(6|∇u|² + R u²) and denominator ||u||₄². Hölder bounds the quotient below by −||R₋||₂. Hence −||R₋||₂ ≤ Y([g]) ≤ Y(X) ≤ −8√2 π. The cap contributes no negative part. The ordinary ball can score zero by the same cap construction. This distinguishes the reported family but does not exclude every possible exotic ball by scalar curvature. No physical preference for this sign was assumed.

## SEL-3 — Quantum consistency and stability

The phase 120 ordinary Floer test ties all contractible fillings. The constant gluing kernel K = 1 is positive semidefinite on every list because its quadratic form is |Σzᵢ|². It treats every filling identically. Thus positivity alone cannot exclude any one of them. Requiring distinguishable states would add an axiom. Phase 120 rules out a specific polynomial amplitude under its stated assumptions, not a manifold. No full quantum theory follows from this trivial kernel.

The positive coefficients in §2b give robustness to changes of the cost. They do not imply a spectral gap or dynamical stability. The exact collar counterexample illustrates the difference. Phase 118 supplies no physical evolution for this metric space.

## SEL-4 — Information capacity

With N admitted distinguishable labels, Shannon entropy is maximised at the uniform distribution with log N. The maximiser is an ensemble and gives no preferred label. On a countably infinite subset the finite uniform entropies are unbounded and equal positive weights cannot be normalised. Infinite entropy distributions do not select one member either. In the opposite limit where only the ordinary Floer map is readable, the accessible label count is one and its entropy zero. No observation algebra, prior or resource constraint bridging those cases is supplied by counting smoothings.

## SEL-5 — Self-consistency

Let D extract boundary data and F = G ∘ D reconstruct a smooth type. On these fillings, if D is the ordinary phase 120 tower map then D is constant. For a deterministic G returning a candidate, F is constant and has exactly one fixed point, the type G already specifies. Any type can be engineered this way. A unique fixed point therefore need not explain selection. With set-valued reconstruction as all compatible fillings every candidate survives. For a discriminating test specify G independently and demonstrate D separates at least one pair before invoking feedback. This result only concerns that data channel.

## SEL-6 — Convergence and dependence

| Domain | Test | Outcome |
|---|---|---|
| Closed simply connected 4D | Maximal symmetry, positive J | Round sphere up to scale |
| Closed simply connected 4D | Weyl alone | Standard sphere, conformal freedom |
| All closed connected 4D | Fewest Morse critical points | Standard sphere, metric free |
| All closed connected 4D | Positive J alone | Multiple constant-curvature examples |
| Round product collar | Weyl alone | Ordinary ball, many metrics |
| Round product collar | Positive J | No minimiser |
| Same fillings | Ordinary Floer or positivity alone | No discrimination |

Symmetry and J both enforce constant sectional curvature here. Count them as related evidence. Morse complexity supplies a separate smooth-topological argument. Changing the curvature weights can reverse a comparison, and the project has no principle yet fixing them.

## SEL-7 — Dimension, topology and the decision

Under g ↦ λ²g a nonzero integrated curvature term homogeneous of degree p in curvature scales as λ^(n−2p). Requiring scale invariance of a local quadratic term with no scale or volume normalisation gives n = 4. Linear and cubic choices instead give 2 and 6. Morse minimality and maximal symmetry have round examples in every dimension. Four dimensions remain conditional on the quadratic choice. Neither a Lorentzian spacetime nor the genus of phase 119 follows from this argument.

**Next discriminating test.** Determine whether the actual boundary-state construction requires an exact product collar or only matching boundary data. Compare identical boundary observables under collar extension and removal. Do not relax the collar just to recover a minimum. Without a rule relating the successor current algebra to fillings, retain the standard ball as the geometric control and leave the physical selection question open.
