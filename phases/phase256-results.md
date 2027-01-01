# Phase 256 | Can source-free flux predict the discrete pair cost?

[Plan](phase256-plan.md) · [Precision extension](phase256-extension.md) ·
[Sampler](../scripts/Phase256.java) · [Analysis](../scripts/phase256abc.py) ·
[Calibration](../scripts/phase256def.py)

**Conditional pass for one of the two face designs.** For a=2, the
source-free winding fluctuations predict the opposite-charge pair
coefficient within sampling uncertainty on both larger tori. For a=1
the fluctuations instead disappear with size. Neither the conversion
to physical time nor the flux assigned to an elementary winding is
fixed. No measured electromagnetic constant entered these tests.

## A. Discrete ensemble and validation

Keep the [255](phase255-results.md) face states -1,0,1 with multiplicities
(a,8-2a,a). Replace the open exterior by periodic L^3 cells. Opposite
faces are identified and total divergence must vanish. There is no
isolated unit charge sector here. A neutral pair and the vacuum are
allowed. The largest grid has 13,824 sites and 41,472 shared links.

The worm has a fixed tail at zero, a mobile head x and divergence
delta_0 minus delta_x. Propose a uniform oriented neighbor, add one
unit along the edge and move the head if accepted. Reject overflow,
accept erasure, accept creation with probability a/(8-2a). Reverse
steps have the reciprocal weight ratio. Thus detailed balance holds
on the extended state space. Occupation of x relative to zero gives
C(x)=Z_pair(x)/Z_vac. Sample every attempt including rejections.
Closed visits have exactly the divergence-free distribution at
stationarity. Separate seeds supply closed visits for B and endpoint
counts for C. Updates are sampling operations, not physical dynamics.

Original runs used 12 chains per stream per size and design, zero
initial flux and warmup equal to 1/8 the retained attempts. Per chain
the validation used 2 million attempts, a=1 used 12 million and a=2
used 60 million for B and 120 million for C. A large time split on
L=24 motivated a separately registered extension of a=2 only, with
24 new chains per stream, 120 million attempts each for B, 360 million
and 720 million for C at L=16 and 24 respectively. Both runs are
retained separately. Two halves are stored for each chain.

For L=2 the two parallel links per neighbor pair can be summed at
fixed difference. Their conditional sum has zero mean, allowing exact
flux second moments. Enumerate four-edge layers and join them through
vertical differences with integer multiplicities. All eight [checks](../data/phase256/validation.csv)
lie within 1.56 chain standard errors of the exact results. Tests
also verify final divergence, endpoint totals and disjoint seed sets.

## B. Independent prediction

For each closed visit let W_i be the signed flux across a periodic
section normal to i. Conservation makes all parallel sections equal,
so W_i is the sum of all i links divided by L. By reversal the mean
is zero. Measure v_L=mean(sum_i W_i^2)/(3 L).

If the coarse cost is sum F^2/(2v), uniform flux W/L^2 has cost
W^2/(2 v L) per direction. The broad Gaussian sector distribution
then predicts v_L approaching v. Under that same effective description
the cost of opposite unit sources is a separation-independent self
term minus G_L(x)/v, with G_L the inverse periodic graph Laplacian
excluding its constant mode. This relation is a hypothesis for the
bounded ensemble. It uses the long-wavelength variance, not the
variance of an unconstrained link. No pair counts enter the prediction.

| L | a=1 original v_L | a=2 original v_L | a=2 extension v_L |
|---:|---:|---:|---:|
| 8 | 0.000236 | 0.59609 | |
| 12 | 0.00000216 | 0.59204 | |
| 16 | no winding seen | 0.59963 | 0.59961 +/- 0.00209 |
| 24 | no winding seen | 0.60511 | 0.58958 +/- 0.00393 |

The original and extension values at 24 differ by about two combined
standard errors. Retain this as a finite-sampling caution. [Original](../data/phase256/vacuum_summary.csv)
and [extension](../data/phase256/extension/vacuum_summary.csv).
The raw reciprocal columns are diagnostics only for a=1.

**Why the dilute design fails.** Each open unit flow contains a simple
oriented occupied path from source to sink. Erasing a chosen path
leaves a closed flow. For each fixed path the erasure is injective,
and the ratio of weights is r^length with r=a/(8-2a). There are at
most 6 times 5^(length-1) paths. For a=1 this bounds C(x) by
(6/5)(5/6)^d/(1-5/6), where d is graph distance. Every nonzero W
also requires an occupied noncontractible cycle of length at least L.
Erasing one and summing over starts gives a probability bounded by
the same geometric tail at L times L^3. Since |W_i|<=L^2, v_L tends
to zero. This is an asymptotic bound, not an estimate of the rare
event rate on a particular grid. The bound gives no conclusion for a=2.

## C. Pair comparison

Fit log C(x) to an intercept plus beta G_L(x) at distances from the
registered minimum to L/2. Use G_L from the spatial Fourier symbol
4 sum_i sin^2(pi n_i/L). Average counts over cubic symmetry orbits
before logs, restoring orbit multiplicity in regression. The intercept
absorbs the source self cost. Standard errors use scatter of independent
chain estimates divided by sqrt(chain count), not individual visits.
Ratio errors combine independent streams to first order. These errors
exclude finite-volume, thermalization and model errors.

