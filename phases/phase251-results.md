# Phase 251 | Complete globally, constrained locally

[Plan](phase251-plan.md) · [Phase 250](phase250-results.md)

**For one free massless scalar the directional representation is
invertible and preserves the vacuum and commutators. A spatial ball
maps to a proper subset of the profiles in the corresponding line
intervals.** The distinction matters for using half-line modular
flows as clocks for local matter. Results are conditional on the
free field, a common scale, and the specified action of translations.

## A. Reconstruction

[Code](../scripts/phase251ab.py) · [Errors](../data/phase251/global.csv)

Use a real equal-time observable phi(f)+pi(g) on R^3. These labels
are smearing functions. The corresponding classical phase-space data
can equally be parametrized by the canonical symplectic pairing.
Use forward Fourier transform exp(-i p.x) without prefactors. Let R
integrate over a plane n.x=s with Euclidean area. The proposed real
line test function and its positive-frequency transform are

    h(n,s) = (Rf + partial_s Rg)/sqrt(2 pi)
    A(n,k) = sqrt(2 pi) h_hat(n,k) = F(kn) + i k G(kn),   k>0.

Here F and G are the 3D transforms. The slice identity follows by
integrating first along the plane and then in s. The derivative is
essential for the canonical momentum. Let B(n,k)=conjugate A(-n,k).
Reality yields

    F(kn) = (A+B)/2,       G(kn) = (A-B)/(2 i k).

This recovers both labels for every nonzero momentum. The single
zero mode has zero measure in this infinite-volume vacuum norm.
Constant backgrounds, discrete zero modes, charged sectors and
singular infrared data require separate treatment. Inversion of G
is not uniformly conditioned at k=0 in an unweighted pointwise norm.

In the completed one-particle space an arbitrary positive-frequency
amplitude of finite norm has such an inverse: the outputs obey Fourier
reality and are square integrable in the respective weighted norms
of B. Smooth packets away from the origin are dense by cutoff and
smoothing. Keeping one hemisphere alone loses data in this completion:
an amplitude supported on the other hemisphere is invisible. This
does not assert nonuniqueness of analytic continuation for compact
spatial input. A single field label without momentum has redundancy.

Multiplication by exp(i k t) yields the exact free observable evolution

    F_t = cos(kt) F - k sin(kt) G
    G_t = sin(kt) F/k + cos(kt) G.

Spatial shifts multiply both by exp(-i k n.x). The numerical tests
use displaced, anisotropic Gaussian marginals, including off-diagonal
covariances and signed mixtures. On the fine grid every inverse,
translation and time evolution error was below 2.2e-14. This is a
consistency check. The inverse formula establishes the general result.

## B. Quantum normalization

[Pairwise checks](../data/phase251/pairs.csv)

Let primes denote a second input. With normalized angular average,
the line-current positive-frequency product is

    W = average_n integral_0^infinity dk k conjugate(h_hat) h_hat'/(2 pi)
      = integral d^3p conjugate(F+i|p|G) (F'+i|p|G')
                       / [2 |p| (2 pi)^3].

The equality is polar integration with d^3p=k^2 dk dOmega. This
fixes the coefficient in A for the chosen conventions and yields
the 1/(2 pi) coefficient for a pair of plane profiles in Phase 250.
The real part gives the symmetrized vacuum covariance with weights
1/(2|p|) and |p|/2. By Fourier reality and Parseval,

    2 Im W = integral (f g' - g f') d^3x.

Thus the Weyl relations and Gaussian vacuum expectations agree.
Second quantization implements the global free Fock equivalence.
This also distinguishes the construction from treating the winding
projection itself as a canonical line wave in Phase 244.

Independent Cartesian check: represent 1/|p| by a Gaussian integral
over a positive parameter. Integrate the three momentum components
analytically, inserting |p|^2 for the momentum block. The mixed block
is half the spatial overlap times i. Compare all 36 ordered pairs
with angular and radial quadrature on the lines.

| Polar order | Max covariance error | Max canonical bracket error |
|---:|---:|---:|
| 12 | 2.42e-8 | 7.70e-9 |
| 20 | 3.18e-14 | 1.29e-14 |
| 32 | 1.04e-16 | 1.53e-16 |

These are absolute numerical residuals for the chosen smooth data.

## C. Which choices are forced?

[Code](../scripts/phase251c.py) · [Support checks](../data/phase251/support.csv)

### Global freedom

