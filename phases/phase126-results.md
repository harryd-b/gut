# Phase 126 — Does efficient reconstruction select Bolza?

23 December 2026 · Unrefereed experiment · [Preregistered criteria](phase126-registration.md) · [Full scores](../data/phase126/scores126.csv)

**Decision. Reject unique selection by reconstruction efficiency in this test.** The regular decagon reached the target earlier. The regular octagon performed best at exactly 12 rows. Both exactly recover from their first complete equal-length group. These outcomes depend on which observations are charged to the observer. Neither the cost in bits nor the physical availability of those rows has been established.

## Decisive comparison

We estimated the marked genus-two Hodge metric from signed intersections with four fixed probes. Errors are relative Frobenius norm, expressed as percentages. The count is the number of carrier rows supplied, excluding setup of the common reference probes. Each row contains four integers. The observer is given the shortest rows in order, which already assumes access to a ranked catalogue. The unit is neither one bit nor one physical measurement.

| Rows | Bolza moment | Decagon moment | Bolza direction | Decagon direction |
|---:|---:|---:|---:|---:|
| 5 | 57.13 | ~0 | 105.05 | ~0 |
| 12 | ~0 | 18.70 | ~0 | 18.25 |
| 100 | 1.52 | 1.37 | 3.02 | 2.25 |
| 500 | 1.70 | 0.61 | 1.81 | 0.61 |
| 6,000 | 0.12 | 0.05 | 0.14 | 0.07 |

For Bolza at 5 the table uses exact subset medians rather than Monte Carlo. Values marked ~0 are at numerical precision. The decagon's first complete group contains five rows. Bolza's contains twelve. Among all 792 choices of five of Bolza's first twelve, none met 5% with either estimator. Nine of the 495 four-row subsets did, so twelve is **not** a minimum for a strategically informed observer. It is the first budget meeting the typical-error criterion in the specified protocol. At four rows all five decagon subsets failed. Results need not improve monotonically as partial groups are added.

The order reversal also appears in a metric invariant under simultaneous change of integral basis. The root mean square log generalised eigenvalue error for the moment method at five rows was 0.667 for Bolza (exact subset median) versus numerical zero for the decagon. At twelve rows it was numerical zero versus 0.277. Completing the group crossing the 100-row cutoff costs 120 rows for Bolza and 105 for the decagon. Both then return the target to numerical precision. This follows from the rotational argument in [phase 125](phase125-results.md) when the complete group sum has full rank.

## Two paths through Bolza

Angular widths between consecutive vertex radii equal π/4 times (1+t vᵢ), repeated on opposite sides. A uses v = (1,−1,0.35,−0.35), B uses (1,0.4,−0.55,−0.85). For each, we solved the circumradius for total interior angle 2π. Opposite sides match by translations and all eight vertices are identified. The path parameter measures fractional angular perturbations, not distance in moduli space. The two signs on A are mirror related, not independent surfaces. Half-turn symmetry remains. Two paths do not span genus-two moduli space.

| Path, signed perturbation | Error at 12 rows, both methods | First tested ≤5%, moment / direction | Moment error at 6,000 |
|---|---:|---:|---:|
| O, regular | ~0 | 12 / 12 | 0.12% |
| A ±2% | 1.70% | 12 / 12 | 0.59% |
| A ±8% | 6.78% | 200 / 500 | 0.35% |
| A ±20% | 16.79% | 500 / 500 | 0.32% |
| B −2%, +2% | 1.55%, 1.56% | 12 / 12 each | 0.58%, 0.61% |
| B −8%, +8% | 6.11%, 6.31% | 200 / 200 each | 0.39%, 0.39% |
| B −20%, +20% | 14.92%, 16.18% | 48 / 48 each | 0.22%, 0.45% |

**Why twelve looks special.** For every perturbed octagon the first twelve intersection vectors form exactly the same multiset up to sign as on Bolza. Their internal order and ties may change. Neither working estimator uses that internal order after truncation. They therefore output the Bolza matrix at twelve for every one of these geometries. The increasing error at this budget measures how far the target moves from that constant answer. The estimator cannot identify the deformation there. At 6,000 rows all twelve perturbed targets were recovered to within 0.62% by the moment method. This is numerical evidence for the Hodge estimation step, with no inversion to polygon coordinates.

