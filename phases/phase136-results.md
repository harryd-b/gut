# Phase 136 - Can the lowest excitation distinguish the carriers?

23 December 2026 | Unrefereed | [Registered tests](phase136-registration.md) |
[Derivation](phase136-derivation.md) | [Code](../scripts/phase136_modes.py)

**Decision.** No carrier-dependent physical mass gap follows from the
tested inputs. Length has a positive transverse Hessian. The actual
geodesic flow has exponential separation. Two proposed vibration laws
both require extra physics and their lowest frequencies fail strict
length ordering for different reasons.

## What the registered test found

[52 results](../data/phase136.csv) use the same four words on each of
the thirteen Phase 134 geometries, in curvature units. Charges are
held fixed. The numbers below are dimensionless within each column.
The two dynamics are separate trials with their own overall unit set
to one. No physical energy calibration is inferred.

| Regular length | Lowest local frequency | First nonconstant local frequency | Lowest current frequency | Current mode |
|---:|---:|---:|---:|---:|
| 3.05714 | 1 | 2.28562 | 2.54181 | 1 |
| 10.79002 | 1 | 1.15719 | 2.02327 | 2 |
| 17.04190 | 1 | 1.06580 | 2.01017 | 3 |
| 23.16243 | 1 | 1.03614 | 2.00667 | 4 |

Under local inertia the constant normal mode is a genuine displacement
of the loop. Its restoring cost and inertia grow together. The first
nonconstant mode distinguishes lengths, but selecting it as the
fundamental excitation would require a physical rule that removes or
decouples the constant mode. Independent boundary oscillator weight
spacing also remains one in its own units.

With the boundary current pairing transplanted to mean-zero normal
profiles, 12 of 13 four-word samples showed strict decrease. B-20
already reversed from 2.00002136 to 2.00038969 at words 3 and 4.
The current form has constants in its kernel, while the length Hessian
charges them. A restriction to zero mean was introduced explicitly for
this trial. It is not a consequence of E1 or charge conservation.

## Follow-up after seeing the exception

Extend each sample to 60 words, 780 word/shape combinations including
the initial 52. This is exploratory. Use a^k b a^(1-k) b^-1 for k=1..60.
All abelianize to a, proving primitivity. Their computed lengths strictly
increase on each shape. Check lengths from direct matrix products against
an independent trace calculation using the same polygon inputs. In the
eigenbasis of a put u=L(a)/2 and B equal to the product of the two
off-diagonal entries of b. Conjugating the diameter matrices gives
B=|z_b|^2 sin^2(arg z_b - arg z_a). The half-trace of the word is

    (1+B) cosh u - B cosh((2k-1)u).

Lengths from the two formulas agreed to absolute tolerance 1e-10.
Every shape had an initial decrease and then an increase exceeding
1e-10. The [first increases](../data/phase136-reversals.csv) ended
between indices 4 and 51. For the regular octagon the minimum rose
from 2.0000001845 at index 30 to 2.0000017216 at 31. This falsifies
strict monotonicity for this trial even on a single fixed surface.
No statistical independence is claimed for these constructed examples.

The cause is mode selection. For wave number p = 2 pi n/L the current
frequency p + 1/p is minimized at p=1 in the continuum. The nearest
allowed modes change as L increases. The excess above 2 is exactly
(p-1)^2/p. Choosing the nearest integer to L/(2 pi) bounds the minimum
excess by O(1/L^2) for large L, even when it rises locally.

**A more general restriction.** For a continuous, length-independent
dispersion F(p) bounded below on p>0, suppose every positive integer
mode is allowed and the proposed gap is inf_n F(2 pi n/L). That gap
tends to inf over p>0 of F(p) as L tends to infinity. For any fixed
positive p choose n nearest Lp/(2 pi), then apply continuity and take
the infimum over p. The reverse inequality holds at every L. Thus a
strictly increasing lowest gap on an unbounded carrier family is
impossible under these assumptions. A universal zero mode can only
replace this limit by the lesser of the two values. A decreasing law
remains possible. This argument says nothing about a whole carrier's
rest energy added to the energy of a vibration.

## Numerical and spectral checks

* Direct finite differences of displaced lengths for Fourier indices
  0,1,2 gave maximum relative error 9.73e-5 at amplitude 0.005. A
  128-site periodic matrix separately reproduced the lowest eigenvalue
  and first doublet within the registered script tolerances.
* For each length and repetitions 1,2,3, a fourth-order evolution of
  the Jacobi matrix checked the unstable trace. The determinant uses
  det P=1 to avoid cancellation. The independently discretized Hessian
  gave a square-root determinant with maximum relative error below
  9e-8 after extrapolation. This tests 156 orbit/repetition pairs.
* The common factor is 2 sinh(rL/2). Its reciprocal times the primitive
  length is the orbital coefficient of the Selberg trace formula.
  This recovers known geometry. It supplies neither a particle per
  primitive orbit nor an identification of a Laplacian with a physical
  Hamiltonian.

Run from the repository root with NumPy and SciPy

    python -B scripts/phase136_modes.py --out data/phase136.csv --reversals data/phase136-reversals.csv

## Where the physical question now stands

The [Phase 106 conjecture](phase106-MASS1-conjecture.md) refers to
rest mass. Vibrating a loop probes differences above a baseline. Adding
an arbitrary carrier-dependent constant to its Hamiltonian leaves
its fluctuation equations and all within-carrier level spacings
unchanged. Thus even a correct vibration spectrum would leave that
rest offset free unless the theory relates the carrier sector to a
common vacuum or identifies the particle itself with a mode of that
vacuum. The latter proposal changes the carrier assignment and needs
its own test.

The next useful test is whether the existing creation and annihilation
operators connect a common vacuum to distinct same-charge carrier
states under one positive generator. Require a nonzero matrix element
and a common zero of energy before extracting gaps. If these ingredients
are absent, record the missing dynamical postulate before fitting any
masses.
