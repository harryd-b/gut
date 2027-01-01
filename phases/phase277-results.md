# Phase 277 | Neutral-pair interference in one charge sector

[Plan](phase277-plan.md) · [Supplement](phase277-supplement.md) · [Data](../data/phase277/) · [Phase 276](phase276-results.md)

**The two routes interfere without any choice of relative weights between external-source sectors. A phase that depends only on their common charge pattern at the midpoint cancels exactly.** The remaining fringe is sensitive to the route, preparation and detector. It does not yield a universal coupling.

![Return fringes, mirror launch control and calibrated charge-phase sensitivity at time 2](../data/phase277/interference.png)

All results are numerical experiments with the finite Hamiltonian. No laboratory counts were collected. The plotted returns per million are probabilities multiplied by one million.

## A. Create a neutral pair

Use the Phase 271 Hamiltonian with no external charges, mobile matter fugacity 1/2, unit link and face rates, face angle θ = π/4 and flip rate g = 1 unless varied. Use open strips with two through five rungs and the six-face cube. Every configuration satisfies q = DF, with D the incidence matrix. The total charge vanishes.

A signed unit string along a simple path creates +1 at the start and −1 at the current end. We checked each successive step of every selected string against the allowed basis. The paths encode configurations at one instant. Free evolution can visit additional configurations and create additional neutral pairs. A separate control enforces one pair throughout propagation.

## B. Let two alternatives interfere

Prepare the empty link configuration with every orientation in its positive X state, denoted |b⟩. This is a preparable basis state, not the interacting ground state. With U = exp(−iHt/2), select two orthogonal string projectors Pₐ and Pᵦ at the midpoint, retaining every face-spin state. Apply the coherent filter Pₐ + exp(iφ)Pᵦ. No measurement records which string passed. Evolve again and test return to |b⟩. All operations act inside the original neutral sector.

For Aᵢ = ⟨b|U Pᵢ U|b⟩, the return probability per initial preparation is

$$
p(\phi)=|A_a|^2+|A_b|^2+2\,\mathrm{Re}\left(e^{i\phi} A_a^* A_b\right).
$$

We report δ = arg(Aₐ* Aᵦ), so the maximum occurs at φ = −δ. Visibility is twice the magnitude of the cross term divided by the summed individual powers. The Hamiltonian is real symmetric in the rephased X basis, so the return contracts the midpoint vector with its transpose. Taking its Hermitian norm instead would erase the phase. The code also reconstructs the cross term using four phase settings.

For opposite legs, route i crosses at rung i, starting from rung 0. All shortest strings to each chosen opposite-leg site are compared. For same-leg destinations, the controls compare the direct string with a detour across both end rungs. Cube routes permute the order of the steps to a face or body diagonal.

## C. Visibility and detection cost

At three rungs and t = 2, select the far opposite corner (site 5) via rungs 0 and 1. Both strings have three links.

| Protocol and accepted output | Phase in radians | Visibility | Peak probability |
|---|---:|---:|---:|
| Free midpoint filter, exact return | −0.071600 | 99.37% | 0.00005382 |
| Same filter, empty links with any spin | −0.064996 | 65.79% | 0.00005587 |
| Same filter, all final states | undefined | 0% | 0.007468 |
| One pair throughout, inverse preparation | −0.046571 | 99.92% | 0.00042072 |
| Controlled route and undo, exact return | −1.564510 | 41.28% | 0.00082966 |

High contrast can coincide with rare returns. The first row gives about one successful return per 18,600 preparations at the optimal setting. Summing over every final state gives zero fringe because unitary evolution preserves the orthogonality of the filtered arms. Spin-insensitive detection also reduces contrast. Some long strings at short times give peak probabilities below 10⁻¹⁶. Those phases carry little operational weight.

The controlled route experiment uses reversible allowed-link swaps, a balanced control qubit and the inverse route after a full interval of free evolution. Its amplitudes include the factor 1/2 from preparation and control readout. The one-pair variant instead compresses H onto Σq² = 2, keeping the original diagonal. It launches an equal superposition of adjacent strings from the corner and projects back onto it. This changes the dynamics and models an ideal constrained experiment.

## D. Separating phase contributions

Subtract the matched zero-angle phase by taking the argument of the ratio of the two complex cross terms. At the three-rung example, the free δ at θ = 0 is −0.222485. The phase change at π/4 is +0.150885. The constrained one-pair change is +0.178697 and the controlled route change is +1.758531. Turning off the orientation angle leaves matter hopping and other interactions intact. These differences diagnose sensitivity to that angle.

