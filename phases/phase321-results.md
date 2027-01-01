# Phase 321 | The geometric origin of charge

[Plan](phase321-plan.md) · [Code](../scripts/phase321.py) · [Tables](../data/phase321/) · [Previous test](phase320-results.md)

**[interpretation] The target orientation can contribute to electric charge if it is gauged. The present geometry does not choose that gauging or the coefficient 1/6.** A tetrahedral degree-three texture lowers the energy relative to the axial trial. It still costs more than three separated unit trials in all three degree-only comparisons. Under the revised current a separate degree-zero wave can carry an integer charge at arbitrarily low energy.

![Left, energy compared with separated cores. Right, a charged shell in the gauged model.](../data/phase321/charge.png)

## A. Currents supplied by the existing symmetries

[proved] For the round unit target of [161](phase161-equations.md), write $U=(u_0,\mathbf u)$ and fix vacuum $(1,0,0,0)$. Its connected isometry stabiliser is SO(3). Every nontrivial continuous circle in it is a rotation about some axis, conjugate to the third axis, with an integer winding for a specified circle period. The kinetic term gives the target Noether current $f^2 K\cdot\partial^\mu U$ for generator K before gauging. The full current is the momentum derivative of the full Lagrangian contracted with K. [197](phase197-results.md) distinguishes it from the electric current in that action.

[proved] The independently conserved degree current is the pullback of a normalised target volume three-form. Full connected target isometry invariance fixes the form up to scale. With only the vacuum stabiliser one may weight it by a function of $u_0$. An equal-integral change is exact on the target and preserves total degree with fixed boundary. It can change local response. These statements classify isometry currents and volume pullbacks in this model, without a uniqueness claim over higher-derivative interactions, additional fields or arbitrary improvements.

## B. Gauge the orientation

[proved] Use $u_0=\cos F$, $u_3=\sin F\,\mu$, and azimuth $\phi$ of $u_1+i u_2$. With the degree convention of 161 put $\eta=u_3\,du_0/(2\pi^2)$ and $\Omega=d\phi\wedge d\eta$. The volume form extends smoothly across the polar coordinates. Its contraction with $\partial_\phi$ is $d\eta$. Choose unit orientation charge, $\phi\mapsto\phi+\lambda$, $A\mapsto A+d\lambda$, and write $\mathcal F=dA$. On a trivial bundle the closed invariant form is

$$\Omega_A=(d\phi-A)\wedge d\eta+\mathcal F\wedge\eta=\Omega+d(A\wedge\eta).$$

