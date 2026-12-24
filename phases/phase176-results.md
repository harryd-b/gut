# Phase 176 | The twist converts waves but does not appear to trap them

No freely ringing magnetic dipole passed the [registered test](phase176-plan.md).
The exact zero mode changes the orientation of the charged sphere.
It supplies no periodic clock. The [derivation](phase176-derivation.md)
also excludes a localized positive-frequency normal mode for the
linear flat axial dipole. The numerical test below addresses damped
resonances separately.

## How much energy changes channel?

For a unit incident axial sigma wave, the fraction of outgoing energy
in the Maxwell channel is given below. Reciprocity gives the same
fraction for the reverse experiment. Frequencies use the distant flat
time in units of the Phase 161 length.

| k | Conversion | Total delay in length units |
|---:|---:|---:|
| 1 | 1.35% | -0.597 |
| 1.395 | 3.99% | -0.576 |
| 1.51 | 5.04% | -0.575 |
| 2 | 10.36% | -0.588 |
| 4 | 15.11% | -0.607 |
| 8 | 28.32% | -0.470 |

The maximum conversion occurs at the upper endpoint. The sole interior
delay maximum with prominence at least 0.05 is at 1.51 on both grids.
It remains negative relative to free propagation. These are scattering
fractions for incident waves. They give no spontaneous emission rate
for a stationary charged object.

## Direct outgoing test

Write $k=\omega-i\gamma$. The number of cycles per amplitude e-fold
is $\omega/(2\pi\gamma)$. The main box covers all candidates with at
least ten cycles in its real-frequency interval. The deeper check
covers the delay feature and the earlier radial resonance location.

| Frequency interval | Damping interval | Pole count, coarse | Pole count, fine |
|---|---|---:|---:|
| 0.15 to 4 | 0 to 0.15 | 0 | 0 |
| 0.85 to 2.4 | 0 to 0.95 | 0 | 0 |
| Radial control, 0.85 to 2.4 | 0 to 0.95 | 1 | 1 |

The [counts](../data/phase176/counts.csv) use two matching radii,
ray lengths, angles and grids. The minimum determinant magnitude
on the main boundary was 0.00166. The largest phase increment fell
from 0.250 radians or less to 0.133 or less on refinement. The free
determinant differed from unity by less than 0.000024. These are
sampled contours, with no guarantee against unresolved structure.
The near-zero region, frequencies above 4 and most strongly damped
poles remain outside the direct count.

## Checks and implications

The sigma and electromagnetic inertia contributions were 0.202336636
and 0.068937783, matching [161](../data/phase161/moment.csv).
The [coarse](../data/phase176/scan12.csv) and
[fine](../data/phase176/scan24.csv) scans used radii 12 and 24,
radial steps 0.005 and 0.0025, and frequency steps 0.01 and 0.005.
Absolute differences at shared samples were below 2.1e-7 in conversion
and 6.9e-5 in delay. Flux and reciprocity residuals were below 1.5e-7.
The free scattering matrix differed from identity by less than 1.3e-6.

The imposed twist of [175](phase175-results.md) can radiate at a
frequency supplied by a drive. Once the drive is removed, this search
finds no persistent nonzero frequency to slow down. Angular momentum
two is a distinct test. A quadrupole stretch costs static energy even
for a uniform deformation, unlike rigid reorientation. Its electric
sector requires the Gauss constraint and both allowed sigma orbital
components. A restoring cost alone cannot guarantee trapping.

## Reproduction

From the repository root with NumPy and SciPy run

~~~powershell
$env:OPENBLAS_NUM_THREADS='1'
$env:OMP_NUM_THREADS='1'
python -B scripts/phase176.py data/phase176
python -B scripts/phase176_poles.py data/phase176
~~~

All three CSV files reproduced byte for byte from a detached checkout
of 83560ec. The model is classical and unrefereed. There is no
identification with an observed particle or a measured lifetime.
