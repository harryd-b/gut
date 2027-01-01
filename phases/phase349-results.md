# Phase 349 | Signed crossings and the fifteen-generator parent

[Registration](phase349-plan.md) · [Exact calculation](../scripts/phase349.py) · [Phase 348](phase348-results.md)

**[interpretation] The archived octagon supplies a weak-triplet orientation through its signed crossings. A four-level modular state can supply the other sign in a separate Pauli construction. The two constructions have different products. Neither recovers the full gauge algebra.** The most concrete new link is an exact reduction of the shortest integral readings to the twelve sites.

## A. Two independent signs

[proved] Write C, W, H and R for the eigenvalue 0, 4, 6 and 8 spaces of the 348 graph. Order the bits as in [235](../scripts/phase235_core.py). The removed plane is $D=\{0,6,9,15\}$. For each nonzero d in D take the site indicator of binary pairing zero with d. Each site belongs to exactly one class since its functional on D is nonzero. The three centred indicators span H, checked by rank two and annihilation by adjacency. Thus the determinant on H is the parity of the permutation of the three deleted nonzero labels.

[proved] A signed integral crossing alone cannot select either sign. For the archived alternating form J, each transvection $I+xx^TJ$ preserves J by expansion. Compose such integral lifts for all binary x and retain the first representative of each distinct reduction. The search finds 720 reductions including all [48 plane-preserving graph operations](../data/phase349/lifts.csv). Their W and H sign pairs occur twelve times each. The two determinant characters are independent. This tests the form without a marked catalogue.

## B. The octagon is stronger than the form

[proved] Reduce the twelve shortest [Phase 125](phase125-results.md) octagon readings modulo two. In increasing order their labels are
$$
1,2,3,4,5,7,8,10,11,12,13,14 .
$$
These are exactly the graph sites. Write X for the ordered integral rows and $O=XJX^T$. Entry by entry $O_{ij}^2=A_{ij}$ for the graph adjacency A. The 48 [310 integral actions](../data/phase310/actions.csv) have 24 distinct reductions. These are **exactly** the permutations preserving the W orientation in 348. Twelve still reverse H.

[proved] Among [all fifteen isotropic planes](../data/phase349/catalogue.csv), only the archived plane avoids every octagon shortest reading. Six alternatives intersect two readings and eight intersect three. The decagon has five shortest labels and five reduced operations. Only the identity preserves the archived plane in that frame. This smaller stabiliser does not supply the same twelve-reading construction.

[interpretation] This is an exact relation among the archived arrays, conditional on their chosen symplectic frame and the numerical geodesic catalogue. It does not reconstruct the missing 220–234 history or prove that the octagon is physically selected.

### Exploratory construction from the original crossing

[proved] Define the cyclic product $T_{ijk}=O_{ij}O_{jk}O_{ki}$. Reversing any one carrier representative leaves T unchanged because it appears twice. Reversing J reverses T. Exchanging any two arguments changes its sign. For the site Euclidean metric define $\langle[x,y]_T,z\rangle=T(x,y,z)$. Exact projection with the 348 projectors yields only the following nonzero [blocks](../data/phase349/crossing.csv), listing one ordering per sector triple.

| Sectors | Squared component norm |
|---|---:|
| C, R, R | 36 |
| W, W, W | 12 |
| W, R, R | 24 |

[proved] In particular W closes. In an orthonormal triplet basis its alternating tensor is a volume form of magnitude $\sqrt{12/6}=\sqrt2$. Its bracket is a scaled cross product, satisfying Jacobi and isomorphic to the compact $\mathfrak{su}(2)$ bracket by rescaling. No weak matrices were used to compute it. The full site bracket fails Jacobi, with maximum absolute residual 1 on basis triples. H has no tensor entries, and C acts on R. For $B_{jk}=\sum_i T_{ijk}$, exact multiplication gives $B^2=-72P_R$. This supplies a complex structure on R after normalisation, without a colour Cartan action.

