# Phase 179 | Complexity, elapsed time and trapping

In flat space the more angularly structured electric modes decay
faster. In the [fixed curved background test](phase179-plan.md),
the tracked order-eight mode still fades sooner than the quadrupole
at every sampled gravitational coupling through 0.295. It lasts
longer at 0.2975 and 0.3000. The ordering by number of cycles changes
earlier. Angular order measures angular variation only. Other radial
patterns can have the same angular order and very different lifetimes.

![Elapsed time and cycle count](../data/phase179/clocks.png)

## What the distant clock measures

The amplitude of a pole with frequency $\omega-i\gamma$ falls by a
factor e in time $1/\gamma$ in units $\ell=|g|/(4\pi f)$. In that
interval it completes $\omega/(2\pi\gamma)$ cycles. Compare the
[quadrupole](../data/phase179/order2.csv) and
[order eight](../data/phase179/order8.csv) on each background.

| Coupling | Time, j=2 | Time, j=8 | Cycles, j=2 | Cycles, j=8 |
|---:|---:|---:|---:|---:|
| 0 | 2.72 | 0.231 | 1.38 | 0.59 |
| 0.295 | 261 | 234 | 37.4 | 155 |
| 0.300 | 259 | 1175 | 35.6 | 751 |

At 0.295 the faster oscillation fits four times as many cycles into
a shorter interval. The first sampled reversal by cycles is between
0.2875 and 0.2900. By elapsed time it is between 0.2950 and 0.2975.
The two high-coupling rows describe a very compact object. At 0.30
the [static solution](../data/phase169/branch.csv) has maximum
$2Gm/r$ about 0.874. The central clock runs at 0.229 times the
rate at infinity. A common rescaling by that factor would stretch
both flat lifetimes by 4.37 and leave both cycle counts unchanged.
It cannot explain the differential response.

## Preferential persistence

| j | First ten-cycle bracket in coupling | Cycles at 0.275 | Cycles at 0.300 |
|---:|---:|---:|---:|
| 2 | 0.2050–0.2075 | 45.2 | 35.6 |
| 3 | 0.2300–0.2325 | 48.4 | 41.3 |
| 4 | 0.2475–0.2500 | 43.6 | 62.1 |
| 5 | 0.2575–0.2600 | 35.6 | 79.5 |
| 6 | 0.2625–0.2650 | 29.4 | 94.1 |
| 7 | 0.2800–0.2825 | 6.91 | 289 |
| 8 | 0.2775–0.2800 | 8.37 | 751 |

The [crossings](../data/phase179/crossings.csv) use an operational
ten-cycle criterion. The free angular potential first develops an
extremum between 0.2675 and 0.2700. Several crossings precede this,
so that optical threshold alone cannot explain the onset. The
nonmonotonic response warrants studying the spatial profiles and
outgoing flux before attributing it to a specific barrier.

## Checks and interpretation

Two numerical resolutions at selected points agree in width to
within 0.27%. Direct real-frequency propagation gives distinct
[delay peaks](../data/phase179/real.csv) for both endpoint modes.
The [finer continuation](../data/phase179/follow.csv) from 0.20 to
0.30 agrees in complex frequency within 1e-7 at common points for
order eight. At 0.30 there are [four resolved poles](../data/phase179/nearby.csv)
near frequencies 3.649, 3.801, 4.016 and 4.171 with about 94, 131,
751 and 25 cycles respectively. This is a local search. The tracking
follows a continuous frequency and does not guarantee unchanged
internal mode character near close encounters.

The curves use the same added classical theory. The static charged
field gravitates. Holding that metric fixed during an oscillation
omits gravitational radiation and dynamical metric perturbations.
Consequently the widths are diagnostics. The test does not show that
an oscillation slows its own clock. [169](phase169-results.md) already
found ordinary electron gravity far too weak. No particle identity,
physical mass scale or modular clock mechanism follows.

A direct next comparison would measure where the four order-eight
modes store oscillation energy and where they lose flux, keeping
angular order and the static clock profile fixed. This isolates the
role of radial structure more closely than changing angular order.

[Equations, numerical method and reproduction](phase179-methods.md)
