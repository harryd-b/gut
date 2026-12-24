# Phase 171 | Does the charged object change its own correlations?

[Protocol](phase171-plan.md) and [derivation](phase171-derivation.md).
Conditional, unrefereed. The added radial theory gives a positive
answer for the ground-state covariance and a negative answer for
a change of leakage at fixed quadratic dynamics. The leading
nonlinear source drives a transient. No self-sustaining loop has
been demonstrated.

![Radial entropy comparison and mean response](../data/phase171/feedback.png)

## The object changes the fluctuation state

[156](phase156-derivation.md) fixes the current primary by minimizing
oscillator energy at a given charge. That choice keeps the oscillator
covariance unchanged. Neither charge nor the erasure reading selects
a different pattern of fluctuations. The separate [161](phase161-equations.md)
extension has a field-dependent restoring force. Canonically quantizing
its radial fluctuations and choosing their ground state gives a
different covariance without adding a weak link.

For two disjoint smooth probes, the radial position correlation
rises from 0.04126 in vacuum to 0.08949 around a unit winding.
Charge reversal preserves it. These are normalized equal-time
correlations. They measure neither energy flow nor a causal influence.

| Cut radius | Free entropy | Charged entropy | Difference | Free vs charged lowest modular spacing |
|---:|---:|---:|---:|---:|
| 0.5 | 0.57958 | 0.69234 | +0.11277 | 1.7740 vs 1.5644 |
| 1 | 0.69500 | 0.76085 | +0.06585 | 1.5772 vs 1.4832 |
| 2 | 0.81047 | 0.82243 | +0.01196 | 1.4198 vs 1.4065 |

[Matched cuts](../data/phase171/cuts.csv) at step .01 and wall 18
in natural entropy units. The absolute entropies grow on refinement.
The differences vary much less. At radius one the difference runs
from 0.06579 to 0.06585 across three meshes. The modular spacings
also depend on the cutoff. Their change is insufficient to infer
a physical time dilation.

## Does a change of correlations slow escape?

Keep the same charged background. Squeeze a smooth inner mode to
multiply its field variance by four or one quarter without changing
its mean or total charge. These are imposed tests, not derived
stationary alternatives. The additional energy leaves the core
in both cases.

| Squeeze | Excess fraction at t=3 | At t=6 | At t=12 |
|---:|---:|---:|---:|
| 2 | 0.001147 | 5.48e-6 | 4.28e-10 |
| 0.5 | 0.002483 | 4.32e-5 | 1.05e-9 |

[Pulse history](../data/phase171/pulses.csv), finest grid with wall
18. Tiny late tails depend on resolution. The coarse free controls
and occasional negative local excess illustrate why late samples
are unsuitable for a lifetime fit. The code checks total excess
conservation within 1e-8 relative. The response to a further impulse
is independent of covariance by the canonical commutator. The same
[168](phase168-results.md) broad outgoing pole remains. Changing
the preparation changes which waves are populated.

## Can fluctuations act back on the field?

Yes, at the first nonlinear order. For a fixed smooth preparation
the [induced mean](../data/phase171/source.csv) rises and fades.
The sampled peak magnitudes at x=0.4 are 0.520 and 0.646 in scaled
units. Both are below 7e-6 in magnitude by time 12 on the finest
mesh. At step .02 the corresponding peaks are 0.519 and 0.650.
Halving the time step on the finest spatial grid changes each peak
by less than 0.5%. The calculation includes a driving force from
the changed covariance but no repeated feedback into the generator.

An absolute correction is a separate problem. At x=0.4 the [local
variance density](../data/phase171/local.csv) rises from 0.697 to
0.807 to 0.917 as the spacing halves. The increment is consistent
with logarithmic sensitivity. Subtracting two smooth preparations
on the same background controls this particular difference. It
does not establish a renormalized quantum theory.

## What to test next

Ask whether a stationary correction to the *response operator* can
be predicted without another input. Derive the short-distance terms
of the radial fluctuation energy, identify what can be absorbed into
the existing stiffness and electric coupling, and check the residual
dependence on the subtraction scale before attempting a new pole.
If a new coefficient is required, record that loss of predictivity.
The radial theory is still distinct from the original current net.
No electron interpretation or physical decay time is claimed.

## Reproduction

Run at the repository root with Python, NumPy, SciPy and Matplotlib.

```powershell
$env:OPENBLAS_NUM_THREADS='1'
$env:OMP_NUM_THREADS='1'
python -B scripts/phase171.py data/phase171
python -B scripts/phase171_source.py data/phase171
python -B scripts/phase171_plot.py data/phase171
```

The [Gaussian calculation](../scripts/phase171.py), supplementary
source calculation and [plot](../scripts/phase171_plot.py) reproduced
four CSVs and one PNG byte for byte at 4b01d00 in a fresh checkout.
