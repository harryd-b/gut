# What survives through Phase 340?

**Adversarial review of the geometry-first programme · 29 December 2026**

[Evidence by research family](evidence-map.md) · [Phase inventory](coverage.csv) · [29 checks](checks.csv) · [Audit code](../../scripts/review_through340.py)

## Decision

[interpretation] **Cancel the proposed Phase 341 clock comparison in its present form.** The best-supported active result is a static neutral resonance in a specified classical model. The deepest unresolved question is why the proposed geometry should select that model, including its physical clock, charge carrier and vector kinetic term. Another clock comparison cannot settle those choices.

[interpretation] There are three viable products of this work, with different standards of evidence.

| Product | Defensible claim today | Limiting condition |
|---|---|---|
| Mathematics | The archive contains stand-alone constructions, explicit obstructions and papers that can be assessed independently. | The original constructive join failed its registered test. Obtain subject-expert checks of individual theorems and priority. |
| Conditional field theory | One degree-carrying factor in the neutral product action can lower the static energy by polarising nine zero-degree factors. The response survives important variations. | No full stability result, formation law, identified particle or unique choice of action. |
| Fundamental physics | Several proposed identifications admit explicit counterexamples. Those counterexamples constrain future theories. | No verified derivation of the observed particle spectrum, a universal physical time, electromagnetism or the value of the fine-structure constant. |

[interpretation] The programme has repeatedly solved a forward problem, calculating consequences of a supplied structure, then treated the result as progress on the inverse problem of selecting the structure itself. The distinction determines which results can be combined.

## 1. Scope and provenance

[interpretation] The review freezes commit `debda45073ada0f60d9f5e6f383c0da5651d6e1c`. I indexed all 3,118 tracked paths, including 669 numbered phase Markdown files covering 323 phase numbers. I reviewed the programme maps, ledgers, consolidation records, selected referee findings, phase conclusions and key derivations and scripts. I separately read the fifteen saved reports for 220–234. No standalone Phase 1 or 2 report was located. Only a plan survives for 219 in this checkout, with a related later calculation in [283](../../phases/phase283-results.md). The [map](evidence-map.md) distinguishes those gaps from actual negative results.

[interpretation] This is a retrospective, single-assistant review with targeted independent algebra and table checks. The code reads frozen Git objects without importing any phase solver. It does not rerun every simulation, reprove the topology papers, establish scientific novelty or independently certify all external data. An inventory entry means a record exists. It is not a pass. Numerical statements and source assessments below carry the interpretation tag unless an explicit argument is given.

[interpretation] The [README](../../README.md) closes the **original** programme at 103. The [successor status](../../status/STATUS-2026-07-26-consolidation-phases104-115.md) explicitly identifies the referees then used as AI agents. Interpret “refereed” in those records accordingly. Independent code paths and separate contexts are useful controls. They do not constitute human peer review. The later branches do not retroactively revoke the Phase 103 decision.

## 2. The programme changed its premises

[interpretation] Treat the following as a dependency audit. A result crosses a row boundary only if the relevant observable, normalisation and dynamics are preserved by an exhibited map.

| Transition | New input | What would have to be shown to carry the old claim forward |
|---|---|---|
| Exotic four-geometry to the three-manifold and modular programme | A foliation, protected sector and observable algebra | Why those data follow from the proposed geometry and survive passage to physical time |
| Closed constructive search to the defect dictionary, 103–119 | A chosen net, admissible operations, defects and framing | Why the successor repairs the failed join while preserving its original requirements |
| Defect dictionary to spatial winding, 120–161 | A new target space and Lorentzian action with independently coupled vector | A map from algebraic charge to physical current, energy and dynamics |
| Degree-only action to minimally gauged graph, 219–235 | A different charged carrier and gauge prescription | Show the same excitations exist and carry the same charge before transferring a stability result |
| Count model to Hamiltonian and two-vector theories, 255–296 | Coherences, dynamical rules, a kinetic metric and a massless share | Establish those choices from the earlier counts, including the absolute residue |
| Site patterns to smooth product, 329–333 | Eleven independent quaternion factors, positive product stiffness and an ordered readout | Explain why this completion is selected over the alternatives in 330–332 |
| Static core to modular models, 338–340 | Clifford state, then canonical Gaussian fluctuations, then a vacuum defined by an asymptotic Hamiltonian | Establish a common preparation and measurement map. These are three distinct constructions. |

