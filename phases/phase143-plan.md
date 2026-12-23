# Phase 143 | Does relative phase add an independent identity?

23 December 2026. Proposed protocol before experiments. Base 1bf67f2.
[First-band derivation](phase142-analysis.md) and [full angular power](phase142-angular.md).

## Decision

On one fixed marked curvature -1 surface, can two existing field
configurations have the same complete signed periods and the same
angular powers, yet differ by an observable phase relation that
survives geodesic transport? If so, is that distinction discrete or
continuously adjustable? Report these questions separately.

Use the unit tangent bundle, normalized Liouville measure and forward
transport U_s from Phase 142. For a real one-form beta prepare
F(x,v)=beta_x(v). Use no fitted interaction, physical time conversion
or assumed particle label. Match periods on the initial one-forms.
After transport the signal generally has higher angular weights and
need no longer be a one-form. Do not assign new periods to it by fiat.

## A. Establish the baseline analytically

1. If two harmonic forms agree on a full integral basis of cycles,
   their difference is df by path integration. Harmonicity and
   integration by parts force df=0. Close the independent-label claim
   in this class. Check the [Hodge theorem background](https://people.maths.ox.ac.uk/~joyce/KahlerGeom2022/KG5%2B6.pdf).
   One winding count or a phase known only modulo a period is weaker.
2. At fixed x write c_k for the angular Fourier coefficient with
   exponent -ik theta. A rotated frame multiplies it by exp(ik delta).
   Test the complex bispectrum B_mn=c_m c_n conjugate(c_(m+n)).
   Divide by its magnitude only where all factors are resolved.
   Record real and imaginary parts. Reflection conjugates it. A phase
   surviving local frame rotation can still depend on position.
   [Bendory et al.](https://arxiv.org/abs/1705.00641) motivate the
   invariant. Prove what applies here directly. Do not assume complete
   recovery when Fourier coefficients vanish.
3. Use the centred disk expansion of Phase 142. For s>0 each positive
   coefficient is proportional to (1-r^2) r^(k-1) h_(k-1)(x) with
   r=tanh(s/2). Test whether the normalized phases are independent of
   s at fixed x. Check s=0, zeros of h, and decay of the raw product.
   A ratio of fading signals can be formally constant while unusable
   at fixed precision. Mixing of fixed linear correlations alone
   cannot settle this nonlinear question.

## B. Build a comparison that winding cannot decide

Use the harmonic basis and exact gradients already present in
[Phase 142](../scripts/phase142_test.py). Compare beta+ = alpha + df
and beta- = alpha - df. They have identical signed periods and equal
total norm by integration by parts. The exact part is a physical
distinction only if the permitted observations are sensitive to it.
If exact additions are identified as gauge, report the collapse.

**Primary power test.** Determine whether the global angular powers
||P_k U_s F||^2 agree for every k and s, including k=0. Reduce the
difference to the cross term. Try proving orthogonality using the
following route on the oriented hyperbolic unit tangent bundle.
First show the harmonic signal has zero circular average after any
geodesic displacement. Use rotations and geodesic translations in
the rotation-translation-rotation decomposition of PSL(2,R) to test
orthogonality to every translate of a lifted scalar. Differentiate
for Xf and project in angle. Check domains and left/right conventions.
If this fails, retain the mismatch. Equal initial norms alone cannot
establish matching powers after transport.

**Primary persistence test.** Compare the normalized fourth moments
integral F^4 / (integral F^2)^2. Volume preservation makes this a
fixed nonlinear statistic. Expand the difference and reduce it to a
surface integral. Look for an analytic witness by taking f supported
in a small patch where alpha is nonzero and giving its derivative
unequal positive and negative lobes. Include the transverse cutoff.
This is a diagnostic scalar probe, with no modification to the flow.
If unequal, the pair cannot be related by a measure-preserving
isometry, frame change, transport shift or overall sign. A fourth
moment difference can reflect spatial amplitude structure. It is
insufficient evidence for a specifically phase-only distinction.

**Stronger phase test.** Compare local magnitudes |c_k(x)| alongside
the phases at the same marked sites. For a claim of information beyond
local magnitudes require matched local powers in the tested bands.
Report a separate verdict for the weaker global power match. Compare
the quartic angular product c_1 c_3 conjugate(c_2)^2, which also
survives overall sign. Exclude artefacts of changing origin, selecting
a different site for each field or reversing the orientation. At
s=0 a one-form has only weights +/-1. A free three-mode trigonometric
example is a pipeline control only.

## C. Numerical protocol

* Develop on O and A+20. Freeze scripts and tolerances before B-20.
  Run the low-band harmonic check across all 13 inputs. Count reflected
  A pairs as consistency controls. Reuse the [tangent transport](../scripts/phase142_field.py)
  and Phase 141 eigenfunction caches. For the three control surfaces
  use four harmonic basis forms and three lowest exact gradients.
  Normalize each component to unit RMS. At a degenerate eigenvalue
  use the entire subspace and test basis rotations. Label individual
  basis-dependent observations as such.
* Use meshes 5 and 6, 256, 512 and 1024 angles, distances 0, 0.5,
  1, 2, 3 and 4. Use the four Phase 142 sites and area-weighted
  quadrature at 512 and 2048 positions for global checks. Batch large
  grids. Independent spatial and angular refinement ladders may share
  a 256-angle, 512-position reference. Record every failed comparison.
  Verify the projected angular power sum against total norm, including
  the mean and Nyquist terms. Compare the first eight bands individually
  and the total remaining power. Check higher resolution if unresolved.
* Use B_11, B_12 and the quartic above. Require each input amplitude
  above 1% of the initial global RMS and ten times its observed
  numerical uncertainty. Report the fraction excluded and the raw
  product alongside its phase. Use wrapped angular distances. Check
  frame shifts of 0.37 and 1.13 radians, reflection and a synthetic
  power-matched pair with one shifted phase. Reject a broken control.
  Add deterministic coefficient perturbations of 0.1% and 1% of RMS
  to test whether a putative phase reading survives finite precision.
* For each dimensionless statistic use e equal to the largest change
  under separate mesh, spatial and angular refinements, floored at
  1e-8. Compare paired differences using their own refinement changes.
  Require power discrepancies below 0.5% of total and consistent with
  zero within 3e. A resolved difference must exceed 5e and either
  0.01 for normalized moments or 0.1 radian for phases. Require phase
  drift below 0.05 radian for finite-window stability. Mark ambiguous
  cases unresolved. These are sensitivity screens, not proof of
  equality or perpetual observability. Retain all pairs, including
  symmetry-forced ties, and publish the worst errors.

## D. Selection test and stopping rule

Try a continuous path alpha + cos(t) df + sin(t) dg, 0 <= t <= pi,
with orthogonal equal-norm gradients. Check periods, norm and every
power constraint along the path. For matching power at all times
investigate f,g in one degenerate scalar eigenspace and justify any
claim that the band norm is scalar on it. If that path fails, identify
the failing constraint. One failed interpolation does not prove
disconnectedness. Include the unrestricted alpha + t df path as a
weaker control that preserves periods only.

Classify the outcome as redundant information, extra continuous data,
or a candidate discrete distinction requiring proof of separation
under specified admissible perturbations. State whether a measurement
requires full phase-space access, a marked position, a time series
or an available E7 record. No inference to particle stability,
irreducibility or primes from a phase difference alone.

Commit derivations, code, raw comparisons and interpretation in
stages. Provide a plot of raw strength versus normalized phase,
a table distinguishing global from local matches, and clean-checkout
reproduction commands. Keep exploratory cases separate from the
registered decision.
