# Revised Phase 359 | Which sign does the spinor carry?

[Registration](phase359-plan.md) · [Calculation](../scripts/phase359.py) · [Phase 358](phase358-results.md)

**[interpretation] The Phase 358 probes are opposite chiralities at the same future null characteristic. Their electric charges were never defined.** Under the natural two-copy rotation candidate both have zero conserved charge. An added massive control gives two positive-energy helicities with equal nonzero candidate charge. Their gains differ on a fixed background, but the difference reverses with incident direction and occurs even when the twist vanishes. No electromagnetic particle–antiparticle identification follows.

## A. Recover the old signed measurement

[proved] For the [206 interval](phase206-results.md) with $p'$ compactly supported, let $q=p(+\infty)-p(-\infty)$ and $k_s=p(\cdot-s)-p$. Integrating the derivative along the displacement gives
$$
q=-\frac1s\int k_s(y)\,dy,\qquad s\ne0 .
$$
[proved] A compactly supported addition to p has zero jump, hence leaves this measurement unchanged. The charge is additive under the profile addition law. A single compact Weyl profile used as a primitive has zero jump. Its role as a probe of a charged displacement is different.

[interpretation] The [replayed decoder](../data/phase359/modular.csv) agrees with the archive on all 42 entries at 4,001 and 8,001 cells and shifts −1.25, 0.25, 1.25. Adding 0.7 times the compact neutral profile gives the [dressing control](../data/phase359/decoder.csv). Maximum absolute jump error over both tests was below $8.2\times10^{-14}$. At shift 1.25 the original, its sign reverse and its reflected partner have the same integrated squared displacement 0.830779 to six places and jumps +1, −1, −1. This uses an oriented calibrated probe. It does not derive Maxwell flux, the unit of electric charge or a Hamiltonian generating a phase rotation.

## B. Can the compact carrier retain that sign?

[proved] There is a direct obstruction to a specific transport-preserving compression. Write $T_s f=f(\cdot-s)$. The displacements satisfy $k_{s+t}=k_s+T_s k_t$. Suppose a fixed additive map into the carrier intertwines $T_s$ with $R_s=\exp(\lambda sC)$ for nonzero constant $\lambda$, where $C^2=-I$. Then its image b obeys
$$
(I-R_t)b_s=(I-R_s)b_t .
$$
[proved] Take $s=2\pi/|\lambda|$ and t half that. The left coefficient is $2I$ while the right is zero. Thus every profile has the same zero image after a full turn, even though its integrated displacement still equals $-s q$. This rules out decoding all shifts from that compressed vector even with known elapsed s. The argument does not require continuity. A separately recorded charge, a restricted set of shifts or noncompact transport evades the assumptions. It is not a no-go for recovering q directly in the interval algebra.

[proved] Independently, the four real coordinates admit no nonconstant scalar invariant under the full connected symplectic group on nonzero vectors. Extend any two nonzero vectors to symplectic bases and map one basis to the other. In particular there is no nonzero invariant linear signed readout. The invariant polynomials of the *finite* catalogue in [358](phase358-results.md) do not contradict this statement.

[interpretation] In the minimal oscillator representation [356](phase356-results.md) leaves scalar actions on even and odd levels separately. Giving them opposite charges pairs integer with half-integer compact spin and different lowest energies. It cannot provide two equal-spin, equal-energy charged partners. This does not exclude other Hilbert spaces.

## C. Which generators can be charges?

[proved] Solve the complex-linear commutant of the [354 matrices](../data/phase354/generators.csv). Check real infinitesimal canonical transformations separately using $T^TJ+JT=0$. The [rank table](../data/phase359/charges.csv) gives

| Requirement | Complex commutant dimension | Real canonical dimension |
|---|---:|---:|
| Lorentz alone or with chirality | 2 | 0 |
| Full spacetime alone or with chirality | 1 | 0 |

[proved] At a fixed event the Lorentz commutant is spanned by identity and B. A rest-metric Hermitian assignment can give different numbers to the two Weyl spaces, but the other four spacetime generators interchange those spaces. On one complex carrier the surviving charge matrix is a scalar. It can describe one stipulated charge common to both chiralities. It cannot distinguish two opposite nonzero charges in that carrier. A complex scalar phase on amplitudes is extra structure relative to the original real canonical carrier.

[proved] On the [356 two-copy control](phase356-results.md), take independent real columns a,b with form $J\oplus J$. The unique continuous canonical copy rotation up to scale has Hamiltonian
$$
Q_{\rm copy}=-a^TJb,\qquad (\dot a,\dot b)=(b,-a).
$$
[proved] For $\psi=a+ib$ this is a common phase. The rotation commutes with the ten diagonal generators and the diagonal B action. The Hamiltonian changes sign under leg exchange. Using $M=-JU$, $C=U/\sqrt{18}$ and $\beta=iC$, direct multiplication gives
$$
\widehat q=2\sqrt{18}\,Q_{\rm copy}=i\sqrt{18}\,\psi^\dagger J\psi
=\psi^\dagger M\beta\psi .
$$
[interpretation] The scale is chosen for diagnostics. This is a classical moment map on two real columns. It is not a charge eigenvalue of a quantised field or the norm of the spinor. Identifying the real and imaginary parts of a complex test direction with two physical legs requires an additional preparation. Nothing in A equates the interval jump to this moment map.

