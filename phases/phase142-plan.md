# Phase 142 | What does a directional field retain?

23 December 2026. Proposed protocol before computation. Base f717d95.
[Phase 141](phase141-results.md) treated scalar initial data and averaged
over directions. Now use the intrinsic direction circle from
[140](phase140-directions.md) and the harmonic forms already used for
[124](phase124-reconstruction.md) and [126](phase126-results.md).

## Decision

Can a smooth directional pattern preserve a measurable identity when
a fixed observer loses the instantaneous signal? Test two distinct
predictions. The normalized first angular response may be independent
of the surface. The integral around a closed path may distinguish
winding classes even after that response fades. Neither by itself
constitutes particle stability. Use curvature -1, distance s and
normalized Liouville measure throughout. No new dynamics or mass fit.

## A. Settle the scope of the obstruction first

Use a connected closed surface, geodesic transport U_s F = F composed
with the forward flow and fixed square-integrable probes G. Check
[Liverani, On contact Anosov flows](https://annals.math.princeton.edu/wp-content/uploads/annals-v159-n3-p06.pdf)
for smooth correlation decay. Extend the mixing limit by density and
unitarity to square-integrable data, without importing a uniform rate.
For zero-mean F this predicts <G,U_s F> tends to zero, including G=F.
Explain why this excludes nonconstant square-integrable eigenmodes
but alone does not imply norm decay of an infinite-rank angular
projection. Keep full norm, fixed correlations and angular-band
power separate. A co-moving detector and a measure on one periodic
orbit are outside that fixed-probe inference.

## B. Predict a directional response with no fitted parameters

For each of four integral cohomology basis classes on genus two take
its real harmonic representative alpha and F(x,v)=alpha_x(v). This
is odd under direction reversal and has only angular weights +/-1.
Write P for projection onto that pair, retaining all base positions.
Derive or refute the candidate identities

    P U_s F = sech^2(s/2) F
    ||P U_s F||^2 / ||F||^2 = sech^4(s/2).

Use a disk centred at x. Express the lifted form as Re(h(z) dz)
with h holomorphic, follow z=tanh(s/2) exp(i theta), evaluate on its
unit-speed tangent and extract the two first Fourier coefficients.
Verify normalization at s=0 and independence of disk frame, sign and
marking. Explain any relation to the [140 disk result](phase140-geometry.md)
without identifying its boundary Hilbert space with surface forms.

Controls: exact one-forms df from the lowest Phase 141 triplet have
the same angular weights but zero periods. For a normalized scalar
eigenfunction with radial response A, test the derivative correlation
-A''(s)/(-A''(0)) from skew-adjoint transport, with -A''(0)=lambda/2.
Keep the whole triplet at degeneracy. Include the invariant constant
and reversed initial directions. Do not equate spatial half-turn parity
with velocity reversal.

## C. Check the law on actual quotient meshes

1. Reuse [126 FEM](../scripts/phase126_fem.py) with its period jumps
   for the harmonic potentials. Differentiate locally. Check pairing
   orientation, periods and the Gram matrix against the original
   Hodge calculation. Use [141 rays](../scripts/phase141_signal.py)
   with tangent transport through every fold via the derivative of
   the same side map. Check unit speed, inverse folds and seam errors.
   Scalar endpoint folding alone loses the angle.
2. Develop on O and A+20. Freeze code and report tolerances before
   opening B-20. Then screen the ten other inputs. Opposite A signs
   are reflection controls. Use the same four sites as Phase 141,
   s=0,0.25,...,4, depths 5 and 6 and 256, 512, 1024 angles. Include
   direction-dependent fields at the starting sites via a declared
   symmetric gradient reconstruction at vertices and paired edges.
   Resolve any seam ambiguity with interior points on both sides.
3. Compare the projected field with the predicted local field using
   angular RMS, normalized by each input's global RMS from the Gram
   matrix. Require peak absolute normalized discrepancy below 2%,
   last angular change below 0.5%, and decreasing peak error with
   refinement or both depths below 0.5%. Use depth 7 and 2048 angles
   for failures and retain original rows. For the exact-form control
   test the global correlation by area-weighted spatial quadrature
   on the three development/replication surfaces, with independent
   spatial doubling and the same absolute limits. Avoid relative
   errors at nodes or zeros. A finite window cannot certify persistence.

## D. Find what the path records

Measure I_s = integral from 0 to s of U_t F dt. For closed paths
compare numerical periods with the marked integral coordinates from
Phase 124. Include reversed loops, repeats, homologous distinct
[138 words](phase138-geometry.md), and a separating loop. Check
reversal of sign, linearity under repetition, and zero exact-form
periods. Use an independent line integral of the reconstructed form,
not the imposed jump as both predictor and measurement. Require
absolute error below 0.02 in integral units on the three test surfaces
after refinement. Report the convergence and all failures.

For random starting positions and directions in the invariant measure,
integrate the proposed autocorrelation twice. Test analytically whether

    E[I_s^2] / ||F||^2 = 8 log cosh(s/2).

Check the small-s coefficient, the long-distance slope and the area
normalization against Phase 124. This ensemble differs from counting
primitive closed orbits. For df the integral is an endpoint difference
with bounded variance. Periods of alpha are invariant under addition
of df even though the instantaneous signal can change. Identify where
a physical observer would need memory or a preselected path.

## Verdicts and deliverables

* A universal normalized response would be a geometry-independent
  law in the tested harmonic sector. A common decay curve alone
  cannot establish a lasting oscillator.
* Conserved closed periods classify homology. If the matched 138
  words agree, this record cannot distinguish those particle
  candidates. A separating loop tests the same limitation at zero.
* If only the path record survives, assess whether the existing E7
  operation supplies that record without choosing the carrier first.
  Do not assume a winding measurement or add a stabilizing term.

Commit the analytic scope, numerical implementation, raw tables and
interpretation in stages. Plot instantaneous response and accumulated
variance separately. Reproduce in a clean checkout. State what is
conditional on a scalar probe, an oriented surface, a fixed metric
or access to complete paths. No extrapolation to physical time,
four-dimensional fields, species or generations without a separate
bridge.
