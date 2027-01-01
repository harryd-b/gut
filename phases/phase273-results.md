# Phase 273 | Charge reversal and field mixing

[Plan](phase273-plan.md) · [Phase 272](phase272-results.md) · [Data](../data/phase273/)

**The apparent Coulomb law along one leg fails across the strip.** A uniform positive screening term cannot fix the discrepancy. The periodic spectra show a different effect. A low excitation continuously exchanges flux and orientation weight while retaining a finite gap at the sampled rates.

![The fitted and held-out legs and the changing response of the lowest mode](../data/phase273/response.png)

## A. Separate the two static components

Use an open strip with five rungs, ten vertices, thirteen links and four elementary faces. Fix a positive unit source at the first top corner. Use the Phase 271 Hamiltonian with θ = π/4, flip rate g = 1, link and face rates 1 and matter fugacity 1/2. Solve both signs at all nine other sites, the vacuum and three inequivalent single-source positions. Rung exchange and end reflection relate the remaining single positions. Charge conjugation relates the single signs. The largest sector has 1,452,720 states.

Subtract each site's own single-source cost. For a second source of sign s at j,

$$
V_s(j)=E_{+,s}(0,j)-E_+(0)-E_s(j)+E_{\rm vac},
\qquad V_{\rm even,odd}=(V_+\pm V_-)/2 .
$$

The even part is the average, the odd part the half difference. This reversal changes the required total compensating matter charge. It is distinct from the global sign symmetry of the vacuum used in the spectral calculation. Both static parts can include screening and boundary effects.

| Steps along strip | Even, same leg | Odd, same leg | Even, opposite leg | Odd, opposite leg | Odd prediction, opposite leg |
|---:|---:|---:|---:|---:|---:|
| 0 | — | — | −4.107 | +0.500 | +1.806 |
| 1 | −2.598 | +1.450 | −0.341 | −1.132 | +1.220 |
| 2 | −0.572 | +0.661 | −0.170 | −0.420 | +0.638 |
| 3 | −0.117 | +0.253 | −0.058 | −0.081 | +0.218 |
| 4 | −0.033 | +0.010 | −0.022 | −0.123 | +0.003 |

Table entries are 1,000 times the connected energies in model units. The even part is negative throughout this sample. The odd part changes sign between legs at every nonzero longitudinal separation.

## B. Predict the unused sites

Let L be the unit-edge graph Laplacian with open ends and G its pseudoinverse. The least-squares fit of the same-leg odd response to C + A G₀ⱼ gives C = 0.00088728 and A = 0.00220416. Keep those values fixed across the strip.

| Observable | Same-leg RMS error | Opposite-leg RMS error | Opposite-leg error using only the training mean |
|---|---:|---:|---:|
| Full energy at π/4 | 0.00002094 | 0.00130092 | 0.00099807 |
| Coefficient of θ², g = 1 | 0.00002859 | 0.00149834 | 0.00117381 |
| Coefficient of θ², rapid flips | 0.00024178 | 0.00402903 | 0.00322542 |

Each row has its own same-leg fit. The full-energy error grows about 62-fold on the unused sites. All three predictions do worse there than the constant baseline.

### A screening check independent of the fit

After seeing the sign change, we tested a necessary condition for any model of the form C + A(L + μI)⁻¹ with μ > 0, also valid for G at μ = 0. Subtract the rows on the two legs at the same column x to form Dₓ = Vodd(top,x) − Vodd(bottom,x). The constant drops out and the pseudoinverse's uniform background cancels. The two graph equations at the far end imply

$$
D_3=(3+\mu)D_4 .
$$

The coefficient 3 consists of one longitudinal link and twice the rung contribution. For interior columns the corresponding equation is Dₓ₋₁ + Dₓ₊₁ = (4 + μ)Dₓ. We verified the boundary identity on explicit Green matrices at μ = 0, 0.25, 1 and 4.

At π/4 the measured D₃/D₄ is **2.49065**, below the minimum 3. The implied μ at columns 2, 3 and 4 is −1.304, −0.357 and −0.509 respectively. Even a single negative parameter would be inconsistent. Both quadratic controls also fall below 3. This excludes a uniform scalar screening correction on this strip. It leaves more general kernels and a larger-volume limit open.

## C. Track several levels