## D. Which operations reverse a sign?

[proved] The following comparisons use [105](phase105-Dconj-antimatter.md), [311](phase311-results.md), [355](phase355-results.md) and direct matrix substitution. They act in different spaces.

| Operation | Exact information |
|---|---|
| Interval mirror with the adopted oriented sector rule | Sends q to −q and swaps sides. Its spinor action is unspecified. |
| Path inversion at fixed sector | Changes the signed homology row and leaves q unchanged. |
| Simultaneous reversal of row and sector | Leaves the product qx unchanged. No function of qx alone recovers this distinction. |
| Complex conjugation of coefficients | Reverses the copy moment and interchanges chiralities. It reverses compact frequency. |
| Exchanging the real legs | Sends $\psi$ to $i\bar\psi$ and reverses the copy moment. |
| Acting by B on both real legs | Reverses the moment because $B^TJB=-J$. It preserves the chiral subspaces and reverses compact frequency. |

[proved] On the doubled space B acts on each leg by the same real matrix. It commutes with the *rotation generator* while reversing the *moment map* because it reverses the symplectic form. This avoids identifying two inequivalent meanings of conjugation. No operation here has been shown to realise the 105 mirror on a charged spinor. The failures of cross commutation and modular correlations in [356](phase356-results.md) remain.

## E. Positive energy and same-charge comparison

[proved] At the [357](phase357-results.md) marked origin use $\chi=-iB$, $\alpha=C\gamma(n)$ and twice-helicity h with $\alpha=h\chi$. For the [358 direction](../scripts/phase358.py) $n=(2,-3,6)/7$, the two future-null probes span the +1 space of $\alpha$. This entire plane is isotropic for J since $(I+\alpha)^TJ(I+\alpha)=0$. Consequently **both copy moments vanish**, independently of the helicity basis chosen within this plane. The plane has zero intersection with either pure compact-frequency eigenspace because $\alpha$ anticommutes with $\beta$. A future local characteristic is not a positive compact-frequency eigenstate.

[proved] As a conditional local massive test take $H_m=p\alpha+m\beta$, $p>0$, $\mathcal E=\sqrt{p^2+m^2}$. It is M-Hermitian, squares to $\mathcal E^2 I$ and commutes with h. For frequency sign f and helicity sign s the rank-one projector is
$$
P_{f,s}=(I+fH_m/\mathcal E)(I+sh)/4.
$$
[proved] Anticommuting $H_m$ with $\beta$ and $\alpha$ yields, for unit M norm,
$$
\widehat q=fm/\mathcal E,\qquad \langle\chi\rangle=sf p/\mathcal E .
$$
[proved] The [exact states](../data/phase359/states.csv) at p = 1 give zero and pure opposite chirality at m = 0. At m = 1 the two positive-energy helicities have energy $\sqrt2$, equal $\widehat q=1/\sqrt2$ and opposite chirality expectations $\pm1/\sqrt2$. They are not pure chiral eigenstates. The ratio depends on the chosen rest-norm normalisation and momentum. Quantisation or an electric unit cannot be inferred. For fixed positive mass the opposite moment sign in this control requires the opposite frequency branch. Complex conjugation gives $\overline{H_m(n)}=-H_m(-n)$, so conjugating a positive-energy coefficient has not constructed another positive-energy particle.

[interpretation] An explicit sector control duplicates the positive-energy space and assigns $Q_{\rm ext}=\mathrm{diag}(1,-1)\otimes I$. Leg swap then reverses this assigned charge while preserving energy and spin. Combining with the interval profiles of A can label these legs by their measured jumps. The assignment and the matching of energy and spin across the legs are supplied. It is compatible with swapping the labels but does not derive an action of the interval mirror on these states.

## F. Signed and quadratic responses side by side

[proved] For a real symplectic transfer T the *unnormalised* moment is constant since $T^TJT=J$. For each initial rank-one state the [358 norm](phase358-results.md) reads $G_s=\mathrm{tr}(MTP_{+,s}M^{-1}T^T)$. The signed comparison replaces M on the left by $i\sqrt{18}J$. Renormalising the final state would divide the latter by its gain and would change the diagnostic.

[interpretation] The [transfer table](../data/phase359/transfer.csv) reruns the same background and tangent equation, with both helicities and both momenta. At ten baseline periods the positive-energy unit-mass controls give the following at relative tolerance $10^{-12}$.

