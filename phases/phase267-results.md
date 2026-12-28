# Phase 267 | The information cost and its energetic response

The a=2 counting law gives a dimensionless stiffness near 1.68 and a
Coulomb-like charge cost. The initial energy response to an added
electric term is fixed by **half the derivative** of that cost with
respect to the counting weight. The strength of the added term is
still free. No physical alpha or limiting speed was extracted.

[Plan](phase267-plan.md) | [Supplement](phase267-supplement.md) |
[Phase 266](phase266-results.md) | [Data](../data/phase267/)

![Independent information costs and stiffness measurements](../data/phase267/information.png)

Units are one lattice spacing, parent energy J and hbar=1. Write
$u=\lambda/J$ for the supplied deformation and z for the dynamical
exponent. Sources obey the unit Gauss convention. All errors are
one standard error from deleting whole chains unless specified.
Statistical errors exclude finite-volume and model errors.

## A. Predicting pair counts at larger separations

For $n=\sum_e F_e^2$ and $\beta=\ln 2$, define
$Z_d(\beta)=\sum_{F\in d}\exp(-\beta n)$ and
$I_d=-\ln(Z_d/Z_0)$. Here beta labels a counting law, with no
physical temperature assigned. Use the independent Phase 256
extension worms, 24 chains per size. Reconstruct the original
mean of per-chain ratios as a check, then use pooled visit ratios
per member of each cubic orbit for this fit. Winding is free.
Each orbit has equal fitting weight. Fit an intercept and slope at
$2\le r\le L/4$, predict $L/4<r\le L/2$. These are held-out distances
within existing data, not a fresh blind experiment.

| RMS error in nats | 16 cubed | 24 cubed |
|---|---:|---:|
| Periodic inverse Laplacian | 0.000264 | 0.000385 |
| Continuum inverse radius | 0.003557 | 0.002152 |
| Linear | 0.037576 | 0.033236 |
| Logarithmic | 0.016248 | 0.013796 |
| Best tested continuum screened | 0.000626 | 0.000513 |
| Periodic screened, length 1 | 0.012372 | 0.011797 |
| Periodic screened, length 32 | 0.000268 | 0.000362 |

The periodic prediction is $I_d=b-\kappa_I G_L(d)$ with the constant
Fourier mode omitted. The 16 and 24 cubes have 12 and 38 training
orbits, 64 and 184 test orbits. At 24 the axial and other test errors
are 0.000949 and 0.000350. Periodic screening replaces the nonzero
eigenvalues by $k^2+\xi^{-2}$. Weak screening remains unresolved.
See pairs.csv and shapes.csv. Codes 0 to 3 follow the first four
rows, 4 to 7 denote continuum screening lengths 1,2,4,8 and 8 to 13
periodic lengths 1,2,4,8,16,32.

## B. Independent estimates of the information stiffness

For a uniform section flux W, the proposed cost is
$\kappa_I W^2/(2L)$. New marginal histograms count all three directions
on every closed visit of a mobile-tail worm, including rejections.
For each size use 16 fresh chains of 10 million warmup and 80 million
retained attempts. Check divergence and flux totals. Divide nonzero
absolute-W bins by two, take the negative log relative to zero and
fit through the origin out to floor(1.5 sqrt(L)). This conditions one
component and integrates over the other two. Compare with inverse
first-mode covariance in Phase 257, inverse winding variance in the
independent Phase 256 extension and the slope in A.

| L | W histogram | Flux mode | W variance | Pair cost |
|---:|---:|---:|---:|---:|
|8|1.678 +/- .005|1.681 +/- .002| | |
|12|1.691 +/- .007|1.679 +/- .002| | |
|16|1.683 +/- .010|1.679 +/- .003|1.668 +/- .006|1.686 +/- .026|
|24|1.657 +/- .020|1.682 +/- .008|1.696 +/- .011|1.713 +/- .035|

These estimates support a common approximate stiffness in this
design. No universal value across counting laws follows.
See hist.csv, cost.csv and stiffness.csv.

## C. What can generate an energy?

The diagonal count generator is $\beta n$ up to an additive constant.
It commutes with every flux. Its use as a Hamiltonian by itself gives
no flux propagation. Adding it to the coherent parent changes the
ground state. Choosing equal coefficients by fiat would set
$u=2\ln 2$ in these units. The count law already enters the hopping
balance and supplies no reason to charge that additional energy.

