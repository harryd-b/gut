# Phase 254 | What can an enclosing surface know?

[Registration](phase254-plan.md) · [Prior phase](phase253-results.md) ·
[ABC code](../scripts/phase254abc.py) · [DE code](../scripts/phase254de.py)

**Decision.** The neutral surface data fix a fractional winding and
track changes, leaving an integer undetermined. Modular covariance
does not supply that missing record. Information minimization selects
a field once local flux constraints are supplied. Equal-capacity
surface models can give an inverse-radius sum with different
coefficients. No value of the fine-structure constant follows.

## A. Fillings with identical boundaries

There are two different reconstruction questions. A two-sphere alone
does not determine the spatial manifold that fills it. A three-ball
and a three-torus with an open ball removed can have identical boundary
collars and different fundamental groups (trivial versus Z^3, by
van Kampen). This is a topological example, without field equations
or gravitational boundary constraints.

Even fix the interior to be a three-ball. For a smooth unit map U to
S3 integrate its pulled-back oriented volume normalized to total one.
Glue two extensions along their common boundary, reversing the second
orientation. The difference of integrals is the integer degree of
the glued map, by the [degree theorem, section 5.4](https://people.math.ethz.ch/~salamon/PREPRINTS/difftop.pdf).
One may flatten normal derivatives in a collar by a boundary-fixed
homotopy without changing the integral. Hence the fractional class
modulo one is determined by the boundary. It need not identify any
integer. A compact interior winding shifts that integer invisibly.

An explicit test uses the radial Phase 161 convention. Interpolate
smoothly from F=m pi on r<=0.2 to a common F=beta on r>=0.7.
All angular and normal boundary records agree for fixed beta.

    W = m - (beta - sin(beta) cos(beta))/pi.

At beta=pi/3, the four integrals are -1.195501, -0.195501,
0.804499 and 1.804499. At beta=0 the exterior is exactly vacuum
and the four windings are integers. The common collar at nonzero
beta has angular structure. No static equilibrium is assumed.

For beta increasing by 0.22 from pi/3, integrating the outward
flux (2/pi) sin^2(beta) d beta gives 0.11705165 in all four cases.
The final W equals the initial W less that flux. These are prescribed
smooth histories testing the conservation identity. With a known
initial value and full flux record, changes determine the answer.
Without it these histories retain the integer ambiguity. This does
not exclude reconstruction from much richer dynamical measurements.
[Two integration orders](../data/phase254/fillings.csv).

## B. The minimum record depends on the task

Let the hidden winding be uniform on -1,0,1 with a common vacuum
collar. A measurement of that collar alone carries zero information
about the label. The best success probability is 1/3. A requirement
of perfect recovery demands three distinguishable records, log2(3)
bits of mutual information or two fixed-length binary digits. Just
distinguishing the two signs would require one bit for equal priors.
There is no finite universal record size for all integers.

For n equiprobable labels and error e, the uncertainty remaining
is at most h2(e)+e log2(n-1): specify whether decoding failed and,
if so, which other label occurred. The symmetric channel with equal
probability for each wrong label saturates this bound.

| Ternary error | Minimum mutual information, bits |
|---:|---:|
| 0 | 1.584963 |
| 1% | 1.494169 |
| 10% | 1.015967 |
| 25% | 0.523684 |
| 2/3 | 0 |

See [channel tests](../data/phase254/bits.csv). Exact copies of a
classical label on many surfaces still have joint label entropy
log2(n). No repeated erasure, running cost, or energy per bit follows.

## C. Modular compatibility does not copy charge

The finite control uses an inner direct sum of three two-by-two matrix
algebras, embedded as A_x tensor identity in nine outer blocks (x,y)
of four-by-four matrices. The inner label x and outer readout y are
central. The outer algebra includes the inner record, as required by
nesting. The test concerns the particular new surface readout y.

Give block (x,y) the faithful density p_xy times tau tensor eta,
with tau and eta fixed positive trace-one matrices. Take p_xy to be
the symmetric ternary channel joint probabilities in B. For any
positive weights with the same row marginals, conjugation by the
imaginary powers of the density cancels p_xy. The restricted flow
on A_x is conjugation by tau to the same imaginary power. Thus the
modular action on both algebras is independent of how often y agrees
with x, even for an observable not commuting with tau.

At modular time one the test observable changes by 1.737 in Frobenius
norm, with restriction mismatch below 1e-12. The mutual information
between x and y ranges from 1.494 bits to zero in the faithful examples.
Exact copying can be implemented by a shared central label, or as the
zero-error limit losing faithfulness on off-diagonal sectors. It is
an additional identification. The full states, unlike their modular
automorphisms, distinguish these probabilities. The example does not
classify all continuum inclusions. [Flow checks](../data/phase254/nesting.csv).

In particular, if an extra charge record is additive and only depends
on integer winding, its value must be c times W by additivity on Z.
If records also glue with opposite interface orientations, the outer
minus inner record is the intervening shell charge. They coincide
for an empty shell. Neither the existence of that record nor c follows
from modular invariance of the center.

## D. What entropy minimization selects

On a cube let B be oriented cell-face incidence with outward external
faces. Let q be one unit at the central cell and F the mean signed
face flux. For Gaussian reference covariance C>0 the smallest relative
entropy in nats at mean F is F^T C^-1 F/2. Exponential tilting gives
a Gaussian with the same covariance, and any distribution with that
mean adds its relative entropy to the tilted law. These are constraints
on expectations, not exact flux constraints on every noise realization.

* With no source constraint the minimizing F is zero.
* Fixing only total exterior flux to one gives F=C e/(e^T C e),
  where e selects exterior faces. With diagonal C all interior fluxes
  vanish. This solution makes no record of the source position.
* Require every cell to record its enclosed source through oriented
  faces. Then BF=q already expresses discrete Gauss law. Minimization
  gives F=C B^T p, with B C B^T p=q and zero exterior potential.
  A scalar uniform C gives the ordinary discrete Poisson equation
  up to scale. Summing cells cancels internal faces.

| 13 cubed cells, unit covariance | Exterior flux | Central divergence | Minimum cost, nats |
|---|---:|---:|---:|
| Unconstrained | 0 | 0 | 0 |
| Exterior only | 1 | 0 | 0.00049310 |
| All cells | 1 | 1 | 0.12137700 |

Doubling C leaves the local solution unchanged and halves its cost.
Quadrupling only the z variance changes the fraction exiting via the
two z faces from 1/3 to 0.80869. The [three mesh sizes](../data/phase254/network.csv)
also test orthogonality to divergence-free variations. These are
unit-spacing network controls, not a continuum extrapolation.

## E. Same area, different coefficient

Grant a sphere the hypothetical horizon budget pi r^2 in nats using
Planck length as length unit, as in [242](phase242-results.md).
There is no independently established horizon for the model cores.
Allocate N=floor(pi r^2/(3 ln 2)) independent eight-state cells.
Both models have 3N bits of capacity, identical charge increments
and zero mean in the uniform ensemble. Of eight states per cell,
a carry +1, a carry -1 and 8-2a carry zero. Test a=1 and 2.
The one-cell charge variance is a/4.

For total charge m, the multiplicity is the coefficient of x^m in

    [a/x + (8-2a) + a x]^N.

The entropy deficit delta_N=log(multiplicity(0)/multiplicity(1))
is a difference of log counts. It is neither the information needed
to read a label nor the relative entropy between two disjoint sharp
sectors. The latter would be infinite for an exact sector measurement.

The characteristic function is phi(theta)=1-(a/4)(1-cos theta).
The relative count loss is the ratio of integrals of
(1-cos theta) phi^N and phi^N. Rescale theta by 1/sqrt(N).
The unique maximum of phi is at zero on [-pi,pi]. Gaussian asymptotics
give N delta_N -> 1/(2 variance)=2/a. The code checks exact integer
counts up to N=512 and Fourier quadrature at two orders to N=32768.
At the largest N the [scaled deficits](../data/phase254/capacity.csv)
are 2.000031 and 0.999985. Blank exact entries mark large N where
only the integral was evaluated.

Now additionally assume independent shell microstates conditional
on the shared charge, one shell every h Planck lengths. The log-count
differences then add. From R inclusive to 16R exclusive,

    R sum delta_N -> 3 ln(2) (1-1/16) / (2 pi variance h).

| Multiplicity a | Spacing h | R times sum at R=512 | Limit |
|---:|---:|---:|---:|
| 1 | 1 | 1.242365 | 1.241075 |
| 2 | 1 | 0.621182 | 0.620538 |
| 1 | 2 | 0.621828 | 0.620538 |
| 2 | 4 | 0.155780 | 0.155134 |

[Shell runs](../data/phase254/shells.csv). The power 1/R arises from
summing 1/r^2 with fixed radial spacing. R is the inner radius of
one stack, not the distance between two charges. Neither an interaction
energy nor a two-body Coulomb law has been computed. Changing cell
multiplicity or sampling independently changes the coefficient.
Capacity alone fixes neither the charge variance nor the energy
conversion. No experimental constant was used.

## Next discriminating test

Compare a single shared microscopic flux ensemble on adjacent shells
to the independent-shell ansatz. Demand a consistent marginal when
an intermediate surface is removed. Determine which variance and
radial correlations, if any, are selected without fitting a coupling.
Test a neutral separated pair by subtracting both self costs before
claiming an interaction, and keep any energy calibration independent.

Run python -B scripts/phase254abc.py and python -B scripts/phase254de.py
with NumPy and SciPy from the repository root.
