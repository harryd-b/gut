# Phase 202 | Which modes carry the box dependence?

Use [201](phase201-results.md) without changing its action, background
or rotation constraint. Focus on rotational susceptibility, not rest mass.

1. Recover the unfiltered coefficients at upper frequency scale 2.
   Repeat at 1 and 4. Keep the complete orbital 1 and 3 projection.
2. Suppress soft modes smoothly by weighting each spectral leg with
   w^2/(w^2+lambda^2) for lambda = 0, 0.05, 0.1, 0.2, 0.4 and 0.8.
   Apply two factors to direct terms and one per leg to pairs, so the
   free vacuum still cancels. Separate soft, mixed and hard contributions
   with a complementary partition. Compare final doubling increments
   with and without suppression. Call soft sensitivity dominant only
   if at least 90% of the increment disappears at 0.4 across upper scales.
3. Test radii 16, 32, 64 and 128 at spacing 0.1 with finer controls.
   Track the common rotation separately from the first retained mode.
   Check whether the lowest retained frequencies scale as 1/R.
4. Replace the uniform magnetic vector potential by a Gaussian spatial
   envelope of widths 1, 2 and 4, including its derivative. Compare
   fixed-rate and fixed-spin responses. Do not window the inertia by hand.
5. Require 1% mesh and radius stability for a plateau. Compare constant
   and logarithmic growth against an unused largest radius. No finite
   range alone proves divergence. Look for a scale independent of box
   size and imposed filters before assigning physical meaning.
