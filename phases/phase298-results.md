# Phase 298 | Does an extended wave guide its core?

[Plan](phase298-plan.md) · [Original projection](../data/phase298/projection.csv) · [Equilibrium-profile projection](../data/phase298/relaxed.csv) · [Trajectories](../data/phase298/trajectories.csv) · [Driven test](../data/phase298/driven.csv)

**Result.** The continuous field gives a calculable interaction and second-order equations for two collective coordinates. An imposed electromagnetic standing wave moves the cores through their degree current. Their velocities still depend on independent initial momenta. For two opposite translation branches the unforced ensemble has zero fringe contrast, while the coherent amplitude prescription gives unit contrast at equal weights. Neither pilot guidance nor quantum probabilities follow from this reduction.

![Collective motion, propagation and guidance test](../data/phase298/guidance.png)

**Scope.** The main calculation projects the flat [Phase 282 action](phase282-results.md) onto an axial family. It retains the static vector response and the leading conservative slow-current correction. The warped Maxwell propagation test uses the separate Phase 296 spherical equilibrium. The driven test uses a prescribed flat-space wave. No single calculation here evolves the full nonlinear metric, two cores and their radiation together. All quantities are in repository model units.

## A. Recover position from the winding field

Translate the [Phase 297](phase297-results.md) product along z by C. The two constituent centres lie at $C\mp d/2$. For the winding density q let $p(d)=-\int zq\,d^3x$. The configuration has zero total winding and its centred density is odd under axial reflection after angular integration. Thus

$$C=-\frac{\int z^2q\,d^3x}{2p},\qquad d=p^{-1}(p_{\rm measured}).$$

The sampled derivative of p is positive over separations 3 to 10 for both profiles. At $d=8$ the original profile gives 7.99371 and the equilibrium-profile pair gives 7.99986. [Moment inversion](../data/phase298/moments.csv) at C = 1.25 recovers the tested separations 4, 6, 8 to better than $10^{-5}$. This chart assumes the profile family and a known axis. It becomes singular at zero dipole.

For the field $U=ab^{-1}$, multiply a variation by $a^{-1}$ on the left and b on the right. This preserves its inner product and gives the three-component tangent $a^{-1}\delta a-b^{-1}\delta b$. Spatial tangents are differences of the two single-core tangents. The separation tangent is half the sum of their axial derivatives. The centre tangent is minus the total axial derivative. The code checks this construction against direct finite differences of the original quaternion product.

## B. Kinetic and interaction terms

Use $f=1/(4\pi)$, $s=0.2375$ and inverse vector operators $G_i=(-\nabla^2+\mu_i^2)^{-1}$ with masses 0,1 and squared couplings $c_i^2=s,1-s$. With $Q=(C,d)$ write $\mathbf J=\sum_a\dot Q^a\mathbf j_a$. The density is minus the determinant of the three spatial tangents divided by $2\pi^2$. Replace each spatial tangent in turn by minus the collective tangent to obtain the corresponding current component. Translation gives $\mathbf j_C=q\hat z$.

Through the leading conservative order in slow motion the projected Lagrangian is $L=\dot Q^TM\dot Q/2-U$, with

$$U=\frac{f^2}{2}\int|\nabla U_{\rm field}|^2+\frac12\sum_i c_i^2\langle q,G_iq\rangle,$$

$$M_{ab}=f^2\langle\partial_a U_{\rm field},\partial_b U_{\rm field}\rangle+\sum_i c_i^2\left[\langle\mathbf j_a,G_i\mathbf j_b\rangle-\langle G_i\partial_aq,G_i\partial_bq\rangle\right].$$

The negative term follows by expanding the conservative wave inverse $(G_i^{-1}+\partial_t^2)^{-1}$ and integrating by parts in time. Current conservation removes the longitudinal source divergence. This is a near-zone approximation. The massless expansion is not uniform at arbitrary distances or frequencies. Retardation and dissipative radiation are omitted.

The solver projects axial scalar and longitudinal Cartesian components onto m = 0 and transverse components onto the real m = 1 pair. It solves radial boundary problems for each multipole of both vectors. The inner variable is radius times potential. The exterior includes the Coulomb tail correction to the squared inverse term. The relative inertia at zero total momentum is $M_{dd}-M_{Cd}^2/M_{CC}$. The mixed entry vanishes to numerical precision here.

### Size check and corrected profiles

Uniform dilation scales the sigma energy linearly and Coulomb energy inversely. Differentiating the Yukawa kernel adds $-(1-s)\|G_1q\|^2$ to the negative vector energy. Subtract $dU'(d)$ from this dilation derivative to change size at fixed separation. Divide by the pair energy to obtain the signed size residual. A positive residual favours contraction.

