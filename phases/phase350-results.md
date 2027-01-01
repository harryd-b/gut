# Phase 350 | When is the cyclic crossing compulsory?

[Registration](phase350-plan.md) · [Calculation](../scripts/phase350.py) · [Octagon result](phase349-results.md)

**[interpretation] The triple product is forced in the response to a single quadratic crossing operation. In an invariant, closed canonical realisation it also determines the initial undriven modular response, summed over the third label. Equal-time crossings alone do not force that dynamics.** A larger algebra supplies an explicit counterexample. There is no derivation here of a three-body Hamiltonian or a weak gauge force.

## A. What the dictionary provides

[interpretation] [E2 and E6](phase105-entry6-joint-arena.md) recover the real central crossing of two defect lines. [E7](phase105-entry7-class-crossing.md) adds signed intersections to obtain a pairing on charge-weighted homology. The amendments distinguish this from a state. [106](phase106-synthesis-dictionary.md) explicitly leaves dynamics open. A pair of local implementers and a sum over crossing representatives do not establish twelve simultaneous self-adjoint generators on a common algebra. No such step is assumed to have been proved.

[interpretation] Use unit charges, the octagon rows $x_i^T$ of X and symplectic J in [349](phase349-results.md). Write $O=XJX^T$, $T_{ijk}=O_{ij}O_{jk}O_{ki}$. There are 32 unordered nonzero triangles. Distinguish the square of a single crossing from matrix multiplication throughout. All numerical labels below are zero-based in the sorted shortest catalogue.

## B. A uniqueness statement before dynamics

[proved] Consider any scalar depending only on the three ordered readings $(a,b,c)=(O_{ij},O_{jk},O_{ki})$ in $\{-1,0,1\}^3$. Demand independence of each unoriented carrier representative and oddness under reversing the whole intersection convention J. Flipping one representative flips two entries. Composing with overall reversal makes the function odd in the remaining entry. Thus it vanishes whenever any entry is zero. On the other eight points it must equal $Cabc$. Exact elimination of the 27-value system gives a one-dimensional nullspace. This does not require polynomiality. The assumptions allow C zero and exclude dependence on extra state data. The claim does not extend unchanged to arbitrary intersection magnitudes.

## C. A finite operation with no three-way term

[proved] Let an active update of one reading at k preserve J and fix every vector with zero crossing against $x_k$. Write it as $R=I+y x_k^TJ$ because $R-I$ kills that hyperplane. Pairing an updated vector with every fixed vector shows y lies in the symplectic orthogonal of the hyperplane, namely the line of $x_k$. Consequently
$$
R_k(t)=I+t x_k x_k^T J=I+tD_k .
$$
Conversely this preserves J by expansion and its inverse is $R_k(-t)$. The one-parameter family is the only such linear shear. For primitive integral labels and integer t it preserves the lattice.

[proved] Keep the first carrier fixed and update the second. Its signed crossing becomes $O_{ij}+tO_{ik}O_{kj}$. Measuring the squared crossing in the forward and reverse experiments gives
$$
\boxed{\frac{(x_i^T J R_k(t)x_j)^2-(x_i^T J R_k(-t)x_j)^2}{4t}=T_{ijk}} .
$$
The equality holds for every nonzero t. The [finite tests](../data/phase350/shears.csv) verify all index choices at 1, 2 and −3. For $(0,1,2)$ the squared readings are 0 and 4 and the result is −1. A common passive change of both carriers preserves their crossing and produces zero. The active shear may take a carrier outside the shortest list. The dictionary gives no rate or requirement to perform it.

## D. A quantum response that does not require a special state

[proved] Assume a regular joint canonical realisation $[Q_i,Q_j]=iO_{ij}I$ in units ℏ = 1. Work on a common polynomial domain, for instance oscillator Schwartz functions. Define the sign-even single-axis generators $H_i=Q_i^2/2$. The derivation rule gives
$$
C_{ij}=[H_i,H_j]/i=O_{ij}\{Q_i,Q_j\}/2.
$$
Conjugate by $\exp(isQ_k)$, so $Q_i$ goes to $Q_i+sO_{ik}$. Then
$$
\boxed{-\frac{C_{ij}(s)+C_{ij}(-s)-2C_{ij}(0)}{2s^2}=T_{ijk}I}.
$$
This is an operator identity. Any state with the needed moments yields the same reading. The same shear follows from the quadratic generator on a canonical carrier $z$ with $[z_a,z_b]=iJ_{ab}$ and $Q_i=x_i^TJz$. Indeed $i[H_k,z]=D_k z$. No trilinear interaction was inserted. Linearity alone gives a useful null control since $[Q_i,Q_j]$ is central and its displacement response is zero.

