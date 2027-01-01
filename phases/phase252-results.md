# Phase 252 | What does geometric consistency cost?

[Plan](phase252-plan.md) · [Phase 251](phase251-results.md) ·
[ABC code](../scripts/phase252abc.py) · [DEF code](../scripts/phase252def.py)

**Decision.** For a free massless scalar, the genuine ball generator
contains a correction that cancels the apparent interaction between
disjoint compact preparations. A different, charged assignment already
encodes an inverse Laplacian. Its normalization remains free. No
comparison with measured alpha was made. Units are c = hbar = 1.

## A. Independent intervals fail

Write h=(Rf + partial_s Rg)/sqrt(2 pi) as in 251, with R hereafter
denoting ball radius when used as a number. Set a=pi/R and
v(s)=a(R^2-s^2). Choose increasing pullback coordinate, so a current
test function evolves by D0 h=v h'. The interval map is
s -> R (s/R + tanh(pi u))/(1+(s/R)tanh(pi u)). Reverse all generator
signs for the opposite modular orientation. We suppress the common
normalization in moment tests.

In angular degree l, M_j=integral s^j h must vanish for j<l.
Integration by parts yields

    M_j(D0 h) = a[(j+2) M_(j+1) - j R^2 M_(j-1)].

At j=l-1 the first term generally survives. A unit integral radial
bump shifted by z along the axis acquires a dipole in M_0 with slope
2 pi z/R. At R=4 and z=1.2 this is 1.88495559. Pullback at u=0.1
gives dipole 0.167406, with opposite sign at -z and zero at the center.
See [finite interval test](../data/phase252/interval.csv).

## B. Recovering the ball generator

Let I denote integration from minus infinity to s and L the positive
angular operator -Delta on the unit sphere. For l>0, I h_l is compact
because M_0 vanishes. The correction on the monopole is defined as zero.
Since M_j(I h_l)=-M_(j+1)/(j+1), the unique coefficient for each l>0
in D0 + a c_l I that cancels the defect is

    c_l=l(l+1),        D_ball h = v h' + a L I h.

All lower forbidden moments then vanish too. The six recovered
coefficients are 2, 6, 12, 20, 30, 42. The largest normalized forbidden
residual was 8.3e-12. See [harmonics](../data/phase252/harmonics.csv).
Range preservation alone permits additional generators, for example
spatial rotations. The specified algebra and vacuum fix modular flow.

