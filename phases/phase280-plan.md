# Phase 280 | What drives the curvature reversal?

[Phase 279 results](phase279-results.md) · [Endpoint data](../data/phase279/contrasts.csv) · [Hamiltonian construction](../scripts/phase279solve.py)

**Decision.** Is the centre-row sign change in the angle response driven mainly by the weight of occupied links, the special move rules at charged sites, or their interaction? Determine separately whether the full held curvature changes sign. This is a finite-model sensitivity experiment. It cannot select a physical holding prescription.

## Adversarial review of the proposed sweep

The endpoints already force a zero of the centre-row angle response. Each ground energy is continuous as the minimum of the Rayleigh quotient of a finite affine Hermitian family. This remains true at degeneracy. Finding a crossing would add no evidence for a new physical regime.

Define $C_\theta$ as the four-site contrast of lowest held energies and $D=C_{\pi/4}-C_0$. For K3 the Phase 279 endpoints are

| Row | Blocked-link weight | $C_0$ | $C_{\pi/4}$ | $D$ |
|---|---:|---:|---:|---:|
| Centre | 0 | 0.000000 | +0.003989 | +0.003989 |
| Centre | 1 | +0.006286 | +0.001398 | −0.004888 |
| Outer | 0 | 0.000000 | −0.000527 | −0.000527 |
| Outer | 1 | +0.003073 | −0.000192 | −0.003265 |

The centre change in D is −0.00887644. The full curvature falls by 0.00259043 and the baseline rises by 0.00628601. Baseline subtraction contributes 70.82% of that endpoint shift. On the outer row the full curvature actually rises by 0.00033464 while D falls. These are arithmetic decompositions. Neither proves a measurement artefact. The totals may still cross and return between samples.

Other risks shape the design below.

- A common multiplier changes several terms together. A one-dimensional sweep confounds them. Intervene on the terms independently.
- A pilot that tracks only the lowest eigenvalue may follow a different state across a near-degeneracy. Check gaps, overlaps and both scan directions.
- Comparing centre and edge changes coordination and the distance to the boundary together. A difference cannot identify either cause in isolation.
- The hold remains a fixed-charge projection even at weight zero. Neither endpoint represents freely propagating resonances.
- An intermediate value that happens to improve a Coulomb fit has no independent physical justification. No fitting of the hold, clock or measured alpha is permitted in this test.

## A. Split the exact diagonal before solving

Use the Phase 279 open 5 × 3 grid, the same fixed divergence, bounded flux, unit proposal rates, orientation rate 1 and both angles. Let $H_{\rm off}$ be the fixed-charge block with link moves disabled and $V$ the diagonal sum of the allowed link escape rates in the mobile model, before projection.

For a link whose endpoints are both neutral, a unit move changes the charge-square sum by 2. Summing the Metropolis rates for allowed signs gives $v_e=(1+F_e^2)/4$ for $F_e=-1,0,1$. Use this neutral formula as a reference on **every** edge. Then

$$
V=cI+B+P,\qquad c=|E|/4,\quad B=\tfrac14\sum_e F_e^2,\quad
P=\sum_{e\ {\rm touching\ charge}}[v_e-(1+F_e^2)/4].
$$

Count an edge touching both charges once. B includes occupied links next to the charges. P is a signed correction to the neutral rule, not a pure one-site energy. On this grid $c=22/4$. Verify the decomposition elementwise against the existing escape vector to 1e−12, including adjacent pairs, both charge signs and saturated links. Independently enumerate local allowed moves for all endpoint charges and flux values.

Define $H(b,p)=H_{\rm off}+b(cI+B)+pP$. The physical interpolation within this family is the diagonal $b=p=\lambda$. The off-diagonal corners are mathematical controls and need not be positive rate generators. Keep the constant for absolute energies. Verify its cancellation from all contrasts.

## B. Freeze probes and numerical gates

Use row 1 and row 0 separately with sites indexed by $3x+y$. Check row 2 by reflection. For $C(i,k,j,l)=E_{ij}+E_{kl}-E_{il}-E_{kj}$ use column tuples K3 = (0,1,3,4), K2 = (0,1,2,3) and S = (0,3,2,1). Repeat K2 and S shifted one column. Reflection duplicates are checks, not replicates. K3 uses no adjacent pairs. It still includes the longitudinal boundaries.

Primary outcome is centre K3 for D. Mandatory controls are the two underlying contrasts, outer K3, S, K2 and the centre-minus-outer difference. For charges at columns 0 and 3 record the signed mean and second moment on each link of the cut between columns 1 and 2. Require net flux 1 within 1e−8. Report reverse flux explicitly. A changing flux profile alone cannot establish mediation.

