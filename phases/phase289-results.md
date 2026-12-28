# Phase 289 | Resonant response and the phase-locking test

[Plan](phase289-plan.md) · [Live modes](phase288-results.md) · [Data](../data/phase289/)

The slow mode generates a cubic response near the fast mode. It is strongest in a band close to the 3:1 crossing. Adding the separately evolved signals reproduces the apparent phase alignment. These runs give no evidence for mutual phase locking beyond that control. A local maximum in the massive field coincides with a minimum in one outgoing winding component.

![Local response, radiation and phase controls](../data/phase289/transfer.png)

## A. Preparation and controls

Use the Phase 288 live A solutions at gravity .19, unit winding and asymptotic time. For each share s solve for the slow and fast outgoing modes at spacing .0025, outer match 48. Fix the phase and scale of the slow eigenfunction by setting F at its largest absolute component to one. For the fast eigenfunction set z at radius 2 to one. Divide the canonical eigenvectors by r and undo the massive weight. Initialise the two fields and their radial canonical velocity variables from the real parts of the complex profiles and $-i\Omega$ times those profiles divided by the background $AN$. Apply a cosine taper from radius 24 to 44. A tapered linear mode need not be a pure nonlinear oscillation.

Evolve without ongoing forcing to t=200, solving both metric constraints at every integration stage, with the Phase 285 static residual subtraction. The outer wall is near 145, so the first reflection from the initial support cannot return to radius 16 during the run. The taper itself can produce transients. Record every .2 time units. The baseline uses n=60, with n=100 controls. All 208 trajectories reached the end. The worst fractional total mass drift was $1.14\times10^{-7}$. This alone cannot validate a small harmonic. Separate amplitude and mesh checks follow.

The registered scan used five shares. Five additional samples, a second mesh at .2375 and extended phase cycling of the mixed seeds were exploratory. [Run budgets](../data/phase289/budgets.csv)

## B. Separating a cubic signal

For initial phases $\theta_j=2\pi j/8$, define $Y_m=(2/8)\sum_j y_j e^{-im\theta_j}$. A field linear in the slow seed contributes only at orders ±1. The third phase order cancels such leakage. Eight samples alias order −5 into order 3, so test convergence at decreasing amplitude. Phase order alone does not determine temporal frequency.

Use the phase $\phi$ of the first-order F signal near radius .5 after dividing by its complex mode value. The local response is $|\langle Z_3 e^{-3i\phi}\rangle|$ near radius 2, using a Hann average from 120 to 200. At the predicted crossing $s=.237023$ the results are

| Initial slow amplitude a | Response / a³ | Relative phase in radians |
|---:|---:|---:|
| .0100 | .8385 | −.526 |
| .0050 | .8573 | −.474 |
| .0025 | .8617 | −.461 |

The two amplitude exponents are **2.968 and 2.993**, inside the registered tolerance. At .005 the initial order-three leakage was below $2\times10^{-18}$ and the measured late response was $1.07\times10^{-7}$. The finer grid changes the scaled result to .8501, a shift under 1%. The absolute complex overlap of the four sampled massive components with the fast profile was .939 at the crossing. It is a shape diagnostic, not a fraction of energy in a normal mode.

## C. Local excitation versus outgoing energy

For the coherent third-order contribution, demodulate velocity and conjugate stress separately as above. Form half the real part of their product with one factor conjugated. The stress factors are $-2Nr^2F_r$ and $-2Nr^2(1-s)(z_r+2z/r)$, as in Phase 286. This signed diagnostic excludes other temporal components and other phase orders.

| s | Local response / a³ | Relative phase | Coherent winding power at 16 × $10^{15}$ |
|---:|---:|---:|---:|
| .235 | .243 | −.860 | 6.772 |
| .236 | .455 | −1.107 | 8.205 |
| .237023 | .857 | −.474 | 1.602 |
| .2373 | .896 | −.245 | .330 |
| .2375 | .895 | −.081 | .0105 |
| .238 | .792 | +.294 | 1.131 |
| .239 | .449 | +.535 | 3.869 |

At .2375 the coherent winding powers at 8 and 16 were respectively .00171 and .0105 in the table units. At 16 the finer mesh gave .0095. The same coarse result shifts from .837 for t=60–140 to .0016 for t=140–200. Averaging the signed phase-order product before frequency selection instead gives 2.17 over t=120–200. The dip is time dependent. No zero in total radiation is established. The third frequency is below the asymptotic massive pole across the scan. Small signed massive fluxes near the core can include stored energy. The calculations do not yield a unique energy decomposition between damped modes.

