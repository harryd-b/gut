# Phase 216 | What remains after a winding pair annihilates?

[Plan](phase216-plan.md) · [Phase 215](phase215-results.md)

**One signed winding passes through every cross-section. The original
matter map returns to vacuum.** A compact Maxwell field coupled to
that current retains a unit of electric flux. The project's existing
neutral charge-shift and deck operations can retain a phase, but
leave the sector labels unchanged. Transport alone fixes no energy
per flux unit and gives no prediction for the fine-structure constant.

## A closed matter history

Use a periodic cube of side $L=4$ and the smooth degree-one unit
quaternion map $C$ of [207](../scripts/phase207.py), equal to the
identity outside radius 0.75. Make it periodic using nearest images.
Let $d(t)$ begin at zero and end at $WL$, with derivatives switched
off at the endpoints. Prescribe

$$
U(t,\mathbf x)=C(\mathbf x-d(t)e_x)\,C(\mathbf x)^{-1}.
$$

At half a turn the two supports are disjoint, with degrees +1 and
-1. At either endpoint the product is identically one. This is a
smooth preparation protocol, not a solution for spontaneous pair
production. Its duration can be stretched to make the imposed motion
slow. The matter history is unchanged by electromagnetic gauge
transformations in [161](phase161-equations.md).

Use the normalized target volume current. Replace the spatial x
derivative in the signed density determinant by minus the time
derivative to obtain $J^x$. At fixed time the total degree is zero
by continuity from vacuum. For every periodic section $x=c$ define

$$
P(c)=\int dt\int_{x=c} J^x\,dy\,dz .
$$

Integrating continuity over the intervening slab proves
$P(c_1)=P(c_2)$ since both endpoint densities vanish. At $c=L/2$
the stationary factor is the identity. The moving factor there has
$J^x=\dot d\,\rho_C$, so integration over one full translated period
gives its degree. Thus $P(c)=W$ including through the overlap.
Equivalently, after identifying the time endpoints, this integer
is a degree on a time-y-z three-torus. It belongs to the history,
whereas the spatial degree is zero at every time.

[Transport code](../scripts/phase216.py) · [Spatial slices](../data/phase216/slices.csv) ·
[All sections](../data/phase216/transport.csv)

The calculation uses central differences of the quaternion product,
integrates in displacement along each leg and reduces the transverse
disk by axial symmetry. Conjugating the whole map reverses the volume
sign exactly. The conjugate control uses that identity.

| History | Through x = 0 | Through x = 2 | Exact |
|---|---:|---:|---:|
| One circuit | 0.99999948 | 0.99999955 | 1 |
| Reversed circuit | -0.99999948 | -0.99999955 | -1 |
| Two circuits | 1.99999896 | 1.99999911 | 2 |
| Partial circuit and retracing | 0.00000000 | 0.00000000 | 0 |
| Charge reversal | -0.99999948 | -0.99999955 | -1 |

Across five sections and five histories the largest absolute errors
on grids 16, 32 and 64 were 0.001174, 0.00003882 and 0.000001125
or less. At separation two the two half-box charges were within
0.00000045 of their integers. Maximum sampled net charge on the fine
grid was below $10^{-8}$.

## Can the project store the integer as flux?

In the [117 extension](phase117-ZM1-round1-construction.md) a shift
$T$ changes a site, and the deck operation $Z$ multiplies site $r$
by $\exp(2\pi i r/D)$, with $D=R^2$. The [119 ordering audit](phase119-BIND2c-winding-data.md)
allows different phases for ordered histories. Consider any product
of shifts, clocks and central phases. Commuting the clocks past
the shifts adds only a phase. The resulting translation is the sum
of shifts, which vanishes when creation and annihilation cancel in
each copy. This also holds for arbitrary angles of constant rotations.

For example let $E=T_L^aT_R^a$ and, conditionally, assign the moving
carrier the deck operation $Z_L^{Wa}$. Then

$$
E^{-1}Z_L^{Wa}E=\exp(2\pi i Wa^2/D)Z_L^{Wa}.
$$