Exact elimination also gives a check. Retain the lower-occupation
configurations through the median on the open cube. Eliminating the
rest at energy zero gives $S=H_{rr}-H_{rq}H_{qq}^{-1}H_{qr}$.
It annihilates the retained square-root vector in both sectors
(residual <5e-16, elimination.csv). More generally this follows by
substitution in the block eigenvalue equation whenever the inverse
exists. Exact elimination preserves the zero sector energies.

Persistence alone leaves the same ambiguity. A source-sector
constant shifts its energy while preserving every within-sector
transition and correlation. A local electric term changes both the
state and the dynamics, with the coefficient still unspecified.
Normalizing each sector separately loses its relative offset.

### An exact response identity

For $H(u)=H_0+u n/2$ the coherent zero-tilt ground state has
probabilities proportional to $\exp(-\beta n)$. Along that branch,

$$
\left.\partial_u(E_d-E_{d_0})\right|_0
=\tfrac12(\langle n\rangle_d-\langle n\rangle_{d_0})
=\tfrac12\partial_\beta(I_d-I_{d_0}).
$$

This assumes the same sector restrictions in both expressions and
a differentiable ground branch. If components are disconnected,
use the selected component or the corresponding projected derivative.
Central finite differences of log counts on the open four-layer
prism agree with half-occupations within 1e-10 (identity.csv).
Thus if the Coulomb form holds smoothly, the energetic coefficient
has $g'(0)=\kappa_I'(\beta)/2$. The value of $\kappa_I$ alone is insufficient.

New worms repeat B with creation probability exp(-beta) at offsets
+/- h. This changes the counting law continuously as a diagnostic.
Each side uses independent seeds. No integer degeneracy is inferred
for the perturbed weights.

| L | Half derivative, h=.05 | Half derivative, h=.10 |
|---:|---:|---:|
|8|0.687 +/- .024|0.696 +/- .014|
|12|0.634 +/- .054|0.689 +/- .025|
|16|0.524 +/- .078|0.713 +/- .040|

The L=16 step dependence limits precision. These values include
neither extrapolation to infinite size nor a fit to the charged data.
See scan.csv and derivatives.csv.

## D. Does a light cone emerge?

The finite-size budget can be estimated in a quadratic comparison
using the Phase 266 value D=.35, $\gamma=2Dv$ with v the first-mode
variance and $g=u\kappa_I'/2$. This gives
$\omega^2=D^2 k^4+\gamma g k^2$ and $k_*=\sqrt{\gamma g}/D$.
Taking the L=12 narrow derivative and L=24 variance for illustration
puts $2\pi/k_*$ near 43 and 27 cells for u=.01 and .025. A linear
regime requires sizes well beyond those scales. These are scenario
estimates. The experiments below check finite-scale changes only.

Use the Phase 262 guided Poisson kernel. The guide's prior .625 affects
proposal probabilities and is corrected by path weights. Each arm has
16 chains with 192,72,40 paths per chain on L=8,12,16 respectively.
Use 384 warmup and 16 intervening sweeps, independent seeds across arms.
Measure symmetric electric correlations at lags 0,2,4 on nested paths
of projection lengths T=16,32 with undeformed endpoints. Normalize by
the total path weight. E04 is log(C0/C4)/4. Censor slopes for effective
weight fraction below .10, largest chain mass above .25 or unresolved
four-lag signal. Use the two momenta to solve for A,B in
$E^2=Ak^4+Bk^2$. Two points give no independent check of that ansatz.

| L | u | z at T=16 | z at T=32 |
|---:|---:|---:|---:|
|8|0|1.904 +/- .046|2.016 +/- .032|
|8|.01|2.024 +/- .053|2.024 +/- .077|
|8|.025|1.927 +/- .056|2.041 +/- .140|
|12|.01|1.977 +/- .045|1.901 +/- .085|
|16|.01|1.934 +/- .115|2.088 +/- .153|

Both .025 windows at 12 and 16 fail the weight gates. The 8-cube
.025 first-mode shift at T=16 is .00821 +/- .00367, versus .00945
in the finite-window Gaussian prediction using the L=8 narrow slope.
At T=32 it is .00866 +/- .00817. Matched momentum at u=.01, T=16
gives .20566 +/- .00243 (8, m=1) and .21484 +/- .00939 (16, m=2).
No stable positive B or linear branch is resolved. Even the zero-tilt
8-cube shows a positive finite-window B at T=16 that disappears at 32.
See paths.csv, projected.csv, dispersion.csv and dynamic_test.csv.
The latter propagates derivative errors only in the comparison model.

