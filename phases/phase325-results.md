# Phase 325 | Information volume and electric response

[Plan](phase325-plan.md) · [Calculation](../scripts/phase325.py) · [Tables](../data/phase325/)

**[interpretation] The local encoding fixes the shape of a natural volume density. To get signed winding we can insert a Clifford orientation. To get electric flux we still need an interaction law.** Once a reference vacuum is allowed in that law, even the same information states admit different charge distributions and energy bounds.

## A. Recover the local state

[proved] Use the [307](phase307-results.md) encoding of the [306](phase306-results.md) four-component unit map U. In two equal blocks let $X=\Gamma_U$ on active blocks and $\Gamma_0$ on spectators, with $\{\Gamma_i,\Gamma_j\}=2\delta_{ij}$. The active fraction is $p=1/2$ or 1. For fixed $0<q<1$,

$$
\rho_U=(1+qX)/8,\qquad K_U=\log(8/\sqrt{1-q^2})-\operatorname{atanh}(q)X.
$$

This recovers a proposed local representation. No microscopic dynamics has selected q, p, a joint state or the map itself. The target is internal. It is not the physical spatial slice.

## B. Two information metrics

[proved] For tangent v, $d\rho(v)=q\Gamma_v/8$ on the active part only. Differentiating the exact log gives the Bogoliubov–Kubo–Mori metric

$$
G(v,w)=\mathrm{Tr}[d\rho(v)d\log\rho(w)]=C\,v\cdot w,\qquad C=pq\operatorname{atanh}q.
$$

The symmetric logarithmic derivative solves $\{\rho,L_v\}/2=d\rho(v)$ with $L_v=q\Gamma_v$ on active blocks. This gives $G_{\rm SLD}=pq^2 g_{\rm round}$ in Fisher normalisation. The [matrix calculation](../data/phase325/metric.csv) uses independent spectral divided differences on 144 random frames, including degeneracies. Both metric errors stay below $10^{-10}$. At zero contrast the metric collapses and at unit contrast the faithful logarithm fails.

## C. Volume and the sign of charge

[proved] The raw metric volume is $2\pi^2 C^{3/2}$. Its normalised density is precisely the uniform density of [161](phase161-equations.md) for either metric. Any intrinsic scalar invariant under the transitive proper rotations of this homogeneous family is constant. The metric gives an unsigned volume. Choose an orientation to obtain the signed form $\Omega$.

There is an explicit matrix test. Let $\mathcal A$ be the antisymmetrised product of three tangent derivatives of $\rho$, averaged over six signed permutations. The ordinary trace $\mathrm{Tr}(\rho\mathcal A)$ vanishes. Insert the same ordered Clifford product $\Gamma_*=\Gamma_0\Gamma_1\Gamma_2\Gamma_3$ in each block. Clifford anticommutation gives

$$
\mathrm{Tr}(\Gamma_*\rho\mathcal A)=8p(q/8)^4\det[U,v_1,v_2,v_3].
$$

Only the four-distinct-vector term survives the graded trace. [Reversing one tangent](../data/phase325/orientation.csv) flips its sign with the metric unchanged. At $p=1,q=0.95$ the two values are $\pm0.00159083$. Dividing by the prefactor and $2\pi^2$ recovers the normalised signed volume. The ordering fixes a handedness. The calculation supplies neither a preference for a sign nor a reason for Maxwell theory to measure this trace.

## D. Does information specify the current?

[proved] For any two points the relative entropy is $D(\rho_U\Vert\rho_V)=C(1-U\cdot V)$ by direct substitution. Select the boundary vacuum $V=(1,0,0,0)$. Without changing a single state, the following normalised nonnegative weights are available for $|a|\le1$,

$$
W_a=1+a[1-D(\rho_U\Vert\rho_V)/C]=1+a u_0 .
$$

Their odd contribution integrates to zero. Every $U^*(W_a\Omega)$ is closed and carries the same integer. More strongly, every normalised power of $1-D/(2C)$ reproduces the [324](phase324-results.md) family. Its unit-charge energy infimum can approach zero across these laws, whereas the unweighted model has a flat floor of 0.125. This proves an ambiguity in energies beyond differences between numerical profiles.

[interpretation] With no distinguished target point in the bulk law, full connected target symmetry selects uniform weight within volume pullbacks, up to scale and orientation. A vacuum boundary condition alone does not force the source to use that vacuum. The state data admit both choices. Exact improvements, higher derivatives and alternative electric sources remain separate issues.

## E. Modular evolution and temporal warping

[proved] At a fixed base point $e^{iK\tau}$ preserves $\rho$ and conjugating all tangent matrices by this same unitary preserves both metric traces. Differentiating a family with its own generator at each point also leaves the family unchanged since each state is stationary. These operations need not transport the Clifford tangent plane in the same way. Neither supplies a position-dependent current weight.