[interpretation] For example, the index-three lattice in the [dictionary ledger](../../planning/PREDICTIONS-LEDGER-2026-07-26-dictionary-era.md) is a statement inside the three-fermion net. Phase 330 permits an isolated twelfth and 331 permits a sixth under a different restriction. Neither observation overturns the lattice arithmetic. Together they defeat the inference that all admissible geometric models force one third. The same issue affects spin, binding, irreducibility and charge conservation.

## 3. The strongest active result

[interpretation] The relevant comparison is deliberately narrow. Use the same flat product stiffness, sign matrix, forward readout, primary winding sector and unit massive field coupling. Keep the primary profile fixed in one control.

| Configuration | Normalised mass | Evidence |
|---|---:|---|
| Isolated primary, secondary angles zero | 0.15608976 | [335](../../data/phase335/separation.csv) |
| Fixed isolated primary with secondary fields free | 0.14707443 | [337](../../data/phase337/relaxation.csv) |
| All permitted profiles free, independent spatial basis | 0.14287840 | [337](../../data/phase337/relaxation.csv) |
| Aligned two-profile boundary-value solution | 0.14287829 | [333](../../data/phase333/cores.csv) |
| Ten original shapes held fixed infinitely far apart | 0.17996478 | [335](../../data/phase335/separation.csv) |

[interpretation] **About 68.2% of the total energy improvement is already available with the primary held fixed.** This is the strongest control against attributing the result solely to reshaping the primary. It is a path-dependent decomposition, not an invariant partition of energy. The 8.46% drop and 9.25% excess use different denominators for the same difference. The last row forces nine profiles to survive even though they have no winding. Its excess of 0.037086 is not a physical breakup threshold.

[proved] The aligned branch explains why secondary response occurs. With the balanced sign matrix S and $G=S^TS/12$, the inactive angular equations at zero secondary amplitude contain $G_{j1}q'(F)(q(F)+h)/r^2$. The archived signs give $|G_{j1}|=1/3$ for all nine. Wherever the common factor multiplying these coefficients is nonzero, a smooth variation with opposite sign supported there decreases energy to first order. The product gradient cost of a new secondary begins at second order. Thus the original one-factor configuration cannot be a stationary solution of this enlarged action. This conclusion requires the coupling already present in the variation.

[interpretation] The count of nine follows from the ten balanced columns and their overlaps. “Nine new fields predicted” is too strong. The 337 Gaussian basis first missed the outer profile by 12.35% despite a close mass. Adding a regular function with the earlier asymptotic power reduced the relative vector error to 0.0265%. That is a valuable reconstruction check. The exponent was supplied. The re-use of the same model, operator routines and boundary data prevents treating all these phases as independent confirmations.

[interpretation] The tests of [relative rotations](../../phases/phase334-results.md), [translations](../../phases/phase335-results.md), [one finite path](../../phases/phase336-results.md) and [axisymmetric minimisation](../../phases/phase337-results.md) leave nonaxisymmetric modes, correlated changes in shape and orientation, competing topological sectors and unrestricted dynamics open. The 336 turn control and the lower envelope of discrete minima do not establish a continuous dynamical path. A disappearing field has no measurable centre. The 337 held projection is a different constraint. The [340 impulse](../../data/phase340/kicks.csv) starts around the combined equilibrium.

## 4. A stronger objection to hidden winding as a particle label

[proved] **In the flat product model, minimum energy understood as an infimum cannot distinguish integer sectors differing only by a kernel winding, on the class of smooth maps equal to the vacuum off compact sets.** This extends the pure hidden example of [333](../../phases/phase333-results.md).

Let $n\in\ker_{\mathbb Z} S$ for the full sign matrix including the common column. For a configuration of degree vector m, choose a ball disjoint from its support. In the ball insert $X_a=U_R^{n_a}$ for a smooth unit-degree map equal to the identity near the boundary. All site products are identically one in the ball, for any order. The common angle stays zero because $n_0=0$. Thus both current prescriptions and all original vector sources are unchanged pointwise everywhere. The existing vector fields can be kept even if their tails enter the ball. Product gradient energy increases by $C_n R$ because three-dimensional volume scales as $R^3$ and two derivatives as $R^{-2}$.

