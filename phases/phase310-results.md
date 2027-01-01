# Phase 310 | Can carrier symmetries select a charge and an energy metric?

[Registration](phase310-plan.md) · [Calculation](../scripts/phase310.py) · [Tables](../data/phase310/) · [Audit](phase309-results.md)

**[interpretation] Decision.** The octagon data select a metric shape under a strong but explicit symmetry hypothesis. Requiring exact transport of the intersection form also selects a primitive source map up to sign. Those same symmetries forbid an isolated real massless direction in the four-dimensional carrier representation. Even marking one shortest carrier leaves an even-charge obstruction in that lattice. This last result is an exploratory consequence of the registered symmetry tests. No measured charge, speed or alpha entered.

## A. Operations and their scope

[interpretation] The [106 dictionary](phase106-synthesis-dictionary.md) assigns a label Q to a defect. E1 measures erasure per unit length, E4 adds charges on the same axis, E5 reverses charge under the mirror, and [E7](phase105-entry7-class-crossing.md) reads the signed intersection of charge-weighted homology classes. The real erasure coefficient and the alternating crossing have different roles. Neither identifies a homology coordinate as a four-dimensional electromagnetic field. [109](phase109-bridge-uniqueness.md) retains the unit bridge as a postulate. [118](phase118-UNIT1-reconciliation.md) resolves a conversion of units and leaves the physical lattice radius open. [215](phase215-results.md) adds two chiral copies and a projection.

[interpretation] We found no requirement in these operations that the complete symmetry group of a finite carrier catalogue act physically on a photon. Following the Phase 309 stop condition, the deduction from the original operations ends here. B–G test conditional extensions and record their extra inputs. They do not promote a relabelling to a physical symmetry.

## B. Two limiting cases

[proved] For an additive integer bridge on one cyclic generator, f(n)=nf(1) by addition and reversal. Preserving parity only requires f(1) odd. Both 1 and 3 pass. Surjectivity onto the marked unit lattice would impose absolute value one. It is an independent condition.

[proved] Use columns x of four integral readings in the supplied symplectic frame with $\Omega=\mathrm{diag}(J_2,J_2)$, $J_2=\left(\begin{smallmatrix}0&1\\-1&0\end{smallmatrix}\right)$. Passive frame changes transform tensors together. Requiring every integral symplectic matrix to preserve one fixed positive K is stronger and impossible. The shear $e_2\mapsto e_2+n e_1$ preserves the pairing but gives a squared K-norm with leading term $n^2K_{11}>0$. It cannot preserve that norm for all n. We therefore also test smaller groups that preserve actual data.

## C. Reconstruct the catalogue groups

[proved] For each [Phase 125](phase125-results.md) catalogue take all integral matrices g with $g^T\Omega g=\Omega$ permuting the shortest rows up to individual signs. Four of the shortest columns form a unimodular basis in each case. Every possible g is determined by their four signed images. The code enumerates these recursively, requiring the six original pairings, then checks the entire shortest multiset, group closure and each successive length block including multiplicities. This exhausts the group of the supplied arrays. The geodesic enumeration producing those arrays was numerical. No assertion about all isometries of a continuum theory is needed.

[proved] For a finite group the sum of its actions divided by its order projects onto its fixed space, by permutation of the summands. Exact ranks of these sums on vectors, all bilinear forms and symmetric forms give the following [results](../data/phase310/groups.csv). A marked group preserves the first carrier up to sign.

| Data | Order | Unoriented orbit | Fixed vectors | Bilinear forms | Symmetric forms |
|---|---:|---:|---:|---:|---:|
| A, 12 shortest or all 11,810 | 48 | 12 | 0 | 2 | 1 |
| A, marked | 4 | 1 | 0 | 8 | 6 |
| B, 5 shortest or all 11,775 | 10 | 5 | 0 | 4 | 2 |
| B, marked | 2 | 1 | 0 | 16 | 10 |

