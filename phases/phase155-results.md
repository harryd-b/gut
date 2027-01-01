# Phase 155 | Can the charged ground sector describe one electron?

[Registered tests](phase155-plan.md) · [Calculations](../scripts/phase155.py)
· [CODATA 2022 inputs](https://physics.nist.gov/cuu/Constants/Table/allascii.txt)

**No single candidate passes.** The charged sector gives a fermionic
sign on the chosen lattice. Its unique ground state at fixed charge
cannot carry both spin projections. The missing experimental link is
a conserved spacetime current acting on a physical spin doublet. A
conditional construction below makes that missing structure testable.

| Test | Project result | Electron requirement |
|---|---|---|
| Electric charge | Dimensionless q=−1 assumed | Flux −e and calibrated coupling |
| Rotation | Rigid transport sign −1 | Two rest projections at the same charge with spin 1/2 |
| Magnetic response | No operator fixing the splitting | Spin splitting per field divided by h of 28.02495 GHz/T |
| Mass | Circle weight 1/2 | Charged rest threshold 0.51099895069 MeV and corresponding inertia |
| Stability | Charge labels distinguish sectors | Lowest physical energy at that charge, with no allowed decay to lighter states |

All dimensional electron quantities here are measured inputs or
consequences of those inputs. None is a mass or moment prediction.

## A sign is only one part of spin

The [117 construction](phase117-ZM1-round1-construction.md) allows
the integer Sugawara lattice. Choosing it is an assumption. With
[118 units](phase118-UNIT1-reconciliation.md), Q=sqrt(2π) q denotes
record charge, not coulombs. The [sector weight](phase118-SEC1-energy-column.md)
above the common frame constant is W=q²/2+N, N a nonnegative oscillator
level with multiplicity p(N). At N=0 it is one. The rigid
[105 transport](phase105-Dspin-self-phase.md) gives exp(±iπq²).
Thus q=−1,+1 and −3 all give −1. An extra framing winding changes
the phase convention. An exchange in this arena has yet to be
identified with exchange in physical three-space.

Any unitary spatial rotation commuting with charge and rest energy
would have to act on a single line if this floor were the entire rest
multiplet. On a line the three generators commute, forcing all to
vanish by [Jx,Jy]=iJz and cyclic permutations. Even using the whole
chiral spectrum as Jz fails. A π rotation about x conjugates Jz to
−Jz, but W plus any finite shift is bounded below and unbounded above.
This rules out a specific identification, not all actions on larger spaces.

[Matrix controls](../data/phase155/rotations.csv) use ℏ=1. An added
same-charge spin doublet passes the rotation algebra, Casimir and
full-turn tests. For opposite charges diag(−1,+1), the norm of
[Jx,Q] is 1. Rotating an electron into its antiparticle is not a
spin flip. Spin 3/2 also passes the full-turn test. See the
[sectors](../data/phase155/sectors.csv).

## Electric flux and the first missing measurement

[109](phase109-bridge-uniqueness.md) leaves an orbit-dependent integer
and a unit choice. [115](phase115-VAC1-vacuum-EM-matter.md) supplies a
charge pairing with no Coulomb falloff. The compensated [137](phase137-spectrum.md)
profile has total charge zero. A single charged sector and a local
neutral pair preparation are distinct. Identifying their charge
normalization with e or inferring α from a choice of field units
would insert the answer.

For ordinary Maxwell theory integrate Gauss's law over a smooth
orientable spatial region containing a handle. With one end, no inner
boundary, globally defined electric flux form and no sources, the
outer flux vanishes by Stokes' theorem. Internal cycles can support
flux without net exterior charge. With two ends the two outward fluxes
can be nonzero and opposite. This neither quantizes their magnitude
nor supplies a mechanism for a laboratory electron. Singularities,
charged sources and twisted gauge bundles require separate treatment.

A concrete target in SI units is a conserved current with

    ∂t ρ + div j = 0,    ∫ρ d³x = ε₀ ∮ E·dS = −e,
    μ = (1/2) ∫ x × j d³x,    H_B = −μ·B.

For an intrinsic quantum moment use weak-field matrix elements in
the spin subspace, separating orbital effects. Taking e>0 and
g=|g_e| gives μ=−g e S/(2m_e). The spin-only splitting is
ΔE/hB = g e/(4πm_e). None of the charge label, exchange phase or
level degeneracy fixes the coefficient. The spherical scalar of
[153](phase153-results.md) has a global number, zero angular
momentum in that solution and an input mass. It cannot supply the
missing spin projections or Maxwell current by relabeling N.

## Scale and stability

If one chooses circle radius R and speed c by hand, a chiral weight
w gives E=ℏcw/R and tangential momentum ±ℏw/R. Treating that momentum
as physical gives zero invariant mass in 1+1 dimensions. Calling it
internal needs a separate spacetime translation law and radius.
The [151 obstruction](phase151-dynamics.md) remains. An electron test
would require the charged lower energy edge including soft photons
with E(p)−E(0)≈p²/(2m_e), without requiring an isolated bare pole.

[Scale checks](../data/phase155/scales.csv) give ℏ/(m_e c)=386.159 fm,
G m_e²/(ℏc)=1.752e−45 and an electric to gravitational force ratio
of 4.166e42 for two electrons in the classical weak-field comparison.
Putting m_e into the scalar benchmark gives a number ceiling near
3.728e44. A single unit with the regular first mode gives
β=4.56e−46, far outside the [154](phase154-results.md) interval.
This is a mismatch of scales for that mechanism. The classical
large-occupation solution is not a controlled single-quantum model.

Under f(x) → f(x/s), the [150](phase150-energy.md) line price
∫(f′)² dx/2 scales as 1/s at fixed step. A Gaussian derivative
of unit integral gives 1/(2 sqrt(2π) s), verified over seven
[widths](../data/phase155/dilation.csv). A single step here is a
profile diagnostic, not a local charged creation operator. The
same scaling holds for a compensated pair when both windows scale.
Fixed apparatus boundaries could prevent this variation. They would
set an external size. Sector conservation alone supplies no rest energy.

## Classical electromagnetic control

Assume a stationary localized current in flat space supported inside
a ball of radius R. For a single sign of charge with |j|≤c|ρ|,

    |μ| ≤ (1/2) ∫ |x| |j| d³x ≤ e c R / 2.

Thus R ≥ 386.607 fm for the measured moment. This bound does not
apply to intrinsic spin, mixed signs or arbitrary quantum currents.
For Maxwell vacuum outside the ball the monopole electric and dipole
magnetic contributions are lower bounds on exterior energy. Integrating
the squared fields gives

    U_E = e²/(8π ε₀ R),     U_B = μ₀ |μ|²/(12π R³).

Higher multipoles add positive terms by spherical orthogonality.
Writing x=R m_e c/ℏ, the ratios to m_e c² are α/(2x) and
α g²/(48x³). Both decrease on dilution at fixed charge and moment.

* Setting U_E alone equal to the full rest energy gives R=1.409 fm.
  The current bound requires a radius 274.39 times larger. At that
  small radius the observed dipole alone would cost 12,548 rest energies.
* At the minimum current radius the two exterior terms supply about
  0.425% of the rest energy. Additional interior energy or multipoles
  are possible. No universal electron radius is inferred.
* With nonnegative interior energy the exterior terms together require
  R≥33.22 fm. For a stationary isolated system with separately
  nonnegative Maxwell energy and supporting matter obeying the dominant
  energy condition, integrated stress balance strengthens this to
  36.67 fm. Indeed ∫Tⁱⁱ=0 summed over space indices follows by integrating
  ∂j(xⁱ Tʲⁱ) with vanishing surface term. Maxwell's spatial trace equals
  its energy density, and supporting stresses contribute at least
  −3 times their energy. Total energy must then cover at least 4/3
  of the field energy. A pure stationary finite-energy Maxwell field
  without supports fails this balance.

These are restricted classical tests. Neither a measured electron size
nor a contradiction in quantum electrodynamics follows.

## Supplementary orientation test

Added after the registered tests. [Code](../scripts/phase155_axis.py)
· [Results](../data/phase155/axis.csv). Suppose the defect has a
physical oriented axis n on S². Assume a rotation about it acts with
weight k/2, where k is an integer. This amounts to a choice of bundle
over directions. It does not follow from a marked internal geodesic.
The transition function exp(ikφ) has winding k. A full turn supplies
only (−1)^k. Identifying the entire rigid weight with the stabilizer
weight would additionally prescribe k=q² up to sign.

Under left spatial rotations the wavefunctions on SU(2) with fixed
right weight k/2 contain one copy of each j=|k|/2, |k|/2+1, ...
because each such representation contains that weight once. With a
positive isotropic rotor Hamiltonian proportional to J²−k²/4, the
lowest space has dimension |k|+1. This is the familiar
[monopole harmonic construction](https://arxiv.org/abs/cond-mat/9807343)
on orientation space. No physical magnetic monopole is assumed.

| k | Full turn | Lowest j | Dimension |
|---:|---:|---:|---:|
| 1 | −1 | 1/2 | 2 |
| 3 | −1 | 3/2 | 4 |
| 9 | −1 | 9/2 | 10 |

For k≥0 the lowest coherent states are normalized symmetric tensor
powers of (cos(θ/2), exp(iφ) sin(θ/2)). Integrating their projectors
with measure (k+1)dΩ/(4π) gives the identity. Weighting by n_i gives
J_i/(j+1) in the chosen orientation, verified for k=0,1,2,3,9 on
two grids to 1e−12. Thus k=1 gives a doublet with projected n_z
eigenvalues ±1/3. Even here a putative interaction −b n·B gives
a splitting 2|b|B/3 with b undetermined. Matching b to the measured
moment would be calibration. No rotor inertia, mass or exchange law
was derived.

## Decision and reproduction

Test whether the original defect admits actual spatial orientations,
a same-charge rotation action and a calculable phase around a closed
path of orientations. For the degree-one model a loop subtending solid
angle Ω gives phase ±Ω/2 modulo 2π. A loop with Ω=π distinguishes
degrees 1 and 3 for a fixed sign convention. A family of small loops
or the integrated curvature determines the degree without this alias.
The model must then produce the current above to predict a magnetic
response. A full turn alone cannot settle either question.

Run from the root with NumPy and SciPy.

```powershell
python -B scripts/phase155.py data/phase155
python -B scripts/phase155_axis.py data/phase155
```

All registered numerical checks passed, including SI cross-checks to
relative 1e−8. The two routes share measured inputs. Their agreement
tests implementation and units, not experimental confirmation.
