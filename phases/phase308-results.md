# Phase 308 | Correlated modular states

[Plan](phase308-plan.md) · [Code](../scripts/phase308.py) · [Data](../data/phase308/) · [Preceding local calculation](phase307-results.md)

**Decision.** Joint correlations can generate propagation under modular flow alone. Even fixing every site state and the entire normal-mode spectrum leaves the response of a fixed winding probe undetermined. The tested local coupling to the winding register can be removed exactly and generates no autonomous static force between windings.

![Modes, impulse and long-distance probe response](../data/phase308/flow.png)

## A. Correlations at fixed site state

Extend each Phase 307 register by two canonical scalar oscillators in lattice units with $\hbar=1$. These are additional microscopic degrees of freedom. Use zero means, zero symmetrised position-momentum covariance and momentum covariance $P=2I$. Specify the position covariance in its two principal channels by

$$
\lambda(k)=4\sum_{j=1}^3\sin^2(k_j/2),\quad
d=m^2+\lambda(1+h\lambda),\qquad Q(k)=1/(Wd),\quad W=\langle 1/d\rangle_k .
$$

Use $(m,h)=(0,0),(1,0)$ and vary the first channel to $(0,0.1)$ or replace it by the second. On antiperiodic cubes of side 32, 64 and 128 the zero mode is absent. Each site has position covariance I exactly. Rotating both fields and momenta by an angle $\beta$ between channels preserves this marginal. For all cases the minimum symplectic eigenvalue exceeds 0.63, above the required 1/2. For bulk propagation and pole tests we continue the symbols away from the finite grid using the side-128 W. The small-k tests are evaluations of that continuation, not additional resolved modes of the cube.

Include the fully responsive Phase 307 registers with $q=0.5$, $X_i=\Gamma_{U_i}$ repeated in both blocks. Form the state

$$
\rho=D\left[\bigotimes_i (I+qX_i)/8\otimes\rho_G\right]D^\dagger,\qquad
D=\prod_i\exp(igX_i x_{i1}).
$$

This correlates the register eigenvalue with the first oscillator momentum. The same on-site unitary acts on identical local marginals in every comparison at fixed g and texture. The undressed register orientations may describe a winding. No nearest-neighbour term is added to the evolution after specifying the state. The spatial precision d is nonetheless an input.

## B. Full generator

In principal coordinates let $\nu=\sqrt{QP}$. A canonical rescaling to equal variances gives the thermal oscillator relation $\nu=\frac12\coth(\omega/2)$. Inverting gives

$$
\omega=2\operatorname{atanh}(1/(2\nu)),\quad T=\omega\sqrt{Q/P},\quad V=\omega\sqrt{P/Q}.
$$

Up to a scalar the generator is

$$
K=D\left[-\operatorname{atanh}(q)\sum_i X_i+
\tfrac12(p^T T p+x^T V x)\right]D^\dagger .
$$

Rotate the kernels back into the fixed field basis before applying D. Conjugation replaces $p_{i1}$ by $p_{i1}-gX_i$. Each $X_i$ commutes with K and every x commutes with D. The position response therefore equals its undressed value. An explicit two-site affine evolution checked four sign configurations at $g=0,0.3,1$. Completing the square cancels any apparent static energy from the shift. Even a correlated register need not source a long-range field.

## C. Propagation

The stationary reference state supports a nontrivial response to an impulse. The position response to a momentum kick at time zero is $T\sin(\omega\tau)/\omega$. Its time derivative gives the velocity plot. A 4096-site Fourier calculation of the plane-uniform impulse locates the velocity peak at sites 20, 41 and 83 at times 60, 120 and 240. The zero-wave-number response uses the continuous limit. A separate 64-site matrix exponential verifies the mode evolution including the inhomogeneous case below within $10^{-9}$.

## D. Does a cone emerge?

For the gapless channel the low-k speed is $c_*=\sqrt{W/P}$. It follows from the assumed infrared precision. No boost symmetry was specified. The two kernels give the following speeds in sites per modular time.

| Side | Original | Modified |
|---:|---:|---:|
| 32 | 0.352407 | 0.303581 |
| 64 | 0.353947 | 0.305368 |
| 128 | 0.354714 | 0.306257 |

