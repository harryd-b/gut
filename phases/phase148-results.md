# Phase 148 | Shared time, entanglement and charge transfer

Unrefereed. [Plan](phase148-plan.md) · [Addendum](phase148-modular.md) ·
[Clock proof](phase148-clock.md) · [Access proof](phase148-access.md) ·
[Predictions](phase148-freeze.md)

## Decision

A common modular parameter does not imply entanglement. The project
vacuum does require entanglement across disjoint windows under stronger
assumptions. In particular the vacuum vector is cyclic for one local
algebra on the global Hilbert space and the other window contains
noncommuting observables. This conclusion holds already at the start
of the modular description. No time evolution or geometric emission
event was needed. Deriving that common state and representation from
the proposed physical clock remains open.

Entanglement still leaves a charge redistribution inaccessible to
deterministic operations generated within separated windows. An
operation spanning the gap can perform it. The model does not compel
the restriction to separated windows. It therefore supplies a conditional
conservation law and no general protection of particle identity.

## What the clocks distinguish

All [finite controls](../data/phase148/clocks.csv) have the same two
local densities diag(3/4,1/4) and hence the same individual clock laws.
Spread is the Hilbert–Schmidt distance of the joint evolution of the
first matrix unit from the first matrix algebra at modular parameter 1.

| State | Spread | Two-setting correlation S | Smallest partial-transpose eigenvalue |
|---|---:|---:|---:|
| Product | 0 within precision | 0 | 0.06250 |
| Classical correlated | 1.01913 | 0 | 0.12500 |
| Separable boundary example | — | 0.75000 | 0 within precision |
| Pure entangled | — | 1.73205 | −0.43301 |
| Noisy entangled | 1.37570 | 1.55885 | −0.37096 |

Dashes indicate singular joint densities. Only local clocks were used
there. The classical control already spreads the observable across both
systems. The sharp separable bound |S| ≤ 0.75 instead requires the specified
marginals and two specified Pauli settings. It is not a bound for the
line detectors. Indeed demanding that the faithful full matrix flow
restrict exactly to both individual flows forces a product in this model.

The [clock proof](phase148-clock.md) separates the chiral vacuum
entanglement argument from this finite test. It uses a possible local
filter with postselection, without a claim about a useful success
probability. No Bell violation, signalling or physical time calibration
was measured. The [103 obstruction](phase103-JOIN3c-census-closed.md)
still applies to motion of the proposed clock base.

## What survives an operation?

| Allowed access | Result |
|---|---|
| One connected interval | A smooth Weyl path connects the endpoints at fixed charge, step and M0. |
| Separated windows with positive gaps | A plateau probe in the larger interval reads a charge unchanged even by deterministic joint channels with Kraus operators in the generated algebra. |
| Separate interior shifts | Moving the right ramp by 0.01 changes M1 by +0.002656 and M2 by −0.000243 while preserving all component integrals. |
| Windows just touching at radius 0.175 | The transporter enters the strong closure. The cutoff construction gives no uniform derivative-energy bound. |
| Overlap at radius 0.19 | Both smooth partitions reconstruct the generator and preserve M0 for each corrected factor within 1e−10. Monotonicity is ensured along simultaneous scaling. |
| Exterior commutant or a connecting corridor | A transporter exists outside the separated generated algebra. Availability as a laboratory operation is unestablished. |

The plateau must be constant across a whole accessible window. Its
transitions need access beyond that window. Signed redistributions
can imitate even the finite detector readings without changing these
plateaux. With nonnegative densities confined to the registered windows,
the two endpoint M1 ranges are disjoint by the analytic bounds.
An unconditional common displacement preserves the random-frame
variance of [147](phase147-results.md). A frame-specific cancellation
would require information the device has not been granted.

## Fresh observations in the conditional model

| k | Left integral | M0 | M1 | M2 | New narrow mean |
|---:|---:|---:|---:|---:|---:|
| −0.625 | 0.328125 | 1.622053 | 0.258562 | 0.755308 | 2.621065 |
| +0.375 | 0.203125 | 1.622053 | 0.444803 | 0.618127 | 1.622564 |

The new ratio is 21/13 as predicted by support. Its vacuum standard
deviation is about 14.99, large compared with the mean difference.
At radius 0.14 both plateau shapes give the same left integrals with
vacuum variances 0.95950 and 1.02995. These are model calculations.

The charged rate per unit length is 0.159155 throughout. The locally
compensated rate vanishes. The relative endpoint current norm squared
is 0.064749. Neutral rotation weight is 12.35886 at both endpoints
and lower inside. Translation means at the endpoints are 2.73513
and 2.36645. The affine path shows no excess above the larger endpoint
for these quadratic costs. Translation mean is not conserved along
this path. No assumption of free implementation is justified.

## Reproduction and data key

From the repository root with the Phase 147 environment

```powershell
$env:OPENBLAS_NUM_THREADS="1"
$env:OMP_NUM_THREADS="1"
python -B scripts/phase148_clocks.py data/phase148
python -B scripts/phase148_access.py dev data/phase148
python -B scripts/phase148_access.py fresh data/phase148
```

All 48 [development](../data/phase148/dev.csv) and 26 [fresh](../data/phase148/fresh.csv)
final rows passed at order 256. Maximum scaled gap below 1.14e−14,
last change below 8.76e−15. Orders 64 and 128 were retained. All
reported nonzero profile differences clear the frozen numerical
thresholds. A detached checkout at 6078879 reproduced all three CSVs
byte for byte. The finite clock checks use separate matrix assertions.

| Row | Direct and comparison | Auxiliary columns in order, trailing unused zeros |
|---|---|---|
| mean | Profile and commutator | Vacuum variance, initial mean, slope, M0 residual |
| charge | Total rise and unit target | Left, centre, right, compensated total |
| rate | Charged E1/L and formula | Neutral E1/L, generator variance, relative norm squared |
| rotation, translation | Neutral profile and affine calculation | Relative cost, rise-only contribution |
| interior | Change from right shift and commutator | Vacuum variance |
| plateau | Direct and integration by parts | Variance, expected integral, vacuum Weyl magnitude |
| chain | Reconstruction residual and zero | Max calibration residual, peak generator magnitude |

## Next discriminator

The missing physical choice is which operations a clock-bound observer
can actually perform. Test whether the existing preparation and timing
rules independently permit a charge transporter in the exterior
commutant, or only operations generated inside the windows. The vacuum
supports entanglement in either description. Choosing the smaller
operation set solely to protect the desired label would be circular.
