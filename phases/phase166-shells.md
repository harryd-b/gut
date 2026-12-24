# Phase 166 | Can angular winding evade the radial bound?

Supplementary comparison after the registered tests. Use the same
[energy and units](phase166-derivation.md). Take

    U(x,Omega) = (cos F(x), sin F(x) n_x(Omega)),

with F running from pi to zero and strictly between the poles at
every finite positive radius. Each n_x is a smooth sphere map. Its
degree B is constant by continuity, even if the map varies with x.
Use positive B by conjugating if needed. No angular symmetry of the
charge density is required.

The degree inside a sphere is B q(F(x)). In the volume pullback the
radial derivative of n_x drops out because dF is radial. Gauss's
law and the squared-mean inequality on each sphere bound electric
energy below by that of the radial field with this flux. The angular
gradient integral of n_x is at least 8 pi B. Indeed the sum of the
two squared singular values bounds twice the absolute area Jacobian,
whose integral is at least 4 pi B. Dropping the extra positive
radial derivative energy of n_x gives

    2 H/(|g| f) >= integral [x^2 F'^2 + 2 B sin^2 F + B^2 q(F)^2/x^2] dx.

Set x=B t and G(t)=F(B t). For the unit hedgehog functional I_1
of 161 this becomes

    2 H/(|g| f) >= B I_1[G] + 2 B (B-1) integral sin^2 G dt.

The first term is the limiting cost of B separated ordinary unit
hedgehogs with profile G. The second is strictly positive for B>1.
The competitors can be smoothed at the origin and cut off at large
radius with arbitrarily small energy error for the smooth localized
profiles considered here. Near zero the radial angle differs from
pi by O(x), so the gradient and Coulomb costs of a regular inner
interpolation vanish. At infinity the gradient cutoff term is
controlled by the tail integral of sin^2 F and the Coulomb term by
the inverse cutoff radius. After smoothing, place the supports far
enough apart to make the Coulomb cross terms smaller than the
remaining energy difference.

Thus every such B>1 configuration has a lower-energy separated
competitor. This includes radius-dependent angular rearrangements.
It does not exclude metastability, and the infimum of the difference
has not been bounded uniformly away from zero.

For B=1, replacing n_x by a fixed ordinary angular direction can
only lower or preserve energy. Equality requires radially constant
n_x, equal singular values of the angular derivative and a radial
electric field uniform on spheres. For a nonconstant smooth profile
the flux density then requires a constant angular Jacobian, giving
a sphere isometry. This comparison alone does not prove uniqueness
of a radial stationary profile.

A candidate for energetically bound higher charge must escape both
this class and the [multiple radial turn test](phase166-derivation.md).
Examples still open include a polar angle varying over each sphere
or multiple centers. No new field interaction has been introduced.
