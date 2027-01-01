# Phase 311 | Path orientation and electric polarity

[Plan](phase311-plan.md) · [Code](../scripts/phase311.py) · [Data](../data/phase311/) · [Phase 310](phase310-results.md)

**[interpretation] Decision.** A signed defect on an unoriented carrier admits a common direction with unit integral pairing on both shortest orbits. This evades the Phase 310 obstruction by changing the representation. The construction requires access to the defect sign independently of the signed path. The original intersection observable alone cannot supply it. Neither a photon nor a physical value of alpha is established.

## A. Separate the operations

[interpretation] Let x be an oriented carrier reading, Q a signed defect label and the side of the supporting interval an additional datum. Consider path inversion at fixed Q, the modular mirror at fixed ordered endpoints, and the simultaneous sign change used in the [Phase 107 bridge](phase107-KNOTQ-round2-bridge-definition.md). These are different comparisons. The first is a label test, with no assumption that a unitary physically implements it. The bridge takes the sign under orientation reversal by convention. [Phase 206](phase206-results.md) already distinguished geometric input from the full signed state.

[proved] For a fixed second defect with nonzero crossing, the factors below follow by substitution into the [106 dictionary](phase106-synthesis-dictionary.md). The last column is a candidate source on an unoriented carrier, not a dictionary entry.

| Operation on first label | Path | Q | E1 cost | E7 crossing | Candidate Q on the axis |
|---|---:|---:|---:|---:|---:|
| Identity | + | + | + | + | + |
| Path inversion only | − | + | + | − | + |
| Mirror, also swapping side | + | − | + | − | − |
| Simultaneous label reversal | − | − | + | + | − |

[proved] No function of Qx alone can return a nonzero orientation-even, charge-odd source. The inputs (x,Q) and (−x,−Q) give equal Qx and opposite proposed outputs. If the simultaneous reversal is a pure relabelling of the same physical object, that source is inadmissible unless some additional datum transforms too. If the signed sector is independently observable, the two states can be distinguished. The [sign checks](../data/phase311/signs.csv) use nonzero pairings in both catalogues.

## B. Modular action and the sign

[interpretation] The [Phase 105 conjugation record, sections 6.2 and 6.8](phase105-Dconj-antimatter.md) uses an antiunitary modular conjugation J. Its reflection r exchanges the two intervals and fixes the endpoints individually. In the adopted current model the sector classes add and the reflected sector is conjugate. Its additive inverse is −Q. This sector input matters. Antiunitarity requires reversal of the symplectic form but either sign of the reflected real profile satisfies that requirement.

[proved] With the adopted action $JW(f)J=W(f\circ r)$, integrating the derivative along the positively oriented reflected interval reverses the endpoints in the original coordinates and gives −Q. In the plateau representative the reflected profile is $Q-s$ and the pairing kills constants, giving the negative crossing. The [E7 inverse law](phase105-entry7-class-crossing.md) instead negates the homology class and gives the same sign at fixed Q. This explains the degeneracy of the readout without equating the operations. The mirror statement uses the plateau domain and the summand-wise class definition. It does not extend an arbitrary winding implementer or imply that conjugation for one axis is a global catalogue symmetry.

## C. Which observables survive reversal?

[proved] On each shortest orbit let $g x_i=\epsilon_i x_{\pi(i)}$ for the Phase 310 integral symmetry group. Even channels transform by permutation and odd channels by signed permutation. The extra charge sign multiplies either source. Thus a table of functions on path and charge signs splits into the four basis functions $1,p,Q,pQ$ for unit signs $p,Q$. For general charges the source can remain linear in Q to respect fusion on the same axis. Squaring E7 removes both signs and cannot do this.

[proved] Any linear map on signed homology changes sign under x to −x. An even additive map to a real vector space is zero. Two alternatives are the independent channel $Qe_i$ on an axis, and the quadratic observable $Qxx^T/(x^THx)$ for a positive metric H and nonzero x. Both require more than the linear homology source of 310. The second is nonlinear in x and preserves same-axis charge addition. It is undefined on a zero reading.

## D. Exact line counts

[proved] The groups reconstructed from the [Phase 125 readings](phase125-results.md) act transitively on the shortest axes. Each action is orthogonal in channel coordinates, so a real invariant line transforms by signs. Transitivity forces all entries of a nonzero generator to have equal absolute value. The code checks all $2^{N-1}$ sign choices after fixing the first entry positive. Averaging over the group independently gives the fixed-vector dimension.

| Orbit | Path parity | Channels | Fixed dimension | Real invariant lines |
|---|---|---:|---:|---:|
| Octagon A | even | 12 | 1 | 1 |
| Octagon A | odd | 12 | 0 | 0 |
| Decagon B | even | 5 | 1 | 1 |
| Decagon B | odd | 5 | 0 | 1 |

[proved] Both even lines are the uniform vector. The decagon odd line has signs $(1,1,-1,-1,-1)$ in the archived orientations. Five of ten actions negate it. Its signed sum of carrier readings vanishes exactly. It disappears on passing to homology, consistent with the earlier no-line result. See [line generators](../data/phase311/lines.csv).

## E. Revisit unit charge

