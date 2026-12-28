# Phase 272 | Separating charge response and collective modes

[Plan](phase272-plan.md) · [Phase 271](phase271-results.md) · [Numerical results](../data/phase272/)

**The component that reverses with one charge is closer to the discrete Coulomb shape than the full opposite-charge energy.** It still varies with the imposed angle. On a five-cell ladder both fields retain substantial weight at one excitation energy. A nonzero uniform energy accounts for much of the apparent change in speed.

![Cube source profiles and squared energy versus squared lattice momentum](../data/phase272/comparison.png)

## A. Match the Green function to the graph

Use the twelve unit-weight edges of the open cube. With incidence matrix D (edges by vertices), the graph Laplacian is L = DᵀD. The pseudoinverse G has the constant mode removed. We verified LG = I − 11ᵀ/8. For opposite sources, test V(d) = C − A G(d), with d the graph distance. The shifts are connected energies after subtracting both screened single-source costs as in Phase 271.

The increment ratio R = (V₂ − V₁)/(V₃ − V₂) cancels the offset and scale. The successive decreases of G are 1/12 and 1/24. This gives **R = 2** versus **4.12299** at θ = π/4, g = 1, link rate 1 and matter fugacity 1/2. The observed middle point lies 0.00077144 above the line through the endpoints in Green-function coordinates.

For a screened comparison take Gμ = (L + μI)⁻¹ with μ > 0. At distances 2 and 3, the resolvent equations are (3 + μ)G₂ = 2G₁ + G₃ and (3 + μ)G₃ = 3G₂. Hence R = 2 + μ/2, also giving the unscreened result in the limit. The fitted μ = 4.24598 interpolates three energies with three parameters C, A and μ. This leaves zero degrees of freedom for validation.

### Reversing one charge

As an additional test we solved the same-sign sectors using all six dynamical faces. We kept the same screened single-source subtraction. A single bilinear interaction predicts opposite increments for like and unlike charges even if their offsets differ. Instead their increments sum to 0.005059 and 0.000416. The Gauss constraint forces different total mobile charges in the two sectors, so screening and finite-volume effects enter this comparison.

Define the parts even and odd under reversal of **one** source by (V₊₊ + V₊₋)/2 and (V₊₊ − V₊₋)/2 respectively.

| d | Unlike | Like | Even | Odd |
|---:|---:|---:|---:|---:|
| 1 | −0.005308 | −0.000580 | −0.002944 | +0.002364 |
| 2 | −0.000813 | −0.000016 | −0.000414 | +0.000399 |
| 3 | +0.000277 | −0.000690 | −0.000206 | −0.000484 |

For the odd part **R = 2.22718**, 11.4% above the unscreened value. The two intervals imply amplitudes 0.02358 and 0.02118 in graph units. In the quadratic coefficient at small θ, the odd ratio is **1.80205**, below the positive-screening range. This decomposition is an exploratory result. Every contribution odd in either unit charge survives, so it does not isolate linear response. Tuning the angle to cross 2 would consume the one shape test available.

## B. Same edges, different allowed loops

Remove the two cap moves and their orientation spins while keeping all twelve edges and the same link dynamics. The resulting periodic four-cell ladder has the same graph Laplacian. Its vacuum energy independently matches the four-cell translation calculation. The table gives opposite-charge connected energies and their small-angle coefficients.

| Pair from vertex 0 | d | Coefficient of θ² | V at π/4 |
|---|---:|---:|---:|
| Along leg to 1 | 1 | −0.002934 | −0.002366 |
| Across rung to 4 | 1 | −0.008399 | −0.004754 |
| Along leg to 2 | 2 | −0.001879 | −0.001467 |
| Across legs to 5 | 2 | −0.001574 | −0.000337 |
| Across legs to 6 | 3 | −0.001050 | −0.000163 |

Even equal-distance edges now disagree. The allowed face dynamics supply information absent from the unweighted graph Laplacian.

## C. Larger dynamical ladder

