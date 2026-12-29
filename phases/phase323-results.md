# Phase 323 | The spectrum of the vacuum

[Plan](phase323-plan.md) · [Calculation](../scripts/phase323.py) · [Data](../data/phase323/)

**[interpretation] The common rotation of twelve locked fields can carry a unit of charge at arbitrarily low energy.** This result depends on gauging orientation as in [321](phase321-results.md). A model that assigns charge solely to winding has different elementary carriers. An imposed gap can close one loss channel well before the charged core becomes competitive with a free wave.

![Dilute shell energy and the two charge transfer thresholds](../data/phase323/vacuum.png)

## A. Empty vacuum

[proved] Linearise a unit four-component field at its constant pole. The norm removes one direction. The remaining three have ordinary wave kinetic terms. The pullback of the target volume starts with three derivatives of perturbations, and a small field inside one hemisphere contracts to the pole. Thus every such wave packet has degree B zero. In the degree-only prescription of 161/282 its electric charge vanishes too.

[interpretation] These are the propagating quadratic branches for the indicated choices of action, in units with limiting speed one. The list excludes sources, constraints, bound states and any unknown quantum spectrum. The optional fields belong to separate extensions.

| Branch | Physical modes | Squared frequency | Electric charge |
|---|---|---|---|
| Degree-only tangent | Three scalars | $k^2$ | Zero |
| Orientation model | One neutral scalar | $k^2$ | Zero |
| Orientation model | One complex scalar | $k^2+m^2$ | Opposite signs for opposite rotations |
| Supplied Maxwell field | Two transverse | $k^2$ | Zero |
| Dynamical metric in flat vacuum | Two tensor | $k^2$ | Zero |
| Independent massive vector coupled to degree current | Three | $k^2+m_V^2$ | Zero |

The vacuum has $w=u_1+i u_2=0$. Gauging its rotation produces no quadratic photon mass. Coupling a vector to the degree current leaves the tangent Hessian unchanged. The control potential is $f_0^2 m^2 |w|^2/2$ with $f_0=1/(4\pi)$ in the shell and core runs. The baseline uses $m=0$.

## B. What a wave transports

[proved] For $w=a\exp[i(\omega t-\mathbf k\cdot\mathbf x)]$ the leading mechanical charge, energy and momentum densities are respectively $f_0^2a^2\omega$, $f_0^2a^2\omega^2$ and $f_0^2a^2\omega\mathbf k$ on shell. Complex conjugation reverses charge at unchanged energy and momentum. A real polarisation carries no orientation charge. All propagating branches can transport energy and momentum. A charged packet requires a longitudinal electric field through Gauss's law at order $a^2$. This supplies no additional photon polarisation. Identifying the orientation current with an electric source is an input.

## C. Must several harmonics participate?

[proved] For positive difference couplings on the connected twelve-site graph from Phase 235, the quadratic form is a sum of weighted squared differences. Its kernel is precisely the constant vector. The [original spectrum](../data/phase323/graph.csv) has eigenvalues 0, 4, 6, 8 with multiplicities 1, 3, 2, 6. Each complex branch adds its eigenvalue to $k^2+m^2$ at unit stiffness. An equally locked neutral tangent would have the same shifts with zero mass input. Random positive weights and stiffness factors $10^{-4}$ and $10^4$ preserve the common mode. One collective harmonic spans all sites. Neither winding nor relative locking forces a second independent harmonic into this charge carrier.

## D. Interactions at fixed total charge

[proved] Let all $p$ copies follow the same target meridian with angle $\chi=A h(r/R)$, where $h(u)=\sin^4(\pi(u-1))$ on $1<u<2$ and zero elsewhere. Give the common phase normal velocity $-1/\Lambda$ with

$$
\Lambda=\frac{p R^3}{4\pi}\int u^2\sin^2\chi\,du,\qquad
A^2=\frac{4\pi}{p R^3\sqrt{m^2+R^{-2}}\int u^2h^2\,du}.
$$

The resulting initial data have charge $-1$, zero degree, zero angular momentum and zero relative locking cost. Their phase and potential energy is $(1/\Lambda+m^2\Lambda)/2$. The remaining terms are the meridian gradient, $\lambda p f_0^2\int\sin^4\chi\,d^3x/4$ and $\int_0^\infty Q(r)^2 dr/(8\pi r^2)$ including the exterior field.

At zero mass $A=O(R^{-1})$ and each energy term is $O(R^{-1})$ or smaller. Positivity gives infimum zero. For positive mass $A=O(R^{-3/2})$, $\Lambda\to1/m$ and the cost tends to $m$. Completing the square in the phase velocity and mass terms gives the lower bound $m|Q|$ in this flat orientation-only sector. These are dilute limits. They do not prove a normalisable particle at threshold.

[interpretation] At $R=10^6$, twelve copies and $\lambda=10$, the [shell integrals](../data/phase323/shells.csv) give 0.0000149651 at zero mass and 0.10000002546 for input 0.1. The test covers positive quartic interactions and the electrostatic field. Quantum corrections and other interactions with curvature along the common direction remain open.

