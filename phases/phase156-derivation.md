# Phase 156 | The charged state under motion and rotation

[Protocol](phase156-freeze.md). Internal derivation in the current
representation. Phase 137 used neutral Weyl preparations. Here we
start directly in the q=−1 sector. No assumption of a local operator
that creates one electric charge from the vacuum is needed.

## A charged probe with an exact spectrum

Use the positive-sign oscillator convention of
[118](phase118-SEC1-energy-column.md), [a_n,a_m]=n δ_(n+m,0),
a₀=q and L_n=(1/2) Σ :a_(n−r) a_r:. The normal-ordered vacuum
has weight zero. This fixes a dimensionless vacuum subtraction.
For n=0,±1, the current commutator gives [L_n,a_m]=−m a_(n+m).
Consequently the global generators satisfy [L₁,L₋₁]=2L₀ and
[L₀,L_±₁]=∓L_±₁. The central term vanishes here, as can also be
checked on the vacuum. They commute with the charge.

The primary |q⟩ is killed by L₁ and has h=q²/2=1/2. Define |n⟩
by applying L₋₁ n times and dividing by n!. Commuting L₁ through
the powers gives n(2h+n−1)=n² before normalization. Thus in
this orthonormal cyclic subspace

    L₀ |n⟩ = (n+1/2)|n⟩
    L₋₁ |n⟩ = (n+1)|n+1⟩,    L₁ |n⟩ = n|n−1⟩.

This single tower suffices to test a proposed positive lower bound.
It need not exhaust the charged sector. Use the line chart
x=−cot(θ/2), so ∂x=(1−cos θ)∂θ. Hence the translation generator
is P=L₀−(L₁+L₋₁)/2. A rotated chart exchanges the off-diagonal signs
without changing the spectrum.

The Laguerre recurrence is exactly this tridiagonal matrix under

    |n⟩ ↦ L_n(2p),    measure 2 exp(−2p) dp,    0 ≤ p < ∞,

where L_n on the right means the ordinary Laguerre polynomial.
Multiplication by p gives diagonal n+1/2 and upper coefficient
−(n+1)/2. The polynomials are orthonormal by Rodrigues' formula
and integration by parts. Completeness follows since orthogonality
to all powers makes all Taylor coefficients of the exponentially
weighted Laplace transform vanish at zero, hence the transform
and the function vanish. The same argument with the additional
factor 1+p² gives a core for the multiplication operator. No boundary
condition at large n is being tuned.

Therefore the primary has spectral probability 2 exp(−2p) dp.
Its mean is 1/2, variance 1/4, and its Euclidean correlation is

    ⟨q|exp(−tP)|q⟩ = 2/(2+t).

The large-t exponential rate is zero. Every interval (0,ε)
has positive weight 1−exp(−2ε). There is no atom at zero in this
tower. The charged line threshold vanishes even though the compact
rotation floor is strictly positive. Positivity on the full sector
also follows by taking the rescaled large-boost limit of conjugates
of positive L₀ on the finite-level core. The finite sections have
lowest eigenvalue half the smallest zero of L_N. The [Mehler–Heine
limit](https://dlmf.nist.gov/18.11#E6) gives N times this value
approaching j_{0,1}²/8. A finite cutoff creates an apparent gap.

In flat dp measure take normalized packets proportional to
p^a exp(−s p). Their mean is (2a+1)/(2s). Increasing s dilates the
coordinate profile, preserving its charge. Compression raises the
price and unlimited spreading lowers it toward zero, even for shapes
vanishing at p=0. This is a variational statement, not an assertion
that time evolution causes spontaneous decay. No compensating energy
or preferred finite size was found in the tested generator.

## The same orbit tests the orientation hypothesis

Exponentiating L₋₁ on the primary and normalizing gives a global
section of the Möbius coherent rays on the open disk,

    |z⟩ = sqrt(1−|z|²) Σ z^n |n⟩,    |z|<1.
    ⟨z|w⟩ = sqrt((1−|z|²)(1−|w|²))/(1−z* w).

Using link phase arg⟨z|z+dz⟩ gives A=Im⟨z|dz⟩ and

    A = r² dφ/(1−r²),    dA = 2r dr ∧ dφ/(1−r²)².

The sign reverses under the opposite phase convention. A is smooth
at the origin in Cartesian coordinates. **Any smooth assignment of
a closed orientation sphere to rays inside this orbit has degree
zero** since the pullback of dA is exact and integrates to zero.
The disk has nonzero local curvature, but its edge is no extra
normalizable ray. Flux through the open disk diverges. Identifying
opposite edges, introducing patches with new transitions or using a
different orbit needs independent physical justification.

There is an energy check on the very same rays. Summing the matrix
elements above gives

    ⟨P⟩_z = |1−z|² / [2(1−|z|²)].

Along real z=(s−1)/(s+1) this is 1/(2s), the a=0 packet result.
Indeed summing the Laguerre generating function in flat dp gives
sqrt(2s) exp(−s p) on that diameter. The orientation candidate itself
contains the continuous charge-preserving dilations. Even fixing the
mean ⟨P⟩=u>0 restricts z to the circle with centre 1/(1+2u) and
radius 2u/(1+2u), with the point z=1 omitted. These are not two
independent angular degrees of freedom of a rest state.

By contrast the added [155 axis model](phase155-results.md) takes
symmetric powers of (cos(θ/2), exp(iφ) sin(θ/2)) and needs a second
gauge patch. Its degree k has flux kπ(1−cos θ) through a polar cap
and total 2πk. At θ=π/3, degrees 1 and 3 give phases π/2 and 3π/2.
At the equator both give a minus sign. The geometric phase of a ray
loop and the phase of a chosen symmetry operator on a stationary ray
are distinct tests. No identification of internal and physical
rotations follows from their signs.

A larger projective space could contain a sphere. For example take
cos(θ/2)|0⟩+exp(iφ) sin(θ/2)|1⟩ in this same tower, where |0⟩ labels
the charged primary. This has degree one by construction, but the
circle energies differ by one, and P takes |1⟩ partly into |2⟩.
More generally multiplication by p on a nonatomic interval has
no nonzero finite-dimensional invariant subspace. This rules out
a normalizable stationary doublet in the tower. It does not rule
out generalized momentum states in a different spacetime theory.

## Physical interpretation

The chiral translation is only one generator. If promoted to both
energy and longitudinal momentum in units c=1, it gives E²−p²=0.
As a single null momentum it is insufficient to fix a mass. A
massive particle can itself have null momentum arbitrarily close
to zero under boosts. The result above therefore rejects reading
a positive rest threshold directly off this spectrum. It does not
measure the physical electron mass as zero.

For a proposed physical radius R the compact weight becomes ℏc/(2R).
R → aR leaves all dimensionless weights, phases and charge labels
unchanged while dividing that energy by a. In the auxiliary rotor
H=C+ℏ²[j(j+1)−k²/4]/(2I), k=1 gives C+ℏ²/(4I) at the floor.
Neither I nor the charged energy offset relative to the neutral
vacuum is fixed. C is a freedom of the added model, not a permitted
shift of the conformal algebra. No physical absolute mass follows.
