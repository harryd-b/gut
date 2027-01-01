# Phase 292 | Circulating transverse waves and moving clocks

[Plan](phase292-plan.md) · [Wave scan](../data/phase292/waves.csv) · [Live ray tests](../data/phase292/ray.csv)

**Result.** The Phase 291 well supports long-lived outgoing transverse resonances on multiple backgrounds. Their leakage, angular phase slip and response to changing geometry are distinct. These tests leave the source share free.

![Angular trapping and ray response](../data/phase292/trapping.png)

## A. Which fields circulate?

Freeze the angular response of the metric, winding and current in the [Phase 282 action](phase282-results.md). The vector perturbations then have zero source. Write the angular potential as $a(t,r)\epsilon_A{}^B D_B Y_{\ell m}$ with time and radial components zero. The spherical divergence vanishes. Angular integration gives, up to a constant,

$$ S=\tfrac12\int dt\,dr\left[b^{-1}a_t^2-b a_r^2-b^{-1}\nu^2(\ell(\ell+1)/r^2+\mu^2)a^2\right]. $$

Here $\nu=A\sqrt N$, $b=AN$, and $\mu=0,1$ for Maxwell and the massive axial vector. Varying gives $\partial_t(a_t/b)-\partial_r(ba_r)+Va/b=0$. On a static background $dx=dr/b$ and $a=e^{-i\Omega t}\psi$ yield

$$\psi_{xx}+(\Omega^2-V)\psi=0,\qquad V=(\nu/r)^2[\ell(\ell+1)+\mu^2r^2].$$

This probes one transverse parity. A spherical background has no preferred rotation direction. The two signs of m are degenerate. The background incorporates radial gravity, while angular gravitational and matter feedback, including frame dragging, are omitted.

## B. Estimate which waves fit

At $s=0.2375,\ \kappa=0.19$, integrate $\sqrt{V_{\max}-V}\,dx/\pi$ from the inner turning point to the barrier crest. For Maxwell the result is $0.04488\sqrt{\ell(\ell+1)}$ to rounding. The dipole and quadrupole give 0.0635 and 0.1099. The lowest semiclassical level requires about 0.5. This estimates capacity only. The numerical search uses capacity at least 0.28 to include broad poles near the transition. Lower degrees have no direct pole exclusion here.

## C. Resolve the lowest candidate

Use a regular inner boundary near radius 0.001 and a local outgoing wave with amplitude proportional to inverse square root of the local wavenumber at the outer match. Solve the Numerov tridiagonal system with a unit source near the minimum. Zero the reciprocal diagonal Green function for $\Omega=\omega-i\gamma$, starting at the lowest semiclassical estimate or harmonic approximation. The trapping criterion is $\sqrt{V_{\min}}<\omega<\sqrt{V_{\max}}$. This tracks one candidate per case, without a completeness claim.

| Maxwell degree | Frequency | Decay rate | Inside barrier | Amplitude retained per pattern turn |
|---:|---:|---:|:---:|---:|
| 10 | 7.91621 | 0.02752 | No | 80.378% |
| 11 | 8.65413 | 0.02272 | Yes | 83.408% |
| 16 | 12.34210 | 0.008041 | Yes | 93.661% |
| 24 | 18.23489 | 0.001135 | Yes | 99.066% |
| 32 | 24.12007 | 0.0001261 | Yes | 99.895% |
| 48 | 35.88182 | 0.000001210 | Yes | 99.99898% |
| 64 | 47.64001 | 0.00000001035 | Yes | 99.999991% |

For both fields at baseline, halving optical spacing from 0.004 to 0.002 and separately moving the outer radius from 12 to 20 changes real frequencies by at most $5.6\times10^{-7}$ and decay rates by less than 0.0011% relatively. At degree 32 the Maxwell fraction of integrated squared amplitude inside the crest relative to radius 2 is 0.9961. This finite-aperture diagnostic depends on the cut. The long lifetimes are inferred from poles, without evolving millions of turns.

## D. Compare phase and flux

