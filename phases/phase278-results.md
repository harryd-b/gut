# Phase 278 | Does the held phase follow a Coulomb law?

[Plan](phase278-plan.md) · [Length extension](phase278-supplement.md) · [Data](../data/phase278/) · [Phase 277](phase277-results.md)

**We can isolate a relative phase rate after cancelling arbitrary single-site energies. Its dependence on geometry and on how we immobilise the charges prevents us from identifying a universal Coulomb coefficient.** Even four unit separations give a nonzero contrast on a strip.

![Direct dwell scan and fixed eight-rung separation tests. Both prediction curves in each right panel are calibrated at two edges only.](../data/phase278/dwell.png)

## A. Prepare two alternatives

Use the Phase 277 mobile sector with no external charges, unit edges and $\hbar=1$. Bounded oriented flux gives $q=DF$, with charges in $\{-1,0,1\}$ and weight $2^{-\sum F^2-\sum q^2}$. Start with equal amplitudes for two lowest held states with charge patterns $e_i-e_j$ and $e_i-e_\ell$. This assumes coherent preparation and its inverse. We have yet to derive pulses implementing them.

## B. Hold the charges

The projected hold compresses the mobile Hamiltonian to each pattern and keeps the diagonal cost of blocked link moves. The second hold switches off link moves before projection, removing that cost too. Both retain face and orientation dynamics. The baseline uses unit proposal rates, orientation rate $g=1$ and angle $\pi/4$. Controls change the angle to zero or the rate to 0.5 or 2.

Across 116 unordered pairs on open two-leg strips of 3, 4 and 5 rungs and the cube, the two holds and four settings gave 928 ground-state solves. Maximum residual was $1.71\times10^{-13}$. With link moves off at zero angle the square-root weight state has zero energy in each pattern to numerical precision.

## C. Read the phase

For return amplitudes $a,b$ including initial splitting, measure $p_\phi=|a+e^{i\phi}b|^2/2$. Unwrap the argument of

$$
(p_0-p_\pi)+i(p_{3\pi/2}-p_{\pi/2})=2a^*b.
$$

For eigenstates its slope is $E_{ij}-E_{i\ell}$. A fixed timing offset changes the intercept, swapping arms reverses the sign, and multiplying the Hamiltonian by four while dividing times by four preserves the scan. Ideal visibility follows from preparation.

Direct propagation at 81 times from 0 to 8 on three rungs used $j=1,\ell=5$ and positive sites 0 or 4. Sites on rung $x$ are $2x,2x+1$. The separations exchange 1 and $\sqrt5$.

| Hold | Slope at 0 | Slope at 4 | Difference |
|---|---:|---:|---:|
| Projected | −1.034761 | 1.034761 | −2.069522 |
| Link moves off | −0.133908 | 0.133908 | −0.267816 |

Differences agree with energy subtraction within $10^{-9}$. A common penalty outside the union of the two patterns allows leakage in the full 1,908-state space. At site 0, increasing the penalty from 8 through 32 to 128 moved the slope from −0.910911 through −1.006907 to −1.028008. Minimum peak probability rose from 0.858 to 0.9995. At penalty 2 it fell to 0.0091, making the phase unreliable.

A bare minimum-flux string with positive X spins gave −1.430 over the first two time units and −1.898 over eight, with a maximum linear-fit residual of 0.965 radians. This particular undressed preparation does not yield a stable slope.

## D. Remove endpoint costs

Subtract two scans to obtain

$$
C=E_{ij}+E_{k\ell}-E_{i\ell}-E_{kj}.
$$

Every term of the form $u_i+v_j+b$ cancels algebraically, also checked with random offsets. Joint effects of the holding mechanism survive. The three partitions per quartet give 45, 210, 630 and 210 contrasts respectively for the three strips and cube. They share energies and are statistically dependent. The 10,950 rows across controls include angle differences.

## E. Test the spatial law

Fit one coefficient through the origin on all four-rung contrasts of $-1/R$ using Euclidean distance. Freeze it for the other geometries. Errors are residual norm divided by observed norm.

