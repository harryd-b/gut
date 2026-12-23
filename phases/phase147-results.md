# Phase 147 | Which part of the mean comes from geometry?

Unrefereed. [Plan](phase147-plan.md) · [Proof and audit](phase147-audit.md) ·
[Frozen control](phase147-freeze.md) · [Summary](../data/phase147/summary.csv)

**Decision.** Charge, a common carrier step, its E1 rate and one
detector mean leave a second mean undetermined in the smooth profile
class. The detector distinguishes chosen boundary profiles. The
audited rules do not determine which profile an arrangement prepares.
A species interpretation would also have to explain why an allowed
local dressing cannot imitate the difference.

## Two equal-charge profiles

Keep the central half of the unit rise fixed and divide the rest
between left and right in proportions 3:1 or 1:3. Both are smooth,
monotone rises. The compensating fall stays fixed. The same three
probes see identical predictions in two separate comparisons. The
charged interval has E1 = L/(2 pi) for both profiles at step L.
The locally created compensated pair has net E1 zero for both.
No physical operation taking one species to another is asserted.

| Probe (centre, half-width) | Left heavy | Right heavy | Vacuum SD |
|---|---:|---:|---:|
| 0 (0, 0.25) | 1.622053 | 1.622053 | 2.70000 |
| 1 (0.5, 0.5) | 0.188721 | 0.561204 | 1.35366 |
| 2 (−0.375, 0.75), withheld | 0.806750 | 0.532389 | 0.90646 |

The reversal at probe 2 was predicted before the fresh run at 8dde80a.
The zero-source readings vanish and polarity reversal negates the
symmetric control. Differences exceed both numerical screens at probes
1 and 2. Noise is much larger than the numerical error. With independent
trials of each profile, known vacuum variance V and no other noise,
ceil(50 V / difference²) trials per profile give an expected separation
of five standard errors. This gives 661 at probe 1 and 546 at probe 2.
These counts compare the designed extremes. They do not cover detection
power, apparatus errors or arbitrary surface preparations.

A flat probe covering just the entire rise would give exactly 1.
More generally, on the variable part of the rise, only probes in the
linear span of the constant and the calibration probe are fixed by
those two constraints. This result is independent of the trial encoding.

## Marked and random frames

For the conditional surface experiment we supplied the weight parameter
k=tanh(F) and an emission frame. Neither is derived. We tested O, A+20
and B−20 with four harmonic readings, three gradients and twelve
equal-power mixtures per surface, using the [145 indices](phase145-results.md).
All 57 marked readings differ from their symmetric baselines at each
of probes 1 and 2 under the numerical screen. This counts contrasts
against a baseline, not 57 mutually identifiable arrangements.

| B−20 preparation at probe 2 | Marked | Reversed frame | Uniform mean | Added variance |
|---|---:|---:|---:|---:|
| First harmonic | 0.562555 | 0.776585 | 0.669570 | 0.008420 |
| First gradient | 0.559060 | 0.780080 | 0.669570 | 0.007727 |
| Equal-power mixture of both | 0.544741 | 0.794399 | 0.669570 | 0.008251 |

The uniform mean is identical for every preparation because reversing
the velocity changes the sign of k. The common contribution of the
unit rise remains. The random displacement adds a variance of
0.00682–0.00872 at probe 2, around 0.83–1.06% of its vacuum variance.
For example, the B−20 harmonic versus gradient variance gap exceeds
ten times the sum of their refinement estimates. This is a calculation
of a classical mixture of displacements. The intrinsic fluctuations
of each fixed coherent state still agree with [146](phase146-results.md).

## What could actually distinguish the hypotheses?

All three conditional means have the form A_i+B_i k. Even perfect
measurements therefore recover at most one scalar here. In this
particular model a new test independent of the choice of odd k is

    (M2 − A2) = (−0.1371806043 / 0.1862413376) (M1 − A1).

For fluctuating k the added variances must be in the squared slope
ratio for identically sampled ensembles. Independent batches suffice.
A violation rejects this one-parameter family. Agreement cannot select
tanh or a geometric origin. For instance k=0 for all frames preserves
charge, E1 and the calibration reading while removing all added variance.

The next useful question is whether any observable sensitive to
arrangement survives the actual permitted local dressings. Derive
the admissible operations first. If arbitrary smooth interior
redistributions are allowed, the proof above leaves only integrated
charge in that region in the absence of a calibration constraint.
Any stronger protection needs an independent restriction.

## Reproduction

From the repository root with the Phase 141 Python environment

```powershell
$env:OPENBLAS_NUM_THREADS="1"
$env:OMP_NUM_THREADS="1"
python -B scripts/phase141_solve.py ../cache141 567 O A+20 B-20
python -B scripts/phase147_means.py dev ../cache141 data/phase147
python -B scripts/phase147_means.py fresh ../cache141 data/phase147
python -B scripts/phase147_report.py data/phase147
```

All orders are in [development](../data/phase147/dev_probes.csv) and
[fresh](../data/phase147/fresh_probes.csv) tables. At order 256 the
maximum scaled integration-by-parts gap was below 2.61e−14 and the
last change below 8.55e−15. Field tables retain depths 5–7 and both
area and direction refinements. The error estimates are empirical.
The summary uses the absolute 1e−6 and tenfold refinement thresholds.
A clean detached checkout of 8dde80a using a separately regenerated
Phase 141 cache reproduced the four raw files. The same worktree at
11d3761 reproduced the summary. All five CSVs matched byte for byte.
