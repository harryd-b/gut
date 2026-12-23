# Phase 150C | Optimizing the energy rather than the norm

Unrefereed. Use [the spectrum](phase150-spectrum.md). These are
coherent excitation prices charged separately to pulses in their own
input frames. A Hamiltonian for the apparatus has not been specified.

## One pulse

Use t=x for translation and t=2 atan(x) for rotation. In either
coordinate the positive form on a compact input f is
E(f)=integral |df/dt|² dt / 2. Use the Dirichlet closure on each
window separately. Put b_s(f)=ell(U_s f)/s, extending by the derivative
at zero. Its kernel per dy on the left is

    Re integral_0^infty exp(iwy) (exp(2 pi i w s)−1)/s
      [tanh(y/2) Re(1/F) + i Im(1/F)] dw / (pi d(y)).

The right has opposite sign. Subtraction is legal on this input
space because ell(f)=0. The derivative limit follows in dual norm
from the finite second spectral moment and continuous embedding of
the Dirichlet space. Integrate the kernel in y to A_s. In each window
subtract its mean in dt. Integration by parts with zero boundary
values gives, up to orientation, the gradient representer. Thus

    B_s = sum_windows integral |A_s − average_t(A_s)|² dt,
    inf E_delayed = q²/(2 s² B_s).

Equality holds in the energy completion by taking the derivative
proportional to the signed centred primitive. Smooth inputs approach
it. Using only one window keeps only that contribution to B_s.
The two-window optimum allows joint programming. B_0 is finite and
strictly positive: the first derivative functional cannot vanish
on the entire hyperplane perpendicular to v since the orthogonal
flow has a nonzero derivative on v perpendicular to v. Smooth compact
profiles are dense in that hyperplane in current norm. Both prices
therefore scale as 1/s². The same power holds for a fixed shape
with nonzero response derivative, with a different prefactor.

## Domain checks and both pulses

The current-norm optimum is proportional to U_(−s)v−a(s)v.
It generally fails the energy-domain test here. The following
endpoint argument records why the distinction matters.

In the spectral formula for integral (U_s v)' g the multiplier on
the mixed density is −2i tanh(pi w) exp(−2 pi i w s). As y tends to
positive infinity the test kernel is dominated by 1/F(w), and at
negative infinity by −1/F(−w). The other term has an extra
exp(−|y|). Moving the contour up for positive y and down for negative
y crosses the simple tanh poles at ±i/2. Their coefficients relative
to s=0 are exp(±pi s). Since the gap vector's derivative at either
endpoint is a nonzero inverse square root, subtraction of a single
multiple cannot cancel both at nonzero s. The integral of the square
of that derivative diverges logarithmically in both energy coordinates.

Details of the contour check: F=P_(iw)(cos theta). Its zeros in
degree are real, by integrating the Legendre equation with the
regular pole condition and Dirichlet condition at theta. The eigenvalue
nu(nu+1) is positive. Write nu0>0 for the lowest positive root.
The nearest lower pole of 1/F is at −i nu0 and the nearest upper
one at i(1+nu0). The reflected factor interchanges them. In the
endpoint-suppressed term either retain the real contour (exponential
decay in real frequency), or shift by less than nu0. In the dominant
term shift to height between 1/2 and 1. The Mehler estimate extends
to bounded imaginary shifts by the same endpoint expansion.

For smooth compact interior f the derivative of U_s f has better
tails. In the receiver formula tanh cancels. Products of phase
factors reduce to 1, F(w)/F(−w) and its inverse. At positive y the
dominant receiver factor gives only 1 and F(−w)/F(w), regular in
the upper strip through height 1/2. The reflected case holds at
negative y. The suppressed term remains O(exp(−|y|)). The input
transforms decay faster than any power on bounded shifted lines by
integration by parts. Shifting the dominant part to height strictly
between 1/2 and 1 gives square-integrable derivatives in t since
|dt/dy| decays as exp(−|y|). These estimates also give energy
continuity at zero on such fixed inputs. This is a form-domain
argument, not a bandwidth bound on the apparatus.

For exact endpoint profile T=2G take g=T−U_s f as the first pulse.
Its gap coordinate is zero if ell(U_s f)=ell(T). Conversely
ell(U_(−s) g)=ell(U_(−s) T) tends to ell(T). Applying the opposite
delay bound to g gives the same leading lower bound for each pulse.
For an upper bound take any smooth fixed near-optimizer of b_0 and
scale by the exact response. Then s g tends to the opposite of the
scaled limiting input in energy norm by the preceding continuity.
Taking the near-optimizer error to zero proves

    inf [E(f)+E(g)] ~ q²/(s² B_0).

At finite s the exact infimum is the constrained quadratic problem
E(f)+E(T−U_s f), not twice the single pulse price. The first state
after g has the same leading energy cost as g for a fixed finite
energy initial profile (cross term at most order 1/|s| on these
sequences). The final state is fixed. The intermediate profiles
need not have nonnegative rises. If the actual intermediate state
must stay within a monotone fixed unit rise, the plateau range and
bounded variation impose extra conditions. This calculation grants
signed controls and does not infer a rate for a rough intermediate state.

A common dilation x to exp(d)x leaves the norm and modular delay
unchanged. The active translation price scales by exp(−d), whereas
rotation replaces cosh(u) by cosh(u+d) in the log form. Passive
relabeling must also transform the generator. These alternatives
already preclude reading a universal laboratory coefficient from
the modular data. At fixed norm budget R the best plateau shift is
R times the response norm. At energy budget E it is
|s| sqrt(2 E B_s) for one delayed input. Adding a bandwidth
restriction can only reduce these ceilings.
