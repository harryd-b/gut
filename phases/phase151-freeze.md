# Phase 151D | Scoring rules

The [audit](phase151-audit.md) and [dynamics](phase151-dynamics.md)
admit zero derived mass laws. Run all five predeclared controls.
Keep the rank order fixed, including the fourth diagnostic row.
Use the O reference first level for each law's common mass scale.
Ratios within a shape divide by its own first level. Export both
and retain the drift of the first mass away from the reference.

Repeat [134](../scripts/phase134_mass.py) and independently recompute
lengths at 70 digits. In the eigenbasis of generator A its eigenvalues
are exp(±t). For B the off-diagonal product is
D=sinh²(L_B/2) sin²(angle between axes). Multiplication gives half
the word trace (1+D) cosh(t) − D cosh((2k−1)t). Derive t and D
from the widths and an independent closure solve. Compare lengths
to 1e−8 absolute and propagate at least that much in screening ratios.
Use the original kinematic checks only as controls.

Use the [141](phase141-results.md) consistent depth 7 levels. Check
depths 4 through 7, alternate mass matrices, first-cluster parity and
the fourth level. Use three times the stored resolution as an empirical
level envelope and check that the final two meshes change ratios by
less than 1%. Include unresolved ties. For reference ratios use the
opposite extremes of quoted numerator and electron intervals. No
independence, confidence level or model uncertainty inferred. Flag
overlap separately for each ratio. Compare also the fixed-O masses.
No rejection threshold based on how close a model happens to come.

## Additional test declared before scoring

For the registered first three words, every law m=A L^p with a common
positive power and positive scale implies the same identity

    log(m3/m1) / log(m2/m1) = log(L3/L1) / log(L2/L1).

Compare the two sides over all shapes with interval propagation.
This eliminates both constants without estimating them. It is an
additional diagnostic, not a new contestant. It says nothing about
different word choices, offsets or arbitrary monotone functions.

Compute four-probe spectral matrices for both Phase 137 preparations
and test the [150](phase150-results.md) delay and access dependence
using its recorded controls. Commit the input digests and scripts
before scoring. Normalize text newlines to LF for reproducible hashes.
