# Phase 281 | Where does the four-site response come from?

[Phase 280](phase280-results.md) · [Endpoint checks](../data/phase280/quadrature.csv) · [Geometry audit](../data/phase281/geometry.csv)

**Decision.** Does changing the holding weight on links well inside the separation alter the four-site energy contrast? Does that contrast survive moving the same quartet away from the ends? Keep these questions separate from the origin of the full interaction.

## Adversarial review

1. **The previous result concerns a derivative.** Phase 280 removed a constant incident-link cost from a contrast. The remaining holding term explains changes with holding weight. At weight zero the full curvature can already be nonzero. A map of the derivative cannot explain that intercept. Measure both.
2. **The original centre probe cannot test a distant link.** On 5 × 3 the four candidate charge sites touch 12 of 22 edges. All other 10 are one hop away. On 7 × 3 with one column added at each end, all 18 untouched edges are still just one hop away. The outer probe has more available distance classes by construction. Empty classes are unavailable measurements, never zeros.
3. **Changing pairs changes the operator.** An edge may be incident in one arm and neutral in another. Subtracting separately recentered radial profiles can manufacture apparent range. Keep all four maps in the same physical coordinates and flag every changing edge.
4. **Signed cancellations matter.** A positive link occupation can have a negative four-site contrast. Large opposing contributions can yield a tiny net effect. Report positive, negative and net sums, counts and per-edge values. Never interpret these as probabilities or divide by a near-zero net contrast.
5. **A proposed three-row expansion is expensive and poorly targeted.** The largest centred K3 pair on 7 × 3 has 68,902,912 joint states. Eighteen real double-precision vectors alone require about 9.24 GiB before operators or workspaces. The original solver hardcodes width three in several places. Use exact smaller tests with explicit geometry arguments. Two-row results cannot settle three-row behaviour.
6. **A nonzero bridge signal need not be Coulombic.** Flux through each intervening cut is constrained. A distance-linear pair energy has zero curvature, even with substantial flux. Measure individual pair profiles as well as their contrast. Open boundaries, face dynamics and correlations can also generate curvature.

## A. Freeze the geometry and endpoints

Keep Phase 280 rates, unit edge lengths, flux bound, orientation dynamics, angles 0 and π/4, and common holding weight λ in [0,1]. Use the same row for the four columns $(x,x+1,x+d,x+d+1)$, denoted $(i,k,j,l)$. Define

$$K_d=E_{ij}+E_{kl}-E_{il}-E_{kj},\qquad D_d=K_d(\pi/4)-K_d(0).$$

All pairs have separation at least two. Use the same contrast signs for every local quantity. Freeze the following tests before acquiring new energies.

| Purpose | Grid | d and start x | Rows |
|---|---|---|---|
| Recover the last phase | 5 × 3 | 3, x=0 | outer and centre |
| Fixed separation, increasing equal margins | 5 × 2, 7 × 2, 9 × 2 | 3, x=0,1,2 respectively | row 0 |
| Translation in one box | 9 × 2 | 3, x=0,1,2 | row 0 |
| Matched one-column margins | 7 × 2, 9 × 2 | 3 and 5 respectively, x=1 | row 0 |
| Separation and edge sensitivity | 9 × 2 | d=3,4,5,6 at every valid x | row 0 |

Deduplicate solves. Reflected placements check implementation and do not count as independent evidence. Validate the generalised cut enumeration against Phase 278 and Phase 280. On 5 × 3 reproduce the full K3 holding shifts −0.00259043 centre and +0.00033464 outer, and D shifts −0.00887644 and −0.00273883, within 1e−7. Use unrounded CSV values for machine checks. Reproduce the centre D crossing within the registered Phase 280 bracket. Test reflection of the maps including edge directions.

## B. Build two distinct spatial measurements

**Holding response.** For pair a let $m_e^a$ be 1 when neither endpoint of edge e carries charge, and 0 otherwise. Record the signed mean, second moment and variance of flux, the full escape rate and the incidence flag. For each angle, apply the quartet contrast Δ to the following expression on each fixed edge.

$$g_e(\lambda)=\tfrac14\Delta[m_e^a\langle F_e^2\rangle_a],\qquad
\sum_e g_e=\partial_\lambda K_d.$$

The omitted constants and complete incident sums cancel for these nonadjacent pairs by Phase 280. This is a particular allocation of the total derivative. Also compute the contrast of the actual local escape rates. It can redistribute contributions on incident edges. Require equality of their sums and equality edge by edge on common neutral links. Test invariance to adding the same edge-dependent, pair-independent occupation background before masking. For nonadjacent pairs the mask is one minus two endpoint incidences, so its contrast vanishes.

