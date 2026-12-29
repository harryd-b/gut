# Phase 320 | Independent geometric quantum numbers

[Plan](phase320-plan.md) · [Code](../scripts/phase320.py) · [Data](../data/phase320/) · [Prior obstruction](phase319-results.md)

**[interpretation] The earlier geometry adds independent histories, but a history is not a second local particle charge.** We found a conditional neutral bound configuration after promoting two redundant factors to two physical fields. A different, exploratory charge rule uses the original rotor. Neither follows uniquely from the original geometry.

![Rotation sign under the first-factor convention and separation energy for the two-field extension](../data/phase320/partners.png)

## A. Reconstruct the spaces before identifying them

[interpretation] The [103 closure](phase103-JOIN3c-census-closed.md) limits the original route from modular translations to bulk dynamics. The [106 dictionary](phase106-synthesis-dictionary.md), [107 bridge](phase107-KNOTQ-round2-bridge-definition.md) and [127 audit](phase127-invariants.md) distinguish the unit tangent bundle $X=T^1\Sigma_g$ of a closed oriented hyperbolic surface, marked axes and the boundary current algebra. An intersection number, a contact insertion and a defect charge are different data. Their physical conversion is conditional.

The [120 filling test](phase120-EXOTIC-boundary-states.md) gives identical ordinary monopole Floer readings on its homotopy-ball candidates with the specified boundary. The [122 cost](phase122-X-excitations.md) has no positive smooth stationary minimum under its conformal test. Neither constructs an electron state from a smooth filling. The [167 folds](phase167-derivation.md) are folds of a map in a fixed degree sector. They do not prove a folded metric or an exotic smooth structure. The [318 metric](phase318-results.md) has a regular centre, one end and global real time.

For the later [161](phase161-equations.md) field the actual configuration is a based map from compactified space $S^3$ to $SU(2)\simeq S^3$. For comparison place that field on X as an explicit additional assumption. The ordinary history cylinder is $M^3\times\mathbb R$. Closing a path of fields uses a parameter circle. No identification of this cylinder with an exotic four-manifold, or of modular time with a compact direction, is warranted.

## B. States and closed histories

