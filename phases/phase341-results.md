# Phase 341 | Which physical operations select the interaction?

[Registered tests](phase341-plan.md) · [Programme review](../reviews/through340/programme-review.md) · [Calculation](../scripts/phase341.py)

**[interpretation] The site readings can select a total charge under an explicit observability assumption. They leave both the local source and the photon normalisation undetermined.** This matters even before computing a constant. The onset of secondary structure in [337](phase337-results.md) distinguishes two ways of coupling the same fields that agree on all winding readings.

## A. What is given?

[interpretation] The [310 audit of the dictionary](phase310-results.md) separates erasure per unit length, addition along a marked axis, mirror reversal and signed crossings from the bridge postulate of 109. Those operations specify neither the action of a relabelling on a photon nor a rule for reading a local electric current. The unconditional derivation stops here.

For a stronger conditional test, grant the [329 catalogue](phase329-results.md) and [332 product](phase332-results.md). Mark the graph A, twelve signs per factor, vacuum, oriented degree, equal product gradient costs and isolated factor readings. Allow every graph relabelling, simultaneous vacuum-preserving target rotations and local couplings. Hold wave speed, source units and primitive common charge fixed. Require positive vector kinetic energy. When specified, also require simultaneous factor inversion to reverse charge. Site labels and factor labels start at zero.

[interpretation] This comparison keeps the integrated site data and the individual factor currents. It leaves open whether the ordered product itself is locally measured, and whether relative target orientations are physical. If the full local product current or the entire vector action is already supplied, it is an extra input. No claim follows here about all possible parent theories.

## B. A physical criterion for the charge label

[proved] Write $n\in\mathbb Z^{11}$ for the factor degrees, $S$ for the sign matrix and $B=Sn$ for the site degrees. Multiplication adds degrees and inversion negates them. The common column is uniform and the others sum to zero. Exhaustive extension of adjacency-preserving partial injections gives 48 [permutations](../data/phase341/operations.csv). Each preserves the catalogue with $S[p]=SR$ for a signed permutation R. The file encodes signed column indices in one-based form to retain the sign. Averaging this orthogonal representation projects onto its fixed space. Direct integer summation gives

$$
\sum R=48e_0e_0^T+12hh^T,\qquad h=e_1-e_2-e_7+e_9,\qquad Sh=0.
$$

[proved] Hence every additive, graph-invariant integer charge with $Q(e_0)=1$ is $Q=n_0+b\,h^Tn$ with integer b. The coefficients must be integers by evaluation on individual basis vectors. Requiring **identical site windings to imply identical total charge** eliminates b, since h and zero look identical but differ in charge by $4b$. This selects $Q=\sum_i B_i/12$. Imposing neutrality of factor 1 separately also fixes b, making that neutrality an input.

[proved] There is a residual discrete distinction. The [integer kernel basis](../data/phase341/winding.csv) has an identity block on the four free coordinates and the gcd of its pairings with h is two. Thus at fixed B the hidden integer varies by exactly $2\mathbb Z$. Its parity equals $(B_0+B_1+B_3+B_{11})/2\bmod 2$ by the row sum modulo four. This supplies no new continuous electric coupling.

## C. Does that criterion select field strength?

[proved] Consider a site-vector realisation with common direction $u=\mathbf1/\sqrt{12}$, unit source u, identical electric and magnetic kinetic matrix K and fixed mass form $I-uu^T$. The only massless pole is common. Graph transitivity makes u an eigenvector. The common kinetic coefficient is $Z=u^TKu$ and the source-to-source residue is $1/Z$. Rescaling the field changes the source coefficient too. The ratio is observable with the source marked. A rationalised Coulomb coefficient would be $1/(4\pi Z)$ in these units.

[proved] There are [five unordered pair orbits](../data/phase341/orbits.csv), one diagonal, two edges and two nonedges. A symmetric invariant matrix is constant on each. The following [exact nullities](../data/phase341/dimensions.csv) count changes to K preserving the indicated operator data at the identity. Balanced denotes the span of the ten balanced columns, of rank six. Full neutral denotes all eleven directions perpendicular to u.

