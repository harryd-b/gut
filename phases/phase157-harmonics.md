# Phase 157 | Which harmonics can keep their identity?

[Plan](phase157-plan.md) · [Earlier angular calculation](phase142-angular.md)

The [core thesis](../core/CORE-geometry-first-FINAL.md) treats space and
a geometric algebra as prior to physical time. Use the existing concrete
three-dimensional carrier M = T¹Σ of a closed oriented hyperbolic
surface, not an arbitrary physical three-manifold. The natural motion
here is geodesic transport U_s at distance s. It is not yet a physical
clock. A point of M specifies a position and a unit direction on Σ.

## A frequency label changes under transport

For the Phase 142 harmonic probe the fractions in angular bands k≥1
are k(1−q)² q^(k−1), q=tanh²(s/2). One direct evolution check uses
amplitudes c_k=√k (1−t²)t^(k−1), t=tanh(s/2). Differentiation gives

    2 dc_k/ds = √[(k−1)k] c_(k−1) − √[k(k+1)] c_(k+1).

The [matrix exponential](../scripts/phase157.py) evolves a unit first
component with the skew generator cut after 512 or 1024 bands. The
first 12 probabilities agree within 4e−15 at depth 1024 at the six
registered distances. At s=1 about 38.15% of power is outside the
first band. At s=4 the figure is 99.50%. [Data](../data/phase157/transport.csv).
This verifies the ladder representation of the known probability law.
It is not a second simulation of the entire surface.

There is a stronger constraint. Suppose a self-adjoint spatial elliptic
operator of positive order on scalar functions on M commutes with U_s
in the spectral sense. Compactness gives a complete basis of finite
multiplicity eigenspaces. Each would be invariant and carry a finite
unitary evolution, hence be spanned by flow eigenfunctions. But the
[mixing result](phase142-analysis.md) excludes all nonconstant L²
eigenfunctions. Thus no such commuting operator exists. This excludes
a simultaneous discrete frequency catalogue for this evolution. It
does not exclude resonances of correlations, continuous spectra or
a different evolution.

## A supplementary result inside the project

There are nevertheless distinct **invariant families** within the
same observable algebra. Start with a nonzero holomorphic one-form α
underlying the real [142 probe](phase142-analysis.md). The complex
signal F(x,v)=α_x(v) uses both quadratures, recoverable by turning
the initial direction through π/2. Its square is a quadratic differential
evaluated on v twice. For real data the second angular part of
(Re F)² is Re(F²)/2. This operation adds no independent field variable.

For m=1,2 put F_m=F^m and let P_m keep the positive angular weight m.
In each centred disk chart write α=h(z)dz. A geodesic ray has
z=t exp(iθ) and z'=(1−t²)exp(iθ)/2. Therefore

    U_s F_m = [(1−t²)/2]^m exp(imθ) h(t exp(iθ))^m.

Analyticity excludes every weight below m. The leading Fourier term
uses h(0)^m, so P_m U_s F_m = sech^(2m)(s/2) F_m. This includes
negative distances and zeros of h. Taking the normalized inner product
with F_m gives the same real autocorrelation C_m. For arbitrary s,u,

    ⟨U_s F₁, U_u F₂⟩ = ⟨F₁, U_(u−s) F₂⟩ = 0.

The equality follows from invariance of Liouville measure and the
absence of weight one on the right. Complex conjugation extends it to
real signals. Thus the closed linear spans of all translates are
orthogonal and invariant even though their local angular bands overlap.
The same proof extends to higher positive powers. No preferred finite
number of families follows. [Local quadrature](../scripts/phase157_harmonic.py)
checks the projection identity at seven signed distances and two angular
resolutions with two analytic chart examples, including a central zero.
These [checks](../data/phase157/harmonic.csv) test local algebra only.
The global conclusion uses the exact argument on the compact surface.

At s=2 the two normalized correlations are 0.419974 and 0.176378.
In particular C₂=C₁² and C₂=(2/3)(C₁−C₁″). Their Fourier densities
are related by the factor (2/3)(1+ω²) in the same angular-frequency
convention. Both have continuous overlapping spectra. Using different
frequency windows alone cannot distinguish their origin.

## Physical interpretation

The product selects a sum of angular weights, and conjugation turns
a sum into a difference. However U_s(FG)=(U_s F)(U_s G) identically.
Preparing F fixes its square pointwise. No backreaction or second
independently specifiable canonical variable has been derived. Linear
orthogonality is compatible with nonlinear dependence.

In addition, the [145 Euclidean positivity test](phase145-spectra.md)
applies to both powers. For a positive mixture of decaying exponentials
the log curvature is a tilted variance, hence nonnegative. Here
(log C_m)″=−m sech²(s/2)/2. A constant change of time units preserves
the sign. This only rules out that Euclidean ground-state interpretation.
[149](phase149-results.md) supplies several algebra-dependent clocks.
No intertwiner from those flows to physical spacetime translations on
these signals was provided. The [156 charged orbit](phase156-derivation.md)
also does not turn an angular weight on Σ into a three-dimensional spin.
A dynamically free second amplitude would require its own independent
initial data within the underlying geometry.
