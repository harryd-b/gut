# Phase 215 | What fixes the electric to magnetic ratio?

[Plan](phase215-plan.md) · [Flux and photon comparison](phase214-results.md)

**Mixed intersections fix the product, leaving the ratio undetermined.**
Even at one fixed charge radius, two admissible ways to pair the
directions give different electric gaps. A same-type crossing can
distinguish them once the physical electric shift has been identified.
The project has no such identification yet.

All gaps below are in units of the first oscillator gap. Only the
conditional compact Maxwell correspondence of Phase 214 would turn
the electric gap into a model coupling. No experimental constants
enter this calculation.

## 1. Which operators are available?

Use the [117 extension](phase117-ZM1-round1-construction.md) with
$D=R^2$ a positive even integer, so the chiral winding extension
is bosonic. At site $r$ the chiral charge is $q=r/R$, the record
charge is $Q=\sqrt{2\pi}r/R$ and the lowest weight is $r^2/(2D)$.

* The global zero-mode shift $T$ takes $r$ to $r+1$.
* A constant rotation $Z$ acts by $\exp(2\pi i r/D)$, so
  $ZT=\exp(2\pi i/D)TZ$ in a fixed orientation convention.
* A genuine unit target-circle winding has $q/R=1$ and shifts by
  **D sites**. The zero-mode part of this operation is $T^D$.
  Individual sector shifts need not be local winding operators.

Use two copies as in the Phase 214 control, with sites $(r,s)$.
This is an extra assumption. The winding of a boundary circle,
the degree of a spatial map into the three-sphere and magnetic
flux on a periodic cube are different quantities.

In the unrestricted product every one-sided shift is allowed.
The state $(1,0)$ would have fractional chiral weight difference
$1/(2D)$, whereas the flux control requires integer momentum in
oscillator units. A restriction on the allowed pairs is essential.

## 2. A conditional rule built from the actual shifts

Require a one-to-one additive matching of residues modulo winding.
It is necessarily $s=ur$ modulo $D$ with $u$ invertible modulo $D$.
The projector onto it is the average of the first $D$ powers of
$Z_L^{-u}Z_R$. This constructs a possible restriction from available
operations. No existing constraint requires this projector.

Mutual phases match when $u^2=1$ modulo $D$. Matching the full
rotation phase requires $u^2=1$ modulo $2D$, since
$(r^2-s^2)/(2D)$ must be integral. This condition is independent of
representatives for even $D$. For example $D=8,u=3$ passes mutual
pairing and fails the rotation test.

Let $a$ be the smallest positive diagonal shift and $b$ the smallest
positive opposite shift. Directly,

$$
a=D/\gcd(D,u-1),\qquad b=D/\gcd(D,u+1).
$$

For each odd prime power dividing $D$, only one of the consecutive
even integers $u-1,u+1$ contains that prime, and it contains the
whole power. If $2^d$ is the exact power in $D$, one of those
integers has one factor of two and the other has at least $d$
by the rotation condition. Thus $2ab=D$ and $\gcd(a,b)=1$.
Conversely for coprime positive $a,b$ choose $u=1$ modulo $2b$
and $u=-1$ modulo $2a$. The two conditions agree modulo two and
give one solution modulo $2ab$ with the required spin phase.

The generators $E=T_L^a T_R^a$ and $M=T_L^b T_R^{-b}$ span the
allowed pairs. Their determinant has magnitude $2ab=D$, the index
of the constraint. A state reached by $E^nM^m$ has sites
$(an+bm,an-bm)$ and momentum $nm$. Both shifts are primitive in
the paired lattice. Their powers recover the individual windings,

$$
E^b M^a=T_L^D,\qquad E^b M^{-a}=T_R^D .
$$

The separate chiral winding fractions of E and M have magnitudes
$1/(2b)$ and $1/(2a)$. Requiring either to be a genuine single-copy
winding would therefore exclude this entire construction. Requiring
both to be primitive separately in each chiral lattice forces $a=b=1$,
an extra assumption. The resulting pair energy costs are