[established (others')] For a connected closed oriented three-manifold M and based maps into $S^3$, components are classified by degree $B\in H^3(M;\mathbb Z)=\mathbb Z$. Pointwise multiplication identifies the components as spaces. By [Auckly and Speight, Proposition 14](https://arxiv.org/abs/hep-th/0411010), the fundamental group fits into a split sequence with kernel $\pi_4(S^3)=\mathbb Z_2$ and quotient $H^2(M;\mathbb Z)$. A spin structure gives a splitting.

[proved] For the flat compactification this leaves just the local two-valued loop class. For X the standard circle-bundle presentation has central fibre t with product of base commutators equal to $t^{2-2g}$ up to orientation. Abelianising kills the commutators. Poincaré duality then gives

$$\pi_1(\mathrm{Map}_*(X,S^3))\simeq \mathbb Z_2\oplus\mathbb Z^{2g}\oplus\mathbb Z_{2g-2}.$$

At genus two this is four independent integers and two binary entries. The fibre torsion and the local rotation kernel have different origins even when both have order two. [Checks](../data/phase320/histories.csv) cover genera 2 through 8. This does not classify inequivalent smooth fillings.

## C. Is there a temporal winding?

[proved] On any real time interval a continuous evolution of a fixed-boundary map preserves B by homotopy. A closed history at any B may concatenate an independent loop supported in a vacuum ball. Its local label is binary. A loop transporting a small texture around a spatial cycle instead projects to the homology class swept by a regular preimage, counted with degree. The fibre projection for B copies is B modulo $2g-2$. Changing a history need not change its endpoints.

[established (others')] A rigid local $2\pi$ spatial turn of a texture supported in a ball represents B modulo two in the local kernel, using [the rotation result](https://arxiv.org/abs/hep-th/0210310) and extension by the vacuum. This is a particular loop, not an arbitrary time history. The [195](phase195-results.md) odd Finkelstein–Rubinstein quantisation assigns a minus sign to the nontrivial local loop. This is an allowed quantisation choice.

[interpretation] A neutral degree-zero state can be taken through a nontrivial history. Its rigid full rotation is still trivial by this rule. A phase accumulated by transporting it around a handle cannot by itself change the local rotation test. There is no second intrinsic integer temporal winding in this construction. The topology permits paths. No dynamical modular generator has been shown to execute all of them.

## D. Can a neutral object acquire the half-spin sign?

[proved] Write the quaternion as $U=LR^{-1}$ with based $L,R\in SU(2)$. The simultaneous right multiplication $(L,R)\mapsto(LH,RH)$ leaves U unchanged. The pair $(B_1,B_2)$ then shifts by $(k,k)$ for any degree k. The representative $(U,1)$ always exists. Only $B_1-B_2$ survives on components. A local rotation character $(-1)^{pB_1+qB_2}$ descends only if $p=q\bmod2$. Thus $(1,1)$ in the redundant representation is the vacuum sector and cannot give a neutral odd turn. This lift concerns the target quaternion, not two proven spacetime chiralities.

[conjecture] Retain L and R as independent physical maps instead. This changes the target to a product. Choose the massless source proportional to $J_1-J_2$ and the odd rotation sign on the first factor only. Then $(1,1)$ is a neutral odd-turn configuration and $(1,0)$ is a charged odd-turn partner. The second single core $(0,1)$ has the opposite charge and **even** sign. The sign choice is extra quantum data. No spin doublet, exchange dynamics or neutrino identification is implied.

## E. Charge assignments and harmonic participation

[proved] For independent maps a primitive additive integer charge is $aB_1+bB_2$ with coprime coefficients. Its neutral kernel is generated by $(b,-a)$. A neutral odd turn exists exactly when $pb-qa$ is odd. In that case adding the kernel generator switches parity at **every** fixed electric charge. Both signs are permitted, not selected. The [enumeration](../data/phase320/characters.csv) covers primitive pairs through magnitude four up to common sign and all four parity characters. The criterion holds without a cutoff.

[proved] With orthonormal source mixing, the massless row $(1,-t)/\sqrt{1+t^2}$ gives continuously varying projections in the classical noncompact model. At $t=1/2$ the two magnitudes have ratio two. Calling their difference or sum a multiple of e requires choosing a reference. A compact charge lattice would additionally constrain allowed directions. No condition here selects thirds. The [mixing controls](../data/phase320/mix.csv) keep the total vertex norm fixed.

## F. Discrete transformations and chirality

[proved] Inverting both target maps reverses both degrees and both vector sources. Reversing the vector fields with them preserves the quadratic action and interaction, and leaves rotation parity unchanged. Interchange of maps reverses the difference and preserves the sum, but exchanges the two parity choices. Exact interchange symmetry of a single quantisation requires $p=q$. That forbids an odd neutral state on the diagonal. A simultaneous spatial reflection reverses oriented degree for scalar maps. These operations do not produce a left-handed spacetime current or exclude a right-handed partner.

[interpretation] The model has a classical charge-reversal operation. Identifying target labels with Lorentz chirality would require transformation laws and a chiral interaction. An independent sign under a full turn alone supplies neither.

## G. Does the proposed neutral configuration persist?

[conjecture] Use the flat [282](phase282-results.md) action with two equal-stiffness maps, massless vector A, unit-mass vector V and source term

$$-\frac{1}{\sqrt2}A_\mu(J_1^\mu-J_2^\mu)-\frac{1}{\sqrt2}V_\mu(J_1^\mu+J_2^\mu).$$

Here J is the normalised degree current. Use the same $4\pi f=m=1$ convention and unit total vertex norm. These are choices. On the diagonal, removing V leaves zero difference source and a positive gradient energy proportional to size. Shrinking lowers energy. Thus opposite massless charges alone do not stabilise the coincident pair.

[proved] With V present, equal profiles cancel A pointwise and give twice the single-map energy with purely massive source. Exchange symmetry makes the antisymmetric first variation vanish. A single active map with the other at vacuum solves the equal-share equations because the dormant current starts cubically. The neutral radial Hessian separates into sum and difference channels. The local second variations coincide. The sum uses the Yukawa kernel on the linear density variation and the difference uses Coulomb. Their Fourier difference $1/k^2-1/(k^2+1)$ is positive. Consequently the sum-channel lower screen also bounds the difference channel. The dormant vacuum at a charged single has nonnegative gradient quadratic form.

[interpretation] Two domains, outer radii 40 and 80, reproduce the [static roots](../data/phase320/partners.csv). Values use the massive pole as mass unit. These classical energies exclude rotational quantisation corrections.

| Degrees | Massless source | Massive source | Mass | Half-winding radius | Fine radial lower estimate |
|---|---:|---:|---:|---:|---:|
| (1,0) | 0.707107 | 0.707107 | 0.171658 | 0.358545 | 1.00458 |
| (1,1) | 0 | 1.414214 | 0.312180 | 0.352096 | 0.30043 |

The neutral mass is **9.069% below** the two separated, individually relaxed single cores of degrees (1,0) and (0,1). Those two cores are not a particle and its antiparticle under simultaneous inversion. Their total degree pair is conserved. This comparison tests one breakup channel.

[proved] Rigidly separate the equal neutral profiles by d. Let $F(k)=\int\mathrm{sinc}(kr)\,dQ(r)$ be the unit source transform with $\mathrm{sinc}(z)=\sin(z)/z$. Eliminating both vector fields and averaging the translation phase leaves

$$E(d)-E(0)=\frac{1}{8\pi}\frac2\pi\int_0^\infty \frac{|F(k)|^2}{1+k^2}[1-\mathrm{sinc}(kd)]\,dk.$$

This is strictly positive at every nonzero displacement for a unit source. Its second derivative at zero is the single-profile screened integral divided by $24\pi$. The [numerical transform](../data/phase320/separation.csv) gives 0.021988 and agrees with the direct integral within $10^{-6}$ across both domains and cutoffs. The frozen limit exceeds the relaxed threshold because the isolated shapes can readjust. No proof covers general coupled nonspherical deformations, radiation or a quantum ground state. Relative target orientations can also be flat directions.

## H. Compare with particles only after classification

[interpretation] The conditional neutral configuration is 1.819 times as heavy as its charged single. It is not a light neutrino partner. Its binding demonstrates that charge cancellation and finite energy can coexist. It cannot be combined with the following separate rotor exercise as if they were one theory.

**[fitted] Exploratory alternative using the existing orientation.** The [195 rotor](phase195-results.md) has a space and a target index. Motivated by the [Skyrme current construction](https://arxiv.org/abs/1205.1414), test an additive charge $Q/e=I_3+\beta B$ for a putative target doublet $I_3=\pm1/2$. This changes which current couples to the probe. [197](phase197-results.md) shows that the original vertex measures only degree. No identification with weak isospin has been derived.

[proved] Using the [319 benchmark](phase319-results.md), the quark doublet centre requires $\beta B_q=1/6$ and the lepton centre requires $\beta B_\ell=-1/2$. Hence $B_\ell=-3B_q$. Requiring odd degree for the rotation sign allows every odd $B_q$ with an adjusted coefficient. The smallest positive choice gives

| Fitted assignment | B | Upper Q/e | Lower Q/e |
|---|---:|---:|---:|
| Quark doublet | +1 | +2/3 | −1/3 |
| Lepton doublet | −3 | 0 | −1 |

This is the familiar left-doublet charge pattern expressed with $B=3(\mathcal B-L)$, where $\mathcal B$ means conventional baryon number and L lepton number. It is algebraically imposed by the two observed centres. It predicts neither their values nor colour. [Other assignments](../data/phase320/doublets.csv) show nonuniqueness. The minimal lepton assignment encounters two negative twist directions per axis in the old spherical magnitude-three model. Changing the current changes the dynamics, so that instability must be retested before excluding the modified model.

[interpretation] No construction here derives the entire elementary spectrum. The original one-map dictionary still fails. The two-map example needs extra matter and a quantisation choice. The rotor fit lacks a derived electromagnetic current, weak chirality, colour, masses and generation selection. The most direct next test is to derive the allowed gauged orientation current and degree contribution together, including global charge quantisation, and determine whether any rule fixes their ratio before using particle data.

Run `python -B scripts/phase320.py` from the repository root with NumPy, SciPy and Matplotlib. The code imports the earlier static solver and does not change previous phases.
