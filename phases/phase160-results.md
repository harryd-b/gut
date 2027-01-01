# Phase 160 | Can one spacetime resonance generate electric charge and mass?

**The tensor resonance has a signed free-wave quantity and an unsigned
invariant energy. The sign fails as electric charge, and the energy
has no selected nonzero minimum at fixed sign.** A separate model with
a genuine electric source isolates the remaining size problem.

[Plan](phase160-plan.md) · [Main calculation](../scripts/phase160.py)
· [Signed extension](../scripts/phase160_signed.py) · [Interaction test](phase160-interaction.md)

## 1. Signed circulation of the Phase 159 resonance

In the two tensor polarizations of [157](phase157-results.md), choose
oriented unit transverse axes x,y at each wave vector k with
x×y=k/|k|. Put e=(x+i y)/√2. The unit circular tensors are e⊗e
and its complex conjugate. Write a₊,a₋ for the two projections of
the positive-frequency metric coefficient h. In the box normalization
of [159](phase159-event.md), absorbing the common kinetic prefactor,

    N_± = Σ_k ω |a_±|²,    D=N₊−N₋,    ω=|k|
    E = Σ_k ω² ||h||²,    P = Σ_k k ω ||h||²
    M = √(E²−|P|²).

For a free oscillator the positive-frequency canonical variable
b=√ω a evolves by a phase, with Hamiltonian ω|b|² and bracket
{b,b*}=−i. Thus D generates opposite constant phase rotations.
Circulation here means this signed action difference. Its classical
value is continuous. It is not the linking degree of a normalized
detector signal. An independent expression is Σ h*·(i k×h), with
curl on one tensor index, since the two tensors have eigenvalues ±ω.
The code checks these expressions and arbitrary transverse basis
rotation. M is a total four-momentum diagnostic in the free-mode
normalization. A torus has no global boost group. This diagnostic
does not establish a particle pole or a four-dimensional ADM mass.

The [original waves](../data/phase160/circulation.csv) were balanced.
In the six-wave example the detector linking jumps from 0 to 1 with
D=0 throughout. The ten-wave control also has D=0 even when the
whole tidal tensor vanishes at the crossing. In both cases each
helicity population is separately preserved by the free evolution.

| Wave data at reference scale | N₊ | N₋ | D | E | M |
|---|---:|---:|---:|---:|---:|
| Original six | 1.89496 | 1.89496 | 0 | 11.60865 | 1.62226 |
| Original ten | 1.93491 | 1.93491 | 0 | 11.89674 | 1.95837 |
| Six with δ=−0.5 | 2.46413 | 1.43489 | +1.02924 | 11.94167 | 1.68001 |
| Six with δ=+0.5 | 1.43489 | 2.46413 | −1.02924 | 11.94167 | 1.68001 |

### Supplementary signed test

After finding zero D in both registered events, add to detector F
the term iδ exp(3iz)[exp(−3it)−cos(x) exp(−i√10 t)] and leave G
unchanged. Reconstruct the transverse traceless tensors mode by mode.
The perturbation vanishes at the event and leaves its real Jacobian
determinant 3−√10 unchanged. At t=0 the unchanged G still vanishes
only at the origin on the torus. Thus the same local degree jump
occurs with either sign of D. The initial hypothesis that δ reversal
kept all components of momentum failed. P_x changed from −0.140156
to +0.140156. A proper half-turn about z aligns the two momenta
without changing D, E or M. [Signed data](../data/phase160/signed.csv).

Conjugating the tensor coefficients at a fixed instant and wave vector
also swaps helicities at fixed four-momentum. This is a map between
initial data, not a derivation of electromagnetic charge conjugation.
Spatial inversion alone reverses D while preserving energy and reversing
momentum. Electric charge is parity even. A positive- and a negative-
helicity state are not thereby a particle and its antiparticle.

## 2. Can the sign determine inertia?

Two unit-frequency components with the same helicity give D=2 and
M=2 sin(θ/2) for 0≤θ≤π. Opposite helicities give D=0 at the very
same M. The collinear endpoint is the limit of distinguishable rays.
At θ=π the total momentum vanishes, but the free waves separate.
See [pair tests](../data/phase160/pairs.csv).

Under h_L(x,t)=L⁻¹ h(x/L,t/L), enlarge the box by L on each side.
Volume-normalized coefficients scale as √L and k as 1/L. D and
both N are unchanged. E, P and M scale as 1/L. The same change of
variables works for a finite-energy packet in infinite space.

| Size L | D | M | D/M in reference units |
|---:|---:|---:|---:|
| 0.25 | 1.02924 | 6.72003 | 0.15316 |
| 1 | 1.02924 | 1.68001 | 0.61264 |
| 4 | 1.02924 | 0.42000 | 2.45056 |
| 16 | 1.02924 | 0.10500 | 9.80224 |

