# Phase 240 | Which current does geometry select?

The eight reflected triangulations agree on smooth unit charge. We find
no significant change from the original to its first-axis reflection
on the combined runs. Symmetrizing the current before measuring its
response lowers the first-mode result by 33-34% relative to the mean
of the eight powers. The symmetrized response still changes by a factor
of 21.7 across the matched boxes. These data do not determine alpha.

## Paired response

On each field, use the same target poles for all eight global body
diagonals. Reversing all four axes leaves the same triangulation. Each
three-face sees four distinct diagonals. Compare the mean of the eight
responses with the response of the arithmetic mean current. Each R is
the Phase 238 distinct-pole transverse power divided by lattice momentum
squared. The table gives millionths, with one chain jackknife standard error.

| L | Records retained | Original R | Mean of R | R of mean current | Paired gap |
|---:|---:|---:|---:|---:|---:|
| 6 | 1024/1024 | 0.328 | 0.349 | 0.230 | 0.120 +/- 0.015 |
| 8 | 1024/1024 | 1.726 | 1.755 | 1.179 | 0.577 +/- 0.035 |
| 10 | 980/1024 | 7.434 | 7.551 | 4.979 | 2.571 +/- 0.080 |

Mode two gives gaps of 0.092, 0.623 and 2.682 millionths. At mode one
the first-axis reflection minus the original gives 0.033 +/- 0.035,
-0.033 +/- 0.070 and 0.110 +/- 0.182. Thus picking a reflected diagonal
and changing the way currents are combined are different tests.

For the exact target integrals, write F_i for a transverse Fourier
amplitude and Fbar for its mean over the eight diagonals. The identity

    mean |F_i|^2 - |Fbar|^2 = mean |F_i - Fbar|^2

explains why a decrease is expected. Its measured size quantifies the
variance among implementations, without implying a universal one-third
law. The distinct-pole estimator removes the bias of squaring a noisy
angular mean. Both random streams see the gap on all three lattices.

## Do disjoint faces retain the diagonal anticorrelation?

For squared distance two, two coordinates change by one step. A face
normal to either changed axis shares no vertex with its translated copy.
The other two normals each give shared vertices. These classes enter
with equal weight. For the original current their average reproduces the
Phase 239 shell on every record before the joint conservation cut.

| L | Original, shared | Original, disjoint | Symmetric, shared | Symmetric, disjoint |
|---:|---:|---:|---:|---:|
| 6 | 0.0006 +/- 0.0057 | 0.0056 +/- 0.0053 | -0.0024 +/- 0.0031 | 0.0055 +/- 0.0028 |
| 8 | -0.0457 +/- 0.0072 | -0.0082 +/- 0.0068 | -0.0404 +/- 0.0033 | -0.0042 +/- 0.0047 |
| 10 | -0.2098 +/- 0.0088 | -0.0251 +/- 0.0072 | -0.2010 +/- 0.0060 | -0.0098 +/- 0.0063 |

All entries are correlations in millionths on common support. On L=10,
the original disjoint signal is about 3.5 standard errors below zero.
It remains -0.0224 +/- 0.0067 before the joint cut. The independent
stream alone gives -0.0194 +/- 0.0118 after the cut. Symmetrizing shifts
the paired estimate by +0.0153 +/- 0.0071. The weaker residual is
inconclusive. Changing the normal also changes the tensor projection,
so this split cannot assign the entire difference to shared vertices.
The distance is still only sqrt(2) lattice units. No fixed physical range
follows from it.

## What the framework fixes

[Phase 161](phase161-equations.md) chooses a smooth current by pulling
back the normalized volume form on the unit three-sphere. Within the
class of target three-forms invariant under SO(4), this choice is unique
up to orientation and normalization. Any three-form is a scalar times
the volume form, and transitivity makes an invariant scalar constant.
Requiring integral one fixes the factor 1/(2 pi^2). This fixes winding
units. The action still has a separate coefficient g multiplying A.J.

On this diagonal orbit, reflection symmetry singles out equal weights
among field-independent linear combinations with invariant weights of
sum one. This restriction does not select the whole microscopic rule.
For example, let D be the sum of centered second differences in the
four coordinates. Jbar + c D Jbar is local, commutes with divergence,
and has the same reflection symmetry. On a periodic slice, spatial
differences telescope and temporal second differences of the conserved
total charge vanish. Every c therefore preserves that charge. This
example allows real local fluxes, as does target averaging. It multiplies
a mode by 1 - c k_hat^2 and leaves the leading smooth limit unchanged.
It demonstrates finite-resolution freedom without proving different
continuum limits. No such term was added to the simulations.

[Phase 236](phase236-results.md) isolates the induced response to an
external source. Fixing winding does not supply a bare Maxwell coefficient
or a physical matching condition for the total coupling.

## Controls and reproduction

Both Phase 239 streams replayed with identical observations, original
mode powers and diagonal shells. Each has eight chains of 64 records per
box. The 32- and 64-pair streams are independent of each other and reuse
Phase 239 fields. The original constraint holds throughout. We require
zero divergence for every sampled pair under all eight prescriptions.
This excludes 19 and 25 records on L=10. Combined twist responses on
the retained samples are 72.89, 72.98 and 72.87. This is a comparison
on common fields, not independent resampling of eight vacuum measures.
A separate implementation via explicit axis reflections agrees on rough
fields. Every diagonal recovers both signs on static unit textures.

Run python -B scripts/phase240_summary.py with NumPy to regenerate
data/phase240/results.csv. Run scripts/phase240_check.py with PyTorch
and SciPy for the geometry controls. Run scripts/phase240.py to resample
using the Phase 239 archives and compatible CUDA random streams.

## Next discriminating test

Compare fluxes integrated over the same fraction of each box after
coarse graining. Check whether disagreement between diagonals falls at
a fixed physical scale, while tracking the absolute response separately.
If the fluxes agree but the local coefficient drifts, concentrate on
the microscopic source and Maxwell normalization before pursuing alpha.
