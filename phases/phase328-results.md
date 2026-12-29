# Phase 328 | Can the particle be the resonance?

[Plan](phase328-plan.md) · [Code](../scripts/phase328.py) · [Tables](../data/phase328/) · [Earlier obstruction](phase327-results.md)

**[interpretation] The Phase 327 energy penalty depends strongly on the regulator. Making its axis follow the texture removes the uniform penalty and, at the baseline coefficients, mathematically forbids the extra occupation.** A separate continuum theory without elementary fermions supports both charged and neutral classical cores. Their couplings and the rule for quantising rotations remain additional assumptions.

![Fixed-axis energy decomposition and the masses of independent continuum solutions](../data/phase328/comparison.png)

## A. How much does selecting a vacuum axis cost?

[proved] Write $X(x)=U_a(x)G_a$ with $X^2=1$, $K=\sum_i T_i\sin k_i$ and $W=\sum_i(1-\cos k_i)$ in the notation of [326](phase326-results.md). The reference operator is $H_f=K-X-WG_0$. Holding a uniform target orientation fixed gives energies $\pm E_u$ with multiplicity four,

$$
E_u^2=\sum_i\sin^2 k_i+1+W^2+2Wu_0.
$$

Define the uniform contribution as the sum over sites of $4\langle E_{u_0=1}-E_u\rangle$, averaging over the same periodic momenta. It vanishes for vacuum. Its tangent at vacuum gives the lower bound of 327. The remainder is the actual filled energy difference minus this local expression. The decomposition is exact by definition. It does not uniquely separate physical energy from artefacts. Removing the local term from the Hamiltonian's energy functional would add an orientation-dependent counterterm.

[interpretation] At d=0.55 and radius half the box side, the [lattice calculation](../data/phase328/regulators.csv) gives the following costs with the vacuum sea subtracted and the classical sigma energy excluded.

| Side | Fixed-axis sea | Uniform contribution | Remainder | Aligned sea |
|---|---:|---:|---:|---:|
| 5 | 176.372 | 171.426 | 4.945 | 13.834 |
| 6 | 306.182 | 299.935 | 6.247 | 18.543 |
| 7 | 483.027 | 475.120 | 7.907 | 22.848 |

The uniform contribution is 98.36% on side seven. The aligned calculation changes gradient response as well. Its energy cannot be obtained by simply retaining the remainder.

## B. A symmetry test with exactly matched vacuum dispersion

[proved] Replace the fixed Wilson axis by the Hermitian operator

$$
H_a=vK-bX-\tfrac{w}{2}\{W,X\}.
$$

With unit coefficients this agrees with the full fixed-axis vacuum operator. Global proper target rotations commute with the kinetic matrices in their spin representation and conjugate X. Every uniform orientation therefore has identical spectrum. The no-Wilson control keeps this symmetry but changes vacuum dispersion. A further control transports the entire vacuum operator by the site unitary $S=P_++XG_0P_-$ where $P_\pm=(1\pm G_*)/2$ and $G_*=G_0G_1G_2G_3$. It satisfies $SG_0S^\dagger=X$ and is isospectral by construction. The script checks covariance and the transported spectrum directly. Local mass orientation does not specify how neighbouring frames interact.

**[proved] There is a gap for every unit texture at the aligned baseline.** For a normalised vector $\psi$ let $t$ be the average of the expectations of W in $\psi$ and $X\psi$. The lattice identity $K^2\le2W$ bounds $|\langle X\psi,K\psi\rangle|$ by the smaller of the two square-root bounds, hence by $\sqrt{2t}$. For $w>0$,

$$
\|H_a\psi\|\ge\operatorname{Re}\langle-X\psi,H_a\psi\rangle
\ge b+wt-|v|\sqrt{2t}\ge b-v^2/(2w).
$$

At $b=v=w=1$ the floor is 1/2. Scale both hopping coefficients by the same factor from one down to zero. The floor only increases and the endpoint $-X$ has exactly four occupied levels per site. Thus no net occupation change is possible for any texture on this branch, even on a large lattice. The theorem concerns the stated lattice operator without external fields.

[interpretation] All nine aligned profiles had zero excess. [Random maps](../data/phase328/gap.csv) test the inequality off the radial family. Beyond its sufficient range the [velocity scan](../data/phase328/velocity.csv) finds excess +2, −1 and −1 on sides 5, 6 and 7 at v=4. Symmetry alone does not enforce the baseline outcome. The no-Wilson control also has finite-size effects, including −2 for two odd-box profiles.

## C. Does a full turn give a fermionic sign?

[proved] Rotate the target 1–2 plane by $R(\theta)=\exp(-i\theta J)$, $J=iG_1G_2/2$. This conjugates both Hamiltonians and $R(2\pi)=-1$. For the determinant of m occupied orbitals with projector P, the closed-path geometric phase in this transported frame is $(-1)^m\exp(2\pi i\,\mathrm{Tr}(PJ))$. The endpoint supplies the first factor and the integrated connection the second. This loop rotates the internal texture. It does not implement a particle exchange.

[interpretation] On side five the [turn test](../data/phase328/turn.csv) found the generator trace below $10^{-9}$ in magnitude. Vacuum and the linear profile give +1. The wide fixed-axis core gives −1 with 501 occupied orbitals. The wide aligned core gives +1 with 500. The sign follows the extra fermion in these tests. The fermion Hilbert space was supplied from the start.

For the continuum maps below, the [319 rotation rule](phase319-results.md) permits a choice of odd winding sign for each factor. Choosing both odd gives $(-1)^{B_c+B_n}$. Choosing trivial signs is also possible at the classical level. No automatic half-spin assignment, exchange law or chiral spectrum follows here.

## D. A continuum model without independent elementary fermions