[Transfer measurements](../data/phase289/transfer.csv) · [Window checks](../data/phase289/windows.csv)

## D. Does the resonance predict the response?

The largest sampled scaled amplitudes at .2373 and .2375 differ by less than the mesh shift. Dividing by the measured slow amplitude cubed instead gives 1.185 and 1.188. The maximum is broad and offset from exact commensurability. At .2375 the refined response / a³ is .887. The phase changes across this interval.

As an exploratory test fit the complex response normalised by measured slow amplitude cubed to a smooth background plus a driven damped pole. For exponential slow decay, its transient factor is

$$
K(t)=\frac{e^{Dt}-1}{D},\qquad
D=3\gamma_l-\gamma_h+i(3\omega_l-\omega_h).
$$

Use the measured first-order frequency and the independently calculated pole decay rates and upper frequency. Average K with the slow amplitude cubed and Hann weights. Fit a complex intercept and complex coefficient using the original five shares. Compare with a complex straight line in linear detuning, with the same parameter count. On the five additional shares the relative complex L2 errors were **4.67% for the pole and 43.42% for the line**. These points were chosen after the initial scan. This is an interpolation check, not an independent experiment. The response is consistent with resonant excitation plus a background contribution. [Predictions](../data/phase289/prediction.csv)

## E. Is there mutual locking?

At the crossing, combine the slow seed .005 with fast seeds $5\times10^{-7}$ and $10^{-4}$ in z units. Use four relative phases separated by a quarter turn. For each, advance the fast starting phase by three times the slow phase across the eight repeats. Compare with the sum of separate slow-only and fast-only evolutions, each retaining its own nonlinear response. This control includes the slow-generated harmonic and the independently decaying fast seed. It excludes interactions between the two initial perturbations.

For each offset measure the fast signal phase relative to three times the measured slow phase. Phase concentration is the magnitude of the mean of four unit phasors. Zero means cancellation and one means alignment. The 30-unit windows give

| Fast seed | Time | Joint evolution | Separate runs added |
|---|---:|---:|---:|
| Weak | 30 | .125 | .125 |
| Weak | 90 | .683 | .682 |
| Weak | 170 | .987 | .987 |
| Strong | 170 | .011 | .011 |

The median complex difference relative to the sum of component magnitudes was .13% for the weak seed and .34% for the strong seed. With 60-unit windows these were .14% and .33%. The weak free oscillation fades, leaving the slow-generated signal with a common phase. The stronger seed preserves its starting phase differences much longer. The simpler single-start regressions at and away from the crossing were more sensitive to transients. Both analyses are retained. No sustained two-way locking or repeated energy exchange is resolved in this amplitude and time range.

[Phase cycling](../data/phase289/alignment.csv) · [Individual phase paths](../data/phase289/paths.csv) · [Single-start regressions](../data/phase289/mixed.csv)

## F. Implications and next experiment

There is evidence for a slow oscillation driving the fast response through a cubic interaction. The observed alignment requires no spontaneous synchronisation. Neither a fixed 3:1 ratio nor a minimum in all radiation has emerged. The equations hold s fixed, so the supplied $\alpha_{\rm model}=s/(4\pi)$ remains undetermined.

The next discriminating test is to separate direct third-harmonic emission from re-emission through the fast mode. Compare their complex outgoing amplitudes with the full evolution, extend the observation interval and move the probes outwards. A persistent minimum would need to survive those changes and reduce the complete loss rate before it could support any selection argument.

## Reproduction

From the repository root with Node, NumPy, SciPy and Matplotlib installed, run

~~~powershell
$env:OPENBLAS_NUM_THREADS=1
foreach ($stage in "seed","run","mixed","extra","check","phase","plot") {
    python -B "scripts/phase289$stage.py"
    if ($LASTEXITCODE) {throw $stage}
}
~~~

The gzip files contain little-endian float64 rows of 25 entries. Filenames encode n, share in percent, slow amplitude and phase index, fast amplitude and phase index. Indices count eighths of a turn. Each row gives time, mass proxy, minimum N, central lapse, core F shift, then F and z shifts near .5, 1, 2, 4, 8 and 16. The last two pairs are each immediately followed by F velocity, F stress, z velocity and z stress. Seed JSON is regenerated locally.
