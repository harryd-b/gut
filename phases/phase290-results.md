# Phase 290 | Destructive interference in a weak radiation channel

[Plan](phase290-plan.md) · [Phase 289](phase289-results.md) · [Data](../data/phase290/)

**The coherent third harmonic has a reproducible minimum. Complete energy loss has none in the sampled interior.** The field equations support destructive interference between the fast mode and the remaining response. That cancellation affects too little of the outgoing energy to determine the coupling in this experiment.

![Cubic amplitudes and phase-cycled energy budgets](../data/phase290/loss.png)

The dashed guide marks s=.2375. The left panel uses the cubic field calculation. The other panels use unforced nonlinear evolutions, with a logarithmic scale only in the middle panel.

## A. Longer runs

Use the seven registered shares at gravity .19 and the Phase 289 tapered slow initial mode with amplitude .005, zero fast seed and eight equally spaced phases. Evolve each through t=460, with the Einstein constraints solved at each stage. The mapped grid has n=60 and a wall at about 292. Repeat .2375 with n=100 for 64 trajectories in total. The first light signal reflected from the outer wall from the edge of initial support at 44 cannot reach radius 64 before about t=476. This does not remove transients from the initial taper or the global lapse normalisation.

Measure at the last grid point inside 16, 32 and 64. Use source time $t-r-D\log r$, with D the mass coefficient in the asymptotic metric, as a common approximate light delay. This convention tracks the winding wave. It does not undo massive dispersion. Windows are 120–200, 210–290, 300–380, 120–380 and 320–390.

## B. Complete energy budget

For each phase, form the signed outward power in the Phase 285 X normalisation,

$$
P=-2 N r^2 [F_t F_r+(1-s) z_t(z_r+2z/r)].
$$

Average the products over phases and integrate in time before dividing by the interval length. Independently difference the phase-averaged enclosed X at the two endpoints. The largest relative discrepancy across 120 budgets was 2.31%, within the registered 5%. The ratios below use the mean initial excess X over the equilibrium on the same grid.

| Massless share | Complete power × $10^9$ | Power / initial excess × $10^3$ | Coherent third winding power × $10^{15}$ |
|---:|---:|---:|---:|
| .236 | 1.820 | .712 | 3.927 |
| .237023 | 1.994 | .746 | 1.073 |
| .2373 | 2.041 | .755 | .178 |
| .2375 | 2.075 | .761 | .0114 |
| .2377 | 2.109 | .767 | .0892 |
| .238 | 2.159 | .776 | 1.002 |
| .239 | 2.318 | .802 | .978 |

Radius 32, source times 300–380, n=60. The coherent component uses a Hann window. At all three radii in all five windows both absolute and normalised full power increased across the samples. This is a local result at fixed amplitude. It does not establish global monotonicity.

Peak-to-peak drift was below $6.0\times10^{-8}$ of total mass. On individual coarse runs that can still be as much as 7.34% of the tiny perturbation energy. Drift of the phase mean was below .192% of the perturbation energy, and .011% on the refined mesh. At .2375 the late complete power at radius 32 changed by about .014% on refinement. The separate mass check constrains the full budget, not the tiny harmonic.

## C. What is suppressed?

Use the Phase 289 discrete Fourier transform over initial phase. The first order accounts for 99.54–99.89% of the Hann-averaged signed power across the coarse windows. This phase order includes corrections to the fundamental. It is not a pure temporal frequency. Parseval reconstruction of the complete phase-averaged product is checked in code.

For third order rotate the velocity and stress separately by minus three times the measured slow phase at the corresponding source time. Take half the real part of their Hann-averaged amplitudes multiplied with the stress conjugated. At .2375, radius 32, the early, middle and late coherent powers are respectively 4.38, 96.5 and 11.4 in units of $10^{-18}$. The dip's depth changes appreciably. Its sampled location persists in all 15 radius/window combinations.

Late coherent power at radii 16, 32 and 64 is 1.138, 1.142 and 1.144 in units of $10^{-17}$. Refinement gives 1.067, 1.074 and 1.073. At radius 32 the coherent contribution is only $5.51\times10^{-9}$ of the Hann-averaged total. The broader third phase order of the winding field without temporal selection still carries $1.35\times10^{-15}$. There is no evidence for a completely dark state. [Windows](../data/phase290/windows.csv) · [Mass checks](../data/phase290/runs.csv)

## D. Independent calculation of the interference