[interpretation] The [bounded control](../data/phase350/pulses.csv) replaces each quadratic probe by $(1-\cos(aQ_i))/a^2$. Expanding into Weyl words, the commutator coefficient for signs r,s is $-\sin(a^2rsO_{ij}/2)/(2a^4)$. A Gaussian characteristic function with covariance $-O^2/(2\sqrt{18})$ supplies each expectation. At displacement 0.7, decreasing a from 0.4 to 0.025 reduces maximum absolute error from 0.179 to 0.000765 across all triples. Small leakage on zero triangles at finite a confirms that the quadratic limit matters. This is a calculation with specified probes, not evidence that E1 erasure is this Hamiltonian.

## E. The triplet as actual generators

[proved] For the quadratic canonical operators, the commutator divided by i corresponds to the matrix commutator of their Hamiltonian maps. This follows by expanding the symmetrised quadratic products using the central canonical commutators. Write $D(a)=\sum a_iD_i$. Then
$$
\operatorname{tr}([D_i,D_j]D_k)=2T_{ijk},\qquad -\operatorname{tr}(D_iD_j)=A_{ij}
$$
where A is the graph adjacency, obtained by squaring O entry by entry. On W, the eigenvalue-four Laplacian space, $A=2I$. The exact calculation with $P_W=A(A-6I)(A+2I)/(-32)$ verifies on all projected basis pairs
$$
[D(a),D(b)]=-D(P_W T(a,b,\cdot)),\qquad a,b\in W .
$$
The image rank is three. With the norm from 349 this is the compact cross-product bracket of magnitude $\sqrt2$ in orthonormal site coordinates. The minus sign comes from the trace pairing. No corresponding Euclidean bracket on all twelve directions satisfies Jacobi.

[proved] Put $U=\sum D_i$. The script verifies $U^2=-18I$ and $[U,D(W)]=0$. Thus the weak-type generators are conserved by the equal-weight quadratic evolution. A nonzero algebra of available operations does not imply autonomous rotation among its three generators.

## F. Does the effect occur without a pulse?

[proved] First take the symmetric positive Hamiltonian $\sum H_k$. With $\omega=\sqrt{18}$, $z(t)=(I\cos\omega t+U\sin(\omega t)/\omega)z$. Define the real response $F_{ij}(t)=\langle[Q_i(t),Q_j]\rangle/i$. Then
$$
F(t)=O\cos(\omega t)+O^2\sin(\omega t)/\omega,\quad
\boxed{\left.\tfrac12\partial_t F_{ij}(t)^2\right|_0=O_{ij}(O^2)_{ij}=\sum_k T_{ijk}} .
$$
Here $O^2$ is the matrix square. The derivative of the squared response is taken after expectation. The half-slopes are +3 and −3 on 24 ordered pairs each and zero on the other 96 entries. [Centred differences](../data/phase350/free.csv) approach this result. The sum contracts away W and acts on R, as $B^2=-72P_R$ for $B_{ij}=\sum_k T_{ijk}$ in 349. The free experiment does not resolve a chosen k.

### Stronger result without Gaussian dynamics

[proved] Let the common representation have a faithful invariant density matrix ρ with $K=-\ln\rho$ and $Q_i(t)=e^{itK}Q_i e^{-itK}$. Assume differentiability, finite double-commutator expectations and absolute convergence of the spectral sums. Require **descent of the response** to the four homology coordinates. This holds if $Q_i=x_i^TJz$ or if combinations with $X^Ta=0$ are fixed by the flow. In the latter case the corresponding rows vanish in the derivative and symmetry gives the columns. For the algebra generated solely by regular Weyl lines with this pairing, those combinations generate central unitaries since they pair to zero. A modular flow fixes the centre in the density-matrix setting since the central elements commute with the density on each block. This argument need not hold in an enlarged algebra.

[proved] Set $B_{ij}=F'_{ij}(0)=\langle[[K,Q_i],Q_j]\rangle$. It is symmetric by Jacobi and the central equal-time commutator. For any real combination Y of the probes, in an eigenbasis of ρ with positive probabilities p,
$$
\langle[[K,Y],Y]\rangle
=-\sum_{a,b}(p_a-p_b)(\ln p_a-\ln p_b)|Y_{ab}|^2\le0 .
$$
Equality requires Y to commute with ρ. All probes cannot commute with a faithful density having nonzero canonical crossings, since cyclicity would give zero mean commutator. Equivalently their Weyl unitaries could not act with a continuous nontrivial central phase inside finite-dimensional positive-eigenvalue spaces.