[proved] A related closed construction uses the four-dimensional infinitesimal symplectic maps $D_i=x_i x_i^T J$ for the column readings $x_i$. They obey $D_i^TJ+JD_i=0$ and $\operatorname{tr}(D_iD_jD_k)=T_{ijk}$. Their span has dimension ten, exhausting $\mathfrak{sp}(4,\mathbb R)$ since multiplication by J identifies that algebra with symmetric four-by-four matrices. The [sector images and commutators](../data/phase349/dyads.csv) have image dimensions 1, 3, 0, 6. The sum $U=\sum_i D_i$ obeys $U^2=-18I$. The images of C and W commute with U and those of R anticommute. Hence the centraliser inside this algebra is precisely C plus W. With $G=X^TX>0$, $U=GJ$ becomes the skew matrix $G^{1/2}JG^{1/2}$ under similarity by $G^{-1/2}$. The symplectic maps commuting with U preserve $J U$ by the symplectic identity. Since $-JU$ is positive and $U/\sqrt{18}$ squares to −I, this centraliser is the skew-Hermitian algebra on a complex two-space, $\mathfrak u(2)$. The trace form on the ten-dimensional span is nondegenerate since $-\operatorname{tr}(D_iD_j)=A_{ij}$ has rank ten. The closed commutator and the Euclidean site bracket therefore use different identifications of vectors with covectors.

[interpretation] The triple product and transvections are new choices of operation on existing data. The construction singles out a compact singlet plus triplet mathematically. No hypercharges, electroweak breaking, wave dynamics or physical sign convention have been derived. The ten-dimensional real symplectic algebra is distinct from the fifteen-dimensional compact control below.

## C. Can forward modular evolution supply a sign?

[proved] For faithful ρ, any unitary preserving ρ commutes with $K=-\ln\rho$ by spectral calculus. It commutes with the entire flow for either direction of the parameter. Hence choosing increasing modular time cannot remove an existing unitary stabiliser. This does not address antiunitary symmetries.

[proved] In the [332 site state](phase332-results.md), a uniform field and graph hopping preserve all graph permutations acting on the site index. A single nonconstant signed pattern with two distinct local blocks retains precisely its signed site stabiliser among those permutations. The aligned neutral word of [342](phase342-results.md) is such a pattern at a generic shell. A shell where the two blocks coincide restores more symmetry. The octagon crossing is additional data. Its own residual group still contains H reversals.

## D. How much does winding mark?

[proved] The [mark enumeration](../data/phase349/marks.csv) tests all 1,024 subsets of the ten balanced columns as separately distinguishable factors. Each selected column is held fixed, or held up to its own sign for the line test. The sign mask uses weights 1, 2, 4, 8 for ++, +−, −+, −− respectively. No single signed column removes all reversals. Four have order 12 with all sign pairs and six have order 4 retaining H reversal. Of 45 distinct two-column choices, 12 remove both reversals in the signed test, leaving only identity. No choice gives precisely the 12-element both-oriented group.

[proved] A single scalar site profile invariant under that 12-element group must be constant. The permutations in the both-oriented row of [348](../data/phase348/characters.csv) send site zero to all twelve sites. A constant profile restores all 48. This rules out that exact stabiliser for scalar site data alone. Separate marks may break more symmetry but do not by themselves define a multiplication. Reversing the overall winding negates the readings without changing their permutation stabiliser.

## E. What are the three discarded directions?

[proved] In the conditional [348 Pauli lift](phase348-results.md), the labels 6, 9 and 15 are $Z\otimes X$, $X\otimes Z$, $Y\otimes Y$. The first two commute and multiply to the third. The four matrices
$$
P_{ab}=(I+aM_6)(I+bM_9)/4,\qquad a,b=\pm1
$$
are mutually orthogonal rank-one projectors summing to identity. Hence the omitted traceless span is precisely the diagonal Cartan algebra in this basis. Each retained word anticommutes with two of the three omitted words and has zero diagonal entries. The twelve retained real directions exhaust the off-diagonal Hermitian space.

[proved] Neither subspace is an ideal. Bracketing omitted with retained produces retained words, and bracketing retained pairs produces omitted words as well. The omitted algebra is therefore not a Lie ideal one can divide out. At a diagonal matrix with distinct eigenvalues, infinitesimal conjugations give exactly the off-diagonal tangent space. The twelve directions can describe motion on the orbit $SU(4)/U(1)^3$.

## F. Does the projection define interactions?

[proved] With the normalised Pauli bracket, splitting the intermediate commutator into diagonal and retained pieces gives [48 nonzero projected Jacobi defects](../data/phase349/repair.csv) among 220 triples. The diagonal contributions cancel each exactly. For example the retained coefficient +1 on labels 1, 2, 13 is cancelled by −1 on output 14. The omitted directions mediate closure even when they are stationary.

