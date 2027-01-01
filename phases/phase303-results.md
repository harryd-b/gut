# Phase 303 | Cubic recoil and long returns

[Plan](phase303-plan.md) · [Errors and endpoints](../data/phase303/metrics.csv) · [Time blocks](../data/phase303/blocks.csv) · [Traces](../data/phase303/traces.csv)

**Result.** The cubic term predicts the displacement component that changes sign with pulse polarity. At time 110 it reduces the original positive-launch endpoint error from 21% to 3.7%. Recoil can accumulate over successive returns, but the direction depends on the preparation and loop length. The equations retain time-reversal symmetry.

![Opposite-sign recoil and long-time trajectories at spacing 1/32](../data/phase303/cubic.png)

## A. Third order from the exact momentum identity

Use the [Phase 302 notation](phase302-results.md). The reference angle and log lapse are F and L, $N=e^L$, $T=F_x$, $B=L_x$. The translation observable satisfies $MQ=-\int(Tu/N+Bv/g)dx$ with perturbations $u=f-F$, $v=\ell-L$, and $M=\int(T^2/N+B^2/g)dx$. The canonical angle momentum is p and the clock velocity is w. Omit clock terms at zero coupling.

Expand each perturbation into first and second orders, with the pulse amplitude included in each order and no factorial outside the second term. For momentum-only initial data the conserved total momentum divided by M equals the initial projected velocity. Expand

$$
M(\dot Q-\dot Q_0)=\int [p u_x+w v_x/g-Tp(e^v-1)]\,dx .
$$

Retain the quadratic prediction $V_2$ from Phase 302 and add

$$
\begin{aligned}
M V_3=\int\big[ &p_1 u_{2x}+p_2 u_{1x}
+(w_1 v_{2x}+w_2 v_{1x})/g\\
&-T\{p_1(v_2+v_1^2/2)+p_2 v_1\}\big]\,dx .
\end{aligned}
$$

No third-order field solve is needed because the integrand starts at second order. For relative signed amplitude s the forecast is $s\dot Q_0+s^2V_2+s^3V_3$. The reference initial velocity is calculated from the specified initial data. No measured trajectory enters either correction.

## B. Independent second variation

Let $E_0=T^2/2+1-\cos F$, $E_1=T u_{1x}+u_1\sin F$ and
$E_2=T u_{2x}+u_2\sin F+(p_1^2+u_{1x}^2+u_1^2\cos F)/2$. Put $d_2=v_2+v_1^2/2$. Starting with zero second order and using the first variation from Phase 302,

$$
\begin{aligned}
\dot u_2 &= N(p_2+v_1p_1),\qquad \dot v_2=w_2,\\
\dot p_2 &= [N(u_{2x}+v_1u_{1x}+Td_2)]_x\\
&\quad-N[(u_2+v_1u_1)\cos F+(d_2-u_1^2/2)\sin F],\\
\dot w_2 &= v_{2xx}-\mu^2 v_2-gN(E_2+v_1 E_1+d_2 E_0).
\end{aligned}
$$

The integrator expands the same edge averages as the nonlinear Hamiltonian. First and second variations share RK4 stages with four independent nonlinear runs at relative amplitudes ±1 and ±1/2. There is no feedback from those targets. The spatial spacing is 1/n and the time step 1/(4n). Integrate predicted velocities with composite Simpson quadrature sampled every 1/16. As an internal check the direct projection of the second-order field at time 110 on the finest reference grid is 7.38945 millionths, consistent with the integrated quadratic recoil after removing the initial velocity.

## C. Isolate the sign-dependent contribution

For positive magnitude s, compute $Q_{\rm odd}=(Q_{+s}-Q_{-s})/2-st\dot Q_0$. The half-sum isolates the even response. Removing the initial velocity matters because the core has tails at the launch location. The measured odd term can contain fifth and higher orders as well as numerical error.

At n = 64 and time 110 the full reference odd displacement is 2.2782 millionths and the prediction is 2.2983. At half strength the values are 0.28668 and 0.28729. The measured ratio is 7.95, close to the cubic prediction of eight. For times 40–110 the full odd velocity error is 2.73% of the odd RMS signal. This tests the correction on its own.

## D. Endpoints without a fitted parameter

All positions below are in millionths of a model length. The original signed launch uses the tapered sine pulse with carrier 3, width parameter 3, amplitude 0.12 and offset 0.5 opposite the core. The mixed internal pulse follows Phase 302.

| Loop and polarity at time 110 | Nonlinear | Quadratic | Through cubic |
|---|---:|---:|---:|
| 32 positive, n = 64 | 9.346 | 7.396 | 9.695 |
| 32 negative, n = 64 | 4.776 | 7.383 | 5.084 |
| 24 positive, n = 32 | −24.860 | −11.292 | −22.392 |

For the first row the velocity RMS error over 40–110 drops from 2.24% to 0.62% of RMS recoil. The odd contribution explains much of the endpoint discrepancy. The even component still has its own error that cannot be removed by a cubic term.

