# Phase 262 | Does the static response predict transverse dynamics?

[Plan](phase262-plan.md) | [Frozen confirmation](phase262-supplement.md) | [Phase 261](phase261-results.md)

**A fresh measurement detects a positive finite-time shift on the
8-cube.** The shift is about half the central Gaussian prediction.
The data do not determine an infrared speed. Within each tested
volume the periodic Coulomb shape predicts separation dependence
better than constant tension by held-out RMS. The Planck-area test
admits distinct interaction strengths at the same entropy.

## A. A guide sensitive to long wavelengths

Use the bounded a=2 parent, electric term z n/2 and the corrected
Poisson sampling of Phase 261. Keep b=z/8. Let P be the sum of
squared magnitudes of six unnormalized transverse Fourier amplitudes,
one positive first harmonic along each axis for each other polarization.
Modify the guide to exp(-b n - a P/V) with

    k = 2 sin(pi/L)
    a = [sqrt(1 + 2 v .625 z / (.35 k^2)) - 1] / (2 v).

Use v=.5895756573 and the previous static estimate .625 only to
choose proposals. Halve a on the open L=2 check where positive and
negative harmonics coincide. This Gaussian-inspired trial function
does not impose a target dispersion. The measured comparison later
uses an independent static estimate.

For local guided jump probability p and d=a change(P)/V, rescale
the jump weight by exp(-d). Divide by f=1-p+p exp(-d) to sample.
Add log(f) on every allowed proposal and d on acceptance to cancel
the nonlocal endpoint ratio. Keep the local log normalization and
b(n_end-n_start) correction. Only two complex amplitudes change per
plaquette. Their squared increments sum to 8 sin^2(pi/L). Check
against direct Fourier sums at segment boundaries to 1e-7.
See [sampler](../scripts/Phase262.java).

## B. Open cube validation

At z=.025 check neutral and unit-pair sectors. Use the 69- and
54-state bases and reconstruct the transformed kernel independently.
Compare amplitude, occupation, single-link second moment and lag-four
product at T=64,128,256 with exact Hermitian evolution. Each case
uses 16 chains of 1,024 paths. All 24 comparisons pass the pre-set
four-error rule. Maximum deviation is 2.57 chain standard errors.
At 256 the effective fractions are .706 and .787. The old local
guide gave .690 and .774 on separate samples. This is a small system
check. See [validation](../data/phase262/validation.csv).

## C. Stronger deformation

At L=8,12,16,24 take 48,24,12,6 paths respectively per chain
with 16 chains. Use 384 initial and 16 intervening base sweeps,
restoring the starting configuration after each projection.
Each path supplies all four nested T values. Use separate seeds per
arm. Delete one chain at a time for errors. Require effective weight
fraction (sum w)^2/(N sum w^2) >= .10 and largest chain mass <= .25.

| L | Local guide passes at z=.025 | Fourier guide passes at .025 | Fourier guide passes at .01 |
|---|---|---|---|
|8|8, 16, 32|8, 16, 32, 64|8, 16, 32, 64|
|12|none|8, 16|8, 16, 32, 64|
|16|none|8|8, 16, 32|
|24|8|none|8, 16|

Thus usable .025 windows increase from 4 to 7 of 16. The gain
is uneven. At L=8, T=64 the new fraction .107 barely passes.
At L=24, T=8 the local guide passes with .129 while the new guide
gives .036. These small samples cannot establish a uniform efficiency
improvement. Passing the gate cannot exclude bias from rare paths,
slow mixing or finite projection. Rejected estimates are NaN in
[modes](../data/phase262/modes.csv).

## D. Shape at fixed volume

Replicate the Phase 261 endpoint heat bath with fresh seeds, 32
chains per size and floor(30 million / L^3) sweeps after 512 warm
sweeps. For each d measure the z=0 derivative of the projected
energy relative to d=1, (mean n_d - mean n_1)/2. Within each L,
normalize both curves at d=2. Predict every d>=3 with no further
adjustment. The two shapes are d-1 and

    G(1)-G(d)+(d^2-1)/(2 L^3),

using the periodic inverse positive Laplacian with zero mode removed
and the uniform cost for fixed flux. The normalization is independent
across volumes. All distances in each chain are deleted together
in jackknife replicates to preserve covariance.

| L | Observed d=L/2 | Coulomb prediction | Linear prediction | RMS Coulomb | RMS linear |
|---|---:|---:|---:|---:|---:|
|6|.05325 +/- .00622|.05149|.07221|.00176|.01896|
|8|.06983 +/- .01155|.05476|.10111|.01186|.02390|
|10|.07856 +/- .03628|.11899|.27598|.04033|.14694|
|12|.13717 +/- .07058|.08815|.24731|.02480|.08614|

The table errors describe observations only. [Residuals](../data/phase262/pairs.csv)
include calibration uncertainty. The equally weighted mean endpoint
residual over independent sizes is .00635 +/- .02057 for Coulomb
and -.08945 +/- .04503 for linear. Omitting L=6 gives .00788 +/-
.02739 and -.11295 +/- .06002. The latter discrepancy weakens from
1.99 to 1.88 errors. The evidence favors the periodic Coulomb shape
over the sampled range. A confining term at longer range remains open.

