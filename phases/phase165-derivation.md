# Phase 165 | The missing translation and the cost of a mass gap

[Registration](phase165-plan.md). Conditional, unrefereed. Use
[relativistic kinematics, section 49.1](https://pdg.lbl.gov/2021/reviews/rpp2021-rev-kinematics.pdf).
On joint spectral values of strongly commuting physical translations
put x=E+p, y=E-p along one axis. In the forward cone both are
nonnegative. Then xy=E^2-p^2=m^2+|p_transverse|^2 on a shell.
At zero transverse momentum a fixed positive product gives the
positive branch E=sqrt(p^2+m^2) and E''(0)=1/m. A continuum of
energies is compatible with this condition.

## A. Which action could be a clock?

The [164](phase164-derivation.md) finite reference has transition
frequencies of both signs on the matrix space. Neither a finite
transition space nor its positive part supports a nonzero momentum
that scales by exp(t) under unitary conjugation for every real t.
Its operator norm would have to be both constant and rescaled.

On the [150](phase150-spectrum.md) gap cyclic subspace the modular
generator has a continuous signed spectrum unbounded below. No
constant shift makes it a positive Hamiltonian. The modular
generator can instead be tested as a boost. In fact its spectral
measure is equivalent to Lebesgue measure there. On the complex
cyclic space change to k=2 pi w, absorb the square root of the
density into the wavefunction and Fourier transform with kernel
exp(i k u) for the convention exp(i k s). The clock becomes shifts
u -> u+s. Reversing the spectral convention reverses u. This gives
a useful mathematical boost model. Multiplication by exp(u) and
C exp(-u) has the required weights for every C>=0. The given
spectral density alone does not select C, the phase convention of
the transform as a spatial observable, or physical translations of
the windows. This construction does not identify the gap vector
with the charged primary below.

## B. Test the actual conformal partners

Use [156](phase156-derivation.md) on the q=-1 global tower, with
R=L_(-1), S=L_1, A=(R+S)/2 and B=(R-S)/2 skew. In the finite-level
core R|n>=(n+1)|n+1>, S|n>=n|n-1>, L0|n>=(n+1/2)|n>.
The two positive conjugate generators P=L0-A and K=L0+A obey

    [B,P]=P,    [B,K]=-K,    [P,K]=2B.

Thus the opposite scaling is exact, but joint spectral values do
not exist. Strongly commuting self-adjoint operators commute on
the common product domain, which contains this core. In particular
||[P,K]|0>||=1. Equivalently E=L0 and p=-A would fail to commute.
Any linear candidates in the global algebra with opposite nonzero
weights are multiples of P and K, by the three displayed basis
directions P,K,B under the adjoint action of B.

The symmetrized product is L0^2-A^2. Adding B^2 gives the conformal
Casimir L0^2-(RS+SR)/2 = -I/4 by acting on each basis vector.
The symmetrized product alone sends |0> to -|2>/2. Neither is
a physical invariant of a commuting translation pair. The negative
Casimir here has no implication of imaginary particle mass.

## C. Stronger test than a zero threshold

Grant x=P in a putative physical completion and allow *any* strongly
commuting y>=0 on an enlarged space preserving the primary x law.
This grants more than the project has derived. Suppose the joint
law of this vector lives entirely above a gap m0>0, so xy>=m0^2.
Then, as an inequality of nonnegative spectral integrals,

    <E> >= (<x> + m0^2 <1/x>)/2.

The primary law is 2 exp(-2x) dx on x>0. Its mean x is 1/2 but

    integral_eps^infty 2 exp(-2x) dx/x = 2 E1(2 eps),

where E1 here denotes the exponential integral. This diverges
logarithmically as eps goes to zero. The vector cannot have finite
mean energy under a uniformly positive gap. A common finite change
of units cannot remove the divergence. This proof requires neither
simple multiplicity nor a law for correlating x with y. It also
does not assume a sharp mass. The same argument bounds the part
of a mixed spectrum above any positive gap. For finite mean energy
its weight at x<eps must be o(eps), since the integral of 1/x
over that shrinking part tends to zero. The primary's total weight
there is asymptotic to 2 eps.

A second regulator uses the N by N compression P_N. To solve
P_N v=e_0 impose v_N=0. The difference equation gives
(n+1)(v_n-v_(n+1))=2, hence (P_N^(-1))_00=2 sum_(j=1)^N 1/j.
Each finite value hides the same logarithmic divergence. Inverting
this compression is distinct from compressing the singular inverse.

## D. What survives at fixed charge?

For finite sums of [156](phase156-derivation.md) levels the wavefunction
is a polynomial sum a_n L_n(2x). Each Laguerre polynomial equals
one at zero. Finite inverse moment is therefore equivalent to
sum a_n=0. The normalized packet (|0>-|1>)/sqrt(2) has amplitude
sqrt(2) x in this measure, probability 4 x^2 exp(-2x) dx and

    <x>=3/2,    <1/x>=1,    <E>=(3/2+C)/2 for y=C/x.

In the multiplication completion the whole packet is on the
mass-squared C shell for each choice C>0. Its charge remains -1.
It is a superposition of momenta, so its mean energy need not be
its rest energy. This is the ambiguity of [134](phase134-bridge.md)
on explicit charged states. Even at the same charge the choice
of state matters. A primary of infinite mean energy is still
normalizable and the Hamiltonian still generates unitary evolution.

Supplementary check on state preparation. Under compact rotations
the zero-endpoint amplitude becomes exp(-it/2) sum a_n exp(-int).
For a nonzero finite sum this vanishes at only finitely many angles
per period. Thus an arbitrary compact rotation generally destroys
the packet's finite inverse moment. There is no assumption here
that those rotations must be physical symmetries of a massive theory.

## E. Add an independent opposite direction

Put x=P on one copy, y=P on a second and use opposite dilation
directions. The operators now commute and the boost weights match.
For the product primary, x and y are independent exponentials of
rate 2. E[xy]=1/4, E[(xy)^2]=1/4 and Var(xy)=3/16.
The distribution has support down to zero. In one spatial
dimension the invariant varies across the state. More generally,
every normalizable vector in the two cyclic copies has an
absolutely continuous joint law relative to dx dy. The hyperbola
xy=C has zero area for every C, including the axes for C=0.
Entangling the copies cannot create an exact mass eigenvector
in this representation. A different spectral measure or interacting
generators could change that conclusion. This is a 1+1 test.
Variable transverse momentum in 3+1 can also broaden xy.

## F. Classical positive control

[161](phase161-equations.md) supplied a Lorentzian action and a
localized radial solution. With vanishing integrated spatial
stress in the rest frame, boosting gives E=M cosh(t), p=M sinh(t)
for rapidity t. The stress correction can be checked directly.
Write S for integrated longitudinal rest stress. Spherical symmetry
gives S=(I_C-I2)/6 in units |g| f, with M=(I_C+I2)/2.
Boost the stress tensor and include the contracted spatial volume.

    E=gamma (M+v^2 S),    p=gamma v (M+S),
    E^2-p^2=M^2-v^2 S^2.

This explicitly measures sensitivity to the virial residual. It
checks a classical boosted configuration under the added dynamics.
Neither a quantum pole nor a value for |g| f follows.
