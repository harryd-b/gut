# Phase 146 | The correlation survives switching off the source

23 December 2026. Unrefereed. [Plan](phase146-plan.md) · [Operation audit](phase146-audit.md) · [Analytic tests](phase146-partner.md) · [Frozen predictions](phase146-freeze.md)

**Decision.** The vacuum current gives a definite mathematical mirror.
The original interval procedure supplies no independent second record.
Even granting both detectors, the known local coherent preparation
fails the source test exactly. Its contribution to the centred cross
covariance of linear probes is zero for every width and separation.

## What is fixed?

| Assumptions | Outcome |
|---|---|
| Original interval and charge data | Opposite-side profile variations can disappear under restriction. The surviving boundary term is a self term. A cost or norm does not specify a reservoir measurement. |
| A retained reset channel alone | In the explicit neutral two-bit control, changing the environment coupling leaves the channel unchanged even on entangled inputs. A fixed pointer gives correlation 1/2 or 0. This example uses a degenerate apparatus and tracial reference. |
| Vacuum current, right algebra and oriented probes | Modular conjugation pairs equal log centres. It maps the right algebra onto the left in the stated vacuum representation. Physical access to that partner remains an additional assumption. |
| Both detectors with common dilation covariance alone | The left sampling event can shift relative to the right while preserving both individual vacuum laws. This freedom disappears when the relative pairing is fixed by the mirror rule. |
| Deterministic local coherent excitation | The right mean may change. The left mean, both variances and the covariance of fixed probes retain their vacuum values. |

The two weaker examples do not establish two physically admissible
implementations of the original carrier. That procedure never specified
even one such joint instrument. We cannot infer that erasure produces
the vacuum entanglement or sets a detector clock.

## Fresh test

Code and conditional predictions were frozen at cef59fa. In dimensionless
log coordinates the two half-widths were 0.375 and 0.75. The right
centre was 0.625. The left centre was varied with the coordinate
convention held fixed. Vacuum means vanish.

| Left centre | Right variance | Left variance | Covariance | Correlation |
|---:|---:|---:|---:|---:|
| −0.875 | 3.24733897 | 0.82167339 | 0.02385351 | 0.01460289 |
| 0 | 3.24733897 | 0.82167339 | 0.03543113 | 0.02169060 |
| +0.875 | 3.24733897 | 0.82167339 | 0.03817615 | 0.02337108 |

The predicted order holds. The smallest gap exceeds 0.00168, above
both 1e−6 and ten times the summed empirical envelopes. A delay moves
the peak to the matching right centre on the development grid.
Exchanging the same records leaves the result invariant. These settings
differ from the equal-width Phase 145 control with r = 0.07910230.

All 390 [development](../data/phase146/dev.csv) and 6 [fresh](../data/phase146/fresh.csv)
final rows passed at order 256, counting both orders of each pair.
Largest scaled method gap 1.04e−14 or less, largest scaled refinement
change below 3.30e−15, largest propagated ratio envelope below 9.78e−13.
The first order lacks a previous comparison. All orders are retained.
The direct and Fourier integrals share a model. These are numerical
consistency checks without laboratory data.

## Implication for geometric resonances

A fixed coherent displacement adds a constant to each linear reading.
Subtracting the mean removes it. Even if harmonic, exact-gradient and
mixed preparations each selected their own deterministic displacement,
their centred predictions would coincide. This cannot explain the
different geometric curves of [144](phase144-criterion.md). An ensemble
of random right displacements can change normalization through its
variance while leaving the cross covariance unchanged. A source
dependence of the normalized coefficient alone could therefore mislead.

The next useful test concerns the mean shift that survived. Given
a line profile h the shift is −integral h f' = integral h' f for a
compact probe f. Ask whether an existing carrier rule independently
maps the geometric preparation to h and fixes the permitted probes.
If so, predict a second probe's mean, including sign changes and
source-off subtraction. If no such rule exists, the missing physical
input is the coupling. Choosing h to reproduce F would assume the
answer. No particle mass or four-dimensional dynamics follows here.

## Reproduction

From the repository root with NumPy and SciPy, assertions enabled

```powershell
$env:OPENBLAS_NUM_THREADS="1"
$env:OMP_NUM_THREADS="1"
python -B scripts/phase146_records.py dev data/phase146
python -B scripts/phase146_records.py fresh data/phase146
```

A clean detached worktree at cef59fa reproduced both CSV files byte
for byte on this host. In the tables order ±1 labels the exchange,
n the quadrature order, dr the estimated ratio uncertainty and pass
the constituent convergence check.
