# Phase 183 | Static clocks and modular locality

## One stationary pole, several clocks

Use the [169 metric](phase169-equations.md) with the time coordinate
normalized at infinity. A static detector at fixed x accumulates
$d\tau=\alpha(x)dt$, where $\alpha=A\sqrt{1-C}$. This differs from
the radial coordinate light speed $A(1-C)$. Work to linear order
around the static background. For one pole at any point where the
observable has nonzero residue,

$$
S_x(\tau)=c_x\exp[-(\gamma+i\omega)\tau/\alpha(x)] .
$$

Hence proper amplitude time is $\alpha/\gamma$, local angular
frequency is $\omega/\alpha$ and cycles per e-fold are
$\omega/(2\pi\gamma)$. A fixed travel delay in a stationary system
changes the phase and normalization. A flux or energy quadratic
in the mode decays at twice the amplitude rate. This does not
introduce a separate decay clock. The center uses the limiting
clock near the origin, since the regular radial field vanishes
at the exact center. The half-charge marker has $F=\pi/2$.
The outer marker is the maximum of $A^2(1-C)/x^2$ beyond 0.85.
It is a geometric landmark, not a sharp edge of the resonance.

The [clock calculation](../scripts/phase183_clocks.py) rebuilds
each background and uses the earlier live radial estimates. The
near-origin, half-charge and outer clocks measure the same interval
between static time slices. They need not correspond to a single
proper time of the extended object. The live pole already includes
the linear constraints. Corrections to the detector clock from a
small oscillation multiply a first-order oscillating signal and
are beyond this linear comparison.

## Reconstructing the modular velocity

This separate test uses the flat charged and free Gaussian states
of [171](phase171-derivation.md). They are not quantum states of
the compact Einstein solution. For a radial cut form the restricted
position and momentum covariances X and Y and write
$X=LL^t$, $L^tYL=U\,\mathrm{diag}(\nu_i^2)U^t$.
The canonical variables $Q'=U^tL^{-1}Q$, $P'=U^tL^tP$ have
variances 1 and $\nu_i^2$. The modular Hamiltonian of each mode,
up to a constant, is

$$
K_i=\frac{\epsilon_i}{2}(\nu_i Q_i'^2+P_i'^2/\nu_i),
\qquad \epsilon_i=\log[(\nu_i+1/2)/(\nu_i-1/2)] .
$$

For momentum vector $p_i=L^{-t}U_i$ the modular velocity of Q is
$v_i=LU_i\epsilon_i/\nu_i$. This avoids inverting a logarithm near
the many numerically pure modes. Resolve the two or three largest
occupations. A velocity produced by multiplying the canonical
kinetic term by a scalar lapse would have $v_i(x)=b(x)p_i(x)$
for all i. Fit the least-squares b independently at each site,
dividing each pair by the norm of its velocity on the interval
$0.1R\le x\le0.8R$. Report the root mean squared relative error over
the chosen vectors there. The discrete cut between sites lies at
$R+h/2$. The [script](../scripts/phase183_modular.py) also compares
charged and free fits at identical points. Dividing by the free
profile is a diagnostic to remove common region dependence. It is
not an identification of the result with gravitational redshift.

## Supplementary stationarity check

After seeing cut and probe dependence, test a more specific candidate
directly in the continuum. Suppose a smooth b weights the unchanged
physical energy density of the radial field in the interior,

$$
K_b=\tfrac12\int b(x)[P^2+Q_x^2+V(x)Q^2]dx .
$$

Assume no extra interior terms. For separate interior points use
$Y(x,y)=(-\partial_x^2+V(x))X(x,y)$ from the full ground state.
The symmetrized mixed covariance vanishes. Its derivative under
a modular flow must vanish because the state is invariant. Using
$\dot Q=bP$ and $\dot P=\partial_x(b Q_x)-bVQ$ gives

$$
[b(x)-b(y)]Y(x,y)=b'(x)X_x(x,y),\qquad
b'(x)X_x(x,y)+b'(y)X_y(x,y)=0 .
$$

If the slopes are nonzero, $b'(x)/b'(y)=-X_y/X_x$.
The product of ratios around three points must equal one.
The [separated-point test](../scripts/phase183_stationary.py) uses
0.2, 0.4 and 0.6, with centered fourth-order derivatives. It
applies inside cuts containing all three points. A constant b
evades the ratio test but supplies no spatial clock difference.

There is also a local reason for failure. Set $m=(x+y)/2$ and
$d=x-y$. In the smooth interior the singular terms of the vacuum
kernel of $(-\partial_x^2+V)^{-1/2}/2$ are

$$
X(x,y)=-\frac{1}{2\pi}\left(1+\frac14 V(m)d^2\right)\log|d|
+\text{smooth terms}+O(d^4\log|d|).
$$

For clarity, insert the proper-time representation with weight
$t^{-1/2}/(2\sqrt{\pi})$. The short-time kernel is
$e^{-d^2/(4t)}(4\pi t)^{-1/2}[1-t\int_0^1 V(y+ud)du+\cdots]$
by solving the first transport equation. The integral of V is
$V(m)+O(d^2)$. Integrating the first two terms up to fixed small
time gives the two logarithms. Remote boundaries do not change
these local coefficients. For heat-kernel background see
[Appendix A.2](https://arxiv.org/abs/1307.1689).

With $v=b'$ the coefficient of $d^2\log|d|$ in the second
stationarity identity requires $vV'+2v'V=0$, hence
$(v^2V)'=0$. For the free $2/x^2$ potential, v proportional to x
passes this condition. The charged [168 potential](../scripts/phase168.py)
changes sign, with numerical zeros near 0.394705 and 0.741764.
For any of the tested cuts a smooth v must therefore give zero
constant, forcing v to vanish throughout where V is nonzero and
by continuity at isolated zeros. This is conditional on the
smooth charged profile, the radial ground state and the specified
weighted energy density. It excludes a varying b in this ansatz.
It does not exclude a different algebra, additional operator terms,
a nonlocal generator or an independent metric response.