Changing the ordering changes the scalar phase. No order moves a
vacuum site to a different site. A winding on a spatial cube has
not been identified with a boundary deck turn. Even granting that
identification, this natural protocol fails the flux test. A scalar
phase could be detected by interference with another history, but
it contributes no sector energy above vacuum.

A finite Fourier transform can interchange a clock and a shift modulo
D. The whole integer lattice rules out that shortcut. $Z^D=1$, while
$E^D$ still moves to a different site. More generally a diagonal
clock has normalizable eigenvectors and a nontrivial bilateral shift
on the integer lattice has none. The two cannot be related by unitary
conjugation there. The argument concerns these zero modes. It does
not exclude other degrees of freedom or an operation that transfers
charge between copies by a separately derived law.

## What the supplied Maxwell field adds

Use rationalized units with $\hbar=c=1$, canonical electric field
and unit-source coupling $g$. Integrate the x component of
$\dot{\mathbf E}=\nabla\times\mathbf B-g\mathbf J$ on a transverse
torus. The curl integrates to zero. Starting from zero field,

$$
\Delta\Phi_E=-gW,\qquad \overline E_x=-gW/L^2.
$$

The sign depends on the chosen outward normal. These are gauge-invariant
field readings. Equivalently with compact connection $B=gA$, choose
the holonomy sign so that the conjugate momentum is $-\Phi_E/g$.
The zero-mode part of the transport operator is multiplication by
$\exp(iW\theta)$ up to a phase, where $\theta$ is the uniform
holonomy coordinate. It is single-valued under $\theta\to\theta+2\pi$
and takes momentum $n$ to $n+W$. For a prescribed drive this follows
by integrating the uniform current in the interaction picture. The
free rotor coordinate evolves linearly in time, so the additional
momentum-dependent factor is diagonal and cannot change the shift.
The compact holonomy is extra information absent from the matter map.

The uniform-field contribution above vacuum is the minimum at that
flux by separating the mean field from its zero-mean fluctuations.
Relative to the first transverse photon of the [213 control](phase213-results.md),

$$
\frac{L^3\overline E_x^2/2}{2\pi/L}
=\frac{g^2}{4\pi}W^2 .
$$

This gives a floor. The imposed motion can radiate and a periodic
box retains radiation. No claim is made that the final state is the
flux ground state, or that a closed external drive supplies zero
work. The coefficient $g$ is still free. Changing the integer source
representation would also change the pump size. The unit result
uses the minimal source convention.

## Does one unit choose the [215](phase215-results.md) shift?

[Operator code](../scripts/phase216_operators.py) · [Deck histories](../data/phase216/deck.csv) ·
[Possible assignments](../data/phase216/shifts.csv) · [Maxwell control](../data/phase216/maxwell.csv)

The code tests 870 ordered deck histories on integer sites and
145 conditional translations across all 29 earlier pairings.
It uses the fine section measurements for the Maxwell floor, with
75 checks across the three pre-existing trial couplings. The exact
integer, rather than quadrature noise, is used for large gauge tests.

Even if one postulates $W\mapsto E^W$, every pairing implements
addition of circuits, reversal and a unit change of electric flux
with magnetic label fixed. At the same $D=12$ one circuit can mean

| Pairing u | Site change | Flux change | Gap in oscillator units |
|---:|---|---:|---:|
| 1 | (1,1) | 1 | 1/12 |
| 7 | (2,2) | 1 | 1/3 |

The two mappings are alternatives, not measured results. A transport
count cannot choose between them. By contrast the net site change of
the actual neutral deck product is (0,0) in both cases.

**Decision.** The geometric pump determines a period of the current.
The missing physical relation is a Hamiltonian cost for storing that
period. Before using another loop count to infer alpha, test whether
the information functional of [209](phase209-results.md) detects a
source-free harmonic electric field on a torus. The original
density-only projection is identical in all such final states.
Any extension must give the harmonic mode and the transverse wave
a common normalization derived independently of Maxwell.

## Reproduction

Run with Python, NumPy and SciPy from the repository root.

~~~text
python -B scripts/phase216.py data/phase216
python -B scripts/phase216_operators.py data/phase216
~~~
