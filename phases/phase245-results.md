# Phase 245 | Can the modular clock accelerate a second winding?

**No tested flow gives the Phase 244 acceleration law.** The neutral
classical equations yield zero initial cross acceleration for disjoint
cores. The joint modular clocks can give nonlocal responses. A controlled
three-dimensional translation probe gives inverse cube dependence with
the wrong sign for repulsion of equal amplitudes. No existing map turns
this probe into a charged particle. No value of alpha is inferred.

## What must be explained

Take a positive right core initially at rest, left sign s, center distance
d and susceptibility chi. In the Phase 244 conventions the required
interaction contribution is s chi alpha_model / d^2. Subtract the isolated
right motion and use a wave clock calibrated independently of d. An
unconditional prediction needs a physical state, algebra, time conversion
and identified centroid. We did not insert the Phase 209 kernel.

For the neutral flat Phase 161 sigma equations with the supplied Maxwell
field removed, identical initial data near the right support give identical
initial accelerations there. For compact disjoint profiles the difference
is exactly zero, also for the local centroid with a cutoff in the gap.
This argument assumes no independently prepared long-range field, metric
perturbation or nonlocal initial constraint. It does not exclude any of
those. A modular reference state itself is stationary. A product clock
or separate interval clocks cannot generate a remote response to a
commuting local operation. We therefore also test joint flows acting on
displaced states, keeping the reference generator fixed.

## Existing two-window clock

Differentiate the Phase 150 signed receiver phase, using the exterior
commutant clock. The spectral integrand carries exp(-2 pi i w t).
Multiply by -2 pi i w for the slope and its square for the curvature.
Use window half-width 0.125 and pulse half-width 0.05. At receiver
offset +0.02 the final estimates are

| Log-center separation | Slope | Curvature |
|---:|---:|---:|
| 0.7 | -70.64 | -769.65 |
| 1.4 | 10.43 | -2541.51 |
| 2.8 | 27.35 | -1628.17 |
| 5.6 | 20.69 | -877.03 |

The initial response is zero to within 1e-7. The final two cutoff
curvatures agree within 0.1. A direct finite difference of Phase 150
also checks the derivative convention at cutoff 48. Reversing the
pulse reverses the response by linearity. Changing the receiver offset
to -0.02 at separation 2.8 changes the curvature to +506.08. This
observable generally starts with nonzero slope. It is a response of
a detector to a neutral pulse (the derivative of a compact bump integrates
to zero). Log-coordinate separation is not a calibrated physical distance.
These measurements do not identify a force or a charge centroid.

## Conditional three-dimensional test from rest

Apply the Phase 184 finite Gaussian clock to one of the Phase 208
linear massless scalar waves in flat space. At each center use two
orthonormal real profiles: an L2-normalized radial bump
f proportional to max(1-r^2/b^2,0)^5 and g=-partial_z f/h, where
h=norm(partial_z f). Positive g amplitude is translation towards
increasing z. The four profiles are disjoint between centers for d>2b.
Compress the vacuum position and momentum covariances with Fourier
multipliers 1/(2|k|) and |k|/2 to X and Y. Both use the same normalized
radial spectral weights proportional to k^2 [j6(kb)/(kb)^6]^2.
The angular factors for even-even, even-odd and odd-odd are respectively
j0(kd), -k j1(kd)/h and k^2 [j0(kd)-2 j1(kd)/(kd)]/h^2
for left rows and right columns. The opposite mixed entry has reversed
sign. The identity multiplier recovers the Gram matrix to 2e-8.

Give the right bump unit amplitude and change the left amplitude from
zero to s with all mean momenta zero. The same joint clock is used for
the subtraction. Let G be its linear generator in position then momentum
order. The signed translation acceleration is s (G^2)_{3,0}/h in
zero-based indices. The velocity is zero. Central differences of exp(tG)
check this result. This is projection onto the translation tangent,
not an assertion that the bump translates rigidly.

| d | Modular acceleration, b=0.5, s=+1 | d^2 times acceleration | d^3 times acceleration |
|---:|---:|---:|---:|
| 2 | -0.0150322 | -0.06013 | -0.12026 |
| 4 | -0.0018721 | -0.02995 | -0.11982 |
| 8 | -0.00023385 | -0.01497 | -0.11973 |
| 16 | -0.00002923 | -0.00748 | -0.11971 |

Positive left amplitude shifts the right readout towards the left.
A negative left amplitude reverses the sign. This is opposite the
desired sign if amplitudes are provisionally identified with charges.
The scalar profile has no topological winding. In particular a small
perturbation near a constant unit map cannot represent a degree-one map.

For an isolated region we tried matching its even or odd modular rate
to the corresponding wave root-mean-square frequency. At b=0.5 the
two modular-time per wave-time factors are 3.04254 and 3.03234. At
b=0.75 they are 2.02836 and 2.02156. These are diagnostic conversions,
not a unique physical clock. Neither changes the exponent or sign.
The underlying full free wave has no instantaneous remote acceleration
from disjoint initial data. The joint modular operation differs from
ordinary propagation.

## Why an inverse cube appears

The position block of G^2 equals -F(XY), where
F(t)=log^2[(sqrt(t)+1/2)/(sqrt(t)-1/2)]. This follows by diagonalizing
as in Phase 184. For radial spectral amplitude u(k)=j6(kb)/(kb)^6
let N be the integral of k^2 u(k)^2 over positive k. The even position
cross covariance is the sine transform of u^2 divided by 2Nd, hence
u(0)^2/(2Nd^2) to leading order by integration by parts. The right
translation profile differentiates this with respect to d and divides
by h. Momentum covariance starts two inverse powers later.

With t0=X0 Y0 and t1=X1 Y1 the two isolated variances multiplied
mode by mode, the first variation of the matrix function gives

    limit d^3 a = [(F(t1)-F(t0))/(t1-t0)] Y0 u(0)^2/(N h^2)

for s=+1. The divided difference is negative. Independent Simpson
quadrature using only isolated spectra gives -0.11970216 and -0.60599218
for b=0.5 and 0.75. At d=16 the joint calculations differ by 0.0056%
and 0.0128%. These discrepancies are convergence checks, not bounds on
all model errors.

## Decision and next test

The equal-time massless covariance scales as 1/|k|. A static response
of a wave can instead involve 1/k^2. Test whether the actual winding
operation has a nonzero, correctly normalized matrix element in such
a response before using that kernel. A scalar source assigned by hand
would assume the missing coupling. The calculation does not exclude
other joint states or derive modular time from the metric.

## Reproduction

Use Python, NumPy and SciPy with OPENBLAS_NUM_THREADS=1. Run
scripts/phase245_windows.py, scripts/phase245_wave.py and then
scripts/phase245_limit.py. Data are in data/phase245. The three
wave refinements use dimensionless cutoffs 64, 96, 128 and steps
0.02, 0.01, 0.005. See Phase 150 spectrum, Phase 184 modular
construction and Phase 244 results for the project conventions.
