# Revised Phase 355 | A distinguished negative line from paired observations

[Registration](phase355-plan.md) · [Exact calculation](../scripts/phase355.py) · [Phase 354](phase354-results.md)

**[interpretation] The marked geometry distinguishes an unoriented negative line by two related constructions.** Within each of the three quartets, the two complete crossing matchings give antipodal points on the unit negative orbit. Exchanging the six silent partners reconstructs exactly the same pair of matrices. This selects a candidate origin up to sign under a specified matching rule. The original observation system supplies neither the sign nor a physical preparation that forces the rule. Shared information measured by a scalar is insufficient.

## A. What is shared?

[proved] Use the shortest columns $x_i$, $D_i=x_ix_i^TJ$, $C=U/\sqrt{18}$ and $E=C/2$ of [354](phase354-results.md). Write $[Y]_0=Y-\mathrm{tr}(Y)I/4$. The five-space of traceless matrices with $Z^TJ=JZ$ has form $n(Z)=\mathrm{tr}(Z^2)/4$ of signature $(+++--)$. Its [354 basis](../data/phase354/vector.csv) ends in A and B, with $[E,A]=B$, $[E,B]=-A$. Negative unit norm is the criterion for the candidate event hyperboloid. A negative ambient vector is a point in this model, distinct from a timelike tangent velocity.

[interpretation] [351b](phase351b-results.md) separates lifted lines from the sum over lifts, [353](phase353-results.md) finds one four-dimensional carrier across all three frames, and [343](phase343-results.md) finds no mandatory cross covariance for two mixed packets. The actual input here is the signed catalogue and its conditional quadratic response. Sites sharing that carrier cannot automatically be treated as commuting tensor factors. The two-system controls below supply independent labelled copies and a common frame explicitly.

## B. Scalar weighting and the missing sign

[proved] Recompute $S_{ij}=[D_iD_j+D_jD_i]_0$ and compare all 66 to [354](../data/phase354/pair_vectors.csv). There are 36 nonzero terms. Their sum vanishes. The weighted sums also vanish for $O_{ij}^2$, $Q_{ij}^2$ and $Q_{ij}^2-18O_{ij}^2$, with $O=XJX^T$ and $Q=-O^2$ a matrix square. The last two test the shapes of squared symmetric covariances and the symmetrised connected squared-probe correlations for the centred [350 Gaussian](phase350-results.md). Indeed Wick pairing gives $2\operatorname{Re}(\langle Q_i Q_j\rangle^2)$ for the latter before probe normalisation, with two-point function $Q_{ij}/(2\sqrt{18})+iO_{ij}/2$.

[proved] Solving $gZ=Zg$ on the five-space for the [48 archived actions](../data/phase310/actions.csv) leaves dimension zero. Thus every equivariant vector built from data invariant under all 48 vanishes. This includes other symmetric weightings with those hypotheses. It says nothing against an invariant *line* or a preparation that breaks symmetry.

## C. Two ways to recover the same negative line

[proved] A single ordinary alternating bilinear made from real vectors u,v gives
$$
Z=\left[-(uv^T-vu^T)J/2\right]_0,\qquad
n(Z)=(u^TJv)^2/16\ge0 .
$$
[proved] A sum using only a three-dimensional span still has alternating rank at most two and is decomposable. Four independent real directions are therefore necessary for negative norm by this rule. For a centred finite empirical sample of paired records, the cross covariance has rank at most sample size minus one. At least three samples are necessary, and sufficient for an arbitrary rank-two cross covariance by choosing two orthogonal centred columns in three-sample space. This is a linear algebra count, not a quantum measurement protocol.

[proved] Of all [630 distinct equal-weight sums](../data/phase355/sums.csv) of two nonzero pair matrices, 306 have positive norm, 276 are nonzero null vectors, 42 vanish and **six have norm −1**. The six cases have four distinct sites and are precisely the two complete crossing matchings of each [353 quartet](phase353-results.md). In the sign convention of the archived B the results are

| Quartet | Matching giving +B | Matching giving −B |
|---|---|---|
| 6 | (1,8) and (3,10) | (1,10) and (3,8) |
| 9 | (0,5) and (6,11) | (0,11) and (5,6) |
| 15 | (2,4) and (7,9) | (2,7) and (4,9) |

