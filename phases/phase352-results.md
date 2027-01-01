# Phase 352 | Which transformations commute with the weak and singlet actions?

[Registration](phase352-plan.md) · [Programme](../planning/standard-model-programme.md) · [Exact calculation](../scripts/phase352.py)

**[interpretation] Reject the direct assignment.** The nonzero six transform as one complex weak triplet with a singlet phase. The missing two have zero image. Even allowing every real linear map of the four-dimensional carrier leaves only scalars and the singlet in the joint commutant. The twelve-site extension gives a misleading eight-dimensional algebra whose real form and product both fail the proposed identification.

## A. Objects under test

[proved] Following [349](phase349-results.md), order the [125 octagon](../data/phase125/Amax.npz) shortest rows by binary label. Set $O=XJX^T$, $A_{ij}=O_{ij}^2$ entrywise, $D(v)=X^T\mathrm{diag}(v)XJ$ and $U=D(\mathbf1)$. Orthogonalise rational bases of the A eigenspaces with eigenvalues $6,2,0,-2$, called C,W,H,R. In the [recorded basis](../data/phase352/basis.csv), D maps their dimensions $1,3,2,6$ to $1,3,0,6$. Its image is the full ten-dimensional symplectic algebra. The [350](phase350-results.md) compact weak W and singlet U commute. The independent physical response issue in [351](phase351-results.md) is not assumed resolved.

