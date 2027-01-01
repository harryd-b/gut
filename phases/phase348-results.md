# Phase 348 | Can the twelve harmonics generate the Standard Model gauge algebra?

[Registration](phase348-plan.md) · [Exact calculation](../scripts/phase348.py) · [Propagation audit](phase347-results.md)

**[interpretation] Reject the direct identification under the full unmarked graph symmetry. With two orientation choices the representation accommodates the desired Lie algebra, but the tested construction supplies its multiplication.** A separate lift of the binary pairing closes in fifteen dimensions. The proposed physical masses fail independently.

## A. What had already been attempted?

[interpretation] [Phase 4](phase4-doplicher-roberts-lead.md) identified a reconstruction route that needs a category of charges. [113](phase113-NONAB0-scoping.md) and its [checks](phase113-NONAB-kill-checks.md) explored specified current algebras and triality. [119](phase119-SU22-channel-spectrum.md) starts with a specified SU(2) level. [162](phase162-results.md) rejected an earlier assignment of angular harmonics to fields. [319](phase319-results.md) found that a single charge and rotation-parity label fails for neutral fermions. None of those operations supplies a Lie product on the twelve real site amplitudes of [235](phase235-gap.md).

[interpretation] Test the stated Lie algebra, without inferring the global gauge group. Denote the four real eigenspaces by C, W, H, R in increasing eigenvalue order. The proposal is that C is central, W is the weak ideal, H is a commuting Cartan subalgebra and R comprises the six real off-diagonal directions of colour. An operation derived from unmarked graph data must commute with relabelling on the actual site functions. Allowing extra signs, frames, an ordered lift, or a smaller symmetry group changes this hypothesis.

## B. Provenance and deletion controls

[proved] The [archived construction](../scripts/phase235_core.py) uses four binary coordinates with adjacent bits paired symplectically. It removes 0, 6, 9 and 15. The last three labels add pairwise to the third, and 6 pairs to zero with 9. Thus the deleted set is a maximal isotropic plane. Enumerating all nonzero triples of the form a, b, a XOR b gives [35 planes](../data/phase348/planes.csv). The 15 isotropic deletions all give degree six and polynomial
$$
x(x-4)^3(x-6)^2(x-8)^6 .
$$
The 20 nonisotropic deletions give degrees six through eight and polynomial $x(x-8)^5(x-5)^2(x^2-14x+42)^2$. No gauge dimension was needed to compute either result.

[interpretation] Phase 235 attributes the pairing to 220. The available record has a gap after 219 as documented in [282](phase282-audit.md). The twelve-site graph predates the present matching exercise. The historical reason for choosing a four-bit space and deleting that plane cannot be verified from this checkout. Fifteen equivalent outcomes are not fifteen independent predictions.

## C. Exact representation test

[proved] The script enumerates all adjacency-preserving permutations by extending every consistent partial injection. All 48 extend to linear maps preserving the original binary pairing and the omitted plane, checked on every pair of labels. Restoring that binary information alone therefore removes no obstruction. The projectors are $P_i=\prod_{j\ne i}(L-jI)/(i-j)$ over the four eigenvalues. The traces of a permutation times each projector give the [characters](../data/phase348/characters.csv).

[proved] The unique nonidentity central permutation Z has traces $(1,-3,2,0)$. Its two projectors $(I\pm Z)/2$ on R split that six-space into triples. For W, H and those two triples the matrix of character inner products is exactly the identity. Indeed averaging a group action projects onto its fixed vectors, so averaging two real characters gives the dimension of intertwining maps between the corresponding spaces. A one-dimensional endomorphism space rules out a proper invariant subspace by its orthogonal projector. The four pieces are mutually inequivalent. Thus the unmarked representation refines to **1 + 3 + 2 + 3 + 3**. The six-dimensional eigenspace is reducible.

[proved] The [invariant counts](../data/phase348/invariants.csv) below use the determinant signs on W and H. For character a, the exterior-square and exterior-cube characters are $(a^2-a_2)/2$ and $(a^3-3aa_2+2a_3)/6$, with $a_j$ the trace of the jth power. This follows by expanding the elementary symmetric sums of the eigenvalues. Average the resulting products over each subgroup.

