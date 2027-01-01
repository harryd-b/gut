# Phase 314 | Does the core clock set the exterior coupling?

[Plan](phase314-plan.md) · [Calculation](../scripts/phase314.py) · [Data](../data/phase314/)

**[interpretation] Decision.** Reject the proposed identification of the Phase 313 suppression factor with the far electric coupling of this winding model. The static cores generate strong clock variation and distinctly different dipole responses. Their leading electric field still measures the supplied massless share. This is a result for the specified classical action and probe.

![Two cores with distinct clock rates approach the same exterior force coefficient and phase](../data/phase314/clocks.png)

## A. What changes from earlier phases?

[interpretation] [284](phase284-results.md) already showed that two roots have different static dipole responses and equal leading potentials. [291](phase291-results.md) used a shared geometry for radial modes, and [292](phase292-results.md) investigated circulating waves. [313](phase313-results.md) instead assigned a different constant lapse to each channel of a common gapless mode. Its electric and magnetic coefficients were reciprocal and direct lapse sums. The present test measures both sums on the **same self-gravitating profiles**, checks which one occurs in the response operator and times a radial light signal in the actual metric. A spatially varying common lapse does not automatically produce the independent channel clocks of 313.

## B. Self-consistent backgrounds

[interpretation] Use the [282 action](phase282-results.md) in units $4\pi f=1$, with massless source amplitude $\sqrt{s}$ and massive amplitude $\sqrt{1-s}$. The Proca mass m is measured in those units. For $y=\ln r$,

$$
ds^2=-A^2Ndt^2+dr^2/N+r^2d\Omega^2,\qquad
\nu=A\sqrt N,\qquad b=AN,\qquad q=(\pi-F+\sin(2F)/2)/\pi .
$$

Here $\nu$ is the local rate of a static clock relative to infinity and b is radial coordinate light speed. We re-solved the coupled boundary-value equations on $[0.00005,80]$ using the archived splines as seeds. All six fields matched within $10^{-5}$ on 32,001 points. Winding, asymptotic time normalisation and the integrated gravity constraint passed on all eleven backgrounds. The dipole probe is linear with the background held fixed. Root B has a known radial instability and serves as a mathematical comparison.

| Root | Input s | Central rate | Half-winding radius | Static dipole response |
|---|---:|---:|---:|---:|
| A | 0.25 | 0.251953 | 0.355745 | 0.010079 |
| B | 0.25 | 0.157454 | 0.338701 | 0.013360 |
| C | 0.50 | 0.365244 | 0.380142 | 0.008309 |
| D | 0.75 | 0.428030 | 0.395876 | 0.007809 |

[Backgrounds](../data/phase314/background.csv) · [Radial profiles](../data/phase314/profiles.csv)

## C. How the two harmonics sample the core

[interpretation] Use the 284 axial dipole source of an infinitesimal prescribed rotation. This excites both vector sectors. It is not the static monopole that defines charge. For $\mu=0,m$, share $p=s,1-s$, taper g and imaginary frequency $\zeta$, solve

$$
(L_\mu+\zeta^2 M)d_\mu=j_\mu,\quad
L_\mu=-\partial_y[(b/r)\partial_y]+A(2/r+\mu^2 r),\quad
M=r/b,\quad j_\mu=\sqrt{p/(6\pi)}\,g q_y.
$$

Use all radial contributions through a banded inverse with zero endpoints. The default probe has $g=1$, $\zeta=0$ and walls at 0.001 and 40, with 3600 intervals. Controls use $g=1/(1+r^2)$ or $\zeta=0.5$. The latter is a resolvent test, not a real-time driving frequency. The 1800-interval responses agree with the archived diagonalisation within the registered 0.1%.

## D. Which averages are measurable?

[proved] Define the positive radial weight $dW_\mu=|d_\mu|^2dr/\sqrt N$, its integral $W_\mu$, and moments
$$
T_\mu=\int dW_\mu/\nu,\qquad S_\mu=\int \nu\,dW_\mu .
$$
They give harmonic and arithmetic lapse means $W_\mu/T_\mu$ and $S_\mu/W_\mu$. The first moment has an independent response interpretation. Differentiating the inverse operator at fixed source gives
$$
-\partial_{\zeta^2}\chi_\mu=\langle d_\mu,M d_\mu\rangle=T_\mu,\qquad
\chi_\mu=\langle j_\mu,d_\mu\rangle .
$$
The half-density quadrature weights are included in the discrete source and solution. The largest relative discrepancy with a central difference was below $6.8\times10^{-7}$.

| Root | Harmonic | Harmonic mean lapse | Arithmetic mean lapse |
|---|---|---:|---:|
| A | Massless | 0.352790 | 0.379427 |
| A | Massive | 0.339887 | 0.356183 |
| B | Massless | 0.247986 | 0.276167 |
| B | Massive | 0.240819 | 0.260604 |

[interpretation] The massive response samples slightly slower clocks. Neither mean equals the central rate. Both depend on the probe. The labels describe two driven profiles and do not assign each field a different local metric.

## E. Does the Phase 313 factor govern the response?

[proved] Sum W, T and S over the two profiles. Their dimensionless clock diagnostic separates exactly into within-profile and between-profile contributions by Cauchy–Schwarz:
$$
\frac{W}{\sqrt{TS}}=
\frac{W}{\sum_\mu\sqrt{T_\mu S_\mu}}
\frac{\sum_\mu\sqrt{T_\mu S_\mu}}{\sqrt{TS}} .
$$
Each factor is at most one. These are ratios of moments, not suppression factors measured in the exterior field.

