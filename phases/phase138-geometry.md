# Phase 138C - Three geometric controls

23 December 2026 | Unrefereed | [Comparison](phase138-comparison.md)

Use the marked opposite-side octagons in the earlier scripts. Label
the four positive diameter generators a,b,c,d in cyclic order. Their
pairings are +1 above the diagonal. Distinct marked conjugacy classes
are the comparison here, prior to quotient by extra isometries.

## Unequal lengths without a simplicity assumption

Take a and a^2 b a^-1 b^-1. Both abelianize to [a], so neither is a
proper power. Their regular lengths from the traces are 3.057142 and
10.790018. The independent check with a^3 b a^-2 b^-1 has length
17.041898. See [Phase 134](phase134-results.md). Use a common
nonzero boundary charge and framing as inputs. No torus insertion
is assumed for these words.

## Unequal lengths with simplicity required

Implement the separating-twist argument of [Phase 110](phase110-MASS1-structural-tests.md)
and its [review](../reviews/REPORTS-phase110-MASS1-referee-2026-07-26.md)
on the regular octagon. The diameter curves a,b,c are simple because
each open diameter segment is embedded in the polygon interior and
its ends join across the identified side midpoints. The first two
meet once. The boundary s of a small regular neighbourhood of a union
b is separating and bounds a one-holed torus.

Here c cannot be isotoped off s. On the torus side its class would
be in the span of [a],[b], impossible in the octagon homology basis.
On the complementary side it would pair trivially with both, whereas
it pairs to -1 with each. Thus i(c,s) is positive and even, at least
two. This verifies the intersection hypothesis without relying on
the appearance of a drawing.

Let c' be the geodesic representative of a single Dehn twist of c
about s. The twist is a homeomorphism acting trivially on homology
since [s]=0. Both curves are simple, primitive, nonseparating and in
the same mapping-class orbit. The standard twist identity (Farb and
Margalit, A Primer on Mapping Class Groups, Proposition 3.2) gives
i(c,c') = i(c,s)^2 >= 4. By the [collar theorem, 3.1](https://arxiv.org/pdf/2005.09196#page=9)
each transverse passage through the collar of c has length at least
twice its half-width w. Lifts of the collar are disjoint strips, each
crossed at most once by a geodesic lift. Hence

    L(c') >= 8 asinh(1/sinh(L(c)/2)) = 3.525494... > L(c) = 3.057142...

This is a lower bound, not a computed length for c'. Equal winding
gives equal charge under the adopted C-BRIDGE normalization on this
orbit. It suffices to run the analytic crossed test even with the
simple-only restriction. No measured value is attributed to c'.

## A tie even after the primitive length is restored

Consider u = a a b a^-1 b b and its letter reversal v = b b a^-1 b a a.
Both have homology [a]+3[b], hence are primitive. They are distinct
oriented conjugacy classes. The [Phase 132 retraction](phase132-results.md)
sends c to b and d to the identity and fixes a,b. Their free images
are cyclically reduced and are not cyclic rotations (checked directly
by the script), so cannot be conjugate. Their common nonzero homology
also excludes conjugacy to each other's inverse.

Each diameter matrix and its inverse is Hermitian in the disk
coordinates of [Phase 126](../scripts/phase126_shapes.py). Reversing
the multiplication order takes the adjoint. Their traces are real,
so lengths agree exactly throughout these octagon deformations.
The regular value is 14.594478. Thus equal charge and framing give a
tie in E1, E3 and every signed E7 reading. No claim of simplicity or
of inequivalence under all surface symmetries is made. In fact the
central half-turn inverts each generator, carrying u to the inverse
of v. This pair is not evidence for two physically different species.

## What an unsigned count could add

[E7 amendment C-L4](phase105-entry7-class-crossing.md) permits counting
crossing cosets as geometric data. [Phase 133](phase133-results.md)
finds zero signed pairing against b both for ac and for a^2cd, with
zero and two geometric crossings respectively. This is a cancellation
control, not a matched homology and length pair. It does not resolve
the tie above. The half-turn also preserves unsigned self-crossing counts.
A paired probe held fixed under that symmetry up to reversal cannot
separate this example by unsigned count either. No state-only crossing
counter has been supplied.
