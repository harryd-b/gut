# Phase 154 | Can geometry supply a confining mass gap?

[Registration](phase154-plan.md) · [Phase 153](phase153-results.md)

**No gap was derived from the tested four-dimensional dynamics.**
A fixed compact surface gives a conditional mass tower. In the
registered comparison its first three positive modes pass the
number ceiling on seven shapes and only the first two pass on six.
An interval found afterwards admits three across this sample.
Neither the interval nor the extra dimensions are selected by the theory.

## What kind of gap is needed?

Use signature (-+++) and ℏ=c=1. The exterior of a Phase 153 stationary
profile needs a decaying radial solution at a real frequency ω>0.
A free asymptotic wave operator with mass μ allows this for ω<μ.
The [137 rotation spectrum](phase137-spectrum.md) is distinct from
translation, which reaches zero. The [140 disk](phase140-geometry.md)
has dimensionless boundary weights. The [141 levels](phase141-results.md)
belong to a spatial surface. The [149 modular response](phase149-results.md)
does not determine the second translation in [151](phase151-dynamics.md).
A compact spatial box in place of physical space changes the exterior
problem and its boundary conditions. None supplies the required invariant
threshold simply by relabeling its eigenvalues.

## Four-dimensional test including backreaction

Take the Einstein action R/(2κ), κ=8πG, and scalar terms
−(K+ξRF)/2, F=|Φ|², K=∇Φ*·∇Φ, with no potential. This tests a family
of curvature couplings. It does not derive ξ. Metric variation includes
ξ(g_ab □−∇_a∇_b)F on the matter side and moves ξF G_ab to the left.
Tracing and using the wave equation gives

    (1−κξF)R = κ(K−3ξ □F)
    □Φ = ξRΦ,    □F = 2K+2ξRF
    R = κ(1/2−3ξ) □F
    [1−κξ(1−6ξ)F] □F = 2K.

For a static field assume a smooth positive lapse, no inner boundary,
regular centre, finite field and decay to zero. On the physical branch
1−κξF>0, the bracket is positive since it equals 1−κξF+6κξ²F.
K is nonnegative. The static wave operator is a lapse-weighted spatial
Laplacian. The maximum principle forces F=0. In particular conformal
coupling ξ=1/6 gives R=0 directly.

For a harmonic phase the static sign argument no longer applies.
Instead impose ordinary isolated asymptotics with a Schwarzschild-type
falloff, differentiable metric expansion and R=O(r^-3) or faster.
In tortoise distance the spherical radial equation for rΦ has potential
α² ξR plus a metric derivative term O(r^-3). At nonzero real frequency
the integrable tail gives oscillatory waves with constant asymptotic
amplitudes. For example, rotating the first-order radial system by
the inverse free evolution leaves integrable coefficients, whose
fundamental matrix tends to an invertible limit. A nontrivial solution
therefore fails the finite scalar norm requirement. Local curvature
can change the core without opening an exterior gap. This leaves other
asymptotics, interactions and nonspherical time-dependent geometries open.

## Fixed compact surface as a control

Add two dimensions with metric g4 + L²γ, γ the unit-curvature-scale
closed hyperbolic surface. For a minimally coupled massless complex
scalar expand in orthonormal eigenfunctions −Δγ Y_i=λ_i Y_i. Separation gives

    (□4 − λ_i/L²) φ_i = 0,     μ_i L = sqrt(λ_i).

This uses λ directly, without the distance-response shift of 1/4.
It leaves L free, and the constant eigenfunction gives μ=0. The first
three positive modes and the constant are even under the tested half-turn.
Parity cannot separate them. Orthogonal projection can exclude the
constant in a linear model, but requires justification in the full one.

The asymptotic product with flat four-space is not a six-dimensional
vacuum solution. Its internal Ricci tensor is −g_internal/L² while
the external one vanishes. A single cosmological constant cannot
make both blocks Einstein with the same coefficient. Further sources
or dynamics are needed to maintain the radius. A nonconstant mode
also generically produces internal stress variations. We therefore
use an effective four-dimensional tower with fixed G and ignore those
additional metric modes. This is a benchmark, not a consistent lift.

