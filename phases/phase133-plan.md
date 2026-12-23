# Phase 133 - Does the physics force an irreducible observation?

23 December 2026 | Investigation plan only | Research base 1155c44

## Claim to test

Can the existing physical rules force a single elementary observation of
the signed class pairing K to have finite, nontrivial cyclic output with
no proper nontrivial additive quotient? [Phase 132](phase132-results.md)
established the last implication to prime order. It did not derive the
premises. A preferred prime and a selected geometry are separate questions.

## 1. Identify an elementary operation without looking at its output

Start with [the dictionary](phase127-invariants.md). Identify the source
of each allowed preparation, coupling, measurement and reset. Specify
the state, local algebra, reference systems, accessible charge sectors
and clock. Trace one E6 probe from start to recorded outcome using the
[quadrature proposal](phase130-results.md). Check whether a single local
experiment or an ensemble estimate is obtained. Require a separate
argument to reach E7 without supplying a list of crossings.

Look for an existing criterion for one operation, such as one admissible
local coupling that cannot be subdivided into two admissible couplings
with the same resources. Test subdivision along the continuous flow.
Do not define elementary by the number of outcomes, absence of quotients
or minimal information. If there is no physical criterion, record that
gap and label subsequent models conditional.

## 2. Derive the output law before choosing a period

Check whether composition preserves addition of K, whether the measured
signal is a phase, and whether a fixed calibration is forced. Distinguish
a scalar phase in an operator identity from a random measurement record.
For a character z^K derive z from allowed t,s,Q and the state. Test small
continuous changes of the coupling at fixed charges. Include trivial and
irrational phases. A finite order requires an independently fixed rational
angle in turns. No choice of detector resolution may supply that premise.

## 3. Attempt to construct a counterexample first

Start with order four. Can one allowed elementary operation distinguish
four residues while retaining the parity readout? Compare three procedures
on the same preparations and at the same coupling.

* Record the full signal and subsequently retain parity.
* Measure only parity by grouping effects before recording any outcome.
* Implement a squared phase coupling directly, if available.

Compare outcome probabilities, conditional states and reset requirements.
Classical grouping does not imply a second physical interaction. Conversely
an indivisible coupling can have a reducible output. Record which notion
the framework constrains. Test order six separately, since four has no
coprime split. Use two and three as positive controls, nine as an odd
prime power and an irrational setting as a control for finiteness.
Finite clock models test logic only unless embedded in the existing theory.

## 4. Apply the three physical constraints jointly

| Constraint | Required calculation | Guard against circularity |
|---|---|---|
| Erasure | Compute E1 for the same carrier and allowed support. Compare full and grouped records, including discarded information and reset. | Derive any relation between E1 and record entropy. Do not equate an interval rate with a cost per bit. |
| Modular dynamics | Transport the instrument, its state and grouped effects under the same flow. Check covariance and admissible subdivision. | Account for the [finite-span obstruction](phase131-flow.md). Moving observables and fixed subspaces differ. |
| Charge conservation | Verify total charge balance including apparatus and references. Test neutral effects and allowed sector changes separately. | A charge-preserving effect alone does not establish a charge-preserving implementation. |

Apply all three to one construction with common parameters. Repeat with
each condition removed in turn. Track which exclusion uses which rule.
An optimisation argument must identify a pre-existing objective and hold
a fixed information task constant. Otherwise the zero-information detector
can win by discarding everything.

## 5. Verdict and deliverables

* A single physically admitted elementary composite output defeats
  universal prime necessity. An admitted infinite-order output defeats
  forced finiteness. A free parameter in a formal identity alone is
  insufficient evidence of experimental access.
* If the assumptions only exclude independent coprime splits, the result
  permits prime powers. If they exclude every proper nontrivial additive
  quotient and force a nontrivial finite cyclic output, derive primality
  for arbitrary order. Excluding examples through nine cannot prove this.
* If arbitrary classical grouping is allowed, even a three-outcome record
  can be grouped into two labels. Explain why preserving addition is
  physically required before invoking the cyclic quotient theorem.
* If the argument stalls, give the first missing premise and the weakest
  additional assumption that would close it. Keep that assumption outside
  the derived results.

Commit the premise audit, exact control checks and decision report
separately. Only after the mechanism survives should we test its stability
on the thirteen marked geometries. No search over particle data or fitted
prime lists enters this phase.

## Execution order and recorded evidence

### 133A. Establish what a single observation can distinguish

Before optimising cost, write out the conditional outcome law P(y|K)
and the conditional state for every outcome. Freeze the operational
definition of elementary before inspecting periods. Record the distinction
between a formal commutator, a repeatable statistical estimate and an
exact single-shot record. For the last, check disjoint outcome supports
for distinct residues. For the statistical version require distinct
distributions and report it separately. A scalar multiplying a whole
state cannot itself serve as a detector.

If the apparatus cannot be derived, name the first missing map and stop
the claim of physical necessity there. Continue with conditional controls
only. If the class readout is available, check that inputs with identical
K have identical laws under the same calibration even when lengths differ.
Otherwise a detector might just be distinguishing geometry.

### 133B. Make the order-four challenge non-vacuous

The twelve shortest regular carriers give only -1, 0 and 1. With those
inputs alone a device need never display a fourth value. Use the marked
octagon convention I(a,b)=1 and the primitive words w_n from
[Phase 132](phase132-results.md). Keep b fixed as probe, with equal
nonzero charges and the same period setting throughout.

| Source | K against b | Role |
|---|---:|---|
| a c^-1 | 0 | Zero from cancellation between distinct generator contributions |
| a | 1 | Unit calibration |
| w_2 | 2 | Same parity as zero, distinct full signal |
| a^-1 | -1 | Orientation and second odd residue |
| w_4 | 4 | Test recurrence against zero |
| w_5 | 5 | Test recurrence against one |

Verify signs, primitivity and admissibility before using these inputs.
Do not assume an inverse has the same physical charge assignment.
If reversal is disallowed use w_3 for residue three and record the
missing reversal test. Check the zero source is physically admissible
and that a vanishing total pairing is distinguishable from no coupling.
Any inaccessible residue leaves this experimental challenge incomplete.
For other candidate orders extend with w_n and test recurrence at N
and N+1. Finite samples cannot prove a universal period.

### 133C. Compare the same physical task

For each input record the resource budget, full signal, grouped signal,
conditional state, charge balance, flow parameter, E1 value and reset
assumptions. For a parity task compare direct parity with full readout
followed by grouping. For a signed task require both protocols to
distinguish +1 from -1. A cheaper detector that cannot do the task
does not win. Separate classical memory savings from any changes in
the underlying carrier. Repeat with each physical constraint removed,
holding the others fixed.

### 133D. Decide what follows

First report whether an elementary observation exists in the audited
model. Then report whether its output must be additive, finite and
without proper nontrivial additive quotients, in that order. For each
step give a derivation, a counterexample, or the missing premise.
Require a nonempty example before claiming a universal prime rule.
Keep the choice of a particular prime and selection of genus outside
the verdict. Archive the inputs, exact controls and decision table
in separate commits. This document records planned tests only.
