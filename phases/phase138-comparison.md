# Phase 138B - What survives removing the transport?

23 December 2026 | Proposed argument, unrefereed | [Scope](phase138-premises.md)

## 1. Exact comparison on a common interval

Let phi_i = omega composed with alpha_i on A(I), where the smooth
profile p_i acts on W(f) by multiplication by exp(i integral p_i' f).
This is the [Phase 104 convention](phase104-JOIN4a-prime-derivation.md).
The vacuum Weyl expectation is never zero. Varying the real amplitude
of every test function shows that two functionals agree exactly iff
their derivatives agree on I. Equality of charge alone is weaker.

Suppose phi_2 = phi_1 composed with Ad u for u in A(I). Compose both
sides on the right with alpha_1 inverse. The right side becomes
omega composed with Ad alpha_1(u). The left side is the coherent
state of the difference profile, charge Q_2-Q_1. By the repaired
[Phase 108 obstruction](phase108-JOIN4a2-resolution.md) this is
impossible for unequal charges. Conversely when charges agree, the
difference, shifted by its common endpoint value and extended by zero,
has no jump and belongs to the local one-particle space for the smooth
class used here. The [E4 construction](phase105-Dfus-fusion-binding.md)
implements the difference on A(I). For compact derivative support the
adjusted profile is even compactly supported inside I. Pull the
implementer back by alpha_1 inverse. No enlarged interval is needed.

Thus signed charge classifies exact local unitary orbits **within this
profile family on this fixed algebra**. It does not classify arbitrary
states, full-net representations or physical species. The result uses
the earlier project theorem as an input. It does not identify each
local unitary with a physical time evolution.

## 2. The full modular data and a sampled experiment

Choose the positive half-line coordinate x on I, y=log x. Orient the
coordinate so the chosen geometric flow sends y to y+s, where
s=2 pi t up to a common sign convention. Write S_s f(y)=f(y-s).
For a profile p the modular action is

    sigma^phi_t = Ad W(k_s) sigma^omega_t,   k_s = S_s p - p on I.

Differences are extended by zero. The state-vacuum Connes cocycle
has Weyl part W(k_s) and its canonical scalar is fixed by the state
pair. The adjoint formula alone does not compute that scalar. When
the states agree the *entire* cocycle agrees at every t, including
its scalar. For phi_2=phi_1 composed with Ad u, its exact transformation is

    [D phi_2 : D omega]_t = u* [D phi_1 : D omega]_t sigma^omega_t(u).

This follows from the inner-perturbation and chain rules already used
in Phase 104. The profile-dependent curves need not coincide for states
in the same orbit. There is no additional independent return time in
this full continuous family.

For comparison, the **step-dependent** relative cocycle in Phase 104
task 2 explicitly includes a chosen step length L. Set d=p-S_(-L)p
on I, v=W(-d), and use symplectic form B(f,g)=integral f dg. Then

    c'_t(L) = v* sigma^phi_t(v)
            = exp(i [B(k_s,S_s d) + B(d,S_s d)/2]) W(d-S_s d).

Here the scalar is explicit from Weyl multiplication. This formula
distinguishes the two cocycles without discarding phases. The rate uses
the telescoped d_n=p-S_(-nL)p, not the norm of c'_t(L).

## 3. Cross the rows and columns

Carry any two lifted intervals to the reference interval by separate
orientation-preserving Mobius maps. Choose a single smooth derivative
with compact support there and total Q, and pull it back to both lifts.
The two transported local states are identical on every local test.
The same construction works for a third, withheld length. This is an
existence counterexample to universal recovery, not a proposed law of
preparation. The original surface group is not part of this input.

For each row the continuous dilation group of the reference interval
contains both desired sampling times. Applying E1 independently gives

| Row | Sample L_A | Sample L_B | Per unit of absolute modular time |
|---|---|---|---|
| A | Q^2 L_A/(2 pi) | Q^2 L_B/(2 pi) | Q^2 |
| B | Q^2 L_A/(2 pi) | Q^2 L_B/(2 pi) | Q^2 |

For equal-charge smooth profiles differing by a neutral local label h,
the change in d_n is h-S_(-nL)h with norm bounded by twice the norm
of h by Mobius invariance. Its squared-norm contribution divided by n
vanishes including the cross term by Cauchy-Schwarz. This extends the
reference ramp law to the compact-edge profiles. A second common
interval identification differs by a dilation, which preserves the
vacuum, commutes with the step and preserves the norm. Independent
residual dilations can change the individual states but preserve the
orbit and rate. Doubling a sampling step doubles D. It does not create
a second primitive particle.

## 4. Put the marking back

For a torsion-free discrete surface group Gamma and ordered endpoints
of a known closed axis, conjugate those points to 0 and infinity.
Their pointwise stabilizer in PSL(2,R) acts by positive rescalings.
Log multipliers of the Gamma stabilizer form a discrete nonzero
subgroup of R, hence L0 Z. The least positive log multiplier L0 fixes
the primitive element with that orientation. The ordered endpoints
and embedded group suffice even without a defect state.

Therefore only the native primitive step is admissible at a given
marked axis. The crossed cells are valid local samples but are not
alternative primitive returns of the original marked carrier.
Conjugating intervals separately transports Gamma separately too.
An isometry of a fixed marked surface cannot exchange different
lengths. The common-interval identification proves no such isometry.

The distinction in D is real for each decorated experiment. The
state-only counterexample forgets the marked interval location. If
the local algebra is provided as an embedded interval in a known
surface model, the observer already has geometric side information.
No result here rules out an independently derived state preparation
that encodes more, or observables of the larger coupled algebra.
