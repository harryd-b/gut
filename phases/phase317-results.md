# Phase 317 | The physical electron

[Plan](phase317-plan.md) · [Calculation](../scripts/phase317.py) · [Tables](../data/phase317/)

**[interpretation] The charged core scatters a long electric wave with the expected Thomson strength. Removing the supplied vector field loses both the static core and the inverse-square electric interaction in the tested theory.** The calculations use three distinct models. No candidate passes the full electron test.

![Calibrated radii and initial force ratios](../data/phase317/electron.png)

## A. Benchmarks and inputs

[interpretation] Use [NIST CODATA 2022](https://physics.nist.gov/cuu/Constants/Table/allascii.txt) for electron mass $9.1093837139\,10^{-31}$ kg, charge magnitude $1.602176634\,10^{-19}$ C, signed electron g factor −2.00231930436092, Thomson area $6.6524587051\,10^{-29}$ square metres and the constants in the script. Require a spin half doublet, conserved signed charge, compatible finite-resolution electric and magnetic response, and an orientation-independent leading force between resting charges. See the [spin audit](phase155-results.md) and [spectroscopy test](phase196-results.md). The action here is classical. Neither a quantum doublet nor the anomalous magnetic moment is computed.

Assign measured charge and mass only to convert the original [161](phase161-equations.md) one-vector solution to physical units. Compare dimensionless scattering before this conversion. Keep the two-vector [314](phase314-results.md) gravity test and the vector-free [315](phase315-results.md) release test separate.

## B. Physical units and mass

[proved] In natural units the original branch has $M=\mu |g|f$, $\ell=|g|/(4\pi f)$, so $M\ell=\mu\alpha$ when the assigned $g^2=4\pi\alpha$. The [204 rest integral](../data/phase204/mass.csv) gives $\mu=2.35188616$. Thus $\ell=6.62747$ fm for electron calibration. This fixes the free stiffness by the chosen mass. Neither mass nor alpha is predicted.

[proved] In 314, $x=4\pi f r$, $\kappa=4\pi G f^2$. The archived radial light speed b and lapse $\nu$ give $N=(b/\nu)^2$. From $1-N=2GM(r)/r$ the enclosed mass in unreduced Planck units is $x(1-N)/(2\sqrt{4\pi\kappa})$. The constraint has nonnegative density, so this bounds the total mass from below.

[interpretation] All ten nonzero-gravity [profiles](../data/phase317/gravity.csv) have nondecreasing enclosed mass to numerical tolerance. At x=80 they already enclose 0.122–0.227 Planck masses, or 2.92–5.42 times $10^{21}$ electron masses. The zero-gravity control admits no such extraction. Rescaling the length axis while keeping ordinary G and those dimensionless profiles fixed cannot cure this discrepancy.

## C. What survives at electron strength?

[proved] On the weak one-vector branch $\kappa=(m_e/m_P)^2/(\alpha\mu^2)$. With regular centre and asymptotic time normalisation, the [169 constraint](phase169-equations.md) gives $-\log\nu(0)=\kappa\int F_y^2\,dy$ for $y=\log x$. The first-order coefficient uses the flat profile assuming a smooth continuation.

[interpretation] The [calibration](../data/phase317/units.csv) gives $\kappa=4.34\,10^{-44}$ and central rate deficit $1.35\,10^{-43}$. This perturbative estimate avoids subtracting nearly equal floating point numbers. The charged solution exists already in flat space. Its dilation energy has the form $aR+b/R$ with both coefficients positive, a size minimum. This limited stability check does not establish stability in every mode. Removing the vector eliminates b. Phase 315 also excludes a regular isolated static spherical neutral seed at positive gravity. These results constrain ordinary gravity in these actions, leaving other microscopic time laws untested.

## D. Where are charge and energy?

[interpretation] Re-solved the unrotated profile and integrated the two positive energy terms from 204. The [radii](../data/phase317/radii.csv) converge within two parts per million on doubling the log mesh. The static charge RMS is 2.789 fm under the chosen calibration.

| Fraction | Charge radius (fm) | Total energy radius (fm) |
|---|---:|---:|
| 50% | 2.421 | 3.973 |
| 90% | 3.913 | 14.640 |
| 99% | 6.054 | 140.957 |

[proved] Outside the core $q\to1$, giving residual Maxwell energy $1/(2x)$ to leading order in the dimensionless energy integral. This alone gives a 99% radius of $\ell/(0.02\mu)$, about 141 fm. The static sigma tail $F\sim C/x^2$ contributes only order $x^{-3}$ to the remaining energy. All radii scale with the same length. These are distinct distributions without three independently selected scales. The extended energy here gives no evidence of an independent guiding wave. The [196](phase196-results.md) rotating approximation is a different state. Its magnetic factor 1.4555 and extra hydrogen shift remain unresolved.

## E. Scattering by the charged winding

[interpretation] Solved the [177 polar system](phase177-derivation.md) at j=1 with no external force on the core. The two angular sigma eigenchannels have orbital orders 0 and 2, the electric wave order 1. Start regular columns with powers 1,3,2 and their leading canonical derivatives. Repeated QR changes only their basis. Match the regular subspace to incoming and outgoing free waves using the canonical Wronskian. With outgoing normalisation $\exp(ikx)$ the free S diagonal is $(-1,-1,1)$. Send in the electric channel. Here $k=\omega\ell$ with c=1.

[proved] With the standard [spherical electromagnetic cross section convention](https://www.das.uchile.cl/~simon/docencia/as701_2025a/as701_article_D.pdf), the electric dipole contributes $6\pi\ell^2|(1-S_{EE})/2|^2/k^2$. Divide by $\sigma_T=(8\pi/3)(\ell/\mu)^2$ to obtain $[3\mu|1-S_{EE}|/(4k)]^2$. Neither measured alpha nor the electron mass enters this ratio. Conversion is the sum of outgoing sigma flux fractions for this incident partial wave.

| k | Wave quantum energy / rest energy | Elastic dipole / Thomson | Conversion |
|---:|---:|---:|---:|
| 0.0001 | 0.00583 | 0.999607 | 3.07 × 10⁻¹⁸ |
| 0.0005 | 0.0291 | 0.999984 | 1.92 × 10⁻¹⁵ |
| 0.001 | 0.0583 | 0.999996 | 3.07 × 10⁻¹⁴ |
| 0.01 | 0.583 | 0.999988 | 3.07 × 10⁻¹⁰ |

[interpretation] The [44 wave runs](../data/phase317/waves.csv) support a unit low-frequency ratio. At 0.0005 the two finest core resolutions give 1.000021 and 0.999984. At 0.0001 their difference rises to 0.00093. The coarse result there is 1.01559. Do not interpret that drift as physical structure. Doubling the fine matching radius from 128 to 256 moves the ratios by less than $8\,10^{-12}$. Free-wave, flux and reciprocity errors stay below $10^{-8}$. These are numerical checks, not a rigorous zero-frequency extrapolation. This is a linear classical partial wave calculation, excluding quantum recoil, spin and other multipoles. It tests the consistency of the supplied current with the independently integrated mass.

## F. Remove the electromagnetic field

[proved] In flat space two compact neutral maps at rest with disjoint supports have vacuum data on the intervening plane. The initial stress flux there vanishes. Changing degree cannot alter this. Local evolution cannot carry a signal through the gap instantaneously.

[interpretation] Give the neutral model a second opportunity by allowing a pre-existing, decaying static exterior. Linearising the spherical map gives $r^2F''+2rF'-2F=0$, so the decaying branch has angular components $\pi_a=e C R_{ai}x_i/r^3$ with degree label e and proper rotation R. Use the sum of two such tails translated to $z=\pm d/2$ only in the weak exterior. C is arbitrary, small compared with $d^2$. The orientation sign describes the chosen hedgehog continuation. Topology does not require this tail.

## G. Release from rest

[proved] The initial rate of change of right-half-space momentum is the integral of $T^{zz}$ on the midplane. For the scalar gradients P and Q of the two tails, keep the cross stress $f^2(2P_z\cdot Q_z-P:Q)$. Each gradient is proportional to $(I-3nn^T)/r^3$. Rescaling the plane by d gives $d^{-4}$ after integration. The electrostatic cross stress has the opposite tensor sign and fields falling as $r^{-2}$, giving $d^{-2}$. Positive means outward for the right half.

[interpretation] Integrated over the entire plane with 48 and 96 Gauss nodes after radial compactification. For rotation by pi around x the azimuthal average of the rotation matrix is $\mathrm{diag}(0,0,-1)$. The [release table](../data/phase317/release.csv) uses unit tail amplitudes with stiffness factored out, or unit radial electric amplitudes for the control. Absolute strengths across these normalisations are incomparable.

| Like signs | Scaled longitudinal force |
|---|---:|
| Compact neutral | 0 |
| Aligned neutral tails, leading order | 0 within numerical error |
| Half turn about separation axis, neutral | $+48\pi f^2 C^2/d^4$ |
| Half turn about transverse axis, neutral | $-24\pi f^2 C^2/d^4$ |
| Maxwell control, charges of magnitude g | $+g^2/(4\pi d^2)$ |

[interpretation] Reversing either sign reverses each cross term. In the neutral case rotating a core can also reverse it. These are leading initial momentum transfers including field momentum. They do not give two core trajectories. No stable neutral particle was supplied to justify dividing this flux by a particle mass.

## H. Decision

[interpretation] The one-vector core passes a new classical scattering consistency check while taking its electric field and charge from the action. Its unrotated size, unresolved spin and earlier rotating spectroscopy prevent an electron identification. The strongly warped branch fails the mass test. Neutral compact data have no initial electric interaction, and ordinary angular tails have the wrong force law.

[conjecture] A replacement must explain how a distant sphere detects a signed, orientation-independent flux while allowing a persistent light core. A useful discriminator is the flux through nested spheres for isolated opposite windings with identical energy, derived directly from a proposed microscopic equation. Simply assigning a Gauss law repeats the charged control. Check this before attempting to compute alpha.

Run `python -B scripts/phase317.py` from the repository root with NumPy, SciPy and Matplotlib.
