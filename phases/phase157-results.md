# Phase 157 | Do distinct fields emerge from one spacetime geometry?

[Plan](phase157-plan.md) · [Internal harmonic derivation](phase157-harmonics.md)
· [Numerical tests](../scripts/phase157.py) · [Response checks](../scripts/phase157_response.py)

**Yes in a conditional four-dimensional metric theory. The project
does not yet select that theory.** At a single frequency one metric
can carry independent tensor and scalar initial data. Their measurable
tidal patterns, dispersion and rotation laws distinguish them. This is
a reproduction of known metric f(R) physics. Neither mode is the
electromagnetic field or an electron.

![Tidal comparison at equal frequency](../data/phase157/response.png)

The sketches show exaggerated relative displacements of nearby freely
falling probes at one phase. Each row starts with a circle in its own
plane. The lower row projects out y. The two blue columns are two
polarizations of one tensor family. The orange column is one scalar
with two linked displacement components.

## What came from the project?

* On the original unit tangent bundle, two invariant signal families
  have zero cross-correlation at every lag. One can be constructed
  by squaring the other, so separate responses alone do not establish
  independent fields. Individual angular frequencies are not preserved.
  See [the derivation](phase157-harmonics.md).
* [121](phase121-SEL-selection.md) and [122](phase122-Q-quadratic.md)
  leave the coefficients of curvature squares open. The
  [one-sided filling cost](phase122-X-excitations.md) is not a smooth
  Lorentzian action. [Core](../core/CORE-geometry-first-FINAL.md)
  proposes a route through entropy equilibrium and modular flow.
  It supplies neither the R² coefficient nor a map synchronizing the
  project clock with proper time. The wave calculation below assumes
  Lorentzian time, a flat background, and ordinary metric variation.

## Derive the modes before naming them

Take signature (−+++), c=ℏ=1, and action
S=(M_P²/2)∫√(−g) f(R) d⁴x, f(R)=bR+aR². M_P denotes the reduced
Planck scale, an overall normalization in vacuum. No independent
scalar, spinor, vector, extra dimension or matter source is included.
The sign and dimensionful a are external choices, b=1 except in the
pure-square control. Compact variations remove surface terms.
Writing F=df/dR, metric variation gives

    F R_μν − g_μν f/2 + (g_μν □ − ∇_μ∇_ν)F = 0
    6a □R − bR = 0.

The trace is exact in four dimensions. Put g=η+h, plane covector
k=(−ω,p), x=k². The linear symbol on an arbitrary symmetric h is

    R¹_μν = [x h_μν + k_μ k_ν tr h − k_μ (hk)_ν − k_ν (hk)_μ]/2
    R¹ = x tr h − h_μν k^μ k^ν
    E¹ = b G¹ + 2a (kk − η x) R¹.

All contractions use η. The program builds a matrix on all ten
components. Four pure coordinate changes h=kξ+ξk are in its kernel.
For nonzero k the quotient dimension is 10−rank(E¹)−4. As a second
check the code computes the rank of the tidal map R¹_0i0j on that
kernel. The [92 cases](../data/phase157/symbol.csv) agree across three
rank tolerances and both directions, including gauge cancellations.

| Model | Null quotient | Other roots | Generic off-shell quotient |
|---|---:|---|---:|
| Einstein alone | 2 | None | 0 |
| Einstein plus aR², a positive | 2 | 1 at x=−1/(6a) | 0 |
| Einstein plus aR², a negative | 2 | 1 at x=+1/(6|a|) | 0 |
| Pure R² around flat space | 5 | Rank deficient throughout | 5 |

For b=0 the symbol only imposes R¹=0 at nonzero k. Its five unconstrained
directions occur even off shell. They do not give five healthy wave
species. Negative a with b=1 gives exponential growth at sufficiently
small spatial momentum. For positive a, b=1, the null modes are the
usual two transverse traceless polarizations. At the timelike root
h=ηψ solves the equation with R¹=−ψ/(2a). The scalar curvature perturbation
is gauge invariant about flat space. These explicit solutions exhaust
the counted dimensions. There is no vector polarization. A spinor
representation cannot arise from the linear symmetric tensor under a
full spatial turn. This test does not classify nonlinear topological
sectors or quantize gravitational waves.

For a>0 near flat space, F>0. Introduce an auxiliary variable by the
identity f → F R−(F−1)²/(4a), whose F equation returns F=1+2aR.
In the metric Fg, the variable χ=√(3/2) M_P log F has a positive
canonical kinetic term and potential

    V(χ) = M_P² [1−exp(−√(2/3) χ/M_P)]²/(8a).