[proved] Each quartet has one more perfect matching consisting of two silent pairs. It gives zero. Within either crossing matching, $\mathrm{tr}(S_1S_2)=-3$. The norm for weights a,b is $(a^2+b^2-6ab)/4$. For positive b it stays negative exactly when $3-2\sqrt2<a/b<3+2\sqrt2$. Equal weights are special for cancellation of the spatial components. Averaging the two opposite matchings erases the candidate.

### Exploratory reconstruction without a norm filter

[proved] From the [354 support table](../data/phase354/support.csv) pair each site with the unique other site for which both $O_{ij}$ and $(O^2)_{ij}$ vanish. These [six pairs](../data/phase355/silent.csv) are (0,6), (1,3), (2,9), (4,7), (5,11) and (8,10). Ask for a single linear map taking every shortest column to its partner up to independent signs. Test all $2^{12}$ signed target arrays Y for consistency using $QY=18Y$, since $Q/18$ is the projector onto the columns of X. Recover each solution from $Xg^T=Y$. The only solutions are B and −B. Neither a negative norm nor a square was imposed. They satisfy
$$
B^2=-I,\qquad B^TJB=-J,\qquad B^T(-JU)B=-JU,\qquad BC=-CB.
$$
[proved] Thus the exchange reverses the symplectic form and conjugates the candidate clock to its reverse. It is not a continuous canonical displacement of the original carrier. The [extended check](../data/phase355/catalogue.csv) preserves all 11,810 archived readings up to individual signs with multiplicity within all 87 length blocks. The original [125](phase125-results.md) enumeration is numerical and finite. This check is not a continuum isometry proof.

[proved] Under each archived action $gBg^{-1}=\mathrm{sgn}(\pi_g)B$ where $\pi_g$ permutes the quartets. The [sign table](../data/phase355/signs.csv) has 24 of each parity. This is precisely the determinant character of the two-plane H in [349](phase349-results.md). Marking an orientation of H would remove the reversing operations, but does not by itself calibrate which matching counts as positive. Both A and B carry this character. The silent exchange adds a criterion distinguishing B within that plane.

[interpretation] Both reconstructions use the same geometric data. The matching discovery and silent exchange are exploratory, not independent replications. The rule “exchange the silent partners” is a proposed operation. A zero response by itself does not exert a force that performs the exchange. The two points are distinct on the hyperboloid. Identifying them would be an additional quotient.

## D. What an ordered joint reading can determine

[proved] For two labelled canonical columns a,b in a common frame let W be the real centred cross covariance. The alternating part is the only part of W which becomes J-self-adjoint on multiplication by $-J$. Define the candidate
$$
Z(W)=\left[-(W-W^T)J/2\right]_0.
$$
[proved] Under common symplectic g it transforms by conjugation because $W\mapsto gWg^T$. Swapping the labels reverses Z. Exchange symmetry forces zero. This uses order and a specific bilinear observable. It is not a unique function of an arbitrary joint state. With $L=-CJ>0$, solving simultaneous rotation invariance $L_iW+WL_i^T=0$ gives precisely
$$
W=aL+bJ+cAJ+dBJ,\qquad Z=cA+dB,\qquad n(Z)=-c^2-d^2.
$$
[proved] Therefore **any nonzero projected, rotationally invariant cross covariance has the correct sign**. Requiring stationarity under the simultaneous compact clock leaves only aL and bJ, so the projection vanishes. More generally the E-fixed five-space is positive definite of dimension three. Even a single carrier at two times under the compact flow cannot evade this by lag alone. For any symmetric V the lagged covariance is $V\exp(Ct)^T$. The V term drops out and $[C,Z(VC^T)]=0$ identically.

## E. Physical covariance controls