[proved] The zero fixed-vector counts alone would miss a line whose sign reverses. The [group matrices](../data/phase310/actions.csv) include elements with characteristic polynomials $z^4+1$ for A and $z^4+z^3+z^2+z+1$ for B. Neither has a real root. Hence neither full group preserves any real line, even up to sign. If a symmetric mass matrix is invariant, its kernel is invariant. Thus exactly one massless direction in this representation is impossible under the full symmetry. This statement concerns an internal label, not spacetime dimension or photon polarisations.

## D. A covariant family of sources

[proved] A single fixed line differs from a carrier-dependent source $q(x)=Lx$. Covariance $q(gx)=g^{-T}q(x)$ is equivalent to $g^TLg=L$. On A the following independent invariant matrices exhaust that two-dimensional space by C.

$$
\Omega,\qquad
D=\begin{pmatrix}
2&-1&-1&0\\
-1&2&0&1\\
-1&0&2&-1\\
0&1&-1&2
\end{pmatrix},\qquad D\Omega D=2\Omega.
$$

[proved] D can be obtained by inverting the sum of the twelve outer products and taking the primitive positive integral representative. Direct invariance is checked with integers. Entries (1,3) and (1,2) show that integral L requires $L=a\Omega+bD$ with integer a,b. For the representative $x=(0,0,-1,-1)^T$, $\Omega x=(0,0,-1,1)^T$ and $Dx=(1,-1,-1,-1)^T$. Every $L=\Omega+nD$ gives a primitive source since n and n+1 are coprime. Transitivity carries this property to all twelve.

[proved] If the source must reproduce the alternating crossing when evaluated on every other carrier, its contraction is fixed up to orientation sign. Even the alternative condition of transporting the canonical symplectic pairing exactly between the two lattices gives

$$
L^T\Omega L=(a^2+2b^2)\Omega=\Omega
\quad\Longrightarrow\quad L=\pm\Omega .
$$

[interpretation] This is a genuine conditional selection rule. It assumes that the electromagnetic source has this specific relation to E7. E7 itself describes a measured pairing between labelled carriers. There is no derivation here that the electromagnetic vertex must be this map.

## E. Energy shape and scale

[proved] On A the only invariant positive metrics are $K=tD$ for $t>0$. Positivity follows e.g. from the inverse moment construction. On B there are two independent symmetric directions with a positive interior. A common rescaling changes $q^TK^{-1}q$ inversely. Ordinary symmetry cannot fix this scale.

[proved] Add the Hodge compatibility condition $K\Omega K=\Omega$. For A it forces $K=D/\sqrt2$. For both surfaces the element used in C splits the real space into two distinct rotation planes. Cross terms vanish since the eigenvalues on different planes do not multiply to one. In rotation coordinates each invariant symmetric block is scalar and each alternating block is a nonzero multiple of the area form. The coordinate-independent condition $(\Omega^{-1}K)^2=-I$ then sets each positive scalar to the absolute alternating coefficient. This proves uniqueness under compatibility even on B.

[interpretation] The group average $C=\sum g^Tg$ supplies an auxiliary metric. The code whitens it, takes the positive absolute value of the whitened alternating form, then undoes the whitening. This invariant compatible result agrees to within $10^{-8}$ with both polygon targets computed independently of the catalogue by the archived [scoring routine](../scripts/phase125_score.py). Phase 125 already explained compatible reconstruction by rotation. The full-group count, source tests and marked comparison are the focus here.

## F. What the normalised metric predicts

[proved] For A each shortest row obeys $x^TDx=2$. With the compatible K, $\Omega^T K^{-1}\Omega=K$. Thus the total quadratic source strength of the crossing map is $q^TK^{-1}q=\sqrt2$. For $\Omega+nD$ the result becomes $(1+2n^2)\sqrt2$ by expansion. It changes despite primitive source labels and identical geometric K. The B crossing map gives approximately 1.231073 on its shortest orbit. These are intrinsic norms for the stated data and chosen rule.

