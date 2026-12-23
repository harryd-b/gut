# Phase 122 X — Thresholds, stationary fillings and connected sums

23 December 2026 · Unrefereed derivation · [Registration](phase122-registration.md) · [Scaling test](phase122-Q-quadratic.md)

**Result.** The phase 121 one-sided cost has a sharp infimum. Every positive-cost smooth filling admits a strictly descending conformal perturbation supported away from the boundary. In particular a positive threshold cannot be a static excitation obtained by extremising this cost alone. This conclusion is independent of the December claims.

## Setup and inputs

Let X be a closed connected smooth four-manifold and C the complement of an open coordinate ball. On C require a fixed round unit S³ product collar of length L > 0, with nonempty interior beyond it. Vary all other smooth Riemannian metric data. Put

    N(g) = ∫ max(−R_g,0)² dV_g,       c(X) = inf over C of N(g).

Write R₋ = max(−R,0), Δ = div grad. Use the closed Yamabe invariant Y(X), the supremum of the conformal Yamabe constants. Background includes [the Yamabe theorem and curvature norms](https://intlpress.com/site/pub/files/_fulltext/journals/mrl/1996/0003/0002/MRL-1996-0003-0002-a001.pdf), [cylindrical Yamabe theory](https://arxiv.org/abs/math/0107164) and [relative Yamabe theory](https://arxiv.org/abs/math/0008138). We use a direct argument for this fixed collar and do not identify it with a free boundary problem.

## 1. Descent at every positive cost

For g_t = exp(2tφ)g, the four-dimensional conformal scalar curvature law and volume factor give exactly

    N(g_t) = ∫ max(−R + 6tΔφ + 6t²|∇φ|², 0)² dV_g.
    N′(0) = 12 ∫ R₋ Δφ dV_g.

The squared negative part is continuously differentiable even where R = 0. The cylinder has R = 6. Continuity leaves a positive buffer just beyond its inner edge. Pick a smooth cutoff η equal to zero near the prescribed band and one near the entire closed set R ≤ 0. Use φ = −ηR. Integration by parts with the Lipschitz function R₋ gives

    N′(0) = −12 ∫_{R<0} |∇R|² dV_g < 0   when N(g) > 0.

Indeed if the integral vanished, R₋ would be weakly constant on a connected filling and zero on the band. This contradicts positive cost. Thus no positive-cost critical metric, including a local minimum, exists even under just these conformal variations. The conclusion also holds fixing only the boundary metric when testing a metric with this collar. It makes no claim about other metrics with arbitrary boundary jets, constrained variations or other actions.

The same direction also rules out stationarity of αN + H for α > 0 whenever H is invariant under conformal changes supported in the interior. This includes the four-dimensional integrated Weyl square from phase 121, any purely topological term and all costs computed only from the fixed collar. The argument says nothing about adding a traceless Ricci penalty, which generally changes under these variations.

## 2. Exact infimum with the fixed collar

**Claim.** c(X) = max(−Y(X),0)², independently of the prescribed finite positive L.

Lower bound. Glue on a nonnegative scalar cap as in [phase 121 §2d](phase121-SEL-selection.md), retaining the original parametrisation. The closed Yamabe quotient and Hölder give −√N(g) ≤ Y(X). This proves the required bound.

Upper bound. On closed X the same inequality applies. Unit-volume Yamabe minimisers in classes approaching the supremum have constant scalar curvatures approaching Y(X), so their costs approach the right side. It suffices to puncture each such fixed metric with arbitrarily small extra cost.

1. Flatten it near the centre in normal coordinates, interpolating with the Euclidean metric between radii r and 2r by a fixed rescaled smooth cutoff. The metric error and its first two derivatives are O(r²), O(r), O(1). Thus curvature stays bounded there and the added cost is O(r⁴), with constants allowed to depend on the starting metric.
2. Inside the flat patch replace the punctured end by a cylinder and a transition. Write the metric as exp(2u(s))(ds² + g_round). On the inner end u is constant. On 0 ≤ s ≤ T take u′ = h(s/T) where h increases smoothly from 0 to 1, constant near the endpoints. On the outer end u′ = 1 gives Euclidean space in radius exp(u). Choose the additive constant to match a radius inside the flat patch at s = T.
3. The transition costs 72π² ∫ max(u″ + (u′)² − 1,0)² ds ≤ (72π²/T) ∫₀¹ |h′|² dx. This follows from the conformal formula with cylindrical R = 6 and unit sphere volume 2π². First choose small r, then large T. Globally rescale the resulting metric to give the cylinder unit radius. This preserves N in dimension four. Retain exactly the desired length L of straight product at the boundary and identify the resulting annulus with the original collar by radial reparametrisation. These operations permit large volumes and diameters. There is no fixed-volume or diameter constraint here.

The two bounds agree. For Y(X) < 0 the infimum cannot be attained by §1. For Y(X) > 0 the cost zero can be attained by a cylindrical positive-scalar-curvature construction if available, but no such general assertion is needed here. The ordinary ball has a zero-cost smooth cap by direct construction. At Y = 0 the formula alone does not prove attainment.

## 3. Range and composition

On each fixed filling N is finite for every smooth metric. It is unbounded above. In a coordinate box beyond the collar use conformal factors exp(2u) with u = δ sin(kx¹) on a smaller box and a smooth cutoff outside, for fixed δ > 0. On the subregions sin(kx¹) < −1/2 the Laplacian of u is at least a positive multiple of k² for large k because g¹¹ is bounded below and the first-order terms are O(k). These sets have volume bounded below. The gradient square in §1 has favourable sign, so N grows at least as k⁴. Convex interpolation of metrics preserves the fixed collar, and N is continuous along each such path. For negative Y the range is therefore exactly (c(X), ∞). For the ordinary ball it is [0, ∞). This concerns classical metric values. It does not determine the spectrum of any quantised operator.

Glue two near-minimising punctured metrics along their matching product collars. The neck has zero cost and the sum of the costs is the closed cost on X # Z. Applying §2 gives

    0 ≤ c(X # Z) ≤ c(X) + c(Z),     c(#ⁿX) ≤ n c(X).

The subadditive sequence has a limiting cost per copy equal to inf over n ≥ 1 of c(#ⁿX)/n by Fekete's lemma. These bounds leave zero and positive limiting rates possible. No additivity or strict binding follows. Orientation reversal leaves c unchanged because the metric cost is orientation blind.

## 4. Applying the conditional numerical input

For the [reported exact example](https://github.com/openai/math/tree/main/preprints/The-exact-Yamabe-invariant-of-an-exotic-four-sphere-December-4-2026) with Y = −8√2 π, the threshold is exactly 128π² ≈ 1263.31. Every individual smooth collared filling has **strictly greater** cost. For the [reported infinite family](https://github.com/openai/math/tree/main/preprints/Polynomial-monopole-degrees-and-infinitely-many-exotic-four-spheres-December-4-2026) with Y ≤ −8√2 π, the threshold is at least that value. No assumption that the bounds hold on every power or every exotic sphere is needed. The exact example's threshold separates infima from the ordinary ball. Their metric cost ranges overlap completely above that threshold.

## Numerical check

[phase122_checks.py](../scripts/phase122_checks.py) compares a central difference with the descent integral on a conformally perturbed cylinder. It also integrates the transition cost and the bound for five values of T. This tests the local formulas on model metrics, with no metric sampled on an exotic sphere.

## Decision

Close the static excitation route for N alone with these variations. The descent direction is explicit. Adding an arbitrary stabilising term would change the question. The registered Q test did not derive N, and phase 118 still supplies no generator identifying it with energy. This leaves a geometric obstruction, no particle, mass scale or prediction for the universe.
