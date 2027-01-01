# Phase 191 | Does interference steer a localized oscillation?

[Plan](phase191-plan.md) · [Phase 190](phase190-results.md) · [Runs](../data/phase191/runs.csv)

**No sustained tracking, restoration or 3:1 phase locking passed the
registered tests.** A stable oscillating core survived the encounter.
The two single-beam displacements account for the final shift to within
0.000012 model length units. This is a finite test of the neutral
one-dimensional sine-Gordon breather. It does not settle pilot-wave
models with other dynamics, frequencies or specially correlated states.

![Motion, return and phase tests](../data/phase191/tracking.png)

## Was there a moving pattern to follow?

Use the [Phase 152](phase152-results.md) equation φ_tt − φ_xx + sin φ = 0.
The exact isolated breather has rest frequency 0.6, inverse width 0.8
and energy 12.8. The vacuum dispersion ω² = 1+k² prevents an incident
propagating wave at the fundamental. Test the third harmonic, which is
present because the breather waveform contains odd harmonics.

Two finite trains start 14–130 units away on either side with smooth
edges and a plateau from 30 to 110. Their initial velocities translate
the envelope at group speed and the carrier at phase speed. Each beam
is normalized separately to energy 0.995328 at full strength. Changing
relative phase through 0, π/2, π and 3π/2 changes the total prepared
energy by less than 3e-8. At half strength the beam energy is one quarter.
The equations evolve freely after preparation.

With positive wave numbers k₊, k₋ and opposing directions the minimum
moves at (ω₊−ω₋)/(k₊+k₋). Choose 1.86 and 1.74 and place the nominal
minimum at zero at t = 48. Track one continuous fringe through t = 120,
without jumping to a nearer one. In [no-core controls](../data/phase191/patterns.csv)
fit φ + iφ_t/1.8 on |x| ≤ 12 to the two travelling exponentials.
The unwrapped relative phase gives travel 2.88723 against 2.88746
expected, RMS position error 0.00470. The amplitude imbalance relative
to the sum stays below 2.71%, so the minimum need not reach zero.
The equal-frequency minimum stays at zero. Leftward travel uses the
reflected ideal control. This measures the incident pattern in the
absence of the core. The core can distort the field locally.

## Motion and restoration

[Positions](../data/phase191/transport.csv) are in dimensionless units.
The main marker uses a localized oscillation amplitude. A second marker
uses the energy centroid. Travel is the difference of 33-sample averages
centred at t = 48 and 120, approximately one cycle each. The final column
is the position at t = 192 after passage.

| Initial condition | Core travel | Energy centroid travel | Final position |
|---|---:|---:|---:|
| At rest, rightward minimum | +0.02761 | +0.01072 | +0.01333 |
| At rest, leftward minimum | +0.01069 | −0.01058 | −0.01264 |
| At rest, stationary minimum | −0.00466 | +0.00013 | +0.00071 |
| Given fringe speed, waves present | +2.89638 | +2.78766 | +7.68389 |
| Same speed, no waves | +2.88709 | +2.88725 | +7.67417 |

The largest apparent tracking from rest is less than 1% of the fringe
travel, far below 80%. RMS separations 1.65 and 1.68 exceed the allowed
0.525. Small displacements during overlap depend on the marker and even
their sign can differ. The speed-matched case starts at x = 0 at t = 0,
so it has already moved by the start of the measurement. It tests velocity
retention, not capture at a prescribed initial phase. Free motion explains
almost all its travel.

- Starting ±0.6 from the stationary minimum gives final overlap cycle means
  +0.583 and −0.611. Neither approaches the required distance 0.3. After
  passage both are within 0.001 of their original positions.
- Starting with velocities ±0.008 gives travel +0.592 and −0.565 against
  0.576 free magnitude. There is no halving of drift.
- With stationary fringes, varying the relative phase gives final positions
  between 0 and 0.00071 to displayed precision. With moving fringes the
  phase variants give +0.01310 to +0.01333. The small differences are
  comparable to mesh effects. Halving amplitude reduces the latter
  minimum case to +0.00343.

## Does the clock adjust to the incident wave?

For a resting isolated breather define y = tan(φ/4) and

    Z = φ_t (1+y²)/(4 × 0.8) + i (0.6/0.8) y.

Then Z = sech(0.8 x) exp(i 0.6 t) for the centred unshifted solution.
Use the centroid of |Z|⁴ on |x| ≤ 12 as the main position marker and
interpolate Z there. Incoming radiation contaminates this phase estimate.
Use an antinode at the core for the locking tests, since the incident
field vanishes at an ideal node. Measure the [incident phase](../data/phase191/carrier.csv)
in separate no-core runs from the negative argument of the sum of the
two fitted complex amplitudes. Define mismatch as three times unwrapped
core phase minus unwrapped incident phase. Drift is a linear fit over
the 72-unit window multiplied by its duration. The plot shows raw change
from the start of the window.

| Drive | Mismatch range (rad) | Fitted drift (rad) | Free comparison (rad) |
|---|---:|---:|---:|
| 1.74 | 5.18 | +4.42 | +4.36 |
| 1.80 | 0.93 | −0.11 | +0.03 |
| 1.86 | 5.02 | −4.40 | −4.29 |

Both detunings exceed π/2 range and fail the required 75% reduction
in drift. The [phase data](../data/phase191/phase.csv) show why near
agreement at 1.80 is insufficient. The free clock already matches.
The window covers about 6.9 core cycles. A narrower locking band or a
different coupling is unresolved.

## What accounts for the shift?

Use otherwise identical single-beam runs with each beam retained in turn.
For the rightward minimum one beam gives −0.080102 and the other +0.093417.
The sum +0.013315 agrees with +0.013327 for both beams. The stationary
sum is +0.000699 versus +0.000707 observed. [Residuals](../data/phase191/superposition.csv)
are smaller than the changes on refining the two-beam mesh. This empirical
control explains the observed displacement at this resolution. It does
not prove exact additivity or apply the Phase 190 kink formula to a breather.

## Numerical limits and reproduction

[Simulation](../scripts/phase191.py) · [Carrier controls](../scripts/phase191_controls.py)
· [Analysis](../scripts/phase191_analysis.py) · [Traces](../data/phase191/trace.csv)

Fourth-order spatial differences and RK4, h = 0.1 and Δt = 0.04, with
both halved for the stationary and moving minimum. Sample every 0.32.
The walls at ±180 cannot return an edge signal to the measurement region
by t = 192 at unit continuum speed. Sampled relative energy drift stayed
below 1.15e-5. The final markers agree to within 0.007. Halving both
steps changed main-marker travel by less than 0.00013. The small final
stationary displacement changed by about 0.00040. Avoid assigning physical
meaning to differences of that order. The initial solution is a prepared
sum of fields, not a derivation of the incident wave from the core.

Run from the root with NumPy, SciPy and Matplotlib.

~~~powershell
$env:OPENBLAS_NUM_THREADS=1
python -B scripts/phase191.py repeat191
python -B scripts/phase191_controls.py repeat191
python -B scripts/phase191_analysis.py repeat191
~~~

The 29 main runs and three carrier controls were repeated from an archive
of 4c2e48c. Reanalysis reproduced all seven CSVs after newline normalization.

A more direct next test of guidance would hold an interference pattern
fixed while changing the phase current. Two unequal counterpropagating
waves at equal frequency have stationary minima and a net current that
reverses when their amplitudes are exchanged. Compare the inferred phase
velocity field with the trajectory and the single-beam controls. A moving
intensity minimum is not itself a Bohmian trajectory.
