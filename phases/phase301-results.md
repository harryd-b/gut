# Phase 301 | Does the extended wave select core velocity?

[Plan](phase301-plan.md) · [Conservation and motion](../data/phase301/checks.csv) · [Forecasts](../data/phase301/fits.csv) · [Sensitivity](../data/phase301/sensitivity.csv) · [Offset tests](../data/phase301/offsets.csv)

**Result.** In the [Phase 300](phase300-results.md) loop, the initial translation momentum remains an independent datum. A local phase gradient fails to predict the velocity. A quantity proportional to wave intensity times phase gradient predicts part of the small recoil. This second test was exploratory.

![Translation, velocity memory and transport](../data/phase301/guidance.png)

All numbers are classical model units. This is the one-dimensional winding field with a screened scalar clock. The lapse is reciprocal in the live model. Neither a four-dimensional gravitational field nor a quantum wavefunction is evolved.

## A. Separate translation from deformation

Let the equilibrium be $(F,L)$ for angle and log lapse, $N=e^L$, and let $T=F_x,B=L_x$. A translated solution has variations $-Q(T,B)$ to first order. The kinetic metric from eliminating the momenta in the Phase 300 action gives

$$
M=\int (T^2/N+B^2/g)\,dx,\qquad
Q=-M^{-1}\int [(f-F)T/N+(\ell-L)B/g]\,dx .
$$

Replace the displacements with their time derivatives to obtain $V=\dot Q$. For flat and frozen clocks omit the clock term. This is a linear projection about the origin. At rest with live clock, offset 0.5 and spacing 1/32, the maximum central crossing excursion is 0.01363 while the projected peak is 0.0000890. These separate maxima differ by a factor of 153. Treating the crossing as a rigid particle position greatly overstates translation.

## B. Check the translation mode

For a translationally invariant static equation, differentiating the equilibrium family gives a null vector of the linearised force. Apply the numerical evolution derivative to $(T,0,B,0)$ and divide its Euclidean norm by the tangent norm. In the live model the residual falls from 0.000258 to 0.0000166 to 0.00000105 as h halves from 1/8 to 1/32. The fine mass is 10.1862, compared with 8.0003 flat. The frozen background breaks translation symmetry. Its residual is 0.0557 and its projection is a diagnostic of displacement in an imposed potential.

## C. Phase versus velocity

Define $r=f-F+QT$ and $Z=r+i(\dot f+VT)/\sqrt{10}$. The frequency convention comes from a carrier wavenumber 3 in the unit-mass flat vacuum. A real, dispersive wave has no unique complex phase. Test

$$
V_{\rm trial}=\frac{\mathrm{Im}(Z^*Z_x)}{M|Z|^2}
$$

at the origin in unit action. This residual depends on the projected state, so even success would not give an independently measured guide. A change of global action scale is allowed by a fitted slope. The denominator is cut off by excluding $|Z|\le 10^{-4}$.

**Initial-data obstruction.** At the equilibrium fields add $-uT/N$ to p and $-uB$ to clock velocity. This leaves the entire initial residual and its time derivative unchanged while adding u to V. In the core-pulse control, $|Z|=0.02783$, phase $\pi/2$ and gradient zero to roundoff for three velocities −0.001, 0 and +0.001. Thus no single-valued function of that residual phase and gradient gives all admissible initial velocities. A later attractor remains a separate question.

Train a zero-intercept slope on the offset-0.5 rest launch at times 12–30. Test at 40–110 with the three velocities. The live fine-grid fit is −0.00004492. In 1,530 retained samples its RMS error is 0.0008174 versus 0.0008164 predicting zero and 0.00002951 retaining launch velocity. The unit formula gives 0.739, heavily affected by small amplitudes. Raising the cutoff to 0.001 still leaves the pooled fit worse than zero, although on the rest subset alone it modestly improves over zero. Time samples are correlated, not independent trials.

## D. Momentum transfer

With $w=\dot\ell,\nu=e^\ell$ and $U=1-\cos f$, local momentum density and flux are

$$
P=-p f_x-w\ell_x/g,\quad
J=\nu[(p^2+f_x^2)/2-U]+(w^2+\ell_x^2-\mu^2\ell^2)/(2g).
$$

