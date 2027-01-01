# Phase 171 | Covariance, modular spectrum and response

[Plan](phase171-plan.md). Conditional semiclassical calculation. This
uses the classical target and Maxwell source added in
[161](phase161-equations.md). Only the radial sector is quantized
at quadratic order. A supplementary step estimates a difference of
mean fields at the first nonlinear order. There is no assumed
equivalence to the boundary current net.

## Which state does charge select?

In the [156 current](phase156-derivation.md), a0=q commutes with all
oscillators. At fixed q the lowest oscillator state is the vacuum
by positivity of the normal ordered number terms. The nonzero
current modes therefore have the same vacuum fluctuations at each
q. Excited states can differ at the very same charge. For example
(a_1+a_(-1))/sqrt(2) has variance 1/2 in the primary and 3/2 with
one quantum in level one. Charge alone selects neither occupation.
The [170 displacement calculation](phase170-derivation.md) shows
why changing only the mean cannot change linear propagation.
The charge-only erasure rule at fixed step supplies no extra
occupation or squeezing condition.

The radial extension has an independent state prescription if one
assumes canonical quantization and minimum fluctuation energy about
a specified static solution. Its field-dependent Hessian changes
the ground covariance. The sign flip of the winding reverses flux
with unchanged radial energy and W. Comparing the unit object with
the trivial background changes sector. To vary correlations at fixed
charge we also prepare two different states of the same radial field.

## Ground state and cuts

With t,x in [162 units](phase162-derivation.md), set psi=x delta F.
Multiplying the energy normalization |g| f/2 by the length unit
|g|/(4 pi f) gives alpha_g/2 with alpha_g=g^2/(4 pi). The canonical
lattice coordinate is Q_i=sqrt(alpha_g h) psi_i, with momentum P_i
and [Q_i,P_j]=i delta_ij. Fix zero endpoints and write

    H2=(P^T P + Q^T D Q)/2,
    D= -second difference / h^2 + diag(W/x^2).

The free control has W=2. Use exactly the [168 potential](../scripts/phase168.py).
There is no independent radial photon after applying Gauss's law.
For each positive finite D normal modes give covariance matrices

    X=<QQ^T>=D^(-1/2)/2,  Y=<PP^T>=D^(1/2)/2.

The symmetric Q,P cross covariance vanishes. On sites A inside
a cut, take the principal blocks X_A,Y_A before multiplication.
If X_A=L L^T, eigenvalues of L^T Y_A L are nu_j^2. In canonical
normal coordinates the reduced Gaussian oscillators have occupation
n_j=nu_j-1/2. Their modular spacings are log(1+1/n_j), and their
entropies in nats are (n_j+1)log(n_j+1)-n_j log n_j.
See [Peschel and Eisler](https://arxiv.org/abs/0906.1663) and
[Gaussian entropy notes](https://arxiv.org/abs/1209.2748).
Drop occupations below 1e-12 in the entropy sum. Interpolate the
two nearest cut midpoints for comparison across meshes. These
are reduced radial entropies, excluding nonradial degrees of freedom
and any independent gauge edge terms. Modular spacings refer to
the logarithm of a reduced state. They are not physical wave rates.

For smooth detector vectors use Euclidean normalization of
f=x^2 max(1-(x/.8)^2,0)^5 and d=max(1-((x-1.6)/.4)^2,0)^5.
Their reported correlation is f^T X d divided by both standard
deviations. It does not measure entanglement by itself.

## Local squeezing and physical leakage

Apply Q -> (I+(r-1)ff^T)Q and P -> (I+(1/r-1)ff^T)P. This
canonical map preserves the fixed radial endpoints and total
degree. For r=2 or 1/2 the f variance changes by factors four
or one quarter. The operation is local to the core x<=2, so its
entanglement with the exterior at preparation is unchanged. It
changes connected correlations within the core. This is a prepared
state, not a claim that the object spontaneously squeezes itself.

For a=r-1 the initial change in X is

    a [f(Xf)^T + (Xf)f^T] + a^2 (f^T X f) ff^T.

The momentum formula replaces X by Y and r by 1/r. Propagate these
four directions exactly in lattice normal modes. Sum the difference
of quadratic energy expectations over sites through x=2 and bonds
ending there. The initial excess is entirely inside, and the total
is conserved. Local excess relative to the ground state can be
negative. It is neither a probability nor the energy of the entire
charged configuration. The shortest continuum wall return from
x=.8 to x=2 at wall 12 takes 21.2 time units. Compare both walls
since finite lattice tails and vacuum correlations are not compact.

For any state, the physical response to a momentum impulse along f
at time zero measured by d is

    i [d^T Q(t), f^T Q(0)] = d^T sin(sqrt(D)t) D^(-1/2) f.

The commutator is a scalar. In particular the squeeze matrices
multiply to identity in this contraction. The outgoing pole of the
infinite-domain operator cannot change just by changing its Gaussian
state. This is exact at fixed quadratic generator, independent of the
finite-box evolution. Replacing the physical evolution by the modular
action of the reduced core would confine operators to that algebra
by construction and would remove the escape channel being tested.

## First nonlinear response, supplementary computation

The radial source is S(F)=sin(2F)+q q_F/x^2. Its second derivative is

    S_FF=-4 sin(2F)+(3 q_F q_FF+q q_FFF)/x^2.

Expanding the mean equation gives a contribution S_FF Var(F)/2.
The ground variance Var(F_i)=X_ii/(alpha_g h x_i^2) is sensitive
to short distances. At high momentum the continuum integrand has
the free behavior 1/(2|k|), giving logarithmic growth. The raw term
cannot fix a cutoff-independent background shift. Instead take the
difference between the squeezed and ground preparations *on the
same background*. With m_i=alpha_g x_i Delta<delta F_i> one obtains

    m_tt + D m = -S_FF Delta X_ii(t)/(2 h x_i^3).

Use zero initial mean difference. The [source calculation](../scripts/phase171_source.py)
uses the low-rank covariance evolution above on all sites and solves
each forced normal mode exactly for a piecewise constant midpoint
source. Compare steps .025 and .0125 and sample every .1. The
field monitor is at x=.4. This difference isolates a finite
state-dependent driving term for smooth preparations. Its propagator
still uses D. It omits a self-consistent correction to D and to the
covariance. The scaled mean is a formal perturbative coefficient.
With alpha_g small, fluctuations of the unscaled field need not be
small. No controlled quantum prediction at electron coupling follows.
