# Phase 156 | Does one charged resonance predict an electron?

**No.** The charged state changes sign under a full internal turn,
as in Phase 155. Its translation
spectrum reaches zero, and its natural family of orientations has
the wrong geometry for the proposed spin doublet. No electron mass
or magnetic moment can be inferred from these data.

[Plan](phase156-plan.md) · [Frozen tests](phase156-freeze.md) ·
[Derivation](phase156-derivation.md) · [Solver](../scripts/phase156.py)

## One candidate, one verdict per observable

| Quantity | Result for the q=−1 current |
|---|---|
| Rest energy | Dimensionless circle floor 1/2. Line threshold zero. No physical rest energy in MeV. |
| Inertial mass | No three independent momenta or physical Hamiltonian for the curvature test. |
| Stability | Charge is preserved. Dilation lowers the line energy without a positive minimum. |
| Spin | Internal sign −1. No degree-one orientation sphere within the charged primary's Möbius orbit. |
| Electric charge | Sector label fixed by choice. No derived electric flux or charge normalization. |
| Magnetic splitting and g | Neither is defined by a four-dimensional current in this candidate. |

There is no photon field or prescription for a dressed single-charge
energy edge here. No electromagnetic self-energy was added. These
absences do not mean the physical electron has zero mass or moment.

## What changed since Phase 155?

The [earlier neutral result](phase137-spectrum.md) left open whether
using a charged sector itself would provide a positive translation
threshold. We now have the exact spectral density 2 exp(−2p) for
the charged primary, p≥0, with mean 1/2. Its weight in every interval
above zero is positive. Its correlation 2/(2+t) decays as a power.

| Basis size | Lowest line value | Size times lowest |
|---:|---:|---:|
| 8 | 0.085140 | 0.681119 |
| 32 | 0.022245 | 0.711830 |
| 128 | 0.005626 | 0.720089 |
| 512 | 0.001411 | 0.722193 |

The final product is within 0.10% of the analytic limit 0.722898.
The positive lowest value in a finite basis is a cutoff effect.
[Finite sections](../data/phase156/edge.csv) and [15 profiles](../data/phase156/profiles.csv)
pass the frozen checks. The analytic result avoids extrapolating a
physical mass from a finite matrix.

The same scaling family lies on an open disk of charged states.
Its geometric phase has nonzero local curvature but admits a single
smooth potential. Pulling that potential back to any closed sphere
gives zero integrated curvature. The degree-one axis model added in
Phase 155 requires one full unit of flux. Even constant mean energy
leaves only a one-dimensional contour on the disk. See the
[proof and scope](phase156-derivation.md).

The [loop tests](../data/phase156/loops.csv) recover sphere degrees
1 and 3 for the added controls. At polar angle π/3 the fine phases
are 1.570796 and 4.712389 radians to six decimals respectively.
All fine loop errors are below 1.4e−5 rad. The calculation uses
unwrapped sums of short-link phases and an independent curvature
integral. No sphere was imposed on the charged candidate.

## Independent instrument check with a Dirac field

This section deliberately supplies a spinor, a rest energy E₀ and
electric charge Q=−e. None comes from the current model. Use

    H = c α·(p−QA) + β E₀ + Q V.

Here α and β are Dirac matrices. Variation of ψ†(iℏ∂t−H)ψ
with respect to V and A identifies ρ=Qψ†ψ and j=Qcψ†αψ.
The equation and its adjoint give ∂tρ+div j=0. Unit norm gives
total Q. If standard Maxwell dynamics is also supplied, Gauss's law
gives flux Q/ε₀. Charge magnitude was inserted. No self-field or
radiative calculation is included. Varying the original circle
current with respect to a physical three-vector potential would
require specifying its coupling and spatial embedding first.

At zero field, diagonalization of the four-component Hamiltonian
recovers two positive states. For both input scales, both signs
of four directions and four magnitudes, maximum relative eigenvector
residual and invariant error are each below 2.1e−15. Differencing
the [energies](../data/phase156/momenta.csv) gives a normalized
[inverse inertia tensor](../data/phase156/inertia.csv) within
2.50e−7 of identity on the fine grid. Its normalization uses
p c as the energy-valued momentum coordinate. The kinetic test
recovers the inserted mass. It does not derive it.

For a uniform field and π=p−QA, [π_x,π_y]=iℏQB_z gives
(σ·π)²=π²−Qℏσ·B. At fixed orbital index zero, p_parallel=0,
and spin projected on a fixed laboratory axis, positive energies
for Q=−e satisfy

    E_±²/E₀² = 1 + |b| ± b,    b=eℏB/(m²c²),    m=E₀/c².

The orbital term cancels from the first-order spin difference.
The slope S of E_+−E_− is positive and equals eℏ/m. Opposite
field signs reverse the signed splitting. Adding the gauge-invariant
Pauli interaction gives a rest-frame correction κ eℏ σ·B/(2m)
at leading order. Its magnetization current is a divergence of an
antisymmetric tensor, so the total charge is unchanged for decaying
fields. It changes S to (1+κ)eℏ/m at identical zero-field energy.
This shows exactly which additional interaction the magnetic test
can distinguish.

[Signed fields](../data/phase156/field.csv) · [Control scores](../data/phase156/controls.csv)
· [CODATA 2022 reference](https://physics.nist.gov/cuu/Constants/Table/allascii.txt)

| Input or reference | S in J/T | S/h in GHz/T | g magnitude, rest | g magnitude, inertia |
|---|---:|---:|---:|---:|
| 1 MeV, minimal | 9.47801e−24 | 14.3041 | 1.999999 | 1.9999995 |
| 2 MeV, minimal | 4.73901e−24 | 7.1521 | 1.999999 | 1.9999995 |
| 1 MeV, κ=1/4 | 1.18475e−23 | 17.8802 | 2.499999 | 2.4999996 |
| 2 MeV, κ=1/4 | 5.92376e−24 | 8.9401 | 2.499999 | 2.4999996 |
| Electron, 0.51099895069 MeV | 1.85695e−23 | 28.02495 | 2.00231930436 | — |

The control rows use finite fields. The limiting g values are 2 and
2.5. The small numerical discrepancy is the expected finite-field
and differencing error. The measured anomaly is outside the minimal
tree-level calculation. Forming g multiplies the slope by the
input mass and a common conversion factor, hiding the factor-of-two
difference in absolute slopes.

## Decision and reproducibility

The next decisive requirement is a physical translation law on the
charged states that breaks the free dilation of energy or relates
both null momenta, with transverse motion and spatial rotations.
For P±=E±cp_z this means determining P+P−−c²p_perp² independently
of an assigned mass. A second commuting copy alone is insufficient
if the momenta can vary independently down to zero. A proposed
interaction must also specify its conserved spacetime current.
Repeating a circle calculation at an adjusted radius cannot test this.

The [script](../scripts/phase156.py) and criteria were committed before
scoring. Run from the repository root with Python, NumPy and SciPy.

```powershell
$env:OPENBLAS_NUM_THREADS='1'
$env:OMP_NUM_THREADS='1'
python -B scripts/phase156.py data/phase156
```

All seven CSVs reproduced byte for byte against the Git objects from
a fresh checkout of 8e7b9fd. All numerical checks passed. The research
conclusions concern the specified representation and controls only.
