# Phase 145 | Can a geometric correlation describe a quantum measurement?

23 December 2026. Proposed protocol before computation. Base 57a4b45.
The target is one physically interpretable measurement and an
independently checkable consequence. A compatible two-point function
is a necessary step for the proposed interpretation. It cannot alone
reconstruct a local relativistic theory.

## Input and decision rule

Take the [142 harmonic signal](phase142-analysis.md) F=alpha_x(v),
unit RMS, uniform Liouville ensemble and geodesic distance s on one
fixed curvature -1 surface. Its correlation C(s)=sech^2(s/2) is even.
The [144 criterion](phase144-criterion.md) makes this curve informative
about the geometric preparation. It supplies no physical clock.
Record the operator, state, ordering, units, smearing and observer
for every proposed reading. Restrict changes of clock to s=kappa t
with one positive constant, common to all probes. Allow one overall
normalization. Do not fit a time warp, temperature or spectrum to each
curve. Separate a convention for units from an independent calibration.

The primary positive candidate is a correlation between opposite
boundary regions. The falsification tests below also cover readings
with a single observer. Classify each reading as excluded, compatible
with extra assumptions, or derived within the existing framework.
Require an independently specified observable map and a second
successful prediction for the last classification. Report empirical
status separately.

## A. Audit the earlier bridges

* [15](phase15-OS-attempt.md) concerns a different protected sector.
  Identify precisely which positivity hypotheses carry over, if any.
* Read [33](phase33-unruh-check.md) against the correction in
  [68](phase68-reconstruction-chapter.md), the [103 obstruction](phase103-JOIN3c-census-closed.md)
  and the [135 clock audit](phase135-clock.md). A wedge calculation
  on an assumed spacetime net cannot itself derive spacetime.
* Reconstruct the opposite-side kernel of [112](phase112-BIND2-round1-two-arc-rate.md)
  from the original real-line formula. Check the Phase 104 erratum
  before using any spectral interpretation of log coordinates.
  Preserve the distinction between an energy bilinear form, a field
  expectation and a detector correlation. Recheck the signs from the
  orientation of the two arcs and the factors in the [137 current](phase137-spectrum.md).
* Record what is already fixed about the two algebras, the state,
  the observable, relative time orientation, common clock and scale.
  List separately what would have to be imported from quantum field
  theory. Do not treat geodesic distance as modular or laboratory
  time solely because a formula matches.

## B. Test four readings of exactly the same function

Use W(t)=integral exp(-i omega t) dmu(omega) throughout. Derive the
Fourier measure of C analytically, including normalization and the
removable zero-frequency limit. Verify independently by quadrature.

| Candidate | Required check | Failure condition |
|---|---|---|
| Zero-temperature Euclidean autocorrelation of a fixed Hermitian probe | Positive Laplace measure and positive reflection matrices C(t_i+t_j) at positive times | An analytic negative minor or failure of complete monotonicity at positive separation |
| Real-time ordered-as-written vacuum Wightman autocorrelation | Positive type and nonnegative frequency support after subtracting the vacuum energy | Negative-frequency weight survives the stated convention |
| Real-time symmetrized correlation | Even positive spectrum. Reconstruct possible ordered spectra and commutator with and without a thermal assumption | No positive completion, or the proposed unique completion requires unprovided data |
| Opposite-region or half-thermal-period correlation | Derive the partner ordering and strip analyticity. Test the full two-observable spectral matrix and the predicted same-region response | Failure of positivity, detailed balance, analytic domains or an independently fixed companion prediction |

For the first row test log convexity at three positive times. This
avoids dependence on coincident-point terms. Compare with a single
positive exponential and a positive two-level mixture. For the second
row check positive type separately from the spectrum condition.
For a finite-temperature ordered autocorrelation test
dmu(-omega)=exp(-beta omega)dmu(omega) at positive omega. A symmetric
cross-correlation need not obey that same diagonal condition. Keep
vacuum energy, boost frequency and geometric frequency distinct.

## C. Primary experiment | Can Phase 112 predict Phase 142?

1. Use opposite half-lines x=exp(u), y=-exp(v). Derive the magnitude
   of the transformed kernel |dx dy|/(x-y)^2 and the same-side
   counterpart. Compare with C(u-v)/4 before fitting any parameters.
   Establish whether the cross term survives the actual Phase 112
   truncation and whether measuring it would require a new protocol.
