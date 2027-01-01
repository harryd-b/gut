# Phase 186 | What synchronizes a connected chain?

[Plan](phase186-plan.md) · [Previous phase](phase185-results.md) · [Code](../scripts/phase186.py)

**Agreement on overlaps and total conservation leave many clocks.** In this
linear radial model, specifying the reference energy and requiring its flux
through each cut to depend only on the two sites touching that cut selects
the wave generator up to a single positive multiplier. Allow one extra site
on each side and a different dispersive law survives. This last test was
added after the original plan to probe the strength of the assumption.

## Two meanings of agreement

Use the four Phase 185 centres and compare the triples (0,1,2) and (1,2,3).
Each has access to the middle pair. Across two backgrounds, three steps,
two walls and two widths, independently rebuilding each triple's Gaussian
modular generator gives a relative mismatch of 1.29–2.50% in the common
2 by 2 impulse slope after the best scalar match. Calibrating instead by
the first shared self-slope gives 92.5–101.8% relative trajectory mismatch
over 0–2.5. The norms are Frobenius norms relative to the left record.

Taking both records from one global evolution gives agreement below 2e-16
for **all three laws**, even those with wrong travel times. This is a
restriction identity verified numerically. The two observers keep the
influence of the exterior. No independent dynamics were reconstructed
from the shared records. See [overlaps](../data/phase186/overlap.csv).

## Count the freedom before assuming local transport

Write the supplied quadratic energy as E = (pᵀp + qᵀDq)/2. D is the
positive Dirichlet radial stiffness of Phase 185. Consider autonomous
linear canonical evolution of these variables. Its general generator has
blocks (C,A) and (−B,−Cᵀ), with A and B symmetric. Differentiating E for
arbitrary data requires C skew, DC = CD and B = DA = AD. The connected
tridiagonal D has simple spectrum since the first component and the
three-term recurrence determine an eigenvector. Thus C vanishes and A
is diagonal in the mode basis. Let its positive eigenvalues be a_j.
Positivity fixes the orientation and excludes frozen modes.

    q' = A p             p' = −D A q
    mode frequency = a_j w_j,       w_j² = eigenvalue of D

All these laws preserve E as well as X = D^(-1/2)/2, Y = D^(1/2)/2
since AY = XDA. They preserve the canonical brackets. The fixed radial
endpoints keep the [Phase 161](phase161-equations.md) winding sector
unchanged. This is no test of independent dynamical Maxwell degrees of
freedom. One kick calibration fixes one weighted sum of the a_j, leaving
n−1 continuous freedoms. We allow E to be conserved without assuming it
generates time translations. Making that identification would already
supply the answer.

Examples include A proportional to sqrt(D) (Phase 185 squared rates) and
A proportional to I + ℓ²D (ℓ = 1 in model units). Both are positive.
The latter has a finite stencil and changes the dispersion even at fixed
physical wavelength as the mesh shrinks.

## Two sufficient additional inputs

