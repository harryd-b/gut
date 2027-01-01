# Phase 271 | Local orientation restores cubic symmetry

[Plan](phase271-plan.md) · [Tables and chart](../data/phase271/) · [Phase 270](phase270-results.md)

Independent quantum signs on the faces remove the preferred axis by construction. The screened interaction survives. Its variation with distance fails a three-point Coulomb test on this open cube. The ladder has a shared excitation at nonzero momentum, with no evidence yet for a common gapless branch.

![Connected interaction against a Coulomb curve fixed at the endpoints, and symmetry-resolved ladder levels](../data/phase271/orientation.png)

## A. What symmetry requires

Keep the Phase 270 constrained matter basis, y = 1/2, unit face rate and link rate r = 1 unless indicated. Write T_f for the forward face matrix including the negative hopping amplitude, and H₀ for the original zero-angle Hamiltonian. Add one two-state system with Pauli operators X and Z per face.

$$
H=H_0+\sum_f\left[(\cos\theta-1)(T_f+T_f^\dagger)
+i\sin\theta\,Z_f(T_f-T_f^\dagger)+g(1-X_f)\right].
$$

Here g > 0 controls coherent flips. No new term changes the Gauss constraint. In the Z basis the two directions have conjugate phases. Simultaneously reversing every phase conjugates the fixed Hamiltonian and leaves its spectrum unchanged. Averaging the two static spectra therefore retains the Phase 270 bias.

A cube rotation permutes faces and can reverse individual reference orientations. Permute their spins and conjugate each reversed spin with X. This exchanges T and T† while reversing Z and preserving the flip term. The transformed Hamiltonian has the rotated sources and the same spectrum for every θ and g. This proves cubic covariance, with no claim of continuous rotational symmetry. Independent signs are an added microscopic assumption.

## B. One face and the response at small angle

At zero angle the ground state is the Phase 270 square-root probability vector v times the all-positive X state. A first derivative flips one X spin at cost 2g. Orthogonal flipped faces remove cross terms. With $a_f=(T_f-T_f^\dagger)v$, the coefficient of θ² in the ground energy is

$$
k=-\sum_f v^\dagger T_f v-\sum_f a_f^\dagger(H_0+2gI)^{-1}a_f .
$$

This expression assumes the unperturbed ground state in the sector is simple. The zero-angle rates connect the retained configurations here. Reversing θ is unitary under all X flips, so the next analytic term is order θ⁴. At infinite g only the first term remains. The finite-angle projected Hamiltonian then multiplies face hopping by cos θ while retaining the original diagonal.

The full 70-state square agrees in the sign basis and the rephased X basis. The small-angle check used E(0.001)/10⁻⁶ at both link rates 1 and 1/4. All coefficient differences were below 2 × 10⁻⁶. At θ = π/4, r = 1 the rapid-flip projection gives 0.1202615 versus 0.1201855 at g = 1000.

## C. Screened pair on the cube

Each single external charge requires a compensating net mobile charge because the summed divergence vanishes. Define the connected energy as

$$
V=E_{+-}-E_+-E_-+E_{\rm vac}.
$$

Charge conjugation with simultaneous orientation reversal and cubic symmetry make the two single-source energies equal. The cube calculation independently checked opposite singles at different vertices in the quadratic and projected tests. These subtractions compare screened sectors on the same finite graph. V is distinct from Phase 270's raw pair shift.

| Euclidean separation | Coefficient of θ² at g = 1 | Full V at g = 1, π/4 | Infinite-g V at π/4 |
|---|---:|---:|---:|
| 1 | −0.00768542 | −0.00530751 | −0.01062440 |
| √2 | −0.00263138 | −0.00081293 | −0.00097007 |
| √3 | −0.00153518 | +0.00027720 | +0.00137878 |

For the quadratic tests at g = 1/4, 1, 4 and the projected tests at π/4 and π/2, the two face diagonals and two body diagonals from Phase 270 agreed within 10⁻⁹ at each fixed distance. The additional full finite-angle calculation used one representative per distance and all 64 spin configurations, up to 2,405,824 states. The last column is a separate limit. In particular, the body-diagonal small-angle result at g = 1 would give the wrong sign if extrapolated to π/4.

