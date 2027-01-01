# Phase 150 | The price of a rapid charge transfer

Unrefereed. [Plan](phase150-plan.md) · [Access audit](phase150-audit.md) ·
[Spectrum](phase150-spectrum.md) · [Energy forms](phase150-energy.md) ·
[Frozen predictions](phase150-freeze.md) · [Positivity extension](phase150-monotone.md)

## Decision

In the two-setting current model a fixed transfer costs order 1/|s|
in input norm and order 1/s² in either positive excitation energy.
Halving a sufficiently short modular delay approximately quadruples
the optimized energy. The generators pricing these excitations do
not drive the assumed modular evolution. The project still has no
laboratory energy–time law or physical selection of that clock.

A receiver inside the other window responds under the assumed joint
evolution. Separated operations alone give exactly zero change even
with the entangled vacuum. No geometric bridge, traversability,
microscopic length or faster-than-light communication was established.

## 1. What the receiver can see

Use the imaginary Weyl effect in [the audit](phase150-audit.md).
The sender toggles the fixed unit bump. The receiver uses a bump
scaled to unit vacuum variance. Its initial probability is 1/2.
The plateau and the receiver are different instruments.

| Clock and setting | Change in extended plateau | Change in right probability |
|---|---:|---:|
| Separated deterministic operations in M | 0 | 0 |
| N at zero delay | 0 | 0 |
| N, development s=0.25 | −1.223008 | −0.067800 |
| N, fresh s=0.09375 | −0.606199 | −0.073520 |
| N, fresh s=0.00146484375 | −0.010871 | −0.000764 |

The signed plateau shifts here are unit-gain responses, not fractional
probabilities. The actual discrete O shift misses the receiver. A
passive common translation cannot create a commutator. The N calculation
grants effective operations extending beyond the sender at comparison
time. Before calling that a physical channel one must show how a
sender with access to one window can choose the operation using
independently available dynamics. No such controller or causal cone
has been derived. The current model itself produces the conditional
numbers, so there is no discriminator for a wormhole in these data.

## 2. Energy optimization

For the separate charge test fix the left decrement at 1/4. The table
gives limits of the scaled delayed-pulse prices for the two geometries.
The first three columns after geometry grant both windows. The last
column restricts the delayed input to the left window.

| Log centres and radius | Norm × abs(s) | Line energy × s² | Rotation energy × s² | Left-only line energy × s² |
|---|---:|---:|---:|---:|
| ±0.35, 0.10 | 0.126727 | 0.335735 | 0.376970 | 0.999096 |
| ±0.42, 0.115 | 0.130246 | 0.301419 | 0.355765 | 0.985006 |

The last two positive delays give effective inverse powers 1.0000,
2.0003 and 2.0000 in development and 1.0000, 2.0006 and 2.0000 on
the fresh geometry. The limiting coefficients follow from the
spectral moment and dual energy calculation. They were not fitted.
Only interval geometry on one boundary line was varied.

The norm-minimizing profile has inverse-square-root derivative tails
and infinite energy in these forms. Optimizing energy separately gives
finite prices for nonzero delays. For a full fixed endpoint the second
pulse cancels a large part of the first. The proposed leading summed
price is twice the single-pulse coefficient when both inputs are
available. This is an asymptotic argument. The finite-delay data price
the delayed component only. They exclude switching work and clock cost.

With a unit line-energy budget, the best gap response at the shortest
fresh delay is about 0.000667, well below 0.25. A single Dirichlet
mode per window supplies about 98.2% of the fresh squared response
per unit energy in the short-delay limit. This mode cutoff constrains
spatial profiles, not the available speed of the electronics. The
fixed-pulse and optimum comparisons are in the results CSVs.

## 3. What changes if the intermediate charge density stays positive?

A post-freeze analytic bound gives a different result. Impose a
nonnegative intermediate rise in the interaction picture and allow
only two intervention times. The initial operation can redistribute
only the existing charge within each component. This gives a uniform
upper bound on the amount the second operation can complete at short
delay even if energy is unlimited. For the smooth endpoint ramps of
half-width 0.075 centred on the corresponding windows, the necessary
absolute delays exceed 0.00952 and 0.00934 respectively (rounded down).
These are conservative lower bounds, not attainable times. The fresh
endpoint is recentered with the windows. The shorter signed-control
examples therefore cannot be interpreted as positive intermediate
transfers in this protocol.

This restriction is extra. Signed coherent currents in the model
do not generally obey it. A physical positivity principle and the
effect of more intervention times remain open.

## 4. Speed limits and what would falsify the model

For a fixed state overlap, a fixed local displacement can suffice
without moving any charge. The constrained task above fixes much
more than overlap. For comparison see [Deffner and Campbell](https://arxiv.org/abs/1705.08023).
The Mandelstam–Tamm comparison needs the time integral of the energy
spread of the actual generator for the state path. Margolus–Levitin
requires the relevant energy above a lower bound and appropriate
evolution and target assumptions. Here s is dimensionless, the
modular generator is signed, and neither positive generator includes
the complete switching dynamics. Multiplying the calculated energy
by |s| gives a divergence, not a measured constant proportional to
hbar. This is no contradiction of either speed limit.

If a calibrated implementation supplies the N evolution, identical
profiles and the two readouts, a null right response at the fresh
setting with uncertainty well below 0.0735 would reject that assignment.
A nonzero response under a certified strictly separated deterministic
operation would instead challenge the assumed commutation or access
model. Check hidden joint control and ordinary communication first.
No experiment has been performed.

## Reproduction and limitations

Run from the repository root in the Phase 149 Python environment.

```powershell
$env:OPENBLAS_NUM_THREADS="1"
$env:OMP_NUM_THREADS="1"
python -B scripts/phase150_run.py dev data/phase150
python -B scripts/phase150_run.py fresh data/phase150
python -B scripts/phase150_bound.py data/phase150
python -B scripts/phase150_check.py data/phase150
```

[Development](../data/phase150/dev_results.csv) and [fresh](../data/phase150/fresh_results.csv)
zero-time cost rows are scaled limits. No finite pulse achieves the
nonzero transfer at zero delay. The last pair in each file is the O
parameter applied hypothetically to N. Steps files include all
refinements. Both runs passed at order 256. Maximum final scaled
order change below 2.82e−12 and cutoff change below 9.86e−12.
The high-frequency Gauss panel order is capped at 128 above cutoff
32 while spatial and Mehler orders continue to 256. The independent
second moment and direct static covariance checks agreed within
7e−13 at final resolution. An initial missing factor of two in the
signed moment was corrected before the freeze. [Frame checks](../data/phase150/frames.csv)
include passive shifts and both plateau transitions.

Clean detached checkouts at 8de10b7 and 6c73c3e reproduced the eight
primary and two supplementary CSVs byte for byte. The numerical
checks use common analytic premises. They do not independently prove
the spectral multiplicity, endpoint domain or optimal-control claims.
These need mathematical review before use as established results.

The next physical question is whether any independently defined
positive density in the project enforces the monotone restriction.
Test that on existing preparations and allowed operations before
assuming a minimum duration or converting it into a lifetime.
