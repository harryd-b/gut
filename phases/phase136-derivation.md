# Phase 136A - Stability of what, under which evolution?

23 December 2026 | Unrefereed | [Plan](phase136-registration.md)

## Three distinct spaces

1. [SEC-1](phase118-SEC1-energy-column.md) gives the dimensionless
   sector weight q^2/2 + sum j n_j + C_frame. At fixed q the oscillator
   spacing is one, independent of the carrier. Even if one promotes
   weight differences to energy with a common multiplier, no length
   splitting results. This does not equate a modular parameter to time.
2. A primitive geodesic is a stationary length representative. A
   nearby arbitrary loop is generally outside the carrier catalogue.
   Its geometric length exists, but [E1](phase127-invariants.md) does
   not assign an erasure law to such a fluctuation. Tightening it back
   to the geodesic in the same free homotopy class leaves the registered
   length unchanged. Using its untightened length instead gives the
   geometric quadratic form below. A physical assignment of that form
   to the fluctuating loop would be an additional assumption.
3. A surface deformation changes the background. The four-dimensional
   [curvature response](phase122-Q-quadratic.md) and the
   [one-sided filling cost](phase122-X-excitations.md) are defined on
   different variables. No map in these inputs identifies their
   Hessians with the motion of this loop.

## Transverse length Hessian

Use units of curvature -1. Work on the cyclic cover along the axis,
so self-crossings after projection do not impose junction conditions.
In the hyperboloid model a normal displacement u at arclength s gives
(cosh u cosh s, cosh u sinh s, sinh u). Its induced metric is
du^2 + cosh^2(u) ds^2. The deck map shifts s by L. On an oriented
surface the normal is periodic. For a smooth periodic f the length of
the normal graph u = epsilon f is

    integral sqrt(cosh^2(epsilon f) + epsilon^2 (f')^2) ds
    = L + epsilon^2/2 integral ((f')^2 + f^2) ds + O(epsilon^4).

The term f^2 comes from curvature with no potential inserted. For the
arclength L2 norm the Hessian operator is A = -d_s^2 + 1. Its eigenvalues
are 1 + (2 pi n/L)^2, n integer. The lowest is exactly 1. The pair of
first nonconstant modes is doubly degenerate over the reals. Constant
normal motion has length L cosh(u), whereas a small tangential shift
s -> s + epsilon h(s) only reparametrizes the same loop. Its length
stays L. Quotienting reparametrizations therefore leaves n=0 normal
motion intact. Even if only stationary carriers are admitted, A f = 0
has no nonzero periodic solution, so there is no nearby family of
stationary transverse deformations at fixed metric.

## The original geodesic motion

Nearby geodesics satisfy f'' = f in arclength (linearized stationary
equation). The transverse return matrix in (f,f') is

    P(L) = [[cosh L, sinh L], [sinh L, cosh L]].

Its multipliers exp(+L) and exp(-L) are hyperbolic. The exponent per
unit arclength is one in magnitude. Positive static second variation
and an unstable geodesic flow are consistent. Neither is a dynamical
vibration of a string. A periodic Hessian eigenmode solves a different
equation from a Jacobi field.

## Two conditional dynamics with the same static form

**Local inertia.** Postulate a second time variable t, kinetic energy
rho/2 integral (partial_t f)^2 ds and restoring energy kappa/2 times
the length Hessian, with common positive constants. Then
omega_n^2 = (kappa/rho) (1 + (2 pi n/L)^2). The constant displacement
has both stiffness and inertia proportional to L, so their ratio is
constant. Dividing the stiffness by a length-independent *total*
inertia instead changes the kinetic rule. Projecting out the constant
requires an extra constraint. The first nonconstant frequency decreases
with L, which is strictly monotone but in the opposite direction to
a longer-means-heavier proposal. MASS-1(a) alone does not choose a sign.

**Current pairing.** [Phase 131](phase131-results.md) uses the form
S(f,h) = integral f h' ds on boundary profiles modulo constants.
Transporting it to normal displacements on a marked loop needs a
new identification. Moreover the length Hessian is not defined on
that quotient because adding a constant changes it. For a control,
select the mean-zero representative, which is an extra reduction.
On that subspace S(partial_t f,h) = integral (A f) h ds implies
-partial_s partial_t f = A f. The magnitude of the frequency is
k + 1/k with k = 2 pi |n|/L. It is smallest at the allowed k nearest
to 1 in logarithmic distance. Its minimum is at least 2, with equality
when L is an integer multiple of 2 pi. The mode index can switch.
These frequencies and those of local inertia use separate arbitrary
common time units. Comparing their absolute sizes has no meaning.
Neither realizes a derived physical clock, kinetic law or momentum.

## A spectral quantity with no new dynamics

For repetition r the return determinant gives

    sqrt(|det(I-P(rL))|) = 2 sinh(rL/2).

This also follows from the periodic Hessian on a circle of length rL.
Normalize by the free nonconstant modes and retain the explicit length
factor. With x = rL and k_n = 2 pi n/x, the convergent product is

    x product_{n>=1} (1 + 1/k_n^2) = 2 sinh(x/2).

For an elementary verification, discretize with M sites, step h=x/M,
and cyclic shift S. The determinant of (2+h^2)I-S-S^-1 is
4 sinh^2(M asinh(h/2)), by factoring its eigenvalues over the M-th
roots of unity. Its positive square root tends to 2 sinh(x/2).
The zero mode contributes h and the free nonzero factors contribute M
after the square root. Paired factors converge to the product above
since sin(pi n/M) >= 2n/M for n <= M/2 gives a summable log bound.
This normalization asserts no absolute infinite determinant.

Consequently the orbital coefficient L/(2 sinh(rL/2)) in
[Marklof, Theorem 4](https://arxiv.org/pdf/math/0407288#page=25)
is the primitive length divided by this stability factor, using the
trace formula's orientation convention. The full trace also needs the
test function at rL, the remaining orbits and the identity term.
This relates primitive loops to the *surface* Laplacian spectrum.
It does not identify a single orbit with a particle eigenstate.
