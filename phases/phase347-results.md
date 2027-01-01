# Phase 347 | Does geometry fix either mb or v/b?

[Registered tests](phase347-plan.md) · [Calculation](../scripts/phase347.py) · [Phase 346](phase346-results.md)

**[interpretation] Neither combination follows independently from the archived carrier operations. A stronger propagation law on the twelve-site graph forces a common kinetic normalisation. With an identical on-site source this fixes v/b = 1. It leaves mb free.** The extra propagation law changes the massive spectrum outside the subspace tested in 346.

## A. Review before calculation

[interpretation] With $\hbar=c=1$, let b be the canonical common coupling, v the canonical massive coupling per unit balanced source, and $m=M_{\rm pole}/(4\pi f)$. Then $mb=M_{\rm pole}\ell$ with $\ell=b/(4\pi f)$ from [213](phase213-results.md). It measures the winding length in units of the massive range. The magnitude of v/b is the square root of the ratio of pole residues for equally normalised sources. We reserve g for the separate Gram eigenvalue of a factor perturbation. Its extra $\sqrt g$ is not part of v.

| Earlier work | What can enter this test |
|---|---|
| [48](phase48-B3c-fusion-test.md), [106](phase106-synthesis-dictionary.md), [123](phase123-MASS1-control.md) | [interpretation] The specific level–stiffness bridge failed. The dictionary marks the mass law as conjectural. Even matching primitive homology labels did not protect available rate ratios under changes of surface. Neither the conversion to a vector pole nor its relation to f is established. |
| [310](phase310-results.md), [311](phase311-results.md) | [interpretation] The original four-dimensional carrier representation obstructs a distinguished massless line under its full symmetry. A common direction becomes available after changing representation. Its projection weights depend on the metric and source representation. They are not two canonically measured pole residues. |
| [235](phase235-gap.md), [282](phase282-audit.md), [308](phase308-results.md) | [interpretation] The Windows record has a gap after 219. The recovered [graph code](../scripts/phase235_core.py) gives an explicit binary pairing and adjacency. The graph kinematics are reproducible. The missing 220–234 archive cannot be used to claim a bridge. The available two-pole and modular tests separate frequencies from overlaps. |
| [329 C](phase329-results.md), [333](phase333-results.md) | [interpretation] The equal local vertices, canonical kinetic matrix and unit mass on the entire complement are supplied. They give both combinations equal to one at baseline by construction. The mean flux called m in 329 is a different quantity. |
| [341](phase341-results.md), [344](phase344-results.md), [345](phase345-results.md) | [interpretation] A kinetic change can preserve the winding map. The charged radial Hessian probes the balanced sign span at first order. This specifies which graph modes must be matched for the 346 comparisons. |

## B. Two independently variable combinations

[proved] Let $P=\mathbf1\mathbf1^T/12$, $Q=I-P$, and write K for the kinetic matrix, H for the mass-squared term before canonical normalisation and V for the source map. The marked Euclidean response at squared momentum h is
$$
D(h)=V^T(hK+H)^{-1}V.
$$
This follows by solving the quadratic field equation for the prescribed source. An invertible field change transforms both quadratic matrices by congruence and the vertex by the transpose, leaving D unchanged. All comparisons use the same site current convention of 329.

[proved] For $K=Z_0P+Z_8Q$, $H=m^2 Z_8 Q$, $V=I$ with positive coefficients, the responses are $1/(hZ_0)$ and $1/[(h+m^2)Z_8]$. Thus
$$
mb=m/\sqrt{Z_0},\qquad v/b=\sqrt{Z_0/Z_8}.
$$
The logarithmic Jacobian with columns $\log Z_0,\log Z_8,\log m$ has rows $(-1/2,0,1)$ and $(1/2,-1/2,0)$. Its first two columns have determinant 1/4. Both combinations can change independently even at fixed m. Its kernel is spanned by $(2,2,1)$, the inverse scaling convention of 346 G.

