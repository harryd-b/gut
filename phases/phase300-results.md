# Phase 300 | Does a winding core follow its own wave?

[Plan](phase300-plan.md) · [Radial reconstruction](../data/phase300/radial.csv) · [Two-route scan](../data/phase300/scan.csv) · [Core launch](../data/phase300/return.csv) · [Conservation](../data/phase300/checks.csv)

**Finding.** A returning disturbance changes the location of the core's central field value. An independent measure of the winding distribution moves much less. The distinction between deformation and translation matters for any claim of pilot guidance.

![Interference, field crossings, density and return controls](../data/phase300/winding.png)

## A. One continuous excitation

There are two distinct calculations. The nonlinear spherical Einstein–winding system of [Phase 291](phase291-results.md) has a physical gravitational clock but cannot translate. The second calculation allows translation on a periodic spatial line. It replaces the spherical system by a winding-one angular field with a dynamical scalar lapse. There is no derivation of this second action from the four-dimensional model. A full non-spherical gravitational evolution remains open.

In the spherical calculation use the archived slow-mode runs at share 0.2375, gravity 0.19 and signed amplitude 0.0001. Interpolate the perturbation from recorded radii onto the two equilibrium grid points bracketing the half-winding surface $F=\pi/2$. Interpolate the crossing between them. The centre is fixed by symmetry. For the positive launch the radius varies by $1.45\times10^{-5}$ and $1.44\times10^{-5}$ on grids 80 and 120, respectively. The tail field at the radius-8 tap varies by $7.31\times10^{-7}$ on the latter grid. The tap interpolation has a separate unquantified error. This reuses existing evolutions and adds a radius diagnostic.

## B. A clock sourced by the excitation

The spherical solver integrates the radial Einstein constraints at each stage. In its notation $(\ln A)_r=\kappa T/r$, $(rAN)_r=A(1-\kappa U)$ and $\nu=A\sqrt N$, with T the kinetic and radial-gradient terms and U the angular and vector potential terms. The central lapse varies by $6.91\times10^{-5}$ over 100 time units. Relative mass range is $2.04\times10^{-11}$ on grid 120.

For the translating test choose a positive Hamiltonian in dimensionless units with angular field $f$, canonical momentum $p$, log lapse $\ell$, $\nu=e^\ell$ and $w=\dot\ell$,

$$
H=\int dx\left[\nu\epsilon+\frac{w^2+\ell_x^2+\mu^2\ell^2}{2g}\right],
\quad \epsilon=\frac{p^2+f_x^2}{2}+1-\cos f .
$$

Here $w/g$ is conjugate to $\ell$. The choices $g=0.05,\mu=0.6$ define an illustrative screened scalar response. The flat control freezes $\ell=w=0$ and drops the clock energy. Neither parameter is a fitted physical constant. The angular field alone carries the core and its extended wave. The clock field is additional. This is a classical local model with a preferred coordinate time.

## C. Joint evolution

$$
f_t=\nu p,\quad p_t=(\nu f_x)_x-\nu\sin f,\quad
\ell_t=w,\quad w_t=\ell_{xx}-\mu^2\ell-g\nu\epsilon .
$$

Use a $2\pi$ twist across the periodic boundary for f, with all other quantities periodic. Solve the discrete static equations by Newton iteration starting from $4\arctan e^x$. Pin the crossing only during initialisation, check the unconstrained residual, then release it. Share each edge's gradient energy equally between its endpoints so the force uses the mean edge lapse. Advance by RK4 with step $h/4$. The self-consistent resting core has lapse about 0.822. The perturbation changes the energy and the clock responds dynamically.

## D. Where is the core?

Record the unique $f=\pi$ crossing X by interpolation. No trajectory equation is imposed. For the core-launch check also track the first moment of $(1-\cos f)f_x$ divided by its integral with a window equal to one inside 5 and falling linearly to zero at 6. This is a localised winding measure sensitive to a broader part of the core. It depends on the window. Neither observable alone guarantees rigid translation.

## E. Two paths and a control launched inside the core

On a loop of length 32 place a single initial momentum pulse opposite the core plus offset $\delta$,

$$
p=a\sin(3z)\cos^4(\pi z/6),\qquad |z|<3,
$$

zero elsewhere, with z the signed wrapped distance to the pulse centre. Vary $\delta$ from −2 to 2 with $a=0.12$ and repeat at half amplitude. This prepared disturbance splits into two arrivals. Compare against separate length-80 loops with centres $16+\delta$ and $-16+\delta$. The long way around cannot reach the detector by time 26. Subtract an unperturbed reference for each domain. Finite-size changes in the static tails are included in the comparison.

An additional control starts the pulse **inside** the core. Multiply $\sin(4x)$ and $\cos(4x)$ by a $\cos^4$ window of half-width 2. Subtract a multiple of that window from the even component to make it orthogonal to the static discrete gradient, suppressing initial translation momentum. Launch the odd component alone and with either sign of the even component, at scale 0.12. Compare short and long loops through time 46. These are prepared excitations, not spontaneous radiation from an unperturbed ground state.