| At d = 8, production grids | Phase 297 profile | Phase 282 isolated profiles |
|---|---:|---:|
| Pair energy | 0.460736 | 0.324605 |
| Centre inertia | 0.340757 | 0.322133 |
| Relative inertia | 0.089115 | 0.082964 |
| Fixed-separation size residual | +74.66% | −0.0229% |

The large first residual motivated the second family. Each constituent uses the isolated flat equilibrium with [mass 0.163493 and half-winding radius 0.35513](../data/phase298/isolated.csv). Their product still has a residual force and can deform. A small size derivative does not prove full shape stability. The original profiles serve as a sensitivity control.

## C. Temporal warping and phase

On the isolated spherical background set $dx=dr/(AN)$ and $\nu=A\sqrt N$. Propagate the transverse Maxwell basis from the stable ring at 0.483122 to radius 8 using

$$u_{xx}+(\omega^2-6\nu^2/r^2)u=0,\qquad u(0)=1,\quad u_x(0)=i\sqrt{\omega^2-V(0)}.$$

This initial-value test defines two conjugate basis waves. At frequency 2 the proper frequency drops from 5.635 to 2.078. Optical distance is 10.402 and the unwrapped spatial phase advances 17.282 radians. At frequency 4 it advances 40.176 radians. The angular potential matters. A simple change of clock units cancels in $\omega_{\rm local}d\tau=\omega dt$ for a fixed observer. [Wave samples](../data/phase298/waves.csv) include superpositions $u+a u^*$ and their conserved radial current.

The trajectory solver integrates the mechanical action $\int Ldt$. Interpreting this as a phase by dividing by Planck's reduced constant is an additional physical identification. Neither the local lapse nor the Maxwell wave equation fixes the conversion for the collective coordinate. In particular these calculations do not identify metric time with modular time.

## D. Guidance test

For a single Hamilton–Jacobi branch, $P_C=\partial_C S$ and $\dot C=P_C/M_{CC}$ by the projected equations. This is an identity along the branch. For opposite total momenta the relative dynamics and actions agree by symmetry. A formal coherent wave can therefore be written, suppressing the common phase, as

$$\psi=e^{iPC}+a e^{-iPC},\qquad
v_{\rm phase}=\frac{P}{M_{CC}}\frac{1-a^2}{1+a^2+2a\cos(2PC)}.$$

Here the phase unit is set to one for the comparison. With equal amplitudes the proposed velocity vanishes away from nodes. The two actual translation solutions still have velocities ±0.040206 at time 30. The same configuration admits both momenta. The projected equations give no constraint tying them to the summed phase. This tests the sufficiency of this truncation, not every possible nonlinear pilot-wave theory.

### Direct wave–current intervention

As a further test after the unforced runs, retain a prescribed transverse magnetic mode with physical cylindrical components

$$A_z=\epsilon J_0(k_\perp\rho)\cos(k_z z+\phi)\cos(\omega t),\quad
A_\rho=\epsilon(k_z/k_\perp)J_1(k_\perp\rho)\sin(k_z z+\phi)\cos(\omega t).$$

Here $k_z=0.3$, $k_\perp=0.4$, $\omega=0.5$. The field is divergence-free. It is an ideal external standing wave, with no finite total beam energy assumed. Compute $a_i=\sqrt{s}\int\mathbf j_i\cdot\mathbf A$ and add $a_i\dot Q^i$ to L. The resulting force is $(\partial_i a_j-\partial_j a_i)\dot Q^j-\partial_t a_i$. [Overlap integrals](../data/phase298/overlap.csv) and [30 driven runs](../data/phase298/driven.csv) use two resolutions.

Starting at rest at $d=8$, amplitude 0.001 and phase $\pi/2$ produce a centre displacement of 0.080823 by time 30. Halving amplitude gives 0.040410. At zero phase symmetry keeps the centre fixed but changes separation from the free 6.1790 to 6.1079. With the same $\pi/2$ wave and initial centre velocities −0.04 and +0.04, final velocities are −0.03571 and +0.04468. The wave exerts a phase-sensitive force. It does not impose a unique velocity. It is externally supplied, so this test does not demonstrate self-guidance.

## E. Two-centre evolution and the held-path comparison

Conserve centre momentum P and evolve d with relative momentum p. With $A=M_{CC}$ and $M=M_{dd}$,

$$\dot C=P/A,\quad\dot d=p/M,\quad\dot p=(A'\dot C^2+M'\dot d^2)/2-U'.$$

Twenty [unforced trajectories](../data/phase298/motion.csv) use two shapes, two grids and five initial velocities. Released at rest, the equilibrium-profile pair moves from separation 8 to 6.17898 in 30 units. The coarser grid gives 6.18019. Holding the pair at fixed separation over the 10,000 units of Phase 297 would need external support.

