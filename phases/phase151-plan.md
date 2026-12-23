# Phase 151 | Can one field predict the charged-lepton mass spectrum?

Registered before execution. Base 1c939bd. The masses are known, so
this is a retrospective test with rules fixed before computation.

## Physical target

Can one set of dynamics select three charged spin-1/2 excitations
and predict both m_mu/m_e and m_tau/m_e? Score state selection,
rest-mass derivation and numerical agreement separately.

Use the [PDG 2025 lepton table](https://pdg.lbl.gov/2025/tables/rpp2025-sum-leptons.pdf)
as a versioned reference in MeV with c=1.

| Particle | Reference mass | Quoted uncertainty |
|---|---:|---:|
| Electron | 0.51099895000 | 0.00000000015 |
| Muon | 105.6583755 | 0.0000023 |
| Tau | 1776.93 | 0.09 |

Compute the two ratios directly. Approximate targets are 206.7683
and 3477.37. The tau/muon ratio is a dependent diagnostic. Permit
one scale from the electron only after freezing a dimensionless
spectrum. No fitted powers, offsets, per-state clocks, selected
deformations, or search for mode numbers close to observed masses.
Audit hidden mass inputs. Retain the [64](phase64-constants-route.md)
exclusions on fitted knot relations and Koide numerology.

## A. Identify the states before assigning masses

1. Reopen [106](phase106-MASS1-conjecture.md) and its three registered
   failure conditions. Separate monotonicity from a specific length
   law. Use the same-homology family of [134](phase134-results.md)
   with charge, framing and crossing controls. Check primitive status,
   orientation duplicates and which labels are assumed fixed.
2. Test the lowest [141 scalar cluster](phase141-results.md) separately.
   Check degeneracy, basis rotations, symmetry, next level and changes
   under deformations. Three modes can describe one degenerate level.
3. For each family identify the common physical probe, number of
   independent states it can distinguish and other states implied.
   Check electric charge, spin, statistics, colour and electroweak
   assignments wherever supplied. Homology and framing alone need a
   physical identification. A scalar mode needs a fermionic assignment.
   Keep the fourth carrier as a control against stopping at three.
   Extra mathematical states alone are not excluded particles.

## B. Look for an invariant mass and excitation mechanism

Use one common translation generator, vacuum and clock. Seek a rest
threshold, pole or resonance of a specified physical two-point function
or scattering amplitude. State how it relates to the quoted mass
convention, including electromagnetic dressing and unstable muon and
tau states. State any missing corrections before comparing precision.

* Test E(p)^2−|p|^2=m² and low-momentum inertial curvature 1/m in
  independently specified dynamics. Check several momenta and
  directions where available. Inserting a free m into relativistic
  dispersion does not count as a derivation.
* Review [136](phase136-results.md), [137](phase137-results.md)
  and [140](phase140-results.md). Distinguish oscillator occupation,
  spectral weight, internal direction, distance rate and rest energy.
  Where possible compute the matrix of spectral overlaps and its rank
  at each mass. Three preparations sharing a threshold need not have
  three masses.
* Check the charged sector. A neutral coherent displacement alone
  cannot create one electron from the vacuum. A pair threshold needs
  a binding and continuum analysis before halving its energy.

## C. What has changed since Phase 134?

The main new test is whether the [147 means](phase147-results.md),
[148 access rules](phase148-results.md), [149 modular response](phase149-results.md)
and [150 optimized costs](phase150-results.md) now determine the
missing translation in the [134 construction](phase134-bridge.md).

Hold those data fixed. Try to construct two compatible spectra.
Start with P+ = x and P− = C_i/x with one electron reference but
different positive C_i for the other labels. Check boosts, overlaps,
commutators and covariance of supplied interventions, especially
ones changing labels. Identify the first equation that forbids either
assignment, or the freedom left. A spectator mass label proves
underdetermination only for the data it preserves. It cannot establish
a full local interacting completion.

Vary detector width, delay, frame, profile dressing and apparatus
access at fixed carrier. Ask whether the source selects those settings
independently of its mass. A cost varying with experimental choices
cannot alone define an invariant rest mass. Test whether any derived
cross-carrier coupling fixes energy differences or selection rules.

## D. Numerical comparison even if the physical map fails

Freeze the state list, equations, thresholds, scripts and input hashes
in a commit before producing the comparison table.

1. Reproduce [134 data](../data/phase134.csv). On O use k=1,2,3 in
   existing word order. Compare length and length squared, normalized
   at k=1. Retain k=4 and report the consequence of admitting it.
   Repeat unchanged across all 13 geometries. Report ratios within
   each geometry and scale drift with the original O calibration.
2. Reuse [141 levels](../data/phase141_levels.csv) at the highest
   common resolution. Compare direct eigenvalue, square root and
   registered distance rate sqrt(lambda−1/4) for the first three
   positive levels. Report all geometries, including degeneracies.
   Give the largest hierarchy these specific assignments produce.
3. Keep these controls separate from a genuine prediction. Use only
   an independently derived ordering and energy rule for the latter.
   If none survives, show the controls and identify the first missing
   equation. No replacement model after scoring.

Report predicted ratios, electron-calibrated masses, signed fractional
errors and multiplicative discrepancies for both heavy leptons. Track
shared electron uncertainty and any available covariance. Otherwise
use conservative intervals and avoid joint significance claims.
Separate numerical and model uncertainty. Check independent length
evaluation and successive mesh refinements. Require stability within
1% for a hierarchy comparison. Assess precision only with justified
theory uncertainties for both targets. Broad intervals are inconclusive.

## Decisions and deliverables

| Finding | Permitted claim |
|---|---|
| Different amplitudes at a shared threshold | Distinct preparations. No demonstrated mass splitting. |
| A fixed assignment misses either heavy mass | Reject that assignment for those states at the stated precision. An arbitrary monotone function remains a separate question. |
| Two compatible spectra survive | Specify the missing dynamics that would distinguish them. |
| A rule predicts ratios but leaves generation count open | Conditional spectrum only. State implications for additional states. |
| A selected charged spectrum passes both tests | Freeze one further falsifiable observable unused in the selection. |

Commit the audit, physical derivation or obstruction, frozen tests,
data and report incrementally. Supply a comparison table, logarithmic
mass plot, all failures and controls, reproduction commands and clean
checkout verification. End with a quantitative prediction or the first
missing physical equation.