| Orientations retained | Order | Maps from wedge² W to W | Invariant H–R–R three-forms | Invariant R–R–R three-forms |
|---|---:|---:|---:|---:|
| Neither | 48 | 0 | 0 | 0 |
| W only | 24 | 1 | 1 | 0 |
| H only | 24 | 0 | 0 | 2 |
| Both | 12 | 1 | 2 | 4 |

## D. Weak triplet

[proved] A bracket on W must be an alternating bilinear map into W. The first count rules out every nonzero such equivariant map for all 48 symmetries. Fixing an orientation on W reduces the group to 24 and admits the ordinary cross product, unique up to scale. Its cyclic double bracket vanishes by the vector triple-product identity. In an oriented orthonormal basis the matrices $-i\sigma_j/2$ have these same commutators, by Pauli multiplication. This gives a conditional compact weak Lie algebra. The graph supplies neither the handedness nor a nonzero coefficient.

## E. Colour and its obstruction

[proved] If the eight directions form compact $\mathfrak{su}(3)$, graph automorphisms preserving the bracket preserve its negative Killing form, since conjugation preserves the trace of two adjoint matrices. On traceless anti-Hermitian matrices that positive form is $-6\operatorname{tr}(XY)$, obtained by writing the adjoint operator as left minus right multiplication and taking the trace on matrices. The resulting tensor $\langle X,[Y,Z]\rangle$ is alternating by cyclicity. H and R are orthogonal for any such invariant metric because the intertwiner count between them vanishes in every row.

[proved] With full symmetry there is no H–R–R tensor. Since H commutes internally, its action on R would vanish. The same failure occurs with only H oriented. With only W oriented there is no R–R–R tensor. This would require $[R,R]\subset H$. In a diagonal basis for the Cartan, the off-diagonal skew matrices $E_{12}-E_{21}$ and $E_{23}-E_{32}$ instead bracket to $E_{13}-E_{31}$. A commuting anti-Hermitian Cartan can be put in that basis by diagonalising its members within each other's eigenspaces. Thus the obstruction precedes Jacobi. It is specific to the proposed allocation of the sectors.

### Exploratory control with both orientations

[proved] For the remaining 12 operations the script exhibits a half-turn and a three-cycle. The three half-turns commute and together with identity and powers of the cycle generate 12 distinct elements. On W and each R triple, take the fixed axis of the chosen half-turn and its two cyclic images. The [frames](../data/phase348/frames.csv) give orthogonal axes of equal length within each triple. The action is a cyclic permutation and $\operatorname{diag}(1,-1,-1)$ in these frames. On H the half-turns act trivially and the three cyclic columns sum to zero. See the [generators](../data/phase348/generators.csv).

[proved] A compatible model can now be supplied. Map H to imaginary traceless diagonal matrices using the cyclic frame. Map one triple to real skew pairs and the other to imaginary symmetric off-diagonal pairs, indexed by cyclic complements of each axis. Conjugation by the signed rotations above implements the same transformations. The eight matrices span the traceless anti-Hermitian matrices. The script expresses all [28 pair commutators](../data/phase348/control.csv) in this basis with real coefficients and verifies the 56 distinct basis Jacobi triples. The diagonal pair commutes and its action rotates each real root plane by the corresponding diagonal difference. Take the weak cross product separately, a central line and zero cross-ideal brackets. This gives a direct sum with the requested Lie algebra.

[interpretation] This is a compatibility result. We added two orientations, a matrix identification, commutation as the product and decoupling of the ideals. Even in these same frames one may take H central and use independent cross products on W and both R triples. This alternative has a three-dimensional centre and also respects the 12 operations. The two orientations do not force the colour bracket. The tests do not establish that this subgroup is the only possible symmetry reduction.

## F. Common line and mixing

