# Phase 177 | A freely ringing electric quadrupole

The flat unit winding supports a damped shape oscillation. Its
frequency is selected by the regular core and outgoing conditions
without an imposed drive. The mode fails the [registered](phase177-plan.md)
ten-cycle persistence test. See the [derivation](phase177-derivation.md)
for the two sigma waves and the constrained electric Maxwell wave.

## Frequency and lifetime

Use $k=\omega-i\gamma$ in units of $1/\ell$ with $\ell=|g|/(4\pi f)$.
The pole contribution evolves as $\exp(-ik\tau)$.

| Calculation | Frequency | Amplitude decay rate | Cycles per amplitude e-fold |
|---|---:|---:|---:|
| [Radial reference](phase168-results.md) | 1.39444 | 0.81581 | 0.272 |
| Quadrupole, coarse | 3.1771510 | 0.3673589 | 1.376 |
| Quadrupole, fine | 3.1771503 | 0.3673586 | 1.376 |
| [Quadrupole, adaptive](../data/phase177/adaptive.csv) | 3.1771502 | 0.3673586 | 1.376 |

At the same length scale the new mode oscillates 2.28 times as fast
and its amplitude e-fold time is 2.22 times longer. The product gives
about 5.06 times as many cycles. After one cycle 48.36% of the pole
amplitude remains compared with 2.53% for breathing. These are envelope
ratios. A general pulse can also contain prompt radiation and tails.

A uniform rescaling of time cannot explain the difference in cycles.
Both modes use the same background clock. Changing the angular pattern
changes the coupled wave equations and their leakage. This comparison
does not isolate one particular barrier or establish a trend in j.

## Evidence

- The [coarse](../data/phase177/scan16.csv) and [fine](../data/phase177/scan28.csv)
  scans each give one qualifying delay peak, at 3.18 and 3.175 with
  heights 4.886 and 4.888. Matching radii were 16 and 28. Flux and
  reciprocity residuals stayed below 1e-7. Free scattering errors
  were below 4.1e-5. The largest absolute difference in conversion
  on the common grid was below 1.1e-6.
- At 3.175 an incident sigma wave of orbital order three converts
  60.81% of its energy to electric quadrupole radiation. The order
  one input converts 0.55%. The order three fraction peaks at 73.71%
  near 3.355. These fractions refer to scattering with specified
  incident waves. They do not partition spontaneous decay.
- Both [outgoing counts](../data/phase177/poles.csv) give zero in
  the registered box and one in the follow-up box with frequency
  2.5 to 3.8 and damping 0 to 0.9. Both controls recover the one
  radial pole in its earlier test box. Maximum phase increments
  stayed below 0.26 radians. The free determinant error fell from
  0.00090 or less to 0.00020 or less. The root slope magnitude was
  about 0.305. The counts are numerical and limited to sampled regions.
- The [static matrices](../data/phase177/static.csv) had positive
  pivots for radii 16, 32 and 64. This test cannot prove stability
  of every continuum perturbation.

## Next question

Track the same outgoing branch at j = 3 and higher. A centrifugal
barrier can reduce radiation but the frequency and mode mixing also
change. Compare cycles per e-fold, track the spatial distribution
and verify poles before extrapolating. No particle species, absolute
mass, or modification to the physical clock has been derived.

## Reproduction

From the repository root with NumPy and SciPy run in order

~~~powershell
$env:OPENBLAS_NUM_THREADS='1'
$env:OMP_NUM_THREADS='1'
python -B scripts/phase177.py data/phase177
python -B scripts/phase177_poles.py data/phase177
python -B scripts/phase177_check.py data/phase177
~~~

All five output files reproduced byte for byte in a detached checkout
of 1ba4b3f. The adaptive solver checks numerical integration separately
but shares the analytical model, which remains unrefereed.
