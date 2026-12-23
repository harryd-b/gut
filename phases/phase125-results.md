# Phase 125 — Blind reconstruction on two genus-two surfaces

23 December 2026 · Unrefereed numerical investigation · [Plan](phase125-registration.md) · [Phase 124 proof](phase124-reconstruction.md)

**Verdict.** The finite median estimator failed. A compatible second-moment estimate succeeded on complete catalogues for a symmetry reason. The same method on incomplete catalogues was sensitive to which observations went missing. These are two highly symmetric test surfaces. The experiment did not invert a general period matrix or demonstrate that an internal observer can obtain the catalogue.

## Results

All errors are relative Frobenius errors in a specified common symplectic frame. One row represents a primitive closed geodesic up to reversal. Length ≤ 12.5, curvature −1. No lengths were passed to the estimator.

| Surface | Carriers | Median error | Raw moment error | Compatible moment error |
|---|---:|---:|---:|---:|
| A · Bolza octagon | 11,810 | 90.69% | 22.94% | 1.31 × 10⁻¹⁵ |
| B · regular decagon | 11,775 | 100.88% | 20.69% | 1.92 × 10⁻¹⁵ |

Complete prefixes ending at the first full block at or above 100, 300, 1,000 and 3,000 rows also gave projected errors below 0.000001. The raw median matrices were never positive definite at these prefixes or the final cutoff. Integer periods give coarse median steps even here. This does not refute the asymptotic proof.

### Missing observations

Each row summarises 100 repeated subsamples without replacement from the same catalogue. The error column gives the median and 90th percentile of the projected estimate. The last two columns give correct assignments out of 100, with a forced choice between A and B.

| Surface | Retained | Error, median / p90 | Matched frame | Integral minimum |
|---|---|---:|---:|---:|
| A | Random 50% | 1.07% / 1.67% | 100 | 100 |
| B | Random 50% | 1.04% / 1.76% | 100 | 100 |
| A | Random 10% | 3.30% / 5.08% | 100 | 97 |
| B | Random 10% | 3.20% / 4.68% | 100 | 100 |
| A | Biased 50% | 9.84% / 10.42% | 100 | 0 |
| B | Biased 50% | 9.71% / 10.44% | 100 | 100 |

Biased draws give weight 8 to rows pairing to zero with probe one and 1 to all others. This is a stress test, with no assertion about actual particle occupancy. Seeds are fixed at 125 per scenario. These repeats do not constitute independent surface samples.

The matched-frame score chooses the nearer matrix, presupposing corresponding reference curves. The **additional diagnostic introduced after initial scoring** uses the least squared norm of a nonzero integral cohomology vector. This survives any unimodular basis change. The targets are 1.414214 and 1.231073 respectively. The search checks every vector in [−3,3]⁴ and verifies that 16 times the lowest eigenvalue exceeds the winning value. Under biased loss the nearest-minimum rule chose B for every sample from both surfaces. This one-number classifier is deliberately lossy. Its failure does not prove impossibility for every classifier. Its success does not imply uniqueness outside this pair.

## How the data were obtained