Taking $R\to0$ gives $I(m+n)\le I(m)$ for sector infima. Inserting the opposite winding starting from $m+n$ proves the reverse inequality. The proof uses disjoint supports, the stated gradient action and no dynamical gravity. It does not assert an attained minimum, a continuous decay path, equality for every completion of the configuration space or absence of metastability.

[interpretation] This matters even if every local stability computation is correct. The four hidden integers cannot on their own guarantee separate positive mass splittings in this class. A microscopic cutoff or higher-gradient term may change the result, but its coefficient and necessity would need a source. [324](../../phases/phase324-results.md) varies a current across theories. The argument here keeps one action fixed. It does not remove a lower bound tied to the visible charged sector.

## 5. Why the programme still has no prediction of α

[interpretation] The decisive question is whether two admissible theories can agree on the proposed input data and disagree on the electric interaction. The archive supplies several such pairs. These examples apply to their stated inputs. They do not prove that no future microscopic theory could determine the constant.

[proved] In rationalised units for one massless vector with kinetic coefficient $Z>0$ and source vertex g, the static interaction coefficient is $g^2/(4\pi Z)$. Indeed Gauss' law gives $4\pi r^2 Z E_r=g$ for a unit source. Coupling the second unit source contributes the second g. Rescaling the field changes both g and Z but leaves this combination invariant. Changing Z at fixed calibrated source changes the physics.

[proved] The nonuniqueness survives even a control that fixes the sum of pole weights. In [309](../../phases/phase309-results.md), set $K^{-1}_{11}=K^{-1}_{22}=1$, $K^{-1}_{12}=K^{-1}_{21}=u$, $M=\operatorname{diag}(0,1)$, $q=e_1$ and $|u|<1$. Inverting the two by two matrix gives
$$
q^T(xK+M)^{-1}q=\frac{1-u^2}{x}+\frac{u^2}{x+1}.
$$
At $u=0$ and $u=1/2$ the residues at zero are 1 and 3/4, with the same unit source, high-momentum sum and underlying mass eigenvalues. The measurable response changes under this variation. The archive must supply an independent reason to forbid it before these inputs can predict the residue.

[interpretation] In the latest neutral aligned branch the twelve site currents cancel in the mean, so changing the photon coupling leaves that background untouched. Observing the neutral mass, its stationary lapse and its aligned profiles cannot close the ambiguity. Nonaligned dipole response can distinguish some current prescriptions but depends on product order. Phase 314 gives a direct check on eleven far-force coefficients. The maximum difference from the supplied share is $2.06\times10^{-11}$. That is evidence of input recovery.

| Proposed shortcut | Existing discriminator | Decision |
|---|---|---|
| One light crossing | [246](../../phases/phase246-results.md), [247](../../phases/phase247-results.md), [276](../../phases/phase276-results.md) | $E r/(\hbar c)=\alpha$ identifies what to measure for a Coulomb potential. Its coefficient is already in E. A clock conversion cancels. |
| Planck area or information maintenance | [217](../../phases/phase217-results.md), [242](../../phases/phase242-results.md), [243](../../phases/phase243-results.md) | The charged horizon entropy difference tends to $2\pi a$ nats where $a=Q^2/(4\pi)$ in the conventions of 242. The charge is supplied. No fixed count of erased bits or irreversible reset follows. |
| One Planck tick per Planck length | [242](../../phases/phase242-results.md) and the phase identity | Splitting a known phase into $N=r/\ell_P$ steps of $\alpha/N$ is a partition of the input. It cannot determine either microscopic discreteness or the numerator. |
| Prime channels or 137 | [132](../../phases/phase132-results.md), [133](../../phases/phase133-results.md), [312](../../phases/phase312-results.md) | Simplicity of a cyclic group and absence of a symmetry-compatible grouping are different properties. Four-channel counterexamples defeat necessity. Even a prime requirement would not select the prime or a continuous correction. |
| Count shared records | [255](../../phases/phase255-results.md)–[263](../../phases/phase263-results.md) | The same count distribution can lack a ground-energy splitting. Fix an energy and a quantum state preparation independently. |
| Derive the photon from temporal twisting | [314 review](../../phases/phase314-review.md), [315](../../phases/phase315-results.md)–[317](../../phases/phase317-results.md) | Dragging, matrix transport and a sign seen by a directional probe did not deliver the full electromagnetic response. |
| Add all field harmonics | Portable 232–233, [268](../../phases/phase268-results.md), [283](../../phases/phase283-results.md), [329](../../phases/phase329-results.md)–[337](../../phases/phase337-results.md) | Extra modes can change dispersion and lower energy. Multiplicity alone leaves their kinetic weights and overlap with a unit charge open. |

