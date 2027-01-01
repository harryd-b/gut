# Phase 332 | Does the algebra require an indivisible resonance?

[Plan](phase332-plan.md) · [Algebra and geometry](../scripts/phase332.py) · [Gravity solver](../scripts/phase332bridge.py) · [Tables](../data/phase332/) · [Phase 331](phase331-results.md)

**[interpretation] Irreducibility does not impose the single-harmonic condition. A smooth alternative can retain integer total charge and a positive separation cost even when harmonics mix.** The alternative assumes an eleven-factor target and a particular charge readout. Neither the algebra nor threefold symmetry selects one-third charge.

## A. Recover the observable algebra

[proved] The four complex Clifford generators of [307](phase307-results.md) span $M_4(\mathbb C)$ under sums and products. The calculation checks rank 16 for the ordered subset products, including identity. With two identical active copies and only the repeated generators, the copy index is a multiplicity. We work on one irreducible copy. This restriction does not produce a new dynamical law.

On $\mathbb C^{12}\otimes\mathbb C^4$ include the twelve site projectors, the graph adjacency and common Clifford generators. Sandwiching adjacency between projectors gives matrix units on the edges. Products along paths give every site matrix unit because the graph is connected. Thus these observables generate $M_{48}(\mathbb C)$, with scalar commutant. This is a chosen direct-sum site representation. It differs from a tensor product of twelve independent quantum systems.

## B. A physical state with mixed harmonics

[proved] Let σ be a balanced eigenvalue-eight sign vector from 329, $F_i=a+0.23\sigma_i$, $U_i=(\cos F_i,\sin F_i,0,0)$. For graph adjacency A choose

$$
\rho=\frac{1}{48}\left[\bigoplus_i(I_4+0.5\Gamma_{U_i})+t A\otimes I_4\right].
$$

Its trace is one. The least eigenvalue is bounded below by $(0.5-6|t|)/48$, positive for the tested $t=0,0.025$. Conditioning on a site recovers the original local state exactly. The component $\sin F_i$ contains both the constant and σ harmonics. At $a=0.35,t=0.025$ the [squared projection norms](../data/phase332/algebra.csv) are 1.33761 and 0.55035. These are squared amplitudes, not probabilities.

## C. Irreducibility and modular flow

[proved] The state is stationary under $K=-\log\rho$. The sampled norm of the off-site block of $e^{0.7iK}$ acting on the first site projector is 0.12054 in the preceding example. It vanishes when t is zero. The same irreducible observable representation accommodates both preparations. Irreducibility concerns invariant subspaces of the entire algebra. It imposes neither a pure state nor support in a single eigenspace of L. The example disproves that inference without excluding more restrictive microscopic dynamics.

## D. Replace the singular target by a smooth model

[interpretation] The eleven copies of $S^3$ in 331 share two points. An ordinary local smoothing that keeps dimension three cannot simply preserve all eleven independent three-dimensional degree labels in a connected closed oriented three-manifold with one top-dimensional fundamental class. We instead test a higher-dimensional completion. This changes the configuration space.

[proved] Let $S_{ia}$ be the twelve by eleven sign matrix of 329 with the common column first. Take eleven unit quaternions $X_a$ with a product round metric and vacuum identity. Define site readouts in a fixed order,

$$
U_i=\prod_{a=0}^{10} X_a^{S_{ia}} .
$$

The domain $(S^3)^{11}$ is smooth, including the vacuum, and its tangent space is 33-dimensional. Varying just one factor reproduces its original sign pattern, since inversion fixes the scalar and negates the three-vector. The second pole of each former sheet is now a different domain point. There is no singular meeting of branches. The chosen order matters for local mixed fields. The derivative of the readout at the vacuum is $S\otimes I_3$, of rank 21. Using the readouts alone for kinetic energy would leave twelve null directions. We assume positive product stiffness for every factor.

