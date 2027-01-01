# Phase 180 | Reconstruction and flux checks

Use the [179 operator](phase179-methods.md), optical radius s and
$M=X_s+CX$ with $C=BK$ in that notation. Write W for the curved
potential. For $k=\omega-i\gamma$,

$$
X_s=M-CX,\qquad M_s=(W-k^2 I)X+C^t M.
$$

The [reconstruction](../scripts/phase180.py) integrates three regular
columns from the small-radius cutoff and three outgoing columns from
a complex exterior ray. It propagates the outgoing columns inwards
on the real axis from radius 9 or 10. At the join solve for a complex
zero of the determinant of the six concatenated columns, with fixed
column rescaling, using the [179 frequencies](../data/phase179/nearby.csv)
as seeds. The smallest right singular vector gives the combination
on each side. Use the inner columns inside the join and the outer
columns outside. Recover M from the log-radius variable before
evaluating observables.

## Energy

For complex solutions sum the real and imaginary quadrature energies.
Equivalently average over starting phase up to one overall constant.
The canonical density per unit optical radius and flux are

$$
e=\tfrac12(|k|^2 X^\dagger X+M^\dagger M+X^\dagger W X),
\qquad P=\mathrm{Re}(ik M^\dagger X).
$$

The wave equation gives $\partial_t e+\partial_s P=0$.
Hence $P(R)-P(x_0)=2\gamma\int_{x_0}^R e\,ds$. The initial flux
at the small cutoff vanishes for the real leading regular boundary
condition. The plotted density per unit areal radius includes $1/B$.
The choice of canonical energy fixes the surface terms. Quadrature
energy describes a pole contribution, not an arbitrary pulse.
Outgoing damped spatial modes grow towards infinity at a fixed time.
Use finite windows throughout. Power at a larger radius at the same
time includes radiation emitted earlier.

The z component gives the electric wave flux. The paired sigma
components are rotated by the constant asymptotic angular basis to
resolve orbital seven and nine. They exchange energy with other
components in the interior, so use the distant fractions for channel
comparisons. The [summary](../data/phase180/summary.csv) gives the
fractions at 6 and 8. The largest change in Maxwell share is less
than 0.017 percentage point. Full profiles are recorded for modes
[one](../data/phase180/mode1.csv), [two](../data/phase180/mode2.csv),
[three](../data/phase180/mode3.csv) and [four](../data/phase180/mode4.csv)
in increasing frequency order.

## Projection

Let p be the orbital-seven unit vector in the asymptotic basis and h
the regular reference solution $h_{ss}=(V-k^2)h$. Use
$V=(B/x)^2(56/N+b)$, the free scalar potential on this background.
The [overlap script](../scripts/phase180_overlap.py) compares the
boundary expression $H=h p^t M-h_s p^t X$ with its integrated derivative

$$
H_s=h p^t[(W-VI)X+C^t M]+h_s p^t CX .
$$

This is bilinear at the same complex frequency. Normalize h to unit
maximum magnitude through radius 2. Compute the ratio
$|H(R)|/(|H(x_0)|+\int_{x_0}^R |H_s|ds)$ using the accumulated
complex integral in the numerator. The [two grids](../data/phase180/cancellation.csv)
give the same ratios to the quoted precision. Maximum disagreement
between the complex integral and endpoint formula relative to peak
magnitude is below 1e-8 on the fine grid. Because the reference and
its normalization vary with frequency, a ratio of net overlaps alone
does not convert into a ratio of physical powers.

## Reproduction

The two calculations change the static solver tolerance, inner radius
0.008 to 0.004, join 0.86 to 0.79, exterior angle 0.82 to 0.96 radians,
ray length 6 to 7 and energy spacing 0.001 to 0.0005. The fine-grid
relative join mismatch stays below 1e-12 and maximum flux residual
scaled by power at 2 below 1e-8. The [plot](../scripts/phase180_plot.py)
uses the saved fine profiles, sampled every eighth point.

Run from the repository root with NumPy, SciPy and Matplotlib.

~~~powershell
$env:OPENBLAS_NUM_THREADS='1'
$env:OMP_NUM_THREADS='1'
python -B scripts/phase180.py data/phase180
python -B scripts/phase180_overlap.py data/phase180
python -B scripts/phase180_plot.py data/phase180
~~~

All ten CSV files reproduced byte for byte from a detached checkout
of f346373. See [results](phase180-results.md).