Fix multiplicity one, a complex-linear one-particle unitary, and
the same translations and rotations on the two realizations. Two
candidate maps differ by a unitary commuting with translations.
The joint spatial spectrum p=kn is simple almost everywhere, so
this is multiplication by a phase. Rotations reduce it to exp(i theta(k)).
Every such phase preserves A's dynamics and B's product. The test
theta=.37+.2 k^2 changed the fine-grid Gram matrix by less than 4e-18.

If both maps also intertwine the same full dilation group of 250B,
the phase must be invariant under all positive rescalings, hence
constant almost everywhere. This still leaves a real-profile
transformation cos(theta) h - sin(theta) Hilbert(h), using Fourier
multiplier -i sign(k) for the Hilbert transform. For a nonnegative
nonzero compact bump its Hilbert transform is nonzero beyond the
right endpoint by the integral formula. Requiring every supported
ball profile to stay inside its projected intervals therefore leaves
only the common sign. This is conditional uniqueness relative to a
fixed realization of dilations. It does not derive those dilations
or show that they act geometrically on spatial balls.

### Cross-direction constraints

For a ball centered at the origin of radius b, h vanishes for |s|>b.
That fact alone is insufficient. Suppress the common normalization
and define M_j(n)=integral s^j sqrt(2 pi) h(n,s) ds. Then

    M_j(n) = integral (n.x)^j f(x) dx
             - j integral (n.x)^(j-1) g(x) dx,

omitting the second term at j=0. In particular M_0 is constant. More
generally M_j must be a spherical polynomial of degree at most j.

For smooth real profiles compactly supported inside the stated strips
these conditions for every j also suffice. Split under (n,s) to
(-n,-s). The even part has moments of parity j and degree at most j,
hence restrictions of homogeneous polynomials of degree j by factors
of n.n. The odd part has zero integral by the zeroth condition.
Its primitive from minus infinity is even, compactly supported, and
has moment j equal to minus the odd part's moment j+1 divided by j+1.
That moment has parity j and degree at most j. Apply the classical
Radon range and support theorems to the even part and the primitive
separately. This gives f and g supported in the ball. For translated
balls first recenter s by n.x_center. This statement concerns smooth
test functions, not a characterization of an arbitrary local closure.
See Helgason, The Radon Transform, 2nd ed., chapter I, and
[range conditions in integral geometry](https://math.pku.edu.cn/teachers/jiangm/courses/IRIA/IRIA-dvi.pdf#page=57).

### Explicit obstruction

Let B(s) be the plane integral of a unit-mass radial bump in the
unit ball. Take sqrt(2 pi) h=P2(n_z) B(s), with P_l the Legendre
polynomial. All intervals pass, yet M_0=P2(n_z). This antipodally
even profile has g=0. Its inverse on the positive z axis at r>1 is

    f(0,0,r) = -3/(4 pi r^3).

Indeed the inverse Fourier transform in polar coordinates gives
-1/(8 pi^2) times the spherical integral of the second s derivative
of sqrt(2 pi) h at s=n.x. Substituting s=r n_z and integrating by
parts twice gives the result. P4(n_z) B''(s) passes the zeroth and
first tests but fails the second, with exterior -105/(4 pi r^5).
Both formulas hold for smooth bumps. The numerical check used the
finite-smoothness polynomial B proportional to (1-s^2)^6 on [-1,1].

| Axis radius | Ordinary bump | P2 example | P4 example |
|---:|---:|---:|---:|
| 1.5 | 0 | -0.070736 | -1.100330 |
| 2 | 0 | -0.029842 | -0.261114 |
| 4 | 0 | -0.003730 | -0.008160 |
| 8 | 0 | -0.000466 | -0.000255 |

A momentum test supported near any nonzero exterior value has nonzero
canonical bracket with this reconstruction. Every ball-localized
input has zero bracket there. Continuity of the symplectic form in
the vacuum norm keeps this witness outside the closed real ball
subspace too. Thus simply assigning independent intervals to all
directions admits extra observables even after completion.

## Decision

The free scalar representation works globally. A ball requires
relations among directions. Global equivalence does not identify
the modular flow of a ball with the product of interval flows.
A direct next test is to apply the independent interval modular
transformations to genuine ball data and measure the first violated
moment. Compare against the modular group of the constrained algebra.
The geometry, free dispersion, representation and vacuum remain
inputs. No electromagnetic coupling or charged clock has been derived.

Run python -B scripts/phase251ab.py and python -B scripts/phase251c.py
from the repository root with NumPy and SciPy.
