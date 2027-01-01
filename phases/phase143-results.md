# Phase 143 | Phase distinguishes configurations under specific conditions

23 December 2026. Unrefereed. [Plan](phase143-plan.md) |
[Analysis](phase143-analysis.md) | [Connectivity](phase143-paths.md) |
[Summary](../data/phase143/summary.csv)

## Decision

Complete signed periods already determine a harmonic one-form on a
fixed surface. In the larger class of closed forms, adding or subtracting
the same gradient leaves every global angular power unchanged for all
distances. The marked low-mode experiments found local differences,
but their power-matched cubic differences are explained by a symmetry.
A [separate constructed example](phase143-local-witness.md) proves
that even the sign-insensitive phase can differ at matched local
magnitudes over a chosen finite interval. It uses a designed gradient.

| Test | Result | Interpretation |
|---|---|---|
| Harmonic forms with identical periods | Identical field | No extra label |
| Global powers of a harmonic form plus or minus a gradient | Identical | Even the full power history misses the gradient sign |
| Fourth moment for the 36 low-mode pairs | Equal within 2.1e-13 | Forced by half-turn and sign |
| Local power-matched cubic differences | 337 readings per cubic statistic | All at two symmetry-fixed sites |
| Local power-matched quartic differences | Zero resolved | No sign-independent separation by this test on this sample |
| Smooth patch construction | Different quartic phases at one site | Finite window, tunable across examples |

## Why the sign matters

On the lifted centre and identified midpoint the half-turn fixes the
base position and rotates the direction by pi. For the chosen even
potentials it relates the two profiles by this shift and an overall
minus sign. Thus every local angular magnitude matches. Each defined
cubic product flips sign while the quartic is unchanged. The same
isometry exchanges the two inputs globally up to sign. If sign and
isometry are identified, these examples become equivalent. A marked
detector can still measure a sign if it has an independent reference.

The [power-history argument](phase143-paths.md) gives a sharper
conditional distinction. Fixing signed periods and the entire global
angular power history fixes the norm of the scalar potential in
each Laplace eigenspace. At a repeated eigenvalue the gradient can
turn continuously into its negative. At a simple real eigenvalue its
nonzero component cannot switch sign on such a path. This refers
to a fixed marked real field space before quotienting by symmetries.
The field evolution has not been shown to enforce those constraints
on deformations. Preserving periods alone allows a straight path.

The maximum change in any measured power along the three tested
basis-plane rotations with the first harmonic form is below. Inputs
are normalized so total initial power is one.

| Surface | Depth 5, 512 sites | Depth 6, 512 sites | Depth 6, 2048 sites |
|---|---:|---:|---:|
| O | 0.00128 | 0.00170 | 0.00051 |
| A+20 | 0.04569 | 0.04590 | 0.04585 |
| B-20 | 0.09184 | 0.09238 | 0.09225 |

The [141](phase141-results.md) split levels give numerical evidence
for different eigenspaces. They do not prove simplicity. The Bolza
triplet is treated as one subspace. Its specific basis is conventional.

## Resolution and noise

![Quartic phase versus raw strength](../data/phase143/phase.png)

Across 13 inputs the harmonic test retained 520 of 1040 positive-distance
readings for each product. The excluded half fails the amplitude or
resolution screen. The largest drift among retained harmonic readings
was below 0.012 radian. When deterministic perturbations of 1% of
input RMS were added to coefficients, only 71 of 520 usable quartic
readings stayed within 0.05 radian of their unperturbed phase. This
is a sensitivity check, not a probability estimate. In the plot the
blue curve uses distance 0.5 as reference, the orange curve compares
perturbed and unperturbed phases at each distance.

Across three surfaces, four harmonic forms, three gradients, four
sites and five positive distances, each product has 720 paired rows.
B11, B12 and Q retained 694, 693 and 693 respectively. Of those,
670, 669 and 326 showed resolved phase gaps before local power matching.
All 326 quartic differences involved mismatched local powers. A gap
at one distance does not establish sustained separation. Raw complex
products are retained. Ignore phase values where usable is zero.

## Methods and checks

The [sampler](../scripts/phase143_sample.py) and [comparison](../scripts/phase143_compare.py)
were frozen at 88216c7 before B-20. The harmonic-only rows reuse the
same field on both sides to check drift. Mixed rows use unit-RMS
constituents combined with coefficients of magnitude 1/sqrt(2).
We aligned gradient signs between meshes and used an orthogonal
alignment for the entire regular triplet. Sites 0 and 1 are centre
and midpoint, 2 and 3 are interior. Reflection, rotation and a
synthetic shifted phase were checked algebraically. Local checks
use modes 0 through 8 plus total remaining power, not every higher
coefficient individually. Raw coefficient uncertainty uses the largest
difference from the finest readout among the mesh and angular controls.
Drift uses all retained positive distances for that site and product.
The perturbation replaces each positive coefficient by adding a fixed
complex offset, with opposite signs in the two copies.

The global tables include the mean (0), angular modes 1 through 8 and
tail (9). They use 512 and 2048 area-weighted sites, with 256 angles
common to both and 512 and 1024 angles on the 512-site grid at depth 6.
Parseval includes Nyquist. The peak deviation of measured total power
from one was 0.00139 or less. All 2160 paired band comparisons passed,
with gaps below 1.5e-13. This cancellation reflects the symmetric
quadrature and fields. It is not the accuracy of individual powers.
Fourth moments use the exact directional average before spatial
quadrature. Path grid labels concatenate mesh depth and spatial level
(3 for 512 sites, 4 for 2048). Only endpoint gaps use the registered
paired screen. Intermediate arc values illustrate changes rather than
a numerical proof of connectivity.

## Reproduction

From the repository root with NumPy, SciPy and Matplotlib, assertions
enabled, using the existing Phase 141 solver or a fresh cache

    $env:OPENBLAS_NUM_THREADS="1"
    $env:OMP_NUM_THREADS="1"
    python -B scripts/phase141_solve.py ../cache141 56 O A+20 B-20
    python -B scripts/phase143_sample.py ../cache141 ../cache143 all
    python -B scripts/phase143_compare.py ../cache143 data/phase143 all
    python -B scripts/phase143_report.py data/phase143

Independent checkouts using the separately regenerated Phase 141
cache reproduced all 20 CSVs and the figure byte for byte. The
constructions and inverse argument are analytic and await review.
E7 provides period information only with the [existing access assumptions](phase124-access.md).
The full angular movie, nonlinear moment and marked phase readings
are additional observational requirements. None supplies a particle
population rule or a derivation of primes.
