# Phase 255 | A signed pair cost from shared face records

[Registration](phase255-plan.md) · [Phase 254](phase254-results.md) ·
[Shared and integer models](../scripts/phase255abe.py) ·
[Pair calculations](../scripts/phase255cd.py)

**Conditional result.** A local divergence constraint and independent
Gaussian reference weights on shared faces generate a signed cost
asymptotic to q1 q2/(4 pi v d) in three dimensions. Here v is the
variance per face and d is in lattice steps. An outer record alone
has zero separation slope. The model assumes a Gauss law at every
cell. It does not derive that law from winding or convert cost into
physical energy. The finite integer model checks the signs separately.

## A. One microscopic configuration for all surfaces

Use Phase 254's open L by L by L cubic array. Each internal face has
one real variable F, entering adjacent cells with opposite signs.
Every external face has a separate link to a grounded exterior.
Let D denote oriented incidence, positive for outgoing flux. Before
conditioning, take independent mean-zero Gaussian face values of
variance v. The shared record postulate is D F = q, exactly in each
sample. It is stronger than constraining means as in 254.

Let S=v D D^T. Starting with an unconstrained sample X, form

    F = X + v D^T S^-1 (q - D X).

This is the Gaussian conditional distribution. The random residual
is uncorrelated with D X and hence independent of it. For any region,
summing cell equations telescopes to the flux on its boundary. No
copies or independent costs are assigned to nested surfaces.

On a side-five array with a central unit source we tested 128 draws
for each of four variances. The three concentric cubes of widths
1, 3, 5 each recorded one to within 2.1e-14. Their full fluxes are
deterministic. The positive-x face patches have mean 1/6 and successive
correlations 0.11709 and 0.31960. The inner and outer correlation is
0.05257. These are conditional covariance calculations, not sample fits.
See [nested.csv](../data/phase255/nested.csv).

## B. Removing an observation versus removing a constraint

Integrating out the middle patch by a Schur complement of the patch
precision reproduces the direct two-patch covariance to within 4e-15.
The omitted patch need not be seen by an observer.

The negative log density of D X at q relative to its value at zero is

    I(q) = q^T S^-1 q / 2.

This is also the minimum quadratic cost, since the determinant cancels
and the least-norm solution is v D^T S^-1 q. It is not the relative
entropy of two singular exact-charge conditional measures.

Eliminate the empty cells O while retaining their zero sources. The
effective variance at center c is S_cc - S_cO S_OO^-1 S_Oc. If we
forget all the other charges, the marginal variance is simply S_cc.

| v | Full cost | Empty cells eliminated | Other charges forgotten |
|---:|---:|---:|---:|
| .25 | .457912 | .457912 | .333333 |
| .5 | .228956 | .228956 | .166667 |
| 1 | .114478 | .114478 | .083333 |
| 2 | .057239 | .057239 | .041667 |

Elimination preserves the inherited law at every v. It can introduce
couplings between retained cells. Replacing it by a new independent
shell model is an extra assumption. Consistency alone fixes no v.

## C. Subtract both self costs

For distinct source sites A and B define

    W = I(q1 e_A + q2 e_B) - I(q1 e_A) - I(q2 e_B) + I(0)
      = (q1 q2 / v) G_AB,    G = (D D^T)^-1.

There is no distance kernel in the reference weights. The incidence
constraint produces a nearest-neighbor Laplacian, so inversion is
precisely where the static Green function enters. For the infinite
lattice the Fourier symbol is 2 sum_i (1-cos k_i). Writing its
reciprocal as the integral of exp(-t symbol) gives at integer offset n

    G(n) = integral_0^infinity product_i [exp(-2t) I_|n_i|(2t)] dt,

where I_m denotes a modified Bessel function. The script integrates
the scaled functions and checks 6[G(0)-G(1,0,0)]=1. The symbol starts
at |k|^2, whose continuum inverse has leading term 1/(4 pi d) by
unit flux on a sphere. The lattice corrections depend on direction.
The infinite-volume integral converges at zero momentum in 3D.

| Axial distance | Equal signs, v=1 | Opposite signs, v=1 | 4 pi d times magnitude |
|---:|---:|---:|---:|
| 4 | .02028887 | -.02028887 | 1.019830 |
| 8 | .00998805 | -.00998805 | 1.004108 |
| 16 | .00497851 | -.00497851 | 1.000988 |
| 32 | .00248740 | -.00248740 | 1.000245 |
| 64 | .00124347 | -.00124347 | 1.000061 |

