# Phase 189 | A pilot wave for a geometric centre

[Plan](phase189-plan.md) · [Code](../scripts/phase189.py) · [Atomic test](phase188-results.md)

## Which object moves?

For the [Phase 161](phase161-equations.md) translated radial winding
U = (cos F, r̂ sin F), with r measured from X, the field reaches the
antipode of its vacuum at X. Monotonicity and the endpoint values π and
zero give a unique centre for this family. General winding number one
does not ensure one preimage. Folds can introduce additional pairs.
Here X is the actual position of a rigid configuration.

Add a wavefunction Ψ on the space of centres. For spinless coordinates
with masses M_i and a real potential V, assume

    iℏ ∂tΨ = [−Σ_i ℏ² Δ_i/(2M_i) + V] Ψ
    dX_i/dt = (ℏ/M_i) Im(∇_i Ψ / Ψ)(X₁,…,X_N,t).

Use this away from nodes. The continuity equation transports |Ψ|² under
this velocity. A quantum equilibrium distribution of centres is different
from the charge distribution around one centre. In this benchmark the
mass, Schrödinger evolution and shared time are supplied. The wavefunction
for several objects lives on configuration space. Identifying it with a
resonance of spacetime requires another derivation.

## Nonlocal check

For two labelled free coordinates with ℏ = M = 1, use normal coordinates
u± = (x₁ ± x₂)/√2. Initially take real Gaussian amplitudes proportional
to exp(−u²/(4σ²)) in each coordinate. With τ = 2σ² the free phase
gradient gives u' = t u/(τ²+t²). Thus u(t) = u(0) √(1+t²/τ²).
Transform back and the first velocity depends on the second position
with coefficient (t/(τ₊²+t²) − t/(τ₋²+t²))/2.

At t = 2 widths (2,1) give −0.110294 in these units. Equal widths
give zero. The [integrated trajectories](../data/phase189/guidance.csv)
match the exact linear flow to 3e-12 and the Gaussian covariance to
9e-13 relative error. Mean zero and covariance specify this Gaussian.
The example illustrates joint guidance. It supplies neither an operational
signalling protocol nor an origin for the time in the guiding equation.

## What sources electromagnetism?

For a rigid source of normalized shape ρ, the instantaneous density and
current are eρ(x−X) and e X'ρ(x−X) with signed charge e. The chain rule
gives continuity, also distributionally for a delta source. This checks
kinematics only. It does not derive coupled Maxwell and pilot-wave dynamics.

1. Keep the original winding current in the slow rigid limit. Translation
   multiplies its static transform by exp(i Q·X/ℏ). The [intensities](../data/phase189/translation.csv)
   differ from the unshifted ones by at most 5e-16 for the tested centres.
   In the atomic problem the Hamiltonian still contains the extended
   interaction. Guidance leaves the +1.520 MHz extra size shift intact in
   equilibrium. The translation test concerns intrinsic structure, not
   the complete time-dependent scattering of a wave packet.
2. Replace the source by a point at X. This fixes total charge and sets
   the intrinsic static electric factor to unity by assumption. To obtain
   zero extra size shift one must also use the point interaction in the
   atomic Hamiltonian. This changes the model. A quantized point-particle
   description need not treat the particle as a classical Maxwell source.
3. If one nevertheless retains classical Maxwell energy, a shell of radius
   ε costs αℏc/(2ε), divergent in the point limit. For a fixed regulator
   independent of the winding scale s, the original static energy
   m_e c²(s+1/s)/2 becomes m_e c² s/2 plus the shell cost for the
   same scaled profiles. The minimum at s = 1 disappears. Even subtracting
   a size-independent constant cannot restore the missing restoring force.
   See [energy comparison](../data/phase189/energy.csv). Adding both sources
   at full charge would double the electric flux.

## Next physical decision

Can a localized configuration survive without its own electric pressure?
Test the existing neutral sector for a stabilizing term with the required
scaling before assuming the geometric object persists. If the extended
object is instead only a guiding state, its width need not be the radius
of a material charge distribution. That route needs an explanation of the
guiding state and inertial mass independent of the Phase 161 field balance.

For background see [Bohmian mechanics](https://plato.stanford.edu/entries/qm-bohm/),
[Struyve on semiclassical coupling](https://arxiv.org/abs/1507.04771) and
[Struyve and Westman on field variables](https://arxiv.org/abs/quant-ph/0602229).
The three choices above are project tests, not unique prescriptions of
pilot-wave theory.

Run from the root with NumPy and SciPy using
`python -B scripts/phase189.py repeat189`.