## E. Can modular time select the gap?

[proved] Construct two identical Gaussian oscillators per site as an SO(2) doublet in the spirit of [308](phase308-results.md). Use antiperiodic cubic grids, $L=4\sum_i\sin^2(k_i/2)$, no mixed covariance and

$$
\omega^2=\Delta^2+c^2L+hL^2,\quad P=2,\quad Q(k)=[8\tanh^2(\omega/2)]^{-1}.
$$

Choose $h$ per grid to make the onsite mean of $Q$ one. Then $\nu=\sqrt{PQ}>1/2$ and $2\operatorname{atanh}(1/(2\nu))$ recovers the chosen frequency. At side 96 and $c=0.30$ the [calculation](../data/phase323/modular.csv) gives

| Input gap | Fitted h | Lowest sampled frequency |
|---|---|---|
| 0 | 0.014833 | 0.01701 |
| 0.08 | 0.009949 | 0.08179 |
| 0.15 | 0.006550 | 0.15096 |

[interpretation] The zero-gap sample falls from about 0.068 at side 24. A finite grid misses zero momentum. Identical onsite states, symmetry and low-momentum coefficient admit distinct dispersions through different correlations. This inverse construction inserts the gap through the joint state. It supplies neither a state selection law nor an identification of the global rotation with gauged charge.

## F. Light propagation

[proved] The Maxwell vacuum transverse equation gives $\omega^2=k^2$. The [symbol checks](../data/phase323/waves.csv) on two axes and four momenta retain helicities $-1,+1$ on this cone and no physical Maxwell mode at $\omega/k=1.25$. The metric and massless three-scalar controls have weights $\pm2$ and three zeros respectively.

[interpretation] The common cone follows from the shared kinetic metric. The Gaussian tests also allow $c=0.32$ at the same local covariance. They leave the relative clock calibration open. The coefficient of $k^2$ in a massive dispersion is not its zero-momentum group velocity.

## G. Three different energy comparisons

[interpretation] Repeat the [322](phase322-results.md) vertex trial at $B=-3$, $J_z=1/2$, $Q=I+B/6$ with the assumed charge convention. Keep the prescribed geometry fixed and omit its supporting energy. Add to the core the same potential as in the outgoing wave, giving $m^2G_{00}\int r^3\sin^2 F\,N\,d\ln r/(8\pi\sqrt f)$ in the earlier metric notation. Minimise the constrained velocity and electric energy, then reoptimise radius and both target alignments for each I. At fixed radius the velocity minimum is quadratic in I, checked at a fourth value. Use 49 and 97 spline nodes over log radius from −2 to 2 with the two earlier angular and radial resolutions.

For a distant dilute wave and initial $I=-1/2$, use

$$
D(\delta)=E(I+\delta;m)-E(I;m)+m|\delta|.
$$

Compare $D(1)$ for a neutral remnant, $D'(0^+)$ for infinitesimal loss, and $m-E(I;m)$ for a separate wave versus the charged core. Only the first two comparisons keep the winding fixed.

| Background | Whole unit | Infinitesimal | Wave equals core |
|---|---:|---:|---:|
| Flat | 0.01349 | 2.65146 | 1.39718 |
| Static warp | 0.02275 | 0.68918 | 0.34600 |
| Positive twist | 0.02226 | 0.65931 | 0.38248 |
| Negative twist | 0.02317 | 0.71624 | 0.30685 |

[interpretation] Entries are input masses at [bracketed crossings](../data/phase323/thresholds.csv) in model units. All three margins start negative. The [core scan](../data/phase323/cores.csv) reproduces the earlier zero-mass energies within relative tolerance $10^{-5}$. Maximum changes between meshes were 0.00000166 in unit cost and 0.000221 in local slope. These checks do not bound trial-shape error.

At $m=0.025$ on the positive twist, $D(1)=+0.002735$ while $D(0.01)=-0.005832$ and $D(0.5)=-0.138220$. Every sampled integer step $\pm1,\pm2$ costs energy on all backgrounds at sampled masses from 0.025 through 4. The [fractional transfers](../data/phase323/transfers.csv) describe classical fields. Half-integer rotor projections at fixed odd winding allow only integer changes. No quantum decay rate or global stability follows from these trial energies.

## H. Electron test

[interpretation] The unmodified orientation model already fails the positive threshold test. Even at imposed mass 0.025 the positive-twist charged trial costs 0.376143 while the winding-free wave approaches 0.025. That wave cannot replace the core while conserving B. Conversely, preventing unit emission does not establish that the core is the cheapest carrier of charge. An axial projection alone does not establish total spin or statistics. No absolute mass scale, electron identification or electromagnetic coupling follows.

[conjecture] The next discriminating test is to derive the electric current from the underlying state and constraints. Does the common, contractible rotation source measurable flux at infinity, or is flux tied to a noncontractible sector? Evaluate both on the same initial data before assigning an orientation coupling or a gap.

Run **python -B scripts/phase323.py** from the repository root with NumPy, SciPy and Matplotlib and the archived Phase 322 comparison table.
