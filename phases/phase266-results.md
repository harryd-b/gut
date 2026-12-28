# Phase 266 | Which fluctuations survive imaginary time?

**The longitudinal loop signal falls below resolution while electric
flux and the transverse loop retain a common slow component. Its measured
dispersion is approximately quadratic.** The undeformed parent has zero
ground energy in every charge sector. Neither route supplies a physical
fine-structure constant.

[Plan](phase266-plan.md) | [Extra checks](phase266-supplement.md) |
[Previous phase](phase265-results.md) | [Data](../data/phase266/)

![Loop correlations and first-mode electric energy](../data/phase266/spectrum.png)

Solid points show the primary sample and open points the independent
repeat. The left axes are linear near zero and logarithmic farther out.
The right guides are anchored at the primary L=6 point. Errors are
one chain-based standard error. The separate 48-chain checks follow below.

## A. Correlations in the stationary state

Use the a=2, zero-winding coherent ground state of the Phase 258 parent.
With $\Psi=\mathrm{diag}(\psi)$ and $\psi(F)\propto 2^{-n(F)/2}$,
$H=-\Psi M\Psi^{-1}$ for the reversible Metropolis generator M.
Propose each oriented plaquette at rate one. For
$o=(O\psi)/\psi$, the exact path identity is

$$
\langle \psi|O^\dagger e^{-\tau H}P|\psi\rangle
=\mathbb E_{\psi^2}[o(F_0)^*p(F_\tau)] .
$$

This is imaginary time in parent units. The rank-one state supplies
no full-algebra modular clock. Compare the dense transition matrix
built by enumerating allowed moves with the independently assembled
parent on both open cubes. Maximum correlation discrepancy 1.12e-14
(rounded up). Direct unitary evolution agrees with spectral real-time
sums within 1.05e-14. A neutral cube defect correlator at real time
0.25 is 0.35121 - 0.15900i. These finite controls test evolution only.
Changing symmetric edge mobility by a factor $1/(1+|\Delta n|)$ keeps
the state fixed and moves the neutral gap from 0.98511 to 0.22528
(exact.csv). State selection alone cannot fix the dynamics.

Use Phase 264 Fourier conventions and Phase 265 transported loop
estimators. D is transverse electric flux, T and BLong are transverse
and longitudinal power per loop component. Mixed is the endpoint
symmetrised, orientation-aligned electric and loop correlation in the
commutator quadrature. Rotate the imaginary local ratio by the signed
half-link phase with real projection coefficients
$(\sin(\pi m/L),\cos(\pi m/L))$. At zero time mixed equals
$k\langle C\rangle/2$ in expectation, $k=2\sin(\pi m/L)$.
Average axes and momentum signs. The active loop has zero mean by
flux reversal in the neutral ensemble.

Each of runs 0 and 1 uses 16 independent chains per size, 512 warm-up
sweeps and two halves of 4096,4096,2048,1536,1024 frames respectively
at L=6,8,12,16,24. Continuous-time exponential waiting, frame spacing
0.25, all within-half time origins. Check winding, divergence and bounds.
Run 2 adds 48 independent chains each at 6,12,24. Delete whole chains
for jackknife errors including paired comparisons. Ratios require the
denominator above three errors and positive leave-one-out values. Log
slopes require both endpoints resolved. NaN marks censored quantities.
Output in chains.csv, repeat.csv, extra.csv, correlations.csv and energies.csv.

Against independent Phase 264 data the largest equal-time discrepancy
was 3.39 combined errors (L=6, m=1, D). Repeat and extra samples were
2.72 and 2.06 errors below the same reference. This small-volume
difference remains a caution. The largest initial half difference
(L=12, m=2, BLong) fell from 3.18 to 1.03 errors in the extra run.
See checks.csv, channels 0 through 3 in the order D, T, BLong, mixed.
The checks cannot exclude trapping shared by all starts.

## B. Longitudinal suppression

Lowest momentum at L=24. Entries show BLong/T with one standard error.

