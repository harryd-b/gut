# Phase 176 | Axial dipole on the stationary winding

Use the [161 action](phase161-equations.md) with g positive by convention,
$x=r/\ell$, $\tau=t/\ell$, $\ell=g/(4\pi f)$, and the decreasing
stationary profile F. Keep the polar angle fixed and replace the
target azimuth by $\phi-\alpha(x,\tau)$. Write the physical transverse
vector potential as $f v(x,\tau)\sin\theta\,\hat\phi/x$.
The other two axes follow by rotation. This is the even parity,
diagonal angular momentum one sector for the pseudoscalar triplet.
Coupling orbital angular momentum to internal spin one allows orbital
0, 1, 2 here, with only 1 of even combined parity. Translation belongs
to the opposite parity sector. The magnetic dipole has the required
parity and is divergence free. A scalar electric dipole has opposite
parity. These facts close the linear system, not the nonlinear dynamics.

## Reduction and static checks

The pullback volume contains $dF\wedge d\theta\wedge(d\phi-d\alpha)$.
The spatial derivative of the twist drops out of the charge. The
dimensionless current is $q'\dot\alpha\sin\theta\,\hat\phi/(4\pi x)$,
with no linear change of charge density. Gauss's law leaves the
background Coulomb field unchanged. Set $H=x\sin F$, $u=H\alpha$,
$b=q'/H$. The sigma action for the angle is proportional to
$H^2(\dot\alpha^2-\alpha'^2)$. Integrating $\sin^2\theta$ and discarding
radial boundary terms gives the quadratic action in units
$8\pi f^2\ell^2/3$,

$$
\int d\tau\,dx\left[\frac12(\dot u^2+\dot v^2
-u'^2-v'^2-Vu^2-2v^2/x^2)+b v\dot u\right],
\quad V=H''/H.
$$

In particular the Maxwell curl gives the centrifugal term $2/x^2$.
The coefficient of the mixed term uses $g/(4\pi f\ell)=1$.
The background equation gives

$$
V=\frac{2\cos^2 F}{x^2}-F'^2-\frac{\sin(2F)q}{\pi x^4},
\qquad b=-\frac{2\sin F\,F'}{\pi x}.
$$

The velocity coupling cancels in the conserved energy expressed in
velocities. The integrated sigma gradient term is
$\int H^2 |(u/H)'|^2 dx$ with vanishing endpoint terms. Thus energy
is nonnegative. The regular static zero mode $u=H,v=0$ is normalizable
since H behaves as $x^2$ at zero and $1/x$ at infinity. It changes
orientation. A uniform slow angular velocity sources
$(-\partial_x^2+2/x^2)v=q'\dot\alpha$. The inverse kernel is
$x_<^2/(3x_>)$ by matching regular and decaying solutions. Eliminating
v adds $\int q'(-\partial_x^2+2/x^2)^{-1}q'\,dx$ to $\int H^2 dx$.
This reproduces the [161 rotation check](../data/phase161/moment.csv)
including its D/3 term. There is no restoring torque for a rigid rotation.

## Open channels

For time dependence $\exp(-ik\tau)$ put $v=-i w$. The column Y of
u and w satisfies

$$
Y''=QY,\qquad Q=
\begin{pmatrix}V-k^2&-kb\\-kb&2/x^2-k^2\end{pmatrix}.
$$

At each fixed real positive k, both channels are open with equal flux
normalization. The symmetric matrix conserves the radial Wronskian.
There is no positive-frequency square-integrable normal mode in this
sector under the stated falloff. Indeed $Q+k^2 I$ is integrable at
infinity. Variation of constants in the free sine and cosine basis
gives a first-order amplitude system with integrable coefficient matrix.
Its fundamental matrix has a finite invertible limit by the integral
bound and determinant equation. Nonzero data therefore retain at least
one oscillatory amplitude. This argument allows damped outgoing poles.

The [solver](../scripts/phase176.py) marches two regular columns U using
matrix Numerov. At the first two points use
$x^2(I+x^2 Q_0/10)$ where $Q_0$ is the finite part after subtracting
$2I/x^2$, sampled at the first point. The endpoint derivative uses
a five-point backward stencil. Match to
$p=e^{ikx}(1+i/(kx))$ and its conjugate. With $A=p'U-pU'$ the
outgoing to incoming matrix is $S=-A^* A^{-1}$ where star here means
elementwise conjugation. The conversion fraction is $|S_{21}|^2$.
The trace of the time delay matrix is the derivative of the unwrapped
argument of det S relative to free propagation. A negative trace
does not constrain each individual delay to be negative.

## Outgoing search

The [second solver](../scripts/phase176_poles.py) continues F and its
logarithmic derivative variable $x F'$ along $x=R+t e^{i\theta}$.
The direction makes outgoing waves decay throughout each rectangle.
Start the outgoing matrix G at the last two points as p times the
identity, integrate inwards and match on the real axis with

$$
D(k)=\det\left[\frac{k}{3i}(G^T U'-G'^T U)\right].
$$

The transpose preserves analyticity. Regular and outgoing solution
spaces have zero self-Wronskians, so singularity means a common
solution. The normalization gives unity for free waves by the small
radius limits $p\sim i/(kx)$ and $U\sim x^2 I$. Count the phase turns
counterclockwise, excluding the threshold. For an analytic determinant
this counts zeros. Finite contour sampling, tail truncation and
numerical continuation make the resulting count numerical evidence.
The free check and a separate insertion of the [168](phase168-results.md)
radial potential plus a free spectator test normalization and sensitivity.
