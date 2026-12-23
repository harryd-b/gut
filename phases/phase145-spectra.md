# Phase 145 | Which spectra are possible?

Unrefereed. [Input audit](phase145-audit.md). Write C(t)=sech^2(t/2)
in dimensionless units. Use frequency density per d omega with no
extra inverse-transform factor.

## Exclusions

For the same Hermitian probe at zero temperature with nonnegative
excitation energies the Euclidean autocorrelation is a Laplace
transform of a positive measure. The matrix C(t_i+t_j) must be a
Gram matrix of the decaying exponentials. But (log C)''=-C/2<0,
so for distinct positive a,b the determinant
C(2a) C(2b) - C(a+b)^2 is strictly negative. This holds away from
coincident points for every positive linear clock scale. It excludes
this reading without testing an entire Euclidean field theory.

For real time, substitute y=exp(t) in the Fourier integral. The result
before division by 2 pi is 4 integral_0^infty y^(i omega)/(1+y)^2 dy
= 4 Gamma(1+i omega) Gamma(1-i omega). Reflection gives

    rho_C(w) = 2 w / sinh(pi w),     rho_C(0)=2/pi.

This integrates to one and is positive on both sides. Thus C is of
positive type but fails positive-energy support for a vacuum ordered
autocorrelation. Reversing time just exchanges the two halves.
As a diagonal ordered thermal function it fails detailed balance
rho(-w)=exp(-beta w) rho(w) for every finite positive beta.
A two-sided generator is allowed for other observables and clocks.

A symmetrized reading has many possible completions. For instance
rho_C(w)(1+g(w)) is positive for any real odd g with |g|<=1.
A ground-state choice has g=sign(w), while a thermal choice has
g=tanh(beta w/2). The antisymmetric parts differ. In neither case
can this decaying symmetric density be the sharp chiral current's
symmetric spectrum with its linear commutator. Positivity supplies
no unique commutator or field equation.

## A specific thermal midpoint completion

Take the [137](phase137-spectrum.md) real-line current normalization
and the sign [j(f),j(g)]=i integral f g'. With the first point at x,
the ordered kernel is integral_0^infty p exp(-ip(x-y-i0)) dp/(2 pi)
= -1/(2 pi (x-y-i0)^2). This uses the positive chiral translation
and Fock construction, extra inputs relative to C. See also
[Longo, section 4](https://arxiv.org/abs/1809.03358) for background.

Use oriented pullbacks R(u)=exp(u) j(exp(u)) and
L(v)=-exp(v) j(-exp(v)). The minus is the signed Jacobian.
With t=u-v direct substitution gives

    W_RR(t) = -csch^2((t-i0)/2)/(8 pi),
    W_LL(t) = W_RR(-t),
    W_RL(t) = W_LR(t) = C(t)/(8 pi).

Using an unsigned left detector flips both cross signs but changes
neither diagonal. Exchanging probes is different from reversing
detector polarity. The real same-side singularity is a finite part.
The imaginary part on the right is +i delta'(t)/2, giving the
commutator above. This also follows by smearing before substitution.

The right kernel is analytic inside -2 pi < Im t < 0 and its lower
boundary reverses the ordering. The nearest poles are the bounding
double poles. Translation by -i pi gives the cross kernel. The width
2 pi follows from the exponential coordinate and the vacuum boundary
prescription, independently of fitting C. Under a laboratory scaling
s=kappa t this would fix beta*kappa=2 pi in natural units, without
fixing either laboratory quantity separately.

Now reverse the construction. Write m=rho_C/(8 pi). If this is the
half-period spectrum, multiply by exp(pi w) to recover the right
spectrum. The full matrix in common dilation time is

    [ exp(pi w) m       m           ]
    [ m                 exp(-pi w) m].

Its diagonal entries are positive and determinant zero. At zero all
entries are 1/(4 pi^2). The right density is
w/(2 pi (1-exp(-2 pi w))). Its difference from its reflection is
w/(2 pi), exactly the required commutator. At large positive frequency
it grows linearly and must be smeared. Opposite orientations mean
the left diagonal uses reversed time. This is not a two-probe thermal
state for two identically oriented future clocks.

For any other beta the implied right-minus-left density is
2 sinh(beta w/2) m. With this fixed C and an assumed local linear
current commutator, the frequency dependence singles out beta=2 pi
and fixes the absolute normalization. For beta>2 pi one side even
grows exponentially. Without that current or strip condition it is
illegitimate to infer a unique temperature from C.

## Transfer criterion

After normalization the same sharp cross law has C''(0)=-1/2.
A unit exact gradient of scalar eigenvalue lambda instead has
c_lambda''(0)=-(3 lambda+2)/4 by [144](phase144-criterion.md).
The equal-power mixture has their mean curvature. For positive
lambda neither equals -1/2. With the common scale fixed this already
rejects a universal identification with the same current and probe.
The harmonic-only identity uses holomorphicity of the lifted form,
which a general exact gradient lacks. Different field operators
would require an independently derived assignment.
