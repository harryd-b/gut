# Phase 367 | A closed path, a translated observable and a recurrent collective response

[Registration](phase367-plan.md) · [Calculation](../scripts/phase367.py) · [366](phase366-results.md) · [Data](../data/phase367/)

**[interpretation] The octagon supplies a genuine modular step equal to a deck transformation on a common interval containing every recovered anchor. After this step the local crossing response of the twelve first lifts is zero. A collective measurement over successively more copies recovers periodic response in a limit, with a sharp loss of sensitivity to any one copy.**

## A. Native steps

[proved, conditional on the interval action] [135](phase135-clock.md) separated a closed orbit in the unit tangent bundle from the full geodesic-flow spectrum. [138](phase138-comparison.md) identified the primitive stabilizer of a marked ordered axis. We use the interval vacuum action and rapidity $s=2\pi t$ up to orientation. No identification of the full geodesic flow with modular time is required.

For a hyperbolic disk map with repeller r and attractor t the coordinate $y(z)=\log|(z-r)/(z-t)|$ turns its action on either open boundary arc into translation by L. Indeed the fraction conjugates the map to a scaling, whose multiplier is the derivative magnitude at r. For the octagon generators the eigenvalues are $c\pm\sqrt{c^2-1}$ with $c=1+\sqrt2$, and the multiplier is their ratio. Thus

$$
L=2\operatorname{arcosh}(1+\sqrt2)=3.05714183896\ldots .
$$

[numerical] The regenerated shortest block matches all 36 pairs and their reversals. The [72 native checks](../data/phase367/native.csv) find shift L to within $1.2\,10^{-13}$. Primitivity uses the original opposite-side generators or the shortest-path catalogue. The number is dimensionless.

## B. A single marked observer

[proved] Distinct endpoint pairs cannot all be the fixed points of one nonidentity Möbius map. Individual axis clocks therefore have distinct geometric actions despite matching periods. We can nevertheless choose one genuine deck step for a common observer. With zero-based [125 side matrices](../scripts/phase125_generate.py), take $H=G_0G_1$ and $D=HG_2^{-1}H^{-1}$. Its repeller and attractor are $H(i)$ and $H(-i)$. Take the long boundary arc between them.

[numerical] The fixed point angles 0.041112 and 0.027007 lie inside the empty gap $(0,0.1354325)$ of [366](../data/phase366/anchors.csv). All 72 anchors lie on the long arc. The [maximum discrepancy](../data/phase367/observer.csv) in $y(Dz)=y(z)+L$ there is $6.9\,10^{-12}$. Rebuild the first-lift plateaux with the same signed jumps and bump prescription in this chart. The simultaneous matrix agrees with [366](../data/phase366/crossing_near.csv). Their entire enclosing support width is 0.43809, less than $L/2$. This observer is an explicit choice among conjugates. The earlier unmarked observer cuts have no assumed deck period.

[proved] For the charged flow of 138 the extra conjugating Weyl element has label $S_s p-p$. It changes a test Weyl operator by a scalar phase in addition to the translated label. Scalar phases cancel from group commutators. This test extends to that family without claiming equality of the charged states or of their implementing phases.

## C. What comes back?

[proved] Write $\Omega(f,g)=\int f\,dg$ and $F_{ij}(s)=\Omega(S_s f_i,f_j)$. Under simultaneous transport both probes keep their pairing. Undoing D after the step also restores every label. Neither comparison is the response to a fixed local receiver. At the marked step disjoint support gives

$$
F(0)=C,\qquad C_{01}=1,\qquad F(mL)=0\quad (m\in\mathbb Z\setminus\{0\}).
$$

No nonzero compact label is equal to its translate modulo constants. Nor can a quotient equate $S_L f_0$ with $f_0$ and keep the original pairings. Their difference pairs to $-1$ with $f_1$. This explicit witness includes arbitrarily small probe amplitudes, so a phase convention cannot hide it.

[proved] Periodizing a compact function by $Pf(y)=\sum_n f(y-nL)$ gives a different pairing on a circle. Unfolding one period gives $\Omega_{\rm circ}(PS_s f,Pg)=\sum_m F_{fg}(s+mL)$. It preserves this small cell's equal-time matrix and changes its delayed response. The deck action supplies the spacing. The choice to include images changes the observable.

## D. A periodic response obtained on the line

[proved] Stay on the original interval. For real finitely supported coefficients with $\sum a_n^2=1$ prepare $f_i^a=\sum_n a_n S_{nL}f_i$. Use the same weights on the receiver. Bilinearity gives

$$
F^a(s)=\sum_m R_m F(s+mL),\qquad R_m=\sum_n a_n a_{n+m}.
$$

Thus $F^a(0)=C$ and $F^a(kL)=R_k C$. For N equal consecutive copies $R_k=(1-|k|/N)_+$. At each fixed delay only finitely many image terms contribute. As N grows the commutator converges locally uniformly to the periodic sum in C. At any finite N it eventually vanishes. This order of limits matters. There is no assertion of a limiting local operator or a limiting faithful state.

[proved] Against any one unreplicated cell the largest matched crossing amplitude is $p=\max_n|a_n|$ in units of $C_{01}$. Write $R=R_1$. Telescoping the squared coefficients up to a peak and back down and applying Cauchy–Schwarz gives

