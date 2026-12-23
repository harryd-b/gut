# Phase 130 - What a winding label can explain

23 December 2026 | Unrefereed | [Registration](phase130-registration.md)

The common feature is a central Weyl commutator. The two constructions
disagree on which collections of commutators can coexist. This distinction
survives even a three-valued phase measurement.

## One triangle suffices

Use the sign convention of [Phase 119](phase119-BIND2c-winding-data.md).
For fixed nonzero charges, divide the real ordering span by Q_i Q_j.
The resulting D_ij = n_i - n_j has zero sum around every triangle.
Conversely, zero sums imply D_ij = D_i1 - D_j1 for alternating D.
Integer readings then give windings up to a common offset.

For [E6](phase105-entry6-joint-arena.md) choose four oriented diameters
with boundary order a1,a2,a3,a4,b1,b2,b3,b4 (opposite sides in the regular
octagon model). Every upper entry of the signed crossing table is +1.
The first triangle gives 1 + 1 - 1 = 1. This compares pairwise signs
and assumes no joint four-operator representation.

For [E7](phase105-entry7-class-crossing.md) use exactly the first four
carriers in [Phase 129](../scripts/phase129_phase.py). The upper entries
in order 12,13,14,23,24,34 are -1,-1,-1,-1,-1,+1. The first triangle
gives -1. Of all 220 triples among twelve carriers, 158 violate the real
condition and 156 violate it modulo three.

At equal charges or after calibration to a common phase unit z, the
product around a winding triangle is 1. These two witness triangles give
z and its inverse for crossings, excluding every z except 1. At z = 1
the experiment is blind. Unequal unknown charges at a single wrapped
setting do not permit this normalization.

## How much structure is missing?

Even before normalization the ordering matrix is u q^T - q u^T with
u_i = n_i Q_i and q_i = Q_i. Its rank is at most two. Each four-carrier
crossing matrix has determinant one (Pfaffians +1 and -1). This holds
over the reals and modulo three. Nonzero charge rescalings preserve rank
over the chosen field. Exhausting 27 ternary assignments with n_1 fixed
gives zero fits to either normalized table and one to a winding control.
Changing overall sign leaves the obstruction intact.

A full genus-g intersection form has rank 2g, so a sum of independent
alternating pairs needs at least g pairs. Canonical homology coordinates
give exactly g terms X_r Y_r^T - Y_r X_r^T. The script reconstructs all
twelve E7 readings against one another this way. Repeating the same charge
vector with different windings merely adds the u vectors. Deriving
independent coordinates for the carriers remains a physical assumption.
This bound concerns the class pairing. A local crossing depends on lifts.

## What could be read without a controlled order?

Suppose UV = F VU with F scalar. The two orders give identical final
density matrices on every input. But U V U* = F V gives a different test.
Measure (V + V*)/2 and (V - V*)/(2i) on separate copies of the initial
state and on copies transformed by U*. Combine the means as real and
imaginary parts. Their complex after/before ratio is F whenever the
baseline is nonzero. Scalar rephasings of either implementer cancel.

For strongly continuous E6 lines V(s) with V(0) = 1 and a normal state,
the baseline tends to one. With U(t) and a consistent orientation the
mixed derivative of the local argument at zero gives Q_i Q_j times the
crossing sign. This is an algebraic readout conditional on access to
the two quadratures, preparation and calibrated control. The modular
parameter alone supplies no laboratory operation. A finite clock and
shift control recovers exp(2 pi i/3) despite identical ordered channels.

In ZM-1 a nonzero charge shift has zero expectation in a sharp charge
sector. With simple charge spectrum and only charge-preserving probes,
conjugating a function of charge by a dressing just translates its
argument independently of winding. Equal-charge dressings can form a
neutral relative operator, but measuring its quadratures would require
access to their relative phase. Merely composing their channels loses it.
This leaves GAP-7 open for actual history interference.

The local ratio also does not enumerate the crossing double cosets
needed for E7. A concrete next test is to derive two independent neutral
operator pairs from existing genus-two degrees of freedom and predict
their cross-commutators before supplying the intersection table.
The rank bound filters candidate mechanisms. It selects no unique
geometry and gives no mass prediction.

Run from the repository root with Python and NumPy

    python -B scripts/phase130_checks.py
