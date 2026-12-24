# Phase 167 | One charge, how many persistent shapes?

[Plan](phase167-plan.md) and [derivation](phase167-derivation.md).
Unrefereed numerical search in the added [161 theory](phase161-results.md).
All 18 main minimizations and nine supplementary runs found a
spherical endpoint within numerical resolution. No distinct second
static minimum survived. This result concerns a restricted family of
fields. It establishes neither uniqueness nor a relaxation time.

![Signed shell charge in a meridional slice](../data/phase167/shapes.png)

Four starting shapes and the reference sphere approached by the
main runs. The image shows signed charge per log radius and normalized
solid angle on a common symmetric logarithmic scale. Each square
spans 3.3 radial units across. The side-by-side views are separate
configurations. They are not frames from a dynamical simulation.

## Main search

All energies use |g| f as the unit. The gradients, electric response
and coupling are shared. The table uses the finest runs reevaluated
with 48 as the highest electric multipole. Integrated absolute charge
exceeding one measures cancellation between regions of opposite sign.

| Start | Energy before | Absolute charge before | Energy after |
|---|---:|---:|---:|
| Reference sphere | 2.35189 | 1.0000 | 2.35189 |
| Polar stretch | 3.24682 | 1.0004 | 2.35189 |
| Equatorial stretch | 3.24336 | 1.0015 | 2.35189 |
| Fourth harmonic | 3.93658 | 1.0001 | 2.35189 |
| Angular fold | 3.27738 | 1.5655 | 2.35189 |
| Reversed radial layer | 8.25254 | 2.7881 | 2.35189 |

[Starts](../data/phase167/starts.csv) and [minima](../data/phase167/minima.csv).
The last two starts test substantial charge redistribution. Both
returned to the same energy as the much milder distortions. The
largest final weighted chord distance from the reference was below
7e-8 across the main search. The [interpolation check](../data/phase167/paths.csv)
therefore covers only tiny endpoint differences. There was no
distinct endpoint requiring a curvature or barrier test.

## Could the reference have forced the answer?

The main expansion fixes the remote tails of the known solution.
In a [supplementary search](../data/phase167/independent.csv) an
analytic trial supplied the tails and all starting data. Each row
combines the unperturbed trial, angular fold and reversed layer,
which agreed in energy within 2e-14 at that level.

| Coefficients | Refined energy | Weighted distance to 161 |
|---:|---:|---:|
| 55 | 2.35255852 | 0.00604 |
| 105 | 2.35193449 | 0.000595 |
| 171 | 2.35197124 | 0.000624 |

Agreement is within 0.03% of the 161 result throughout. The last
increase in basis size slightly worsened agreement. The bases are
not nested, and residual radial error remains. The finer supplementary
virial residual is about 0.00066. No angular electric contribution
above 5e-15 in IC survived across either study. These small radial
differences provide no evidence of a separate mass.

## Checks and interpretation

* All 27 optimizations reported convergence. Across endpoints on
  refined grids, degree error was below 5e-10, the largest normalized
  gradient component below 1.4e-7 and energy changes on quadrature
  refinement below 1.6e-7 in absolute units. Directional differences
  at the main starts agreed with automatic gradients within 1.6e-10.
* An independent static argument excludes stabilization by a smooth
  single-valued extra azimuthal twist within this symmetry class. It
  adds positive gradient energy and leaves the electric source fixed.
* The search keeps axial and equatorial symmetry, fixes asymptotic
  tails and has finite resolution. It can miss off-axis arrangements,
  other basins, saddle points and long-lived dynamical excitations.
  The model still assumes the constrained target and electric coupling.
  No lepton mass or physical lifetime was used or inferred.

## Next question

A higher-energy arrangement might radiate slowly even if it is not
a local minimum. [162](phase162-derivation.md) excluded square-integrable
radial vibrations but left scattering resonances open. A direct test
is to drive that same radial operator, remove the outer reflecting
wall and look for a frequency-dependent phase shift and delayed
outgoing signal. Require stability under domain changes and comparison
with free propagation. A transient signal would still need a physical
mass and decay interpretation before any comparison with leptons.

## Reproduction

Use Python with NumPy, SciPy, CPU PyTorch and Matplotlib.

```powershell
$env:OPENBLAS_NUM_THREADS='1'
$env:OMP_NUM_THREADS='1'
python -B scripts/phase167.py data/phase167
python -B scripts/phase167_control.py data/phase167
python -B scripts/phase167_plot.py data/phase167
```

The four CSVs and [plot](../scripts/phase167_plot.py) reproduced
byte for byte in a detached checkout of f455df7.
