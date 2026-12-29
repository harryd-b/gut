# Phase 322 | Does geometry lock orientation charge to winding?

[Plan](phase322-plan.md) · [Code](../scripts/phase322.py) · [Data](../data/phase322/) · [Charge model](phase321-results.md)

**[interpretation] The tetrahedral geometry has a genuine threefold symmetry. Neither that symmetry nor the imposed temporal warping keeps a unit of orientation charge on the core in this test.** A compact neutral core plus a distant charged shell has less energy than the charged trial at equal total charge, degree and axial angular momentum. No evolution or decay rate follows from comparing initial data.

![Shell scaling and the energy comparison at fixed axial momentum](../data/phase322/locking.png)

## A. Independent rotations

[proved] For the angular map n of a winding, the target and active spatial z rotations have tangents $T=e_3\times n$ and $S=-\partial_\phi n$. Their sphere-averaged Gram matrix G tests linear dependence. For the round map $S=-T$. For the axial inverse-cube rational map $S=3T$. A zero determinant for these controls removes an independent collective velocity on that particular shape.

[interpretation] On the [321 tetrahedron](phase321-results.md) the [angular integral](../data/phase322/grams.csv) gives diagonal entries 2/3 and 2, cross term 0.348148 and determinant 1.212127. The positive determinant persists on the vertex axis. The rates influence one another but can be varied separately. A uniform local gauge change must transform A too. These tests use mechanical velocities and a fixed electric generator at infinity, not the gauge phase itself.

## B. Modular time and target rotation

[proved] In the [307](phase307-results.md) active block $X=\Gamma_U$, $\rho=(1+qX)/4$, and the traceless modular generator is $K=-\operatorname{atanh}(q)X$. The target-plane generator is $T_{12}=i\Gamma_1\Gamma_2/2$ up to orientation. The trace of their product vanishes by Clifford parity. The modular state commutes with K, whereas a target turn changes it when U has nonzero components in that plane. An operator rotated by the modular adjoint action has period dividing $\pi/\operatorname{atanh}(q)$. That period varies continuously with the input contrast. [Matrix checks](../data/phase322/modular.csv) cover the vacuum and an equatorial point at three contrasts.

[interpretation] A stationary density can still have evolving observables. The test excludes identifying these local generators by a change of time units. It does not exclude other joint states. No conversion of the modular parameter to a physical circuit time is supplied by the [316](phase316-results.md) construction either.

## C. Temporal geometry and conserved quantities

[interpretation] We use flat space and the [318 metric](phase318-results.md) with spin parameters 0 and ±0.25, outside the ergoregion regime. Its core scale is set to one in the field units of 321. These backgrounds have a common lapse N, radial factor f and different frame rates w. Their external supporting stress is held fixed and excluded from the test-field energies. This choice isolates what these prescribed clocks do and does not solve coupled Einstein–matter dynamics.

[proved] Put $y=\ln r$, $F=2\arctan[(R/r)^{2.5}]$, $a=r^3\sin^2F/(4\pi\sqrt f)$ and let v be the two normal-frame rates multiplying T and S. Write $e_2=(0,1)$ for the spatial rate index. At zero spatial gauge potential and zero magnetic field the initial constraints and matter energy in the Phase 321 units are

$$ (I_3,J_z)^t=\int aGv\,dy,\qquad
E_{\rm motion}=\int a\left[\tfrac12 N v^tGv+w e_2^tGv\right]dy.$$

The normal derivative is $(\partial_t+w\partial_\phi)/N$. The component conjugate to the active spatial turn is therefore the one paired with the shift. A purely electric Maxwell field has no initial momentum density and the degree vertex is metric independent. Redshift multiplies the kinetic form by a positive function and dragging adds a linear term. Neither changes its rank. These are classical momenta, not quantum spin eigenstates.

## D. Charge transport at fixed axial momentum

[proved] Use the degree-zero shell of [321](phase321-results.md) with $\chi=4\sin^4[\pi(r/R_s-1)]/R_s$ on $[R_s,2R_s]$, vacuum elsewhere. Keep the target angle independent of spatial azimuth. Its time derivative gives $I_3=-1$ with $J_z=0$. The charge is independent of beta. For $u=r/R_s$ the inertia for a uniform coordinate rate relative to the shift is

$$\Lambda=\frac{R_s^3}{4\pi}\int_1^2\frac{u^2\sin^2\chi}{N\sqrt f}\,du.$$

The energy terms are $1/(2\Lambda)$, $R_s\int u^2N\sqrt f\,\chi_u^2 du/(8\pi)$ and $\int N Q(r)^2\,dr/(8\pi r^2\sqrt f)$, with enclosed Q normalised to −1 and the exterior tail retained. The radial scalar momentum density vanishes as the angle and amplitude tangents are orthogonal. Dragging contributes zero. As $R_s$ increases, $N,\sqrt f\to1$ and every term falls as $1/R_s$. In this model any change confined to a finite core that leaves these gapless asymptotic waves intact has the same escape channel.

[interpretation] The [shell check](../data/phase322/shell.csv) gives $R_s E=9.63970$ in flat space and 9.63969 in all warped backgrounds at $R_s=10^6$. The initial electric field carries the Gauss tail. This is a fixed-charge sequence of states. It is not a simulation of a shell leaving the core.

## E. Constrained energy and shape

[interpretation] Use $B=-3$ by target inversion and import $\beta=1/6$ only to test the [321](phase321-results.md) partner proposal. Both candidates have $J_z=+1/2$. Charged has $I_3=-1/2$ and neutral has $I_3=+1/2$. Test both alignments of the target axis. Flipping it changes the cross inertia. Optimising only one alignment can substantially exaggerate the splitting.

