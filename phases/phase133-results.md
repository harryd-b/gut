# Phase 133 - Does observation have to be irreducible?

23 December 2026 | Unrefereed | [Plan](phase133-plan.md) |
[Audit](phase133-audit.md) | [Derivation](phase133-instruments.md)

**Decision. No prime selection from the three audited conditions.**
The neutral marked current algebra admits an arbitrary-order spectral
readout under explicit preparation and measurement assumptions. The
physical question remains open because the framework does not derive
the carrier coupling, accessible instrument or elementary resource unit.

## Observations and controls

The original zero in the plan was wrong. Against b the word ac^-1
gives +2. The corrected ac gives zero. A further control a^2cd gives
zero with two crossings. All three have primitive homology, which rules
out a proper power. The w_n words are primitive by the free retraction
in [Phase 132](phase132-results.md). These are mathematical carriers.
Equal nonzero charges, including for the reverse path, are test choices.
The w_3 input covers residue 3 independently of reversal.

| Source | Signed K | Unsigned crossings | E1 per squared charge | Mod 4 | Parity |
|---|---:|---:|---:|---:|---:|
| ac | 0 | 0 | 0.77937 | 0 | 0 |
| a^2cd | 0 | 2 | 1.51690 | 0 | 0 |
| ac^-1 | 2 | 2 | 0.77937 | 2 | 0 |
| w_2 | 2 | 2 | 1.34277 | 2 | 0 |
| a | 1 | 1 | 0.48656 | 1 | 1 |
| a^-1 | -1 | 1 | 0.48656 | 3 | 1 |

Direct translated-segment enumeration on the regular surface agreed
at both offsets. The six marked signs were also checked from generator
counts on all thirteen shapes. A signed-only readout cannot tell
cancellation from no crossings. A separate unsigned counter can do so
in the simulation. No physical unsigned counter was derived.

[Data](../data/phase133.csv) use a/c for ac^-1 and -a for a^-1.
Blank unsigned counts mean uncomputed. Blank parity means parity is
not a function of the residue for odd N. The recorded E1 value is
length divided by 2 pi for the interval-local carrier, not detector
entropy. The table exhibits both unequal rates at equal K and equal
rates at unequal K. The rate alone cannot specify the measured residue.

## Conditional numerical benchmark

[Code](../scripts/phase133_controls.py) tests 14 words at each order
2,3,4,5,6,9. All 84 input/order combinations passed at transport
parameters 0, 0.37 and -1.2. Each order covered every residue and
the recurrences 0 vs N and 1 vs N+1. The separate irrational-angle
control produced 12 distinct pairs of binary laws for 12 distinct K.
These are deterministic checks of constructed models, not empirical
samples or a numerical proof of the infinite statement.

The finite benchmark grants one N-state neutral pointer prepared at
zero, a shift by K and one projective readout per trial. It supplies K
as input. Its transport uses the diagonal state proportional to exp(-j)
on pointer positions j. Transforming a shift by this flow preserves
the probabilities. The full conditional output is the indicated basis
state. Grouping and direct projection agree for definite bins. A coherent
control distinguishes their state updates. For even N the alternative
scaled interaction uses N/2 times the exponent. Reset to zero between
trials is assumed with cost unknown. The separate spectral derivation
uses marked current profiles and does not need a shift indexed by K.

## Removing assumptions one at a time

Use the same order-four marked construction, charge sector and input
throughout. A witness satisfying all algebraic conditions also satisfies
each subset by inclusion. No extra simulated trials are implied.

| Conditions retained | Does order four survive? | Reason |
|---|---|---|
| Carrier E1, moving covariance, charge balance | Yes | Coarse and fine projections exist at the same carrier rate |
| Omit E1 | Yes | The construction uses no rate threshold |
| Omit moving covariance | Yes | The untransported instrument already suffices |
| Omit charge balance | Yes | Neutral operations are still permitted |
| Replace moving covariance by evolution solely inside a fixed finite classical pointer | No nontrivial pointer dynamics | Continuity fixes every pointer projection, including prime orders |

No row tests a physical cost bound for reset. Such a bound, an admissible
clock and a rule relating E1 to detector resources are missing. Treating
these as free would overstate the result.

## Decision ledger

| Question | Finding |
|---|---|
| Does an elementary physical class observation exist? | Unestablished. The first gap is an allowed carrier-to-probe coupling. |
| Must the output be additive? | K is additive. An arbitrary recording of it need not preserve addition. Grouping three labels into two is possible even at prime order. |
| Must it be finite? | No algebraic argument forces a rational angle. Statistical access differs from exact single-use access. |
| Must a finite cyclic record have no proper nontrivial additive quotient? | No under the audited algebraic tests. Order four retains a parity quotient. |
| Are physical elementary composite observations established? | No. The extra operational assumptions and divisibility of Weyl interactions prevent that inference. |

**Next discriminator.** Fix one local region and one independently
specified preparation budget. Ask whether the initial arc state and
the four spectral projections can be prepared and measured by allowed
neutral local operations at finite cost. Compare two and three under
the same rules. First derive that budget or report its absence. A
restriction selected by the desired number of bins would be circular.

Reproduce from the repository root with NumPy and SciPy

    python -B scripts/phase131_checks.py
    python -B scripts/phase133_controls.py --out data/phase133.csv
