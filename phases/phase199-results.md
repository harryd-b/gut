# Phase 199 | A stationary correlation between breathing and twist

**Correction in Phase 200.** Completing the square at fixed spin reverses the induced response sign in the original version. The tables below use the corrected convention.

[Plan](phase199-plan.md) · [Oscillators](../scripts/phase199.py) · [Field calculation](../scripts/phase199_field.py) · [Checks](../scripts/phase199_verify.py)

**The quadratic ground state carries a cycle current at nonzero imposed
angular momentum. Its coefficient fails the large-volume test.** The
stationary correlation needs no classical oscillation maintained by a
drive. It does require an existing spin. The calculation supplies
neither a mechanism selecting spin nor a physical electron moment.

## Stationary oscillator test

Use the [198](phase198-results.md) normalization and expand about the
original charged profile at scale one. Keep only the cycle contribution
to the dipole, with the total time derivative dropped in a stationary
state. Introduce a bookkeeping probe $b$ for that operator alone.
For mass-normalized breathing modes $y_i$ and twist modes $z_j$ the
velocity coupling is $(-Jg_{ij}+bq_{ij})z_j\dot y_i$ summed over pairs.
Here $J$ is reduced axial momentum. The matrices $g,q$ are the
mass-normalized versions of the gyroscopic and cycle coefficients
$f,F_c$ from Phase 198. No electron magnetic data enter.

Writing $D=-Jg+bq$, the quadratic Hamiltonian is

$$
H=\tfrac12|p_y-Dz|^2+\tfrac12|p_z|^2+
\tfrac12\sum_i w_i^2y_i^2+\tfrac12\sum_j \nu_j^2z_j^2 .
$$

The mechanical velocity is $p_y-Dz$. Dropping the momentum shift would
change the result. For each pair the expectation of the square term
adds $\hbar_* D_{ij}^2/(4\nu_j)$ to the ground energy. The virtual
one-quantum excitation in each oscillator subtracts that amount times
$w_i/(w_i+\nu_j)$. Thus the mixed derivative gives

$$
\mathcal C=\lim_{J\to0}\frac{\langle\Delta\mathcal M\rangle}{\hbar_* J}
=+\frac12\sum_{ij}\frac{g_{ij}q_{ij}}{w_i+\nu_j}.
$$

Here $\hbar_*=3/(2\alpha)$ follows from dividing the action by
$2\alpha/3$ in natural units. The sum of frequencies avoids the classical
near-resonant difference denominator. The sign still depends on both
couplings. The expectation vanishes at zero spin and reverses with spin.
The probe isolates the correlation. The complete Zeeman response also
requires the rigid moment, its fluctuations and consistent field dynamics.

For a single dilation, take the same twist functions as Phase 198.
[Three calculations](../data/phase199/vacuum.csv) agree within $10^{-6}$
in absolute coefficient. They use the formula above, the symplectic
ground covariance evaluated on $z_j\dot y_i$, and a central difference
of the ground energy at reduced $J=10^{-4}$ and probe steps $10^{-4}$.

| Twist functions | Cycle coefficient |
|---|---:|
| Single width 0.5 | +0.27026 |
| Single width 1 | +0.30356 |
| Single width 2 | +0.25849 |
| Three | +0.33641 |
| Five | +0.34076 |
| Seven | +0.34153 |
| Nine | +0.34176 |

**The small-displacement approximation breaks down at the project's
coupling.** The formal zero-spin RMS displacement
$\sqrt{\hbar_*/(2Bw)}=7.21$ exceeds the equilibrium scale of one.
A Gaussian would extend far into unphysical negative sizes. This is
a diagnostic of the approximation, not a predicted radius. The
[195 calculation](phase195-results.md) already found large expansion
when the positive size coordinate was retained.

## Test with independent radial and angular modes

