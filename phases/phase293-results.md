# Phase 293 | Can temporal warping maintain a circulating wave?

[Plan](phase293-plan.md) · [108 evolutions](../data/phase293/summary.csv) · [Time series](../data/phase293/series.csv) · [Return intervals](../data/phase293/cycles.csv) · [Clock sensitivity](../data/phase293/clocks.csv)

**Result.** A spherical time-dependent metric transfers energy to and from a transverse wave. Seven of sixteen baseline degree-64 perturbations finish with higher energy. All eight opposite-sign pairs lose energy on average. Every run loses net angular momentum through the measurement surface. There is no evidence for sustained maintenance or a selected coupling.

![Wave energy and angular momentum](../data/phase293/maintenance.png)

## A. Two budgets

Use the Phase 292 Maxwell probe with a complex mode and azimuthal number $m=\ell>0$, representing the two real quadratures of a travelling pattern. Fix equilibrium optical distance $dx=dr/b_0$, let $B=b/b_0$, $W=\ell(\ell+1)(\nu/r)^2/B$, and define $p=a_t/B$. Then

$$a_t=Bp,\qquad p_t=(Ba_x)_x-Wa.$$

For a fixed interior with regular centre and outer cut near $r=1.5$,

$$E=\tfrac12\int[B(|p|^2+|a_x|^2)+W|a|^2]\,dx,\quad
\dot E=\tfrac12\int[\dot B(|p|^2+|a_x|^2)+\dot W|a|^2]\,dx+\mathrm{Re}(a_t^*Ba_x)_{\rm cut}.$$

Call the integral metric work. Outward power is the negative of the boundary term. This is canonical energy in the asymptotically normalised time coordinate. Both lapse and radial metric changes contribute. A pole's decay rate alone does not determine the live work.

Azimuthal symmetry gives an independent identity. For the real field obtained from $a e^{im\phi}$, rotation shifts the complex phase, so up to the common harmonic normalisation

$$J_z=-m\,\mathrm{Im}\int a^*p\,dx,\qquad
\dot J_z=-m\,\mathrm{Im}(a^*Ba_x)_{\rm cut}.$$

The volume terms are real after integration by parts. A spherical metric has **no bulk torque** even when it changes in time. A periodic interior with nonzero net outgoing angular momentum needs a compensating source or incoming flux. This restriction applies to net circulation. Oppositely rotating components could have zero total angular momentum.

## B. Static calibration

Use $s=0.2375,\kappa=0.19$. Start each wave in a discrete outgoing pole of the equilibrium, using the Phase 292 solution as the frequency guess. The outer load is passive and matched to the carrier's lattice impedance with a half-weight terminal site. The initial full-weight site produced up to 16% discrepancy in a preliminary check and was corrected before the sweep. The load approximates an open exterior over a narrow band. It is not exact for every sideband.

Use spatial spacing 0.0125, implicit midpoint step 0.005 and outer radius 6. At fixed midpoint coefficients the discrete quadratic energy changes only through flux. Account for coefficient changes at fixed field before and after each step. The angular identity uses the same boundary link. Sum both across the cut, assigning each spatial difference to its right site. Report fractions of initial interior energy and angular momentum separately. The spin column is the integrated angular momentum flux fraction, with no decomposition into intrinsic and orbital parts.

| Degree | Static energy lost by time 100 | Damping difference from Phase 292 |
|---:|---:|---:|
| 16 | 79.9292% | −0.137% |
| 32 | 2.48186% | −0.355% |
| 48 | 240.31 ppm | −0.652% |
| 64 | 2.0525 ppm | −0.829% |

The static time series follow the discrete midpoint pole law with effective frequency $2\arctan(\Omega\Delta t/2)/\Delta t$. The maximum sampled residual of either discrete budget across all runs is below $1.8\times10^{-12}$. This measures arithmetic closure, not continuum accuracy.

## C. Live wave experiment

Generate 30 spherical histories through time 100. At 0.05 intervals sample all grid sites out to 11. Add the difference between perturbed and unperturbed metric histories to the smooth equilibrium, as in Phase 292. Interpolate the differences cubically in radius and the wave coefficients linearly in time. Launch the same equilibrium wave and momentum for both signs. The full and longitudinal-only seeds use Phase 291 conventions and have different energies.

