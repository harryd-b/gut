# Phase 243 | What enforces inverse-length energy?

**The neutral field supplies a four-derivative logarithmic correction
under ordinary one-loop quantization. It does not fix a finite electric
coupling.** For disjoint compact cores the local terms have exactly zero
interaction energy. The conditional Phase 209 information measurement
passes the separated-charge test and still lacks an energy calibration.

## Classical geometry

[Phase 161](phase161-equations.md) uses a unit S3 map U. In flat space
set G_ij = partial_i U dot partial_j U, T=tr G and B=tr(G^2). Two
independent rotation-invariant scalars quartic in first derivatives are
T^2 and B. A rank-one gradient has B=T^2. Two equal orthogonal gradients
give B=T^2/2. Their coefficients are independent under these symmetries.
The sum of squared parallelogram areas is (T^2-B)/2. It is a natural
geometrical invariant. Neither its presence nor its coefficient in the
energy follows from the unit constraint. This argument concerns the
first-derivative polynomial basis, not all higher-derivative actions.

[Phase 158](phase158-results.md) supplied a quartic coefficient for a
different Hopf target. Its two-form construction does not carry over as
a universal electric flux law. In particular, if a globally regular
two-form F on S3 gave dF equal to normalized volume, integration on S3
would give 0=1 by Stokes' theorem. On space, a field built locally from
derivatives of a compact map also vanishes on a distant sphere. Either
argument obstructs obtaining nonzero net flux this way. Nonlocal
reconstruction or extra fields evade the premises.

The Phase 237 nearest-neighbor action has discretization corrections.
For U=(cos kx,sin kx,0,0), a stride s at spacing h gives gradient
density (1-cos(s h k))/(s h)^2, omitting f^2. The correction to k^2/2
is -s^2 h^2 k^4/24 at leading order. The stride-one and stride-two
checks at k=1 converge to different coefficients and both corrections
vanish. This test of a stencil does not identify a physical cutoff.

## Conditional quantum calculation

Quantize only the neutral two-derivative sigma sector on a flat Euclidean
four-dimensional base. This extra assumption is separate from the
classical model and finite lattice sampler. In an orthonormal tangent
frame write v_mu for the three components of partial_mu U. Here G and
T include time. The unit sphere curvature gives the tangent fluctuation
operator -D^2-X with X=T I-sum_mu v_mu v_mu^t. Its connection curvature
is Omega_mn=v_m v_n^t-v_n v_m^t, up to convention for overall sign.

The integrated flat-space heat coefficient a4, dropping a total derivative
for smooth backgrounds without boundary and stripping (4 pi)^(-2), uses

    tr(X^2) = T^2 + B
    sum_mn tr(Omega_mn Omega_mn) = -2(T^2-B)
    H4 = tr(X^2)/2 + sum_mn tr(Omega_mn Omega_mn)/12
       = T^2/3 + 2 B/3.

The factor 1/2 for a real-field log determinant and the sign convention
for subtraction are separate from H4. The contraction was checked on
96 tangent matrices, including ranks one through three. The relative
coefficients agree with the two-flavor unit O(4) effective theory.
This is established sigma-model behavior. It fixes a logarithmic
divergence and hence scale dependence. A finite renormalization condition
is still needed. The combination is not proportional to the squared
area invariant, which vanishes for rank one. No positive stabilizing
energy, new photon or physical value for a counterterm follows.
The complete nonlocal determinant and gravitational fluctuations were
not evaluated. The target metric is internal, not a derived spacetime
metric.

## Scale and shape at fixed winding

Use [Phase 207](../scripts/phase207.py) with dimensionless radius y=r/R.
Within y<0.75 replace y by y[1+w(1-(y/0.75)^2)] for w=0 or 0.35.
This is monotone and preserves the support boundary. Inverting the
target triplet reverses degree. Test R=0.5,1,2,4. The table gives
1024-node results. Local entries are integrals, not fitted energies.

| Profile | Absolute degree | E2/(f^2 R) | R times area square integral | R times H4 integral | R times P |
|---|---:|---:|---:|---:|---:|
| Original | 1.000000 | 20.1991 | 277.254 | 1477.359 | 0.60564 |
| Reshaped | 1.000000 | 14.1280 | 332.442 | 1423.957 | 0.77649 |

Changing size cancels exactly in the last three columns for a fixed
shape and coefficients. Changing shape at fixed degree changes all
three. For the quantum calculation the table refers only to the local
logarithmic density. Running couplings can introduce logarithms of R.
The coarsest exploratory grid of 128 nodes missed the degree tolerance
of 3e-6 for the warped core. All reported grids (256, 512, 1024) passed
without relaxing that tolerance.

## Separate two cores

Use R=1 and distances d=2,4,8,16. The maps equal the vacuum outside
radius 0.75. Every vacuum-subtracted local density evaluated on these
disjoint test profiles integrates to the sum of the isolated results.
This proves zero local cross energy without numerical subtraction.
Relaxed dynamical solutions with tails need a separate analysis.

For [Phase 209](phase209-results.md) the proposed angular average gives
P = (1/4) integral rho(x) rho(y)/|x-y| dx dy for degree density rho.
The density scales as R^-3, so P scales as R^-1 without a new local
quartic term. Equivalently a massless inverse Laplacian removes two
derivatives from a pair of cubic densities in the scale count.
The two cross terms and the spherical shell identity give

    P_pair - P_1 - P_2 = W_1 W_2 / (2d).

For both profiles the numerical shell average gave 2d times the
difference equal to +1 for equal signs and -1 for opposite signs
within 4e-8 at 1024 nodes. At d=2 the result is +/-0.25, at d=16
it is +/-0.03125. These are translation-mean units. The shape
independence of the interaction contrasts with the self-energy.

[Phase 210](phase210-results.md) still gives alpha_model=lambda Q_*^2/2
when each unit carries record charge Q_* and lambda converts P to energy
in units of hbar c. Neither numerical factor 1/2 nor the one-loop ratios
determine that product. [Phase 242](phase242-results.md) converts an
already normalized exterior energy into horizon entropy. It supplies
no additional matching equation here.

## Decision and next test

Prioritize the nonlocal kernel. Test whether the same conserved generator
can produce both the Phase 209 projected translations and the evolution
of a unit winding probe, with the normalization fixed by a physical
symmetry or constraint. Require an explicit consistency equation that
excludes the Phase 210 rescaling. If the projected current is merely
a readout, the information interpretation remains conditional.

## References and reproduction

* D. V. Vassilevich, [Heat kernel expansion](https://arxiv.org/abs/hep-th/0306138),
  equation 4.28 for the Laplace-type coefficient.
* Ulf-G. Meissner, [Recent Developments in Chiral Perturbation Theory](https://arxiv.org/abs/hep-ph/9302247),
  Appendix A for the two-flavor unit-vector convention and running.
* Run python -B scripts/phase243.py with NumPy and SciPy. Set the
  environment variable OPENBLAS_NUM_THREADS to 1 for the recorded run.
  Tables are in data/phase243. No empirical charge or alpha enters.
