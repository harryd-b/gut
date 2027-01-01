# Phase 309 | What is still free in the electromagnetic coupling?

[Plan](phase309-plan.md) · [Route ledger](phase309-routes.md) · [Checks](../scripts/phase309.py) · [Data](../data/phase309/)

**[interpretation] Decision.** Retire the generic proposal to derive flux from winding again. The record distinguishes a conserved integer, an observable field carrying it, the strength of the source in that field, and a calibration to a physical wave clock. Different models supply different subsets. No audited argument compels them all. The strongest obstruction is conditional, and the strongest exclusion here is quantitative.

## A. Coverage

[interpretation] The code scans all 689 Markdown files tracked at 759a85d, including 603 numbered phase documents. Thirty contain an explicit fine-structure or target-number search hit. The [ledger](phase309-routes.md) includes attempts found through physical terms and dependencies too. The snapshot lacks standalone Phase 1–2 reports, has only a Phase 219 plan, and omits 220–234. Fifteen saved reports cover 220–234. [Phase 283](phase283-results.md) independently revisits 219. Keyword indexing is exhaustive for the specified files and patterns. The conceptual classification is a review, not a guarantee of completeness across conversations, binaries or other branches.

## B. Premises that matter

[interpretation] The ledger records the assumptions for each route. In particular, neutral degree alone need not yield an exterior field ([253](phase253-results.md)). Imposing divergence and a Gaussian weight gives a signed information cost ([255](phase255-results.md)). The same probabilities can be realised with no ground-energy splitting ([257](phase257-results.md)). Even the existence of a physical interaction must therefore be checked before calibrating it.

## C. Which free parameters coincide?

[proved] Consider static linear exchange in three spatial dimensions with positive kinetic matrix K, symmetric positive semidefinite M, and marked real source q. Write x for squared wave number, $L=K^{-1/2}MK^{-1/2}$ and $j=K^{-1/2}q$. Orthogonal diagonalisation gives

$$
G(x)=q^T(xK+M)^{-1}q=\sum_\ell\frac{\|P_\ell j\|^2}{x+\ell},\qquad
R=\lim_{x\downarrow0}xG(x)=\|P_0j\|^2.
$$

Here the projectors label distinct eigenvalues. Substituting $B^TKB,B^TMB,B^Tq$ for invertible B cancels B in G. Thus a change in R cannot be a mere change of field coordinates. For a single null direction v, $R=(q^Tv)^2/(v^TKv)$ by normalising $K^{1/2}v$.

[proved] Use $K^{-1}=\left(\begin{smallmatrix}1&u\\u&1\end{smallmatrix}\right)$ for $|u|<1$, $M=\mathrm{diag}(0,1)$ and $q=(1,0)^T$. Direct inversion yields

$$
G(x)=\frac{1-u^2}{x}+\frac{u^2}{x+1}.
$$

The unit integral source, pole eigenvalues 0 and 1 and total strength one are fixed. Taking $u=1/2$ and $1/\sqrt2$ leaves both poles visible with residues 3/4 and 1/2 respectively. This is the [283](phase283-results.md) example. It reproduces the complete two-pole kernel of [282](phase282-results.md) for $s=1-u^2$. No extra independent ambiguity is obtained by naming u instead of s.

[proved] A separate example fixes the entire free matrix pair $K=I$, $M=\mathrm{diag}(0,1)$ and chooses either primitive integral source (1,2) or (2,1). Both have squared norm five. Their residues are one and four by projection. This time the charge along the null direction varies. The test only applies when the dictionary has yet to mark the physical source.

[interpretation] [308](phase308-results.md) gives $WR=\cos^2\beta$ for its unit scalar density probe. It matches s as a **fraction of the aligned response**, without equating a scalar attractive force to a Maxwell interaction or identifying the full kernels. The [14 archived rows](../data/phase309/exchange.csv) check the conversion across 283, 307 and 308 to maximum discrepancy $1.47\times10^{-8}$ from the finite-k test. Phase 307 records the supplied coupling. That row checks bookkeeping, not independent evidence for a prediction.

[proved] Normalisation can vary even at fixed massless fraction. Replace $(K,M)$ by $(aK,aM)$ at fixed q for $a>0$. All eigenvalues and the fraction $R/\|j\|^2$ stay fixed, while G divides by a. A transformation also scaling q by $\sqrt a$ would instead leave G invariant. At fixed unit source a physical change to kinetic stiffness matters.

