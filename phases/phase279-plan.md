# Phase 279 | Can transverse flux spreading explain the strip result?

[Phase 278](phase278-results.md) · [Prior contrasts](../data/phase278/contrasts.csv)

**Decision to make.** Does opening one more transverse channel redistribute the flux and change the nonlocal phase rate in a way that survives controls for immobilisation and boundary placement? This is a finite planar test. It cannot establish a three-dimensional Coulomb limit or a value for alpha.

## Adversarial review before new energy solves

1. **Most of one apparent signal predates the phase.** For the four-rung central square in the projected hold, C is 0.19249537 at pi/4 and 0.19041574 at zero. Only 0.00207963 (1.08%) is the angle-induced change. With link moves disabled the change is 0.02966388. These differ by a factor of about 14. Subtraction removes the baseline but cannot remove interactions between the angle and the hold. The angle response is the primary diagnostic, with total energies reported alongside it.
2. **Shrinking anisotropy is ambiguous.** On a unit open grid the kernel minus the combinatorial Laplacian pseudoinverse predicts −0.125 on that same square, opposite to both measured totals for positive scale. On the corresponding outer square of a 4 by 3 grid it gives −0.052588. A smaller absolute contrast can arise from geometry alone. On a square domain a symmetry exchanging axes can even force zero. Preserve signs and exclude symmetry-forced zeros from evidence for isotropy.
3. **The original distance scan always used adjacent reference pairs.** A nearest-neighbour energy shifts the entire curve. A linear term with that offset can look quite different from a line fixed at separation two. Test a curvature that never uses adjacent pairs.
4. **More available routes need not mean more spreading.** Gauss's law fixes total signed flux, while backflow and vacuum fluctuations can change. Measure the profile directly. No conversion of constrained cuts to an information cost is justified by counting cuts.
5. **Width changes the boundary and the Hamiltonian size.** Going from two to three rows creates a centre row for the first time. Separate matched outer-row comparisons from moving the probe inward. Treat any two-width trend as provisional.

## A. Freeze the comparison and validate the basis

Use open rectangles of length L = 4, 5 and width W = 2, 3. Label sites xW+y. Retain Phase 278 rates, flux bounds, weight, face signs and g = 1. Run both holds at angles zero and pi/4 on identical sites. Use C(i,k,j,l) = Eij + Ekl − Eil − Ekj. No imported target coupling or adjusted rates.

Enumerate longitudinal cut vectors in {-1,0,1}^W, starting and ending at zero. At each column the cumulative sum over rows of charge plus incoming minus outgoing flux gives transverse links. Reject magnitudes above one and require the last sum zero. Multiply each valid path count by 2^((L−1)(W−1)) for the orientation states.

A planning count over every unordered charge pair gives maximum joint dimensions of 112, 9,344, 544 and 192,512 for (4,2), (4,3), (5,2) and (5,3). At (6,3) this reaches 3,971,072. Replace the dense list of sparse blocks in Phase 271 joint() with a matrix-free face action. Verify Hermiticity, Gauss constraints, reflection and charge reversal. Reproduce Phase 278 selected energies within 1e−8 and test the 3 by 3 grid against independent brute-force flux enumeration. Stop on mismatch.

## B. Separate the hold from the angle

For each quartet report C(0), C(pi/4), and D = C(pi/4) − C(0) for each hold. Also report the difference of D between holds. Require zero-angle link-off ground energy within 1e−8. Record residual, lowest gap, seeded restart agreement and face-move component count per pattern. Resolve disconnected sectors explicitly. For a degenerate ground space report the range of profile observables or mark them unresolved.

Require residuals below 1e−8 and energy agreement within 1e−8 across two starts. Recheck small differences at tighter tolerance. Treat magnitudes under 1e−6 or ten times the propagated restart variation, whichever is larger, as unresolved. This is a numerical screen, not a statistical confidence interval or a proof of a ground state.

## C. Measure spreading independently

