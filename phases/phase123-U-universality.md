# Phase 123 U — Which readings survive a change of geometry?

23 December 2026 · Unrefereed deductions from the project's formulas and established surface results · [Test plan](phase123-registration.md)

## Scope and controls

Compare closed oriented hyperbolic surfaces of curvature −1 and genus g ≥ 2. Fix a common nonzero charge Q and the phase 104 interval-local winding convention. For each primitive unoriented geodesic γ count one geometric carrier, retaining multiplicity of equal lengths. The [phase 106 dictionary](phase106-synthesis-dictionary.md) gives

    D(γ,Q) = Q² ℓ(γ)/(2π),       r(γ) = D/Q² = ℓ(γ)/(2π).

These are candidate data. The comparison assumes this rate is evaluated on every carrier being counted. It assumes neither a particle per curve nor that the rate is a mass. Globally compensated profiles with D = 0 are outside this test. Holding the phase 119 Bolza point fixed would already impose a selection rule. Here the full moduli space is deliberately tested first.

## An exact threshold below which carriers cannot cross

[Derived using the classical collar bound] For transversely crossing lifts of closed geodesics α and β with angle θ,

    sinh(πrα) sinh(πrβ) |sin θ| > 1.

To check the strict sign, choose positive-trace SL₂ lifts A and B. The trace identity for their commutator gives x²+y²+z²−xyz−2, with x,y,z the traces of A,B,AB. Substituting the product length formula of [phase 111](phase111-BIND1-round1-length-defect.md) gives 2−4 sinh²(ℓα/2) sinh²(ℓβ/2) sin²θ. The axes cross and hence the elements do not commute. A nonidentity element of a torsion-free cocompact surface group is hyperbolic, so the trace has absolute value greater than two. The expression is strictly below two and hence below −2. This works also for two different crossing lifts of the same primitive geodesic. Compare the [classical collar lemma](https://arxiv.org/pdf/2005.09196#page=9).

Put r* = asinh(1)/π ≈ 0.280550. Two carriers with r ≤ r* cannot cross. A primitive one cannot self-intersect either. Distinct unoriented carriers in this range are disjoint simple curves. There can be at most 3g−3 by [pants decomposition](https://arxiv.org/pdf/1110.2150#page=10). Their phase 106 E7 homology pairing vanishes pairwise and their span has rank at most g since it is isotropic in a 2g-dimensional symplectic space. There is no transverse E2 event between them. No conclusion about every possible interaction follows.

The count bound is attained by choosing every cuff of a pants decomposition strictly shorter than 2 asinh(1). At genus two the maximum is three, but the phase 119 Bolza systole 2 acosh(1+√2) is already longer than this limit. The Bolza choice yields **zero** carriers here. Treating the bound as predicting three generations would contradict that choice.

## Relabelling cannot rescue the low spectrum

Build a genus-two surface by doubling a hyperbolic pair of pants and matching the cuffs without twist. The three cuff lengths can be assigned arbitrarily and positively. Compare

| Surface | Cuff lengths | Ratio of second to first primitive rate |
|---|---|---|
| A | 1/4, 1/2, 3/4 | 2 |
| B | 1/8, 1/2, 3/4 | 4 |

All three cuffs on either surface lie below the threshold. They exhaust the allowed count, so no hidden shorter primitive carrier can intervene. The first two marked cuffs disprove marked numerical equality. The ordered spectrum also changes, even after forgetting the marking and allowing an overall multiplier. Replacing the first length by 1/(2s) realises every ratio s > 1. Multiples of a shorter curve would spoil this reasoning if nonprimitive traversals were counted.

## What actually is universal?

1. On a fixed carrier the ratio D(γ,Q₂)/D(γ,Q₁) = (Q₂/Q₁)² is exact when both charge readings exist and Q₁ ≠ 0. No absolute charge unit follows. The E7 intersection coefficient is unchanged under deformation with marking and charges held fixed. Same-axis charge cancellation remains a charge condition.
2. For all primitive carriers let N(R) count r ≤ R. The [prime geodesic theorem](https://arxiv.org/pdf/chao-dyn/9305005#page=22), already used qualitatively in phase 119, gives N(R) asymptotic to a convention-dependent positive constant times exp(2πR)/(2πR). Consequently

       lim log N(R)/R = 2π,      lim N(R+δ)/N(R) = exp(2πδ)

   for each fixed increment δ. These limits hold surface by surface, with no uniform convergence claim over degenerating surfaces. In D units the exponential slope is 2π/Q². This is a conversion of an established counting law, not an independently derived physical constant.
3. Restricting to simple carriers instead gives S(R) asymptotic to C(X)(2πR)^(6g−6) by [Mirzakhani's counting theorem](https://arxiv.org/abs/2202.04156). The exponential slope becomes zero. At fixed genus the doubling ratio tends to 2^(6g−6), independent of the metric. At genus two this is 64, at genus three 4096. If all simple carriers can be identified and counted, their growth exponent determines the genus without fixing the overall rate unit. It does not select a genus in advance.

The distinction between counting geometric carriers, distinct numerical rates and occupied states is decisive. Infinite subsets of occupied carriers can have different asymptotics from the full set. None of these formulas supplies the missing occupancy rule.

## The four-dimensional comparison

[Phase 120](phase120-EXOTIC-boundary-states.md) gives identity on the ordinary untwisted F₂ monopole Floer towers for all the contractible fillings under consideration. Any fixed extraction factoring only through that map ties them. [Phase 122 X](phase122-X-excitations.md) gives a different result for the geometric cost threshold, conditional on the reported negative Yamabe example. The latter does not identify a physical boundary observable.

Inspection of the adopted dictionary and phases 104–119 found no prescription taking a contractible filling of S³ to a marked hyperbolic surface and its occupied carriers. Abstractly let B send fillings to surfaces. A constant B gives identical spectra. If two distinct filling types are available, assigning them surfaces A and B above gives different low ratios. These are logical witnesses to missing input, not proposed laws. If B must factor only through the ordinary tower map, the second assignment is excluded and the first still leaves the common surface undetermined.

**Decision.** Full numerical universality fails across the permitted surface family. Several relations and counting limits survive, even for an unspecified filling-to-surface map into this family if the same counting convention is retained. Physical universality across fillings is undecided. The next useful distinction is which carriers the adopted algebra distinguishes and counts, before any identification with observed particles.
