# Phase 175 | Which motions radiate?

The spherical [Phase 168 resonance](phase168-results.md) has exactly
zero classical electromagnetic radiation in the flat [161 model](phase161-equations.md).
The electric field follows the changing enclosed charge, with no
magnetic field or outward electromagnetic energy flux. This holds
at arbitrary smooth radial amplitude. It leaves the outgoing sigma
waves intact. The radial pole still retains about 2.53% of its
amplitude per cycle. That describes a damped excitation of the charged
object, not disappearance of the charge.

[Plan](phase175-plan.md) · [Derivation](phase175-derivation.md) ·
[Script](../scripts/phase175.py) · [Integrals](../data/phase175/radiation.csv)

## Motion relative to the radiation field

Two small prescribed angular motions of the same unit winding give
nonzero outgoing power. Each has the same radial window and a
specified peak displacement parameter $\epsilon$. Entries are mean
electromagnetic power in units $g^2\epsilon^2/\ell^2$ to leading order.
The reference frequency is the real part of the radial pole. It is
only a common drive frequency for the controls.

| Frequency in inverse length units | Breathing | Oscillatory twist | Quadrupole stretch |
|---:|---:|---:|---:|
| 0.34861 | 0 | 9.84247e-8 | 4.42911e-8 |
| 0.69722 | 0 | 6.16654e-6 | 2.77494e-6 |
| 1.39444 | 0 | 3.62833e-4 | 1.63275e-4 |
| 2.78888 | 0 | 1.67925e-2 | 7.55664e-3 |

Halving the drive from 1.39444 reduces power by 58.84 and energy
radiated per cycle by 29.42 for both angular controls. At low
frequency these factors approach 64 and 32. The radiation field
continues to propagate at the same speed across a fixed size source.

Relabeling all processes with a common slower clock cannot produce
this change in loss per cycle. The [169 curved calculation](phase169-results.md)
also changes propagation and trapping, so the flat driven power law
cannot be applied directly to its redshift. Nothing here establishes
a mechanism that slows the source relative to its surroundings.

The drives can supply energy and torque. They are neither normalized
free modes nor lifetime measurements. To infer weak amplitude damping
one would need total outgoing power divided by twice the stored mode
energy, including sigma radiation, or the complex pole directly for
strong damping. The two controls do not establish which mode lives longer.

## Relation to the scattering result

[174](phase174-results.md) concerns two incident vacuum waves.
Their nonzero production cross section cannot be used as a decay
width of the spherical charged excitation. A photon and a second
outgoing wave could together carry zero total angular momentum.
The classical single-wave selection rule does not exclude that process.

The next test is to solve the coupled angular momentum one perturbation
equations, separating translations and rotations at zero frequency.
Search for a freely ringing mode with outgoing sigma and Maxwell waves.
This would determine whether the magnetic dipole control corresponds
to a physical resonance and how much energy each channel carries.

## Reproduction

Run from the repository root with NumPy and SciPy.

~~~powershell
python -B scripts/phase175.py data/phase175
~~~

Log grids of 3001 and 6001 points end at radii 32 and 56. Powers agree
within relative tolerance 1e-7 for nonzero signals. The fine-grid
continuity residual stays below 3.2e-13. At k = 0.001 the overlap is
within 3e-8 relative of its leading small-k limit. A detached checkout
of d0a09a6 reproduced the CSV byte for byte.