Thus the curvature value and its normal derivative supply independent
scalar initial data in addition to the tensor data, subject to the
usual gravitational constraints. They encode higher derivatives of the
original metric. The equivalent scalar description makes explicit
the extra degree of freedom bought by changing the action. It was
absent from Einstein gravity. See [the f(R) review](https://arxiv.org/abs/1002.4928)
and [Gong and Hou on wave polarizations](https://arxiv.org/abs/1709.03313).

## Same frequency, different observations

For propagation along z, the tensor has ω²=p². Its transverse tidal
matrix is traceless and rotates through 2θ under an axis rotation θ.
The scalar obeys ω²=p²+m², m²=1/(6a). Its tidal matrix per unit ψ is

    diag(ω², ω², m²)/2.

It is invariant under axis rotation. At ω=2m its longitudinal tidal
amplitude is 1/4 of its transverse breathing amplitude. The group speed
is √3/2 in units of c, while the tensor speed is one. This ratio
compares branches at a chosen frequency, not an observed signal.
The [tidal data](../data/phase157/tidal.csv) check gauge shifts and
both propagation directions. The figure uses a=1/6 and ω=2.

## Do they interact?

Expanding the equivalent metric as η+2t/M_P gives the cubic interaction
t_μν T_χ^μν/M_P from the scalar kinetic and mass terms. Its transverse
traceless projection samples ∂iχ ∂jχ. The potential also has a cubic
scalar self-interaction. No linear mode conversion is required.
The exact trace equation allows R=0 with zero normal derivative to stay
zero. Vacuum Einstein solutions remain solutions of the modified theory.

For two positive-frequency scalar components of unit momentum and
unit mass, take opposite transverse momenta, equal z components, polar
angle θ and azimuth φ. Up to the common derivative sign and normalization
the plus and cross projections of p_i q_j+q_i p_j are
−sin²θ (cos 2φ, sin 2φ). They vanish for collinear propagation.
At θ=π/2 the sum has zero spatial momentum, so z is a chosen limiting
projection axis. The sum has invariant mass squared 4+4 sin²θ, strictly
positive. It cannot be one on-shell massless tensor wave. A difference
of equal-mass future timelike momenta is spacelike or zero. The
[eight tests](../data/phase157/mixing.csv) therefore show a mixed source,
not unrestricted resonant conversion or a particle decay rate.

## What would the entropy account need to explain?

For a background null direction l, the mixed vacuum equation at first
order is R¹_ll−2a ∂²_l R¹=0. Einstein vacuum instead requires R¹_ll=0.
For h=ηψ the first term is (k·l)²ψ. The curvature correction cancels
it on the massive branch. Differentiating the connection separately
for [54 null projections](../data/phase157/null.csv) gives a maximum
absolute residual below 6e−13 at unit amplitude. This tests the field
equation. It is not a numerical evaluation of entanglement entropy.

In the stationary Wald expression the area element is weighted by
F=1+2aR. For this conformal mode at a fixed two-surface, δ√γ/√γ=ψ
and δF=−ψ, so their linear contributions cancel. An unweighted area
would respond. This fixed-cut observation is not a horizon evolution
law. Applying [higher-curvature entanglement equilibrium](https://arxiv.org/abs/1612.04374)
requires the appropriate generalized volume and entropy. The
[local horizon approach](https://arxiv.org/abs/gr-qc/0602001) has its
own non-equilibrium terms. Neither can be inferred from a modular
flow label. A discriminating project calculation would derive the
coefficient of ∂²_l R¹ independently from the geometric state.

## Return to Phase 156

| Electron test | Result |
|---|---|
| Rest scale and inertia | Roots of the scalar symbol give rest frequencies 2, 1, 0.5 in the three chosen inverse-length units. The [energy curvature](../data/phase157/inertia.csv) agrees to 2.5e−7 relative on the finer grid. The free coefficient a sets the scale. |
| Charge | No independent Maxwell field, electric flux operator or charged matter current follows. A real curvature scalar has no complex phase number. |
| Spin | Tensor helicities ±2 and one scalar of spin zero. Neither has a same-charge spin-half doublet. |
| Stability | Positive scalar mass squared gives oscillatory linear modes. A fixed-frequency finite-norm free mode on all of flat space would have Fourier support on a measure-zero momentum shell and hence vanish. No stable localized electron follows. |
| Magnetic response | No spin doublet coupled to an electromagnetic potential. The splitting and g are undefined. |

This phase reproduces a conditional mechanism for two physical field
families, not a derivation of the Standard Model. The strongest next
test is to derive or exclude the curvature-sensitive term using the
project's own entropy response without assuming the metric action.

## Reproduction

Run at repository root with Python, SciPy, NumPy and Matplotlib.

```powershell
$env:OPENBLAS_NUM_THREADS='1'
$env:OMP_NUM_THREADS='1'
python -B scripts/phase157.py data/phase157
python -B scripts/phase157_response.py data/phase157
python -B scripts/phase157_harmonic.py data/phase157
```

The main solver was committed before scoring. The independent null,
inertia and chart checks and visualization were added after the initial
mode count. All seven CSVs and the PNG reproduced byte for byte from
a fresh checkout of 8ca0a91. These are mathematical checks and model
comparisons, with no experimental data fitted.
