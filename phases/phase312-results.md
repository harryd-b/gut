# Revised Phase 312 | Two defects and the prime-channel hypothesis

[Registration](phase312-plan.md) · [Code](../scripts/phase312.py) · [Tables](../data/phase312/) · [Phase 311](phase311-results.md)

**[interpretation] Decision.** A simple finite cyclic readout has prime order. A set of channels that cannot be grouped further while respecting the symmetry need not have prime size. Two four-channel reductions of the original octagon provide examples. The mixed half-line entropy vanishes for separated ramps even at a nonzero signed crossing. Neither this measurement nor channel irreducibility fixes the physical interaction scale.

## A. What had already been tested?

[interpretation] The [105 crossing](phase105-D12-cross-invariant.md) is alternating. The [joint arena amendment A.2](phase105-entry6-joint-arena.md) limits its interval-local obstruction to a universal arena hosting arbitrary leg defects. It leaves the fixed-pair fibre question open. [137](phase137-spectrum.md) computes vacuum occupation for a neutral displacement. [209](phase209-results.md) recovers a conditional Coulomb law from a spatial average of moving-cut measurements. [210](phase210-results.md) leaves its energy conversion free and [211](phase211-results.md) finds missing kinetic information. [217](phase217-results.md) separates a winding record from its energy. [132](phase132-results.md) and [133](phase133-results.md) treat additive readout orders. The present comparison holds the current state construction fixed across three different observables and tests channel irreducibility on the [311](phase311-results.md) orbits.

## B. Two independently signed defects

[proved] In a common circle chart let h and f be unit plateaux with smooth ramps, each rising once and falling once. Write $j=h'$ and $d=f'$ in the coordinate used for integration. The Weyl product for signs $a,b=\pm1$ differs from the Weyl displacement by $ah+bf$ only by a scalar phase. It gives the same state on observables. The commutator still records the ordered pairing $\sigma=\int h\,df=-\int f\,dh$. With disjoint ramp supports and endpoints ordered rise h, rise f, fall h, fall f, this equals 1. Reversing the order negates it. The charge signs multiply it by ab.

[interpretation] Ramp centres in turns are (4,14)/32 for h and (6,16), (10,20), (7,11), (17,27) or (14,24) divided by 32 for f. The last case shares a ramp and lies outside the separated-plateau crossing law. Each unit ramp uses the normalised bump proportional to $\exp[-1/(1-u^2)]$ for $|u|<1$ with half-width 1/64 turn. These are test axes on the current circle, with no supplied assignment to individual octagon or decagon geodesics.

## C. Which joint state?

[interpretation] Use the vacuum and its four shifted states $W(ah+bf)^*\Omega$ in the same oscillator representation, restricted to each common half-line. The point at infinity lies outside both plateaux. Under $s=-\cot(\theta/2)$ the profiles are compactly supported. Each derivative integrates to zero globally. The signs describe locally compensated defects. They do not create two isolated particles with net charge from the vacuum. This construction needs neither a universal crossed-product vacuum nor a physical identification of modular time. It does not settle the fixed-pair fibre problem. In particular full-algebra relative entropy between distinct pure vectors is not the finite local quantity below.

## D. Signed part of the joint relative entropy

[proved] For any quadratic cost F define its signed mixed coefficient by
$$
\mathcal B(F)=\tfrac14\sum_{a,b=\pm1}ab\,F(ah+bf).
$$
It equals $F(h+f)-F(h)-F(f)$. Apply the Phase 209 vacuum-versus-shifted half-line formula to the combined current in the real coordinate s. At cut t,
$$
\mathcal B(S_\pm)=2\pi\int (\pm(s-t))_+j(s)d(s)\,ds,\qquad
\mathcal B(P)=\int j(s)d(s)\,ds ,
$$
where $P=\partial_t(S_- -S_+)/(2\pi)$. These expressions are symmetric. For disjoint ramp supports they vanish for every cut, regardless of plateau interlacing. The angular calculation uses $d\theta/ds=2\sin^2(\theta/2)$ once in the quadratic integral after changing variables.

[interpretation] At t=0 the shared opposite ramps give mixed left entropy −16.525629 and mixed P −13.226392. A negative mixed coefficient is compatible with positive individual relative entropies. The first 4096-to-8192 comparison missed the registered absolute tolerance on a shared-ramp term by giving a difference of about $2.22\times10^{-8}$. Refining to 8192 and 16384 reduced the maximum discrepancy to $2.01\times10^{-12}$ or less. See [four sign combinations](../data/phase312/signed.csv) and [polarised observables](../data/phase312/defects.csv).

## E. What does the crossing leave out?

[proved] In the [137 convention](phase137-spectrum.md), negative log vacuum survival probability is $M(h)=2\pi\sum_{k>0}k|h_k|^2$. Expanding gives $\mathcal B(M)=4\pi\sum_{k>0} k\,\mathrm{Re}(\overline{h_k}f_k)$. In contrast, the rotation energy has an extra k and reduces to a local derivative overlap by Parseval. The pairing, local cost and vacuum overlap need not encode the same information.

| Configuration | Ordered crossing | Mixed half-line costs | Mixed vacuum cost |
|---|---:|---:|---:|
| Interlaced, first shift | 1 | 0 | 0.911058 |
| Interlaced, second shift | 1 | 0 | 0.068261 |
| Nested | 0 | 0 | 0.500021 |
| Separate | 0 | 0 | −0.449041 |

[interpretation] The two interlaced examples have identical individual vacuum costs and rotation energies by translation around the circle. Their vacuum mixed costs differ. The comparison does not fix every individual half-line entropy. A nonzero alternating signal neither requires a mixed local energy nor determines this other symmetric signal. Phase 209's spatially projected densities can overlap on a line even for spatially separated cores, so that construction is consistent with the zero above.