| Allowed kinetic entries | Free before calibration | Balanced fixed | Balanced and diagonal fixed | Full neutral fixed |
|---|---:|---:|---:|---:|
| All invariant | 5 | 3 | 2 | 1 |
| Diagonal and edges | 3 | 1 | 0 | 0 |
| Diagonal and equal edges | 2 | 1 | 0 | 0 |

[proved] Since $AS_{\rm bal}=-2S_{\rm bal}$ and $Au=6u$, the edge-local family $K=I+t(2I+A)$ preserves the balanced operator and gives $Z=1+8t$. The spectrum of A is $6,2,0,-2$ with multiplicities $1,3,2,6$. Thus $t>-1/8$ suffices. The [positive examples](../data/phase341/metrics.csv) at $t=-1/16,0,1/8$ give relative residues **2, 1, 1/2** respectively. If the mass term must also be edge-local, use $(6I-A)/8$ throughout that comparison. It has the same kernel and balanced mass eigenvalue.

[proved] Even fixing the entire neutral kinetic operator permits $I+uu^T$ and halves the residue if dense terms are allowed. Conversely a symmetric difference annihilating the entire neutral space must be proportional to $uu^T$, which has nonedge entries. Full neutral calibration plus edge locality therefore fixes K here. The table gives a second sufficient condition using the measured diagonal. These are restrictions on vector kinetics. Nonlinear mixed sources need not stay in the balanced subspace.

[interpretation] A local impulse at one site would probe the missing calibration. For example its kinetic cost for prescribed velocity samples $K_{ii}=1+2t$. The catalogue alone does not say that such an impulse is preparable or what it costs.

## D. Can a zero-degree motion charge the exterior?

[proved] For the degree-only choice of [161](phase161-results.md), integrated Gauss law gives zero total flux for degree zero on a regular one-ended slice without other sources. For the orientation choice of [321](phase321-results.md), take the common factor alone, unit topological coefficient, trivial bundle and zero spatial gauge potential initially. Then $Q/e=I_3+B_{\rm common}$. A compact smooth meridian $(\cos F,\sin F\cos\phi,\sin F\sin\phi,0)$ with spatially uniform phase has degree zero. Nonzero covariant angular velocity gives momentum proportional to $f^2\int\sin^2F\,D_t\phi\,d^3x$. One can prescribe that momentum and solve Gauss law for the longitudinal electric field. Static zero-momentum readings cannot distinguish the two prescriptions.

[proved] A single nonzero rotation generator cannot commute with every vacuum-preserving target rotation, since its axis would be a fixed vector of SO(3). Also factor inversion preserves this angular momentum while reversing degree. Either imposing that full commuting symmetry or making inversion alone reverse the electric charge excludes this version of orientation gauging. Requiring the flux rule of B on moving states excludes it directly. This comparison varies the symmetry and the dynamical charge postulate explicitly. It makes no quantum charge assignment.

## E. Is multiplication order observable?

[proved] At one point set $X_1=i$ and every other quaternion to unity. Take spatial right increments $i,j,k$ on factors 1, 0, 2 respectively. For the product $\prod_a X_a^{S_{ia}}$ the site-mean oriented volume density in units of $1/(2\pi^2)$ is $-1/3$ in forward order. Signed relabellings cancel the sign changes in the exponents and permute the word up to site permutation. Among the 48 [transformed words](../data/phase341/ordering.csv), 24 give each sign of $1/3$. Thus a fixed forward word adds local structure.

[proved] Inverting all factors gives the inverse of the reversed word. Averaging the currents of each word and its reverse makes the current odd under this inversion. For independently rotated, concentric radial hedgehogs, spatial inversion implements factor inversion. The spatial volume element also reverses sign, so the resulting charge density is even and the electric dipole vanishes exactly. This qualifies the [334 turn test](phase334-results.md). Displaced centres need separate treatment.

## F. Which target rotations are physical?

[proved] Let $\Omega$ be the normalised volume form of the unit three-sphere. Two local conserved site currents are

$$
J_i^{+}=\sum_a S_{ia}X_a^*\Omega,\qquad
J_i^{\times}=\left\langle\left(\prod_{a\ {\rm in\ order}}X_a^{S_{ia}}\right)^*\Omega\right\rangle .
$$

