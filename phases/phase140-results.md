# Phase 140 | What geometry gives us before assuming a field law

23 December 2026. Unrefereed. [Registration](phase140-registration.md)
and [derivation](phase140-geometry.md).

**Result.** For one real scalar modulo constants, full disk symmetry
fixes the relative quadratic weights of the Phase 137 oscillator
profile. The surface itself also carries integer direction modes.
Neither construction identifies the integers as temporal frequencies
of a particle. The two circles have different transformation laws.

## Independent checks

Run from the repository root with NumPy and SciPy, assertions enabled

    python -B scripts/phase140_disk.py --out data/phase140.csv

The [130 rows](../data/phase140.csv) cover 13 shapes, four side maps
and a rotation per shape, each with the real parts of z and of
z + 0.4 i z^2 + (-0.2+0.1 i) z^4. The [script](../scripts/phase140_disk.py)
uses 128 radial quadrature nodes and 1024 interior angles independently
of 4096 boundary samples. The maximum relative discrepancy between
interior energy, boundary sum and original energy was below 7.5e-13.
The pure first mode matched the predicted redistribution in all cases.
Rotations preserved the weights. For the 52 side maps the first plane
retained 1.47 to 5.23 percent, while the largest contribution moved
to indices 4 through 8. Replacing k with k^2 gave 7.75 to 15.52 times
the original pure-mode value. The latter is a rotation observable
with a different purpose. These are deterministic checks in a model.

## Follow-up | Is there a persistent oscillation on the surface?

The [direction calculation](phase140-directions.md) suggests an exact
check beyond the registration. Let -div grad f = lambda f on the closed
curvature -1 surface. Average f after following every unit direction
from x for distance s. Lift x and f to the disk. Even after geodesics
wrap, this is the mean over initial angles, with multiplicities.
In polar coordinates the metric is ds^2 + sinh^2(s) dtheta^2.
The angular second derivative integrates to zero in the Laplacian.
The mean therefore equals f(x) A(s), where

    A'' + coth(s) A' + lambda A = 0,    A(0)=1, A'(0)=0.

Uniqueness at zero follows by integrating (sinh(s) A')' =
-lambda sinh(s) A. For a difference with zero initial data its
supremum on [0,r] is bounded by itself times lambda r^2/2 using
(cosh s-1)/sinh s <= s. Take r small and continue by ordinary
uniqueness. This also handles nodes of f. The expansion begins

    A = 1 - lambda s^2/4 + lambda (lambda+2/3) s^4/64 + O(s^6).

For every lambda > 0 the mean decays to zero. Indeed for s >= 1,
E=(A'^2+lambda A^2)/2 has derivative -coth(s) A'^2. Hence A and A'
are bounded, A' is square integrable and A'' bounded. Thus A' tends
to zero (otherwise bounded slope gives disjoint intervals with a
fixed positive cost). If E had a positive limit, A would approach
a nonzero constant of fixed sign and the equation would force A''
toward a nonzero constant, impossible. For lambda=0 the mean is one.

There is a precise oscillation threshold. With Y=sqrt(sinh s) A,

    Y'' + [lambda - 1/4 + 1/(4 sinh^2 s)] Y = 0.

For lambda > 1/4 put b=sqrt(lambda-1/4). The unwrapped angle of
(Y', bY) has derivative b + b Y^2/(4 sinh^2(s)(Y'^2+b^2 Y^2)).
The correction is integrable from 1 onward. Thus the mean oscillates
with asymptotic angular frequency b per unit distance while decaying.
For 0 < lambda < 1/4 the bracket is eventually negative. Two zeros
there are impossible by multiplying by Y and integrating between them.
At equality A need not be inferred from a frequency limit. For s>=1
write q=1/(4 sinh^2 s). If Y vanishes at a>=1 and again at c>a, then

    integral_a^c Y'^2 = integral_a^c q Y^2
        <= integral_a^c Y'^2 times integral_a^c (s-a) q(s) ds.

The multiplier is below one since q(s) <= 2 exp(-2s) there.
This rules out repeated late zeros at threshold too.

This calculation concerns the direction-averaged signal. Transport
retains the full directional data. No dissipation or instability of
a physical particle has been inferred. The lambda values belong to
the surface spectrum. No measured particle or four-dimensional field
has been assigned to them.

## Implication for selection

A geometry-dependent oscillation scale now follows conditionally for
a scalar probe above threshold. Choosing the scalar field, its
multiplicity, a physical time and its quantum preparation remain
separate assumptions. The next discriminating test is to recover
surface eigenvalues independently on the Phase 126 geometries and
compare the predicted response with direct geodesic averaging.
The observable should be fixed before considering particle labels.
