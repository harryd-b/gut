# Phase 173 | What the full fluctuation calculation fixes

The inverse-cube logarithm survives. Its size depends on how the field
varies even when the local winding density vanishes. This rules out a
single squared winding current as the whole off-shell explanation.
The calculation supplies no finite lifetime or change in clock rate.

See the [plan](phase173-plan.md), [derivation](phase173-derivation.md),
[code](../scripts/phase173.py) and [integrals](../data/phase173/coefficients.csv).

## Static size response

For the stationary unit profile dilated by s with the electric field
recomputed, the one-loop energy contains the following bulk logarithm
in units of inverse length 1/ell.

$$
\left(-\frac{2.354202}{s}+\frac{5.124814}{s^3}
-\frac{7.966622}{s^5}+\frac{3.392525}{s^7}
-\frac{0.703297}{s^9}\right)\log(\Lambda/\mu).
$$

The inverse-cube term combines +6.583198 from quadratic photon mixing
crossed with the sigma background, -1.220897 from derivatives of the
mixing and -0.237487 from the electric background. This replaces the
[radial calculation](phase172-results.md). Subtracting the two answers
would mix different reductions and would fail to isolate a photon effect.

At fixed physical shape the two original static energies scale as s
and 1/s. Adjusting their coefficients cannot reproduce this function.
This is a statement about the chosen background fields. It does not
count independent physical couplings after field redefinitions.

## Shape test

Let J2 be the spatial integral of squared dimensionless winding density.
All four maps have degree one. Only the first solves the stationary
equation. The others have F = 2 atan(x^(-m)).

| Profile | C3 | J2 | C3/J2 |
|---|---:|---:|---:|
| Stationary | 5.124814 | 1.624637 | 3.15444 |
| m = 1 | 0.233602 | 0.088656 | 2.63492 |
| m = 3 | 0.809631 | 0.113986 | 7.10288 |
| m = 5 | 3.141989 | 0.178246 | 17.62722 |

A universal multiple would give a constant last column. The analytic
rank-two example in the derivation gives the stronger case J2 = 0
with C3 nonzero. The current itself involves three independent
gradients, whereas its first variation can couple two background
gradients to the fluctuation of a third.

## Checks and limits

Simpson integration on log radius used 601, 1201 and 2401 points
with half ranges 7, 9 and 10. The last two stationary C3 values differ
by less than 3e-10. These checks measure integration stability only.
For m = 1 the three singular values equal a = 2/(1+x²), giving pure
sigma density 5a⁴, integral 10π² and C1 = -5/8 as recovered numerically.
Other checks cover frame rotations, direct matrix recombination at
three sizes, the radial electric response and rank-one and rank-two
patches. A detached checkout of 9402905 reproduced the CSV byte for
byte using the following commands from the repository root.

```powershell
$env:OPENBLAS_NUM_THREADS='1'
$env:OMP_NUM_THREADS='1'
python -B scripts/phase173.py data/phase173
```

The result is conditional on the flat-space model and the covariant
background expansion. A cutoff logarithm alone gives neither a finite
interaction strength nor a real-time decay rate. A useful next test
is to project the six-derivative four-field terms onto on-shell
two-to-two scattering around the vacuum, including crossed channels.
A nonzero amplitude there would separate observable scale dependence
from terms removable by the equations of motion. Squared winding
current starts at six fields, so it has no tree-level four-field
contact vertex about that vacuum. Even a surviving logarithm would
still need a finite matching condition.
