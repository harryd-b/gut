# Phase 120 — Can an exotic filling prepare a different state on S³?

23 December 2026 · Research note, unrefereed · Branch from e780d04

**Verdict.** The ordinary monopole Floer map gives exactly the same answer for every smooth homotopy ball with this boundary. A nonconstant polynomial connected-sum invariant can distinguish fillings by testing them against caps, but it cannot itself supply a reflection-positive gluing amplitude under the assumptions below. Neither conclusion depends on accepting a particular exotic sphere construction.

This is a side investigation of phases 6–9, 11, 14 and 42. It does not change the phase 103 closure, the successor thesis or phase 119 calibration. The tests were proposed in conversation. This write-up records the reasoning afterwards and has no independent review.

## EXOTIC-1 — What is actually needed

[External claims] The December [Lean scope statement](https://github.com/openai/math/blob/main/lean/docs/381.md) targets failure of the smooth four-dimensional Poincaré conjecture. It explicitly uses a different argument from the papers and bypasses the Yamabe computation. See also the [second development](https://github.com/manolesc/ExoticFourSphere) and [verification records](https://klein.mit.edu/~drew/exotic4sphere/). No Lean build or independent audit of the definitions was performed here.

Keep three inputs separate.

1. The [Khovanov paper](https://github.com/openai/math/tree/main/preprints/Exotic-four-spheres-detected-by-Khovanov-homology-December-4-2026) reports punctured examples that cannot embed smoothly in standard S⁴.
2. The [polynomial degree paper](https://github.com/openai/math/tree/main/preprints/Polynomial-monopole-degrees-and-infinitely-many-exotic-four-spheres-December-4-2026) reports a rational invariant polynomial in connected-sum multiplicities. For the application below require joint polynomiality including orientation reversals and zero multiplicities, and a nonconstant sequence starting at the standard sphere. Treat these as explicit hypotheses pending a line-by-line check.
3. The [Yamabe paper](https://github.com/openai/math/tree/main/preprints/The-exact-Yamabe-invariant-of-an-exotic-four-sphere-December-4-2026) reports an exact curvature invariant for one example. No identification of all three examples is assumed.

Fix a parametrised S³ and identical product collars with the same round boundary metric. Any smooth filling admits such a collar by extension of metrics. This says nothing about solving a field equation with that collar. Let B be the ordinary ball and C a smooth contractible filling, for instance a homotopy sphere X minus an open coordinate ball. Capping C with B recovers X.

## EXOTIC-2 — Ordinary monopole Floer test

[Derived, unrefereed] Work over F₂ with untwisted coefficients, no insertions, and the usual absolute grading. Excise a second, interior coordinate ball from C to obtain W from S³ to S³. Compare the induced map with the cylinder, using the same incoming generator.

* Mayer–Vietoris gives the integral homology of a cylinder, with both ends inducing isomorphisms. Thus b₁ = b₂ = 0, χ = σ = 0 and H²(W; Z) = 0. There is a unique Spinᶜ structure, with c₁ = 0. The grading shift (c₁² − 2χ − 3σ)/4 vanishes.
* The zero-dimensional intersection form is negative definite vacuously. By [Kronheimer–Mrowka–Ozsváth–Szabó, §§2–3, especially Propositions 2.6–2.7](https://people.math.harvard.edu/~kronheim/lens.pdf), the bar map is an isomorphism in corresponding grades. Each occupied grade is one-dimensional. Over F₂ each map is the identity under the common boundary identification.
* On S³ the reduced group vanishes. In the natural Floer exact triangle the map from bar onto the to version is surjective and the map from the from version into bar is injective. Naturality therefore forces identity on both other towers too. For completed towers use continuity.

This tests the filling map, a stronger comparison than checking that the boundary groups agree. Any proposed readout factoring only through these maps and a fixed input is identical. No identification of a Floer group with a physical Hilbert space was used. Enhanced theories, defects and metric-dependent wavefunctions are outside the calculation.

## EXOTIC-3 — What caps can detect

[Conditional derivation] Let D be a scalar invariant and p(n) = D(#ⁿX), with #⁰X = S⁴. Test a filling by gluing caps made from punctured connected sums, with orientation chosen to give ordinary sums. B and C give the two response sequences p(n) and p(n+1). If p is a nonconstant polynomial, these are linearly independent. Proportionality forces factor one by leading coefficients, then periodicity forces constancy.

In fact a degree d polynomial gives rank d+1 for the matrix p(i+j) with 0 ≤ i,j ≤ d. Successive forward differences of the translates have different degrees d through zero, and evaluation at d+1 distinct points is injective. This is a finite algebraic witness for distinct relative data. The caps here are probes. The matrix need not be a Hilbert inner product.

## EXOTIC-4 — A positivity obstruction

[Derived lemma, unrefereed] Suppose the **whole** proposed amplitude on sums of X and its orientation reverse is a scalar polynomial

    P(m,n) = Z(#ᵐX # #ⁿ(−X)),  m,n ≥ 0.

Assume gluing uses ordinary connected sum, reflection exchanges the two generators, and all finite collections of these punctured sums obey reflection positivity. Then **P is constant**.

Proof. Write a = (m,n), a* = (n,m). The Gram kernel must be K(a,b) = P(a* + b). Its rank is finite because all columns are polynomials of bounded total degree in the row indices. Quotient the formal span of fillings by the null space of this positive semidefinite form. Denote the resulting vectors by v(a).

Translation T by (1,0) has adjoint translation by (0,1), directly from the kernel. Both descend to the quotient since a null vector pairs to zero with everything, including all translated tests. They commute, so T is normal. If the polynomial has degree at most d, every matrix element of (T − I)^(d+1) vanishes by finite differences. Thus T − I is both normal and nilpotent on a finite-dimensional Hilbert space, hence zero. Its adjoint also vanishes. Every v(a) equals v(0), proving the claim. The identically zero kernel gives the same conclusion. ∎

**Scope check.** Positivity on the one-sided list of powers alone would be insufficient. For example P(m,n) = 1+mn gives a positive kernel 1+ij on that list, but the four fillings (0,0), (1,0), (0,1), (1,1) have Gram determinant −1. Conversely P(m,n) = 1+2^(m+n) gives a positive rank-two kernel on the full list, with vectors (1,2^(m+n)). This illustrates exactly where polynomiality enters. It supplies no physical model.

Consequently adding a constant or rescaling a nonconstant polynomial degree cannot repair this use as a full amplitude. A signed observable inside a separate positive theory is still possible. Reflection positivity on this family is only a necessary test for the proposed gluing construction. The argument does not rule out general nonabelian theories or impose global hyperbolicity on Euclidean caps.

## EXOTIC-5 — Curvature and calibration

[Conditional calculation] The standard round value follows from scalar curvature 12 and volume 8π²/3 at unit radius, with round optimality from the sphere Yamabe theorem. Against the reported exotic value −8√2 π the absolute ratio is 1/√3. Under g ↦ L²g the curvature scales by L⁻² and the four-volume by L⁴. The normalised integral is unchanged. No dimensional cosmological constant follows, and no equation here links that ratio to a measured dimensionless quantity. Phase 42 stays closed.

## Decision for the successor programme

Retire the ordinary tower readout and the direct polynomial-amplitude proposal under the stated hypotheses. A closed invariant is insufficient to specify a state on the phase 104–119 current algebra. Even distinct vectors can restrict to the same state there.

Reopen only with a specified independent positive gluing theory, its boundary observables and a map into the project's algebra. First require nonzero norms and a strictly positive two-state Gram determinant for B and C. Then exhibit a fixed observable with unequal normalised expectations. For modular reconstruction check faithfulness on the chosen algebra and compare modular actions explicitly. Distinct states alone do not guarantee distinct clocks. No such physical construction is established here.
