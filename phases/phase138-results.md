# Phase 138 - The primitive step supplies the length distinction

23 December 2026 | Unrefereed | [Plan](phase138-plan.md) |
[Inputs](phase138-premises.md) | [Proof](phase138-comparison.md) |
[Geometry](phase138-geometry.md) | [Code](../scripts/phase138_controls.py) |
[Data](../data/phase138.csv)

**Decision.** The Phase 110 geometric family survives. For the same
nonzero charge, the length-dependent difference in the E1 rate follows
the selected step. An unmarked interval state need not carry this
information. In a known marked geometry the axis endpoints and group
already fix the primitive return. These are different experiments.

## Crossed comparison

The entries are growth rates per sample at unit charge, computed from
finite norm differences. A and B are distinct smooth profiles with the
same total charge, transported to the same vacuum interval.

| Profile | Step A, L=3.057142 | Step B, L=10.790018 | Common modular time 1 | Third step, L=17.041898 |
|---|---:|---:|---:|---:|
| A | 0.486559 | 1.717285 | 1.000000 | 2.712302 |
| B | 0.486559 | 1.717285 | 1.000000 | 2.712302 |

In contrast, the first-step squared norms at step A were 0.507369 and
0.534832. The step-relative cocycle phases at log displacement 0.43
were 0.003902 and 0.003757 radians. A finite response can distinguish
these preparations. The profiles are interchangeable by local dressing,
and the same profile can be used in both rows. In that control even the
full state-vacuum cocycle is identical. Profile discrimination therefore
cannot give a universal classifier of carrier length.

All cells are valid boundary samples. Only the native diagonal represents
the selected primitive deck returns on the original marked carriers.
The off-diagonal cells are not alternative physical loops on those axes.
In particular this experiment does not turn A into B by a local operation.

## Numerical method and controls

Set x=exp(y) on the positive half-line. Use a normal cumulative distribution
as ramp A, a mixture of two as B, a difference for the neutral control
and twice A for double charge. They approach constants flatly at the
interval ends in x. The restrictions admit smooth continuation on the
complement. The analytic argument also admits compact interior edges.

For a step L form f(y)=p(y)-p(y+nL). Transform the [Phase 104](phase104-JOIN4a-prime-derivation.md)
Gagliardo norm to log coordinates. The positive-positive kernel becomes
1/(4 sinh^2((y-z)/2)). The two opposite-side integrals give 2 integral
f^2 dy. Add and divide by 4 pi. For autocorrelation R(u), integrate
2(R(0)-R(u)) against the kernel in the difference variable. Use FFT
linear correlation, the derivative limit at zero and truncate at |u|=40.
Estimate the slope by subtracting the n=8 value from n=16 and dividing
by eight. This is an asymptotic check, not a one-step equality.

The five profiles including the identical copy, at five times each,
gave maximum absolute discrepancy below 2e-11 at mesh 0.01. The script
also checks mesh 0.02, a residual log translation 0.731, composition of
the relative cocycle at displacements 0.43 and 0.81, a neutral slope
of zero, a fourfold slope for doubled charge and a twofold slope for
a doubled step. The third length was withheld from the two-by-two
comparison, not an independent experimental dataset. The cocycle check
tests the analytic formula and its composition, not independent recovery
of an unknown transformation.

Run from the repository root with NumPy and SciPy

    python -B scripts/phase138_controls.py --out data/phase138.csv

## Proposed clarifications to the predictions ledger

The [original ledger](../planning/PREDICTIONS-LEDGER-2026-07-26-dictionary-era.md)
is unchanged. These are proposed scope corrections pending review.

* P1. Retain exact local charge protection under the Phase 108
  hypotheses. It does not prove numerical length recovery.
* P7. Retain totals-only fusion in the registered operation class.
  It does not exclude every species-changing dynamics.
* P11. Homologous carriers at fixed nonzero charge and framing can
  share signed class readings and differ in E1 **per native primitive
  return**. This is a distinction of the state equipped with its
  geometric transport. A distinct species or a distinct local orbit
  for each length is not established.
* P12. The seven entries complete the planned dictionary at their
  respective levels. The cited exact-orbit theorem does not prove
  that the list exhausts all observables or determines all states.
  For the restricted smooth family modulo exact local unitaries on a
  common interval, signed charge suffices. This narrower claim has
  a specified equivalence relation.

## Consequence for the research programme

No carrier-to-mass calculation follows from the local charge orbit
alone. To test a joint-system interpretation, demand one fixed observable
in the coupled algebra that recovers the primitive step from the
available state and common background without choosing a different
transport unitary for each input. First audit whether the coupled
algebra even places both candidates in one representation with a
common measurement rule. If choosing the representation already
specifies the carrier, report that dependency before fitting any masses.
