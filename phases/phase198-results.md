# Phase 198 | Does a breathing twist sustain magnetism?

**Correction in Phase 200.** Completing the square at fixed spin reverses the induced response sign in the original version. The tables below use the corrected convention.

[Plan](phase198-plan.md) · [Release test](phase198-followup.md) · [Previous fixed-size result](phase197-results.md)

**A closed shape cycle can add a dipole. Its persistence fails the radial
release test in the small-spin limit.** A pre-existing angular momentum
couples breathing to twist in the reduced equations. The amplitude is
free, and even the sign of the magnetic correction depends on how the
twist is approximated. There is no electron magnetic factor prediction.

![Core dilation after release compared with the single size oscillator](../data/phase198/release.png)

## Current and moving coordinates

Use the [161 action](phase161-equations.md), the [195 profile](phase195-results.md)
and the [197 axial kernel](phase197-results.md). Set $x=r/(\ell s)$ and
$\tau=t/\ell$. Write the azimuthal shift as
$\theta=\phi(\tau)+U(x)^T a(\tau)$ with a common angle $\phi$ and
relative angles $a$. A dot denotes a time derivative at fixed material
label $x$. Define $R=xU'$.

The transported winding has radial velocity $r\dot s/(\ell s)$ and
angular velocity $(\dot\phi+U^T\dot a)/\ell$. The radial part gives no
dipole. At fixed spatial position the sigma field instead sees
$\dot\phi+U^T\dot a-R^Ta\dot s/s$. The advective part cancels in the
material derivative of the charge labels. Using that term in both
velocities would miscalculate the coupling.

Divide the Lagrangian by $2\alpha/3$ and the dipole by $Q\ell/3$.
For $Y=(1,U^T)^T$ and fractional radial charge $dq$ define

$$
K=\int YY^T x^2\sin^2F\,dx,\quad
L=\iint Y(x)Y(y)^T\frac{\min(x,y)^2}{3\max(x,y)}dq(x)dq(y),
\quad m=\int x^2Y\,dq .
$$

Also $b=\int R x^2\sin^2 F\,dx$ and $P=\int RR^T\sin^2 F\,dx$.
The instantaneous rotational inertia is $A=s^3K+sL$. Write
$I=A_{00}$, $k=A_{a0}/I$, $l=s^2 b/I$. The common angle is cyclic,
so at fixed reduced momentum $J$,

$$
\dot\phi=J/I-k^T\dot a+l^Ta\dot s,\qquad
\mathcal M=s^2(m_0\dot\phi+m_a^T\dot a).
$$

This retains the leading magnetostatic inertia and omits retardation.
The radial electric energy is included in the scale potential.

## The cycle test

Subtract the instantaneous rigid contribution $s^2m_0J/I$. Integrate
the remaining term proportional to $\dot a$ by parts over one closed
shape loop. The common angle need not close. The result is

