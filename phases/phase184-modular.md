# Phase 184 | One shared modular evolution, partial observations

Use the [171 Gaussian radial ground state](phase171-derivation.md).
This test drops the local lapse assumption of [183](phase183-results.md).
The observables are smeared canonical pairs supported near radii
0.4, 1.0 and 1.6. Each normalized profile is proportional to
$\max(1-((x-x_i)/w)^2,0)^5$ for half-width 0.2 or 0.15.
Distinct supports give orthogonal profiles and independent canonical
commutators. These are finite probe algebras, not full spatial regions.

## Exact generator on each chosen algebra

For normalized columns F and physical stiffness D, compress
$X=F^tD^{-1/2}F/2$ and $Y=F^tD^{1/2}F/2$. Write $X=LL^t$,
$L^t Y L=U\,\mathrm{diag}(\nu^2)U^t$, $S=LU$ and
$\epsilon=\log[(\nu+1/2)/(\nu-1/2)]$. With the sign convention
of 183 the modular generator acting on the vector of Q and P is

$$
G=\begin{pmatrix}
0 & S\,\mathrm{diag}(\epsilon/\nu)S^t\\
-S^{-t}\mathrm{diag}(\epsilon\nu)S^{-1} & 0
\end{pmatrix}.
$$

Keep every mode of the selected algebra. The exponential preserves
both the symplectic form and the state covariance. Hence the state
is stationary while relative observables evolve. This follows
from the definition of modular evolution and does not by itself
imply stationary sources in the physical wave equations.

Give the inner momentum a unit shift and inspect the outer Q.
The initial response slope is the outer-inner entry of the
upper right block. For spacing 0.005, wall 18 and width 0.2,

| State | Two-probe clock | Three-probe clock | Relative generator mismatch |
|---|---:|---:|---:|
| Vacuum | -0.003624 | +0.0000271 | 3.15% |
| Charged | -0.006729 | -0.000405 | 6.12% |

The last column restricts the triple generator to the pair and
optimally rescales its time parameter to fit the pair generator.
Use the Frobenius norm after converting the two momenta by the
same factor $\sqrt{X_{11}/Y_{11}}$. The percentage depends on
that norm. Exact proportionality would give zero in any norm.
The charged residual stays between 6.11% and 6.14% on all six
width-0.2 grids and is about 4.72% for width 0.15 on the fine
large box. Probe choice matters. Both states exhibit mixing.
See [measurements](../data/phase184/modular.csv).

## Keeping one generator and hiding the middle probe

Reorder the triple generator into retained pair x and hidden
middle y, with $\dot x=Ax+By$, $\dot y=Cx+Dy$ in modular time s.
Eliminating y gives the exact identity

$$
\dot x(s)=Ax(s)+B e^{Ds}y(0)
+\int_0^s B e^{D(s-u)} C x(u)\,du .
$$

The initial shift has $y(0)=0$. For the charged state the outer
Q shift at s = 0.4 is -0.0002403. Deleting the hidden direction
and keeping A alone gives +0.0000818. Computing a new two-probe
modular generator gives -0.0011401. These are three operations with
different predictions. At this instant the outer velocity from
$Ax$ on the full trajectory is +0.000600 and the history term is
-0.001382. Direct quadrature of the history on the full solution
reconstructs the derivative at three times in both states with
maximum absolute error below 5e-11. The [memory check](../data/phase184/memory.csv)
tests the identity, not a fitted prediction from pair data.
For a general initial hidden shift the explicit initial term matters.

## A physical time test

The actual impulse response is
$F_{\rm outer}^t D^{-1/2}\sin(t\sqrt D)F_{\rm inner}$.
Its initial slope vanishes by disjoint support. In the continuum
the wave equation has a light travel delay of at least 0.8 for
width 0.2. The charged response on the fine large grid is below
2e-16 in magnitude at physical time 0.4 and 0.05098 at time 1.2.
The [curves](../data/phase184/curves.csv) share a numerical parameter
column only. Physical time and modular time have no assumed
calibration. A nonzero modular slope cannot be converted by a
constant rate to a response that vanishes throughout an initial
interval. This is a failure of a direct identification with the
physical impulse experiment. It implies no controllable superluminal
signal. A modular transformation need not be implementable as free
physical evolution.

The discrete triple spacings in the charged example are 2.5434,
2.0318 and 1.4180 in modular units. They change with probe selection.
The calculation establishes a collective evolution for a specified
state and observable algebra. It has no rule privileging the triple
over a larger system and no conversion to rest mass. The explicit
memory term suggests a test of which correlations a partial observer
must retain. [Script](../scripts/phase184_modular.py).
