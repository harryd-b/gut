# Phase 124 — What the observer receives

23 December 2026 · Unrefereed · [Registration](phase124-registration.md)

Take closed oriented curvature −1 surfaces of genus g ≥ 2. Compare up to isometry. Fix a common nonzero charge Q and use the [phase 106](phase106-synthesis-dictionary.md) interval-local convention. A carrier is a primitive closed geodesic, counted once up to reversal but retaining separate identities for distinct geodesics of equal length.

## Access levels

* E1 returns D = Q²ℓ/(2π). Same-axis fusion E4 polarises the same function. Holding charge and framing fixed leaves no extra length information in E3 or E5.
* E2/E6 tests crossings between specified lifted axes. A signed event for one pair of lifts does not enumerate intersections on the quotient. The [phase 105 class construction](phase105-entry7-class-crossing.md) sums over relative lift classes to produce E7. Its charge-normalised value is the integral algebraic intersection I(c,d). It can vanish even for intersecting curves. The construction explicitly treats this as recorded data and supplies no invariant surface state that reads it all at once.
* The record tested below keeps E1 and E7 joined by the same carrier identifiers. A relabelling must preserve both tables at once. One may choose either orientation per carrier provided its row and column change sign together. No marking by words in a surface group is assumed. E7 must be accessible as an integer after calibration, not just a phase modulo a period.
* All-carrier access is an idealisation. The [phase 119 calibration](phase119-CAL2-moduli-round1.md) has no occupancy rule. Identity of a restricted measurement is weaker than equality of the full mathematical dictionary.

## Rates alone

[Buser](https://aif.centre-mersenne.org/articles/10.5802/aif.1054/) gives nonisometric isospectral compact examples, including higher genera. [Huber's relation](https://arxiv.org/abs/math/0605765) identifies the geodesic length data for closed orientable hyperbolic surfaces. If given counts including powers, successively remove traversals of shorter primitives at each length to recover primitive counts. Thus unmarked E1 with multiplicities fails in general. The examples are not offered as genus-two counterexamples.

In genus two there is an important exact exception. If the minimum D/Q² over the complete set is acosh(1+√2)/π ≈ 0.48656, the extremal systole theorem singles out Bolza up to isometry ([Parlier survey](https://homeweb.unifr.ch/parlierh/pub/Papers/handbookSCGarxiv.pdf), p. 11). A catalogue missing short curves or an approximate minimum does not prove equality. This test neither selects genus two nor resolves scalar rigidity for all genus-two surfaces.

## Every fixed finite cutoff can miss geometry, even in genus two

For any finite length limit L > 0 choose a simple pants cuff of length ε < L so small that sinh(ε/2) sinh(L/2) < 1. By the [crossing argument](phase123-U-universality.md) no geodesic up to L can cross it. Vary only the twist at this cuff. The pieces after cutting are unchanged, so every geodesic disjoint from the cuff retains its length. The cuff also persists. Crossing classes remain too long throughout. The natural marking preserves algebraic intersection, hence the entire restricted E1/E7 table matches. The twist varies continuously in marked space, while a single unmarked isometry class has only countably many markings. Choose two nonisometric members. See [length and twist coordinates](https://arxiv.org/pdf/gr-qc/9408007#page=5).

This shows no uniform finite rate cutoff works across all surfaces. It does not claim that no finite set can determine a particular surface. In fact, for any fixed number k one may choose ε so that the crossing lower bound exceeds the lengths of k primitive curves contained in a fixed complementary subsurface. In genus two use a fixed one-holed torus on one side of a separating cuff of fixed length and pinch a nonseparating cuff on the other side. Then the first k readings can miss the twist too.
