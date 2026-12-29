# Phase 313 | What survives regrouping and clock variation?

[Plan](phase313-plan.md) · [Code](../scripts/phase313.py) · [Data](../data/phase313/) · [Phase 312](phase312-results.md)

**[interpretation] Decision.** All four octagon reductions preserve a leading common-mode response while losing distinct defect records. A calibrated relative-entropy experiment measures kinetic inertia in a quadratic Gibbs model. Entropy, area saturation and modular gaps alone do not set that calibration. In a conditional vector-field extension two additive coefficients survive regrouping. Their geometric mean controls the crossing phase and generally fails additivity itself.

## A. Operations depend on access

[interpretation] Follow the [124 access distinctions](phase124-access.md) and [133 instrument caveat](phase133-results.md). On one complete shortest orbit take the [125 readings](phase125-results.md) as columns x and set $C_{ij}=x_i^T\Omega x_j$. E1 at equal charge and length cannot distinguish these labels. With calibrated E7, a specified probe j returns a signed column. Its absolute value is available by postprocessing and here is binary. This uses absolute algebraic intersection, not the number of unsigned geometric crossings. Individual probes, coherent filtering and independent local sources are distinct assumptions. No physical implementation of all of them is claimed.

[proved] Let B have the block indicators as columns. A diagonal filter preserves block-constant vectors iff its diagonal is constant on every block, as seen by applying it to the all-ones vector. Every one of the twelve absolute E7 columns fails this test on each of the four Phase 312 partitions. Thus even a classical block label cannot reproduce every specified answer. For a block of size k the squared Euclidean norm lost on projecting a unit site kick is $1-1/k$, giving 1/2, 2/3 or 3/4. See [block tests](../data/phase313/blocks.csv).

## B. Minimum complete descriptions

[proved] Exhaustive subset enumeration gives the following [minimum nonadaptive probe counts](../data/phase313/access.csv) within the shortest orbit. A fixed choice of probe orientations is used. A signed response row may be reversed as a whole. Each passing subset must give distinct rows under the stated convention.

| Task | Octagon A | Decagon B |
|---|---:|---:|
| Distinguishable shortest carrier labels | 12 | 5 |
| Absolute crossing probes alone | 4 | 3 |
| Signed probes up to row reversal | 4 | 3 |
| Absolute probes plus iterative neighbour counts | 2 | 2 |
| Uniform free spatial profile at common clock | 1 | 1 |
| Linear response space for one site kick at common clock | 4 | 3 |

[proved] For the neighbour test, initialise one class, then split by probe answers and by neighbour counts into each current class until stable. No stable refinement respecting the probes can merge labels separated by any step, by induction. This tests exact block descriptions with access to the graph. It does not show two physical detectors suffice. If arbitrary products of diagonal filters are implementable, distinct binary signatures also give site projectors by multiplying each filter or its complement. With adjacency these generate all matrix units by the path argument in 312.

[proved] For the last row, the minimal invariant subspace containing site zero is the span of $e_0,Le_0,\dots,L^{N-1}e_0$ by closure of powers of the graph Laplacian L. Exact integer ranks give the table. The other sites are equivalent by symmetry at common clock. These ranks concern a second-order coordinate space, before doubling for momenta. They do not imply that either four-channel partition in 312 contains a local source. Under the split clocks in G the ranks for site zero at zero spatial momentum rise to 9 and 5.

## C. An additive measure

[proved] A positive measure on a finite carrier set has the form $\mu(B)=\sum_{i\in B}w_i$ by disjoint additivity. Transitive symmetry forces all singleton weights equal but leaves their common scale free. For a diagonal kinetic matrix T, a common velocity on a subset gives weights $w_i=T_{ii}$. More generally $\mu(B)=1_B^TT1_B$ is additive for every disjoint pair iff all off-diagonal entries vanish, as follows by testing two distinct singletons. Preservation of the full uniform norm alone is weaker. For any partition, $B1=1$ implies $1^TB^TTB1=1^TT1$ even with cross terms.

