# Phase 247 | The exchange clock and the wave clock

[Plan](phase247-plan.md) · [Calculation](../scripts/phase247.py) · [Data](../data/phase247/exchange.csv)

**The joint flow supplies a nearly complete exchange with a finite
limiting phase. It fails the causal interval and normalization tests.**
This is a result for the neutral Gaussian probes of Phases 245 and 246.
Neither the displacement nor the applied linear force is winding.

## Two operationally different experiments

With no applied force start with unit left position displacement and
zero momenta. Reflection exchanges sites and reverses the translation
tangent. In each reflection sector take the normal mode that approaches
the isolated radial mode. Define T = pi / |epsilon_plus - epsilon_minus|.
At T measure sqrt(q_R^2 + X_00 p_R^2/Y_00) for the radial probe. This
is a quadrature amplitude, not a probability or a measure of fidelity.
Separately integrate the Phase 246 steady connected energy shift over T.
This second protocol assumes the sources are already established.

Radius 0.5, even calibration, finer grid. Times use wave units c=1.

| d | Exchange time | Crossings | Right amplitude at one crossing | Held phase at exchange |
|---:|---:|---:|---:|---:|
| 4 | 52.54 | 13.13 | .11976 | 1.165897 |
| 8 | 210.10 | 26.26 | .05991 | 1.164897 |
| 16 | 840.36 | 52.52 | .02988 | 1.164645 |
| 32 | 3361.23 | 105.04 | .01496 | 1.164581 |
| 64 | 13442.18 | 210.03 | .00748 | 1.164565 |

Right amplitude at exchange exceeds .99994 for both radii on the fine
grid. At radius .75 the d=64 exchange takes 140.04 crossings. Switching
to the odd calibration rescales wave times but leaves the exchange phase
unchanged. The two integrations differ by at most .081% in exchange time
and 5e-9 fractionally in exchange phase. Shared errors can cancel in the
ratio. This interval measures a beat, not a first arrival or signal speed.

## Why the limiting phase exists

Write x,y for isolated radial variances, nu=sqrt(x y), and
epsilon=log((nu+1/2)/(nu-1/2)). From Phase 245 the position covariance
between radial probes is u=O(d^-2) with nonzero leading coefficient,
mixed parity terms are O(d^-3) and radial momentum coupling is O(d^-4).
The isolated radial and translation frequencies are distinct. Hence
the radial symplectic eigenvalues are nu +/- a to leading order,
where a=y u/(2 nu). Their frequency gap is 2 |epsilon'| a to leading
order with epsilon'=-1/(nu^2-1/4). Thus T grows as d^2 at fixed radius.

The radial static compliance is nu/(epsilon y), so its cross entry
is a times its nu derivative at fixed y to leading order. The one-rms
force has F^2=epsilon^2 y. Multiplying the cross entry by F^2 T gives

    lim phase = (pi/2) [nu + epsilon (nu^2 - 1/4)].

The separation dependence cancels because the same weak correlation
sets the rate and the inverse exchange time. Radius cancels because x
and y scale reciprocally. Doubling both forces quadruples the phase.

An additional [shape check](../data/phase247/shape.csv) evaluates this
limit for radial profiles (1-r^2)^m on the unit ball. Powers 3, 5, 7, 9
give 1.160084, 1.164560, 1.168882, 1.172001 radians respectively.
These are isolated-spectrum predictions, not additional transfer runs.

## Decision

Reject this exchange clock as an explanation of alpha. Even a
separation-independent phase is insufficient. A useful next test is
whether retaining intermediate spatial probes changes the scaling to
linear in distance at fixed resolution. Compare first arrival to
exchange, refine the spacing and keep endpoint calibration fixed.
The charged-state construction remains open.

Run python -B scripts/phase247.py with NumPy and SciPy from the root.