We kept every link and face configuration allowed by Phase 271. To avoid assembling the full five-cell matrix, we grouped configurations under translations, leg exchange and simultaneous charge conjugation. Both involutions reverse face orientations. In the rephased X basis their spin factor is (−1) to the number of excited spins. Normalised orbit sums include the momentum phase and both symmetry signs. Incompatible stabilisers give zero. We assembled representative rows, tested Hermiticity and reconstructed normalised eigenvectors.

The reference state is the minimum in the uniform even-even sector. The rung flux and face Z operators are both odd under each involution. We measured the lowest level in that joint odd sector at each listed momentum. This reproduces the Phase 271 gaps and weights at lengths 3 and 4 at g = 1. For length 5 the full space has 16,281,504 states and the first-momentum odd block has 830,934. A lower ground state in an unexamined symmetry sector at length 5 has not been excluded. All reported eigensolver residuals are below 10⁻⁸.

## D. Dispersion and spectral weight

Let k = 2 sin(πm/L) and Δ be the measured uniform odd gap. Fractions denote the share of each operator's own static power at the measured level. They need not sum to one.

| L | Δ | First energy | Energy / k | Flux share | Orientation share | (E² − Δ²)/k² |
|---:|---:|---:|---:|---:|---:|---:|
| 3 | 0.91772 | 1.48232 | 0.856 | 43.36% | 45.92% | 0.45169 |
| 4 | 0.91421 | 1.33248 | 0.942 | 52.89% | 30.48% | 0.46987 |
| 5 | 0.91272 | 1.21791 | 1.036 | 53.75% | 22.24% | 0.47051 |

At zero momentum the level has about 9.3% of orientation power and negligible rung power. Its continuity with the shared level is a hypothesis. The data are consistent with a gapped comparison E² = Δ² + b k² at first momentum. Averaging the three slopes gives b = 0.46402. Using each length's own Δ, this predicts second-momentum energies of 1.64069 and 1.58490 for L = 4 and 5. The measured values are 1.58539 and 1.54973, about 3.5% and 2.3% lower than predicted relative to the measurements. The chart uses the mean squared uniform gap for the guide line.

The second momentum of length 4 was known from Phase 271. Length 5 adds a new comparison. The smallest nonzero k is still 1.176, and the transverse width is fixed. The calculation establishes neither a bulk mass nor a limiting light speed.

## E. Does mixing fix a coupling?

At L = 3 and θ = π/4 we varied only the orientation flip rate g. The last column uses the full cube's opposite-charge small-angle response from Phase 271, a separate static diagnostic.

| g | First odd energy | Flux share | Orientation share | Static quadratic R |
|---:|---:|---:|---:|---:|
| 0.25 | 0.43243 | 0.97% | 98.71% | 4.830 |
| 1 | 1.48232 | 43.36% | 45.92% | 4.611 |
| 4 | 1.75252 | 83.14% | 1.09% | 4.491 |

The lowest level changes character strongly. Following only the minimum could conceal a transfer of weight between branches. These dimensionless fractions vary even without changing the overall time unit.

## F. Implications for the fine-structure constant

No value of α follows. The graph amplitudes depend on conventions and model parameters. A dimensionless crossing phase would additionally require a common propagation speed and a justified continuum normalisation. The closest approach to a Coulomb shape came from reversing a charge, and the small-angle check shows that the agreement varies.

For the next phase, keep θ and g fixed. Test the odd part on a larger geometry with more inequivalent separations and predict unused distances. In parallel, track several levels by their flux and orientation overlaps as g varies. That would distinguish weight transfer from a genuinely softening shared excitation.

## Reproduction

Run from the repository root with NumPy, SciPy, Matplotlib and the Phase 271 reference tables. The five-cell calculation requires substantial memory.

~~~powershell
$env:OPENBLAS_NUM_THREADS=1
python -B scripts/phase272static.py
python -B scripts/phase272ladder.py
python -B scripts/phase272higher.py
python -B scripts/phase272check.py
~~~

In profiles.csv and components.csv step 0 is the θ² coefficient, positive steps are multiples of π/4 and g = −1 labels the rapid-flip projection. In controls.csv caps = 0 gives the ladder with opposite sources, end −1 is vacuum and end 0 is a single source. The two corresponding connected entries are placeholders. Caps = 1 gives the full cube with like sources. In modes.csv E is the reference energy and gap is the excitation energy.
