# Phase 340 | Can the neutral vacuum explain both redshift and inertia?

[Plan](phase340-plan.md) · [Calculation](../scripts/phase340.py) · [Phase 339](phase339-results.md)

**[interpretation] The field equations generate correlations and transfer a primary disturbance into the secondary sector. Their reduced vacuum modular gaps do not track gravitational clock rates or mechanical inertia universally.** The whole equilibrium object's boost inertia and weak gravitational weight agree through the stress balance of the covariant action.

![Uniform rescaling and independently calculated gaps on the gravitating branch](../data/phase340/inertia.png)

## A. Constrained mechanical system

Use the aligned neutral cores of [333](phase333-results.md) at gravity 0, 0.05 and 0.10. The three radial variables are $\eta=\delta F$, $\xi=3\delta H$ and $z=\delta h/r^2$ for the longitudinal massive field. The nine equal secondary variations explain the factor three in the canonical amplitude. The visible angle is proportional to $\eta+\xi$ and the orthogonal difference is invisible to the site product. These are collective directions within the aligned subspace.

Use the live radial second variation of 333 including its metric constraint terms. The kinetic measure from [284](phase284-results.md) is $r^3dy/(AN)$ in $y=\ln r$ for each channel. Proper spatial measure is $dV=r^3dy/\sqrt N$, so this equals $dV/L$ for lapse $L=A\sqrt N$. Absorb the common action prefactor by rescaling the fields. We use midpoint stiffness elements, lumped kinetic weights and fixed endpoints. No gravitational radiation or angular modes are included.

## B. A state from the equations

Let M be the diagonal kinetic matrix and K the constrained stiffness. Diagonalise $M^{-1/2}KM^{-1/2}=V\omega^2 V^T$. All tested finite grids gave positive squared frequencies. Use the ground state of this oscillator system with unit commutator. Its mode covariances are $1/(2\omega)$ and $\omega/2$. This chooses a vacuum relative to the existing asymptotic time. It does not derive that time from the state.

Unlike the prescribed noise of 339, the correlations follow from the computed coupled modes once the vacuum and boundary conditions are chosen. The global vacuum is pure. We take modular generators only after restriction to mixed subsystems.

## C. Compare the same packets

For each channel use a Gaussian in log radius centred at 0.2, 0.4 or 0.8, default width 0.25, normalised in proper spatial volume. Let B contain the three orthonormal packet columns including the square root of the volume weights. Apply the same orthogonal change of coordinates to positions and momenta after volume normalisation. The mode projections are

$$
Q=V^T\sqrt L B,\qquad P=V^T L^{-1/2}B,\qquad Q^TP=I.
$$

The packet covariance blocks are $X=Q^T(2\omega)^{-1}Q$ and $Y=P^T(\omega/2)P$. For a single packet $\nu=\sqrt{X_{ii}Y_{ii}}$ and the modular gap is $\epsilon=2\operatorname{atanh}(1/(2\nu))$. For the three-packet restriction use the eigenvalues of $X^{1/2}YX^{1/2}$ as squared symplectic eigenvalues. All exceeded 1/4. The physical frequency diagnostic is the RMS frequency of the symmetrised position correlation, with weights proportional to $Q_{ji}^2/\omega_j$.

The [response table](../data/phase340/response.csv) distinguishes single-packet gaps, three-packet RMS gaps and physical frequencies. The three probes share an envelope. Their physical frequencies can differ through potential, gradient and mixing terms.

## D. What is measured as inertia?

For one column q of Q and a force conjugate to its packet coordinate, the susceptibility is $\chi(\Omega)=\sum_j q_j^2/(\omega_j^2-\Omega^2)$. We extract three different quantities.

* The inverse initial velocity following a unit momentum impulse is $m_{\rm kick}=1/\sum q_j^2=1/\langle L\rangle_B$. This identity follows directly from the kinetic term.
* The coefficient of $-\Omega^2$ in the inverse susceptibility is $m_{\rm slow}=(\sum q_j^2/\omega_j^4)/\chi(0)^2$. Cauchy–Schwarz gives $m_{\rm slow}\ge m_{\rm kick}$. This expansion is taken at zero frequency on each finite domain.
* The corresponding impulse coefficient for the single-packet modular generator is $m_K=\nu/(\epsilon X_{ii})$. Its units refer to modular parameter. A conversion to physical time has not been supplied.

At radius 0.4 in flat space, the visible packet has $m_{\rm kick}=1$, $m_{\rm slow}=5.541$ at outer radius 80 and $m_K=2.426$. These are deformation responses. Whole-object translation is addressed separately in F.

## E. Two independent controls

[proved] Multiply the lapse everywhere by a constant c while keeping spatial geometry fixed. The Hamiltonian becomes c times itself. Frequencies scale by c and both mechanical inertias by $1/c$ in the rescaled time coordinate. Energy eigenvectors and the vacuum are unchanged, so all reduced vacuum modular generators are unchanged. This tests clock normalisation. It is not a spatial redshift experiment.

