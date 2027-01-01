# Phase 187 | A finite signal cone selects a common rate for one field

[Plan](phase187-plan.md) · [Phase 186](phase186-results.md) · [Calculation](../scripts/phase187.py)

**Conditional result.** For the connected scalar radial problem below,
if a compact momentum kick has a finite maximum speed of influence, all
normal frequencies have the same multiplier. No width for a microscopic
energy current is specified. The physical frequencies still differ.
Their ratios come from the supplied energy operator. Neither the absolute
time unit nor causality itself has been derived.

## Assumptions

Take a connected interval of finite length with Dirichlet walls and the
positive scalar stiffness D = −∂² + V. Use the usual Dirichlet energy
form with V bounded below by −M and locally smooth in the interior.
Allow a repulsive singularity at the origin. Assume a strictly positive
lowest eigenvalue λ₁. The statement concerns this continuum model, not
an inference of spectral positivity from a finite grid.

Write W = √D and use the autonomous canonical mode class of Phase 186.
The multiplier A has arbitrary finite positive eigenvalues a_j in the
D basis, possibly unbounded as j grows. In each mode q' = A p and
p' = −DA q. This preserves E = (‖p‖² + ‖Wq‖²)/2. With zero initial
position and momentum f, the observed displacement is

    S(t) f = W⁻¹ sin(t W A) f.

Assume that for some finite v > 0 and all sufficiently small positive t,
S(t) f is supported within distance vt of the support of f for every
compact local kick. Equivalently, two local test functions at distance
d have zero impulse pairing for vt < d. This concerns response, not
equal-time correlations. The condition extends from smooth kicks in an
interval to L² kicks there by density and the bound on S(t).

## Necessity in three steps

**1. Confinement bounds the rate.** Energy gives ‖W S(t) f‖ ≤ ‖f‖.
Consequently the spatial derivative of S(t) f has norm at most
C ‖f‖, where C = √(1 + M/λ₁). Divide the interval into cells of length
vt, shortening only the last. For a kick f_i in one cell the response
u_i is confined to an interval of length at most 3vt. It vanishes at
the ends in the trace sense, including at a physical wall. Integrating
its derivative from an endpoint and applying Cauchy–Schwarz gives

    ‖u_i‖ ≤ 3vt ‖∂u_i‖ ≤ 3vt C ‖f_i‖.

At most three expanded cells cover any point except null endpoints.
Square the sum pointwise, integrate and use disjointness of the inputs.
This gives ‖S(t)‖ ≤ 3√3 C vt. Apply the bound to one normalized mode
at a time and take t down to zero. Since sin(t w_j a_j)/(t w_j)
tends to a_j, the same finite bound holds for every a_j. No exchange
of an unbounded derivative with an infinite sum was needed.

**2. A bounded initial rate acts pointwise.** Now S(t)/t converges
strongly to A by the mode bound and square summability. Pairing separated
kicks and readouts shows that A has zero matrix elements between any
two intervals a positive distance apart. Approximate touching intervals
from within. A preserves each interval and its complement, hence commutes
with every interval projection. On step functions A therefore acts by
multiplication by g = A1. The bound ‖g 1_I‖ ≤ ‖A‖ √|I| for every
interval makes g essentially bounded, and density extends the formula.

**3. Connectedness fixes the multiplier.** The lowest Dirichlet mode
φ can be chosen strictly positive in the interior. Taking the absolute
value of a ground minimizer preserves the form. An interior zero of the
nonnegative solution would also have zero derivative, forcing the whole
solution to vanish by uniqueness of the interior ODE. But Aφ = a₁φ
and Aφ = gφ. Thus g = a₁ almost everywhere. All a_j are equal.

## Sufficiency and limits

For A = aI the equation is q_tt = a²(q_xx − Vq). The wave has a cone
of speed a. For example, integrate the positive density
(q_t² + a² q_x² + a²(V+M+1)q²)/2 on a backwards cone. Its balance
has flux −a² q_t q_x bounded by a times the density and a source
a²(M+1)q q_t bounded by a constant times the density. A shrinking
interval therefore stays at zero energy if it starts there. Dirichlet
walls carry no flux. For a singular endpoint the same local estimate
follows by bounded truncation of the positive potential and passage
to the energy solution, or by applying the estimate on the gap between
source and receiver away from the endpoint.

A numerical upper speed limit alone need not fix a. In particular any
smaller positive a still fits a larger allowed cone. A timing calibration
or measured sharp front is extra information.

- Separate connected components can have distinct a. So can two uncoupled
  fields on the very same interval, with common upper speed max(a,b).
  A universal cone bound alone cannot synchronize the particle spectrum.
- The [Phase 150 audit](phase150-results.md) separates entanglement from
  signalling under separated operations. It does not impose a support
  condition on subsequent joint dynamics. The cone is an additional
  physical input. The supplied spatial metric and gradient energy matter.
- The theorem assumes a scalar mode law and full access to arbitrary
  local kicks. A few detectors, a bounded group velocity or a finite
  observation threshold cannot supply this hypothesis.

