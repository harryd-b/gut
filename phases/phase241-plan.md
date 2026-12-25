# Phase 241 | Does integrated winding flux become universal?

Replay the two Phase 240 streams on the same joint conservation mask.
Sum J_mu over a b by b by b patch perpendicular to mu. Average squared
flux over all origins and normals using distinct target pairs. Measure
b=1 through L-1 and check the whole slice separately. Compare the mean
of eight flux powers A with the power S of their mean current. Use the
paired gap A-S and fractional disagreement (A-S)/A, with whole-chain
errors. Primary comparison is b=1 versus b=L/2 and half-box results
across the three matched lattices. Check the two streams separately.

Sharp boundaries can retain short-distance noise. Repeat after smoothing
all four axes by the lattice heat kernel with width b/4. Normalize both
responses by the exact value for a unit transverse lattice Maxwell kernel
on the same periodic grid. Track raw powers as well. Require falling
relative disagreement approaching zero and a stable nonzero absolute
response before claiming universality. No fit of alpha or of the width.
