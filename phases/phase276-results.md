# Revised Phase 276 | Does one crossing select α?

[Plan](phase276-plan.md) · [Data](../data/phase276/) · [Earlier phase test](phase246-results.md) · [Longitudinal spectra](phase275-results.md)

**A common time unit cancels exactly. The relative phase remains undetermined.** In the canonical model it varies with separation, direction and how arrival is measured. Even fixing the conditional dynamics and the mutual information between the two source signs permits different modular phases. The calculation uses no measured fine-structure constant.

![Arrival times and held phases on the open strip, followed by three choices of square source weights](../data/phase276/phase.png)

## A. Two candidate modular clocks

The model retains the bounded link flux, mobile signed charge and dynamical face orientation of Phase 275. Use matter fugacity 1/2, unit link and face rates, flip rate g = 1 and angle θ = π/4 unless varied. All times and energies use the same generator units with ℏ = 1.

**Reduced charge records.** In the vacuum embedding |F,q,spin⟩ trace out the links, spins and all charges except the two endpoints. Gauss's law fixes q given F, so the resulting density is diagonal with probabilities p(a,b), a,b in {−1,0,1}. All nine entries were positive. The coefficient of the sign product in the four charged entries of −log p is

$$
J_{\rm rec}=-\tfrac14\log\frac{p(+,+)p(-,-)}{p(+,-)p(-,+)} .
$$

This cancels additive one-site terms and vanishes on the product of the marginals. On the five-rung ground state it ranges from 0.94283 across the first rung to 0.04973 at the far opposite corner. Both charge observables commute with this generator. Their retarded response under this reduced flow is identically zero. Multiplying this coefficient by a crossing from a different clock would require an independent conversion.

**Full Gibbs clock.** Extend the space by source labels a,b = ±1. Put the model Hamiltonians H_ab in separate blocks, with an additional source-free block for the reference receiver. In the common faithful Gibbs state K = βH + log Z, so Hamiltonian time t = βs for modular parameter s. Denote the minimum energy in a block by E_ab. Charge conjugation gives

$$
J_H=\tfrac14(E_{++}+E_{--}-E_{+-}-E_{-+})
=\tfrac12(E_{++}-E_{+-}),\qquad J_K=\beta J_H .
$$

Equivalently J_H is half the difference of the two connected pair energies after single-source subtraction. It removes the part even under reversing one source. We report the signed generator phase J_K s. The four-branch phase contrast is four times this value, with the opposite sign for Schrödinger amplitudes. The sources are held in place throughout. No preparation or switching phase is included.

A relative phase is operational only if the algebra allows coherent comparison between source branches. Fixed-source dynamics supplies no such operation. If only block-diagonal observables are allowed, adding constants to individual blocks of K has no effect on any measured flow within them.

## B. A response interval on the same geometry

At site 0 apply an infinitesimal impulse of the centred local charge q or the occupation q². Measure the commutator with the same observable at site j, normalising both by their own standard deviations. Record the first time its magnitude reaches 20% of its maximum over [0,8]. Controls use 5%, 50%, absolute 0.01 and a shorter [0,4] window. Relative thresholds use future peaks and hence are retrospective diagnostics.

For finite matrices a nonzero commutator signal is analytic in time and cannot vanish on a whole initial time interval before turning on. There is no exact positive front time by this criterion. A threshold is a model-dependent proxy. These tests do not address a continuum causal limit.

We used full conditional Gibbs responses on the two- and three-rung strips at β = 0.5, 1, 2. At β = 1 we also put the external charges in place. For the far opposite corner of three rungs the 20% times are 1.87612 in the source-free block, 1.69117 for opposite signs and 1.66447 for like signs. The signs alter the receiver dynamics. The larger five-rung strip and cube use vacuum ground-state responses, not a finite-temperature modular calculation. A pure ground state has no faithful logarithm on the full algebra.

## C. Forming the dimensionless phase

For the common Gibbs choice the candidate is

$$
\Phi_{20}=J_K\,s_{20}=(\beta J_H)(t_{20}/\beta)=J_H t_{20}.
$$

At β = 1 on a square edge J_H = 0.00233750 and t₂₀ = 0.10067218, giving 0.0002353214 radians. Under H → λH and β → β/λ the state stays fixed. The same calculation gives

| λ | β | Hamiltonian time | J_H | Phase |
|---:|---:|---:|---:|---:|
| 0.25 | 4 | 0.402689 | 0.00058438 | 0.00023532 |
| 1 | 1 | 0.100672 | 0.00233750 | 0.00023532 |
| 4 | 0.25 | 0.025168 | 0.00935001 | 0.00023532 |

The observation window was rescaled with time. Changing β alone changes the state. At fixed H the phases at β = 0.5 and 2 are 0.00024184 and 0.00022883 respectively.

## D. Transfer between separations and geometries

The following ground-state diagnostics combine a held energy and a response from the same model. Their interpretation as an intrinsic modular phase remains conditional.

