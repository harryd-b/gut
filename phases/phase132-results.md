# Phase 132 - Where primes enter visibility

23 December 2026 | Unrefereed | [Registration](phase132-registration.md)

**Verdict.** Primes describe minimal additive loss of information.
The current equations do not require that the loss be minimal, or even
that it have a finite period. In particular, primitive geodesics can be
invisible at any prescribed integer modulus, including composites.

## What is being measured?

Use the [E7](phase105-entry7-class-crossing.md) signed integral pairing
K after charge normalization. Assume a common readout exp(2 pi i K/N)
and access to a full integral probe basis. This concerns the phase alone.
Invisible means every probe gives 1. It says nothing about erasure rates,
energy or whether a particle can interact. A smaller probe set or
uncalibrated charges may create further degeneracy.

The intersection matrix in a canonical basis has integral inverse -J.
Thus the invisible classes are exactly N times the homology lattice.
Equivalently N divides the gcd d of all coordinates of the probe vector.
Unimodular changes of basis preserve that gcd. A zero vector disappears
at every N. For d positive the invisible primes are exactly its prime
divisors. Prime powers measure their multiplicities. For example d=12
is invisible at 2,3,4,6,12 but visible at 8 and 9.

## Test of the apparent cutoff

| Regular octagon length cutoff | Primitive rows | Zero | Extra mod 2 | Extra mod 3 | Extra mod 4 through 12 |
|---|---:|---:|---:|---:|---:|
| 12 | 7,610 | 26 | 456 | 48 | 0 |
| 12.7 | 13,970 | 74 | 792 | 96 | 0 |

The extended catalogue reproduces the full earlier prefix up to signs
and ordering. The 13 octagons at cutoff 12 give 440 to 456 additional
rows at 2 and 32 to 48 at 3. The saved decagon gives 700 and 50 at
its own cutoff. These are length-selected catalogues with powers and
inverse duplicates removed. The twelve fixed words of [Phase 131](phase131-results.md)
remain distinct in the oriented reading convention across all shapes and
moduli 2 through 12. Reversal still loses its sign at 2. This distinction
survives deformation because the marked integer classes are unchanged.
The counts in a length window can change.

## An exact counterexample for every N at least two

Write a,b,c,d for the four oriented octagon generators. Following the
vertex cycle with opposite sides identified gives the relation

    a b^-1 c d^-1 a^-1 b c^-1 d = 1.

Indeed each step advances five sides modulo eight, visiting sides
0,5,2,7,4,1,6,3. Send c to b and d to the identity, keeping a and b.
The relation cancels, giving a retraction to the free group on a,b.
Consider the word

    w_N = a^(N-1) b a b^-1.

Its free image is cyclically reduced and contains exactly one positive
b. A cyclically reduced proper power consists of repeated copies of a
cyclically reduced root up to cyclic permutation, so the positive b count
would be a multiple of the exponent. Hence the image is not a proper
power. Neither is the original word, since a power maps to a power or
the identity. This is geodesic primitivity, with no simplicity claim.

In homology w_N is N times the first generator, so its gcd is exactly N.
For N=4,5,6 the regular translation lengths from the matrix traces are
14.61669, 17.67397 and 20.73112. These are examples, not minima.
All exceed the extended cutoff. A single primitive loop w_6 is invisible
at both 2 and 3 and at their product. No finite list of periods detects
every nonzero homology class, since their least common multiple supplies
another witness. Conversely, all primes together distinguish unequal
integer vectors since no nonzero integer is divisible by every prime.

## Which restrictions really force primes?

* **Additive scalar readout.** A homomorphism from integer K to phases
  is determined by its value z on 1. Irrational angle in turns has zero
  kernel. For rational angle in lowest terms the denominator is the
  period N. The trivial period 1 erases everything.
* **Independent cyclic factors.** Residues modulo uv split into residues
  modulo u and v exactly for coprime u,v. This singles out prime powers
  as indecomposable cyclic factors. Four cannot be replaced by two
  independent copies of mod 2. The split is of readout data and alone
  proves no physical independence of Hilbert spaces.
* **No nontrivial coarser additive readout.** A cyclic scalar output has
  no proper nonzero quotient exactly at prime order, since any proper
  divisor above 1 gives a coarsening. This stronger minimality condition
  would force primes. It is an extra assumption. On the twelve carriers
  K takes only -1,0,1, so 3 is the smallest period retaining signed
  crossings. Every larger period works too.
* **Genus.** The canonical pairing remains invertible modulo every N
  for every genus. Even a single pair of generators suffices to realise
  every residue. The congruence rule gives no preference for genus two.

[Phase 129](phase129-results.md) used a prime field for convenience.
Here the first four probes have unimodular pairing, so their integral
inverse reduces correctly even over composite residue rings. All 28
previously held-out residues agree at each of 11 periods (308 checks).
These are consistency checks on known data. The finite clock and shift
relation also works at every N by applying it to each basis vector.
The code checks factor maps for every proper factorisation through 12
and canonical inverse identities for genera one through four.

## Physical and spectral audit

[ZM-1](phase117-ZM1-registration.md) leaves a lattice unit to choose.
Even discrete charges do not fix the continuous product ts Q_i Q_j
in [E6](phase129-candidates.md). At unit K varying this product gives
prime, composite or infinite order. The exchange sign or the distinct
[SU(2) level-two channel proposal](phase119-SU22-channel-spectrum.md)
would require an independent identification with this class readout.
The fixed-span obstruction in [Phase 131](phase131-flow.md) supplies
no such period. These observations concern the audited mechanisms.

The [Selberg product](https://arxiv.org/pdf/0801.2127#page=28) uses
primitive closed geodesics as factors. Expanding log(1-x) as the negative
sum of x^m/m in the convergence region gives every positive repetition
index m. The word w_6 enters as a primitive orbit despite divisible
homology. This explains why the Euler product alone does not select
integer primes for visibility. It does not exclude a further spectral
constraint.

The remaining test is to derive the allowed measurements from the
existing state and observable algebra. In particular, can the observer
measure both a phase and its integer powers? If all postprocessing is
allowed, coarser outputs exist whenever N is composite. A law requiring
only minimal nontrivial outputs would need a physical justification.

## Reproduction

Run from the repository root with NumPy and SciPy, using normal Python
assertions. The longer enumeration inherits Phase 125 floating tolerances.

    python -B scripts/phase132_visibility.py --extend --out data/phase132.csv

[Code](../scripts/phase132_visibility.py) and [165 comparisons](../data/phase132.csv).
