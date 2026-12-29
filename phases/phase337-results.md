# Phase 337 | Does the neutral primary induce secondary fields?

[Plan](phase337-plan.md) · [Calculation](../scripts/phase337.py) · [Phase 336](phase336-results.md)

**[interpretation] Yes, as a static response in this model.** Starting with all nine secondary factors exactly at the identity, the energy gradient drives every one away from zero. Independent spatial variations recover the earlier aligned profile. Holding the primary fixed still induces all nine. Removing the massive interaction eliminates the initial drive.

![Reconstructed profile and spatial energy distribution](../data/phase337/induction.png)

## A. Start without secondary structure

Start with the isolated flat degree-one primary from 282, the balanced sign column of 333 and nine identity factors. Keep the common factor at the identity. Use forward multiplication, the mean photon and unit massive complement of 336. The earlier coupled solution is loaded for comparison only. Neither its primary nor its secondary profile enters the trial fields. The zero start has mass 0.156089749 in model units.

## B. Allow redistribution in space

Write each secondary as a unit quaternion in stereographic coordinates

$$
X_j=\left(\frac{1-|v_j|^2}{1+|v_j|^2},\frac{2v_j}{1+|v_j|^2}\right).
$$

[proved] Finite, decaying v keeps each secondary in degree zero because multiplying v by a scalar varying continuously from one to zero contracts the map. The gradient density is $4|\nabla v|^2/(1+|v|^2)^2$. In cylindrical coordinates the azimuthal derivative contributes $(v_\rho^2+v_\phi^2)/\rho^2$ inside the gradient norm.

The nine fields have independent radial cylindrical, azimuthal and axial components. Transverse basis functions vanish on the axis. Gaussian widths range from 0.06 to 6 at the origin with extra lobes centred at $z=\pm0.35,\pm1,\pm1.6$. The primary can change by smooth radial variations proportional to $r\exp[-r^2/(2w^2)]$. The finest calculation has 835 coefficients after conditioning the basis by its gradient norm. No secondary centre or alignment is prescribed. Axial symmetry and a radial primary remain restrictions.

## C. Why a field starts from zero

[proved] In the aligned radial subspace of [333](phase333-results.md), set the secondary angles to zero. The gradient terms of these factors have zero first variation. With $G=S^TS/12$, the screened field contributes to the jth equation a source proportional to

$$
G_{j1}\,q'(F)[q(F)+h]/r^2 .
$$

All nine overlaps have magnitude one third. This already supplies an energy-lowering direction within the larger spatial family. The sign convention of 334 absorbs the relative signs into the site columns. The balanced primary has zero mean photon source, so its photon energy has zero first variation.

[interpretation] The [gradient tests](../data/phase337/response.csv) give norm 0.157614 for each secondary block on the finest basis. The derivative along the normalised downhill secondary direction is −0.47284179951 by automatic differentiation and −0.47284179952 by central differences at step $10^{-6}$. These magnitudes depend on coefficient normalisation. Switching off the massive energy while holding the primary fixed gives zero secondary gradient. This tests the initial driving term only. It does not establish a stable isolated primary in the modified theory.

## D. Independent preparations

[interpretation] [Optimisation results](../data/phase337/relaxation.csv) for the 301 × 48 grid with long tails are below. L-BFGS minimises the static energy and recomputes the projected fields at each step. The disturbed start uses independent random coefficients with fixed seed 337.

| Preparation | Final mass | Secondary energy inside radius 0.8 | Largest absolute axial centroid |
|---|---:|---:|---:|
| Initially absent | 0.142878401 | 84.79% | < 0.000001 |
| Primary held at its isolated shape | 0.147074433 | 77.63% | < 0.000001 |
| Random disturbance | 0.142878401 | 84.79% | < 0.000001 |
| Off-centre start | 0.142878401 | 84.79% | < 0.000001 |
| Off-centre constraint maintained | 0.148954749 | 60.23% | 0.351174 |
| Constraint released | 0.142878401 | 84.79% | < 0.000001 |

All six basis and grid combinations recovered the same mass within each set of four unconstrained preparations to within $10^{-8}$. This agreement supplies evidence for a shared minimum in the tested region. A uniqueness proof would require more.

## E. What was recovered?

The [radial projection](../data/phase337/profile.csv) averages the component of each quaternion vector along the local radius. The relative error additionally tests all three components before angular averaging. It is the volume-weighted norm of the difference from $\hat r\sin H$ over all nine factors divided by the corresponding reference norm.

The finest zero start gives 0.0265% relative vector error. Even the weakest secondary reaches peak vector magnitude 0.16343. The primary angle differs from the earlier coupled solution by at most 0.000531 radians on this grid. The mass exceeds the Phase 333 value by about $1.12\times10^{-7}$. The final photon energy is below $10^{-15}$ in this run.

## F. Impose and release an off-centre field

The displaced seed fixes a transverse Gaussian projection at z equal to 1 with width 0.36. Its coefficient in the unit gradient norm is 0.014 per secondary. The held solve fixes only this projection, allowing the rest to adjust. The next solve removes the constraint. This is a local field constraint, not a prescribed amount of energy at a point.

The [shell energies](../data/phase337/shells.csv) integrate the actual secondary gradient density over each sphere. Centroids use each factor's own density. With the projection held, substantial energy collects near the primary as well as near the imposed lobe. On release the excess mass of 0.00607635 disappears from the minimised solution. Optimisation does not describe where energy would go in a physical evolution.

## G. Tail and numerical checks

| Grid | Centred widths | Extra tail | Zero-start mass | Relative vector error |
|---|---:|---|---:|---:|
| 181 × 32 | 8 | No | 0.142927477 | 13.05% |
| 181 × 32 | 12 | No | 0.142879987 | 12.96% |
| 181 × 32 | 16 | No | 0.142878583 | 12.39% |
| 301 × 48 | 16 | No | 0.142878582 | 12.35% |
| 181 × 32 | 16 | Yes | 0.142878401 | 0.0260% |
| 301 × 48 | 16 | Yes | 0.142878401 | 0.0265% |

Mass alone hid a poor description of the outer field. After observing the discrepancy, we added independent transverse and axial functions proportional to $\rho$ and z divided by $(0.8^2+r^2)^{3/2}$. These encode the decaying $r^{-2}$ power allowed by the linear radial equation of 333. Their amplitudes are fitted by minimising energy. The calculation does not independently discover that power law. At the outer grid radius R we add the leading exterior gradient cost $2R\langle|\mathrm{vec}(X)|^2\rangle/(8\pi)$ per secondary for this dipolar tail. Spatial moments and profile errors cover the numerical domain only.

All site degree errors and maximum projected coefficient gradients were below $10^{-6}$. Runs use double precision, the vector operators of 336 and the same log-radius interval. These tests leave finite domain, basis and symmetry errors.

## H. Physical meaning

[interpretation] Within this product action, one winding can favour a spatially extended response in nine zero-winding factors. The massive sector supplies the initial drive. The model already assumes the factors, their couplings and the sign matrix. This result neither identifies the secondary harmonics with observed particle species nor derives electromagnetism or the fine-structure constant.

[conjecture] The next test is real-time evolution from the isolated primary with vanishing secondary fields and velocities, consistent initial vector data and an energy budget including outgoing flux. Compare the core with the static solution and distinguish sustained oscillation, radiation and relaxation. No damping law is established here.

Run **python -B scripts/phase337.py** with the Phase 336 dependencies. The CUDA run reproduced all three numerical tables from the preceding run byte for byte. The CPU path is untested.
