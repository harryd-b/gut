# Phase 185 | A shared clock gives consistent histories but wrong travel times

[Plan](phase185-plan.md) · [Previous experiment](phase184-modular.md)

The finite modular clocks fail the physical propagation test. Even allowing
each clock its own constant time multiplier leaves incompatible arrival times
within each resolved model. The continuum limit remains open.

![Signals at three distances](../data/phase185/arrival.png)

## What the observers see

For the charged background at h = 0.005, wall 18, region radius 2.6 and
eight added sine modes, kick the width 0.2 probe at 0.4. Use the free inner
calibration s = t/1.421255804 throughout. Times below are first crossings
of 5% of each physical peak in model units. Early response is the maximum
absolute signal before 90% of the support gap travel time divided by that peak.

| Detector | Support gap | Physical time | Clock prediction | Early response |
|---|---:|---:|---:|---:|
| 1.0 | 0.2 | 0.47250 | 0.04125 | 22.4% |
| 1.6 | 0.8 | 1.07000 | 0.14500 | 16.1% |
| 2.2 | 1.4 | 1.67000 | 0.33125 | 23.6% |

The physical reference comes from the radial lattice wave equation. A modular
transformation need not be implementable as physical evolution. These early
responses give no evidence of faster-than-light communication.

## Transfer and a further timing check

[Responses](../data/phase185/response.csv) include eight self-responses and
24 disjoint pairs per clock. Indices 0–3 correspond to radii 0.4, 1, 1.6,
2.2 at half-width 0.2. Indices 4–7 repeat those radii at half-width 0.15.
The impulse matrix is symmetric by construction, so each pair covers both
directions. Overlapping probes at the same radius were excluded from cross tests.

- 245 of 288 clocks passed the numerical checks. Of 5,880 disjoint comparisons
  none met the joint thresholds. These are correlated tests on related grids.
- With fixed calibration the minimum early fraction was 2.60% and the median
  21.50%. The physical maximum was 1.09e-8 or less. Minimum relative waveform
  error was 42.05% against the 10% limit. With per-run inner recalibration
  the minimum error was still 40.60%.
- Halving the sampling step changed the 5% times by at most 0.00125 and
  relative errors by less than 0.0017. The early fraction can move by up
  to 0.0146 across both calibrations. Waveform failure alone is decisive.

![Early response by expansion](../data/phase185/leakage.png)

As an exploratory check, let a further positive multiplier stretch all
predicted times in one model. For observed crossing p, physical crossing b
and sample step d = 0.00125, allow either crossing to have occurred up to one
sample earlier. The acceptable interval extends from (b-d-0.05)/p to
(b+0.05)/(p-d). All 24 crossings were sampled for every resolved clock.
The [intervals](../data/phase185/intervals.csv) have empty common intersection
in every case. In the example above pair (0,5) requires at least 10.2647
while (2,3) allows at most 3.4958. This is a sampled timing diagnostic,
subject to missed sub-step excursions. It tests only constant rescaling.

## Why hidden history matters

For visible and hidden blocks A,B,C,D of the generator, the visible derivative
is Ax plus the convolution of B exp(Ds) C with x, for zero hidden initial
displacement. Independent 64-node Gauss quadrature on the full trajectory at
s = 0.4, 1, 2 reproduced that derivative to normalized error below 3e-13.
The test verifies elimination given the common dynamics. It does not infer
those dynamics from visible records.

For pair (0,2) in the example at s = 0.4 the shared response is +0.011852,
deleting the hidden directions gives +0.002163 and rebuilding the pair
clock gives −0.001140. See [memory](../data/phase185/memory.csv).

## Precision and convergence

With F the orthonormal retained basis in physical mode coordinates, write
H = (2w)^(-1/2) F = QR and K = (w/2)^(1/2) F. Since HᵀK = I/2,
the squared singular values of (I−QQᵀ)KRᵀ equal ν²−1/4. This avoids
subtracting nearly equal eigenvalues. Use log(1+(ν+1/2)/σ²) for the
modular frequency. The implementation conservatively excludes entire runs
with minimum σ below 1e-9 or validation residual above 1e-8.
All 36 largest sine runs and seven at 16 modes remain unresolved.
No mode clipping or temperature was used. We did not recover those runs
with arbitrary precision. The free reference used eight modes under this rule.

The maximum accepted invariance, rotation or exponential residual was
1.68e-9. [Checks](../data/phase185/checks.csv) leave unaccepted rates blank.
[Bounds](../data/phase185/bounds.csv) sum absolute physical spectral weights
above 0.5 radians per fine step. The amplitude contribution is below 6e-19
and slope below 2.4e-16. All retained modular frequencies meet that step limit.

[Changes](../data/phase185/changes.csv) compare fixed-clock traces over 0–3
relative to the finer trace. Even the smallest worst-channel change on
doubling the added span was 109% to rounding. The 5% convergence requirement
fails. Finite exponentials are analytic, including the physical lattice.
A sequence uniformly bounded on compact subsets of a common complex
neighbourhood across the front could only have analytic subsequential limits
there. Silence followed by response requires losing that regularity. No
continuum conclusion follows from this finite series.

## Does the state fix the time law?

A [thermal control](../data/phase185/thermal.csv) recovers the known finite
chain after calibration to within 1e-10. Rotating its modes while holding
detectors fixed preserves frequencies and spoils the response.

In dimensionless canonical normal coordinates any Hamiltonian summing
positive rates times (P²+Q²)/2 has the same product ground state. Replace
w by w²/w₀ with w₀ chosen to match the inner slope. The free (0,2) signal
then reaches magnitude 0.01858 before time 0.72, despite an identical
[vacuum](../data/phase185/vacuum.csv). The alternative changes the kinetic
matrix in the original coordinates. Imposing unit kinetic matrix and a
positive quadratic position potential would fix the stiffness from the
position covariance X as (2X)^(-2). That assumption supplies physical input.
The original vacuum was itself built from a local operator.

## What persists?

[Return amplitudes](../data/phase185/returns.csv) measure the modulus of the
normalized overlap of the inner kick with its evolution in canonical modular
normal coordinates. Weights are squared kick components. In 227 clocks the
overlap fell below 1/e by s = 40. Every one later recovered to at least
0.776 of its initial value. The other 18 yield only a window bound.
Cycles use the weighted mean frequency and first crossing, with no exponential
fit. In the charged example eight sine modes give no crossing through 54.6
mean cycles, while 16 give a crossing around 2.66 cycles.

These finite sums can dephase and revive. They supply no physical lifetime,
outgoing flux or electron stability prediction. Failed calibration prevents
comparison in physical units with [Phase 168](phase168-results.md).
A constant dilation preserves cycles per e-fold.

The next discriminating test is whether overlapping regions can jointly
select a physical generator from independently specified local commutators
and conservation laws. First test whether the squared-rate alternative
survives those conditions and identify any kinetic assumption they require.

## Reproduction

From the repository root with Python, NumPy, SciPy, pandas and Matplotlib,
use new output directories. The first command script reruns Phase 184 if
the baseline directory is absent.

~~~powershell
$env:OPENBLAS_NUM_THREADS=1
python scripts/phase185_controls.py test185 baseline185
python scripts/phase185.py test185
python scripts/phase185_summary.py test185
~~~

A detached checkout of 8d8b266 reproduced all ten CSV tables within absolute
1e-10 and relative 1e-8 tolerances. The leakage plot was added afterwards.
