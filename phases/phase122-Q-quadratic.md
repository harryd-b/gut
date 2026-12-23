# Phase 122 Q — Can the quadratic law be forced?

23 December 2026 · Unrefereed derivation · [Test plan](phase122-registration.md)

**Conditional yes.** Exact local scale invariance and a finite, nonzero second response to weak algebraic curvature force n = 4 and a quadratic density. The project has no independent requirement for this second response or for excluding curvature derivatives. The excitation cost in test X actually fails this smoothness test.

## Argument

At one point use an orthonormal frame and let K be the algebraic Riemann tensor. Assume a universal O(n)-invariant density F(K) dV with no derivatives of curvature, other fields, global factors or length scales. Assume invariance of the density under every constant rescaling, stronger than invariance of an integral on closed spaces. With g ↦ λ²g, K ↦ λ⁻²K, dV ↦ λⁿdV. Putting t = λ⁻² gives

    F(tK) = t^(n/2) F(K)   for t > 0.

Suppose F has a second-order Taylor expansion at K = 0 with a nonzero Hessian H. Differentiating the identity twice at zero in the curvature variable gives t² H = t^(n/2) H, forcing n = 4. Homogeneity now kills the constant and linear terms. Divide the Taylor expansion at tK by t² and take t down to zero. This proves the global identity F(K) = H(K,K)/2 for every K. Positive semidefiniteness follows if flat curvature is a local minimum. No strict positivity is needed.

The Hessian condition says that at least one infinitesimal curvature perturbation costs a finite nonzero amount at second order. It does not follow just from stability. This condition tests the local function of curvature, not the second variation of the integrated action with respect to the metric. A topological integral can have zero metric variation despite nonzero local Hessian.

## Attempts to falsify the assumptions

| Relaxation | Counterexample | Consequence |
|---|---|---|
| Allow a vanishing second response | F = |K|⁴ in dimension 8 | Smooth, nonnegative, strictly positive off zero and scale invariant |
| Allow derivatives | ∫|∇Rm|² dV in dimension 6 | Scale factor λ^(6−6), with quadratic response in varying curvature |
| Allow a global normalisation | Vol^(4/n−1) ∫|Rm|² dV | Scale invariant in every n ≥ 2 |
| Require only stationarity | In dimension 4 the Euler integral is constant on each closed smooth type | No metric selection from its first variation |

Even within the theorem, coefficients of the Weyl, traceless Ricci and scalar squares remain free. See [phase 121 §2b](phase121-SEL-selection.md) for a change of preferred topology with positive coefficients. For a stronger internal check take the constant sectional curvature line K = kK₀, with K₀ the unit sphere tensor. A quadratic response gives the same value on k and −k. No such density can vanish on all positive space forms and penalise the corresponding negative ones. The negative-part scalar cost is 144 max(−k,0)² in dimension four. Its left and right second derivatives at zero are 288 and 0.

**Decision.** Retain the scaling implication. Reject unconditional dimension selection and any inference that Q supplies X's one-sided cost. Even if a distinct quantum construction generated that cost after minimising over other fields, such a construction would need its own derivation.
