# Phase 141 | Shared symmetry, shifted rates

23 December 2026. Unrefereed numerical study and conditional argument.
[Protocol](phase141-plan.md) and [scalar response](phase140-results.md).

## What survived deformation?

The lowest positive three-dimensional space stayed even under the
half-turn in all 13 examples. Its three levels separated at every
nonzero sampled deformation, including the smallest. No common positive
level passed the screen across either family. These results distinguish
a shared symmetry label from equality of rates. The imposed central
symmetry is common to the polygons by construction. This is no evidence
for three generations or for protection under arbitrary deformations.

![Ranked scalar levels](../data/phase141_triplet.png)

Depth 7, curvature -1. Width means highest minus lowest in the triplet.
The rates b are sqrt(lambda-1/4) per distance. Digits show numerical
comparisons, not certified precision.

| Shape | First three positive eigenvalues | Mean | Width | Three rates |
|---|---|---:|---:|---|
| O | 3.83914, 3.83914, 3.83928 | 3.83919 | 0.00015 | 1.8945, 1.8945, 1.8945 |
| A+20 | 3.46047, 3.93562, 4.08966 | 3.82858 | 0.62919 | 1.7918, 1.9198, 1.9595 |
| B-20 | 3.23002, 3.93293, 4.50426 | 3.88907 | 1.27423 | 1.7263, 1.9191, 2.0626 |

For instance the A+20 mean changed by under 0.3% while the width
grew to over 16% of the initial mean. The small O width is unresolved.
Opposite A offsets are isometric by reflection. Reversing the four
width perturbations and cyclically shifting by two negates the vector,
preserving the opposite-side gluing. Those pairs check the calculation
but do not provide independent examples. Both families were computed
in one batch and inspected before the tracking script was complete.
The same registered thresholds were used for each. B is a replication
with no retuning, not a blind holdout.

## Spectral checks

[Solver](../scripts/phase141_solve.py) and [78 runs](../data/phase141_runs.csv).
The periodic mesh retained one constant. Depths 4 through 7 used 2048
through 131072 triangles. For O the worst triplet error against the
[registered reference](phase141-plan.md) fell from 0.02438 to 0.00626,
0.00158 and 0.000396. Maximum scaled residual was below 8.1e-12,
orthogonality error below 4e-15 and side mismatch below 2e-15.
All finest areas were within 0.004% of 4 pi. Every reported rank had
a smaller last refinement change than its preceding change.

[Levels](../data/phase141_levels.csv) include the extra ranks through
16. For each rank use e=max(1e-8, absolute depth 7 vs 6 change,
absolute depth 7 consistent vs lumped mass change). The three-e
bands are empirical. To avoid losing the fourth member of the O
cluster at rank 12, start with the union of bands through 13. Intersect
with the union through 16 on each deformed shape, allowing even
arbitrary reranking. Each family already gives an empty intersection.
Rank 17 starts above 16.8, beyond the O target levels. The smallest
positive value is about 3.23. No threshold crossing was sampled.
This finite screen gives no conclusion about the entire infinite
spectrum, untested metrics or exact spectral rigidity.

[Tracking](../data/phase141_tracking.csv) uses common mesh indices and
the O mass metric. Successive largest principal angles on the fine
mesh were at most 8.44, 3.68, 10.14 and 20.14 degrees in the first
three even, first four odd, next two even and next four odd subspaces
respectively. Rank memberships agreed at depths 6 and 7 and angles
changed by under 0.15 degrees. These are comparisons under one marking.
In particular rank 12 changes parity on path A. Lines join ranks,
without claiming unique continuation of individual states.

## Direct transport

[Ray experiment](../scripts/phase141_signal.py) and [errors](../data/phase141_signal.csv).
We followed rays to distance 4, folded through paired sides and
interpolated linearly in Klein coordinates. The comparison uses the
predicted radial response for each mesh eigenvalue and the local
starting amplitude. With 1024 directions, the worst vector discrepancy
over sites and distances fell from 0.708% at depth 5 to 0.211% at
depth 6, relative to combined surface RMS. Last angular changes at
depth 6 were below 0.004%. Constants and non-nodal seam checks passed.
This validates the finite-window curve, without fitting a frequency.
The solver and propagation share geometry and initial eigenfunctions.

## Can superposition protect a visible oscillation?

Let J lift a scalar on the surface to a direction-independent function
on its unit tangent bundle. Normalize area to probability and directions
to uniform probability. J is an isometry and its adjoint averages
directions. Geodesic transport U_s is unitary for Liouville measure
(the Reeb flow preserves the contact form and its volume). Thus
T_s = J* U_s J is a contraction in surface L2.

Expand any zero-mean L2 scalar f in the orthonormal Laplace eigenbasis
of the compact surface. A finite truncation f_N has only positive
levels. By Phase 140 every such term tends to zero after averaging.
Consequently

    ||T_s f|| <= ||f-f_N|| + ||T_s f_N||.

First choose N to make the tail arbitrarily small, then increase s.
Thus the mean-square signal tends to zero for **every** such fixed
superposition. Adding a constant leaves precisely that constant in
the limit. This is strong convergence for each input, with no claim
of pointwise convergence or a uniform time bound. The full transported
norm stays unchanged. Loss of angular information in this observation
cannot establish physical decay of a particle.

## Reproduce

From the root in PowerShell with NumPy, SciPy and Matplotlib installed,
use an empty cache directory and keep assertions enabled.

    $env:OPENBLAS_NUM_THREADS="1"
    $env:OMP_NUM_THREADS="1"
    python -B scripts/phase141_solve.py ../cache141 4567 all
    python -B scripts/phase141_report.py ../cache141
    python -B scripts/phase141_signal.py ../cache141

A separate checkout and fresh cache reproduced all four CSV files and
the figure byte for byte on this machine. No numerical gate failed.
The next issue for a persistence claim is whether an existing
direction-sensitive physical measurement can recover the information
lost by averaging. Conserved total norm alone does not answer it.
