# Phase 204 | Does the charged winding accelerate like a particle?

[Plan](phase204-plan.md) · [Static calculation](../scripts/phase204.py) · [Driven field](../scripts/phase204_drive.py) · [Plot](../scripts/phase204_plot.py)

**Yes, for weak impulses and late translational motion in the classical
model.** We drove the coupled fields from rest with two electric pulses
of equal impulse. The inferred masses agree with the independently
integrated rest energy to 0.013% on the finest grid. The charge centre
departs substantially from point mechanics during a short pulse.

![Charge-centre velocity and accumulated impulse divided by rest mass](../data/phase204/pulses.png)

The shaded region is the forcing interval. Velocities are linear
response coefficients. Multiply by the small drive amplitude to obtain
actual velocities. A unit-amplitude kick is outside the test.

## What was already known

[Phase 165](phase165-results.md) checked boosted stress for the
[Phase 161](phase161-equations.md) charged unit field and Maxwell action.
[Phase 177](phase177-derivation.md) gave a translation solution of the
linear equations. [Phase 189](phase189-results.md) supplied a mass to a
pilot-wave equation. This phase instead evolves the electric dipole
sector and measures displacement directly from the charge. No particle
mass, centre trajectory, damping coefficient or oscillator frequency
enters that evolution. The rest mass is used only in the comparison.

We assume the original flat-space action, a smooth degree-one
background, positive charge convention and natural units. Length and
time use $\ell=|g|/(4\pi f)$, energy and momentum use $|g|f$, and
electric field uses $f/\ell$. The stiffness $f$ is still free. The
field is an assumed sigma field on spacetime. This calculation does
not derive it from the spacetime metric.

## Three ways of obtaining the mass

With $x=r/\ell$, static profile $F$, $V=xF'$ and enclosed charge $q$,

$$
E_s=\tfrac12\int (V^2+2\sin^2F)dx,\qquad
E_e=\tfrac12\int q^2/x^2\,dx,\qquad M=E_s+E_e .
$$

Dilation changes the two energies as $sE_s+E_e/s$, so stationarity
requires equality. The integrated longitudinal stress is
$\Pi=(E_e-E_s)/3$ by spherical symmetry. The infinitesimal unit
translation in the three dipole amplitudes is

$$
Z=(-V,-\sqrt2\sin F,\sqrt2 q/x),\quad
M_{\rm kin}=\tfrac13\int Z^TZ\,dx=\tfrac23 E_s+\tfrac43 E_e=M+\Pi .
$$

Here the dipole harmonic is $\cos\theta$, with angular average of its
square equal to $1/3$. The electromagnetic part alone gives the
familiar factor $4/3$. The scalar contribution compensates exactly
at equilibrium. Omitting the electromagnetic field momentum would
give only one third of the total mass for this profile.

| [Mass test](../data/phase204/mass.csv) | Value in units of the charge magnitude times stiffness |
|---|---:|
| Static energy | 2.351886156 |
| Translation norm | 2.351886156 |
| Weak external metric | 2.351886156 |
| Short pulse drift | 2.352169 |
| Long pulse drift | 2.352107 |

The first two agree by stress balance and Lorentz symmetry. The
third assumes the minimal metric coupling of [Phase 169](phase169-equations.md).
For a slowly varying weak potential with metric coefficients
$g_{00}=-(1+2\Phi)$ and $g_{ij}=(1-2\Phi)\delta_{ij}$, variation
couples $\Phi$ to $T^{00}+\sum_iT^{ii}$. The integrated coefficient is
$M+3\Pi=2E_e=M$. The leading spherical gravitational mass from
$m'=4\pi r^2\rho$ also tends to the rest energy as self-gravity
vanishes. This is a long-wavelength weak-field consistency result.
No gravitational fall or nonlinear self-gravitating evolution was
simulated. The Coulomb tail precludes treating the support as compact.

## Driving the field

Use the three real [177 amplitudes](phase177-derivation.md)
$X=(u,v,z)$ at angular order one. The last amplitude propagates the
electromagnetic degree of freedom after Gauss's law. For $p=dq/dF$
the dipole polarization contracted with a uniform axial field gives

$$
S=(-p/x,-\sqrt2 q'/\sin F,0),\qquad
X_{\rm charge}=\tfrac13\int S^T X\,dx .
$$

Apply the prescribed scalar potential $-f\,\epsilon e(\tau)x
\cos\theta\,w(x)$ where $w=1$ through radius 4, falls smoothly to
zero by radius 8 and remains zero outside. With
$y=\mathrm{clip}((x-4)/4,0,1)$ use $w=1-10y^3+15y^4-6y^5$.
This is an external source, not an incoming plane wave. The radial
and tangential electric components multiply the first two entries
of $S$ by $w+xw'$ and $w$, giving $D$. Set
$e=2\sin^2(\pi\tau/T)/T$ on $0<\tau<T$ and zero otherwise.
The solver returns the coefficient of $\epsilon$ at zero amplitude.

The evolution is $\ddot X+KX=eD$ with the full coupled spatial
operator from Phase 177, including the derivative coupling between
$v$ and $z$. Self-adjointness and $KZ=0$ give

$$
P=\tfrac13\int Z^T\dot X\,dx,\qquad
\dot P=e\,\tfrac13\int Z^T D\,dx
=e\int q'(w+xw'/3)\,dx .
$$