For based spatial maps, multiplication adds degrees and inversion negates them. One direct proof uses the volume identity below and integrates the exact term away. Thus $B_i=\sum_a S_{ia}n_a$, and $Q=\sum_i B_i/12=n_0$. All ten relative factors are neutral in total. The integer charge is encoded in the winding matrix. It was not derived from the matrix algebra in A. The seven-dimensional column span and its integer dependencies persist. The construction reproduces the single-factor kinematics. It does not show that the old neutral solutions remain stationary under variations of every new field.

## E. Separation bound on the smooth target

[proved] For the direct current $J_0=X_0^*\Omega$, the [331 area argument](phase331-results.md) applies to that factor. Here $\Omega$ is normalised volume on the unit three-sphere. Let q denote the integrated charge on one side of a plane and δ its distance to the nearest integer. The transverse energy per unit length is at least $4\pi f^2\delta$. Extra positive kinetic terms cannot decrease it.

For the microscopic mean current $J=\sum U_i^*\Omega/12$, the local density can differ. The [local Jacobian tests](../data/phase332/density.csv) check agreement for individual factors and disagreement on mixed derivatives. The difference is an exact derivative with a controlled boundary term. Choose the orientation with $\Omega=\mathrm{tr}(g^{-1}dg)^3/(24\pi^2)$ where the trace is taken after the wedge cube. Writing $a=g^{-1}dg$, $b=dh\,h^{-1}$ gives $da=-a^2$, $db=b^2$. Expanding the cube for gh gives

$$
\Omega(gh)=\Omega(g)+\Omega(h)-d\,\mathrm{tr}(a\wedge b)/(8\pi^2).
$$

On a plane put $d_a=|D_\perp X_a|$ and $T=\int\sum_a d_a^2\,d^2x$. Quaternion multiplication and inversion preserve tangent norms for each argument separately. Using the two-dimensional defining trace, the absolute value of each boundary two-form is bounded by the product of the two derivative norms divided by $4\pi^2$. Iterating and averaging bounds the integrated correction by

$$
\frac1{4\pi^2}\int\sum_{a<b}d_a d_b\,d^2x\ \le\ \frac{10}{8\pi^2}T .
$$

The direct plane charge differs from an integer by at most $T/(8\pi)$ from the 331 area estimate. With product gradient energy $f^2T/2$, the mean current therefore obeys

$$
E_{\rm grad}\ \ge\ \frac{4\pi f^2}{1+10/\pi}\int\mathrm{dist}(q(z),\mathbb Z)\,dz .
$$

The bound holds for smooth localised maps with the stated metric and vanishing boundary contributions at spatial infinity. At $f=1/(4\pi)$ the [one-third coefficients](../data/phase332/bounds.csv) are 0.026526 for the direct current and about 0.00634 for the mean. These are lower bounds, not measured string tensions. The mean estimate is conservative. Any positively weighted average of different product orders satisfies the same estimate, permitting explicit symmetrisation if required.

## F. Does order three force thirds?

[proved] A [graph automorphism](../data/phase332/thirds.csv) has four three-cycles, (0 3 4), (1 7 6), (2 11 10), (5 8 9). It preserves adjacency, fixes the common column and permutes the balanced columns up to signs. The common-factor bridge is invariant under this site permutation for every split. It also transforms equivariantly under a spatial third-turn about the bridge and a corresponding target rotation. Its density is invariant for all azimuths. The cap integral $(\theta-\sin(2\theta)/2)/\pi$ varies continuously. Quarter, third, half and $\sqrt2/4$ pass the identical symmetry test. Three equal regions that exhaust one unit must each have one third. Their existence, equality and isolation do not follow from the permutation.

## G. Gravitating separation initial data

![Mass versus proper axial length and the effect of spatial warping](../data/phase332/gravity.png)

[interpretation] This is a self-consistent solution of gravitational constraints for a prescribed common-factor bridge. It does not solve for an equilibrium bridge. We use the [331 transverse map](phase331-results.md) at unit coordinate radius, two half-cosine transitions of coordinate width one, plateau length D, vanishing field velocities and magnetic field, zero extrinsic curvature and $\gamma_{ij}=\psi^4\delta_{ij}$. The momentum constraint is then satisfied. Only the common vector is sourced. Take $G=4\pi\kappa$ in the repo units. Solve flat conformal Gauss law $-\Delta\phi=g\rho_{\rm degree}$ and put