A potential C − A/R predicts a ratio of successive energy increments of 2.25725 at these Euclidean distances. The full result gives 4.12299. Inferring A separately gives 0.0153455 and 0.0084013 in model units. The discrepancy survives an additive constant and a common clock rescaling. Three distances on a single open cell cannot decide the large-distance law. The energy increases at both steps, so crossing zero alone does not imply a reversal of force.

## D. Which mode do the fields share?

The periodic ladder uses the Phase 270 two-leg geometry without caps, θ = π/4 and g = 1. Translation acts on both links and spins. The full spaces have 22,920 and 601,456 states. Interchanging the legs also reverses the rung and face orientations. The ground state is even under that symmetry. Rung flux and Z are both odd, so only odd levels can contribute. We projected each momentum block onto that symmetry sector and checked the eigenvectors in the unrestricted block.

| Cells | Momentum index | Lowest gap | Lowest odd gap | Rung power there | Z power there |
|---:|---:|---:|---:|---:|---:|
| 3 | 0 | 0.40719 | 0.91772 | <0.001% | 9.26% |
| 3 | ±1 | 1.48232 | 1.48232 | 43.36% | 45.92% |
| 4 | 0 | 0.40868 | 0.91421 | <0.001% | 9.32% |
| 4 | ±1 | 1.28064 | 1.33248 | 52.89% | 30.48% |
| 4 | 2 | 1.58539 | 1.58539 | 31.10% | 61.28% |

Fractions are squared overlaps divided by the respective connected static power at that momentum. The first nonzero momenta share spectral weight at a common energy. Opposite momenta agree. At zero momentum even the lowest odd level has negligible rung overlap. A single fitted line through the unrestricted minima would mix different symmetry sectors.

## E. Propagation and the clock

For the shared first-momentum level, energy divided by |2 sin(π/L)| goes from 0.856 to 0.942 between lengths 3 and 4. Neither momentum is small. The orientation-visible uniform energy stays near 0.91. These observations cannot establish a limiting wave speed or exclude a crossover on larger systems.

Trace out the square's links and matter in the pure ground state. For orientation eigenvalues p₊ ≥ p₋ the modular gap is log(p₊/p₋). The sign probabilities are equal, with nonzero coherence. The entropy is in nats. At zero angle the reduced state is pure and the full two-level modular gap is undefined.

| g at π/4, r = 1 | Ground energy | Hamiltonian gap | Orientation entropy | Modular gap |
|---:|---:|---:|---:|---:|
| 0.25 | 0.05082 | 0.44120 | 0.14256 | 3.40072 |
| 1 | 0.07937 | 1.20889 | 0.06141 | 4.48132 |
| 4 | 0.10471 | 1.21136 | 0.01189 | 6.43701 |

At large g the orientation approaches a pure X state. The modular gap grows even as the lowest Hamiltonian gap stabilises. These two gaps concern different observables and cannot supply an automatic clock calibration.

## F. What remains for α

Symmetry allows a continuous family of θ, g and r. The common nonzero-momentum level is evidence of mixing in this model. No field identification, universal speed or dimensionless electromagnetic coupling follows. The next useful test is to increase the spatial extent at fixed microscopic parameters and track the same symmetry-resolved spectral weights against momentum. For static sources, compare the connected interaction with the lattice Green function on the same geometry and boundary conditions before attempting a continuum coefficient.

## Reproduction

Run from the repository root with NumPy, SciPy and Matplotlib. The finite cube is the most memory-intensive step. The scripts reuse the Phase 270 basis.

~~~powershell
$env:OPENBLAS_NUM_THREADS=1
python -B scripts/phase271square.py
python -B scripts/phase271cube.py
python -B scripts/phase271finite.py
python -B scripts/phase271ladder.py
python -B scripts/phase271check.py
~~~

In cube.csv, g = −1 denotes the rapid-flip limit, step 0 denotes the quadratic coefficient, and positive steps give θ in units of π/4. In finite.csv d = −1 denotes vacuum and 0 denotes a single source. In both tables connected is a placeholder zero outside pair rows. Positive d is graph distance, with Euclidean distance √d. Solver residuals are below 10⁻⁸. They measure numerical convergence, leaving modelling and finite-size uncertainties open.
