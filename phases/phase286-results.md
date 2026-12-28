# Phase 286 | Radiation during relaxation

[Registered tests](phase286-plan.md) · [Evolution equations](phase285-results.md) · [Data](../data/phase286/)

**At radius 32, the winding field carried 95.94% of the net outward energy in the baseline run.** The longitudinal massive vector carried 4.06%. Both figures describe the first 400 time units. The relative contribution of the massive channel rises strongly across the three supplied massless shares. All three relax towards their respective A configurations over the observed interval.

![Third harmonic, massive cross spectrum and net channel fraction](../data/phase286/channels.png)

## A. Matched initial conditions

Retain the spherical equations, unit winding, total canonical strength, mass and stiffness of Phase 285 at gravity .19. For each neighbouring massless share s continue both roots from .25 in five steps. Recompute the negative radial direction using the zero of the growth-shifted quadratic form (1200 intervals for the rate, 3600 for the vector). Apply the outward .001 displacement normalised by maximum absolute change in F with zero initial velocities. The baseline uses the original seed. Repeat at n=100 and 160 with outer radius about 243 and step 1/n. A seventh run quarters the baseline seed at n=100. Both standard baseline time series match the Phase 285 CSV files byte for byte.

## B. Signed energy budget

For $z=h/r^2$ and $N=1-\kappa X/r$, the outward flux in X units splits exactly into

$$
P_F=-2Nr^2 F_tF_r,\qquad P_Z=-2Nr^2(1-s)z_t(z_r+2z/r).
$$

The first term belongs to the field carrying winding. The second belongs to the longitudinal massive vector. The radial Maxwell field has no transverse radiative degree of freedom here. Spherical symmetry also excludes gravitational waves.

Integrate each signed product from 0 to 400 on samples 0.05 apart. Results below are for s=.25, n=160. The last column uses the measured enclosed mass loss divided by the static B–A gap in X units.

| Actual radius | Integrated F | Integrated Z | Z fraction of summed flux | Loss / gap |
|---:|---:|---:|---:|---:|
| 1.996 | .00200045 | .00170055 | 45.95% | 168.23% |
| 3.973 | .00149463 | .00008571 | 5.42% | 71.83% |
| 7.979 | .00143291 | .00006825 | 4.55% | 68.24% |
| 15.969 | .00141329 | .00006651 | 4.49% | 67.26% |
| 31.986 | .00138613 | .00005860 | 4.06% | 65.67% |

At radius 2, the initial Z stress times the total change in z accounts for .001467 of .001701. This endpoint term reflects substantial near-field rearrangement. It is below $10^{-15}$ at radius 32. Stored energy, travel time and inward flow matter when comparing radii. The outer measurement cannot determine the eventual energy reaching infinity.

Across seven runs, maximum fractional mass drift was below $9.2\times10^{-7}$. At target radii 4 through 32 the worst absolute mismatch between accumulated flux and enclosed loss over time, divided by final absolute loss, was 0.100% or less. See [budgets](../data/phase286/budgets.csv).

## C. Frequency decomposition

For each channel, write flux as velocity times stress, including the metric in the stress. Subtract each factor's mean weighted by the squared Hann window, then taper both. For transform length L the bin contribution is

$$
P_j=\frac{d_j\,\mathrm{Re}(\hat v_j\hat g_j^*)}{L\sum_i H_i^2},
$$

with $d_j=2$ except at DC and Nyquist where it is one. Summing recovers signed weighted covariance to within $4\times10^{-15}$ relative to summed absolute bin contributions. These oscillatory powers exclude the mean product. The full time-domain budget retains it.

Estimate the core fundamental from the central clock in [40,180) and [220,360). Shift probe windows by nominal radius as a first light-travel correction. Assign bins to the nearest integer multiple of the corresponding core frequency. This is a coarse band assignment for a changing frequency. Eightfold zero padding interpolates the spectrum. Independent bin spacing is about .045 in angular frequency.

| Baseline at radius 32 | Early | Late |
|---|---:|---:|
| Core fundamental | .314 | .353 |
| Strongest F frequency | .628 | .353 |
| F power × $10^6$ | 4.963 | 2.682 |
| Strongest Z frequency | 1.049 | 1.015 |
| Z power × $10^6$ | .163 | .290 |

The winding spectrum shifts from a dominant second harmonic to a dominant fundamental. Massive oscillatory power increases about 78% in these two windows while winding power falls. With widths 100, 120 and 140 the late massive peak stays between 1.013 and 1.016. Its offset from unity is below the independent bin spacing. See [bands](../data/phase286/bands.csv) and [window checks](../data/phase286/windows.csv).

## D. What crosses the threshold?

In the far-field limit the massive equation gives $k_r^2\simeq\omega^2-1$. Estimate $3\omega$ from consecutive clock maxima separated by T using $6\pi/T$. In the baseline the measured T falls from 23.70 to 17.40. The cycle from 166.30 to 185.15 sits at the threshold to sampling precision. The following cycle is above it. At s=.24 all complete cycles remain below, while at .26 the cycle beginning at 60.60 is already above.

The late baseline Z peak lies in the third-harmonic band. A one-to-one identification remains uncertain. Between radii 16 and 32 the full-record velocity cross-correlation peaks at delay 16.35 for F and 65.20 for Z. The latter has close alternatives at 59.05 and 71.40. These lags describe waveform similarity, not a measured signal speed. Slow propagation, finite-radius effects and window leakage can put power in adjacent bands. Even the .24 run emits massive energy, with a late peak near 1.14 in the fourth-harmonic band. See [delays](../data/phase286/delays.csv) and [cycles](../data/phase286/cycles.csv).

## E. Coupling controls

| Input s | Initial → last complete cycle RMS distance to A | Loss / own gap at 32 | Z fraction at 32 |
|---:|---:|---:|---:|
| .24 | .04949 → .02903 | 43.04% | 1.17% |
| .25 | .06071 → .02802 | 65.67% | 4.06% |
| .26 | .06890 → .02452 | 79.78% | 6.56% |

The Z fractions differ by less than .001 percentage point across meshes. Quartering the baseline seed gives 4.09%. As s rises, the supplied massive weight actually decreases. The gap, initial instability rate, background geometry and oscillation history also change. The three experiments cannot isolate the third harmonic as the cause. The last complete cycles still have finite amplitude.

## F. Implications for alpha

The model admits a frequency-sensitive energy-loss channel. Neither damping nor the presence of massive outflow selects one of the tested shares. The threshold is crossed during evolution at fixed s, so imposing equality at a chosen time would introduce a free choice. The model still supplies $\alpha_{\rm model}=s/(4\pi)$. No observed value was used.

For Phase 287, test the threshold interpretation directly. Hold a single background fixed, drive it weakly over frequencies straddling one third of the massive pole and measure phase-locked outgoing power at the third harmonic at several radii. Repeat at decreasing drive amplitude and separate the fourth harmonic. Establish the mechanism before treating it as a selection condition.

## Reproduction

From the repository root with Node and Python, NumPy, SciPy and Matplotlib installed, run

~~~powershell
$env:OPENBLAS_NUM_THREADS=1
python -B scripts/phase286run.py
~~~

For existing data run phase286check.py then phase286plot.py from scripts using the same interpreter. The optional final integer argument on the Phase 285 evolution script selects Phase 286 output and the share in hundredths. Each compressed f64 file stores little-endian doubles in time-major order, five increasing radii per time, six values per probe (radius, X, F velocity, F stress, z velocity, z stress). Adjacent CSV files provide times and background diagnostics.