The difference persists because $1/\lambda-1/[\lambda(1+h\lambda)]=h/(1+h\lambda)>0$ almost everywhere. The original axial maximum sampled group speed is 0.354714. At time 240 the maximum absolute velocity from site 94 to the half-ring is $4.45\times10^{-5}$ against a peak of 0.06674. These are dispersive tails. More decisively, T is a non-polynomial function of the lattice Laplacian, so its infinite-chain Fourier coefficients cannot have finite support. The initial velocity already has tails. This is an effective propagation scale without a sharp microscopic light cone.

## E. Temporal warping

Change only the momentum covariance in a plane-uniform slab from 2 to 8. This deliberately changes the local state. With $D_p=\sqrt P$ diagonal, the canonical variables $D_p x,D_p^{-1}p$ have identity momentum covariance and position precision $D_p^{-1} W L D_p^{-1}$ for axial Laplacian L. Diagonalise this matrix and invert the same thermal relation. The stationarity condition $TP=QV$ holds to within $10^{-9}$.

Uniform quadrupling of P halves the low-frequency speed. On a 256-site antiperiodic ring the lowest pair of frequencies multiplied by ring length goes from (1.11436, 1.11436) to (0.55718, 0.55718). With only half the ring slowed the pair splits to (0.59667, 0.87327), within 0.00002 of the 128-site values. The spatial variation has observable spectral effects. This is an imposed clock profile in the state. Gravity and a universal lapse across all harmonics remain unproved.

## F. Massive and massless harmonics

The second channel has a nonzero modular gap 0.294098. Taking two copies of that channel preserves the same one-site data and removes the gapless branch entirely. These labels describe dispersion. The scalar modes have no demonstrated photon polarisation or particle mass assignment.

## G. Winding current and projection

Use the unit stereographic hedgehog $F(r)=2\arctan(1/r)$ of radius one. Its positive degree density from the Phase 282 radial formula is $n(r)=4/[\pi^2(1+r^2)^3]$. A rigid translation gives the conserved continuum current $(n,\mathbf v n)$ evaluated at $\mathbf x-\mathbf v\tau$. Radial quadrature checks unit degree and $\tilde n(k)=(1+|k|)e^{-|k|}$. A finite difference checks continuity at three velocities and three wave numbers. This is a prescribed moving texture.

Probe the first physical coordinate with a unit linear density source $-n x_1$. This extra vertex is distinct from D. For axial motion the forced solution samples $T/[\omega^2-(kv)^2]$ away from resonance. At k = 0.01 and v = 0.2 the gapless response is 1.46608 times its static value. No claim is made for a full vector-current response.

In the static test invert the rotated two-channel V directly. With $e_1$ fixed,

$$
R=\lim_{k\to0}\lambda |\tilde n|^2 e_1^T V^{-1}e_1
=\cos^2(\beta)/W .
$$

The result follows since $V\sim W\lambda$ in the first principal channel and stays finite in the second. At k = 0.001 the aligned normalised residue differs from unity by $1.0103\times10^{-6}$, just beyond an initial $10^{-6}$ check. The finite form factor and kernel account for this difference. The code checks the full finite expression at every k and the original tolerance at k = 0.0001, where all absolute fraction errors are below $1.5\times10^{-8}$.

## H. What can be calculated about alpha?

The three-dimensional inverse Laplacian gives a static interaction **magnitude** $R/(4\pi r)$ for the unit probe at long distance. Over $r/c_*$ its phase magnitude is $R/(4\pi c_*)$. No measured electromagnetic constant entered.

| Correlation axis | Fraction WR | Conditional phase |
|---:|---:|---:|
| 0° | 1 | 0.891505 |
| 30° | 0.75 | 0.668629 |
| 45° | 0.50 | 0.445753 |
| 60° | 0.25 | 0.222876 |
| 90° | 0 | 0 |

All rows share the same local reduced states, entropy, dispersion and gap. The source distinguishes a physical axis, so rotating the correlations alone is measurable. Rotating the probe too would just relabel fields. The input angle has taken the place of Phase 282's free overlap. A source strength b would multiply the phase by $b^2$. A scalar exchange also lacks the electromagnetic sign structure. **No physical alpha is selected.** The minimal dressed state by itself gives zero static interaction, while the independent probe yields a continuous family.

**Next discriminator.** Require the winding to generate a flux constraint in the microscopic state itself. Test whether unit winding fixes the flux and the energy per unit flux independently, keeping the allowed field normalisation explicit.

## Reproduction

Run `python -B scripts/phase308.py` from the repository root with NumPy, SciPy and Matplotlib. The script regenerates the six CSV tables and figure with assertions enabled.