[proved] Let D be the positive radial unit density $-2\sin^2F F_y/\pi$ and J the positive angular Jacobian of mean three. The charge per dy per normalised solid angle is $-DJ/6+a(T\cdot T\,v_1+T\cdot S\,v_2)$. Expand in normalised harmonics. For each coefficient b the potential equation and gradient energy are

$$-\partial_y[(r\sqrt f/N)\partial_y V]+\ell(\ell+1)rV/(N\sqrt f)=b,\qquad
E_{\rm grad}=\frac1{8\pi}\int\frac{rN}{\sqrt f}(f F_y^2+6\sin^2 F)\,dy.$$

Electric energy is the integrated harmonic pairing of b and V divided by $8\pi$. This follows by minimising electric energy subject to Gauss on that slice. The finite-difference solve uses the symmetric change of variable $\sqrt r V$. At each R minimise the positive quadratic velocity energy plus the linear shift subject to both momentum constraints. The rates use either constants or the span of $1,\tanh(y-\ln R),\mathrm{sech}(y-\ln R)$. Then minimise over R. The flat rigid case at the axial momentum implicit in 321 recovers its two trial energies to relative tolerance $3\times10^{-5}$.

[interpretation] The [core scan](../data/phase322/cores.csv) covers the tetrahedron, alignment of a vertex with the rotation axis and four deformations of the rational-map parameter by ±0.15 along real or imaginary directions. The positive real deformation lowers the best rotating charged energy from 0.376105 to 0.375968 at positive twist. This demonstrates sensitivity to shape. These samples do not locate the full minimum. The order-12 and order-24 scans also halve the radial log step from 0.04 to 0.02 and raise latitude resolution from 40 to 72. Optimised sizes and energies agree within 0.1%.

**[interpretation] Strongest comparison.** Align the threefold axis with the rotation axis. Retain the lower-energy of the two target alignments for each charge. Smoothly cut the neutral profile between radii 100 and 200 with a quintic taper, resolving the velocity constraints again. Place the negative shell at radius 10,000. Its spherical electric field couples only to the monopole of the core, which vanishes outside the neutral support. Matter supports are disjoint. Thus the comparison energies add. Total $(B,I_3,J_z,Q/e)=(-3,-1/2,+1/2,-1)$ on both sides.

| Background | Charged trial | Compact neutral | Shell | Energy saved |
|---|---:|---:|---:|---:|
| Flat | 1.039800 | 1.026380 | 0.000964 | 0.012456 |
| Static curved | 0.341280 | 0.318530 | 0.000964 | 0.021786 |
| Positive dragging | 0.376115 | 0.353853 | 0.000964 | 0.021298 |
| Negative dragging | 0.303446 | 0.280279 | 0.000964 | 0.022204 |

[interpretation] All twelve [comparisons](../data/phase322/comparison.csv) across three shape choices and four backgrounds retain positive savings at both resolutions. The bound concerns those charged trials. A deeper charged minimum, an energy barrier, quantum selection or other conserved observables are not excluded. Only the axial component of spatial angular momentum is constrained. The prescribed rotating metric generally lacks the other rotational symmetries.

## F. What actually closes after three turns?

[interpretation] For the [tetrahedral map](phase321-results.md) compare $n(Rx)$ with $Tn(x)$ for proper rotations. On 64 reproducible sample directions the 120-degree turn about $(1,1,1)$ is matched by a 120-degree target rotation to within $2\times10^{-15}$. The fitted target rotation sends the original z axis perpendicular to itself. A 180-degree z turn preserves the z axis, while a 120-degree z turn fails the [test](../data/phase322/closure.csv). The vertex calculation explicitly reorients the target axis and checks equivariance at every quadrature point, so the threefold operation is compatible with the selected circle there.

[proved] This discrete symmetry compares two rotated descriptions. Its cube gives a full turn of both spatial and target axes. In the odd rotor convention the two minus signs cancel. A sign from an additional electric phase is a separate choice of representation. Neither the finite symmetry nor the modular calculation specifies a rate for traversing this path. A spatial operation of order three cannot by itself set the electromagnetic circle's period.

## G. Does it select the coefficient?

[proved] Even granting an electric period of $6\pi$, the faithful weights satisfy $\beta=k/3-1/2$ with k coprime to three from [321](phase321-results.md). The action of the rotation stabiliser on the classical map is identical at $k=2$ and $k=4$, yielding $1/6$ and $5/6$. For every integer B, the extra phases for these choices agree after the assumed $6\pi$ period. On the particular degree-three sector even the $2\pi$ phases coincide. More strongly, $k=2$ and $k=5$ differ by one in beta and yield the same additional phase on a $2\pi/3$ step for $B=-3$. The [lattice](../data/phase322/periods.csv) has no rule selecting the smallest absolute value or an orientation. The charge spectrum is physically changed by shifting beta.

## H. Physical decision

[interpretation] With the fitted choice, degree +1 and orientation weights ±1/2 reproduce the quark charge pair, while degree −3 gives the lepton pair. The alignment and shell tests add no independent prediction of these values. The charged tangent channel persists, and neither a quantum weak doublet nor a colour representation has emerged. The revised current still fails to protect the charge energetically on these examples.

[conjecture] A useful next test would derive the asymptotic charged spectrum from the microscopic law. A mass gap could remove the arbitrarily cheap shell but must also put its threshold above the energy available to a real decay with the same quantum numbers. The [235 study](phase235-gap.md) already tested an imposed gap. Repeating that scan or increasing local clock slowing alone would not derive one.

Run `python -B scripts/phase322.py` from the repository root with NumPy, SciPy and Matplotlib. The code reads the earlier Phase 321 table for its rigid control.
