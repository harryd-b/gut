# Phase 147 | Can geometry predict a detector's mean shift?

Proposed protocol before execution. Base b68e215.
[Phase 146](phase146-results.md) · [Source calculation](phase146-partner.md)

## Target

Given a geometric preparation, predict the signed change in a second
detector's mean without seeing that reading. Compare two questions
separately. Can field data select an excitation? Can the allowed
detectors distinguish the selected preparations?

For the [137](phase137-spectrum.md) convention psi = exp(−i j(h)) Omega,
the source-on mean minus the vacuum mean is

    M_f = −integral h(x) f'(x) dx = integral h'(x) f(x) dx.

Use real smooth compact probes and check endpoint terms explicitly
when broadening this class. Constants in h are invisible wherever
the boundary term vanishes. The observable target is M_f. Uniqueness
of the entire profile is stronger than necessary.

## A. Identify the physical input

Trace one [142](phase142-analysis.md) harmonic one-form through any
existing carrier assignment to a current preparation. Separate the
surface, marked orbit, charge, orientation, starting frame, emission
event, interval and detector settings. Identify what the observer
actually knows. A carrier label cannot be supplied to the decoder.
Hold the measuring device fixed across sources.

Compare an unobserved Liouville frame with an independently oriented
and synchronized preparation. Check velocity reversal and averaging
over starting phase before predicting a nonzero mean. For a linear
odd response test whether averaging cancels it. Conditioning on a
frame or triggering on the signal requires an independently available
record. Report the two cases separately.

Audit [112](phase112-BIND2-round1-two-arc-rate.md) against [137](phase137-spectrum.md).
Separate the compensated local state, the swept charge of an individual
leg and the iterated interval trivializer. Keep total charge, support,
regularity and any independently imposed energy budget fixed. Check
whether the source is physically preparable and the probe readable.
Do not identify a norm growth rate with the state itself.

## B. Look for a protected measurement before attempting reconstruction

1. Test a smooth probe constant across one entire ramp and tapering
   only where h' vanishes. Compare its mean with the swept charge.
   Test the companion ramp and a probe covering the whole compensated
   pair. Check whether a fixed observer can place these probes without
   knowing the answer. Separate an invariant charge from identification
   of a geometric arrangement at equal charge.
2. Seek a rule from orbit integrals, transport or an existing current
   coupling. Check lift independence, change of origin, reversal,
   concatenation and the transformation of probes under dilation.
   For an orbit period compare harmonic, exact-gradient and mixed
   preparations with equal periods as in [144](phase144-criterion.md).
   A period can fix an integral while leaving its spatial distribution
   undetermined. Test the compatibility of a nonzero period with a
   single-valued compensated profile.
3. For each candidate list every extra choice, including the map from
   arclength to line coordinate, envelope, gain and phase. Assigning h'
   directly from the desired signal is a conditional encoding control.
   An independently specified transport law must predict the profile
   or all required pairings without using the target moments.

## C. Attempt to defeat the prediction

At fixed admissible input try to find two profiles with equal charge,
carrier rate, accessible calibration data and first mean but unequal
second means. Start with a smooth interior perturbation k vanishing
near all anchors. Enforce integral k f_1' = 0 and test integral k f_2'.
Use additional bumps for independent constraints. Check finite changes,
including positivity or monotonicity where required. A first-order
null direction alone cannot settle nonlinear constraints.

Classify exactly which probes are insensitive to the surviving
variations. A change of coordinates applied to both source and probe
does not count. A change of physical excitation rules out uniqueness
only if the audited preparation really permits both. If a ramp shape
is prescribed, check its physical justification and do not vary it
inside the fixed-shape case.

Also reverse the test. Look for distinct geometric preparations with
identical responses for every allowed probe. Distinguish finite probe
ambiguity from equality of h' as a distribution on the accessible
region. Neither sign reversal alone nor a source-off response establishes
particle identity.

## D. Freeze predictions and test

* Develop on O and A+20. Use the same four harmonics, three gradients
  and equal-power mixtures where defined. Use source off, sign reversal,
  a compensated pair and equal-charge shape changes as controls.
* In the Phase 145 log coordinate u use the unit-integral compact
  bumps at centre 0 with half-width 0.25 and centre 0.5 with half-width
  0.5 for development. Transform h and f consistently. Freeze a third
  setting at centre −0.375 and half-width 0.75. Keep B-20 and that
  setting out of model selection. These are fresh response tests on
  previously studied geometries.
* Before evaluating held-out means, commit the map, permitted nuisance
  parameters, signs, source predictions and counterexamples. Prefer
  absolute predictions. Separately allow one common gain from one
  nonzero development reading. No per-source calibration, phase fitting
  or ratios with unresolved denominators. If no map survives, run
  explicitly labelled conditional controls only.
* Compare direct integration of h' f with −h f' including any boundary
  contributions, using orders 64, 128 and 256, then doubling as needed.
  Require agreement below 1e−7 and last change below 1e−8 on the scale
  max(1, absolute response). Where surface reconstruction enters, use
  depths 5–7 and refine sampling independently. Resolve differences
  only above 1e−6 in fixed units and ten times combined numerical
  uncertainty including calibration. Keep failed and unresolved rows.
* For any proposed measurable distinction report its size relative
  to the smeared vacuum standard deviation from [145](phase145-spectra.md).
  Include source-off noise and any frame variation. State the trial
  independence assumption. Numerical resolution alone does not establish
  experimental feasibility.

## Decisions and stopping rule

| Outcome | Conclusion |
|---|---|
| Unconditioned mean cancels | Name the external reference needed to recover a signed response. |
| Only integrated charge is fixed | Record the protected reading and the equal-charge ambiguity. |
| Equal audited inputs allow distinct second readings | Exhibit the pair and the missing constraint. |
| A unique response law maps different arrangements to identical records | Characterize which geometric information is lost. |
| A derived map distinguishes equal-charge arrangements on fresh probes | State a falsifiable detector prediction, competitor and required preparation. |

Commit the premise audit, analytic results, frozen predictions, controls
and interpretation incrementally. Supply reproduction commands and
a clean checkout comparison. A successful response law still needs
independent evidence for stable particle identity, physical time and
four-dimensional propagation.