## E. Four times the original duration

Time 440 covers many returns. A 110-unit block is an observation interval, not a phase-matched orbit. Compare the positive launch in millionths.

| Preparation | n | Nonlinear Q | Quadratic | Through cubic |
|---|---:|---:|---:|---:|
| Reference, length 32 | 48 | +117.90 | +96.19 | +116.25 |
| Short, length 24 | 48 | −257.10 | −162.37 | −241.96 |
| Flat, length 32 | 32 | −1.766 | −1.768 | −1.767 |
| Mixed core, length 32 | 32 | −764.52 | −797.66 | −761.26 |

At n = 32 the reference and short measured endpoints are +118.86 and −261.59. Their change under refinement is smaller than the improvement from including the cubic term. The reference negative launch at n = 48 ends at +76.89 against +76.07 predicted. The short negative launch reaches −107.40 against −85.74 predicted, a remaining 20% discrepancy. Endpoint agreement depends on cancellation between even and odd errors. The improved reference endpoint does not imply uniform accuracy. Its cubic velocity RMS error relative to recoil grows to 2.75% over 40–440.

## F. Does temporal warping select a direction?

The Hamiltonian is even under simultaneous momentum reversal. With the fields initially static and only momenta perturbed, $Q_+(t)=Q_-(-t)$ and $V_+(t)=-V_-(-t)$. The [backwards run](../data/phase303/symmetry.csv) agrees exactly at saved precision on grid 16 through 110. This tests the sign symmetry of the implementation, not reversal of truncation error. Mirroring the offset reverses displacement to within $10^{-14}$. A polarity-odd response is compatible with reversible dynamics.

For both live loop lengths on grid 48, total momentum drift divided by M stays below $6.7\times10^{-10}$ through 440, and relative energy drift below $8.5\times10^{-11}$. The core can exchange momentum with the extended fields while the system conserves it. The flat and live equilibria differ. Their endpoint difference cannot be attributed solely to the changing clock during propagation.

## G. Does the direction persist?

Signed displacements per block in millionths, positive pulse polarity.

| Preparation | 0–110 | 110–220 | 220–330 | 330–440 |
|---|---:|---:|---:|---:|
| Reference, n = 48 | +9.40 | −32.35 | +82.96 | +57.89 |
| Short, n = 48 | −25.09 | −91.55 | −48.61 | −91.85 |
| Mixed core, n = 32 | −76.17 | −141.48 | −233.10 | −313.78 |

The short loop and mixed core both accumulate displacement in one direction in each measured block. In the short loop the net velocity increments switch sign. Its initial velocity contributes only +1.48 millionths to the final position. In the mixed core the initial translation mode was projected out and the increments in displacement grow. This warrants a test of long beats versus secular drift. No asymptotic velocity, universal direction, attractor or quantum guidance follows. The observable remains a fixed-origin translation projection.

## H. Transfer to the gravitational programme

The spherical branch has no preferred axis. A single axisymmetric axial harmonic also gives fore-aft symmetric intensity. The common outgoing Maxwell sector of [Phase 295](phase295-results.md) and [Phase 296](phase296-results.md) admits a concrete test. For $u=\cos\theta$, take real azimuthal patterns proportional to $\sqrt{1-u^2}$ and $3u\sqrt{1-u^2}$, each normalised with unit squared integral over u. The axial momentum factor is u. The diagonal integrals vanish and the mixed integral is $1/\sqrt5$, verified by [64-point quadrature](../data/phase303/angular.csv). For coherent amplitudes A and B in that same channel the outgoing axial momentum flux divided by power in units c = 1 is

$$
\frac{2\operatorname{Re}(A^*B)}{\sqrt5(|A|^2+|B|^2)}.
$$

Equal in-phase amplitudes give +0.4472, quadrature gives zero and opposite phase gives −0.4472 in this convention. This is a selection rule for prescribed overlapping radiation. It does not show that the winding solution generates such amplitudes. Distinct frequencies can average away. No interference between independent field species was assumed. The gravitational programme needs a common excitation, relative phase and flux normalisation, a physical centre in a fixed asymptotic frame, and the polar dipole response including gravitational constraints. The one-dimensional scalar clock is not the gravitational metric.

**Next test.** Check whether the mixed core's increasing block displacements survive independent centre definitions and longer beat periods. For the gravitational branch, drive both angular sectors from one perturbation and integrate their shared outgoing Maxwell momentum over the entire pulse.

## Reproduction

From the repository root with Node.js, Python, NumPy, SciPy and Matplotlib installed, run

~~~powershell
$env:OPENBLAS_NUM_THREADS=1
python -B scripts/phase303.py
python -B scripts/phase303check.py
~~~

The first script regenerates local NumPy trajectories. The second saves the tables and figure. Both steps use the existing Phase 300 equilibrium solver.
