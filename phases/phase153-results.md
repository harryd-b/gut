# Phase 153 | Does self-gravity select a resonance?

[Plan](phase153-plan.md) · [Starting obstruction](phase152-results.md)

**Gravity can distinguish two shapes at fixed conserved number in the
massive scalar benchmark.** One is a saddle of the constrained energy.
The other passes the two tested variations. The benchmark has a continuous
family of solutions and already contains a mass scale. The original
vacuum geometry fails a separate test.

## Allowing transverse area to respond

Use the notation of Phase 152. Along a null ray of constant transverse
coordinates, the geodesic equation gives d/dλ = exp(-b) ∂s up to constant
normalization. In vacuum the area radius r therefore obeys

    d²r/dλ² = -r [(dp/dλ)² + exp(2p)(dq/dλ)²]/4.

This is stronger than the equal-endpoint test. Assume the symmetry
orbits stay spacelike and nondegenerate with smooth positive r on
a complete ray, -∞ < λ < ∞. A positive concave function on the
whole line is constant. A nonzero slope at any point puts its tangent
below zero in one direction, and concavity puts the function below
that tangent. Thus shear vanishes. Applying this to both null families
excludes a regular trapped wave in that class even with variable area.
A caustic, orbit degeneration or patch boundary invalidates the
hypothesis. This does not imply a curvature singularity there.

For spherical vacuum in four dimensions with zero cosmological constant,
[Birkhoff's theorem](https://arxiv.org/abs/1304.3253) gives local
Schwarzschild geometry. Regularity at the centre forces zero mass since
the squared curvature is 48 M²/r⁶. Neither argument covers general
nonspherical gravitational radiation.

## Positive control in three spatial dimensions

Follow the free mini boson star model reviewed by
[Liebling and Palenzuela](https://pmc.ncbi.nlm.nih.gov/articles/PMC5684349/).
We add a complex scalar with matter Lagrangian
-(|∂Φ|² + μ²|Φ|²)/2 in signature (-+++), c=ℏ=1. The scalar mass μ,
its global phase symmetry and the field itself are additional inputs.
No electromagnetic coupling is included.

Use r in units 1/μ, ADM mass M in units 1/(Gμ), number N in units
1/(Gμ²), and frequency ω in units μ. With lapse α normalized at infinity,
radial metric coefficient 1/h, h=1-2m/r, and
sqrt(4πG) Φ=f(r) exp(-iωt), put b=log(α/ω). Then

    ρ = [(exp(-2b)+1) f² + h f'²]/2
    m' = r² ρ
    b' = [m/r² + r(ρ-f²)]/h
    f'' = (1-exp(-2b)) f/h - (2/r + b' + h'/(2h)) f'
    N = ∫ r² exp(-b) f² / sqrt(h) dr.

These are the radial Einstein constraints and Klein-Gordon equation.
The field rotates in phase while its stress is static. Gravity permits
ω below the free threshold at infinity while the local frequency
ω/α can exceed it in the core. In flat space the regular subthreshold
solution grows, and the decaying one is singular at the centre.
Equivalently the integrated equation requires ∫r²[f'²+(1-ω²)f²]dr=0.
For μ=0 return to dimensionful variables. Nonzero real frequency gives
an oscillatory 1/r tail with divergent energy in the asymptotically
flat free problem. At zero frequency the regular radial flux
α r² sqrt(h) f' is constant and vanishes at the centre. A decaying
field is then trivial. The benchmark needs the mass gap.

## Equilibrium scan

[Solver](../scripts/phase153.py) · [Branch](../data/phase153/branch.csv) ·
[Matched pair](../data/phase153/fixed.csv)

Start at r=1e-5 with m=0 and the regular leading derivative,
fix f there and impose f(R)=0. Match the lapse to exterior Schwarzschild
using ω=sqrt(h(R)) exp(-b(R)). A finite boundary approximates decay.
Continue the lowest profiles, checking for nodes to relative amplitude
1e-7. The scan does not enumerate every possible solution.

All 30 profiles on both grids had positive h and 0<ω<1. The sampled
peak M=0.632847 at f(0)≈0.28 agrees with the published 0.633 to 0.025%.
The largest relative changes in ω, M, N and R99 were respectively
3.75e-8, 1.12e-6, 1.16e-6 and 4.08e-6 or less. Centred differences
of M against N on monotone triples differed from ω by at most 0.00506,
largest next to the turning point. The final sampled state at 0.60
has M>N, so localization alone does not ensure binding.

| At N=0.62 | Wider | More compact |
|---|---:|---:|
| Central amplitude | 0.166470 | 0.408660 |
| Frequency | 0.900641 | 0.806420 |
| ADM mass | 0.603793 | 0.605888 |
| Binding N−M | 0.016207 | 0.014112 |
| Radius enclosing 99% of mass | 10.61228 | 6.02720 |
| Maximum 2m/r | 0.164763 | 0.315906 |

Both roots match N to within 2e-12. The compact configuration has
a 43.2% smaller radius and 0.347% greater mass. Both beat the energy
of dispersed free quanta. That comparison alone cannot select one.

## Supplementary fixed-number test

Added after seeing the pair. [Calculation](../scripts/phase153_variation.py)
and [convergence data](../data/phase153/variation.csv).

On a slice with zero extrinsic curvature take the field real and its
normal derivative purely imaginary, -i sqrt(h) j in rescaled units.
This gives zero radial momentum density and N=∫r² f j dr. Initially
j=exp(-b) f/sqrt(h). For s=exp(u), c=exp(v), change the areal
radius to r=sx and prescribe

    f_new(sx) = c s^(-3/2) f(x)
    j_new(sx) = s^(-3/2) j(x)/c.

The number in every corresponding shell is unchanged. Recompute the
spatial metric from the Hamiltonian constraint. With K=(j/c)²+(c f'/s)²
where prime denotes x differentiation, the new enclosed mass satisfies

    dm/dx + (x K/s)m = x²[K+(c f)²]/2.

Integrate with an integrating factor and difference the final mass
with respect to u,v. At zero deformation the independently integrated
mass agrees within 4e-11. With grid steps 0.02 and 0.005 and variation
steps 0.01, 0.003 and 0.001 the curvature signs persist. The finest
gradient norms are below 2.6e-7 and fall quadratically with step.

| Constrained Hessian eigenvalues | Lower | Higher |
|---|---:|---:|
| Wider | +0.01821 | +2.23326 |
| More compact | −0.03626 | +2.00592 |

The compact state can lower its mass along a combination of radius
and amplitude change. The wider state is a local minimum within this
two-parameter family. These curvatures depend on parametrization and
are not oscillation frequencies. No time evolution or full stability
proof is claimed.

## Reproduction and conclusion

Run from the repository root with Python, SciPy and NumPy.

```powershell
$env:OPENBLAS_NUM_THREADS='1'
$env:OMP_NUM_THREADS='1'
python -B scripts/phase153.py data/phase153
python -B scripts/phase153_variation.py data/phase153
```

Conservation plus constrained minimization discriminates between the
two configurations. The particular number 0.62 was a registered test
input. Nothing in this calculation picks that number or a set of three
stable masses. In particular global scalar number is not electric charge.
The outstanding physical question is whether a geometric degree of
freedom in the project supplies a gap and a conserved quantity without
introducing the massive scalar by hand.