[interpretation] Other factors are only comparable after specifying an observable. [210](phase210-results.md) gives $\lambda Q_*^2/2=\pi\lambda q_*^2$ under its unit conversion. [255](phase255-results.md) gives a count coefficient $1/(4\pi v)$ for unit records. [308](phase308-results.md) gives a phase magnitude $b^2\cos^2\beta/(4\pi Wc_*)$ for strength b. These can be matched numerically by a chosen conversion. The archive supplies no universal identification of variance v, clock, coupling and projection.

## D. What survives a change of model?

[proved] If an actual static interaction is $A/r$ and the same experiment defines crossing time $r/c$, the phase magnitude is $|A|/(\hbar c)$. A common rescaling of energy and frequency cancels. No numerical value follows from this identity. In the linear class, the invariant R survives all consistent basis transformations. Neither identity requires an assumed number of harmonics.

[interpretation] Integer degree survives smooth fixed-boundary deformation in the map models. Electric charge requires a correspondence. The one-gap ratio of [307](phase307-results.md) relies on a single transition frequency and an imposed drive. The gapless branch of 308 relies on the low-momentum precision. Phase 291's clock cancellation is local, while the slab splitting in 308 is spatial. None establishes a universal limiting speed, a photon or an absolute charge.

## E. Selection and irreducibility

[interpretation] [121](phase121-SEL-selection.md) and [123](phase123-N-necessity.md) separate extrema under chosen criteria from compulsory geometry. [126](phase126-results.md) changes the winner by changing the reconstruction budget. [127](phase127-invariants.md) preserves a marked intersection but loses details of rates. [129](phase129-results.md) supplies a prime in the measurement. [132](phase132-results.md) and [133](phase133-results.md) admit composite readout orders and distinguish primitive carriers from irreducible observations.

[proved] Within additive cyclic readouts a composite order $n=ab$ with $a,b>1$ has a proper nonzero subgroup generated by a. A prime order has none since every nonzero element generates the whole group. Requiring simplicity restricts the order to primes. It selects neither a particular prime nor a real response coefficient. The example in C can retain the same integer source reduced modulo any fixed prime while varying u.

[interpretation] One real success deserves preserving. Phase 222 found a unique **relative** energy matrix on its twelve-site graph given the full free equations, uniform normalisation and strict edge support of both quadratic matrices. Phase 224 found that winding conservation alone did not enforce the required delay. Selection is possible when a physical restriction removes the actual free direction.

[proved] Reconstruct adjacency as the absolute signed intersection of the first twelve Phase 125 Amax readings. Let L be the degree-six graph Laplacian. Write the kinetic matrix as $I+H$ with H symmetric. Fixing the uniform normalisation and free equation requires $H1=0$ and $HL=LH$. The restoring matrix is then $L+HL$. The [exact rank calculation](../data/phase309/locality.csv) imposes zeros on nonedges in H, HL, both or neither. Of 78 coefficients the constraints have ranks 72, 72, 78 and 48 respectively. Thus either individual locality condition leaves six directions and both together leave zero. Small perturbations around the identity preserve positive kinetic energy. The uniform scale was fixed before this calculation.

## F. Can the programme determine any dimensionless constant?

[interpretation] Yes for some internal ratios under explicit premises. No audited chain uniquely predicts a measured dimensionless fundamental coupling from a common mandatory axiom set. The programme contains alternative models. The counterexamples disprove sufficiency of specified inputs for alpha, without proving that every conceivable dimensionless observable varies. A definite joint state and a definite operator already fix their response. The missing step is why nature must pick those inputs.

### Exploratory refinement of the Phase 233 bound

[proved] Retain the scalar feedback assumptions of the recovered 232–233 reports. Take $N=316$ unit charged complex scalars, no independent Maxwell term, nonnegative splittings, common positive lower squared gap y and proper-time profile $0\le r(s)\le1$. Assume their inequalities

$$
0<A=\int_0^\infty r(s)\,ds/s^2<\infty,\qquad
y\ge9A/D(0),\qquad D(0)\le N\int_0^\infty r(s)e^{-sy}\,ds/s .
$$