Substitution gives $P_t+J_x=0$ for the live system. For frozen lapse omit clock terms and include source $-\nu_x[(p^2+f_x^2)/2+U]$. Integrated momentum is distinct from $MV$. Their difference includes deformations, radiation and projection corrections. For the live fine-grid rest launch, peak mode momentum change is 0.000284 against total drift below $2.77\times10^{-8}$. The complement therefore carries a compensating change. Inside ±5 the peak momentum change is 0.00211. Integrating boundary stress at 0.125 time sampling gives a maximum discrepancy of 0.0000132 (0.62%). This balance cannot resolve individual impulses smaller than its error. Relative energy drift for that run is below $8.3\times10^{-11}$.

## E. What does temporal warping change?

Compare the signed difference of the two boosted velocities divided by 0.002. The means use all sampled times from 40 to 110, without a phase cut.

| Clock | Mean signed ratio | At 110 | Peak projected excursion from rest |
|---|---:|---:|---:|
| Flat | 0.9994 | 0.9103 | 0.0000273 |
| Frozen equilibrium | −0.0186 | −0.6682 | 0.0000496 |
| Live | 0.9983 | 1.0275 | 0.0000890 |

Frozen launches oscillate through each other. Their near-zero signed mean does not indicate convergence. The external lapse can supply momentum. With the live clock, recentering by Fourier shifts and solving for zero tangent overlap at each sample gives 0.99992 mean retention for the offset pulse and 1.00012 for the core pulse at spacing 1/16. The moving-frame residual uses the convective time derivative. This check also reduces contamination from expanding a moving core about a fixed origin.

## F. Multiple returns

The length-32 twisted loop is evolved to 110, enough for several carrier traversals. Reuse the Phase 300 opposite-side pulse and the mixed core pulse with initial gradient overlap removed. The [time windows](../data/phase301/cycles.csv) of length 34 approximate carrier transits, not exact periods of every component. Successive live rest displacements for the offset pulse are +0.15, +3.29 and +4.19 in millionths. The corresponding core-pulse displacements are −41.31, −9.81 and −29.63. These include the launch and ordinary propagation. They do not isolate mirror recoil.

## G. Is there cumulative steering?

The offset pulse ends at $Q=9.55\times10^{-6}$ with a negative instantaneous velocity. The core pulse ends at $-7.62\times10^{-5}$ with positive velocity. The offset endpoint changes by about 5% between the two finest grids. The very small first-window displacement should not be treated as resolved evidence for secular motion. Halving amplitude lowers the peak projected response from 0.0000890 to 0.0000223, close to quadratic scaling.

**Exploratory follow-up.** Multiply the phase predictor by $|Z|^2$ to form a local current proxy. Fit only the original rest launch over 12–30. The coefficient is −0.3681 at 1/32 and −0.3688 at 1/16. The new predictor reduces later rest RMS error from 4.37 to 3.19 in millionths. At half amplitude it reduces error from 1.11 to 0.79 in millionths. Without refitting, the error falls at all 15 other positive offsets tested on the fine grid, from 9.59 to 6.83 in millionths pooled (28.8%). These are related numerical controls within one waveform family. The choice of predictor followed inspection of the original results.

For moving-frame launches adding the proxy to the known initial velocity reduces RMS error from 4.67 to 3.40 in millionths. Using it alone gives 816 in millionths. It predicts part of the recoil, leaving the independent initial momentum essential. The sign and magnitude depend on conventions and the selected excitation. The proxy is not the conserved momentum density above.

## H. Ensemble transport

Hold the pulse fixed, translate initial centres by minus the offset and transport equal cells by $Q(110)$. The [live density](../data/phase301/density.csv) varies from 0.9999255 to 1.0000314. [Refining](../data/phase301/refinement.csv) the positive-offset half gives 0.9999249 to 1.0000310. Small structure survives refinement. The time-summed local residual intensity normalised by its cell mean varies from 0.128 to 1.574. These profiles differ greatly in contrast. This comparison across preparations is not a screen probability measurement. No Born weighting, universal guidance or collapse follows.

**Next discriminator.** Hold the coefficient fixed and change carrier, envelope, loop length and clock strength. Compare the proxy with a prediction from momentum flux and the second-order translation equation. Test unseen waveforms before treating the recoil relation as transferable.

## Reproduction

Run from the root with the Phase 300 dependencies. The scripts regenerate the untracked raw paths and tracked diagnostics. The moving frame and finer offset sweep are follow-up controls.

~~~powershell
$env:OPENBLAS_NUM_THREADS=1
python -B scripts/phase301.py flat
python -B scripts/phase301.py frozen
python -B scripts/phase301.py live
python -B scripts/phase301follow.py frame
python -B scripts/phase301follow.py fine
python -B scripts/phase301check.py
~~~
