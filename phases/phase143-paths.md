# Phase 143D | Which signs can be changed continuously?

Unrefereed deduction for smooth real **closed** preparations on one
fixed marked compact hyperbolic surface. The all-distance converse
below is an extension of the [planned interpolation test](phase143-plan.md).
Require equality of absolute spatially integrated angular powers
for every band and every forward distance, including distance zero.
Keep the full signed periods fixed. Take paths continuous at least
in L2 of one-forms. No such restriction on paths has been derived
as a physical law.

## Characterization

Write beta=alpha+df with harmonic alpha and mean-zero f. The record
above is equivalent to fixing alpha and, for every distinct positive
scalar Laplace eigenvalue lambda, the **norm** of f in its real
eigenspace. The normalization of f uses surface probability measure.

**Sufficiency.** The [orthogonality argument](phase143-analysis.md)
eliminates the cross term separately in each angular band. For a
lifted scalar define H(r)=<Jf,U_r Jf>. By the [radial mean identity](phase140-results.md)

    H(r) = sum_lambda ||f_lambda||^2 A_lambda(r).

This also determines <Jf,T_g Jf> for every right translation T_g,
because both end rotations drop out of the rotation-translation-rotation
decomposition. Differentiating the pairing with independent flow
parameters on the two arguments gives the corresponding matrix
coefficient for XJf. Smoothness justifies differentiation of the
pairing. In particular it fixes <U_s XJf,R_theta U_s XJf>. Taking
its angular Fourier coefficients recovers each band power. No basis
within a repeated eigenspace is distinguished.

**Necessity.** The full periods determine alpha. Subtract its known
band powers. Let D=XJf. With V the direction flip, V D=-D and
V U_s=U_(-s) V. The alternating sum of the remaining band powers
therefore gives

    sum_{k>=0} (-1)^k ||P_k U_s D||^2
       = <U_s D,V U_s D> = -<D,U_(2s) D> = H''(2s).

Here P_0 retains the mean and P_k combines both signs for k>0.
The sum converges absolutely by Parseval. Thus two matching fields
have H functions differing at most by a constant since H'(0)=0.
The constant vanishes by mixing for mean-zero potentials.

For completeness, the radial means determine the spectral weights.
Let f_t be the surface heat evolution with sign convention
Delta f_lambda=-lambda f_lambda. Set W(t,r)=<Jf,U_r Jf_t>. In lifted
polar coordinates angular averaging cancels the angular derivative,
giving W_t=W_rr+coth(r) W_r, smooth and radial through r=0, with
initial data H. It is bounded by ||f||^2. Uniqueness follows on the
hyperbolic plane by comparing a difference and its negative to
epsilon exp(3t) cosh(r) on large balls. This is a strict heat
supersolution since Delta cosh(r)=2 cosh(r). The outer boundary
dominates any bounded difference for sufficiently large radius.
Apply the maximum principle and then let epsilon decrease to zero.
Thus matching H gives matching

    W(t,0)=sum_lambda exp(-lambda t) ||f_lambda||^2.

If any weights differ, multiply the difference by exp(lambda_0 t)
for the first differing level and send t to infinity. Summability
kills the tail, a contradiction. This argument uses a heat equation
to prove uniqueness, without adding heat flow to the physical model.

## Connectivity and limitations

For a nonzero component at a simple real eigenvalue the available
sphere has just two points. Its sign relative to a fixed basis cannot
flip on a continuous path keeping the full record. Naming either
choice positive is conventional. For multiplicity at least two,
equal-norm endpoints can be joined by an arc. Join all components
simultaneously. The tail in every Sobolev norm is uniformly controlled
by the original smooth coefficients, so these paths are continuous
even in the smooth topology. Components of zero norm offer no choice.

In particular the Bolza triplet allows continuous rotation to the
opposite gradient. For a split eigenvalue the conclusion about an
isolated sign is **conditional on simplicity**. Computed gaps supply
numerical evidence only. The elementary unrestricted path
alpha+(1-2t)df keeps periods but changes the norm. Even keeping
the norm, an arc through a different eigenvalue preserves periods
and initial angular powers but changes the power history.

This is a property of the inverse problem in a marked real field
space. One needs the entire power history to invoke this proof,
not just a finite detector record. Physical equivalences may erase
a sign. For the even gradients in the experiment a half-turn and
overall sign exchange the two endpoints. Allowing nonclosed fields,
changing the metric, or identifying exact additions as gauge also
changes the problem. A disconnected set of equal records does not
imply an energy barrier, a stable particle or quantized dynamics.