The [neutral dilations](../data/phase160/dilation.csv) and signed
tests exhibit an infimum of zero, with no mechanism to select a
finite radius. A packet can have positive invariant mass at one
scale without being a stable elementary excitation. Likewise the
[118](phase118-SEC1-energy-column.md) sector weight q²/2 is even,
but [156](phase156-derivation.md) gives a line threshold of zero.
The internal label q and tensor helicity difference D have no
established identification.

## 3. Interaction and electromagnetic source

The [five-graviton test](phase160-interaction.md) finds a nonzero
tree amplitude for two incoming positive helicities and three outgoing
positive helicities. This would require 2q₊=3q₊ for an additive charge
per positive-helicity quantum. The reflected process similarly gives
q₋=0. Thus the free sign cannot be an exact ordinary electric charge
of the perturbative tensor modes in the interaction tested.

The metric action supplies no independent electromagnetic potential
to vary for a source. The tensor's polarization flux is not Gauss
electric flux. Adding a source-free Maxwell field on a smooth ball
gives zero enclosed charge. In a periodic box the integral of a
divergence vanishes, so its net Maxwell charge would have to vanish
too. The interaction obstruction is an independent asymptotic test
and does not rely on the boundary of the box.

## 4. A genuinely charged comparison without a mass term

This control introduces a complex scalar and a Maxwell field in flat
three-space. Neither field follows from the tested tensor branch.
Use signature (+---), rationalized units, unit coupling, D_μ=∂_μ+iA_μ
and L=|Dφ|²−F²/4. Variation gives j^μ=−2 Im(φ*D^μφ).
On a time slice let A_i=0, magnetic field zero and set

    φ = π^(−3/4) R⁻¹ exp(−r²/(2R²)),   D_t φ = −i σ φ/(2R),   σ=±1.

Then ∫|φ|²=R, ρ=σ|φ|²/R and the radial electric field satisfies

    4πr² E_r = σ [erf(x) − 2x exp(−x²)/√π],   x=r/R.

This supplies a true inverse-square tail with signed flux tending
to σ. At four widths it encloses 0.99999948 of the charge magnitude.
Complex conjugation with A→−A reverses the charge. Momentum is zero
because the covariant temporal derivative is imaginary, the spatial
gradient real and the magnetic field zero. The initial rest energy is

    M(R) = [3/2 + 1/4 + 1/(4π√(2π))]/R ≈ 1.78174682/R.

The three terms are spatial gradient, temporal kinetic and electric
energy. The [48 rows](../data/phase160/charged.csv) compare direct
Gauss integration with the formula and include both signs. The fields
satisfy the initial constraints. They are not asserted to be stationary.
Even with real electric charge the energy decreases without bound
toward zero on spreading. No elementary mass is selected.

### A size constraint beyond the Gaussian

For smooth decaying data in this control set I=∫|φ|² and define
R_rms²=∫r²|φ|²/I. With K=∫|D_iφ|² summed over space indices and
T=∫|D_tφ|², integration by parts on div(x|φ|²) and Cauchy-Schwarz
give 3I≤2 R_rms √(I K). Also |Q|≤2√(I T). Therefore

    E ≥ K+T ≥ 2√(K T) ≥ 3|Q|/(2 R_rms).

Here Q counts units of the scalar coupling. The electromagnetic
energy is positive and omitted from the bound. Fixing an external
size would create a lower bound. Fixing charge alone leaves size
free. The explicit spreading family proves this freedom is real.
This is a classical size inequality for this control only.

## 5. Electron comparison and decision

For a particle of electric charge Q_el and mass m the target ratio
is Q_el²/(4π ε₀ G m²) in SI. The [155 check](../data/phase155/scales.csv)
using [CODATA 2022](https://physics.nist.gov/cuu/Constants/Table/allascii.txt)
gives 4.16561×10⁴² for two electrons, or |e|/m_e ≈ 1.75882×10¹¹ C/kg.
These are targets. D/M has no conversion to C/kg. In the charged
control |Q|/M grows as R and the force ratio as R² for fixed couplings.
Fitting R would insert the answer. Neither model predicts this ratio,
an electron rest mass, or a stable charged object.

A viable continuation must explain **two separate effects on the
same object**. It must source an exterior electric field while assigning
zero electric charge to the free tensor quanta. It must also resist
spreading at fixed charge. The scale test is particularly sharp. Any
additional energy with the same 1/R dependence, including the Coulomb
self-energy of a scaled smooth distribution, cannot select a radius.
A candidate interaction must change that dependence or remove the
dilation by an independently derived constraint.

## Reproduction

Run at repository root with Python, SciPy and NumPy.

```powershell
$env:OPENBLAS_NUM_THREADS='1'
$env:OMP_NUM_THREADS='1'
python -B scripts/phase160.py data/phase160
python -B scripts/phase160_signed.py data/phase160
```

The main solver was committed before scoring. The imbalanced deformation
was added after the original controls proved neutral. All six CSVs
reproduced byte for byte from a fresh checkout of 03cf980. Numerical
agreement verifies the calculations within the specified models only.