The original a=2 primary fitted/predicted ratios at L=8,12,16,24
were 0.996, 1.015, 1.034, 0.930. At 24 the first and second halves
gave beta 1.305 and 1.766, and the distance-four ratio was 0.834.
The original run alone did not establish stability. Zero-count fits
are marked nan. See [original fits](../data/phase256/fits.csv).

| Extension L | Minimum d | 1/v_L | Pair beta | Pair / prediction |
|---:|---:|---:|---:|---:|
| 16 | 2 | 1.6678 | 1.6916 | 1.0143 +/- 0.0168 |
| 16 | 3 | 1.6678 | 1.6861 | 1.0110 +/- 0.0214 |
| 16 | 4 | 1.6678 | 1.6846 | 1.0101 +/- 0.0306 |
| 24 | 2 | 1.6961 | 1.7064 | 1.0061 +/- 0.0281 |
| 24 | 3 | 1.6961 | 1.7070 | 1.0064 +/- 0.0344 |
| 24 | 4 | 1.6961 | 1.7019 | 1.0034 +/- 0.0436 |

All [extension fits](../data/phase256/extension/fits.csv) pass the
10% point criterion. The primary estimates are within the margin
even at two standard errors. The L=16 primary halves give 1.738 and
1.645, and L=24 gives 1.713 and 1.700. These finite sizes support the
coefficient relation under the assumed Green function form. They do
not prove the infinite-volume phase or exclude other distance laws.

Additional [two-distance check](../data/phase256/contrast.csv):
compare log[C(2)/C(L/2)] along the axis directly to the Green function
difference divided by v_L. No fitted intercept or slope enters. At
16 predicted 0.04896, measured 0.04912 +/- 0.00141. At 24 predicted
0.05738, measured 0.05706 +/- 0.00145. The check uses the same
extension chains. It is not another independent experiment.

## D. Time and energy

A minimal exact loop of two oppositely oriented links at zero divergence
has sector probabilities proportional to (4,16,4) for a=2. Grant this
classical mixture a full matrix algebra to allow nontrivial modular
flow. Let K=-log rho and H=epsilon K. With hbar=1 any epsilon>0
gives the same Gibbs state at inverse temperature 1/epsilon and the
same modular action at physical time s/epsilon. The [matrix test](../data/phase256/modular.csv)
varies epsilon from 0.25 to 2. The gap varies eightfold while the
action on a noncommuting observable is identical. This is a clock
ambiguity when no physical time or temperature is supplied. If a
known physical wave frequency and its modular frequency belong to
the same dynamics they can calibrate epsilon. This ensemble supplies
no such identification. Within a fixed sector a constant energy
offset also cancels from the normalized state.

There is a separate obstacle to identifying v_L with a photon vacuum
variance. In the canonical control of 217 a normalized transverse
mode has Var(D_k)=|k|/(2z). The static Gaussian model would instead
give transverse variance v independent of k. Matching them at all
long wavelengths would require a varying z. The [control](../data/phase256/photon.csv)
uses lattice momentum 2 sin(pi/L) and a constant extrapolation of
the measured global stiffness. It does not measure nonzero momentum
modes or equate a global flux with a photon. Here 'vacuum' means
the source-free statistical sector.

## E. Is elementary winding a primitive flux?

[Phase 216](phase216-results.md) supplies signed transported degree
through five cuts. Reusing the finest [histories](../data/phase216/transport.csv)
recovers the same integer to within 1e-5 on each path. Additivity
and orientation reversal allow F(W)=m W for every integer m.
[Transport checks](../data/phase256/transport.csv) for m=1,2,3 preserve
return, sign and single-valued phase under a 2 pi shift. We explicitly
built [bounded flux configurations](../data/phase256/paths.csv) with
one to three disjoint paths between the same sites and parallel cycles
carrying the same multiples through every periodic section. All links
respect the unit bound. The integer statement concerns charge labels,
not unlimited capacity of one lattice site. Surjectivity onto the flux
lattice would impose |m|=1. No operation here forces that extra premise.

## F. Coefficient audit

In the convention G(d) ~ 1/(4 pi d), divide both slopes by 4 pi.
[Extension results](../data/phase256/coefficients.csv), primary window:

| L | Source-free prediction | Pair estimate |
|---:|---:|---:|
| 16 | 0.13272 | 0.13461 +/- 0.00218 |
| 24 | 0.13497 | 0.13579 +/- 0.00368 |

The unconstrained a=2 variance 0.5 would instead give 0.15915.
These numbers describe the dimensionless log-count cost in lattice
units. To infer a physical coupling within the quadratic theory needs

    alpha_model = [epsilon ell/(hbar c)] m^2/(4 pi v).

Only unit lattice sources were sampled. Quadratic scaling in m is
conditional at long distance. No theory input selects a, epsilon ell
or m. We therefore stop before comparing to measured alpha.

## Reproduction and next test

Compile scripts/Phase256.java with JDK 11 into a scratch class directory.
Run java -cp <directory> Phase256 then the same command with argument
extra at the repository root. Both use up to 16 threads. Seeds and
attempt counts are recorded with each half-chain. Run python -B
scripts/phase256abc.py and python -B scripts/phase256def.py with NumPy
and SciPy. The analysis alone reuses the saved sampling tables.

Next measure the source-free transverse structure factor at nonzero
momenta with the global flux removed. Test constant versus linear
small-momentum behavior before using it as a quantum vacuum input.
