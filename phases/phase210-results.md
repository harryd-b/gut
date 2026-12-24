# Phase 210 | Does the framework predict the fine-structure constant?

[Plan](phase210-plan.md) · [Static identity](phase209-results.md)

**No unique value follows.** At fixed charge assignment and fixed wave
clock the adopted information measurements admit a continuum of physical
interaction strengths. Even identifying the current twist with a
fermionic rotation leaves this freedom. We stopped before fitting or
comparing numbers to the experimental target.

## Observable and conventions

Let $W$ be integer degree and assign record charge $Q_* W$. Use physical
length for the line coordinate, and let $\lambda$ convert the averaged
translation mean to energy in units of $\hbar c$. The dimensionless
quantity under test for two opposite unit cores is

$$
A=-\lim_{d\to\infty}\frac{V_{+-}^{\rm electric}(d)}{\hbar c/d}
=\lambda Q_*^2/2=\pi\lambda q_*^2,\qquad q_*=Q_*/\sqrt{2\pi}.
$$

The equality uses the conditional Phase 209 readout. The two charge
conventions give the same answer by [118](phase118-UNIT1-reconciliation.md).
Changing the ruler, or rescaling all energies and frequencies together,
also leaves the ratio invariant. For example the chart $s'=b s$ gives
$j'=j/b$ and $P'=P/b$, requiring the compensating factor $b$ when
converting back to physical energy. That freedom cannot change $A$.

