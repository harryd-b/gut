# Phase 163 | A clock, a symmetry, or a separate time?

[Plan](phase163-plan.md). Work on M, the unit tangent bundle of a
closed oriented surface of curvature -1, with Liouville measure.
All conclusions about time here are conditional. [135](phase135-clock.md)
gives a length parameter, while [149](phase149-results.md) leaves
the physical modular algebra open.

## 1. Take the clock identification literally

Write U_s f = f composed with geodesic flow at distance s, X its
skew generator, and t=tau s with tau positive. On arbitrary smooth
scalar initial signals the law is

    tau f_t = X f,     tau^2 f_tt - X^2 f = 0.

The latter has K=tau^2 I and D=-X^2 in the simplest normalization.
Indeed for any time-independent invertible K, testing at t=0 on
every smooth f forces D=-K X^2/tau^2 on that domain. Only the ratio
is fixed. For example a common positive multiplier cancels. The
quadratic form of -X^2 is ||X f||^2. Its symbol is xi(X)^2 and
vanishes on a plane of nonzero transverse covectors. A single
trajectory samples many directions over time. This still gives only
one instantaneous derivative at each point of the three-manifold.

The squared equation allows arbitrary velocity data. The original
law allows exactly X f/tau. The reverse transport branch is an
explicit spurious solution of the squared equation for nonconstant
data. Neither a mass term nor transverse derivatives can be added
to that ratio on the full signal space while preserving the original
law. Restricting data to a constrained subspace changes the argument.

For a normalized holomorphic weight m probe u of [162](phase162-derivation.md),
differentiate its correlation sech(s/2)^(2m) twice and four times.

    <D> = m/2,     <D^2> = m(3m+1)/4,
    ||(D-<D>)u||^2 = m(2m+1)/4.

Here D=-X^2. The strictly positive residual measures the failure
of a single oscillator even after optimizing its squared frequency.
In particular a fit to the initial curvature alone would be misleading.

## 2. Require only a symmetry of the spatial energy

Use the upper half plane with metric (dx^2+dy^2)/y^2 and angle theta
from the horizontal. The unit speed geodesic equation gives

    X = y cos(theta) d_x + y sin(theta) d_y - cos(theta) d_theta,
    V = d_theta,    H = [V,X].

These global fields are divergence free for dx dy dtheta/y^2.
Direct differentiation yields [V,H]=-X and [X,H]=-V. Thus H+V
and H-V are transverse fields with opposite real adjoint rates
under X. Their pushforwards under flow scale as exp(s) and exp(-s)
respectively (the pushforward uses the negative bracket).

Let A be a smooth positive semidefinite contravariant tensor pricing
gradients, with energy integral A(df,df). Require invariance for every
smooth real f and all s. This forces invariance of A itself. Indeed
one can polarize the energy, integrate by parts and equate principal
symbols of the two second-order operators, since volume is preserved.

Expand A in the frame (X,H+V,H-V). Invariance multiplies the two
transverse diagonal coefficients along an orbit by exp(2s) and
exp(-2s). Smooth coefficients are bounded on compact M in both time
directions. Both therefore vanish. Positivity kills each cross term
touching a zero diagonal by the two-by-two minors. This leaves

    A = a X tensor X,    a >= 0,    X a = 0.

The [mixing property](phase142-analysis.md) makes a constant. A
smooth invariant kinetic density is constant by the same argument.
An invariant potential can still add a constant mass squared, of
undetermined size, only in this weaker symmetry test. A conserved
spatial mean charge on unrestricted wave data needs a separate
constraint on its zero mode. No such charge is assigned to these
signals. This proof concerns the leading gradient energy only.

The same transverse obstruction holds for any finite collection
of scalar components transported without internal mixing. Test a
fixed linear combination of components and polarize its symbol.
This rules out recovering transverse speeds by a positive kinetic
matrix mixing ordinary scalar copies. The conclusion also holds
for a pointwise unitary lift on a finite Hermitian bundle with
invariant nonnegative principal symbol. Take the fiber trace first,
then use positivity to infer a zero transverse matrix from zero trace.
Bundle connection terms enter at lower order. Indefinite systems,
gauge constraints before reduction, evolving metrics, nonlocal
operators and a different clock are outside this argument.

## 3. Construct a positive wave control

Now introduce independent wave time T and measure horizontal
displacements with the surface metric and vertical turns with a
relative weight. In curvature units take

    f_TT + D_b f = 0,    D_b = -X^2-H^2-b V^2,    b>0.

This follows by varying half the integral of |f_T|^2 minus the
three gradient squares with weights 1,1,b. It gives positive
conserved energy by integration by parts, three spatial directions
and unconstrained displacement and velocity. The equal-weight
choice b=1 is the Sasaki metric in this frame. All choices preserve
direction rotations. None preserve geodesic transport, since

    [X,D_b] = (1+b)(VH+HV).

The cancellation b=-1 gives an indefinite gradient energy. Thus
even the seemingly natural equal-weight prescription pays a price.

For V u=i m u with u holomorphic, the lower component (X+iH)u
vanishes by the angular expansion in [157](phase157-harmonics.md).
Act with X-iH and use [X,H]=-V to obtain

    -(X^2+H^2)u=m u,      D_b u=(m+b m^2)u.

This gives genuine normal frequencies in T on the compact space,
conditional on that action. More generally in the ladder generated
by u the combination D_(-1) commutes with X and V, so the angular
level n above u has eigenvalue m-m^2+(1+b)(m+n)^2 for D_b.
In particular transport of u immediately populates a different
frequency. Its squared commutator norm is

    ||[X,D_b]u||^2 = (m/2) (1+b)^2 (2m+1)^2.

For reproduction, in a normalized basis e_n choose phases so that
X e_n = a_n e_(n+1) - a_(n-1) e_(n-1), H e_n = i times the same
sum with a plus sign. The lower term vanishes at n=0. The bracket
[X,H]=-V gives 2(a_n^2-a_(n-1)^2)=m+n, hence
a_n=sqrt((n+1)(2m+n))/2. The checks use only interior columns,
avoiding the artificial end of a finite ladder.

Multiplicity in the positive holomorphic subspace is two for m=1
and 2m-1 for m>=2 at genus two. Conjugation supplies negative
weights, paired for a real signal. These are subspace counts,
not the entire spectrum of M. Even when a pattern is a product
of others, its amplitude can be independently specified in this
added linear wave model. That independence is a new assumption.
