# Phase 239 | How far do winding correlations extend?

The nearest plane accounts for the lowest-mode response within errors at
all three matched resolutions. A short diagonal anticorrelation survives
independent sampling on the two finer grids. We find no resolved decay
across a common fraction of the box and cannot extract a physical length
or the fine-structure constant.

## Primary distance test

C(d) is the winding-current correlation summed over the three directions
perpendicular to separation, averaged over four choices of axis and the
three transverse components. Here d is a periodic lattice distance. A
unit-charge current scales as inverse length cubed, so L^3 C compares
plane sums in box units under the Phase 238 matching assumption.

| L | L^3 C(L/2), millionths | C(0), millionths | C(1), millionths |
|---:|---:|---:|---:|
| 6 | -6.11 +/- 7.28 | 0.634 +/- 0.052 | -0.319 +/- 0.039 |
| 8 | -26.6 +/- 37.1 | 3.658 +/- 0.154 | -1.841 +/- 0.092 |
| 10 | 245 +/- 213 | 14.938 +/- 0.263 | -7.425 +/- 0.155 |

Only the half-box column includes L^3. The last two columns use lattice
units. The half-box results are all within 1.2 standard errors of zero.
The signed average for d/L >= 1/3 is within 1.8 standard errors on each
lattice. Summing all lags at d >= 2 gives a result consistent with zero
on each. Signed sums can hide cancellations, so we also inspect individual
lags and local spherical shells. Sensitivity in box units worsens on the
finer lattices. We cannot exclude a weak or long-range component.

## Where the apparent stiffness comes from

For axial transverse power P(n), C is its periodic inverse transform.
Write k2 = 4 sin^2(pi/L) for mode one. Evenness gives the exact identity

    R = P(1)/k2 = P(0)/k2 - C(1)
        - sum_{d=2}^{L-2} C(d) sin^2(pi d/L) / [2 sin^2(pi/L)].

The zero mode vanishes to numerical precision here. The table gives
millionths in lattice units with one standard error. The last column
retains covariance across lags within each chain.

| L | Total R | Adjacent planes, -C(1) | All remaining nonzero lags |
|---:|---:|---:|---:|
| 6 | 0.328 +/- 0.036 | 0.319 +/- 0.039 | 0.009 +/- 0.063 |
| 8 | 1.725 +/- 0.091 | 1.841 +/- 0.092 | -0.116 +/- 0.106 |
| 10 | 7.523 +/- 0.196 | 7.425 +/- 0.155 | 0.098 +/- 0.244 |

For a local Maxwell kernel P(n)=Z 4 sin^2(pi n/L), C(0)=2Z,
C(1)=C(L-1)=-Z and every other lag vanishes. Adding any such local
source term changes R by Z while leaving every d>=2 point unchanged.
Consequently separated observations alone cannot fix that coefficient.
This ambiguity in inference does not require adding a term to the simulation.
A local response kernel also does not determine by itself the range of
forces. A dynamical field propagates through the inverse of its kinetic
operator. We measured a current covariance, without a dynamical photon.

## A reproducible short-distance exception

The four-dimensional trace averages the same-component correlator over
four components and all displacements with the same squared radius.
In lattice units times 10^6, the shell at squared radius 2 gives

| L | Replay | Independent | Combined |
|---:|---:|---:|---:|
| 6 | 0.0088 +/- 0.0088 | -0.0026 +/- 0.0050 | 0.0031 +/- 0.0051 |
| 8 | -0.0269 +/- 0.0096 | -0.0270 +/- 0.0050 | -0.0270 +/- 0.0052 |
| 10 | -0.1253 +/- 0.0093 | -0.1098 +/- 0.0104 | -0.1176 +/- 0.0070 |

This exploratory shell lies one step along each of two axes. Its axial
projections are at most one step, so the plane result is consistent with
it. Some displaced three-faces share vertices. The diagonal distance
shrinks from 0.236 to 0.141 box lengths as L increases. It cannot establish
a selected physical radius. The radial half-box results are consistent
with zero. No resolved sequence justifies fitting a decay length.

## Checks and limitations

We reused the Phase 238 zero-degree ensemble and twist matching. All
three 32-pair replays reproduced saved modes within 1e-12 and recovered
both reported spectral ratios. Each independent run used 64 antipodal
pairs and fresh seeds. There are eight chains per run with 48 warmup
and 64 recorded proposals each, 3,072 records including replays.
Errors use variation among equally weighted chain means. At L=8 the
two R estimates differ by about 2.2 combined standard errors (1.903
versus 1.548 millionths). The coarse estimates merit caution. Ordered
starts, one triangulation and one matching observable limit generality.

The Fourier power uses only products of distinct pole pairs on the same
field. Sign symmetry gives zero ensemble current. We checked conservation,
the axial longitudinal modes, a direct nearest-site product, transform
inversion, the response decomposition and analytic local and extended
test kernels. The saved files retain per-record shell and plane means.

## Reproduction and next test

Run python -B scripts/phase239_summary.py and python -B scripts/phase239_check.py
with NumPy. To resample, run python -B scripts/phase239.py first using
the Phase 238 archives, PyTorch and a compatible CUDA environment. Exact
replay depends on random streams and floating-point implementation.

Next compare inequivalent symmetry-preserving current discretizations on
identical fields. Split diagonal pairs by shared vertices and test the
change in R alongside correlations between disjoint faces. A coefficient
that changes with this choice requires a physical prescription selecting
how the electromagnetic source couples before it can predict alpha.
