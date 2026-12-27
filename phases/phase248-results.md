# Phase 248 | A transfer time close to linear in distance

[Plan](phase248-plan.md) · [Transfer data](../data/phase248/timing.csv) · [Fits](../data/phase248/fits.csv)

**Intermediate probes change the scaling of substantial transfer. The
joint modular flow still has an immediate remote response.** These are
finite neutral Gaussian systems. No charged state or physical signalling
protocol is assumed.

## Construction

Place the two Phase 245 profiles at every site on a straight line. Build
each pair of covariance blocks from its signed separation, transposing
the block on reversal. At spacing 1 the boundaries touch where both
profiles vanish. We checked the identity multiplier for every offset,
the two-site block against Phase 245 and all symplectic eigenvalues
against 1/2. The isolated even conversion is 3.04254 modular units per
wave unit throughout. No timing parameter was adjusted to the data.

With X = L L^T and U diagonalizing L^T Y L, set S = L U, T = S^-1.
For initial left radial position e and zero momentum the amplitudes are

    q = S cos(omega t) T e
    p = -T^T diag(nu) sin(omega t) T e

where omega is the calibrated modular frequency. Measure the right
radial quadrature norm of Phase 247. The signed initial derivative of
the normalized momentum tests immediate response without a detection
threshold. Matrix exponentiation and the generator independently check
the spectral calculation at d = 8, 32, 128.

## Registered comparison

Log-log slopes use only d = 32, 64, 128. Ratios use the finest grid.
The levels are fractions of the initial unit displacement in quadrature
amplitude, not probabilities or fractions of the eventual peak.

| Spacing | 5% slope | 10% slope | 20% slope | 10% time / d at 128 |
|---|---:|---:|---:|---:|
| Endpoints | 1.999 | 1.999 | missed | 26.766 |
| 4 | 1.168 | 1.089 | 1.032 | 3.141 |
| 2 | 1.078 | 1.041 | 1.023 | 1.714 |
| 1 | 1.036 | 1.019 | 1.013 | 1.182 |

Both finer chains pass the timing exponent test at all three levels.
Neither passes the 10% speed tolerance at the primary threshold.
At spacing 1 the normalized momentum derivative is 0.000469, 0.000119
and 0.0000299 at the three distances. Its decrease is consistent with
an inverse square. Nonzero derivative implies arbitrarily early response
in this finite flow. It says nothing about superluminal signalling by
the underlying free wave.

The first local maximum above 10% is sensitive to small oscillations.
At spacing 1 its fitted exponent is 0.900 (0.89976 before rounding).
The largest amplitude in the 40 d window falls from 0.614 to 0.443
to 0.315, with peak times 1.403 d, 1.386 d and 1.378 d. The endpoint
control peaks at the window boundary on all three runs, so its apparent
linear maximum time is artificial. Its actual beat exponent is 1.999.
Late maxima in the sparse chains can include recurrences.

Halving both the integration step and the time step while raising the
cutoff from 96 to 128 changes matched threshold times by at most 0.33%
and first peak times by at most 1.27%. Sampling can miss short excursions.
These are finite distance tests with fixed supports, not convergence
to a continuum or an asymptotic exponent.

## Additional phase diagnostic

Separately use the Phase 246 established equal-sign forces. The
compliance is S diag(1/(nu epsilon)) S^T for modular frequencies
epsilon. We checked its endpoint entry against direct inversion of
the position stiffness. Multiply by the squared isolated force and
the calibrated interval. The time is taken from the unforced transfer
experiment, not measured with sources present.

| d | Pair phase at 10% | Spacing 1 phase at 10% | Spacing 1 phase at wave crossing |
|---|---:|---:|---:|
| 32 | .074258 | .012080 | .010496 |
| 64 | .074262 | .006163 | .005260 |
| 128 | .074263 | .003115 | .002636 |

The pair takes quadratically longer and accumulates nearly constant
phase. In the dense chain the rate still falls approximately as the
inverse square while the transfer time grows almost linearly. The
phase therefore falls roughly by half per doubling. No alpha follows.

Next test the large-chain dispersion relation against the arrival
speed and quantify the early tail separately. A finite effective speed
of a wave packet would be compatible with an immediate small response.

Run python -B scripts/phase248.py then python -B scripts/phase248_fits.py
with NumPy and SciPy. Spacing 0 denotes endpoints alone. NaN marks an
unreached threshold, absent local peak or inapplicable pair beat.