[proved] In the independent integral channel lattice the uniform vector v is primitive. A unit signed source $e_i$ gives $e_i^Tv=1$ for every i. In 310 the corresponding marked homology calculation forced an even pairing on A. The new unit result uses the enlarged lattice and a unit source by assumption. In particular it does not produce Q from geometry. A fixed line is a possible massless direction only after choosing dynamics with that kernel.

## F. Does the geometric metric normalise the field?

[proved] With Euclidean channel metric and a unit source, projection onto the uniform line has squared weight $1/N$. The quadratic alternative uses the Phase 125 compatible H. In coordinates whitening H put $u=H^{1/2}x/\sqrt{x^THx}$. The dyad $uu^T$ has unit Frobenius norm. Its overlap with the unit trace direction $I_4/2$ is 1/2, hence squared weight **1/4** on either surface. This is the general $1/d$ identity for a rank-one projector in dimension d. It depends on adopting the induced tensor inner product. The trace of the signed dyad returns Q and contains no carrier identity.

[interpretation] The [tensor checks](../data/phase311/tensors.csv) find that the octagon dyads span all ten symmetric components. The five decagon dyads span five dimensions and their span excludes the pure trace to numerical tolerance. The decagon's full invariant tensor space is two-dimensional by Phase 310. The squared projection of one dyad onto that space is 0.263932, distinct from 0.25. Extending the fields to the whole tensor space changes what is available.

## G. Wider catalogue and locality controls

[proved] Keeping length blocks distinct, collapse equal homology readings up to sign within each block. Permutation-invariant functions are constant on each orbit and arbitrary between orbits. Both catalogues already give two independent fixed directions after adding the second length group. The [complete finite counts](../data/phase311/blocks.csv) are 209 for A and 841 for B. These count orbits of length-labelled readings, including zero classes where present. They are neither particle counts nor a proven action on individual geodesics with duplicate readings.

[proved] **Exploratory locality check.** Repeat the [309 reconstruction of Phase 222](phase309-results.md) on both shortest even spaces without fixing the uniform scale. Assume graph adjacency $A_{ij}=|x_i^T\Omega x_j|$ and the entire free equation with graph Laplacian L. For positive symmetric kinetic K the restoring matrix is KL. Symmetry requires $KL=LK$. Solve those linear constraints with optional zeros on distinct non-neighbours.

| Matrices restricted to edges and diagonal | A free coefficients | B free coefficients |
|---|---:|---:|
| Neither | 31 | 7 |
| K alone | 7 | 2 |
| KL alone | 7 | 2 |
| Both | 1 | 1 |

[proved] The [exact ranks](../data/phase311/locality.csv) leave only $K=tI$ under both restrictions since I is a solution. Each L has rank $N-1$ and annihilates the uniform vector. Thus this added graph dynamics actually selects one zero mode and gives $R=1/(Nt)$ for a unit source. It leaves t positive and arbitrary. Connectivity here means intersection on the internal graph. No three-dimensional propagation law follows.

## H. Exchange test and decision

[proved] Even fixing total source strength allows different weights without the extra graph locality rule. In either Euclidean channel space or the symmetric tensor space let P project onto the uniform or trace line, respectively. For unit source u let $f=u^TPu$. Set

$$
K^{-1}=aP+b(I-P),\quad b=\frac{1-af}{1-f},\quad
M=(I-P)/b,\qquad 0<a<1/f .
$$

Then $K^{-1}M=I-P$, and $u^TK^{-1}u=1$ for every corresponding carrier or unit dyad. All these forms preserve the group. Inverting at squared momentum z gives

$$
u^T(zK+M)^{-1}u=\frac{af}{z}+\frac{1-af}{z+1}.
$$

The tensor calculations embed symmetric tensors in the full matrix space. All these maps preserve the symmetric subspace. The complementary antisymmetric directions play no role.

| Conditional residue | a = 1/2 | a = 1 | a = 2 |
|---|---:|---:|---:|
| Octagon channels | 1/24 | 1/12 | 1/6 |
| Decagon channels | 1/10 | 1/5 | 2/5 |
| Trace, both tensor spaces | 1/8 | 1/4 | 1/2 |

[proved] The [matrix tests](../data/phase311/controls.csv) check the same free equation and total strength in every column. For two orthogonal unit sources of the tested type whose projections coincide, the mixed inverse-kinetic pairing is $(a-b)f$. It distinguishes the choices invisible to individual costs. The signed alternating E7 crossing does not equal this symmetric pairing. Setting it to zero for these orthogonal pairs would enforce a=b=1 within this family, an extra postulate unless derived.

[interpretation] No physical electromagnetic residue is reported. The useful discriminator is whether the original algebra fixes a **symmetric mixed response** for distinct axes in one physical state. The first check should be against the Phase 105 joint-arena limitations and Phase 209–211 information measurements. A model that supplies only single-axis costs and antisymmetric crossings leaves the control above unresolved. A retained signed charge must also have an operational definition independent of path labelling.

## Reproduction

[interpretation] Run `python -B scripts/phase311.py` from the repository root with NumPy and SymPy. The script reuses the Phase 310 enumeration and Phase 125 reference metrics. Integer conclusions refer to the archived readings. The profile signs are deductions conditional on the adopted algebra, not a numerical implementation of modular conjugation.