Use the [168 radial operator](phase168-methods.md) on $0<x<R$ with
Dirichlet endpoints, mass weight $3/2$ and $\psi=x\delta F$. Use free
twist flux, stiffness $\int W(u')^2 dx$ with $W=x^2\sin^2 F$, and
the [197 inertia](phase197-results.md) $A$ including instantaneous
Maxwell response. Remove the common twist zero mode. The photon field
is not independently quantized. These boxes test dependence on the
spectrum and do not impose outgoing radiation.

For reproducibility, let $k=e^TAu/I$, $e=1$, $I=e^TAe$, $v=u-k$,
$m=\int x^2dq$ and $G(x,y)=\min(x,y)^2/(3\max(x,y))$.
A radial perturbation displaces a charge shell by
$d=-\psi/(xF')$. With $Gv$ denoting integration against $v\,dq$,
the bilinear couplings before mass normalization are

$$
If[\psi,u]=\int 2x\sin F\cos F\,\psi v\,dx+
\int d\big[(Gv)' + v(Ge)'\big]dq ,
$$

$$
F_c[\psi,u]=m f[\psi,u]-2\int xd v\,dq .
$$

These follow by varying the inertia at fixed shell labels. The sigma
volume variation contains $W(2d/x+d')v$. Integration by parts cancels
the twist advection term and leaves the first integral above. The
Maxwell kernel changes at both arguments. The dipole uses the transported
charge measure. The mesh uses $dq=q_F(xF')\,dx/x$ where $q_F$ is the
derivative of enclosed charge with respect to the profile. Total charge
is checked on every grid.

For $\psi=-x^2F'$ and $u=1/(1+x^2)$, removing leading $1/R$ errors
using radii 16 and 32 gives $f=-0.37915$ and $F_c=-0.13563$. The
independent dilation calculation gives −0.37883 and −0.13554.
See [box checks](../data/phase199/boxes.csv).

## The apparent convergence disappears

Weight each pair by $\exp[-(w_i^2+\nu_j^2)/\Lambda^2]$. All entries
below use the same spacing 0.025 and the original charge action.

| Box radius | Cutoff 1 | Cutoff 4 | Cutoff 16 |
|---|---:|---:|---:|
| 8 | +2.01 | +7.21 | +12.54 |
| 16 | +9.21 | +20.32 | +31.36 |
| 32 | +29.68 | +52.26 | +74.67 |

[Frequency sums](../data/phase199/spectrum.csv) · [Grid refinement](../data/phase199/refinement.csv)

Halving the spacing at radii 16 and 32 changes these columns by less
than 0.06%. The highest cutoff 64 fails the 1% refinement test. Both
sharp and smooth cutoffs show strong domain dependence. At radius 32
and cutoff 4, multiplying the radial mode at each vertex by the
diagnostic window $\exp[-(x/2)^4]$ changes the fine-grid result from
+52.29 to +0.201. This isolates the importance of the exterior. The
window is arbitrary and supplies no replacement prediction.

A reason to suspect the approximation is visible in the tail.
Mass-normalized twist fluctuations involve $1/(x\sin F)$, so the
factor $2x\sin F\cos F$ in the sigma coupling loses its decay in
these variables. A small Cartesian field fluctuation need not be a
small angular displacement near the vacuum. The tests show sensitivity
of this isolated term. They do not establish a divergence of the full
observable.

## Decision

Stop using the single dilation result as a magnetic estimate. The next
test is to compute the total fixed-spin current in regular Cartesian
tangent fluctuations and compare against the vacuum with the same
boundary conditions. Check whether exterior contributions cancel when
all terms of the same order are included. Even a cancellation would
leave the large size fluctuation and the [electric constraint](phase196-results.md)
to resolve.

Run from the repository root with NumPy and SciPy.

~~~text
python -B scripts/phase199.py data/phase199
python -B scripts/phase199_field.py data/phase199
python -B scripts/phase199_verify.py data/phase199
~~~

A clean Git archive reproduced all four tables after line-ending normalization.
