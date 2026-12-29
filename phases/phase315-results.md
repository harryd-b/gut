# Phase 315 | The electromagnetic field as a temporal connection

[Plan](phase315-plan.md) · [Code](../scripts/phase315.py) · [Tables](../data/phase315/) · [Prior review](phase314-review.md)

**[interpretation] The neutral winding generates frame dragging when given spin. Comparing its local modular states also gives a nontrivial matrix rotation. Neither supplies a signed electromagnetic clock phase.** The strongest result is an exact equality of the two modular block spectra for every closed path under the polar comparison below. No value of alpha follows.

![Exterior rates and modular phases](../data/phase315/connection.png)

## A. Remove the supplied field

[interpretation] Keep Einstein gravity and the unit four-component sigma map of [282](phase282-results.md) with kinetic density $-f^2\partial_\mu U\cdot\partial^\mu U/2$. Delete both vector sectors and all degree-current couplings. Setting only the massless share to zero would retain a massive interaction. Use $\kappa=4\pi G f^2$, $c=R=1$ with R an arbitrary initial size. The [307](phase307-results.md) density matrices are a second diagnostic of the same map. No equivalence of metric and modular time is assumed.

## B. Can the source persist?

[proved] For the static spherical hedgehog write $N=1-C$, $\nu=A\sqrt N$, $y=\log r$, $u=F_y$, $V=2\sin^2F$. The neutral [radial equations](../scripts/phase282gravity.py) give

$$C_y=\kappa(Nu^2+V)-C,\quad (\log A)_y=\kappa u^2,\quad
Nu_y=\sin(2F)-(1-\kappa V)u.$$

Set $D=C+\kappa Nu^2-\kappa V$. Substitution gives $D_y=-(1+\kappa u^2)D$, so $r^2\sqrt N\,\partial_r\nu=rAD/2$ is constant. Regularity sets it to zero. At an asymptotically flat vacuum end with the decaying static tail $F=O(r^{-2})$, $u=O(r^{-2})$, this forces $rC\to0$. Yet $(rC)'=\kappa(Nu^2+V)\ge0$ starts at zero in a regular horizonless solution. For positive $\kappa$ only the constant vacuum survives. Thus there is no such static seed for a smooth slow-rotation branch. This does not exclude other matter, finite-rate branches disconnected from zero or dynamical states.

[interpretation] Instead prescribe initial data $U=(\cos F,\epsilon\sin F\,\mathbf n(\theta,\phi-\Omega t))$ at $t=0$ with its first time derivative, $\epsilon=\pm1$ and $F=\pi[1-\tanh(r/(1-r^2))]$ inside radius one, zero outside. The profile runs from $\pi$ to zero. Antipodal reversal of the angular two-sphere reverses degree. Spin is supplied independently. Solve the first two equations in polar slicing at $F_t=0$, omitting the static map equation. At first order in spin the [294](phase294-results.md) axial constraint with $d\phi-\omega dt$ gives

$$g=1-\omega/\Omega,\quad g'=Ap/r^4,\qquad
p'=4\kappa r^2\sin^2F\,g/(AN).$$

[proved] Start with $p(0)=0$, normalise $A(\infty)=g(\infty)=1$. Outside, $A=1$, $C=C_1/r$, $\omega=\Omega B/r^3$, $B=p(1)/3$. This fixes the shift in the asymptotically nonrotating frame. At zero spin the homogeneous regular solution with vanishing shift at infinity is zero by integration against the shift, since the gradient and matter quadratic terms are nonnegative.

[interpretation] At $\kappa=0.03$ the central lapse is 0.852255, central dragging is 4.4594% of the input rate and $B=0.00341670$. Across three strengths and two step limits, independent quadratures reproduce mass and spin integrals within $3\times10^{-12}$ in these units. These are [initial constraints](../data/phase315/constraints.csv), with no stability or lifetime claim.

## C. What does state matching fix?

[proved] On the common active matrix algebra put $X=U\cdot\Gamma$, $\rho=(I+qX)/4$, $0<q<1$. Then $X^2=I$, $K=-\log\rho=c_q I-\operatorname{atanh}(q)X$ and $P_\pm=(I\pm X)/2$. For non-antipodal neighbours the unitary polar factor of $\sum_\pm P_{\pm,b}P_{\pm,a}$ is

$$R_{ba}=\frac{I+X_bX_a}{\sqrt{2(1+U_a\cdot U_b)}}.$$

The Clifford anticommutator makes the squared modulus of the overlap scalar and gives $R_{ba}X_a=X_bR_{ba}$. This comparison uses no fitted link. It is a convention. Left multiplying by $\exp(i\delta X_b)$ still matches every local generator. Around a loop such insertions sum to a freely chosen clock offset in units of $\operatorname{atanh}(q)^{-1}$. The [control](../data/phase315/ambiguity.csv) inserts 0.2 radians and obtains opposite determinant angles of magnitude 0.4 without changing any local state. A joint dynamical law would have to select those offsets.

## D. Closed comparisons

