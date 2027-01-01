# Phase 144 | Is preservation of the power history compulsory?

23 December 2026. Unrefereed. [Plan](phase144-plan.md) |
[Operations](phase144-audit.md) | [Derivation](phase144-criterion.md) |
[Free transport](phase144-return.md) | [Summary](../data/phase144/summary.csv)

## Decision

**Compulsory protection has not been established.** At fixed signed
periods it suffices to preserve the entire geodesic autocorrelation
curve. The full path-integral variance curve carries the same information.
The registered boundary operations do not yet define the admissible
changes of the surface preparation. We can reject several weaker
constraints as sufficient explanations without claiming a physical
process that changes a particle's identity.

| Constraint on preparation changes | Result in the marked closed-form model |
|---|---|
| Signed periods, norm, initial angular powers and asymptotic variance slope together | Insufficient. An arc mixing unequal levels preserves all four. |
| Also fix the mean scalar eigenvalue weighted by exact-signal powers | Still insufficient for a middle level. A pure lowest level cannot mix upward under this rule. |
| Fix the first and second moments for a single initially occupied level | Sufficient to stay in that level by zero spectral variance. Its sign is separated only for a simple real level. |
| Preserve every autocorrelation, or use an isometry commuting with transport, at fixed periods | Sufficient. No requirement imposing either on every physical operation has been identified. |
| Charge, E1 erasure, E4 dressing and modular evolution | The surface action needed to test them is unspecified. A fixed E1 number is insensitive to the tested potential at fixed charge and step. |

An extra consequence of mixing is that the freely transported nonzero
signal cannot again be a one-form evaluation at positive distance.
This applies to both signs. The free clock alone cannot populate a
different preparation in this comparison. The first missing physical
input is an explicit action of the allowed interventions on the
surface fields, with a reason to preserve the autocorrelation or a
weaker protecting constraint. Declaring the whole record conserved
would assume the desired result. The half-turn and overall sign still
exchange the tested endpoints as in [143](phase143-results.md).

## Numerical decisions

![Correlation differences and resolution](../data/phase144/correlations.png)

The plotted values compare the midpoint of a continuous preparation
path with its starting state. Both end states have equal power histories.
The graph uses the first harmonic basis form. Error bars are empirical
resolution checks. The right panel has a different vertical scale.

| Surface | Largest absolute C change on lowest-to-highest arc | Largest absolute C change on middle reversal with fixed mean | Largest scaled V change on that reversal |
|---|---:|---:|---:|
| O, Bolza | 0.000042, unresolved | No three distinct levels in triplet | Inapplicable |
| A+20 | 0.066285 | 0.003043, unresolved | 0.000528, unresolved |
| B-20 | 0.123833 | 0.016547 | 0.002947, unresolved |

All three triplet planes showed resolved correlation changes on the
deformed surfaces. None did on Bolza. The strongest constrained B-20
change was at distance 3. Direct and radial changes there were about
-0.016547 and -0.016548, with e about 0.000165. The normalized variance
screen missed this signal. This is compatible with the exact equivalence
of the full curves because integration smooths short-distance changes
and the screens have finite precision. The B-20 path transfers the
middle weight to approximately 44.8% lowest and 55.2% highest at
midpoint while holding its mean fixed. This is a geometric test
quantity. No physical energy interpretation was used.

## Audit trail

* Sampled four harmonic forms, three triplet planes, a straight-line
  norm-loss control and, on both deformations, the constrained reversal.
  Each path has 13 positions and six distances. The straight control
  loses half the full mean square at midpoint. Worst sign-endpoint
  correlation or scaled variance difference was below 1e-12.
* Paths 12, 13 and 23 rotate between ranked gradients. For all paths
  j is the angle index in units of pi/12, H the basis index. The
  first_moment column omits the common factor 1/2 of the mixed signal.
  It is an unnormalized moment on the line. Harmonic and gradient
  cross terms were sampled separately for C. The analytic orthogonality
  result supplies the zero mixed term for V. The scalar potential
  differences use the folded endpoints. The harmonic part of V uses
  the Phase 142 formula. The radial variance uses 32-point Gauss
  quadrature, compared with 16 points and the radial endpoint identity.
* The velocity flip was checked by alternating the angular powers
  at half-distance, including the mean and Nyquist contribution.
  A passive rotation was checked by rephasing the Fourier coefficients.
  Signs were aligned across meshes, with orthogonal alignment within
  the computed Bolza doublet. Bolza splitting on the mesh is a
  discretization effect. No eigenvalue simplicity is proved numerically.
* The solver and tolerances were frozen at 4f96b64 before B-20. The
  depth 6 comparisons use depths 5 and 6. The extra depth 7 comparisons
  use depths 6 and 7. Both use 512 to 2048 spatial sites at 256 angles,
  with a separate 256 to 512 angular check at 512 sites. V is divided
  by max(1,s^2). The reference mean square is one. The resolution e
  is the largest refinement change across the independent methods,
  including the applicable variance quadrature, floored at 1e-8.
  Method spreads must be below 0.005 and at most 3e for both the
  absolute reading and paired change. A change must also exceed 0.005
  and 5e. The extra depth tests were retained even when inconclusive.
* Six of 17,472 test rows failed the initial agreement gate, all depth 7
  B-20 correlations at distance four. The absolute method spread
  exceeded three times its estimated resolution. All six passed a
  [separate refinement](../data/phase144/B-20_refined.csv) from 2048
  to 8192 starting sites at 256 angles, with absolute spreads below
  0.000113. That check uses antipodal angles directly for the flip
  and only the spatial change for its 3e test. The original failures
  stay flagged and excluded from resolved counts. No headline peak
  depends on those rows. This diagnostic is not a statistical interval.

## Reproduction

Run in PowerShell with NumPy, SciPy and Matplotlib, assertions enabled.
Use a fresh cache, or reuse the recorded Phase 141 solver outputs.

    $env:OPENBLAS_NUM_THREADS="1"
    $env:OMP_NUM_THREADS="1"
    python -B scripts/phase141_solve.py ../cache141 567 O A+20 B-20
    python -B scripts/phase144_sample.py ../cache141 ../cache144 O A+20 B-20
    python -B scripts/phase144_sample.py ../cache141 ../cache144 O A+20 B-20 --refine
    python -B scripts/phase144_test.py ../cache141 ../cache144 data/phase144 O A+20 B-20
    python -B scripts/phase144_recheck.py ../cache141 ../cache144 data/phase144
    python -B scripts/phase144_report.py data/phase144

The primary summary reports the original six flags. The separate
refinement table records their dispositions. The raw matrices in
the cache can be regenerated by the sampling commands. Separate clean
checkouts using the independently regenerated Phase 141 cache reproduced
all eight CSV files and the figure byte for byte.
