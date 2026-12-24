# Phase 162 | Can spacetime harmonics select the fields?

[Registration](phase162-plan.md) and [derivations](phase162-derivation.md).
Conditional, unrefereed. The geometry selects a precise set of angular
patterns. A proposed identification of those patterns with elementary
fields fails both the symmetry and frequency tests below.

## Which generator supplies which information?

| Existing construction | What fixes its spectrum | What remains missing |
|---|---|---|
| [105](phase105-adoption-spectral-thesis.md), [149](phase149-results.md) modular time | State and observable algebra | A map to rest-frame spacetime translations on these probes |
| [118](phase118-SEC1-energy-column.md), [156](phase156-derivation.md) current | Circle weights q^2/2+N with a charge lattice choice. Line translation reaches zero in the charged tower | Physical electric coupling and invariant mass |
| [119](phase119-SU22-channel-spectrum.md) fusion | Assumed current algebra and level give allowed channels | Selection of algebra, level and physical dynamics |
| [136](phase136-derivation.md) closed loop | Normal Hessian 1+(2 pi n/L)^2 in curvature units | Selection of loop and kinetic law |
| [140](phase140-geometry.md), [141](phase141-results.md), [154](phase154-results.md) | Direction rotation gives integers, surface Laplacian depends on shape | Using eigenvalues as masses requires added compactification dynamics |
| [157](phase157-results.md) metric waves | Vacuum Einstein gives massless helicities of magnitude two. Adding a curvature square allows a scalar with mass squared 1/(6a) | Selection of the action and coefficient a |
| [161](phase161-results.md) charged texture | Degree and energy balance give charge and rest energy with two inputs g,f | Derivation of target space, couplings and quantum states |

These are different models or observables. Combining their spectra
would require a common state space and a common evolution law.

## What the geometry actually selects

On any smooth genus-two surface, two independent holomorphic one-forms
and a cubic differential generate the entire holomorphic ring by
multiplication. The cubic signal equals A XB - B XA for a suitable
basis, with X the geodesic derivative. Allow this operation and the
two one-forms suffice. The three-dimensional weight-two space consists
entirely of products. Primality has no general selection role here.

[Quadrature and counts](../data/phase162/weights.csv) through weight
12 check the formulas. At weights 1 and 3 the transport variances are
0.5 and 1.5. Both spectra peak at zero and overlap everywhere. The
integer labels give exact angular frequencies under turning a tangent
direction. They do not specify physical rest oscillations.

## Could the pair be a weak doublet?

Supplementary symmetry test prompted by the count. Require connected
internal transformations to act complex linearly on each grade,
respect products and preserve the fixed ring relation. They act by
an invertible matrix M on (a,b) and send c to d c + p3(a,b) with
d nonzero. Squaring this image, the coefficient of c must vanish
by uniqueness of the two basis rows. Thus p3=0 and the binary sextic
obeys P(Mv)=d^2 P(v). The projective action must permute six distinct
branch points. A connected group fixes each one and fixing three
points forces projective identity. Hence M=t I and d=t^3 on the
identity component. The only connected unitary freedom is a grading
phase. Even that phase need not commute with transport. Requiring
the derivative identity as well gives t^3=t^2, removing it if X
is held fixed and the action commutes with X.

This obstruction survives arbitrary smooth variation of the sextic.
A change of basis that also rewrites its coefficients is no physical
internal symmetry. The test does not exclude symmetries acting on
other degrees of freedom or gauge redundancy invisible on observables.

The [PDG representation table](https://pdg.lbl.gov/2024/reviews/rpp2024-rev-guts.pdf)
uses Q_em=T3+Y/2. Before symmetry breaking the minimal target is

| Sector | SU(3), SU(2), Y | Copies |
|---|---|---|
| Left-handed quarks Q, u^c, d^c | (3,2,1/3), (anti-3,1,-4/3), (anti-3,1,2/3) | 3 of each |
| Left-handed leptons L, e^c | (1,2,-1), (1,1,2) | 3 of each |
| Complex Higgs scalar | (1,2,1) | 1 |
| Gauge connections | (8,1,0), (1,3,0), (1,1,0) | 1 of each |

The direct ring action cannot supply either nonabelian factor.
Direction weights supply no spacetime spinor law, no independent
chiral copies and no mechanism for Yukawa couplings. This minimal
comparison leaves neutrino mass extensions open.

## Two frequency controls

For a hypothetical free scalar on a product spacetime with a compact
surface of length scale L, separation gives E^2=p^2+lambda/L^2 in
natural units. The constant mode is massless. Taking only the first
three positive levels as in the protocol, [all 13 shapes](../data/phase162/shapes.csv)
retain even parity. The largest second/first and third/first root
ratios are 1.10346 and 1.18089, both at B-20. The [151 reference](phase151-plan.md)
gives 206.76828 and 3477.36527. These are reused numerical meshes,
including reflection pairs. This scalar control already fails the
spin test and its ratios fail even with a free common length.

The [radial calculation](../data/phase162/radial.csv) uses physical
time from the added sigma-Maxwell theory. Frequencies are in inverse
Phase 161 length units. Fine step 0.005 gives

| Outer radius R | Lowest frequency | R times lowest frequency |
|---:|---:|---:|
| 20 | 0.224540 | 4.490794 |
| 40 | 0.112327 | 4.493073 |
| 80 | 0.056167 | 4.493367 |
| 160 | 0.028084 | 4.493404 |

At 160 the first three scaled levels are 4.493404, 7.725226,
10.904049. The free regular solutions x j1(omega x) give 4.493409,
7.725252, 10.904122. Halving the step changes each scaled result
by less than 0.000012 across all boxes. The boundary sets these
frequencies. The half-line proof excludes localized radial normal
modes conditional on the monotone profile. The charged object's
classical rest energy remains intact.

## Next discriminating test

Examine the independent perturbations of the underlying geometry
after removing coordinate freedom and imposing constraints. Compute
which observables couple to each propagating polarization and which
symmetries act on independent initial data. Require a common physical
clock and a dispersion law before extracting any mass. Repeating
the vacuum Einstein calculation alone would recover Phase 157.
The specific open question is whether the existing modular or
current sectors provide independent propagating data coupled to
that metric without postulating a new field for each particle.

## Reproduction

Run from the repository root with NumPy and SciPy.

```powershell
$env:OPENBLAS_NUM_THREADS='1'
$env:OMP_NUM_THREADS='1'
python -B scripts/phase162.py data/phase162
```

The [script](../scripts/phase162.py) reuses the Phase 161 boundary
problem and Phase 141 levels. The analytic arguments are separate
from the numerical checks.
