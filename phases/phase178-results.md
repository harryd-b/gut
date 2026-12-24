# Phase 178 | Higher electric multipoles damp faster

The [registered](phase178-plan.md) trend fails at the first step
from quadrupole to octupole and continues in the opposite direction
through order eight. The model selects a sequence of frequencies.
Increasing angular order alone does not provide progressively better
trapping along this branch.

![Amplitude per cycle and at fixed time](../data/phase178/persistence.png)

## The same charged sphere and clock

Use $k=\omega-i\gamma$ in units $1/\ell$, with $\ell=|g|/(4\pi f)$.
For a single pole the amplitude envelope is $\exp(-\gamma t/\ell)$.
The cycles per amplitude e-fold are $N=\omega/(2\pi\gamma)$ and
the amplitude remaining after one period is $\exp(-1/N)$.

| Order | Frequency | Decay rate | N | Amplitude after one cycle |
|---:|---:|---:|---:|---:|
| 2 | 3.17715 | 0.36736 | 1.376 | 48.4% |
| 3 | 5.49567 | 0.79369 | 1.102 | 40.4% |
| 4 | 7.69206 | 1.34695 | 0.909 | 33.3% |
| 5 | 9.82427 | 1.99842 | 0.782 | 27.9% |
| 6 | 11.91466 | 2.72354 | 0.696 | 23.8% |
| 7 | 13.97453 | 3.50548 | 0.634 | 20.7% |
| 8 | 16.01060 | 4.33268 | 0.588 | 18.3% |

Frequency grows by a factor of 5.04 from the first to last row,
while the decay rate grows by 11.79. A common rescaling of time
leaves N unchanged. The frequencies are not integer multiples of
the quadrupole frequency. No identification with particle masses
or an absolute lifetime follows.

## Why the centrifugal argument is insufficient

At fixed frequency increasing the angular term raises the free
Maxwell barrier. But the mode frequency changes too. The radius
where $j(j+1)/x^2=\omega^2$ moves from 0.771 at order two to
0.530 at order eight. This single free-channel estimate illustrates
the competition. The three coupled fields determine the actual poles.

As a spatial diagnostic take the integral of $|u|^2+|v|^2+|z|^2$
from 0.005 to 0.6 divided by the same integral out to 1.2, using
the regular solution selected by the outgoing condition. It falls
from 38.86% to 0.107%. The [track table](../data/phase178/track.csv)
records the ratio as core. Damped outgoing modes grow spatially on
the real axis, with stronger growth for larger damping. This ratio
is sensitive to the window and that growth. It is neither a stored
energy fraction nor independent proof of the cause of leakage.

## Numerical tests

- The [real scan](../scripts/phase178.py) uses the [177 operator](phase177-derivation.md)
  with orbital orders j minus one, j plus one and j. At radius 8,
  spacing 0.01 in frequency from 1 through 4j, each order gives one
  delay peak of prominence at least 0.05. The [summary](../data/phase178/scan.csv)
  gives maximum flux residual below 7.3e-6. At order eight the delay
  peak is at 16.18, distinct from the real part of the pole.
- The [continuation](../scripts/phase178_track.py) follows the
  quadrupole with steps of 0.25 in j. Intermediate values are
  computational interpolations. The outgoing solution for order l
  uses $\sqrt{\pi kx/2}\exp(i\pi(l+1)/2)H^{(1)}_{l+1/2}(kx)$.
  The Wronskian determinant is divided by the product of
  $2^{l+1}\Gamma(l+3/2)(i/k)^l/\sqrt\pi$ over channels.
  The root varies smoothly in this test. The continuation does
  not exclude other branches.
- At each integer order change the origin cutoff from 0.01 to
  0.005, matching radius from 0.92 to 1.15, ray angle from 0.95
  to 1.10 radians and length from 16/j to 22/j. Radial step targets
  change from 0.023/j to 0.012/j. All complex shifts are below
  4.3e-6. Circles of radius 0.12 around the refined roots give
  one phase turn each with 32 samples. Both grids share the same
  equations and integrator.
- The [band search](../scripts/phase178_band.py) tests
  $1\le\omega\le4j$ and $0\le\gamma\le\omega/(18\pi)$,
  covering nine or more cycles and hence the ten-cycle target.
  It uses an exterior ray of length 10 and angle 0.84, with two
  radial grids and 24j or 48j samples along each long edge.
  All [14 winding counts](../data/phase178/band.csv) were zero.
  The largest sampled phase increment was below 0.401 radians.
  Finite sampling cannot certify absence of all zeros. Frequencies
  below one, higher orders and other parity sectors remain open.

## Implication and next test

The flat electric branch supplies damped modes. The strong trapping
seen for the [169 radial branch](phase169-results.md) involved a
changed background wave potential. A useful comparison is to track
the same quadrupole as compactness changes, measuring N against the
flat value. A frozen curved background would be a diagnostic only.
A physical width also requires metric perturbations and gravitational
radiation in this sector. The earlier electron gravity limitation
still applies.

## Reproduction

From the repository root with NumPy 2, SciPy and Matplotlib run

~~~powershell
$env:OPENBLAS_NUM_THREADS='1'
$env:OMP_NUM_THREADS='1'
python -B scripts/phase178.py data/phase178
python -B scripts/phase178_track.py data/phase178
python -B scripts/phase178_band.py data/phase178
python -B scripts/phase178_plot.py data/phase178
~~~

All three CSVs reproduced byte for byte in a detached checkout of
2620c04. The [plot](../scripts/phase178_plot.py) uses the integer
rows of the continuation table. This is a conditional classical
calculation in the added sigma-Maxwell model.
