# Phase 331 | Can shared topology prevent fractional isolation?

[Plan](phase331-plan.md) · [Calculation](../scripts/phase331.py) · [Tables](../data/phase331/) · [Finite locking control](phase330-results.md)

**[interpretation] The answer depends on the allowed field values at every point.** One shared axis still permits an isolated sixth. Requiring that axis to follow one graph eigenvector gives integer total flux and allows neutral windings. In this restricted model keeping a fixed fractional split across a growing interval costs at least a constant times its length. Neither the restriction itself nor a preference for thirds follows from the earlier dynamics.

![Charge accumulated across the two ends of one texture and the gradient cost of maintaining the intervening plateau](../data/phase331/bridge.png)

## A. Start with one smooth map

[proved] If the only field is $U:S^3_{\rm space}\to S^3$ with fixed continuous site readouts $f_i:S^3\to S^3$, then $B_i=\deg(f_i)\deg(U)$ by composition of degrees. The flux $Q=\sum B_i/12$ is a fixed multiple of one integer. With this readout a degree-one core cannot be alternately charged and neutral. Degree-zero lumps and other targets are outside that statement. Replacing twelve independent maps by one fixed smooth map loses one of the properties we wanted.

[interpretation] Test a less restrictive shared geometry using the [329](phase329-results.md) graph and source law. At each point require all twelve unit maps to have the same scalar component and collinear vector components,

$$
U_i=(u,\sigma_i\mathbf v),\qquad u^2+|\mathbf v|^2=1,\quad \sigma_0=1,\quad \sigma_i=\pm1.
$$

One sign pattern defines a copy of the unit three-sphere, called a sheet below. Distinct sheets meet at the two poles $\mathbf v=0$. On a connected region off the poles the pattern is constant by continuity. The additional test requires $L\sigma=\lambda\sigma$ wherever $\mathbf v\ne0$. Both are pointwise restrictions on admissible fields. A finite energy preference does not impose either one. The resulting target is connected but singular at the poles. In particular its allowed infinitesimal directions at the vacuum are a union of subspaces and need not be closed under addition.

## B. Which condition selects integer flux?

[proved] Count assignments after fixing the first sign. A sign eigenvector has exactly $\lambda/2$ disagreeing neighbours at every site. Every nonconstant one is orthogonal to the common vector of the connected graph. Its total signed degree per unit winding therefore vanishes. The [enumeration](../data/phase331/sheets.csv) checks all 2,048 patterns against the original graph.

| Field space or control | Smallest positive isolated flux in common units |
|---|---:|
| Independent factors, including vacancies | 1/12 |
| Shared scalar and axis | 1/6 |
| Independent diagonal frame directions within eigenvalue eight | 1/3 |
| Shared scalar, axis and one eigenvalue | 1 |

The diagonal-frame row is a counterexample within a restricted family, not a classification of all frames. Applying separate eigenvalue-eight signs to the three spatial directions gives site degree equal to their product. Products with sum four exist. For the shared-axis eigenvector model the only sheets are one uniform and ten balanced patterns, up to simultaneous sign reversal. Integer selection uses the two conditions together.

## C. Conserved quantities

[proved] For each sheet count signed preimages of a regular value away from the poles. Equivalently map that sheet with degree one onto a test sphere, taking both poles to the same point and collapsing every other sheet to that point. A degree-one map supported inside a ball on the chosen sheet suffices. Denote the resulting invariant by $n_a$. For smooth maps on the sheets with regular interfaces, integration of the oriented volume gives

$$
B_i=\sum_a \sigma_i^{(a)} n_a,\qquad Q=n_{\rm common}.
$$

The sheet integers are independently realisable by placing windings supported in disjoint spatial balls. The eleven sign columns have rank seven. A [nonzero integer combination](../data/phase331/kernel.csv) of four balanced sheets leaves every site degree zero. Site degrees lose information about the constrained field. We do not claim these eleven integers classify all homotopies through the singular target.

[interpretation] The restriction removes the isolated-site endpoint of 330. It still permits separation into whole sheets. It does not make every multi-core object indivisible.

## D. Fractional regions of one integer texture

[proved] On the common sheet introduce a tube of unit transverse radius. Let $n=(\sin a\cos\phi,\sin a\sin\phi,\cos a)$ with $a=\pi(1-3r/2+r^3/2)$ for $0\le r\le1$ and zero beyond. Set $c=\cos\theta(z)$, $s=\sin\theta(z)$ and

$$
U=(c^2+s^2 n_3,\ s n_1,\ s n_2,\ sc(1-n_3)).
$$

This equals the vacuum outside the transverse disc and at $\theta=0,\pi$. Choose the azimuthal orientation for positive total degree. Integrating the normalised determinant gives the cumulative charge up to a transverse plane,

$$
q(z)=\frac{\theta-\sin(2\theta)/2}{\pi}.
$$

Increase θ from zero to $\theta_*$, keep it constant for length D and then increase it to π. At $\theta_*=1.30266284$ radians the two end regions carry 1/3 and 2/3. The intervening field has zero degree density and nonzero transverse gradient. Two independent quadrature orders reproduce the [end charges](../data/phase331/tube.csv) to within $2\times10^{-11}$. The formula is continuous and covers every fraction. These are integrals over regions of a single map. No separate fractional particle or quantisation in thirds follows.

## E. A lower bound on the cost of separation

[proved] Consider static, piecewise smooth fields with regular interfaces, vacuum at infinity and no inner boundaries. Take a plane transverse to z and let q be the common-sheet charge to its left. Write $\Omega$ for normalised volume on the unit target. For a point p on the common sphere let t be distance from p. With $C(t)=(t-\sin(2t)/2)/\pi$, the two-form