This gives a local explanation independent of the sample grid. The gap after the twelfth Bolza geodesic persists for sufficiently small deformations by uniform bilipschitz control of all lengths on a compact marked surface. The first twelve free homotopy classes then remain the same set, with unchanged homology. Within that neighbourhood the estimate using those twelve rows is constant. By Torelli, genuinely nonisometric surfaces have different marked Hodge targets. Bolza gives a strict local minimum of exact error **for this particular budget and these set-based estimators**. At positive tolerance an entire neighbourhood passes. This argument is not a physical reason to choose that budget.

## Robustness

Typical relative errors over 100 trials with seed 126. For random or biased retention draw from the first 1,800 rows. Bias weights a zero intersection with the first probe eightfold. For noise perturb one uniformly selected component by ±1 in 5% of the first 900 rows.

| Test | Bolza moment / direction | Decagon moment / direction |
|---|---:|---:|
| Keep 180 at random | 8.69% / 12.04% | 8.15% / 10.93% |
| Keep 900 at random | 3.02% / 3.95% | 2.64% / 3.47% |
| Keep 900 with bias | 11.87% / 21.70% | 11.10% / 19.53% |
| Corrupt 45 of 900 | 1.10% / 1.07% | 1.45% / 1.32% |

Bolza fares better in the last comparison. Selection bias is more damaging here than this particular noise. The random trials resample fixed catalogues and do not estimate a population distribution over surfaces. Small differences between trial summaries should not be treated as statistically decisive.

## Methods, checks and limitations

* [Catalogue generator](../scripts/phase126_shapes.py) generalises the [phase 125 search](../scripts/phase125_generate.py) to unequal side distances. It picks the first neighbouring move strictly reducing displacement. Length cutoff 12 produced 7,404–7,610 primitive rows per octagon. All catalogues agreed with independent shorter searches at 10.5 with ordinary and 9% wider displacement bounds, up to signs and permutations within ties. The regular case matched the original phase 125 prefix. Numerical enumeration retains the tolerances of phase 125. D reuses the decagon catalogue.
* [Independent targets](../scripts/phase126_fem.py) minimise Dirichlet energy of multivalued scalar potentials with specified period jumps across paired sides. Hyperbolic midpoint refinement and cotangent stiffness on intrinsic comparison triangles give 2,048, 8,192 and 32,768 triangles. The finest raw matrices differ from their compatible projections by at most 0.014% relative. Changing from middle to fine projected targets changes them by less than 0.010%. These are convergence diagnostics, not rigorous error bounds. Projected regular target agrees with the independent symmetry answer within 10⁻¹³. Decagon target uses the phase 125 symmetry calculation.
* [Estimation](../scripts/phase126_test.py) compares compatibility-projected second moments with five rounds of angular reweighting by inverse squared Mahalanobis length followed by the same projection. The methods share data and projection. Their agreement is not independent evidence for a physical law. The original phase 124 median method gave no positive-definite typical estimate in this grid. Invalid matrices are scored as infinite error. The basis-invariant score applies to the error measure, not necessarily to the sampling intervention.
* The original grid began at twelve rows and used ±8% and ±20%. After seeing the group-boundary effect we added budgets 4–11, ±2% and [exact subset counts](../scripts/phase126_ties.py). The CSV uses the upper middle and index floor(0.9n) for repeated trials. A deterministic complete block is scored once. The exact subset comparison supersedes sampled estimates within the first group. First passing budget means first grid point, not sustained accuracy. There is no uniform optimality claim.
* No mass assignments or four-dimensional smooth structure were recovered. No measured physical catalogue was used. The real remaining question is what determines which carrier rows an internal observer can access and at what cost. Optimising a metric chosen after seeing the results would add an arbitrary preference.

## Reproduction

From the repository root with Python, NumPy and SciPy, the first two commands rerun scoring and exhaustive subset checks using saved data. The remaining commands independently regenerate the numerical experiment in a new directory.

~~~powershell
python -B scripts/phase126_test.py data/phase126
python -B scripts/phase126_ties.py data/phase126
New-Item -ItemType Directory -Force work126
python -B scripts/phase126_shapes.py work126/geo126 10.5 1
python -B scripts/phase126_shapes.py work126/geo126extra 10.5 1.09
python -B scripts/phase126_shapes.py work126/geo126long 12 1
python -B scripts/phase126_fem.py work126/ref126.npz
python -B scripts/phase126_test.py work126 --verify
python -B scripts/phase126_ties.py work126
~~~