| Hold | Coefficient | 4 rungs (fit) | 3 rungs | 5 rungs | Cube |
|---|---:|---:|---:|---:|---:|
| Projected | 1.8080 | 26.28% | 25.58% | 26.21% | 27.55% |
| Link moves off | 0.2086 | 43.61% | 40.88% | 43.13% | 39.33% |

On five rungs the negative graph Laplacian pseudoinverse kernel gave errors of 48.74% and 46.38%. Linear graph distance gave 31.66% and 14.23%. The preferred approximation depends on the hold. The projected coefficient at zero angle was already 1.5207. Fitting the angle-induced difference alone gave 0.2873 with 60.70% error on five rungs. Changing $g$ from 0.5 to 2 at the baseline angle moved the projected coefficient from 1.7255 to 1.8812.

### Exploratory checks after the initial fit

For $(i,k,j,\ell)=(2,5,3,4)$ on four rungs, all four distances equal one. Any function of distance plus additive endpoint terms predicts exactly zero. We found 0.192495 projected and 0.029664 with link moves off. On eight rungs the central square gave 0.194275 and 0.033766. Lengthening the strip leaves its narrow transverse geometry intact.

The extension enumerates one leg, determines the other by total flux across each cut and obtains rung flux by Gauss's law. Basis sizes and energies were checked against full enumeration for the selected pairs on four and five rungs. The length table records central squares, collinear second differences and two long pairs versus two short pairs.

Now keep eight rungs fixed. Along one leg choose positive alternatives at coordinates $0,d+1$ and negative alternatives at $d,1$. Two long pairs compete with two unit pairs. A Coulomb law gives $2A(1-1/d)$ and a linear cost gives $2\sigma(d-1)$.

| d | Projected C | Link moves off C |
|---:|---:|---:|
| 2 | 1.572558 | 0.125115 |
| 3 | 2.222421 | 0.259520 |
| 4 | 2.872668 | 0.393631 |
| 5 | 3.522719 | 0.526172 |
| 6 | 4.170312 | 0.656941 |

Matching the Coulomb curve at 2 predicts only 2.62093 and 0.20853 at 6. Successive measured increments stay near 0.65 and 0.13. The linear prediction at 6 is 7.86279 and 0.62558, so only the second hold comes close to a pure linear law across this range.

Each cut between charges must carry one net flux unit. With two bounded integer links oriented along the strip the only possibilities are (1,0) and (0,1). Each extra step constrains one more cut. This suggests a geometric explanation for the increments but does not fix their energy or prove confinement. Endpoint positions relative to boundaries also vary.

## F. Can we extract alpha?

A common propagation speed $v$ and a transferable potential $-A/R$ would give a crossing phase magnitude $A/v$. Neither requirement is established. Using five-rung local fits and the three Phase 276 mobile-vacuum timing thresholds gives projected ratios 0.887, 1.249 and 1.719, versus 0.110, 0.155 and 0.214 with link moves off. These are sensitivity checks only. No measured coupling entered the calculation.

**Phase 279 recommendation.** Increase transverse width at fixed separation and control boundary distances. Track the equal-distance contrast and successive long-pair increments under both holds. A decrease with width would support a narrow-strip explanation. A bulk Coulomb test will also require three-dimensional scaling and an independent clock.

## Reproduce

From the repository root with NumPy, SciPy, Matplotlib and the committed Phase 276 transfer data, run

~~~powershell
$env:OPENBLAS_NUM_THREADS=1
python -B scripts/phase278energies.py
python -B scripts/phase278dwell.py
python -B scripts/phase278contrast.py
python -B scripts/phase278length.py
python -B scripts/phase278check.py
python -B scripts/phase278plot.py
~~~

In the tables, pin 0 means projected and 1 means link moves off. Case 0 is zero angle, 1 is the baseline angle and 2 is their difference (baseline minus zero). Law 0 is inverse distance, 1 is the graph Green function and 2 is graph distance. L = 0 denotes the cube. Penalty 0 labels ideal holding in the dwell table.
