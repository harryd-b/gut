# Phase 166 | What can bind at fixed charge?

[Plan](phase166-plan.md), [derivation](phase166-derivation.md) and
[supplementary angular comparison](phase166-shells.md). Unrefereed.
The original framework has no demonstrated binding operator on the
two translations of [165](phase165-results.md). Its classical
sigma-Maxwell extension does give a shape-independent energy floor
and a strict threshold against charged fragmentation.

## Which interaction acts on which states?

| Mechanism | What it can establish here |
|---|---|
| [152](phase152-results.md) sine-Gordon | A reduced soliton exists, with a failed vacuum lift |
| [153](phase153-results.md) self-gravity and [154](phase154-results.md) compactification | Localized scalar branches require an input mass or extra geometry |
| [160](phase160-results.md) interacting metric waves | The proposed additive helicity charge fails, so it cannot supply this conserved sector |
| [164](phase164-results.md) modular detector and [165](phase165-results.md) paired currents | Correlation or state preparation alone leaves the tested translations unchanged |
| [161](phase161-results.md) winding plus Maxwell | A specified nonlinear source checks collapse while gradient energy checks spreading. Its constrained target, gauge coupling and stiffness are extra assumptions |

In the last theory electric flux is g times integer winding N. The
following energies are divided by |g| f. They are neither MeV nor
dimensionless predictions of elementary particle mass ratios.

## A unit of charge cannot split cheaply

| Quantity | Energy | Status |
|---|---:|---|
| Lower bound for every smooth unit configuration | 1.57080 | Exact bound pi/2 |
| Stationary unit solution | 2.35189 | Numerical, reused from 161 |
| Independent analytic unit trial | 2.73861 | Exact trial sqrt(15/2) |
| Minimum allowed floor for several separated charged fragments with net one | 4.71239 | Lower bound 3 pi/2 |

The key step is to weight Gauss's law by the distance of the field
from its vacuum on the target sphere. Topology fixes this integral
even for a distorted object. Gradient and electric energy together
then cost at least pi |N|/2. At net one, a genuine split into
integer charged pieces needs at least three units of absolute charge,
for example +2 and -1. The stationary solution is well below that
floor. Even the analytic trial proves strict threshold separation
without trusting a solver. The bound is not necessarily attained.

This protects against the specified breakup channel. It does not
exclude relaxation to another unit object plus neutral radiation.
At fixed vacuum boundary smooth neutral waves cannot acquire a net
degree of one. The test therefore concerns the persistence of a
charged configuration, leaving its formation mechanism open.

## More winding is not automatically more binding

[Radial comparisons](../data/phase166/bounds.csv) give

| Absolute degree | Radial multiple-turn floor | Separated analytic unit trials |
|---:|---:|---:|
| 2 | 6.28319 | 5.47723 |
| 3 | 14.13717 | 8.21584 |
| 4 | 25.13274 | 10.95445 |

The radial floor grows quadratically, the competitor linearly.
A separate proof covers one radial turn with higher angular degree,
even allowing the angular map to change with radius. Separated
copies with a rescaled profile beat every higher-degree configuration
in that class. These comparisons establish an energetic preference,
without deriving a decay path. General nonspherical binding is open.
At unit charge an extra complete trip between poles and back also
costs at least 3 pi/2. No second stable unit mass was identified.

## Can the unit solution lower its energy by changing shape?

The [angular calculation](../data/phase166/levels.csv) uses all
cell values in a two-component radial discretization per coupled
harmonic. It replaces the earlier restricted Gaussian trial basis.
The local form omits a positive Coulomb response. On log radius
[-12,10] at step 0.01 with Neumann walls the values are

| Angular order | Lowest local level | Second local level |
|---:|---:|---:|
| 1 | -1.45322 | 0.26193 |
| 2 | 0.49117 | 2.26923 |
| 3 | 4.23860 | 6.27032 |
| 4 | 9.89822 | 12.26938 |

These are static curvature tests. The signs persist at steps
0.04 and 0.02, with Dirichlet walls and on [-8,6]. The second
dipole level varies with the walls and approaches the expected
continuum edge 0.25. The sampled maximum of |S/sin F| is about
2.76414 or less, below the sufficient higher-order comparison
threshold sqrt(12)+sqrt(6), about 5.914.

One negative *local* dipole direction is expected. Translation of
the object costs zero when its own electric field follows it. The
index argument shows that a second negative local direction would
be necessary for a genuine dipole instability. The grids found none.

The [translation check](../data/phase166/translation.csv) compares
terms of approximately -20.416 and +20.416. The uncorrected residual
at inner log radius -14 was 2.61e-5 and persisted on grid refinement.
For F=pi-kx+O(x^3) the local integrand in dx tends to -2 k^2.
Adding the omitted inner contribution -2 k^2 x_min using the local
slope reduced the absolute residual below 7e-11 across three inner
radii and three grids. Raw and corrected values are retained.

Together with the radial and rotational arguments these checks
support local static stability. They are not verified continuum
bounds, global minimization, real-time stability or quantum evidence.

## Next physics test

Return to the same charge. The question for particle families is
whether a second localized arrangement can persist while the lower
one is energetically accessible. Test nonradial polar profiles at
unit degree under the full Gauss constraint from several distinct
initial shapes. Remove translations and rotations before comparing
solutions. Require convergence under domain and mesh changes and
a stability check against deformation toward the known state.
Different degrees change electric charge, so they cannot explain
the electron and muon as two arrangements with the same charge.

## Reproduction

Run the [solver](../scripts/phase166.py) with NumPy and SciPy at
the repository root.

```powershell
$env:OPENBLAS_NUM_THREADS='1'
$env:OMP_NUM_THREADS='1'
python -B scripts/phase166.py data/phase166
```