$$
\int\Delta\mathcal M\,d\tau=\oint F_c(s)^T a\,ds,\quad
F_c=s^2m_0(k'+l)-2s(m_a-m_0k),
$$

where the prime on $k$ means differentiation in $s$. Thus an ellipse
$s=s_0+\epsilon\cos t$, $a=\eta\sin t$ yields
$-\pi\epsilon\eta F_c(s_0)$ to leading order for a single twist.
The integral is independent of the traversal rate. A mean moment
requires division by the physical cycle duration in the chosen units.

For $U=1/(1+x^2)$, $\epsilon=0.01$, $\eta=0.02$ the
[direct integral](../data/phase198/cycles.csv) is $8.51606\times10^{-5}$
against $8.51609\times10^{-5}$ predicted. Reversing the path reverses
the sign. In-phase motion and fixed size give zero to rounding.
The imposed contribution agrees at $J=0$ and $0.01$ with momentum
residual below $10^{-15}$. The [196 signed control](phase196-results.md)
gives $4.02155\times10^{-5}$ despite zero rigid moment. Its charge
weight is imposed and its original profile is only rescaled.

## Can the equations choose the lag?

Eliminate $\phi$ by subtracting $J\dot\phi$ from the Lagrangian.
The velocity-linear terms are $J(k^T\dot a-l^Ta\dot s)$, equivalent
up to a total derivative to $-J f^Ta\dot s$ with $f=k'+l$.
At the zero-spin scale minimum $s_0=\sqrt{I_C/I_2}$ write $r=s-s_0$.
Evaluate $D=A_{aa}-Ikk^T$, $B=3Hs_0/2$, $C=3I_C/(2s_0^3)$ there.
To first order in spin and linear order in displacements,

$$
B\ddot r+Cr=J f^T\dot a,\qquad
D\ddot a+s_0Pa=-J f\dot r .
$$

The coupling exchanges energy and cancels from the time derivative of
the quadratic energy. At zero spin breathing alone cannot start a twist.
For nonzero small spin the particular solution for $r=\epsilon\cos w\tau$
has $a=J\epsilon z\sin w\tau$ with
$w=\sqrt{C/B}$ and $z=w(s_0P-w^2D)^{-1}f$ away from degeneracy.
This is a quarter-period offset. Free twist modes can be superposed.
The conservative equations select neither a unique orbit nor an amplitude.

In the [free integration](../data/phase198/evolution.csv), initially
untwisted data at $J=0.001$ give a 100-period area contribution divided
by $\epsilon^2$ of +0.002535. Spin reversal reverses the sign. Preparing
the coupled radial mode gives +0.002515. Open time segments omit the
endpoint derivative. Energy drift stays below $2\times10^{-10}$.
These runs solve the displayed linear system, including reciprocal
coupling, without the order-$J^2$ centrifugal equilibrium corrections.

The [mean cycle contribution](../data/phase198/modes.csv) divided by
$J\epsilon^2$ is $-wF_c^Tz/2$. Trial functions are
$1/(1+(x/d)^2)$ with widths $d$ in powers of two centred on one.

| Allowed widths | Original source | Signed control |
|---|---:|---:|
| 0.5 alone | −1.983 | −0.638 |
| 1 alone | +2.515 | +0.414 |
| 2 alone | +0.879 | +0.070 |
| Three | −1.802 | −0.449 |
| Five | +0.014 | −0.214 |
| Seven | +0.476 | −0.139 |
| Nine | +0.715 | −0.097 |

The primary trial passes the 0.1% grid test. The choice of allowed
twists changes the sign. These numbers cannot be used as a converged
response or added directly to the electron g factor. They exclude the
separate modulation of the rigid moment by size.

## Release into the open radial field

The scale-only oscillator predicts $w=1.78445$ and period 3.52108.
The [168 radial calculation](phase168-results.md) found a damped pole
near $1.39444-0.81581i$. Test the specific initial dilation in the
linear radial equation used there. Release $\psi=-x^2F'(x)$ from rest.
Project onto that initial shape over $0<x\le2$ with the radial wave
inner product and normalize the initial projection to one.

| Trial period | Peak absolute projection |
|---|---:|
| 1 | 100% |
| 2 | 8.754% |
| 3 | 0.7024% |
| 4 | 0.03493% |
| 5 | 0.001546% |

[Peak data](../data/phase198/release.csv) · [Time series](../data/phase198/trace.csv)

The initial taper begins five units inside the wall, beyond the entire
stencil domain of dependence of the core. Moving the wall from 56 to 64
gives identical fine-grid peaks. Halving spacing from 0.01 to 0.005
changes the last peak by less than 0.5%. This is an amplitude projection,
not energy loss or a particle decay rate. It tests the leading zero-spin
breathing input. [176](phase176-results.md) independently found no
localized positive-frequency linear axial mode on this background.

## Decision

A freely released small dilation loses its core overlap too quickly to
supply the repeating motion assumed by the trial oscillator. A sustained
classical mechanism would need an independently demonstrated localized
branch. Finite spin, nonlinear solutions and quantum stationary currents
are outside this test. The electric hydrogen discrepancy also remains.

The next distinct question is whether a stationary quantum state has a
nonzero correlation between size velocity and twist even when its mean
size is constant. The classical release result alone cannot decide that.
Any calculation must check sensitivity to the open spectrum before
assigning physical significance to a finite set of oscillators.

## Reproduce

Run from the repository root with NumPy, SciPy and Matplotlib.

~~~text
python -B scripts/phase198.py data/phase198
python -B scripts/phase198_free.py data/phase198
python -B scripts/phase198_release.py data/phase198
python -B scripts/phase198_plot.py data/phase198
~~~

A clean Git archive reproduced all five tables after line-ending
normalization and the figure byte for byte.