[interpretation] The [uniform controls](../data/phase340/controls.csv) at radius 0.4 on the 300-cell flat grid give

| Multiplier | Visible physical RMS | Modular gap | Impulse inertia |
|---:|---:|---:|---:|
| 1.0 | 6.5395 | 2.6981 | 1.0000 |
| 0.7 | 4.5776 | 2.6981 | 1.4286 |
| 0.4 | 2.6158 | 2.6981 | 2.5000 |

Conversely, placing 0.1 mean quanta in every oscillator on this finite grid changes the gap from 2.6981 to 1.8497 while leaving the linear mechanical response unchanged. This is a state sensitivity control only. Constant occupation is not proposed as a continuum vacuum.

## F. Gravitating profiles and the equivalence principle

[interpretation] At gravity 0.10 and radius 0.4 the point lapse is 0.69624 and its packet mean is 0.70842. The [ratios to the flat branch](../data/phase340/ratios.csv) are

| Probe | Modular gap | Physical RMS | Modular inertia | Slow inertia |
|---|---:|---:|---:|---:|
| Visible angle | 0.97285 | 0.62472 | 0.91593 | 0.91691 |
| Hidden angle | 1.06715 | 0.61392 | 0.81708 | 0.93862 |
| Longitudinal vector | 0.95833 | 0.56247 | 0.83444 | 1.35680 |

All three impulse inertias rise to 1.41158. The visible slow and modular ratios are close, but the vector ratios move in opposite directions. A single time conversion cannot reconcile all three. Comparing finite deformations on different backgrounds also changes their intrinsic restoring forces. Different deformation rates do not violate local free fall.

[proved within the assumed covariant stress law] There is a separate weak-field test for the full static object. Denote the flat gradient, electric and temporal Proca mass energies by G, E and B. The integrated spatial stress trace is $T=-G+E+3B$. This follows from the static sigma stress, traceless electric stress and isotropic temporal mass pressure. The topological current coupling integrated as a form has no independent metric stress. Spherical symmetry assigns $T/3$ to each diagonal spatial integral.

An infinitesimal boost gives momentum per velocity $M+T/3$. Coupling to a slowly varying external weak metric with equal scalar potentials in its temporal and spatial components gives weight per potential $M+T$. For a localised static solution, integrating the divergence of $x^i T^{kj}$ with vanishing surface term gives zero integrated spatial stress. Both coefficients then equal M.

The [stress integral](../data/phase340/stress.csv) at outer radius 320 gives $G=0.083074719$, $E=0.048167995$, $B=0.011635574$ and residual trace $1.51\times10^{-10}$. Boost inertia and weak weight both round to 0.142878289. This checks one equilibrium object in the long-wavelength weak-field limit. It assumes Lorentz and metric coupling laws. It does not derive those laws, compare falling bodies of different composition or test strong-field equivalence.

## G. Transfer and numerical checks

At radius 0.4 give the primary packet a unit momentum kick and measure $3\delta H$ with the same envelope. The [response](../data/phase340/kicks.csv) is $\sum_j Q_{jF}Q_{jH}\sin(\omega_j t)/\omega_j$ in the original channels. Over times 0 through 4 at spacing 0.01 the peak absolute readings are 0.07135, 0.07553 and 0.07869 as gravity rises. Removing all cross-channel quadratic terms suppresses the signal below $10^{-7}$ on the control grid. This describes linear transfer about the already combined configuration. It does not simulate formation from an isolated primary.

[Grid comparisons](../data/phase340/convergence.csv) use inner radius 0.005 and outer radius / cells of 40 / 300, 40 / 600 and 80 / 646. Packet widths 0.18 and 0.35 supplement the baseline at 0.4. The largest relative gap change on mesh refinement was 0.085%. Doubling the exterior changed it by less than 0.00004%. Slow inertia shifted by up to 1.94% on that exterior check. Direct banded solves reproduce the spectral response sums. Additional [large domains](../data/phase340/exterior.csv) show visible slow inertia at gravity 0.10 changing from 5.0911 to 5.0959 between outer radii 160 and 320. We do not infer a spectral gap on the infinite domain. See the [lowest frequencies and transfer checks](../data/phase340/checks.csv).

## H. Implication

The reduced ground state contains information about coupling and response but leaves the overall time scale free. The local geometry changes both the physical motion and the restricted correlations without imposing a common proportionality. No electromagnetic coupling is inferred.

[conjecture] A sharper next test would compare identical compact test clocks at two positions in one fixed background, using an exchanged signal for timing. Vary packet support relative to the curvature scale and keep the clock's proper preparation fixed. That would separate gravitational redshift from changes in the internal structure of the particle being compared.

Run **python -B scripts/phase340.py** from the repository root with the Phase 333 dependencies and Matplotlib.