$$
\beta_p=(C(t)-1)\,\frac{d\Omega_2}{4\pi}
$$

uses the solid angle about p. It obeys $d\beta_p=\Omega$ off p and carries a unit negative singular flux there. Apply Stokes on the common-sheet portion of the half-space, excising preimages of p for almost every regular p. The interface maps into the poles, so its two-dimensional pullback vanishes. Thus the plane integral of $\beta_p$ equals q modulo an integer. In particular its absolute value is at least $\mathrm{dist}(q,\mathbb Z)$.

The pointwise norm is $(1-C(t))/(4\pi\sin^2t)$. Averaging p uniformly at a fixed image point gives $1/(4\pi)$ by the radial measure $2\sin^2t\,dt/\pi$. The area of the plane's common-sheet image counted with multiplicity must therefore be at least $4\pi\,\mathrm{dist}(q,\mathbb Z)$. The transverse sigma energy dominates this area times $f^2$ by the arithmetic-geometric mean inequality for the two singular values. On the common sheet the twelve equal kinetic terms average to the one-map term. Integration gives

$$
E_{\rm grad}\ \ge\ 4\pi f^2\int \mathrm{dist}(q(z),\mathbb Z)\,dz .
$$

At $f=1/(4\pi)$ a one-third plateau costs at least **0.026526 per unit length**. The explicit bridge costs 0.093019 per unit length. Its end gradients cost a fixed amount and the two smooth end charges have bounded electrostatic energy as D grows. These estimates bracket the scaling without determining a unique tension. The lower bound concerns total energy, not the energy difference from a pre-existing core at short distance. It permits relaxation that removes the fractional split.

[interpretation] Test the opposite limit by giving violations a finite penalty. Add a positive coefficient λ multiplying the scalar edge differences and the spectral variance $\|v\|^2\|Lv\|^2-\langle v,Lv\rangle^2$ of the stacked site vectors, with the same site average. Keep the 329 axis interaction. A compact winding on one site has finite energy bounded above by $aR+b/R+(c/8+\lambda d)R^3$ with positive profile constants. The unscreened Coulomb kernel bounds the screened contribution above. The [trial calculation](../data/phase331/soft.csv) gives a finite upper estimate of 0.9861 even at $\lambda=10^8$ in continuum units. It is an upper estimate, not the actual minimum. Compact windings on different sites can again be separated at bounded cost for every finite λ. The hard constraint changes the configuration space.

## F. Temporal warping

[proved] On a prescribed static slice with lapse ν, the same area argument applies to a foliation by proper-distance surfaces. Equivalently use a distance function of gradient norm at most one and integrate level-set areas by coarea. If $\nu\ge\nu_{\min}>0$, the matter energy measured with respect to the asymptotic time has at least $\nu_{\min}$ times the flat lower coefficient per unit proper separation. A family whose minimum lapse tends to zero needs a separate estimate. This reasoning does not bound the total ADM mass after the metric readjusts.

[interpretation] We solved the spherical [Einstein constraints](../scripts/phase282gravity.py) again for the uniform and balanced sheets. At gravity strength 0.10 the minimum lapse on the charged background is 0.70838. A probe one-third plateau on this fixed geometry has lower coefficient 0.01879. This is not a self-gravitating two-centre solution.

## G. Which cores remain?

[interpretation] On each smooth sheet the axis interaction vanishes. The charged branch reduces to the Maxwell-only equations and each balanced branch to the massive-vector equations. The [solves](../data/phase331/cores.csv) on outer radii 40 and 80 reproduce the corresponding 330 masses, radii and clocks within relative tolerance $2\times10^{-6}$. The fine-domain results are

| Sheet | Gravity | Mass | Half-degree radius | Central clock | Radial estimate | Inertia |
|---|---:|---:|---:|---:|---:|---:|
| Common | 0.05 | 0.17911 | 0.37548 | 0.84945 | 1.37094 | 0.01459 |
| Balanced | 0.05 | 0.14598 | 0.35654 | 0.81273 | 1.38342 | 0.01241 |
| Common | 0.10 | 0.17118 | 0.38662 | 0.70838 | 1.27876 | 0.01543 |
| Balanced | 0.10 | 0.13553 | 0.35876 | 0.62106 | 1.19138 | 0.01259 |

The constrained radial Hessian is positive in both resolutions. The inertia includes first-order vector and frame response. These checks cover smooth within-sheet perturbations. They do not prove global stability, regular evolution through sheet intersections, fermion statistics or stability against all angular distortions. Translating just six components of a balanced solution violates the common scalar constraint immediately. Translating an entire neutral texture is allowed.

## H. Charge normalisation

[proved] Keeping the massive couplings fixed, rescale only the canonical common vertex by g. The flux lattice becomes $g\mathbb Z$ and $\alpha_{\rm model}=g^2/(4\pi)$. The charged mass and radius scale by positive g, while the neutral core is unchanged. The [dilation test](../data/phase331/couplings.csv) at gravity 0.10 takes the neutral-to-charged mass ratio from 1.5835 to 0.3959 as g increases from 0.5 to 2. The topology fixes a spacing in chosen units and leaves the physical coupling free.

[conjecture] The next decisive test is to derive or reject the hard target from a regular microscopic law. Check whether a smooth resolution of the poles can preserve the integer current, independent neutral sectors and a nonzero separation bound while restoring a linear space of small vacuum excitations. A large finite local penalty has already failed this test.

Run **python -B scripts/phase331.py** from the repository root with NumPy, SciPy, Matplotlib and the archived graph and core tables.
