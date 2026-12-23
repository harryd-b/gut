# Phase 144 | Which correlations suffice?

Unrefereed. [Plan](phase144-plan.md) and [operation audit](phase144-audit.md).
Fix a marked curvature -1 closed surface, real smooth closed one-forms,
the complete signed periods and the normalized measure from [142](phase142-analysis.md).
F=H+XJf, with H the harmonic signal fixed by the periods, J the lift,
X the geodesic generator and f mean-zero. The record uses absolute
powers, with the angular mean counted once.

## All distances

The velocity flip R satisfies RF=-F and R U_s=U_(-s) R. It acts by
(-1)^k on the pair of angular weights +/-k. Unitarity gives

    C(s) = <F,U_s F> = -<U_(s/2) F,R U_(s/2) F>
         = sum_{k>=0} (-1)^(k+1) B_k(s/2).

The sum is absolutely convergent by Parseval. At s=0 only k=1
contributes. By stationarity and zero mean, the variance V of the
integrated reading satisfies V(0)=V'(0)=0 and V''=2C. Thus either
entire curve determines the other. The long-distance slope alone
only reads the harmonic part.

For the converse, [143 orthogonality](phase143-analysis.md) removes
the mixed correlations. The harmonic contribution is ||H||^2 sech^2(s/2).
Writing h(s)=<Jf,U_s Jf>, the remainder is -h'' by skew-adjointness.
Two matched curves imply identical h because h is even and has zero
limit by mixing. The [143 inverse proof](phase143-paths.md) applies.
In detail, evolution of the second scalar by heat gives a bounded
radial heat solution on the disk by angular averaging. Smoothness at
the centre and the growing strict supersolution exp(3t) cosh r ensure
uniqueness on finite time intervals. Evaluation at the centre gives
the Laplace sum of the squared real eigenspace norms. The levels are
discrete and these weights summable, so the first unequal weight would
contradict equality at large heat time. Within a multiple level, the
spherical average acts as a scalar. Rotations at either end of a
rotated translation drop out for lifted scalars. Differentiating both
ends and Fourier projecting therefore fixes every exact band power
from the weights. This proves the four-way equivalence in the plan.
It is an information statement. There is no assumed physical heat flow.

## Independent finite-level check

Write lambda for a positive eigenvalue and D_lambda for a unit-RMS
exact signal. Its correlation and integrated variance are

    c_lambda(s) = -2 A_lambda''(s)/lambda,
    v_lambda(s) = 4 (1-A_lambda(s))/lambda,

where A is the [140 radial response](phase140-results.md).
On putting z=cosh(s)-1 in the radial equation the Taylor coefficients
of A about z=0 obey a_0=1 and

    a_(n+1) = -(lambda+n(n+1)) a_n / (2(n+1)^2).

Consequently the s^(2n) coefficient of c_lambda is a polynomial of
degree n with nonzero leading term. In particular

    c_lambda = 1 - (3 lambda + 2) s^2 / 8
                 + (5 lambda^2 + lower-degree terms) s^4 / 192 + O(s^6).

For N known distinct levels, equality of derivatives through order
2(N-1) recovers the first N moments of the exact-signal powers by a
triangular system. The Vandermonde matrix is invertible. This proof
does not pass to arbitrary infinite moment sequences. Almost coincident
eigenvalues also make numerical inversion poorly conditioned.

## Explicit reversal tests

Use unit-RMS orthogonal signals and divide H plus the exact part by
sqrt(2). For an arc cos(t)D_i+sin(t)D_j the new C minus the original
is sin^2(t)(c_j-c_i)/2. Different levels first change C at order two
and V at order four. A repeated level allows the entire reversal. The
straight interpolation (1-2t/pi)D_i also reverses but loses norm.

For a<b<c take the exact part

    cos(t)D_b + sin(t) [sqrt(p)D_a + sqrt(1-p)D_c],
    p=(c-b)/(c-a),   0 <= t <= pi.

The squared weights sum to one, with first moment b throughout. The
second moment rises by (b-a)(c-b) sin^2(t). Hence C first changes at
order four with coefficient 5(b-a)(c-b) sin^2(t)/384. V first changes
at order six, with that coefficient divided by 15. No discontinuity
occurs when the middle amplitude passes through zero. The first
moment is a trial constraint with no established physical energy unit.

**When fewer constraints suffice.** A pure lowest level cannot mix
upwards at fixed norm and first moment if no lower level is available.
The analogous maximum statement needs a genuine upper cutoff. For a
pure level anywhere, also fixing the second moment forces the
nonnegative mean square deviation from that level to remain zero.
This protects a nonzero real sign only for a simple level in a fixed
basis, conditional on those constraints. With general finite supports
and fewer independent moment rows than levels there are null directions
at strictly positive weights. Small perturbations preserve positivity.
Reaching zero for a specified coordinate requires a feasible endpoint,
equivalently that the normalized moments lie in the convex hull of
the remaining moment vectors. When feasible, interpolate squared
weights to that endpoint, take continuous square roots and return
with just the chosen sign reversed. No such argument licenses
the path as a physical interaction.