[interpretation] My suggestion to return directly to Planck area was a repeat. Reopen that route only if a microscopic rule assigns an independently calculable state count or action to a specified unit winding and fixes how it enters the same propagating field. A cutoff chosen to match the desired residue, electron size or target winding energy is a fit.

## 6. Modular time, relativity and the equivalence claim

[interpretation] The proposed two-clock test is not an exact duplicate in every detail. Identical proper devices in a single fixed background would control changes of composition better than comparing two different solutions. Its core inference has already been tested. Phase 184 explicitly used localised disjoint probes, 185 measured arrivals, 186 compared independent and restricted observers, 247 distinguished exchange and propagation, 249 tested causality, 297 compared paths, and 338–340 tested physical calibration. Without an independently selected algebra, preparation and propagation rule, another implementation cannot identify which input is doing the work.

[proved] A positive multiplier on a Hamiltonian leaves the ground eigenspace unchanged. Choose the same ground state and observable restriction. All reduced states and their modular generators remain identical, while physical energy differences scale with the multiplier. This defeats determination of an **absolute** rate from those data. It does not by itself defeat every relative-clock construction.

[interpretation] The stronger objections concern relative rates. [338](../../phases/phase338-results.md) exhibits identical site generators with different energies, including an off-equilibrium comparison state. [339](../../phases/phase339-results.md) shows that a selected autocorrelation can agree perfectly after rescaling while an impulse gain differs by 81%. Full canonical closure under a Gaussian modular generator forces the restriction to factorise under the assumptions there. [340](../../phases/phase340-results.md) computes a vacuum from dynamics already parameterised by asymptotic time. At gravity 0.10 the hidden gap grows by 6.72% while the point lapse is 0.696. None supplies the missing identification of physical time.

[proved] For the one-packet definitions in 340, $\nu=\sqrt{XY}$ and $m_K=\nu/(\epsilon X)$, hence $\epsilon m_K=\sqrt{Y/X}$. The apparent inverse dependence at fixed covariance ratio is an identity of the definitions. It is not evidence that a common microscopic mechanism has been found. The same issue arises for the impulse coefficient $1/\langle L\rangle$ because the lapse is already inside the kinetic measure.

[proved] In the stress calculation let $T=-G+E+3B$ be the integrated spatial trace. The recorded boost and weak-field weights are $M+T/3$ and $M+T$. Subtraction gives exactly $2T/3$. With the archived residual $1.51\times10^{-10}$ the difference must be about $1.01\times10^{-10}$. Nine matching decimals are one stress-balance check under the assumed boost and metric laws.

[interpretation] This is a useful check of a computed equilibrium. My earlier emphasis on the matching decimals overstated its independence. The record does not derive universal free fall from modular theory. A uniform lapse multiplier is a time-coordinate control. The finite packet comparison also changes intrinsic structure. Neither establishes that gravity is an information-access effect.

## 7. Particle and measurement claims

