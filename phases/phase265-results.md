# Revised Phase 265 | Temporal warping and longitudinal power

The bounded loop retains longitudinal power under shared-link timing.
An independent spacetime curl loses its apparent longitudinal signal
when the temporal faces are restored. These tests distinguish two
mechanisms. The bounded model still lacks a derived spacetime connection.

[Plan](phase265-plan.md) | [Supplement](phase265-supplement.md) |
[Numerical records](../data/phase265/)

Before the comparison we removed a duplicate final sample in each
half-chain for three Phase 264 auxiliary sums. All direct transverse
and longitudinal measurements reproduced exactly. The largest auxiliary
discrepancy fell from 3.94 to 2.97 chain standard errors. Its independent
repeat is within 0.03 standard errors of zero. See [Phase 264](phase264-results.md).

## A. Can the state specify a local clock?

On the open cube (69 neutral and 54 charged configurations), measure
the RMS speed of observable O as
$r_O=\sqrt{\mathrm{Tr}(\rho [G,O]^\dagger [G,O])}/\Delta G$.
The denominator is the first distinct gap above the ground level.
Average squared rates over the three incident links or faces at each
vertex, then take the square root. The neutral vertices are equivalent.

| Case in rates.csv | Generator and state | Link flux | Oriented loop sine |
|---|---|---:|---:|
| 0 | Diagonal modular generator, weights proportional to 2^(-n) | 0 | 0.525198 |
| 1 | Quantum parent, pure square-root state | 0.819461 | 0.962577 |
| 2 | Phase 263 completion 1 | 0.784657 | 1.193537 |
| 3 | Phase 263 completion 2 | 0.485603 | 0.782414 |

Here $n=\sum_e F_e^2$. The diagonal generator commutes with link flux.
In the charged case its loop rate is 0.746696 at the endpoints and
0.985337 at opposite vertices. For the parent the corresponding flux
rates are 0.832830 and 0.807389, and loop rates 0.879903 and 0.930985.
The parent supplies a separate dynamics. Its pure state has no finite
modular Hamiltonian on the full algebra. Even the two faithful completions
with the same record probabilities and entropy give different rates.
These speeds do not specify a unique lapse or a signal velocity.

## B. Shared-link timing

Assign dimensionless vertex times $T_v=A\sin(2\pi f x/L)$ and link
times $t_e=(T_v+T_w)/2$. Transport each oriented face observable
$B_p=(U_p-U_p^\dagger)/(2i)$ by the same diagonal unitary
$W=\exp(i\ln 2\sum_e t_e F_e^2)$, using $W B_p W^\dagger$.
For allowed moves the local estimator on the fixed coherent state
$\psi\propto 2^{-n/2}$ is $i(r_+-r_-)/2$, where
$r_\pm=2^{-\Delta n_\pm/2}\exp(-i\ln 2\sum_e t_e\Delta F_{e,\pm}^2)$.
Blocked moves contribute zero. Exact open-cube comparisons with
$T=A(x-1/2)$ agree within 1e-12 (transport.csv).

This actively rotates the probe relative to a coherent state that is
nonstationary under the diagonal count generator. A simultaneous basis
change of state and probe would leave every moment invariant. The
prescribed times are conditional inputs. Section D tests a geometric
pullback separately.

## C. Paired spectra

Repeat the Phase 264 zero-winding a=2 ensemble with 16 independent chains
at L=6,8,12,16,24 and 1024,1024,512,512,256 samples per chain respectively.
Reuse configurations across probes. Average over axes and momentum signs
at m=1,2. Report power per component and paired chain jackknife errors.
The ratio SL/ST is distinct from a fraction of total power.

| Probe at L=24, m=1 | ST | SL | SE of SL | SL/ST |
|---|---:|---:|---:|---:|
| 0 flat | 0.027915 | 0.023942 | 0.000299 | 0.85769 |
| 1 f=1 A=0.125 | 0.031274 | 0.027363 | 0.000285 | 0.87496 |
| 2 f=1 A=0.25 | 0.040980 | 0.037242 | 0.000289 | 0.90879 |
| 3 f=1 A=0.5 | 0.074717 | 0.071503 | 0.000528 | 0.95699 |
| 4 constant 0.5 | 0.117516 | 0.113698 | 0.000840 | 0.96751 |
| 5 constant 0.5/sqrt(2) | 0.077551 | 0.073598 | 0.000589 | 0.94903 |
| 6 single time per face, f=1 A=0.5 | 0.074687 | 0.071356 | 0.000537 | 0.95541 |
| 7 f=5 A=0.5 | 0.068900 | 0.066266 | 0.000546 | 0.96177 |
| 8 f=7 A=0.5 | 0.063301 | 0.060524 | 0.000504 | 0.95612 |

