# Phase 123 N — A sufficient package and its counterexamples

23 December 2026 · Unrefereed · [Criteria](phase123-registration.md) · [Scaling proof](phase122-Q-quadratic.md) · [Morse proof and references](phase121-SEL-selection.md)

**Verdict.** One can force the standard smooth four-sphere inside a mathematical model. The model still has to assume both a response law and a selection rule. Logical independence within that package is weaker than physical necessity.

## A small sufficient package

Let the domain consist of closed connected smooth Riemannian manifolds of dimension n ≥ 2. Use a universal frame-invariant local cost and require

1. Algebraic curvature only, without its derivatives, extra variables or nonlocal factors.
2. Exact invariance of the density including volume under constant changes of metric scale.
3. A second-order expansion at zero curvature with nonzero Hessian in at least one curvature direction.
4. The manifold admits a Morse function with exactly two critical points.

By Phase 122 Q, (1–3) force n = 4 and a quadratic cost. By Morse decomposition, (4) glues two four-balls along their boundaries. [Cerf's extension theorem](https://arxiv.org/abs/1007.3606) makes this the standard smooth sphere. No metric extremum is needed. The round sphere with F = ‖Rm‖² is a witness to consistency. Neither a metric nor even a scale is selected. Flat curvature here means the zero tensor in the local test, with no globally flat sphere assumed.

## Remove one requirement at a time

| Deleted | Alternative satisfying the remaining tests | Lost conclusion |
|---|---|---|
| 1 | S⁸ with density Vol(g)^(−1/2) ‖Rm‖² dV, treating volume as a global parameter in the local response | Dimension 4 |
| 2 | S³ with ‖Rm‖² dV | Dimension 4 |
| 3 | S⁸ with ‖Rm‖⁴ dV | Dimension 4 even for a positive cost |
| 4 | S² × S² with ‖Rm‖² dV | Sphere topology even with simple connectivity |

In the first row the three scale powers are −4, −4 and 8. In the first three rows the height function on the ordinary sphere realises two critical points. The last row has second Betti number two. These are genuine alternatives to the stated mathematical tests. No claim is made that any of these examples reproduces observed physics.

If the closed smooth domain is also relaxed the argument changes. For instance on a ball, boundary critical points need their own prescription. If n = 4 is supplied and topology fixed to S⁴, hypotheses 1–3 alone are local and hold equally on any exotic smoothing using the same tensor norm. Rule 4 then does all the work of selecting the smoothing. The conditional smoothing counterexample depends on [existence](https://github.com/openai/math/blob/main/lean/docs/381.md). The product counterexample needs no exotic example.

## How much has been assumed?

Rule 4 is deliberately transparent. In dimension four it is equivalent to being the standard smooth sphere, since the converse follows from height. It cannot independently explain that outcome unless another part of the programme supplies the two-critical-point requirement. Minimising the number across all candidates adds a preference for simplicity. It does not follow from mathematical consistency. Maximal symmetry could replace this rule under additional hypotheses, as Phase 121 showed. It adds a preference as well.

The current algebra and modular clock of phases 104–119 do not appear in this proof. The charge labels, rates and crossing data depend on a different input. This package therefore leaves those outputs unselected. Even fixing X = round S⁴ does not tell us which marked surface or charge sector to feed to the successor dictionary.

**Decision.** Reject necessity from the tested consistency requirements. These deletion witnesses show irredundancy for this particular grouping of premises, not a globally minimal axiom system or impossibility of another derivation.
