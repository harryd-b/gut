# Phase 161 | Can neutral modes form a charged massive object?

Base [160](phase160-results.md). Keep the existing wave model separate
from an explicit conditional extension. No electron input in the solve.

1. Check whether a smooth conserved local current of the free tensor
   and scalar amplitudes can give net charge on localized, continuously
   contractible initial data. Specify off-shell versus dynamical
   conservation. Revisit the [159](phase159-event.md) zero and
   [158](phase158-results.md) lift ambiguity. Test ordinary Maxwell
   polarization versus a topological source.
2. Positive control only. Take two complex amplitudes with unit total
   norm, retain their common phase as physical, and couple the normalized
   S³ volume current to Maxwell. All target coordinates are electrically
   neutral under Maxwell gauge transformations. Use just a quadratic
   gradient term with stiffness f² and electric coupling g. No potential,
   quartic stabilizer, gravity or fitted scale. Check gauge invariance,
   charge quantization, conjugation, parity and Maxwell flux.
3. Solve the full radial degree-one stationary problem in flat space.
   In units x=4π f r/|g| use F(0)=π, F(∞)=0 and validate on at least
   two intervals (outer radii 40 and 80, inner cutoffs 1e−4 and 5e−5).
   Enforce regular core and decaying tail. Require relative changes
   <0.001 in energy, half-charge radius and charge RMS radius, virial
   mismatch <0.001 including omitted exterior energy, and unit flux
   within 1e−5 at the outer boundary. Compare analytic trial and
   optimized shapes. Keep failures visible.
4. Test radial second variations, volume-preserving axial stretches
   0.5, 0.9, 0.99, 1.01, 1.1, 2, and dilation. Distinguish radial,
   affine and full stability. Check total stress, rest and inertial
   energy, equal mass for both signs, and whether g/M is predicted.
5. Commit equations and code before scoring. Afterward use the
   [155](../data/phase155/scales.csv) reference only for conditional
   scale-free comparisons. Separate a model size from an observed
   electron radius. Reproduce data from a fresh checkout.
