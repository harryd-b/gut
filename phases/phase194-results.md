# Phase 194 | What velocity does observation select?

[Plan](phase194-plan.md) · [Detector calculation](../scripts/phase194.py) · [Phase 193](phase193-results.md)

**The specified detector selects the symmetric velocity in the short-delay
limit when pointer error and recoil are uncorrelated.** The same measurement
with correlated meters can yield a different answer. Reversal isolates the
part odd under reversal for our paired states. This gives an operational
meaning to one projection. It supplies no evidence of individual unobserved
trajectories or of an electron's physical time. All records here are synthetic.

This builds on [Wiseman's weak-velocity proposal](https://arxiv.org/abs/0706.2522)
and the [discussion of its interpretation](https://arxiv.org/abs/0808.3324).
The specific tests here use the project's Gaussian clocks, including a
comparison with the alternative Kubo–Mori projection.

## Derivation from the instrument

Use dimensionless canonical variables and ℏ = 1. A pointer with position
N and momentum K starts independent of the system. The impulse generated
by Q·K gives the initial record M = Q + N and the system momentum P − K.
Follow this by the chosen quadratic evolution for delay t. Write F,D for
the position blocks of exp(tG), so the final position Y is

    Y = F Q + D (P − K).

The two output records commute because the two terms involving D cancel in
[M,Y]. Omitting recoil would break this cancellation. No particle trajectory
or guidance law enters the probability calculation. A centred Gaussian
input gives an ordinary joint normal law for these commuting records.

Estimate velocity at final position y by (y − E[M | Y=y])/t. Its matrix is

    B_t = (I − Cov(M,Y) Var(Y)⁻¹)/t.

Let X = Var(Q), H = Cov(Q',Q), A = ∂Q'/∂P and C = Cov(N,K), all
symmetrized. With a fixed finite pointer covariance and sharp final readout,

    Var(Y) = X + t(H + Hᵀ) + O(t²),
    Cov(M,Y) = X + t(Hᵀ − C Aᵀ) + O(t²),
    B_0 = H X⁻¹ + C Aᵀ X⁻¹.

The first term is exactly the symmetric projection derived in Phase 193.
The second is a detector offset. In particular an initial apparatus invariant
under reversal of all its momenta, with positions even and momenta odd,
has C = 0. That is a sufficient preparation symmetry. The coupling,
configuration basis, delay and postselection still have to be specified.

## Which of the two projections does this distinguish?

The faithful rotating state at β = 2 has two opposite choices Ω = ±0.5.
For the positive sign Phase 193 gives +0.351946 for the symmetric rotation
rate and zero for the Kubo–Mori projection. With plain pointers of width 8
and t = 0.0004 the measured coefficient of y₁ in velocity 2 is +0.351945.
The opposite sign reverses it. These are rates per modular unit. They
distinguish two predictions for this statistic if one uses each projection
as a candidate readout. Both mathematical projections remain well defined.
The protocol does not distinguish empirically equivalent interpretations
of quantum mechanics.

The original charged pair has zero limiting projected velocity. Applying
the positive joint phase with its reference clock fixed gives +0.271665
at that delay for the coefficient of y₂ in velocity 1, against +0.271761
in the limit. Recomputing the modular clock after the phase change reduces
it to −0.000097 and the limit is zero. All short-delay broad-pointer matrix
errors pass the registered 0.005 criterion. See [200 settings](../data/phase194/detector.csv).

## What is lost when one record is discarded?

For the free pair ψ± proportional to exp(−|q|²/4 ± i q₁q₂), the joint
readout recovers opposite cross coefficients of approximately ±1. At
width 8 and t = 0.0004, discarding the second coordinate leaves the same
local slope +0.000502 for both signs. It vanishes as the delay shrinks.
Removing the second pointer entirely gives the same local statistics.
This follows for all delays here because the free coordinates evolve
independently and the reduced states coincide. No local signal is available.
Discarding a record in the analysis is distinct from a thermodynamic erasure.

As an independent check, multiply the initial free wavefunction by the
real pointer amplitude exp(−|m−q|²/(4s²)), including normalization, then
propagate the conditional Gaussian wavefunction. Its squared modulus as
a joint density for m,y agrees with the covariance result at three points
for each of 40 sign, delay and width combinations. The largest absolute
log-density discrepancy was below 4e-15. See [local tests](../data/phase194/local.csv).

## Apparatus bias and reversal

The plain meter has Var(N) = s²I and Var(K) = I/(4s²). The three other
meters share the same position variance and kick variance 5I/(8s²).
They are mixtures of minimum-uncertainty Gaussians with classical random
displacements. Their cross covariance is 0, I/4 or R/4, respectively,
where R rotates by a quarter turn. The last choice correlates a readout
error on one meter with recoil on the other. It is explicitly engineered.

For the rotating pair the R/4 choice adds +0.611856 to both limiting
rotation slopes. The negative state now reads +0.259910 and the positive
one +0.963801. Even widening the pointers leaves this offset because C is
held fixed while the recoil variance falls. [Extrapolation](../data/phase194/meters.csv)
at three small delays agrees with the analytical offset to within 3.3e-9.

Holding C, A and X fixed across reversal makes the offset even. Taking half
the difference cancels it. This isolates the odd part only, and changes in
the meter or state covariance could spoil it. Reversing the rotating Gibbs
state also reverses the angular term in its modular generator. The free
opposite-phase comparison holds the whole physical generator fixed.

![Synthetic reversal results](../data/phase194/reversal.png)

The [follow-up](phase194-followup.md) used one million synthetic joint
records per sign and detector, s = 0.5 and t = 0.05. This is a finite,
appreciably disturbing measurement. The [sampling code](../scripts/phase194_sample.py)
integrates the positive Gaussian Wigner distribution by random sampling
and regresses the recorded displacement per delay on both final positions.
This method works for this linear instrument and its commuting outputs.
It is not a general classical simulation of quantum observations.

| Rotating pair | Negative slope setting | Positive slope setting | Half difference ± 1 SE | Exact finite prediction |
|---|---:|---:|---:|---:|
| Plain | −0.3432 | +0.3525 | 0.3479 ± 0.0080 | 0.3442 |
| Matched kick variance | −0.3351 | +0.3185 | 0.3268 ± 0.0082 | 0.3381 |
| Cross-correlated | +0.2640 | +0.9142 | 0.3251 ± 0.0082 | 0.3381 |

The matched and correlated meters agree after reversal in this example.
Finite-delay disturbance remains. All [individual slopes](../data/phase194/sample.csv)
and [contrasts](../data/phase194/contrast.csv) pass the five-standard-error
checks against their respective finite predictions.

## Resolution and cost

A final readout with independent Gaussian error adds its variance to
Var(Y). Keeping this blur fixed while dividing by t can produce a large
spurious diagonal term. At width 8 and delay 0.0004, final resolution
0.02 produces a mean diagonal coefficient of 1.224 in the positive rotating
case instead of about 0.00075. The sharp final limit or explicit detector
calibration matters.

For two regressors and an intercept the mean coefficient variance is
Var(M_i | Y) [Var(Y)⁻¹]jj / [t²(N−4)] for N independent Gaussian records.
The [precision table](../data/phase194/precision.csv) estimates that width 8
and delay 0.05 need about 25.3 million records for a one-standard-error
uncertainty of 10% of the ideal positive rotation rate. At delay 0.0004
the estimate rises to 395 billion. These are model sampling costs for one
coefficient. They exclude systematic errors, detector inefficiency and
the cost of preparing a second sign.

## Implication

A detector symmetry gives a physical reason for using the ordinary
projection in this protocol. The remaining gap is whether the reference
clock driving the readout is available in the underlying dynamics. The
[Phase 185](phase185-results.md) radial clocks failed the travel-time test.
A useful next comparison is to evolve the same prepared probes under the
actual radial Hamiltonian and the proposed modular generator, using a
common detector and an independently specified delay. This tests a physical
clock claim without assuming that an inferred velocity is a hidden path.

## Reproduction

From the repository root with NumPy, SciPy and Matplotlib installed,

~~~powershell
$env:OPENBLAS_NUM_THREADS=1
python -B scripts/phase194.py repeat194
python -B scripts/phase194_sample.py repeat194
python -B scripts/phase194_plot.py repeat194
~~~

A fresh archive of bd924f7 reproduced all six CSV tables within absolute
tolerance 1e-10 and relative tolerance 1e-9.