1. [Generator](../scripts/phase125_generate.py). Glue opposite sides of the [regular Bolza octagon](https://mathworld.wolfram.com/BolzaSurface.html) of angle π/4 or a regular decagon of angle 2π/5. Vertex identifications form one cycle of eight or two cycles of five, with full angle 2π in each case. Both quotients have Euler characteristic −2. Side-pair generators are translations of twice the inradius through the centre. Crossing diameters in cyclic order give intersection +1 above the diagonal. In the decagon the last generator has homology (−1,1,−1,1) from the radical. Exponent sums determine signed pairings against the four probes. The probes are the first two generator classes and the next two each shifted by the first minus the second. Thus E7 readings are computed topologically, not measured from operator experiments.
2. For a translation of length ℓ with axis distance ρ from the centre, sinh(displacement/2) = cosh ρ sinh(ℓ/2). Every conjugacy class has an axis meeting the closed fundamental polygon, hence ρ at most the circumradius. Enumerate centre images within the resulting displacement bound by the unique inward side rule, resolving angular ties by index. A side separating a point from the centre strictly reduces its distance after applying the inverse pairing. For each retained length, conjugation adjacency connects all representatives within the search bound. Tiles meeting the axis are connected through neighbouring tiles, including the full star at a vertex. From a more distant centre, crossing a tile side separating it from its nearest axis point strictly decreases distance to that point by reflection of the centre across that side. This reaches an axis tile within the bound. Remove powers by explicit multiplication of shorter elements, then identify inverse orbits.
3. Floating-point controls include unique group matrices, closure of retained conjugations, homology consistency, inverse pairing and the [phase 119](phase119-CAL2-moduli-round1.md) first ten Bolza multiplicities 12,12,24,48,24,24,4,48,24,96. Minimum lengths are 3.05714184 and 2.76514262. At 11.5 the 4,874 and 4,790 rows agree with the larger prefixes. Increasing the displacement sinh bound by 9% at 12.5 leaves both full intersection multisets per tie block unchanged up to orientation. This is a numerical check, not interval-certified enumeration. Lengths within adjacent gaps of 10⁻⁷ are grouped. Matrix matching tolerance is 10⁻⁵.
4. [Frozen estimator](../scripts/phase125_estimate.py), commit 33a7e4e. Input is just the matrix of probe pairings Ω, signed reports and ordinal blocks. Recover period vectors v = Ω⁻¹I. Apply phase 124 medians or the second moment proportional to mean(vvᵀ)/log n. Projection uses the cup form B = −Ω⁻¹. In a frame whitening the moment matrix M, replace it by the positive absolute value of the skew form, then undo the frame change. This enforces (B⁻¹G)² = −I. The estimator is isolated by interface. The experimenter knew the cases. The order determines prefixes, but **within a prefix the projected estimate uses only the rows and even discards the common scale**. Success does not validate the logarithmic calibration.
5. [Scoring](../scripts/phase125_score.py). Rotation cyclically permutes the oriented generator axes with a sign at wraparound. In the full generator frame let O denote intersection. Its nonzero real rotation planes carry distinct frequencies (octagon π/4 and 3π/4, decagon π/5 and 3π/5 after removing the relation). Rotation invariance forces a symmetric Hodge form to be scalar on each orthogonal plane. Cup compatibility fixes the positive scalar to the reciprocal singular value of O there. Restrict the resulting cohomology form to covectors annihilating the relation, then express it in the probe frame. This target uses the polygon symmetry and intersection structure independently of the sampled periods.
6. The same symmetry explains the complete-data result. A full tie block includes rotation orbits, so its second moment is rotation invariant. When full rank, the compatibility projection must give the unique invariant compatible metric by the same two-plane argument. Machine precision here is a symmetry check, not evidence of general convergence at this sample size. An asymmetric marked surface with independent period data is the next discriminating control.

## Reproduction

Python 3.12, NumPy 2.4.6, SciPy 1.17.0. From the repository root, run the saved data directly or regenerate all controls in a scratch directory.

~~~powershell
python -B scripts/phase125_score.py
New-Item -ItemType Directory -Force work125
foreach ($n in 8,10) {
    $key = if ($n -eq 8) { 'A' } else { 'B' }
    python -B scripts/phase125_generate.py $n 11.5 "work125/${key}125.npz"
    python -B scripts/phase125_generate.py $n 12.5 "work125/${key}max.npz"
    python -B scripts/phase125_generate.py $n 12.5 "work125/${key}extra.npz" 1.09
}
python -B scripts/phase125_score.py work125
~~~

The [A](../data/phase125/Amax.npz) and [B](../data/phase125/Bmax.npz) archives contain only estimator inputs. No mass assignment, filling reconstruction or physical selection rule follows from this test.
