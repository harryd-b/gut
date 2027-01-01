# Phase 343 | Can two resonances supply each other's clock?

[Registered tests](phase343-plan.md) · [Calculation](../scripts/phase343.py) · [Shared frames](phase342-results.md)

**[interpretation] Each packet can serve as a phase reference for the other under a specified joint preparation. Reciprocity leaves a family of different joint evolutions. Preserving both complete isolated ground states actually forbids their packets from being correlated.** A self-preparing interacting pair remains missing.

## A. What is inside the pair?

[interpretation] [245](phase245-results.md) tested cross acceleration, [247](phase247-results.md) exchange timing, [297](phase297-results.md) joint histories and [314](phase314-results.md) the distant electric field. Here the question is whether exchanging observer and observed, with both individual states held fixed, determines the joint state and a dimensionless reading. The common frame in 342 acts within a site. It supplies no cross-core covariance.

[interpretation] Use two copies A and B of the visible radial packet in [340](phase340-results.md), one canonical pair per core. The copies have the same internal profile and lapse. This reduction retains no separation coordinate, connecting field or memory register. It can disprove sufficiency of the packet data. It cannot establish how two complete nonlinear resonances prepare themselves or communicate.

## B. Build identical observers

[proved] For the Phase 340 mass-normalised modes of frequency $\omega_j$, project the proper-volume packet at radius 0.4 and log width 0.25 with lapse factors $\sqrt N$ and $1/\sqrt N$ to give vectors q and p. Orthogonality gives $q^Tp=1$. The vacuum variances are $X=\sum q_j^2/(2\omega_j)$ and $P=\sum p_j^2\omega_j/2$ by oscillator ground-state integration. A reciprocal rescaling of position and momentum by $(P/X)^{1/4}$ and its inverse puts both variances at $\nu=\sqrt{XP}$. The symmetrised mixed covariance vanishes.

[interpretation] All nine [local reconstructions](../data/phase343/local.csv) match the archived values of ν within $10^{-8}$. At outer radius 80 with 646 cells the values are 0.572282, 0.574222 and 0.578203 for gravity 0, 0.05 and 0.10. All exceed the pure oscillator value 1/2. Each packet has a faithful mixed state even though its isolated full vacuum is pure.

## C. No cross datum

[proved] In a joint density matrix with pure marginal $|\psi\rangle\langle\psi|$, the projector onto its orthogonal complement has expectation zero. Positivity therefore confines the joint support to $|\psi\rangle\otimes\mathcal H_B$, forcing a product. Consequently keeping the complete isolated vacua exactly kills every mutual record. Correlated packet completions below require changing at least the full-core preparation.

[proved] At fixed mixed marginals the product also uniquely maximises entropy. For product σ and joint ρ, $\operatorname{tr}\rho\log\sigma=\operatorname{tr}\sigma\log\sigma$ by the marginal constraints. The entropy deficit is then $\operatorname{tr}\rho(\log\rho-\log\sigma)$. In eigenbases with eigenvalues a and b it is the sum of $a\log(a/b)-a+b$ weighted by squared eigenvector overlaps. Each term is nonnegative by convexity, with equality only on matched eigenvalues. The product generator is a sum of local terms. This optional inference rule gives zero interaction.

## D. Reciprocal completions

[proved] For centred Gaussian states with exchange symmetry and simultaneous momentum reversal, the position and momentum covariances must be

$$
X_{AB}=\nu\begin{pmatrix}1&c\\c&1\end{pmatrix},\qquad
P_{AB}=\nu\begin{pmatrix}1&d\\d&1\end{pmatrix}
$$

with zero mixed block. The symmetric and antisymmetric coordinates have $x_\pm=\nu(1\pm c)$ and $p_\pm=\nu(1\pm d)$. Squeezing each to equal variances gives $v_\pm=\sqrt{x_\pm p_\pm}$. Positivity of the number expectation requires $v_\pm\ge1/2$. Conversely a geometric occupation law with ratio $(v-1/2)/(v+1/2)$ has mean $v-1/2$ and realises each squeezed Gaussian. Require strict inequalities for a faithful state and $|c|,|d|<1$.

[proved] Taking minus the logarithm of those probabilities yields gaps $g_\pm=\log[(v_\pm+1/2)/(v_\pm-1/2)]$. Up to a constant the modular generator is
$$
K=\frac12\sum_{\pm}g_\pm\frac{p_\pm Q_\pm^2+x_\pm P_\pm^2}{v_\pm}.
$$
Thus the joint state fixes the flow without a separately chosen Hamiltonian strength. The two correlation parameters remain preparation inputs. The tested values are witnesses to nonuniqueness.

## E. A clock event defined by the packet

[proved] The normal coordinates rotate with frequencies $g_\pm$ by Hamilton's equations for K. The symmetrised correlation of $Q_A(s)$ with its own initial position, divided by ν, and the corresponding correlation with B are
$$
L(s)=\frac{x_+\cos(g_+s)+x_-\cos(g_-s)}{2\nu},\quad
R(s)=\frac{x_+\cos(g_+s)-x_-\cos(g_-s)}{2\nu}.
$$
Define $s_*$ by the first zero of L and read $R(s_*)$. For every tested case L decreases from one to a negative value by $\pi/\max(g_+,g_-)$. Exchanging A and B preserves both functions. Multiplying the generator by any positive scale divides the event time by that scale and leaves the reading invariant. The script checks matrix exponentiation, stationarity and both directions at scales 0.37, 1 and 2.8.