[proved] Normalising the weights gives a probability distribution. Writing $p_i=p_b p_{i|b}$ shows that Shannon entropy decreases by $\sum_b p_b H(p_{i|b})$ on discarding within-block labels. At equal weights, collapsing twelve labels to four retains total weight but changes entropy from $\log12$ to $\log4$. The weighted count and the Shannon entropy are distinct.

## D. Information cost of motion

[proved] In a conditional canonical model take $\hbar=1$, positive T and V, $H=(p^TT^{-1}p+x^TVx)/2$ and $\rho=e^{-\beta H}/Z$. Displace the momenta by d with $\exp(i d^Tx)$. For the shifted state the von Neumann entropy is unchanged by unitarity. Using $-\log\rho=\beta H+\log Z$ and zero initial mean momentum gives
$$
D(\rho_d\Vert\rho)=\frac{\beta}{2}d^TT^{-1}d.
$$
For a prescribed velocity change $d=Tv$, this becomes $\beta v^TTv/2$. Consequently the curvature of this relative entropy for a common velocity on a subset measures $\beta\mu(B)$. Holding momentum fixed measures inverse inertia. For a common direction and its conjugate calibrated impulse in a single oscillator, the ratio of the two curvatures is $t^2$.

[interpretation] The [oscillator check](../data/phase313/displacement.csv) exponentiates displacement matrices in 32 and 64 levels. At unit frequency and inverse temperature, t = 2 and displacement magnitude 0.4, fixed velocity costs 0.16 nats and fixed momentum costs 0.04. The 64-level results for all six tests agree within $10^{-8}$. This calculation assumes a canonical field ruler and the ability to prepare known boosts. The earlier algebra did not supply those operations for electromagnetic channels.

## E. Can modular evolution select the unit?

[proved] Compare $T=tI$, $V=t(L+\epsilon^2 I)$ at fixed positive pinning frequency $\epsilon$. The regulator makes the zero oscillator thermal state normalisable. At frequency $\omega$ the canonical rescaling $x'=\sqrt t\,x,\ p'=p/\sqrt t$ eliminates t. The level spacings and Gibbs probabilities are unchanged. With $\nu=\frac12\coth(\beta\omega/2)$ from the geometric occupation sum, the variances are $Q=\nu/(t\omega)$ and $P=\nu t\omega$. Their product and every modular gap are unchanged. The calibrated ratio $\sqrt{P/Q}/\omega$ recovers t. All local reduced entropies also agree across t because the transformation is a product of site squeezes. Keeping a specified source coupled to the same x distinguishes these models. Transforming the source along with the variables would merely change units.

[interpretation] Thus a full state on a calibrated canonical algebra carries more information than its spectrum. In the [thermal controls](../data/phase313/thermal.csv) the gap and both variances recover the inverse kinetic matrix at $\beta=1$. No elementary physical inertia unit follows without the correspondence from the defect operation to that algebra.

## F. Planck-area test

[interpretation] Grant the [242](phase242-results.md) and [307](phase307-results.md) diagnostic $A/G=4S$ in natural units. Applying horizon saturation to a finite graph is an extra premise. For the octagon at $\epsilon=0.5,\ \beta=1$ the following models share the full Gibbs entropy. The last column is the corresponding **unpinned** graph coefficient. The regulated finite system itself has no massless pole.

| t | Entropy, nats | Assigned A/G | Uniform inertia | Unpinned residue |
|---:|---:|---:|---:|---:|
| 0.5 | 5.014821 | 20.059286 | 6 | 1/6 |
| 1 | 5.014821 | 20.059286 | 12 | 1/12 |
| 2 | 5.014821 | 20.059286 | 24 | 1/24 |

[proved] Equal entropy assigns equal area by construction while the response changes fourfold. The sum of site entropies is about 10.093032 nats here, different from the joint entropy. As the pin is removed the zero-oscillator occupation diverges. No finite horizon entropy in that limit has been deduced.

## G. Temporal warping