[Longo's half-line formula, Theorem 4.7](https://arxiv.org/pdf/1809.03358#page=29)
fixes the slope difference to $2\pi P$ in its own current normalization.
It does not assert that the angular average of those readings generates
time translations of a three-dimensional system.

## Counterexample at fixed reference dynamics

Keep the same compact maps, charge assignment, fusion, erasure rates,
modular observations and sharp projections. For each positive $\lambda$
take the proposed static energy $\lambda\hbar c\,\overline P$.
All those observations are functions of the supplied state and are
unchanged. The free sigma wave of [208](phase208-results.md) is a
reference with $\omega=c|k|$ on the constant vacuum. The added energy
is quadratic in the winding density, which begins at cubic order in
the tangent fluctuations, so it leaves that linear dispersion alone.
For the comparison assume quantization of a free mode, $E=\hbar\omega$,
and the same physical time and spatial metric in both tests. This grants
a common clock even though [186](phase186-results.md) found that mere
conservation and overlap agreement leave more freedom.

An explicit local control shows why matching speeds cannot fix the
ratio. In natural units write the vector part of the supplied
[161 action](phase161-equations.md) as

$$
-\frac Z4 F_{\mu\nu}F^{\mu\nu}-A_\mu J_W^\mu,\qquad Z>0 .
$$

Fix the unit source and gauge potential convention. The equations
$Z\partial_\mu F^{\mu\nu}=J_W^\nu$ conserve the same winding, with
identical source-free wave speed at every $Z$. Canonical normalization
$A_c=\sqrt Z A$ gives $g=1/\sqrt Z$ and $A_{\rm static}=1/(4\pi Z)$.
Choosing $Z=1/(2\pi\lambda Q_*^2)$ realizes every positive coefficient
above. A field redefinition transports the source too and keeps the
ratio unchanged. Varying $Z$ at fixed source changes the interaction.
This control supplies a vector field explicitly. It demonstrates
freedom even in the earlier completion, without deriving that field.

These are different possible dynamics on the same trial data. Their
relaxed sizes, energies and trajectories need not coincide. No claim
is made that they satisfy measured electron properties or define a
quantum completion. No constraint in the readout fixes the coefficient
of the physical Hamiltonian relative to the independent wave.

## Charge and spin audit

The [117 construction](phase117-ZM1-round1-construction.md) allows
$q_*=m/R$ for integer site $m$ and radius $R$. Additivity requires
a homomorphism from degree to the lattice. Surjectivity would force
$|m|=1$ but needs an additional identification of the two charge
groups. Even granting that, the lattice spacing remains an input.

The unframed [current twist](phase127-invariants.md) is
$\exp(\pm i Q_*^2/2)=\exp(\pm i\pi q_*^2)$. The odd
[rotor sign](phase195-results.md) is a choice on a different
configuration space. If we demand equality to $-1$, then
$q_*^2=1,3,5,\ldots$. This would exclude the proposal $Q_*=1$
with that extra equality, and leave $A=\pi\lambda(2j+1)$ for
nonnegative integer $j$. For example $R=1,m=1$ satisfies the sign
condition for both energy assignments below. A whole-lattice locality
condition might restrict other sites. The continuous example already
works with one fixed lattice. The [sampled sites](../data/phase210/lattices.csv)
are controls, not a list of viable particle spectra.

## Numerical test

[Code](../scripts/phase210.py) · [All 60 comparisons](../data/phase210/ratios.csv)

Recompute the signed overlap of compact cores from plane densities,
with no measured electromagnetic input. Self terms cancel in the
half-difference of equal and opposite interactions. A synthetic
sign-even inverse-distance term checks that cancellation. A separate
long-range sign-odd force would contaminate the test. None is included.
The [207 sigma tails](phase207-results.md) where present have a
subleading inverse-fourth-power force. These are static source tests.

For $k=1/d$ discretize a periodic free reference wave of length
$2\pi d$ separately from the infinite-space core calculation. The
nearest-neighbour frequency is $\sin(\pi/N)/(\pi/N)d^{-1}$.
Check the interaction independently by averaging the exterior Maxwell
potential over a shell. At $d=32$ with 512 grid points we obtain

| Record charge | $\lambda$ | Ratio to grid wave | Continuum ratio |
|---|---:|---:|---:|
| $1$ | 1 | 0.50000314 | 1/2 |
| $1$ | 2 | 1.00000627 | 1 |
| $\sqrt{2\pi}$ | 1 | 3.14161237 | $\pi$ |
| $\sqrt{2\pi}$ | 2 | 6.28322473 | $2\pi$ |

These are counterexamples chosen for simple arithmetic. Doubling the
strength at fixed reference wave doubles the result at every separation
from 2 through 32. The relative grid correction falls from about
$10^{-4}$ to $6.3\times10^{-6}$. The analytic freedom holds for
arbitrarily close positive coefficients as well.

## Can modular dynamics remove the freedom?

Two right half-line dilations about different endpoints compose, with
opposite modular parameters, to a translation on a single line. In
the [149 convention](phase149-response.md) their maps are
$D_a(u)s=a+e^{-2\pi u}(s-a)$ and
$D_a(u)D_b(-u)s=s+(1-e^{-2\pi u})(a-b)$.

There is a compatibility test before making this a physical clock.
The plane readings of any one instantaneous density obey
$j_{-n}(s)=j_n(-s)$. Translating every line by the same amount $v$
would require $j_n(-s+v)=j_n(-s-v)$ everywhere. A nonzero compact
profile cannot do this for $v\ne0$. An actual spatial displacement $a$
shifts by $n\cdot a$, reversing sign on the opposite view, and passes.

For neutral data $h_{-n}(s)=-h_n(-s)$ as well. The line symplectic
pairing $\int h_n k'_n ds$ reverses sign on reversing the view.
Its uniformly averaged pullback vanishes although the quadratic
translation mean is positive. Thus simply adding independent chiral
generators with identical handedness fails to give canonical dynamics
on this restricted set of profiles. This rules out that construction
only. The full algebra could require conjugate data beyond density.

[Access code](../scripts/phase210_access.py) · [Opposite views](../data/phase210/access.csv) ·
[Slabs](../data/phase210/slabs.csv)

For a neutral pair of compact polynomial balls on three paired axes,
the same line shift of 0.25 gives a relative reflection error of 1.014
while a spatial translation gives zero. The single pairing 0.49107
cancels to within $2\times10^{-17}$ after pairing directions.
Sharp and box-smoothed readings both add on adjacent slabs. Only the
sharp one gives zero in the empty exterior slab from 1 to 1.25 where
smoothing leaks 0.00022107. Within translation-invariant positive
normalized convolutions, exact support for arbitrarily localized
sources forces the kernel to be concentrated at zero. Even granting
this extra detector assumption leaves both $\lambda$ cases intact.

## Decision

This is a classical coefficient. No charged quantum spectrum or
vacuum-polarization matching has been derived. Identifying it with
the [Thomson-limit coupling](https://pdg.lbl.gov/2013/reviews/rpp2013-rev-standard-model.pdf)
would be another assumption. Phase 195 used recoil data as input and
cannot serve as independent calibration. No running scale was fitted.

The next useful question is whether the existing winding current
supplies a second observable conjugate to the projected density.
Test the projected normal current using continuity and the existing
canonical brackets. Require a nondegenerate pairing, compatibility of
opposite views and a fixed normalization relative to a free wave.
A continuity equation alone cannot fix a kinetic coefficient.

## Reproduce with NumPy and SciPy

~~~text
python -B scripts/phase210.py data/phase210
python -B scripts/phase210_access.py data/phase210
~~~
