# Phase 184 | Can an internal phase turn without radiation?

Use the flat [161 theory](phase161-equations.md) with the single
winding, fixed asymptotic vacuum, $x=r/\ell$ and $\tau=t/\ell$.
The angular speed $\Omega$ is dimensionless. This is a classical
test of target rotations connected to the known static profile.

## Three kinds of phase

An overall quantum phase of an energy eigenstate drops out of
expectation values. Relative phases can be observed, but this
single phase does not by itself explain the energy of the state.

The two complex components of the classical unit field have
$Z^\dagger Z=1$. The common rotation $Z\mapsto e^{-i\Omega\tau}Z$
therefore has constant nonzero kinetic energy density all the way
to infinity, and moves the prescribed vacuum. Electromagnetism in
this model gauges no such target phase. A radially varying speed
would introduce a growing term proportional to $\tau\Omega'(x)$
in spatial derivatives. This does not give a stationary remedy.

A continuous target rotation that fixes the vacuum rotates the
remaining three directions. Choose the internal 3-axis and write

$$
U_0=\cos F,\quad U_3=\sin F\cos\theta,\quad
U_1+iU_2=\sin F\sin\theta\,e^{i(\phi-\Omega\tau)} .
$$

The static tail makes its instantaneous kinetic energy finite. All
derivative inner products and the pulled-back volume current are
stationary. The enclosed charge remains q and the dimensionless
spatial current is $\Omega q'(x)\sin\theta\,\hat\phi/(4\pi x)$.
This sources electrostatic and magnetostatic fields, with no outgoing
Maxwell radiation from strictly uniform rotation. The stress is time
independent but can be anisotropic. A stationary metric source is
kinematically possible. We have not solved a rotating Einstein system.

## The exterior equation is the missing test

Stationary invariants do not imply the field equations. The static
profile has $\sin F\sim C/x^2$. Under rigid rotation the two turning
components acquire a time acceleration $-\Omega^2 U_\perp$. The
static harmonic tail cannot balance this at large x. The winding
coupling and nonlinear terms are higher order in the decaying fields
there. The massless exterior equation for the complex dipole
amplitude multiplying $\sin\theta\,e^{i(\phi-\Omega\tau)}$ is

$$
a''+2a'/x+(\Omega^2-2/x^2)a=0.
$$

For small positive speed match in $1\ll x\ll1/\Omega$ to the
nonzero static coefficient. With no incoming wave the leading result is

$$
a=i C\Omega^2 h_1^{(1)}(\Omega x)
=C(1-i\Omega x)e^{i\Omega x}/x^2.
$$

The large-distance wave scales as $1/x$. An eternal outgoing solution
has divergent integrated energy and carries a positive outward flux.
Adding an incoming wave to balance power would still give divergent
energy. A finite-duration rotation can launch a wave train and
spin down. A vanishing time-averaged change in the prescribed source
would then require external work.

For the two real fields in quadrature the outward power is
$(8\pi f^2/3)x^2\Omega\,\mathrm{Im}(\bar a a')$.
There is no extra factor 1/2 after summing both. In these units
the leading flux is $C^2\Omega^4$. This also carries the rotation
charge with power divided by physical angular speed. Electric
winding is unchanged. The [numerical check](../scripts/phase184_rotation.py)
finds [C about 0.309038](../data/phase184/tail.csv) and matches
the dipole value at $x=\Omega^{-1/2}$. As speed falls from 0.01
to 0.000001, the logarithmic slope mismatch falls from 0.00994 to
0.000001. The [flux](../data/phase184/rotation.csv) is constant
at four extraction radii for each exterior solution and its scaled
coefficient approaches 0.095505. This is a matched slow-rotation
estimate. It does not solve a fully nonlinear spinning core or
exclude disconnected solutions.

## Does the rotation account for mass or spin?

The [161 inertia](phase161-moment.md) gives $I=K+D/3=0.2712744$
including the Maxwell contribution. In units $8\pi f^2\ell/3$
the excess energy is $I\Omega^2/2$ at leading order. In a slowly
varying approximation with only the calculated loss,

$$
I\Omega\dot\Omega=-C^2\Omega^4,\qquad
\frac{E_{\rm rot}(\tau)}{E_{\rm rot}(0)}
=\frac{1}{1+2 C^2\Omega_0^2\tau/I}.
$$

The dot is in model time. This predicts algebraic spin-down, not an
exponential pole. Radiation reaction, changing magnetic moment and
deformation require further analysis beyond the leading limit.

Using the [182 electron calibration](phase182-results.md), the
rotational energy half-time equals one cosmic age at an initial
frequency around 61 Hz in this estimate. At that speed the
rotational energy is $2.77\times10^{-42}$ of the static energy
and $J/\hbar=(2\alpha/3)I\Omega$ is about $1.12\times10^{-23}$.
This is a classical scale illustration. Such a tiny action cannot
be interpreted as a semiclassical spin-half state. Formally setting
$J/\hbar=1/2$ would demand $\Omega\approx379$, far outside this
expansion. No spin quantization is inferred. The rest energy remains
nonzero at zero angular speed and the equations used here impose
no discrete speed. See [scale.csv](../data/phase184/scale.csv).

## A second test of protection by internal charge

In units with f equal to one, put smooth initial data in a distant
shell with $U=(\sqrt{1-A^2},A\cos\varphi,A\sin\varphi,0)$,
$A=b(r/R)/R$, $\dot\varphi=1/R$, $\dot A=0$ and spatially constant
phase. Normalize $4\pi\int_1^2 s^2 b^2 ds=1$. The internal rotation
charge is then exactly one. The volume current vanishes because
the image is at most two dimensional. The energy is

$$
\frac{2\pi}{R}\int_1^2 s^2
\left[b^2+\frac{(b')^2}{1-b^2/R^2}\right]ds.
$$

It tends to zero as the shell expands. The [trial data](../data/phase184/shell.csv)
use a piecewise polynomial with three continuous derivatives.
They can be placed beyond a smoothly truncated winding, whose tail
truncation energy tends to zero. This shows internal rotation charge
alone need not stay on the charged core. It is a variational test,
not a dynamical decay solution or a minimization at fixed spatial
angular momentum. [Calculation](../scripts/phase184_scale.py).