Probe 3 increases SL by a factor 2.9865 +/- 0.0394 (2.976 at m=2).
The m=1 factors span 2.835 to 2.986 across sizes. The uniform RMS
control gives a similar increase. Probe 3 minus probe 5 gives
-0.002095 +/- 0.000840 and minus probe 6 gives 0.000147 +/- 0.000072.
In the supplementary comparison, f=1,5,7 permute the same vertex times
because each is coprime to 24. Probe 3 minus probe 8 gives
0.010979 +/- 0.000572. Spatial arrangement matters, including through
link averaging. The full increase cannot be assigned to a clock gradient.
See chains.csv, modes.csv and controls.csv.

![Bounded loop power and spacetime curl control](../data/phase265/timing.png)

## D. What closes in four dimensions?

Shared transport conjugates the outward sum by W. A nonzero operator
therefore stays nonzero. The ordered six-face return product remains
a diagonal partial projector of rank 7/69 neutral and 4/54 charged.
The diagonal mean squared outward sum remains 2.21 and 1.888 respectively.
Neutral coherent power changes from 0.400 to 0.512274 at tilt 0.5.

In the separate stationary test (closure.csv), each face evolves with
its own mean link time under G divided by its gap. Common times preserve
the expectation. At tilt 0.5 asynchronous sampling changes neutral
power from 0.400 to 0.448685 for the parent, 1.290759 to 1.382737
and 1.400140 to 1.438995 for the completions. Case 0 stays at 2.21.
Sampling faces at different times alone supplies no temporal faces.

For an independent periodic four-dimensional one-form, F=dA satisfies
all four discrete Bianchi identities on L=4,6,8 with worst residual
3.55e-15. Gauge errors are below 1e-12. Componentwise sine generally
breaks closure (bianchi.csv).

On the graph t=T(x), take $A_z=\cos(2\pi(y-t)/L)$ with all other
components zero. The pulled-back edge integral gives
$X=\Delta_y A_z$ and $Y=-\Delta_x A_z$. The latter comes entirely
from the time displacement. Commuting differences give
$\Delta_x X+\Delta_y Y=0$. Omitting Y leaves a mixed difference.

| L=24, A=0.5 | RMS divergence without Y | With Y |
|---|---:|---:|
| f=1 | 0.004460 | 1.08e-17 |
| f=5 | 0.020786 | 1.21e-17 |
| f=7 | 0.027074 | 1.26e-17 |

At f=1 the longitudinal fraction (sum of squared Fourier divergence
divided mode by mode by squared lattice momentum away from zero,
normalised by total power) drops from 0.004273 to about 9e-34.
Taking sine after pullback restores RMS divergence 0.00005285
(pullback.csv). This control demonstrates a cancellation for a curl.
It does not establish a four-dimensional completion of the bounded model.

## E. Synchronisation holonomy

Test a separate stationary metric $ds^2=-(dt+a)^2+d\mathbf{x}^2$
with unit edges and c=1. A guided future null leg takes length minus
the integral of a. The circulation $h=\oint a$ is invariant under
$a\to a+d\chi$, $t\to t-\chi$ and reverses with orientation.
An exact gradient gives zero. Constant $a_y=0.125$ gives zero local
curvature and period 3 around the 24-site torus. For
$a_y=b\sin(2\pi x/24)$ a square of side s based at the origin has
$h=bs\sin(2\pi s/24)$. The scan uses b=0, +/-0.125, +/-0.25.
This clock translation has no established mapping to an electromagnetic
phase or a unit charge.

## F. Relative phase over a causal path

The two arms xy and yx have reference duration 2s and arrival difference
-h. Opposite circuits differ by -2h. Take the Phase 264 delay peak
at omega=1.4 as a conditional probe, identifying its length unit with
one edge. At b=0.25 the two-arm phases for s=1,2,4,8 are -0.090587,
-0.350000, -1.21244 and -2.42487 radians. For s=1 the counter-circuit
phase is -0.181173 radians (phases.csv). The effect scales with the
assumed connection and probe frequency and varies with geometry.
No measured electromagnetic coupling entered. There is no unique
prediction for alpha. Zero circulation for a clock gradient says
nothing about the value of the electromagnetic coupling.

The next test is to resolve longitudinal and transverse spectral weight
under stationary dynamics as momentum decreases. Equal-time power alone
cannot identify a propagating low-energy longitudinal mode.

## Reproduction

From the repository root in PowerShell with a JDK, Python, NumPy,
SciPy and Matplotlib, run the following in order.

~~~powershell
javac -d $env:TEMP scripts/Phase260.java scripts/Phase264.java scripts/Phase265.java
java -cp $env:TEMP Phase265
python -B scripts/phase265.py
python -B scripts/phase265ab.py
python -B scripts/phase265def.py
python -B scripts/phase265plot.py
~~~