$$
2p^2\le\sum_n |a_n^2-a_{n+1}^2|
\le\sqrt{(2-2R)(2+2R)},\qquad
\boxed{p^4+R^2\le1}.
$$

Normalized $a_n\propto r^{|n|}$ for $0<r<1$ saturates the bound in the square-summable limit since $p^2=(1-r^2)/(1+r^2)$ and $R=2r/(1+r^2)$. Alternating signs reverse R. In this family even optimized near-perfect returns force the largest one-cell signal toward zero. This statement concerns the specified matched pair measurement, independent of any Hilbert-space normalization of a quantum state.

[numerical] The [replica checks](../data/phase367/trains.csv) use four envelopes and seven sizes. On N consecutive cells the maximum R is $\cos(\pi/(N+1))$ by diagonalizing the symmetric nearest-neighbour matrix with off-diagonal entries $1/2$ using sine vectors. For 101 cells the optimum is 0.999526 with peak 0.140028. A flat train gives 0.990099 with peak 0.099504. An [independent smooth pulse](../data/phase367/pulse.csv) paired with its negative derivative gives normalized returns 1, 0.8, 0.6, 0.4, 0.2, 0 by direct integration for five copies.

## E. Which frequencies and which signs?

[proved] The periodic image sum has Fourier coefficients $ik\,\overline{\hat f_i(k)}\hat f_j(k)/L$ at $k=2\pi n/L$ by unfolding. The first spacing is 2.055248 per unit rapidity. A common profile mean survives periodization, while the commutator coefficient at zero vanishes. Alternating copies give $R_m\to(-1)^m$, an antiperiodic response at $k=2\pi(n+1/2)/L$. Both limits have the same local equal-time matrix. [Line samples](../data/phase367/lines.csv) use the smoothed profiles of B. These are collective response frequencies, with no energy calibration or selection of twelve harmonics.

[proved] A separate consistency test applies if each path's **own** return phase comes from a single scalar character of the surface group. Such a character factors through integral homology. The signed shortest rows satisfy $x_0=x_1+x_2$. A common phase z would obey $z=z^2$, hence $z=1$. Rows 0, 1, 3 and 6 have determinant of magnitude one, so this forces a trivial character. Among [all 16 sign characters](../data/phase367/characters.csv), one flips no labels, twelve flip six and three flip eight. This rules out a common negative native sign under that hypothesis. An alternating preparation along just D remains allowed. No conclusion about spin transport, a projective action or matrix-valued holonomy follows.

## F. Does the returning ray confine a finite width?

[proved, geodesic control] In curvature $-1$ the normal geodesic deviation equation $J''-J=0$ gives the transverse return on displacement and its arclength derivative, in a parallel frame identified by the deck action,

$$
M=\begin{pmatrix}\cosh L&\sinh L\\ \sinh L&\cosh L\end{pmatrix},
\qquad \lambda_\pm=e^{\pm L}.
$$

The growing multiplier is 21.26669. If a positive definite finite covariance V returned by $MVM^T=V$, its variance on the growing eigenvector would equal itself times $e^{2L}$, impossible. Even a positive semidefinite invariant covariance vanishes by testing both eigenvectors. The central ray closes. Its nearby linearized geodesics do not form a stationary finite-width packet. This is a separate classical stability test. The interval field has no derived transverse equation here.

## G. Temporal warping

[proved] For $dy/ds=v(y)>0$ the flow commutes with the step $y\mapsto y+L$ exactly when $v(y+L)=v(y)$, by differentiation and uniqueness. Equivalently $\int_y^{y+L}dx/v(x)$ is constant. Then the return time is $T=\int_0^L dy/v(y)$ and the train calculations hold in travel coordinate with T. For $v=1+0.6\cos(2\pi y/L)$, tangent half-angle integration gives $T=L/0.8=3.82143$. The [366](phase366-results.md) control $1+0.6\tanh y$ takes 2.11939 then 1.91123 on successive cells. It fails the descent test.

[proved] A smooth positive reparametrization of an unchanged geodesic vector field leaves the first-return map on a transverse section unchanged, since all orbits and their order are the same. The exponent per time changes to $L/T$. Confinement would require a change to the paths or packet dynamics. A periodic speed is an admissible geometric time change here, with no claim that it is the unchanged vacuum modular action.

[numerical] [Direct integration](../data/phase367/warp.csv) evolves the arclength and transverse fundamental matrix together with DOP853 at relative and absolute tolerances $10^{-13}$. Errors relative to M are below $10^{-12}$, including the first traversal of the nonperiodic control.

## H. Decision

**[interpretation] Accept the marked modular step and the conditional collective recurrence. Reject automatic recurrence of the original compact probes.** A periodic measurement can be built from their transported copies. Its increasingly weak local response is testable. The signed character constraint and geodesic instability are independent checks with distinct assumptions.

The next discriminator is whether the original state supports the collective measurement with finite fluctuations and nonzero overlap with a fixed local excitation. The commutator limit alone cannot answer this. Evaluate the vacuum two-point form on the same trains, including correlations between cells, before assigning a particle interpretation or introducing a new confining potential.

Run `python -B scripts/phase367.py` from the repository root with NumPy and SciPy. The calculation reads the 366 anchors and simultaneous matrix. The analytic proofs are independent of frequency truncation. No Standard Model field, mass or fine-structure constant is identified.