The signed term can be negative while the full cost stays positive.
For example one isolated unit costs 0.1263655 at v=1. See
[pairs.csv](../data/phase255/pairs.csv).

Independently, a finite box uses sine modes with eigenvalues
2-2 cos(pi j/(L+1)) summed over three axes. For L=9 a direct sparse
incidence solve and face sum of squares reproduce the single and
joint costs within 1e-12. The boundary matters: at axial d=4 the
finite result rises from 38.47% of the infinite answer at L=9 to
97.34% at L=257. Even the latter box retains only 58.59% at d=64.
The large-distance fits therefore use the infinite integral.
See [boxes.csv](../data/phase255/boxes.csv).

## D. Which direction lowers the cost?

Positive outward slope below means minus the radial derivative of W
is positive. We used central differences along each lattice ray,
dividing by the Euclidean separation change. Logs were fitted at
8,16,32,64 multiples of each direction vector.

| Direction | Cost power | Slope power, one step | Slope power, fixed midpoint |
|---|---:|---:|---:|
| Axis | -1.00186 | -2.01313 | -2.03606 |
| Face diagonal | -0.99979 | -2.00650 | -2.02852 |
| Body diagonal | -0.99961 | -2.00590 | -2.02784 |

The one-step stencil shifts the lattice origin for odd separations.
The two-step stencil moves both sites by one step about the same
fixed midpoint. Both meet the registered tolerance. Equal signs
lower the cost by moving apart, opposite signs by moving together.
This sign holds on every tested ray and for centered pairs in the
finite boxes. See [powers.csv](../data/phase255/powers.csv) and
[fixed.csv](../data/phase255/fixed.csv). A mechanical interpretation
requires a positive energy per nat and a dynamical law.

Control: recording only the total across 6 L^2 exterior faces gives
I_outer=(q1+q2)^2/(12 v L^2). Its connected term q1 q2/(6 v L^2)
is independent of separation. With no record requirement there is
no cost. The local source constraint is essential to this result.

## E. Equal capacity does not fix the coefficient

Repeat with the Phase 254 designs on a 2 by 2 by 2 open cube. Each of
36 faces carries one of eight microstates with counts (a,8-2a,a)
for values (-1,0,1). Both designs have 108 bits of raw capacity,
the same geometry and identical integer charge units. Enforce every
cell equation exactly. Sum over four internal links in each square
layer and four shared vertical links. The three outward faces at
each vertex contribute a triple convolution. Products over layers
and final sums use arbitrary-precision integers. For sector counts Z
the signed cost is log[Z(A) Z(B)/(Z(AB) Z(0))].

| a | Distance | Equal signs | Opposite signs |
|---:|---:|---:|---:|
| 1 | 1 | .116011 | -.201913 |
| 1 | sqrt(2) | .037145 | -.054940 |
| 1 | sqrt(3) | .015970 | -.020801 |
| 2 | 1 | .065889 | -.064490 |
| 2 | sqrt(2) | .024755 | -.024617 |
| 2 | sqrt(3) | .012785 | -.012754 |

[Exact counts](../data/phase255/integer.csv) preserve charge reversal.
The signs and distance ordering persist. Equal and opposite magnitudes
are not generally identical. This small open cube supplies no
large-distance power estimate for integer charges.

In the Gaussian model doubling v halves the signed cost with unchanged
gluing and normalized patch correlations. If a lattice step has length
ell, one physical unit is q0 in face units, and a nat is assigned energy
epsilon, matching a physical Coulomb law would give

    alpha_model = epsilon ell q0^2 / (4 pi v hbar c).

The combination is dimensionless. Capacity alone supplies neither
the variance at fixed charge nor the energy conversion. A simultaneous
change of flux units rescales q0 squared and v together. No measured
coupling was used.

## Decision and next test

Test the bounded integer model on larger volumes and check for a
long-distance Coulomb regime versus confinement or screening. Compare
the pair coefficient with an independently measured long-wavelength
flux variance in the same ensemble. This could tie two observables
together while leaving the microscopic weights to be derived. The
remaining bridge to winding is the exact local record postulate.

Reproduce with NumPy and SciPy from the root:

    python -B scripts/phase255abe.py
    python -B scripts/phase255cd.py
