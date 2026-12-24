# Phase 205 | Is the resonance a property of spacetime itself?

[Earlier work](phase205-review.md) · [Plan](phase205-plan.md) · [Motion follow-up](phase205-followup.md)

**The spherical metric encodes the radial profile in a restricted
gravitating sector. It cannot specify the full charged state in the
present theory.** In particular a charge-conjugate pair can have the
same metric at every event. The successful inverse calculation uses
the assumed matter equations. It does not explain why those equations
hold, why the configuration exists or whether it is an electron.

## What was hidden from the calculation

Generate exact-model numerical backgrounds using the [169](phase169-equations.md)
Einstein, sigma and Maxwell equations. Supply only the areal radius $r$,
compactness $C$ and log lapse factor $a$, with the asymptotic time
convention fixed. The radial metric is $1/N$, the temporal component
is $-e^{2a}N$ and $N=1-C$. The length $\ell$, coupling
$\kappa=4\pi Gf^2$, charge magnitude profile and matter profile are
withheld. The solver knows the form of the field equations, a regular
centre, a horizon-free static chart, and one monotone winding from
$\pi$ to zero. These are substantial inputs.

## Static inverse [derived within this model]

Use $y=\log(r/r_{\rm ref})$ for any fixed radial unit and
$V=\partial_y F$. The first constraint gives $a_y=\kappa V^2$.
Monotonicity fixes the branch. The total angle change fixes the normalization:

$$
\sqrt\kappa=\frac1\pi\int_{-\infty}^{\infty}\sqrt{a_y}\,dy,\qquad
F(y)=\pi-\frac{1}{\sqrt\kappa}\int_{-\infty}^y\sqrt{a_u}\,du.
$$

The other constraint and the original volume current give

$$
q(F)=1-\frac{F-\sin F\cos F}{\pi},\qquad
\ell^2=\frac{r^2}{q^2}\left[
\frac{C_y+C-N a_y}{\kappa}-2\sin^2F\right].
$$

Here $q$ is the enclosed fraction in a positive convention. At each
usable radius the right side must give the same positive squared
length. Determine it once near $F=\pi/2$. Test it elsewhere and also
check the remaining static equation

$$
V_y+(1+\partial_y\log(e^a N))V
-\frac{\sin(2F)+(\ell/r)^2 q q_F}{N}=0.
$$

These equations give a nonlocal consistency test using only metric
functions in this sector. They are obtained by eliminating variables
in a known theory. The equations used for the checks are coupled by
stress conservation, so the tests are numerical consistency checks,
not independent physical evidence.

## Results [computed on synthetic data]

[Inverse code](../scripts/phase205.py) · [All grids](../data/phase205/inverse.csv) · [Profiles](../data/phase205/profiles.csv)

| True κ | Inferred κ | Input length in radial units | Recovered length | Maximum angle error |
|---:|---:|---:|---:|---:|
| 0.01 | 0.010000005 | 3.7 | 3.6999953 | 5.02 × 10⁻⁷ rad |
| 0.10 | 0.100000059 | 3.7 | 3.6999937 | 7.21 × 10⁻⁷ rad |

The table uses 16,001 log-radius samples. The two coarser grids and
the unit ruler also pass the registered tolerances. The integral uses
regular inner and decaying outer power laws to extend the grid.
Test radii have $0.1<q<0.95$ and $|F-\pi/2|>0.2$ to avoid division
by vanishing charge and reuse of the calibration region. On the
fine grid the maximum fractional mismatch in squared length is below
$3.6\times10^{-6}$. The static equation residual is below
$1.9\times10^{-5}$ on the core.

Changing $C$ by a smooth localized 5% bump while holding $a$ fixed
leaves the angle reconstruction unchanged. The squared-length mismatch
rises to 9.24% and 6.96% respectively. Both controls fail. In the
flat limit $a=C=0$ even the vacuum and a nontrivial [204](phase204-results.md)
test configuration share the background metric. The inversion then
loses its normalization. We have not established recovery from noisy
observations or at electron-strength gravitational coupling.

## Does the metric record motion? [conditional initial-data result]

Use $x=r/\ell$, $B=e^aN$, dimensionless time from Phase 169 and
$T=xF_t/B$. The exact constraints give

