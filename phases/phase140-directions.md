# Phase 140 | Which circle carries the harmonics?

The [cover calculation](phase140-geometry.md) leaves a distinct,
intrinsic source of integer modes on the [Phase 135](phase135-clock.md)
unit tangent bundle. This follow-up was prompted by the descent test.
For related geometric background see [Paternain, Salo and Uhlmann,
appendix on surfaces](https://www.repository.cam.ac.uk/bitstream/1810/247258/1/Paternain%20et%20al%202015%20Mathematische%20Annalen.pdf#page=46).

## A fixed operation on the quotient

At every point x of the oriented surface rotate the unit tangent v
by angle a. This operation R_a commutes with each orientation-preserving
deck transformation because the derivative preserves angles and
orientation. For a smooth scalar F on the unit tangent bundle put

    P_k F(x,v) = mean_a exp(-ik a) F(x,R_a v).

Changing the integration variable proves P_k F(x,R_b v) =
exp(ik b) P_k F(x,v). These Fourier projections are defined globally
without a preferred centre. Every integer occurs. Inside a coordinate
patch multiply exp(ik theta) by a smooth bump compactly supported
in the patch and extend by zero. For real fields combine opposite
weights. The multiplicity is already infinite by varying the bump.
The k=0 part is an arbitrary function of position. Removing constants
on each fibre would discard all such functions.

A simple global example is F(x,v)=df_x(v) for any nonconstant smooth
surface function f. It has only weights +1 and -1 because it is linear
in direction. This does not contradict the disk obstruction. A single
smooth boundary profile h evaluated at the forward endpoint of (x,v)
would descend only if h were invariant under the group. Invariance
under even one hyperbolic map forces a continuous h constant by
iterating toward its attracting endpoint and using continuity at the
repeller. A general F has extra dependence on position.

## What the existing geodesic flow does

In coordinates with metric exp(2 lambda)(dx^2+dy^2), express the
velocity as exp(-lambda)(cos theta,sin theta). The geodesic equation
gives angular speed exp(-lambda)(lambda_y cos theta - lambda_x sin theta)
by projecting the acceleration onto the perpendicular direction.
Thus the geodesic derivative is

    X = exp(-lambda) [cos theta partial_x + sin theta partial_y
                      + (lambda_y cos theta - lambda_x sin theta) partial_theta].

Each coefficient has angular weights +1 and -1, so X takes weight k
into the sum of weights k-1 and k+1. In particular Xf=df(v) and
X^2 f=Hess(f)(v,v), with weights 0 and +/-2. Angular averaging
gives P_0 X^2 f = (div grad f)/2 by the average of v_i v_j.
The trace-free Hessian supplies the remaining quadrupole. Hence the
surface Laplacian appears from free transport and angular projection
without a particle assignment. This is a second derivative at zero
of the averaged evolution. It does not give an autonomous wave law
at later times. For example the projected fourth derivative need
not be the square of the projected second derivative. Their leading
symbols differ since mean(cos^4)=3/8 while mean(cos^2)^2=1/4.

A pure angular weight satisfying XF=i omega F must have omega=0 or
F=0 by projection back to that weight. This says nothing against
mixed-weight waves. In particular no selection of prime angular
indices is preserved on all profiles. Bumps with a simple zero and
nonzero first derivative at a point give both adjacent weights there.

## A testable next question

The recorded geometry supplies a surface operator and an exact mixing
rule. Start with a surface eigenfunction, lift it as weight zero,
transport it, then average directions. Test whether the resulting
time dependence has persistent frequencies or decays by mixing.
Use the actual flow before considering a new Hamiltonian. Keep this
separate from the single-boundary-profile calculation, whose norm
and dynamics are different.
