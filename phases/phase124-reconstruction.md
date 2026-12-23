# Phase 124 — Reconstruction from rate order and class intersections

23 December 2026 · Unrefereed deduction from external theorems · No priority claim · [Access audit](phase124-access.md)

**Conditional result.** On a closed oriented hyperbolic surface of curvature −1 and genus at least two, the weak ordering of E1 at a common nonzero charge, together with the signed, charge-normalised E7 table on the same complete population of primitive geodesics, determines the surface up to isometry. No numerical rate calibration, chosen generators of π₁ or individual crossing angles are needed. The order must retain multiplicities and the identity of each carrier across the two readings. This is uniqueness given ideal data, not a rule for choosing a universe.

## 1. Recover the integral lattice

Take the free abelian group on the carriers with an arbitrary orientation chosen for each. Extend E7 bilinearly after dividing out the known charge factors. Its radical consists of finite integer combinations pairing to zero against every carrier. The map to H₁(X;ℤ) is onto because simple representatives of a symplectic basis have primitive geodesic representatives. The intersection pairing on H₁ is unimodular, so the radical is precisely the kernel. The quotient recovers the integral homology lattice Λ with its intersection form Ω, and g = rank(Λ)/2. Reversing any representative simply negates its generator. The integral dual Λ* carries the induced cup form B (in dual coordinates −Ω⁻¹ with the convention Ω(aᵢ,bᵢ) = 1).

For known genus, it suffices to have 2g probes whose mutual intersection matrix has determinant one, and the pairings of each carrier against these probes. Indeed the determinant is the squared index of their span. If columns of carrier coordinates are v in that basis, the measured column I(probeᵢ, carrier) is Ωv. Thus every cohomology period is available by linear combination. If genus is unknown, observing a finite nonsingular submatrix alone gives only a lower bound.

## 2. Recover the Hodge metric without numerical lengths

For a real cohomology functional p let α be its harmonic representative. For each oriented primitive geodesic γ, p([γ]) = ∫γ α. The [Petridis–Risager theorem](https://arxiv.org/pdf/math/0311010), Theorem 1.1 and the primitive version in §5, gives a standard Gaussian limit for

    sqrt(area(X)/(2‖α‖²)) · p([γ])/sqrt(ℓγ)

when p is nonzero and samples are uniform over oriented primitive geodesics up to a growing length bound. Here the norm is the harmonic L² norm. Equivalently one may discard powers from the all-class statement, since the positive systole and the prime geodesic theorem make powers negligible. Counting each carrier once and taking absolute values yields the corresponding half-normal law, independent of orientation choices.

Take the first n carriers ending at a complete tie block of E1, and denote the longest length by L. The prime geodesic theorem gives log n/L → 1 and for any fixed 0 < η < 1 the fraction of that prefix with length ≤ (1−η)L tends to zero. Therefore ℓγ/log n tends to one in probability for a uniform sample from that prefix. By Slutsky's theorem the limit law is unchanged on replacing sqrt(ℓγ) by sqrt(log n). Only order and counts enter this replacement.

Let m(p) be the limiting median of |p([γ])| / sqrt(log n) over such prefixes. The half-normal limit has a unique median, so weak convergence suffices without a moment bound. With z = Φ⁻¹(0.75) for the standard normal and area A = 4π(g−1),

    G(p,p) = ‖α‖² = A m(p)² / (2 z²).

The zero functional gives zero separately. Recover G(p,q) by subtracting the two diagonal values from G(p+q,p+q) and halving. This needs (2g)(2g+1)/2 limiting medians on basis vectors and their pairwise sums. In genus two this is ten limits over an increasing catalogue, not ten finite observations. The same argument tolerates deletion of a zero-density fraction of carriers by length, provided the probes remain and the lattice is still identified. Indeed each prefix loses o(n) entries, changing its empirical distribution by o(1) and log n by o(1). No tolerance to arbitrary selection or measurement noise follows.

## 3. Recover the surface

On harmonic one-forms G(p,q) = ∫ αp ∧ *αq = B(p,Jq) for J the Hodge star. Thus J = B⁻¹G. It obeys J² = −I. The integral lattice, cup form and J are the polarized weight-one Hodge structure. By the [classical Torelli theorem](https://people.math.harvard.edu/~landesman/assets/torelli-theorem-notes.pdf) this determines the compact Riemann surface up to isomorphism. Uniformization gives its unique compatible curvature −1 metric. Reversing every intersection convention conjugates the complex structure and leaves the underlying unoriented metric unchanged. A Torelli-group change of marking need not be recovered. No marking was required.

This is an injectivity proof. It does not furnish a numerically stable finite algorithm for inverting a period matrix. The result combines standard facts with the project dictionary and has not been independently refereed.

## 4. Scope of the answer

A pair matching the full ideal record must match this sufficient subrecord, so cannot consist of nonisometric surfaces. Any nonisometric length-isospectral pair must fail some joint intersection match, even if individual rates are indistinguishable. No claim of minimality is made. Finite cutoff counterexamples in the access audit remain valid.

The missing operational step is constructing sufficiently many carrier-indexed class readings from the observer's algebra. A list of charges, phases modulo a period, an unlabelled histogram of pairings, a simple-only census, or a finite particle table does not satisfy the proof's assumptions. A strictly increasing common function of length preserves order, but MASS-1 supplies no complete population or reliable carrier matching.

Even perfect surface recovery does not recover a four-dimensional filling. If the filling-to-data map factors only through the phase 120 ordinary Floer map on contractible fillings, it is constant. No injective alternative has been established. Geometry can be identifiable inside the two-dimensional model while the proposed four-dimensional origin remains underdetermined.