A stronger check uses a calibrated midpoint pulse exp(iκP) where P selects the charge pattern with +1 at site 0 and −1 at site 5, independently of the string. If both arms have those endpoints, both acquire exp(iκ), cancelling in the cross term. If the second arm ends at site 3, only the first arm acquires this factor. The measured δ shifts by −κ. We verified κ = −0.5, 0 and +0.5 at four durations and both angles. At t = 2 and θ = π/4 the different-endpoint control gives 32.32% visibility and a peak probability of 0.00540.

This isolates a limitation of the measurement. A common endpoint phase applied at the filter, or during an exactly pinned equal-duration hold, is invisible. Contributions accumulated while the arms have different charge histories may still appear. The calibrated pulse checks sensitivity and supplies no prediction for a physical interaction.

## E. Symmetry, clocks and separation

For the free preparation all 232 tested comparisons related by the square, strip end-exchange or cube symmetries had unit visibility and |δ| below 1.2 × 10⁻¹⁴. The initial one-corner pair preparation breaks the strip end-exchange symmetry. On the three-rung strip, comparing the two outermost routes at t = 2 gives −0.06930 radians. Launching the rotated, charge-conjugated pair gives +0.06930. Their balanced coherent superposition restores zero phase. A nonzero fringe can therefore originate in the preparation.

Changing the flip rate from 0.5 to 1 to 2 gives −0.07458, −0.07160 and −0.10902 radians for the free three-rung example. Keeping g = 1 and changing t from 0.5 to 1, 2 and 4 gives +0.03525, +0.03877, −0.07160 and −0.38112. The phase is not proportional to time over this scan.

For five rungs, use the Phase 276 source-free charge response times as external timing controls. They are taken from the ground-state response, whereas the interference preparation has empty links. They provide no proof of a causal interval. Select routes 0 and 1 to opposite-leg sites.

| Graph distance | Time | Phase change from θ = 0 | Visibility | Peak probability |
|---:|---:|---:|---:|---:|
| 2 | 0.67164 | −0.00304 | 99.89% | 1.05 × 10⁻⁶ |
| 3 | 1.51442 | +0.05366 | 99.42% | 1.58 × 10⁻⁶ |
| 4 | 2.38074 | +0.32770 | 96.30% | 3.52 × 10⁻⁷ |
| 5 | 3.45518 | +0.75395 | 99.81% | 1.63 × 10⁻⁸ |

The product Ht is invariant under H → 4H, t → t/4. We checked this on the return leg, plus a common energy shift, consistent diagonal basis rephasing on both legs, exchange of arm labels, an identical-arm control and the sum of filtered and rejected branches. These checks address clock units and conventions. A change of duration alone is a different experiment.

## F. Decision and next discriminating test

The model now supplies an operational relative phase in one neutral sector. It avoids the free inter-sector weights from Phase 276. The signal does not identify α. Equal-endpoint interference rejects the very common phase one might want to measure. Different-endpoint interference responds to that phase but can include preparation, propagation and single-charge costs.

The next experiment should compare two different separations with the same launch and readout, vary only a controlled dwell time and extract the slope of the relative phase. Use four endpoint combinations to cancel additive one-site energies. Test whether the remaining slope predicts separations excluded from any fit, with visibility and return probability reported throughout.

## Reproduction

Run from the repository root with NumPy, SciPy, Matplotlib and Phase 276 held.csv. The cube has 2,405,824 configurations.

~~~powershell
$env:OPENBLAS_NUM_THREADS=1
python -B scripts/phase277paths.py
python -B scripts/phase277echo.py
python -B scripts/phase277pair.py
python -B scripts/phase277check.py
python -B scripts/phase277plot.py
~~~

The free scan contains 656 comparisons. Midpoint amplitudes at 75 and 100 Krylov steps agreed within 2 × 10⁻¹⁵ absolute error. Independent sparse exponentiation checked the two- and three-rung returns. The 360 constrained comparisons and 456 detector and protocol combinations are separate controls. The numerical checks establish the finite-model calculation, without identifying the strings with physical particles.

In the tables L = 0 denotes the cube, step is θ in units of π/4, cross = 1 selects Phase 276 times, and a,b label zero-based routes. In echo.csv protocol 0 uses free midpoint filtering, protocol 1 uses controlled swaps, detector 0 selects the initial state, 1 accepts any spin with empty links and 2 accepts all output states at that control port. NaN indicates an undefined phase at zero contrast.
