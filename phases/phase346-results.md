# Phase 346 | Does equilibrium require maximum information sharing?

[Registered tests](phase346-plan.md) · [Calculation](../scripts/phase346.py) · [Local shape check](../scripts/phase346_local.py) · [Phase 345](phase345-results.md)

**[interpretation] The maximum survives refinement. It describes a comparison across theories. A single resonance at that maximum can change its angle–vector entanglement to first order while its energy changes only to second order.** Neither equilibrium, stability nor the modular state rule selects the peak in this model.

## A. Identify the variation

[interpretation] Use the mean-current theory and charged common solution of [344](phase344-results.md), with the angle versus longitudinal-vector partition of 345. The common vertex b gives $\alpha_{\rm model}=b^2/(4\pi)$ in the fixed convention. Initially the massive pole m and massive vertex v are one. Gravity is held fixed separately on each branch. The radial quadratic vacuum is defined using asymptotic time.

| Test | What changes | What stays fixed |
|---|---|---|
| Theory comparison | b, equilibrium size, mass and vacuum | Massive parameters and winding |
| State variation | Gaussian correlations | Hamiltonian, background and field split |
| Shape variation | Radial profile and the Hessian evaluated on it | Couplings, winding and radial walls |

[interpretation] The fixed-volume argument discussed in [157](phase157-results.md) and [163](phase163-results.md) concerns a spatial region and a geometric entropy term. Here both field species occupy the same space. The full regulated vacuum is pure. No argument in those phases equates the species entropy to a spatial entropy at fixed volume. The equations contain no motion equation for b.

## B. Locate the maximum

[interpretation] Optimise in $\ln b$ on $[0.25,4]$ in b. Verify the sign reversal with offsets ±0.005 in log coupling and compare with a [25-point scan](../data/phase346/scan.csv) at 160 cells. The [peak table](../data/phase346/peak.csv) at 240 cells and scaled outer radius 40 gives

| Gravity | b at entropy maximum | Entropy in bits | b at minimum modular gap |
|---:|---:|---:|---:|
| 0 | 2.0691 | 0.11004 | 2.1631 |
| 0.05 | 1.9922 | 0.11970 | 2.0813 |
| 0.10 | 1.9151 | 0.13023 | 1.9998 |

[interpretation] The peak b moves by less than 0.001 from 100 to 240 cells. At comparable log spacing the change from 160 cells at radius 40 to 172 at radius 80 is below 0.000007. Peak heights are less precise. All twelve runs have negative curvature and both neighbouring values are lower. These are resolved local extrema within the scan. The data do not establish global uniqueness or a continuum maximum.

## C. What cancels?

[interpretation] At gravity 0.10 the two groups of three coupled modes contribute 0.05318 and 0.07704 bits. Their derivatives with respect to $\ln b$ at the total peak are approximately −0.0025525 and +0.0025526 bits. The sum is stationary through cancellation. The smallest finite modular gap still has slope −0.05593. Its minimum occurs about 0.085 higher in b, well beyond the mesh drift. The same separation occurs at the other two gravity settings.

[proved] For reduced occupations $t_j$ the geometric probabilities give $\Delta_j=\ln(1+1/t_j)$. Differentiating the entropy of 345 gives
$$
dS_{\rm bits}=\frac{1}{\ln 2}\sum_j\Delta_j\,dt_j.
$$
This first variation holds at every faithful reduced mode, with decoupled pure spectators omitted. The modular identity permits compensating changes. It demands neither a zero sum nor stationary individual gaps.

## D. Test the quantum state at fixed Hamiltonian

[proved] In mass-normalised coordinates take $H=(p^Tp+q^TW^2q)/2$ with positive W, the vacuum precision. Let D retain just the two off-diagonal angle–vector blocks of W and put $B=W+\epsilon D$. A normalised Gaussian with precision B exists for both signs of small ε. It is related to the vacuum by the canonical linear map on positions $B^{-1/2}W^{1/2}$ and inverse transpose on momenta, as follows directly by transforming the covariance. Substituting $X=B^{-1}/2$ and $P=B/2$ gives the exact energy cost
$$
E(B)-E(W)=\tfrac14\operatorname{tr}(B+W^2 B^{-1}-2W)
=\tfrac{\epsilon^2}{4}\operatorname{tr}(D B^{-1} D).
$$

[proved] Whiten the cross block by its unchanged diagonal precision blocks as in 345 F. Its singular values become $(1+\epsilon)s_j$. Each coupled reduced eigenvalue is $1/[2\sqrt{1-(1+\epsilon)^2s_j^2}]$. The derivative at zero is positive for every nonzero $s_j$. Hence a correlated Gaussian ground state of this form cannot be an unconstrained species-entropy extremum. This holds even at the best b. The perturbation is an allowed nearby state, not spontaneous motion of the vacuum. At exactly fixed minimum energy there is only the ground state, so maximising within that set gives no choice of b.

