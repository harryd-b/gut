# Phase 145 | What a harmonic correlation can measure

23 December 2026. Unrefereed. [Plan](phase145-plan.md) · [Audit](phase145-audit.md) · [Derivation](phase145-spectra.md) · [Data](../data/phase145)

A standard vacuum current on opposite half-lines reproduces the harmonic
two-point curve exactly. Its Gaussian statistics fail a stronger test on
all three surfaces. The first missing input is a physical rule specifying
which two records the geometric preparation creates and what sets their
clocks. The existing erasure protocol removes the independent second
current. No reading below reaches the plan's “derived” category.

## Decision table

| Reading of C(s) = sech²(s/2) | Decision | Reason |
|---|---|---|
| Zero-temperature Euclidean autocorrelation of one Hermitian probe | Excluded | Reflection determinant −0.0203791061 at positive times 0.25 and 0.5. Strict log concavity gives the obstruction at any scale. |
| Ordered vacuum autocorrelation in positive-energy time | Excluded | Half the spectral weight is at negative frequency. Ordinary positive type holds. |
| Ordered thermal autocorrelation at finite positive inverse temperature | Excluded | Even density violates diagonal detailed balance. |
| Symmetrized real-time autocorrelation | Compatible | Multiple ordered spectra and commutators fit. |
| Oriented opposite-region vacuum currents in common dilation time | Compatible with extra inputs | Positive spectral matrix, correct commutator and finite-probe agreement. Requires the pair, state and clock assignment. |
| Geometric reading has the distribution of a linear Gaussian current | Excluded for tested preparations | Fourth moments disagree, including after smearing. |

![Spectral densities in signed dilation frequency](../data/phase145/spectra.png)

## What could be measured