[interpretation] Introduce two independent unit maps $U_c,U_n$ with equal sigma stiffness and the same gravitational field. Use their normalised degree currents $J_c,J_n$ and the canonical massless and unit-mass vector fields of [282](phase282-results.md). For each fixed share s choose

$$
J_{\rm Maxwell}=\sqrt{s}\,J_c,\qquad
J_{\rm Proca}=\sqrt{1-s}\,J_c+J_n.
$$

No independent fermion field occurs. The two couplings have equal vector norm by design. A charged unit winding with the neutral map constant obeys the old single-map equations at share s. A neutral unit winding with the charged map constant obeys the same equations at share zero. Both are exact single-active-map reductions in the same theory. Comparing s=1/4 and 3/4 changes the theory. This construction adds a second map and assigns its neutrality explicitly. There is no derivation of the continuum action by integrating out the lattice fermions.

[proved] Near a constant spectator, the degree current starts at cubic order in perturbations. Its vector interactions therefore do not modify the quadratic spectator energy, which is the positive sigma gradient and kinetic form on the regular static backgrounds. Both degree labels are separately conserved with the specified boundary conditions. A conversion between them would require further dynamics.

## E. Cost of information deformation

[proved] For the fully active [325](phase325-results.md) encoding at fixed q, $D(\rho_U\Vert\rho_V)=C(1-U\cdot V)$ with $C=q\operatorname{atanh}q$. In the flat unit-spacing convention of 327 the two-point sigma energy equals $D/(16\pi^2 C)$ exactly. For small displacements this gives the round information metric. The conversion factor uses the prescribed stiffness.

[interpretation] For the same five-site-per-axis wide core the [link entropy sums](../data/phase328/information.csv) are 4.30686, 29.17371 and 140.74151 at contrasts 0.2, 0.5 and 0.9. Each converts to 0.672647 sigma energy by that convention. The information cost is known given q. Its physical energy scale is still free.

## F. Gravitational backreaction and rotation

[interpretation] In units $4\pi f=m_V=1$ solve the [Einstein constraints](../scripts/phase282gravity.py) together with the static map and vector equations. The metric is $-A^2N\,dt^2+dr^2/N+r^2d\Omega^2$, with the clock at infinity fixed. Then use the [294 stationary angular equations](phase294-results.md) for the infinitesimal rotation of the active winding. They solve for the frame shift and both magnetic dipoles with feedback on the momentum constraint. The reported inertia is $dJ/d\Omega$ at zero rotation. Equivalently a small imposed J costs $J^2/(2I)$ to leading order. We do not extrapolate this formula to a spin-half state.

At gravity strength 0.10 the central frame rates per unit rotation are 0.13525, 0.12162 and 0.09769 for shares 0, 0.25 and 0.75. The integrated matter and field momentum agrees with the asymptotic value to relative error below $10^{-6}$. The neutral Maxwell dipole vanishes. These are first-order rotational solutions on self-consistent spherical backgrounds. Finite-spin deformation is unresolved.

## G. Stability search

[interpretation] The [solutions](../data/phase328/cores.csv) use two domains, from 0.0001 to 40 and 0.00005 to 80. The constrained [284 Hessian](phase284-results.md) uses 1,000 and 2,400 radial cells and the rotation solve uses twice those counts. The table gives the fine results. Radius encloses half the degree. The clock is the central proper rate relative to infinity.

| Share | Gravity | Mass | Radius | Clock | Lowest radial estimate | Inertia |
|---|---:|---:|---:|---:|---:|---:|
| Neutral | 0.05 | 0.14598 | 0.35654 | 0.81273 | 1.38342 | 0.01241 |
| Neutral | 0.10 | 0.13553 | 0.35876 | 0.62106 | 1.19138 | 0.01259 |
| 0.25 | 0.05 | 0.15431 | 0.36117 | 0.82240 | 1.38224 | 0.01292 |
| 0.25 | 0.10 | 0.14457 | 0.36582 | 0.64539 | 1.22646 | 0.01325 |
| 0.75 | 0.05 | 0.17088 | 0.37064 | 0.84075 | 1.37585 | 0.01400 |
| 0.75 | 0.10 | 0.16239 | 0.37972 | 0.68881 | 1.26807 | 0.01467 |

All six have positive lapse, positive minimum N and positive sampled radial second variations. Mass, radius and clock agree within relative tolerance $10^{-4}$ across domains. The lowest radial estimates and inertias agree within 3%. These are static radial tests with a fixed auxiliary norm, not physical frequencies or proof of nonlinear, nonspherical or quantum stability.

## H. Electromagnetic response and decision

[proved] The long-range unit-winding flux is $\sqrt{s}$ for the charged factor and zero for the neutral one. Thus $\alpha_{\rm model}=s/(4\pi)$ takes 0.019894 and 0.059683 in the two charged controls. Both pass the same screens. Neither selects a physical coupling. The aligned lattice branch also has exactly the reference vacuum response when the same link prescription is used at $X=G_0$, yet lacks its unit excess in a texture. Vacuum response and an assignment of charge to matter are distinct constraints.

[interpretation] Classical self-gravitating cores are possible without a free elementary fermion sector in the stipulated two-map action. The computations leave open whether the same microscopic geometry can select a nontrivial rotation sign and distinct electric currents. The two constructions have different fields and units.

[conjecture] Next test a common geometric origin of the two sectors. Require a symmetry or constraint that distinguishes the massless source direction while preserving equality of the underlying map stiffnesses. An exchange-symmetric pair with an exchange-even photon would give equal couplings, so a successful law must explain which symmetry is broken or how the physical modes are selected.

Run **python -B scripts/phase328.py** from the repository root with NumPy, SciPy and Matplotlib and the archived Phase 327 checks. A single BLAS thread suffices.