2. Independently derive a candidate quantum pair from the boundary
   current and vacuum, using the original distributional prescription.
   Compare to the [accelerated-coordinate construction](https://arxiv.org/abs/gr-qc/9502024)
   as a control with known spacetime input. Specify whether the measured
   argument is a sum or difference of the observers' future times.
   Test whether exchanging the two regions is an operation already
   available to one observer, two observers comparing records, or
   only a formal modular construction.
3. If a midpoint reading is claimed, derive the imaginary displacement
   and beta in the chosen units independently. Under the convention
   above the trial midpoint measure is exp(-beta omega/2)dmu(omega).
   Reverse that relation and test positivity, growth, detailed balance
   and the commutator against the current algebra. Track poles, i0
   boundary values and contact terms. A divergent sharp same-side
   variance needs smearing. Do not normalize by an infinite value.
4. **Withheld observable.** Fix the scale and relative signs from
   the original algebra, never the desired answer. Predict the
   same-region response for a second probe width and the signed
   cross response after exchanging the two probes. Compute both
   directly from the line current and independently from the proposed
   spectral completion. A match obtained by defining both sides from
   C is only an internal check. If no independent rule maps F to this
   detector, record a shape match only.

## D. Test whether the identification generalizes

* Use the [144 exact-gradient control](phase144-criterion.md) with
  correlation -2 A_lambda''/lambda and the fixed mixed preparations.
  Use the *same* geometric-to-quantum rule. If the mapping applies
  only to harmonic forms, require a reason from the algebra and
  record that narrower scope. Do not tune a replacement operator.
* For a proposed Gaussian current mapping compare fourth moments,
  with identical smearing and ordering where possible. Compare the
  geometric surface average of 3|alpha|^4/8 with the appropriate
  Wick contractions, including mixed probes. A bounded classical
  profile on compact phase space cannot have all the moments of a
  nondegenerate Gaussian variable. Establish whether the proposal
  identifies distributions or only quadratic forms before using
  this as a rejection criterion. A fourth-moment match is insufficient.
* Apply [134](phase134-bridge.md) and [137](phase137-results.md)
  before making any mass claim. Ask which spatial translations,
  momentum labels, locality tests and positive physical Hamiltonian
  are supplied. A detector spectrum at a single position cannot
  determine a relativistic dispersion relation or a particle mass.

## Numerical registration

* In dimensionless units use t=0.25, 0.5, 1, 2, 4 and 8, and
  frequencies 0, +/-0.1, +/-0.5, +/-1, +/-2, +/-4 and +/-8.
  Test ordinary and reflection matrices on nested positive-time
  grids. Include analytic witnesses. Use 50 and 90 decimal digits
  for sensitive cancellations, explicit tail bounds, and a negative
  eigenvalue threshold ten times combined numerical uncertainty.
* Use a smooth compact bump proportional to exp(-1/(1-x^2)) on
  |x|<1, zero outside, with unit integral. Use log-coordinate widths
  0.25 and 0.5 for development. Freeze conventions, tests and code
  before opening width 1 and B-20. Include overlapping and separated
  same-side probes. Evaluate singular terms distributionally.
  Double quadrature orders from 64 to 128 to 256 and extend until
  converged. Require absolute discrepancy below 1e-7 times
  max(1, absolute reference) and stable last refinement below 1e-8
  on the same scale. Flag unresolved values and retain failed rows.
* For field-dependent checks use the four harmonic forms and three
  exact gradients on O and A+20, then B-20 using the [142 reconstruction](../scripts/phase142_field.py).
  Mesh depths 5 and 6, 512 and 2048 area-weighted sites, then depth
  7 if unresolved. For unit-RMS moment differences require magnitude
  above 0.01 and five times the largest mesh or area-grid change.
  Report symmetry ties and the dependence on any basis choice.

## Deliverables and stopping rule

Commit the premise audit, analytic exclusions, candidate reconstruction,
control data and interpretation separately. Include a decision table,
spectral plot with frequency signs, reproduction commands and clean
checkout verification. Separate exact results, numerical consistency
and independent physical evidence.

If only a mathematical correspondence survives, identify the first
missing physical input. If a detector interpretation survives, state
one dimensionless prediction, the observable and reference clock,
what competing theory predicts, and what outcome would exclude the
proposal. Reproducing a known quantum correlation is a consistency
check, not evidence that the underlying geometry describes nature.
Proceed to a spacetime reconstruction claim only if the required
translations and observable map are independently supplied.