## C. Keep every vacuum pole and every bare vertex

[proved] Each model below retains all graph permutations, the same labelled winding currents and one massless plus eleven unit-mass poles. The [exact examples](../data/phase347/models.csv) also check D at h = 1/3 and 3.

| $Z_0$ | $Z_8$ | mb | v/b | Common residue | Balanced residue |
|---:|---:|---:|---:|---:|---:|
| 1 | 1 | 1 | 1 | 1 | 1 |
| 4 | 4 | 1/2 | 1 | 1/4 | 1/4 |
| 1 | 4 | 1 | 1/2 | 1 | 1/4 |

[interpretation] A symmetry of the site graph and equal bare sources are insufficient. Changing the residues changes observable response. These examples keep the dense complement structure of 329.

## D. What does graph locality permit?

[proved] Require K and H to vanish on distinct non-neighbouring sites. If the null direction is uniform and all other generalised poles have squared mass $m^2$, put $u=\mathbf1/\sqrt{12}$. Diagonalising $K^{-1/2}HK^{-1/2}$ gives
$$
H=m^2\left[K-\frac{(Ku)(Ku)^T}{u^TKu}\right].
$$
For an invariant K, transitivity gives $Ku=Z_0u$. Every nonedge then has $H_{ij}=-m^2 Z_0/12$, contradicting locality. This exclusion assumes the invariant kinetic form. The contradiction does not concern locality in ordinary spacetime.

[proved] A weaker premise keeps only the poles excited by the ten balanced columns S. The [235 graph](../scripts/phase235_core.py) has $L=6I-A$ with eigenvalues 0, 4, 6, 8 of multiplicities 1, 3, 2, 6. The columns obey $LS=8S$ and have rank six. The three invariant edge-supported matrices come from the diagonal and two edge orbits. Requiring scalar action on S leaves dimension two, spanned by I and A by the [exact ranks](../data/phase347/ranks.csv). Thus take
$$
K=I+tA,\qquad H=(1-2t)L/8,\qquad V=I,\qquad -1/6<t<1/2.
$$
All kinetic diagonals are one. The active mass remains one. Yet $mb=(1+6t)^{-1/2}$ and $v/b=\sqrt{(1+6t)/(1-2t)}$ vary. The other five massive directions need not keep their original poles.

## E. A stronger condition that fixes the kinetic shape

[proved] Impose a single graph propagation rule in the marked site basis,
$$
K^{-1}H=\mu^2 L/8,\qquad \mu>0.
$$
This fixes eigenvectors as well as eigenvalues. The physical active mass is $\mu$. For symmetric edge-supported K, symmetry of H requires $KL=LK$, and locality of H requires $(KL)_{ij}=0$ at every nonedge. Construct one symmetric basis matrix for each of the 12 diagonal positions and 36 edges. For each basis element B stack the entries of $BL-LB$ and the nonedge entries of BL into a column. Exact rational elimination in [the script](../scripts/phase347.py) gives rank **47 of 48**. The identity solves both constraints, so $K=ZI$ with $Z>0$. No invariance under site permutations is needed. Restricting to the three invariant basis matrices gives rank two, a separate check.

[proved] With $V=I$ this implies $v/b=1$ and $mb=\mu/\sqrt Z$. Neither the graph rule nor edge support relates the mass conversion factor to Z. Even at fixed Z the examples $\mu=1,5/4$ give different mb. The other squared masses are $\mu^2/2$ and $3\mu^2/4$. The degenerate complement assumed in 329 cannot be used as evidence for this stronger premise.

## F. Does the source have to be on site?

[proved] Keep the full graph law and $K=I$. Take $V=I+tL$. This symmetric neighbour coupling preserves all site symmetries, the common source and conservation by linearity. On S it has eigenvalue $1+8t$. At $t=-1/16$ each site keeps 5/8 and sends 1/16 to each of six neighbours, giving $v/b=1/2$ with no negative weights. This preserves the underlying integer site currents and their common charge. The **effective** site sources need not be integer. At t = 1 even the effective sources are integer for integer input, and the ratio is 9. That map need not preserve a primitive full lattice basis.

