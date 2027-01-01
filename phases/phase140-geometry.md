# Phase 140 | From the disk to the current modes

23 December 2026. Unrefereed. [Registered question](phase140-registration.md).
This is a reconstruction within the project's hyperbolic model.
No four-dimensional Lorentzian wave equation is assumed or obtained.

## What the geometry fixes once a scalar is chosen

Use one smooth real scalar h on the ideal circle, up to a constant.
This choice of field type is an input. In two dimensions the inverse
metric and area factors cancel in the gradient integral for the disk
metric 4 |dz|^2/(1-|z|^2)^2. The harmonic extension is therefore

    u(r,theta) = sum h_k r^|k| exp(ik theta),
    h_k = mean h(theta) exp(-ik theta).

Each term is harmonic by differentiation. Adding any smooth variation
vanishing at the boundary adds its nonnegative gradient integral,
since integration by parts kills the cross term. Thus the extension
minimizes this integral for prescribed data. Taking the radial flux
in the Euclidean compactification gives

    D(h,h) = integral_disk |grad u|^2 dx dy
           = integral_circle h partial_r u dtheta
           = 4 pi sum_{k>0} k |h_k|^2.

The normal derivative here uses a round boundary representative.
The hyperbolic ideal circle is infinitely far away. The invariant
quantity is the bilinear energy, not a preferred boundary metric.
For background see [Nag and Sullivan](https://arxiv.org/abs/alg-geom/9310005)
and [Girouard and Polterovich](https://arxiv.org/abs/1411.6567).
The [E7 review](../reviews/REPORTS-phase105-entry7-referee-2026-07-26.md)
already used the harmonic extension identity to verify invariance.

The harmonic conjugate J sends cos(k theta) to sin(k theta) and sine
to minus cosine for k positive, so J^2=-1 modulo constants. For the
project orientation B(f,g)=integral f dg, D(f,g)=B(f,Jg) by Fourier
expansion. Reversing orientation reverses the conjugation convention.
On adopting the project's Weyl normalization the displacement intensity
M in [137](phase137-spectrum.md) is D/2, mode by mode. The factor of
two reflects the positive-frequency sum for real data. The mean
rotation weight instead has an extra k. Neither quantity has energy
units here. The constant contributes nothing, so this calculation
cannot determine the compact zero mode or charge spectrum of
[117](phase117-ZM1-round1-construction.md).

## How much choice was hidden in the gradient integral?

Suppose a nonzero positive symmetric quadratic form on these profiles
is continuous in the smooth topology and invariant under all disk
automorphisms. Rotations give orthogonal Fourier planes, with common
squared norm d_k for cosine and sine on each plane. Infinitesimal
pullback by the disk boost has generator X = sin(theta) partial_theta
up to sign. Then X cos(k theta) = k(cos((k+1)theta)-cos((k-1)theta))/2.
Differentiate the invariant pairing of adjacent cosines to obtain

    k d_(k+1) = (k+1) d_k.

Thus d_k=k d_1, and Fourier truncation plus continuity proves uniqueness
up to scale. No growth law was put into this argument. The proof
assumes the full cover symmetry acts on scalar labels. Even under that
symmetry independent copies give arbitrary multiplicity.

For a fixed marked surface, deck invariance alone permits more.
Choose any bounded smooth positive nonconstant weight on the closed
surface, lift it to w on the disk and integrate w times the same
harmonic gradient pairing. This is deck invariant by change of
variables and uniqueness of harmonic extension. It cannot be a
constant multiple c of D. Otherwise testing real parts of holomorphic
monomials and their imaginary partners yields all moments
integral (w-c) z^j conjugate(z)^k dx dy = 0 for j,k >= 0.
Indeed their gradients pair as real and imaginary parts of the
products of holomorphic derivatives. Polynomial density on the
closed disk then forces w=c almost everywhere. This counterexample
adds an arbitrary weight solely to test uniqueness under the weaker
symmetry. It is not a proposed physical term or a claim that all
such norms are pure current vacua.

## What survives the actual geometric step?

The finite-D completion modulo constants is the harmonic Dirichlet
space. Equivalently complete the gradient images in square-integrable
one-forms. A disk isometry acts unitarily by pullback on that space.
The [Phase 131 obstruction](phase131-flow.md) for continuous labels
extends here even to vectors without continuous boundary values.

Conjugate any hyperbolic step to z -> exp(L) z in the upper half-plane.
The half-annuli 1 <= |z| < exp(L) and their integer translates tile it.
If a complexified gradient were an eigenvector, its eigenvalue would
have modulus one. Each tile would then carry identical squared norm.
Finite total norm forces zero. In particular no nonzero finite-D
scalar mode descends even modulo constants under that one step.
This concerns energy integrated on the **cover**. Automorphic modes
with finite energy per fundamental domain need a different space.

More strongly, decompose a square-integrable form into tile pieces,
pulling each piece back to the reference tile. Pullback by the step
is the bilateral shift of that square-summable sequence. Fourier
series in the tile index turn the shift into multiplication by a
unit phase. The spectral measure of a vector is the squared norm
of its transformed sequence times normalized angle measure. This
also holds on the invariant gradient subspace since both step and
inverse preserve it. The step therefore has absolutely continuous
spectral measures here. This argument covers the geometric part of
the interval modular action, not the full defect cocycle, the full
geodesic flow on the quotient or every possible physical Hamiltonian.

## One observable contrast

For h=Re z at the boundary, choose coordinates along a diameter.
A boost of displacement s sends z to (z+t)/(1+t z), t=tanh(s/2).
Its analytic coefficients beyond the constant are (1-t^2)(-t)^(k-1).
The fraction of D in plane k is therefore

    p_k = k (1-t^2)^2 t^(2k-2),    sum p_k = 1.

The normalized D correlation with the original profile is 1-t^2,
or sech^2(s/2). Sampling s=nL gives a decaying correlation despite
exact conservation of total norm. Rotations preserve each plane.
For any nonzero finite boost every positive k occurs, including
composites. The integer labels classify angular dependence in a
chosen frame. A pure angular mode is not a persistent oscillation
under the native hyperbolic step.
