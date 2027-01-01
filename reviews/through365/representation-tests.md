# Can the three representations describe the same motion?

[Programme review](programme-review.md) · [Independent code](../../scripts/review_through365.py) · [Phase 365 snapshot](coverage.csv)

## 1. One common data set, two different squares

[proved] Read the first tied group of the [125 archive](../../data/phase125/Amax.npz), sort by the four-bit residue and let X contain its twelve rows. J is the archived alternating form. Define
$$
Y=XJ,\quad O=XJX^T,\quad U=X^TXJ,\quad A_{ij}=O_{ij}^2,\quad L=6I-A.
$$
The entrywise square gives the adjacency A because every shortest pairing is $0,\pm1$. The matrix square gives something else:
$$
O^3=-18O,\qquad P=-O^2/18,\qquad P^2=P=P^T,\qquad PY=Y.
$$
P projects orthogonally onto the four-dimensional signed image. A records unsigned adjacency. Using L as a force law does not follow from the identity for P. Reducing the labels modulo two leaves the same A for this shortest catalogue. Higher even readings demonstrate why that statement does not extend to all integer observations.

## 2. A positive control for exact equivalence

[proved] Grant the [350](../../phases/phase350-results.md) canonical choice $\{z_i,z_j\}=J_{ij}$ and $q=Yz$. Then
$$
\{q_i,q_j\}=O_{ij},\qquad \dot q=O\nabla_q H(q),\qquad Pq=q.
$$
This follows by the chain rule. Since Y has full column rank, $z=(Y^TY)^{-1}Y^Tq$ on this image. Equivalently eight independent linear combinations of q vanish. In the ambient rank-four bracket these combinations are constants and the original image selects their zero values. All choices of differentiable H preserve that image. No independent site momenta are needed. This is a genuine change of description once the bracket and Hamiltonian have been granted.

[proved] For the quadratic choice $H=q^Tq/2$, $OY=YU$ and $U^2=-18I$, so $\ddot q=-18q$. For the quartic addition $\sum_i q_i^4/4$ used in [358](../../phases/phase358-results.md), exact expansion on the image gives
$$
6\sum_i q_i^4=(q^Tq)^2,\qquad Oq^{\circ3}=(q^Tq)Oq/6 .
$$
Thus the speed changes while the path remains on its original circle. The unconstrained gradient $q^{\circ3}$ need not lie in the image. Multiplication by O keeps the actual velocity inside. This is why the identical-looking local power in Phase 365 has a different effect.

## 3. Identical initial observations, different accelerations

[proved] The saved Phase 220 diagnostic evolves twelve canonical positions and their momenta with $\ddot q=-Lq$. The linearization of [365](../../phases/phase365-results.md) gives $\ddot q=-(I+L)q$ and its nonlinear equation adds $-q^{\circ3}$. Its positions have vanishing mutual Poisson brackets. This already disagrees with O as a direct equality of observables. A separate constrained reduction would need a derivation.

[proved] Start all three linear models at $q=Ye_1,\dot q=Oq$, choosing the free field momenta to give that velocity. The [full initial vectors](launch.csv) give the following exact result in the archive's Euclidean site metric.

| Model | Acceleration | Squared component outside the signed image |
|---|---|---:|
| Canonical carrier | $-18q$ | 0 |
| Phase 220 | $-Lq$ | $52/3$ |
| Phase 365 linearization | $-(I+L)q$ | $52/3$ |

[proved] In fact $\mathrm{rank}[Y\;\;LY]=8$. In this signing no nonzero signed displacement has $Lq$ inside the signed space. Adding a scalar offset to L changes no transverse component. A smooth monotone reparametrization of an image-valued path leaves velocity and acceleration in its linear image. It cannot repair the discrepancy. A field forced to stay inside the image would require new constraint forces or a different generator.

[proved] For a row reversal matrix D, $Y_D=DY$ and $P_D=DPD$. The unsigned graph remains fixed. For all $2^{11}$ sign choices modulo global reversal, [the scan](orientations.csv) records integer squared norms of $18(I-P_D)LY_D$ and $18(I-P_D)v$. The minimum for each column separately is 5,184, or 16 after removal of the square scale factor 324. The first is a Frobenius norm. Its positivity excludes invariance of the entire image in every signing. It does not assert every individual vector leaves for every signing. The second excludes the specific Phase 365 standing vector in every signed image. Relabelling all spaces together merely permutes the calculation.

