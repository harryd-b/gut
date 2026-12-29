# Phase 334 | Can the neutral core lower its energy by twisting?

[Plan](phase334-plan.md) · [Calculation](../scripts/phase334.py) · [Phase 333](phase333-results.md)

**[interpretation] The relaxed neutral core resisted every independent rigid turn and radial twist tested. Its predicted electric dipole response depends on the rule for combining the harmonics.** Reversing the product flips the induced dipole while preserving the rigid energy spectrum.

## A. Independent rotations

Use the positive product stiffness, currents and units of 333. Keep the common factor at the identity. Write the ten other factors at site i as $(\cos f_j,\sin f_j R_j\hat r)$, absorbing the site signs and secondary profile signs into the angles. Their sum is $t_i=s_i T$ with $s_i=S_{i1}$ and $T=F+3H$. Each $R_j$ rotates through $\epsilon b_j(y)$ around z, with $y=\ln r$. We include no additional alignment energy.

[proved] Combined spatial and target rotation symmetry makes the quadratic form proportional to the identity in the three rotation axes for each pair of factors. One axis therefore tests all three. Rigid turns preserve each individual gradient energy. A common rigid turn is an exact symmetry of the site products under conjugation.

## B. Site currents

[proved] Let w and z be the scalar and axial quaternion components of a site product and $\mu=\cos\theta$. Axial equivariance gives the degree density per dy and normalised solid angle as

$$
q_y=\frac{2}{\pi}(w_y z_\mu-w_\mu z_y).
$$

This follows by using w, z and the transverse azimuth as coordinates on the unit three-sphere. The azimuth has derivative one with respect to the spatial azimuth. At alignment $w=\cos t_i$, $z=\mu\sin t_i$. Write $L_j$ for the angle sum preceding j. Differentiating the product gives

$$
\delta w=0,\quad \delta z=(1-\mu^2)Z_i b,\qquad
Z_{ij}=\sin f_j\sin(2L_j+f_j-t_i).
$$

Hence $\delta q_y=\mu d_i$ with $d_i=4\sin(T)T_y Z_i b/\pi$. The two site signs in the derivative of $\cos t_i$ cancel. The first energy variation integrates to zero.

Write $\delta^2w=(1-\mu^2)b^TW_i b$. The diagonal entries are $\sin f_j\sin(t_i-f_j)$. For j preceding k, the off-diagonal entries are $-\sin f_j\sin f_k\cos(t_i-f_j-f_k-2B_{jk})$ where B sums the intervening angles. Integrating the determinant over the polar angle gives the second variation of enclosed charge $4\sin(t_i)b^TW_i b/(3\pi)$. The axial second variation vanishes at the poles. The integration constant is zero at the centre.

## C. Field response

[proved] With the metric of 333 held fixed, the static dipole potential obeys

$$
\mathcal L_m v=-\partial_y[(r/A)\partial_y v]+\frac{r(2+m^2r^2)}{AN}v=d.
$$

Use the site mean of d for the photon with m zero, and subtract it for the massive fields with m one. The direct photon prescription has zero photon source here. The field response adds the positive form $\int\langle d\,\mathcal L_m^{-1}d\rangle dy/3$ for each projected sector, with site average and angular factor $1/3$. The code uses zero potential at both radial cutoffs.

The remaining curvature, after integration by parts against the background potential, is

$$
\int dy\left[\frac{4A(q(T)+h)\sin T}{3\pi r}b^T\langle W_i\rangle b+
\frac{2rAN}{3}\sum_j\sin^2 f_j\,(\partial_y b_j)^2\right].
$$

Divide both contributions by $4\pi$ for mass curvature in the earlier units. The gradient term follows from averaging $|\hat z\times\hat r|^2$. No dipole feedback has been counted twice.

## D. Relative rigidity

[interpretation] With the common direction removed, the nine rigid eigenvalues per axis were positive. For forward order the flat mean-current spectrum ranges from 0.001945 to 0.027468 per unit squared rotation norm. The common vector was annihilated separately by the background and both response matrices to absolute tolerance $10^{-10}$ before mass normalisation. The [softest modes](../data/phase334/softest.csv) use unit Euclidean norm and have arbitrary overall sign.

