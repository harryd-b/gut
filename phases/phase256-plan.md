# Phase 256 | Independent flux and pair tests

A. Keep both Phase 255 three-bit face weights, now periodic cubes
L=8,12,16,24 to avoid grounding. Only neutral pairs are admissible.
Check a worm sampler against exact L=2 counts. Use at least eight
independent seeds per production point, retain chain-level estimates
and report finite-size and rare-event limits. Look for an analytic
test of exponential suppression in the dilute design.

B. On closed configurations only measure total plane flux W for
each direction. Predict the long-wavelength variance v=mean(W^2)/L
and beta_pair=1/v in lattice units if v has a nonzero large-L limit.
Use independent streams from C. Compare the unconstrained face variance.
Do not substitute a fitted v for this prediction.

C. On separate streams measure endpoint counts per displacement.
Compare log pair correlations to constant + beta_pair times the
periodic inverse lattice Laplacian with zero mode omitted. Primary
slope: unweighted regression over individual offsets with Euclidean
distance 2 through L/2 inclusive, grouping equal lattice symmetry
orbits before taking logs and restoring multiplicity. Repeat from
distance 3; check lower cut 4 for L>=16. Require positive signal,
stability with volume and lower cut and agreement within 10 percent
on the two largest sizes with uncertainty small enough to discriminate.
Never fit a Coulomb amplitude to infer the variance for B. Use
chain scatter and a time-split check. Do not infer a power law
from a short fit if the vacuum stiffness vanishes.

D. Test whether a common modular action fixes the physical energy
per nat relative to a propagation clock. Give an explicit calibration
control or counterexample. E. Test integer winding to flux maps for
orientation, gluing, unit selection and charge transport. F. Report
conditional lattice coefficients separately. No empirical comparison
unless geometry selects the weights, elementary charge and clock.
