# Phase 342 | Which harmonics must share a frame?

[Plan](phase342-plan.md) · [Calculation](../scripts/phase342.py) · [Selection audit](phase341-results.md)

**[interpretation] The ten balanced factors must rotate together if their rotations are to act on the shared site reading. The uniform factor remains separate at linear order unless one requires a site-local transformation.** A common spacetime alone leaves the choice of reading open. A shared frame permits the induction of 337 without fixing its strength.

## A. Locate the physical assumption

[interpretation] The same-axis addition and signed crossings in the [106 dictionary](phase106-synthesis-dictionary.md) do not prescribe how to compare two target triplets. The metric in [306](phase306-results.md) contracts spacetime indices. It supplies no map between internal vector spaces. The Clifford matrices of [307](phase307-results.md) encode a single oriented quaternion. The additional step in [332](phase332-results.md) and [338](phase338-results.md) is to give each site one quaternion reading shared by the factors. We test this last step independently of the nonlinear multiplication rule.

[proved] A passive change of basis rotates both vectors and comparison maps. Here an active turn rotates an input with the maps fixed. A symmetry of the reading must send equal readings to equal readings through a smooth action on the output. This condition permits the output to transform. It is weaker than requiring the numerical reading to stay fixed.

## B. A result independent of multiplication order

[proved] Denote the imaginary infinitesimal rotation of factor a by $v_a\in\mathbb R^3$. For any smooth site map with vacuum 1 and isolated readings $X_a^{S_{ia}}$, the differential is

$$
D_i v=\sum_a S_{ia}v_a.
$$

Linearity of the differential and the derivative of inversion at unity give this formula. If the rotation acts locally on the output triplet by derivative $T_i$, covariance requires $T_i S_{ia}=S_{ia}R_a$ for each a. Every sign is nonzero. Thus all eleven $R_a$ must coincide. This assumes one output triplet at that site with no extra records.

[proved] There is also a rotation-invariant detector. For a unit quaternion output near 1 its real part is $\sqrt{1-|\operatorname{Im}U_i|^2}$. The mixed derivative for two distinct infinitesimal inputs along u and v is therefore

$$
\partial_a\partial_b\operatorname{Re}U_i|_0=-S_{ia}S_{ib}\,u\cdot v.
$$

Higher derivatives of the imaginary map drop out at zero. This fixes a mixed signal even when the order is unknown. A local Clifford reading recovers this scalar as $\langle\Gamma_0\rangle/q$ at nonzero contrast q by taking the trace against $\Gamma_0$.

## C. Allow arbitrary mixing of all sites

[proved] With the full vector of twelve readings, let $D=S\otimes I_3$. A necessary condition for a smooth action on the readings is preservation of $\ker D$ by the input rotation. For the linearised reading this is sufficient on the image, since two representatives of the same output differ by a kernel vector. S has rank seven. For each matrix entry $d_a=(R_a)_{mn}$ and each basis vector b of $\ker S$, require

$$
S\,\mathrm{diag}(b)\,d=0 .
$$

[proved] Stacking the four blocks gives exact rank nine over eleven columns by integer elimination in the script. The first column vanishes and the other ten sum to zero. Hence the only solutions are arbitrary $d_0$ and constant $d_1,\ldots,d_{10}$. This establishes the diagonal SO(3) restriction on the ten balanced factors even without requiring site locality. It allows a separate uniform rotation at first order. It does not prove a separate nonlinear symmetry.

[proved] The [kernel witnesses](../data/phase342/kernel.csv) turn one balanced factor through π perpendicular to its test vector. A zero first-order reading acquires squared norm 48 for every such factor. The uniform factor has no component in those witnesses. If site labels are discarded by **averaging the scalar** in B, only 33 of [55 pairs](../data/phase342/pairs.csv) retain a mixed derivative. The mean is a weaker detector than the full site array. In particular every uniform–balanced pair cancels in the mean.

## D. Independent frames on a common spacetime

[proved] Take the same spacetime metric and a sum of individual round target gradient terms. Each term contracts its own triplet with its own Euclidean metric, so independent constant rotations preserve the action even for position-dependent lapse. Use a classical factor label with equal weights and conditional density matrices

$$
\rho_{\rm sep}=\bigoplus_{a=0}^{10}\frac1{11}\rho_a,\qquad
\rho_a=\frac{I+q\bigoplus_i\Gamma(X_a^{S_{ia}})+tA\otimes I_4}{48}.
$$

[proved] Each block has trace one before weighting and is positive for $q+6|t|<1$ at positive q by the operator norm bound. A triplet rotation is implemented identically at each site of its block. Indeed $\exp(\theta\Gamma_j\Gamma_k/2)$ rotates the indicated plane by conjugation because the two generators anticommute and square to unity. It fixes $\Gamma_0$ for spatial indices j,k and preserves the hopping term. Different blocks can turn separately. The [rotation control](../data/phase342/records.csv) changes the sorted log spectrum by less than $3\times10^{-15}$.