Separately, fit all distances through the origin without weighting to
estimate a shared amplitude for E. The Coulomb derivative g'(0) is
1.0993 +/- .2762, or 1.1429 +/- .3141 without L=6. This is a new
sample, independent of the .625 +/- .207 Phase 261 estimate. The two
differ by about 1.37 combined errors. No observed coupling was used.
[Volume fits](../data/phase262/volumes.csv) | [Combined](../data/phase262/combined.csv)

## E. Static prediction and a fresh dynamical measurement

Use k_m=2 sin(pi m/L) for m=1,2. Average six real transverse
products at symmetric lags 0,2,4. E04=log(C0/C4)/4. The drift is
E02-E24. Compare the shift against independent zero-tilt runs.
As in Phase 260 set D=.35, gamma=2 v D, w0=D k^2 and

    w^2 = w0^2 + gamma z g'(0) k^2
    u(t) = cosh(w t) + (w0/w) sinh(w t)
    E04_model = log[u(T/2)/u((T-4)/2)] / 2.

This assumes linear response in z and unchanged D and v. There
are 48 usable [pilot comparisons](../data/phase262/comparison.csv).
They share controls and path prefixes. The highest predicted shift
relative to dynamic sampling error was 2.09 errors at L=8, T=16,
m=1, z=.025 with the new guide. Freeze this choice and both static
predictions before drawing fresh data. No pilot paths enter the
following measurement.

Use 32 new chains per arm, 512 paths each. Effective fraction .451
at .025, largest chain .0342. At zero all weights equal. The two
E04 estimates are .205113 +/- .001176 and .212502 +/- .001739.
Drifts are .00134 +/- .00194 and .00044 +/- .00360 respectively.
Separate lag intervals give shifts .00694 and .00784.

| Hypothesis | Predicted shift | Observed minus prediction in combined standard errors |
|---|---:|---:|
|Zero response|0|+3.52|
|Shared fit|.01485 +/- .00364|-1.78|
|L=8 fit|.01204 +/- .00215|-1.55|

**Observed shift .00739 +/- .00210.** The positive response is
resolved within sampling uncertainty. The shared fit overpredicts
its central magnitude by a factor of about two. Errors on predictions
propagate the static fit only. Neither Gaussian dynamics nor a common
microscopic coefficient is established. A shift at k=.765 in one
volume says little about a limiting speed at k approaching zero.
[Fresh estimates](../data/phase262/confirmation.csv) | [Predictions](../data/phase262/prediction.csv)

## F. Does the Planck area select z?

Use the [Bekenstein-Hawking horizon entropy](https://www.scholarpedia.org/article/Bekenstein-Hawking_entropy)
only as a hypothetical calibration. Assign one Planck area per
external square on the open unit cube and impose S=6/4=1.5 nats.
No horizon or equivalence between thermal and boundary entropy was
derived for this cube. The construction tests even the stronger
assumption of equality. An upper bound alone is weaker.

Diagonalize the same 69-state neutral Hamiltonian. For each z solve
S(rho)=1.5 for the Gibbs state exp(-H/T)/Z. At fixed z the derivative
dS/dT=Var(H)/T^3 is positive at finite T. A nondegenerate ground
state and high-temperature entropy log(69) bracket the target.
The modular generator is H/T plus a scalar. Express the charged
ground energy difference in units of the first neutral gap to remove
a common clock scaling. The gap is a reference frequency only.

| z | T | Entropy in nats | Pair energy / neutral gap |
|---|---:|---:|---:|
|.0025|.43125|1.5|.000934|
|.025|.43842|1.5|.009654|
|.25|.52960|1.5|.104066|
|1|.92897|1.5|.213763|

This is an explicit counterexample to uniqueness from equilibrium,
area saturation and a choice of time unit. The dimensionless ratio
varies even after normalizing the gap. It is not alpha. Direct
matrix exponentiation independently checks entropy and stationarity
for all 27 cases including half and double the area assignment.

One extra assumption changes the question. Impose T=v g from the
bulk Gaussian thermal matching on this small cube. A scan over
z=1e-4 to 1e4 finds a crossing at z=6.86 for g=z and at 3.58
for g=1.09934 z. Halving the assigned area changes them to 1.91
and 1.36. Doubling it gives no detected crossing. These values
extrapolate a weak-tilt relation far outside its tested regime and
identify bulk and cube temperatures without justification. They
are sensitivity checks, not candidate physical constants.
[Entropy family](../data/phase262/entropy.csv) | [Imposed relation](../data/phase262/imposed.csv)

## Decision

Next test the shift as a function of z at fixed L=8 and repeat at
L=16 using m=2 to match the L=8 first momentum. Measure D and
v independently at each deformation before interpreting the amplitude
discrepancy. A physical temperature independent of the area assignment
would provide a new constraint. Rescaling the same clock will not.

## Reproduction

Java 11, Python, NumPy and SciPy from the repository root in PowerShell.
The static program reuses Pair261. The sampler extends Phase261.
The raw CSVs are cube, paths, static and confirm in data/phase262.

    javac -d $env:TEMP scripts/Phase260.java scripts/Phase261.java scripts/Pair261.java scripts/Phase262.java scripts/Static262.java scripts/Confirm262.java
    java -cp $env:TEMP Phase262 cube
    python -B scripts/phase262check.py
    java -cp $env:TEMP Static262
    java -cp $env:TEMP Phase262 bulk
    java -cp $env:TEMP Confirm262
    python -B scripts/phase262.py
    python -B scripts/phase262f.py
    python -B scripts/phase262verify.py
