# Phase 183 | Short local lifetime, long distant lifetime

The distinction is real in the static curved model. The most compact
background tested gives a factor of about 1100 between a near-center
clock and the distant clock. Each counts the same number of cycles
of the same damped mode. The separate modular calculation finds no
consistent position-dependent clock of the proposed local form.

[Plan](phase183-plan.md) · [Derivation and assumptions](phase183-derivation.md)

## One event interval, four clock readings

At coupling 0.4178 take the time for the [182](phase182-results.md)
live radial amplitude to fall to 1/e. Time and angular frequency use
the model's length and inverse length units.

| Static clock | Proper time per distant unit | Local angular frequency | Local elapsed time |
|---|---:|---:|---:|
| Near center | 0.0009090 | 1.7770 | 1.451e15 |
| Half the charge enclosed | 0.0009435 | 1.7119 | 1.507e15 |
| Outer optical maximum | 0.5000 | 0.003231 | 7.983e17 |
| Infinity | 1 | 0.001615 | 1.597e18 |

All give about 4.10e14 cycles by the stationary conversion law.
The [two](../data/phase183/clock_coarse.csv) [grids](../data/phase183/clock_fine.csv)
agree in clock ratios within 1e-8 relative at the sampled markers.
This is a conversion of one computed pole, not four independent
measurements of damping.

If an interval lasted 13.8 billion years at infinity, the center
would experience about 12.54 million years at this ratio. That
illustration assumes a static background throughout. The actual
mode with one elementary charge gives about 1.14e-26 seconds at
infinity and 1.03e-29 seconds near the center. The static mass is
about 0.085 Planck masses. This is not electron gravity.

Holding a hypothetical distant electron phase frequency of
1.236e20 Hz fixed would require about 1.359e23 Hz locally at
the center. The same 5.38e37 cycles would still have to elapse
over a cosmic age. An assigned clock factor alone cannot remove
the factor of 1.31e23 between that target and this radial mode's
cycle count. Identifying rest energy with a radiating phase remains
an assumption. A spatial barrier could alter the mode itself, as
in 182, independently of converting one observer's units to another's.

## Does the charged state generate that clock?

The reduced Gaussian state produces definite modular velocities.
The [best sitewise multipliers](../data/phase183/rates.csv) depend
on the observed region and the variation being applied. Here are
the three-mode results for spacing 0.005 and wall 18. The final
column compares the charged/free ratios at 0.4 and 0.2, cancelling
one arbitrary time calibration per cut.

| Nominal cut | Free fit error | Charged fit error | Charged/free at 0.2 | Relative shape |
|---|---:|---:|---:|---:|
| 0.5 | 0.000361% | 1.383% | 0.805 | 1.121 |
| 1 | 0.000179% | 1.398% | 1.021 | 1.040 |
| 2 | 0.00142% | 0.123% | 1.127 | 1.009 |

[All fits](../data/phase183/locality.csv) are finite-resolution
tests on a few directions. The residuals alone do not prove a
continuum obstruction. A separate [covariance check](../data/phase183/stationarity.csv)
gives a required slope-ratio product of 0.67028 in the charged state
versus the required value one. The free control gives 0.99995.
The local short-distance argument in the derivation explains why
a smooth nonconstant weighting of the original energy cannot
preserve this charged ground-state covariance.

The curved calculation assumes Einstein gravity. The modular test
uses the flat charged Gaussian state. Together they show what a
clock can do and where the proposed derivation fails. They do not
implement repeated state-dependent feedback. No law has emerged
that selects a particular geometry or mass. A sharper next question
is whether a conserved internal phase can advance while the stress
and charge current stay stationary, suppressing radiation at source.

## Reproduction

Run from the repository root with NumPy and SciPy.

~~~powershell
$env:OPENBLAS_NUM_THREADS='1'
$env:OMP_NUM_THREADS='1'
python -B scripts/phase183_clocks.py data/phase183 coarse
python -B scripts/phase183_clocks.py data/phase183 fine
python -B scripts/phase183_modular.py data/phase183
python -B scripts/phase183_stationary.py data/phase183
~~~

All five CSV files reproduced byte for byte from a detached checkout
of c1f5caa. The analysis is conditional and unrefereed.
