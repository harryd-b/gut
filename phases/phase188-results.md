# Phase 188 | Can the charged winding represent the electron?

[Plan](phase188-plan.md) · [Calculation](../scripts/phase188.py) · [Shape bound](../scripts/phase188_bound.py)

**The literal static charge interpretation fails the hydrogen test.**
Fixing the elementary charge and electron mass gives an RMS electric
radius of 2.78854 fm. If its slope enters ordinary hydrogen as additional
electron structure, the predicted extra 2S minus 2P shift is +1.520 MHz.
Even assigning the entire inferred proton-size contribution to the electron
would allow only about +0.136 MHz at leading order. This conclusion assumes
the remaining atomic physics is unchanged. No relativistic quantum electron
current has yet been obtained from the model.

![Static intensity and conditional atomic contributions](../data/phase188/electric.png)

## From winding to a scattering amplitude

Use the [Phase 161](phase161-results.md) profile F, dimensionless radius x,
and normalized enclosed charge C = (π−F+sin(2F)/2)/π. Reversing the
charge leaves this normalized distribution unchanged. In units with c = 1
the physical radial scale is ℓ = α I ℏc/(2m_e) = 6.627475 fm. The
dimensionless energy integral I is 4.70377231. For momentum transfer Q,

    G(Q) = ∫ sinc(Qℓx/(ℏc)) dC(x),      sinc(z) = sin(z)/z,
    G(Q) = 1 − Q² R²/(6(ℏc)²) + O(Q⁴).

Angular averaging gives the sinc kernel. The [profile checks](../data/phase188/profile_checks.csv)
repeat the boundary solve on x from 0.00005 to 80 and 0.00001 to 160.
Integrate dC/dlog x = −2 sin²(F) (dF/dlog x)/π. Before normalization
the fine integrated charge differs from unity by less than 3e-12. The
direct moment and extrapolated small-Q slope give 2.788540361 fm
to within 1e-9 fm of each other. [Quadrature comparisons](../data/phase188/quadrature.csv)
between domains and between linear and log radius differ by less than
4e-12 in G at test points. These are numerical checks within the static model.

For a point probe scattering from a fixed external Coulomb potential in
the first Born approximation, one extended source multiplies the amplitude
by G. The [intensity ratio](../data/phase188/electric.csv) is its square.

| Loss relative to a point source | Q in MeV/c | Q divided by electron mass times c |
|---|---:|---:|
| 1% | 12.29 | 24.05 |
| 10% | 39.90 | 78.09 |
| 50% | 103.38 | 202.30 |

The [thresholds](../data/phase188/thresholds.csv) are already far outside
a safe negligible-recoil regime for a free electron. The first sampled
sign change gives a zero near 339.82 MeV/c. A diffraction zero carries
no evidence for an excited state. These numbers characterize the static
profile. Predicting electron scattering requires relativistic current
matrix elements, including spin, recoil and radiative effects.

