# Phase 134 - What would turn a length into a physical mass?

23 December 2026 | Unrefereed | [Registration](phase134-registration.md) |
[Translation argument](phase134-bridge.md) | [Controls](../scripts/phase134_mass.py) |
[Data](../data/phase134.csv)

**Decision.** The tested internal readings and kinematics leave mass
ratios undetermined even after one mass is fixed. An independent common
time evolution with a carrier-dependent rest spectrum would be needed.
The charge-normalized erasure rate recovers the original length exactly.

## Matched carriers, different predictions

On each of the 13 Phase 126 octagons use a and the words
a^k b a^(1-k) b^-1 for k = 2,3,4. Each abelianizes to a. Its first
coordinate is one, excluding a proper power. All four have the same
signed readings (0,1,1,1) against the marked generators. The distinct
computed lengths distinguish the classes. Hold charge, frame and
oscillator occupation fixed. This is a geometric example of the
[MASS-1](phase106-MASS1-conjecture.md) pattern. No occupation of
these carriers by particles is assumed.

Fix the reference length l0 once at the regular a. Normalize both
candidate masses to one there. Keep this calibration across deformations.

| Regular word index | Length | m = l/l0 | m = (l/l0)^2 |
|---|---:|---:|---:|
| 1 | 3.057142 | 1 | 1 |
| 2 | 10.790018 | 3.529446 | 12.456991 |
| 3 | 17.041898 | 5.574455 | 31.074543 |
| 4 | 23.162432 | 7.576499 | 57.403337 |

For each of the 52 word/shape inputs, both positive assignments give
consistent rest values, boosts and low-momentum curvature. The script
checks five positive null momentum settings and three rapidities per
shell. The central difference step decreases from 0.02m to 0.01m.
Relative curvature error falls below 0.00003. These 104 checks validate
the imposed dispersion and numerical implementation only. The analytic
freedom in the second translation is the reason both pass.

Q=1,2 in the CSV are scaling controls, not a derived charge lattice.
At fixed word the raw rate quadruples and both assigned masses stay
fixed. Within one chosen charge sector that test cannot distinguish
raw and normalized rates. The two lengths on the same carrier across
metrics likewise represent different backgrounds, not different
particles living in one geometry.

## A tempting gap depends on the clock

[Phase 115 GAP-a1](phase115-VAC1-vacuum-EM-matter.md) proposed an
uncalibrated overlap proportional at leading order to (epsilon/d)^alpha,
alpha = Q^2/(2 pi). Test this leading expression conditionally. It is
a regulated profile overlap, with no demonstrated physical Euclidean
propagator. Only the ratio d/epsilon enters this calculation.

Set u = log(d/epsilon). Under n repetitions of a hyperbolic dilation
of log scale l in an adapted coordinate, take u = u0 + n l. The model
then gives exactly

    -log(C_n/C_0) = n alpha l = n D.

This is an attractive way to reproduce E1. But two different time
assignments to those very same samples give different fitted gaps.

| Trial physical elapsed time | Decay per time |
|---|---|
| tau n, same duration per primitive step | D/tau |
| tau n l, same duration per unit log scale | alpha/tau |

Here tau is positive. The second rule removes all length splitting.
For a fixed positive increment in d at fixed epsilon the leading
power law instead gives a vanishing asymptotic log slope if extrapolated
to arbitrarily large d. Such an extrapolation need not be valid on a
compact boundary. The dilution of a cutoff is not physical time either.
The table is an algebraic reparameterization, not an assertion that
the chosen regulated profiles actually follow either evolution.

There is a further consistency test. If two carriers sample one
continuous dilation flow with the same conversion to time, the elapsed
time map must satisfy T(u+v)=T(u)+T(v). Continuity fixes T(u)=tau u
by rational subdivision. The length-independent tick per primitive step
cannot then hold for two unequal l. Conjugate axes need not share
one lab clock, so the premise is substantive. A theory of equal-duration
primitive steps needs a distinct dynamical justification. Even a true
decay gap would still need a rest projection and momentum response.

## A conditional distinction from carrier growth

Count each primitive carrier once with unit weight, including separate
carriers of equal length, on a closed hyperbolic surface of curvature
minus one. Compare the full list and a single fixed oriented homology
class. [Petridis and Risager, equations (1.1) and (1.4)](https://arxiv.org/pdf/math/0509513)
give cumulative counts asymptotic to a positive constant times

    exp(L)/L^b,    b = 1 (all),    b = g+1 (fixed class).

Thus even a single proposed generation family grows exponentially.
Where all these labels are retained, consider the formal rest-weight
sum of exp(-beta m(l)) for beta > 0. The count in [n,n+1) has the
same order as exp(n)/n^b by differencing (use consistent endpoint
conventions). For m = A l^s with A,s positive this gives

| Growth | All carriers | One fixed class |
|---|---|---|
| s < 1 | Diverges | Diverges |
| s = 1, beta A < 1 | Diverges | Diverges |
| s = 1, beta A = 1 | Diverges | Converges |
| s = 1, beta A > 1 | Converges | Converges |
| s > 1 | Converges | Converges |

For s unequal to one use the endpoint weights as bounds, since the
weight need not be comparable across a whole bin. At the linear boundary
the j-th unnormalized mass moment in a fixed class has the convergence
test sum n^(j-g-1). In genus two the mean is finite and the second
moment diverges logarithmically in the length cutoff. Even though both
mass laws satisfy kinematics, they make different statements about
the tower of carriers under the same counting assumptions.

This is a counting diagnostic, not a measured limiting temperature.
There is no derived requirement that the sum be finite for every beta.
Removing carriers, counting only distinct masses or adding momentum
and interaction weights can alter the test. It selects neither law
without independent physics.

## Next decision

Require a candidate common physical translation generator before any
particle fit. Hold the state, clock and calibration fixed and derive
a rest-projected correlation for the first two words. A valid derivation
must explain why the operator couples to those states, how momentum is
defined, and why changing the sampling interval cannot change their mass
ratio. If no such generator can be constructed beyond the Phase 103
obstruction, record a new dynamical postulate explicitly before using
it. More length data alone cannot resolve this ambiguity.

Reproduce with NumPy and SciPy from the repository root

    python -B scripts/phase134_mass.py --out data/phase134.csv
