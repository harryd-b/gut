# Revised Phase 354 | A clock, a null direction and a candidate event space

[Registration](phase354-plan.md) · [353](phase353-results.md) · [Exact script](../scripts/phase354.py)

**[interpretation] The normalised carrier has three tangent directions including the clock. Its phase-invariant quadratic readings determine a null direction and scale. The full algebra admits a different, four-dimensional Lorentzian orbit on which the clock is timelike. No physical event preparation, propagation law or independent modular identification follows from the carrier alone.**

[established (others')] The Lie algebra equivalence between the real symplectic algebra on four coordinates and the anti-de Sitter algebra in four spacetime dimensions is known. See [From Higher Spins to Strings: A Primer](https://pure.mpg.de/rest/items/item_2243043_1/component/file_2243042/content#page=75). The question here is where the archived generators and readings sit within that equivalence.

## A. Rank and periodicity

[proved] Reconstruct the [353 axes](../data/phase353/axes.csv) from their signed coefficients and [125 catalogue](phase125-results.md). Set $M=-JU>0$, $C=U/\sqrt{18}$, $r=z^TMz$, and $F=(T_1z,T_2z,T_3z)$. The exact polynomial identities are
$$
C^2=-I,\qquad F^TMF=rI_3,\qquad q=F^TMCz,\qquad Fq=rCz .
$$
[proved] For every nonzero real z the three columns are independent and already span the tangent space at fixed r. The clock adds no rank. There is a fourth radial direction before normalisation, but $U$ preserves r. The origin is stationary. Under the [350 quadratic evolution](phase350-results.md) the orbit is $z\cos(\sqrt{18}s)+Cz\sin(\sqrt{18}s)$, periodic with period $2\pi/\sqrt{18}$. Even observations repeat after half a period. Reversing the parameter reverses motion. Positive smooth changes of speed along the circle leave its direction count and closed paths unchanged. A globally increasing real clock reading cannot be a single-valued function along such a path.

[interpretation] A faithful state with this modular generator is still an assumption under [351](phase351-results.md). Angular parameter, physical duration and an irreversible arrow are different inputs.

## B. A cone from the original quadratics

[proved] Write $y=XJz$ and use the three columns of V in [353](phase353-results.md). The [four quadratic forms](../data/phase354/quadratics.csv) satisfy
$$
r=\sum_i y_i^2,\qquad
q_a=-\frac{\sqrt{18}}{2}\sum_i V_{ia} y_i^2
     =-z^TMT_aCz,\qquad \sum_a q_a^2=r^2.
$$
[proved] The twelve squared readings span all ten symmetric forms. Solving $C^TS+SC=0$ on this space gives dimension four, exhausted by r and q. They are constant along the clock. The scalar is rotation-invariant and q rotates as a vector by the quaternion brackets. Thus at fixed norm only the unit two-sphere of directions survives phase removal. To see the fibres, write $n=q/r$. The identity in A gives $(\sum n_aT_a)z=Cz$. The symmetric-in-M involution $-(\sum n_aT_a)C$ has trace zero, so its positive eigenspace is a real two-plane invariant under C. Its unit circle is exactly one phase orbit. This is the Hopf map in the carrier metric.

[interpretation] In signature $(-+++)$ the four numbers form a future null vector by choosing the positive scalar as first component. Its positivity selects a sheet under that convention. It does not show that r measures time or that a disturbance travels. [158](phase158-results.md) used a Hopf map for a different spatial-normal trial. Here the map is read directly from the quadratic probes.

## C. Local readings and separation

[proved] Conditional reconstruction from signed y is $z=-JG^{-1}X^Ty$ with $G=X^TX$. Full squared data recover $zz^T$ by the rank-ten result, hence z up to sign. This is classical reconstruction. The [350 operators](phase350-results.md) have nonzero commutators. Their second moments represent a matrix with fluctuations, not automatically a rank-one classical state. A mixture of classical readings gives a sum of future null vectors. For two vectors the squared interval of their sum is $-2r_1r_2(1-n_1\cdot n_2)$, strictly timelike for distinct directions and positive weights. Summation alone supplies no clock since both terms are invariant under the common flow.

[interpretation] [142](phase142-analysis.md) gives directional readings $\alpha_x(v)$ of surface one-forms. One trial is to evaluate four marked harmonic forms on $(x,v)$, choose their conversion to z and apply B. A period is the integral around an entire loop. It is not the local value. The archived rows do not prescribe this conversion as the physical preparation or demonstrate intertwining with modular flow. Even the trial identifies opposite directions after squaring, and phase invariance loses an entire circle. On a normalised carrier one can define angular separation $\arccos(z^TMz')$ or projected separation $\arccos(n\cdot n')$. They disagree on two phase-related points. The existing readings give no rule identifying either distance with signal travel time.

## D. Where a four-dimensional geometry enters

[proved] Let $L_i=T_i/2$ and $E=C/2$. Solving $[A,T_i]=0$ and $AC+CA=0$ gives a real plane. Choose one M-skew solution squaring to −I from the script's nullspace and put $B=CA$. The choice of axis in the plane is free. Define
$$
K_i=T_iA/2,\qquad P_i=T_iB/2.
$$
[proved] All ten are symplectic and independent. They exhaust the dyad algebra. L rotates each of L, K and P as a vector, and commutes with E. The remaining relations are
$$
[K_i,K_j]=[P_i,P_j]=-\epsilon_{ijk}L_k,\quad
[K_i,P_j]=-\delta_{ij}E,\quad [E,K_i]=P_i,\quad [E,P_i]=-K_i.
$$
[proved] The [matched matrices](../data/phase354/generators.csv) preserve $\eta=\mathrm{diag}(1,1,1,-1,-1)$ in the five-vector representation. The [45 independent brackets](../data/phase354/brackets.csv) agree entry by entry in both representations. Thus the original compact axes are the rotation generators, the singlet rotates the negative two-plane, and the remaining six split into boosts and spatial displacements after choosing a time origin. Moving that origin mixes K and P. This uses exactly the six directions rejected as independent colour in [352](phase352-results.md). Interpreting W as spatial rotations relinquishes its identification as a separate weak factor in this construction.

## E. Two different boost tests

[proved] The measured null vector of B admits induced ordinary boosts from $H_i=-T_iC/2$. Infinitesimally $\delta r=q_i$, $\delta q_j=\delta_{ij}r$. Each fails $H_i^TJ+JH_i=0$. Conversely require a symplectic generator h to preserve the span of the four measured forms. Test that every $h^TS+Sh$ remains phase invariant. This linear system on the ten generators has rank six, leaving exactly L and E. **The canonical boosts in D do not close on the measured four-vector.** Identifying that cone with the tangent cone of the new event orbit would require another map.

[proved] The linear rotation-vector intertwiner equations have rank 27 on 30 coefficients. Thus every candidate spatial translation triple inside this algebra for these rotations is $D_i=aL_i+bK_i+cP_i$. Its first bracket is
$$
[D_1,D_2]=(a^2-b^2-c^2)L_3+2abK_3+2acP_3.
$$
[proved] Vanishing requires $a=b=c=0$ over the reals. Curved spatial displacements are possible. Dividing P and E by an introduced radius R gives displacement brackets of order $1/R^2$ while leaving the rotation and boost laws intact. The flat limit is a contraction. The dimensionless catalogue fixes no physical R.

## F. Signals and physical time

[proved] For the [350 response](phase350-results.md), $F_{ij}(s)=O_{ij}\cos(\sqrt{18}s)+(O^2)_{ij}\sin(\sqrt{18}s)/\sqrt{18}$. The [66 unordered pairs](../data/phase354/support.csv) split into 36 with nonzero initial response, 24 initially zero with nonzero derivative and six identically zero. No pair has a nonzero waiting interval followed by arrival. Analyticity gives the same conclusion for any fixed linear combinations in this finite evolution. A smooth monotone reparametrisation cannot create a waiting interval.

[interpretation] Thus these twelve readings cannot model separated source and receiver sites with finite positive first-arrival times in this experiment. This is not a claim of superluminal communication. [249](phase249-results.md) found an earlier finite-clock obstruction. [250](phase250-results.md) obtained causal waves with extra continuum and locality data. [306](phase306-results.md) reproduced boost and clock tests with a supplied covariant action. Here the generator is an ordinary differential equation without spatial derivatives, so it has no spatial characteristic cone or prediction for signal speed, contraction or moving-clock ratios.

## G. Can the algebra itself supply an event?

[proved] Additional construction after registration. Within real carrier endomorphisms take the [five matrices](../data/phase354/vector.csv)
$$
\Gamma=(T_1C,T_2C,T_3C,B,-A).
$$
[proved] They are traceless and J-self-adjoint, $\Gamma_a^TJ=J\Gamma_a$. Their anticommutators are $2\eta_{ab}I$. Commuting them with each of D's ten generators gives precisely the five-vector matrices in D. Thus $Z=\sum X^a\Gamma_a$ has $Z^2=(X^T\eta X)I$. One possible event definition is the negative orbit $Z^2=-R^2 I$ with $R>0$. At $X=R e_5$ the stabiliser consists of L and K. The three P and E give four independent tangent directions with metric $R^2\mathrm{diag}(1,1,1,-1)$. E is timelike everywhere on this hyperboloid since its squared length is $-(X_4^2+X_5^2)$. This is the anti-de Sitter model. The two ambient negative coordinates yield one timelike tangent direction.

[proved] In this control the invariant separation datum is $-X^T\eta X'/R^2$. Locally a null geodesic is $X+\lambda N$ with $X^T\eta N=N^T\eta N=0$. The tangent null cone is preserved by the stabiliser boosts. A wave equation with principal symbol $g^{ab}k_a k_b$ on the induced metric would have that cone. Choosing this wave equation is extra. E has closed timelike orbits on the hyperboloid. A global unwrapped time requires lifting the angle to a covering space or keeping an independent cycle record.

[proved] Three obstructions to an automatic event assignment follow from the same matrices.

- **Single carrier.** The infinitesimal stabiliser of the first nonzero basis vector in the carrier has dimension six. Its five-vector matrices have no common nonzero fixed vector. This is an exact nullspace calculation. Every nonzero vector is symplectically equivalent to that one by extending it to a symplectic basis. A map equivariant under the full connected action would have to send a point to a vector fixed by its stabiliser. Thus no such map from one nonzero carrier to the negative orbit exists. Also $z^TJ\Gamma_a z=0$ since $J\Gamma_a$ is skew.
- **Clock alone.** The adjoint orbit of E has tangent rank six, whereas the event orbit has rank four. The compact clock fixes no negative unit vector in the five-space. Choosing an origin on its circle is additional data.
- **Two dyads.** For $D_i=x_ix_i^TJ$, take $S_{ij}=D_iD_j+D_jD_i$ minus its scalar trace part. The [66 pair vectors](../data/phase354/pair_vectors.csv) span the five-space. Each obeys $S_{ij}^2=O_{ij}^4 I/4$, so each is spacelike or zero. Linear combinations can reach negative norm. The calculation supplies no rule for choosing a combination or interpreting it as an event.

[interpretation] The same algebra also acts on positive-norm and null orbits. The projective nonzero null cone has dimension three by one constraint and one scaling equivalence. Symmetry alone does not select the four-dimensional negative orbit. The carrier, the measured null vector, the five-vector orbit and the clock orbit answer different questions.

## H. Decision

[interpretation] **Reject the normalised single state plus phase as four independent coordinates. Retain the exact spacetime algebra and the conditional event orbit.** The algebraic assignment is compatible with three spatial and one timelike tangent direction on that orbit. The original observation system has not selected it, unwrapped its time, supplied a causal field law or derived a physical modular state. No cosmological curvature or measured coupling follows.

[conjecture] The next discriminator is whether an existing joint observation supplies a covariant, negative-norm combination of the pair vectors, with a reproducible clock reading and operational separation. A freely chosen linear combination only demonstrates reachability. Establish the preparation and causal support before proceeding to local gauge dynamics.

[interpretation] Run `python -B scripts/phase354.py` at the repository root. Tests use exact integer, radical and polynomial arithmetic. The catalogue retains the original numerical enumeration limitations. No time steps, fitted radius or propagation cutoff were used.
