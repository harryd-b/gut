# Phase 193 | Which motion does configuration space select?

[Plan](phase193-plan.md) · [Gaussian tests](../scripts/phase193.py) · [Metric follow-up](phase193-followup.md)

**A conditional derivation succeeds.** Given commuting configuration
observables, a time generator and the state's ordinary mean-square error,
the best prediction of instantaneous velocity from configuration alone
recovers the usual phase guidance for a spinless Schrödinger particle.
The project has yet to show that this prediction is the actual velocity
of a geometric core, or that its own modular clock is the physical generator.

This distinction matters after [Phase 192](phase192-results.md). Multiplying
a wavefunction by a nonzero constant leaves the prediction unchanged.
Changing the amplitude of a classical incident wave changes its energy.

## Derive the rule without prescribing a trajectory

Take ℏ = 1. For commuting Q with joint distribution μ in state ρ, put
D_i = i[K,Q_i]. Seek a real function v_i of Q minimizing

    tr ρ (D_i − v_i(Q))².

Assume finite second moments and well-defined products. Variation against
every real test function f gives

    ∫ f(q) v_i(q) dμ(q) = Re tr ρ f(Q) D_i.

The solution is unique up to μ-null sets. Changing it by u adds exactly
∫u² dμ to the loss. This is orthogonal projection in the real inner
product Re tr ρ A B on self-adjoint observables. The use of Q and this
loss are inputs. No assertion that measurements reveal individual paths
is needed to solve the estimation problem.

For a pure state and K = Σ P_i²/(2m_i) + V(Q), D_i = P_i/m_i.
In position representation the normal equation gives

    v_i(q) = Im(ψ* ∂_i ψ)/(m_i |ψ|²) = ∂_i arg ψ / m_i.

