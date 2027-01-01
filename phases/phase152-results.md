# Phase 152 | Can a localized field carry its own rest energy?

[Registration](phase152-plan.md) · [Previous result](phase151-results.md)

**Yes in the reduced classical field. The fixed-area gravitational
interpretation fails an additional vacuum constraint.** No lepton
masses were inputs. This is an internal calculation, pending review.

## The gravitational test

[Phase 30](phase30-gravisolitons-darkmatter.md) summarizes a dark-sector
proposal. [Asselmeyer-Maluga and Król, equations 1–4](https://arxiv.org/pdf/2012.05358)
use a block metric, two transverse translations and a constant area
assumption to motivate sine-Gordon. Their discussion after equation 2
also requires the remaining Einstein equations. Test them directly.
We interpret constant area as pointwise constant sqrt(det G), as in
the reduction. A fixed integrated volume would be a different condition.

Use null coordinates u,v and positive definite transverse block G.
Locally, with constant factors absorbed into b, write

    ds² = 2 exp(b) du dv + G_AB dx^A dx^B
    G = exp(a) [[exp(p), q exp(p)], [q exp(p), exp(-p)+q² exp(p)]]
    sqrt(det G) = exp(a).

All four functions depend only on u,v. For either null coordinate s
(no sum), let B = G⁻¹ ∂s G / 2. The relevant connection terms are
Γ^s_ss = b_s and Γ^A_sB = B^A_B. The pure base terms cancel, leaving

    R_ss = -∂s tr B + b_s tr B - tr(B²)
         = -a_ss + b_s a_s - (a_s² + p_s² + exp(2p) q_s²)/2.

[Direct symbolic computation](../scripts/phase152_ricci.py) from all
64 connection coefficients verified both identities for arbitrary
a,b,p,q. With a constant, vacuum forces p_s=q_s=0 for both directions.
No transverse wave survives. The remaining vacuum base is locally flat
since the mixed equation then gives b_uv=0. This is a local obstruction
for this smooth metric ansatz, independent of global topology. An
off-diagonal constant is removable by a constant change of basis locally.

**Weak fields.** Around constant G, the shear terms start at second
order. First-order waves alone evade this test. Holding area fixed
through second order is incompatible with nonzero first-order shear.
This matters precisely when trying to interpret quadratic wave energy.
It does not exclude a perturbative treatment with area backreaction.

**Further boundary check.** Even allowing area to change, for
r = exp(a/2) the same equation in vacuum gives

    ∂s(exp(-b) r_s) = -exp(-b) r (p_s² + exp(2p) q_s²)/4.

On a regular null interval with equal weighted area-radius derivatives
at both ends, integration forces vanishing shear along that interval.
For a nonzero pulse the outgoing derivative must decrease. This test
applies along null rays, not merely between spatial ends at one time.
It supplies a boundary condition for any proposed repair within this
ansatz. It does not cover caustics or a different symmetry reduction.

## Independent reduced field test

Choose canonical dimensionless units. The scalar equation alone leaves
an overall action multiplier free. There is no identification of this
Hamiltonian with a four-dimensional gravitational energy.

    φ_tt - φ_xx + sin φ = 0
    E = ∫ [(φ_t² + φ_x²)/2 + 1 - cos φ] dx
    P = -∫ φ_t φ_x dx
    Q = [φ(+∞) - φ(-∞)]/(2π)

Multiplication by φ_t gives energy conservation for decaying flux.
For endpoints 0 and 2π, completing the square gives

    E = 8 + ∫ [φ_t² + (φ_x - 2 sin(φ/2))²] dx / 2.

Thus φ = 4 atan(exp(x-X)) minimizes energy at unit winding.
The two static contributions are 4 each. Rescaling its width by w
gives 4/w + 4w, minimized at w=1. The finite-energy static first
integral φ_x²/2 = 1 - cos φ fixes this monotone solution up to
translation. It cannot pass an intermediate vacuum at finite x.
Reversing the orientation gives equal energy and opposite winding.

Linearizing about X=0 gives H = -∂x² + 1 - 2 sech² x = A†A with
A = ∂x + tanh x. Its kernel is the translation mode sech x. Since
AA† = -∂x² + 1 has no square-integrable eigenfunctions on the line,
no positive bound mode exists. There is no ladder of small internal
oscillations. These are energetic and linear stability checks.

For velocity v replace x-X by γ(x-X-vt), γ = 1/sqrt(1-v²).
Direct substitution requires γ²(1-v²)=1, so we use γ even where
the printed coefficient in equation 4 appears to lack a square root.
Integration gives E=8γ and P=8γv. Consequently E²-P²=64 and
d²E/dP² at zero is 1/8. This mass follows from the solution.

For 0 < ω < 1 let η = sqrt(1-ω²). The periodic solution

    φ = 4 atan(η sin(ωt)/(ω cosh(ηx)))

has Q=0 and P=0 by its endpoints and parity. At t=0 only φ_t =
4η sech(ηx) contributes, giving E=16η. This continuous neutral
family supplies no three discrete unit-winding energies. We have
not tested nonlinear stability of all periodic or composite states.

## Numerical checks

[Finite differences](../scripts/phase152.py) sample analytic profiles
without evolving initial data. [111 samples](../data/phase152/waves.csv)
cover all registered speeds, phases and spacings. Maxima across profiles
are shown below. Only the finest grid was assigned pass criteria.

| Step | Relative E | Absolute P | Relative invariant mass | Equation residual |
|---|---:|---:|---:|---:|
| 0.04 | 0.0006994 | 0.004317 | 0.0006994 | 0.001846 |
| 0.02 | 0.0001750 | 0.001080 | 0.0001750 | 0.000463 |
| 0.01 | 0.0000438 | 0.000270 | 0.0000438 | 0.000116 |

All finest checks pass. At rest E=7.999956. In the
[Dirichlet spectra](../data/phase152/modes.csv) the tiny negative
lowest value shrinks from -0.00006224 to -0.00000389 at half-width
48 with refinement, consistent with the exact zero. At step 0.01
the next level falls from 1.02037 to 1.00466 to 1.00112 as the box
doubles twice, consistent with the continuum edge at one.

Run from the repository root with NumPy, SciPy and SymPy.

```powershell
python -B scripts/phase152_ricci.py
python -B scripts/phase152.py data/phase152
```

## Decision

The reduced equation provides a mechanism for a preferred width and
a rest energy. The field is uniform in the two suppressed directions,
so localization on the line does not establish a finite isolated mass
in ordinary three-space. Winding has no demonstrated electric charge
or spin-half assignment. The constant-area vacuum construction fails
before any comparison with leptons. Treat the corresponding Phase 30
route as conditional pending resolution. The next physical requirement
is a consistent localized metric with its area response and conserved
energy derived together.