**Full curvature.** Independently calculate expectations of each face move including its diagonal and orientation coupling, each spin term and the weighted full link escape term. Use the Hamiltonian's existing local terms, leaving faces on faces. Check their sum against each eigenvalue and contrast at λ=0 and 1. Save separate maps for the baseline, full angle and their difference. Label this allocation as operator-dependent. It gives no unique local energy density.

## C. Define the interior before inspecting maps

Define r as the minimum graph distance from either edge endpoint to any of the four fixed sites. Record whether the edge touches the box boundary. For each edge retain both r and its longitudinal position. Group into r=0, r=1 and r≥2. Within the last group separate edges strictly between the inner sites (both endpoint columns strictly between x+1 and x+d) from the remainder. For faces use the minimum over their vertices and tabulate separately.

Primary test is 9 × 2, d=5, x=1. The strictly interior r≥2 group consists of the central transverse rung and two longitudinal links on the opposite row. Report those orientations separately because symmetry can suppress a signed mean without suppressing its second moment. Use 9 × 2, d=6 as an end-sensitive secondary test with two transverse and four longitudinal links. Also report all edges crossing the central cut or cuts, even when r<2. These small groups cannot establish a radial decay law.

## D. Intervene on the same edges in every arm

At λ=0.5 change only the full escape weights on the primary interior group by ±0.002 and ±0.001 in every arm. Compare the centred slopes of K5 at both angles and D5 with the corresponding sums of g. Repeat for the r=1 group and for the secondary interior group. Use Richardson comparison, require absolute error below 1e−6 and below 10% of any effect claimed as resolved. Repeat at smaller increments or classify as unresolved.

Run the four corners with interior and remaining link weights independently set to 0 or 1. Report the two conditional interior effects, their difference, and the full change. A vanishing midpoint derivative can coexist with a finite intervention. For the r=0 group perturbing raw rates and perturbing the masked occupation are distinct operations. Never equate the two.

At common weights 0, 1/8, …, 1 compute maps and integrate g by Simpson quadrature, doubling to at most 64 intervals. Require group integrals to stabilise and the integrated sum to match the endpoint shift within 1e−6. Otherwise mark that allocation unresolved. Report cancellation within each group. Include a synthetic additive endpoint test and an equal-and-opposite link test before model interpretation.

## E. Separate boundary dependence from distance dependence

Compare K3, D3 and their holding shifts at equal margins 0, 1, 2 and across translations within 9 × 2. Compare signed maps after aligning the quartet and mark unmatched edges. A sign reversal or a resolved placement change of at least 25% of the larger magnitude flags material boundary sensitivity. Report the continuous differences as well. If the last margin change shrinks, describe the observed trend only. There are too few sizes to establish convergence.

For distance-only potentials, the predicted Kd values are zero for linear plus nearest-neighbour cost, $2A/[d(d^2-1)]$ for −A/R and $B\log[d^2/(d^2-1)]$ for logarithmic cost. Derive a separate signed finite-grid prediction from minus the graph Laplacian pseudoinverse. Freeze coefficients from centred 9 × 2 K3 separately at each angle and common endpoint. Predict d=4,5,6 without refitting. Report an inadmissible negative amplitude for a positive-scale model. For the same-margin comparison also predict K5 from 7 × 2 K3. The inverse-distance prediction there is K5=K3/5. Compare on matched and unmatched margins separately. No power-law fit to three points.

## F. Checks, decisions and limits

- Require two seeded starts, residuals and restart discrepancies below 1e−8, net flux conservation to 1e−8 and local-energy closure to 1e−7. Track gaps and overlaps. Refine near degeneracies and withhold state-specific maps if unresolved.
- The resolution screen for each reported contrast or difference is the maximum of 1e−6, ten times propagated restart variation and ten times the relevant numerical closure or refinement error. Report bounds for small net effects. No significance tests on dependent placements.
- A resolved local perturbation with an independently checked slope establishes sensitivity on that interior group under this hold. If only a corner responds, report a finite change without claiming midpoint sensitivity. If neither responds, report an upper bound at tested settings. Neither outcome proves localisation or its absence.
- If the full λ=0 curvature persists without a matching holding response, investigate the face and spin contributions. If results vary strongly with placement, prioritise a larger margin at fixed separation. If a robust interior response survives, replicate at greater transverse width before inferring bulk behaviour. No outcome estimates alpha.
- Save the geometry register, raw per-arm expectations, edge and face maps, intervention checks, quadrature and closure errors, held-out predictions, solver diagnostics and report. This plan includes geometry counts and analytic controls only.