For context [Bourilkov's LEP2 analysis](https://arxiv.org/abs/hep-ph/0002172)
reported a 95% upper limit of 2.8 × 10⁻¹⁹ m under its electron form-factor
ansatz. Its radius scale is roughly ten thousand times smaller. Applying
that confidence level to this winding would require a matching collider
amplitude. We have made no such fit.

## A low-momentum check with an actual atom

Assume a new spin-independent electric contribution on top of point-electron
QED, with no compensating contact interaction, new proton physics or changes
to the other terms used in spectroscopy. Multiplication of the electron and
proton electric factors in the attractive Coulomb kernel adds their squared
radii at leading order. In position space the change in potential is

    δV = (2π/3) α ℏc (R² + r_p²) δ³(r).

The 2P wavefunction vanishes at the origin and |ψ₂S(0)|² = 1/(8π a³)
for reduced-mass Bohr radius a = 52946.54 fm. This gives
0.1954844 MHz per fm² for the 2S minus 2P interval. The constants are
the [2022 CODATA central values](https://physics.nist.gov/cuu/Constants/).
For an independent check, distribute charge over shells of radius r.
Inside each shell, at separation s, the potential change relative to a
point source is α ℏc (1/s − 1/r), and outside it is zero. Integrating
against the full Schrödinger 2S and 2P densities gives 1.519974 MHz,
compared with 1.520078 MHz for the contact term. This is first-order
electrostatic perturbation theory, without a new QED matching calculation.

[Bezginov et al. (2019)](https://doi.org/10.1126/science.aau7807) inferred
0.833 ± 0.010 fm from ordinary hydrogen. The 0.13564 MHz used here is the
corresponding leading size term, not the measured total Lamb shift.
[Antognini et al. (2013)](https://doi.org/10.1126/science.1230016) inferred
0.84087 ± 0.00039 fm from muonic hydrogen. Assuming that determination
is unchanged, adding the winding gives an apparent radius of 2.91256 fm
in ordinary hydrogen. Even allowing any nonnegative proton squared radius
cannot fit the central value, since it would require −7.082 fm².
See [atomic results](../data/phase188/hydrogen.csv). No significance
or model-independent electron radius limit is extracted here.

## Can a different geometry rescue it?

This follow-up extends the [Phase 155 support test](phase155-results.md)
to RMS radius, including extended tails. Assume a positive unit-normalized
charge distribution ρ after factoring out the overall sign, Maxwell
electrostatics, and nonnegative remaining energy. At fixed second moment
R² about the centre, a uniform solid ball of radius b = √(5/3) R
minimizes electric energy. To see it, omit the factor α ℏc. The ball's
potential equals (3b²−r²)/(2b³) inside and 1/r outside. Outside it
lies above the continued quadratic, since (r−b)²(r+2b) ≥ 0.
The integral of the quadratic against the difference of the two densities
vanishes by normalization and equal second moment. The cross term with
the ball potential is therefore nonnegative. The self-energy of the
difference is also nonnegative by the Maxwell field square. This proof
does not require the competing shape to be spherical.

    U_E ≥ (3/5)^(3/2) α ℏc / R.

The ball has energy 3α ℏc/(5b). With all 0.511 MeV available for
electric energy the [minimum radius](../data/phase188/bounds.csv) is
1.30966 fm. At 0.853 fm, two quoted hydrogen errors above the central
value and assigning all size to the electron, the field alone would cost
at least 0.78457 MeV. Phase 161 also balances gradient and electric
energy by stationary dilation. With half the mass available, the minimum
is 2.61932 fm. Stiffness is already fixed once charge and mass are given.

The atomic comparison to these floors assumes a compact source on atomic
scales with the leading contact interpretation. The energy inequality
itself has no such small-size requirement. Mixed-sign densities, binding
terms of indefinite sign, and quantum current matrix elements require
separate treatment. No change of one-sign classical shape alone resolves
the compact-source conflict under the stated assumptions.

## Can incoming radiation excite the configuration?

Use [Phase 168](phase168-results.md) and [Phase 177](phase177-results.md)
with the same length calibration. Multiplying the complex frequencies by
ℏc/ℓ gives the following [energy equivalents](../data/phase188/poles.csv).

| Mode | Real part in MeV | Amplitude damping scale in MeV |
|---|---:|---:|
| Radial breathing | 41.52 | 24.29 |
| Electric quadrupole | 94.60 | 10.94 |

The radial sector has no transverse Maxwell monopole. The quadrupole
does couple to incoming electromagnetic radiation. By reciprocity of the
previous flux-normalized scattering matrix, sum its two reverse conversion
probabilities to obtain the [electric incident channel](../data/phase188/conversion.csv).
At the sampled delay maximum k = 3.175, 61.36% converts to the two sigma
channels. The largest sampled conversion is 76.26% at k = 3.375.
This establishes classical excitation and conversion in a specified partial
wave. Both characteristic energies far exceed the imposed rest energy.
A freely recoiling quantum target and an inclusive collision cross section
are outside this linear calculation.

## Decision and reproduction

Retire the direct identification of this classical winding density with
the electron's extra electric structure. The next physical question is
whether the project's conserved current actually yields the same low-Q
coefficient between normalized moving one-charge states. Check for an
existing quantized state, spin assignment and matching prescription before
introducing new parameters. Charge normalization by itself fixes G(0)
and leaves the slope undetermined.

Run with Python, SciPy, NumPy and Matplotlib from the root.

~~~powershell
$env:OPENBLAS_NUM_THREADS=1
python -B scripts/phase188.py repeat188
python -B scripts/phase188_bound.py repeat188
~~~

A clean archive of ce86c12 reproduced all eight parsed CSV tables exactly.