$$
A_E=a^2/D=a/(2b),\qquad A_M=b^2/D=b/(2a),\qquad A_E A_M=1/4 .
$$

The product of the two gaps follows from the proposed Phase 214 matching.
The original surface intersections alone do not even fix the absolute
normalization of an unknown pair of charges.

## 3. What the earlier observations see

For signed intersection $K$, [105 E7](phase105-entry7-class-crossing.md)
gives $Q_1Q_2K$. In units of $2\pi$, one chiral component therefore
has mixed reading $K/2$ and same-type readings $K A_E,K A_M$.
The opposite component reverses the sign of the magnetic site.
Exponentiating the mixed reading leaves parity. Subtracting the
two chiral exponents gives $K$ in turns, hence a trivial phase.
The bare shifts E and M themselves commute. The nontrivial single
phase uses a clock operator and a shift, as in [129](phase129-results.md).
These are different tests.

Fusion, reversal and the ordered mutual terms of
[119](phase119-BIND2c-winding-data.md) retain the same product for
fixed transport counts. The [133](phase133-results.md) primitive
paths exhibit several integer crossings without choosing a unit gap.
For a known electric carrier, the individual E1 erasure rate divided
by length is $Q_E^2/(2\pi)=A_E$. This is a discriminator, provided
the carrier and its charge are independently assigned. Computing
that rate after choosing $a$ and $R$ simply returns the input.

## 4. Fixed-radius counterexample

At $D=12$, compare two pairings. The radius and each copy's entire
operator inventory are identical. The restriction on pairs differs.

| Pairing u | E sites | M sites | Electric gap | Magnetic gap | Single mixed reading at K = 1, turns |
|---:|---|---|---:|---:|---:|
| 1 | (1,1) | (6,-6) | 1/12 | 3 | 1/2 |
| 7 | (2,2) | (3,-3) | 1/3 | 3/4 | 1/2 |

The factor of four in electric cost survives the common clock.
These examples differ by more than swapping the names of E and M.
Correctly labelled same-type data could tell them apart. Neither
has been selected by a derived physical detector.

If one insists on diagonal matching, $a=1$ and $b=D/2$, leaving
$A_E=1/D$ for every even $D$. Exchanging the two shifts maps $u$
to $-u$ and interchanges their costs. Demanding this exchange be an
energy-preserving symmetry of the same model would require $a=b$,
hence $D=2$ and $A_E=1/2$. Mere reversibility or orientation reversal
does not demand that extra symmetry.

## 5. Checks and limits

[Integer tests](../scripts/phase215.py) · [Audit](../data/phase215/audit.csv) ·
[Pairings](../data/phase215/models.csv) · [Crossings](../data/phase215/crossings.csv)

For even D from 2 through 24 there are 63 invertible residue maps.
29 pass the rotation test. Exact rational arithmetic checks the site
rules, gaps and momentum on signed grids and compares 406 mixed
readings using the 14 distinct path records in [133](../data/phase133.csv).
The general argument above does not depend on the scan endpoints.

[Operator test](../scripts/phase215_operators.py) · [Errors](../data/phase215/operators.csv)

On the finite residue spaces the matching tensor is invariant under
the paired discrete Fourier and opposite spin-phase actions to within
$4\times10^{-13}$. Paired shifts preserve the projected states, while
a single one-sided site shift moves them entirely outside. Reduction
modulo D tests the algebra of residues only. Full winding translations
remain distinct on the infinite lattice. These checks do not prove
a local four-dimensional gauge theory or classify all possible pairings.

## Decision for the coupling

No unique physical alpha follows. The most direct next question is
whether transporting an existing unit winding around a periodic cycle
actually implements a specific paired electric shift. Require a
gauge-invariant transport on a neutral pair, track the net flux after
annihilation, and compare its action on the project sectors with the
one-sided winding and joint shifts above. Merely defining the current
to increment a chosen site would assume the missing identification.
Even a successful shift identification must still fix its gap in the
same units as a transverse photon.

## Reproduction

Run from the repository root with Python and NumPy in this order.

~~~text
python -B scripts/phase215.py data/phase215
python -B scripts/phase215_operators.py data/phase215
~~~
