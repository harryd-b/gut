# Phase 161 | One action for charge and mass

[Registration](phase161-plan.md). Use signature (+---) and c=ℏ=1.
This is a conditional benchmark motivated by the two amplitudes of
[159](phase159-results.md). It is not a derivation from the metric.
Related work couples a vector meson to winding in
[Sutcliffe's model](https://doi.org/10.1103/PhysRevD.79.085014)
and in the [vector BPS model](https://arxiv.org/abs/1208.2465).
The benchmark here uses a massless Maxwell field, a quadratic sigma
term and no scalar potential. No novelty claim is intended.

## Why change the physical configuration space?

On a contractible real amplitude space a smooth closed target
three-form is exact. Its pullback integrates to zero on compactified
space. More generally an identically conserved regular local current
gives the same total charge along any smooth interpolating history
with zero flux at infinity, by the divergence theorem. For compactly
supported data continuously scalable to the vacuum through admissible
histories, that charge is the vacuum charge. A Maxwell polarization
current ∂_ν P^{νμ} also gives only a boundary term if P is smooth
and antisymmetric. A nonvanishing asymptotic flux or an internal
boundary would require a separate check. These statements do not
exclude on-shell Noether charges of other dynamics. The [160 test](phase160-interaction.md)
already excludes the additive helicity assignment in Einstein scattering.

The normalized Stokes map loses its definition at a regular wave zero.
Its lift-dependent density is unsuitable for local gauging as shown
in [158](phase158-results.md). Now explicitly postulate a nonvanishing
unit pair of complex amplitudes Z, or four real components U with
U·U=1. All phases, including the common phase, are physical.
Assume a fixed internal target frame and a fixed vacuum at infinity.
There is no derivation of these conditions from a choice of transverse
polarization frame or a modular clock.

## Local source

Write B for the pullback of the volume form of the unit S³ divided
by 2π², with orientation chosen below. Its dual current J obeys
∂_μ J^μ=0 identically because the target three-form is closed.
The integral of J⁰ over a spatial slice is the integer degree.
Use the action density

    L = f² ∂_μ U·∂^μ U / 2 − F_μν F^μν / 4 − g A_μ J^μ.

Here f>0 has mass dimension one and g is dimensionless. Every U
component is invariant under A→A+dλ. The action changes by a boundary
term. This is ordinary small Maxwell gauge invariance with standard
decay. It does not gauge away the common phase of Z. Expanding near
a constant vacuum, J starts at cubic order in derivatives of the
three tangent fluctuations. There is no elementary Maxwell charge
on the perturbative modes. Maxwell's equation ∂_μ F^μν=g J^ν gives
charge g times degree. Neither the existence nor magnitude of g
follows from topology. The orientation reversal U=(u₀,u)→(u₀,−u)
together with A→−A is an exact conjugation. To keep charge even
under spatial parity, let u be an internal pseudoscalar triplet,
so that the domain and target orientation reversals cancel.
This parity assignment is another assumption.

## Radial reduction

Take U=(cos F(r), σ r̂ sin F(r)), σ=±1, and choose the volume
orientation such that decreasing F from π to zero gives charge
σg. In spherical symmetry the fraction inside radius r is

    q(F) = 1 − (F − sin F cos F)/π,
    q_F = −2 sin² F / π,     q_FF = −2 sin(2F)/π.

The density is σg q_F F_r/(4πr²), the electric field is
σg q/(4πr²) radially and A₀ vanishes at infinity. The static
current has no spatial part. Solve Gauss's law first. The topological
coupling is metric independent in form notation. Count the electrostatic
energy once, without adding another source times potential term.
With x=r/ℓ, ℓ=|g|/(4π f), the rest energy in units of |g|f/2 is

    I = I₂ + I_C
      = ∫ [x² F'² + 2 sin² F + q²/x²] dx.

Primes on F denote x derivatives. The two terms scale as s and
1/s under F(x/s). In the absence of the electric coupling there
is no finite-size balance. Radial stationarity gives

    (x² F')' = sin(2F) + q q_F/x².

The ansatz is invariant under diagonal spatial and internal rotations.
At a symmetric configuration any first variation equals its average
over this compact group, so an exact smooth radial stationary solution
is stationary also against unrestricted first-order variations.
This is not a second-variation result. In log radius y=log x and
V=dF/dy impose V=F−π at the inner end and V=−2F at the outer end,
using the leading regular and decaying powers. Include 1/x_max
as the leading exterior electric energy and 2 x_max F_max²
for the scalar tail. For the second charge moment the leading
exterior correction is x_max² F_max³/π. Compare a smooth trial
F=2 atan[1/(x sqrt(1+x²))] after optimizing its size.

## Stability tests fixed before the calculation

For a radial perturbation η vanishing at both ends, half the second
variation is the integral of x²η'² + W η², with
W=2 cos(2F)+(q_F²+q q_FF)/x². The operator H=−∂x x² ∂x+W
has a useful exact check. For u=−xF', differentiating the residual
on F(x/s) gives H u=−2 q q_F/x². For any strictly decreasing solution
between π and zero, u>0 and H u≥0. Integration by parts then rewrites
the form as ∫ [x²u²((η/u)')²+(Hu/u)η²] dx for compactly supported η.
This conditional positivity argument is independent of grid eigenvalues.
Check the lowest eigenvalue on log grids using ψ=√x η with Dirichlet
ends. The transformed operator is −∂y²+1/4+W.

For volume-preserving stretch diag(t^(-1/2),t^(-1/2),t), spherical
averaging multiplies the gradient energy by (2t+t^(-2))/3. The Coulomb
double integral scales by the mean inverse stretch of pair separations,
∫₀¹ [(1−v²)/t+t²v²]^(−1/2) dv. Reoptimize overall size for each.
In a spherical equilibrium the integrated spatial stress is isotropic.
Its trace is E_C−E₂. At virial balance the integrated stress vanishes,
so Lorentz boosting the localized solution gives E=γM, P=γMv with
M the static energy. This is a stress consistency check conditional
on a true stationary solution, not measured electron inertia.
