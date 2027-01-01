# Phase 330 | Do fractional windings remain confined?

[Plan](phase330-plan.md) · [Calculation](../scripts/phase330.py) · [Tables](../data/phase330/) · [Parent model](phase329-results.md)

**[interpretation] The mixed one-third core solves the radial equations once the two signs have separate profiles. The same theory admits a finite-energy isolated one-twelfth core.** In flat space the mixed core has a cheaper arrangement of its constituents. The neutral core resists the tested separations with a finite binding energy. These results rule out enforced integer-only isolation in this model.

![Flat separation cost and different fragmentation tests for the mixed core](../data/phase330/separation.png)

## A. Independent profiles

[interpretation] Keep the twelve equal vertices, common Maxwell vector, eleven relative unit-mass Proca vectors and the axis interaction of 329 at $\tau=1/8$. Use the radial map $(\cos F_i,\sigma_i\sin F_i\,\hat x)$ with signs $\sigma_i=\pm1$ or a site at the constant vacuum. For collinear axes the cross product costs zero. Its first variation vanishes. The scalar edge potential is $\tau\sum_{\langle ij\rangle}(\cos F_i-\cos F_j)^2/12$ in the gradient bracket.

For the mixed branch choose negative sites 2, 4, 7, 9 in zero-based indexing. Each negative site has four positive neighbours and each positive site two negative neighbours. This permits two independent angles while satisfying all twelve profile equations. It uses the same degree distribution as one of the one-third patterns in 329, with collinear frames. The original diagonal frames need not remain fixed. This is a new representative of the degree sector. We do not solve arbitrary nonspherical deformations of those frames.

## B. The charge lattice

[proved] The common flux in units of the all-positive winding is $Q=\sum_i B_i/12$. The [enumeration](../data/phase330/charges.csv) counts labelled assignments, without identifying graph symmetries.

| Allowed site degrees | Allowed total flux |
|---|---|
| All twelve occupied with signs ±1 | −1 to +1 in steps of 1/6 |
| Zero and either unit sign | −1 to +1 in steps of 1/12 |
| Arbitrary integer degree | All integer multiples of 1/12 |

The last set follows by winding one factor alone. Smooth maps constant outside a ball have finite gradient and axis costs. A smooth compact charge distribution has finite Coulomb and screened energy. Thus the product field space itself permits fractional sectors. Varying a profile continuously at fixed boundary cannot change its degree. These labels do not imply that every charge has a stable stationary representative.

## C. Solve the coupled field equations

[proved] Let p be the positive fraction. The complementary group is negative or vacant. Write $q(F)=1-F/\pi+\sin(2F)/(2\pi)$ and use $t=-q(H)$ for a negative group, zero for vacancies. The two radial fluxes including screening are

$$
X=q(F)+(1-p)h,\qquad Y=t-ph,\qquad pX+(1-p)Y=pq(F)+(1-p)t.
$$

With $y=\ln r$, metric $-A^2Ndt^2+dr^2/N+r^2d\Omega^2$, the relative vector satisfies $V_y=-A(X-Y)/r$, $h_y=-r^3 V/(AN)$. The angular profile forces before the common metric factors are

$$
S_F=\sin 2F+q'(F)X/r^2-\tau c\,r^2(\cos F-\cos H)\sin F,
$$
$$
S_H=\sin 2H-q'(H)Y/r^2+\tau c\,p\,r^2(\cos F-\cos H)\sin H/(1-p),
$$

where c counts opposite neighbours of a positive site. For vacant sites set $H=0$ and omit their force equation. Its source vanishes even when vacancy neighbour counts differ. The solver independently reconstructs the twelve forces using the adjacency matrix and checks the grouping error below $10^{-8}$.

[interpretation] In flat space the mixed solution's two half-degree radii are 0.35616 and 0.34834. The maximum angle difference is 0.03815 radians. At gravity 0.10 the difference grows to 0.05955. Four positive sites with eight vacancies also produce one-third flux, with a different mass and different conserved site labels. Those two states cannot be substituted in a decay comparison.

## D. Test of confinement

[proved] For disjoint sets of sites the common and relative projectors give opposite cross terms. For two unit windings on distinct sites the flat static interaction kernel, before convolution with their spatial densities, is

$$
\frac{\sigma_i\sigma_j}{144\,4\pi}\frac{1-e^{-d}}{d}.
$$

It is finite at zero and tends to zero at infinity. Place compact maps from two groups in disjoint balls and increase their distance. Once disjoint, all local costs are constant, including the energy of edges connecting an active site to a vacuum value in the other group. The vector cross term tends to zero. This constructs a bounded-energy path to arbitrary separation, so a growing classical separation cost cannot be forced by these interactions. The argument does not assume the path is a solution of time evolution.

## E. Can the neutral core split?

[interpretation] Translate the six positive profiles together and the six negative profiles together, keeping their centred flat shapes. Write D for the convolution of the positive kernel $(1-e^{-r})/r$ with both normalised degree densities. The vector cost is $[D(0)-D(d)]/(16\pi)$. We compute the ordinary potential by integrating $q/r^2$ from infinity and subtract half the opposite-group difference potential. A separate integrated field-energy calculation checks D(0). For the 24 crossing edges integrate both scalar differences and squared vector cross products over radius and polar angle. For the scalar term use equal integrals of the translated and centred squares to keep the numerical support near the first centre.

