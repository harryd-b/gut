# Phase 241 | Does integrated winding flux become universal?

No convergence is visible at these resolutions. About one third of
the mean squared flux remains sensitive to the diagonal even at a
half-box linear size. The absolute response of the symmetric current
changes by roughly a factor of 24 across the three matched lattices.
We cannot assign a value to alpha from this response.

## Measurement

For each normal mu, sum the oriented current over a transverse cube of
b^3 faces. Average the squared flux over origins and normals. Let A be
the mean of the eight triangulations' powers, S the power of their mean
current, and D = A - S. For exact target averages D is the variance of
flux among triangulations, averaged over fields, origins and normals.
D/A measures the fraction of squared flux lost when replacing each
current by the symmetric current. It is not a fractional charge error.

The sharp probe sums the faces directly. The smooth control first
convolves the measured current in all four axes with transfer function
exp[-(b/4)^2 k_hat^2 / 2]. The field and winding rule remain unchanged.
At b=L/2 the smoothing width is L/8. This probes sensitivity to a
sharp boundary at a fixed fraction of the box.

| L | Sharp D/A, b=1 | Sharp D/A, b=L/2 | Smooth D/A, b=L/2 |
|---:|---:|---:|---:|
| 6 | 35.56% | 35.19 +/- 0.57% | 35.18 +/- 0.87% |
| 8 | 35.83% | 34.02 +/- 0.19% | 33.22 +/- 0.44% |
| 10 | 36.13% | 34.41 +/- 0.11% | 33.85 +/- 0.25% |

The sharp decrease on L=10 is 1.72 +/- 0.07 percentage points using
paired errors. This is measurable but small. The two streams separately
give 34.53% and 34.28% at that half-box size. The approximate one-third
value varies with probe and resolution. Neither universality of this
fraction nor a rational value is inferred.

## Absolute scale

A unit lattice Maxwell kernel has diagonal power sum_{a != mu} k_hat_a^2.
Weight this spectrum by the squared Fourier window and divide by the
lattice volume to obtain N. Equivalently, N is the sum of squared
transverse differences of the window. For a sharp cube each of the
three axes contributes two boundaries of area b^2. Hence N=6 b^2
for b<L. A smooth window uses its own N. The table gives half-box
quantities in millionths. S is raw integrated flux power. S/N is the
response calibrated to this probe, with no measured coupling input.

| L | Sharp S | Sharp S/N | Smooth S/N | Sharp A/N |
|---:|---:|---:|---:|---:|
| 6 | 10.71 | 0.198 +/- 0.010 | 0.207 +/- 0.011 | 0.306 |
| 8 | 111.41 | 1.160 +/- 0.042 | 1.186 +/- 0.045 | 1.759 |
| 10 | 709.76 | 4.732 +/- 0.092 | 4.914 +/- 0.117 | 7.214 |

Even on the finest grid smoothing reduces raw S from 709.76 to 21.30
millionths while leaving most of the fractional disagreement intact.
The roughly 24-fold change in S/N between L=6 and L=10 occurs with
both probes. This is a finite-volume comparison matching only the
Phase 238 twist response. It does not establish a continuum limit.

There is a simple reason that bigger patches need not eliminate the
disagreement. If both S and the residual D have local Maxwell-shaped
spectra with coefficients s and d, integration multiplies both by the
same N. Then D/A = d/(s+d) for every nondegenerate window. This is a
possible explanation of the weak size dependence, not a derivation
of either coefficient. A full slice has N=0. Its measured power was
below 1e-32 throughout the common sample. Agreement there probes the
zero net winding sector and cannot calibrate a nonzero response.

## Checks and limitations

Both previously independent Phase 240 streams were replayed. Each has
eight chains and 64 recorded proposals per size, with 32 or 64 target
pairs. These are new measurements on existing samples. All 3,072 records
matched the earlier observations, validity masks and spectral ratios.
Requiring every triangulation to conserve current retains 1,024, 1,024
and 980 records respectively. Distinct-pair products remove angular
self-noise. Errors delete whole chains and recalculate ratios on retained
records. They exclude scale matching and discretization uncertainties.

The code checks b=2 against direct sums on the first batch of each run.
Independent position-space heat kernels recover N. A straight unit
winding yields full-slice power one and sharp power (b/L)^3. A unit
plaquette reproduces the calibrated single-axis boundary contribution.

Run python -B scripts/phase241_summary.py with NumPy to regenerate
data/phase241/profiles.csv and contrasts.csv. The profiles cover every
integer b from 1 through L, leaving undefined full-slice ratios blank.
Use scripts/phase241_check.py for the line and plaquette controls.
Run scripts/phase241.py with PyTorch, compatible CUDA streams and the
Phase 240 archives to repeat the sampling.

## Consequence for the coupling programme

Averaging a current after it is constructed can retain variance from
small-scale geometry. The next distinct test is to smooth the underlying
unit field before constructing winding, compare all eight currents at
fixed smoothing radius in box units, and track charge on known textures.
Reject a result that erases the signal, changes winding or depends on a
freely tuned radius. Even a stable induced term would require a physical
source prescription and a condition fixing the bare Maxwell term.