| Geometry and receiver | Edge distance | t₂₀ | Signed phase in milliradians |
|---|---:|---:|---:|
| Five rungs, across first rung | 1 | 0.09480 | +0.04735 |
| Five rungs, along first leg edge | 1 | 0.09802 | +0.14213 |
| Five rungs, first diagonal | 2 | 0.67164 | −0.75996 |
| Five rungs, two steps along leg | 2 | 0.84116 | +0.55609 |
| Five rungs, far same leg | 4 | 4.69204 | +0.04929 |
| Five rungs, far opposite leg | 5 | 3.45518 | −0.42630 |
| Cube edge | 1 | 0.09802 | +0.23171 |
| Cube face diagonal | 2 | 0.52821 | +0.21059 |
| Cube body diagonal | 3 | 1.42585 | −0.68964 |

Even absolute values span a factor of 16 on the five-rung strip. The cube's first two values are close, but the third differs in magnitude and sign. For the five-rung charge probe, fitting t = d/v through the origin gives v = 1.439 with relative residual norm 35%. The fitted speeds at 5% and 50% are 2.028 and 1.046. The far same-leg time changes from 4.692 to 1.360 when the window is shortened. Switching from charge to occupation changes the first leg-edge time from 0.0980 to 0.5840. A single causal speed has not been identified.

At β = 1 on a square edge, varying g from 0.5 to 1 to 2 changes the phase in milliradians from 0.1332 to 0.2353 to 0.3273. At θ = 0 the held interaction vanishes while the receiver still responds. At θ = π/2 it gives 0.4614 milliradians. These comparisons keep the graph and its local state counts fixed.

## E. Can information capacity select the phase?

Two different information measures matter here. The observed charge labels have a nine-entry joint record capacity log 9 nats. The external source signs instead have four joint labels. Neither measures a rate. On the β = 1 square edge the charge mutual information is 0.05759 nats, or 2.62% of log 9. Even with θ = 0 it is 0.05643 nats. Ordinary Gauss correlations survive when the held energy vanishes.

As a conditional Planck-area test, assume a capacity A/(4ℓ_P²) nats and assign 12, 24 or 48 Planck areas. These are illustrative budgets, with no geometric identification of a screen in the ladder. All three fit the nine charge records. The same information then occupies 1.92%, 0.96% or 0.48% of the budget, with identical dynamics. Neither area nor saturation follows from the model.

**A stronger ambiguity survives at fixed capacity and fixed source-sign mutual information.** Write a faithful block state as ρ_ab = p_ab exp(−βH_ab)/Z_ab with p_ab the source weights conditional on having a pair. The lowest modular eigenvalue in each block is βE_ab + log Z_ab − log p_ab up to a common constant. Reweighting the blocks preserves every conditional response. With p_ab proportional to Z_ab the two logarithms cancel. Equal weights retain the log Z_ab term. Swapping the like and unlike weights merely permutes one sign label in the probability table, preserving its mutual information and entropy while changing its contribution to the modular contrast.

| Square edge at β = 1 | Sign mutual information, nats | Modular phase at the same t₂₀, radians |
|---|---:|---:|
| Common Gibbs weights | 0.00286748 | +0.00023532 |
| Equal weights | 0 | −0.00739949 |
| Swapped weights | 0.00286748 | −0.01503429 |

These are distinct stationary states. Only the first is Gibbs for the stated unshifted full Hamiltonian. This is a counterexample to selection by conditional flows and information capacity alone. The unequal values cannot be treated as alternative measurements of a single constant.

## F. Decision

The model establishes clock-unit cancellation, a charge-sensitive energy and finite operational response times. It does **not** derive α. Before interpreting a phase as a coupling the theory needs a physical operation comparing the source branches, a state or action fixing their relative normalisations, and propagation with a stable crossing prescription. An area bound alone supplies none of these. A direct next test is a neutral mobile pair with coherent alternative paths in one fixed total-charge sector, reading interference and visibility after recombination. This would avoid assigning relative phases to disconnected sectors by hand.

## Reproduction and checks

Use Python, NumPy, SciPy and Matplotlib from the repository root. The five-rung and cube energies come from Phase 273 profiles and Phase 272 components. The vacuum energies were rechecked. The three-rung sparse calculation and independent dense spectra agree on J_H within 10⁻¹⁰.

~~~powershell
$env:OPENBLAS_NUM_THREADS=1
python -B scripts/phase276held.py
python -B scripts/phase276thermal.py
python -B scripts/phase276charged.py
python -B scripts/phase276capacity.py
python -B scripts/phase276check.py
~~~

The 165 versus 200 Krylov step check differs by less than 10⁻¹² on the sampled ground response curves. The square charged response was also checked by direct matrix exponentiation at t = 1. Changing the grid spacing from 0.005 to 0.01 moved 20% arrival estimates by less than 0.00005. Window and threshold choices dominate that numerical error.

L = 0 denotes the cube. Strip endpoints alternate legs, starting at site 0. Field 1 means charge, field 2 means occupation. Thermal step is θ in units of π/4. The transfer table's clock values 0 through 4 denote 5%, 20%, 50%, absolute 0.01 and the shorter 20% experiment. Traces are saved every fourth time sample. Signed phases in the CSV files are in radians.