Reuse the matrix-free basis. Reproduce Phase 279 individual energies and profiles at both endpoints within 1e−8, with pin 1 mapping to weight 0. Use two seeded starts, residuals and restart differences below 1e−8, tighter reruns for sign brackets, and the two lowest levels. Check the decoupled spin gap at zero angle. Verify a small 3 × 3 interior point with an explicitly assembled matrix. Stop interpretation for any failed check.

For a contrast use a resolution floor of 1e−6 or ten times the sum of participating absolute restart differences, whichever is larger. Propagate floors by addition for subsequent differences. This screens numerical instability, not finite-size error.

## C. Trace the common weight

Run $\lambda=0,1/8,\ldots,1$ at both angles. Record energies, gaps, absolute adjacent-state overlaps, link profiles and expectations of B and P. Compare forward and reverse continuation with independent starts. Refine intervals with opposite resolved signs, unresolved values, overlap below 0.95, or gap below 1e−5. Bisect to width 0.001 or flag unresolved after 12 levels. At a suspected degeneracy use a low-energy subspace and one-sided slopes. Withhold single-state attribution if the ambiguity persists.

Report brackets for D and both underlying K3 contrasts separately. A same-sign sampled interval cannot exclude a tangency or two crossings. A root of D says the two curvatures agree there. It does not imply a zero interaction, phase transition or preferred parameter.

## D. Attribute the change two ways

For isolated ground states evaluate

$$
\frac{dE}{d\lambda}=c+\langle B\rangle+\langle P\rangle.
$$

Check against centred energy differences at 0.25, 0.5 and 0.75 with steps 0.002 and 0.001 for the primary K3 pairs at both angles and rows. Require agreement within 1e−5 absolute after step refinement or flag the derivative. Individual ground energies must be nondecreasing and concave along the diagonal because V is nonnegative and each trial energy is affine. These restrictions do not apply to signed contrasts.

Integrate the four-site contrasts of the two expectation terms separately along the diagonal using composite Simpson quadrature, doubling the uniform mesh up to 64 intervals if needed. Require each component to stabilise and their sum to reproduce the endpoint change within 1e−5. Otherwise label the split unresolved. Preserve both angles before differencing.

Independently solve the two mixed corners (1,0) and (0,1). For each observable Y report

$$
M_B=Y_{10}-Y_{00},\quad M_P=Y_{01}-Y_{00},\quad
I=Y_{11}-Y_{10}-Y_{01}+Y_{00}.
$$

Also report the effects with the other term on, $M_B+I$ and $M_P+I$. Verify $M_B+M_P+I=Y_{11}-Y_{00}$. A different split along different paths is meaningful sensitivity. The expectation and corner calculations share the same Hamiltonian and are not independent physical evidence.

## E. Try to falsify the attribution

Repeat the corner decomposition with an alternative partition. Assign complete escape costs of charge-touching edges to one term and all remaining edges to the other. The full diagonal path is identical. If the interpretation changes, report dependence on how the terms were grouped. Do not equate occupied-link cost with a physical string tension.

Check $12K_3-S$ and $3K_2-S$ for totals and D at every common weight. A distance-only inverse law requires both to vanish. These are rejection tests on this grid. Passing them is insufficient for a bulk law. Never search the sweep for a preferred coupling.

## F. Decision rules and handoff

1. A component **alone reproduces the reversal** if its single-term corner changes the resolved sign of centre D relative to (0,0). Record neither, one or both. If neither does, test whether the sum of main effects alone would cross before crediting the interaction term.
2. Call one component **dominant for the endpoint shift** only if it acts towards the observed shift in both corner orders, exceeds the other magnitude by at least twofold in each order and in the integrated split, and $|I|\leq0.25|Y_{11}-Y_{00}|$. These are preselected descriptive thresholds. Publish raw effects even if this rule fails. Check alternative grouping before making any claim about locality.
3. If only D reverses in the sampled range, describe a baseline-dependent sign. If the total crosses too, report its own bracket and state diagnostics. If rows disagree, restrict conclusions to placement. If checks fail, carry no attribution forward.
4. If charge-local rules control the result, test a finite mobile pinning potential and track leakage next. If occupied-link cost controls it, vary transverse geometry with matched interior probes. If attribution is mixed, prioritise a larger box with longitudinal margins and a fixed hold. No outcome here derives alpha.

Save per-state energies and diagnostics, raw profiles, contrasts and brackets, derivative checks, quadrature and corner tables, code, a plot of both angles and their difference, and a report separating numerical checks from physical conclusions. This document contains the design and endpoint audit only.
