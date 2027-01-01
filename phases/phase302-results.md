# Phase 302 | Recoil from the winding action

[Plan](phase302-plan.md) · [Error and coefficient tables](../data/phase302/metrics.csv) · [Window tests](../data/phase302/intervals.csv)

**Result.** The spatially integrated second-order wave momentum predicts the small change in projected velocity without calibrating a coupling. The earlier local coefficient is a property of the prepared wave, the clock and the measurement convention. The calculation retains an independent initial momentum.

![Recoil, integrated displacement, wave terms and transfer checks](../data/phase302/recoil.png)

## A. Translation equation

Use the [Phase 300 Hamiltonian](phase300-results.md) on the twisted loop and the [Phase 301 fixed-origin projection](phase301-results.md). The variables are angle f, conjugate momentum p, log lapse $\ell$ and clock velocity $w=\dot\ell$. The clock momentum is $w/g$. For flat runs drop all clock terms. Write $f=F+u,\ \ell=L+v,\ N=e^L,\ T=F_x,\ B=L_x$ about the static equilibrium. Set

$$
M=\int(T^2/N+B^2/g)\,dx,\qquad
MQ=-\int(Tu/N+Bv/g)\,dx .
$$

Since $\dot f=N e^v p$, the exact projected velocity satisfies $M\dot Q=-\int(Te^vp+Bw/g)\,dx$. The total continuum momentum is $P=-\int[p(T+u_x)+w(B+v_x)/g]\,dx$. Periodic stress makes $\dot P=0$. Hence

$$
M\dot Q=P+\int[p u_x+w v_x/g-Tp(e^v-1)]\,dx.
$$

This identity uses the full solution. To predict motion independently, propagate only first-order perturbations $(u_1,p_1,v_1,w_1)$ from the prescribed initial pulse. Suppress subscripts on the right below. To second order in pulse amplitude a,

$$
M\ddot Q=\int [\dot p(u_x-Tv)+p((Np)_x-Tw)+(\dot w v_x+w w_x)/g]\,dx+O(a^3).
$$

For these pure momentum preparations the initial quadratic correction vanishes. The tested first integral is

$$
\boxed{M[\dot Q(t)-\dot Q(0)]\simeq\int p u_x\,dx+\int w v_x/g\,dx-\int T p v\,dx.}
$$

The first two terms compensate wave momentum. The third converts canonical angular momentum density to the chosen kinetic projection in a changing lapse. It is not a separate applied force. The formula concerns the translation projection, not the instantaneous central crossing.

## B. Predict with linear waves only

Let $\epsilon_0=T^2/2+1-\cos F$. The linear system used for the prediction is

$$
\dot u=Np,\quad \dot p=[N(u_x+Tv)]_x-N(u\cos F+v\sin F),
$$
$$
\dot v=w,\quad \dot w=v_{xx}-\mu^2 v-gN(v\epsilon_0+u\sin F+Tu_x).
$$

The code differentiates the edge Hamiltonian of Phase 300 and verifies its linearisation against a centred directional difference. The nonlinear evolution is run alongside as a target only. Neither its velocity nor its spatial field enters the three integrals. Both evolutions start from the same equilibrium, parameters and initial data. This tests the expansion within one discretisation. It is not external validation.

## C. Why a phase current helps

For $Z=u+i\dot u/\Omega$, the unprojected linear current is $j=\mathrm{Im}(Z^*Z_x)=(u\dot u_x-\dot u u_x)/\Omega$. Periodicity gives

$$
\int p u_x\,dx=-\frac{\Omega}{2}\int\frac{j}{N}\,dx+
\frac12\int \frac{B}{N}u\dot u\,dx .
$$

Even the flat identity requires a spatial integral. A sample at the centre loses information about the rest of the wave. The Phase 301 proxy further removes translation from u and its time derivative. For a fixed residual waveform doubling the quadrature frequency halves j, so the coefficient multiplying it must double for a fixed sample set. Phase alone also lacks the quadratic amplitude dependence.

## D. Where the old coefficient came from

Keep $\Omega=\sqrt{10}$ for every carrier to match Phase 301. Let c be the residual centre current divided by M and R the three-term prediction. For comparison only, compute $\beta_{\rm eff}=\sum c R/\sum c^2$ from **linear** signals on times 12–30 with linear residual amplitude above 0.0001. This is the least-squares reduction of an integral to one point. No nonlinear target enters. It gives −0.37301 at spacing 1/32, within 1.4% of the earlier nonlinear fit −0.36808. Using times 40–110 instead gives −0.4902. A launch inside the core has a poorly conditioned early window because the initial pulse has largely departed by then. Its large coefficient is unsuitable for interpretation.