Use periodic two-leg ladders for the propagation test. Keep the Phase 272 translation and joint leg-exchange and charge-conjugation blocks. For each length and flip rate, reference the minimum in the uniform even-even sector. Solve ten low eigenpairs in each odd-odd block at momentum indices 0 and 1. Retain eight with two extra levels for matching. The 304 retained records include zero-phase controls. We checked the projected probes' norms, orthogonality through QR, eigenpair residuals and agreement with existing Phase 272 values at common parameters.

Match successive rates at fixed length, angle and momentum by maximising total squared eigenvector overlap over one-to-one assignments. A match near the truncated boundary or a degeneracy has limited meaning. At length 3 and first momentum the lowest state matched the preceding lowest state at all twelve steps with squared overlap at least **0.977**.

At g = 1, length 3 and first momentum two distinct levels carry substantial power.

| Energy above reference | Rung flux power | Orientation power |
|---:|---:|---:|
| 1.48232 | 43.36% | 45.92% |
| 2.3118 | 31.62% | 48.05% |

These percentages refer to separate operator norms. They are neither probabilities of two mutually exclusive fields nor coupling constants.

## D. Does the excitation soften to zero?

| Cells | g | Uniform odd gap | First-momentum odd gap | Flux share at first momentum | Orientation share |
|---:|---:|---:|---:|---:|---:|
| 3 | 0.25 | 0.45682 | 0.43243 | 0.97% | 98.71% |
| 3 | 0.5 | 0.7644 | 0.8625 | 5.44% | 93.01% |
| 3 | 1 | 0.91772 | 1.48232 | 43.36% | 45.92% |
| 3 | 4 | 0.95624 | 1.75252 | 83.14% | 1.09% |
| 4 | 1 | 0.91421 | 1.33248 | 52.89% | 30.48% |
| 5, Phase 272 | 1 | 0.91272 | 1.21791 | 53.75% | 22.24% |

No gap closed at any sampled positive flip rate in these blocks. The relatively stable uniform gap at g = 1 is visible to orientation, with negligible uniform rung overlap. The first-momentum level is visible to both. The calculations do not establish continuity between them in the bulk. Other sectors, rates between samples and a wider lattice remain untested.

## E. What controls the sharing?

At length 4 the first level's flux share rises from 8.74% at g = 0.5 to 70.15% at 1.5 while its orientation share falls from 88.27% to 9.13%. At length 3, g = 1.125 the fourth level carries about 51.65% of orientation power. By g = 1.25 its best match is the sixth level with overlap about 0.70. Tracking only the lowest energy would miss that redistribution.

At θ = 0 the exact ground state is the reversible vacuum times the unexcited X spins. We used it directly and checked its residual because a sparse solver missed the exact zero in a trial run. The decoupled orientation excitation costs 2g. The largest product of the two power fractions among retained control levels was below 10⁻²⁶. Switching on the phase mixes the probes, and the sharing remains strongly rate dependent.

## F. Implications for α

A local sign reversal separates static responses. A global symmetry classifies the vacuum excitations. There is no demonstrated one-to-one assignment between these decompositions. The scalar graph amplitude fails the directional test and the power fractions vary with a free rate. No electromagnetic coupling or light speed was supplied or inferred.

A useful next test would compute the response to a weak, continuously variable neutral source and resolve symmetric and antisymmetric combinations across the legs. Predict both from a dynamical response matrix measured in the same geometry. This would test whether the discrepancy comes from nonlinear screening by integer sources or persists in the linear regime.

## Reproduction

Run from the repository root with NumPy, SciPy, Matplotlib and the Phase 272 tables. The strip calculation uses three worker processes. The Phase 272 block builder was extracted for reuse and its three- and four-cell outputs checked against saved results.

~~~powershell
$env:OPENBLAS_NUM_THREADS=1
python -B scripts/phase273strip.py
python -B scripts/phase273bands.py
python -B scripts/phase273check.py
~~~

In strip.csv sign 0 denotes a single source, with end −1 for vacuum. In profiles.csv and boundary.csv cases 0, 1 and 2 denote the rapid-flip quadratic coefficient, finite-g quadratic coefficient and full energy respectively. In bands.csv step is θ in units of π/4, ranks start at zero and previousRank = −1 starts a scan. Numerical residuals below 10⁻⁷ check eigenpairs, not completeness or finite-size effects.