| Root | Within profiles | Between profiles | Combined |
|---|---:|---:|---:|
| A | 0.973201 | 0.999740 | 0.972948 |
| B | 0.957452 | 0.999808 | 0.957268 |
| C | 0.982810 | 0.999685 | 0.982500 |
| D | 0.986030 | 0.999814 | 0.985847 |

[proved] The actual spatial quadratic form is
$$
\langle d_\mu,L_\mu d_\mu\rangle
=\int [(b/r)|\partial_y d_\mu|^2+A(2/r+\mu^2r)|d_\mu|^2]dy
=\chi_\mu-\zeta^2T_\mu .
$$
It contains a gradient and an angular barrier. The moment $S_\mu=\int A r |d_\mu|^2dy$ instead multiplies the mass-squared term. For fixed source and metric it equals $-\partial_{\mu^2}\chi_\mu$ when varying only that operator parameter. Thus substituting S as the full spatial stiffness would change the field equations. The code checks the displayed quadratic identity directly.

[interpretation] The independent finite difference in the operator mass squared agrees with S to relative error below $2.36\times10^{-6}$. The negative step at zero mass is a formal finite-wall derivative only. It does not describe a physical negative mass squared.

[Moments and responses](../data/phase314/moments.csv) · [Spread decomposition](../data/phase314/spread.csv)

## F. Physical scale and numerical controls

[interpretation] At fixed $s=0.25$, reducing gravity on the A continuation from $\kappa=0.19$ through 0.17, 0.15, 0.10, 0.05 and zero gives combined diagnostics 0.972948, 0.983719, 0.988744, 0.995735, 0.999033 and 1. At $\kappa=0.15$ change the screening length relative to the core by changing m, keeping f fixed. The massive flux equation becomes $h_y=-m^2r^3V/b$, its stress term scales as $m^2$, and the outer condition is $q+h=r(1+mr)V$. Both continuation paths converged.

| m | Central rate | Half-winding radius | Combined diagnostic |
|---|---:|---:|---:|
| 0.5 | 0.519663 | 0.386976 | 0.991324 |
| 1 | 0.458658 | 0.367095 | 0.988744 |
| 2 | 0.390797 | 0.332479 | 0.984138 |

[interpretation] Doubling grid resolution at wall 40 changes the static combined diagnostic by less than $7\times10^{-7}$ on A and B. Moving the wall from 20 to 80 changes it by up to 0.000206 there. For A the tapered and finite-frequency tests give 0.973547 and 0.978003. For B they give 0.957973 and 0.963990. The spread is resolvable and probe dependent. These are finite-wall response tests, without a claim about all outgoing eigenmodes.

## G. Direct electric test

[proved] In the static spherically symmetric model the unit-probe vector potential energy is $E=[sU+(1-s)V]/(4\pi)$ with zero at infinity. The radial equations give
$$
-r^2 U'=Aq,\qquad -r^2 V'=A(q+h),\qquad -4\pi r^2 E'=A[q+(1-s)h].
$$
Unit winding and flat asymptotics imply $q,A\to1$. Massive screening gives $q+h\to0$. Hence $-4\pi r^2 E'\to s$ and $4\pi r E\to s$. Local variation of the lapse changes the solution inside the integral but cannot change that leading coefficient at fixed charge and asymptotic normalisation.

[interpretation] The computed force coefficient at radius 64 agrees with the input share to within $2.1\times10^{-11}$ across the eleven solutions on this domain. This is an internal check with an asymptotic boundary at 80, not an independent infinity error estimate. The potential integral uses the leading massless tail $U(80)=1/80$. Root B's central rate is 37.5% lower than A's, while its static dipole response is 32.6% larger. Both give the same leading coefficient 0.25. Changing s to 0.5 or 0.75 changes the coefficient accordingly.

## H. Time the crossing in the same geometry

[proved] Hold a test source at R while a radial null signal travels from R to $(1+\eta)R$. The magnitude of the vector interaction phase per fractional interval, relative to a zero-potential reference, is
$$
\frac{|\Delta\phi|}{\eta}=\frac{|E(R)|}{\eta}
\int_R^{(1+\eta)R}\frac{dr}{AN}\longrightarrow\frac{s}{4\pi}.
$$
The asymptotic limit follows from $AN\to1$ and G. At the stationary probe the local energy and proper-time factors cancel. This is a prescribed static probe comparison. It excludes gravitational interaction energy and the backreaction of a second core.

| R | A phase, full crossing | B phase, full crossing |
|---:|---:|---:|
| 1 | 0.052815 | 0.050244 |
| 4 | 0.022612 | 0.022554 |
| 8 | 0.020986 | 0.020986 |
| 16 | 0.020424 | 0.020424 |
| 40 | 0.020103 | 0.020103 |
| Limit | 0.019894 | 0.019894 |

[interpretation] At R = 8 the A phase per fractional interval changes from 0.020986 for a full crossing to 0.021179 for half and 0.021315 for one quarter. The finite-radius delay depends on the timing protocol. A trip ending at 80 still has a finite delay. The [exterior table](../data/phase314/exterior.csv) separates both vector contributions and travel time.

**[interpretation] Implication for alpha.** No observed coupling was used. The result retains a supplied vertex, so the limiting phase is not a prediction of alpha. The distinction to preserve is between changing how a fixed charge responds and changing the conserved charge or the asymptotic field normalisation itself. Further scans of local clock profiles alone cannot change the above asymptotic identity.

## Reproduction

[interpretation] Run `python -B scripts/phase314.py` with NumPy, SciPy and Matplotlib from the repository root. The script reads the Phase 284 backgrounds and reference tables, re-solves the boundary problems and writes six CSVs and the figure under data/phase314.
