# Phase 184 | Stationary sources and nonlocal time

[Plan](phase184-plan.md) · [Rotation](phase184-rotation.md) ·
[Modular evolution](phase184-modular.md)

## What can oscillate without changing the observed state?

The unit charged sphere admits a finite-inertia orientation.
Prescribing constant rotation around a vacuum-preserving axis
keeps the charge distribution, Maxwell source and stress stationary.
The exterior sigma equation still requires an outgoing dipole when
the known static tail turns slowly. Its leading power scales as
the fourth power of angular speed. Consequently the constant-speed
configuration fails as an isolated finite-energy solution in this
slow branch. A global phase of both complex field components costs
infinite energy on the fixed vacuum. Neither construction supplies
a mass or selects a nonzero frequency.

A slow rotation can retain energy for a long time at the price of
carrying very little of it. With the electron scale imposed as in
182, an initial rate near 61 Hz gives a formal rotational energy
half-time of one cosmic age in the leading approximation. Its
fraction of the static energy is about 2.8e-42. This is not an
electron prediction. Internal rotation charge can also be carried
by diffuse neutral field data at vanishing energy cost. Winding
and internal rotation charge play different roles. The test leaves
the stability of other nonlinear configurations open.

## What nonlocal flow adds

Keeping the complete modular generator on three separated probe
pairs produces correlated evolution in a stationary state. With
the middle pair hidden, the exact reduced evolution depends on
the earlier history and, in general, the initial hidden data.
That dependence can even reverse a predicted response. Building
a new clock using the reduced state of just the visible probes
fails to reproduce this evolution by changing time units.

The project currently lacks a principle selecting the larger
algebra or mapping modular time to the causal physical response.
The immediate modular response across a gap explicitly disagrees
with direct wave propagation. A useful next test would hold a
common larger algebra fixed, vary which probes are observed and
compare the projected response as more hidden modes are included.
Ask whether a stable time calibration and the physical propagation
delay emerge together. An isolated fit to one frequency is insufficient.

## Reproduction

Run from the repository root with NumPy and SciPy.

~~~powershell
$env:OPENBLAS_NUM_THREADS='1'
$env:OMP_NUM_THREADS='1'
python -B scripts/phase184_rotation.py data/phase184
python -B scripts/phase184_scale.py data/phase184
python -B scripts/phase184_modular.py data/phase184
~~~

All seven CSVs reproduced byte for byte in a detached checkout
of 86e6efd. The memory and scale checks supplement the registered
tests. All results are conditional on the stated classical or
Gaussian approximations. No new interaction was added.
