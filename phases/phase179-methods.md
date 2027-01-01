# Phase 179 | Fixed-metric electric waves

Use [169](phase169-equations.md) with $N=1-C$, $B=AN$,
$D=A^2N$, $b=d\log B/d\log x$ and optical radius $ds=dx/B$.
The metric on time and s is conformally flat with factor D.
Keep the [177](phase177-derivation.md) canonical fields $X=(u,v,z)$.
Call its flat gradient connection K and potential W, evaluated on
the curved solution using areal derivatives. In optical coordinates
the action retains unit kinetic terms. The gradient becomes
$\partial_s+BK$ and the potential becomes

$$
W_c=D W+\frac{B^2}{x^2}
\operatorname{diag}\left(b,\ b+(1/N-1)V^2,\ 0\right),\qquad V=xF_x .
$$

To see the factors, the sigma angular and electric radial energy terms
acquire D from the two-dimensional volume element. The topological
coupling is metric independent and angular polarization involves
$q_s=Bq_x$, giving the BK connection in the electric gradient.
The radial sigma change of variable contributes $x_{ss}/x=B^2b/x^2$.
The angular sigma gradient contributes $(x\sin F)_{ss}/(x\sin F)$.
In units $B^2/x^2$ this equals $b+S\cot F/N-V^2$ by the static
background equation of 169. The flat formula multiplied by D instead
has $S\cot F/N-V^2/N$, giving the second correction above. Dropping
the angular and Maxwell variables at j = 0 recovers the frozen
potential in 169, checked on every background.

Set $P=x(\partial_s+BK)X/B$. With $y=\log x$ the frequency equation is

$$
X_y=P-xKX,\quad
P_y=(x/B)^2(W_c-k^2 I)X+[(1-b)I+xK^t]P.
$$

At matching the rescaling of canonical momenta is common and nonzero,
so Wronskian zeros are unchanged. The logarithmic derivative of the
free angular potential $D j(j+1)/x^2$ is $b+\kappa V^2-2$.
Record its sampled maximum on 4001 log radii between -8 and 5.
A positive maximum indicates a region of outward increase between
decreasing regions. This is a free-channel diagnostic.

## Tests

The [solver](../scripts/phase179.py) applies fourth-order Magnus
steps with two Gauss nodes and a diagonal order (2,2) Pade exponential.
It joins a regular interior to a complex outgoing ray. At its distant
end the free multipole supplies the outgoing data, using optical
momentum and the areal radius for the angular correction. An overall
optical phase and frequency power regularize the determinant locally.
These factors have no zeros near the search points. The local columns
in the data divide the distant frequency by the central clock rate.
They are comparisons with a uniform clock prescription.

An exploratory step of 0.005 jumped to a different root for j = 6.
The archived calculation halves the step, extrapolates the clock-scaled
frequency and rejects displacements above 0.12 from its predictor.
The [checks](../scripts/phase179_check.py) change the origin cutoff
from 0.01 to 0.005, joining radius from 0.76 to 0.84, ray angle from
0.91 to 1.03 and ray length from 17 to 22 inverse predicted real
frequencies. Double the 256 inner and 128 outer steps, with a further
factor two in both runs for orders five and above. The [comparison](../data/phase179/checks.csv)
includes the flat reference, the first ten-cycle bracket endpoints
and selected curved backgrounds. Root residuals measure the final
Newton step. They do not bound model error.

The [real-axis test](../scripts/phase179_real.py) independently uses
RK4 and inward propagation from large real radius. The phase derivative
of the scattering determinant subtracts six times the optical path
for three round trips. The isolated pole expectation for the excess
peak height is $2/\gamma$, subject to smooth background and nearby
poles. Measured heights agree to within 1% on the refined windows.
The [follow-up](../scripts/phase179_follow.py) repeats the last part
of order eight with coupling step 0.00125 and locates poles seeded
by neighbouring real peaks. It is a local continuity check.

## Reproduction

Run from the repository root with NumPy, SciPy and Matplotlib.

~~~powershell
$env:OPENBLAS_NUM_THREADS='1'
$env:OMP_NUM_THREADS='1'
python -B scripts/phase179.py data/phase179 2 3 4 5 6 7 8
python -B scripts/phase179_check.py data/phase179
python -B scripts/phase179_real.py data/phase179
python -B scripts/phase179_follow.py data/phase179
python -B scripts/phase179_plot.py data/phase179
~~~

The seven order files, crossings, checks and real-axis table reproduced
byte for byte in a detached checkout of f7e9293. The follow-up and plot
were added subsequently. See the [results](phase179-results.md).