$$
A=f^2|\partial U|^2/2,\qquad B=|\partial\phi|^2/2,\qquad
\rho_{\rm proper}=A\psi^{-4}+B\psi^{-8}.
$$

The physical contravariant electric field is $-\psi^{-6}\nabla\phi$. With lapse N, $u=N\psi$, the Hamiltonian and maximal-slicing equations become

$$
-\Delta\psi=2\pi G(A\psi+B\psi^{-3}),\qquad
-\Delta u=2\pi G(A-3B\psi^{-4})u.
$$

Both tend to one at infinity. The opposite signs in the lapse equation use spatial stress traces $-\rho_{\rm grad}$ and $+\rho_{\rm electric}$. The lapse is a slicing choice. Its value alone is not an invariant gravitational redshift for a stationary observer in this evolving configuration.

[proved] In this conformally flat regular class $\psi\ge1$ by the positive Green kernel. The asymptotic mass $M=\int(A\psi+B\psi^{-3})d^3x$ therefore dominates the flat coordinate-gradient integral. The separation bound applies to M in these asymptotically normalised coordinates. A uniform bound in proper length would additionally require control of metric stretching as D increases. No such all-length estimate is inferred from this scan.

[interpretation] [Numerical results](../data/phase332/gravity.csv) at $\kappa=0.05$, unit common coupling and one-third split follow. The reported length is along the axis between plateau boundaries. The mass includes both end regions.

| Coordinate D | Proper axial length | Estimated mass at infinity | Minimum lapse |
|---:|---:|---:|---:|
| 0 | 0.000 | 0.22318 | 0.89795 |
| 1 | 1.310 | 0.31633 | 0.91936 |
| 2 | 2.697 | 0.42053 | 0.92618 |
| 4 | 5.642 | 0.63977 | 0.93262 |
| 8 | 12.003 | 1.09916 | 0.93863 |

All three gravity strengths show increasing mass over the sampled lengths. Holding coordinate geometry fixed changes proper geometry as gravity varies. Avoid attributing the entire mass change to time dilation.

The axisymmetric finite-volume solve uses exact annular and axial cell charge integrals, stretched exterior cells and monopole boundary data. The difference between $\int g\rho_{\rm degree}\phi/2$ and interior electric gradient energy estimates the missing exterior contribution, approximating $\psi,u$ there by one. This correction includes discretisation error. We compared 12, 24 and 36 cells per unit length and outer boundaries 32 and 64. At resolution 24 the boundary change altered masses by at most 0.000014. The last resolution change at boundary 64 altered masses by at most 0.000493 and axial lengths by 0.00187. The [analytic Poisson reference](../data/phase332/reference.csv) $1/\sqrt{1+r^2}$ has maximum absolute error 0.000692 or less on the finest grid. These are checks of numerical sensitivity, not rigorous error bars or a check for trapped surfaces.

## H. The electromagnetic coupling

[interpretation] At D=4 and $\kappa=0.05$, varying only the common vertex gives the [following controls](../data/phase332/couplings.csv).

| g | $g^2/(4\pi)$ | Estimated mass | Minimum lapse |
|---:|---:|---:|---:|
| 0.5 | 0.01989 | 0.59858 | 0.98188 |
| 1 | 0.07958 | 0.63977 | 0.93262 |
| 1.5 | 0.17905 | 0.70501 | 0.86410 |

The same representation and integer degree rule permit all three. No experimental alpha was used or predicted.

[conjecture] Next test whether the four readout-invisible winding combinations can lower energy or destabilise a nominal neutral core. Fix the full product action and compare linearised normal forces for the direct current and the order-averaged site current. A smooth configuration space with the right global periods is only a kinematic starting point.

Run **python -B scripts/phase332.py** from the repository root with NumPy, SciPy, Matplotlib and the archived graph signs.