[proved] The uniform line is fixed. It is central for the constructed direct sum by choice. Pointwise site multiplication is commutative, so its commutator vanishes identically. On the [332](phase332-results.md) site matrix algebra, sandwiching adjacency between site projectors gives matrix units along edges, and path multiplication supplies all matrix units. Their commutators include every off-diagonal unit and diagonal difference. The resulting complex traceless algebra has dimension 143. Neither operation selects the proposed twelve generators. For every tested subgroup W has no fixed vector, so an invariant map from C choosing a neutral weak axis vanishes.

[established (others')] In the electroweak model the photon and Z arise from neutral mixing with $\tan\theta_W=g'/g$ and $e=g\sin\theta_W$. See [PDG, Electroweak Model, §10](https://pdg.lbl.gov/2024/reviews/rpp2024-rev-standard-model.pdf).

[interpretation] One real direction supplies neither a compact period, a matter hypercharge assignment nor the symmetry-breaking field. Treating C as both hypercharge before breaking and the observed photon after mixing would skip that step. Equal graph kinetic entries alone do not set the normalisations of two different generator families.

## G. Physical field tests

[established (others')] QCD uses eight gluon gauge fields with nonabelian self-interactions and quark colour generators. The electroweak sector includes chiral matter couplings, massive W and Z and a massless photon. See [PDG, QCD, §9](https://pdg.lbl.gov/2024/reviews/rpp2024-rev-qcd.pdf) and [PDG, Electroweak Model, §10](https://pdg.lbl.gov/2024/reviews/rpp2024-rev-standard-model.pdf).

[proved] The [347](phase347-results.md) Laplacian pole law assigns squared masses $0,\mu^2/2,3\mu^2/4,\mu^2$ to C,W,H,R. In particular H and R have different positive entries for nonzero μ. A quadratic mass operator preserving the adjoint colour action would commute with every adjoint map. Its eigenspaces would be ideals. More directly, an R generator brackets H into R, contradicting invariance of the H eigenspace. The [329](phase329-results.md) complement projector also gives all eight positive masses. Neither is the unbroken colour gauge kinetic theory. This concerns explicit bare mass terms, independently of confinement.

[interpretation] Reinterpreting graph levels as internal labels would remove that direct mass claim and leave the physical propagator to derive. The site amplitudes carry no spacetime vector index on their own. The earlier vector model supplies Lorentz indices, Abelian field strengths and massive vector terms. A compact Lie bracket alone does not produce local gauge transformations, nonabelian cubic and quartic vertices, chiral matter representations or an anomaly check. None of these physical identifications passes here.

## H. A competing operation and verdict

[proved] As a separate control assign each bit pair the ordered matrices $(I,Z,X,Y)$ and tensor the two pairs. The script multiplies all 256 ordered label pairs. Under $[P_i,P_j]/(2i)$ the result is zero for binary pairing zero and otherwise a signed Pauli word labelled by XOR. Among the [36 nonzero unordered brackets](../data/phase348/pauli.csv) of retained labels, 24 stay inside and 12 produce the three discarded nonidentity words. The fifteen traceless Pauli words are mutually trace-orthogonal, spanning the traceless Hermitian matrices, with this bracket isomorphic to $\mathfrak{su}(4)$ by multiplication by $-i/2$. Projection back onto twelve directions violates [Jacobi](../data/phase348/jacobi.csv) on 48 of 220 triples. The cyclic sum of double brackets on labels 1, 2, 13 yields label 14 with coefficient +1. This supplied lift is a rival construction, not a derivation of an SU(4) force.

[interpretation] Retain the graph partition and the conditional oriented representation. Reject automatic recovery of the Standard Model Lie algebra, the direct mass assignment and any inference of α. The full-symmetry rejection applies to the actual site permutation action. It does not exclude a different action on signed operators or additional structure inherited from the original carrier.

[conjecture] A meaningful reopening would require a carrier operation that distinguishes the two determinant signs and supplies a bilinear product before any gauge matrices are chosen. The alternative cross-product algebra and the projected Pauli failure give controls for that test.

Run **python -B scripts/phase348.py** from the repository root with the Phase 347 dependencies. Enumeration, character arithmetic and bracket checks are exact.