[established (others')] We use the Gaussian uncertainty condition, symplectic spectra and partial transposition as reviewed in [Weedbrook et al., Gaussian Quantum Information](https://arxiv.org/abs/1110.3234), rescaled to vacuum variance 1/2. A partial-transpose symplectic eigenvalue below 1/2 certifies entanglement. Separability below is shown independently by a positive classical displacement covariance.

[proved] Use zero-mean Gaussian states with covariance $\Sigma=\left(\begin{smallmatrix}L&W\\W^T&L\end{smallmatrix}\right)$ and commutation form $\Omega=J\oplus J$. Here L is positive symplectic, so $L/2$ is a pure vacuum covariance. For $W=tBJ$ the four symplectic eigenvalues are all $\sqrt{1-t^2}$ and the smallest after partial transpose is $1-t$. The [exact tests](../data/phase355/states.csv) verify positive definiteness and characteristic polynomials using both $J\oplus J$ and $J\oplus(-J)$.

| Cross block | Event norm | Minimum after partial transpose | Result |
|---|---:|---:|---|
| Zero | 0 | 1 | Product |
| $BJ/4$ | −1/16 | 3/4 | Separable |
| $3BJ/4$ | −9/16 | 1/4 | Entangled |
| $-3BJ/4$ | −9/16 | 1/4 | Entangled, opposite vector |
| $3AJ/4$ | −9/16 | 1/4 | Entangled, quarter turn |
| $3BJ(2L_1)^T/4$ | 0 | 1/4 | Entangled, one leg rotated |
| $\Gamma_1J/4$ | +1/16 | $\sqrt{15}/4$ | Separable, spatial direction marked |

[proved] For the weakly correlated cases $\Sigma-(L\oplus L)/2>0$. A Gaussian mixture of local vacuum displacements with that classical covariance gives the stated separable state. For the strong cases the local and joint spectra agree across the four variants, so their mutual information agrees. A local symplectic rotation on one leg preserves these entropies even when the projected vector vanishes. The last row drops isotropy. No claim is made that the physical system prepares any of these states.

[interpretation] Entanglement is neither necessary nor sufficient for this event test. The negative sign follows conditionally from a specific oriented correlation. Neither a correlation magnitude nor an entanglement measure identifies its direction.

## F. Which clock moves the event?

[proved] The reference state is stationary under its own modular flow. In the equal-spectrum Gaussian examples the joint linear modular drift is proportional to $\Sigma\Omega$ with factor $2\operatorname{arccoth}(2\nu)/\nu$ for common symplectic eigenvalue $\nu$ in the positive K convention. This follows by reducing to equal thermal oscillators. The drift preserves the entire covariance. Its projection cannot trace an event history by evolving both legs together under that joint flow.

[proved] The sum of the two *marginal* modular generators instead rotates each leg by $\exp(s\log(3)C)$ since its local variance is one. Starting from $Z=tB$, the projected vector becomes
$$
t\{B\cos(2s\log3)-A\sin(2s\log3)\}.
$$
[proved] This moves along a negative circle with period $\pi/\log3$ in the chosen modular parameter. Exchanging the legs shifts it by half a period. Reversing the flow convention reverses the motion. Other marginal temperatures change the rate. No physical time unit or unwrapped cycle number is selected. A local operation or a different reference is needed to interpret this as time evolution of a record.

## G. Reachability and separation

[proved] Applying a common symplectic transformation to both copies preserves quantum admissibility and conjugates Z. The [354 generators](../data/phase354/generators.csv) give two independent negative-plane directions via the compact phase and three positive directions via the boosts. More precisely, the phase rotates the two negative coordinates, ordinary rotations align a spatial vector and a single hyperbolic rotation sets its magnitude. These operations reach the full unit negative hyperboloid from B after dividing out the initial amplitude. This also transforms the marginal frames. Holding them fixed is a different experiment.

[proved] For $h=(5I+6P_1)/4$ the script verifies $h^TJh=J$. The two normalized vectors B and $hBh^{-1}$ have invariant overlap $-\mathrm{tr}(BhBh^{-1})/4=17/8$. The phase family gives a cosine instead. This is a dimensionless relation given a common calibration. It cannot count elapsed cycles. Both a conventional two-system correlation experiment and an event interpretation reproduce these outputs. The finite compact response of [354](phase354-results.md) still gives no delayed first arrival. No neighbourhood structure, retarded field or signal speed has been reconstructed.

## H. Decision

[interpretation] **Retain the negative line and the conditional covariance rule. Reject automatic event selection from shared information.** The line is a property of the archived geometry under the matching construction. Its sign has exactly the earlier H-orientation ambiguity. A physical state that couples silent partners, a way to distinguish their order and an operational clock distinct from stationary joint evolution remain missing. This phase establishes neither a physical spacetime event nor a necessity for entanglement or gravity.

[conjecture] The next discriminating test is whether the original observation algebra implements the silent-partner reversal as an actual relation between a system and its commuting partner. Compare its action on the full algebra and state with the abstract matrix B. A permutation of sites or an imposed doubled oscillator alone would repeat the control. Any modular conjugation proposal must also resolve the square $B^2=-I$ versus an involution on observables and account for the surviving sign.

[interpretation] Run `python -B scripts/phase355.py` from the repository root. Results use rational and radical arithmetic. The only catalogue assumptions are the archived integer rows, length blocks and symplectic form. No numerical sign threshold was used.
