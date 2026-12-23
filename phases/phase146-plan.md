# Phase 146 | Does erasure give us two observable records?

23 December 2026. Registered before execution. Base 938d596.
[Phase 145 results](phase145-results.md) · [Detector conventions](phase145-spectra.md)

## Question and criterion

Can one allowed preparation of the harmonic reading F and one existing
erasure procedure supply two separately readable outputs R and L with
a fixed relative clock? Can we predict their joint statistics without
choosing the partner to reproduce the harmonic curve?

The decisive test is to hold every existing physical input fixed and
try to vary the joint prediction. A pair of admissible protocols with
different predictions disproves uniqueness under those inputs. Failure
to find a pair numerically cannot establish uniqueness. Require an
argument covering the claimed class of operations.

Separate three claims throughout.

1. The state and algebra define a formal partner.
2. An allowed instrument produces accessible records for both sides.
3. The existing geometric preparation selects that instrument, its clock
   and its joint law up to conventions that cancel from the prediction.

Only the third would supply the missing bridge. A vacuum pair unrelated
to the prepared field fails the source requirement.

## A. Trace one preparation through the actual operation

Start with the [142 reading](phase142-analysis.md), the interval-local
[112 procedure](phase112-BIND2-round1-two-arc-rate.md) and the
[145 audit](phase145-audit.md). Write down the input state, region,
charge, operation, retained state, discarded degrees of freedom and
accessible outputs in order. Separate a profile restriction, an
information cost and a state-changing channel. If only a scalar E1
or a restricted profile is specified, record that gap before considering
any channel completion. Do not equate reservoir entropy with a record.

Apply [133](phase133-instruments.md) and [139](phase139-trigger.md).
For every claimed instrument exhibit its preparation, coupling, outcome
probabilities and state update. Specify how records could be brought
together, accounting for access, causality and any extra resources.
Check neutrality and conservation including any apparatus. Require one
fixed device across preparations. An imposed source label or a second
copy of an unknown input counts as extra information. The Phase 139
perfect discrimination test applies to exact deterministic transport.
Do not require perfect discrimination for a covariance estimate.

## B. Compare three routes to a partner

| Route | Construction to test | What would break the inference |
|---|---|---|
| Original truncation | Track the complementary term in the full quadratic form through restriction. Test whether any accessible output carries it. | Only a self term or lost profile remains. |
| Modular conjugation | For the actual region and state verify the hypotheses for J and modular flow. Derive the action on bounded smeared current exponentials, including orientation, then recover moments where defined. | The commutant cannot be identified with the proposed region or the partner has no accessible instrument. |
| Environment of erasure | If a channel exists, derive its complementary output and ask which observable on it is physically fixed. Otherwise use explicit conditional completions. | The output is inaccessible or its measured observable is free. |

For the modular route check cyclicity, separation, locality and the
additional input needed for equality of the commutant with the opposite
region. Track the reference state versus the prepared state. Recompute
or justify retaining J after preparation. Distinguish antiunitary
conjugation of an observable from an implementable operation on a
state. Compare the two proposed partners on the same input and algebra.
Do not identify a discarded environment with a spatial complement by
naming both L.

## C. Try to change the answer without changing the givens

Freeze a ledger of actual assumptions and any added assumptions before
computing the candidate correlations. Use nested cases where needed.

* Hold the retained channel fixed on all allowed inputs, including
  reference systems where applicable. Compare dilations related by an
  environment unitary with the same physical pointer. Check charge,
  modular covariance, energy or cost constraints and locality explicitly.
  Rotating the pointer along with the representation is a change of basis
  and supplies no counterexample. If no channel is fixed, say exactly
  which weaker data the examples preserve.
* In the line vacuum control, shift only the left probe by a constant
  log-coordinate offset delta. Derive which marginals, within-side laws
  and common flow symmetries survive. Test whether the actual preparation,
  shared origin or required J pairing forbids the offset. A shifted
  readout cannot refute a fixed J identity. Distinguish changing a clock
  convention from changing which events get paired at fixed settings.