[interpretation] [349's bracket ranks](../data/phase349/dyads.csv) already warned against H plus R as colour. This phase solves the simultaneous linear equations, including operators outside the dyads. The comparison criterion is the commuting Lie factors in the [programme](../planning/standard-model-programme.md). The labels weak and singlet describe mathematical candidates only.

## B. Direct falsification

[proved] All [32 mixed commutators](../data/phase352/mixed.csv) are retained. The eight with H vanish because both H matrices vanish. All 24 with R are nonzero in this basis. For example, with zero-based entries,
$$
[D(W_1),D(R_1)]_{0,3}=-2.
$$
[proved] The stacked map from R to three copies of R given by the weak brackets has rank six. There is no common weak-invariant vector in R. Independently $UM=-MU$ for every $M\in D(R)$ and $U^2=-18I$, so $[U,M]=2UM$ vanishes only for zero M. Bracketing R with itself spans C plus W. Neither a basis change nor adding kernel vectors repairs the failed assignment.

## C. Solve for every carrier matrix

[proved] For each tested generator t solve $(t\otimes I-I\otimes t^T)\mathrm{vec}_{row}(B)=0$ over the rationals. The ranks are unchanged over the reals. The [complete table](../data/phase352/centralisers.csv) reports real dimensions. The last column below is the dimension of the span of brackets within the joint commutant.

| Space of real endomorphisms | Weak only | Singlet only | Both | Joint bracket span |
|---|---:|---:|---:|---:|
| Four-coordinate carrier | 4 | 8 | 2 | 0 |
| Ten dyads under commutation | 10 | 34 | 4 | 0 |
| Twelve site tensor maps | 14 | 54 | 12 | 8 |
| Ten dyads plus two trivial coordinates | 18 | 54 | 12 | 8 |
| Three supplied carrier copies | 36 | 72 | 18 | 16 |

[proved] On the carrier, I and U commute with both and exhaust the two dimensions. Imposing $B^TJ+JB=0$ leaves U alone. Even if the singlet assignment is dropped, the weak commutant has dimension four, with only one symplectic direction. The singlet alone leaves eight real endomorphisms, of which four are symplectic. These counts exclude an independent faithful eight-dimensional commuting colour algebra here.

## D. What the six actually do

[proved] Write $Z=\mathrm{ad}_U|_R$ and $F=\mathrm{ad}_{D(W_1)}|_R$. The [weight calculation](../data/phase352/weights.csv) gives
$$
Z^2=-72I,\qquad [Z,F]=0,\qquad
\chi_F(x)=x^2(x^2+12)^2,\qquad
\chi_{\mathrm{ad}_{D(W_1)}|_W}(x)=x(x^2+12).
$$
[proved] Thus $Z/\sqrt{72}$ gives R a complex structure. Relative to the weak adjoint frequency, the complex weights are $-1,0,1$. Indeed the real kernel has dimension two, and $\mathrm{tr}(ZF)=0$ splits the two remaining complex weights equally. The weak action preserves the positive trace metric on R by cyclicity and $-\mathrm{tr}(D(v)D(v))=v^TAv$. The complex three-space has no trivial line by B. Any proper invariant subspace would supply a line by orthogonal complementation, and any one-dimensional weak action vanishes since W equals its bracket span. Hence this is an irreducible spin-one representation. The opposite complex convention reverses the singlet sign.

[interpretation] These are transforming directions. This calculation gives no particle statistics, spacetime spin, hypercharge calibration or identification with observed matter. An internal weak triplet is distinct from three weak-invariant colour copies.

## E. Larger observable spaces and the apparent eight

[proved] In the ten-dimensional adjoint representation the four commuting endomorphisms are independent scalars on C and W and a complex scalar on R. These exhaust the computed dimension. Adding H as two silent coordinates is a control. It enlarges the trivial block to $C\oplus H$ and gives
$$
\mathfrak{gl}(3,\mathbb R)\oplus\mathbb R\oplus\mathbb C
$$
as a real commutator algebra, with the last two summands abelian. Its derived algebra is $\mathfrak{sl}(3,\mathbb R)$. This eight-dimensional algebra contains a diagonal generator with nonzero real adjoint eigenvalues, for example $\mathrm{diag}(1,-1,0)$ acting on the 12 matrix unit. A compact algebra admits a positive invariant metric making all adjoints skew. Any embedded eight-dimensional perfect algebra would exhaust this derived algebra, so compact colour is impossible here.

[proved] The original site operation $L_v x=[v,x]_T$ uses the Euclidean tensor of 349. Test $[L_i,L_j]$ against both overall signs of the dyad structure constants applied to L. For every distinct weak pair, one sign leaves an error of rank two on W and the other an error of rank four on R. The singlet commutes with all three. Thus the raw site maps fail to represent the proposed weak algebra on all sites ([residuals](../data/phase352/site.csv)). Their joint commutant remains calculable. C and H are silent under those four maps. The three-dimensional silent block alone contributes nine dimensions, W scalars one and R complex scalars two, exhausting the same twelve. This count does not fix the failed representation.

[proved] Additional [product check](../data/phase352/product.csv) after registration. Require $[B,L_x]=L_{Bx}$ for each site basis vector, the derivation rule for the entire tensor product operation. Of twelve commuting endomorphisms five survive, and only two are skew for the site metric. Even before the derivation test only four are skew. Complexifying the silent block and choosing a unitary structure could supply extra rotations by assumption. It would still leave the original product failure and would change the real representation.

## F. Beyond the finite matrix spans

[proved] In the minimal regular irreducible two-oscillator vacuum representation of the [350 canonical control](phase350-results.md), choose the compatible complex structure $U/\sqrt{18}$ with positive metric $-JU/\sqrt{18}$. The compact linear action is the defining two-mode unitary action. Its singlet phase distinguishes total occupation n up to a common vacuum shift. A bounded operator commuting with the group therefore preserves each n sector. Within it a diagonal weak generator separates $|k,n-k\rangle$ for $0\le k\le n$. The weak raising operator connects every adjacent pair with coefficient $\sqrt{(k+1)(n-k)}$ for $k<n$. Any commuting operator must be diagonal with equal diagonal entries throughout each sector. Thus the bounded commutant consists of scalar sequences in n. No independent nonabelian unitary colour action commutes there, even allowing nonlinear observables. This proof uses no occupation cutoff.

[interpretation] This is a minimal-representation result. Independent spectator multiplicities or a larger ambient algebra require separate evidence. [131](phase131-flow.md) excludes a fixed finite smooth span under the stated geometric pullback, and [351b](phase351b-results.md) supplies inequivalent interval preparations with no preferred assignment. Neither gives a unique physical weak action on the full interval whose commutant could be identified. The separate [349 Pauli parent](phase349-results.md) already fails the rank test because traceless simultaneous diagonalisation permits only three commuting compact directions against the required four. No identification of its product with the dyads is used.

## G. Positive and negative controls

[proved] A nonidentity integral symplectic transvection conjugates every dyad, so simultaneous commutants conjugate too. Removing either generator set gives the separate counts in C. For m supplied equivalent carrier copies with diagonal action, every commuting block is $aI+bU$. The real endomorphism commutant is therefore $M_m(\mathbb C)$. With the direct sum symplectic form, the a coefficients are antisymmetric and the b coefficients symmetric. These give $\mathfrak u(m)$, of dimension $m^2$. For three copies the computation confirms 18 real endomorphisms and nine symplectic generators. Their traceless part supplies a compact commuting $\mathfrak{su}(3)$. One or two copies cannot do so in this family.

[interpretation] This positive control inserts the multiplicity explicitly. The original R is a single weak triplet. The control instead rotates the copy index of three identical weak actions. Neither the twelve-site count nor the dimension of H establishes three equivalent dynamical copies.

## H. Programme decision

[interpretation] **Reject the direct Standard Model gauge-algebra claim for these operations.** Retain the compact weak-type algebra and commuting singlet. The [351 decision](phase351-results.md) remains independent. Even perfect homological descent would leave the mixed brackets unchanged. The restricted tests do not exclude every enlarged theory.

[conjecture] For [353](../planning/standard-model-programme.md), first look for an independently defined multiplicity or different colour action in the existing observable system. Require operations that mix equivalent sectors while preserving the original product and weak action. Count a hand-supplied triplication only as the control above. The missing H directions and the transformed R directions still need an explicit account.

[interpretation] Reproduce with `python -B scripts/phase352.py`. All ranks, structure constants and characteristic polynomials use exact arithmetic on the archived integer rows. The underlying [geodesic enumeration](phase125-results.md) retains its original numerical limitations.
