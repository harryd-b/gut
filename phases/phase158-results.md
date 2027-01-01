# Phase 158 | One localized configuration as an electron

[Plan](phase158-plan.md) · [Configuration spaces and rotation proof](phase158-topology.md)

**None of the tested configurations gives an electron.** The most
important distinction is how a direction transforms. An odd Hopf
texture can admit a fermionic sign when the target is internal.
For a physical plane normal the two rotation contributions cancel.
Neither interpretation produces electric charge from linking alone.

| Object | Rotation test | Energy and charge |
|---|---|---|
| Phase 157 curvature mode | Real scalar profiles have contractible rotation loops | No nontrivial regular static solution on the tested branch. No electric current. |
| Tight contact plane in a ball | Fixed-boundary tight extensions have trivial fundamental group | No local topological protection of this kind. No Maxwell source or mass law. |
| Earlier essential torus decoration | Cannot be localized in a ball. A global physical rotation remains unspecified. | Conditional algebraic charge label. No calibrated exterior flux or rest energy. |
| Unit Hopf map as a spatial normal | Combined axial rotation is trivial | The explicit trial violates the contact condition. Net pullback flux vanishes. |
| Same map with internal target | 360° loop noncontractible, 720° contractible. Odd quantization optional. | Extra field and stabilization terms. No predicted electric charge or mass. |

## Fixed linking does not fix a shape

![Linked preimages and the energy test](../data/phase158/shape.png)

Each curve on the left marks points with one chosen value of the
same field. The energy curve on the right varies the shape at fixed
linking and minimizes over overall size. This is a trial family,
not an observed object. [Plot code](../scripts/phase158_plot.py).

## Hopf number versus electric charge

For the normalized pair (u,v) in the [derivation](phase158-topology.md)
define the real one-form A=2 Im(u*du+v*dv). Then F=dA has components
F_ij=n·(∂i n × ∂j n). Use B=(F_yz,F_zx,F_xy) as notation for the
spatial dual. These are geometric quantities. No identification
with electromagnetism is assumed.

    H = ∫ A·B d³x/(16π²) = 1,      ∮ B·dS = 0.

The first integral counts linking. The second vanishes on all closed
spheres by exactness. [Order 48](../data/phase158/integrals.csv)
gives H=0.9999999999999959. The [four spherical checks](../data/phase158/flux.csv)
at radii 0.25, 1, 2 and 8 give flux magnitude below 1.3e−16 at that
order. Identifying F with a Maxwell two-form would give a magnetic
flux test. The static map with time-independent lift has F_0i=0
as well. Taking the dual to turn B into an electric field would
still yield zero net flux. None of these supplies a sourced electron.

There is a tempting alternative. On spacetime F∧F=0 because F is
pulled back from a two-dimensional target, so the three-form A∧F
is closed. Its integrated value is invariant under allowed changes
of lift. Locally A→A+dλ changes the density by d(λF). A proposed
coupling ∫A_EM∧A∧F then changes by a term proportional to
∫λ F_EM∧F up to a boundary term. This is generically nonzero.
A lift-independent local electromagnetic coupling needs more structure.
Nor can the sphere supply a nonzero intrinsic target three-form for
a direct pullback. This rejects those recipes, not all gauge completions.

Complex conjugation of the lift sends A and F to their negatives
and leaves H fixed. More generally a target map of degree d multiplies
H by d². A spatial reflection reverses H. Thus the usual candidate
internal reflection does not exchange opposite Hopf charges, and
ordinary spatial parity would reverse H if one equated it to electric
charge. An electron and its spatial mirror should have the same
electric charge. No electron–positron identification follows.

## Energy and stability

