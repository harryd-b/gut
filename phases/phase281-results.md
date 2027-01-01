# Phase 281 | Spatial sensitivity and the distance test

[Plan](phase281-plan.md) · [Data](../data/phase281/) · [Direct interventions](../data/phase281/interventions.csv) · [Distance predictions](../data/phase281/predictions.csv)

**Holding the charges changes the four-site curvature through links separated from every candidate charge site.** On the primary strip two longitudinal links account for 97.6% of the three-link midpoint slope. Both run along the opposite side boundary. This establishes spatial sensitivity on a narrow grid and leaves its bulk interpretation open. The inverse-distance prediction fails even with equal longitudinal margins.

![The top map shows signed midpoint sensitivity. Lower panels compare margins and inverse-distance predictions.](../data/phase281/spatial.png)

The upper panel uses the masked occupation map for the 9 × 2 strip at weight 0.5 and angle π/4. The four dots are alternative charge sites, with one positive and one negative charge per arm. Line thickness scales with the square root of the absolute slope. The lower right comparison uses the most centred placement available at each d. Its margins vary, so we also test equal margins below.

## A. Controls and solver

Use the quartet of columns x, x+1, x+d and x+d+1. The signed contrast is the sum of the two length-d pair energies minus the length-(d+1) and length-(d−1) energies. All results are in model units. Weight 0 switches off link moves including the diagonal, while weight 1 retains the blocked-link diagonal. The charges remain fixed in both cases. The full contrast at π/4 is K, the corresponding zero-angle value is the baseline, and D is their difference.

We solved 29 symmetry-distinct pairs at two angles on four grids. The 5 × 3 regression reproduced Phase 280's endpoint shifts within 1e−7 and its centre D bracket from 0.4580078125 to 0.458984375. Eight Phase 278 energy comparisons passed. A separately solved reflected 5 × 2 arm checked the flux signs, second moments, face and spin terms. The geometry counts and all longitudinal cut sums passed.

We used two seeded adaptive Rayleigh–Ritz bases in opposite anchor orders, with full-space residual checks at 65 weights and two extra bracket points. The maximum residual was 2.97e−9 and the maximum restart difference 4.09e−14. The minimum gap at the three sampled anchors was 0.298 and minimum neighbouring overlap 0.99990. These diagnostics do not exclude every possible crossing. We ran 168 additional intervention configurations with direct sparse eigensolves and independent restarts. Reflected placements share data.

## B. Two distinct maps

At the primary placement (9 × 2, d=5, x=1), the full operator expectations give the following signed contrasts in millionths of a model energy unit.

| Weight | Face moves | Spin terms | Link escape | K |
|---|---:|---:|---:|---:|
| 0 | +1066.55 | −389.07 | 0 | +677.48 |
| 1 | +185.44 | −48.23 | −110.52 | +26.69 |

The full curvature already exists at weight zero. At weight one the state has rearranged, changing the face and spin expectations as well. This decomposition uses the model's existing operators. It is not a unique spatial energy density. Maximum energy closure error across cases was 3.46e−14.

The second map measures sensitivity to the hold. For each physical edge, mask the arms where it touches a charge and take one quarter of the signed contrast of the remaining flux second moments. The resulting map sums to the derivative with respect to the common weight. Its entries agree with raw escape-rate derivatives on every common neutral link. On edges that touch a charge in some arms, the two allocations can differ. The quartet mask has zero contrast edge by edge, so a common occupation background cancels.

## C. Where the contributions cancel

We classify links by the minimum distance of either endpoint to any of the four possible charge sites, keeping coordinates fixed. Integrated midpoint-to-endpoint language can be misleading here. The following integrals cover the entire common path from 0 to 1, in millionths, at π/4.

| Group | Edges | Positive sum | Negative sum | Net |
|---|---:|---:|---:|---:|
| Touches a candidate site | 10 | +2571.90 | −1092.08 | +1479.82 |
| One hop away | 12 | +928.06 | −2228.27 | −1300.21 |
| Two hops away inside the gap | 3 | +14.17 | −844.57 | −830.40 |
| All | 25 | | | −650.79 |

The first group includes contributions when an edge is neutral in one arm and incident in another. Phase 280's incident-edge identity still holds for each pair. The interior contribution exceeds the net shift in magnitude because the groups partially cancel. A percentage of that net shift would obscure this cancellation. The 64-interval Simpson sum matched the observed shifts within 3.38e−10. The largest sum of absolute link changes from 32 to 64 intervals was 1.34e−8.

