# Phase 318 | Strong spacetime twisting and external mass

[Plan](phase318-plan.md) · [Code](../scripts/phase318.py) · [Tables](../data/phase318/) · [Electron baseline](phase317-results.md)

**[interpretation] Small external mass alone does not bound dimensionless clock slowing in classical gravity.** A compact rotating geometry can be scaled down with its mass. At electron mass this example needs a core scale of $6.76\times10^{-58}$ metres and carries only $4.38\times10^{-46}\hbar$ of angular momentum at the reference rotation. It requires a distributed stress. It does not establish a self-sustaining spacetime particle.

![Dragging and equatorial light rings. Filled points are radially stable and open points unstable.](../data/phase318/twist.png)

## A. Which possibilities were excluded?

[interpretation] The [169](phase169-equations.md) and [317](phase317-results.md) spherical lapse calculations suppress axial shift. [294](phase294-results.md) and [315](phase315-results.md) retain the shift at first order and cannot decide finite rotation. Here the spatial slices still have round spheres, the shift is radial times an axial Killing field, and the metric is stationary with one regular centre and one asymptotically flat end. There is no independent topological handle, time identification or rotating quadrupole. Differential dragging is one precise meaning of twist.

[proved] For a globally regular stationary asymptotically flat vacuum with a complete spatial slice, no inner boundaries or extra ends, integrating the Killing identity gives zero Komar mass since the Ricci tensor vanishes. With the usual stationary ADM equality and positive mass rigidity, the geometry is flat. This is the [stationary vacuum obstruction](https://academic.oup.com/book/56195/chapter/443486967). It does not decide time-dependent or other boundary conditions. Consequently the following construction explicitly accounts for its source.

## B. A finite-amplitude solution with inferred matter

[interpretation] Set $G=c=1$ and choose the core length equal to the geometric ADM mass M. Below, r and t are divided by M and $j=J/M^2$. Choose a smooth mass profile and a distributed angular momentum with cumulative fractions $(ru)^3$ and $(ru)^5$, where $u=(1+r^2)^{-1/2}$. These profiles are assumptions. They give a regular centre and noncompact decaying matter. Put

$$ds^2/M^2=-N^2dt^2+dr^2/f+r^2[d\theta^2+\sin^2\theta(d\phi-wdt)^2],$$
$$f=1-2u(1-u^2),\quad d\log N/du=-1/f,\quad dw/du=6ju^2N/\sqrt f,\quad N(0)=1,\ w(0)=0$$

where the last two data are at u=0 (spatial infinity). The lapse condition makes the nonrotating radial pressure zero. Hold f and N fixed across the spin scan. This changes the supporting matter. The construction is exact in j, including the squared shift, with $w\sim2j/r^3$.

[proved] In the orthonormal frame normal to the time slices define $s=\sin\theta$, $d=6u^5$, $a=(1-f)/(4f)$, $h=9j^2r^4u^{10}s^2$. In units $8\pi M^2 T_{\hat a\hat b}$ the required density, pressures and positive azimuthal momentum convention are

$$(\rho,p_r,p_\theta,p_\phi,P)=(d-h,h,da-h,da-3h,15jrsu^7\sqrt f),\qquad T_{\hat0\hat\phi}\propto-P.$$

These follow by substitution into the Einstein tensor. The quadratic term is $h=fr^2s^2(w')^2/(4N^2)$ and the momentum follows from $-s\sqrt f(r^4\sqrt f\,w'/N)'/(2r^3)$. Conservation follows from the Bianchi identity. This is an inverse solution, with no supplied constitutive law explaining how a winding creates or maintains this stress.

[interpretation] A separate [coordinate Ricci calculation](../data/phase318/einstein.csv) differentiates the metric numerically, forms Christoffel symbols and transforms the Einstein tensor to the normal frame. The maximum absolute component discrepancy across 18 checks was below $6\times10^{-9}$.

## C. Which clock slows?

[proved] At fixed radius and latitude, $d\tau/dt=\sqrt{N^2-r^2s^2(\Omega-w)^2}$. The normal observer follows $\Omega=w$. At the equator a guided null circuit returns to a fixed observer in $t_\pm=2\pi r/(N\pm rw)$ when $r|w|<N$. Multiply the difference by the fixed observer's clock rate for its local reading. These guided paths need not be geodesics.

[interpretation] At r=1, j=0.25, the [normal and fixed rates](../data/phase318/clocks.csv) are 0.148974 and 0.105732. The two travel times are 24.745 and 142.713 in units $GM/c^3$, with signed proper difference −12.473 in the same units. At zero spin both times are 42.176. **The central rate 0.083271 is unchanged when rotation is removed.** Compactness supplies the central redshift in this family. The large directional difference comes from the shift. A missing fixed-observer entry inside an ergoregion means that observer is inadmissible.

## D. Returns and finite-frequency leakage

[proved] For equatorial null rays with angular momentum sign $\eta$, the future branch has $E/|L|=N/r+\eta w$ at radial turning points. Extrema are circular orbits. A minimum is radially stable at fixed conserved momenta. The sign of the derivative is the sign of $(1-f)/(2f)-1-6\eta j r^3u^5/\sqrt f$.

[interpretation] At j=0 the inner [light ring](../data/phase318/rings.csv) has radius 0.903 and period 42.62. At j=0.25 the counter-rotating inner orbit has radius 0.751 and period 210.58, while the co-rotating orbit has radius 1.218 and period 25.15. Each has an outer unstable partner. Return in space advances time. A null ray carries no proper clock.

[proved] Substituting $\Phi=e^{-ikt}Y_{\ell m}U(r)/r$ into the minimally coupled test scalar equation gives, with $B=N\sqrt f$ and $dx=dr/B$,

$$U_{xx}+\left[(k-mw)^2-N^2\ell(\ell+1)/r^2-BB'/r\right]U=0.$$

The Wronskian flux is constant for real k. Regularity at the centre sets this flux to zero. A purely outgoing positive-frequency wave at infinity has positive flux for nonzero amplitude. A source-free regular real-frequency mode therefore cannot continually radiate to infinity while maintaining constant amplitude.

[interpretation] For the [barrier test](../data/phase318/waves.csv), integrate an outgoing impedance $U_x=ipU$ from the outer radius, with p the local positive square root of the bracket. Decompose at the inner ray into local outward and inward flux waves. Report transmitted flux divided by local outgoing flux. This specifies a scattering diagnostic. It is not a resonance lifetime or the evolution of a gravitational perturbation. Use $m=-\ell$ for positive j, reverse m with j. Each run has three turning points. At matched $k/\ell=0.18$ the fractions are

| Angular order | Static | j=0.25 |
|---:|---:|---:|
| 4 | 1.31 × 10⁻⁵ | 2.65 × 10⁻³ |
| 8 | 3.00 × 10⁻⁸ | 4.79 × 10⁻⁴ |
| 12 | 7.04 × 10⁻¹¹ | 8.11 × 10⁻⁵ |

[interpretation] The [pilot](../data/phase318/pilot.csv) used different frequencies, 0.20 and 0.145 per angular order respectively. That comparison gave the opposite ordering. Neither comparison establishes a general rotation law. Doubling the outer radius from 60 to 120 changed the matched fractions by less than 0.011% relatively. Long spatial returns alone cannot establish maintenance. There is no tensor wave or matter perturbation equation supplied by the inverse stress construction.

## E. What pays for the twist?

[proved] Read the ADM mass from $r(1-f)/2\to1$ and angular momentum from $-r^4\sqrt f\,w'/(6N)=j(ru)^5$. The Hamiltonian constraint splits the mass derivative into the angular integrals of density and extrinsic curvature. With $z=\sqrt{1-u^2}$ their integrands in increasing u from 0 to 1 are $3zu-L$ and $L=3j^2z^5u^2$. The azimuthal momentum integral is $\int_0^1 5jz^3u\,du=j$. In the stationary Komar volume integral the density plus pressure correction $-4LN/\sqrt f$ cancels the shift contribution $2w(5jz^3u)$ by integration by parts. The zero-spin Komar term integrates to one.

[interpretation] At j=0.25 the [constraint budget](../data/phase318/budget.csv) is 0.988495 plus 0.011505. The Komar budget is 1 − 0.028432 + 0.028432. All integrated totals agree with surface values within $10^{-10}$. These are two decompositions of the same mass, not additive reservoirs. The split depends on slicing. Holding total mass fixed reduces the matter contribution. We have no fixed-matter sequence from which to infer work done spinning up the object.

## F. Can mass approach zero?

[proved] Dilating all lengths and times by a positive factor scales M by that factor, J by its square, and stress and orthonormal curvature by its inverse square. Dimensionless rates and the energy-condition inequalities are unchanged. Each positive scale is regular. The limit at zero is singular. This rescaling also changes the physical source and need not be available in a particular matter theory.

[interpretation] Using [CODATA](https://physics.nist.gov/cuu/Constants/Table/allascii.txt), the [scale test](../data/phase318/scales.csv) gives $R=GM/c^2$, $J/\hbar=j(M/m_P)^2$. At electron mass the core scale is $6.76\times10^{-58}$ m, only $4.19\times10^{-23}$ Planck lengths. Classical extrapolation there is not a controlled electron prediction. Holding the [317](phase317-results.md) length 6.627 fm at this compactness instead costs $9.80\times10^{42}$ electron masses. This length is a calibration, not an observed electron radius.

At electron mass, identifying classical axial J with a spin projection $\hbar/2$ would require $j=2.85\times10^{44}$. Already at $r=1$ on the equator $\rho<0$ for $j^2>2^{5/2}/1.5$. At j=0.25 matching that projection requires $\sqrt2$ Planck masses. This tests that identification only. Classical rotation does not derive quantum spin.

## G. Admissibility and stability

[proved] The minimum f is $1-4/(3\sqrt3)>0$, N is positive, and $g^{tt}<0$ everywhere. Global t is a time function, excluding closed causal curves. Outward null paths with $d\phi/dt=w$, $dr/dt=B$ escape to the asymptotic region, so no event horizon encloses the core. The ergoregion condition is $r|w|\sin\theta>N$.

[interpretation] The equatorial threshold is $|j|\simeq0.310612$. At 0.25 the maximum ratio is 0.805. At 0.4 it reaches 1.288, with equatorial ergoregion from 0.399 to 1.115. The inner counter-rotating branch has negative Killing energy there. A horizonless ergoregion is a serious [scalar instability warning](https://arxiv.org/abs/1608.02035). We do not infer a growth rate. At 0.25 the timelike stationary Killing vector permits a positive conserved test-scalar energy. Stable trapping can delay decay. Neither fact establishes stability of the coupled source and metric.

[interpretation] For an azimuthal boost to the local rest frame require $\rho+p_\phi>2|P|$. Then rest energy is $(\rho-p_\phi+\sqrt{(\rho+p_\phi)^2-4P^2})/2$. Check it against both transverse pressure magnitudes and require $\rho\ge p_\phi$. All sampled margins are positive for 0, ±0.25 and ±0.4 on 10,001 radii and 65 latitudes in sine, normalised by d. The j=1 control violates the null condition. These are sampled tests, not a proof of causal material evolution.

## H. Reversal and decision

[proved] Under $j\to-j$, N, f, density, pressures and mass are unchanged. Momentum, angular momentum, shift and signed guided delay reverse at fixed external axes. The two ray labels exchange. The exterior shift scales as $2j/r^3$. Its directional coupling disappears for a resting zero-angular-momentum probe at first order. It does not supply an orientation-independent charge-odd monopole.

[interpretation] Strong dragging, spatial returns and weak leakage coexist in a regular sourced example. The example fails the electron scale and spin comparison together. It supplies neither an electromagnetic interaction nor a winding mechanism. The missing input for a dynamical test is an independently specified source with evolution equations. In stationary regular vacuum the earlier obstruction applies.

Run `python -B scripts/phase318.py` from the repository root with NumPy, SciPy and Matplotlib.
