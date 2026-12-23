# Phase 128 — What remains when lengths are removed?

23 December 2026 · Unrefereed internal audit · [Protocol](phase127-128-registration.md) · [Classification](phase127-invariants.md)

**Verdict.** There is a precise restriction on possible arrays of class pairings. The project does not yet derive a physical gauge group, a physical charge unit, a transition law or a family count from shared geometry. Predicting another sign or integer in the mathematical dictionary is a narrower success. The data do not justify starting a particle-parameter fit.

## 1. What "removing geometry" means here

Retain marked oriented cycles and their integral intersection form on a genus-g surface. Remove lengths, orders, ties, angles and the rule "take the shortest twelve". The latter secretly requires a metric. Distinguish that bare structure from the larger project model which also specifies a chiral current algebra, states, charge conventions and the map assigning defects to axes. The [phase 124 reconstruction](phase124-reconstruction.md) shows why retaining full order plus E7 is not a clean removal of metric information.

## 2. A prediction that can fail

Let Kᵢⱼ be the signed E7 value divided by QᵢQⱼ for known nonzero charges, in the record units. Equivalently use the integral class matrix directly. Write V for the row coordinates of the cycles in a homology basis and Ω for the nondegenerate alternating form. Then K = V Ω Vᵀ and rank K ≤ 2g. No metric enters. Orientation flips change the affected row and column together. For unnormalised real pairings the rank and completion formulas still hold by diagonal rescaling.

Choose 2g probes whose mutual block A is invertible. Put the probe-to-other readings in B and leave the other-to-other block C unobserved. Then

    K has block rows (A, B) and (−Bᵀ, C).
    C = −Bᵀ A⁻¹ B.

Eliminating the probe block gives rank K = 2g + rank(C + Bᵀ A⁻¹ B). The second term must vanish. In genus two, given four independent probes, two further carriers have their mutual pairing fixed by their eight probe readings and the six probe-to-probe entries. A sixth independent direction cannot be hidden in a rank-four record. For example three independent disjoint symplectic pairs would give a rank-six block, impossible in genus two and possible in genus three. Antisymmetry alone does not impose this. The formula is standard linear algebra applied to E7, with no claim of novelty.

This gives a conditional genus test. An exact nonzero residual excludes the assumed upper bound on genus **if** all entries really are consistent E7 readings in common units, A is nonsingular and no errors are present. Rank r only gives g ≥ r/2 unless the observations span homology. A vanishing residual does not establish uniqueness of genus. Loss of signs, recording only phases modulo a period, or counting individual E2 crossings instead of the E7 sum can invalidate this interpretation.

## 3. Numerical consistency check

[Exact rational script](../scripts/phase128_blind.py) · [Results](../data/phase128.csv). Take the first 48 carriers, completing the last tie. Find a nonsingular alternating probe submatrix by extending it two indices at a time. The prediction function receives only A and B. The probe search may inspect candidate pairings later held out, so this is an algebraic completion check, not a prospectively blinded observation campaign.

| Catalogue group | Withheld unordered pairs | Errors |
|---|---:|---:|
| Bolza and twelve deformations | 12,298 | 0 |
| Genus-two decagon | 1,035 | 0 |
| Regular genus three | 1,128 | 0 |
| Regular genus four | 3,160 | 0 |
| Total | 17,621 | 0 |

12,636 withheld entries were nonzero. Altering one pair by a unit while preserving antisymmetry produced exactly one discrepancy per correctly specified table. Imposing only four probes and a genus-two ceiling on the higher-genus tables produced 657 errors in 1,225 predictions for genus three and 1,575 in 3,486 for genus four. These controls change the number withheld. They are not independent evidence for a model constructed from the same pairing. The rank constraint is the mathematical argument. The code checks implementation, including sign and basis conventions.

## 4. Circularity audit

| Question | What follows with the stated inputs | Why the stronger claim fails |
|---|---|---|
| Charge conservation | Oriented cycles add and intersection is bilinear. For additive charge labels, a neutral sum has zero net charge. The phase 108/115 exact local cancellation criterion is stronger and conditional on its operator model. | No boundary, evolution or allowed reaction operator is selected by the alternating form. A non-charge-commuting operator can mix two labels in an auxiliary two-state system while leaving the cycle data untouched. This is a countermodel to deduction from bare cycles, not a permitted operation within the project's restricted net. |
| Gauge structure | Integral cycles admit characters to U(1). The project chooses a U(1) current net. | The same cycles admit trivial labels, several independent U(1) labels or reduction modulo k. The intersection form supplies no preference for a physical local gauge group, connection or coupling. An algebra of global labels alone is not a gauge theory. |
| Quantisation | Integral intersections and integer windings are discrete. Within the chosen three-species construction the singlet index gives the phase 113 one-third ratio. | Additive maps to real charges can send two basis cycles to 1 and √2, producing no common positive unit. Even requiring a discrete target leaves arbitrary normalisation. The chosen species count and singlet restriction carry the index input. |
| Statistics | Phase 118 fixes a framing scheme within the phase 117 zero-mode setup. A fixed bilinear phase constrains possible quadratic refinements. | If q is a mod-two quadratic refinement, q+λ is another for every linear λ. On a symplectic basis q₀(x,y) = x·y is one such example. There are 2^(2g) refinements before extra choices. Thus bare pairing does not assign a fermion or boson to each carrier. This does not reopen the in-model framing decision. |
| Conjugation | Reversing a cycle changes its additive label and every signed pairing by a minus sign. The net's modular conjugation provides a separate operator statement. | An inverse in an abelian group does not supply a physical antiparticle state, equal masses, CPT dynamics or cosmological abundances. |
| Interaction | The probe identity constrains E7. Algebraic intersection is integer-valued and bilinear. | A separating curve has zero E7 against every cycle even when other curves cross it. E7 = 0 therefore cannot prohibit local interactions or set scattering amplitudes. Phase 112's length-dependent rate needs more data. |
| Family count | The phase 127 cosets give three groups of four in the octagon prefix. | All twelve differ in homology even modulo two. None form a MASS-1 family. Taking three distinct levels in a common class leaves additional levels available; no occupation law cuts off at three. |

## 5. What would test physics rather than bookkeeping?

For genus two, specify six independently identifiable carriers and a protocol reading their signed class pairings, with no reconstruction from the homology vectors used to generate the answer. Choose four spanning probes in advance, verify A, predict the fifteenth entry from fourteen, then reveal it. Specify errors and sign conventions before the reveal. The project currently gives no physical protocol linking a laboratory measurement to these signed E7 quantities. This is the first missing link. It is logically prior to interpreting a rank failure or fitting an unknown mass function.

The universal-law hypothesis survives only in a limited mathematical sense. Some equations are shared and their outputs vary. No measured law of particle physics has been obtained from those equations. The four-dimensional selection problem remains open.

Run `python -B scripts/phase128_blind.py` from the repository root. An optional output path writes the CSV. Earlier phase labels refer to the internal record, not independent peer review.
