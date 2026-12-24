# Phase 185 | Can one nonlocal clock reproduce local propagation?

Plan only. Baseline aa77edd.

Kick one small region of the standing wave. Can a clock derived from correlations
across a larger region predict when the disturbance reaches other detectors
and the shape of the signal they record? Calibrate once at the inner detector.
Reserve the other detectors for predictions.

## What would count as progress?

[Phase 150](phase150-results.md) separated correlations from signalling.
[Phase 183](phase183-results.md) tested a local change of clock rate.
[Phase 184](phase184-modular.md) found early response under a small modular
clock. Hiding a detector while keeping the larger dynamics gave a different
answer from constructing a clock on the remaining detectors.

Separate three claims.

1. Observers who keep different records agree on shared measurements when
   they retain the influence of unobserved modes.
2. Enlarging the clock recovers the physical propagation law with one time scale.
3. The state and observable algebra select that law independently.

The [Phase 171](phase171-derivation.md) state already encodes a local spatial
operator and we supply radial detectors. Even success on claim 2 would show
recovery of that structure. Claim 3 requires an independent uniqueness argument.

## 1. Establish the analytical limits first

For fixed modular generator G and orthonormal visible selector P compare
P exp(sG) Pᵀ, exp(s PGPᵀ), and the flow rebuilt from the restricted covariance.
For visible and hidden blocks A,B,C,D of G, zero initial hidden displacement
gives the exact visible equation

    x'(s) = A x(s) + integral_0^s B exp((s-u)D) C x(u) du.

Verify the first propagator against this equation. The other two are controls.
Changing access to records must leave the underlying intervention unchanged.

Finite matrix exponentials are analytic, including the physical lattice
reference. Exact silence on an open interval followed by a signal requires
a limit. Track high frequencies and derivatives under refinement. A locally
uniform complex bound on a connected neighbourhood spanning the front would
force any convergent analytic limit there to retain the obstruction.

Test uniqueness separately. In dimensionless canonical normal coordinates
compare sums of (P²+Q²)/2 weighted by positive frequencies w and by w²/w₀
for fixed w₀. Both have the same ground covariance. Transform back with the
same canonical map and compare kick responses after one calibration. Record
which alternatives a specified kinetic term excludes and where it enters.
This checks what the vacuum alone can determine.

## 2. Build a sequence of increasingly complete clocks

- Reproduce [the previous run](../scripts/phase184_modular.py) and compare
  against [its table](../data/phase184/modular.csv) before changing the setup.
- Use normalized compact fifth-power canonical probe pairs centred at radial
  positions 0.4, 1.0, 1.6 and 2.2. Half-width 0.2 gives support gaps of 0.2,
  0.8 and 1.4. Repeat with half-width 0.15 and recompute the gaps.
  Include both widths in the span. Keep the original vectors for separate
  kicks and readouts since overlapping widths are not independent coordinates.
- Use free and charged backgrounds, box walls 12 and 18, spacings 0.02,
  0.01 and 0.005. At each radius R = 2.6, 3.8, 5.0 augment the probe span
  by 4, 8, 16 and 32 low sine modes on [0,R]. Repeat with nested equal
  cell indicators. Orthonormalize in the lattice measure and log rank and
  conditioning. Vary span at fixed R before comparing different regions.
- Restrict both covariance blocks as in Phase 184. For each disjoint pair
  compare the larger flow, exact elimination, instantaneous truncation and
  rebuilt pair clock. Distinguish changing R from merely hiding readouts.

## 3. Validate before interpreting a front

Check symplecticity, covariance invariance, orthogonal basis independence
and agreement of direct evolution with independent memory integration at
times 0.4, 1 and 2. Require normalized residuals below 1e-8, with unit
absolute scale for quantities near zero.

The whole pure box cannot supply a faithful reduced-state clock. Near the
purity threshold recompute the covariance and spectrum at higher precision
or bound omitted response by sums of absolute modal weights, including
frequency factors for slopes. Mark unresolved cases inconclusive. Never
clip occupations or add temperature to the target.

Use a separate well-conditioned faithful finite Gibbs state as a positive
control. Its full modular generator should recover the known Hamiltonian
flow after time calibration with the chosen orientation. For a negative
control apply the same seeded dense orthogonal rotation to coordinates and
momenta of that generator and state, keeping detectors fixed. Verify that
the test detects changed propagation despite identical frequencies.

## 4. Freeze the clock and predict the held-out signals

Compute the physical reference independently from the full lattice stiffness
K and probe columns F as Fᵀ K^(-1/2) sin(t sqrt(K)) F, using the continuous
zero-frequency limit. Compare the change in mean position per unit momentum
kick with the unperturbed evolution. This observable separates causal
response from pre-existing correlations.

Use only the width 0.2 inner self-response slope a in modular time, with
physical slope one and s = t/a. Require a positive resolved slope. Freeze
a from the finest resolved free R = 2.6 sine run at wall 18, selected by
numerical checks alone. Transfer to all other detectors, widths, regions,
bases and the charged background. Also report per-run inner recalibration
as a diagnostic. No pairwise time shifts, amplitude fits or fitted damping.

Sample t from 0 to 3 at step 0.0025, halve it and refine further to resolve
fast modes. For each ordered disjoint pair with gap d record

- maximum absolute response before 0.9d divided by the physical absolute
  peak on [d,d+0.8], with the same leakage metric for the physical lattice
- initial slope and first crossings of 1%, 5% and 10% of that common peak,
  compared with physical crossings to allow for smooth onset
- relative L2 waveform error on [d,d+0.8], and on [0,2] for self-responses
- arrival versus gap, differences at equal gaps and the worst individual
  failure across backgrounds, widths and refinements.

Proposed operational criteria for every held-out signal are leakage below
1%, absolute 5% arrival error below 0.05 time units and waveform error
below 10%. Require both bases and less than 5% relative L2 change between
the two finest resolved runs along each refinement axis. Check that numerical
uncertainty and physical lattice leakage leave the decision unambiguous.
An unresolved reference peak is inconclusive. A missing predicted crossing
with a resolved physical crossing fails. Finite agreement cannot prove causality.

## 5. Connect the result to lifetime

Track whether hidden modes return amplitude to the standing wave. Compare
projected survival, phase cycles per e-fold and sensitivity to box size and
observation window. Report only bounds when decay is unresolved. A common
constant time rescaling preserves cycles per e-fold. A change in that ratio
would require additional dynamics or a different observable.

Use modular units alone if clock transfer fails. Compare with the
[Phase 168 outgoing reference](phase168-results.md) only for matching
backgrounds and observables after calibration and before boundary returns.
Require independent outgoing flux or continuum evidence before interpreting
discrete lines or recurrences as particle stability.

## Decisions and outputs

If one scale transfers, pursue a continuum bound and identify the independent
physical inputs that fix the generator. If only recalibration works, quantify
the dependence on region and state. If early response persists under resolved
refinement, reject this clock family for the tested propagation law. If the
spectrum is unresolved, improve numerical bounds before drawing conclusions.

Commit controls first, then response and convergence tables, delay and leakage
plots, and a results note with a clean-checkout reproduction command. Report
the memory identity, physical transfer and uniqueness tests separately.
