# Phase 294 | Can rotation sustain the wave?

[Plan](phase294-plan.md) · [Rotation](../data/phase294/rotation.csv) · [Profiles](../data/phase294/profiles.csv) · [Reciprocal response](../data/phase294/response.csv) · [Standing waves](../data/phase294/pairs.csv) · [Clock intervals](../data/phase294/cycles.csv)

**Result.** The rotating winding drags the local frame. The stationary axisymmetric response has no sustained azimuthal torque. Equal counter-rotating waves cancel angular momentum exactly but radiate energy. Even after optimising one fixed phase over the interval from first to last light-ring clock return, every tested live pair loses energy. Neither mechanism selects a unique massless share.

![Rotational response and standing-wave tests](../data/phase294/rotation.png)

## A. Slow rotation from the existing action

Use the [Phase 282 model](phase282-results.md) with $4\pi f=1$, $G=4\pi\kappa$ in massive-pole units. Replace the azimuth in the hedgehog by $\phi-\Omega t$ and in the metric by $d\phi-\omega(r)dt$. This is a collective rotation of the winding. Its degree current has $J^\phi=\Omega J^t$. The metric shift is the axial dipole. Keep first order in rates in the equations and use the quadratic action to obtain it. Scalar deformations enter at higher order. This stationary response near zero rotation cannot establish a global, finite-rate, nonradiating solution for massless winding fields.

Write $g=\Omega-\omega$, $b=AN$, $c_i=(\sqrt{s},\sqrt{1-s})$, $P_i=(q,q+h)$, $\mu_i=(0,1)$, and vector covariant components $A^i_\phi=-a_i(r)\sin^2\theta/(4\pi)$. A prime denotes radial derivative. Up to boundary terms the rotational Lagrangian multiplied by $12\pi$ is

