# Phase 161 | Supplementary slow-rotation control

Added after the radial and angular tests. This is a classical
zero-angular-velocity coefficient, not an assumption of spin 1/2
or an exact radiating solution. Use the same action and sign pair.
Exclude all measured electron parameters from the computation.

Let the spherical texture rotate rigidly with angular velocity Ω.
For nonzero volume density its pulled-back current follows the material
velocity Ω×r by the chain rule, with extension by continuity. For
signed total electric charge Q the dipole is μ=Q Ω ⟨r²⟩/3.
At first order the scalar kinetic term gives angular momentum I_s Ω,

    I_s = (8π/3) f² ℓ³ ∫ x² sin²F dx.

The electric field remains the Gauss solution to this order.
In Coulomb gauge the stationary transverse vector potential solves
−ΔA=j for the rotation current. Write A=Aφ eφ. Spherical integration
of the l=1 Coulomb kernel gives

    Aφ = Q Ω sin θ/(12π) ∫ r' [r_</r_>²] dq(r').

Here dq is the positive fractional charge measure. The electromagnetic
angular momentum is ∫ r×(E×B) d³r. For the axial component insert
B_θ=−∂r(r Aφ)/r, integrate by parts using 4π r² E_r=Q q, and
obtain ∫ρ r sin θ Aφ d³r. The surface terms vanish at both ends.
Equivalently I_EM Ω² = ∫j·A d³r. Thus

    I_EM = (Q² ℓ /4π) (2/9) D,
    D = 2∫ dq(x) [∫₀ˣ y² dq(y)] / x.

The topological source term supplies no additional stress. As a
check use D=∫ [∫₀ˣ y² dq(y)]² 3 dx/x⁴ by parts. With
K=∫x² sin²F dx and dimensionless static energy I, predict

    g_rot = 2 M |μ|/(|Q| |J|) = I x_rms² / [2(K+D/3)].

Test both radial domains and require relative agreement within 0.001.
Include the leading exterior K correction from F∼C/x² and the exterior
boundary term in the by-parts check. Compare only after computing.
Rigid rotation at finite angular velocity is not assumed physical
all the way to infinity. A finite leading collective inertia does not
prove a stationary spinning quantum state.
