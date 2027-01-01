# Phase 270 | Can competing paths generate a common light cone?

[Plan](phase270-plan.md) · [Additional controls](phase270-supplement.md) · [Numerical tables](../data/phase270/)

**Competing paths change the energy of a pair of sources. The resulting shift depends on orientation, even in sign.** The periodic tests give no evidence for a shared gapless mode. The relative phase and the rate of matter motion remain inputs.

![Opposite momenta on the ring and equal-distance pairs on the cube](../data/phase270/coherence.png)

Left, the first nonzero momentum at lengths 12, 10, 8 and 6 runs from left to right. Lines guide the eye. The isolated point is the uniform excitation at length 12. Right, p is the absolute projection of the displacement onto the unnormalised background axis. The two panels test different phase rules. Energies use the model's rate units throughout.

## A. What changes on allowing complex amplitudes?

For reversible row generator M, stationary probabilities π and diagonal V with entries √π, the Phase 269 matrix H = −VMV⁻¹ is Hermitian. It already admits unitary evolution exp(−iHt) in units with ℏ = 1. Sampling, Euclidean decay, unitary evolution and modular flow are separate operations. A quadratic low-energy spectrum is compatible with unitarity.

The Phase 268 first-moment argument also applies to complex local terms. For a volume-normalised Fourier flux D(k), the ground-state expectation of the double commutator [D(−k),[H,D(k)]] sums the energy-weighted powers at ±k. When each bounded finite-range term conserves the total component, each commutator can subtract the Fourier phase at one point of its support. Two differences give an O(k²) bound at bounded term density. With nonvanishing static power, a branch at c|k| with c > 0 cannot retain a fixed fraction of that power. Mobile link moves break this termwise conservation. That permits a finite offset as well as other possibilities.

## B. A phase measurable through competing paths

On oriented links take F in {−1,0,1}. With incidence matrix D and external sources s, retain q = DF − s in the same range at every site. Use π proportional to 2^(−n) y^N, n = ΣF², N = Σq², y = 1/2. For both directions take Rᵢⱼ = a min(1, πⱼ/πᵢ), with a = 1 for a square and r for a link. Keep Hᵢᵢ = ΣⱼRᵢⱼ and set

$$
H_{ji}=-\sqrt{R_{ij}R_{ji}}\,e^{i\phi_{ij}},\qquad \phi_{ji}=-\phi_{ij}.
$$

Each unordered edge contributes $|\sqrt{R_{ij}}\psi_i-e^{-i\phi_{ij}}\sqrt{R_{ji}}\psi_j|^2$. A connected component admits zero energy exactly when every cycle phase is trivial. The edge equations fix magnitudes proportional to √π and transport phases consistently precisely in that case.

* A gradient f(j) − f(i), with f = θ(n + 0.3N), reproduces diagonal unitary conjugation on the 35-state square. On the 69-state matter-free open cube a link primitive solving P a = 1 for the oriented face matrix P also removes the uniform face angle.
* With mobile charges, four link steps and the reverse direct square give a cycle factor exp(−iθ). This is invariant under configuration basis rephasing. Identifying it with physical electromagnetism would require an additional argument.
* The complete zero-angle square spectrum matches Phase 269. Reversing θ conjugates H and reverses the energy derivative. At θ = 0.001 the ratio E₀/θ² is 0.0486663 for r = 1 and 0.0147821 for r = 1/4. At π/4 the energies are 0.029904 and 0.009081. Their derivatives are 0.07585 and 0.02303, checked by finite differences.

## C. Flux, real time and the modular clock

Write X for first-link flux, U for an allowed positive square shift, B = (U − U†)/(2i) and C = (U + U†)/2. Direct multiplication gives [X,B] = −iC. A finite matrix commutator has zero trace, excluding a nonzero constant times the identity. At r = 1 and θ = 0 the forward shift is allowed with probability 0.65625. The expectation of C falls from 0.42708 to 0.15739 by π/2. Direct matrix exponentiation and spectral sums agree for connected real-time correlations through t = 4 within 10⁻¹¹ absolute tolerance plus numerical relative tolerance.

For the same square Hamiltonian at π/4, each faithful Gibbs state gives K = βH + log Z. Conjugation at modular parameter 1 matches Hamiltonian evolution at time β to within 10⁻¹⁰. For β = 1/2, 1, 2 the r = 1 modular gaps are 0.59881, 1.19762, 2.39524. These are different stationary states. Stationarity alone leaves the scale free.

The pure global ground state has no finite logarithm on the full algebra. Embed its amplitudes in the product basis |F,q⟩ and trace out everything except one face's links, then repeat keeping its four site charges too. This embedding is a choice in the constrained space. For support projector Π above eigenvalue 10⁻¹² use Xₛ = ΠXΠ and report $\sqrt{\mathrm{Tr}\,\rho[K,X_s]^\dagger[K,X_s]}$ per modular parameter.

| θ at r = 1 | Links only, rank / rate | Links and charges, rank / rate |
|---|---:|---:|
| 0 | 65 / 0 | 81 / 0 |
| π/4 | 81 / 3.6512 | 1372 / 6.6410 |
| π/2 | 81 / 2.9418 | 1572 / 5.5197 |

