# Phase 131 follow-up - Does the finite span survive modular transport?

23 December 2026 | Unrefereed | [Construction](phase131-results.md)

**No nonzero finite-dimensional space of continuous circle profiles
modulo constants is invariant under even one nontrivial hyperbolic
Mobius pullback.** This covers the smooth plateau span in Phase 131
when the action on labels is the geometric reparametrization used in
[E6](phase105-entry6-joint-arena.md). Scalar implementation phases
have no effect on labels.

Let h have attracting point a and repelling point b, taking the inverse
if the pullback convention requires it. Write T[f] = [f composed with h].
The oscillation norm max f minus min f is well defined on real profiles
modulo constants. Since h is onto, T is an isometry.

Suppose a finite-dimensional invariant subspace contains [f]. Its forward
orbit is bounded, so some subsequence with indices tending to infinity
converges in oscillation norm. Fix x0 distinct from b and subtract the
value at x0 from every representative. This turns convergence into
uniform convergence because the sup norm of an anchored difference
is bounded by its oscillation.

For every x distinct from b the anchored functions converge pointwise to
f(a) minus f(a), hence zero. Indeed in coordinates taking b to infinity
and a to zero, h acts by multiplication by a positive number below one.
The uniform limit is continuous, hence zero also at b. The conserved
oscillation is therefore zero. This forces [f] = 0, proving the claim.

The result rules out an autonomous finite set of these smooth linear
labels under that flow, including a single canonical pair. It leaves
their transported commutators intact because change of variables
preserves the integral of f dh for orientation-preserving maps.
It does not rule out a moving span, a quotient of a larger space,
singular profiles, or dynamics with a different action. In particular,
it gives no bound on genus.

A sharper next question is whether an invariant finite quotient can
carry the same pairing. For any linear quotient on which the original
bilinear form descends unchanged, the kernel must pair to zero with
every label. On the full smooth space modulo constants that radical is
zero. For a nonconstant smooth f, taking h = f' gives integral f dh
equal to minus the integral of (f') squared, strictly negative.
Consequently a finite quotient preserving every current pairing is
impossible too. A viable reduction would have to justify a restricted
set of probes or relations independently of the chosen marking.