For the [held comparison](../data/phase298/held.csv), evaluate $U(\sqrt{d^2+4})-U(d)$ on the finest sampled grids. Rotate the axial pair and its internal orientation together when comparing lengths. This is a central interaction control. A fixed-laboratory internal orientation could add angular energy.

| d | Point vector estimate | Extended equilibrium pair including sigma gradient |
|---:|---:|---:|
| 4 | 0.00062168 | 0.00069215 |
| 6 | 0.00016952 | 0.00017923 |
| 8 | 0.00007115 | 0.00007347 |

At d = 8 the extended result exceeds the point estimate by 3.26%. In the Phase 297 action units this would shift 0.7115 to 0.7347 for the vector-plus-texture contribution over the held interval. The original texture gives 0.8748. These are flat-space calculations. Adding the earlier gravitational result directly would mix different masses, profiles and background assumptions.

## F. Does the ensemble interfere?

Transport a uniform set of 512 centres per branch on a periodic interval of one formal fringe. Each branch translates by its computed displacement. Use fixed branch weights 1 and $a^2$ with no phase-dependent position weights. The [comparison](../data/phase298/comparison.csv) and [fringe samples](../data/phase298/fringes.csv) show

| Amplitude ratio | Classical centre contrast | Coherent intensity contrast |
|---:|---:|---:|
| 0 | 0 | 0 |
| 0.5 | 0 | 0.800 |
| 1 | 0 | 1.000 |

Uniform density is preserved exactly by translation. The coherent curve is a reference calculated by squaring the sum of amplitudes. The independent curved-space Maxwell test exhibits ordinary wave interference. It is not the wave driving this unforced ensemble. A coupled slit experiment or derivation of the Born distribution remains open.

## G. Bell and the missing ingredient

For independent settings and setting-independent shared histories, any deterministic local detector response gives $A_0(B_0+B_1)+A_1(B_0-B_1)=\pm2$. The [16 response tables](../data/phase298/classical.csv) exhaust the binary possibilities. Local stochastic kernels can be included by averaging over extra shared or local random variables. Warp histories and common classical phases can be part of the shared data. They cannot change this bound under the same conditions.

The Phase 297 quantum result uses coherent evolution over both cores' path alternatives and joint quantum probabilities. The projected interaction energy here does not provide that amplitude calculus or an outcome rule. With independent settings retained, a successful completion must explain failure of Bell factorisation while keeping local setting marginals independent of the remote choice. The tables are a bound, not a new experimental or simulated Bell violation.

## H. Checks and limitations

- Over separations 3–10, all sampled relative inertias are positive. Net winding is below $4.2\times10^{-17}$ in magnitude by symmetry. The integrated dipole-current check differs by at most $1.86\times10^{-5}$. Independent [pointwise continuity checks](../data/phase298/continuity.csv) at 200 points converge to relative errors below $5\times10^{-7}$.
- Production grids use radial spacing 0.025 and angular degree 80 for the original profile, 0.02 and degree 152 for the equilibrium profiles. Selected held points use 0.0125 with degrees 100 and 200 respectively. The equilibrium held difference at d = 8 changes by 0.011% between the last two grids. These checks do not bound truncation of the collective coordinates.
- In the free solver centre momentum is conserved by construction. Relative energy drift stays below $3.7\times10^{-12}$. The largest constituent speed is 0.170 in units of c. The external-field mechanical energy change matches the integrated work to within $1.7\times10^{-13}$ in absolute model units. External sources can exchange momentum with the pair.
- The near-zone Green functions are instantaneous approximations. Subluminal collective speeds do not establish causal propagation. A full retarded field and detector calculation is needed for a physical no-signalling test. The local detector class has no signalling by assumption.
- The field family has net winding zero. Its separate lobes are not individually protected against annihilation. No extrapolation to a collision or an isolated unit-charge particle was used.

**Next test.** Retain a dynamical wave amplitude and its conjugate momentum alongside the centre, separation and size. Solve for the retarded field sourced by the moving cores and return its force to the same currents. Test whether initially different core velocities converge at a fixed measured wave phase while tracking the momentum and energy carried away. This directly tests the extra mechanism required by the pilot-wave hypothesis.

## Reproduction

From the repository root with Python, SciPy, NumPy and Matplotlib installed, run

~~~powershell
$env:OPENBLAS_NUM_THREADS=1
python -B scripts/phase298.py
python -B scripts/phase298.py relaxed
python -B scripts/phase298motion.py
python -B scripts/phase298drive.py
python -B scripts/phase298checks.py
~~~