| Time | Primary | Repeat | Extra |
|---:|---:|---:|---:|
| 0 | 0.8784 +/- 0.0053 | 0.8777 +/- 0.0053 | 0.8722 +/- 0.0027 |
| 1 | 0.1425 +/- 0.0131 | 0.1708 +/- 0.0158 | 0.1245 +/- 0.0091 |
| 2 | -0.0121 +/- 0.0103 | -0.0181 +/- 0.0193 | 0.0050 +/- 0.0094 |
| 4 | -0.0120 +/- 0.0162 | -0.0107 +/- 0.0160 | 0.0033 +/- 0.0128 |
| 8 | -0.0540 +/- 0.0192 | -0.0297 +/- 0.0174 | 0.0029 +/- 0.0100 |
| 32 | -0.0246 +/- 0.0390 | -0.0532 +/- 0.0348 | 0.0061 +/- 0.0264 |

The exact diagonal spectral sums are nonnegative. Negative noise
estimates are retained to show precision. The time 8 negative excursion
did not reproduce in the extra sample. Primary longitudinal log slopes
are 4.439 +/- 0.024 over 0 to 0.25 and 3.40 +/- 0.20 over 0.5 to 1.
Later longitudinal energies cannot be resolved here. Small low-energy
weight remains possible. No longitudinal projection was subtracted.

## C. Dispersion and overlap

Use $\log[C(t_1)/C(t_2)]/(t_2-t_1)$ and the two-harmonic exponent
$\log(E_2/E_1)/\log(k_2/k_1)$ over the registered 2 to 4 window.

| L | Primary E1 | E1/k | E1/k² | Primary z | Repeat z |
|---:|---:|---:|---:|---:|---:|
|6|0.35753|0.3575|0.3575|1.821 +/- 0.081|1.930 +/- 0.081|
|8|0.20047|0.2619|0.3422|2.040 +/- 0.035|1.984 +/- 0.028|
|12|0.09377|0.1811|0.3499|1.989 +/- 0.031|1.986 +/- 0.034|
|16|0.05184|0.1329|0.3405|2.040 +/- 0.033|2.006 +/- 0.036|
|24|0.02434|0.0932|0.3572|1.979 +/- 0.057|1.915 +/- 0.052|

At matched momentum, the extra L=12 first and L=24 second energies
are 0.09322 +/- 0.00084 and 0.09275 +/- 0.00102. Extra L=24 gives
z=2.022 +/- 0.033. The primary and repeat give 2.027 +/- 0.065 and
1.932 +/- 0.064 in the 4 to 8 window (exponents.csv).

At L=24, m=1, extra run, mixed divided by sqrt(D T) rises from
0.3593 +/- 0.0028 at zero to 0.9978 +/- 0.0046 at 8. Sampling
can take this estimator above one. Over 16 to 32 the electric,
transverse and mixed slopes are 0.02346 +/- 0.00090,
0.02261 +/- 0.00161 and 0.02333 +/- 0.00087.
This supports common slow weight. It cannot resolve a unique pole,
prove a zero gap in infinite volume or establish a real-time light cone.

### Why the electric energy scale is small

An independent bound follows from the Dirichlet form. For a transverse
electric mode divided by sqrt(volume), only the plane containing the
momentum axis and link direction changes its Fourier sum. Each accepted
move there changes it by magnitude $k/\sqrt V$. On each square the
two rates sum to at most one. If both moves are possible all four
links vanish and each rate is 1/16. Otherwise at most one move is
possible. The factor one half in the reversible Dirichlet form gives

$$
\int E\,d\mu_D(E)\le k^2/2,\qquad
\bar E_D\le k^2/[2C_D(k,0)] .
$$

For any fixed positive speed c the fraction of electric weight above
ck is at most $k/[2c C_D(k,0)]$. If the observed nonzero static plateau
persists to small k, a linear branch cannot carry a finite fraction
of this electric weight. This argument allows weaker branches and
does not determine the exact exponent. A global clock rescaling
leaves the exponent unchanged.

## D. Charges and the constraint

On open 2 x 2 x L prisms, L=2,3,4, place opposite unit charges at
corners 0 and d along the prism. Use the local outward sum of the six
loop sines as the divergence diagnostic. This weights longitudinal
fluctuations by derivatives and is distinct from the periodic ratio.
Apply the sparse exponential to its action on the ground state.
All cell values at times 0 through 4 are in cells.csv.