## F. Does zero mixed entropy determine the metric?

[proved] In the Phase 311 uniform-projector family $K^{-1}=aP_0+b(I-P_0)$ the off-diagonal entry is $(a-b)/N$. Identifying that entry with a vanishing mixed measurement **and** imposing unit diagonal would give $a=b=1$. Neither identification follows from D. In particular, even a hypothetical local quadratic integrand $j^THj$ with multiple channels yields zero cross contribution between disjoint ramps for every constant H, including positive H with nonzero off-diagonals.

[proved] Under strict graph locality and the adopted free equation in 311, $K=tI$, $V=tL$ for graph Laplacian L. For any positive t, $K^{-1}V=L$, the off-diagonal inverse metric vanishes and the uniform residue for a unit local source is $1/(Nt)$. The free equation and zero cross term hold throughout the [scale controls](../data/phase312/exchange.csv). Absolute individual inverse-metric strengths change as $1/t$. Independently calibrating such a strength would fix t. The cut calculation contains no such calibration.

## G. Which kind of irreducibility requires a prime?

[proved] **Simple cyclic readout.** In $\mathbb Z/N$ with $N>1$, a proper divisor d gives a nonzero proper subgroup of multiples of d. For prime N every nonzero element generates the group. This proves equivalence for additive simplicity. It can select a prime channel count only if channels are identified bijectively with readout residues and simplicity is required. Neither premise appears in the carrier action.

[proved] **Permutation primitivity.** In a transitive set, translates of any block are disjoint or equal and cover the set. Its size divides N. Prime N therefore suffices. The natural action of all permutations on four labels is primitive because swapping one member of a proposed intermediate block with an outsider gives partial overlap. Thus prime N is unnecessary.

[proved] **Linear irreducibility.** The full permutation representation always contains the constant line for $N>1$. On its orthogonal complement, the real contrast representation is irreducible exactly when unordered distinct pairs form one orbit. Symmetric invariant matrices are constant on the diagonal and each pair orbit. A second pair orbit supplies a nonscalar symmetric restriction to contrasts, hence a proper eigenspace. Conversely any proper invariant contrast subspace gives another invariant orthogonal projector. The five-label cyclic action has two pair orbits. The four-label full permutation action has one. Prime size is neither necessary nor sufficient.

[proved] **Irreducible operation algebra.** If individual site projectors and graph adjacency are physically available, sandwiching adjacency between adjacent site projectors produces a matrix unit. Products along paths produce all matrix units for any connected graph. Its action is irreducible independently of N. Site access is a substantive additional assumption. With only a graph Laplacian, its eigenspaces remain invariant.

[interpretation] [Exact enumeration](../data/phase312/channels.csv) checks every possible block containing label zero up to the divisor test. Phase 310's signed groups of orders 48 and 10 induce 24 and 5 distinct permutations on the shortest axes. The octagon has four nontrivial block systems. The decagon has none. Their connected graph Laplacians each have just one uniform mode. Since orbit size equals group order divided by stabiliser order, neither group can have a transitive 137-element orbit. This does not exclude other groups or a union of orbits. [137 is prime](../data/phase312/cyclic.csv), but this fact cannot identify a physical multiplicity.

### Exploratory test within the original octagon

[proved] Let B be the indicator matrix of a partition into m equal blocks of size k. Then $B^TB=kI$ and $N=km$. The condition $kLB=BB^TLB$ tests exact closure of block-constant vectors. All four [partitions](../data/phase312/quotients.csv) pass on the Phase 311 graph. Each row lists one block using zero-based Phase 125 indices. Its translates generate the rest.

| Block containing 0 | k | m | Induced group order | Squared frequencies with multiplicity |
|---|---:|---:|---:|---|
| 0, 2 | 2 | 6 | 24 | 0, 6 twice, 8 three times |
| 0, 1, 2, 3 | 4 | 3 | 6 | 0, 6 twice |
| 0, 6, 10 | 3 | 4 | 24 | 0, 8 three times |
| 0, 5, 11 | 3 | 4 | 24 | 0, 8 three times |

[proved] Order 24 on four labels exhausts all permutations. Thus the archive itself contains two closed reductions with primitive **composite** degree and irreducible contrasts. The full four-dimensional space still includes the uniform line. Individual site operations need not preserve these reductions.

## H. What is invariant under regrouping?

[proved] Restrict the original graph action to block coordinates by writing the field as By. The kinetic matrix becomes $tkI$, and a local source $e_i$ restricts to $B^Te_i$, one unit on its block. Hence
$$
R_{\rm uniform}=\frac{1}{mkt}=\frac{1}{Nt}.
$$
The three-, four- and six-channel reductions all retain $1/(12t)$. Replacing t k by t after grouping would silently change the model. The script checks the projected resolvent at two positive squared momenta. Projecting a local source spreads it over its block. These reductions preserve the uniform response and need not reproduce the full response to that original local source.

[interpretation] **No physical alpha follows.** The weight is determined by the norm of the common direction in the inherited metric. Its apparent channel count depends on the chosen description. An independently derived map from defects to that metric, a physical massless field and clock, and a reason for selecting a carrier ensemble are still missing. A useful next test would ask which original defect operations actually distinguish members of each block. One allowed operation taking a block-constant state outside that space would rule out that reduction as a complete description.

## Reproduction

[interpretation] Run `python -B scripts/phase312.py` from the repository root with NumPy and SymPy. This uses the Phase 125 arrays and Phase 310–311 helpers. No experimental constant enters. The finite group and closure tests are exact on the archived integer readings. Profile integrals are numerical checks of the displayed formulas.
