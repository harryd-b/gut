# Phase 139 | What can one observer read?

Proposed argument, unrefereed. [Registration](phase139-registration.md) and
[Phase 138 question](phase138-results.md).

## Which system is actually handed over?

Use the full marked surface group Gamma in the [Phase 100](phase100-JOIN1.md)
model, M = N crossed by Gamma, N = B(H_net) tensor L-infinity(circle,m),
with normalized angle measure m. This ambient choice precedes the input.
The [E6 construction](phase105-entry6-joint-arena.md) embeds the two
cyclic experiments for crossing axes. For any additional candidate,
its interval algebra sits in B(H_net) and its subgroup acts there on
the corresponding interval and ledger. The same inclusion works by
restriction of the regular representation (split the group index into
subgroup orbits). We need no minimality result for noncrossing axes.
Selecting the subgroup for a readout would give away the marking.

Write E for extraction of the identity coefficient, equivalently
compression to the identity group coordinate in the regular representation.
It takes values in the full N. Given a common normal matter state rho,
Phi = (rho tensor m) E has the same passive readings whatever name we
attach to it. In particular for any fixed measurement effect A the
probability Phi(A) is identical. This also holds on repeated copies.
Matter unitaries alone leave the ledger marginal unchanged.

This is a control. Equality after the separate interval identifications
of [138](phase138-comparison.md) does **not** prove equality on M.
Indeed two full states could differ on embedded matter observables.
The cyclic observable prescriptions do not by themselves specify a
common input preparation mapping each unknown carrier to a full state.
A universal passive impossibility claim would need more.

## A single common output observable

Suppose the source actually advances the ledger by the unknown g.
With the convention u_g f u_g* = f composed with g inverse, measure
Z(z)=z in Phi(u_g* (.) u_g). This is the ordinary angular measurement,
with cosine and sine computed from the same outcome. A unitary dressing
in N before or after the step makes no difference to this marginal.
For any n >= 1 the nth moment is the circle average of g(z)^n, hence
g(0)^n by its convergent Taylor series. Negative moments are conjugates.
Trigonometric polynomials approximate continuous functions, so w=g(0)
determines the whole one-step output law.

* In one fixed torsion-free discrete embedded Gamma this **separates
  every pair of distinct elements**. If g(0)=h(0), h inverse times g
  is a rotation. A discrete subgroup of rotations is finite (otherwise
  differences accumulate at identity), hence trivial here. Matching to
  the known orbit recovers the element in principle. This uses the
  marked background and exact statistics. It does not identify a word
  from one draw. Each output law has positive density everywhere since
  the circle action is a smooth diffeomorphism.
* Without this background, precompose g by any rotation about zero.
  The output law stays fixed. Take g with real a=2, b=sqrt(3) in the
  convention below and pre-rotate by pi/2. The half-trace changes from
  2 to sqrt(2), both hyperbolic. This example is outside one fixed
  torsion-free group. The output alone has no universal length formula.

## Removing the catalogue

Write g(z)=(a z+b)/(conj(b) z+conj(a)), |a|^2-|b|^2=1.
Two possible experiments use the same angular readout throughout.

1. Compare independent batches after one and two successive applications
   of the same step, with no reset between steps in batch two.
   For w_j = mean Z after j steps, set R_j=|w_j|/sqrt(1-|w_j|^2).
   Since w_j=b_j/conj(a_j), R_j=|b_j|. Matrix squaring gives
   b_2=2 Re(a) b. Thus L=2 acosh(R_2/(2 R_1)) for hyperbolic g.
   A zero denominator or ratio at most one cannot certify a positive
   hyperbolic length. Near the unit circle this inversion is ill-conditioned.
2. Keep a classical record of the input angle and the output angle
   on each trial. For three distinct inputs x_i and corresponding y_i,
   let B(x) have columns (x_1,1) and (x_2,1) multiplied respectively by
   (x_3-x_2)/(x_1-x_2) and (x_1-x_3)/(x_1-x_2).
   This sends infinity, zero and one to the three inputs. Then
   H=B(y) B(x)^(-1) implements g since a fractional linear map fixing
   those three reference points is identity. The scale cancels from
   tr(H)^2/det(H)=4 cosh(L/2)^2. This requires no uniformity if the
   pairs are exact and distinct. The ideal records describe the joint
   law of (Z,g(Z)) on the classical ledger. They require access to the
   same trajectory. No normal point-state preparation is assumed.

Common coordinate conjugation preserves the trace ratio. A change in
coordinates for the moment experiment also needs a uniform preparation
in the new frame. Inversion preserves L, and squaring doubles it.
Length alone therefore neither resolves ties nor certifies primitivity.
The full paired map retains additional information in a fixed frame.

## Where the physical assumption enters

The algebra contains every u_g simultaneously. It supplies no instruction
here that a particular defect automatically applies its own u_g to the
ledger. Conditional on such an interaction the observer can be fixed.
If the observer must choose u_g, the experiment presupposes the answer.
Even a neutral probe would see the imposed motion. No charge, erasure
rate, prime restriction or species selection follows from this readout.
