# Phase 127 — Which data survive a change of geometry?

23 December 2026 · Unrefereed audit · [Plan](phase127-128-registration.md) · [Code](../scripts/phase127_shared.py) · [Counts](../data/phase127.csv)

**Result.** The protected part is smaller than the complete record. A marked intersection identity survives, but identities of the lowest carriers, ties and individual rates need not. The first twelve octagon vectors have a striking three-part pattern. It does not satisfy MASS-1's definition of three generations.

## Dependency register

This reads the [adopted dictionary](phase106-synthesis-dictionary.md) with later amendments, not an independent verification of the previous AI reviews. Hold fixed a common nonzero charge Q, orientation conventions, the current net, and curvature −1 unless stated. A marking identifies cycles across metrics. Ranking by rate is a different operation.

| Reading | What survives | What is supplied or can vary |
|---|---|---|
| E1, interval-local erasure | D/Q² = ℓ/(2π). Same carrier charge ratios are quadratic. | ℓ, D, order and multiplicities vary. Globally compensated profiles give zero. |
| E2, E6 | For specified axes the signed crossing coefficient is topological under continuous transport preserving endpoint order. | Which lifts are selected matters. A quotient class is not one pair of axes. Phase-only access can discard integer data. |
| E7 | Signed intersection of marked oriented cycles, after dividing by Q₁Q₂. Rank of the full form is 2g. | Genus changes rank. Different crossings can cancel. Forgetting markings or replacing a cycle by a rank slot changes the question. |
| E3, spin and exchange | Within the phase 117–118 zero-mode and framing assumptions the D-MS scheme is selected. The unframed spin exponent is ±Q²/2. | Choice of representation, orientation and winding matter. The numerical relation q = Q/√(2π) is a conversion, not charge quantisation. |
| E4, E5 | Total charge, cancellation criterion in its exact local domain and conjugate sign survive. | Fusion costs depend on length. Conjugation does not calculate an antiparticle abundance. |
| Phases 107–110, 115 | Exact local orbit obstruction for nonzero charge in the project model, with neutral smooth same-axis cancellation. | No transition rate or absolute unit. Phase 109 retains faithfulness and unit inputs. |
| Phases 111–114, 119 | The phase 112 pair rate divided by the single-axis rate is (1+σQ₂/Q₁)² for its specified channel and representatives. Ordered winding data retain discrete history labels. | Crossing angles and product lengths vary. Phase 111's product selection and phase 114's stiffness bound remain blocked. Phase 119's braid interpretation remains conditional. |
| Nonabelian branches | Three-species singlet index and the SU(2) level-two channel coefficients are conditional algebraic results. | Species count, algebra, level and transplantation are extra inputs. The two candidate channel shifts scale with length. |
| Phases 116–119 | h = Q²/(4π) and oscillator level differences belong to the chosen conformal representation. | CAS-1 failed. Weight is not a measured energy. M(ℓ), absolute scale, occupation and genus remain unspecified. |
| Counting and dimension | At fixed curvature the full primitive counting exponent in D/Q² units is 2π. The simple-only power is 6g−6. | Population, curvature unit and genus matter. See [phase 123](phase123-U-universality.md). Neither count applies automatically to detected particles. |
| Four-dimensional inputs | The ordinary tower map ties the contractible fillings of [phase 120](phase120-EXOTIC-boundary-states.md). | [Phase 122](phase122-X-excitations.md) has different conditional curvature infima. No filling-to-surface map identifies either with Q, ℓ or E7. |

## Numerical test

For each sample take primitive unoriented carriers ordered by increasing E1 at fixed charge. Include all ties at row twelve. Reconstruct the signed class pairing K from the integral probe readings R. In the saved symplectic frame K = R Ω Rᵀ. Changing orientation negates the corresponding row and column. The higher-genus calculation instead uses generator coordinates and their diameter intersection form.

| Input | Shortest multiplicity | Rows through tie | Distinct rates there | Rank K | Nonzero unordered pairs |
|---|---:|---:|---:|---:|---:|
| Bolza | 12 | 12 | 1 | 4 | 36 |
| Each of twelve deformed octagons | 1 | 12 | 12 | 4 | 36 |
| Regular decagon, genus 2 | 5 | 15 | 3 | 4 | 65 |
| Regular 12-gon, genus 3 | 6 | 18 | 2 | 6 | 66 |
| Regular 16-gon, genus 4 | 8 | 24 | 2 | 8 | 104 |

The decagon includes a pairing of magnitude two in its complete prefix. Unequal row counts matter. The comparison refutes a universal shortest-level multiplicity and illustrates different prefixes. It does not estimate how common any pattern is. For g = 3,4 use regular 4g-gons with opposite edges paired, interior angle π/(2g) and one vertex cycle. Euler characteristic is 2−2g. Searches to length 7.2 with a 9% enlarged displacement bound reproduced all 120 and 104 rows respectively up to signs and order within ties. The underlying enumerator uses floating point. See [phase 125](phase125-results.md). Only the integer checks on the supplied rows are exact.

## A three-way split that fails the generation test

The following is a post hoc diagnostic. In all thirteen octagon records the same twelve vectors appear up to sign and permutation. Every row of K has six nonzero entries of magnitude one. Direct multiplication gives K³ = −18K. This identity describes these rows, not a law for all genus-two surfaces.

Reduce the vectors modulo two in the common four-probe frame. They are **twelve distinct residues**. The missing residues are 0000, 1001, 0110 and 1111. They form a two-dimensional isotropic subspace H. The twelve observed residues are exactly the three nonzero cosets of H, each containing four. This partition transports under any integral symplectic basis change. No canonical names for the three cosets follow.

[MASS-1(b)](phase106-MASS1-conjecture.md) requires common homology. Even allowing reversal, equal integral classes would have to agree modulo two. Accordingly **no two of the twelve qualify**, within or across these groups. The pattern 3 × 4 is not evidence for three generations.

## Looking for actual candidates

For each nonzero probe vector up to sign, count distinct rate blocks occupied rather than counting equal-length copies. Complete the tie block at the first class reaching the specified count. This is a necessary homology and length test, with compatible charge, framing and orientations still to be chosen. It does not populate any slot.

| Geometry | First prefix with two distinct rates in one class | First prefix with three |
|---|---:|---:|
| Bolza | 120 (block 5) | 220 (block 9) |
| Deformed octagons | 65–98 | 185–198 |
| Decagon | 55 | 300 |

A three-rate example does not predict exactly three. Phase 110 already supplies arbitrarily many candidates in a nonzero class. Neither the choice of twelve nor the larger cutoff is a physical detection threshold.

**Reproduce** with Python and NumPy/SciPy from the project root. Run `python -B scripts/phase127_shared.py` for the audit or supply a CSV output path. O means Bolza, D the decagon, and A/B are the paths in [phase 126](phase126-results.md). The two signs of A are mirror related. No physical observations enter.