Write $t=D(0)/N$ and $z=9/(Nt)$. Substitution $u=1/(As)$ gives a weight $w(u)=r(1/(Au))$ with integral one and values between zero and one. Consequently

$$
t\le\int_0^\infty w(u) f_z(u)\,du,\qquad f_z(u)=e^{-z/u}/u .
$$

[proved] This integrand rises up to z and then falls to zero. The highest interval of length one is $[a,a+1]$ with equal endpoint heights, equivalently $a(a+1)\log(1+1/a)=z$. It exists uniquely because the lengths of superlevel intervals increase continuously from zero to infinity. Subtract the endpoint height from f. The product of that difference with $1_{[a,a+1]}-w$ is everywhere nonnegative. Integration proves the sharp envelope for this relaxed problem,

$$
t\le B(z)=E_1(z/(a+1))-E_1(z/a),\qquad E_1(x)=\int_x^\infty e^{-v}\,dv/v .
$$

[proved] Differentiation cancels the moving endpoints. The derivative of $B(9/(Nt))$ is $(e^{-z/(a+1)}-e^{-z/a})/t<1$ for $t\ge1$. Hence a crossing bounds every larger t. For $t<1$ the following bound is already loose.

[interpretation] Numerical root finding and direct quadrature give t at crossing approximately 4.490350. In the archived convention $\alpha_{\rm model}^{-1}=Nt/(12\pi)$ the [ceiling](../data/phase309/ceilings.csv) tightens from 48.05 (232) to 39.22 (233) to **37.64** here. This is an upper bound, not an attained solution. It retains all three input inequalities. It says nothing about a bare term, changed matter content or other gap dynamics. This refinement was exploratory and was not a registered prediction.

## G. Minimum missing information

[proved] Within the single-null-direction model in physical units, fixing the observable requires fixing $(q^Tv)^2/(\hbar c\,v^TKv)$ up to the conventional $4\pi$ factor. This is necessary and sufficient for that coefficient by C and D. If primitive unit charge and the clock are independently secured, only the restricted kinetic norm remains in that convention. A common time rescaling cannot fix it. Outside this class there may be no such massless pole.

[interpretation] A useful additional principle must predict that combination from independently defined quantities. Postulating its value is circular. The evidence specifies what the principle must constrain, with no unique minimum axiom identified. Fixing every continuous parameter separately is stronger than necessary.

## H. Prioritised next tests

[conjecture] **1. Test whether the same microscopic rule selects both an operator and a metric.** Start from the exact adopted operations on the marked carrier algebra. Classify their action on primitive electric shifts and on quadratic forms simultaneously. Compare two completions related by every allowed operation, keeping the marked observable explicit. Reject uniqueness on the first residual family changing R. Unlike 215's fixed pairing and 283's fixed metric examples, require one derivation of the allowable transformations. If those operations cannot be specified without a new axiom, report that gap and stop.

[conjecture] **2. Test the compatibility of the two historical charge assignments.** Derive from the original permitted operations whether a degree-zero tangent packet can carry net exterior flux. Phase 161 excludes this by construction and 227 permits it by added gauging. Phase 235 already identified this fork. A new test must derive the answer from their common parent or exhibit two explicit extensions preserving all parent observables. Repeating the gap scan supplies no discriminator.

[conjecture] **3. Only for a surviving model, cross-predict three independent responses.** Freeze one microscopic action and source. Derive a compact uniform flux gap, a far-field pair coefficient and transverse pole weight in the same units without calibrating any one from the others. Require convergence and invariance under the surviving transformations from test 1. Reject the electromagnetic identification if they disagree after geometry factors. Agreement alone is insufficient if all three move together under a free kinetic term.

[interpretation] These are proposed distinctions from nearby archived work, with no claim of worldwide novelty. No further scan of angles, clock profiles, primes or carrier counts is justified until a test removes a specific freedom.

## Reproduction

[interpretation] Run `python -B scripts/phase309.py` with Git, NumPy, SymPy and SciPy from the repository root. The script reads frozen Git objects, verifies the graph ranks, checks the response equivalences and computes the three bounds. The source ledger is a human-readable synthesis. The saved external reports are identified by filename and are not required to reproduce the calculations.