[proved] Even fixing each column's squared norm to one allows a signed alternative, since $1+12t+42t^2=1$ at $t=-2/7$. Its balanced amplitude is $-9/7$, with absolute ratio $9/7$. Requiring both nonnegative entries and unit column norm with unit column sum instead forces a single nonzero entry per column by expanding the square of the sum. A marked positive self-entry then forces identity. These are additional source assumptions. An on-site-only rule suffices directly.

## G. Does the radial quantum model notice?

[interpretation] Recompute [345](phase345-results.md) at gravity 0.10 on matched grids of 100 and 160 cells and scaled outer radius 40. The [radial checks](../data/phase347/radial.csv) at 160 cells give the following. The gap is the minimum finite reduced modular gap. The large integer vertex example is algebraic only.

| Construction | mb | Absolute v/b | Bits | Gap |
|---|---:|---:|---:|---:|
| Degenerate baseline | 1 | 1 | 0.10607 | 6.56965 |
| Full graph law, unit inputs | 1 | 1 | 0.10607 | 6.56965 |
| Full graph law, b = v = 1.25, m = 0.8 | 1 | 1 | 0.10607 | 6.56965 |
| Change mb alone | 0.5 | 1 | 0.03251 | 7.89509 |
| Change v/b alone | 1 | 0.5 | 0.04428 | 7.44663 |
| Neighbour source, t = −1/16 | 1 | 0.5 | 0.04428 | 7.44663 |

[proved] At the common background the relative source derivative lies in S, so only the six eigenvalue-eight directions couple linearly. The five other massive coordinates are uncoupled spectators in this quadratic calculation. Changing a common sign of v is a sign flip of their coupled vector coordinates and leaves the reduced spectrum unchanged. Agreement of matched pairs follows from the dimensionless operator in 346 G. The numerical comparison checks that reduction using the extracted parameters. It is not a separate simulation of all nonlinear site fields.

[proved] The agreement has a concrete limit. For three aligned balanced angles the mixed third derivative of the site charge about common angle F is $q'''(F)S_{i1}S_{i2}S_{i3}$. Its sign product has [squared projection fractions](../data/phase347/mixed.csv) 2/3 in the eigenvalue-four space and 1/3 in the eigenvalue-eight space, by the spectral projectors $\prod_{j\ne l}(L-jI)/(l-j)$ over distinct eigenvalues. At generic F the derivative is nonzero. Thus these two theories admit different responses beyond the linear source test. For a changing radial angle with compact support the differentiated enclosed charge gives a local source without changing the integrated degrees.

## H. Decision

[interpretation] The reviewed geometry supplies neither invariant independently. A conditional equality of canonical couplings follows from three explicit requirements together — edge support of both quadratic matrices, full Laplacian propagation, and an identical on-site source. The first two already force the kinetic shape on this graph. The last connects that shape to measured residues. The absolute dimensionless comparison between the winding length and the massive range remains free.

[interpretation] Even granting both combinations, $(b,m,v)\to(\lambda b,m/\lambda,\lambda v)$ preserves them while changing the electric residue. One further normalisation, for example an independent pole mass in units of $4\pi f$ together with mb, is needed to infer b. No Standard Model identification or prediction of α follows.

[conjecture] A discriminator that goes beyond repeating the entropy scan is to derive the response to the three-angle source from the original carrier operations. With matched active mass one the eigenvalue-four squared pole is 1 in the degenerate model and 1/2 under the full graph law. A calculation that assumes either propagator cannot select between them. The missing evidence is the operator linking the original crossing or erasure data to these site measurements.

Run **python -B scripts/phase347.py** from the repository root with the Phase 346 dependencies. The calculation reads the [341 permutations](../data/phase341/operations.csv) and [329 catalogue](../data/phase329/signs.csv) and writes four tables.
