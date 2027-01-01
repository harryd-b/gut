# Phase 190 | Can a field create and guide its own particle?

[Plan](phase190-plan.md) · [Follow-up prediction](phase190-followup.md) · [Simulation](../scripts/phase190.py)

**The same field can carry a persistent core and move it through scattering
in our reduced model. We did not obtain a pilot-wave law.** In three
dimensions, separating the electric source leaves the neutral winding
without its original size balance. The two calculations below concern
different equations. Neither is a four-dimensional electron solution.

The motivation is the double-solution programme, in which a localized
concentration and an extended wave are dynamically related. See
[Drezet on phase harmony](https://arxiv.org/abs/2205.04706). Here the
operational question is whether the existing equations enforce guidance
without supplying the [Phase 189 velocity law](phase189-results.md).

## 1. Can the three-dimensional winding persist?

Use the flat, neutral sigma sector of [Phase 161](phase161-equations.md).
For a static rescaling F(r/s), gradient energy scales as s. Every nonzero
finite-energy static candidate can lower that energy by shrinking.
The charged control has a 1/s Coulomb contribution, restoring the
minimum but also the [Phase 188 size conflict](phase188-results.md)
under the literal static interpretation. A source at the centre with a
fixed independent regulator adds no s-dependent restoring term.

An explicit time-dependent check uses the known self-similar wave map
in reversed target orientation. See [Roland Donninger
on equivariant blowup](https://arxiv.org/abs/1003.0707) for background.

    F_tt − F_rr − (2/r) F_r + sin(2F)/r² = 0
    F = π − 2 arctan(r/s),       s = T − t > 0.

The half-winding radius is s and the central gradient magnitude is 2/s.
In the reduced energy convention the integral of
r²(F_t² + F_r²) + 2 sin²F from 0 to s is 2s. Substitution u = r/s gives
the primitive 4s u³/(1+u²). Thus the field steepens even as energy
inside the shrinking cone falls. The [checks](../data/phase190/collapse.csv)
verify the equation and integral at five scales.

The uncut solution has infinite total kinetic energy. At t = 0 keep
the exact data through a radius greater than T, smoothly taper both F
and F_t to zero farther out and reconstruct the unit field. This has
finite energy and winding one. Finite propagation preserves the explicit
interior solution up to the apex in its domain of dependence. This
exhibits a collapse channel, without establishing generic collapse or
excluding all oscillatory configurations.

## 2. Does the phase select the centre velocity?

Near the antipode write U = (−√(1−|u|²),u). A regular zero of u has
velocity X' = −(∇u)⁻¹ u_t, with ∇u the component-by-coordinate Jacobian.
The second-order wave equation permits independent tangent velocity data.
For a local example take the first time jet at t = 0 of

    u = b(x,y,z−dt) + ε (cos θ−1, sin θ, 0),     θ = kz−ωt.

Only the initial data are prescribed. This is not a plane wave asserted
to solve the nonlinear equations for all time. Use a small chart with
a smooth cutoff into a radial winding. The Jacobian determinant is b³.
At the origin the exact initial velocity is (0, ε(ω−kd)/b, d).
The same carrier permits d = −0.3, 0 and +0.3 in the
[centre checks](../data/phase190/centre.csv). Moreover the phase of
u₁+i u₂ itself is undefined at the zero. A separate condition must
identify a regular guiding phase and select correlated data. This
example tests automatic guidance from a specified carrier only.

## 3. A stable core and an extended wave in one nonlinear field

The [Phase 152](phase152-results.md) sine-Gordon equation
φ_tt − φ_xx + sin φ = 0 has a stable kink K = 4 arctan(exp x)
of energy 8. The proposed fixed-area vacuum gravity lift failed, so
this is a one-dimensional control. Winding is supplied in the initial
data. Smooth fixed-boundary evolution cannot produce unit winding from
the zero-winding vacuum.

**Emission.** Start from a 10% broadened kink at rest with no incident
wave. Symmetry fixes its centre. At t = 56 about 0.0264 energy lies
outside |x| = 10 on the finer mesh, compared to less than 2e-7 initially.
The initial excess is 0.03636. The kink emits a disturbance without
selecting a direction. The static kink emits none in the exact equation.
This finite window cannot establish a lasting self-generated guide.

**Incidence.** Write A = ∂x + tanh x. The linearized operator A†A
has translation mode K' and AA† = −∂x² + 1. Apply A† to a free
positive-frequency packet after dividing its Fourier amplitude by
−1−ik, then take the real part. This gives a linear solution with the
desired incoming amplitude and zero linear projection onto K'. Use
it only to initialize the full nonlinear evolution. The initial incident
envelope has centre −20, width σ = 4, carrier k = 1.5 and group velocity
k/√(1+k²) = 0.83205. The carrier is a property of the prepared packet.

![Core motion and independent tests](../data/phase190/motion.png)

The π crossing responds linearly as −δφ(0,t)/2, including temporary
deformation. A second marker fits the translated kink by setting the
residual projection on K' at the origin to zero. Late in the run the
two agree. The lines in the right panel are predictions. The circle
and plus symbols for the two carrier frequencies nearly coincide.

| Incident amplitude | Peak absolute midpoint motion | Final fitted position |
|---:|---:|---:|
| 0.01 | 0.003988 | −0.00008862 |
| 0.02 | 0.008055 | −0.00035450 |
| 0.04 | 0.016427 | −0.00141795 |
| 0.08 | 0.034124 | −0.00567115 |
| −0.08 | 0.034245 | −0.00567117 |

Reversing incidence reverses the displacement. Changing the phase by π
leaves almost the same final shift. The shift tends to zero quadratically
as amplitude falls at fixed carrier, unlike a velocity set only by a
normalized phase gradient. There is no observed sustained co-motion.
The incident packet is an independent excitation. A special family
with correlated initial data remains possible.

## 4. Why does the core shift backwards?

The transmitted linear amplitude is (1−ik)/(−1−ik), of unit modulus.
Its phase advances the wave packet by 2/(1+k²) in the spectral first
moment. For a real field represented as the real part of a right-moving
positive-frequency wave, the energy weight is
ε²(1+k²)|f̂(k)|²/2 with unitary Fourier normalization. The product
integrates to ε²∫|f|² dx. The left-moving tail is negligible for the
chosen carriers. Since the total energy first moment evolves at constant
slope equal to momentum, the kink must compensate in the separated
weak-wave approximation. For a Gaussian amplitude of width σ,

    ΔX ≈ −ε² σ √π / 8.

This explanation was developed after the first runs. The coefficient
was then [recorded](phase190-followup.md) before varying σ, k and ε
in eight [new runs](../data/phase190/prediction.csv). All passed the
1% target. The worst relative discrepancy was 0.00468%. The projection
changed by under 3e-10 over the final 3.2 time units in these tests.
These are finite-time numerical comparisons, not an all-orders proof.

## 5. What would count as phase locking?

A boosted [breather](phase152-results.md) gives a useful warning.
Its oscillation phase is ωγ(t−vx), so the ratio of spatial wave number
to temporal frequency gives v. The Lorentz boost already chose v.
The envelope is localized, the solution is neutral and the phase is
internal. This identity alone cannot show an independently variable
external phase steering a particle. Likewise a measured displacement
does not by itself identify guidance.

A sharper next test would use a localized oscillation in a broad standing
wave with a movable interference minimum. Vary the relative phase at
fixed incident energy and test for sustained tracking, stability to
initial velocity perturbations and the force predicted by ordinary
scattering. A phase-sensitive force alone would still be insufficient
to recover the quantum velocity law or many-body guidance.

## Numerical checks and reproduction

[Summary](../data/phase190/summary.csv) · [Time series](../data/phase190/motion.csv)
· [Follow-up code](../scripts/phase190_check.py)

Fourth-order spatial differences and classical RK4 use Δt = 0.4h,
h = 0.08 or 0.04, fixed vacuum endpoints near ±96 and observations
every 0.32. The central packet cannot reach a wall and return during
the run. Gaussian tails and discretization prevent exact compact
support. Winding is enforced by the endpoints. Maximum sampled relative
energy drift was below 1e-8. At amplitude 0.08 halving h changed the
final projection by less than 1.5e-7. The exterior-energy diagnostic
uses a second-order gradient, separately from the discrete total energy.

Run from the root with NumPy, SciPy and Matplotlib installed.

~~~powershell
$env:OPENBLAS_NUM_THREADS=1
python -B scripts/phase190.py repeat190
python -B scripts/phase190_check.py repeat190
python -B scripts/phase190_plot.py repeat190
~~~

A clean archive of 640804b reproduced all five parsed CSV tables exactly.
