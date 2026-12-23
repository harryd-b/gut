# Phase 144 | Does the framework protect the Phase 143 signs?

23 December 2026. Proposed protocol before experiments. Base e2a2807.
[143 results](phase143-results.md) and [inverse argument](phase143-paths.md).

## Decision and scope

Does every physically admissible continuous change of preparation
preserve the spectral weights that obstructed a sign reversal in
Phase 143? Seek the weakest sufficient condition and audit its origin.
Keep the marked metric fixed first. Record any broader conclusion
separately. No new penalty, field equation or definition of admissibility
may be introduced to force the desired result.

Write beta = alpha + df for a smooth real closed one-form, alpha
harmonic, f mean-zero, F(x,v)=beta_x(v). Use normalized Liouville
measure on the unit tangent bundle, geodesic pullback U_s and angular
projections P_k combining both signs. The path parameter t varies
the initial preparation beta_t. Distance s advances a single preparation.
The target is equality across t of

    B_k(s;t) = ||P_k U_s F_t||^2   for every k >= 0 and s >= 0.

The individual bands change with s, as [142](phase142-angular.md)
already shows. Transport can even leave the space of one-form signals.
Do not treat a shift of the observation origin as a path of preparations.
Report absolute powers, since normalization alone hides a scale.

## A. Reduce the target to one measurable curve

At fixed complete signed periods, prove or refute equivalence of

1. Equality of all B_k(s;t).
2. Equality of the full autocorrelation C_t(s)=<F_t,U_s F_t>.
3. Equality of the path-integral variance V_t(s) for invariant random
   starting frames, where the integral runs from 0 to s.
4. Equality of ||f_(lambda)|| for every distinct positive scalar
   Laplace eigenvalue lambda.

Check the signs in the velocity-flip identity, including k=0, using
oddness of the initial signal and time reversal. Check V''=2C from
stationarity and zero mean. For the converse audit [143D](phase143-paths.md)
including harmonic subtraction, mixing, radial heat uniqueness and
spectral multiplicities. Verify independently for finite eigenmode
sums using the small-distance derivatives of the radial equation.
Keep the long-distance variance slope from [142](phase142-analysis.md)
separate from the entire curve. One function of all distances is
still infinitely many data. A finite sample is a diagnostic only.

## B. Audit the physical operations before assigning a verdict

Build a table with source, domain, transformation, conserved quantity,
action on beta, and whether a whole physical transition is supplied.
Use [the dictionary](phase106-synthesis-dictionary.md),
[the admissibility audit](phase138-premises.md), [the common clock](phase135-results.md),
[the transport trigger](phase139-trigger.md) and [E7 access](phase124-access.md).

* Separate charge, homology and periods. For E1 hold charge and the
  same marked primitive step fixed. Test whether the erasure rate
  constrains any finite-distance correlation beyond those inputs.
* Test E4 neutral dressing, fusion and the local charge orbit against
  these conditions. A boundary profile and a surface potential live
  on different domains. Require an explicit map and an intertwining
  check before identifying their transformations.
* Distinguish the modular clock, geodesic transport and spatial frame
  rotations. Test whether covariance of a family of operations under
  a clock requires each operation to commute with that clock.
* For a fixed linear isometry T commuting with every U_s, check
  C_TF=C_F directly. A weaker candidate is an isometry on the span
  of translates carrying U_s F to U_s G. Test whether assuming the
  latter simply rephrases equal correlations. Identify any independent
  reason for either hypothesis. Check also a norm-preserving map
  mixing two distinct scalar levels as a negative control.
* For operations on a system plus environment distinguish conservation
  of the joint inner product from conservation of the observed signal.
  Do not assume every allowed transition is a reversible symmetry.

If the framework supplies no action on this class of preparations,
record that gap explicitly. An abstract path satisfying numerical
constraints refutes sufficiency of those constraints. Only an operation
derived in the audited class can refute compulsory physical protection.

## C. Attempt to reverse a sign without violating existing constraints

Use the [Phase 141](phase141-results.md) scalar triplet and
[Phase 143](phase143-results.md) harmonic basis. For distinct orthogonal
unit-RMS gradients D_i and D_j, hold H fixed and use

    F_t = (H + cos(t) D_i + sin(t) D_j)/sqrt(2),   0 <= t <= pi.

Check periods, total norm, initial powers, long-run variance slope
and any properly mapped dictionary readings at every t. Compute
the first distance derivative order at which two preparations can
differ in C or V. Compare against direct transport. Include the
equal-eigenvalue Bolza control, sign-only endpoints, a frame change
and a straight exact interpolation that changes total norm.

Strengthen the challenge with three or more distinct levels. Test
whether norm and one further energy-like quadratic constraint can
both be held fixed while reversing the middle component by transferring
its squared weight to the outer levels. Check the nonnegative weights
and continuity at zero. Generalize to finitely many spectral moments
only where justified. For a finite supported set check when sufficiently
many independent constraints instead fix all weights. Do not assign a
physical energy interpretation to an illustrative moment.

## D. Numerical controls and reproducibility

* Develop on O and A+20. Freeze new analysis code and tolerances
  before running B-20. These are known geometries. B-20 checks
  replication, not out-of-sample discovery. Use all three triplet
  planes and all four harmonic basis forms. Include t=j pi/12 for
  j=0,...,12 and any exact midpoint required by the moment control.
* Evaluate C directly against transported fields, separately through
  the alternating angular power sum at half-distance, and from the
  radial equation with the measured eigenvalues. Compare V from
  integrated correlations with direct endpoint differences for
  exact gradients and the [142 harmonic formula](phase142-analysis.md).
  Isolate cross terms. No fitted amplitudes or distance rescaling.
* Use s=0,0.5,1,2,3,4, meshes 5 and 6, area-weighted 512 and 2048
  starting sites, 256 and 512 angles. Share the 512-site, 256-angle
  reference across independent refinement checks as in Phase 143.
  Batch the angular and position grids. Test quadrature separately
  when integrating V. Keep raw failures and refine unresolved cases.
* Normalize C by the initial mean square of the reference preparation
  and V by that same value times max(1,s^2). For each paired difference
  take e as the largest change under mesh, angular, spatial and applicable
  integral refinement, floored at 1e-8. Require independent calculation
  agreement within 0.005 and consistent with 3e. A resolved change
  must exceed both 0.005 and 5e. Report weaker cases as unresolved.
  Check analytic equalities separately. No finite grid certifies an
  all-distance identity, simple eigenvalue or physical conservation law.

## Verdicts and deliverables

Classify each proposed constraint as sufficient, insufficient or
unmapped. Report separately whether it is compelled by an existing
law. If the full record is forced, still test sign equivalence under
the half-turn, overall reversal and exact dressing. If it is optional,
identify the first independent physical assumption needed. If a
weaker rule protects only some signs, specify which levels and why.
Keep disconnected records, measurable labels and stability against
physical perturbations distinct.

Commit the premise audit, analytic derivation, implementation and
results in stages. Include the operation table, matched-path readings,
a plot of the most informative correlation differences with numerical
resolution, and clean-checkout reproduction commands. No particle
catalogue, mass fit or prime restriction is part of this test.