[proved] Any other linear complement is the graph of a map from the off-diagonal space to the diagonal one. Equivariance under diagonal unitaries forces the map to vanish. Every off-diagonal plane can be sent to its negative by a relative phase π while diagonals stay fixed. Thus no such equivariant complement repairs the projected bracket. More generally, the target compact direct sum has four linearly independent commuting generators, one central, one weak and two colour. Commuting skew-Hermitian four-by-four matrices are simultaneously diagonal by successive restriction to eigenspaces. Tracelessness leaves only three independent diagonal directions. A faithful copy of the proposed direct sum inside $\mathfrak{su}(4)$ is impossible, irrespective of how a twelve-space is chosen.

## G. Modular selection inside the parent

[proved] Set $K=\sum k_{ab}P_{ab}$ and $\rho=e^{-K}/\operatorname{tr}e^{-K}$. The scalar normalisation drops out. In the joint eigenbasis, each complex off-diagonal entry rotates by the difference of the two assigned levels. Thus the real rank is twice the number of unequal unordered pairs. Direct [commutator checks](../data/phase349/modular.csv) give

| Level multiplicities | Moving | Fixed traceless |
|---|---:|---:|
| 4 | 0 | 15 |
| 3 + 1 | 6 | 9 |
| 2 + 2 | 8 | 7 |
| 2 + 1 + 1 | 10 | 5 |
| 1 + 1 + 1 + 1 | 12 | 3 |

[proved] The exact archived split requires a nondegenerate K diagonal in this particular basis. Commuting with the three omitted generators forces diagonality, and degeneracy enlarges the kernel. A generic basis change moves the fixed directions. A single four-dimensional Clifford block of [307](phase307-results.md) has two repeated eigenvalues at nonzero contrast because the Clifford direction squares to identity and has trace zero. It gives rank eight, so that earlier preparation cannot supply the required split.

### Exploratory sign from the joint state

[proved] In this lift let $c_d=\operatorname{tr}(KM_d)/4$ for the three nonzero deleted labels. Their squares are insensitive to the signs of the Pauli representatives. When distinct, ordering the squares orders the three classes of A and orients their centred plane H. In a reference ordering the sign is that of
$$
\prod_{i<j}(c_j^2-c_i^2).
$$
The absolute product equals $\prod_{i<j}|k_j-k_i|/64$ over the four levels. Indeed each difference of squares factors into a sum and difference of coefficients, each a half-difference of levels. The three pairs exhaust the six differences. Thus nondegeneracy suffices. The [24 assignments](../data/phase349/ordering.csv) of levels 0, 1, 3, 7 give twelve signs of each kind with identical unordered spectrum. Replacing K by −K preserves the sign. Ordering, not the arrow of time, supplies this datum.

[proved] The state does not by itself supply W orientation. Conjugation by $(I+iM_d)/\sqrt2$ for each deleted d preserves diagonal K, and sends Pauli labels to themselves or their XOR with d up to sign. Each induced unsigned graph permutation reverses W and preserves H. This is a label test. The signed adjoint action is not identical to the unsigned site action of 348.

[interpretation] One can combine the octagon orientation with an H ordering from an extra diagonal parent state at the level of labels. A full ordering generally marks more than a parity. The archived dynamics do not choose that state, prove that the two operator representations refer to the same physical variables, or produce the colour bracket. The twelve moving directions are the image of the modular generator acting on observables. The state itself is stationary.

## H. Decision

[interpretation] Retain the exact octagon-to-graph map, the crossing construction of a compact weak-type subalgebra and the conditional orbit interpretation. Reject a time arrow alone as a selector, direct projection as a gauge algebra and the proposed compact parent as a faithful container of the whole target. No gauge particles or coupling constants follow.

[conjecture] The specific unresolved step is whether an already defined carrier state produces a nondegenerate, correctly aligned four-level operator without assigning the deleted directions by hand. Any proposal must also account for the two-dimensional kernel of the symplectic dyad map. A new modular spectrum alone cannot fix its missing interactions.

Run **python -B scripts/phase349.py** with the Phase 348 dependencies. The calculation reads the archived integer actions, catalogues, characters and sign patterns and reproduces eight CSV tables.
