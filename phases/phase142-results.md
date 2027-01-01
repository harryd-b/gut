# Phase 142 | A common response and a limited winding record

23 December 2026. Unrefereed. [Plan](phase142-plan.md) |
[Analysis](phase142-analysis.md) | [Angular follow-up](phase142-angular.md) |
[Summary data](../data/phase142/summary.csv)

## Findings

A harmonic one-form evaluated on a moving unit tangent has a shared
first angular response C(s)=sech^2(s/2) for curvature -1. At distance
four, the amplitude is about 7.07% and the retained squared norm is
about 0.50%. Geodesic transport preserves the full norm. Our follow-up
derives the exact distribution across angular weights. The mean index
grows as cosh(s), reaching 27.3 at distance four. The signal becomes
harder to resolve at fixed angular resolution. These statements apply
to the specified harmonic preparations in the geodesic model.

![Response and variance](../data/phase142/response.png)

The right panel is a prediction from integrating the correlation.
Numerical quadrature checked the integral at 17 distances. We have
not measured an ensemble of open-path variances. Variance measures
spread across trajectories. Its growth does not imply a growing amount
of recoverable information about the initial field.

## What winding distinguishes

On three surfaces we integrated four harmonic forms and three exact
gradients on 11 marked paths each, including a reverse, a repeat,
a separating commutator and the [Phase 138 pairs](phase138-geometry.md).
The regular example gives the following first component of the period
vector. The three other predicted components are zero in these rows.

| Closed path | Length | Predicted | Integrated |
|---|---:|---:|---:|
| a | 3.05714 | 1 | 0.999965 |
| a squared followed by b, inverse a and inverse b | 10.79002 | 1 | 0.999946 |
| separating commutator of a and b | 7.59569 | 0 | below 1e-12 in magnitude |

All periods were integrated along axes from the field, using 1024
and 2048 midpoint samples per return. Words specify the trajectories.
Their exponent sums in the integral basis give the separate reference
values. At depth 7 with 2048 samples the largest absolute period
discrepancies were 0.000166 for harmonic forms and 0.000621 for exact
gradients, below the 0.02 tolerance. Periods are imposed on the basis
construction. This checks transport and reconstruction, without
deriving a new quantization law.

[Phase 124 access](phase124-access.md) explains the E7 limitation.
A complete signed, calibrated intersection record against a known
basis can recover these periods because the pairing is unimodular.
E7 already requires the relevant path and probe data. It does not
automatically pick a loop, announce its closure or store the integral
for an observer. The different lengths sharing one winding vector
rule out that vector as a complete geometric identity. Normalized
angular powers are even less discriminating here because they agree
for every nonzero harmonic form. These mechanisms alone supply no
particle selection rule.

## Numerical audit

The [field reconstruction](../scripts/phase142_field.py) fits gradients
to incident edges in geodesic normal coordinates, rotating all paired
vertex stars into a common frame. Interpolation transports vectors
to the sample point with hyperboloid barycentric weights. Every side
fold transforms both position and tangent. The constant control is
inherited from [141](phase141-results.md), with unit tangent lengths,
inverse folds, direction reversal at zero and paired edge limits
checked in this implementation. The periodic comparison used the
existing Phase 141 triplet. All three gradients were tested, including
the numerically unresolved regular triplet.

* Across 13 inputs and four forms the largest depth 6 first-band error
  was 0.841% of global RMS or less, down from at most 1.72% at depth 5.
  At 1024 directions the largest final angular change was under 0.017%.
  Depth 6 reconstructed Gram matrices agreed with the raw Phase 126
  FEM targets to within 0.018% relative Frobenius error. Seam residuals
  were below 3e-14. Mirrored A offsets are dependent checks.
* The initial exact-gradient spatial check **failed on all three
  surfaces**. Even at depth 7 and 2048 directions the change from
  128 to 512 starting sites was 1.33% to 1.57%, above 0.5%. The
  32-site results had errors above 20%. All rows are retained.
  Following the O development failure we added a separate spatial
  refinement, frozen with the rest of the numerical code in a78d838
  before B-20. The preliminary script prints False on these cases
  because it checks the first ladder only.
* With 512 and 2048 area-weighted sites at 256 directions the spatial
  check passed on all three. Peak changes for O, A+20 and B-20 were
  0.306%, 0.288% and 0.333% respectively. At 2048 sites the worst
  128-to-256 angular change was below 0.079%, and the maximum error
  against the predicted normalized derivative correlation was below
  0.048%. At 512 sites switching from 256 to 2048 directions changed
  the result by less than 0.008%. The most expensive combination of
  2048 sites and 2048 angles was not used. Errors here are absolute
  differences in correlations normalized to one at zero.
* In the separate exploratory [band test](../scripts/phase142_bands.py),
  the worst sum of absolute power-fraction errors over all angular
  indices, including the predicted tail, fell from 0.1933 through
  0.0811 to 0.0253 or less at 128, 512 and 2048 sites. This used 512
  angles at distances 1 through 4. The aggregate error is larger than
  the single-band error. It includes finite angular sampling.

## Reproduction

Separate clean checkouts using the independently regenerated Phase 141
cache reproduced all 26 CSV files and the figure byte for byte.
Use NumPy, SciPy and Matplotlib with assertions enabled. Start from the
repository root. The input cache holds the Phase 141 eigenfunctions.
Use a fresh output directory for comparisons.

    $env:OPENBLAS_NUM_THREADS="1"
    $env:OMP_NUM_THREADS="1"
    python -B scripts/phase141_solve.py ../cache142 567 O A+20 B-20
    python -B scripts/phase142_test.py ../cache142 data/phase142 all
    python -B scripts/phase142_spatial.py ../cache142 data/phase142 O A+20 B-20
    python -B scripts/phase142_bands.py data/phase142
    python -B scripts/phase142_report.py data/phase142

The [report](../scripts/phase142_report.py) checks the combined
tolerances. In the control tables space levels 1 to 4 mean 32, 128,
512 and 2048 sites. Change is zero by convention on the first angular
sample count. Summary columns L1 refer to the angular follow-up.
Rate and distance are geometric. No physical time scale or field
content in four-dimensional spacetime has been derived.