## F. Interference at the detector

Measure $v=f_t(0,t)$ and the two independent signals $a_1,a_2$ at intervals of 0.25. With $D=\sum_t(a_1^2+a_2^2)$ compare $\sum_t v^2/D$ with $1+2\sum_t a_1a_2/D$. This local squared signal is neither integrated energy nor probability. At zero offset the odd initial momentum enforces cancellation at the centre by reflection. The lapse can still change there because the source includes gradients. See [time histories](../data/phase300/traces.csv).

On the 65-launch grid ($h=1/16$), at offset 0.5 the measured ratio is 1.72815 and the single-route prediction is 1.72821. Across the scan the largest $\|v-a_1-a_2\|/\sqrt D$ is 0.000594 rounded up. At zero offset the ratio is below $10^{-20}$ but the lapse still varies by 0.00331.

## G. Does the core follow the interference?

At offset 0.5 the sampled peak displacement is 0.01359. By time 26 it is 0.0003482, compared with 0.0003474 from adding the independent shifts. For an implicit crossing, $\dot X=-f_t/f_x$ evaluated there. An oscillating crossing during overlap is thus expected even if the core is only deforming. It is not independent evidence for a guidance law.

In the core-launch control the odd pulse preserves the centre by symmetry. For the mixed pulse, reversing the even part reverses the signed response. With the live clock, short and long loops agree in X within $6\times10^{-11}$ through time 24. A substantial difference develops after propagation around the loop.

| Grid spacing | Peak difference in X | Peak difference in local moment | X difference at 46 |
|---|---:|---:|---:|
| 1/8 | 0.00998 | 0.000488 | 0.000900 |
| 1/16 | 0.00971 | 0.000530 | 0.000868 |
| 1/32 | 0.00876 | 0.000536 | 0.000861 |

Peaks are sampled separately and need not coincide. The peak crossing is sensitive to resolution and sampling, changing around 10% on the final refinement. The broader moment and endpoint are more stable. A return response is resolved, but its attribution to persistent translation is uncertain.

**What temporal warping changes.** At spacing 1/32 the flat-clock control gives a peak X difference of 0.01038 and peak moment difference of 0.000732. At time 46 the moment difference is negative for flat (−0.000231) and positive for live (+0.000316). This apparent direction reversal does not survive averaging. Over the 25 samples from time 40 to 46, chosen after inspection, the respective means are both positive (+0.0000464 and +0.0000830). Both oscillate across zero in that window. Switching off g changes the equilibrium as well as propagation. A matched frozen-lapse control would separate those effects.

## H. Ensemble and numerical checks

Hold the pulse fixed and let the initial core position be $x_0=-\delta$ by translational symmetry. Each trial has its own field. Map $x_0$ to $x_0+X(26)-X(0)$ and divide each initial cell length by its final length. All maps stay ordered. The [density](../data/phase300/density.csv) on the 64-cell live grid ranges from 0.999823 to 1.000715, with one smooth central maximum. The centre is where the detector signal cancels. Adding the two single-route motions before transport reproduces this density within 0.00000265 pointwise. There is no matching fringe train. This compares a final deterministic ensemble with an integrated local signal across initial offsets. It is not a screen detection experiment or a universal test of the Born rule.

At fixed offset 0.5 and spacing 1/16, halving the pulse reduces the final displacement from 0.0003482 to 0.0001742 and the difference from the summed shifts from 0.000000847 to 0.000000205. The latter is consistent with a small quadratic correction. At full amplitude on the flat grid the final displacement is 0.0002932. Refining the live grid to 1/32 gives 0.0003469 and a detector ratio of 1.72808. The finest scan has only nine offsets, so its cell density extrema are not directly comparable to the 65-launch scan.

In the two-route runs the relative energy drift on the longest domain falls from 1.65e-8 to 1.73e-11 over the three grids. Discrete winding stays within 3e-16 of one and static reference motion below 1e-13. The core-launch runs separately enforce relative energy drift below 1e-5. The scalar clock propagates at unit coordinate speed and the angular field at the lapse, reaching 1.00083 rounded up at sampled times. This model does not impose a common relativistic cone. The initial pulse support is at least 11 units away. Through time 9 the nonzero-offset detector precursor stays below one millionth of peak. These are finite-grid stability and propagation checks, not a proof of relativistic causality.

**Next test.** Project the returned disturbance onto the translation zero mode of the coupled equilibrium, measure outgoing momentum flux, and compare with a frozen copy of the same equilibrium lapse. Require a translation signal that survives averaging over the internal oscillations and changing the window before interpreting it as steering.

## Reproduction

From the repository root with the archived Phase 291 data, NumPy, SciPy and Matplotlib, run

~~~powershell
$env:OPENBLAS_NUM_THREADS=1
python -B scripts/phase300.py
python -B scripts/phase300return.py
python -B scripts/phase300analysis.py
~~~