This holds away from nodes. In this Hamiltonian class the commutator
with f(Q) is the symmetrized product of its gradient and D. Consequently
the same projection transports the position distribution. This is a
known connection between the quantum current and the real weak value
of velocity, discussed by [Wiseman](https://arxiv.org/abs/0706.2522).
It does not imply that minimizing an estimation error is a law of motion.
The pure control uses an external Hamiltonian. A pure global state has
no faithful density matrix on the full operator algebra.

## Nonlocality and missing information

For the two free centres of [Phase 189](phase189-results.md), propagate
the initial covariance with the free canonical generator and use only
velocity-position covariances for the projection. At t = 2 the derivative
of the first predicted velocity with respect to the second position is
−0.110294 for widths 2 and 1, zero for equal widths. Across the ten
[checks](../data/phase193/free.csv) the maximum error against the earlier
phase derivative is below 3e-17. Integrated covariance error is below
1.8e-11. This recovers the earlier solution by another calculation.

A more discriminating example consists of two joint wavefunctions

    ψ± ∝ exp[−(q₁²+q₂²)/4] exp[±i q₁q₂].

Their joint position densities agree. Tracing out coordinate 2 gives the
same kernel for both signs, proportional to
exp[−(x²+y²)/4 − (x−y)²/2]. The other marginal is identical by symmetry.
Hence every measurement restricted to one subsystem at this instant,
including its own modular generator, misses the sign. Yet the joint
free-clock velocities are ±(q₂,q₁). At (1,1) both coordinates move in
opposite directions between the two preparations. For either sign the
remote velocity averages to zero at fixed local position. This supplies
no signalling protocol. [Marginals](../data/phase193/marginals.csv)
verify both reduced covariances and their vanishing projected rates.
The partial trace used here differs from conditioning on the actual
other coordinate. See [Dürr et al.](https://arxiv.org/abs/quant-ph/0311127).

Even full knowledge of μ(t) leaves freedom. For Gaussian position
covariance X, adding c R X⁻¹q with R a planar quarter turn preserves
the same continuity equation. Its density-weighted divergence is zero.
With c = 0.5 the alternative flow at t = 2 differs from the original
linear map by 0.936 in Frobenius norm for widths 2 and 1. Both transport
the entire Gaussian distribution correctly. The alternative fails the
ordinary projection condition. It is a counterexample to uniqueness
from density transport alone.

## What does the project's own clock do?

Order the canonical variables as (Q,P), with symmetrized covariance V,
position block X and generator G. Let H be the first n rows of G.
For centred Gaussian states the symmetrized pairing with a function
of Q equals the corresponding Gaussian phase-space integral because
the other factor is linear. Thus the optimal field is Bq with

    B = (H V)[:,Q] X⁻¹,       dX/ds = B X + X Bᵀ.

The second identity follows by differentiating V. The integrated tests
solve the time-varying equation for the entire linear map and compare
with direct covariance evolution. Gaussian closure is essential here.

Rebuilt clocks use G = −2i arccoth(2i V J), J the canonical symplectic
matrix. In a single thermal normal mode V = νI this gives
log[(ν+1/2)/(ν−1/2)] J, and symplectic conjugation gives the general
formula. It agrees with the earlier block construction.

All 48 [radial runs](../data/phase193/radial.csv) reproduce the
[Phase 184](phase184-modular.md) kick slopes. The two or three Qs here
are smeared field amplitudes, not particle positions.

- In the reference state V has zero momentum-position block and Q' = AP.
  Consequently B = 0, despite nonzero response to a kick. The mean
  square residual is positive. The symmetrized two-time position
  covariance at modular time 0.4 differs from frozen paths by 22.9–30.9%
  of the initial covariance norm. Projected paths cannot be substituted
  for all operator correlations. This is not a sequential measurement test.
- Apply the phase exp(i q₁ q_n), giving the shear P → P + LQ, with L
  symmetric and unit corner entries. Keeping the reference clock yields
  B = AL. For the fine charged triple at wall 18 and width 0.2 the outer
  coordinate contributes +0.278853 to the inner velocity per unit amplitude.
- Rebuild the clock from the sheared state and the generator conjugates
  with the shear. Q' becomes A(P−LQ). The two terms cancel in projection,
  leaving norms below 3.1e-15. The same cancellation holds for any
  position-dependent unitary phase commuting with Q if both the state
  and generator are conjugated. A joint phase alone cannot manufacture
  guidance this way.

## Stationary circulation and the choice of geometry

Stationarity does allow a current. As a positive control take a faithful
two-mode Gibbs state with K = β[(P²+Q²)/2 + Ω(Q₁P₂−Q₂P₁)] up to a constant,
|Ω| < 1. In circular modes the variances are ν± = coth[β(1±Ω)/2]/2.
Writing x = (ν+ + ν−)/2 and z = (ν+ − ν−)/2 gives X = xI and momentum-
position block zR. Since Q' = β(P+ΩRQ), the projected angular rate is

    β(Ω + z/x) = β[Ω − sinh(βΩ)/sinh β].

At β = 2 and Ω = 0.5 the rate is +0.351946 per modular unit. Reversing
Ω reverses the circulation. Zero flow preserves the same density but
increases ordinary squared error from 5.8511 to 6.0535. This example
supplies rotation in the state. It does not derive rotation of the
radial system. See [rotating controls](../data/phase193/rotation.csv).

The [follow-up calculation](../scripts/phase193_metric.py) keeps the
state, clock and configuration fixed and changes only the distance used
for projection. Consider the [Kubo–Mori canonical correlation](https://www.wias-berlin.de/preprint/1710/wias_preprints_1710.pdf)

    (D,F) = ∫₀¹ tr(ρ^s D ρ^(1−s) F) ds.

For the state's own K = −log ρ and D = i[K,Q], differentiating
ρ^s Q ρ^(1−s) makes the integral −i tr ρ [Q,F]. This is zero for
every F = f(Q). Thus this metric assigns **zero** projected velocity
even to the rotating example. This identity applies directly to faithful
finite matrices and to the thermal examples with convergent traces.
It need not hold for an independently fixed physical generator.

Independent imaginary-time quadrature gives canonical rates below
2e-14 in the [oscillators](../data/phase193/metrics.csv). A finite
[three-level ring](../data/phase193/ring.csv) checks all diagonal
functions explicitly. The ordinary projected derivative at the middle
site switches between ±0.55425, while the canonical projection vanishes.
This finite check concerns operator projection, not a continuous particle
trajectory on a discrete set.

## Decision and next physical test

The strongest surviving route is a **shared reference clock** acting
on distinct preparations, together with a position-conditioned current.
[Phase 185](phase185-results.md) already showed that the tested radial
modular clocks fail physical propagation. A new state-dependent time
calibration would not fix that problem.

Next compare both candidate rules against a specified detector protocol:
weakly record an initial configuration and condition on a later position
after a short delay. Include the opposite-phase pair, finite measurement
strength, backreaction and a control with the remote coordinate discarded.
Establish what is operationally measurable before assigning trajectories
to geometric cores. Agreement with one measurement procedure would still
require a separate argument for actual unobserved motion.

## Reproduction

From the repository root with Python, NumPy and SciPy installed,

~~~powershell
$env:OPENBLAS_NUM_THREADS=1
python -B scripts/phase193.py repeat193
python -B scripts/phase193_metric.py repeat193
~~~

A clean archive of 8fcba48 reproduced all six tables with absolute
tolerance 1e-10 and relative tolerance 1e-9.
