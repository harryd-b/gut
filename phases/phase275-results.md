# Phase 275 | Where the longitudinal power goes

[Plan](phase275-plan.md) · [Phase 274](phase274-results.md) · [Data](../data/phase275/)

**The missing longitudinal signal lies mainly in a separate, higher excitation in the opposite-leg channel.** For four cells at first momentum a level at 2.16704 carries 92.54% of the gradient power. The shared circulation–orientation excitation at 1.33248 carries only 0.00149%. Waves with both legs moving together have a lower energy scale. The two longitudinal channels follow almost the same relation when their transverse momentum is included.

![Spectra, common longitudinal trend and local clock comparison](../data/phase275/longitudinal.png)

Left, opposite-leg probes at the same momentum. Centre, filled symbols are five-cell values excluded from the fitted coefficients. Right, observables within the same six-link patch use one Hamiltonian and one reduced modular generator, with the two local charges retained.

## A. Locating the power

We kept Phase 274's periodic two-leg Hamiltonian, matter fugacity 1/2, unit hopping, θ = π/4 and flip rate g = 1 unless varied. For each centred probe O in a momentum sector, the measure assigns weight |⟨n|O|0⟩|² divided by total probe power to the excitation energy Eₙ − E₀. The three probe normalisations are independent. All references use the uniform even-even sector vacuum.

| Cells | Momentum index | Strongest gradient level among first 16 opposite-leg levels | Fraction | Circulation weight at that level |
|---:|---:|---:|---:|---:|
| 3 | 0 | 1.29152 | 98.61% | <10⁻¹⁰ |
| 3 | 1 | 2.59963 | 92.33% | 0.0169% |
| 4 | 0 | 1.29470 | 98.82% | <10⁻¹⁰ |
| 4 | 1 | 2.16704 | 92.54% | 0.0548% |
| 4 | 2 | 3.06722 | 73.79% | 0.0040% |

At four cells and m = 2 a second level at 2.99651 holds another 17.58%. The five-cell calculation uses spectral quadrature. Its peaks denote maxima after Gaussian smoothing with σ = 0.18 on an energy grid of spacing 0.02. At m = 1 the five-cell peaks for gradient, circulation and orientation are 1.90, 1.22 and 2.18. We do not assign a single eigenstate to a smoothed peak.

## B. A common dispersion test

Phase 274 compared gradients of opposite sign across a rung. We added a symmetry control with equal sign on both legs. For k = 2 sin(πm/L), the graph Laplacian eigenvalues are λ = k² + 2 for opposite signs and λ = k² for equal signs. This follows by applying the rung difference matrix to (1,−1) and (1,1). The equal-sign m = 0 link mode is a uniform winding. Its density vanishes identically, so we excluded it from all density fits.

The power-weighted mean energy is a spectral centroid. A fit to the eight nonzero-gradient cases at lengths 3 and 4 gives

$$
\bar E = 0.42718 + 0.44420\,\lambda .
$$

| Five cells | m | λ | Mean | Smoothed peak |
|---|---:|---:|---:|---:|
| Together | 1 | 1.38197 | 1.03633 | 1.02 |
| Opposite | 0 | 2.00000 | 1.32013 | 1.30 |
| Opposite | 1 | 3.38197 | 1.93197 | 1.90 |
| Together | 2 | 3.61803 | 2.03394 | 2.00 |
| Opposite | 2 | 5.61803 | 2.92801 | 2.88 |

On these five points, the RMS prediction error is 0.00393, with maximum absolute error 0.00528. The corresponding RMS errors for a constant plus √λ and for √λ through the origin are 0.08141 and 0.21814. The form was explored after seeing the trend. This is an internal size check, not a blind validation. The centroid is approximately quadratic in graph momentum. The fitted intercept extrapolates outside the measured density range and cannot establish a mass gap.

### Why this is possible

For a normalised gradient with power S, the first moment S times the mean energy equals half the ground-state double commutator, using equality of opposite-momentum moments. A face shift conserves the divergence, and a spin flip leaves the links fixed. Only single-link moves contribute. Let a and b be the ground-state expectations of the negative forward hopping matrix per leg and rung link, respectively. Translation and leg reflection give

$$
S_+\bar E_+ = a,\qquad
S_-\bar E_- = \frac{k^2 a+2b}{k^2+2}.
$$

The independent link sums agree with the spectral products to within 2 × 10⁻¹³. At length 5, a = 0.26006 and b = 0.25878. Most of the trend therefore comes from the declining static gradient power. The sum rule alone does not determine that power or prove the fitted law. Face dynamics can still affect the ground state.

## C. Real time and propagation

At length 5, m = 1 and g = 1, the opposite-leg gradient has spectral width 0.29409 compared with 0.74163 for circulation and 0.41257 for orientation. The moduli of the normalised real-time autocorrelations at t = 2 are respectively 0.9672, 0.6774 and 0.7242. A narrow distribution dephases slowly even at high mean energy. These correlations measure temporal coherence. They do not supply a signal-front velocity or a common light cone.

