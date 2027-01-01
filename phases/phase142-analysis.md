# Phase 142 | A directional signal and its integral

23 December 2026. Unrefereed. [Protocol](phase142-plan.md).
Throughout, a closed connected oriented surface has curvature -1 and
area A. On its unit tangent bundle use probability measure dArea/A
times uniform angle. U_s is composition with geodesic flow for distance s.

## Fixed detectors

This smooth contact Anosov flow preserves Liouville measure.
[Liverani, theorem 2.4 and its mixing consequence](https://annals.math.princeton.edu/wp-content/uploads/annals-v159-n3-p06.pdf)
applies to the geodesic flow here. Thus smooth mean-zero signals lose
correlation with each fixed smooth detector. Approximate F and G in
L2 by smooth functions with their means preserved. Replacing the pair
by f,g changes the correlation by at most
||G-g|| ||F|| + ||g|| ||F-f|| uniformly in s by unitarity.
This proves the same limit for fixed L2 data, without a uniform rate.
A nonconstant flow eigenfunction would contradict this by testing
its centred part against itself. This weak limit alone says nothing
about decay in an infinite-dimensional angular band. Total norm is
constant. A detector travelling with the signal or a measure confined
to one periodic orbit is a different experiment.

## First angular band

For a real harmonic one-form alpha write F(x,v)=alpha_x(v). The mean
vanishes by direction reversal. Let P retain angular weights +/-1 at
each starting position. On a disk lift centred at x write alpha as
Re(h(z) dz). Closedness and co-closedness in conformal coordinates are
the Cauchy-Riemann equations for h. A ray with initial angle theta
has z=r exp(i theta), r=tanh(s/2), z'=(1-r^2) exp(i theta)/2.
Consequently

    U_s F = (1-r^2)/2 Re[sum_{j>=0} h_j r^j exp(i(j+1)theta)].

The series converges on each finite-distance circle. Retaining j=0
gives P U_s F = C(s) F, C(s)=sech^2(s/2). This holds at every point
including zeros and is unchanged by a frame rotation or lift change.
It holds for negative s too. Hence the normalized autocorrelation is
C and the fraction of total squared norm still in P is C^2. The
complement holds 1-C^2. Higher angular weights account for the loss.
This repeats the [disk coefficient](phase140-geometry.md) through
the radial derivative, on a different space. The surface form need
only have finite energy per fundamental domain.

The odd velocity parity of the initial field differs from the spatial
half-turn parity of [141](phase141-results.md). A useful odd control
is F=Xf=df(v), where X generates transport and -Delta f=lambda f.
Its primitive around every closed loop is zero. Skew-adjointness gives
<F,U_s F> = -<f,U_s f>''. By [140](phase140-results.md) its normalized
correlation is -2 A_lambda''(s)/lambda, with A_lambda''(0)=-lambda/2.
This checks the sign and supplies a separate prediction for each mode.

## Accumulation and the distinction between paths and loops

Let I_s be the time integral of U_t F from 0 to s. Stationarity gives

    E[I_s^2]/||F||^2 = 2 integral_0^s (s-t) C(t) dt
                      = 8 log cosh(s/2).

Differentiate twice and use zero initial value and slope. This starts
as s^2 - s^4/24 and grows as 4s - 8 log 2 + o(1). Since angular
averaging gives ||F||^2=||alpha||_area^2/(2A), the unnormalized slope
is 2 ||alpha||_area^2/A, consistent with the normalization in
[124](phase124-reconstruction.md). This is an invariant-measure
second moment on open segments. It supplies neither a central limit
theorem nor a moment limit for the closed-orbit counting ensemble.

Adding df changes the path integral by a bounded endpoint difference.
Cauchy-Schwarz then bounds the variance change by O(sqrt(s))+O(1).
The slope survives. For df alone variance is bounded. On a closed
loop the endpoint term vanishes exactly. The period is the pairing
of the cohomology class with the oriented homology class, linear in
repetitions and odd under reversal. It vanishes on separating loops.
A finite path record can therefore retain a topological label that
cannot be extracted as a persistent fixed correlation. The observer
has to integrate along a path and know when it closes.
