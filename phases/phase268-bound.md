# Phase 268 | A constraint on additional field modes

This is a deduction for local Hamiltonians on the lattice. It is
conditional on the assumptions below and uses no choice of record
statistics or exchange rate. It extends the specific reversible
parent estimate in [Phase 266](phase266-results.md).

## Claim

Let the enlarged system have a ground state and a Hamiltonian
$H=\sum_X h_X$ with at most $\nu V$ terms, each bounded by J,
acting on at most s sites within diameter R in cell units. The
numbers J, s, R and $\nu$ are independent of volume. Extra degrees
of freedom in the terms can include independent matter or labels.

Take one component of the local electric flux $D_x$, with norm at
most d. These flux observables commute with one another. Assume
each term conserves the total component, $[h_X,\sum_x D_x]=0$.
This holds for bounded contractible closed plaquette moves in the
present model and for arbitrary diagonal link interactions. Gauss
invariance with mobile matter alone does not imply this assumption.

For a nonzero allowed wavevector q set
$D_q=V^{-1/2}\sum_x e^{iqx}D_x$ and centre it in the chosen ground
state. Use the average spectral measure of $D_q$ and $D_{-q}$
with excitation energies relative to that state. Its total mass
is the connected static power S(q). For every fixed c > 0,

$$
\frac{\mu_q([c|q|,\infty))}{S(q)}
\le \frac{2\nu J s^2 d^2 R^2 |q|}{c S(q)} .
$$

## Proof

Insert a complete energy basis. The first energy moment of this
averaged measure is
$\tfrac12\langle[D_{-q},[H,D_q]]\rangle$.
For each term choose an origin x0 in its support and replace each
Fourier operator in the double commutator by

$$
A_X(q)=V^{-1/2}\sum_{x\in X}
(e^{iqx}-e^{iqx_0})D_x .
$$

Outside terms commute by disjoint support. The constant inside term
commutes with $h_X$ by local conservation and with all fluxes, so
the replacement also works in the outer commutator. Use periodic
distances and Fourier quantization for supports crossing the boundary.
Then $\|A_X\|\le sdR|q|/\sqrt V$. Twice applying the commutator norm
bound gives at most $4J\|A_X\|^2$ per term. Sum and divide by two.
Every energy above the threshold contributes at least $c|q|$ times
its weight. This gives the stated inequality.

## Scope

If the observed electric power tends to a strictly positive constant,
a linear excitation with nonzero limiting speed can have only a
vanishing fraction of this observable's weight. This holds even
when hidden modes mix strongly at microscopic scales. It does not
exclude a light cone for a different observable, establish any
specific exponent or exclude a small linear contribution.

In particular, at zero temperature a candidate ground state with
$S(q)$ proportional to $|q|$ evades the vanishing-fraction conclusion.
Other ways the assumptions could fail include open flux moves ending
on dynamical charges or interactions with no uniform range bound.
None of these possibilities follows just from increasing the number
of labels. The variational spectra in Phase 268 use imaginary parent
time. Applying this bound to a different modular generator requires
checking its locality, ground-state interpretation and conservation
law independently.