## D. Does temporal warping act as one clock?

On the four-cell periodic ladder, retain the six links needed to measure both the charge difference at one rung and circulation around the face immediately to its right. Trace out all spins. In the constrained embedding |F,q,spin⟩, compare tracing out every charge with retaining the two charges at that rung. The retained values are determined by the six links, but including them changes which coherences survive the trace.

For each local O we use the RMS commutator rate divided by the observable's standard deviation. For H this is ‖(H−E₀)O|0⟩‖/σₒ. For K = −log ρ on the reduced support it is √Tr(ρ[K,O]†[K,O])/σₒ. Both observables share the same K in each cut. The two generators have separate time units.

| Uniform dynamics | H gradient | H circulation | K gradient | K circulation |
|---|---:|---:|---:|---:|
| Trace out charges | 2.36085 | 2.15398 | ≈0 | 4.18707 |
| Retain rung charges | 2.36085 | 2.15398 | 6.82219 | 4.34910 |

Tracing out charges makes the reduced state block diagonal in the local charge labels. The gradient then commutes with K. The zero is a property of that reduced algebra. The retained support has rank 363 in the occupied basis and rates were stable from cutoffs 10⁻¹⁴ through 10⁻¹⁰.

The Phase 265 shared-link diagonal phase commutes with both diagonal flux probes. Simultaneous unitary transport of state and Hamiltonian leaves their spectra invariant. We checked its action on the vacuum and excitation vectors. Separately we **imposed** a positive rate profile 1 + 0.5 cos(2πj/4), using the local value for rungs and neighbouring averages for legs, faces and flips. The same rate multiplies both directions and their diagonal terms. We solved the modified ground state again.

| Cell | Rung rate | H gradient | H circulation | K gradient | K circulation |
|---:|---:|---:|---:|---:|---:|
| 0 | 1.5 | 3.2231 | 2.6398 | 6.9759 | 4.3552 |
| 1 | 1.0 | 2.3755 | 1.7009 | 6.6096 | 4.3243 |
| 2 | 0.5 | 1.5122 | 1.7009 | 6.5714 | 4.3490 |
| 3 | 1.0 | 2.3755 | 2.6398 | 7.0840 | 4.3686 |

These rows retain the rung charges. The patch includes the right-hand face, so the cuts at cells 1 and 3 need not agree. The imposed profile changes the Hamiltonian gradient rate by a factor 2.13 from cell 2 to cell 0, while the corresponding modular rate changes by a factor 1.06. A common local conversion between these two clocks fails this test. The profile is a controlled deformation, with no derived spacetime metric.

## E. Effective coupling test

For the two static gradient and circulation variables in Phase 274 let ρₗₜ = |χₗₜ|/√(χₗₗχₜₜ). Inverting the two-variable susceptibility gives the longitudinal stiffness with circulation fixed at zero. Allowing circulation to relax gives 1/χₗₗ, a fractional reduction ρₗₜ². This is a static linear-response comparison. The orientation cross terms vanish at zero frequency, although the finite-frequency responses in Phase 274 were nonzero.

At first momentum and length 4 the reduction is 1.73 × 10⁻⁶, 9.71 × 10⁻⁶ and 1.76 × 10⁻⁵ for flip rates 0.5, 1 and 1.5. The largest reduction in the tested Phase 274 blocks is 2.81 × 10⁻⁵ at length 5. The static correction depends on size and rate. It does not define the electromagnetic interaction phase.

## F. What follows for α

The geometry organises the longitudinal centroids substantially better than a common linear speed in this sample. The separate clocks and the relaxation strengths do not yield a universal dimensionless coupling. No measured α entered the calculation. The next sharp test is to derive the equal-time gradient structure factor independently and predict the centroid through the sum rule, then check the link between a centroid and a resolved pole on wider lattices.

## Reproduction and limits

Run with NumPy, SciPy and Matplotlib from the repository root. The five-cell runs require substantial memory. The new optional leg-parity argument preserves the previous default. The Phase 272 length 3 and 4 regressions passed.

~~~powershell
$env:OPENBLAS_NUM_THREADS=1
python -B scripts/phase275spectra.py
python -B scripts/phase275moment.py
python -B scripts/phase275even.py
python -B scripts/phase275clock.py
python -B scripts/phase275compare.py
python -B scripts/phase275plot.py
~~~

The 120 versus 180 Lanczos step comparison gave maximum absolute changes below 1.4 × 10⁻⁶ for smoothed spectra and 10⁻¹³ for sampled complex correlations through t = 8. Inverse moments matched available Phase 274 static responses to 10⁻⁸. These checks address numerical convergence at the stated resolution. They cannot exclude weaker unresolved peaks or establish infinite-volume behaviour. In summary.csv, spectra.csv and time.csv fields 0, 1 and 2 denote the opposite-leg gradient, circulation and orientation. The even tables contain symmetric leg flux. All energies use the original model units.