[proved] Let $W$ be the ordered polar product on a closed loop. It commutes with the starting X. The Clifford volume element $\Gamma_0\Gamma_1\Gamma_2\Gamma_3$ anticommutes with X and commutes with every even product, hence with W. It unitarily interchanges the two blocks of W. **Their spectra agree exactly.** Each link has determinant one because $X_bX_a$ has conjugate eigenvalues in pairs (its inverse is conjugate by $X_a$) and the polar factor takes their principal half angles. Thus the equal block determinants square to one. They are continuously +1 from a constant loop, since a finite polygon on the target three-sphere can be contracted avoiding antipodal adjacent vertices (the excluded sets have codimension three). There is no continuous central clock curvature. This leaves room for noncentral rotations, including special loops reaching a common central minus sign.

[interpretation] At radius 0.4 the [equatorial loops](../data/phase315/loops.csv) give angles $\pm2.583841$ at 512 edges and $\pm2.583848$ at 2048 in **each** block. The largest absolute determinant angle is below $2\times10^{-15}$ rad. Independent local basis changes reproduce the matrices in the transformed base frame within $4\times10^{-13}$. Path reversal gives the adjoint. Exterior loops see constant U.

[interpretation] The [mixed loops](../data/phase315/mixed.csv) compare two radii about 0.4 at equal increments of normal-observer proper time. Use the initial tangent $\partial_\tau(\phi-\Omega t)=-\Omega g/\nu$ along observers with $d\phi/dt=\omega$. At $\kappa=0.03$, $|\Omega|=0.01$, the Frobenius norm $\|W-I\|/(\Delta r\Delta\tau)$ changes from 0.046165 to 0.046177 under refinement. It vanishes within numerical precision at zero spin. The determinant signal remains zero. This measures infinitesimal curvature using initial velocities, without evolving a rigid profile for finite time.

[proved] Separately, the metric gives $a_\phi=g_{t\phi}/g_{tt}=r^2\omega\sin^2\theta/\nu^2$ to first order. On a frozen equatorial ring $h=\oint a=2\pi r^2\omega/\nu^2$. A single-valued stationary rephasing adds an exact differential with zero integral. This invariance holds for a specified observer congruence. Changing to rotating observers changes the comparison. The stationary null travel-time difference is $-2h$ by taking the two roots of the null equation. Applying it to the initial snapshot is a frozen-geometry diagnostic.

## E. Which reversal matters?

[proved] Degree reversal conjugates X by $\Gamma_0$, preserving the stress tensor and conjugating every polar link. For a path starting and ending in vacuum, W commutes with $\Gamma_0$ already. Reversing the degree of just that excursion therefore leaves its full matrix unchanged. For two disjoint compact cores linked by vacuum this holds independently, even if the two rotations do not commute. The [four sign combinations](../data/phase315/pairs.csv) on two differently tilted excursions agree within $4\times10^{-15}$, with $\|W-I\|=3.648$. This is a state comparison, not a binary Einstein solution.

[proved] In the finite standard representation on matrices, $JZ=Z^\dagger$ sends left multiplication by W to right multiplication by $W^\dagger$ by direct substitution. Conjugate spectra give the same unordered phase pair here. The signed defect mirror of [311](phase311-results.md) exchanges sides and flips Q. Neither the finite representation nor the neutral action identifies that operation with spin reversal. Changing spin reverses the metric circulation itself. Changing degree preserves it. A separate Q label has no coupling in this action.

## F. Propagation

[interpretation] Recomputed the [208 vacuum quotient](../data/phase315/modes.csv) on two axes. At unit wave number and frequency, metric weights are $-2,+2$, sigma weights $0,0,0$. Only the separate Maxwell check returns $-1,+1$. At frequency 1.25 all three kernels vanish after gauge removal. The shift is fixed by a constraint and the polar links are functions of U. This test covers the linear asymptotic vacuum. It does not settle the [283](phase283-results.md) question of possible collective poles in another completion.

## G. Force and clock controls

[interpretation] At radius 2 for the reference run and $\Omega=0.01$, [ring data](../data/phase315/rings.csv) give $h=0.000113002$. Doubling probe frequency doubles the timing phase from $-0.000226004$ to $-0.000452007$ rad. Changing only either degree sign leaves both unchanged.

[proved] At rest the probe action per coordinate time is $-m\nu+O(\Omega^2)$. The exterior lapse $\sqrt{1-C_1/r}$ gives weak-field acceleration $-C_1/(2r^2)$ for either sign. The table records the derivative of the weak-field potential $(\nu^2-1)/2$ with reversed sign. For fixed probe angular momentum the shift contribution to the Hamiltonian is $\omega L_z$ from the inverse metric mass shell. Its radial derivative falls as $r^{-4}$. The ring integral approaches $1/r$ because the path grows with radius. It supplies no static attraction versus repulsion switch.

## H. Normalisation and decision

[interpretation] No signed Coulomb coefficient was identified. Alpha is undetermined. Substituting the ring integral, a selected eigenangle or the arbitrary offset would import probe, profile or comparison choices. A further test would need a joint state or dynamics that selects a sign-sensitive comparison independently of the local basis, and a mechanism supporting an exterior propagating response. Refining this same polar transport cannot break the block equality.

Run `python -B scripts/phase315.py` from the repository root to regenerate the tables and figure and check the assertions.