[Phase 106](phase106-MASS1-conjecture.md) cited the knot model as
precedent. Here it is a separate control. Use the specified quadratic
and quartic derivative terms of the [Faddeev–Skyrme family](https://arxiv.org/abs/0705.1468)
with positive coefficients A₂ and A₄. Neither coefficient is derived
from Phase 157. For the unit representative the two nonzero singular
values of dn are both 4/(1+r²) by the stereographic and Hopf maps.
The energy densities are 16/(1+r²)² and 128/(1+r²)⁴. Both integrate
to 16π². An overall length L gives

    E(L)=16π² (A₂ L + A₄/L).

With only A₂ the configuration can shrink at fixed H toward zero
energy, approaching a singular limit. With both terms the round family
has optimum L=√(A₄/A₂) and E=32π²√(A₂ A₄). The quartic term arrests
uniform collapse in this family. This does not establish a stationary
field or select a physical scale.

To test a nonspherical variation put n(x/L,y/L,z/(Lt)) with t>0.
From the volume and derivative factors,

    E₂/L = a t + b/t,     L E₄ = c/t + d t.

The [quadrature](../scripts/phase158.py) integrates transverse and
axial parts separately. In units 16π² the coefficients are numerically
(2/3,1/3,3/5,2/5). Gaussian integration uses polar cosine and the
compactified radius r=tan(π(1+x)/4), with azimuthal symmetry.
Both registered grids agree with the round integrals to 5e−15 relative.
At A₂=A₄=1, optimizing L gives 2√[(a t+b/t)(c/t+d t)]. Its minimum
occurs at t=(bc/ad)^(1/4)≈0.930605.

| Axial stretch | Energy in benchmark units |
|---:|---:|
| 1.01 | 316.05137 |
| 1 | 315.82734 |
| 0.99 | 315.63054 |
| 0.930605 | 315.07059 |

The [registered variations](../data/phase158/shape.csv) demonstrate
descent under an arbitrarily small flattening because the derivative
at one is positive. Even the improved trial value is only an upper
bound on the sector infimum. No assertion about a global minimizer,
lifetime or radiation follows.

## Supplementary rotation cost

The loop test alone does not give a collective rotational inertia.
For an internal target, rotation of the spatial argument around z
has velocity w=−(ẑ×x)·∇n=−ẑ×n per unit angular speed. In the
usual Lorentzian kinetic completion of the trial energy the inertias
are I₂=∫|w|² and I₄=∫Σ_i [n·(w×∂i n)]². For the round trial
|w|² behaves as 16 sin²θ/r². Consequently I₂ grows linearly with
outer radius, even though static energy is finite. A spatial normal
has the additional velocity ẑ×n and the combined axial motion vanishes.

Replace x by |x|²x in the unit map. This smooth radial degree-one
reparametrization retains H=1 but gives an r⁻³ deviation from the
vacuum. The [second calculation](../scripts/phase158_tail.py)
gives finite I₂≈21.05516 and I₄≈101.89656 in the chosen units.
The [cutoff table](../data/phase158/tail.csv) records the contrast.
The initial 96/160 quadrature comparison missed the 1e−8 convergence
criterion at cutoff 256 for the slow tail. Refining to 192/256 kept
the criterion unchanged and gave agreement better than 2e−12.
This is a kinematic comparison, not a solution of a spinning wave
equation. Rotational inertia is distinct from translational mass.

## Electron decision and next physical test

There is no derived spin-half ground doublet or exchange experiment.
Even in the internal model a choice of double-cover quantization is
required. Neither the Hopf integral nor the torus integer yields a
calibrated electric current. Without a physical stationary solution,
a common action and a sourced electromagnetic field, the [156](phase156-plan.md)
checks of rest mass, translational curvature, stability, magnetic
splitting and g remain open. No fitted radius or electron inputs were used.

The most direct next test is whether the existing geometric data
supply an **independent internal orientation** with a physical
rotation law and a lift-independent current. A mere local frame choice
is gauge redundancy. Before adding an energy term, require a
frame-invariant observable that distinguishes two such orientations,
and compute how its rotation loop acts at fixed charge.

## Reproduction

Run at repository root with Python, NumPy and Matplotlib.

```powershell
$env:OPENBLAS_NUM_THREADS='1'
$env:OMP_NUM_THREADS='1'
python -B scripts/phase158.py data/phase158
python -B scripts/phase158_tail.py data/phase158
python -B scripts/phase158_plot.py data/phase158
```

All six CSVs and the diagram reproduced byte for byte against the Git
objects in a fresh checkout of 12f8c79. The rotation classification uses
the published topology theorem cited in the derivation. The numerical
tests verify its application to the representative, not the theorem.
