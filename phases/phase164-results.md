# Phase 164 | What is oscillating?

[Plan](phase164-plan.md) and [proofs](phase164-derivation.md).
Conditional, unrefereed. An observable can oscillate relative to a
fixed detector while intrinsic lengths and full information cost
stay constant in their respective tests. No oscillating spatial
metric or physical mass has been derived.

![Detector and gap response](../data/phase164/comparison.png)

## Geometry

Pushing forward both the metric and the markers preserves distances.
A fixed gradient can see exponential stretching or contraction.
Returning to the moving frame cancels the drift exactly, including
in the wave equation. [All three stiffness choices](../data/phase164/frame.csv)
survive, with no new oscillation. A time-dependent coefficient in a
coordinate expression is insufficient evidence for new dynamics.

For the canonical boundary flows of [103](phase103-JOIN3c-census-closed.md),
the scalar metric recovered by two commutators with position functions
stays fixed whenever the spatial operator moves by conjugation and
the stated domain assumptions hold. This tests distances even when
the position labels do not move. It is conditional on that definition
of metric and restricted to the fixed base.

## Relative response with one modular clock

In the finite control, a charge-neutral disturbance evolves under
the joint reference clock. The first bit is held fixed as a detector.
Each reference has identical local marginals and charge statistics.
The signed response per unit perturbation oscillates, although a
probe transported with the disturbance reads a constant.

| Joint coherence c | Reference | Joint angular frequency | Peak absolute response |
|---:|---|---:|---:|
| 0 | Separable | 1.6094 | 0 |
| 0.10 | Separable | 1.8071 | 0.7428 |
| 0.125 | Separability boundary | 1.9248 | 0.8944 |
| 0.20 | Entangled | 2.5396 | 1.2494 |
| 0.25 | Entangled | 3.5255 | 1.4142 |

At zero coherence the joint transition is invisible to this detector.
The frequency varies continuously through the entanglement threshold.
The joint state supplies the eigenvalue ratio that determines it.
The table changes the reference state between experiments. It does
not describe five fields coexisting in a single vacuum.

Full relative entropy curvature is conserved. Restricted curvature
oscillates at twice the signed frequency because it squares the
response. The largest absolute [finite difference](../data/phase164/probe.csv)
error across both curvatures falls from 7.61e-5 to 1.91e-5 or less
when the step halves. Entanglement is unnecessary for this effect.
The fixed-charge erasure cost has no restoring variation here.
An oscillator energy can be reconstructed using the known motion,
which supplies no independent prediction for inertia or b.

## Does the project's continuous clock show the same phenomenon?

Use the [150](phase150-spectrum.md) two-window gap observable.
A cosine matched at zero through its second derivative predicts
a correlation of one at its first full period.

| Existing windows | Inferred period | Actual correlation then | Variance of squared frequency |
|---|---:|---:|---:|
| Development | 3.47613 | 0.0015401 | 42.1172 |
| Second pair | 3.53732 | 0.0016278 | 39.5336 |

[Quadrature](../data/phase164/gap.csv) agrees within 2e-11 in the
reported quantities across the two resolutions. This is dephasing
of a continuous spectrum under the assumed unitary evolution.
The correlation is neither remaining energy nor a probability.
A single sharp oscillator fails for this observable. A field with
a definite mass can still have a continuous spectrum over momentum.

## Implication for field selection

The remaining physical test is whether the **same state and clock**
support a common dispersion relation across different spatial probes.
First establish a spatial translation generator and its relation to
the modular evolution. Then resolve response jointly in frequency
and momentum and test for a probe-independent rest gap. If all
available translations are chiral or fail to commute with the clock,
stop before fitting a mass. Reuse [134](phase134-results.md) and
[156](phase156-derivation.md) as exclusions. A finite detector line
alone cannot answer this question.

## Reproduce

From the repository root with Python, NumPy, SciPy and Matplotlib run

```powershell
$env:OPENBLAS_NUM_THREADS='1'
$env:OMP_NUM_THREADS='1'
python -B scripts/phase164.py data/phase164
python -B scripts/phase164_plot.py data/phase164
```

[Calculations](../scripts/phase164.py) and [plot](../scripts/phase164_plot.py).
Numerical agreement checks the implementation of the assumed models.