## 4. Squared observations are a different map

[proved] Let $b=q^{\circ2}$, a sign-independent reading. The linear span of all such b has dimension ten since the degree-two evaluation matrix has rank ten. A given b remains a function of four coordinates. The [352](../../phases/phase352-results.md) missing two-space has an explicit meaning here. Write $P_k$ for the L-projector of eigenvalue k. The signed compact motion gives
$$
P_6 b=0,\qquad P_4\dot b=0,\qquad P_8(\ddot b+72b)=0 .
$$
The common component is constant by conservation of $q^Tq$. The code verifies the equations as polynomial identities in z, using $\dot b=2q\circ Oq$ and $\ddot b=2(Oq)^{\circ2}-36b$. The eigenvalue-four component can be nonzero but is static. A graph wave with positive stiffness and nonnegative common squared offset makes that component oscillate. A clock rescaling cannot turn a constant into a nonconstant trajectory. Even the orientation-independent reading therefore fails the straightforward graph identification.

## 5. Which restrictions permit the Phase 365 wave?

[proved] Let S have the ten balanced columns enumerated independently from [329](../../data/phase329/signs.csv). The common column is $\mathbf1$. At a common-axis vacuum the first variation of the [332 ordered product](../../phases/phase332-results.md) per tangent direction has columns $[\mathbf1,S]$. Angles along a shared axis add locally. The first column alone in the balanced sector is the seed $s_1$ of 337. The signed reading space has zero intersection with $\mathrm{span}[\mathbf1,S]$ for the archived signing. Both are subspaces of the site list, with no established physical identification.

[proved] For each subspace M the [exact table](spaces.csv) reports its dimension, ranks of projections on all bands, and dimensions after adjoining LM, coordinatewise cubes, v or its cube. By polarization, the span of cubes of any vectors in M equals the span of triple products of basis vectors.

| Proposed position space | Dimension | With L images | With all cubes | Contains v? |
|---|---:|---:|---:|---|
| Signed image Y | 4 | 8 | 12 | No |
| Linear span of squared readings | 10 | 10 | 12 | Yes, in the span only |
| Balanced angles | 6 | 6 | 12 | Yes |
| Common plus balanced tangent | 7 | 7 | 12 | Yes |
| Aligned seed alone | 1 | 1 | 1 | No |

[interpretation] The span of squared readings includes negative linear combinations. The vector v has negative entries, so it cannot itself be a vector of real squares. The angular comparison is local and per component. It does not identify a finite product target with a linear field. Closure under cubes tests the Phase 365 force only.

[proved] The standing vector in [365](../../scripts/phase365.py) is exactly $v=s_1+s_2+s_3$. Thus a small multiple of it is available as a three-factor shared-axis perturbation, and its mean torque in the site model is $-6\sqrt3$. Cubing gives the exact connection to the [347 mixed derivative](../../data/phase347/mixed.csv):
$$
v^{\circ3}=7v+6s_1\circ s_2\circ s_3,\qquad
\|P_4 v^{\circ3}\|^2=288 .
$$
The triple has squared norm 12, of which 8 lies in band four and 4 in band eight. Linear graph motion preserves the balanced span. The cubic force on this particular wave leaves it immediately at nonzero amplitude. A nonlinear source can contain band four even when the underlying factor angles only span band eight. A term in a readout is not automatically an allowed independent displacement.

[proved] For the single seed, $Ls_1=8s_1$ and $s_1^{\circ3}=s_1$. Its line with tangent velocities is invariant for the local scalar equation. But $Es_1=0$ for the [361](../../phases/phase361-results.md) generator. Staying on it makes the candidate circulation identically zero. This condition cannot explain the nonzero charge by excluding the offending standing wave.

## 6. What remains undecided

[interpretation] These tests disprove several direct identifications. They are not a classification of nonlinear embeddings with extra observables, dynamically enforced constraints, different Poisson structures or nonlocal field histories. In particular the static response in 337 and the gravitational, constrained radial equations of [340](../../phases/phase340-results.md) live in a different state space. Extrapolating the twelve-site oscillator obstruction to those equations would require the missing map.

[interpretation] The historical [351b obstruction](../../phases/phase351b-results.md) precedes this comparison. It is not established that every physically preparable local defect factors through Y in the first place. The positive control in section 2 states exactly what follows **if** it does.
