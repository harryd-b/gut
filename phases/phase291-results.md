# Phase 291 | Temporal warping and phase return

**The geometry admits trapped light rays. The four radial modes fail simultaneous phase return on the tested paths.** The longitudinal perturbation changes the local clock measurably. The static clock factor cancels in frequency ratios measured at one event. None of these tests selects the massless share independently.

![Proper clocks and phase return](../data/phase291/clocks.png)

## A. Reconstruct the background and four poles

On winding-one branch A with fixed total strength, use massless share $s$ and gravity $\kappa$. For the spherical metric

$$ds^2=-\nu^2dt^2+dr^2/N+r^2d\Omega^2,\qquad \nu=A\sqrt N,\qquad b=AN,$$

$t$ is normalised at infinity and $b$ is the outgoing radial coordinate speed of light. All four modes share one static geometry at each parameter point. At the Phase 290 dip ($s=0.2375$, $\kappa=0.19$) the central lapse is about 0.23792 and the minimum of $N$ is 0.24595.

Use the Phase 288 constrained Einstein operator with outgoing poles $\exp[-i(\omega-i\gamma)t]$ in units where the asymptotic massive threshold is one. Scan $s=0.236,0.237023,0.2375,0.238,0.239,0.24,0.25,0.26$ at spacing 0.005 and outer match 72. At the dip compare spacings 0.01 and 0.005 at 48 and 0.005 and 0.0025 at 72. Moving the match from 48 to 72 at fixed spacing 0.005 changes the real frequencies by less than $1.1\times10^{-6}$.

## B. Compare local clocks

A static observer measures $\omega/\nu$ and $\gamma/\nu$. For a finite aperture weight by $(|U|^2+|V|^2)dr/b$, with $U=r\delta F$ and $V=\sqrt{1-s}\,\delta h/r$. The table uses the finest grid at the dip and aperture 16. The last two columns describe the distribution of proper frequencies over radius.

| Mode | $\omega$ | $\gamma$ | Median radius | Mean | 10th–90th percentile |
|---|---:|---:|---:|---:|---:|
| Slow | 0.320913 | 0.000593 | 0.570 | 0.756 | 0.486–1.027 |
| Fast | 0.953603 | 0.017801 | 2.477 | 1.417 | 0.976–2.452 |
| Upper 1 | 0.987077 | 0.001179 | 10.035 | 1.097 | 1.008–1.071 |
| Upper 2 | 0.994398 | 0.000328 | 7.905 | 1.149 | 1.019–1.190 |

The fast mean falls from 1.897 to 1.020 when the aperture expands from 2 to 72 on the 0.005 grid. Outgoing modes lack a finite global kinetic norm. Comparing differently weighted means would give a misleading resonance criterion. At any common radius the fast/slow ratio is 2.971529.

## C. Measure the live lapse

Run 48 nonlinear evolutions to $t=100$ with opposite initial signs. Normalise each mode by its largest absolute component in $F,z=h/r^2$ inside radius 12, rotating that component to real unity. Use real displacements and the corresponding real parts of $-i(\omega-i\gamma)/b$ times the complex profiles for momenta. Taper from 52 to 70. For the longitudinal control keep the same initial $z$ perturbation and momentum and remove the $F$ perturbation and momentum. This excites a mixture with a different initial energy.

Peak central $|\tfrac12\ln(\nu_+/\nu_-)|$ in parts per million at amplitude $10^{-4}$ and resolution parameter 80 follows.

| Seed | Both fields | Longitudinal only |
|---|---:|---:|
| Slow | 145.57 | 118.69 |
| Fast | 43.33 | 102.49 |
| Upper 1 | 61.81 | 124.62 |
| Upper 2 | 65.77 | 128.39 |

Halving the amplitude and doubling the measured response changes peaks by less than $4\times10^{-7}$ fractionally. Increasing resolution to 120 changes them by less than $8\times10^{-5}$. Maximum fractional total drift is $8.21\times10^{-10}$. At 18 sample radii the initial response agrees within 1.11% in relative Euclidean norm with the linearised constraint, using $y=\ln r$, $u=F_y$, $w=1-s$, $\eta=\delta F$, $\xi=\delta h$,

$$\delta\ln\nu=-2\kappa\int_y^\infty(u\eta_y+w h_y\xi_y/r^4)\,dy-\kappa(u\eta+w h_y\xi/r^4).$$

Integrate $\nu_+dt$ for elapsed proper time. The reciprocal factor $\nu_0/\nu_+$ isolates clock modulation of a fixed coordinate frequency. Separately, upward crossings of the fast full seed near $r=0.4944$ give 0.95359 in coordinate time and 2.624 in proper time. Mixed seeds need not have a single frequency.

## D. Find physically supported paths

Radial travel from the centre to 32 takes 37.4816. Between 16 and 32 the slow field gains 5.17245 radians of spatial phase during 16.42391 units of light travel, leaving about −0.09689 radians after subtracting $\omega\int dr/b$. An outward radial ray has no outer turning point here.