| d at L=4 | Cell 0 at time 0 | Cell 1 | Cell 2 | Cell 1 at time 1 |
|---:|---:|---:|---:|---:|
|0|0.30154|0.23664|0.30154|0.03350|
|1|0.19252|0.22132|0.29977|0.03010|
|2|0.15887|0.14627|0.27076|0.01298|
|3|0.15099|0.13976|0.15099|0.00975|

At d=3 the middle cell changes by -0.09688 at time zero and
-0.02375 at time one. The electric gradient component is separately
fixed in every configuration by incidence D and charge Q as
$D^T(DD^T)^+Q$. Its connected fluctuations vanish. Its squared norm
is 0, 0.56057, 0.89671 and 1.21008 (links.csv lists each link and
the actual mean flux). This norm is not a term in the parent energy.

The parent is positive semidefinite by detailed balance and annihilates
the square-root vector separately in every sector (residual below
2e-15). Hence all ground-energy differences are exactly zero. Subtracting
any separation-independent self-energy cannot produce a force. This
conclusion concerns the chosen parent, not the physical value of alpha.

## E. Temporal probes

Probe 0 is flat, 3 is a sinusoid of amplitude 0.5, 5 a uniform offset
of the same RMS and 7,8 the matched vertex histograms at frequencies
5,7 on L=24. Use Phase 265 shared-link rotations on both endpoints.
Electric flux is unchanged. At L=24, m=1 in run 2, time 4 transverse
correlations are 0.003221, 0.002400, 0.002502, 0.002518 and 0.002631
respectively (paired differences in warps.csv). The f=7 repeat
longitudinal estimate -0.000360 +/- 0.000108 becomes
-0.000013 +/- 0.000077 in the extra sample. The 4 to 8 mixed slopes
range from 0.02319 to 0.02364 there. The generator stays fixed.
Spatially varying probes can mix momenta and change overlaps.

On the exact charged cube use Phase 265 vertex loop speeds from the
diagonal modular generator and the parent (cases 0,1). Kind 0 is flat,
1 uses half the rate divided by its RMS, 2 uses half its fractional
departure from the mean. These are imposed maps. At time 1 the
defect correlation is 0.048913 flat and 0.049526 or 0.048938 for
the two centred choices. The uncentred choices give 0.36129 and
0.34882. These active results include any disconnected contribution.
Simultaneous conjugation of state, observable and parent preserves
the correlation within 1e-11 (clocks.csv).

For the Phase 265 spacetime curl, shift both warped slices by a
relative real time t. Mixed spatial differences still commute on each
slice. Their full divergence cross-correlation vanishes to roundoff
for all three warps, unlike the control omitting the temporal term
(geometry.csv). This is a separate geometric identity.

## F. Coupling decision

The Phase 264 expectation-normalised diagnostic
$\sqrt{C_T/C_D}/|\langle C\rangle|$ at time 4 in the extra runs
falls from 0.8433 to 0.4365 to 0.2174 for first modes at 6,12,24.
The bracket stays near 0.353 (diagnostics.csv). No constant impedance
is identified. An expectation value does not enforce a canonical
operator identity. The measured dispersion provides no common
nonzero limiting speed, and the static sector provides no Coulomb
energy. Neither route yields alpha. No measured coupling entered.

The next useful test is whether a single independently motivated
change of state and parent produces both a static flux stiffness and
a linear transverse spectrum in the same scaling regime. Compare
against the existing deformations before choosing any new coefficient.

## Reproduction

Run at repository root with Java 11+, Python, NumPy, SciPy and Matplotlib.
The analysis reads the committed Phase 264 chains and Phase 265 rates.

~~~powershell
$env:OPENBLAS_NUM_THREADS=1
javac -d $env:TEMP scripts/Phase260.java scripts/Phase264.java scripts/Phase265.java scripts/Phase266.java
java -cp $env:TEMP Phase266
java -cp $env:TEMP Phase266 repeat
java -cp $env:TEMP Phase266 extra
python -B scripts/phase266exact.py
python -B scripts/phase266.py
~~~