**Velocity commutator.** In canonical units [q'_i,q_j] = −i A_ij.
Requiring this to vanish between all distinct sites makes A diagonal.
The edge equation D_ij(A_jj−A_ii) = 0 synchronizes adjacent rates,
and connectedness propagates equality. Equal-time canonical commutation
alone leaves A free. Testing neighbours alone happened to suffice on
these grids. A chain with constant diagonal d gives a counterexample
to generalizing that observation. I + ε(D−dI)² for positive ε has zero
first off-diagonal but couples second neighbours.

**Energy crossing a cut.** Require the time derivative of each prefix
energy to depend only on the variables at its last site and the following
site, for every initial condition. Hence each site energy derivative is a
difference of two edge functions. In particular it cannot contain a product
of variables from two different neighbours. Here are two density choices.

- Matrix density e_i = (p_i² + q_i(Dq)_i)/2. For neighbour k of i and
  j outside the edge (i,k), the coefficient of p_j q_k in its derivative
  is A_ij D_ik/2. It must vanish. At an interior site choose the neighbour
  different from j. Symmetry and the endpoint edges remove the remaining
  off-diagonal entries for n at least three. The commutator argument applies.
- Split each spring energy equally between its ends. Relative to the
  matrix density add c(q_k²−q_i²)/4 at i for each neighbour k, where
  c = −D_ik. The same coefficient becomes c(A_kj−A_ij)/2. Thus for each
  column j the entries on either side of j are separately constant.
  Symmetry makes every off-diagonal entry the same number b. For distant
  i,j the coefficient of p_i q_j is −(DA)_ij, so b times the row sum of
  D at i must vanish. The outer endpoint has nonzero row sum on these
  Dirichlet chains. Thus b = 0 and the same result follows.

For A = aI the split spring current from i to k is
ac(p_i+p_k)(q_i−q_k)/2. Either density gives a two-site current.
This is a restriction on the support of energy transfer and uses the
chosen microscopic energy. A continuity equation allowing arbitrary
currents would permit defining the current by differentiating the entire
prefix energy for any globally conserved law.

## What happens when the boundary is widened?

Let P project onto the prefix and L be its position energy matrix, so
the energy derivative is pᵀ(AL−PDA)q. For both densities L−PD is
supported on the cut edge. Rewrite the coefficient as
[A,P]D + A(L−PD). For A = I + ℓ²D, the commutator lives on the edge
and multiplication by D adds at most one neighbour. A four-site current
therefore suffices. Both stencils shrink to a point as h tends to zero.
Point support in the limit alone does not distinguish their derivative
orders or guarantee finite propagation speed.

[Rank tests](../data/phase186/rank.csv) vary n = 8, 16, 32 on length 4
for free and charged backgrounds. Each column is one independent mode
multiplier. Stack every forbidden flux coefficient, or the specified
off-diagonal entries of A, and count singular values above 1e-10 times
the largest. Cutting the middle bond retains the diagonal and sets the
current across that cut to zero. Disconnected test spectra were simple.

| Constraint added to E conservation | Connected dimension | Cut dimension |
|---|---:|---:|
| None | n | n |
| Disjoint velocity commutators | 1 | 2 |
| Two-site current, either density | 1 | 2 |
| Four-site current, either density | 2 | 4 |

The smallest retained relative singular value for connected strict current
tests exceeded 0.0053. The reconstructed unit-mean rates differed from
one by less than 2e-14. The wider current dimensions are numerical counts.
The polynomial counterexample is analytic.

## Check against propagation

After the proof fixes the generator shape, use the inner broad probe for
the overall unit. A position-space cosine recurrence through order 18
reproduced the independent spectral wave response for 144 pair and grid
comparisons with maximum relative error 7.24e-12 or less. This checks
implementation of the selected law using the same D. It is not an
independent prediction of D. Each competing law received its own inner
calibration per width. The minimum sampled waveform errors were 65.48%
for squared rates and 71.93% for the polynomial. These are sample-vector
comparisons at step 0.0025, not estimates of high-frequency continuum
fronts. See [waveform metrics](../data/phase186/waves.csv).

## Interpretation and next test

A common time scale follows conditionally from connected energy transfer.
No physical unit, electron lifetime, mass or emergence of space follows.
The initial energy already contains a spatial graph and a kinetic metric.
The open question is why nature would enforce so narrow a flux rule.
A next test could demand a uniform bound on propagation speed under mesh
refinement for a fixed class of continuum dispersions. Check which terms
survive and whether that demand follows from an existing causal axiom.
This would address the polynomial alternative without choosing a number
of lattice sites by hand.

Run from the root with NumPy, pandas and SciPy installed.

~~~powershell
$env:OPENBLAS_NUM_THREADS=1
python scripts/phase186.py repeat186
~~~

A fresh archive of commit 9f1f9ae reproduced all three CSV tables within
absolute 1e-10 and relative 1e-8 tolerances.