For an independent ground-state test diagonalize the actual deformed
open prisms. Use cosine profiles on ring flux differences and ring
sines along x, and matching sine profiles on opposite side plaquette
differences (open.csv). These are directional probes in a narrow
geometry. At L=4, m=1, u=.025 the longitudinal/transverse ratio falls
from 1.494 to .0513 at imaginary time 6 while the normalized absolute
electric/transverse overlap reaches .99995. At u=.25 the corresponding
ratio falls from 1.217 to .0903. Open boundaries preclude a bulk
polarization or speed inference.

## E. Static energy in the same model

Exact enumeration on 2 x 2 x 4 gives costs .451191, .727594, .984454
nats for edge-anchored d=1,2,3. At u=0 every ground energy is zero.
At u=.025 the energy relative to d=1 is .007070 at d=2 and .014093
at d=3. Moving the unit pair to the middle changes its energy by
-.000701. The geometry is narrow and gives an almost linear increase.
No bulk Coulomb law is inferred from this prism.

Four-node Gauss-Legendre integration of half-occupation over each
successive u interval reproduces the direct ground energies to
3.23e-9 or better across the open sectors (sectors.csv and nodes.csv).
The difference of two such integrals cancels any common self-cost.

For a separate periodic check, apply the measured half-derivative to
$G(1)-G(d)+(d^2-1)/(2L^3)$, including the Phase 262 fixed-string
uniform mode. The free-winding estimate is transferred without a fit.
For h=.05 at d=L/2, L=8 predicts .05023 +/- .00175 against
.06983 +/- .01155 observed, L=12 predicts .04945 +/- .00417 against
.13717 +/- .07058. These are derivatives at zero, with discrepancies
of 1.68 and 1.24 combined errors. This is a limited consistency check
across ensembles. The finite-u periodic potential remains unmeasured.
See static_test.csv. Distances within a volume are correlated.

## F. What fixes the coupling?

In a separate Gaussian control, the electric momentum coefficient is
$p=g+D^2k^2/\gamma$, the coordinate coefficient is $\gamma k^2$, and
the magnetic field is k times the coordinate. Solve the static minimum
under unit Gauss sources on a 6-cube using the incidence matrix. The
derivative correction in the longitudinal energy is a contact term.
Independently diagonalize a one-mode oscillator in the coordinate
basis. With canonical units the two limiting routes give

$$
\frac{g}{4\pi c}=\frac{1}{4\pi}\sqrt{\frac{g}{\gamma}},
\qquad c=\sqrt{\gamma g}.
$$

At $k/k_*=.05$ the numerical covariance route agrees with the static
limit to about .13 percent. Halving or doubling g changes both limiting
answers by the square root of that factor. The agreement tests the
normalization of a supplied Gaussian model (gaussian.csv). It cannot
choose g or establish the unit-source mapping.

Recheck the Phase 262 entropy family at .75, 1.5 and 3 nats, representing
half, nominal and double hypothetical area assignments under
$S=A/(4\ell_P^2)$. At nominal entropy the pair cost per gap ranges
from zero at u=0 to .1041 at u=.25 by varying temperature. Each of the
other two assignments also admits unequal costs. Neither an area choice
nor an overall time rescaling selects the missing dimensionless ratio.

**Decision.** The count derivative predicts a weak response conditional
on a chosen operator. A physical prediction needs a rule selecting
the deformation, an independently normalized source and evidence that
the same deformed bulk system has both a Coulomb potential and a linear
transverse branch. No measured electromagnetic coupling entered.

## Reproduction

From the repository root with Java 11+, Python, NumPy, SciPy and
Matplotlib. Inputs include Phase 256 extension counts, Phase 257
chains and Phase 262 pair and entropy tables.

~~~powershell
$env:OPENBLAS_NUM_THREADS=1
javac -d $env:TEMP scripts/Phase260.java scripts/Phase261.java scripts/Phase262.java scripts/Phase267.java
java -cp $env:TEMP Phase267 hist
java -cp $env:TEMP Phase267
java -cp $env:TEMP Phase267 scan
python -B scripts/phase267.py
python -B scripts/phase267exact.py
python -B scripts/phase267controls.py
python -B scripts/phase267compare.py
~~~
