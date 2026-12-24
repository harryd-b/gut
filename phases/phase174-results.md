# Phase 174 | A surviving scattering effect

The four-wave part of the Phase 173 inverse-cube logarithm survives
on shell. Two different vacuum modes can scatter into a third mode
and a photon through the original winding coupling. The probability
for that process independently fixes the absorptive part of forward
elastic scattering. This establishes a physical consequence within
the model. It does not identify a new particle or a decay clock.

[Plan](phase174-plan.md) · [Derivation](phase174-derivation.md) ·
[Code](../scripts/phase174.py) · [Representative channels](../data/phase174/channels.csv)

## Why check more than one angle?

For elastic scattering of modes 1 and 2 the following entries multiply
$c^2 s^3/(384\pi^2)$, where $c=g/(2\pi^2 f^3)$ and s is squared
centre-of-mass energy. Each channel has its own logarithm. Their sum
in the last column gives the coefficient of a common log of squared
scale, before cancellation by running local terms.

| cos of elastic angle | s channel | t channel | u channel | Sum |
|---:|---:|---:|---:|---:|
| 1 | 1 | 0 | -1 | 0 |
| 0.6 | 0.6 | 0 | -0.768 | -0.168 |
| 0 | 0 | 0 | -0.375 | -0.375 |
| -1 | -1 | 0 | 0 | -1 |

Forward scattering has a positive imaginary part from the open
s channel despite the zero sum. At a right angle the crossed term
alone supplies a nonzero sum. With four identical modes all three
contributions vanish. These statements refer only to the selected
order in the winding coupling.

The production cross section for $1+2\to3+\gamma$ scales as the
fourth power of centre-of-mass energy and peaks perpendicular to
the beam in the leading approximation. Its normalized angular shape
is independent of g and f. Its absolute scale depends on both.
Extrapolation beyond the low-energy regime is unjustified.

## Verification

From the repository root run

~~~powershell
python -B scripts/phase174.py data/phase174
~~~

The script evaluates the continued seven-component curvature trace,
then integrates determinants for two transverse photon polarizations
using six Gauss nodes and twelve azimuths. It checks the Ward identity
and compares the physical cut and its analytic crossings with the
trace at 15 kinematic points and all 81 assignments of internal labels.
The largest stripped channel discrepancy divided by $s^3$ was
$8.9\times10^{-16}$. The cut is integrated in the physical s channel.
The crossed terms use the same angular polynomial by permutation.
A detached checkout of 3587a4e reproduced the CSV byte for byte.

## What remains open

Only the four-field portion was tested. The full static coefficient
5.124814 also contains higher-field contributions. It cannot be
inserted as a coupling in this scattering formula. Neither the finite
matching constants nor a change in the lifetime of a charged winding
follow from this test.

The next question is whether the charged background's oscillation
couples to a radiative channel with the same conserved quantum
numbers. Classify outgoing multipoles and calculate the on-shell
overlap before estimating any width. A vacuum two-wave collision
alone cannot establish spontaneous decay of a single resonance.
