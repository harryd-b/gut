# Phase 164 | Moving geometry and relative measurements

[Protocol](phase164-plan.md). All times below are dimensionless.
The carrier, the boundary construction and the finite controls
are distinct systems. No map between their spatial coordinates
or their clocks is assumed.

## A. Moving the entire spatial frame

On the [163](phase163-derivation.md) carrier write phi_s for the
geodesic flow, P_s f=f composed with phi_(-s), A_0 for the positive
contravariant tensor with weights 1,1,b in the X,H,V frame. Transport
it as A_s=(phi_s)_* A_0. In the transverse plane take the normalized
sum and difference of H,V. The derivative of the flow in that
basis is B=diag(exp(s),exp(-s)). Thus

    A_0 transverse = [[1+b,1-b],[1-b,1+b]] / 2,
    A_s transverse = B A_0 B^T.

A fixed covector (1,0) reads (1+b)exp(2s)/2. A transported covector
B^(-T) p reads exactly p^T A_0 p. For any fixed real p the response
is a constant plus nonnegative multiples of exp(2s) and exp(-2s),
hence convex. Even the mismatched measurement has no nonconstant
periodic return law. Intrinsic lengths between transported markers
are constant by the pushforward isometry.

Volume is preserved, so D_s=-div(A_s grad)=P_s D_0 P_s^(-1),
where A_s acts directly on the differential. Transport the entire
wave law by setting f_s=P_s u_s. Differentiation gives

    (partial_s + X)^2 f_s + D_s f_s = P_s (u_s'' + D_0 u_s).

The right side retains any independent waves originally imposed.
It yields none from the frame change. A pure transported profile
has zero convective derivative. Using partial_s squared on the left
without the drift terms changes the dynamical assumption. The
coefficient b remains arbitrary in the transported positive family.

## B. Can a metric change while the base stays put?

For a scalar divergence-form spatial operator D and multiplication
operators M_f, M_g, direct product differentiation gives

    -[[D,M_f],M_g]/2 = M_{A(df,dg)}.

Suppose a unitary U_s fixes the base multipliers pointwise under
conjugation and D_s=U_s D U_s^*. Take a common invariant smooth
core, or require the commutator identity there and use its bounded
extension for smooth functions on a compact space. Double commutation
then gives exactly the same multiplier for every s, since the
right side is in the fixed base. Local differentials span each
cotangent space, so this recovers the entire unchanged scalar symbol.
Even for an operator-valued response the expectation stays unchanged
in an invariant reference state, although other probes can differ.

This is a conditional extension of [103](phase103-JOIN3c-census-closed.md)
for its canonical base-fixing flows with the stated faithfulness
and gap assumptions. That base is a measured circle. The argument
does not manufacture a spatial D on it or prove its identification
with the three-dimensional carrier. A metric defined by a changing
state on a subalgebra need not satisfy the conjugation hypothesis.

## C. Information curvature and the fixed detector

For positive matrices of unit trace use relative entropy
S(R||rho)=Tr R(log R-log rho). The curvature along a traceless
Hermitian tangent T is

    G_rho(T) = d^2 S(rho+e T || rho)/de^2 at zero
             = sum_ij |T_ij|^2 (log p_i-log p_j)/(p_i-p_j),

in a rho eigenbasis, with diagonal or coincident factor 1/p_i.
Indeed the first derivative is Tr T(log R-log rho) by trace cyclicity
and trace zero. Differentiating log by its resolvent integral gives
the factor integral from zero to infinity of 1/((p_i+t)(p_j+t)).
Conjugation by rho^(is) only changes phases. The full cost is
constant even at finite e. Thus along a modular orbit this cost has
zero time curvature. Curvature in e is a distinguishability measure.
Interpreting it as a kinetic coefficient requires an action.

Extend [148](phase148-clock.md) in the ordered basis 00,01,10,11.
Take diagonal (5,1,1,1)/8, with real entries c in corners 00,11
and 11,00. Both marginals are diag(3/4,1/4). In the even block,

    rho_even = (3/8) I + (1/4) Z + c X,
    d = sqrt(1/16+c^2),     p_+/- = 3/8 +/- d,
    Omega = log(p_+/p_-).

Faithfulness holds for 0 <= c < sqrt(5)/8. Charge Q=Z1-Z2 vanishes
on the even block. Both rho and the tangent Y supported on this
block commute with Q. The whole charge distribution is constant.
All reference states are stationary. Perturb the state, retaining
the reference clock. Write T_s=rho^(is) Y rho^(-is).
Rotation about (c,0,1/4)/d gives its Pauli coefficients

    (sin(Omega s)/(4d), cos(Omega s), -c sin(Omega s)/d).

Partial trace over bit two retains only the Z component z(s).
Hence a fixed first-bit probe has linear response
Tr[(Z tensor I) T_s]=2z(s), and

    G_full = Omega/d,     G_first(s) = (16/3) z(s)^2.

The signed signal obeys z''+Omega^2 z=0. Its squared cost oscillates
at twice that frequency with a constant offset. A co-transported
probe has constant response by cyclicity. Selecting a fixed physical
subsystem is essential. The log eigenvalue gap of the joint clock
supplies the frequency. The local marginal clocks alone give log 3
for every c. There is no second independent time evolution here.

Entanglement can be tested directly. Partial transpose has eigenvalue
1/8-c, excluding separability above 1/8 since transposition preserves
positivity on each product factor. For c at or below 1/8 take weight
4c of the uniform phase average of product vectors
(|0>+exp(i a)|1>)(|0>+exp(-i a)|1>)/2. This contributes c to every
diagonal and exactly the two desired off-diagonals. The remaining
diagonal entries are nonnegative and separable. Thus a separable
reference already supports a nonzero oscillation for 0<c<1/8.
For strict interior c, sufficiently small Y perturbations also stay
separable throughout the orbit by the same construction with an
adjusted phase and amplitude, since all diagonal margins are strict.

One can rewrite the full information cost on this orbit, for c>0,
as (Omega/d)(d/c)^2 times [z^2 + (z'/Omega)^2]. This is a conserved
oscillator form after the generator and detector have been specified.
It recovers the ratio of stiffness to inertia from the given clock.
It cannot independently predict Omega or fix a spatial stiffness.
The charge-only decrement of [135](phase135-clock.md) is constant
in this example for each fixed charge and step. It cannot restore z.

## D. The existing two-window clock

Use the even gap-vector measure rho(w) of [150](phase150-spectrum.md)
with modular angular frequency k=2 pi w. Normalize to unit mass.
The return a(s)=E cos(ks) has a(0)=1, a'(0)=0. Its best squared
single frequency in mean square is M2=E k^2. The residual norm
squared at the vector level is M4-M2^2, also the fourth derivative
mismatch at zero relative to cos(sqrt(M2)s). This is positive for
a continuous density positive on an interval. All needed moments
exist by the exponential tail. The return is strictly below one
at every nonzero time because cos(ks)=1 only on a discrete set.
The result excludes a single undamped oscillator for this probe.
Other observables, damped resonances and dispersion over momenta
are separate questions.