Average over the graph orbit of the word and its reversals **before** computing field energy. Both forms are closed by pullback, have periods $B_i$, agree for any isolated factor, respect simultaneous rotations and reverse under simultaneous inversion. So does every mixture $(1-w)J^++wJ^\times$ for $0\le w\le1$. This classical comparison assumes a trivial gauge bundle.

[proved] If each factor admits its **own** unbroken SO(3) with the other factors and vectors held fixed, the energy derivative at an identity secondary would be an invariant linear functional on a vector triplet. It must vanish, even for an inhomogeneous primary. Stronger still, independent bulk SO(4) rotations with the vacuum a boundary choice act transitively. In the class of pullbacks of invariant target three-forms, the independent SO(3) stabilisers admit neither one- nor two-forms on each triplet. Only individual volumes remain and the site periods fix their coefficients to the additive choice. The weaker zero-drive argument needs no transitivity.

[proved] For a compact unit-degree map U take $X_a=U^{h_a}$. Every site word is unity and both currents vanish since the exponents are zero or signed units and $Sh=0$. Replacing $U(x)$ by $U(x/R)$ scales the three-dimensional quadratic gradient energy by R. Thus these inputs alone give no minimum radius in this sector. A cost for hidden winding or a minimum information area would require extra physics. This sequence establishes no dynamical unwinding path.

## G. A separating experiment on the same primary

[proved] Use the flat [282 primary](phase282-results.md) of 337. Set $c=\operatorname{sign}(S^TS_1)$ so $Sc=4S_1$. Keep angle F on factor 1, zero on factor 0 and signed angles $c_a H$ on the other nine. All words commute on this radial family. With $q(T)=1-(T-\sin T\cos T)/\pi$, the enclosed site charges are $S_{i1}Q_w$ where

$$
Q_w=(1-w)[q(F)+3(q(H)-1)]+wq(F+3H).
$$

The subtraction uses the zero-angle centre of a degree-zero secondary. The common source vanishes for all w. The drive comes from the massive sector. For $H=b\chi$ with $\chi=[1-((r-0.4)/0.2)^2]^3$ on $[0.2,0.6]$ and zero outside, the first energy variation at zero is

$$
E'_w(0)=\frac{6w}{8\pi}\int \frac{[q(F)+h_{\rm scr}]q'(F)\chi}{r^2}\,dr .
$$

Here $h_{\rm scr}$ is the primary screening variable. Its stationary variation drops out at first order. The secondary gradient cost starts at second order and $q'(0)=0$.

[interpretation] The [numerical check](../data/phase341/induction.csv) holds the screening variable fixed for the finite step. Both outer radii 40 and 80 give the following rounded model energies. Centred differences at step $10^{-6}$ agree with the integral within $10^{-9}$.

| Product weight | Initial slope | Energy change at b = 0.001 |
|---:|---:|---:|
| 0 | 0 | +0.000000904 |
| 0.5 | −0.04461259 | −0.000043699 |
| 1 | −0.08922519 | −0.000088244 |

[interpretation] This isolates the onset of induction. Zero slope leaves open finite-amplitude branches. The negative slope survives word averaging on this family. It establishes neither time evolution nor the full off-axis minimum of the averaged theory. The transfer test of [340](phase340-results.md) starts on an already combined background and cannot independently select w.

## H. Decision

[interpretation] Stop before a three-way flux, pole and pair comparison. Even holding the current fixed leaves different common residues. Even holding the vector action fixed leaves different initial forces. The winding criterion resolves one ambiguity only. No value of the fine-structure constant has been selected.

[conjecture] The priority is to identify a parent operation that compares the target frames of two factors. Can one rotate a secondary frame alone without changing any primitive local reading when both factors are present? If yes as an exact symmetry, retire linear induction from zero for singlet vectors. If a relative frame is measurable, derive its comparison law and the mixed current coefficient from that reading. Simultaneous symmetry alone permits the whole interval of w. Separately derive a local vector cost or the complete neutral operator with a locality rule before resuming the coupling calculation.

Run **python -B scripts/phase341.py** from the repository root with the existing phase dependencies including SymPy. The script enumerates the graph, checks the integer and kinetic identities, tests the local ordering witness and recomputes the radial controls.