| Claim | Adversarial judgement |
|---|---|
| The winding describes the electron | [interpretation] Reject the literal static version. [188](../../phases/phase188-results.md) gives 2.78854 fm after charge and mass calibration. Under its atomic assumptions the extra 2S–2P contribution is 1.520 MHz versus a generous 0.136 MHz allowance. [195](../../phases/phase195-results.md) also finds a 27.3% low rotor magnetic factor. [317](../../phases/phase317-results.md) confirms the size problem. These are archived model comparisons, not a new experimental fit. |
| A quantum current could rescue it | [conjecture] Possible only with an explicit quantum state, current and detector matrix elements that predict what replaces the classical slope while retaining the other successful responses. Relabelling the radius does not do that. |
| All particles are harmonics of one resonance | [interpretation] [319](../../phases/phase319-results.md) is a direct negative spectrum test. A set of components in one classical solution supplies no list of independently observable masses, spins, statistics or decay channels. |
| Hidden energy is dark matter | [interpretation] The explicitly invisible textures in [333](../../phases/phase333-results.md) shrink at arbitrarily low cost in the flat theory. Longevity, abundance, production and gravitational clustering are unestablished. |
| A spacetime pilot wave supplies quantum guidance | [interpretation] The scattering and momentum results in 190–194 and 298–304 are real conditional dynamics. [301](../../phases/phase301-results.md) retains independent initial momentum. Tracking a core by a projected state does not establish a unique guidance law or a Born distribution. |
| Temporal warping explains Bell correlations or gravity collapses the state | [interpretation] [297](../../phases/phase297-results.md) supplies coherent alternatives, interactions, measurement operators and the Born rule. Local clock changes alone cannot turn a product preparation into that model. A reference modular flow is unitary. A detector model predicting one realised outcome, probabilities and no signalling is still missing. No objective collapse law was demonstrated. |
| The geometry selects the physical universe | [interpretation] Retain the conditional mathematical obstructions, the registered failure of the original join and the later selection tests. Changing the object under study from a manifold to a graph to a product of target spheres does not establish equivalence between them. |

## 8. Prior commitments and external evidence

[interpretation] The [first ledger](../../planning/PREDICTIONS-LEDGER-2026-07-17.md) and [successor ledger](../../planning/PREDICTIONS-LEDGER-2026-07-26-dictionary-era.md) must be read with their amendments. The same label can change meaning across ledgers. In particular A1 in the sky register refers to dark energy, and the interference symbol in B1 is not the electromagnetic fine-structure constant.