Use the Phase 288 live radial operator $L(\Omega)$ with outgoing winding and decaying massive boundary conditions. Supply the complex slow eigenfunction with coefficient one half, consistent with a real unit-amplitude seed. For each positive order, evaluate the nonlinear field residual on a small complex circle in the expansion parameter and extract its Taylor coefficient with 12 equally spaced samples. Include the metric variations by integrating the lapse and radial constraints with the velocity terms. Three passes suffice through cubic order because velocity squares begin at second order. Solve for the second harmonic, then compute the cubic source J from both lower orders. Solve at $\Omega=3\Omega_l$, including the slow decay. There is no fit to the longer evolutions.

For the complex symmetric discretisation and fast null vector v, remove the simple pole from the retarded winding amplitude at probe radius r. With $\tau=r+D\log r$ and $U=r\delta F$, the terms are

$$
T=e^{-i\Omega\tau}[L(\Omega)^{-1}J]_{U,r},\qquad
T_h=\frac{e^{-i\Omega_h\tau}v_{U,r}v^T J}
{(\Omega-\Omega_h)v^T L'(\Omega_h)v},\qquad
T_b=T-T_h .
$$

The transpose is unconjugated. The derivative includes the exterior impedance. The decomposition holds J fixed. The remainder contains direct emission, other modes and regular terms. Calling it a single independent direct pathway would overstate what has been separated.

At s=.2375, r=32, radial spacing .0025 and outer match 40, the fast and remainder amplitudes are **.45147 and .42750**. Their phase difference is 176.5 degrees in magnitude. The sum has magnitude .03603. Its squared amplitude is .00336 of the sum of individual squares, a **99.66% reduction relative to that incoherent reference**. This percentage applies only to the cubic response.

The fine scan places the smallest sampled sum at .2375 with adjacent samples .23745 and .23755. At spacing .005 the sum is .03556. Changing the matching radius to 48 or halving the Taylor circle radius changes it by less than .1%. Shifting the phase reference delay by ±2 at spacing .005 leaves the squared ratio near .0030–.0035. The small residual is more sensitive than either large amplitude. [Pole separation](../data/phase290/poles.csv) · [Fine scan](../data/phase290/fine.csv)

## E. Limits of the prediction and exploratory transients

Convert the measured third velocity into a retarded complex field by multiplying by the probe radius and dividing by $-2i(3\omega_l)$ and the averaged measured slow amplitude cubed. At radius 32 the cubic calculation predicts the dip but misses much of the complex phase at .239. The relative complex L2 error over seven shares is 63.1% for the fine calculation in the late window. Its small residual near the minimum is not a precise prediction of the observed depth.

Following this failure, a search near the continuum found two further poles. At .239 their frequencies are approximately $.98715-.00123i$ and $.99442-.000342i$, with amplitude lifetimes about 812 and 2924. Both exceed the observation interval. As an exploratory correction assume the source switched on at source time zero. For each pole subtract its retarded contribution times $\exp[-i(\Omega_j-\Omega)t]$, averaged with the cubic decay and Hann weights. This approximates the homogeneous transient. It omits gradual source formation, continuum transients and changes to the slow frequency.

On the same .005 grid, late complex error falls from 63.0% to 23.4% after the first additional pole and 11.3% after the second. The three-pole errors are 14.8%, 11.4% and 11.3% in consecutive 80-unit windows. The correction was developed after inspecting the mismatch. It is not a prospective validation. At .2375 the corrected late amplitude is .0151 versus .0257 measured. No exact zero or infinite-time limit follows. [Original errors](../data/phase290/comparison.csv) · [Additional poles](../data/phase290/extra.csv) · [Transient test](../data/phase290/age.csv)

## F. Implications for coupling selection

Minimising this third harmonic would select a different sample from minimising complete loss. Neither the absolute nor fractional loss supports a preferred interior share here. The model still supplies $\alpha_{\rm model}=s/(4\pi)$ and keeps s fixed. The massless winding wave is distinct from transverse electromagnetic radiation, which spherical symmetry excludes.

The next useful test is the dominant slow mode. Derive its linear leakage from its outgoing winding amplitude and stored perturbation energy, then vary gravity and share independently. Check whether a constrained minimum persists at matched energy and away from the static branch turn. The present scan gives no reason to infer a constant from the third-harmonic dip.

## Reproduction

From the repository root with Node, NumPy and SciPy installed, plus Matplotlib for the figure, run

~~~powershell
$env:OPENBLAS_NUM_THREADS=1
foreach ($stage in "run","pole","fine","extra","check","compare","age","plot") {
    python -B "scripts/phase290$stage.py"
    if ($LASTEXITCODE) {throw $stage}
}
~~~

The saved gzip files are little-endian float64 rows of 21 values. Each row begins with time, X at the wall, excess X over equilibrium, minimum N, F shift near .5 and z shift near 2. Each of the three probe blocks then stores enclosed X, F velocity, F stress, z velocity and z stress. The run stage regenerates local seed JSON.
