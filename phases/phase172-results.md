# Phase 172 | Can we predict the quantum change in lifetime?

[Plan](phase172-plan.md) and [derivation](phase172-derivation.md).
Conditional, unrefereed. In the radial quantum approximation of
[171](phase171-results.md), stiffness and electric charge cannot
absorb all the short-distance dependence. The missing contribution
changes both equilibrium and the wave potential. There is no
regulator-independent prediction here for a longer or shorter lifetime.

## What the calculation isolates

Increase the size of the same unit winding by a factor s. At fixed
reference units the two classical energies scale as s and 1/s.
The leading quantum dependence on the logarithm of inverse mesh
spacing has coefficient

    L(s) = -1.868735/s + 3.245030/s^3.

The inverse cube is independent of both existing terms. Even after
using their coefficients to match energy and its first size derivative
at the original size, the remaining curvature per unit log change is
25.96024. This is a sensitivity coefficient in the model's energy
units. Its sign alone does not establish physical stiffening. The
[bulk integrals](../data/phase172/bulk.csv) and a separate analytic
profile both give a nonzero inverse-cube term.

## Direct numerical test

Combine the calculated energies at 80%, 100% and 125% size with
weights 1, -2.05, 1. Both original terms cancel. The expected slope
of this combination against log inverse spacing is 1.347093.
The table shows wall radius 12. The last two steps extend the
registered grid to check convergence.

| Spacing | Vacuum-subtracted combination | Increment per log unit | After log subtraction at reference 1 |
|---:|---:|---:|---:|
| 0.04 | 2.03848 | | -2.29765 |
| 0.02 | 2.97833 | 1.35591 | -2.29153 |
| 0.01 | 3.91819 | 1.35593 | -2.28541 |
| 0.005 | 4.85526 | 1.35191 | -2.28207 |
| 0.0025 | 5.79057 | 1.34936 | -2.28049 |
| 0.00125 | 6.72502 | 1.34813 | -2.27978 |

[All traces](../data/phase172/trace.csv) were positive in the sense
that each fluctuation operator had a positive lowest eigenvalue.
The finest [contrast](../data/phase172/contrast.csv) slope agrees
within 0.08% at both walls. Doubling the subtraction reference
moves the last value to -1.34604. The difference 0.93373 survives
refinement and must be compensated by a matched coefficient.

## Does the uncertainty reach the propagation barrier?

Yes. [Localized variations](../data/phase172/annuli.csv) and the
[pointwise calculation](../data/phase172/local.csv) show it changes
the operator even away from the origin. With the two matching
conditions above the scaled wave sensitivity averaged over narrow
annuli changes from +309.79 at radius 0.2 to -98.52 at 0.4 and
+30.41 at 0.6. The [finite-difference check](../scripts/phase172_check.py)
includes the associated kinetic normalization. These are derivatives
with respect to an arbitrary subtraction choice, not measured barrier
heights. The old profile is also no longer stationary under these
variations. Reusing it to quote a new outgoing pole would conceal
that ambiguity. The classical [168](phase168-results.md) result stands
within its original scope.

## Can the information framework select a physical resolution?

| Prior result | What it supplies | Missing step |
|---|---|---|
| [131](phase131-results.md), [132](phase132-results.md), [133](phase133-results.md) | Arbitrarily many neutral pairs and conditional minimal additive readouts | No minimum spatial support or fixed elementary resource |
| [135](phase135-clock.md) | Conditional erasure per step and common time conversion | No highest admissible wave number |
| [150](phase150-results.md) | Rapid transfer costs rise with decreasing modular delay | No compulsory energy ceiling or identification with radial time |
| [169](phase169-results.md) | Gravity introduces a Planck scale | No rule terminating radial fluctuations there or fixing their short-distance dispersion |
| [170](phase170-results.md) | Correlation time changes with region choice | No universal microscopic length |

In the line current, rescale a smooth compact pulse to f(x/a).
Its derivative has the same integrated change on the scaled window.
The half-derivative norm integral |k| times the squared Fourier
amplitude is invariant by changing variables to a k. Its derivative
energy grows as 1/a but remains finite at each positive a. Even
access to such probes is conditional. A discrete outcome count
does not impose a spatial mesh on the equations. A physical
shortest length would also require a rule for dynamics near that
length to set the finite part.

## Decision and next question

One can subtract the radial logarithm. Predicting a lifetime then
requires information beyond the two couplings examined here. This
is a failure of closure in the radial approximation. It does not
count the required operators in the full theory.

The next test is whether the inverse-cube sensitivity survives when
the angular field components and transverse Maxwell fluctuations
are restored before quantum reduction. Compare allowed local terms
on several profiles. For instance the integral of squared degree
density scales as 1/s^3, yet it contains radial derivatives absent
from the B functional here. A matching power alone cannot justify
adding it. Require a full symmetry and coefficient calculation before
claiming a new physical interaction or fitting a lifetime.

## Reproduction

From the repository root with Python, NumPy and SciPy run

```powershell
$env:OPENBLAS_NUM_THREADS='1'
$env:OMP_NUM_THREADS='1'
python -B scripts/phase172.py data/phase172
python -B scripts/phase172_check.py data/phase172
```

The five CSV files reproduced byte for byte in a fresh checkout of
d4a72a3.