## Fixed physical number

[Calculation](../scripts/phase154.py) · [Turning point](../data/phase154/turn.csv)
· [52 comparisons](../data/phase154/modes.csv)

Let N be physical global scalar number. The dimensionless number used
by Phase 153 for mode i is n_i=G N μ_i²=β λ_i with β=G N/L².
Holding dimensionless n fixed separately for each λ would change the
physical number. Changing length units rescales G quadratically and
leaves β unchanged, checked at three scales. Varying L physically at
fixed G and N changes β.

Refining the first number maximum near central amplitude 0.271058
gave 0.653002992 and 0.653003021 on the two grids. We use ±1e-7
as a numerical screen and ±3 stored resolutions for each λ. These
are empirical tolerances, not rigorous error bounds. At the registered
β=0.1614946643 the central cutoff is λ=4.043496. No comparison straddles it.

| Positive modes below the ceiling | Shapes |
|---|---|
| 3 | O, A±2, A±8, B±2 |
| 2 | A±20, B±8, B±20 |

All first and second ranks pass. No fourth rank passes. This tests
one occupied mode at a time on the traced nodeless branch. Below
the ceiling is a feasibility test, not a proof of stability or of
coexistence. Degenerate eigenvectors need not identify distinct species.

### Sensitivity discovered after the registered test

[Interval check](../scripts/phase154_window.py) intersects the bounds
β > n_max/λ4 and β < n_max/λ3, using adverse endpoints and checking
all lower ranks. The A±20 fourth mode sets the lower edge and the
B−20 third mode sets the upper edge. The common interval is approximately

    0.14251564 < β < 0.14488870.

Its width is 1.65% of its midpoint. This is a consequence of the
sampled separation between ranks three and four combined with a tunable
cutoff. The registered value lies outside. The shapes include isometric
pairs. No probability, universal triplet or lepton mass ratio follows.

![Intervals for the thirteen shapes](../data/phase154/window.png)

## Does total number protect a mode?

[Rotation results](../data/phase154/rotation.csv). Use the constrained
slice of [153](phase153-results.md), rotating f and j into a second
species by the same angle θ. This preserves f·j in every shell and
K=f'²+j² in the radial constraint. With q the second mass divided by
the original, the potential contribution changes by (q²−1) sin²θ f².
The linear mass constraint then gives exactly

    ΔM = (q²−1) sin²θ ∫ r² f² exp(−∫_r^∞ t K(t) dt) dr / 2.

| Phase 153 state | Curvature toward zero mass | Equal mass | Twice mass |
|---|---:|---:|---:|
| Wider | −0.513002 | 0 | +1.539005 |
| Compact | −0.394073 | 0 | +1.182219 |

Both grids passed the registered baseline and curvature checks.
At θ=0.1 toward zero mass the wider state's energy falls by 0.002556
in its original units. The sign persists for any lighter target.
The comparison uses common units throughout, including for the zero mode.

**Accessibility matters.** The free diagonal tower coupled only through
a common four-metric has an independent phase symmetry for each complex
mode. Rotating into an empty mode changes its number and is forbidden
at fixed individual charges. The negative direction is real on the
larger space constrained only by total number. It demonstrates neither
a physical transition nor instability under the free equations.
Interactions allowing exchange would need an explicit symmetry and
energy analysis. A massless final component need not itself be bound.

## Decision and reproduction

The immediate discriminating test is to take the interval unchanged
to geometries outside the original set. Even survival would leave the
physical scale and mode protection to be derived. No charged particle
identification or absolute mass has been obtained.

Run from the root with NumPy, SciPy and Matplotlib.

```powershell
$env:OPENBLAS_NUM_THREADS='1'
$env:OMP_NUM_THREADS='1'
python -B scripts/phase154.py data/phase154
python -B scripts/phase154_window.py data/phase154
```