The last integral is 0.999999427. It is also the direct force
obtained by averaging the external field over the unperturbed
spherical charge. Corrections from the induced density multiplying
the applied field are second order. With $w=1$ the integral is unity.
Thus $F=Ma$ for the translational coordinate at small velocity.
The observed charge centre can also move relative to that coordinate.
Its late agreement with the prediction is the independent numerical test.

## What the field did

[Time series](../data/phase204/motion.csv) · [Convergence and work](../data/phase204/drift.csv)

| Pulse duration | Predicted late speed | Measured slope | Peak speed | Work beyond translation |
|---:|---:|---:|---:|---:|
| 1 | 0.425190 | 0.425139 | 0.628883 | 53.80% |
| 6 | 0.425190 | 0.425151 | 0.425268 | 12.56% |

Fit charge-centre displacement over times 18–24. The short pulse
produces an overshoot and a subsequent dip before settling. The
two slopes differ by 0.0027% of the predicted value. Reversing the
short pulse reverses the measured drift to numerical precision.

The work fraction is $1-P_{\rm applied}^2/(2M W)$ for total work
$W=\int e\,D^T\dot X\,dx\,d\tau/3$. It includes propagating and
internal excitations. Separating electromagnetic radiation from
scalar waves requires a flux measurement. The point-particle law
alone cannot predict this transient or the work partition.

The symmetric fourth-order spatial differences use odd inner parity
for $u,v$ and even for $z$ with zero value at the origin. Time stepping
is centred leapfrog with step $0.4h$. The quadratic half-step energy
uses the cross term $X_{n+1}^TKX_n$ and matches discrete work to
better than the required $10^{-6}$. The initial implementation missed
the angular constant in the second diagonal term and was unstable.
The corrected operator uses $(2\cos^2 F-V^2)/x^2$ plus the charge and
derivative terms. A translation residual check now guards that term.

At spacing 0.025 the short-pulse slope missed by 3.03%. Refining to
0.0125 and 0.00625 reduces this to 0.192% and 0.0120%. The finest
maximum momentum discrepancy is 0.000153 per unit drive impulse.
Changing the wall from radius 40 to 48 leaves the reported slopes
unchanged. The wavefront from radius 8 has insufficient physical
time to reach either wall before the fit ends. The calculation covers
a finite interval in linear response, not indefinite particle stability.

## Relativistic and magnetic checks

For a boost along the measured axis the integrated stress gives
$E=\gamma(M+v^2\Pi)$ and $P=\gamma v(M+\Pi)$. Thus
$E^2-P^2=M^2$ and restoring units gives $E_0=Mc^2$ and
$E^2=c^2P^2+M^2c^4$. These follow from the assumed relativistic
action and equilibrium. [Five boosts](../data/phase204/boost.csv)
through speed magnitude 0.99 reproduce the invariant within
$5\times10^{-14}$ in the calculation's units.

For a uniformly translating charge in uniform external fields,
integrating $\rho\mathbf E+\mathbf j\times\mathbf B$ gives
$Q(\mathbf E+\mathbf v\times\mathbf B)$ because $\int\mathbf j=Q\mathbf v$.
Equivalently boost the initial rest-frame electric force. For
$\mathbf v=v\hat x$, $E_x=0.2$, $E_y=0.3$, $B_z=0.5$, the transverse
force per charge crosses zero at $v=0.6$. The boost check verifies
the sign and factors. Only electric acceleration was simulated.
The calculation does not predict a spin magnetic moment.

## Decision

The original model already supplies a classical translational mass
without invoking the volume-sensitive [rotational correction](phase203-results.md).
Neither the numerical electron mass nor charge magnitude follows.
The [electric size conflict](phase196-results.md) remains.

The short-pulse excess work provides a concrete next observable.
Measure the outgoing electromagnetic and scalar flux separately for
a weak incident wave and test the low-frequency scattering limit
against the charge and mass obtained here. Keep the first departure
from point-particle behaviour as a potential falsifier.

## Reproduction

Run from the repository root with NumPy, SciPy and Matplotlib.

~~~text
python -B scripts/phase204.py data/phase204
python -B scripts/phase204_drive.py data/phase204
python -B scripts/phase204_plot.py data/phase204
~~~
