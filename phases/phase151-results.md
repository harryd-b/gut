# Phase 151 | Can one field predict the charged-lepton masses?

**No prediction follows from the present dynamics.** The state audit
does not identify three charged spin-half excitations. Even granting
the proposed labels, all five numerical assignments miss both heavy
masses in all 13 geometries. A separate ratio test rules out every
common positive power of length for these particular triplets.

[Plan](phase151-plan.md) · [State audit](phase151-audit.md) ·
[Dynamics](phase151-dynamics.md) · [Scoring rules](phase151-freeze.md) ·
[Input hashes](phase151-inputs.json)

## Electron calibration and the two independent targets

The [2025 PDG table](https://pdg.lbl.gov/2025/tables/rpp2025-sum-leptons.pdf)
gives mass ratios 206.768283 and 3477.36527 after division by the
electron mass. The table shows the regular surface O with its first
state set to 0.51099895 MeV. The final two columns give separate maxima
over all geometries, using each geometry's own first state.

| Assignment | O mu/e | O tau/e | O mu MeV | O tau MeV | Max mu/e | Max tau/e |
|---|---:|---:|---:|---:|---:|---:|
| Length | 3.52945 | 5.57445 | 1.80354 | 2.84854 | 3.87501 | 5.93794 |
| Length squared | 12.45699 | 31.07454 | 6.36551 | 15.87906 | 15.01574 | 35.25918 |
| Eigenvalue | 1.00000 | 1.000038 | 0.51100 | 0.511019 | 1.21762 | 1.39450 |
| Square root | 1.00000 | 1.000019 | 0.51100 | 0.511009 | 1.10346 | 1.18089 |
| Distance rate | 1.00000 | 1.000020 | 0.51100 | 0.511009 | 1.11170 | 1.19482 |

![Charged lepton ratios on a common log scale](../data/phase151/ratios.png)

Even the largest ratios fall short by factors of 13.77 and 98.62.
The [260 rows](../data/phase151/models.csv) include signed fractional
errors (model/observed minus one), observed/model, first-state drift,
and masses with the O calibration held fixed. Neither comparison has
an interval overlap in any of the 130 heavy-state tests. These are
related checks sharing inputs. The quoted mass ranges use opposite
endpoints with the same electron reference. No joint significance
or physical theory error is assigned.

## Can any single length exponent work?

For m = A L^p with A and p positive, divide the logarithms of the
two ratios. Both unknowns cancel. The observed value of
log(tau/e)/log(mu/e) lies in [1.52936855, 1.52938757]. The
[13 length triplets](../data/phase151/powers.csv) give central values
from 1.315096 to 1.407089 with every upper endpoint below 1.407090.
Thus even fixing the exponent from the muon would leave the tau
too light. This conclusion covers the registered order and sampled
geometries only. General monotonicity and other choices of state
remain open.

## State and dynamics checks

* [Lengths](../data/phase151/lengths.csv) agree with the independent
  trace calculation to within 1.1e-14. The largest relative change
  in ratios between the final meshes was 0.0236% or less, below 1%.
  The numerical envelopes are empirical convergence checks.
* [Levels](../data/phase151/levels.csv) have three even modes and
  an odd fourth throughout. The near tie on O cannot establish three
  masses. Keeping the fourth word gives O ratios 7.5765 and 57.4033
  for length and its square. The fourth scalar ratios are 1.3946,
  1.1809 and 1.1925 in table order. No physical selection rule here
  removes the fourth word or identifies an extra particle.
* The four neutral probes give a rank-one first connected
  [spectral weight matrix](../data/phase151/overlaps.csv). They share
  a line. No charged mass splitting follows. At delay 0.25 the
  [pulse cost](../data/phase151/prices.csv) changes from 6.846 to
  23.227 under a left-only restriction. No intrinsic delay or access
  rule is selected by the carrier.
* Two longitudinal extensions with masses proportional to length
  or length squared preserve the measured profile data. Both pass
  the imposed dispersion identity. Their mass constants were inputs.
  The construction concerns spectator labels only. No interacting
  completion or independent three-direction dispersion test is available.

## Reproduction

In a fresh checkout of d4c5d4a with Python, NumPy, SciPy, mpmath
and Matplotlib available, run from the repository root in PowerShell.

```powershell
$env:OPENBLAS_NUM_THREADS='1'
$env:OMP_NUM_THREADS='1'
python -B scripts/phase151_score.py data/phase151
python -B scripts/phase151_plot.py data/phase151
```

The retrospective [plan](phase151-plan.md) called for a commit before
scoring. The rules, scripts and input hashes were staged before the
first score, but a CRLF check prevented that commit. Only manifest
line endings were normalized before committing. A detached clean
checkout of d4c5d4a reproduced all six CSVs and the PNG byte for byte
against the original run. This verifies reproducibility without
satisfying the original commit timing.

## First missing physical equation

Derive the action of the second light-cone translation P− on a
charged preparation from the same dynamics as P+. With P± = E ± pz
and c = 1, the invariant operator is

    M² = P+ P− − px² − py².

Its charged spectral thresholds or resonance structure must follow
from the field dynamics. A change of profile under modular flow has
yet to fix that action or connect the different geometric words.