[interpretation] The [state checks](../data/phase346/states.csv) use the 160-cell optima. For one copy of the g = 2 block at gravity 0.10, ε = ±0.005 moves the entropy from 0.025622 to 0.025398 or 0.025846 bits. Both energy increases are approximately $2.61\times10^{-7}$ in model units. Doubling the step approximately doubles the entropy shift and quadruples the cost.

## E. Test changes of shape at fixed coupling

[proved] In flat space set $F_\lambda(r)=F(e^{-\lambda}r)$. The static energy is $E_\nabla e^\lambda+E_C e^{-\lambda}$ because the two terms scale as radius and inverse radius. Equilibrium therefore gives $E_\nabla=E_C$ with positive second derivative. This holds on the scaled common branch at every b.

[interpretation] The [virial mismatch](../data/phase346/virial.csv) is $1.1\times10^{-10}$ relative. Evaluate the instantaneous quadratic relative-field vacuum on the deformed background with fixed walls. Those fields have no linear source even when the prescribed common profile is displaced. The common shape is held during this diagnostic. The [entropy slope](../data/phase346/shape.csv) at the flat peak is −0.03387 bits per unit log dilation. At b = 1 it is +0.02975. Mechanical equilibrium and stationarity of this entropy are distinct.

[interpretation] **Exploratory follow-up.** The sign change led to a [dilation root](../data/phase346/roots.csv) near b = 1.435 on the fine grid. Its curvature along dilation is +0.0825 bits, a local minimum. Test another degree-preserving displacement by replacing $y=\ln(r/b)$ in F by $y-\epsilon\exp[-(y-\ln 0.4)^2/(2\cdot0.35^2)]$. At the same root the [local slope](../data/phase346/local.csv) is −0.02939 bits per unit ε. It retains its sign across four grids and two step sizes. Thus even the dilation minimum is not stationary under general radial shape changes. These are flat-space, off-equilibrium diagnostics without quantum backreaction.

## F. Check stability and modular consistency

[proved] The reference state always commutes with its own modular generator on its support because the logarithm is diagonal in the same basis. Together with C this supplies no condition selecting a particular b. Stationarity in modular time and stationarity with respect to changing the coupling are independent derivatives.

[interpretation] The [344 stability bounds](../data/phase346/stability.csv) at 160 cells give common margins above 0.39 and relative lower-form margins above 0.48. The lower form drops the massive squares, leaving an expression independent of b in scaled coordinates. By the interpolation argument of 344 E, positivity on these matched grids extends across the peak. There is no radial sign change selecting it. Angular and nonlinear stability remain open.

## G. Can the optimum be moved?

[proved] From 345 D, the mass-normalised stiffness on matched scaled grids takes the form $b^{-2}\widehat H(mb,v/b)$ at fixed gravity. Under
$$
(b,m,v)\longmapsto(\lambda b,m/\lambda,\lambda v),\qquad \lambda>0,
$$
the eigenvectors are unchanged and frequencies divide by λ. Thus X multiplies by λ and P divides by λ. The entire reduced symplectic spectrum, entropy and modular gaps are unchanged. This moves a peak along with the b axis when the massive inputs change. These are physically different theories. It is not a freedom to move the optimum at fixed m and v.

[interpretation] The [parameter controls](../data/phase346/changes.csv) at gravity 0.10 and 160 cells give

| m | v | Peak b | Bits |
|---:|---:|---:|---:|
| 1 | 1 | 1.91487 | 0.12994 |
| 0.8 | 1 | 2.11267 | 0.09353 |
| 1 | 1.25 | 2.17032 | 0.17858 |
| 0.8 | 1.25 | 2.39360 | 0.12994 |
| 1.25 | 0.8 | 1.53190 | 0.12994 |

[interpretation] The joint changes reproduce the predicted shift and preserve the peak height. A separate derivation of the massive inputs would still leave the question of why nature should optimise this particular function.

## H. Decision

[interpretation] Reject maximum species entanglement as a necessary consequence of the tested equilibrium and modular equations. Retain the peak as a property of the specified quadratic model. No fine-structure constant follows. A selection mechanism would have to provide an independent equation comparing theories or a dynamical variable controlling their relative normalisations. Optimising another statistic without such a law would repeat the same problem.

Run **python -B scripts/phase346.py** followed by **python -B scripts/phase346_local.py** from the repository root with the Phase 345 dependencies. The second calculation reads the first calculation's dilation roots.