Use charges at columns 0 and 3 on row 0 in every box. Repeat on row 1 at W = 3. On the cut between columns 1 and 2 record each signed mean longitudinal flux f_y, its second moment and the neutral-sector second moment at the same parameters. Repeat for columns 1 and 4 at L = 5. Orient from positive to negative. Verify sum f_y = 1 within 1e−8.

Report effective occupied width 1/sum(f_y²) and its fraction of W. With backflow, report signed profiles and total negative current separately and withhold the occupied-width interpretation. A rise in available sites alone earns no credit. Compare the fixed outer row first, then the centre row.

## D. Test signed geometry and remove contact terms

For each unit square with lower corner a = xW+y use C(a,a+W+1,a+1,a+W). Report every placement with its distance to the edges. Recompute the signed graph prediction using the same site order. A rotation that swaps axes must reverse this contrast.

For collinear quartets below, numbers are column positions on the same row. Use every valid translation on every row, preserving individual results. The table gives exact predictions for a distance-only pair potential, with R in edges.

| Observable | −A/R | B log R | Linear tension sR | Nearest-neighbour J |
|---|---:|---:|---:|---:|
| S = C(0,3,2,1) | A | 2B log 2 | 2s | −2J |
| K2 = C(0,1,2,3) | A/3 | B log(4/3) | 0 | −J |
| K3 = C(0,1,3,4) | A/12 | B log(9/8) | 0 | 0 |

K3 is the key five-column test. It cancels a linear distance cost and any nearest-neighbour contribution exactly. A nonzero K3 can still reflect boundaries. For inverse distance test 12K3 − S and 3K2 − S directly, avoiding division by small values. Run the same table on synthetic kernels plus arbitrary endpoint biases before using model data.

## E. Freeze predictions before inspecting wider energies

For each hold and each of total and angle-induced response, calibrate candidates on the known 4 by 2 outer-row S and K2. Fit each single scale by least squares on those two entries with nonnegative coefficient. Include inverse distance, logarithm, linear distance and the finite graph kernel. Include a two-parameter linear plus contact control with s = (S − 2K2)/2 and J = −K2. Record any negative tension. Predict all new observables without retuning, including square signs. Save predictions before the new solves.

Report signed residuals by observable and geometry. Use the mean absolute error within each placement family, then equal weight per family. Keep the outer-row and centre-row scores separate. The five-column outer K3 and square signs are mandatory individual checks. Do not count mirrored placements or shared energies as independent replications. Previously measured two-row data are regressions only.

## F. Decision rules

- **Spreading supported on these grids** requires increased effective width on the matched outer probe at both lengths in both holds, with resolved profiles and no backflow ambiguity. If only the centre probe changes, classify as placement-sensitive.
- **Energy response linked to width** additionally requires a resolved change of outer-row D for S in the same direction at both lengths and in both holds. This is co-variation. A causal attribution needs a further control. If the change occurs only in C(0), prioritise the blocked-link diagonal.
- **Reject a pure candidate on these grids** if any required signed prediction disagrees beyond numerical resolution. Report approximate rankings separately. A resolved K3 rejects pure linear plus contact. An unresolved K3 with a resolved predicted S/12 challenges pure inverse distance. A failed transfer can also reflect a width-dependent scale.
- **Inconclusive** if solver checks fail, a critical observable is unresolved, or holds give conflicting trends. Keep partial results labelled. If memory is restrictive, run only the union of pairs needed for the named observables, retaining K3 and both holds. Do not substitute a shorter grid for K3.
- **Next decision.** If spreading and energy response agree, test wider interiors and a genuine third dimension. If the holds disagree, vary the blocked-link diagonal continuously before scaling up. If spreading occurs without a phase response, revisit the proposed mechanism. No outcome here licenses an alpha estimate. That requires a demonstrated bulk law, a physically justified hold and a separately validated propagation speed.

Expected outputs are a frozen prediction table, basis and solver diagnostics, energy and flux profiles, signed contrasts with placement labels, and a report assigning each decision independently.