| Background | Gain + | Gain − | Reversed n, gain + | Reversed n, gain − | Final signed moment, both |
|---|---:|---:|---:|---:|---:|
| Quadratic | 1.000 | 1.000 | 1.000 | 1.000 | 0.707107 |
| Quartic | 78.375 | 6.013 | 142.950 | 215.312 | 0.707107 |
| Sixth order | 14.487 | 1.900 | 25.747 | 38.334 | 0.707107 |

[proved] The helicity difference has a useful exact form. Put $D_T=M^{-1}T^TMT$, which is real. In $\mathrm{tr}(D_T(P_{+,+}-P_{+,-}))$ the h and $\alpha h$ terms are imaginary and have zero trace against this real metric-self-adjoint operator. Thus
$$
G_+(n)-G_-(n)=\frac{m}{2\mathcal E}\mathrm{tr}(D_T\beta h(n)).
$$
[proved] This is odd in n. Reversing n at fixed background reverses the *difference*, not generally the individual gains. The average over opposite incident directions vanishes for every such T independent of n. Mirroring the background and direction together interchanges helicity gains. The quartic case has identically zero [357 twist](phase357-results.md), yet has a larger directional asymmetry than the sixth-order example. The asymmetry therefore does not diagnose that twist or universal weak handedness.

[interpretation] The compared energies are initial only. The 358 tangent map is not a scattering operator preserving this local energy. At sixth order the output norm outside the original positive-energy space is approximately 8.68 and 1.13 for the two gains above. The large gains include deformation of nearby trajectories. No cross section is inferred. The massless gains reproduce the prior results within $10^{-6}$. The 96 rows cover one and ten periods, two tolerances, two background orientations, two masses and two helicities. The script checks symplectic errors below $10^{-6}$ and gain agreement between tolerance refinements within $10^{-5}$. The signed interval measurement remains separate from this transfer. There is no prescribed outgoing interval profile on which to rerun it as a physical detector.

## G. Does the nonlinear resonance preserve the candidate charge?

[proved] Distinguish two tangent columns on one background from two separate nonlinear trajectories. For independent drifts $D(w_a),D(w_b)$ of [358](phase358-results.md),
$$
\dot Q_{\rm copy}=a^TJ(D(w_a)-D(w_b))b.
$$
[proved] The [exact counterexample](../data/phase359/lifts.csv) uses integer columns $(1,2,3,4)$ and $(2,-1,1,3)$. Although the initial moment vanishes, separate quartic and sixth-order evolutions give derivatives −324 and −14220 respectively. They are unnormalised examples, not measured rates. Separate quadratic evolutions agree and preserve the moment.

[proved] A different Hamiltonian using the same signed sites can preserve the charge. For $u=XJa$, $v=XJb$ replace the sum of separate order-d energies by $\sum_i(u_i^2+v_i^2)^{d/2}/d$ on the two legs, retaining their quadratic terms. It reduces to the old model on a single active leg. Both legs now share weights $1+(u_i^2+v_i^2)^{(d-2)/2}$ and conserve the moment exactly. Reversing b flips the charge and leaves all weights and both twist diagnostics unchanged throughout. Thus this control has a continuous symmetry but no charge-odd weight feedback. The original single-leg dynamics do not select between the two extensions. The tangent tests in F are not a simulation of this different interacting Hamiltonian.

## H. Electron and positron decision

[established (others')] The comparison requires positive-energy spin-half particle and antiparticle sectors with equal rest mass and opposite electric charges. See the [PDG lepton tables](https://pdg.lbl.gov/2021/tables/rpp2021-sum-leptons.pdf) and [Tong on charge conjugation](https://www.damtp.cam.ac.uk/user/tong/sm/standardmodel1.pdf). A negative-frequency coefficient alone is not a complete physical antiparticle construction.

[interpretation] **Reject the claim that 358 accidentally compared an identified electron and positron.** It compared two massless chiral probes with no measured electric label. Neither same nor opposite nonzero electric charge is established. The signed decoder still works. The four-carrier alone loses its sector information under the tested compression. An added rotation charge is possible, but preserving it under nonlinear dynamics needs a further choice. No local electric current, measured mass, statistics, photon interaction or value of the fine-structure constant has been derived.

[conjecture] The next independent discriminator is whether the existing interval sector acts on a charge-changing matter operator with a measured signed response and a compatible positive-energy generator. Require an explicit action on the field and the conserved source. A duplicated charge label, a new magnitude normalisation or another real norm scan would repeat controls.

[interpretation] Run `python -B scripts/phase359.py` from the repository root. Exact tests use the archived integer catalogue and radical matrices. DOP853 uses the [358](phase358-results.md) first-order equations and grid endpoints, with relative tolerances $10^{-9}$ and $10^{-12}$ and absolute tolerances one hundred times smaller.