The two derivative terms cancel in $d\Omega_A$. Under adequate falloff its integral remains B. The vertex $-\beta A\wedge\Omega_A$ changes by a boundary term under small gauge transformations. Varying A, integrating the derivative on $\delta A$ by parts, gives the source form $\beta[(d\phi-A)\wedge d\eta+2\mathcal F\wedge\eta]$. Varying the covariant kinetic term also gives the orientation current $f^2(u_1^2+u_2^2)(\partial^\mu\phi-A^\mu)$. The Maxwell equation uses both contributions with the stated charge convention. The factor two matters for magnetic fields. Compare the [gauged Skyrme construction](https://arxiv.org/abs/hep-th/9709189) for background, with different stabilising dynamics.

[interpretation] On a magnetically empty initial slice with spatial A zero, the integrated Gauss source is $Q/e=I_3+\beta B$ for mechanical orientation momentum $I_3$. The [original action](phase235-gap.md) couples to degree alone. Gauging the orientation is an additional physical choice. There is no derivation here of a quantum action on every nontrivial gauge bundle.

## C. Compactness and the rotation sign

[proved] With the odd quantisation convention, a full target turn on degree B has sign $(-1)^B$ and $I_3\in B/2+\mathbb Z$. Let $2\pi n$ be the period in units where the two neighbouring orientation weights differ by one. The unit-charged tangent field requires integer n. Acting trivially on every sector requires and, at the representation level, suffices that

$$n(\beta+1/2)=k\in\mathbb Z,\qquad \beta=k/n-1/2.$$

The smallest period for this spectrum has $\gcd(k,n)=1$. This follows by reducing the fraction. If only observables of a restricted set of sectors are available the period test can weaken. The [rational checks](../data/phase321/periods.csv) exercise n from 1 through 9 and both degree signs.

[interpretation] Period $2\pi$ requires a half-odd-integer coefficient. Period $6\pi$ admits $1/6$ and also $-1/6$, $5/6$ and others. For example $k=2$ and $k=4$ have the same minimal period and different charges on the same degrees. This test assumes a projective rotor sign combined with the degree phase. It does not prove cancellation of global quantum anomalies. A separate microscopic selection of the charge lattice and generator is missing. **The uniqueness test fails.**

## D. Non-spherical triple winding

[interpretation] Adapt the [Houghton–Manton–Sutcliffe rational maps](https://arxiv.org/abs/hep-th/9705151) to the archived quadratic gradient and vector energy, without their Skyrme term. Let z be the stereographic coordinate of a spatial direction. Take

$$W(z)=\frac{a z^2-1}{z^3-a z},\quad U=(\cos F,\sin F\,n_W),\quad F=2\arctan[(R/x)^p].$$

Here $n_W$ is inverse stereographic projection. The axial map has $a=0$, the tetrahedral map $a=i\sqrt3$. All tested pairs of polynomials are coprime. The maps have degree three since F covers the polar interval once with our sign convention. Reflection gives degree −3. These are finite-energy trial maps, with a continuous central extension. They are not unrestricted smooth stationary solutions.

[interpretation] The angular Jacobian $J=[(1+|z|^2)|W'|/(1+|W|^2)]^2$ has mean 3. Direct [angular integration](../data/phase321/angular.csv) gives mean square 18.67360 axial and 13.57723 tetrahedral. The tetrahedral dipole and quadrupole powers vanish to numerical accuracy. The first anisotropic degree-density power is at angular order three. This angular order is distinct from topological degree.

## E. Which harmonics can bind it?

[proved] In the static flat [282](phase282-results.md) model use $4\pi f=m=1$, unit total vertex norm, massless share s. The gradient integral is $\int x(F_y^2+2|B|\sin^2F)\,dy$ with $y=\ln x$. Expand J in harmonics orthonormal under sphere average. The radial source is $D=2p\sin^3F/\pi$ per unit y. Each coefficient of either temporal potential, after multiplying the potential by $\sqrt x$, solves

$$[-\partial_y^2+(\ell+1/2)^2+m_i^2 x^2]u_{\ell m}=J_{\ell m} D/\sqrt{x}.$$

This follows by transforming the static Poisson or screened Poisson equation. Add its source times solution integral with weights s and $1-s$, then divide the full gradient plus field sum by $8\pi$. Every sourced angular component of these two kernels is included up to cutoff. Spatial currents vanish for these static degree-only data. Source-free radiation is not a stationary binding mechanism in this calculation. No common action derives additional weak, colour or modular fields. Gravity is held off as in the flat comparison. The gauged orientation test below is a separate action.

[interpretation] Optimised R and p independently for nine angular choices at each share. Compared 40 and 72 latitude nodes, twice as many azimuths, angular cutoffs 12 and 24, and log steps 0.025 and 0.0125. The [trial energies](../data/phase321/shapes.csv) agree within 0.1%. At cutoff 24 the unrepresented angular power is below $3\times10^{-9}$ for both primary triple maps. The unit denominator is a separately optimised degree-one radial trial in the same model.

| Massless share | Unit energy | Axial / three units | Tetrahedral / three units |
|---:|---:|---:|---:|
| 1 | 0.188667 | 1.34846 | 1.30433 |
| 0.5 | 0.173152 | 1.26486 | 1.21622 |
| 0 | 0.157571 | 1.15948 | 1.10512 |

[interpretation] At equal share, shifting a by ±0.15 along either real or imaginary axis raises the tetrahedral energy after radial optimisation. An imaginary displacement lowers the axial energy. The tetrahedral result is a local preference among these samples. Even the most screened comparison lies 10.5% above three separated unit trials. This establishes a lower-energy breakup comparison, not a negative local mode or a measured decay. For the purely massless case there is a stronger check. Rescaling $x=|B|r$ makes the monopole energy and radial gradient exactly $|B|$ times their unit counterparts for the rescaled profile. The extra angular gradient and higher multipoles are positive. Thus even a free choice of the common radial profile cannot bind this rational-map family below the unit infimum in that case.

## F. Orientation partners and an escape channel

[established (others')] The tetrahedral degree-three rotor permits $J=I=1/2$ with the usual combined rotation constraints in [Krusch, Table 2](https://arxiv.org/abs/hep-th/0210310). The script checks the multiplicity one of the invariant in the paired half-spin lifts, averaging squared characters over the 1, 3 and 8 proper rotations of angles 0, $\pi$ and $2\pi/3$. This is a kinematic allowance inherited from the map symmetry. Gauging a single axis breaks the full target degeneracy.

**[fitted] Conditional test of the Phase 320 coefficient.** Set $\beta=1/6$, $B=-3$, $I_3=\pm1/2$. Fix the orientation vertex to unity in model units and omit the massive pole. At one instant take zero magnetic field, uniform covariant rotation rate and solve Gauss for both densities, including their cross term. In particular $I_3$ here is a classical initial momentum. This is not a quantised spin mass or a time-independent rotating field.

[proved] Write $H=1-n_{W,3}^2$. The inertia is $\Lambda=\int x^3\sin^2F\langle H\rangle\,dy/(4\pi)$. The orientation density is proportional to $x^3\sin^2 F H$ and normalised to $I_3$. The reflected degree density is $-DJ$. At unit scale let gradient, electric and kinetic energies be $G,C,T$, where $T=I_3^2/(2\Lambda)$. The energy at size R is $GR+C/R+T/R^3$. Its unique positive minimum has $R^2=(C+\sqrt{C^2+12GT})/(2G)$. The minimisation holds only at the stated fixed profile and rotation prescription.

| $I_3$ | Q/e | R at p=2.5 | Energy | Electric energy |
|---:|---:|---:|---:|---:|
| −1/2 | −1 | 1.81722 | 1.01965 | 0.014566 |
| +1/2 | 0 | 1.80896 | 1.00593 | 0.000887 |

[interpretation] The [normal profile](../data/phase321/orientation.csv) and [steeper profile](../data/phase321/steeper.csv) both give finite energies with nonzero electric energy even for the neutral state. Total flux cancels, but the two densities have different radial and angular dependence. A nonzero quadrupole energy appears for the chosen classical axis. No permanent quadrupole moment of a spin-half eigenstate is inferred. The p=2.5 tail need not even have a finite conventional quadrupole moment. The $I_3=0$ row is a classical control outside the odd rotor spectrum.

[proved] The vacuum now contains a massless charged tangent pair. An explicit [shell](../data/phase321/shell.csv) of degree zero takes $(u_0,u_1+i u_2,u_3)=(\cos\chi,\sin\chi\,e^{i\phi},0)$, $\chi=4\sin^4[\pi(r/R-1)]/R$ on $R<r<2R$ and zero otherwise. Choose its rate for charge −1. Its inertia grows as R. Gradient energy, kinetic energy and the Gauss energy including the exterior tail all fall as $1/R$. Numerically $R E\to9.63970$. Thus a neutral trial plus a remote negative shell approaches the neutral trial energy at the same net charge and degree as the charged trial. The latter is higher for both exponents. Tails may be smoothly cut before taking the separation limit. This comparison fixes electric charge and degree only. It does not prove a transition at fixed total angular momentum, a dynamical emission rate or exclusion of all local minima. Compare the [235 mass-gap control](phase235-gap.md).

## G. Colour and confinement

[proved] Degree is additive for disjoint cores and does not specify three orthogonal internal states. A rotation of the tetrahedron permutes spatial directions. Its finite symmetry alone supplies no local colour algebra. Widely separated compact trials in these actions have additive local energies plus cross terms tending to zero as $1/d$ or faster. The screened kernel falls exponentially for compact sources. The resulting trial energies stay bounded as distance d increases. There is no derived confining string tension in this channel.

[interpretation] Bounded energy here is a counterexample to compulsory linear growth from this winding rule alone. The tests do not address a separate quantum non-Abelian theory with colour sources.

## H. Comparison and decision

[interpretation] The [319 benchmark](phase319-results.md) requires more than the pattern of charges. With the imported coefficient, B=1 gives $2/3,-1/3$ and B=−3 gives $0,-1$. Neither the period nor the degree assignment was derived. The changed action has low-energy charged waves and no derived generations, weak chirality, colour or physical widths. Its two trial energies are close, without the observed charged-lepton and neutrino hierarchy. No particle identification or prediction of alpha follows.

[conjecture] A decisive next test is whether the same microscopic rule can select the global charge lattice and prevent arbitrarily cheap transport of orientation charge. A prescribed tangent mass or a chosen threefold period addresses only one question each. Adding both by hand would obscure the gap.

Run `python -B scripts/phase321.py` from the repository root with NumPy, SciPy and Matplotlib. The experimental charge input is confined to the conditional partner test and final comparison.
