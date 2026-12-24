# Phase 163 | What makes spacetime resonate?

[Protocol](phase163-plan.md) and [derivation](phase163-derivation.md).
Conditional and unrefereed. There is a concrete wave spectrum on the
project's three-dimensional space. Making the candidate geometric
clock drive that spectrum fails. The actual modular clock still lacks
a map to these spatial perturbations.

## The three tests

| Assumption | Result | Missing physics |
|---|---|---|
| Geodesic transport is time | Squaring gives tau^2 f_tt - X^2 f = 0 | Initial velocity fixed, only one derivative direction at each point |
| Geodesic transport preserves the local wave energy | Smooth nonnegative first-derivative energy vanishes in both transverse directions | No ordinary three-direction wave speed in this class |
| Independent time and a positive metric on position and angle | Holomorphic squared frequencies m+b m^2 | Choice of clock and relative angular coefficient b |

The second result is stronger locally than the [157](phase157-harmonics.md)
exclusion of a commuting elliptic spectrum. Even a rank-two positive
gradient term is unavailable. Stretch in one transverse direction and
contraction in the other make a fixed positive transverse energy
incompatible with the flow. Compactness and positivity are essential.

## What would a real modular clock add?

[135](phase135-clock.md) records why geodesic and modular evolution
cannot simply be identified. On the Hilbert space of a specified
standard pair, write L=log Delta. On the domain of L squared, a
modular orbit v(s)=exp(i s L)v0 satisfies v''+L^2 v=0 and
v'(0)=i L v0. This gives an exact positive squared operator, with
the same initial-data caveat. There is no spatial principal symbol
in this identity. To transfer it to the carrier requires a map W
with W exp(i s L)=U_s W or another independently derived spatial
action. The first choice inherits the transport restriction on its
image. Extending the result to arbitrary local scalar data requires
that the image carry those data.

As a supplementary control, a faithful diagonal density matrix with
entries p_i acts by rho^(is) A rho^(-is). Matrix units have modular
frequencies log(p_i/p_j). With two independently variable diagonal
blocks of size two, let charge be constant within each block. Set
the probabilities proportional to (1, exp(-1), 1, exp(-r)), r>0.
The two within-block transitions conserve charge and their frequency
ratio is r. A common time conversion cancels. This finite example
tests modular kinematics plus conservation only. It varies the state
and makes no claim about the spectrum of a fixed project vacuum.

## Do the other inputs determine the missing energy?

* [135 erasure](phase135-clock.md) gives Q^2/(2 pi tau) per common
  time at constant speed. Within a fixed charge sector it has zero
  second variation along any charge-preserving change of profile.
  [147](phase147-results.md) exhibits different readings at equal
  cost. A restoring term on these directions needs other information.
* [150](phase150-energy.md) supplies a positive gradient cost for a
  prepared window pulse. Its independent variable is a line or circle
  coordinate. The optimized inverse-delay-square cost compares
  different preparations. It is not a kinetic term for a trajectory
  on M. No map of that gradient to H versus V was established.
* [114](phase114-BIND2GAP1-stiffness-bound.md) and
  [122](phase122-Q-quadratic.md) give no local kinetic tensor here.
  Multiplying an entire quadratic action by one stiffness cancels
  from its free frequencies. A relative response would matter.
* The [core proposal](../core/CORE-geometry-first-FINAL.md) invokes
  [entanglement equilibrium](https://arxiv.org/abs/1505.04753).
  The first-order conformal vacuum argument assumes small balls in
  a locally maximally symmetric spacetime at fixed volume. It does
  not give a kinetic term for these tangent-bundle probes.
  [157](phase157-results.md) already checks the tensor waves if
  Einstein dynamics is supplied. The scalar extension needs its own
  curvature coefficient.
* [161](phase161-equations.md) does have inertia and restoring terms
  after choosing a Lorentzian sigma-Maxwell action. [162](phase162-results.md)
  shows why its radial sector has no discrete normal frequencies.
  Importing its kinetic norm for unrelated probes would be an extra law.

## A spectrum with no individual tuning

For an independent wave time and positive horizontal and vertical
gradient energies, the first three positive holomorphic weights give

| Relative angular coefficient b | Frequency 1 | Frequency 2 / 1 | Frequency 3 / 1 |
|---:|---:|---:|---:|
| 0.25 | 1.118034 | 1.549193 | 2.049390 |
| 1 | 1.414214 | 1.732051 | 2.449490 |
| 4 | 2.236068 | 1.897367 | 2.792848 |

At b=1 the rule is sqrt(m(m+1)). This is an angular and horizontal
gradient calculation, with no identification of m as particle spin.
For any b>0 the ratio at m>1 to weight one lies strictly between
sqrt(m) and m. One overall time calibration cannot remove b.

Charge conservation alone cannot select among these examples. For a
complex wave the global phase charge Im integral conjugate(f) f_T is
conserved for every b by self-adjointness. Each normalized mode of
frequency w can carry the same unit charge by choosing amplitude
1/sqrt(w) and positive phase evolution. This is a control symmetry,
with no identification with electric charge or the project current.

These are normal frequencies on the whole compact spatial carrier.
A rest mass requires a physical momentum and a dispersion relation.
Using the carrier as an additional internal space would change the
model. No particle assignment or fitted mass was used.

## Reproduction and limits

Run from the repository root with Python, NumPy and SciPy.

```powershell
$env:OPENBLAS_NUM_THREADS='1'
$env:OMP_NUM_THREADS='1'
python -B scripts/phase163.py data/phase163
```

The [matrix calculation](../scripts/phase163.py) gives [96 rows](../data/phase163/operators.csv)
at depths 64 and 128. The largest recorded discrepancy is below
3.5e-10 across the bracket, moment, unit-distance transport,
operator and normalized squared commutator checks. Positive controls
also pass direct zero-velocity evolution at unit time to 1e-10.
The b=-1 rows test cancellation only. The ladder calculation checks
the algebra without using any physical data. It does not simulate
a full manifold or prove the clock identification.

## Next decisive question

Could the existing modular action move the spatial frame itself?
Transporting a positive gradient tensor along the flow always makes
a time-dependent one. Pull it back to the moving frame first. If all
apparent evolution disappears there, it is a coordinate effect.
Require a relative oscillation between a physical probe and that
frame, with a kinetic law derived from the same state. This tests a
specific escape from the fixed-energy obstruction without assigning
a new parameter to each field.
