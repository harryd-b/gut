# Phase 181 | Can every outgoing wave vanish?

## A restriction on the linear model

Assume a smooth regular origin, a static horizonless metric with
the asymptotics of [169](phase169-equations.md), and the frozen
electric operator of [179](phase179-methods.md) at fixed finite j.
Use the optical coordinate s and time at infinity. For real k > 0,
with $C=BK$ and the curved symmetric potential W, the equations are

$$
X_s=M-CX,\qquad M_s=(W-k^2 I)X+C^t M.
$$

The exterior has $s=x+O(\log x)$, $F=O(x^{-2})$,
$F_x=O(x^{-3})$, $B\to1$. In particular $W=O(x^{-2})$
and $C=O(x^{-6})$ from $q_F=O(F^2)$ and $H=x\sin F$.
Both coefficients are integrable in s outside a finite radius.
Using optical radius is important because the gravitational phase
would give a long-range term in areal radius.

The free first-order evolution T is a direct sum of harmonic
oscillators with blocks $\cos ks,\sin(ks)/k,-k\sin ks,\cos ks$.
For fixed k > 0 both T and its inverse are bounded. Write
$(X,M)^t=T Z$ in block notation. Then

$$
Z_s=T^{-1}\begin{pmatrix}-C&0\\W&C^t\end{pmatrix}T Z.
$$

The transformed coefficient is integrable. The integral equation and
Gronwall bound imply a bounded fundamental matrix with a finite limit
since its derivative is integrable. Its determinant stays one when
initialized at identity by the zero trace. The limiting map is
therefore invertible. Every nonzero solution has at least one nonzero
asymptotic wave coefficient. There is no decaying remainder solution
with all coefficients zero.

For real k the conserved current $\mathrm{Im}(X^\dagger M)$ vanishes
at the regular center. At infinity it equals
$k(\|a_{\rm out}\|^2-\|a_{\rm in}\|^2)$.
For an isolated mode $a_{\rm in}=0$. Outgoing powers of independent
waves add with positive signs, so all outgoing coefficients must
vanish. Invertibility then forces the entire perturbation to vanish.
Standing waves sustained by incident radiation evade the isolation
condition and have infinite spatial norm. Thus **no localized,
freely oscillating real-frequency mode** is selected by exact
cancellation in this sector, at any of the regular couplings considered.

This does not exclude a zero-frequency symmetry mode, a static
charged background, a zero in one channel of a damped resonance,
or a protected sector in a different model. A gap in some channels
would require a new asymptotic argument. Neither nonlinear stability
nor dynamical gravity was tested.

## Numerical comparison

The [continuation](../scripts/phase181.py) follows a complex zero
from Phase 180 in both directions. Use 41 couplings from 0.290 through
0.310. Propagate regular columns to the join and outgoing columns
from a complex ray to a real extraction surface and then inward.
Use the fourth-order Magnus scheme of 179. The smallest singular
vector of the column-scaled matching matrix yields the outgoing
combination. Vary origin, join, extraction radius, ray and resolution.

| Run | Origin | Join | Extraction | Angle | Ray length | Steps per real segment |
|---|---:|---:|---:|---:|---:|---:|
| [Coarse](../data/phase181/coarse.csv) | .008 | .86 | 6 | .82 | 6 | 1024 |
| [Fine](../data/phase181/fine.csv) | .004 | .79 | 8 | .97 | 7 | 2048 |

At the extraction surface rotate to the two asymptotic sigma components
and the Maxwell wave. For $k=\omega-i\gamma$ define
$F_i=\mathrm{Re}(ik X_i M_i^*)$. The common momentum scale cancels
in the fractions. By [180 energy balance](phase180-methods.md)
$P_i/E=2\gamma F_i/\sum_j F_j$, with E inside that same radius.
This uses the complex quadrature energy convention. Only the split
is independently inferred from the outgoing field here. The total
is fixed by the pole width. Varying the extraction radius checks
the finite-distance approximation. The reported quantities are
rates per unit stored energy, not powers at unit energy inside
radius 2 as in the earlier profile comparison.

Across the grids relative discrepancies are below 1.5e-7 in damping,
0.057% in combined sigma loss and 0.005% in Maxwell loss.
[Local refinement](../scripts/phase181_refine.py) minimizes combined
sigma loss, total loss and negative cycle count separately in the
bracketing grid intervals. These are local searches on one branch.
The [coarse](../data/phase181/extrema_coarse.csv) and
[fine](../data/phase181/extrema_fine.csv) fitted coupling locations
differ by less than 3e-8. This is numerical repeatability only.

The [adaptive check](../scripts/phase181_reference.py) reconstructs
fields independently with the Phase 180 integrator at both minima
and the original coupling. In the projection only, compare the
reference potentials $(B/x)^2(56/N+b)$ and $(B/x)^2 56/N$.
The actual curved mode equations remain the same. The [results](../data/phase181/references.csv)
give boundary versus integrated projection errors below 1e-8.

## Reproduction

Use NumPy, SciPy and Matplotlib at the repository root.

~~~powershell
$env:OPENBLAS_NUM_THREADS='1'
$env:OMP_NUM_THREADS='1'
python -B scripts/phase181.py data/phase181 coarse
python -B scripts/phase181.py data/phase181 fine
python -B scripts/phase181_refine.py data/phase181 coarse
python -B scripts/phase181_refine.py data/phase181 fine
python -B scripts/phase181_reference.py data/phase181
python -B scripts/phase181_plot.py data/phase181
~~~

The four scan and extrema CSVs reproduced byte for byte in a
detached checkout of eb7ea93. The adaptive projection and plot
were added separately. See [results](phase181-results.md).