For angular motion the extrema of $Q=\nu/r$ give light rings. Stability here refers only to small radial changes of a ray. At the dip the coordinate period is $2\pi/Q$, the fixed observer's elapsed proper time is $2\pi r$, and the ray's proper time is zero.

| Ring | Radius | Lapse | $Q$ | Period |
|---|---:|---:|---:|---:|
| Stable minimum | 0.483122 | 0.354954 | 0.734708 | 8.551952 |
| Unstable maximum | 0.655976 | 0.494972 | 0.754559 | 8.326963 |

An exploratory search for a double root of $d\ln Q/d\ln r$ gives a merger at $s\simeq0.273087$, $r\simeq0.577201$. This is separate from the 3:1 crossing.

## E. Test spatial, phase and amplitude return separately

For impact parameter $\ell=L/E$ let $v=\sqrt{1-\ell^2Q^2}$. Integrate between the inner two turning points with a sine substitution and 48/96 point quadrature.

$$T=2\int\frac{dr}{bv},\qquad \Delta\phi=2\int\frac{\ell Q^2dr}{bv}.$$

The null action per energy $2\int v\,dr/b+\ell\Delta\phi-T$ cancels identically. Its vanishing supplies no quantisation condition.

Exploratorily tune $\ell$ for two turns per radial cycle. At the dip $\ell=1.3286452$ gives radii 0.413939 to 0.615157 and back in 17.022104. Independent affine geodesic integration agrees in time within $2\times10^{-9}$ and returns the radial velocity within $6\times10^{-9}$. The ray revisits the same spatial point at a later time. All six shares tested from 0.236 through 0.24 admit such a return with adjusted impact parameter.

| Interval at the dip | Slow cycles | Fast | Upper 1 | Upper 2 |
|---|---:|---:|---:|---:|
| Stable ring | 0.43679 | 1.29793 | 1.34350 | 1.35346 |
| Unstable ring | 0.42530 | 1.26379 | 1.30815 | 1.31785 |
| Two turns | 0.86940 | 2.58345 | 2.67414 | 2.69397 |

These are endpoint samples of radial fields with no azimuthal phase. The ray carries angular momentum. Demonstrating a circulating wave requires an angular field calculation. The paths here use the static background. The time-dependent perturbations in C have not been propagated through the ray calculation.

Near the earlier 3:1 crossing at $s=0.237023$ on the 0.005 grid, one slow period gives 1, 3.00097, 3.10783 and 3.13094 cycles. Amplitude fractions $e^{-\gamma T}$ are 0.98875, 0.70274, 0.97729 and 0.99363. Even exact fast/slow real commensurability would leave leakage and the upper modes unresolved.

For a separate coupled radial wave test, split at 0.5, 2 and 8. Eliminate the regular interior and outgoing exterior by Schur complements with half the interface potential each. For outward momentum maps $D$ use $R=(i\beta I-D)^{-1}(i\beta I+D)$ with $\beta/\omega=0.5,1,2$. The product has an eigenvalue within $9.5\times10^{-10}$ of one at the complex poles, a consistency check using the same operator. At their real parts the nearest distance is at least 0.00149 across these samples. This distance depends on the cut and reference impedance. It does not measure survival probability.

## F. Test clock convention and parameter selection

Under $t'=3.7t$, divide $\nu,b,\omega,\gamma,D,\beta$ by 3.7 and multiply periods by 3.7. Local frequencies and accumulated phases are invariant. Numerical matching distances change by less than $7.3\times10^{-10}$.

| Gravity | Fast cycles per slow at $s=0.237023$ | Estimated ring merger share |
|---|---:|---:|
| 0.1898 | 2.89475 | 0.270805 |
| 0.1900 | 3.00097 | 0.273087 |
| 0.1902 | 3.12990 | 0.275366 |

The model still takes $s$ as input, so $\alpha_{\rm model}=s/(4\pi)$ remains unpredicted. The calculation uses metric time. Identifying that time with modular flow remains an open step.

**Next test.** Derive the transverse angular wave equations on this background. With regular centre and outgoing exterior, check whether finite angular momentum supports trapped modes, measure leakage and compare their phase conditions across gravity and share before considering a coupling prediction.

## Reproduction

From the repository root with Node, Python, NumPy, SciPy and Matplotlib installed, run

~~~powershell
$env:OPENBLAS_NUM_THREADS=1
foreach ($stage in "seed","static","dynamic","rings","closure","plot") {
    python -B "scripts/phase291$stage.py"
    if ($LASTEXITCODE) {throw $stage}
}
~~~

[Data](../data/phase291/) include geometry, profiles and frequencies for A–B, runs, live and modulation for C, paths, rings, merger, trapped, loops, returns and closure for D–F. Each compressed float64 time series contains 501 rows with time, outer mass variable, minimum N, central A and 18 groups of lapse, radial speed and the two field displacements. The seed stage regenerates intermediate JSON.