$$\int dr\left[\frac{r^4\omega'^2}{4\kappa A}+\frac{r^2\sin^2F}{b}g^2+
\sum_i\left(2c_i a_i[q'g+P_i g']-b a_i'^2-A(2/r^2+\mu_i^2)a_i^2\right)\right].$$

The shift gradient comes from the extrinsic curvature term. The winding kinetic energy depends on rotation relative to local frames. The electric cross term before integration by parts is $2c_i P_i\omega a_i'$. In the massive sector the temporal mass cross term $2c_i h'\omega a_i$ cancels the derivative of h from that integration. The remaining current term combines with the source $2c_i\Omega q'a_i$. Leaving out the shift-gradient coupling would break the dipole response.

## B. Coupled stationary solution

Let G denote the shift stiffness matrix here, S the winding inertia form, K the positive vector forms and $g^TCa$ the sum of vector cross forms before the factor two. Stationarity gives

$$G\omega=Sg+Ca+6\pi j,\qquad Ka=C^Tg,$$

where j is an optional applied angular momentum density. Solve together by piecewise linear finite elements with midpoint integration on logarithmic radii. Use regular shift and $a_i\propto r^2$ at the inner cutoff 0.0001, and leading exterior falloffs $r^{-3},r^{-1},e^{-r}$ for the shift, Maxwell and massive dipoles. The boundary estimate is $J_\infty=R^3\omega(R)/(2G_{\rm Newton})$. The integrated collective momentum is $J_c=\mathbf1^T(Sg+Ca)/(6\pi)$.

At $s=0.2375,\kappa=0.19$, with 8000 intervals to 80 and no applied wave, the derivatives at zero rotation are

| Quantity | Response per unit core rate |
|---|---:|
| Central frame rate | 0.42431 |
| Frame rate at stable ring | 0.34383 |
| Winding contribution to inertia | 0.007516 |
| Maxwell contribution | 0.002126 |
| Massive vector contribution | 0.005905 |
| Total inertia | 0.015547 |
| Inertia with shift suppressed | 0.021951 |

The shift reduces the effective inertia by 29.17% relative to the constrained zero-shift control. Doubling 4000 to 8000 intervals changes inertia by less than 0.00004%. Moving the outer radius from 40 to 80 changes it by about 0.0041%. The discrete boundary and integrated momenta agree within $2.4\times10^{-12}$ relatively. This internal check does not bound exterior truncation error.

## C. Reciprocal frame response and the reservoir

Use the time-averaged angular momentum density of the [Phase 293](phase293-results.md) travelling probe, proportional to $|\psi|^2/b$ per radial distance inside 1.5, normalised to unit integral. Retain its stationary axial dipole projection only. The interaction in the Lagrangian is $-\int\omega j\,dr$. Define $\chi=\int j(\partial\omega/\partial\Omega)\,dr$. The conservative shift of a travelling mode in this projection is approximately $m\chi\Omega$ to first order. This estimate uses the interior profile, without solving for the full rotating outgoing pole.

| Degree | Frame overlap χ | Induced core momentum per applied momentum at fixed Ω | Net boundary change |
|---:|---:|---:|---:|
| 16 | 0.29538 | −0.29538 | 0.70462 |
| 32 | 0.33004 | −0.33004 | 0.66996 |
| 48 | 0.33564 | −0.33564 | 0.66436 |
| 64 | 0.33790 | −0.33790 | 0.66210 |

Eliminating the dipoles yields $H=S+CK^{-1}C^T$ and $(G+H)\omega=H\mathbf1\Omega+6\pi j$. Symmetry gives $\partial J_c/\partial J_{\rm wave}|_\Omega=-\chi$ for a fixed source shape. The two calculations agree within $1.4\times10^{-15}$. With fixed collective angular momentum instead, $\delta\Omega=\chi\delta J_{\rm wave}/I$. These are static susceptibilities. They do not measure a transfer per revolution. Holding the rotation rate fixed is a different boundary condition from isolating the core.

The stationary metric has no dependence on time or azimuth. Its conservative interaction shifts frequencies but cannot supply steady work or torque. If another interaction did supply torque T from the rotor, then to leading order $\dot J_c=-T$ and $\dot E_c=-\Omega T$ for $E_c=J_c^2/(2I)$. Maintaining a single radiating harmonic by that channel alone would require $T=F_J$ and $\Omega T=F_E$, with $F_E/F_J=\omega_{\rm wave}/m$ for monochromatic outgoing radiation. The static degree-64 pattern rate is about 0.7444. Extrapolating the small-rate solve to synchronism is unjustified. Even synchronism would deplete a finite rotor if flux persisted.

## D. Coherent opposite directions

Use the nonrotating live spherical histories separately from the stationary rotating calculation. Opposite m directions are degenerate here. With complex travelling solution u and canonical momentum p, form the real standing data $\sqrt2\,\mathrm{Re}[e^{i\theta}(u,p)]$ multiplying one real angular harmonic. Its azimuthal orientation is immaterial. The net angular momentum and its flux vanish identically because both radial quadratures are real in the same angular basis. The pairJ column records this identity. Columns prefixed travelling_ are reference diagnostics of the complex solution.

For each quadratic budget term Q replace squared magnitudes by complex squares and conjugated products by unconjugated products to obtain the interference coefficient C. Then $Q_\theta=Q+\mathrm{Re}(e^{2i\theta}C)$. The extrema of a change divided by initial energy are two generalised eigenvalues of real two-by-two forms. This covers all standing phases without retuning during the interval. Integrate the interference work and flux independently using the Phase 293 midpoint updates. Maximum interference budget residual is $7.2\times10^{-13}$ in initial travelling energy units.

## E. Can standing waves avoid leakage?

Run 54 wave histories including two static controls, 32 baseline perturbations and 20 refinements. Each degree has the same 16 live baseline histories as Phase 293. Compare initial and final energies at time 100, then compare the first and last upward crossings of the equilibrium lapse near the stable light ring. Locate a crossing within each 0.05 metric sample step and use the nearest wave timestep. Returning one clock does not ensure return of the entire metric or carrier phase.

| Baseline outcome | Degree 32 | Degree 64 |
|---|---:|---:|
| Runs gaining by time 100 for any phase | 0 / 16 | 7 / 16 |
| Runs gaining by time 100 for every phase | 0 / 16 | 7 / 16 |
| One phase gains in both halves | 0 / 16 | 2 / 16 |
| Individual clock intervals allowing gain | 0 / 127 | 67 / 127 |
| First-to-last clock spans allowing gain | 0 / 16 | 0 / 16 |
| Smallest loss across those spans | 1.907% | 1.285 ppm |

The best degree-64 endpoint gain is 20.26 ppm. Net outward energy through the cut by time 100 is at least 2.054 ppm across those live phases. Opposite rotation cancels angular momentum without cancelling outgoing energy.

**Resolution caveat.** In six degree-64 full-field histories, the count of favourable single intervals out of 87 changes from 61 to 74 to 68 at steps 0.005, 0.0025 and 0.00125. The carrier accumulates thousands of radians and interference depends on endpoint phase. These counts are not converged. The largest single-interval gain in that subset changes from 0.486 to 0.461 ppm. Across all live controls, including finer spherical histories and combined spatial, temporal and exterior changes, even the most favourable first-to-last comparison loses at least 1.27 ppm. This is finite-window evidence only.

## F. Implications for the coupling

At fixed gravity 0.19 all six shares from 0.236 through 0.260 tested here give regular slow-rotation responses. At share 0.2375 changing gravity from 0.1898 to 0.1902 changes inertia from 0.015530 to 0.015565. Neither angular momentum balance nor the static reciprocal identity fixes the share. The standing-wave histories use only the baseline share. No measured alpha entered. The relation $\alpha_{\rm model}=s/(4\pi)$ remains an input relation.

For an isolated periodic state, integrating whole-system energy conservation over a period requires vanishing net outward energy over that period. Internal transfers cancel in the total. The present tests include reciprocal stationary frame response and prescribed live radial metrics separately. They do **not** solve time-dependent nonspherical backreaction, radiation of the rotating winding, or the full nonlinear two-way energy budget.

**Next test.** Check whether the angular winding current and vector perturbations can jointly have zero outgoing amplitude in every open channel at a real frequency. Start with the lowest allowed coupled multipole and impose regularity and current conservation before varying the share. A large lifetime alone cannot establish that condition.

## Reproduction

From the repository root with the Phase 293 dependencies installed, regenerate missing live metric histories if needed, then run

~~~powershell
if (!(Test-Path data/phase293/80_23.75_0_0_0_0.f64.gz)) { python -B scripts/phase293metrics.py }
foreach ($stage in "rotation","pair","check") {
    python -B "scripts/phase294$stage.py"
    if ($LASTEXITCODE) {throw $stage}
}
~~~

The pair stage uses optional diagnostics in the Phase 293 evolver. The check stage verifies the budget residuals and generates the figure.
