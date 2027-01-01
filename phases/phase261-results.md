# Phase 261 | Long projection and a frozen test of the pair response

[Primary plan](phase261-plan.md) | [Follow-up](phase261-supplement.md) |
[Repeat budget](phase261-repeat.md) | [Previous](phase260-results.md)

The guided calculation reaches T=256 in all sizes at weak tilt, but
the expected difference between the two dynamical hypotheses is
smaller than the errors there. The static derivative is better
resolved. A constant tension calibrated at L=4 overshoots three new
measurements. The largest cube remains inconclusive. Neither a bulk
Coulomb law nor a linear propagation pole has been established.

## A. Guided sampler

Use the same bounded Phase 259 generator and a=2. Write n=sum F^2,
pi proportional to 2^(-n), and h=exp(-b n), b=z/8. The initial measure
is pi in the sampled component. For each oriented square propose at
rate R=1.04. For a square of occupation s and allowed change dn set
r=min(1,2^(-dn)), with r=0 for forbidden changes. Use unnormalized
weights

    jump = r exp(-b dn)/R
    stay = 1 - [r + z(s-s0)/m]/R

Here m=16 on periodic cubes, 8 on open unit cubes. Counting oriented
squares gives 8 or 4 appearances per link, hence the total potential
is z n/2 up to a constant. Set s0=1.588 on tori and 0 in the open
check. The constant cancels in normalized correlations. Normalize
each draw by jump+stay, accumulate the log of that sum and finally
add b(n_end-n_start). This last term cancels the telescoped h ratio.
The Poisson proposal count per segment is sampled by recurrence
around its mode, truncated beyond 14 standard deviations plus 32.
No imaginary-time step extrapolation is needed. The guide is a
chosen local approximation. It does not fix a coupling.

## B. Open cube calibration

[Validation](../data/phase261/validation.csv) uses the 69 neutral
and 54 unit pair states from Phase 258. Check the uniformized matrix
against the similarity transform of the Hermitian Hamiltonian and
compare the Java trajectories with diagonalization for z=.025, both
b=0 and b=z/8. Measure the amplitude, central n, single y-link second
moment and its lag-four product. Use 16 chains of 1,024 paths per
case, with 128 initial and 8 intervening proposal sweeps. The largest
standardized error among 48 comparisons was 2.98 (limit 4).
At T=256 the effective weight fractions rose from .619 to .690
(neutral) and .716 to .774 (charged). A second run reproduced the
cube samples byte for byte. This validates the small-volume test,
without guaranteeing overlap or equilibration at scale.

## C. Which long paths can be used?

Start empty at fixed zero winding. After 512 base sweeps take starts
24 sweeps apart on 16 independent chains. Restore the base field after
each projected trajectory. Per chain use ten paths at z=.0005, four
at .025, then ten fresh paths at .0025 in the registered supplement.
T=64,128,256 share trajectory prefixes. Check divergence, occupation,
total flux and bounds. Estimate errors by deleting one chain, keeping
correlated starts together. Weight fraction is (sum w)^2/(N sum w^2).
Require at least .10 and at most .25 of total mass per chain. These
tests cannot exclude common slow mixing or rare unsampled paths.

| z | L | T=64 | 128 | 256 |
|---|---:|---:|---:|---:|
|.0005|16|.987|.976|.957|
|.0005|24|.966|.940|.877|
|.0005|32|.920|.850|.763|
|.0025|16|.789|.639|.440|
|.0025|24|.438|.244|.073|
|.0025|32|.278|.062|.048|
|.025|16|.098|.019|.031|
|.025|24|.016|.020|.016|
|.025|32|.016|.016|.016|

All .025 cases fail. Numeric response columns on failed rows are
deliberately blank (NaN) in [dispersion](../data/phase261/dispersion.csv).

## D. Low momentum

For each m=1,2, average six transverse Fourier products at k=2 sin(pi m/L).
Use central lags 0,4,8 and E=log(C0/C8)/8. Define the two-mode power
p=log(E2/E1)/log(k2/k1). A linear law has p=1, quadratic p=2.

| z | L | p at 64 | 128 | 256 |
|---|---:|---:|---:|---:|
|.0005|16|2.00 +/- .12|1.90 +/- .15|2.39 +/- .15|
|.0005|24|2.00 +/- .13|1.92 +/- .20|1.87 +/- .16|
|.0005|32|2.28 +/- .23|2.44 +/- .22|1.88 +/- .25|
|.0025|16|1.99 +/- .21|1.66 +/- .11|2.04 +/- .16|
|.0025|24|2.21 +/- .34|1.87 +/- .35|excluded|
|.0025|32|1.69 +/- .27|excluded|excluded|

