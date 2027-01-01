# Phase 143 | Phase, power and identifiability

23 December 2026. Unrefereed. [Plan](phase143-plan.md). Use real
smooth closed one-forms on one marked oriented compact hyperbolic
surface, normalized Liouville measure and the conventions of
[142](phase142-analysis.md). The measured field is beta_x(v).

## What phase can the observer read?

The difference of two harmonic forms with identical signed periods
on a basis integrates to zero on all loops. Path integration gives
a global potential f. Integration by parts gives ||df||^2=0 since f
is harmonic. This is the uniqueness in [Hodge's theorem, 5.2](https://people.maths.ox.ac.uk/~joyce/KahlerGeom2022/KG5%2B6.pdf).
Hence periods already fix every phase within that class.

Let c_k be the mean against exp(-ik theta) at a fixed base point.
Reframing by delta multiplies c_k by exp(ik delta). Thus c_m c_n
conj(c_(m+n)) and c_1 c_3 conj(c_2)^2 survive. Reflection conjugates
them and overall sign flips the cubic only. With nonzero consecutive
coefficients one can choose c_1 real positive and recover successive
phases from B_1n. This argument stops at a zero. See also
[Bendory et al.](https://arxiv.org/abs/1705.00641).

For a harmonic signal H, at s>0 the [disk calculation](phase142-angular.md)
gives c_k=(1-r^2)r^(k-1) h_(k-1)/4 for k positive, r=tanh(s/2).
Thus all defined normalized products are independent of distance at
the same x. Their raw strengths vanish as s tends to infinity. At
zero distance only weights +/-1 are present. If a necessary Taylor
coefficient vanishes, its phase is undefined at every distance.
The stable ratio requires access to increasingly weak coefficients.

## What global band powers miss

Let J lift base scalars, X generate geodesic transport, and R denote
fibre rotations. Write D=XJf. The cyclic subspaces of H and Jf under
rotations and transport are orthogonal. Indeed every group element is
a rotation, geodesic translation and rotation in succession. On the
disk choose rotations to align the displacement of the origin with
the reference diameter, leaving an isometry fixing the origin, hence
a rotation. Use right translations on Gamma backslash PSL(2,R),
identifying a frame with the isometry carrying a reference frame to it.
The left quotient commutes with these actions. In the pairing with a
lifted scalar the final rotation drops out. Rotating H initially
evaluates a linear combination of the harmonic form and its Hodge
dual, again harmonic. Its geodesic translate has zero angular mean
by the disk expansion. This proves orthogonality for all translates
by unitarity, also for D by differentiation of smooth translates and
for angular projections by integration of rotations.

Consequently H+D and H-D agree in every spatially integrated angular
power, including the mean, for all distances. Their periods coincide.
No claim of pointwise amplitude equality follows. If exact additions
are gauge, the two preparations already represent the same state.

## A persistent nonlinear distinction

The fourth moment is conserved by volume preservation. At each point
the fourth directional moment of a covector is 3/8 times its norm
to the fourth power. Thus the unnormalized difference for the pair is
3 times the area mean of (|alpha|^2+|df|^2) alpha dot df. The two
second moments agree. This difference can be nonzero.

Take oriented normal coordinates where alpha at the origin points
along x. Set f=epsilon u(x/epsilon) v(y/epsilon) with compact smooth
profiles. Choose u' to be two separated opposite bumps with equal
integrals and different widths so its cubic integral is nonzero.
Choose v nonnegative and nonzero. After dividing by epsilon squared,
the linear term tends to zero by integration of u'. The cubic term
tends to a nonzero constant times the product of the integrals of
(u')^3 and v^3. The transverse contribution vanishes since the
integral of u' u^2 is zero. This also survives normalizing df to
unit RMS, as the cubic term then dominates. Small positive epsilon
therefore gives an exact witness. This fixed nonlinear reading needs
access to the whole distribution. Spatial amplitude alone can affect it.

In contrast, a spatial half-turn pulling alpha to -alpha and preserving
f exchanges the two fields up to sign. All even moments then agree.
On our octagons the half-turn reverses each marked diameter, hence
negates all harmonic forms by uniqueness. The lowest three gradients
come from even functions in [141](phase141-results.md). These pairs
are deliberate symmetry controls. A marked local distinction does
not by itself distinguish them modulo isometry and sign.
