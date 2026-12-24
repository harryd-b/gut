# Phase 209 | A Coulomb interaction from moving observation boundaries

[Plan](phase209-plan.md) · [Phase 208](phase208-results.md)

**A specific information measurement reproduces the minimum electrostatic
energy for any smooth compact charge distribution in three dimensions,
up to normalization.** It compares the relative entropy on opposite
sides of a moving cut. The identification of each line current with
a spatial projection is new and conditional. The existing erasure rate
alone fails. No photon dynamics follow from the static identity.

## What is measured

Use signed winding density $\rho$ in a flat spatial slice. For each
unit vector $n$ assign the line profile and its current

$$
h_n(s)=\int_{n\cdot x<s}\rho(x)\,d^3x,\qquad
j_n(s)=h_n'(s)=\int\delta(s-n\cdot x)\rho(x)\,d^3x.
$$

This assignment assumes an observer counts all winding on one side
of a plane with equal weight. It uses a Euclidean distance coordinate,
a common calibration and a uniform average over directions. The
[interval construction](phase148-access.md) supplies no such map.
For neutral sources $h_n$ has compact support. For nonzero net charge
we use the shifted current sector directly, without treating a step
as a finite-norm vacuum displacement.

For a real smooth compact line current $j$, use the vacuum versus
shifted-state half-line relative entropies in
[Longo, Theorem 4.7](https://arxiv.org/pdf/1809.03358#page=29).
In that normalization, for a cut at $t$,

$$
S_-(t)=\pi\int_{s<t}(t-s)j(s)^2ds,\qquad
S_+(t)=\pi\int_{s>t}(s-t)j(s)^2ds.
$$

Subtracting the two integrals before differentiation removes the
piecewise weight. Thus

$$
\frac{1}{2\pi}\frac{d}{dt}(S_- - S_+)
=\frac12\int j^2ds=P.
$$

This is exactly the positive translation mean of
[137](phase137-spectrum.md) for neutral profiles by Parseval.
Among constant linear combinations of the two first derivatives,
cut independence for every current requires opposite coefficients
since both second derivatives equal $\pi j(t)^2$. This gives a
limited selection principle if both sides are measured and an
arbitrary cut must drop out. The derivative moves a boundary in
space. It is neither elapsed modular time nor heat dissipated.

## Why the distance law appears

For a fixed displacement $z$, $n\cdot z$ is uniform on
$[-|z|,|z|]$ under normalized spherical averaging. The density at
zero is $1/(2|z|)$. Expanding the square of the plane integral gives

$$
\overline P=\frac12\iint\rho(x)\rho(y)
\left\langle\delta(n\cdot(x-y))\right\rangle_n d^3x\,d^3y
=\frac14\iint\frac{\rho(x)\rho(y)}{|x-y|}d^3x\,d^3y .
$$

The diagonal singularity is integrable for these smooth sources.
One can first smooth the delta function by a normalized positive
approximate identity and use the same density bound. This is a
plane Radon transform identity. The physical hypothesis is the
choice of what the current records.

With $\nabla\cdot D=\rho$ on flat space and decay at infinity,
the [208 minimum](phase208-results.md) has
$\phi(x)=\int\rho(y)/(4\pi|x-y|)\,d^3y$ and $D=-\nabla\phi$.
Consequently $\overline P=2\pi\min\int |D|^2/2\,d^3x$.
The spatial Green function enters only in this comparison.
For disjoint spherical densities the cross term is $Q_1Q_2/(2d)$
by spherical averaging. Assigning a positive physical energy scale
then gives repulsion for equal signs and attraction for opposite signs.
The scale, electric coupling and identification of force with the
negative energy gradient remain assumptions.

## Competing information measures

Use two opposite unit cores at separation $d$. Only the translation
mean has the inverse-square gradient among the following readings.

* [E1 and fusion](phase105-Dfus-fusion-binding.md) on one common
  interval give $L(Q_1+Q_2)^2/(2\pi)=0$. Separate fixed carriers
  would give a constant sum. Neither procedure measures separation.
* The [137](phase137-spectrum.md) one-particle norm has one fewer
  power of momentum. Let $p$ be one normalized round core projection
  and $C(t)=\int p(u)p(u+t)du$. The averaged norm is
  $\int_0^\infty |\hat p(k)|^2[1-\mathrm{sinc}(kd)]\,dk/(\pi k)$
  where sinc means sine over argument. Equivalently average
  $\log|t+d\mu|-\log|t|$ against $C(t)dt/\pi$ and uniform
  $\mu$ on $[-1,1]$ by the cosine difference integral with an
  exponential regulator. Integrating over angle first gives, beyond
  the correlation support,
  $d\,\overline M'=\int C(t)[1-t\log((d+t)/(d-t))/(2d)]dt/\pi$.
  Its gradient approaches $1/(\pi d)$.
* A different detector that smooths the plane current with a fixed
  normalized even kernel still preserves charge, translations and
  rotations. It multiplies the spatial quadratic kernel in Fourier
  space by the squared detector response. These symmetries alone
  leave short-distance physics undetermined.

## Numerical checks

[Pair code](../scripts/phase209.py) · [Pairs](../data/phase209/pair.csv) ·
[Distortions](../data/phase209/shape.csv) · [Cut code](../scripts/phase209_cuts.py) ·
[Cuts](../data/phase209/cuts.csv)

| Separation | Fused E1 | Norm gradient | Translation gradient |
|---:|---:|---:|---:|
| 2 | 0 | 0.155103 | 0.125000 |
| 4 | 0 | 0.079080 | 0.031250 |
| 8 | 0 | 0.039727 | 0.0078125 |
| 16 | 0 | 0.019887 | 0.0019531 |
| 32 | 0 | 0.009946 | 0.0004883 |

The [207 cores](../scripts/phase207.py) have radius 0.75.
The pair script projects radial shells uniformly along a diameter,
normalizes each core, correlates by FFT and differentiates the
interpolated overlap. For the neutral pair the overlap is subtracted
from the self terms. The doubled charge rows apply the exact quadratic
scaling to the same shape. They do not simulate a degree-two solution.

Stretch spatial positions by $(\sqrt2,\sqrt2,1/2)$ along principal
axes with separation along the third axis. Projected widths scale by
the length of the transposed stretch applied to the normal. Compare
twice the overlap to direct spatial averaging of inverse distance
using independent shell radii, their relative angle and the isotropic
direction of their original difference. The worst relative discrepancy
over separations 3, 6 and 12 fell from $1.61\times10^{-5}$ to
$4.14\times10^{-8}$ or less. Rotating the whole pair changed the
overlap by less than $10^{-12}$.

The second script uses unnormalized shell quadrature and integrates
the two entropy weights on each constant-density segment. It subtracts
self terms and differences cuts with step 0.01. At separation 8 the
equal-sign difference of slopes divided by $2\pi$ was 0.06249987
at all three cuts, against 0.0625. Reversing one sign negated the
interaction. Worst relative errors across the cuts and distances
were 0.0000723, 0.0000163 and 0.00000338 or less on successive grids.
These are consistency checks of a conditional identity.

## Where the derivation stops

For any smooth compact vector field $V$, $D$ and $D+\nabla\times V$
have identical charge projections, yet adding a nonzero curl to the
minimizer raises the field energy. Even a vacuum radiation field
with zero charge is invisible. The measurement computes the value
of the minimum. It cannot penalize transverse deviations or produce
the two photon polarizations. The [modular clock](phase149-results.md)
does not require comparing translated cuts or identifying the result
with a physical Hamiltonian.

The next discriminating test is whether existing local observation
rules force sharp half-space counting. Check additivity across adjacent
slabs and whether moving a cut through a charge-free gap must leave
the recorded charge unchanged. Test these on the earlier actual
observation algebra before postulating a detector width. The electron
mass and [size constraint](phase196-results.md) remain open.

## Reproduce with NumPy and SciPy

~~~text
python -B scripts/phase209.py data/phase209
python -B scripts/phase209_cuts.py data/phase209
~~~