* [interpretation] Retain the original registered constructive rejection at 103 and the [CAS-1 verdict](../REPORTS-phase116-CAS1-referee-2026-07-26.md). The latter confirms the failure as registered. A new interpretation must name the changed premise.
* [interpretation] The successor ledger distinguishes theorem-level claims within the adopted arena, charge conventions, a simplicity clause, mass-ordering conjectures, predicted absences and inherited sky tests. Keep each conditional on its original hypothesis. A later classical model cannot silently promote a convention from that ledger to a prediction.
* [established (others')] [Caltech's Euclid release timeline](https://euclid.caltech.edu/page/data-release-timeline) distinguishes DR1 Foundation on 12 November 2026 from DR1 Complete scheduled for 16 June 2027. [Berkeley Lab's three-year DESI announcement](https://newscenter.lbl.gov/2025/03/19/new-desi-results-strengthen-hints-that-dark-energy-may-evolve/) reports preferences of 2.8–4.2 standard deviations across combinations.
* [interpretation] Those cited results do not meet the ledger's robust five-sigma rejection condition for the constant dark-energy commitment. The old single late-2026 date is not a result. The successor remains conditional. I did not establish current verdicts for every external commitment, including JUNO interference, dark matter at all epochs, wave propagation or horizon temperatures. Leave them unscored. Even an observationally successful shared null would not uniquely validate this programme.

## 9. Stop repeating experiments

[interpretation] Use this table before opening a new phase. A different mesh, field label or plot may improve accuracy without creating a new physical discriminator.

| Proposed repeat | Precedent | What would actually change the decision |
|---|---|---|
| Two local modular clocks and a transmitted pulse | 170–171, 183–187, 245–252, 297, 338–340 | A specified physical preparation and propagation rule fixed independently of the metric result, with a competing theory predicting a different observable |
| Horizon area, entropy per charge or energy to maintain a relationship | 209–218, 242–244, 255–263 | Derive the energy scale and state measure independently of the charged solution used to evaluate them |
| Winding as electric flux, a new loop curl or a temporal connection | 161, 208, 219–228, 253, 264–268, 283, 309, 314–317, 324 | An admissibility rule excluding the neutral and freely normalised completions, plus propagating vector and sign checks |
| Prime channels, a triplet or a new compact graph | 113, 132–133, 220–224, 310–313, 320–332 | Derive the allowed representation and its kinetic form from parent observables before enumerating counts |
| Another static core relaxation | 167–168, 282–290, 333–337 | A previously omitted instability, a different controlled sector or a dynamical formation test with a conserved budget |
| A boost, geodesic or stress-identity check | 204, 302–306, 340 | A theory in which metric coupling is genuinely at issue and two distinct predictions can disagree |
| A new numerical coincidence with the electron or α | 42, 64, 151–160, 188, 195, 210, 232–233, 309, 317 | Freeze the model, units and parameter count before disclosing the target, and require an independent second observable |

## 10. Decision for the next piece of work

[interpretation] Choose the objective explicitly. If it is α, take the analytical route below first. If it is the reality of the neutral resonance, pursue the distinct dynamics question. A success on the second does not settle the first. These proposals are not new predictions or executed tests.

### Priority 1 for unification — identify a physically necessary coupling

[conjecture] Reuse the unresolved discrimination in [309](../../phases/phase309-results.md), with the new ambiguity from 332–338. Write down exactly which operations, observables and equivalences are inherited **before** the photon action, off-axis product ordering and degree versus orientation gauging are chosen. Use the same external source definition, wave clock and charge unit throughout. For each of the following variations mark the first parent condition it violates.

1. Change the kinetic form on the massless direction while retaining the source lattice.
2. Allow charge on a degree-zero orientation wave versus degree-only coupling.
3. Reverse or average the quaternion ordering and test whether the same signed dipole response is required.
4. Insert a compact hidden winding as in section 4 and ask whether the parent treats the configuration as distinct.

[interpretation] The stopping rule is stringent. If two admissible completions preserve all specified parent data and change the far residue, record non-identifiability for that parent. If the operation set itself is undefined, record that missing postulate and stop. If one completion survives, demand independent predictions of the compact flux energy, transverse pole and far pair law including units and matching scale. No fit to α, no selection from proximity to 137, no numerical search before this step. This is unfinished earlier work, not a claim of novelty.

### Priority 1 for the neutral core — test actual formation

[conjecture] The strongest distinct experiment I could identify in the reviewed record is a nonlinear initial-value test of the **specific Phase 337 preparation**. Start from the isolated primary with the secondary angles and velocities zero and the vector constraints solved for that initial state. Use the existing action with no target profile in the evolution and no artificial damping. Predeclare the domain, resolution, observation region, time window before reflections, tolerances and convergence tests before running. Reuse 285–286 for energy flux bookkeeping. Their unstable-root initial data and field content differ from this experiment.

[interpretation] A nonzero initial response is already expected from section 3. Treat it as a code check. The discriminating question is whether the energy in the core region approaches the independent static profile through resolved outgoing flux, remains in persistent oscillations, or concentrates or disperses. Compare the full profiles, including gradients, rather than a single peak. Include a stationary combined control and a matched decoupled control that preserves the isolated primary where possible. If removing a coupling destroys the reference solution, label that comparison confounded.

[interpretation] For the zero-velocity flat initial state the available difference is about 0.0132115 in model units. If a static remnant at the cited mass is claimed, account for that energy outside the remnant after subtracting the corresponding exterior tails. A loss caused by numerical viscosity, inconsistent initial constraints or a boundary return invalidates the run. A radial success would still require an angular stability test. The next extension would allow coupled nonaxisymmetric secondary variations with dynamical vector response and quotient the symmetry zero modes.

### What should be published or preserved now

[interpretation] Separate the stand-alone mathematics, the negative results about identifiability and the conditional classical core calculations. Preserve the old verdicts, including failures and their scope. The best current physics manuscript would ask whether a neutral degree-one texture can induce secondary zero-degree profiles in a specified product action. Its central figures would be the fixed-primary control, energy budget, angular tests and tail sensitivity. Claims about observed particles, collapse, gravitational emergence and α belong in the open questions.

## Reproduction and limits

[interpretation] From the repository root run **python -B scripts/review_through340.py** with Git and NumPy. It rebuilds the inventory and checks from the archived commit. Bounds in the audit are retrospective tolerances, not preregistered discoveries. The portable reports are named in the evidence map. They are outside the frozen tree. The historical records and research code remain unchanged.