[proved] A position reading predicts the partner's simultaneous position with conditional mean $cQ_A$ and residual variance $\nu(1-c^2)$ by completing the square. For fixed c, both uncertainty inequalities admit a d only if $c^2\le1-1/(4\nu^2)$, obtained by adding the two lower bounds on $1\pm d$. Even the best such position inference leaves variance at least $1/(4\nu)$. A correlation zero is an ensemble marker. Using it as an actual trigger would require a record of prior motion.

## F. Matched positions, warped cores and a phase control

[interpretation] Fix $c=0.10$. Every column below has identical local density matrices and the same complete simultaneous position distribution within each row. Entries are [reciprocal readings](../data/phase343/pair.csv) at each pair's own event.

| Gravity | Lapse | d = −0.10 | d = 0 | d = +0.10 |
|---:|---:|---:|---:|---:|
| 0 | 1.00000 | 0 | 0.22246 | 0.49303 |
| 0.05 | 0.85165 | 0 | 0.21861 | 0.48040 |
| 0.10 | 0.69624 | 0 | 0.21132 | 0.45789 |

[proved] For $d=-c$ both frequencies coincide and $R=cL$, explaining the exact zero. This single zero does not imply decoupling. For $c=d=0$ the cross correlation vanishes at every time.

[interpretation] The maximum absolute change in the reading across all controls is 0.000605 on refining 300 to 600 cells at outer radius 40 and below 0.000000108 on extending to 80 with 646 cells. Geometry affects the packet through the background solution. The lapse is reported separately. No equivalence between lapse and modular rate was assumed.

[proved] For $c=d$ prepare equal displaced means $Q_A+iP_A=1$ and $Q_B+iP_B=i$ under the fixed reference generator. Set $\bar g=(g_++g_-)/2$ and $\delta=(g_+-g_-)/2$. The complex means become $e^{-i\bar g s}(\cos\delta s+\sin\delta s)$ and $i e^{-i\bar g s}(\cos\delta s-\sin\delta s)$. Their squared amplitudes sum to two. At A's first position zero, $\bar g s=\pi/2$ for the tested ratios $|\delta|/\bar g<1/2$. The change in B's squared amplitude is $-\sin(\pi\delta/\bar g)$.

[interpretation] The [pointer control](../data/phase343/pointers.csv) gives changes 0, 0.42842 and 0.84556 for flat $c=d=0,0.05,0.10$ and the same results on exchanging roles. These are displaced preparations with a supplied relative phase. Recomputing K from the displaced state would make that state's own means stationary. This is a response test, with no autonomous preparation or detector derived.

## G. Two stronger closure conditions

[proved] If the joint flow reproduces the isolated local flow as an operator identity on every local observable, its unitary differs from the product of the two local unitaries by an operator commuting with both full matrix-unit algebras. Commuting with the first forces identity on A and commuting with the second leaves only a scalar. Hence there is no dynamical transfer. Agreement of stationary marginal expectations alone imposes no such restriction.

[proved] In the exploratory pure Gaussian limit $v_+=v_-=1/2$ forces $d=-c$ and $|c|=\sqrt{1-1/(4\nu^2)}$. Choosing the positive sign, a matched number basis gives
$$
|\Psi\rangle=\sqrt{1-r}\sum_{n\ge0}r^{n/2}|n,n\rangle,\qquad
r=(\nu-1/2)/(\nu+1/2).
$$
Tracing either side gives the required geometric probabilities. The cross position covariance is $\sum_{n\ge1}n(1-r)r^{n-1/2}=\sqrt r/(1-r)$ and the momentum covariance has the opposite sign. A phase effect with bra proportional to $\sum_n e^{-in\theta}\langle n|$ on A gives conditional coefficients proportional to $r^{n/2}e^{-in\theta}$ on B. Integrating the effects with $d\theta/(2\pi)$ gives identity by Fourier orthogonality. The conditional annihilation mean has phase $-\theta$, since every adjacent product has that phase. Exchange symmetry gives the reverse relation.

[interpretation] The [32-level check](../data/phase343/pure.csv) recovers −0.73 for input 0.73 radians with omitted probability below $4\times10^{-37}$. This is a conditional phase relation with finite uncertainty. Its phase convention and measurement rule are supplied. The pure state has no faithful joint logarithm on the full algebra, and its one-dimensional support has trivial dynamics. The relation alone gives neither a transfer rate nor a physical interaction. Purity also factorises the pair from any remaining modes by C.

## H. Decision

[interpretation] Reject unique coupling from reciprocity. Faithful joint completions allow different readings even after matching position statistics and removing common time units. Pure pairing fixes a correlation magnitude in this restricted class while losing the required joint flow. No separation, retarded propagation, persistent record or electric pole has been derived. No value of α follows.

[conjecture] The next discriminating calculation is to derive the joint covariance by restricting a single spatially connected two-core ground state. Permit the individual cores to change. Check whether the same connecting field fixes both momentum and position correlations as functions of separation, then compare the retarded response with the modular prediction. If the connector has a free normalisation, retain it explicitly and test whether the relational reading changes with it.

Run **python -B scripts/phase343.py** from the repository root with the Phase 340 dependencies.