The first resolved sub-barrier massive candidate occurs at degree 10. At degree 32 the massive pole gives $(24.12288,0.0001223)$, close to the Maxwell result. For $m=\ell$, a phase pattern turns in $2\pi\ell/\omega$ and retains $e^{-2\pi\ell\gamma/\omega}$ in amplitude. This return follows from the chosen harmonic. An independent clock is the stable light ring at $Q_*=0.7347077$. The Maxwell phase excess $\omega/Q_*-\ell$ is 0.8295 cycles at 32 and 0.8421 at 64. Approaching the ray angular speed does not guarantee integer phase return.

With real potential, $j=\mathrm{Im}(\psi^*\psi_x)$ obeys $j_x=2\omega\gamma|\psi|^2$. The flux at radius 2 divided by twice the real frequency and the enclosed squared norm reproduces the decay rates within 0.0015% on the finest baseline grid. This checks the same solutions. For a real frequency, regularity forces zero flux everywhere while a nonzero purely outgoing open channel carries positive flux. Exact undriven real-frequency return is therefore excluded for these static probes above threshold. This argument leaves closed massive channels and time-dependent or driven systems open.

## E. Propagate through the changing metric

Run 50 spherical evolutions to time 18 including two unperturbed controls. At each sampled radius and time add the perturbed minus control changes in $\nu,b$ to the smooth equilibrium, cancelling grid drift. Use bicubic interpolation, angular momentum one and the time-dependent null Hamiltonian

$$ H(t,r,p_r)=\sqrt{b^2p_r^2+\nu^2/r^2}.$$

Integrate Hamilton's equations from $r=0.41393910038,p_r=0$ until azimuth advances by $4\pi$. The equilibrium control recovers 17.022104 and returns within $10^{-6}$ in radius and momentum. Keep launch data fixed. The table shows half the difference between positive and negative launches of the **field perturbation** at amplitude $10^{-4}$, grid parameter 120. Values are in millionths of model units.

| Seed | Time shift, both | Time shift, longitudinal | Radius shift, both | Radius shift, longitudinal |
|---|---:|---:|---:|---:|
| Slow | −137.01 | −86.44 | −59.16 | −36.87 |
| Fast | −1.49 | 57.49 | 4.72 | 56.68 |
| Upper 1 | −12.31 | 42.37 | 2.78 | 63.51 |
| Upper 2 | −14.57 | 39.73 | 2.80 | 64.58 |

The longitudinal-only seed retains the same initial longitudinal component and removes the other field perturbation. Energies differ. Relative changes in the eight-component response vectors for time, radius and momentum stay below 0.10% under mesh refinement (80 to 120), amplitude halving with rescaling or sampling changes (0.05 to 0.10). The original spatial return is sensitive to the evolving metric. Retuned periodic paths remain possible. This calculation evolves rays through the live metric. The finite-frequency poles in C–D use static metrics.

## F. Does trapping fix the coupling?

At degree 32 the Maxwell decay rate increases from $5.81\times10^{-5}$ through $1.26\times10^{-4}$ to $3.92\times10^{-4}$ as the share rises from 0.236 through 0.2375 to 0.240. All three are trapped. At fixed share 0.2375 changing gravity from 0.1898 to 0.1902 lowers the rate from $3.34\times10^{-4}$ to $4.19\times10^{-5}$. At share 0.28 no local well was detected in the scanned core. Trapping restricts a region. It leaves $\alpha_{\rm model}=s/(4\pi)$ undetermined. No observed coupling entered. The clocks used here are metric clocks.

**Next test.** Evolve the finite-frequency transverse equation in A on the live backgrounds with outgoing boundaries. Measure energy exchanged with the changing metric against outgoing flux and distinguish a transient boost from sustained balance. A self-consistent claim would also require the reciprocal response of the core and gravity.

## Reproduction

From the repository root with Python, SciPy, NumPy, Matplotlib and Node installed, run

~~~powershell
$env:OPENBLAS_NUM_THREADS=1
foreach ($stage in "ray","wave","check") {
    python -B "scripts/phase292$stage.py"
    if ($LASTEXITCODE) {throw $stage}
}
~~~

The ray stage regenerates missing Phase 291 seeds. Dense metric samples are regenerable intermediates. Empty pole entries indicate an absent well or a skipped search. The slip column for massive probes references the local value of $\nu/r$ at their own potential minimum.
