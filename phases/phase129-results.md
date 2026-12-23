# Phase 129 — Testing a phase without unwrapping it

23 December 2026 · Unrefereed · [Plan](phase129-registration.md) · [Physical correspondence audit](phase129-candidates.md) · [Simulation](../scripts/phase129_phase.py) · [Measurements and predictions](../data/phase129.csv)

**Decision.** A calibrated commutator phase gives a falsifiable modular consistency test for the project dictionary. This is a simulated readout under an added representation assumption. None of the five candidates establishes a correspondence to a measured elementary-particle quantity.

## The test

Let K be integral signed intersection and suppose the measured relative phase is exp(2πi K/p) with a common known prime p. This scale is a test choice. If using the conditional continuous lines from the audit, it would require tsQᵢQⱼ = 2π/p or equivalent calibrated factors. The project has no evidence for this setting in nature.

Phase 128's rank bound survives reduction modulo p because all larger minors vanish integrally. With four reference cycles spanning homology modulo p, let A be the alternating matrix of their six mutual readings and b,c their columns of pairings against two additional cycles. If A is invertible modulo p, elimination gives

    k₅₆ = −bᵀ A⁻¹ c  mod p.

Thus fourteen calibrated phases predict the fifteenth, with no need to choose an integer lift. If A is singular, abstain. At p = 2 reversal loses its sign. At p = 3 residues 1 and −1 are distinct, but K and K+3 still coincide. Three is the smallest prime retaining sign and has no interpretation here as a generation count. Only a prior bound such as |K| ≤ 1 would make this a unique signed integer at p = 3.

## Simulation

Use two three-level systems, one for each symplectic pair of coordinates. Define Z|j⟩ = exp(2πij/3)|j⟩ and X|j⟩ = |j+1 mod 3⟩. For a cycle vector v use the tensor product of Z^a X^b over its coordinate pairs (a,b). Then ZX = exp(2πi/3)XZ gives exactly the required commutator. The simulated signal is the complex overlap of the two orders on a normalised state. The prediction function receives only the first fourteen residues. The generator has the vectors and builds the relation into the operators. This tests the extraction, not the truth of the physical premise.

Using the first four saved Bolza rows as probes (determinant magnitude one) and all 28 unordered pairs among the next eight, all 28 phases were recovered. Ten had residue zero, six had residue one and twelve had residue two. The rows share probes and are not independent experimental observations.

* Add one extra symplectic pair with coordinates zero on the probes and complementary unit entries on the last two cycles. All fourteen inputs stay fixed and the withheld residue increases by one. The check detects this higher-genus example, not every extra handle.
* Multiply a probe by three and the solver abstains. Add three times a probe vector to a target and all phases remain identical, demonstrating aliasing. Binary phases cannot distinguish reversal.
* In a finite-dimensional model of dimension d, taking determinants of UV = F VU implies F^d = 1. The nine-dimensional model cannot implement an arbitrary continuously varying central phase exactly. It tests a discrete setting only.

## Shot-noise check

Independent ±1 draws per quadrature with the ideal expectation. Nearest third root decoding, abstaining on ties and singular matrices. Each trial redraws all fourteen inputs. Predictions are checked against noiseless withheld labels. Seed 129, 100 trials per pair. This excludes drift, gate errors, readout bias and uncertainty on the final reveal.

| Shots per quadrature per input | Correct | Wrong | Abstain |
|---:|---:|---:|---:|
| 4 | 2014 | 138 | 648 |
| 8 | 2723 | 24 | 53 |
| 16 | 2800 | 0 | 0 |
| 32 | 2800 | 0 | 0 |
| 64 | 2800 | 0 | 0 |

Zero observed errors is not a guarantee. A 16-shot prediction here consumes 448 individual draws before testing the withheld phase.

## What remains open

Require an independently specified operation for each carrier before looking at any pair readings. Show that changing the representative within a class preserves the phase, that concatenation multiplies it, and that reversing a path conjugates it. Demonstrate relative-order interference and a common calibration without programming the desired K entries or homology coordinates into the apparatus. Then lock the probe choice and uncertainty rule and predict the held-out phase. A pass alone would establish compatibility with low rank, not uniqueness of a surface, genus or underlying physics. A simulator programmed from homology cannot close this gap.

Reproduce from the repository root with Python and NumPy using `python -B scripts/phase129_phase.py`. Supply an optional CSV path to export the twenty-eight cases. The probe order is fixed by the saved archive, not a canonical ordering of degenerate lengths.
