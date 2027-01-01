# Phase 203 | Finite-duration rotational susceptibility

Use the same projected Gaussian sector and instantaneous Maxwell kernel
as [202](phase202-results.md). Test the time dependence of its fluctuation
correction. Do not replace observation time by a low-frequency cutoff.

1. Reconstruct both velocity vertices before discarding a total derivative.
   Derive the retarded two-mode response including its instantaneous term.
   Test the static limit against 202 and require zero vacuum response.
2. Apply a small angular velocity step. Average its response over a
   rectangular interval and over an exponential window, with durations
   0.25 through 64 in model units. Keep the instantaneous term. Include
   complex response at nonzero frequency and positive resolution.
3. Repeat for upper scales 1, 2 and 4, boxes 16 through 128 and finer
   meshes. Compare uniform and width-2 magnetic readouts. Require 1%
   stability on the last radius doubling and mesh refinement. Compare
   the last increment against static at each fixed time. Test times
   proportional to radius separately. Track residual sensitivity to the
   split of the two vertices in the absence of a specified drive.
4. Look for a response time independent of radius and regulator.
   Compare with the existing open radial pole and lowest pair frequencies.
   Distinguish a retarded finite-box calculation from outgoing radiation
   in the full theory. A clock or finite inertia cannot be inferred
   from an imposed window alone.