[proved] By descent B is a symmetric form on the carrier. Averaging the sixteen matrix units over the [310 octagon actions](../data/phase310/actions.csv) gives a symmetric invariant space of dimension one. Invariance here means the state respects their **signed** action on the readings. The matrix $O^2=-XJ(X^TX)J^TX^T$ is one such negative form. Therefore
$$
B=c O^2,\quad c>0,\qquad
\left.\tfrac12\partial_t F_{ij}^2\right|_0=c\sum_k T_{ijk}.
$$
The state can set the clock scale but cannot remove the pattern under these assumptions. In particular the ratio to $-B_{ii}=6c$ is 0 or ±1/2. This theorem concerns an initial response in the specified algebra. It gives no universal physical clock.

[interpretation] The [nonlinear modular tests](../data/phase350/modular.csv) take two equal oscillators with $K=\alpha N+\beta N^2+\mathrm{constant}$ for total occupation N. These symbols denote trial dimensionless parameters. Summing transitions between shells n and n+1 gives weights $(n+1)(n+2)(p_n-p_{n+1})/2$ by summing the first oscillator's occupation plus one. The gap-weighted sum divided by ω gives c. Three preparations yield approximately 0.23570, 0.21199 and 0.32724. At 64 shells the maximum normalised derivative error is below $5\times10^{-10}$. This checks the same pattern with different rates.

## G. Which assumption is decisive?

[proved] Even without invariance, a descended B has the form $-XJ(\sum w_k x_kx_k^T)J^TX^T$ because the dyads span all ten symmetric forms. The half-slope is then $\sum_k w_k T_{ijk}$. The [squared singular values](../data/phase350/tomography.csv) of this map using ordered pairs are 36, 12, 0 and 20 on C, W, H and R. Its kernel is precisely the two-dimensional H already lost by the dyad map. Thus the response identifies the descended form uniquely, while its decomposition into site weights remains ambiguous. An anisotropic positive control checks the inversion. Equal weights follow as a representative under octagon invariance.

[proved] **Counterexample to sufficiency of the crossings.** On each of the 36 graph edges take a separate canonical pair. For edge $i<j$, site i adds its position and site j its momentum multiplied by $O_{ij}$. Sum the incident contributions at each site. This gives exactly the same central commutators. The equal-frequency oscillator Hamiltonian on the full edge system respects the signed permutations since they permute edges by canonical signed rotations. Its positive-temperature modular evolution in unit rate gives
$$
F_{\rm edge}(t)=O\cos t-6I\sin t .
$$
Every initial squared half-slope is zero. Its derivative has rank twelve. Null combinations of the crossing matrix need not be stationary in the larger algebra. This realisation preserves the measured pair phases but fails the four-coordinate response premise. It is not claimed to realise every local geometric net of 105.

[proved] Conversely adding an independent unit-rate spectator position at every site to the four-coordinate model preserves the off-diagonal slopes while changing the derivative to $O^2-I$. Therefore test the full B including diagonal entries and null directions. The [controls](../data/phase350/descent.csv) record distinct-site responses. For the pair 0,1 the carrier half-slope is −3 and the edge half-slope is zero. The single-k identity in D remains true in the edge system too. It tests a different operation.

[proved] A [three-reading null test](../data/phase350/null.csv) uses the actual relation $-x_0+x_1+x_2=0$. Let a start with −1, 1, 1 followed by nine zeros. The rate-independent ratio $-a^TBa/(-B_{00})$ is zero for the descended carrier, 3 for the edge dynamics and 3/7 with spectators. All three have exactly the same crossing matrix. A nonzero value rules out descent. One zero cannot establish descent on the other seven independent null directions.

[interpretation] [138](phase138-results.md) already distinguishes homologous carriers by their primitive return and E1 cost. Thus it would be unsafe to identify all physical readings modulo homology. E1 uses a marked evolution step and E7 a signed crossing. No identity in these records equates that E1 cost to the modular double commutator of the common probes tested here.

## H. Decision

[interpretation] The triple product is compulsory as a resolved quadratic shear response and, summed over channels, in closed invariant modular dynamics with the stated regularity. Neither conclusion assumes a weak interaction matrix. The original signed pairing alone does not force the physical system to realise either experiment. The undriven sum is blind to the weak triplet. No value of α, propagating gauge boson or three-body force follows.

[conjecture] The next independent test is whether a homologically null combination has vanishing modular response in the original observable algebra. A positive double-commutator cost for such a combination would disprove descent there. Assuming the four-dimensional representation at the outset would build the answer into the calculation.

Run **python -B scripts/phase350.py** from the repository root with the Phase 349 dependencies. The calculation reads the Phase 125 and 310 archives and writes seven CSV tables.
