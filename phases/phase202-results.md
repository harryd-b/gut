# Phase 202 | Which frequencies carry the inertia correction?

[Plan](phase202-plan.md) · [Moving threshold test](phase202-followup.md) · [Spectral calculation](../scripts/phase202.py) · [Checks](../scripts/phase202_check.py) · [Scale comparison](../scripts/phase202_scale.py)

**Long-wavelength fluctuations dominate the increase in rotational
susceptibility as the box grows.** A fixed low-frequency filter flattens
the curve. Allowing the filter to move towards zero with the lowest
box frequencies restores most of the increase. The calculation finds
no intrinsic infrared threshold. It neither proves infinite inertia
nor determines a rest mass.

![Rotational correction under fixed and moving filters, and the free radial frequency](../data/phase202/scale.png)

## Separating the frequency contributions

Retain the [Phase 201](phase201-results.md) axisymmetric projection
through orbital order three, its fixed background, the excluded common
rotation and the same direct and pair terms. Use dimensionless model
frequencies and radii. Values are Gaussian corrections per effective
Planck constant, not physical moments of inertia.

For each upper scale $\Lambda$ the previous leg weight was
$g(w)=\exp[-(w/\Lambda)^2]$. Split it into two parts

$$
H(w)=g(w)\frac{w^2}{w^2+\lambda^2},\qquad S(w)=g(w)-H(w).
$$

Evaluate the high-frequency part with $H^2$ on direct terms and
$H(w)H(\nu)$ on pairs. Repeat with $S$ and assign the remaining cross
terms to the mixed part. Each free degenerate rotation block still
cancels because both legs receive the same function. These are smooth
weights. No sharp partition of individual modes is implied.
Modes above 24 have leg weights below $\exp(-36)$ even at the largest
upper scale. Zero lower threshold recovers the earlier overlapping
grid results to relative tolerance $10^{-7}$ plus $10^{-8}$ absolute.

The [last doubling](../data/phase202/increments.csv) runs from radius
64 to 128 at spacing 0.1. The last column is the reduction in the
absolute increment when only $H$ is retained with $\lambda=0.4$.

| Upper scale | Unfiltered increase | High-frequency increase | Reduction |
|---:|---:|---:|---:|
| 1 | 0.105150 | −0.00000662 | 99.994% |
| 2 | 0.103950 | −0.00001155 | 99.989% |
| 4 | 0.103217 | −0.00001463 | 99.986% |

At upper scale 2 the soft and mixed increments are +0.105584 and
−0.001622 respectively. The small negative high-frequency residual
is below the resolution needed to assign a sign. The 90% criterion
applies to the increase, **not to the entire inertia**. At radius 128
the high-frequency correction is still 0.092886 out of 0.548269.

## Is there a physical cutoff?

[Moving the threshold](../data/phase202/moving.csv) changes the answer
at upper scale 2. The same spatial spacing is used for each column.

| Filter | R = 16 | 32 | 64 | 128 | Fraction of last increase retained |
|---|---:|---:|---:|---:|---:|
| No lower filter | 0.24918 | 0.34418 | 0.44432 | 0.54827 | 100% |
| Fixed λ = 0.1 | 0.21969 | 0.25515 | 0.26092 | 0.26101 | 0.089% |
| λR = 6.4 | 0.09327 | 0.17101 | 0.26092 | 0.35810 | 93.49% |
| λR = 12.8 | 0.03631 | 0.09297 | 0.17091 | 0.26101 | 86.68% |

At fixed 0.1, the final radius change is 0.035% and the spacing
change at 64 is 0.51%. With no lower filter these are 18.96% and
0.54%. Fixed filters can produce several distinct plateaux. Nothing
in the equations here picks a particular filter value.

The [lowest retained mode](../data/phase202/gap.csv) is radial.
For a free regular radial wave the reduced solution is proportional
to $\sin z/z-\cos z$ at $z=wR$. Its first positive Dirichlet root is
4.493409. The measured $w_{\min}R$ goes from 4.48823 at radius 16 to
4.49340 at 128. The [free comparison](../data/phase202/free.csv)
agrees to 2.7 parts per million at the largest radius. The excluded
[orientation frequency](../data/phase202/frequencies.csv) instead
scales approximately as $R^{-3/2}$. It is never included in the sum.
This evidence concerns the lower end of the spectrum. It does not
identify a single mode as the cause of the full effect.

A straight line in $\log_2 R$ fitted to radii 16, 32 and 64
[predicts](../data/phase202/forecast.csv) 0.54103 at 128 for upper
scale 2. The fitted constant predicts 0.34589. The observed value is
0.54827. The logarithmic fit performs better at all three upper scales.
Three training radii and one held-out radius cannot exclude slow
saturation. No regulator-independent finite limit has been demonstrated.

## What a localized magnetic probe sees

Replace the uniform vector potential's radial weight by
$g_d(x)=x^2\exp[-(x/d)^2]$ and use its full derivative
$2x(1-x^2/d^2)\exp[-(x/d)^2]$ in both vertices. A localized magnetic
probe does not confine the rotating state. Keep the global inertia
and recompute the classical probe moment $m_d=\int g_d\,dq$.
The fixed-rate response is $\Delta m_d$ and the fixed-spin coefficient
is $\Delta m_d/I-m_d\Delta I/I^2$.

[Probe results](../data/phase202/probes.csv) at upper scale 2 with no
lower threshold, spacing 0.1.

| Width | Rate at 64 | Rate at 128 | Spin at 64 | Spin at 128 | Spin change |
|---|---:|---:|---:|---:|---:|
| 1 | −0.02251 | −0.02825 | −0.87068 | −1.07051 | 18.67% |
| 2 | −0.00733 | −0.01137 | −1.00726 | −1.24477 | 19.08% |
| 4 | +0.00046 | −0.00273 | −1.04245 | −1.29138 | 19.28% |
| Uniform | +0.00402 | +0.00121 | −1.05321 | −1.30623 | 19.37% |

The denominator is the larger-box magnitude. The fixed-spin mesh
changes at radius 64 are 1.45–1.55%, above the strict 1% target but
much smaller than the radius changes. The near-zero fixed-rate entries
are particularly sensitive to discretization. With $\lambda=0.4$
the fixed-spin radius changes fall below 0.63% but mesh errors remain
above 1%. No localized response passes both tests at this upper scale
for the two lower thresholds tabulated here.

## Decision

The next physical distinction is between a static response in a box
and a response measured over a finite time. Compute the causal response
to a weak time-dependent probe with outgoing boundary conditions.
Compare the limits of increasing radius at fixed probe frequency and
decreasing frequency at fixed radius. Retain the imaginary part to
check radiation. An arbitrary lower frequency filter cannot substitute
for that calculation.

The current calculation assumes Gaussian fluctuations, a finite angular
projection and instantaneous Maxwell response. The [Phase 199](phase199-results.md)
large fluctuation problem and [electric constraint](phase196-results.md)
remain. Neither the filter sensitivity nor the box spectrum establishes
that distant spacetime generates an electron's mass.

## Reproduction

From the repository root with NumPy, SciPy and Matplotlib, run

~~~text
python -B scripts/phase202.py data/phase202
python -B scripts/phase202_check.py data/phase202
python -B scripts/phase202_scale.py data/phase202
~~~

[Full filter table](../data/phase202/filters.csv)
