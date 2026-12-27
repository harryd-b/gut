# Phase 259 | Transverse energy and pair costs on cubic tori

[Plan](phase259-plan.md) | [Previous](phase258-results.md)

The energy falls nearly quadratically with momentum across the measured
cubes. Paired paths resolve a small response to electric energy. They
do not establish a photon speed, a Coulomb coefficient or a unique alpha.

## A. Same bounded Hamiltonian in all three directions

Use periodic L^3, L = 4,6,8,10, a=2 and unit lattice spacing. Each link
is -1,0,1. A straight positive x string from 0 to d fixes divergence
and total link sums (d,0,0), checked after each path. The vacuum is
empty initially. For each oriented elementary square propose circulation
at rate one, rejecting overflow. With n=sum F^2 accept with probability
min(1,2^(-change in n)). For row generator Q and D=diag(sqrt(pi)),
pi proportional to 2^(-n), H0=-D Q D^-1 is the Phase 258 parent.

Run 16 independent chains per geometry and distance. After 128 sweeps
(one proposal per oriented square on average per unit time), use
contiguous 8-unit paths from the undeformed process. Per chain use
1,024 vacuum and 384 pair paths, doubled for L <= 6. These samples
probe the communicating component of the initial string. Stationarity
after burn-in is assumed. Chain errors cannot detect common trapping.

## B. Imaginary-time measurement

For H=H0+z n/2 the similarity transform gives the path weight
exp[-z integral (n-1.15 L^3) dt / 2]. The constant cancels in ratios.
The initial and final trial state is sqrt(pi) in each component.
Sample exponential waiting times including rejected moves. Reuse paths
at all three z values. The smallest weight fraction (sum w)^2/(N sum w^2)
is 0.239, above 0.10. This diagnostic ignores serial dependence.
Use delete-one-chain jackknife errors on ratios and fits, deleting
the same index across sectors and z to preserve shared-path covariance.

Measure Fourier link flux at the first axial momentum, averaged over
six transverse choices. C(t) is the weighted mean real product with
one factor conjugated, divided by volume, at times 4-floor(t/2) and
4+ceil(t/2). Charge reversal gives zero mean in vacuum. For t=1 the
midpoint is 4.5. At z=0 the stationary spectral representation bounds
the lowest coupled energy from above by the exact log slope.
At positive z, finite projection at both ends can bias that slope.
The open cube check compares Q with direct Hermitian exponentiation
for both sectors and every time to absolute tolerance 1e-12. This
checks the estimator formula separately from Monte Carlo convergence.

## C. Does the gap close?

Effective energy log[C(2)/C(4)]/2 with one chain-based standard error.
Other intervals are in [modes](../data/phase259/modes.csv).

| L | k=2 sin(pi/L) | z=0 | z=.01 | z=.025 |
|---|---:|---:|---:|---:|
|4|1.414|.682 +/-.015|.684 +/-.014|.688 +/-.014|
|6|1.000|.347 +/-.003|.350 +/-.003|.354 +/-.004|
|8|.765|.201 +/-.002|.204 +/-.002|.209 +/-.003|
|10|.618|.1335 +/-.0008|.1346 +/-.0010|.1358 +/-.0022|

At z=.025 the endpoint energy ratio is 5.07. Constant, linear and
quadratic laws give 1, 2.29 and 5.24. The endpoint power is 1.961
+/- .031. At L=10 the later 4-6 slope is .138 +/- .003. Each
momentum uses a different size, so volume effects and dispersion
are confounded. A smaller gap or a later linear regime remains possible.

## D. Static sector differences

For amplitude Z(T)=mean weight use -log[Z_d(T)/Z_0(T)]/T,
then subtract the d=1 result within each L. Compare T=4,8 and
the increment from 4 to 8. This removes common self energies.
These finite-time estimates retain trial-state overlap effects.
Fit all d>1 without intercept by unweighted least squares to either
d-1 or G(1)-G(d)+(d^2-1)/(2 L^3). G is the inverse periodic
positive lattice Laplacian excluding zero momentum. The extra term
is the uniform field cost for fixed total flux in the quadratic model.

At z=.025, T=8 the Coulomb coefficient is .0244 +/- .0260 and
linear tension .00077 +/- .00077. RMS residuals .00220 and .00202
give little separation. The late Coulomb coefficient is .0306 +/-
.0422. At z=.01 the T=8 coefficient is .00785 +/- .00727. At zero
both differences vanish by construction. The pair signal is unresolved.

## E. Crossover diagnostic

Fit m^2=A k^2+B k^4 without weights as a diagnostic conditional on
zero gap. At z=.025 the 2-4 fit gives A=.00987 +/- .00706 and
B=.1136 +/- .0081. Subtracting the matched z=0 fit gives a better
resolved change in A of .00468 +/- .00131 (.00185 +/- .00053 at
z=.01). Its sign is positive in all four windows for z=.025.
The absolute A varies from .00892 +/- .00337 at 1-2 to -.028 +/-
.040 at 4-6. A positive change does not establish a positive
asymptotic intercept. Even the central 2-4 estimate sqrt(A/B)=.295
lies below the minimum k=.618. The corresponding nominal L is 22.
This is a guide to future sizes, not a measured crossover.

## F. Coupling decision

For a Coulomb coefficient g multiplying the lattice Green function and
linear speed c, the unit-source phase would be g/(4 pi c) in hbar=1
units. The data allow g=0 within about one standard error at z=.025,
and c=sqrt(A) has no stable positive determination. The ratio has
no reliable finite range here. The electric coefficient z remains
an input. No empirical coupling was used. A Planck-length conversion
does not determine the missing dimensionless ratio.

Next test several momenta per cube, including L >= 24 and 32, with
longer projections and importance sampling to avoid weight collapse.
Measure pair differences by correlated estimators before interpreting
any speed as a physical clock.

## Reproduction

Run from the root with Java 11, Python, NumPy and SciPy.

    java scripts/Phase259.java
    python -B scripts/phase259check.py
    python -B scripts/phase259.py

[Samples](../data/phase259/samples.csv) contain sums of weights u (4)
and w (8), squares and weighted vacuum products (unused pair columns
zero). [Pairs](../data/phase259/pairs.csv) use V for vacuum subtraction
and D for d=1 subtraction. [Fits](../data/phase259/fits.csv) windows
0,1,2 mean T=4,8,late and linear=0 means Coulomb.
[Scale](../data/phase259/scale.csv) intervals 0..3 mean 0-1,1-2,2-4,4-6.
