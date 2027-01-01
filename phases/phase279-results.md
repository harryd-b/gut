# Phase 279 | What changed when we added a third row?

[Plan](phase279-plan.md) · [Frozen predictions](../data/phase279/predictions.csv) · [Data](../data/phase279/) · [Phase 278](phase278-results.md)

**Adding a row concentrated more signed flux on the source row at angle π/4. The predicted spreading mechanism failed its matched outer-row test.** The angle-induced curvature on the outer row has the opposite sign from the frozen Coulomb prediction under both holds. These finite planar results leave the bulk interaction unresolved.

![Source-row flux increases, the two holding methods disagree on the width trend in S, and both give negative outer curvature. Panels use individual vertical scales.](../data/phase279/width.png)

## A. Validation

Predictions were committed at a4f675e before solving the wider grids. We enumerated fixed-divergence flux states column by column and applied face-spin couplings without forming the full joint matrix. At zero angle the orientation ground sector decouples, so we diagonalised the flux block and included the spin gap of 2 when reporting gaps.

The 3 × 3 check enumerated all link assignments independently for sites 0 and 7, compared bases and both nonzero-angle energies against the earlier explicit construction, and checked charge reversal and grid symmetries. All selected two-row charged energies matched Phase 278 within 1e−8. The 176 solves include neutral references and use reflection and charge reversal to reuse equivalent energies. The largest charged space had 192,512 states and the neutral reference had 238,848.

Every tested flux basis had one face-move component. The smallest measured gap was 0.2982. Maximum residual, energy disagreement between starts and norm of the mean-flux difference were respectively 6.49e−14, 4.98e−14 and 1.68e−14. Each solve used two starts with tolerances 1e−10 and 1e−12. The 1e−6 numerical screen dominates. These checks do not bound finite-size error.

## B. Separating the hold from the angle

For each four-site energy contrast C, use D = C(π/4) − C(0). S compares two length-two pairs to two adjacent pairs on a row. The projected hold retains the diagonal cost of blocked link moves. The other hold removes that cost. Outer-row results use columns starting at zero.

| Grid | Projected S at π/4 | Projected D for S | Link-off D for S | Projected D minus link-off D |
|---|---:|---:|---:|---:|
| 4 × 2 | 1.569955 | 0.130589 | 0.124307 | 0.006282 |
| 4 × 3 | 1.581002 | 0.130831 | 0.133380 | −0.002549 |
| 5 × 2 | 1.572403 | 0.130817 | 0.124994 | 0.005824 |
| 5 × 3 | 1.583531 | 0.130231 | 0.134431 | −0.004200 |

All link-off energies vanish at zero angle within tolerance. The projected D changes by +0.000242 and −0.000587 on widening the two lengths. Link-off D rises by 0.009073 and 0.009437. **The common-direction criterion fails.** On the 5 × 3 centre row D reaches 0.256182 and 0.185296 respectively. Placement matters more than adding a row in these comparisons.

## C. Direct flux measurement

Charges lie three edges apart on the outer row. At the intervening middle cut, the signed means sum to one. The profile table includes second moments and matched neutral values.

| Five columns | Two rows at π/4 | Three rows at π/4 |
|---|---|---|
| Projected | 0.91623, 0.08377 | 0.92790, 0.07373, −0.00163 |
| Link moves off | 0.77840, 0.22160 | 0.80398, 0.19716, −0.00114 |

Both lengths show increased source-row flux. Small reverse flux on the far row prevents interpreting the inverse sum of squared means as an occupied width in those cases. The CSV retains the raw diagnostic. The link-off zero-angle five-column profile does broaden, with the diagnostic rising from 1.920 to 2.554. That trend disappears at π/4. Centre placement on 5 × 3 gives source-row means of 0.80935 and 0.56884. Adding an available channel and moving the charges inward are physically different interventions.

## D. A curvature test without adjacent pairs

For a distance-only interaction, K3 = 2V(3) − V(2) − V(4). The actual calculation uses the four distinct sites in the plan. A linear term and a nearest-neighbour term each cancel. Boundaries can still contribute. The following are angle changes on 5 × 3.

| Hold | Outer K3 | Centre K3 | Frozen outer inverse-distance prediction | Outer S / 12 on this grid |
|---|---:|---:|---:|---:|
| Projected | −0.003265 | −0.004888 | +0.010162 | +0.010853 |
| Link moves off | −0.000527 | +0.003989 | +0.009212 | +0.011203 |

Even allowing a new inverse-distance amplitude on this box cannot reconcile positive outer S with negative outer K3. This statement concerns the angle difference. In particular, projected outer K3 at zero angle is +0.003073, giving a total near −0.000192 at π/4.

For the square starting at column 1, row 0 on 5 × 3, D is −0.000161 projected and +0.017266 link-off. The graph prediction is negative for both. Every pure distance-only law predicts zero for this square.

## E. Transfer without refitting

Mean absolute error for D on three-row boxes, averaging within each probe type and then equally across types. Outer scores include squares. Centre scores include only collinear probes. Shared energies and reflections do not supply independent trials.

| Hold and row | Inverse | Log | Linear | Graph | Linear + contact |
|---|---:|---:|---:|---:|---:|
| Projected outer | 0.01151 | 0.00663 | 0.00540 | 0.01060 | 0.00172 |
| Projected centre | 0.05316 | 0.04886 | 0.05327 | 0.06607 | 0.04837 |
| Link-off outer | 0.02088 | 0.01608 | 0.00592 | 0.01472 | 0.00481 |
| Link-off centre | 0.03875 | 0.03234 | 0.02159 | 0.03584 | 0.02304 |

The two-parameter linear plus contact model approximates outer data best but predicts zero K3. All five candidates fail as exact transferable laws on these boxes. No fitted tension was negative. The contrasts file gives measured values and signed residuals (observed minus predicted) for both totals and changes. Pin 0 means projected and pin 1 means link moves off. Step 0 and 1 denote zero and π/4.

## F. Decision

The proposed spreading and common energy-response criteria both fail. The mechanism behind the remaining curvature is inconclusive because the holds and placements disagree. Neither a bulk confinement law nor a three-dimensional Coulomb coefficient follows. No alpha estimate is warranted.

**Phase 280 recommendation.** Hold the 5 × 3 geometry fixed and interpolate the blocked-link diagonal from zero to full strength. Track outer and centre K3, S and the signed flux profile at both angles. Test whether the centre sign reversal follows this intervention. Compare the energy derivative with the expected blocked-link cost in each eigenstate as an independent check before increasing dimension.

## Reproduction

Run from the repository root with Python, NumPy, SciPy and Matplotlib. The first command regenerates the frozen table from Phase 278 alone.

~~~powershell
$env:OPENBLAS_NUM_THREADS=1
python -B scripts/phase279predict.py
python -B scripts/phase279solve.py
python -B scripts/phase279analysis.py
python -B scripts/phase279plot.py
~~~
