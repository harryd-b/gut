# Phase 214 | Does one modular spectrum determine the coupling?

[Plan](phase214-plan.md) · [Flux target](phase213-results.md)

**No unique fine-structure constant follows.** A common conformal
generator fixes the energy of a specified charge relative to an
oscillator. The physical flux assignment still depends on a lattice
spacing. A single chiral current also has the wrong momentum for the
proposed flux state. A two-direction construction resolves that mismatch
in a restricted Maxwell example, where the coupling remains an input.

## What the existing algebra fixes

Use the [117 extension](phase117-ZM1-round1-construction.md) and
[118 sector column](phase118-SEC1-energy-column.md). Write
$[a_j,a_k]=j\delta_{j+k,0}$, $a_0=q=n/R$ and subtract the vacuum
constant. The first oscillator gap is one. Consider

$$
D_t=tq^2/2+\sum_{k>0}a_{-k}a_k .
$$

Neutral oscillator commutators are identical for all positive $t$.
The operator shifting $n$ to $n+1$ sees a gap $t(2n+1)/(2R^2)$.
Merely allowing shifts does not assign that gap. But with the
existing Sugawara generators fixed,

$$
L_{-1}=q a_{-1}+\sum_{k>0}a_{-k-1}a_k,\qquad
[L_1,L_{-1}]-2D_t=(1-t)q^2 .
$$

Full global conformal covariance therefore requires $t=1$ in a
charged sector. This is a real restriction on the proposed clock.
The [matrix test](../scripts/phase214_algebra.py) keeps levels through
six, tests input levels through five to avoid the upper boundary and
checks all [45 cases](../data/phase214/algebra.csv) within $10^{-12}$.
The resulting single-sector ratio $1/(2R^2)$ still depends on $R$.

[140](phase140-results.md) fixes relative oscillator weights on circle
profiles modulo constants. [149](phase149-results.md) uses half-line
vacuum modular flow, a dilation with continuous parameter. The
compact circle rotation above is a different generator. Granting it
as a physical clock is a favorable extra assumption. A change of
common time unit cannot change a ratio of gaps.

## Why direct identification fails

In a cubic periodic box the first free photon shell has six directed
momenta and two transverse polarizations each. Uniform electric flux
has zero spatial momentum and three integer components. Integrated
Gauss law on the box requires zero net source charge. The flux is a
global field sector, so identifying it with the charge of a single
winding core requires a new argument.

Even retaining only one transverse component and one propagation axis,
there are two directions of propagation. In a single chiral sector
the same generator measures energy and signed momentum up to units.
A charged primary with positive gap cannot represent a zero-momentum
flux while its first oscillator carries momentum. This excludes a
direct identification preserving both translations. It does not exclude
a boundary encoding with a different bulk momentum operator.

## Constructing a conditional match

Start explicitly from the compact Maxwell **control** in [213](phase213-results.md).
This reverses the desired direction of inference. Retain only $B_x(t,z)$
independent of x and y in a cube of side $L$, with kinetic coefficient
$1/g^2$ and unit Wilson charge. Set $\theta=L B_x$ modulo $2\pi$,
$\sigma=2\pi z/L$ and $\tau=2\pi t/L$. Integrating over x and y gives

$$
S=\frac1{2g^2}\int d\tau\,d\sigma\,
[(\partial_\tau\theta)^2-(\partial_\sigma\theta)^2] .
$$

This is one transverse polarization of the supplied gauge field.
The uniform angular momentum $\int\dot\theta\,d\sigma/g^2=n$ is
integer, as is magnetic winding $\int\theta'\,d\sigma/(2\pi)=m$.
Use a trivial theta angle. The two currents have modes

