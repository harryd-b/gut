# Phase 253 | What must accompany winding?

[Registration](phase253-plan.md) · [Previous results](phase252-results.md) ·
[ABC calculation](../scripts/phase253abc.py) · [DE calculation](../scripts/phase253de.py)

**No unique electromagnetic coupling follows.** A compact neutral
wave map carries degree without exterior fields. A Gauss flux law
changes what an exterior observer can measure. It is an additional
physical assumption. The Phase 252 scalar Poisson assignment fails
a second-time-derivative test. A signed relative entropy difference
can be constant in separation, with a coefficient chosen by the cut.

Units c = hbar = 1. This concerns the tested flat background models,
not every possible dynamics of charged matter or gravity. We did not
use a measured value of alpha.

## A. Can winding be invisible outside the core?

Use the smooth [Phase 207](../scripts/phase207.py) hedgehog
U=(cos F, sin F x/r). Its angle decreases from pi to zero, agrees
with pi(1-r) near zero and is flat at zero beyond r=3/4. The integral
of -2 sin^2(F) F'/pi is one. Reversing the three target coordinates
changes the sign. All exterior derivatives of both maps vanish.

[Determinant integration](../data/phase253/static.csv) at 256 nodes
gave degrees +/-0.9999999975. At radii 1,2,4,8 both exteriors are
identical to the vacuum. No measurement of the local map on one of
these surfaces can tell the three cases apart. In the neutral wave-map
model with zero initial velocities the domain of dependence keeps
the exterior r>3/4+|t| in the vacuum during smooth existence. See
[Tao on wave maps](https://www.math.ucla.edu/~tao/preprints/wavemaps.pdf).
Degree is conserved since the pulled-back target volume form is closed.
This is a counterexample to necessity from topology and finite-speed
evolution. It assumes neither a stable static soliton nor an electron.

If every enclosing sphere must instead measure a nonzero flux Q,
its mean normal field is Q/(4 pi r^2). For a field with energy
integral |D|^2/2, Cauchy-Schwarz on each sphere implies

    exterior energy beyond R >= Q^2/(8 pi R).

Equality requires a uniform radial field on almost every sphere.
The requirement that winding be detectable this way is exactly what
the neutral example lacks. A neutral pair has no such net flux bound.

## B. Which assumption selects Poisson?

Ordinary plane data Radon(rho) have a perfectly good inverse rho.
Assigning that same projection to a line current j=h' instead puts
an inverse derivative into h. The Phase 251 inverse then gives the
inverse Laplacian of Phase 252 for a neutral pair. This is extra
structure. A single charged primitive has the infrared obstruction
already measured there.

In three dimensions impose div D=rho on every subregion. In Fourier
space this fixes D_L=-i k rho_hat/|k|^2 and leaves D_T arbitrary.
Curl-free decay on all of R^3, or minimizing the usual quadratic field
energy, removes D_T. Then D=-grad V and -Delta V=rho. The minimization
uses orthogonality between gradients and divergence-free fields.

As a control we convolved identical unit winding with Green functions
exp(-m r)/(4 pi r) for m=0 and 1. Outside the core, angular integration
of each shell yields flux C_m (1+m r) exp(-m r), where C_m is the
shell average of sinh(m s)/(m s). Each kernel solves its corresponding
static equation (-Delta + m^2)V=rho by the Green identity.

| Sphere radius | Poisson flux | Screened flux, m=1 |
|---:|---:|---:|
| 1 | 1.000000 | 0.754237 |
| 2 | 1.000000 | 0.416203 |
| 4 | 1.000000 | 0.093878 |
| 8 | 1.000000 | 0.003095 |

Both respect rotations and leave the degree unchanged. Only the first
has unscreened Gauss flux. The massive control changes the field law,
not the winding. No uniqueness is claimed with just a total flux at
infinity. Direct convolution and shell predictions are in [static.csv](../data/phase253/static.csv).

## C. Can a free field maintain the assigned relation?

Suppose a scalar V satisfies -Delta V=rho at every time and evolves
freely with V_tt=Delta V. Commuting derivatives forces rho_tt=Delta rho.
For the enclosed degree q(r,t) this implies q_tt=4 pi r^2 rho_r.
The neutral hedgehog equations instead give, initially at rest,

    q = 1-(F-sin F cos F)/pi,
    F_tt = F_rr + 2 F_r/r - sin(2F)/r^2,
    q_tt = -2 sin^2(F) F_tt/pi.

In the inner linear patch, the free assignment requires
2 pi sin(2 pi r) - 2(1-cos(2 pi r))/r. The signs disagree:

| Radius | Neutral q_tt | Required q_tt |
|---:|---:|---:|
| 0.05 | 0.032045 | -0.016128 |
| 0.10 | 0.246409 | -0.126496 |
| 0.15 | 0.778296 | -0.412993 |
| 0.20 | 1.680286 | -0.934166 |

The [derivative checks](../data/phase253/dynamics.csv) use two
steps, not a time evolution simulation. The same local mismatch holds
inside either core of a disjoint neutral pair, where the global
charged-sector infrared issue does not arise. This rules out the
free scalar prescription. It does not rule out a sourced field or
a constraint maintained as part of coupled dynamics.

With Gauss's law, continuity only fixes div(D_dot + J)=0. A smooth
local representation on R^3 can write D_dot = -J + curl H, but the
curl and its evolution have not been specified. A rotating spherical
core has J=rho (Omega cross x), with zero density derivative but
nonzero transverse current. A translating core has J=rho v and
rho_dot=-v dot grad rho. [Spacetime determinant checks](../data/phase253/currents.csv)
agree with the convective current within 4e-9. Halving the derivative
step reduces the continuity residual by about four. These are admissible
initial velocities. No rigid rotation at later times is presumed.
A current and a causal matter equation do not force Maxwell dynamics.
Conversely an instantaneous longitudinal projection alone is not a
physical signalling model.

## D. Quantized charge versus coupling strength

Use the explicit compact gauge control of [217](phase217-results.md)
with electric weight z>0, magnetic weight 1/z and fixed 2 pi period.
A canonically normalized transverse pair has Hamiltonian
(z D^2+k^2 A^2/z)/2. Its frequency is |k| and vacuum variances are
z/(2|k|), |k|/(2z). Their product is 1/4 for every z. Changing
z changes the separate variances in fixed holonomy units. In the
continuum Gauss sector the static unit coefficient is z/(4 pi).
Canonical commutation and speed alone do not select z.

We added a compact quantum square with a neutral external pair on
adjacent vertices. In oriented flux basis (m+q,m,m,m), m integer,
the divergence is exactly (q,-q,0,0). The Hamiltonian is electric
energy plus (1-cos theta_loop)/z. Its diagonal is
z[(m+q)^2+3m^2]/2 + 1/z and neighbor entries are -1/(2z).
All integer shifts preserve the large-gauge phase. Compare the
ground energy increase at q=1 to the q=0 first gap.

| z | Unit pair cost | Cost / neutral gap |
|---:|---:|---:|
| 0.25 | 0.093751 | 0.050253 |
| 0.50 | 0.190152 | 0.108235 |
| 1.00 | 0.448927 | 0.205357 |
| 2.00 | 0.989989 | 0.245909 |

[Cutoffs 12, 24, 48](../data/phase253/quantum.csv) change these ratios
by less than 3e-13. Reversing charge preserves the energy. The square
is a gauge-invariant finite example, not a continuum estimate of alpha.
The CSV speed and alpha_input columns belong to the separate continuum
control with the same z. Both models supply gauge variables by hand.

## E. Relative entropy and a possible area ratio

Use [Longo, Theorem 4.7](https://arxiv.org/pdf/1809.03358#page=29)
in the current normalization of [209](phase209-results.md). For a line
current j, the sum of the two half-line relative entropies is
pi integral |s-t| j(s)^2 ds. Here t is a spatial cut, not time.
The reference is the vacuum restricted to each half-line. We average
over directions and subtract both single-source readings, adding
the vacuum reading (zero). The resulting signed cross term is not
itself a relative entropy and can be negative.

Let j_b be the normalized plane projection of the positive radial
core at scale b (support radius 3b/4). Centers are at +/-d/2.
Let X,Y be independent with density j_b. Give the currents amplitudes
Q and epsilon Q, epsilon = +/-1. For d>1.5b the full angular integral
of the overlap is captured. Put mu=cos theta and change variables
from (s,mu) to (x,y)=(s+d mu/2,s-d mu/2), Jacobian d. Thus

    connected sum = pi epsilon Q^2/d E |(X+Y)/2 - t|,
    connected minus minus connected plus = pi epsilon Q^2 t/d.

The second line denotes the left reading less the right reading.
At the midpoint the first scales as b/d. Outside the projected
overlap it is pi epsilon Q^2 |t|/d. At t=d the answer is therefore
pi epsilon Q^2. At t=2d it doubles. Both apparent constants arise
from how we moved the boundary.

| d | Midpoint, b=Q=1, equal signs | Cut d | Cut 2d |
|---:|---:|---:|---:|
| 4 | 0.100633 | 3.141593 | 6.283185 |
| 8 | 0.050317 | 3.141593 | 6.283185 |
| 16 | 0.025158 | 3.141593 | 6.283185 |
| 32 | 0.012579 | 3.141593 | 6.283185 |

The [288 cases](../data/phase253/entropy.csv) include b=0.5,1,2 and
Q=1,2. A shell at radius r projects to a uniform segment. For two
segment half-widths a>=b, E|X+Y|=a/2+b^2/(6a). This independent
shell calculation and the direct overlap integral agree within
1.9e-12 on the fine grid. This is a line-sector diagnostic. Summing
half-lines does not compute a three-dimensional ball entropy.

A hypothetical horizon of radius d would give pi d^2/PlanckLength^2
in nats. Dividing the signed cross term by that reference gives
scaling b PlanckLength^2/d^3 at the midpoint and PlanckLength^2/d^2
for t=d at fixed Q. Neither is invariant. No horizon or bit-per-area
law is established for these probes. See [horizon convention](https://www.scholarpedia.org/article/Bekenstein-Hawking_entropy).

## Decision and next test

The independent missing postulate is an observable exterior flux
whose normalization and dynamics follow from the original algebra.
As a next test, try constructing a surface observable that separates
opposite windings while respecting locality and gluing. A local
functional of boundary values of the compact map is excluded by A.
Any successful construction must identify additional information
available to the surface and explain how it is fixed by the theory.
Do not infer a physical energy from a cut-dependent entropy difference.

Reproduce with NumPy and SciPy from the repository root:

    python -B scripts/phase253abc.py
    python -B scripts/phase253de.py