## From lattice tails to a continuum statement

One sufficient test is convergence of impulse pairings on fixed smooth
probes together with a mesh-independent v and vanishing pairings as
h → 0 for each fixed d > vt. For example a bound by a probe-dependent
constant times exp(−μ(d−vt)/h) with μ > 0 suffices. The resulting limit
then obeys the theorem if it belongs to the stated class. This argument
takes h to zero before differentiating in time.

There is genuine microscopic freedom. Consider the usual positive
nearest-neighbour D_h with ‖D_h‖ ≤ K²/h² and A_h proportional to
I + h²D_h with a bounded normalization tending to one. The impulse
series has terms

    (−1)^n t^(2n+1) A_h (D_h A_h²)^n / (2n+1)! .

Their bandwidth is at most 1+3n. At separation d only n ≥ (d/h−1)/3
contribute. With B bounding ‖A_h‖, each norm is at most
B|t| (KB|t|/h)^(2n)/(2n+1)!. For d > 3eKB|t| and sufficiently fine
mesh the factorial bound gives a geometric tail with ratio at most
1/4 using (2n)! ≥ (2n/e)^(2n). This is a conservative finite cone,
not its sharp speed. The wave choice has the same bound. At fixed
physical frequencies h²D_h disappears. More directly, before calibration
the impulse difference on a probe f_h is bounded by
|t| h² ‖D_h f_h‖ by the Lipschitz bound on sine. Smooth probes away
from the origin have bounded ‖D_h f_h‖. Normalization tending to one adds
a vanishing term. Thus both choices yield the same smooth-probe limit
wherever the reference converges, even though their fastest modes differ.

## Numerical checks

![Two necessary tests](../data/phase187/cone.png)

The [string](../data/phase187/string.csv) has length 12 and eleven meshes
from 600 to 614,400 subintervals. Each law uses one inner-probe slope
normalization per mesh. The table shows ‖S_h(h)‖/h. The index h in
parentheses is a time in model units. Growth here is a diagnostic of
high frequencies, not a proof about a continuum limit.

| Multiplier before calibration | Coarsest | Finest | Interpretation |
|---|---:|---:|---|
| I | 1.00 | 1.00 | Wave |
| W | 1.92 | 61.44 | Unbounded continuum multiplier |
| I + D | 2.28 | 230.81 | Unbounded continuum multiplier |
| I + (I+D)⁻¹ | 1.84 | 1.84 | Bounded but nonlocal |
| I + h²D | 1.19 | 1.23 | Mesh correction |

The fitted endpoint powers over the last three halvings are 0.5000
and 0.6667 for the two diverging cases. For frequency proportional to
w^p the largest impulse divided by time is expected near w of order
t^(−1/p), giving t^(−1+1/p) for p = 2,3. Their fixed continuum laws
are excluded directly by step 1.

The bounded alternative is more revealing. On a homogeneous line its
positive-wavenumber dispersion before calibration is k + k/(1+k²).
The derivative 1 + (1−k²)/(1+k²)² is bounded, yet (I+D)⁻¹ spreads
an initial kick. The position response has a nonzero first derivative
at distant sites. In the charged box of length 18, centres 0.4 and 1.6,
half-width 0.2, the slopes are 0.008742, 0.008739 and 0.008738 on
successive refinements. The direct tridiagonal inverse and spectral
answer agree within 2.2e-13 across all grids. The theorem excludes this
nonconstant bounded multiplier by steps 2 and 3.

[Radial summaries](../data/phase187/radial.csv) and [pair tests](../data/phase187/pairs.csv)
use the Phase 185 grids and both backgrounds. The free outer wall 18
inner broad calibration transfers to every radial case at that h.
There are 144 comparisons per law. Before 90% of the support gap the
wave reached at most 1.09e-8 of its post-contact peak. The maximum
relative sampled waveform error of the mesh correction fell from 58.5%
to 20.5% to 5.90%. For the fixed polynomial even the smallest sampled
early fraction exceeded 10%. The initial separated slope there vanishes
to numerical precision, so checking that slope alone misses the failure.

All modal terms are evaluated at the sample times. For modes above
0.5 radians per step, sums of absolute weights bound their contribution
at any time. The worst amplitude bound is 0.00336 of the reference peak
and the worst absolute slope bound is 0.107, both for the fixed polynomial.
Reported early maxima are sampled lower bounds. The slope column uses
the exact modal derivative, independent of the sampling interval.

## Reproduction

From the repository root with NumPy, SciPy, pandas and Matplotlib installed,

~~~powershell
$env:OPENBLAS_NUM_THREADS=1
python scripts/phase187.py repeat187
python scripts/phase187_plot.py repeat187
~~~

A fresh archive of a3c3e3f reproduced the three CSV tables within absolute
1e-10 and relative 1e-8 tolerances. The plot was added afterwards.

The next question is whether **interaction** forces two fields to share
a rate. Test a coupled two-component energy with distinct candidate
kinetic rates. Separate the restrictions imposed by energy exchange
from those already encoded in a common kinetic metric.
