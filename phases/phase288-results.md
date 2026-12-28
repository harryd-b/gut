# Phase 288 | Two damped modes with gravitational backreaction

[Plan](phase288-plan.md) · [Frozen comparison](phase287-results.md) · [Data](../data/phase288/)

The Phase 287 mode survives the linearised Einstein response. At $s=.25$ its angular frequency rises from .92394 to .96257 and its amplitude lifetime falls from 120.1 to 60.0 asymptotic model units. Independent initial-value simulations reproduce it without periodic forcing. A slower mode found in the same signals gives an exploratory 3:1 frequency crossing near $s=.2370$ at $\kappa=.19$. No mechanism selecting that ratio or share has been established.

![Pole continuation, unforced oscillations and original frequency passages](../data/phase288/live.png)

## A. Restoring the metric response

Recompute the Phase 286 branch A backgrounds at fixed unit winding, total canonical strength and gravity. Use Phase 287 coordinates $Y=(r\delta F,\sqrt{1-s}\,\delta h/r)^T$, $b=AN$, $y=\ln r$. Put $d=(F_y,\sqrt{1-s}\,h_y/r^2)^T$, $H=\mathrm{diag}(-1,1)$, $M=dd^T$. The final term of the Phase 284 constrained quadratic form becomes

$$
-4\kappa\int (b/r)Y^TM(Y'+HY/r)\,dr .
$$

Integrating the derivative term by parts gives the additional symmetric potential

$$
\Delta V=2\kappa\left[(bM/r)'-(b/r^2)(MH+HM)\right].
$$

Keep the Phase 287 positive kinetic weight $1/b$. Follow the pole using $V_{\rm frozen}+\lambda\Delta V$ in steps of .1. Intermediate values are a numerical continuation between the physical endpoints. Only the perturbative response changes along this path. The equilibrium remains fixed. Use regular central fields and match to an outgoing winding wave and a decaying massive field, retaining the mass and charge tails of each background. Exterior mixing and residual matter corrections are neglected beyond the match.

For $e^{-i(\omega-i\gamma)t}$ solve for the complex zero of the inverse projected response. The branch varies smoothly through the sampled steps. Check spacings .02, .01, .005 and .0025 at radius 48, with additional matches at 32 and 72 on the .005 grid. At .25 halving the last spacing shifts the real part by about .000013. See [pole trajectories](../data/phase288/poles.csv).

## B. Dependence on the supplied massless share

| s | Live upper frequency | Decay rate | Amplitude lifetime | Upper frequency / 3 | Pulse estimate near radius 2 |
|---:|---:|---:|---:|---:|---:|
| .24 | .955881 | .017615 | 56.77 | .318627 | .955833 |
| .25 | .962570 | .016675 | 59.97 | .320857 | .962511 |
| .26 | .966991 | .015580 | 64.19 | .322330 | .966968 |

The three samples show higher frequencies and slower damping with increasing share. They do not determine the behaviour outside the sampled interval. The mode remains below the massive continuum at 1. Its decay is compatible with the open winding channel.

## C. Unforced initial-value test

Use the nonlinear Phase 285 evolution with both metric constraints solved at every RK stage. Add $\epsilon(r/2)\exp[(1-(r/2)^2)/2]$ to $z=h/r^2$ at rest. No pole profile or driving frequency enters. The three ordinary runs use $\epsilon=10^{-4}$ and mapped resolution n=80. At .25 repeat with n=120, with amplitude $-5\times10^{-5}$, and with the initial displacement in F instead. Section F adds a seventh pulse.

Evolve through t=300 with time step 1/n and fixed boundary near radius 173. The earliest round trip from the probes exceeds the run. As in Phase 285, subtract the discrete static residual. The largest fractional total mass drift was below $10^{-9}$. The boundary fixes total winding. Formal global drift alone does not measure small signal accuracy. See [budgets](../data/phase288/budgets.csv).

## D. Independent frequency and spatial checks

The fit script reads only pulse records. It forms a Hankel matrix at .4 time spacing, uses singular vectors and a one-step shift to estimate complex frequencies, then fits amplitudes by least squares. The comparison uses the strongest component by fitted starting amplitude in each broad band (.25–.50 and .90–.975). These analysis choices were made during the investigation. The original agreement thresholds were 1% in frequency and 20% in decay. The main tabulation uses rank 24 on [30,270]. Alternatives use ranks 20, 28 and 32 with windows [20,230], [50,290] and [30,270].

- Near radius 2 the upper mode passed all 28 comparisons across seven pulses and four fits. Main-fit errors were under .009% in frequency and 1.15% in decay. The finer baseline gave .962512. Displacing F alone gave .962655.
- The upper mode passed 26 of 28 fits at radius 4 and 23 of 28 at radius 8. Other transients compete there. The lower mode passed 26 of 28 at radius 8 and all 28 at radii 1, 2 and 4.
- For the ordinary baseline, the fitted relative phase between radii 2 and 4 differs from the computed upper eigenfunction by .052 radians and its amplitude ratio by 6.9%. At .26 the amplitude ratio differs by 33%. The evidence is stronger for the frequencies than for the full eigenfunction.

The windows overlap and are sensitivity checks, not independent samples. Several weak fitted components have small apparent growth rates. No additional instability is inferred from them. [All components](../data/phase288/ringdown.csv) · [Matches](../data/phase288/matches.csv) · [Spatial comparison](../data/phase288/shape.csv)

## E. Revisit the original free relaxation

Compare the earlier peak-to-peak clock estimate $6\pi/T$ with the live upper frequency of the corresponding equilibrium. At .25 the cycles starting at 108.25 and 127.95 give .95683 and .97666, bracketing .96257. At .26 the first two complete cycles bracket .96699. At .24 the highest observed third harmonic is .89547, below .95588. The original configurations oscillate at finite amplitude. Passing an equilibrium frequency creates an opportunity for resonant transfer. It does not show that the third harmonic caused the Phase 286 radiation. [Cycle comparison](../data/phase288/overlap.csv)

## F. Exploratory 3:1 crossing and implications for alpha

The pulse fits revealed a much slower oscillation. Using its fitted frequency as a new initial guess in the outgoing boundary problem recovered a second pole. At .25 the low pole is $.38456-.001145i$ and the pulse gives $.38458-.001145i$. Its long lifetime exceeds the observation span, limiting the independent decay check.

The [pole pairs](../data/phase288/pairs.csv) suggested following $3\omega_{\rm low}-\omega_{\rm high}$ below .24. A local secant search gave the following equalities of real frequencies.

| Gravity | Grid spacing | Massless share at crossing |
|---:|---:|---:|
| .1900 | .0100 | .237085 |
| .1900 | .0050 | .237039 |
| .1900 | .0025 | .237027 |
| .1898 | .0050 | .235153 |
| .1902 | .0050 | .238919 |

Using the apparent second-order grid convergence, the additional pulse was placed at .237023. Its unforced near-radius-2 fit gave .31770054 and .95315348, a ratio of **3.00016**. Extra digits document the numerical comparison. This share was selected by searching for the ratio. The pulse checks the prediction at that input. It cannot establish that the dynamics choose the input. The two decay rates near the crossing are .000573 and .01783, so the complex frequencies are not in the same ratio. [Search results](../data/phase288/crossings.csv)

The crossing depends on gravity, and $s$ remains a parameter in $\alpha_{\rm model}=s/(4\pi)$. Neither equality of oscillation frequencies nor unit winding selects a unique fine-structure constant. The equations used here keep s fixed. The clocks refer to metric time at infinity. No identification with a modular generator has been derived.

For Phase 289, isolate the slow mode, vary its amplitude and initial phase on both sides of the crossing and measure coherent transfer to the fast mode. Compare with linear superposition and cubic scaling. Test whether the relative phase stays bounded and whether transfer peaks at the predicted detuning. This would distinguish an internal resonance from two independently excited frequencies.

## Reproduction

From the repository root with Node, NumPy and SciPy installed, plus Matplotlib for the figure, run

~~~powershell
$env:OPENBLAS_NUM_THREADS=1
python -B scripts/phase288run.py
~~~

The driver recreates the initial data and repeats both the registered and exploratory computations. The saved pulse CSV files contain differences from equilibrium at the last grid point inside each nominal probe radius. Use scripts/phase288fit.py, scripts/phase288check.py and scripts/phase288plot.py in order to repeat the analysis without rerunning the evolutions.