Independent check using the known conformal massless scalar ball
generator, [Longo and Morsella, equations 1-5](https://arxiv.org/pdf/2012.00565).
In observable labels put V(x)=a(R^2-|x|^2). In our orientation,

    dot g = V f,       dot f = div(V grad g) - 2 a g.

Write F and G for the plane integrals of f and g. Fourier slicing and
the spherical momentum Laplacian give
partial_s Radon(|x|^2 f)=s^2 F' - L I F. Indeed multiplication by
|x|^2 is minus the momentum Laplacian, whose angular term is L/k^2.
Thus partial_s Radon(V f)=v F'+a L I F. For g, use
div(V grad g)-2a g=Delta(Vg)+2a x.grad g+4a g and
Radon(x.grad g)=s G'-2G. This gives v G'' + a L G, proving the
formula on both labels. Direct plane integration checks displaced
radial inputs at four offsets and four orientations, with maximum
absolute errors 5.1e-13 and 7.2e-12 for the two labels.
See [ball checks](../data/phase252/ball.csv).

## C. The apparent Coulomb term cancels

For compact coherent inputs the quadratic form in this orientation is
one half the symplectic pairing of h with D h. With normalized angular
average and the Phase 251 scale included in h this is

    Q = (1/2) average integral [v (h')^2 - a |grad_sphere h|^2] ds
      = (1/2) integral [V(f^2 + |grad g|^2) + 2 a g^2] d^3x.

The negative sign follows by integrating the primitive term by parts.
The second expression also follows directly from the canonical bracket
in B. It is local, so the polarized cross term is zero for any two
disjoint compact inputs. This concerns the coherent modular quadratic
form, not the entanglement entropy or a measured mechanical potential.

Take g=0, two equal-shape round f bumps of integrals A and B centered
at axial positions z1=c-d/2 and z2=c+d/2. Both lie inside the ball.
Let H be the autocorrelation of the unit-integral plane profile, so
integral H=1, supported strictly between -d and d. The angular cross
term uses grad mu squared = 1-mu^2 and the derivative correlation
-H''(d mu). Integrating twice gives
average_mu (1-mu^2)(-H''(d mu)) = 1/d^3. Hence

    Q_correction,cross = -A B z1 z2/(2 R d^3)
                       = A B/(8 R d) - A B c^2/(2 R d^3),
    Q_interval,cross   = -Q_correction,cross.

For R=12, c=0 and A=B=1 in model units:

| d | Interval | Correction | Total, analytic |
|---:|---:|---:|---:|
| 2 | -0.00520833 | 0.00520833 | 0 |
| 4 | -0.00260417 | 0.00260417 | 0 |
| 8 | -0.00130208 | 0.00130208 | 0 |
| 16 | -0.00065104 | 0.00065104 | 0 |

Moving one center to the origin makes both terms zero. Doubling both
amplitudes multiplies each by four. The two pieces were integrated
separately over the overlap in (s,mu), including both signs and
two quadrature orders. Across [144 cases](../data/phase252/pair.csv)
the largest absolute sum was 1.41e-12 or less. The exact local proof
is independent of the quadrature. The smearing integrals have length
units for the canonical scalar in 3+1 dimensions, not unit charge.

## D. What changes for actual winding?

Phase 251 normalizes a test function h. A coherent line current shift
in the earlier convention is j=h' up to sign. A compact h carries
zero net line charge. Requiring j=Q_* Radon(rho) instead gives

    h_hat(n,k) = Q_* rho_hat(kn)/(i k).

For one unit winding the squared one-particle norm then contains
Q_*^2 integral dk/(2 pi k) near zero. This is outside the original
vacuum displacement space. It does not forbid charged sectors. With
Q_*=1 each low-frequency decade contributes log(10)/(2 pi), about
0.366468. For the neutral pair at d=4 the sixth decade contributes
4.20e-11. See [infrared test](../data/phase252/infrared.csv).

For a neutral pair the primitive is compact on each line. Yet its
zeroth moment is minus Q_* times the projected dipole. It violates
the ball condition for a nonzero dipole. The Phase 251 inverse gives

    f=0,    g_hat(p)=-sqrt(2 pi) Q_* rho_hat(p)/|p|^2.

Thus this assignment encodes a noncompact Poisson field. For a
positive unit round core at +d/2 and negative one at -d/2, beyond
both supports on the positive axis,

    g(z) = -Q_* d / [sqrt(8 pi) (z^2-d^2/4)].

[Shell quadrature](../data/phase252/neutral.csv) with the Phase 207
core verifies this for three separations. The full-space free field
energy at this instant is (1/2) integral |grad g|^2 =
(Q_*^2/4) double integral rho(x)rho(y)/|x-y|. This reproduces Phase
209 with its specified source assignment. No source-free equilibrium
or dynamical maintenance of g by winding follows. Applying C's compact
ball identity to this pair inside a finite ball would be invalid.

As a nonlinear control, glue the Phase 207 unit maps across their
common constant exterior. Pointwise only one gradient can be nonzero,
so the local sigma energy is additive. The [numerical test](../data/phase252/cores.csv)
recovered signed degrees and sigma cross terms below 5.1e-12 in
magnitude. These are initial configurations, not relaxed particles.
The [244 bracket](../data/phase252/winding.csv) again changes with
shear and probe width. No scalar rescaling gives the winding response.
Adding w times the Phase 209 functional preserves the free linearized
wave and the equal-time density bracket while giving a cross energy
of sign times w/(2d). Supplied weights 0.5, 1, 2 yield absolute
coefficients 0.25, 0.5, 1. All are controls, not predictions.

## E. Planck area and information

Use angular degrees 0 through L and N independent line moments starting
at zero. For each l the lowest min(l,N) moments must vanish in each
of 2l+1 real components. This is a rank count for independent moment
coordinates (finite moment functionals are independent on test functions).

    total = N (L+1)^2
    forbidden = sum_l (2l+1) min(l,N)
              = L(L+1)(4L+5)/6 for N>=L.

At L=64 the rank is 180960. At the same angular resolution changing
N from 65 to 130 to 260 gives fractions 0.658935, 0.329467, 0.164734.
[All cutoffs](../data/phase252/rank.csv) also check the complementary
count. Taking L proportional to R/Planck length makes the angular
count scale as area, but the saturated forbidden rank grows cubically
in L. A different radial prescription changes the fraction. A real
linear constraint is not a bit without a state ensemble, noise floor
and coding rule. The [black-hole entropy law](https://www.scholarpedia.org/article/Bekenstein-Hawking_entropy)
A/(4 Planck area ln 2) in bits was not assumed for an ordinary ball.
No regulator-independent information ratio follows from this count.

## F. Coefficient audit

Even if one divides C by the central time conversion pi R and multiplies
by d, the centered correction alone gives A B/(8 pi R^2). It depends
on amplitude and ball choice. The total is exactly zero, with maximum
[scaled residual](../data/phase252/audit.csv) below 5.4e-14. This
diagnostic conversion is not a shared physical clock for the two sites.
The charged construction gives lambda Q_*^2/2 with the Phase 210
conversion lambda. Even granting lambda=1, Q_* remains unselected.
No coefficient passed the registration. Zero in C is not a prediction
of zero electromagnetic coupling.

## Next test and reproduction

Determine whether the winding algebra itself forces a nonlocal field
with the Poisson boundary condition and a fixed residue. Test the
time derivative of that condition against the neutral equations and
the current response before introducing an independent gauge action.
A static assignment alone already builds the distance law into the data.

Run python -B scripts/phase252abc.py then python -B scripts/phase252def.py
from the repository root with NumPy and SciPy. The second script
reads pair.csv and reuses the 207 and 244 profiles.