[interpretation] Add a three-dimensional quadratic vector-field control. For prescribed positive channel clock factors $n_i$ and weights $t_i$, assign electric coefficients $T_i=t_i/n_i$ and magnetic coefficients $S_i=t_i n_i$. This uses the inverse lapse for time derivatives and the direct lapse for spatial gradients. Keep the connected internal locking matrix L fixed to isolate the effect. Use transverse kernel $L+k^2S-\omega^2T$ and static potential kernel $L+k^2T$, with a source fixed per coordinate time. These are stipulated kernels. The graph has not derived Maxwell theory, gravity or a universal metric. Channel-dependent lapses differ from a common spacetime lapse.

[proved] Define $\mathcal T=\sum T_i$ and $\mathcal S=\sum S_i$. The zero vector of L is the uniform direction u. On its orthogonal complement L is invertible. Eliminating that complement changes the uniform scalar kernel only at second order in $k^2,\omega^2$ because the off-diagonal terms vanish at zero. Therefore
$$
c_*^2=\mathcal S/\mathcal T,\qquad
\lim_{k\to0} k^2 e_i^T(L+k^2T)^{-1}e_i=1/\mathcal T.
$$
For the unit source convention of [309](phase309-results.md), a Coulomb coefficient $1/(4\pi\mathcal T)$ accumulated over a crossing gives the conditional phase
$$
\phi_*=\frac{1}{4\pi\sqrt{\mathcal T\mathcal S}} .
$$

[proved] A common multiplication of every lapse cancels from the phase. Cauchy–Schwarz gives $\sqrt{\mathcal T\mathcal S}\ge\sum_i t_i$, with equality precisely for common lapse. Relative to the common-clock case, the phase ratio is at most one. For a partition this argument also gives
$$
\sum_i t_i\ \le\ \sum_b\sqrt{\mathcal T_b\mathcal S_b}\ \le\
\sqrt{\mathcal T\mathcal S}.
$$
The second equality requires equal block ratios $\mathcal S_b/\mathcal T_b$. Keeping both block sums always preserves the leading phase. Adding their geometric means generally does not.

[interpretation] [Numerical controls](../data/phase313/warp.csv) use unit weights. In the split case the first six octagon labels run at half rate and the other six at unit rate. The aligned case slows just the pair {0,2}. These choices illustrate sensitivity, without a dynamical reason to favour those labels.

| Octagon lapse | T sum | S sum | Speed | Phase / flat | Closed 312 reductions |
|---|---:|---:|---:|---:|---:|
| All 1 | 12 | 12 | 1 | 1 | 4 |
| All 1/2 | 24 | 6 | 0.5 | 1 | 4 |
| Site zero at 1/2 | 13 | 11.5 | 0.940540 | 0.981433 | 0 |
| First six at 1/2 | 18 | 9 | 0.707107 | 0.942809 | 0 |
| Pair at 1/2 | 14 | 11 | 0.886405 | 0.966988 | 1 |

[interpretation] Full generalized eigenvalues, static inverses and block-restricted controls agree with the leading expressions to within 0.1% at $k=0.001$. Closure requires the block subspace to be invariant under both $T^{-1}L$ and $T^{-1}S$. Under split clocks none passes, yet the restricted actions retain the leading coefficient because each contains u. Agreement at long wavelengths is insufficient for full dynamical equivalence.

## H. Assessment

[interpretation] The invariant in this extension is a pair of additive response measures. The geometric mean governs the conditional interaction. For the half-slow octagon the exact ratio is $12/\sqrt{18\cdot9}=2\sqrt2/3$. Its value is specific to the imposed clocks. No physical fine-structure constant is extracted. Multiplying all kinetic and magnetic weights by a common factor leaves the speed unchanged and divides the leading phase by that factor. Charge normalisation is another independent input.

[conjecture] A useful next test would derive whether a single signed defect operation supplies two conjugate, absolutely calibrated displacements. The relative-entropy curvatures in D would then give an independent metric estimate. First check whether both operations are available on the same algebra and whether the implied phase survives every permitted rescaling. If either fails, further clock scans cannot repair the missing calibration.

## Reproduction

[interpretation] Run `python -B scripts/phase313.py` with NumPy, SciPy and SymPy from the repository root. Inputs are the Phase 125 arrays, Phase 310–311 helpers and Phase 312 partition table. Assertions cover probe counts, rank and block controls, covariance inversion, oscillator displacement and infrared response.
