# Phase 280 | What reverses when we hold the charges?

[Registered plan](phase280-plan.md) · [Phase 279](phase279-results.md) · [Data and diagnostics](../data/phase280/)

**Only the baseline-subtracted centre curvature changed sign in the scan.** At every sampled holding weight the full curvature was positive on the centre row and negative on the outer row. Where we place the charges remains decisive.

![The centre curves at zero and pi/4 intersect near 0.4585. The outer curves stay apart.](../data/phase280/curvature.png)

## A. An exact constraint on the local explanation

Keep the open 5 × 3 grid and fixed charge sectors. Weight 0 disables link moves including their diagonal cost. Weight 1 retains the entire diagonal when projecting out those moves. On the common path $H=H_{\rm off}+\lambda V$, only the escape diagonal V changes. All weights still immobilise the charges.

For a link from an isolated unit charge to a neutral neighbour, write $t=q_i F_{\rm outward}$. Only the move reducing the original charge is permitted by the charge bound. Its rate for $t=-1,0,1$ is respectively 0, 1/2, 1, including the flux bound. Summing gives

$$
\sum_{e\ni i} v_e=\frac{\deg i}{2}+\frac{q_i}{2}\sum_{e\ni i}F_{\rm outward}
=\frac{\deg i+1}{2}.
$$

Gauss's law fixes this value on **every basis state**. For nonadjacent pairs the two incident sets are disjoint. Their whole contribution is a scalar for each charge placement and cancels in the four-site contrast. It cannot change the eigenvectors. The remaining links join neutral sites and each contributes $(1+F_e^2)/4$. Their number is also additive in the endpoint degrees. Only their flux-dependent part can drive the holding response of K3. The set of remaining links depends on the charge locations, so this does not establish a long-range force.

Adjacent pairs in S and K2 share a link. The proof does not apply to them. We verified all 27 local charge/flux assignments, both partitions of V across 7,493 flux configurations, row reflection, and a 3 × 3 joint matrix against explicit blocks at weight 0.375.

## B–C. What crossed?

For each angle use $K_3=E_{03}+E_{14}-E_{04}-E_{13}$ with column indices on one row. Set $D=K_3(\pi/4)-K_3(0)$. For a distance-only interaction this contrast equals $2V(3)-V(2)-V(4)$, with V here denoting the pair potential. On an open box each term can depend on position separately.

| Row and quantity | Weight 0 | Weight 1 | Range across 1,025 samples |
|---|---:|---:|---:|
| Centre at π/4 | +0.003989 | +0.001398 | +0.001398 to +0.004194 |
| Centre D | +0.003989 | −0.004888 | −0.004888 to +0.003989 |
| Outer at π/4 | −0.000527 | −0.000192 | −0.000527 to −0.000192 |
| Outer D | −0.000527 | −0.003265 | −0.004922 to −0.000527 |

We found one resolved sign bracket for centre D. At 0.4580078125 it was +0.000005354 and at 0.458984375 it was −0.000005893. Both exceed the 0.000002 difference screen in magnitude. The zero-angle curve overtakes the full curve. The baseline rises by 0.006286 while the full curvature falls by 0.002590, accounting respectively for 70.82% and 29.18% of the shift. The crossing follows by continuity from the endpoints. Its position has no established physical significance. Sampling cannot rule out every intervening zero.

## D–E. Which contribution matters?

The original reference partition uses a neutral-link formula everywhere, including at the charges. In the files B includes the constant 22/4. P corrects this reference at charge-touching links. Integrating their expectations along the common path gives

| Change in D | B contribution | P contribution | Observed shift |
|---|---:|---:|---:|
| Centre | −0.008492 | −0.000385 | −0.008876 |
| Outer | −0.000041 | −0.002698 | −0.002739 |

The reference partition assigns about 96% of the centre shift to B and 98% of the outer shift to P. The alternative partition assigns the entire shift on both rows to links joining neutral sites. There is no contradiction. P removes the artificial state dependence introduced by applying the neutral formula to incident edges. Treating its percentage as a direct local energy measurement would be misleading.

### Corner interventions

| Row, D | Off | B alone | P alone | Both | Interaction |
|---|---:|---:|---:|---:|---:|
| Centre | +0.003989 | −0.004485 | +0.005536 | −0.004888 | −0.001950 |
| Outer | −0.000527 | −0.002579 | −0.009711 | −0.003265 | +0.008498 |

On the centre row B alone reverses D. Its effect exceeds twice that of P in both orders and in the integrated split. The interaction magnitude is 22% of the shift, inside the registered 25% threshold. B passes the centre dominance rule. On the outer row the interaction exceeds the net shift and the B effect changes sign with order. Neither component passes. In the complete incident-edge split, incident-only matches off and neutral-only matches full to within 1e−8 on both rows. Mixed corners are algebraic controls.

## F. Implications for the coupling

At the nine common weights the smallest absolute deviations from $3K_2=S$ and $12K_3=S$ were respectively 0.14981 and 0.13743 for full contrasts, and 0.07763 and 0.13743 for angle differences. No tested weight restores a pure inverse-distance law. K2 and S use adjacent pairs, so their contact sensitivity still matters. These results concern a specific finite open grid. They give no value for alpha.

Next test longitudinal margins at fixed four-site separation and hold. Move the quartet off both ends, retain outer and centre placements, then increase transverse width. A response confined to links joining neutral sites can still be caused by the first available links beyond the charges or by boundaries. Measuring contributions by distance from each charge would distinguish those possibilities.

## Verification and reproduction

The main table contains 312 direct solves with an independent random start and a reverse check using continuation on the common path. We used random starts on the forward pass instead of forward continuation to reduce dependence on the previous solution. Maximum residual was 6.81e−12 and restart discrepancy below 3e−14. Minimum sampled gap was 0.01951 including mixed corners. Minimum successive common-path overlap was 0.9906. Phase 279 endpoint energies and first and second flux moments were reproduced within 1e−8.

For K3 we used adaptive Rayleigh–Ritz subspaces built from full eigenvectors, reversed anchor order for the repeat, and evaluated full-space residuals via QR. The 12,444 evaluations include the uniform grid and derivative offsets. Maximum residual was 2.31e−9. Energies agreed with the direct grid within 1e−8. The 0.001 centred differences agreed with expected escape rates within 1.97e−7. Simpson integration through 64 intervals met both 1e−5 checks. These are numerical screens, not rigorous spectrum enclosures.

Run from the repository root with NumPy, SciPy and Matplotlib.

~~~powershell
$env:OPENBLAS_NUM_THREADS=1
python -B scripts/phase280audit.py
python -B scripts/phase280solve.py
python -B scripts/phase280refine.py
python -B scripts/phase280results.py
python -B scripts/phase280plot.py
~~~

In the tables y=0 denotes the outer row and y=1 the centre. Step 0 and 1 denote zero angle and π/4. The label is either the common weight or the sole active component. Near means incident and far means all other edges, regardless of spatial distance. Main contains cut means and second moments for columns 1 to 2. Placement stores centre minus outer. Corner effects use B then P for the reference split and far then near for the incident split.