[interpretation] Conditioning on the active label exactly reproduces the isolated reading. The extra label and 528-dimensional representation change the available observations. This model fails the single-output requirement in B and preserves the weaker common-base assumptions. The distinction prevents using the counterexample to dismiss the conditional theorem.

## E. A finite turn on the same background

[interpretation] Recompute the [333](phase333-results.md) flat and curved radial branches. Hold F, H and the geometry fixed during each turn. The aligned profiles are supplied by the earlier interacting model. No turned profile is asserted to be an equilibrium. Use a primary followed by nine aligned secondary factors, with common factor at unity. At a sampled spatial direction take primary axis u and collective secondary axis v.

[proved] The secondary words commute with each other, with net angle $3S_{i1}H$. Multiplication gives

$$
\operatorname{Re}U_i=\cos F\cos(3H)-(u\cdot v)\sin F\sin(3H).
$$

Thus a parallel-to-perpendicular turn shifts the scalar by $\sin F\sin(3H)$ on every site. Turning both axes together preserves it. At H zero there is no effect. This is a local orientation test and leaves all integrated degrees unchanged under constant target rotations.

## F. Modular visibility and temporal warping

[proved] Use the shared state of D with the entire site word replacing the individual factor. At $t=0$ each Clifford block squares to identity before the identity offset and contrast are applied. The eigenvalues of the state are $(1\pm q)/48$ with equal multiplicity, independent of orientation. Thus a marked observable can detect a change that the modular spectrum misses.

[proved] For $M=48\rho-I$ the difference between two configurations satisfies

$$
\Delta\operatorname{tr}M^4=8q^2t^2\sum_{ij}A_{ij}\,\Delta(U_i\cdot U_j).
$$

In the expansion only the two alternating words with two hoppings depend on the relative orientations. Adjacent Clifford factors square to identity, odd Clifford traces vanish, and the trace of each Clifford pair is four times its dot product. A nonzero difference certifies spectral change without choosing eigenvectors.

[interpretation] At radius 0.4, contrast 0.5 and hopping 0.025 the [shell tests](../data/phase342/shells.csv) give the following dimensionless changes. The log shift is the largest absolute difference of sorted eigenvalues of $-\log\rho$.

| Gravity parameter | Lapse | Scalar shift | Fourth moment change | Log shift |
|---:|---:|---:|---:|---:|
| 0 | 1.00000 | 0.37363 | 0.04076 | 0.08949 |
| 0.05 | 0.85165 | 0.37464 | 0.03954 | 0.08751 |
| 0.10 | 0.69624 | 0.37467 | 0.03867 | 0.08616 |

[interpretation] The fourth moment distinguishes the turn at all twelve sampled gravity–radius combinations with hopping. Simultaneous rotations and zero-hopping spectral changes stay below $10^{-12}$. Multiplying the log shift by the fixed positive local lapse, as a time-unit control, preserves zero versus nonzero. The curved profiles also change F and H. These tests derive no conversion from modular parameter to proper time. The chosen hopping already compares site frames.

## G. Does the frame fix the force?

[proved] Keep the measured word, density matrix and comparison of axes identical. Couple the vector fields either to the sum of factor volume currents or to product volume currents as in [341](phase341-results.md). Both respect simultaneous rotations. The measured scalar and the entire modular state for any prescribed configuration are identical in the two descriptions. The initial slope for the 341 perturbation changes from zero to approximately −0.089225 in the archived calculation. This freedom remains unless the measured word is also postulated to supply the dynamical current. Independently the edge kinetic family of 341 leaves the prescribed readings intact while changing the common pole residue.

[interpretation] A shared orientation permits a mixed interaction. It does not by itself require a force, dynamical alignment, a nonzero photon source or a value of the fine-structure constant.

## H. Selection decision

[interpretation] The shared reading forces a common rotation for the balanced sector. The stronger site-local hypothesis extends this to the uniform sector. Neither hypothesis follows from a common lapse. Stop before extracting a coupling.

[conjecture] The smallest discriminator is a two-input experiment at one marked site. For the scalar reading measure the joint change minus the two isolated changes, divided by the product of the small angles. Compare parallel and perpendicular inputs. The shared unit reading predicts a limiting difference of $-S_{ia}S_{ib}$ in that order. A fixed linear average of separate scalar records gives zero. Derive which operation the original observer can perform before choosing either model. Even a successful comparison would still need an independent link from that reading to the current in Gauss law.

Run **python -B scripts/phase342.py** from the repository root with the Phase 341 dependencies.