At zero angle the excluded power Tr ρX(1−Π)X is 0.1524 and 0.2868 respectively. A vanishing projected rate says little about the discarded transitions. At π/4 changing the cutoff from 10⁻¹⁴ to 10⁻¹⁰ changes the second rank from 1636 to 873 and the rate from 6.651 to 6.564. The links-only rate is stable. These local rates do not establish a universal conversion to physical time.

## D. Open cube and static sources

The vacuum contains 37,591 configurations. The three anchored pair sectors contain 29,530, 28,222 and 27,661. The lowest four vacuum levels at zero angle reproduce Phase 269. The ten retained eigenpairs need not include an entire degenerate multiplet at the upper boundary.

| θ | E₀, r = 1 | dE₀/dθ | Gap, r = 1 | E₀, r = 1/4 | Gap, r = 1/4 |
|---|---:|---:|---:|---:|---:|
| 0 | 0 | 0 | 1.29963 | 0 | 0.32671 |
| π/4 | 0.18481 | 0.46617 | 1.25386 | 0.05591 | 0.31217 |
| π/2 | 0.71676 | 0.87075 | 0.99882 | 0.21472 | 0.26027 |

At π/2 and unit rate the ground probabilities move 0.06499 in total variation from π. The derivative measures response to the imposed angle. Parallel faces have the same orientation, selecting an axis b given by half the sum of oriented area vectors. For p = |b·Δx|, the pair energy minus vacuum energy at unit rate is

| Graph distance | p | π/4 | π/2 |
|---:|---:|---:|---:|
| 1 | 1 | −0.002250 | −0.006880 |
| 2 | 0 | −0.001730 | −0.004252 |
| 2 | 2 | −0.000877 | −0.001358 |
| 3 | 1 | −0.001818 | −0.004359 |
| 3 | 3 | +0.000098 | +0.002132 |

Even the body diagonals disagree in sign. These sector shifts include source self energies and boundary effects. They cannot establish attraction or a radial Coulomb coefficient.

## E. Propagation and observable weight

The ring lacks elementary squares. For this independent test a positive link step at i gets phase θFᵢ₋₁. Neighbouring updates depend on their order. Reversal of θ exchanges opposite translation sectors. All sector minima were checked, with additional levels for m = 0, ±1, ±2. Fourier charge power equals 4 sin²(πm/L) times flux power by Gauss's law. The two observables therefore cannot supply independent evidence of a shared speed.

| Ring L at π/4 | Uniform gap | m = +1 | m = −1 |
|---:|---:|---:|---:|
| 6 | 0.44891 | 0.48217 | 1.13539 |
| 8 | 0.45239 | 0.39019 | 0.94266 |
| 10 | 0.45301 | 0.36107 | 0.82724 |
| 12 | 0.45311 | 0.35309 | 0.75279 |

At L = 12 the first opposite modes carry 99.73% and 98.36% of flux power. Their half-splitting is 0.19985 while their average is 0.55294. A slope in the splitting alone would mistake directional bias for a light cone. Unitary propagation preserves the excitation norm. The real and Euclidean correlators are in ringtime.csv.

**Same square rule as the cube.** Periodic two-leg ladders at L = 3, 4, 5 contain 2,865, 37,591 and 508,797 configurations. The L = 4 graph has the cube's links but omits two cap moves. Restoring those moves at zero angle takes the uniform gap from 0.41824 to 1.29963, recovering the cube.

At π/2 the uniform gaps are 0.37266, 0.38512 and 0.39031 with negligible uniform rung-flux weight. The first opposite momenta agree at 0.59357, 0.50906 and 0.47163 and carry only about 5% of rung power. At L = 5 the effective decay rate log[G(2)/G(4)]/2 is 0.90292 at |m| = 1 and 1.28001 at m = 0. These finite-time rates include higher levels. Neither the short ladder nor the ring resolves a three-dimensional long-wavelength limit.

## F. Implications for α

Unit charge fixes a step. Rephasing fixes which angles are equivalent. Neither fixes θ or r. Requiring exact zero energy with these diagonals forces trivial cycle phases on a connected component. Allowing positive vacuum energy leaves a continuous choice. No measured α entered the calculation, and there is no prediction for it here.

A next test would make the face orientation dynamical with an unbiased local state. Compare equal-distance source shifts under cubic rotations, subtract independent source costs and measure transverse spectral weight as the bulk size grows. Require a vanishing gap and a common speed under a single clock before converting interaction energy into a phase per crossing.

## Reproduction

Run from the repository root with NumPy, SciPy, Matplotlib and the committed Phase 269 reference tables. In tables with a step column θ = step × π/4. The square's theta column uses radians.

~~~powershell
$env:OPENBLAS_NUM_THREADS=1
python -B scripts/phase270square.py
python -B scripts/phase270cube.py
python -B scripts/phase270ring.py
python -B scripts/phase270ladder.py
python -B scripts/phase270sources.py
python -B scripts/phase270plot.py
~~~

The last script checks saved residuals and the diagonal sign change. The largest recorded eigenpair residual across these tables is below 3 × 10⁻¹⁰. Numerical accuracy does not bound finite-size or model uncertainty.
