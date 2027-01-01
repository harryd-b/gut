# Phase 238 | Conserved winding at matched twist response

The orientation-averaged current has a positive transverse signal at each
tested resolution. Its magnitude grows by a factor of 23.3 between the
coarsest and finest matched boxes. The two measured momenta give similar
answers within a box. Conservation and this momentum dependence do not
establish a universal Maxwell coefficient. We cannot infer alpha.

## Measurements

R is transverse current power per component divided by 4 sin^2(pi n/L).
The table gives R in millionths with one standard error across eight chains.
H is the dimensionless response to a twist. beta is the dimensionless
nearest-neighbor action coefficient, unrelated to an input electric charge.

| L | beta | H | averaged R, n=1 | averaged R, n=2 | single-pole R, n=1 |
|---:|---:|---:|---:|---:|---:|
| 6 | 2.47002 | 72.90 | 0.327 +/- 0.067 | 0.320 +/- 0.072 | 230.4 |
| 8 | 1.59833 | 73.09 | 1.903 +/- 0.151 | 1.991 +/- 0.108 | 527.2 |
| 10 | 1.20000 | 72.87 | 7.617 +/- 0.265 | 7.726 +/- 0.468 | 988.7 |

All three H means are within 0.31% of the production anchor, inside the
registered 5% tolerance. In a subsequent volume control at beta=1.2, R at
n=1 in the same units was 7.00 +/- 0.42, 6.71 +/- 0.35 and 7.62 +/- 0.26
for L=6,8,10 respectively (the last reuses the anchor). This weak volume
dependence alongside strong bare-coupling dependence is consistent with a
short-distance contribution. Three resolutions cannot determine a continuum
limit. Neither the source prescription nor the action is unique.

## Conditioning and matching

Keep the Phase 237 sphere measure and action conditioned on vanishing
integer boundary degree of every four-cell. Start four chains aligned and
four with small random displacements about that alignment. A proposal
consists of five sweeps in forward or reverse substep order with equal
probability. Each checkerboard Metropolis or reflection substep preserves
the unconstrained weight and is self-adjoint. Mixing a block with its
adjoint gives a reversible proposal. Reject the entire proposed endpoint
if either pole fails. Intermediate proposals are auxiliary and can have
defects. This enforces the condition on sampled states without deleting
currents after sampling. Zero boundary degree need not exclude cancelling
interior singularities.

Use 24 warmup and 32 recorded proposals per pilot chain. Interpolate beta
linearly against pilot H to match the L=10 pilot. Production uses independent
seeds, 48 warmup and 64 recorded proposals per chain, including rejections.
Acceptance was 100%, 100%, 96.875% respectively. The constraint rarely
intervened here. The largest absolute lag-one H correlation was 0.19.
Both starts are ordered. These checks cannot establish mixing across
winding sectors or rule out metastability.

For volume V=L^4 let C be the mean nearest-neighbor dot product. For each
axis mu sum U(x) wedge U(x+mu) over x to get W_mu. Twist only the action,
holding the allowed set fixed. A twist angle divided by L on each link
gives a curvature from the mean plane dot product and a negative variance
of the plane current. Averaging over six internal planes gives C/2 and
|W_mu|^2/6 respectively by symmetry. Normalize by two so perfect alignment
gives L^2 beta. The measured estimator is

    H = L^2 [beta C - beta^2 mean_mu |W_mu|^2 / (3 V)].

This matches one finite-volume observable. It sets no absolute length and
does not ensure all other scales match.

## Orientation and noise

Each of 2,560 stored field measurements across five ensembles used 32
independent uniform target directions and their antipodes. The sign of
the target rotation is fixed. Check both divergences at each measurement.
Longitudinal Fourier amplitudes passed the 1e-10 tolerance. The Phase 237
signed texture checks pass. The vectorized implementation agrees with
the earlier counter on random fields and rejects deliberately rough proposals.

Use the Phase 237 axial Fourier convention divided by sqrt(V). Translation
symmetry gives zero expected amplitude at nonzero momentum. For m independent
antipodal pair amplitudes A_i on one field the estimator is

    (m |mean A_i|^2 - mean |A_i|^2) / (m - 1).

This averages distinct-pair products, removing the positive variance of
finite angular sampling. At L=6 the naive n=1 estimate was 3.92 millionths
versus 0.327 after correction. The CSV includes 8, 16 and 32 pair estimates,
individual pole powers and paired powers. Replaying all seeds with individual
poles recovered the original paired modes within 1e-12 absolute tolerance
and identical thermodynamic observations.

Averaging respects target rotational symmetry and removes the arbitrary
pole. That symmetry alone does not specify which local current couples
to an electromagnetic source. In particular a conserved local addition
can affect the analytic term proportional to momentum squared.

## Next test and reproduction

Separate the local term from correlations at nonzero physical separation.
At matched H the
difference R(n=2)-R(n=1) with paired chain errors in millionths was -0.007 +/- 0.102, 0.088 +/- 0.177 and 0.109 +/- 0.523 respectively. All are consistent with zero. An additive constant in R
drops out of that difference. Next measure the position-space correlator. A surviving nonlocal response would motivate
a source derivation. It would still leave the absolute constant to fix.

Run python -B scripts/phase238_summary.py with NumPy to regenerate
data/phase238/results.csv from split*.npz. These archives store modes and
observations. To repeat the CUDA runs with PyTorch, NumPy and SciPy, run
scripts/phase238_check.py, scripts/phase238.py pilot, scripts/phase238.py run
and scripts/phase238_control.py in order. Device changes can affect streams.
