# Phase 192 | Reversing the phase current

[Plan](phase192-plan.md) · [Phase 191](phase191-results.md) · [Simulation](../scripts/phase192.py) · [Analysis](../scripts/phase192_analysis.py)

**The breather moved against the incident current in every directional
case.** Reversing the current reversed the motion. Decreasing the incident
amplitude fourfold reduced the shift about sixteenfold. Independent
single-beam runs and the outgoing energy account for the response. This
rejects the proposed identification of the incident carrier with a guiding
wave for the prepared neutral sine-Gordon core. It does not test all
pilot-wave theories or describe an electron.

![Incident intensity, centre motion and amplitude scaling](../data/phase192/reversal.png)

The first two panels show the 0.08 and 0.04 beams interchanged. The left
curves almost coincide. In the last panel the lines join sums from
separate beam runs and the circles show the two-beam measurements.

## What was reversed?

The ideal carrier ψ = (a exp(ikx) + b exp(−ikx)) exp(−iωt) has
ω = 1.8 and k = √(ω²−1). Its intensity and phase current are

    I = a² + b² + 2ab cos(2kx)
    J = Im(ψ* ∂xψ) = k(a²−b²).

Swapping a and b preserves I and reverses J. Multiplying both by a
common factor leaves the candidate v = J/(ωI) unchanged. This choice
recovers k/ω for one beam. It is an assumption about the incident field,
not a guidance equation of sine-Gordon theory. For b/a = 0.5 the maximum
ideal speed is 3k/ω > 1 near minima. The 0.06 ratio keeps even that
maximum below 0.94. We evaluate the candidate locally along the observed
path, near the central antinode, without integrating it through minima.

In 45 [runs](../data/phase192/runs.csv) we used the Phase 191 envelopes,
oscillating core and domain. We prescribed amplitudes directly, leaving
the original energy calibration available for earlier phases. On no-core
runs estimate ψ by φ + iφ_t/ω. For a real monochromatic carrier this
recovers its complex representation. For the finite nonlinear trains
it is a diagnostic. Use a fourth-order spatial derivative and sample
|x| ≤ 1 over t = 48 to 120. [Incident samples](../data/phase192/incident.csv)
are ordered from −1 to +1 in 0.1 steps.

Every [control](../data/phase192/controls.csv) passed. Comparing intensity
at identical points before and after reversal gives a relative RMS
difference at most 0.47%. RMS temporal variation about the local time
mean is below 0.13%. Current reverses sign at every sampled point.
The measured pattern is therefore approximately stationary. These are
incoming fields without the breather, not a reconstruction inside it.

## The amplitude test

For the rightward current and b/a = 0.5 the following values are in
dimensionless model units. Reversal gives opposite signs.

| Strong amplitude | Mean candidate velocity on path | Fitted core velocity | Final shift |
|---:|---:|---:|---:|
| 0.08 | +0.27917 | −0.0005443 | −0.063440 |
| 0.04 | +0.27776 | −0.0001378 | −0.015839 |
| 0.02 | +0.27735 | −0.0000345 | −0.003948 |

For ratio 0.06 at full amplitude the candidate gives +0.73913 and
the core −0.0007228. Both position markers give the opposite sign
to guidance for both ratios and all amplitudes. No directional case
meets the 20% agreement target. Balanced beams and the unforced core
give zero net motion to 1e-8. See [comparisons](../data/phase192/comparison.csv).

The velocity is a linear fit to the 33-sample cycle-averaged position,
using the [Phase 191 markers](phase191-results.md), over the overlap
window. The candidate is the mean of pointwise velocities along that
position, interpolating I and J separately. The final shift uses the
main marker at t = 192. From the endpoint amplitude ratio the
[power exponents](../data/phase192/scaling.csv) are 1.989 and 1.990
for speed, 2.003 and 2.004 for displacement. These three-level trends
support a quadratic response over the sampled range.

## Two checks on the physical explanation

1. At full amplitude and ratio 0.5 the single beams move the centre
   −0.084525 and +0.021088. Their sum gives −0.063437 against −0.063440
   observed. Across all cases the largest fractional residual is below
   0.006%, smaller than the [mesh sensitivity](../data/phase192/mesh.csv).
   No precise nonlinear correction can be inferred from that residual.
2. In a [follow-up](phase192-followup.md) we measured where energy went.
   For energy density e = (φ_t²+φ_x²)/2 + 1−cos φ, local conservation
   gives dM/dt = P for M = ∫x e dx and P = −∫φ_t φ_x dx in the absence
   of boundary flux. Subtract the packet-only and free-core records from
   the combined evolution. At t = 192 the exterior excess moment for
   ratio 0.5 and cut |x| > 20 was +0.81105. Dividing its negative by
   the breather energy 12.8 with the tiny initial overlap correction
   gives −0.06336. All nine comparisons across cuts 16, 20, 24 and three
   grid/ratio combinations agree within 0.17%. The largest residual
   incident-only interior moment was 0.00138. This is a conservation
   check using the outgoing field, not a forecast made before scattering.
   See [moments](../data/phase192/moments.csv) and [budget](../data/phase192/budget.csv).

## Why a weaker field cannot fix this particular proposal

The amplitude dependence has a general finite-time explanation. Let w
be the field with the incoming packets minus the free breather B.
For fixed boundaries take

    H = ∫(w_t² + w_x² + w²) dx / 2.
    H' = ∫ w_t [w − sin(B+w) + sin B] dx ≤ 2H.

This uses the unit Lipschitz bound of sine. Thus H(t) ≤ exp(2t) H(0).
With fixed packet shape and amplitude ε, H(0) is O(ε²). At fixed finite
time the solution approaches the unforced one in the energy norm.
For the local energy centroid this implies convergence because the window
is bounded and the free-core energy there is positive. Both current
directions therefore approach the same free motion. The proposed phase
law keeps two opposite nonzero velocities as ε decreases. The estimate
proves continuity only. It gives neither the observed exponent nor its
sign, and it does not cover observation times diverging with 1/ε.

A physical field amplitude changes incident energy. Rescaling a quantum
state representative leaves its physical ray unchanged. A future model
must justify identifying those two operations or supply a different
guiding variable. An independently prepared weak packet cannot enforce
the proposed law for a fixed free core in this limit.

## Reproduction and limits

Use Python with NumPy, SciPy, pandas and Matplotlib from the root.

~~~powershell
$env:OPENBLAS_NUM_THREADS=1
python -B scripts/phase192.py repeat192
python -B scripts/phase192_analysis.py repeat192
python -B scripts/phase192_moment.py repeat192
~~~

The [traces](../data/phase192/trace.csv) sample every 0.32. The main
grid uses h = 0.1, Δt = 0.04, with both halved for the forward ratio
0.5 tests. The largest changes in fitted velocity and shift were 0.13%
and 0.20% of their full-strength values or less. Maximum sampled
relative energy drift was below 1e-5. The Phase 191 moving control
reproduced to 1e-10 tolerance after the simulator extension. All seven
main tables reproduced from an archive of c84abbe after newline
normalization. The [moment code](../scripts/phase192_moment.py) reuses the
integrator with a separate full-domain energy and momentum measurement.
Both follow-up tables reproduced from an archive of 24f98f0.
