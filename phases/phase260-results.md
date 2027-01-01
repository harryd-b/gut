# Phase 260 | Can the lowest measured momenta reveal a crossover?

[Plan](phase260-plan.md) | [Phase 259](phase259-results.md)

The weakly deformed cubes give nearly quadratic finite-time dispersion.
At the larger deformation the initial configurations lose too much
statistical weight to infer a power. A solvable control shows that
projection time alone can conceal a crossover even with perfect sampling.

## A. Larger cubes

Keep the bounded Phase 259 plaquette process, a=2, zero charge and
zero winding. Each of 16 independent chains per L starts empty. After
512 proposal sweeps take 32 starts 16 sweeps apart. Each sweep has
6 L^3 oriented proposals. Verify divergence, link bounds, total flux
and link occupation count. Replay identical seeds to compare the
first and second halves of these starts. At L=32 the lowest-mode
power rose by .060 +/- .034. No split exceeded two standard errors.
Residual slow equilibration is possible. The 512 starts are correlated.

## B. Longer projection and importance sampling

For T=16 compare direct weighting of the same continuous-time paths
at three z values with independent evolution and systematic resampling
each time unit within each 32-walker population at positive z.
Use exp[-z integral (n-1.15 L^3) dt/2] as in Phase 259. A common
shift cancels. Store past mode values through ancestry. Each resampled
population estimates a normalized expectation and gets equal weight.
This incurs finite-population bias. Direct estimates pool raw weights.

The overlap diagnostic is (sum w)^2 / (512 sum w_i^2) with w_i the
total terminal mass descended from start i. It cannot detect serial
correlation. Jackknife errors delete one whole population at a time.

| L | direct .0025 | resampled .0025 | direct .025 | resampled .025 |
|---|---:|---:|---:|---:|
|16|89.8%|56.6%|0.54%|8.06%|
|24|60.5%|39.9%|0.20%|3.79%|
|32|37.9%|29.1%|0.32%|3.14%|

All .025 results fail the registered 10% minimum, even with resampling.
The L=32 resampled estimate effectively retains about 16 of 512 starts.
[Powers and gates](../data/phase260/powers.csv) include failed rows
for audit. NaN records an undefined log or power. Discard failed rows.

## C and D. Three momenta and the crossover test

Average six transverse flux products over axes at k_m=2 sin(pi m/L),
m=1,2,3. Symmetric insertions at 8 +/- t/2 give C(t) for t=0,4,8,12.
Use E08=log[C(0)/C(8)]/8 and p12=log(E2/E1)/log(k2/k1).
These are finite-time slopes. The initial plan left the summary
interval open. The [mode data](../data/phase260/modes.csv) also
report each successive four-unit interval. p23 is less precise
where the third mode has decayed. L=16 weak resampling gives
p23=2.89 +/- 1.20, compared with 2.07 +/- .34 directly.

| L | k1 | p12 zero | p12 .0025 direct | p12 .0025 resampled |
|---|---:|---:|---:|---:|
|16|.390|1.89 +/- .07|1.88 +/- .08|1.88 +/- .09|
|24|.261|1.95 +/- .09|1.95 +/- .12|1.95 +/- .11|
|32|.196|2.02 +/- .09|2.08 +/- .15|2.02 +/- .20|

The last two cubes reach below the tentative .295 scale from .025.
That scale need not apply to .0025. At L=32, weak direct E04,
E48 and E812 are .01447, .01314 and .01196 with respective errors
.00191, .00135, .00144. These observations establish neither a
stable asymptotic pole nor a linear regime.

### Projection sensitivity, added after the sampling test

Take the Phase 258 Gaussian control with D=.35 (rounded Phase 259
quadratic slope), v=.5895756573 and gamma=2vD. Set w0=D k^2 and
w^2=w0^2+gamma g k^2. The trial endpoints are w0 ground states.
For a symmetric covariance the left and right solutions of the
oscillator Green equation give C(t) proportional to u((T-t)/2)^2,
where u(x)=cosh(wx)+(w0/w)sinh(wx). The constant cancels in slopes.
Independently compose exact four-unit oscillator kernels and invert
their joint precision matrix to check all 24 first-mode slopes.

At L=32 with illustrative g=.025 the exact two-mode exponent is
1.477. At T=16,64,128,256 the apparent powers are respectively
1.956, 1.665, 1.518, 1.479. Even at fixed T the low-k expansion
of log u starts with k^2 since w0 and w^2 are both order k^2.
Taking k small first can mask the linear pole. This example does
not calibrate g for the bounded lattice.

## E. Static derivative in matched charge sectors

For L=4,6,8,10 use 16 fresh chains each. After 512 burn sweeps
alternate one plaquette sweep with conditional sampling of d=1..L/2.
Subtract the current straight string algebraically, try all replacements
and assign zero weight to invalid final links. Valid strings have
relative weights 2^(n_old-n_new). This heat bath preserves the joint
measure since the residual field is unchanged by the replacement.
Accumulate conditional masses and n sums before drawing d. Use
floor(10^7/L^3) production sweeps per chain. Assume adequate mixing
of the intended sectors. If disconnected components matter the
derivative describes the sampled trial mixture.

The derivative at zero of the projected pair difference is
(<n>_d - <n>_1)/2 by differentiating the stationary path average.
[Pair data](../data/phase260/pairs.csv) compare the earlier T=8
difference divided by .01, a finite-difference proxy. All ten new
standard errors are smaller (different compute budgets). At L=4,d=2
the derivative is .03520 +/- .00230 versus .03525 +/- .01279.
At L=6,d=3 it is .05651 +/- .01486. Larger sizes remain noisy.

Reuse the Phase 259 periodic Coulomb plus uniform flux and linear
shapes. Unweighted through-origin fits give g'(0)=.404 +/- .340
or tension derivative .0081 +/- .0105. RMS residuals .0287 and
.0332 do not discriminate. Dropping L=4 gives .383 +/- .367 for
the Coulomb fit. The smaller cubes alone cannot establish a bulk law.

## F. Does the same coefficient explain both responses?

In the illustrative Gaussian mapping above, repeat the Phase 259
2-4 slope fit at T=8 using its exact four momenta. The projected
response dA/dg at zero is .2312, compared with the pole value
gamma=.4127. Applying the linearized conversion to the previous
paired shifts gives implied g/z=.798 +/- .231 at .01 and .809 +/-
.227 at .025. They share paths and are correlated. These indicative
values differ from the static derivative by about one combined
sampling error. They depend on the oscillator ansatz, finite z and
fixed D and v. Neither agreement nor a common origin is established.
No physical speed or fine-structure constant is determined.

Next validate a guided sampler against exact small volumes before
increasing projection to 128 and 256. Track independent ancestry,
trial-state sensitivity and multiple k on each cube. Larger L alone
cannot settle the question.

## Reproduction from repository root

Java 11, Python and NumPy. The analysis reads Phase 259 pairs and
scale CSVs. The Java programs write separate raw files. Use PowerShell.

    javac -d $env:TEMP scripts/Phase260.java scripts/Pair260.java scripts/Burn260.java
    java -cp $env:TEMP Phase260
    java -cp $env:TEMP Pair260
    java -cp $env:TEMP Burn260
    python -B scripts/phase260.py
    python -B scripts/phase260check.py

Raw [population sums](../data/phase260/pop.csv), [starts](../data/phase260/burn.csv)
and [sector sums](../data/phase260/static.csv). Derived [split checks](../data/phase260/checks.csv),
[static fits](../data/phase260/staticfits.csv), [projection control](../data/phase260/projection.csv)
and [joint comparison](../data/phase260/joint.csv).