Some estimates vary materially with lag. For example L=16, T=256
at .0005 gives 2.04 +/- .16 over 0-4 and 2.76 +/- .27 over 4-8.
The low 1.66 estimate at .0025 does not persist to 256. The evidence
supports no stable linear regime here. These are projected slopes,
not a direct physical or modular clock measurement.

## E. Static derivative and independent prediction

Estimate the derivative at z=0 of the d versus 1 energy difference,
(<n>_d - <n>_1)/2, via Phase 260 conditional endpoint averaging.
Replicate with 16 fresh chains of floor(35 million / L^3) sweeps
after 512 warm sweeps. Pool conditional masses and totals with the
earlier runs. Delete paired chain IDs to propagate uncertainty.
[Pair data](../data/phase261/pairs.csv) and [fits](../data/phase261/fits.csv)
use sample 0 for earlier, 1 for fresh and 2 for pooled in the fits.

Fit through the origin to G(1)-G(d)+(d^2-1)/(2L^3), with periodic
inverse positive Laplacian G excluding zero momentum. The final term
accounts for fixed total flux. The unweighted coefficient g'(0)
is .688 +/- .229 in the replication and .625 +/- .207 pooled,
compared with .404 +/- .340 before. Omitting L=4 gives .619 +/- .224.
Pooled RMS is .00865 versus .01340 for a slope times d-1.
This fit alone cannot identify a long-range force.

### Frozen test and repeat

After an [exploratory comparison](../data/phase261/transfer.csv), freeze
both shapes at the same L=4 derivative .036849 +/- .001080. For each
of four independent sizes simulate 16 new chains of floor(60 million /
L^3) sweeps each. Predict d=L/2 minus d=1 without refitting.

| L | Fresh derivative | Coulomb with flux | Constant tension |
|---|---:|---:|---:|
|6|.0485 +/- .0047|.0467|.0737|
|8|.0641 +/- .0112|.0507|.1105|
|10|.0565 +/- .0303|.0528|.1474|
|12|.1777 +/- .0667|.0541|.1842|

[Original test](../data/phase261/test.csv) includes calibration error
in the residuals. The linear residuals on the first three sizes are
-4.92, -3.99 and -2.97 standard errors. They share calibration and
are not independent. The registered unweighted RMS nevertheless favors
constant tension (.05266 versus .06219), driven by the largest cube.

[Four additional L=12 batches](../data/phase261/replication.csv) gave
.1066, .1870, .0455 and .0309, pooling to .0924 +/- .0366. Including
the first sample gives .1094 +/- .0322. The repeat was prompted by
the first test and is reported separately. Neither simple shape is
secure across all volumes. These are small-tilt derivatives in
specific flux sectors, not measurements of the finite-z potential.

## F. Can static response predict propagation?

As a sensitivity test insert g=.625 z into the Phase 260 oscillator
with D=.35, v=.5895756573 and omega^2=D^2 k^4+2 v D g k^2.
Use the same trial endpoints and 0-8 projection as the data. The
zero-response prediction is p=2. Across usable rows the largest
shift predicted by this mapping is about .038, below every individual
standard error. At L=32 and T=256 the strong model predicts 1.592,
but only .016 of the nominal weight survives. The hypothesis is
unresolved. No speed, thermal normalization or fine-structure
constant follows. No empirical electromagnetic input was used.

Next test a guide depending on long-wavelength flux modes. Benchmark
the required precision against the two predictions before increasing
projection time. For the static test, compare several distances at
fixed large volume and account for covariance and winding.

## Reproduction

From the repository root with Java 11, Python, NumPy and SciPy.
The two static run variants use the same implementation with different
seed offsets and budgets. The analysis also reads Phase 260 CSVs.

    javac -d $env:TEMP scripts/Phase260.java scripts/Phase261.java scripts/Pair261.java
    java -cp $env:TEMP Phase261 cube
    python -B scripts/phase261check.py
    java -cp $env:TEMP Phase261 bulk
    java -cp $env:TEMP Phase261 matched
    java -cp $env:TEMP Pair261 static
    java -cp $env:TEMP Pair261 fresh
    java -cp $env:TEMP Pair261 repeat
    python -B scripts/phase261.py
    python -B scripts/phase261transfer.py

Raw files under data/phase261 are cube.csv, paths.csv, matched.csv,
static.csv, fresh.csv and repeat.csv. The other tables are derived.