## E. Radial twists

[interpretation] Add thirteen piecewise linear hats per factor centred every 0.5 in log radius from −4 to 2, each extending 0.5 on either side. This leaves 139 directions per axis after removing the rigid symmetry. The forward flat minimum was $3.16\times10^{-8}$ in coefficient norm. That small number depends on the basis and the weak tails. It is not a physical frequency or evidence for a finite spectral gap.

The local background matrix was positive semidefinite to roundoff on the sampled fine grids (minimum above $-6\times10^{-17}$). Together with the positive gradient and field terms this gives a separate check on the sign. Pointwise positivity between samples has not been proved.

## F. Electric signature and ordering

[interpretation] The [flat dipole calculation](../data/phase334/dipole.csv) integrates $p_z'=\int r\langle d\rangle dy/3$. This is the linear coefficient of the induced charge moment. The corresponding leading far potential is $\epsilon p_z'\cos\theta/(4\pi r^2)$ in unit coupling conventions. The unperturbed core has no photon field.

| Product order | Minimum rigid curvature, direct | Minimum rigid curvature, mean | Maximum absolute dipole slope, mean |
|---|---:|---:|---:|
| Forward | 0.001944 | 0.001945 | 0.09100 |
| Reverse | 0.001944 | 0.001945 | 0.09100 |
| First factor shifted four places | 0.001551 | 0.001612 | 0.02940 |
| Seeded permutation | 0.001565 | 0.001637 | 0.05171 |

The maximum is over unit rigid rotation vectors in model units. For the softest forward mode the absolute slope is only 0.00121. The direct current gives zero for every turn because the common factor stays fixed.

[proved] Reversal exchanges the preceding and following angle sums. Z changes sign while W is unchanged. Averaging the forward and reverse **currents before solving** therefore eliminates the entire linear dipole response, including the massive dipoles if those currents are also averaged. The remaining rigid curvature in that paired model is the background column of the [curvature table](../data/phase334/curvatures.csv), 0.001420 for the flat forward pair. Averaging energies instead would retain the response. A microscopic ordering law is required for a definite dipole prediction.

## G. Temporal warping

[interpretation] The forward mean-current calculation on the self-gravitating profiles gives the following fixed-metric results.

| Gravity | Central lapse from 333 | Least rigid curvature | Least twist curvature |
|---:|---:|---:|---:|
| 0 | 1.0000 | 0.001945 | 3.16e-8 |
| 0.05 | 0.8323 | 0.001619 | 1.94e-8 |
| 0.10 | 0.6586 | 0.001304 | 1.13e-8 |

Rigid curvature falls about 33% across the scan. Both profiles and geometry change, so this cannot be assigned solely to clock slowing. A dipolar stress perturbation may source the metric. These calculations omit that response at nonzero gravity.

## H. Checks and limits

[interpretation] The two runs use 800 and 1600 log intervals from 0.0002 to 40 and 80 respectively, rebuilding the profiles on the two domains of 333. Across all orders and gravity values the minima changed by less than 0.065% and the maxima by less than 0.60%. An [independent Jacobian calculation](../data/phase334/jacobian.csv) uses direct quaternion multiplication, complex-step spatial derivatives, 16 angular nodes and centred turns of 0.0004 radians. Maximum absolute discrepancies were below $1.8\times10^{-7}$ for the dipole density and $1.0\times10^{-7}$ for the second monopole density.

The tests cover infinitesimal rotations of the ten occupied factors. They leave relative translations, angular shape changes, mixing with other perturbations, finite turns and full gravitational stability open. The positive background curvature persists even with the linear photon response removed. This test supplies no selection rule for the fine-structure constant.

[conjecture] Relative displacements of the ten centres are the next test. They preserve individual flat gradient energies and can mix with other dipole perturbations. Remove the common translation and test the combined displacement and rotation Hessian.

Run **python -B scripts/phase334.py** from the repository root with NumPy 2, SciPy and the Phase 333 dependencies.