Use the vacuum of the chiral U(1) current with the normalization in
[the derivation](phase145-spectra.md). Compare signed readings on the
positive and negative half-lines, R and L. The left pullback includes
the negative Jacobian. Compare two records after acquisition. A single
observer confined to R has no independent L readout in this protocol.
The separation is the difference of log coordinates u and v, or the
sum of future clock readings if the left clock runs oppositely. The
[accelerated-coordinate comparison](https://arxiv.org/abs/gr-qc/9502024)
starts with spacetime already supplied. Here one unit means a factor
of e in the magnitude of the line coordinate. No conversion to seconds
has been established.

With unit-integral bumps of half-width 1 in these coordinates, the
withheld [responses](../data/phase145/detector_hold.csv) give

| Separation | Ordered RR | Oriented RL |
|---|---|---|
| 0 | 0.467855755 | 0.037008468 |
| 1 | −0.063960823 − 0.264065012 i | 0.030346332 |

Thus RL(1)/RL(0) = **0.81998348**. A stronger companion prediction
is RR(0)/RL(0) = **12.64185688** for equal calibrated gains. This
second ratio needs the same-side quantum completion. Two identical
copies of the same classical reading would give 1 at coincidence.
The ordinary vacuum current already predicts both quoted ratios.
An independently calibrated mismatch beyond measurement and numerical
uncertainty would exclude this specific assignment, assuming the stated
state, smearing, polarity and clock. Agreement cannot distinguish the
geometry from the current model. No laboratory data were used.

We froze conventions and code at 4c39b8b before testing width 1 and
B-20. All 168 final comparisons passed, including exchanges. Reversing
the order conjugates RR and preserves RL. The largest scaled method
difference was 2.76e-14 or less and the largest final change was below
7.67e-15. These compare independent calculations of one assumed model.
They supply no independent map from the geometric signal to a detector.

## Can this assignment describe the field itself?

For each preparation take the directional reading over starting frames,
smear along the geodesic when indicated, divide by its own RMS and
average the fourth power. A single nondegenerate linear Gaussian
reading gives 3. The sharp geometric average before normalization
is the area mean of 3|alpha|⁴/8. Sharp geometric values are controls
only, since a sharp same-side current has divergent variance.

| Surface | First harmonic, sharp | First harmonic, width 1 |
|---|---:|---:|
| Bolza O | 2.00242 | 2.00402 |
| A+20 | 1.97068 | 1.97285 |
| B-20, withheld | 1.94324 | 1.94608 |

All 48 harmonic cases (36 smeared) lie between 1.9199 and 2.0580.
All clear the registered discrepancy threshold. More generally a
bounded reading on compact phase space remains bounded after finite
smearing, so it cannot reproduce every moment of a Gaussian of positive
variance. This argument leaves the opposite-region two-point identity
intact. It does not exclude nonlinear quantum observables.

The [moment table](../data/phase145/moments.csv) uses indices 0–3 for
harmonics H, 4–6 for gradients D, and 7+3i+j for (H_i+D_j)/sqrt(2)
with zero-based i,j within each family. Of 228 marginal checks, 227
differ from 3 by the registered rule. The exception is A+20 index 10
at width 0.5 (2.99873). For distinct basic readings the real Gaussian
comparison is 1+2 cov², applicable to classical or fully symmetrized
moments. Of 252 pairs, 247 differ. The unresolved pairs are A+20
(2,5) at width 1 and B-20 (0,5) at all widths. These are threshold
decisions on related quantities, without an independence assumption.

On O the harmonic pairs (0,1) and (2,3) and gradient pair (4,5)
are tied at the displayed precision for sharp and width 1 readings.
Keep them tied. We align signs and the O gradient doublet to depth 5.
Individual moments and mixtures depend on the chosen basis. No claim
of a preferred particle basis follows.

Even the two-point assignment fails for the same fixed current applied
to general gradients. Phase 144 gives distinct curvatures at zero.
For example at separation 1 the [O control](../data/phase145/O_gradient.csv)
gives 0.78645 for the harmonic, −0.16915 for the first gradient and
0.30865 for their equal-power mixture. These are radial equation
predictions using depth 6 eigenvalues. Holomorphicity explains the
special harmonic shape geometrically. We lack a physical selection
rule that would couple just this sector to the proposed pair.

## Numerical checks and reproduction

* The Fourier calculation folds the even integral at 50 and 90 digits.
  Cutting at T = 106 and 192 costs at most 4 exp(−T)/pi in density.
  On sizes 2 through 6 every reflection matrix has a negative eigenvalue.
  Ordinary matrices and exponential controls pass within the precision
  screen in [gram.csv](../data/phase145/gram.csv).
* For overlapping probes the direct finite-part integral uses the
  product of differences of the two test functions divided by
  4 sinh²((u−v)/2), integrated with factor 1/(4 pi). The diagonal
  limit is f'g'. Exterior tails on [l,r] use 1/expm1(u−l) plus
  1/expm1(r−u). Add the opposite-boundary term integral fg/(2 pi)
  and the imaginary contact term i integral fg'/2.
* The frequency method uses step 16/n, real FFTs of length 16n²
  and cutoff 3600. For the normalized bump b, integration by parts
  gives |bhat(k)| ≤ B/|k|¹² with B = 8·12!·2¹²·(36/e)¹².
  Indeed at distance d from the nearer endpoint use a Cauchy circle
  of radius d/2. Partial fractions give Re(1/(1−z²)) ≥ 1/(3d)
  there, and the normalization integral exceeds 1/4. Maximize
  d^−12 exp(−1/(3d)) and integrate over length 2. Beyond cutoff
  the two signed densities sum to less than the positive frequency
  for each response. Widths at least 1/4 therefore bound the continuous
  tail by 16 B²/(22·900²²) < 1.55e-12. This excludes discretization
  error from the bound. Orders 64, 128 and 256 check convergence with
  method and refinement limits 1e-7 and 1e-8 scaled by max(1,|direct|).
  Earlier rows remain in the data, including the first with no prior step.
* Mesh depths 5–7, 512/2048 area sites, 32/64 time subdivisions per
  unit and 16/32 full-circle equivalent directions test field stability.
  We use velocity reversal for even moments. Require a residual above
  both 0.01 and five times the largest individual refinement change in
  magnitude at depth 7. These are empirical error checks.

Run from the repository root in PowerShell with the Phase 141 environment.

```powershell
$env:OPENBLAS_NUM_THREADS="1"
$env:OMP_NUM_THREADS="1"
python -B scripts/phase141_solve.py ../cache141 567 O A+20 B-20
python -B scripts/phase145_spectrum.py data/phase145
python -B scripts/phase145_detector.py data/phase145 dev
python -B scripts/phase145_fields.py ../cache141 data/phase145 dev O A+20
python -B scripts/phase145_detector.py data/phase145 hold
python -B scripts/phase145_fields.py ../cache141 data/phase145 width O A+20
python -B scripts/phase145_fields.py ../cache141 data/phase145 rep B-20
python -B scripts/phase145_report.py data/phase145
```

A clean detached checkout of 4c39b8b with a separately regenerated
Phase 141 cache reproduced all 14 output files byte for byte on this host.

## Stopping point

The next decisive test is to derive a pair of separately accessible
observables and a common clock from an existing preparation before
using the curve. Ask whether that rule independently fixes the two
variances and the covariance. An unfixed gain, clock or partner leaves
the identification underdetermined. [134](phase134-bridge.md) and
[137](phase137-results.md) still require physical translations,
momentum, locality and positive physical energy before inferring
four-dimensional propagation or a mass. A dilation spectrum alone
supplies none of these.
