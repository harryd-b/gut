# Phase 335 | Can the neutral harmonics separate?

[Plan](phase335-plan.md) · [Calculation](../scripts/phase335.py) · [Phase 334](phase334-results.md)

**[interpretation] The neutral core resists small relative displacements even when the axes can turn. The ten frozen profiles also cost more energy at infinite separation.** These tests leave intermediate separations and general changes of shape open.

## A. Move the ten centres

Use the flat, relaxed [Phase 333](phase333-results.md) solution with equal product stiffness, unit vector couplings, unit Proca mass and no extra locking. Translate factor j by $\epsilon a_j$ along z and rotate its target by $\epsilon b_j$ about z. The common factor stays at the identity. Each individual gradient integral is invariant. The restoring force comes entirely from the change in field energy.

[proved] Simultaneous spatial and target rotations leave the background invariant. The quadratic blocks between vector parameters therefore have spatial part proportional to the identity. The axial calculation tests three equivalent copies of the Hessian, including translation and rotation mixing. Flat space preserves the common translation symmetry.

## B. Calculate the source

[proved] With $y=\ln r$, $\mu=\cos\theta$ and scalar and axial product components w,z, the site density per dy and normalised solid angle is $2(w_yz_\mu-w_\mu z_y)/\pi$. Use signed angles $f_j$, total t, preceding sum $L_j$ and radial derivatives $g_j$. At first order $\delta w=\mu W$ and $\delta z=\mu^2 D+(1-\mu^2)E$ with

$$
W=\sin t\sum_j g_j a_j,\quad D=-\cos t\sum_j g_j a_j,
$$
$$
E=\sum_j\sin f_j\left[b_j\sin(2L_j+f_j-t)-\frac{a_j}{r}\cos(2L_j+f_j-t)\right].
$$

Differentiating the determinant gives dipole coefficient
$$
d=\frac{2}{\pi}\left[\sin t\,W_y-\cos t\,t_y W+2\sin t\,t_y(E-D)\right].
$$

For the second enclosed charge variation, integrate the determinant over the ball and vary its boundary term $\langle\delta w\, z_\mu-w_\mu\delta z\rangle$. This gives
$$
\delta^2 Q=\frac{2}{3\pi}\left[3\sin t\langle\delta^2 w\rangle+W(D-4E)\right].
$$

The code expands the scalar product using the shifted radius $\sqrt{r^2-2r\mu\epsilon a_j+\epsilon^2a_j^2}$. The first tangent components of the displaced axis are $\sin\theta(a_j/r,b_j)$ in the polar and azimuthal directions. Their dot product supplies the cosine term of 334 and their oriented area supplies the mixed sine term. Section G checks both variations without this expansion.

## C. Recompute the fields

Use the dipole solver of 334 with A and N equal to one. The background curvature is the integral of $(q(T)+h)\langle s_i\delta^2Q_i\rangle/r$ over dy with site average and primary signs $s_i$. Add the positive dipole response of the massive complement and, for the mean current, the photon. Divide by $4\pi$ for mass curvature. The direct photon current stays zero. All results are in model units.

## D. The two common motions

[interpretation] Before projection the maximum absolute row sum over translation columns fell from about $8.24\times10^{-6}$ to $2.30\times10^{-6}$ for forward order. The common rotation residual was below $10^{-12}$. Translation requires cancellation between the background and induced fields. This check exposed derivative errors during development. The final implementation uses $g_y=r\nabla^2 f-2g$ and checks both symmetries on every run.

## E. Can turning release the displacement?

Project out both common motions. Write the remaining Hessian in translation, mixed and rotation blocks A,B,C. All tested C were positive definite. Minimising over turns at fixed shift gives $A-BC^{-1}B^T$. This compares shifts at fixed displacement norm without assigning a physical conversion between lengths and angles.

[interpretation] Fine-grid minimum curvatures with the mean photon current follow. The joint column uses the Euclidean norm of the concatenated dimensionless parameters. Its sign is meaningful under rescaling, its magnitude depends on that convention.

| Order | Shift alone | Shift with turns relaxed | Joint minimum |
|---|---:|---:|---:|
| Forward | 0.027948 | 0.027897 | 0.001943 |
| Reverse | 0.027948 | 0.027897 | 0.001943 |
| Primary moved four places | 0.028007 | 0.027606 | 0.001610 |
| Seeded permutation | 0.028881 | 0.028171 | 0.001624 |

The [weakest directions](../data/phase335/modes.csv) include both the joint eigenvector and the optimal turn for a unit relative displacement. These are static curvatures, not oscillation frequencies.

## F. Does the ordering decide the sign?

[interpretation] All [nine cases](../data/phase335/curvatures.csv) had zero negative eigenvalues among 18 relative directions per axis. The direct current gave relaxed minima from 0.027605 to 0.028170. Reversal flips the mixed block and preserves both diagonal blocks. Averaging forward and reverse currents before solving removes the mixed block. Its relaxed shift minimum is 0.027948. The sign survives these choices. Neither the ordering nor the electromagnetic coupling is selected.

## G. Independent verification

[interpretation] Two domains ending at 40 and 80 used 800 and 1600 log intervals starting at 0.0002. Relative changes in the four minimum curvatures were below $8\times10^{-6}$. The [direct calculation](../data/phase335/checks.csv) rebuilt all shifted quaternion products at 19 log radii from −2.7 to 0.3 and 12 angular quadrature points. It used spatial complex-step derivatives with the profile tangent and symmetric displacements of 0.0001 along both weak directions for all four orders. Absolute discrepancies were below $8.4\times10^{-8}$ for the dipole and $3.0\times10^{-5}$ for the second monopole density. These checks cover source variations rather than an independent full field solver.

## H. Infinite separation and the physical conclusion

[proved] At pairwise infinite separation the frozen profiles have the same total gradient energy. Their decaying tails cease to overlap, leaving isolated balanced site sources. The massive cross energies vanish and each isolated photon source is zero. This limit assumes all distances diverge together.

[interpretation] The [monopole calculation](../data/phase335/separation.csv) solves the screened radial equation separately for the combined profile, primary and one secondary. The combined field energy agrees with the original potential integral within $10^{-7}$. The primary alone costs 0.096889 in field energy versus 0.059804 for the combined profile. Each isolated secondary contributes only about $1.10\times10^{-7}$ in field energy. Overlap substantially reduces the primary field cost.

| Configuration | Total mass | Excess above relaxed core |
|---|---:|---:|
| Coincident relaxed core | 0.142878 | 0 |
| Frozen shapes infinitely far apart | 0.179965 | 0.037086 |
| Secondary profiles removed, primary re-solved | 0.156090 | 0.013211 |

The last row is a restricted comparison. The nine secondary profiles have zero winding and can fade away. The isolated primary can recruit them again. Neither excess is a measured dissociation threshold. Positive curvature and higher endpoints still permit a lower intermediate state. No gravitational response or general stability theorem is claimed.

[conjecture] Next follow a finite displacement along the weakest relaxed shift, re-solving the fields and allowing the secondary amplitudes to change. Check whether a displaced minimum appears before the separated limit.

Run **python -B scripts/phase335.py** from the repository root with the Phase 334 dependencies.
