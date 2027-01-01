# Phase 287 | A damped mode below the massive threshold

[Plan](phase287-plan.md) · [Free evolution](phase286-results.md) · [Data](../data/phase287/)

The forced problem separates two effects. The third harmonic can carry massive power to infinity above drive frequency 1/3. Below that threshold, a damped coupled mode near 0.924 can still participate in generating outgoing fourth-harmonic power. Two spatial solvers locate the same complex frequency for the frozen A background. The charge share remains an input.

![Open third harmonic and third-mediated fourth harmonic](../data/phase287/harmonics.png)

The left panel uses the .005 radial grid. The depth of the narrow minimum is mesh sensitive. The right panel shows the leading fourth-order field calculation for source width .4, with and without the intermediate third harmonic. The vertical guides mark different frequencies.

## A. Fixed geometry and source

Use Phase 284 A at massless share $s=.25$, gravity .19 and massive pole 1. Hold $A,N$ fixed, set $b=AN$, $w=1-s$ and $z=h/r^2$. Evolve the two radial matter fields of Phase 285 in periodic steady state, with their full linear coupling. Write $U=r\delta F$, $V=r\sqrt{w}\delta z$. In the U equation after moving the spatial operator to the left add

$$
\epsilon (r/d)^2 \exp[-(r/d)^2/2]\cos(\omega t).
$$

Widths d are .4 and .6. Drive amplitude is .005 with .0025 and .00125 controls. This holds the drive's peak spatial value fixed across widths. Total injected work can differ. The drive is imposed in asymptotic time. All powers below are cycle averages in the reduced field normalisation.

## B. Periodic calculation

With Fourier convention $e^{-ij\omega t}$ and $\Omega=j\omega$, the linear operator on $(U,V)$ is

$$
-\partial_r b\partial_r-\Omega^2/b+
\begin{pmatrix}
b'/r+A W/r^2 & A\sqrt w q_F/r^2\\
A\sqrt w q_F/r^2 & -b'/r+2b/r^2+A
\end{pmatrix},
$$

where $q$ is the enclosed winding and $W=2\cos(2F)+[q_F^2+q_{FF}(q+w h)]/r^2$. The nonlinear remainder comes from the sine and winding terms of Phase 285. Evaluate their increments through degree ten on a time grid of $4H+4$ points, project onto harmonics zero through H and iterate with sparse radial solves. Maximum fundamental excursion in F was below .00354. The stopping criterion is a relative update below $10^{-7}$ in each of orders 0 through 4. H=5 with H=7 controls. A separate positive-frequency series checks the leading response.

Use regular central fields and match at R=48, repeated at 72. Outside, neglect the residual mixing and nonlinear sources, use $b=1-D/r+E/r^2$ with D from A's mass and $E=\kappa s$, and impose the outgoing or decaying logarithmic derivative $L=b\,u'/u$. Initialise its large-radius expansion through inverse power ten and integrate inward when required. For each positive harmonic in either channel the exterior power is $4\Omega\,\mathrm{Im}(L)|u|^2$. This uses the conserved fixed-background energy associated with time translation. It differs from the live mass flux at finite radius in Phase 286. The zero asymptotic power of a closed channel follows from the real decaying boundary condition.

## C. Threshold and forcing dependence

The initial scan covered 76 frequencies per width from .28 to .39, excluding exactly 1/3. The baseline, refinement and control files contain 398 solves including repeated points and linear controls.

- Below 1/3 the third massive harmonic can have finite amplitude locally. Its asymptotic power is zero. The fourth massive harmonic is open throughout.
- Just above 1/3 both drives give nonzero third-harmonic transport. No common isolated maximum appears inside the sampled open interval. The first open sample borders the threshold.
- The minimum moves from about .357 to .374 as the drive widens. At .357 the .005 to .0025 grid change exceeds the 5% criterion for width .4. The residual depth and any exact cancellation are unresolved. Coarse .02 powers also failed the refinement criterion at several frequencies. The original rows are retained.
- At .340 and width .4 the .005 grid gives third power $7.52\times10^{-21}$ and fourth power $1.20\times10^{-25}$. Halving the spacing changes them by .58% and .13% respectively.

## D. Weak-drive and numerical controls

At the selected [control points](../data/phase287/checks.csv), measured power exponents for two successive drive halvings agree with 6 and 8 to within .00006. Linear controls produce neither harmonic. The open-channel powers at radii 8, 16 and 32 agree with the matched exterior to within .001% at these points. Moving the match, doubling the asymptotic starting scale and raising H each changed them by less than .001%. The largest relative discrepancy between input work and total outgoing power across all solves was below $4\times10^{-11}$. That balance is dominated by the fundamental. The independent leading series agrees with the small harmonic powers to within .006% at the control points.

## E. Exploratory mode identification

A local fourth-harmonic feature below the third threshold motivated an additional search. Locate a pole by finding a zero of the inverse projected linear response with the winding channel outgoing and the massive channel decaying. Both source projections agree. At spacing .0025 the frequency is $.92393662-.00832362i$. A separate first-order boundary-value collocation with normalised central V gives

$$
\Omega_* = 0.92393886-0.00832491i,\qquad
\mathrm{Re}(\Omega_*)/3=0.30797962 .
$$

The first complex collocation attempt hit its node limit. Splitting real and imaginary equations converged at R=32 and 48 with maximum RMS residual below $10^{-7}$. The solvers share the exterior approximation. Under the chosen time convention this is a decaying mode with amplitude e-folding time about 120.1 model units. Its existence here does not establish a pole of the live gravitational problem.

The third harmonic near this mode can mix with the fundamental to source the fourth. As a diagnostic, recompute the leading fourth-order source with both components of the intermediate third harmonic set to zero. Retain the fundamental, second harmonic and all direct contributions. See [pathway calculation](../data/phase287/pathway.csv).

| Width | Sampled drive near local peak | Full leading fourth power | With third omitted | Ratio |
|---:|---:|---:|---:|---:|
| .4 | .309 | $3.77\times10^{-25}$ | $1.69\times10^{-25}$ | 2.24 |
| .6 | .308 | $2.94\times10^{-24}$ | $9.46\times10^{-25}$ | 3.10 |

Both peak powers changed by less than .1% between the two finest grids. The ratio is a coherent interference test. At .304 for width .4 the same omission increases the power. The test removes the entire third harmonic, so it cannot isolate the pole residue from all other third-order contributions. The very small absolute powers are specific to weak forcing. They cannot explain the size of the free-evolution flux without a separate calculation.

## F. Implications and next test

A frequency is selected by this particular coupled background even when the spatial drive changes. No condition selects $s$, and $\alpha_{\rm model}=s/(4\pi)$ remains supplied. Spherical symmetry excludes transverse electromagnetic radiation. The decisive next test is to restore the linear metric constraints, track the complex pole on A across the Phase 286 shares, then test its phase and decay against an unforced time-domain perturbation. That would establish whether the mode survives gravitational backreaction.

## Reproduction

From the repository root with Python, SciPy, NumPy and Matplotlib installed, run

~~~powershell
$env:OPENBLAS_NUM_THREADS=1
foreach ($stage in "run","refine","controls","pole","verify","check") {
    python -B "scripts/phase287$stage.py"
    if ($LASTEXITCODE) {throw $stage}
}
~~~

The scripts use the stored Phase 284 A background. [Sweep](../data/phase287/sweep.csv) · [Refinement](../data/phase287/refine.csv) · [Pole](../data/phase287/pole.csv) · [Collocation](../data/phase287/collocation.csv)
