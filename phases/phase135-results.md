# Phase 135 - A shared geometric clock does not supply the mass law

23 December 2026 | Unrefereed | [Registration](phase135-registration.md)

**Decision.** The unit tangent bundle supplies one natural elapsed-time
rule up to conversion of units. Its period grows exactly as length. If
the Phase 134 overlap loses D = Q^2 L/(2 pi) in negative log amplitude
per circuit, the decrement per unit of this time is identical for all
carriers at fixed Q. The longer circuit loses more and takes exactly
proportionally longer. This calculation does not establish a propagator.

The [clock audit](phase135-clock.md) proves rigidity when the Reeb paths
and cooriented contact structure are both fixed. It also shows why the
full unitary generator on functions on the bundle is unsuitable as a
positive particle Hamiltonian. A periodic orbit has a recurrence scale
2 pi/L, but this decreases with L and is not itself a rest energy.
The global flow has both signs of frequency. The modular generator,
a geodesic parameter and a physical time translation must be kept distinct.

## What if the ticking rate varies along the orbit?

[Long-orbit proof](phase135-ordering.md). Under any continuous positive
local time change on the compact bundle, the ratio D/T cannot be a
strictly monotone function of length on all primitive orbits at fixed
nonzero charge. With reversal-symmetric periods, the obstruction already
applies within the Phase 134 homology class if its full primitive family
is admitted. Long primitive loops can spend almost all their time
following repetitions of either of two shorter loops. Strict ordering
would require a common limiting average, forcing a tie between the two.

## Controls

[Script](../scripts/phase135_clock.py) | [52 cases](../data/phase135.csv)

Use the simple generator b, represented by a diameter with endpoints
identified. A signed normal coordinate u is available in its collar.
The [collar theorem, Theorem 3.1](https://arxiv.org/pdf/2005.09196#page=9)
gives half-width asinh(1/sinh(L_b/2)). The minimum across the thirteen
shapes is 0.363117. Use radius h=0.25 and set

    f(u) = cos^2(pi u/(2h))/h for |u| <= h, zero outside.
    r(x,v) = 1 + 0.10 f(u) du(v).

Orient u so a positive crossing of b integrates f du to +1. The
correction is extended by zero outside the collar. Since |du(v)| <= 1
for unit speed and f <= 4, r >= 0.6. The integral over each full
crossing is signed, and excursions exiting the same side contribute
zero. Thus T=L+0.10 I(c,b) with conversion factor one. Multiplying
the correction by sin(pi u/h) instead gives an exact differential with
zero closed periods. These are deliberately chosen controls, with no
claim to privileged physical coefficients. Quadrature checks the two
transverse integrals. Orbit periods then use the intersection identity,
not independent numerical integration of the full trajectories.

| Regular length | Canonical D/T | Biased forward | Biased reverse | One tick per orbit |
|---:|---:|---:|---:|---:|
| 3.05714 | 0.15915 | 0.15411 | 0.16454 | 0.48656 |
| 10.79002 | 0.15915 | 0.15769 | 0.16064 | 1.71728 |
| 17.04190 | 0.15915 | 0.15823 | 0.16009 | 2.71230 |
| 23.16243 | 0.15915 | 0.15847 | 0.15985 | 3.68642 |

All use Q=1. The forward [a] family has T=L+0.10 and increasing
D/T. The reverse family has T=L-0.10 and decreasing D/T. These
inequalities held on every surface. The reversal test is a geometric
control, not a particle-antiparticle assignment. The exact differential
left all periods unchanged. One tick per orbit recovers the desired
linear growth by assumption and violates the compact positive local
bound for unbounded lengths.

The code checks long-word length scaling for n=4,8,16,32 on the
regular surface for both reference words. This tests the trace
asymptotics, not the general time-average proof. Run from the root
with NumPy and SciPy

    python -B scripts/phase135_clock.py --out data/phase135.csv

## Research decision

Stop searching for a length-dependent mass by retiming this particular
overlap. A more direct target is an independent carrier-sensitive
two-point function with a common positive time generator and a rest
projection. Require a derivation of its state, charge sector and
translation action before extracting a decay exponent. If it again
has a per-orbit decrement proportional to length, it meets the same
obstruction. Without such an observable the record supports internal
labels and an elapsed-time geometry, with no prediction of mass ratios.