* Keep polarity fixed. Use independent records with the same marginals
  and a duplicated classical record as checks on the statistic. Do not
  present either as an allowed current state without proving admissibility.
* Audit [135](phase135-clock.md). Derive any relation between geodesic
  distance, modular parameter and readout times from the dynamics.
  Allow one common positive conversion of units. Require a reason for
  relative orientation, synchronization and the same width convention
  on both sides. A free laboratory conversion can remain explicit.

## D. Predict an observable from the surviving rules

Use commuting, separately smeared readings. Subtract the measured means.
The primary statistic cancels constant positive gains.

    r_ab(t) = Cov(R_a(t), L_b(0)) / sqrt(Var(R_a) Var(L_b))

Report all three constituent moments as well. If a variance vanishes,
the statistic is undefined. Retain the Phase 145 oriented unit-integral
bump in log coordinates. At equal half-width 1 and zero separation the
line vacuum benchmark is **0.07910230354**. With calibrated equal gains
the corresponding RR/RL ratio is 12.64185688. They are reciprocal here
and count as one check. The second benchmark is RL(1)/RL(0) = 0.81998348
at that width. These targets are already known. Reproducing them from
the assumed current model is an implementation check only.

1. Develop on widths 0.25 and 0.5 and offsets 0, ±0.5, ±1. Test
   signed separations 0, ±0.25, ±0.5, ±1, ±2, ±4, ±8. Check both
   exchange orderings with reversed separation. A pure delay should
   move the peak without changing the autocorrelations.
2. Freeze the admissibility analysis, observable map, clock, equations,
   code and conditional predictions in a commit before opening a fresh
   case with widths 0.375 and 0.75, separation 0.625 and offsets 0, ±0.875.
   Compare a direct calculation from the proposed instrument against
   independent integration of the candidate law. If no instrument
   survives, label all such computations conditional controls.
3. Reuse [145 quadrature](../scripts/phase145_detector.py), extending
   orders 64, 128, 256 by doubling as needed. For each constituent use
   discrepancy below 1e-7 and last change below 1e-8 scaled by
   max(1, absolute reference). Propagate uncertainty through ratios.
   Require an absolute difference above 1e-6 and ten times combined
   numerical uncertainty for a resolved numerical distinction. Retain
   failed rows. Prefer exact equalities and counterexamples.
4. Require a source-sensitive prediction. Compare harmonic, exact
   gradient and equal-power preparations under the same map using
   [144](phase144-criterion.md). If only harmonics are admitted, derive
   the restriction independently. Test switching off the source and
   distinguish background correlations from any predicted excess.
   Include the [145 fourth-moment failure](phase145-results.md) if the
   proposal identifies full distributions. A quadratic map alone makes
   no such claim.

## Decisions and stopping rule

| Outcome | Report |
|---|---|
| The procedure specifies no second output | Identify the first missing operation. Bound the conclusion to the audited procedure. |
| A unique formal partner exists without readout access | State the algebraic result and the exact missing physical access. |
| Admissible instruments agree on the givens and disagree on r | Exhibit both and identify the additional measurable datum needed to distinguish them. |
| A physical pair exists but a benchmark fails | Reject that assignment under its stated assumptions. Retain the original geometric result. |
| A source-dependent pair and its joint law follow uniquely and pass the fresh test | State the conditional derivation, a competing prediction and a feasible falsification test. Separate empirical evidence from calculation. |

Commit the premise audit, analytic construction or obstruction,
frozen protocol, numerical controls and final decision incrementally.
Provide reproduction commands and clean checkout verification. Do
not add a coupling, synchronization rule or selected environment to
rescue a failed derivation. No particle mass, four-dimensional dynamics
or empirical validation follows from a successful two-record test alone.