| Centre distance | Change in total energy |
|---:|---:|
| 0 | 0 |
| 0.5 | +0.001852 |
| 1 | +0.004383 |
| 4 | +0.011690 |
| 32 | +0.015946 |
| Infinite, fixed shapes | +0.016567 |
| Infinite, separately relaxed halves | +0.016566 |

The [two quadratures](../data/phase330/displacement.csv) agree within absolute tolerance $2\times10^{-7}$. The barrier to separation along the sampled path is finite. A positive endpoint cost measures binding against that channel. It gives no universal stability theorem.

## F. Gravitational backreaction

[interpretation] The [spherical solutions](../data/phase330/cores.csv) include both groups' gradients, the locking potential, electric fields and massive vector energy in the Einstein constraints. The charge term is proportional to $pX^2+(1-p)Y^2$ and the massive potential term to $p(1-p)V^2$. The clock is $A\sqrt N$ at the centre, normalised at infinity. All energies are in Phase 282 units. The last two columns use gravity strength 0.10.

| Winding content | Flux | Flat mass | Gravitating mass | Central clock |
|---|---:|---:|---:|---:|
| One positive | 1/12 | 0.01334 | 0.01320 | 0.96904 |
| Three positive | 1/4 | 0.04133 | 0.04012 | 0.91026 |
| Four positive | 1/3 | 0.05582 | 0.05371 | 0.88277 |
| Six positive | 1/2 | 0.08633 | 0.08176 | 0.83101 |
| Eight positive | 2/3 | 0.11823 | 0.11046 | 0.78476 |
| Twelve positive | 1 | 0.18716 | 0.17118 | 0.70838 |
| Six positive, six negative | 0 | 0.15609 | 0.13553 | 0.62106 |
| Eight positive, four negative | 1/3 | 0.15954 | 0.13954 | 0.63179 |

Mass, positive half-radius, central clock and minimum N agree across outer cutoffs 40 and 80 within relative tolerance $10^{-4}$. The integrated and boundary mass checks pass and the whole and neutral masses reproduce 329. The two-centre curve is flat only. At nonzero gravity we compare the masses of solutions at infinite separation, without adding finite-distance curved metrics.

## G. Stability and competing channels

[interpretation] All 24 profiles pass the [radial checks](../data/phase330/radial.csv) at 480 and 960 cells. The calculation extends the constrained second variation of 284. For a conservative lower comparison it permits independent massive screening fluctuations even along the common vector, and drops the nonnegative edge square in the perturbations of $\cos F_i$. It retains the diagonal term $-\tau r^2\cos F_i(L\cos F)_i$. For vacancies use the largest active-neighbour count in this term. Mean perturbations include the metric response. Within-group deviations have zero linear metric source in the symmetric groups. Rigid relative turns leave the degrees unchanged and can only increase the initially zero squared cross product. Positive radial estimates and this rotation check do not exclude fragmentation.

The [channel comparisons](../data/phase330/channels.csv) keep every site degree. Positive cost favours the centred core. Negative cost establishes a cheaper endpoint, without a decay time.

| Flat parent | Separated endpoint | Energy change |
|---|---|---:|
| Unit | Twelve positive singles | −0.027053 |
| Four positive sites | Four positive singles | −0.002451 |
| Mixed one-third | Twelve singles | +0.000561 |
| Mixed one-third | Opposite groups of eight and four | +0.014507 |
| Mixed one-third | Four opposite pairs plus four singles | **−0.001332** |
| Neutral | Twelve singles | +0.004014 |
| Neutral | Six opposite pairs | +0.001175 |

The [pair matching](../data/phase330/pairs.csv) assigns distinct adjacent positive and negative sites. Within each pair superpose two single-site solutions at one centre. Its relative vector cross term and removal of two active-to-vacuum scalar edge costs lower the energy. Separate the different pairs and remaining singles to infinity. These trial endpoints are upper bounds on relaxed fragmentation energies. The negative mixed result suffices to rule out global minimality in flat space. Positive results for the neutral core leave open cheaper shapes. We did not solve gravitating pairs. The unit core still costs 0.01275 more than twelve separated singles at gravity 0.10.

## H. Particle physics benchmark

[interpretation] The [Particle Data Group review of free-quark searches](https://pdg.lbl.gov/2024/reviews/rpp2024-rev-free-quark-searches.pdf) describes the one-third and two-thirds charge magnitudes of quarks and the absence of observed freely propagating quarks. The model also permits one-twelfth and one-quarter relative to its common winding. Identifying that winding with elementary electric charge is an additional assumption. No colour gauge dynamics, quantum confinement, spin assignment or experimental particle identification has been derived. The common coupling remains a free normalisation.

[conjecture] The next discriminator is whether the internal field really has twelve independent topological degrees. Derive which boundary sectors survive the underlying geometric construction before adding any force law. A finite local alignment energy alone leaves the isolated-site construction intact.

Run **python -B scripts/phase330.py** from the repository root with NumPy and SciPy.