For an assumed conversion of one modular unit per normal time unit, the [318](phase318-results.md) shift gives $\omega=N\,2\operatorname{atanh}q+m w$ for azimuthal label m with phase $m\phi-\omega t$. The [clock controls](../data/phase325/clocks.csv) recover the same normal frequency for all four backgrounds. This is a kinematic conversion. Multiplying a closed current J by the spacetime lapse generally gives $d(NJ)=dN\wedge J$, which can be nonzero for moving matter. The target weights in D remain closed even then.

## F. Twelve harmonics

[proved] Take the independent product extension of the local encoding over the twelve [235](phase235-gap.md) sites. Relative entropies add, so the metric on the product is the direct sum of $C_i g_{\rm round}$. On the locked diagonal it reduces to $(\sum_i C_i)g_{\rm round}$ with unchanged normalised volume. The [mode calculation](../data/phase325/modes.csv) transforms the metric into all eigenvectors of the original locking matrix. For equal blocks the common mode and the 3, 2 and 6 relative modes at graph eigenvalues 4, 6 and 8 all have coefficient C. Unequal site contrasts or block weights can mix these coordinates. The linear site average sees only the common vector.

[interpretation] With independent maps the product has dimension 36. Its volume cannot directly yield a three-current on space. Each factor supplies its own closed three-form and a sum with coefficients adding to one agrees on the locked diagonal. Even equal coefficients yield charge $1/12$ on a single wound factor if that sector is admitted. This is an algebraic example, not a predicted fractional particle. A dynamical restriction to locked sectors or a correlated encoding requires independent evidence. These twelve graph modes are a model of harmonics, not an identification of all observed fields.

## G. Charged energies with no fitted profile

[interpretation] Conditionally use the intrinsic volume ($a=0$), unit canonical coupling and stiffness $1/(4\pi)$ from 324. Compare with the vacuum-sensitive endpoints. For unit hedgehog angle F decreasing from $\pi$ to 0, the integrated flux is

$$
Q_a=1-F/\pi+\sin(2F)/(2\pi)-2a\sin^3F/(3\pi).
$$

For $y=\ln r$, $A=N\sqrt f$, $B=N/\sqrt f$ using metric factor f, the zero-normal-velocity, purely electric initial energy is

$$
8\pi H=\int [rA F_y^2+2rB\sin^2F+B Q_a^2/r]\,dy .
$$

We solved the radial variation with $P=A F_y$ and $P_y=B(\sin 2F+Q_a Q_a'/r^2)-P$, where the prime differentiates with respect to F. The regular inner and decaying outer conditions use $\pi-F\sim r$ and $F\sim r^{-2}$. Include the electric exterior and leading gradient tails. [Solutions](../data/phase325/radial.csv) on two domains agree within relative tolerance $2\times10^{-5}$ in energy and half-flux radius. The sampled lowest radial second variations are positive. The flat solution reproduces the independently archived [161 integral](../data/phase161/radial.csv) divided by $8\pi$.

| Weight | Flat lower bound | Flat radial energy | Warped radial energy | Flat half-flux radius |
|---|---:|---:|---:|---:|
| Uniform | 0.125000 | 0.187157 | 0.045451 | 0.365275 |
| $1+u_0$ | 0.102484 | 0.168773 | 0.043732 | 0.403652 |
| $1-u_0$ | 0.147516 | 0.207009 | 0.047328 | 0.342360 |

[interpretation] In the uniform model the flat unit-sector infimum lies between 0.125 and approximately 0.187157 using the numerical trial. The corresponding estimated lower bounds from 324 are 0.010409 static and 0.002663 for either twist. All warped radial energies agree across spin choices because these initial data have zero momentum density and the same N and f. The 75.7% reduction for uniform weight includes both lapse and spatial geometry. No claim follows for a spinning particle, self-consistent gravitational mass, absolute energy scale or global minimiser.

## H. Normalisation and alpha

[proved] Keep the entire state family, normalised current and stiffness fixed. With kinetic term $-Z F_{\mu\nu}F^{\mu\nu}/4$ and vertex $-g A\wedge J$, canonical normalisation gives $e=g/\sqrt Z$ and $\alpha=g^2/(4\pi Z)$ in the chosen units. In flat space the gradient and electric energies scale as size and $e^2/$size. Rescaling the radial solution gives energy proportional to $|e|$ for nonzero e. At zero coupling the shrinking sequence has zero infimum and no charged source. The [controls](../data/phase325/couplings.csv) include two equivalent field normalisations and physically different couplings. Doubling g at fixed Z quadruples alpha with identical target information. Neither the raw volume nor the graded prefactor predicts a coupling.

[conjecture] A useful next test is a microscopic response calculation with a weak external connection. Evaluate whether the same joint dynamics generates both a signed winding vertex and a transverse field kinetic term. Check the ratio under changes of representation, contrast and clock before identifying it with alpha. A prescribed source by itself cannot perform this test.

Run **python -B scripts/phase325.py** from the repository root with NumPy and SciPy.
