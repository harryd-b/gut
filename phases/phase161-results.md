# Phase 161 | Can neutral components collectively carry electric charge and mass?

[Plan](phase161-plan.md) · [Action and equations](phase161-equations.md)
· [Radial solver](../scripts/phase161.py)

**Yes in an explicit extension. No derivation from the original waves
yet.** A unit winding produces a Coulomb field. The energy of that
field checks collapse while the gradient cost checks spreading.
Opposite windings have the same finite rest energy and opposite electric
flux. The predicted classical slow-rotation factor misses the electron
value by 23.35%. The model has no independently derived mass scale.

![Energy and charge profiles](../data/phase161/balance.png)

## What had to be added

A smooth identically conserved current on the original contractible
amplitude space cannot change its total charge along a localized
interpolation from the vacuum. The [159 zero](phase159-event.md)
explicitly destroys the protected normalized map. The free helicity
sign also fails the [160 interaction test](phase160-interaction.md).
Here the two complex components are constrained to unit total norm.
Their common phase is physical in a specified internal frame, giving
a target S³. This changes the theory. A positive stiffness f², a
Maxwell field and a coupling g to the degree current are supplied.
All component fields are neutral under Maxwell gauge transformations.
An internal pseudoscalar triplet assignment makes the charge parity even.

This uses the full S³ rather than the [158](phase158-results.md)
direction alone. Local changes of lift now change the state.
The resulting volume current is local, conserved and regular on
this restricted configuration space. No coupling of a single linear
wave supplies the charge. The degree determines integer multiples
of g but does not fix g. The stabilizing gradient term is quadratic.
No four-derivative term or potential was inserted.

## One configuration, two signs

With length unit ℓ=|g|/(4π f) and energy unit |g| f/2, the two
[solves](../data/phase161/radial.csv) yield the following common profile.

| Quantity | Inner 0.0001, outer 40 | Inner 0.00005, outer 80 |
|---|---:|---:|
| Energy I | 4.703772312 | 4.703772311 |
| Radius containing half the charge | 0.365275495 | 0.365275495 |
| RMS charge radius | 0.420754577 | 0.420754576 |
| Relative virial mismatch | 1.97e−9 | 5.49e−12 |

On the finer grid the normalized gradient and Coulomb contributions
are each 2.351886156. The integrated flux differs from unity by
1.21e−13 or less. The solver obtains the stationary profile before
any electron comparison. The [smooth trial](../data/phase161/trial.csv)
gives a larger optimized energy of 4.72836. Flipping the internal
triplet and electric field reverses the charge without changing any
energy term. This is a symmetry of the same equations, not a second fit.

The [electric field](../data/phase161/fields.csv) encloses 99.9364%
of |g| at four half-charge radii and 99.9990% at eight. Its leading
tail is ±g/(4πr²) and the field energy is integrable. The scale
balance fixes the size at given f,g. It is different from the freely
spreading charged scalar of Phase 160, whose normalization can change.

## Stability and inertia

* [Dilation](../data/phase161/dilation.csv) doubles the radius at a
  25% energy cost, as does halving it. Both terms vary with size.
* The [radial Hessian](../data/phase161/stability.csv) has lowest
  transformed eigenvalue 1.45907 on the fine grid. The monotone
  solution also admits a conditional positive-form argument in the
  equations file. This is a static energy test.
* All [six axial deformations](../data/phase161/stretch.csv) increased
  energy even after size readjustment. Additional [angular tests](phase161-angular.md)
  found no negative direction in the tested spaces and recovered
  translation as an approximate zero mode. They do not prove full
  nonlinear stability, uniqueness or exclusion of fragmentation.
* The integrated spatial stress vanishes at virial balance. For an
  exact stationary solution the boost law then gives the same mass
  from energy at rest and low-momentum inertia. This is conditional
  on the relativistic action, not a time evolution of a boosted object.

## What can actually be predicted?

Use c=ℏ=1 and rationalized Maxwell units. For degree ±1,

    Q = ±g,       M = 2.351886156 |g| f,
    |Q|/M = 1/(2.351886156 f),
    electric/gravitational force ratio = 0.01438658/(G f²),
    M R_rms = 0.989566862 (g²/4π).

The electric coupling cancels from the charge-to-mass ratio.
Changing f still tunes the ratio. Hence there is no prediction
of the [155](../data/phase155/scales.csv) electron target 4.166×10⁴².
If both the observed mass and elementary charge are inserted, the
last line demands an RMS charge radius of about 2.789 fm, or
0.98957 times the classical electron radius. This is a conditional
classical size, not a measured electron radius or an absolute prediction.

## Additional test independent of f and g

The [slow rotation derivation](phase161-moment.md) uses the rotating
winding current and its Maxwell response. The [calculation](../scripts/phase161_moment.py)
was frozen separately before evaluating this observable. Both
[domains](../data/phase161/moment.csv) yield the same numbers
to the precision below.

| Magnetic factor magnitude | Value |
|---|---:|
| Dropping field angular momentum, incomplete diagnostic | 2.05778 |
| Including electromagnetic angular momentum | 1.53485 |
| Electron, [CODATA 2022](https://physics.nist.gov/cuu/Constants/Table/allascii.txt) | 2.00231930436 |

The electromagnetic field carries angular momentum as well as energy.
Dropping it makes the result appear misleadingly close. Including it
gives a factor 23.35% below the measured magnitude. Changing f or g
cannot repair this classical ratio. A rigid slow rotation is not a
quantized spin-half state. Neither the fermionic quantization choice
nor the quantum magnetic response was derived. The comparison rules
out directly identifying the classical coefficient with the measured
one, without assessing an uncomputed quantum completion.

## Decision

The physical gain is a working mechanism for a finite charged object
whose perturbative components carry no individual electric charge.
It is a new model assumption in this project, not evidence that
tensor waves alone constitute the electron. The next test is whether
the existing geometry can keep the pair away from zero and make
its common phase observable without choosing a frame by hand.
Without both properties the winding current used here is unavailable.

## Reproduction

At the repository root with Python, NumPy, SciPy and Matplotlib run

```powershell
$env:OPENBLAS_NUM_THREADS='1'
$env:OMP_NUM_THREADS='1'
python -B scripts/phase161.py data/phase161
python -B scripts/phase161_angular.py data/phase161
python -B scripts/phase161_moment.py data/phase161
python -B scripts/phase161_plot.py data/phase161
```

All nine CSVs and the chart reproduced byte for byte against commit
a8a1307 in a fresh checkout. The angular and magnetic checks were
supplementary. Numerical agreement checks implementation and mesh
sensitivity, not experimental validation.
