# Phase 131 - Two pairs suffice, but what fixes their number?

23 December 2026 | Unrefereed | [Registration](phase131-registration.md)

The existing current algebra contains two neutral canonical pairs that
realise the marked octagon pairing. It also contains three, or any finite
number. The two-pair minimum comes from the chosen surface. It cannot
independently explain why the surface has genus two.

## Where the pairs come from

* [ZM-1](phase117-ZM1-registration.md) supplies one formal zero-mode
  coordinate and momentum. Its linear span gives the rank bound in
  [Phase 130](phase130-results.md). Charge-preserving functions of the
  single nondegenerate momentum commute. Adding sector labels alone
  supplies no second conjugate variable.
* For the geometric interval flows in [E6](phase105-entry6-joint-arena.md),
  infinitesimal Mobius actions live in a three-dimensional Lie algebra.
  Distinct axis boosts generally have a noncentral bracket. In the
  traceless two by two matrix representation the centralizer of a
  nonzero boost consists of its multiples (diagonalize it). Four
  independent generators with central brackets cannot come from those
  geometric actions alone. This argument does not cover arbitrary
  modular Hamiltonians or their current dressings.
* In the oscillator algebra use real smooth periodic profiles modulo
  constants and the E6 convention S(f,h) = integral f dh. A profile
  with one rise and one fall has zero total jump. It acts within a
  charge sector. This neutrality does not make the unitary a
  gauge-independent observable on the quotient.

Take four smooth unit plateaus f_i rising at the positive side directions
and falling at their opposites. Choose disjoint ramp neighbourhoods.
The integral samples the value of f_i at the rise of f_j minus its value
at the fall. In octagon order every entry above the diagonal is +1.
Self-pairings vanish by periodicity. With this sign convention take

    X1 = f1                   Y1 = f2
    X2 = f3 + f1 - f2         Y2 = f4 + f1 - f2

Direct substitution gives S(X_i,Y_j) = delta_ij and vanishing XX and YY
blocks. These are profile labels for Weyl lines. In the regular current
representation the smeared field commutators are iS on their common
domain. The Weyl group commutator uses exp(-iS), so reverse the order
when reading the positive exponent. No sharp discontinuity is required.

For any m choose m disjoint arcs and put two interleaved plateaus in
each, with endpoints in the order rise A, rise B, fall A, fall B.
Each gives one unit pair. Different arcs have zero cross terms.
The script checks m = 3. Thus no finite cap follows from availability
or neutrality alone. If only marked homology is retained, its dimension
2g and nondegenerate intersection form require exactly g pairs for a
minimal linear realisation. That restriction already uses the topology.

## The extra assignment and its limits

Map a marked word w to the profile sum of its signed generator counts
times f_i. Inverses subtract. The surface relator has zero counts, so
this descends to homology as a profile map. Products of Weyl operators
can still differ by a central phase. There is no assertion of an ordinary
group representation with a trivial relator phase. Bilinearity extends
agreement on the four oriented diameter generators to all marked classes.
Unit charges are used throughout. Nonzero carrier charges multiply
each entry by their product.

This uses the marking and cyclic order, which already encode intersection
information. No target matrix is used to compute the profile integrals.
The assignment is a construction, not a consequence of physical dynamics.
For instance translating the second diameter by the third generator
removes its crossing with the first while preserving its class. A rule
taking only the current lift would fail. The construction assigns a fixed
marked combination instead. It does not evade the invariant-profile
obstruction in [E7](phase105-entry7-class-crossing.md).

## Independent calculation and controls

[Geometry code](../scripts/phase131_geometry.py) fixes twelve short words
and computes one period of each axis from its side-pairing matrices.
The geometric check uses no homology products. In Klein coordinates
it counts oriented segment crossings against translated periods.
If the periods lie within radius R about the origin, a translating
element contributing a crossing moves the origin at most 2R by the
triangle inequality. We use the existing finite element enumeration
with that displacement bound and include the identity. Two choices of
period offset (0.037 and -0.091) avoid endpoint ambiguity. This is a
floating-point consistency check with shared polygon inputs.

[Scoring](../scripts/phase131_checks.py) verifies the signed counts against
the Phase 129 catalogue. The raw short search at cutoff 3.1 gave row
order 2,1,3,4,8,5,7,6,10,9,11,12 when arranged in Phase 129 order.
The twelve distinct counts exhaust the regular shortest shell. The
earlier 28 held-out pairs are known here. No fresh blind validation is
claimed. The other surfaces transport the same words without reranking.

| Test | Result |
|---|---|
| All signed integer entries above the diagonal | 66/66 on each of 13 shapes at both offsets |
| Earlier held-out subset | 28/28 on each shape |
| Retain just the first canonical pair | 27 errors on the regular surface |
| Negate the form | 36 errors on the regular surface |
| Move one lift | Local sign +1 becomes 0 |

[Lengths and scores](../data/phase131.csv) show the common regular length
3.057142 splitting to 2.711820 through 3.434162 on A-20, in curvature
minus one units. The [E1 rate](phase127-invariants.md) at fixed charge
changes proportionally. There is no identification with particle masses.

Run with NumPy and SciPy from the repository root

    python -B scripts/phase131_checks.py data/phase131.csv

The next discriminator is whether existing dynamics preserve a finite
neutral subspace and select its dimension before the surface is chosen.
Test closure of the proposed span under the actual modular action,
allowing constants and central phases. Failure would rule out this span
as an autonomous sector even though its commutators fit perfectly.