$$
a_k^\pm=\frac1{2\sqrt\pi g}\int_0^{2\pi}
e^{\pm i k\sigma}(\dot\theta\pm\theta')d\sigma .
$$

The canonical bracket with momentum $\dot\theta/g^2$ gives two
commuting copies of the above current algebra. Their zero modes
are correlated. Writing $\alpha=g^2/(4\pi)$ in this free model,

$$
q_\pm=\sqrt\alpha\,n\ \pm\ \frac{m}{2\sqrt\alpha},\qquad
\frac{EL}{2\pi}=\frac{q_+^2+q_-^2}{2}+N_++N_-,
\quad \frac{PL}{2\pi}=nm+N_+-N_- .
$$

Momentum orientation is conventional and vacuum energy is subtracted.
Pure unit electric flux now has $P=0$ and energy ratio $\alpha$.
Each chiral piece supplies half the gap. These are the standard compact
boson momentum and winding sectors in the normalization derived here
(see [Ginsparg, section 8](https://arxiv.org/abs/hep-th/9108028)).
Neither the second copy nor the map to a physical transverse field is
derived from the original single current. [208](phase208-results.md)
still lacks a free photon after removing Maxwell.

## Does global consistency pick a radius?

Use identical [118 lattices](phase118-UNIT1-reconciliation.md)
$q_\pm\in\mathbb Z/R$. For the full integer electric and magnetic
sectors to fit, positive integers $a,b$ must obey

$$
a=R\sqrt\alpha,\quad b=\frac{R}{2\sqrt\alpha},
\qquad R^2=2ab,\qquad \alpha=\frac{a}{2b}.
$$

The allowed pairs of sites are $(an+bm,an-bm)$. This is a sublattice
of index $2ab$, so an unconstrained product would overcount.
If each projected lattice is exhausted, $\gcd(a,b)=1$ is required.
There are still infinitely many pairs. Even imposing a primitive
electric site $a=1$ leaves $b$ undetermined unless $R$ is known.
If only electric flux is required, the magnetic constraint drops out.

Of the earlier choices $R^2=1,2,3,2\pi$, only 2 accommodates both
unit fluxes under these assumptions. It forces $a=b=1$ and
$\alpha=1/2$. This is a conditional self-dual example. The earlier list
was never exhaustive. Moreover its correlated pairs require equal
parity of the two sites, so separate one-sided unit shifts of the
[117 extension](phase117-ZM1-round1-construction.md) leave the allowed
space. The joint shift is a different operator. There is no faithful
identification of the two unrestricted shift algebras in this example.
The flux carries no fermion spin condition inherited from a charged
rotor. See the [site checks](../data/phase214/sites.csv).

For a further test use a Euclidean two-torus of modulus $z=x+iy$.
This modular invariance concerns changes of cycles, distinct from
modular time evolution. The partition sum for one polarization is

$$
Z(z)=|\eta(z)|^{-2}\sum_{n,m}
\exp[-2\pi y(\alpha n^2+m^2/(4\alpha))+2\pi i xnm].
$$

Integer $nm$ ensures invariance under $z\mapsto z+1$. The Gaussian
matrix has diagonal $2y\alpha,y/(2\alpha)$ and off-diagonal $-ix$.
Its determinant is $|z|^2$. Poisson summation and exchange of the
summation indices give the inverted sum at $-1/z$ with the factor
cancelled by the eta transformation. This works for every positive
coupling. Exchanging electric and magnetic labels also relates
$\alpha$ to $1/(4\alpha)$. Requiring a fixed point of that exchange
would be an additional assumption.

## Numerical checks and decision

[Calculation](../scripts/phase214_match.py) · [Spatial waves](../data/phase214/waves.csv) ·
[Torus checks](../data/phase214/cycles.csv)

| Trial g | Unit electric flux / wave, continuum | 512 sites | Unit magnetic flux / wave, continuum |
|---:|---:|---:|---:|
| 0.5 | 0.0198944 | 0.0198945 | 12.56637 |
| 1 | 0.0795775 | 0.0795780 | 3.14159 |
| 2 | 0.3183099 | 0.3183119 | 0.78540 |

The periodic difference wave frequency and canonical current bracket
converge to one. The finest relative errors are below 0.000026.
Both torus transformations and the duality test pass within $10^{-12}$
at cutoff 64 for two complex moduli. The electric-only sum is a
negative control. Its discrepancy can be exponentially small at weak
coupling, so a single numerical agreement would be misleading.
The continuum tests allow general compact boson spectra. They do not
assert that each trial coupling embeds into a fixed pair of the earlier
discrete chiral lattices.

**Decision.** The common clock removes the arbitrary sector multiplier
only under full conformal matching. It does not supply the flux lattice
or the transverse realization. No screened physical coupling follows.
No empirical value was used to choose integers.

The most direct next test is to construct the electric shift and its
magnetic counterpart from actual project operators and compute their
pairing and allowed site spacing independently of Maxwell. Require
opposite directions to share a single flux, with the intervening
selection rule derived from the operator algebra. If only their mutual
product is fixed, the normalization remains free.

## Reproduce with Python, NumPy and SciPy

~~~text
python -B scripts/phase214_algebra.py data/phase214
python -B scripts/phase214_match.py data/phase214
~~~
