# Phase 235 | Can a mass gap bind the charge?

[Plan](phase235-plan.md) | [Solver](../scripts/phase235_core.py) |
[Scan](../data/phase235/scan.csv) | [Thresholds](../data/phase235/thresholds.csv)

**Conditional result.** For the extended charged model at M=Z=1 the
first tested crossing is near m/f_site = 1.284. Above it the dilute
common-mode shell costs energy locally. A finite mass of this size is
not derived. The test does not establish full stability or an electron.

## Which action has the problem?

The recovered [Phase 161 action](phase161-equations.md) assigns
electromagnetic charge to degree alone. All tangent waves are neutral.
Phase 169 adds gravity; Phase 219's plan removes the independent photon
to test its origin. None of those steps supplies the later common
minimal gauging. The Phase 234 escape argument concerns the additional
(0,1) gauging introduced in the portable Phase 227 investigation.
A winding-zero common wave cannot take away net electric charge in
the Phase 161 benchmark. This distinction does not prove its stability
or fix its independently supplied coupling.

The Windows checkout was at 61789c4 (Phase 219). The Phase 234 archive
could not be installed. The present scripts reconstruct the later radial
experiment independently from the recorded equations and require no
missing files. [Controls](../data/phase235/controls.csv) reproduce the
Phase 234 gapless 480-cell R=2 energy 2.35629421 and half-winding radius
0.02892566. With inert tangents and decoupled sites, the 960-cell solve
gives 4.703833 and 0.365270 in Phase 161 units, against 4.703772 and
0.365275 in [the earlier run](phase161-results.md).

## Variational test

Set f_site=1, length in inverse f_site, winding coupling k=1, K=I.
The twelve-site degree-six graph uses the binary symplectic pairing
from Phase 220. Write each site as the complex pair

    (cos F + i sin F cos theta, sin F sin theta exp(i phi)).

One radial angle starts at pi and eleven start at zero. All end at
zero at the outer boundary. The enclosed winding is one minus the
sum of (F-sin F cos F)/pi. Minimize over all twelve profiles with
gradient energy, graph edge cost M^2[1-cos(F_i-F_j)] per unit volume,
and the trial potential m^2 sum |w_i|^2/2, where w is the second
component. This gives the charged branch a common mass shift and
adds m^2/3 times the radial volume integral of sum sin^2 F to the
core. Mass here denotes the input curvature scale, not a pole mass.

For winding density rho, susceptibility chi=sum |w_i|^2 and total
electric charge Q, solve

    (-Z Laplacian + chi) V = rho + mu chi,
    Q = 1 + integral chi (mu-V),     V(infinity)=0.

The electric plus phase energy is [integral rho V + mu(Q-1)]/2.
The derivative of the relaxed energy with respect to Q at one is mu.
The radial mesh is logarithmic, with regular inner cells, even Legendre
multipoles and a decaying exterior electric solution. Spatial gauge
potential and magnetic field vanish on these initial data. This is
not a stationary solution of every Maxwell equation.

For small positive charge delta on a distant common wave, the minimal
temporal plus mass cost is at least m delta by completing the square
in the matter charge density. A real common angle proportional to
(R/r) sin[pi(r-R)/R] on R<r<2R with suitable phase velocity approaches
this limit. Its degree and graph cost vanish. The dilute shell cost per
charge approaches sqrt(m^2+pi^2/R^2), and electrostatic cross and self
energies per charge vanish as R grows. Thus at Q=1 the leading change
is (m-mu) delta. The equality is marginal. There is no assumption of
fractionally charged asymptotic particles.

## Results and limitations

At 480 cells, profile boundary 8, multipoles through 4, M=Z=1:

| Gap | Energy | Half-winding radius | mu | m-mu |
|---:|---:|---:|---:|---:|
| 0 | 2.356187 | 0.028924 | 0.69548 | -0.69548 |
| 1.00 | 2.356685 | 0.028914 | 1.20955 | -0.20955 |
| 1.25 | 2.356896 | 0.028908 | 1.28313 | -0.03313 |
| 1.28427 | 2.356928 | 0.028907 | 1.28427 | about 0 |
| 1.30 | 2.356943 | 0.028907 | 1.28474 | +0.01526 |
| 2.00 | 2.357784 | 0.028882 | 1.30193 | +0.69807 |

The zero-gap mu is boundary-sensitive. The recomputed crossing moves
from 1.28665 to 1.28403 as the boundary moves from 2 to 16. At boundary
8 the 240, 480 and 960 cell crossings are 1.28418, 1.28427 and 1.28429.
Adding multipoles through 6 leaves the displayed 480-cell value intact.
For Z=0.5 and 2 at M=1 the crossings are 1.899 and 0.881. At M=0.5
and 2 with Z=1 they are 1.228 and 1.388. These are local numerical
crossings, not universal constants or a proof of uniqueness.

[Direct checks](../data/phase235/transfer.csv) reoptimized the profiles
at changed flux and compared the energy derivative with mu. For delta
of 10^-6 and a shell beginning at R=1000, the energy change at gap 1.25
is at most -3.23e-8. At gap 1.30 it is at least +1.59e-8 for this
relaxed core branch and separated spherical shell. The signs also
survive at delta=10^-7. Finite rearrangements, other shapes, dynamical
stability, fixed angular momentum and spin quantization remain open.

## Can electromagnetic fluctuations supply it?

Phase 230 with a sharp proper-time cutoff and zero local mass input
gives m_loop^2=3 Lambda^2/(16 pi^2 Z). At Z=1 and Lambda=f_site the
gap is 0.13783, below threshold. Equality requires Lambda/f_site about
9.32. This is an inferred requirement, not a predicted cutoff. The
core has inverse half-winding radius about 34.6 f_site. At the inferred
cutoff Lambda times the radius is only 0.269. The calculation cannot
claim to resolve that core if this is the physical UV limit. Larger
cutoffs and finite local counterterms can change the conclusion.
The Phase 231 twelve-mode feedback bound still excludes generating
both inputs through that minimal pair of loop equations.

The gap can close this particular escape route. We have no parameter-free
derivation of it, no stable electron identification and no new value of
alpha. The next physical distinction is whether the photon couples to
winding alone or also to tangent waves. These choices predict different
low-energy charged continua even before fitting a mass.

## Reproduction

Run python -B scripts/phase235_gap.py and python -B scripts/phase235_checks.py
with NumPy and SciPy, assertions enabled. Use one OpenBLAS thread for
reproducibility. The scripts write only data/phase235. In scan.csv the
column electric includes phase energy. In thresholds.csv outer is the
profile boundary, not the half-winding radius.