## D. Direct intervention

Vary only the indicated group about weight 0.5, keeping all other links at 0.5. The derivative below is per unit group weight, again multiplied by one million. The two right columns give the effect of taking the group from 0 to 1 while leaving every other link at either 0 or 1.

| Group and observable | Map slope | Direct slope | Others at 0 | Others at 1 |
|---|---:|---:|---:|---:|
| d=5 interior K | −725.77 | −725.77 | −641.15 | −1266.74 |
| d=5 interior D | −398.26 | −398.26 | −889.02 | +19.94 |
| d=5 one hop K | −1068.52 | −1068.52 | −320.42 | −1809.36 |
| d=6 interior K | −746.79 | −746.79 | −497.18 | −1346.27 |
| d=6 interior D | −1130.03 | −1130.03 | −702.23 | −1567.97 |

The primary K slope differs by 2.29e−11 in unscaled units from the Richardson estimate at steps 0.002 and 0.001. The two longitudinal links each contribute −354.04 millionths and the transverse rung −17.69. The rung's integrated contribution is positive, so the midpoint alone cannot describe the entire path. The d=5 D intervention changes sign with the other weights. The d=6 test has no spare column at one end. Every site on a two-row strip borders a transverse edge.

## E. Boundaries and distance

Full K3 in millionths at π/4, with the quartet centred.

| Spare columns per end | Grid | Weight 0 | Weight 1 |
|---:|---|---:|---:|
| 0 | 5 × 2 | +61.71 | −102.37 |
| 1 | 7 × 2 | +205.21 | −162.46 |
| 2 | 9 × 2 | +167.80 | −164.95 |

The first margin change exceeds the registered 25% threshold in both holds. The second is smaller. On the fixed 9 × 2 strip, translating from the end to the centre changes K3 from +110.31 to +167.80 at weight 0, and from −147.51 to −164.95 at weight 1. Only the first passes the materiality threshold for that translation. These boxes do not establish convergence.

**Equal-margin test.** Calibrate on 7 × 2 at d=3, then predict 9 × 2 at d=5 with one spare column on both ends. All values below are millionths at π/4.

| Weight | K3 | Inverse K3/5 | Log | Graph | Observed K5 |
|---|---:|---:|---:|---:|---:|
| 0 | +205.21 | +41.04 | +71.12 | +14.73 | +677.48 |
| 1 | −162.46 | −32.49 | −56.31 | −11.66 | +26.69 |

With link moves off the observed value is 16.5 times the inverse prediction. At weight 1 the calibration already requires a negative inverse amplitude, inconsistent with the proposed positive scale. Even allowing it gives the wrong sign. A linear plus nearest-neighbour model predicts zero. None transfers exactly. The same-box predictions use centred 9 × 2 K3 only, with no fitting to longer distances. At weight 0 the most centred K4, K5 and K6 are +720.88, +677.48 and +523.65, all exceeding K3. At weight 1 all three are positive despite negative K3. Zero-angle weight-zero values below the resolution screen are numerical zeros.

## F. Decision and next experiment

The interior sensitivity test passes on these finite strips. The matched inverse-distance test fails. The results cannot support an estimate of alpha or establish a three-dimensional field law. A response to changing a holding cost is distinct from propagation of an electromagnetic signal.

The next discriminating test is to separate longitudinal separation from the transverse boundary. Preserve the d=5 quartet and the three physical test edges while adding a row beyond the opposite leg. Compare matched local interventions with the two-row result, retaining both angles. Benchmark an approximation on the exact smaller grids before attempting this larger system. The three-row controls here only cover d=3.

### Reproduce

From the repository root with NumPy, SciPy and Matplotlib, run

~~~powershell
$env:OPENBLAS_NUM_THREADS=1
foreach ($stage in "geometry","solve","intervene","maps","compare","check","plot") {
    python -B "scripts/phase281$stage.py"
    if ($LASTEXITCODE) { throw $stage }
}
~~~

The arms directory holds compressed per-pair observables, with step 0 for zero angle and 1 for π/4. Profiles retain signed means, second moments and variances. Links and faces use fixed coordinates. Aligned compares matched edges and leaves missing edges blank. The term total denotes π/4 and change denotes the angle difference. Intervention first and last denote the other weights at zero and one. The resolution floor was 1e−6, increased where required by numerical checks. Values in the CSV files are unscaled.