The original −0.3680790544 stays fixed in every local-proxy comparison. In the table its error uses the measured nonlinear current and the Phase 301 amplitude mask. The integral uses **all** later samples including nodes. The metrics table also reports matched-mask integral errors and the linear-current proxy. All ratios use RMS error divided by RMS recoil for the same samples. Zero recoil has ratio one.

## E. Transfer across prepared waves

Use the Phase 301 offset 0.5 pulse, carrier 3, cosine-fourth window of half-width 3, amplitude 0.12, length 32 and g = 0.05 unless varied. Spacing is 1/32.

| Change | Linear effective coefficient | Integral error ratio | Fixed local error ratio |
|---|---:|---:|---:|
| Reference | −0.373 | 0.021 | 0.728 |
| Carrier 2 | −0.759 | 0.040 | 0.892 |
| Carrier 5 | −0.192 | 0.011 | 0.875 |
| Half-width 2 | −0.215 | 0.027 | 0.760 |
| Half-width 4 | −0.526 | 0.016 | 0.716 |
| Cosine carrier | −0.397 | 0.064 | 0.710 |
| Mixed core launch | Unstable window | 0.174 | 1.078 |

At amplitudes 0.12, 0.06 and 0.03 the respective reference ratios are 0.0210, 0.0103 and 0.00515. Halving amplitude approximately quarters recoil and halves relative error, consistent with a leading cubic correction. Opposite pulse signs give identical second-order predictions. Mirroring the offset reverses recoil and a centred symmetric launch keeps it below $10^{-10}$.

## F. Temporal warping

| g | Effective coefficient | RMS recoil × 10⁶ | Integral error ratio | Local error ratio |
|---:|---:|---:|---:|---:|
| 0 | −0.161 | 1.85 | 0.0078 | 1.342 |
| 0.025 | −0.278 | 2.93 | 0.0158 | 0.812 |
| 0.050 | −0.373 | 4.18 | 0.0210 | 0.728 |
| 0.075 | −0.437 | 6.90 | 0.0242 | 0.741 |

For the reference, retaining only the angular term of the coupled evolution leaves RMS error $2.39\times10^{-6}$, 57% of RMS recoil. Adding the two clock terms reduces this to 2.1%. The g scan changes the equilibrium as well as propagation. Its trend applies to this pulse family.

## G. Repeated interference and signed displacement

The finer reference run (1/64) gives 2.24% later RMS velocity error, a first-window coefficient of −0.37318 and maximum momentum drift divided by M of $1.69\times10^{-10}$. Predicted positions integrate the recoil with the measured initial condition specified by the pulse, using a trapezoid rule at sampling interval 0.125. The three successive 34-unit displacements are +0.126, +3.244 and +4.140 in millionths. Predictions are −0.087, +2.444 and +3.248. The first sign is missed. These windows are not exact return periods.

By time 110 the prediction reaches 7.396 against 9.346 in millionths, a 21% shortfall. Reversing pulse sign gives a measured 4.776 against predicted 7.383. The small variation in predicted position comes from the signed initial velocity. The opposite-sign average is 7.061 against 7.389. Averaging cancels contributions odd in amplitude. This is evidence for a correction beyond the quadratic term, not proof of sustained acceleration. The predicted mean recoil is much smaller than its transient peaks, so even small velocity errors matter.

## H. Loop scale and scope

| Length | Effective coefficient | Integral error ratio | Local error ratio | Measured final Q × 10⁶ | Predicted final Q × 10⁶ |
|---:|---:|---:|---:|---:|---:|
| 24 | −0.322 | 0.0340 | 0.737 | −24.86 | −11.30 |
| 32 | −0.373 | 0.0210 | 0.728 | +9.55 | +7.44 |
| 40 | −0.385 | 0.0189 | 0.740 | −13.85 | −16.70 |

These comparisons use spacing 1/32 and a common end time, so arrival counts and phases also change. The integral transfers much better than the point proxy across the tested lengths. Final displacement has no common direction. The short loop has the largest absolute endpoint discrepancy in the table. The calculation changes circumference within one topology. It does not establish a general result for other geometries, gravitational dynamics in four dimensions, quantum guidance or the fine-structure constant.

**Next test.** Calculate the cubic term from independently evolved second variations. Test it on the half-difference of opposite pulse signs, especially at length 24, before interpreting a small late displacement as a persistent impulse.

## Reproduction

From the repository root with the Phase 300 dependencies, run the following. Untracked trajectories are regenerated by the first script. The second writes the tracked tables and figure. The reference plots use 1/32. The additional 1/64 pair checks convergence.

~~~powershell
$env:OPENBLAS_NUM_THREADS=1
python -B scripts/phase302.py
python -B scripts/phase302check.py
~~~