[proved] Marking a line *before* selecting K changes the answer. Starting with compatible K define $y=\Omega Kx$ and take S to stretch x by t, y by $1/t$ and act identically on the K-orthogonal complement. The plane and complement are symplectically orthogonal. S preserves the alternating form and commutes with the marked group since x and y pick up the same sign. Hence $S^TKS$ stays compatible and marked-invariant. At fixed $q=\Omega x$ the strength becomes $t^2 x^TKx$. The [squeeze test](../data/phase310/responses.csv) gives 0.353553, 1.414214 and 5.656854 on A. This variation is disallowed when K must retain full symmetry independently of the source.

## G. Can the marked carrier source one massless mode?

[proved] Keep the fully determined A metric, fixed source $q=\Omega x$, and permit the mass matrix to preserve only the marked group. Let v be a primitive integral generator of its one-dimensional kernel. The oriented stabiliser contains identity and the involution

$$
h=\begin{pmatrix}
-1&0&1&-1\\0&-1&1&-1\\-1&1&1&0\\-1&1&0&1
\end{pmatrix}.
$$

[proved] As $h^Tq=q$, a line with nonzero coupling cannot have $hv=-v$. The fixed plane of h has integral basis $x,y_0=\Omega D x=(-1,-1,-1,1)^T$. Both columns are fixed, the rank of $h-I$ is two and their minor on rows 1 and 3 has absolute value one, proving integral saturation. Thus

$$
v=m x+n y_0,\qquad q^Tv=2n,\qquad
R=\frac{(q^Tv)^2}{v^TKv}
=\frac{4n^2}{\sqrt2(m^2+2n^2)}.
$$

**[proved] A primitive axis with unit pairing is impossible under these marked symmetries.** A primitive source covector on the full lattice can still project to even charge on the selected sublattice. Redefining the unit to be two would require a new identification. The obstruction holds on the tested lattice. It is not a prediction of even electric charges in nature.

[proved] For each axis choose $M=K-Kvv^TK/(v^TKv)$. In kinetic coordinates it is an orthogonal projector, so all examples have the same eigenvalues 0,1,1,1 and the same total strength. The [exchange checks](../data/phase310/axes.csv) use the Phase 309 response formula and direct inversion.

| Axis | Pairing | Massless residue | Marked symmetry |
|---|---:|---:|---|
| x | 0 | 0 | yes |
| $y_0$ | 2 | 1.414214 | yes |
| $x+y_0$ | 2 | 0.942809 | yes |
| $e_4$ | 1 | 0.707107 | no |
| $e_4+e_2$ | 1 | 0.235702 | no |

[interpretation] The middle pair already disproves unique residue at fixed nonzero pairing, geometry, source and spectrum in the marked model. Relaxing the marked symmetry permits unit pairing, again with different responses. These matrices are existence controls. They do not describe an independently derived electromagnetic sector.

## H. Decision and next discriminator

[interpretation] The original operations leave the physical mapping open. Additional symmetry and compatibility can select a geometric norm. They do not give an isolated photon or its physical normalisation. In particular $\sqrt2$ is a total source norm, not alpha. A photon outside this four-component space or a different integral lattice falls outside the proof.

[conjecture] The most discriminating follow-up is to check the representation of the actual electric observable under reversal. The catalogue identifies inverse geodesics up to sign, whereas the dictionary carries a separate charge sign. Derive whether reversing the path at fixed defect charge reverses the electric source. If the electric observable is even in path orientation, a linear map of signed homology cannot describe it. If odd, the marked obstruction applies under the assumptions above. Test that distinction on the original operation algebra before adding another field.

## Reproduction

[interpretation] Run `python -B scripts/phase310.py` from the repository root with NumPy and SymPy and the Phase 125 data and scripts. Exact calculations refer to the archived integer readings and finite symmetry groups. The underlying geodesic catalogue and compatible matrix comparisons are numerical.
