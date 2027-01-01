# After Phase 314 | Has temporal warping already generated electromagnetism?

**[interpretation] Partly tested.** Earlier work asked whether geometry could produce a photon without supplying Maxwell theory. Other work tested whether a clock can generate an observable circulation or a force. I found no calculation through Phase 314 that derived a charge-sensitive, propagating electromagnetic field from self-generated variations in timekeeping. Several simpler versions have already failed. This review concerns the programme's own record, not a literature survey or a proof against all emergent fields.

## What counts as formation?

[interpretation] In an emergent-time programme, “before” means logical dependence. A field and a clock could emerge together from a joint state. No prior physical time is needed. Distinguish three tests.

1. **Origin.** Start without an independent electromagnetic field, its Gauss constraint or a prescribed interaction with unit charge. A nondynamical diagnostic source is permissible if its contribution is separated.
2. **Mechanism.** Derive a clock or comparison between local clocks from the same underlying degrees of freedom. Identify which part of the predicted response disappears when that structure is removed in an admissible control.
3. **Field.** Identify an independent long-range response with the two transverse polarisations, a consistent constraint on its longitudinal part, and the correct change of interaction sign under reversal of one source. A derivation of the absolute coupling would be a further result.

## Evidence by mechanism

| Record | What the calculation actually tested | Assessment [interpretation] |
|---|---|---|
| [4](phase4-doplicher-roberts-lead.md), [115](phase115-VAC1-vacuum-EM-matter.md), [163](phase163-results.md) | Algebraic charge sectors, neutral current excitations and transport by a geometric clock | A sector or a symmetry does not supply propagating Maxwell dynamics. |
| [157–160](phase160-results.md), [205 review](phase205-review.md) | Extra metric harmonics and signed circulation | The tested metric modes and signed wave variable fail the electromagnetic identification. |
| [205](phase205-results.md), [206](phase206-results.md), [207](phase207-results.md) | Reconstruct the core from its metric and test sign reversal | The model already has a Maxwell field. Conjugates can have identical metric histories. Relative orientation can supply a sign, while the inverse-square force comes from the added field. |
| [208](phase208-results.md), [219 plan](phase219-plan.md), [283 A–B](phase283-results.md) | Remove Maxwell and retain neutral winding and Einstein gravity | The closest direct field-origin test. The vacuum has spin-two and scalar waves. The distorted radial flux fails the static curl test. The leading neutral current gives a continuum, with no photon pole established. These vacuum and perturbative tests do not settle a new collective state. |
| Saved Phase 225 geometry report | Foliation form, static time-space metric component and a curved circle construction | The foliation trial has opposite signs for opposite helicities. The flat static shift in curvature-squared terms gives fourth rather than second powers of wave number. Curvature plus a metric circle yields a Maxwell-shaped term on a three-dimensional base with free coefficient. The circle and connection were inputs. |
| Saved Phases 226–229, [236](phase236-results.md) | Internal circle, vacuum-preserving gauging, charged common mode and induced stiffness | Composite Hopf curvature lacks a linear photon at constant vacuum. An added connection and interaction allow a static winding source. A neutral-pair ensemble responds to external flux. Induced stiffness is a partial result. |
| [245](phase245-results.md), [246](phase246-results.md), [253](phase253-results.md) | Modular influence, exchange phase and exterior flux without assuming a charged core | The tested translation response has the wrong sign and distance dependence. Winding can be invisible outside its support. An imposed flux law changes that conclusion. |
| [265 D–F](phase265-results.md), [code](../scripts/phase265def.py) | Warped sampling, independent spacetime curl, then clock synchronisation around a loop | Closest timing test. The separate one-form and stationary clock shift were prescribed. A time delay and a frequency-dependent phase follow. No field equation or charge vertex was derived from the delay. |
| [268](phase268-results.md), [308](phase308-results.md) | Additional linear branches and correlated modular propagation | A linear branch can have zero electric overlap. The later clock slab changes an existing scalar spectrum. The tested local dressing generates no static force. |
| [291](phase291-results.md), [293](phase293-results.md), [294](phase294-results.md), [295](phase295-results.md) | Trapping, time-dependent pumping, rotation and mixed radiation | The metric changes a wave already present. Phase 294 derives frame dragging in a theory already containing both vectors. |
| [311](phase311-results.md), [313](phase313-results.md), [314](phase314-results.md) | A uniform internal direction, imposed vector kernels and self-generated lapse variation | The direction has no derived photon dynamics. The latter two tests supply the vector sector. Self-generated core clocks change response but preserve the assigned leading charge. |

## Three distinctions that constrain a new test

**[proved] A clock rate and a synchronisation shift are different inputs.** In a static diagonal metric with lapse n and spatial line element dl, a guided null path takes time integral dl/n in either direction. A change of local time origin by a single-valued function adds an exact differential with zero closed-loop integral. This does not imply zero redshift, zero delay between different paths or zero curvature of the metric. In the Phase 265 stationary ansatz the null travel time instead contains an extra term minus the integral of a one-form a. Opposite circuits differ by minus twice its circulation. The ansatz supplies a. Nonzero circulation need not mean nonzero local curvature, as the torus example illustrates.

**[proved] A metric-only rule cannot recover the missing sign in the tested theory.** Phase 205 gives two solutions with the same metric history and opposite flux at fixed convention. Any single-valued function of that history gives the same output for both. A new model must explain how an additional sign-sensitive datum enters or why those paired solutions cease to be allowed. This argument alone does not exclude a neutral mediator whose coupling to matter supplies the sign.

**[proved] Timing alone does not identify charge.** For the same path and geometry a timing phase of angular frequency times delay doubles when the angular frequency doubles and is unchanged when only the signed defect label reverses. A proposed contribution proportional to signed charge times a fixed loop integral instead reverses under that label change. These controls distinguish the two terms when frequency and charge can be varied independently. A phase with the right sign still needs a propagating field test.

## What remains worth doing

[conjecture] First establish whether the original state and admissible operations supply a relative clock comparison around a closed path involving two independently signed defects. Use [311's distinction](phase311-results.md) between reversing the path and conjugating the defect. Compare both signs at fixed path and frequency, vary frequency without changing charge, and include a pure time-relabeling control. If only a time delay survives, stop this route. If a signed part survives, identify its dynamics using a field-strength response or exchange between conserved sources, with the [283 representation caveat](phase283-results.md). A signed loop is one proposed route, not a requirement on every conceivable emergence mechanism.

[interpretation] Do not repeat the prescribed shift scan of 265 or the charged lapse scan of 314. The new ingredient would be a derivation of the comparison rule and its signed response. If constructing that rule already requires an independent gauge connection, record it as an added assumption.

## Scope and verification

[interpretation] Reviewed the repository through 2338acc, including selected scripts, and consulted the saved Phase 220–234 reports that fill the [309 archive gap](phase309-routes.md). The original Phase 219 results are absent from this checkout. Its plan, surviving tree calculation and Phase 283 rerun supply the evidence used here. No new dynamical experiment was run.

[interpretation] Cross-checks on archived tables verified matching metric-source summaries for both signs in [205](../data/phase205/signs.csv), the two propagation axes in [208](../data/phase208/modes.csv), and all 28 [265 loop rows](../data/phase265/phases.csv) against the analytic circulation and two-arm phase with maximum absolute error below 0.000000000004. The nine [283 scalar weights](../data/phase283/cut.csv) scale as the cube of invariant mass squared at recorded precision. All eleven [314 exterior coefficients](../data/phase314/exterior.csv) at radius 64 match the supplied share within 0.000000000021. These are consistency checks on prior work.
