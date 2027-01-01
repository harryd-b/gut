# Phase 156 | Can one charged resonance predict electron mass, spin and magnetic response?

Base [155](phase155-results.md). Mass is a required independent result.
Keep one candidate, one vacuum, one spacetime evolution and one set of
couplings throughout. Solve first at zero external field. Track partial
results separately if the full identification fails.

## 1. Freeze the inputs and expose the scale

Before scoring, record every dimensionful input, charge convention,
boundary condition, counterterm and freely adjustable coefficient.
Audit [118](phase118-SEC1-energy-column.md), [151](phase151-dynamics.md),
[152](phase152-results.md) and [154](phase154-results.md) for a physical
energy or length determined independently of the electron. Allow an
explicitly disclosed outside scale as a conditional test. Check whether
it was itself inferred using the electron mass.

Exclude measured electron mass, Compton wavelength, Bohr magneton,
electron magnetic moment, fitted radius, chosen clock rate and arbitrary
sector energy shifts as sources of the prediction. Re-expressing an
electron datum in other units counts as reuse. Distinguish dimensional
analysis, a dimensionless ratio, and a prediction in MeV.

## 2. Derive rest energy and check inertia independently

Find a finite-energy charged solution or dressed charged spectral edge.
Include field, interaction, constraint and boundary terms once. Define
the common vacuum subtraction and treatment of soft radiation. If only
a classical solution is available, label its energy accordingly.

Vary size and shape at fixed derived charges. Test for collapse,
dispersion and lower charged channels. If an orientation rotor emerges,
derive its inertia and energy offset from the same action. In particular
adding C to every rotor level preserves its spin, level differences
and magnetic splitting. Determine what fixes C relative to the vacuum.
Do not identify a rotational spacing with rest energy by assumption.

With E(p) the vacuum-subtracted lower edge at total spatial momentum p,
compute independently

    m_rest = E(0)/c²
    (m_inertial⁻¹)_ij = ∂²E/∂p_i∂p_j at p=0.

Require an isotropic curvature δ_ij/m_rest. Use the stress tensor for
moving solutions or an independent translation spectrum. Check both
momentum signs and multiple directions, and test E²−c²|p|² for constancy.
Imposing relativistic dispersion with a free parameter is a control.
For numerical work freeze grid, residual, tail and momentum tolerances
before scoring. If a rescaling changes the mass with all registered
dimensionless observables intact, exhibit the family and identify the
missing scale equation.

## 3. Derive the physical spin states

Establish that spatial rotations move the same charged configuration.
Compute the phase on small closed loops of orientations and integrate
its curvature over the sphere. Compare degree one with degree three,
which has the same full-turn sign. Require a same-charge spin doublet,
the spatial rotation algebra and a reason the lowest representation
is selected. Keep the assumed rotor of Phase 155 as a control.

## 4. Predict the magnetic moment with no mass refit

Derive the electromagnetic current by varying the same action with
respect to an external potential. Check charge flux, conservation and
the normalization of the coupling. Compute the signed weak-field spin
splitting at fixed orbital preparation with common orbital effects
removed. Check both field signs and more than one axis. Report the
absolute slope S = |d(E_up−E_down)/dB| at zero in J/T and S/h in Hz/T
before forming

    |g| = 2 m_rest S / (|Q_electric| ℏ).

Also compare the inertial mass in this formula. Use the predicted mass
and declare separately if electric charge is calibrated. Check for an
independent magnetic coupling that could change the slope while leaving
mass and spin fixed. Distinguish leading g=2 from the measured anomaly.
No claim of precision without corrections and an error budget.

## 5. Score and commit

Freeze equations, inputs and scripts before comparison with the
[CODATA 2022 reference](https://physics.nist.gov/cuu/Constants/Table/allascii.txt)
used in Phase 155. This is a retrospective test. Report rest energy,
inertia, stability, charge, spin, absolute splitting and g separately.
A doublet and g=2 still leave the mass question open if the scale is
free. If one step fails, continue independent tests and label any
conditional substitutions. Commit derivations, code, data and results
incrementally and verify outputs in a fresh checkout.
