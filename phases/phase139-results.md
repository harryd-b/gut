# Phase 139 | A fixed observer can read an imposed step

23 December 2026. Proposed results, unrefereed.
[Registration](phase139-registration.md) | [Observer](phase139-observer.md) |
[Automatic transport](phase139-trigger.md) | [Data](../data/phase139.csv)

A common angular measurement separates the marked elements in the known
surface model, provided the source applies its step to the uniform
ledger. An observer who only receives the identical local preparations
of Phase 138 cannot do this. In fact an exact common device producing
paired records would require perfectly distinguishable input states.
Whether actual full preparations meet that condition remains open.

## Reproduction

From the repository root with NumPy, SciPy and mpmath, assertions enabled

    python -B scripts/phase139_readout.py --out data/phase139.csv

Six words per shape on 13 Phase 126 octagons give 78 cases. The
[script](../scripts/phase139_readout.py) uses the Phase 134 trace
length as reference. It normalizes the double-precision generator
matrices before 90-digit arithmetic. Extra precision stabilizes the
simulation, without improving the underlying polygon accuracy.

Each three-pair decoder receives coordinates alone, from one seeded
random triple per case. Each two-batch decoder receives analytic
means obtained by applying the maps at zero. That second check is
an algebraic consistency test, with no finite-sample estimation.
Across both checks on the original, inverse, square and conjugated
maps, the largest absolute length discrepancy was 3.92e-14 or less.
The square target was twice the reference. The marked reversal pair
had equal lengths but output means separated by 0.668 to 0.870 in
the chosen frame. Surface symmetry can still relate these examples
as discussed in [Phase 138](phase138-geometry.md).

## Resolution stress test

Both angles of every pair were rounded to the nearest of 2^b equally
spaced directions on the original maps. A collision means a triple
lost distinctness. The 0.01 reporting threshold is descriptive.

| Bits per angle | Collisions | Other invalid | Absolute error <= 0.01 | Larger error |
|---:|---:|---:|---:|---:|
| 16 | 63 | 0 | 12 | 3 |
| 24 | 37 | 0 | 18 | 23 |
| 32 | 13 | 0 | 52 | 13 |
| 48 | 0 | 0 | 77 | 1 |

Strong contractions can send three different inputs into the same
output bin. These counts concern one minimal estimator and one set of
triples. They do not bound performance with additional records.

## Consequence for selection

The simulation supplies the step externally. A selection principle
would have to explain which step occurs and why it is primitive.
Even the most accurate reconstruction leaves both questions open.
The next comparison should use the accessible states before any
carrier-specific action and apply the probability-gap test in the
[transport argument](phase139-trigger.md).
