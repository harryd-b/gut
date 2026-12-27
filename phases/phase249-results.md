# Phase 249 | Propagation, controllable influence and modular geometry

[Registration](phase249-plan.md) · [Previous phase](phase248-results.md)

**The finite joint modular clock fails as a strictly causal physical
evolution.** It supports a well-defined bulk packet speed, yet a receiver
can distinguish two local preparations earlier than the wave crossing.
Nested finite sites do not supply a one-sided translation. All results
are conditional on the chosen algebra and state. No implications for
superluminal communication in the underlying relativistic field follow.

## A. A finite bulk speed from the long-range covariance

[Code](../scripts/phase249a.py) · [Speeds](../data/phase249/speeds.csv)

Extend the equal-spaced sites to an infinite line, retaining the same
two profiles per site. Write s for spacing, q for dimensionless lattice
angle and b=0.5. For the L2 normalized radial bump f, put
C=(integral f)^2/(4 pi^2). If R is the separation of two independent
draws weighted by f, the radial position covariance at r >= 1 is

    X(r) = C sum_j E[R^(2j)] / ((2j+1) r^(2j+2)).

This follows by angular averaging 1/|r+R|^2 and expanding atanh(R/r).
The distribution vanishes sufficiently fast at contact. The radial
characteristic function is the average of sinc(k r). Squaring its
series gives the relative moments in the code. Momentum uses -Laplacian
of X. The mixed and translation entries follow by first and mixed second
center derivatives with the Phase 245 normalization. On-site blocks
come from the isolated Fourier integrals. Independent Fourier comparisons
at distances 1, 2, 4 agree to within 6.2e-9 in absolute block entries.

Fourier transform both block sequences. Sum the leading position term
exactly using sum over nonzero n of exp(i n q)/n^2 =
pi^2/3 - pi |q| + q^2/2 for |q| <= pi. This removes a cusp that a
naive finite cutoff would round off. For X(q)=L L*, let nu^2 be the
eigenvalues of L* Y(q) L. The two frequencies are

    omega = a log((nu+1/2)/(nu-1/2)),   a = 3.04254,
    speed = s |d omega / dq|.

At zero the radial branch decouples by reflection. Its one-sided speed
is a pi C Y00(0) / [2 s nu (nu^2-1/4)]. Here Y00(0) means the radial
symbol at q=0. Both bands are gapped. A nonzero slope of a gapped band
does not imply a massless mode.

| Spacing | Upper band max | Lower band max | Phase 248 arrival speed |
|---:|---:|---:|---:|
| 4 | .01063 | .36138 | .30651 |
| 2 | .08612 | .64719 | .57296 |
| 1 | .67935 | .90158 | .83882 |

The lower band maximum on each grid occurs at the cusp. Refining from
4096 to 16384 points and 16 to 32 moment terms changes the sampled
maxima by less than 0.000005. This is a numerical maximum, not a
rigorous bound between samples. Arrival speed is 96 divided by the
difference of 10% arrival times at d=128 and 32. Only spacing 1 agrees
within 10% of the band maximum. Only that spacing is within 10% of c
for the maximum itself. The two-spacing criterion fails. Speeds use
the inherited wave calibration. The geometry, free vacuum and reference
wave already enter the calculation.

## B. A local receiver can read the early tail

[Code](../scripts/phase249bc.py) · [Binary channel](../data/phase249/bit.csv)

Use a fixed reference generator for both choices. A sender displaces
the left radial position by plus or minus one local standard deviation,
a local Weyl operation. The receiver sees identical states at zero.
The covariance is stationary under the reference flow, and displacements
change only the mean. In units of local standard deviations the right
radial mean is plus or minus m=(q,p), with identity symmetrized
covariance. Measure the single quadrature along m and classify by sign.
This needs neither joint measurement of position and momentum nor
access to the sender. Its success probability is Phi(norm(m)), with
Phi the standard normal CDF. This achievable lower bound is computed
from the Gaussian distribution, not estimated by trial counts.

| Distance, spacing 1 | At time 0.1 | At half crossing | At crossing |
|---:|---:|---:|---:|
| 8 | 50.02647% | 50.44717% | 53.71514% |
| 32 | 50.00172% | 50.04020% | 50.69159% |
| 64 | 50.00044% | 50.01077% | 50.23753% |
| 128 | 50.00011% | 50.00279% | 50.07129% |

The earliest possible wave contact between supports is d-1. Both early
samples precede contact. At d=8, t=4 even momentum alone gives 50.3665%.
The product clock gives 50%. The small advantage is enough to violate
exact independence. No claim of practical detectability is needed.

Direct exponentials agree with the spectral response within 2e-10.
Changing moment order changes nonzero gains by less than 0.0003%
relatively. The derivative of the normalized receiver momentum at zero
is nonzero (2.9870e-5 at spacing 1, d=128). Thus the channel opens
arbitrarily early in this model. The intervention test distinguishes
the tail from passive correlations. The underlying free field evolves
under a different generator. We have no physical way to run this joint
modular evolution as an autonomous spacetime clock.

## C. Translation from nested regions

[Nesting data](../data/phase249/nesting.csv) · [Control](../data/phase249/halfline.csv)

Remove the first site to define the inner algebra. For normalized
canonical coordinates with full generator H in modular units, test
the largest singular value of the rows of exp(u H) belonging to the
inner algebra in columns of the removed site. A nonzero block means
some evolved inner Weyl observable depends on the excluded site.

| Spacing at d=128 | Infinitesimal leakage | At either sign of u=0.01 |
|---:|---:|---:|
| 4 | .013842 | .0001384 |
| 2 | .059333 | .0005933 |
| 1 | .328386 | .0032837 |

Changing time sign conjugates the flow by momentum reversal, preserving
this norm. More generally an invertible linear action on a finite
number of quadratures taking a subspace into itself maps it onto itself
by dimension. Thus a proper half-sided inclusion of these linear Weyl
subspaces is impossible even with different parameters. This proof
uses finite phase-space dimension, not a finite-dimensional Hilbert
space. It does not exclude the nonstandard embeddings left open by
[Phase 104](phase104-JOIN4-defect-census.md).

For a positive control take the vacuum chiral line with geometric
half-line modular action, in the convention

    D_a(u)x = a + exp(-2 pi u)(x-a).

For a>0 the outer D_0 sends (a,infinity) strictly inside itself for
u<0 and expands it for u>0. Composing D_a(u) after D_0(-u) translates
every point by a(1-exp(-2 pi u)). All twelve offset/time tests agree
within 1e-12. This checks the geometry assuming the known half-line
action. It neither constructs a new net nor derives the length a.
See [vacuum geometric action, Proposition 1](https://arxiv.org/abs/0912.1106)
and [Wiesbrock's inclusion result](https://www.lqp2.org/node/825).
The half-line control supplies one translation direction. A physical
light cone would also require a consistent spacetime interpretation
and compatible local algebras across directions.

## Decision and reproduction

Do not identify a group-speed maximum with the causal boundary. A
useful next comparison is to project ordinary local wave evolution
onto these same probes after evolving the full field, then compare
with evolving the compressed modular state. Test exact pre-contact
cancellation and quantify the role of omitted modes. Retain the
half-line construction as an independent geometric benchmark.

Run from the repository root with Python, NumPy and SciPy:

    python -B scripts/phase249a.py
    python -B scripts/phase249bc.py

The first reads Phase 248 timing data. The band files store every
32nd grid sample. The maxima use the full grids. The second checks
both moment orders, receiver covariance, controls and nesting.
