# Phase 167 | Does one unit of charge support another shape?

Base fc4135f. Use only the added [161 action](phase161-equations.md).
The baseline and [166 exclusions](phase166-results.md) are known.
No measured masses, new couplings, external potential or fitted scale.

* Relax two independent angle profiles on the unit sphere target in
  an axisymmetric, equatorially symmetric, azimuthal winding-one
  sector. Vary the polar angle over each sphere and allow the angular
  map to vary with radius. Fix center and orientation by symmetry and
  convention. This is a restricted nonlinear search, not a 3D proof.
* Eliminate the electric field with the free-space multipole Green
  function. Include angular charge multipoles. Check total degree
  by integration, the spherical energy against 161, and gradients
  by centered differences. Use the known solution as the reference
  with independent localized radial functions for each angular mode.
* Start from the sphere, opposing quadrupole distortions, a higher
  even harmonic, a folded angular map and a radially reversed layer
  with an angular perturbation. Keep both signs of local density.
  No symmetry-breaking noise outside the stated sector.
* Use three successively larger integration domains and radial
  resolutions. Increase angular order, multipole cutoff and basis
  size. Compare each outcome on a finer independent quadrature,
  and test the straight interpolation in field angles to the sphere.
* Require absolute degree error below 1e-4 on recheck, gradient
  infinity norm below 1e-5 in normalized coordinates and refined
  energy agreement within 0.1%. Require a surviving distinct shape,
  positive curvature within the search space and resistance to a
  downhill return before calling a second local minimum a candidate.
  Report incomplete searches or numerical artifacts separately.
  No inference about lifetimes, spin or electron identity.
