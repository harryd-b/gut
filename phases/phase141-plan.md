# Phase 141 | Which geometric oscillations survive deformation?

23 December 2026. Proposed protocol before computation. Base 201c450.
[Phase 140 result](phase140-results.md) and [direction modes](phase140-directions.md).

## Decision to make

Does one common scalar measurement reveal a repeatable family of rates
as the surface changes? Separate a stable eigenvalue, a stable symmetry
label and a persistent amplitude. Each answers a different question.
The primary target is the lowest positive Bolza triplet and its splitting.
Survey the first 12 positive levels with multiplicity as secondary targets.
All lengths use curvature -1. Rates are per distance, with no time or
particle calibration. No assumption that the 13 examples exhaust moduli.

## A. Validate the scalar solver before comparing shapes

* Use [the existing polygons](../scripts/phase126_shapes.py) and reuse
  [Phase 126 mesh refinement](../scripts/phase126_fem.py). Identify
  opposite edges in reversed order including the vertex cycle. Require
  matching coordinates under the side maps and Euler characteristic -2.
  Use single-valued periodic scalars, zero jumps and **retain** the
  constant degree of freedom removed by the potential solver.
* Assemble stiffness K and consistent area mass M on intrinsic comparison
  triangles, with the same quotient projection on both. Solve K u =
  lambda M u with sparse shift-invert at a small negative shift. Test
  depths 4, 5 and 6. Repeat the fine solve with row-sum lumped mass.
  Retain at least four extra levels and expand through any edge cluster.
* Require positive mass, one zero within 1e-8, no negative eigenvalue
  below -1e-8, mass orthonormality and scaled residuals below 1e-8
  (divide residual norm by ||Ku|| + (1+|lambda|)||Mu||). Require area
  approaching 4 pi within 0.5% on the fine mesh. Do not rescale to fit.
* On O require exactly three positive levels within 0.5% of 3.83888726,
  with decreasing maximum error on refinement. Benchmark against
  [Strohmaier and Uski, section 5](https://arxiv.org/pdf/1110.2150#page=26)
  and [Strohmaier's account of multiplicity](https://eprints.whiterose.ac.uk/118148/1/summer-school-15.pdf#page=22).
  If this fails, inspect the gluing, solver and mesh before interpreting
  any splitting. Keep the failed runs. Try depth 7 on unresolved cases.

## B. Measure change without confusing crossings with identity

Run O and A,B at signed offsets 2, 8 and 20 percent. Use A to develop
the analysis and reserve B for replication without retuning. These
are deterministic perturbations, not independent observations.

1. Report sorted spectra. For each rank use the larger of the last
   refinement change and the fine mass-scheme discrepancy as an
   empirical resolution e, floored at 1e-8. Flag nonconverging ranks.
   Treat overlapping lambda +/- 3e bands as unresolved clusters.
   These are sensitivity checks, not confidence intervals or proofs.
2. Track clusters along each signed path using common mesh labels
   and principal angles in a shared reference mass metric after
   orthonormalization. Check the half-turn permutation commutes with
   K and M. Split by even and odd parity where verified. Compare
   subspaces across degeneracies. If assignment depends on the mesh
   or marking, report only cluster bounds and sorted levels.
3. For the initial triplet report centroid, width, multiplicity and
   individual departures separately. A fixed centroid can hide a
   split. A candidate common level needs a matched branch with
   intersecting bands across all shapes and relative resolutions
   below 0.2% everywhere. Disjoint bands indicate resolved variation.
   Otherwise mark unresolved. An exact invariant requires an argument
   independent of numerics. Do not infer particle families from counts.
4. Transform band endpoints using b=sqrt(lambda-1/4) only above
   threshold. Flag bands touching 1/4. If all positive levels exceed
   threshold, report that this sample does not test a transition.

## C. Test the signal independently of the spectrum formula

On O, A+20 and B-20 use the first three positive eigenfunctions and
the constant. In each case propagate geodesic rays in the disk from
fixed mesh sites (centre, a side midpoint and two interior radial
midpoints on different rays). Fold endpoints through the side maps,
interpolate the periodic fields, and average initially uniform angles.
Check seam agreement and constant preservation. Compare with f(x) A(s)
from the Phase 140 radial ODE using the computed eigenvalue. No fitted
phase, frequency or amplitude. Use s=0,0.25,...,4 with 256, 512 and
1024 directions, doubling again if needed. Include paths wrapping the
surface. Use absolute errors divided by the field's surface RMS to
avoid dividing by nodes. At degeneracy compare the vector of errors
in the cluster using its Euclidean norm divided by the combined RMS.
Require peak normalized discrepancy below 1% and last angular change
below 0.2%. Check spatial refinement separately. A failed check blocks
the signal claim. The finite window tests the predicted curve, not an
asymptotic frequency estimate from a handful of cycles.

## D. Test protection at the level of the observable

Phase 140 already proves decay for every positive scalar eigenvalue.
Extend to zero-mean square-integrable superpositions by finite spectral
truncation and uniform contraction of directional averaging (Jensen
and invariance of geodesic volume). State explicitly which norm decays.
Compare this with preservation of full directional norm by transport.
A conserved norm, a parity label or a degenerate frequency alone cannot
protect a visible oscillation. If only the constant survives, close
this route for persistent scalar averages. Investigate a directional
observable only if independently motivated by the existing framework.

## Deliverables and stopping rule

Commit solver and benchmark checks, spectra and tracking tables, then
the direct propagation test and interpretation separately. Include
reproduction commands, raw failures and a plot showing splitting and
resolution bands. Reproduce from a clean checkout. End with a verdict
on each of spectral stability, symmetry, and persistence. Leave the
field type, time conversion and particle assignment open unless an
independent construction supplies them.
