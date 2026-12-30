# Does the original information geometry determine the Hamiltonian?

30 December 2026 · [Programme review](programme-review.md) · [Exact tests](../../scripts/review_modular_origin.py) · Snapshot 78e42a2

**[interpretation] We already have a definite modular evolution on the chosen vacuum interval. We lost information about which observables follow it when we reduced smooth profiles to crossings. The original geometry also leaves open which state to use on the later oscillator or graph algebra. These are separate problems.** Restoring the profile information answers the first question for specified probes. It does not imply a closed four-coordinate Hamiltonian.

## What was settled earlier

[established (others')] A faithful normal state on a specified von Neumann algebra fixes its modular automorphisms. In a full matrix algebra use the programme convention $K=-\log\rho$, $A(s)=e^{iKs}Ae^{-iKs}$. For a Gibbs state $K=\beta H+\log Z$. Identifying the parameter with physical time and choosing its units require additional justification. The state-independent outer flow identifies automorphisms up to inner changes. On a matrix factor that class is trivial even for states with very different transition frequencies. See [Connes and Rovelli](https://arxiv.org/abs/gr-qc/9406019). The interval argument uses algebraic modular flow without assuming a global density matrix for the interval.

| Earlier work | What survives the review |
|---|---|
| [33](../../phases/phase33-unruh-check.md), [36](../../phases/phase36-T1-selection.md), [45](../../phases/phase45-corrections-and-finds.md), [46](../../phases/phase46-2A-equilibrium-assembled.md) | The “one scale” conclusion requires an identified flow. The equilibrium postulate equates Liouville and maximal entropy measures for specified geodesic dynamics. Under the surface assumptions this selects constant curvature. It leaves the quantum identification H5b conditional and supplies no faithful state on the subsequent twelve readings. Equilibrium with respect to a state's own modular flow cannot select that state. |
| [103](../../phases/phase103-JOIN3c-census-closed.md), [105](../../phases/phase105-adoption-spectral-thesis.md), [106](../../phases/phase106-synthesis-dictionary.md) | Under the registered gap and faithfulness conditions the coupled modular evolution fixes the base pointwise even where the net evolves nonlocally. The successor dictionary gives local crossings and sums over lifts. It leaves the simultaneous realization of the labels open. |
| [131](../../phases/phase131-flow.md), [138](../../phases/phase138-comparison.md) | The full charged Weyl functional relative to the interval vacuum recovers the smooth profile derivative by varying the test function and dividing out the nonzero vacuum expectation. Periods and charges omit this information. Even one nontrivial hyperbolic transport preserves no nonzero finite span of continuous circle profiles modulo constants. |
| [145](../../phases/phase145-results.md)–[147](../../phases/phase147-results.md), [149](../../phases/phase149-results.md), [184](../../phases/phase184-modular.md) | One response curve leaves higher statistics open. The measured algebra matters. Restricting a state and computing its modular flow is a different operation from restricting the original evolution, which requires an invariant algebra. |
| [307](../../phases/phase307-results.md), [308](../../phases/phase308-results.md) | The chosen density $(I+q\Gamma_U)/8$ gives gap $2\operatorname{atanh}q$. A product encoding gives no propagation. Joint correlations can produce propagation once spatial precision is supplied. Matching marginals and normal frequencies still allows different responses at fixed probes. |
| [338](../../phases/phase338-results.md)–[340](../../phases/phase340-results.md), [343](../../phases/phase343-results.md), [346](../../phases/phase346-results.md) | Phase 338 actually discards information. Configurations with the same encoding give masses 0.156842 and 0.142878 without requiring both to be stationary. Retaining vector data changes the RMS gap from 1.09861 to 1.45458 at fixed $q=0.5$. Later clock, action, reciprocity and entropy tests leave the choice of physical state open. |
| [350](../../phases/phase350-results.md), [351](../../phases/phase351-results.md), [351b](../../phases/phase351b-results.md) | Invariant descent fixes the initial response up to scale under its hypotheses. Nonlinear functions of occupation change rates. The single-lift construction fails. Composite smooth probes on one vacuum interval can realize distinct response matrices. Vanishing cost in the eight null directions at one time cannot prove closure under transport. |

## Test 1. Fix the state and vary the preparation

[proved] Use the sorted Phase 125 block zero readings $X$, $O=XJX^T$, $w=\sqrt{18}$ and $P=-O^2/18$. The script checks $P^2=P$, rank four and $PO=O$. In the interval logarithmic coordinate $y$ the vacuum transport translates profiles. Take disjoint copies of a smooth compact pair $q,p$ with $\int q\,dp=1$ and derivative Gram matrix $wI$. For example take a nonzero bump's derivative and the bump, normalize the pairing, rescale reciprocally to equalize derivative norms and dilate both to set their common squared norm. Integration by parts kills the cross term.

$$
Q=\sqrt{w/2}P,\qquad T=-O/\sqrt{2w},\qquad
f_i=\sum_j(Q_{ij}q_j+T_{ij}p_j).
$$

For $F_{ij}(s)=\int f_i(y-s)\,df_j(y)$ the common initial data are

$$
F(0)=QT^T-TQ^T=O,\qquad F'(0)=-w(QQ^T+TT^T)=O^2.
$$

Choose packet width below $d/2$. Place the pairs at $d(0,1,4,7,10,\ldots,31)$ in A and double those offsets in B. For $|s|<d/2$ only each packet's overlap with itself contributes, so the two entire response curves agree there. At integer shifts only coincident centres contribute. [Exact lags](modular-lags.csv) give

$$
F^A_{01}(4d)=1/6,\qquad F^B_{01}(4d)=0,\qquad
\|F^A(4d)-F^B(4d)\|_F^2=1.
$$

Both vanish from $64d$ onwards. The closed oscillator $O\cos(ws)+O^2\sin(ws)/w$ matches the initial value and slope but retains squared norm 72 forever. In this compact case infinitely many widely separated translates are linearly independent by disjoint support, illustrating Phase 131 directly.

[interpretation] This compares commutator responses of different preparations in one vacuum. It makes no claim that their complete Weyl statistics agree or that either placement is selected by the surface. Moving observables and approximate finite descriptions remain possible.

## Test 2. Fix the observables and vary the state

[proved] First consider the strongest positive reconstruction. Write $Y=XJ$, $M=Y^TY/w$ and take two canonical modes $[z_i,z_j]=iJ_{ij}$ with readings $Yz$. The exact checks give positive $M$, $MJM=J$ and $YM^{-1}Y^T=-O^2/w$. In canonical coordinates $N=z^TMz/2-1$ is total occupation. For a centred Gaussian of covariance $\nu M^{-1}$, the two transformed modes have mean occupation $\nu-1/2$. For $\nu>1/2$ geometric occupation probabilities give

$$
K=\log\left(\frac{\nu+1/2}{\nu-1/2}\right)N+\text{constant}.
$$

See [Gaussian Quantum Information](https://arxiv.org/abs/1110.3234). The signed pulse covariance $-O^2/(2w)$ of Phase 350 corresponds to $\nu=1/2$. Since $Y$ has full column rank this forces $\langle N\rangle=0$, hence the pure vacuum even without Gaussianity. Its density has a kernel on the full two-mode Hilbert space. It cannot provide a faithful modular clock there. A vacuum restricted to a different local algebra can be faithful.

[proved] Now choose a mixed covariance with $\nu=3/2$. For each of the $n+1$ vectors of shell $n$, assign probabilities

$$
p^A_n=2^{-(n+2)},\qquad p^B_n=p^A_n+
\frac{(-1)^n}{1024(n+1)}{5\choose n}.
$$

The correction ends at five. Both densities are strictly positive, normalized and functions of $N$. After normal ordering, only terms balanced in each mode contribute. For $r,t$ matched creation and annihilation pairs the shell average is

$$
\frac{r!t!}{n+1}{n+1\choose r+t+1},
$$

a polynomial of degree $r+t$ by convolution of binomial coefficients. The change in its expectation is proportional to a fifth finite difference. It vanishes through four pairs, including normalization. Thus every ordered polynomial of the signed readings through degree eight agrees. Odd moments vanish. Five pairs in one mode give a difference of $-5/256$. These are oscillator moments, distinct from moments over a catalogue of paths.

[Exact moments](modular-moments.csv) · [Per-vector probabilities and gaps](modular-states.csv)

The adjacent modular gaps $\log(p_n/p_{n+1})$ are uniformly $\log 2$ for A. For B they begin at 0.716770, 0.622650 and 0.825265 and return to $\log 2$ from shell six. No global change of clock reconciles them. A higher finite difference with sufficiently small coefficient works for any prescribed finite moment order.

## Decision for the programme

[interpretation] The next discriminating calculation is to derive the simultaneous interval preparations from the marked geometry, including the relative locations and shapes of the profiles. Require the rule to predict delayed crossings independently of a chosen oscillator Hamiltonian. If two admissible assignments survive, identify the geometric datum that distinguishes them. If a unique assignment survives, compare its transported observables with the proposed reduced evolution over finite times. Phase 131 already excludes exact closure on a fixed finite span of smooth profiles. Any alternative closure needs an explicit map and a proof of what it preserves.

Reproduce from the repository root with `python -B scripts/review_modular_origin.py`. The script reads the archived integer data via Git and uses NumPy and SymPy. The two examples are analytic constructions with exact matrix and finite-sum checks. No fit to physical constants enters either test.
