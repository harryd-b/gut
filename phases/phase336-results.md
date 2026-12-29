# Phase 336 | How the neutral core responds to separation

[Plan](phase336-plan.md) · [Calculation](../scripts/phase336.py) · [Phase 335](phase335-results.md)

**[interpretation] The lowest energy found rose across all 25 sampled intervals. As the centres moved apart, the nine secondary harmonics faded.** Holding their amplitudes fixed substantially overestimates the energy cost along this path.

![Finite separation energy and mean restoring force](../data/phase336/binding.png)

## A. A specific separation experiment

Use the flat neutral solution of 333 and the forward, mean-current, relaxed shift from the [fine modes of 335](../data/phase335/modes.csv). Let a be its unit Euclidean displacement vector with zero sum. The ten centres lie on the z axis at $D(a_j-a_1)$. The primary remains at the origin. D is the norm of the shifts after subtracting their mean. It differs from any particular pair distance. The largest pair separation is about $1.148D$.

We chose this path because it was the easiest infinitesimal relative shift after relaxing the turns for this ordering. We do not minimise over centre arrangements at each D. All quantities are dimensionless. Gravity is off.

## B. Finite quaternion products

At each point evaluate every factor about its own centre. Rotate each secondary hedgehog around z, keeping the primary orientation fixed by common rotation symmetry. Multiply the ten signed factors in forward order. With scalar and axial components w,z, log radius y and polar cosine $\mu$, the degree per dy and normalised solid angle is

$$
j_i=\frac{2}{\pi}(w_y z_\mu-w_\mu z_y).
$$

This determinant applies at finite displacement by the axial symmetry argument of 334. The calculation uses eighth-order radial differences and Legendre collocation in angle. We monitor the twelve integrated degrees against their signed unit values without renormalising the density.

## C. Solve the fields again at each trial

[proved] Expanding in $\sqrt{2\ell+1}P_\ell(\mu)$ with angular measure $d\mu/2$, the static radial operator is $-\partial_y r\partial_y+r[\ell(\ell+1)+m^2r^2]$. Substitution $v=\sqrt r\,V$ gives

$$
[-\partial_y^2+(\ell+1/2)^2+m^2r^2]v=j_\ell/\sqrt r.
$$

Use m zero on the site mean and m one on its orthogonal complement. For each channel the energy is the integrated source times potential divided by $8\pi$, summed over multipoles and averaged over sites. The inverse operators are precomputed on a log grid padded by at least 13 at each end with zero exterior source and homogeneous outermost data. This retains the vacuum field outside the source grid. The gradient energy of each factor is integrated about its own centre using the normalisation of 333.

## D. What can relax?

The frozen comparison translates the Phase 333 profiles with axes fixed. The variational family has 19 real coordinates. Nine signed amplitudes multiply the common secondary radial profile H, nine turns rotate their axes, and one coefficient multiplies the difference between the isolated and relaxed primary profiles. Thus the isolated primary with all secondary amplitudes zero is available at every D. No alignment potential is added. General radial shapes and nonaxial distortions remain outside this family.

[interpretation] Selected rows from the [fine curve](../data/phase336/curve.csv) follow. RMS is the root mean square of the nine amplitude multipliers.

| D | Frozen mass | Relaxed mass | Secondary RMS |
|---:|---:|---:|---:|
| 0 | 0.142878 | 0.142878 | 1.000 |
| 0.5 | 0.146621 | 0.145823 | 0.883 |
| 1 | 0.155083 | 0.149630 | 0.690 |
| 2 | 0.168659 | 0.153784 | 0.402 |
| 4 | 0.178272 | 0.155548 | 0.199 |
| 8 | 0.179979 | 0.156038 | 0.064 |

## E. Near and far checks

The estimate $2[M(0.015)-M(0)]/0.015^2$ gives 0.027895, compared with 0.027897 from the independent Hessian in 335. At D equal to 8, the relaxed value lies about 0.000051 below the isolated primary mass 0.156090. The frozen comparison is already close to the frozen infinite separation mass 0.179965. Those two endpoints describe different physical constraints.

[proved] At pairwise infinite separation, secondary profiles of zero amplitude minimise their own nonnegative isolated costs. The model permits this because each secondary has zero winding. This argument alone gives no uniqueness theorem for the optimised primary shape.

## F. Search for a displaced equilibrium

The [coarse search](../data/phase336/coarse.csv) uses BFGS with automatic gradients. It continues outwards, tries the isolated primary and, from D equal to 0.3, tests two more orientations. One selects zero or pi for each turn using the larger absolute amplitude derivative at vanishing amplitude. The other spreads the turns across four radians. A return sweep tests the best neighbouring solution from larger D. The fine solve starts from the lowest coarse result at each D.

Different starts can give different stationary candidates. Compare the spread column on the coarse grid. We report the lowest sampled energy at each D. This procedure does not guarantee a single continuous branch or a global minimum.

[interpretation] The [mean inward force](../data/phase336/force.csv) is the interval energy increase divided by its width. Its largest sampled value is about 0.00920 between D of 0.5 and 0.6. It falls to about 0.000045 between 7 and 8. This is a generalised force along the prescribed path. The sampled curve shows no second minimum. Narrow extrema between samples remain possible.

## G. Resolution and an overshoot

The grid spans $-7\le y\le3.8$. We increased radial and angular counts from 181 × 32 to 361 × 80. The largest change in relaxed energy was $7.6\times10^{-9}$ or less. Maximum absolute site degree error on the fine grid was below $2.4\times10^{-8}$ for relaxed states but reached $3.41\times10^{-4}$ for frozen states.

The [third grid](../data/phase336/refinement.csv) re-evaluated eight points at 721 × 160 with parameters held at the fine solutions. The largest change was below $9\times10^{-11}$ for relaxed energies and $7.1\times10^{-8}$ for frozen energies. At D equal to 8, the frozen degree error fell to $3.46\times10^{-6}$. The grids share the same source domain and radial templates. These comparisons measure discretisation sensitivity only.

[interpretation] The refined frozen value 0.17997954 exceeds the [infinite limit](../data/phase335/separation.csv) 0.17996478 by about 0.00001476. If this ordering holds, continuity requires a turnover of the frozen curve somewhere beyond D equal to 7, where it is still below the limit. The calculation does not locate the maximum. This small effect belongs to a constrained family whose secondary profiles are forced to persist.

## H. Physical interpretation

The energy difference between the coincident state and the isolated primary is about 0.013211 in model units. That is about 9.25% of the coincident mass. The frozen limit gives a much larger 0.037086. The distinction matters because the nine harmonics can diminish while the primary keeps its winding. The result supports a picture in which the primary induces secondary structure where it is energetically useful. We have no demonstration of nine independently stable constituents, a physical dissociation threshold, a real-time decay process or a prediction of the fine-structure constant.

[conjecture] A decisive follow-up is to let secondary profiles redistribute between the original core and their displaced centres. Constrain separation by a moment of their actual gradient energy. This avoids assigning a meaningful centre to a harmonic whose amplitude has vanished.

Run **python -B scripts/phase336.py** from the repository root with NumPy 2, SciPy, Matplotlib, PyTorch and the Phase 335 inputs. The calculation used double precision on CUDA. The CPU path is untested.
