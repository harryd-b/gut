# Phase 319 | Universal particle resonances

[Registered tests](phase319-plan.md) · [Calculation](../scripts/phase319.py) · [Tables](../data/phase319/)

**[interpretation] The present winding and rotor models cannot supply the elementary particle spectrum.** Increasing radial winding changes charge and opens directions of decreasing energy. Quantising size at fixed winding produces a ladder with the wrong spacing. Even before fitting masses, a single integer used for both electric charge and rotation parity fails on neutral fermions. A common underlying geometry remains an open hypothesis.

![Ordered level ratios and the lowest three twist eigenvalues for each degree](../data/phase319/spectrum.png)

## A. Independent experimental requirements

[interpretation] Benchmark the established elementary sectors, including antiparticles. Composites and nuclear excitations would require subsequent binding calculations. The reference is the PDG 2025 update of [leptons](https://pdg.lbl.gov/2025/tables/rpp2025-sum-leptons.pdf), [quarks](https://pdg.lbl.gov/2025/tables/rpp2025-sum-quarks.pdf) and [gauge and Higgs bosons](https://pdg.lbl.gov/2025/tables/rpp2025-sum-gauge-higgs-bosons.pdf). Masses below are approximate in GeV except where indicated. This is a set of discriminating requirements, not a fit to every experimental observable.

| Sector | Spin | Electric charge in e | Mass benchmark | Interaction requirement |
|---|---:|---:|---|---|
| Electron, muon, tau | 1/2 | −1 | 0.511, 105.658, 1776.93 MeV | Common electric charge and chiral weak couplings |
| Three active neutrino flavours | 1/2 | 0 | Two independent measured squared-mass splittings | Weak production, propagation mixing |
| Up, charm, top | 1/2 | +2/3 | 0.00216, 1.273, 172.56 | Colour triplets, electromagnetic and weak |
| Down, strange, bottom | 1/2 | −1/3 | 0.00470, 0.0935, 4.183 | Colour triplets, electromagnetic and weak |
| Photon | 1 | 0 | Massless benchmark | Two transverse helicities, electric current |
| Eight gluons | 1 | 0 | Massless gauge fields | Non-Abelian colour and self-coupling |
| W pair | 1 | ±1 | 80.369 | Charged weak currents |
| Z | 1 | 0 | 91.188 | Neutral weak currents |
| Higgs | 0 | 0 | 125.20 | Scalar couplings to massive fermions and vectors |

Charged antiparticles reverse charge at equal mass and spin, with conjugate colour for antiquarks. Neutrality alone does not determine particle–antiparticle identity. Light quark masses use the running convention at 2 GeV, charm and bottom at their own running scales, top the direct determination. Do not equate these with isolated classical core energies. Require [quark mixing](https://pdg.lbl.gov/2025/reviews/rpp2025-rev-ckm-matrix.pdf) and [neutrino mixing](https://pdg.lbl.gov/2025/reviews/rpp2024-rev-neutrino-mixing.pdf). A universal description must also couple total stress to gravity. The classical geometric sector below supplies no observed graviton species.

## B. What the archive supplies

| Parent | Variables or observables | Boundary on interpretation |
|---|---|---|
| [134](phase134-results.md), [137](phase137-spectrum.md), [141](phase141-results.md), [150](phase150-spectrum.md) | Internal rates, current creation operations, polygon modes, modular spectra | No common four-dimensional rest-mass operator |
| [155](phase155-results.md), [195](phase195-results.md) | Lattice sign and a separate quantised orientation/size model | No derived identification of those state spaces |
| [268](phase268-results.md)–[275](phase275-results.md) | Loop, matter and transverse or longitudinal responses | A response channel does not guarantee a species |
| [315](phase315-results.md) | Unit four-vector map with three tangent fields and Einstein metric | Neutral reference |
| [161](phase161-equations.md), [169](phase169-equations.md), [282](phase282-results.md) | Map with one massless vector, optional gravity and massive vector extension | Fields and vertices introduced in the action |
| [307](phase307-results.md), [308](phase308-results.md), [316](phase316-results.md) | Clifford registers, optional oscillators, correlated preparations | Local state does not fix a spatial Hamiltonian |
| [318](phase318-results.md) | Inferred stress, rotating metric and test scalar | No autonomous source dynamics |

[interpretation] This inventory covers the relevant parent theories. There is no rule identifying all these variables as independent degrees of freedom in one action. Combining their spectra would count some descriptions of the same configurations more than once. We therefore calculate within each specified action.

## C. Derive propagating modes before naming them

[proved] Around constant U, the unit constraint leaves three tangent amplitudes. The degree current contains three derivatives of U antisymmetrised and starts at third order in these amplitudes. Its coupling to a vector gives no quadratic mixing about zero vector background. The linear matter equations thus separate. For a covector p, the vector symbol is $p^2 I-p\otimes p^\sharp$. At null p remove its one gauge direction, leaving two transverse amplitudes. Subtracting $m^2I$ removes the gauge freedom and leaves three modes at $p^2=m^2$. The metric uses the linear Ricci symbol modulo coordinate shifts as in [208](../scripts/phase208_modes.py).

| Sector present in action | Pole | Rotation weights around momentum |
|---|---|---|
| Tangent map | 0 | 0, 0, 0 |
| Einstein metric if dynamical | 0 | −2, +2 |
| First vector if supplied | 0 | −1, +1 |
| Second vector if supplied | m² | −1, 0, +1 |

[interpretation] [72 symbol checks](../data/phase319/modes.csv) cover two directions, three momenta and three invariant masses per sector, including an off-shell control. The three scalar polarisations are degenerate tangent directions. The added spin-one fields do not derive eight colour generators, charged vector partners or chiral couplings. No spinor pole occurs in this classical vacuum test. Nonlinear or quantised states require separate checks.

[proved] A degree current sources the vector combination $(\sqrt{s},\sqrt{1-s})$. The unequal mass operator sends this vector to $(0,m^2\sqrt{1-s})$. For $0<s<1$ these vectors span both fields. Dropping either channel is inconsistent with closure in that action. The endpoints require only the sourced channel. This is a concrete instance of [283](phase283-results.md).

## D. Self-consistent radial configurations and a transverse instability

[interpretation] Solve the flat one-vector equations with $F(0)=B\pi$, $F(\infty)=0$, $q=B-(F-\sin(2F)/2)/\pi$. In $y=\ln x$, $F_{yy}+F_y=\sin(2F)+q q_F/x^2$. The field energy in units $|g|f$ is $\frac12\int(x^2 F_x^2+2\sin^2 F+q^2/x^2)\,dx$. Two domain sizes and tolerances reproduce the [energies](../data/phase319/winding.csv) to better than one part in a million. Charge in units of the assigned vertex is B.

| B | Energy | Energy / B separated units | Lowest radial Hessian | Negative twist directions per axis |
|---:|---:|---:|---:|---:|
| 1 | 2.35189 | 1 | 1.459 | 0 |
| 2 | 7.82832 | 1.664 | 1.064 | 1 |
| 3 | 16.44993 | 2.331 | 0.902 | 2 |

**[interpretation] Exploratory test after the radial solve.** Greater energy than separated units does not prove a local instability. We therefore varied the orientation in Cartesian target coordinates so the perturbation can remain nonzero at an internal node of $\sin F$. A smooth bounded twist angle alone would miss this direction.

[proved] Take $U_\epsilon$ proportional to $(\cos F,\sin F\,n+\epsilon h(x)\,a\times n)$ and normalise pointwise, with fixed unit axis a. The first-order density variation vanishes since the angular shift is divergence-free on each sphere. The second-order change of enclosed degree is $-2\epsilon^2 h^2\sin F\cos F/(3\pi)$ from the sphere average of the polar displacement. The gradient variation uses $\langle |a\times n|^2\rangle=2/3$. With $\psi=\sqrt{x}h$, integration by parts gives the quadratic energy coefficient $\langle\psi,H\psi\rangle/3$ where

$$H=-\partial_y^2+\tfrac14+2\cos^2 F-F_y^2-\frac{q\sin(2F)}{\pi x^2}.$$

Substitution of the profile equation gives $H(\sqrt{x}\sin F)=0$. This global rotation mode is normalisable and has B−1 interior zeros for a strictly monotone positive-degree profile. The potential approaches 9/4 at both ends. The one-dimensional oscillation theorem therefore puts B−1 eigenvalues below zero for this sector on the infinite line. This statement assumes such a profile exists. It says nothing about all possible nonspherical solutions.

[interpretation] The [twist spectra](../data/phase319/twists.csv) give −4.247 for B=2 and −10.276, −5.095 for B=3. These are static curvatures in the chosen norm, not decay rates. An independent [finite deformation](../data/phase319/deformations.csv) recomputes winding from the four-component determinant, integrates Gauss's law separately along each ray with a radial electric trial field, and includes its exterior tail. That field gives an upper bound on the relaxed electric energy for the same density. At amplitudes 0.01 and 0.02 every tested direction lowers energy while preserving degree within $2\times10^{-10}$. At 0.01 the predicted and finite energy coefficients agree within 0.03%. This excludes these higher spherical roots as local minima. Actual fission trajectories were not evolved. The unit root passing two sectors does not prove full stability.

## E. Can internal clocks generate generations?

[interpretation] Return to unit winding. Reuse the [195](phase195-results.md) scale coordinate s, distinct from the vector share above, and the archived measured alpha input. Freeze the profile shape and quantise size and orientation. For $u=s^{3/2}$ the radial mass is $4\alpha H_0/9$ with profile constant $H_0$. Use the weighted Laplacian with weight $I(s)^{3/2}$, where I is the rotor inertia. Add the static energy and $j(j+1)/(2I)$. Regular flux at zero and a remote Dirichlet wall give the first six [levels](../data/phase319/levels.csv). Increasing 12,000 to 36,000 cells and moving the wall from 120 to 150 changes each tested energy by less than 0.005%. This is a collective approximation, not the full field spectrum.

[interpretation] At fixed $j=1/2$ the ratios are 1, 1.294, 1.534, 1.743, 1.930, 2.100. Replacing the radial weight by unity gives 1, 1.321, 1.581 for the first three. Integer and higher-spin controls are recorded separately. A common change of clock cancels in every ratio. The [warped roots](../data/phase282/twins.csv) at identical parameters have central rates 0.252 and 0.157 but an asymptotic mass ratio of only 1.000697. The second is [radially unstable](phase284-results.md). The [288](../data/phase288/pairs.csv) oscillations at that share have nonzero decay constants 0.001145 and 0.01668. They are perturbations about a core, not two additional rest masses. There is no derived rule multiplying each level by an independent lapse.

## F. Conjugation, charge and spin

[proved] Target reflection reverses degree. Simultaneous vector reversal preserves the action and energy. This gives charge-conjugate classical solutions. The [195](phase195-results.md) odd [Finkelstein–Rubinstein choice](https://arxiv.org/abs/hep-th/0210310) gives a full-rotation sign $(-1)^B$ in this map model. The sign choice is supplied. Keeping both rotor indices gives four states for half spin, with no derivation of the observed doublet.

[proved] **One integer cannot do both jobs under this assignment.** If $Q=q_*B$ represents every observed charge, the down-type magnitude fixes $e/3=k q_*$ for some positive integer k after choosing the sign convention. Then the degrees of a charged lepton, neutral lepton, up-type and down-type field must be $(-3k,0,2k,-k)$. The neutral and up-type entries are even for every k. They cannot acquire a half-spin sign from that rule. [Checks](../data/phase319/rotation.csv) illustrate the first six k. The neutral example alone suffices. Applying this dictionary to individual coloured fields assumes such windings can represent them. Colour confinement is not derived. This excludes the one-label dictionary, not all geometric encodings.

## G. Generation and decay tests

[interpretation] The [preselected comparison](../data/phase319/comparison.csv) uses the first three same-charge half-spin levels, with no level skipping. Observed charged-lepton ratios are 1, 206.77, 3477.37. Calibrating only the first mass would give 0.661 and 0.784 MeV for the next two. The factors 160 and 2266 needed to rescue the ratios are diagnostics, not predicted clock rates. An exploratory [spacing test](../data/phase319/spacing.csv) transfers only the shape of the ladder to three putative neutral modes. Over all assignments with positive solar splitting the smallest $\Delta m^2_{21}/|\Delta m^2_{32}|$ is 0.503 versus about 0.030 from oscillations. This test assumes a common multiplicative scale and does not create neutrino states.

[interpretation] At fixed charge and spin the [constant operator](../data/phase319/transitions.csv) has vanishing off-diagonal overlap by orthogonality. Size couples the first two levels with matrix element magnitude 5.538 in model size units. A positive energy gap and nonzero overlap do not supply a decay vertex. The closed rotor has stationary levels and no emitted particles. For example, muon decay requires an electron, an electron antineutrino and a muon neutrino, conserving total charge and sharing the available energy. The model lacks those neutral fermions and a chiral charged current. It cannot predict the measured muon and tau lifetimes of about 2.197 microseconds and 290 femtoseconds, their branching fractions, or quark flavour transitions. The damped classical modes above cannot be used as substitute widths.

## H. Couplings, scale and decision

[interpretation] Re-solved [282](phase282-results.md) at five source orientations including 0.125. The [radial estimates](../data/phase319/couplings.csv) remain positive with unchanged vacuum poles and total squared source norm. The long-distance coefficient $s/(4\pi)$ varies eightfold. These are different couplings in different theories. No normalisation rule selects one. There is no derived weak or strong coupling to compare with it.

[interpretation] For the [318](phase318-results.md) compactness family $R/\ell_P=M/m_P$ and $J/\hbar=j_{\rm geom}(M/m_P)^2$. Reaching the Planck length at electron mass would require changing the radius-to-mass ratio by about $2.39\times10^{22}$. A different decomposition of the same total stress cannot do so. No common stress tensor for all archived models has been derived. A new backreacting solution changing compactness is a separate open problem.

[conjecture] The next discriminator is whether the existing configuration space admits a neutral state with half-integer rotation and a charged partner, with the same microscopic law fixing their couplings. Demand a conserved charge map with a nontrivial neutral sector carrying the rotation sign. Introducing independent charge and spin labels by hand would demonstrate compatibility only.

Run `python -B scripts/phase319.py` from the repository root with NumPy, SciPy and Matplotlib. The code reads archived profile and warped-mode tables. It does not modify previous phases.