$$
a_y=\kappa(V^2+T^2),\qquad
\frac{x C_t}{NB}=2\kappa VT,\qquad
a_y\pm\frac{x C_t}{NB}=\kappa(V\pm T)^2 .
$$

The last combination is independent of the chosen common unit of
radius and time. For $V<0$ and $|T|<|V|$ both negative roots are fixed.
Their half-sum and half-difference give $\sqrt\kappa V$ and
$\sqrt\kappa T$. Apply the same total-angle normalization and recover
$F_t$ in the supplied clock units.

[Motion code](../scripts/phase205_motion.py) · [Initial data](../data/phase205/motion.csv)

Take the previous profile on an initial slice and prescribe
$T/V=\beta\,2u/(1+u^2)$ with $u=2x$. Solve both radial constraints
again. At $\beta=\pm0.6$ the metric components agree exactly and
$C_t$ reverses. On the finer grid the maximum absolute errors on
$-3<\log x<1$ are below $4.3\times10^{-6}$ for $V$ and
$2.5\times10^{-6}$ for $F_t$. The zero-speed control passes.
At $\beta=1.4$ one root changes sign. Blindly retaining the original
branch misidentifies $\kappa=0.10$ as 0.1444. This failure limits
the simple inverse. It does not exclude using additional constraints
to follow a branch. These are initial slices, not simulated histories.

## Why the full field cannot be eliminated this way

**Charge [exact symmetry].** In the [161 action](phase161-equations.md)
reflect the internal triplet while keeping its scalar component fixed,
and send the Maxwell potential to its negative. The degree current
and electric flux reverse. The sigma stress is quadratic in field
derivatives, Maxwell stress is quadratic in field strength and the
coupling is metric independent. All Einstein sources are unchanged,
including in motion. A solution therefore has a conjugate solution
with the same entire metric history. The [signed controls](../data/phase205/signs.csv)
check the spherical constraint sources point by point. The symmetry
argument extends beyond the sampled profiles.

A single-valued functional of that history cannot give both signs at
fixed external convention. A simultaneous reversal of all charge
labels is conventional. What is missing for the isolated object is its
sign relative to an independently specified test charge. A second
interacting source may change the geometry and supply new information.

**Orientation [covariance].** A covariantly reconstructed internal
scalar on a spherical metric must be invariant under every spatial
rotation preserving the input. Each component can depend on radius
and time only. Its spatial derivative has rank at most one, so the
pulled-back three-volume giving the charge vanishes. The field
$(\cos F,\sin F\,\hat r)$ uses a map from spatial directions to an
internal frame. Only a simultaneous internal rotation restores the
configuration. Making the triplet a spatial vector instead changes
its rotation law, which matters for [158](phase158-topology.md).
This argument concerns reconstruction of the original target field.
It allows richer geometry or reconstruction of invariant observables alone.

**Dynamics [scope].** Near constant field in flat space the three
independent tangent amplitudes have quadratic kinetic terms. The
volume current begins at cubic order and matter stress at quadratic
order. With independent gravitational waves set to zero, the metric
has no first-order record of these matter waves. Maxwell waves also
have quadratic stress. Neither the static inverse nor a clock change
recovers a regular one-to-one linear map there. An exact radial
reparametrization on a chosen sector would still leave these missing
degrees of freedom.

## Decision

The ordinary metric is insufficient for the requested full reconstruction.
The original programme also considers foliations, boundary sectors and a
modular state. The [review](phase205-review.md) identifies the missing
map. The next discriminating test for any such candidate is whether it
distinguishes the conjugate solutions without being handed the sign and
whether that distinction produces the Maxwell source. A relative sign
that changes under an arbitrary frame convention is insufficient.

For the planned mass investigation, the reconstruction gives a precise
target. In the weak-gravity limit $M=2.351886\,|g|f$ in natural units.
Knowing $\kappa$ from a supplied particle metric would recover $f$ if
$G$ is supplied. That would be inference from the object, not a
prediction. To predict a mass, select the dimensionless combination
$M\sqrt G$ from independent data before using any particle profile.
The earlier electric size constraint remains separate.

## Reproduction

Run from the repository root with NumPy and SciPy.

~~~text
python -B scripts/phase205.py data/phase205
python -B scripts/phase205_motion.py data/phase205
~~~

A clean archive reproduced all four tables after line-ending normalization.