The 108 wave runs comprise four static controls, 64 live baseline runs and 40 variations. Each degree has four radial seeds, two field choices and both signs of amplitude 0.0001 at baseline. The initial wave is a test field. The metric does not receive its energy or angular momentum back. A combined energy balance for the source plus radiation has not been demonstrated.

## D. Endpoint gains and clock returns

| Degree | Gains at time 100 out of 16 | Gains in second half | Gains in both halves | Least loss after averaging opposite signs |
|---:|---:|---:|---:|---:|
| 16 | 0 | 0 | 0 | 79.929% |
| 32 | 0 | 0 | 0 | 2.4819% |
| 48 | 0 | 0 | 0 | 240.31 ppm |
| 64 | 7 | 8 | 2 | 2.006 ppm |

Degree 64 receives between −22.10 and +22.10 ppm of cumulative metric work. Outgoing energy is 2.054–2.083 ppm and outward angular momentum is 2.054–2.082 ppm. Averaging the two normalised changes removes the leading sign-sensitive response. The paired result is a diagnostic of sensitivity to the initial excitation, not a phase ensemble.

For the primary comparison take successive upward crossings of the equilibrium lapse at the wave grid point just outside the stable ring. Interpolate time series at 0.1 spacing and discard intervals shorter than 3. All 127 intervals per degree lose energy. For degree 64 the smallest loss is 0.125 ppm. Matching this one clock does not ensure the full geometry recurs.

An exploratory check repeats the degree-64 test at three fixed radii with both crossing directions separately. The windows overlap and are not independent trials.

| Clock radius | Intervals with energy gain | Intervals with net outward angular momentum |
|---:|---:|---:|
| 0.36 | 47 / 254 | 254 / 254 |
| 0.483122 | 0 / 254 | 254 / 254 |
| 0.60 | 86 / 352 | 352 / 352 |

Changing the sampling clock changes which endpoints are compared. The energy-gain count is sensitive to that choice. Angular momentum loss persists across these windows. The minimum squared spatial overlap with the initial wave exceeds 0.99998. The largest absolute final phase offset from the same discrete static carrier among baseline runs is 0.00472 radians. A decaying wave can retain its shape and phase.

## E. Sensitivity

Repeat both signs for the full slow and longitudinal-only upper 2 seed at degrees 32 and 64. Change one parameter at a time. Maximum relative changes of total outward energy over these eight comparisons follow.

| Change | Largest relative change |
|---|---:|
| Spherical resolution 80 to 120 | 0.0035% |
| Wave spacing halved | 0.438% |
| Time step halved | 1.246% |
| Outer radius 6 to 10 | 0.0129% |
| Seed amplitude halved | 1.016% |

Across the grid, time and boundary controls the largest absolute shift of normalised cumulative work is 0.021 ppm. Doubling the half-amplitude work differs from baseline by at most 0.141 ppm. These checks cover selected histories and endpoint totals. Individual small cycle differences have not all been convergence-tested.

## F. Implications for the coupling

The spherical pump can temporarily compensate leakage in energy. It cannot provide net torque. The numerical results concern finite intervals, approximately twelve pattern turns at degree 64. No extrapolation to indefinite operation is justified. No share scan is required to establish the torque identity, which holds at any share within this reduction. The test does not determine $\alpha_{\rm model}=s/(4\pi)$ or identify metric time with modular time.

**Next test.** Derive the angular perturbations of the winding current and metric from the existing action. Look for an allowed torque between the core and the travelling mode, tracking the equal and opposite core change. Require a whole-system energy and angular momentum budget. A finite reservoir powering a leak would still decay. Check the zero-net-angular-momentum pair separately.

## Reproduction

From the repository root with Node, NumPy, SciPy and Matplotlib installed, run

~~~powershell
$env:OPENBLAS_NUM_THREADS=1
foreach ($stage in "metrics","wave","check") {
    python -B "scripts/phase293$stage.py"
    if ($LASTEXITCODE) {throw $stage}
}
~~~

The first stage regenerates missing Phase 291 seeds. The wave stage reads the tracked Phase 292 pole table. Dense spherical histories are regenerable intermediates.
