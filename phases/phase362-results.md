# Revised Phase 362 | What can the zeroth mode do?

[Registration](phase362-plan.md) · [Calculation](../scripts/phase362.py) · [Phase 361](phase361-results.md)

**[interpretation] Binary zero distinguishes a sector of the archive. It does not uniquely specify a thirteenth dynamical coordinate.** Its complete length groups reinforce the existing quadratic clock. Four groups cancel a sixth-order directional term under a specified normalization. A separately supplied rotating coordinate can take up the missing circulation exactly. The inherited pairing provides no such interaction.

## A. The zero label has several meanings

[interpretation] The [117](phase117-ZM1-round1-construction.md) winding extension supplied a conjugate variable. [311](phase311-results.md) and [329](phase329-results.md) used the common graph direction. [338](phase338-results.md) through [340](phase340-results.md) separated modular rates from mass, gravitational lapse and mechanical response. [341](phase341-results.md) and [342](phase342-results.md) separated a common reading from a selected source. [343](phase343-results.md) required a joint preparation to use a subsystem as a reference. [351](phase351-results.md) showed why a central direction needs extra operations to move. These are distinct from a binary label of zero.

[proved] In the [125 octagon archive](../data/phase125/Amax.npz), 698 of 11,810 rows have all four integer entries even. Of these, 50 are exactly zero, 480 equal twice a shortest reading up to sign, and 168 are other nonzero even readings. All have zero binary pairing with the twelve shortest rows. All 648 nonzero rows have a nonzero integer pairing with at least one of them. Thus the vanishing graph links discard geometric information. This count retains repeated paths with identical readings, within the archived length cutoff only.

## B. Two graph zero modes

[proved] The [235](../scripts/phase235_core.py) rule gives $L_{13}=L_{12}\oplus0$. Its kernel has independent unit vectors $u=(\mathbf1/\sqrt{12},0)$ and $e_0=(0,\dots,0,1)$. Their sum with the appropriate weights gives the new global uniform direction. The two-dimensional kernel is exact. A field and momentum on each site are additional assumptions. A zero graph eigenvalue can coexist with a nonzero oscillation frequency.

[proved] The 48 [archived permutations](../data/phase341/operations.csv) act transitively on the twelve sites. A linear scalar link invariant under them has equal coefficients at each site. Thus a quadratic cross term with the new scalar can couple directly only to u. Adding equal springs $k\sum_i(x_i-z_0)^2/2$ gives the [squared frequencies](../data/phase362/springs.csv) for the unit offset of 361
$$
1,\quad 1+13k,\quad 5+k\ (3),\quad7+k\ (2),\quad9+k\ (6).
$$
The second collective eigenvector is proportional to $(\mathbf1,-12)$. For positive stiffness only one graph zero mode survives. Neither the spring nor its strength follows from binary pairing.

## C. Does the archived geometry generate another clock?

[proved] Let X contain the shortest readings, $Y=XJ$, $r=\|Yz\|^2$ and $U=X^TXJ$. For each of the 18 [even subsets of length groups](../data/phase362/lifts.csv), with row matrix W, exact arithmetic gives $W^TW=cX^TX$. The four zero-only groups give $c=0$. Thus the quadratic Hamiltonian from any such group generates $cU$ in the [358 convention](phase358-results.md). The fourth moments are also proportional. Complete groups with uniform within-group weights can change the rate, with no second independent generator at these orders.

[proved] **Exploratory higher-order result.** At degrees 2, 4, 6, 8 the respective ranks of the moment polynomials including X are 1, 1, 3, 3. For each of blocks 37, 52, 60 and 83 (zero-based), the mean square per even path is eight times the mean square per shortest path. With the two means weighted equally after amplitude normalization, direct polynomial expansion gives
$$
\frac1{12}\sum_i(Yz)_i^6+
\frac1{|W|}\sum_j\left(\frac{(WJz)_j}{\sqrt8}\right)^6
=\frac5{864}r^3.
$$
Here $|W|$ counts rows. Each term separately varies along the compact clock orbit. The sum depends only on r, so this sixth-order interaction changes the clock speed without directional twist. For example, block 37 has 24 rows and the raw shortest sum must receive 1,024 times the weight of the raw even sum. Equal raw path weights fail. None of the 14 nonzero [normalized pairs](../data/phase362/pairs.csv) passes the derivative test along $Uz$ at eighth order. These are repeated identities in one finite catalogue. No law selects a pairing of groups or equal normalized weights.

[interpretation] A Hamiltonian direction alone does not determine a physical modular clock. For a faithful block state $\rho=(1-p)\rho_{12}\oplus p\rho_0$, the extra logarithms in $-\log\rho$ are scalar on each block. They cancel in the evolution of block-local observables. A one-dimensional central component has trivial internal evolution. A nontrivial local block can have its own rate, and inter-block observables could see relative scalars if the observable algebra includes them.

## D. Can the new mode warp relative time?

[proved] Repeat the [358 rate calculation](../scripts/phase358.py) with the [337 angles](../data/phase337/profile.csv), both raw and aligned, contrast 0.5 and hopping 0.06. Add one block of contrast $q_0$, angle $\phi$ and relative weight w. Before trace normalization its diagonal is $w[I+q_0(\cos\phi\,Z+\sin\phi\,X_{\rm Pauli})]$. The optional off-diagonal blocks are $t_0\sqrt w I$. A common Clifford multiplicity cancels from the normalized gap. The disconnected rate is $\log[(1+q_0)/(1-q_0)]$. Varying $(q_0,w)$ across $(0.2,4),(0.5,1),(0.8,1/4)$ changes that rate from 0.4055 to 2.1972 while the old rates remain within $4.3\times10^{-15}$ of the archive.

[proved] For the linked controls use $w=1,q_0=0.5$. The diagnostic is the maximum absolute change in each original rate divided by its twelve-site mean, normalizing each profile separately. Across [3,612 state calculations](../data/phase362/modular.csv) all tested densities were positive definite.

| Added hopping | Added angle | Maximum change in normalized rates, raw profiles |
|---:|---:|---:|
| 0 | 0 | $2.89\times10^{-15}$ |
| 0.02 | 0 | $3.51\times10^{-7}$ |
| 0.02 | $\pi/2$ | $1.52\times10^{-4}$ |
| 0.04 | 0 | $1.42\times10^{-6}$ |

[interpretation] The phase sensitivity is measurable in the chosen modular diagnostic. It depends on supplied coherence between blocks. No equation here equates hopping to spring stiffness or these rates to proper time.

## E. Can the new mode absorb the missing circulation?

[proved] Use the full 361 generator E, $Q=p^TEx$, $K=I+L$ and $H_{12}=(p^Tp+x^TKx)/2+\sum_i x_i^4/4$. Since $[K,E]=0$, the torque is $-(x^3)^TEx$ with componentwise powers. A common positive lapse $N(\theta)H_{12}$ multiplies this torque by N. Equal springs give no direct opposing torque since $E\mathbf1=0$. They can still change the trajectory.

[proved] **A counterexample for carrier-only feedback.** In the signed site order take
$$
x=(-2,1,1,1,0,0,-1,0,0,0,1,0)^T.
$$
Then $Y^Tx=0$ but the torque is $-\sqrt3$. Any smooth extra potential depending on x only via $Y^Tx$ and stationary in that reading at zero has zero site torque here. Even allowing a separate momentum response based solely on that reading cannot distinguish this configuration from the origin at equal auxiliary data and $p=0$. The cancellation in C cannot repair the full 361 torque by this route.

[proved] **Positive control.** Add a periodic coordinate $\theta$ with momentum P and inertia I. Choose
$$
H=\tfrac12(p^Tp+x^TKx)+P^2/(2I)+\tfrac14\sum_i[(e^{-\theta E}x)_i]^4.
$$
The transformation $(x,p,\theta)\mapsto(e^{sE}x,e^{sE}p,\theta+s)$ leaves H unchanged. Differentiating gives $\dot P=-\dot Q$, hence $P+Q$ is exactly conserved. The quartic seen by the modes rotates with the added coordinate. This is a new interaction. A freely ticking clock alone does not implement it.

[proved] [Full trajectories](../data/phase362/orbits.csv) start from the circular 361 initial data with $\theta=0,I=1$. The isolated and lapse models use $P^2/2+N H_{12}$, with N respectively 1 and $1+0.2\cos\theta$. The spring case uses an unwrapped real position with no on-site restoring term on the added site. It tests the zero-offset auxiliary variant of B. The last column tests a candidate sum even where no symmetry predicts it.

| Model | Initial P | Max change in Q | Max change in P + Q |
|---|---:|---:|---:|
| Isolated | 0 | $4.89\times10^{-5}$ | $4.89\times10^{-5}$ |
| Common lapse | 1 | $4.90\times10^{-5}$ | 1.574 |
| Springs, k = 0.05 | 0 | $4.90\times10^{-5}$ | $5.04\times10^{-4}$ |
| Rotating interaction | 0 | $4.89\times10^{-5}$ | $6.15\times10^{-12}$ |
| Rotating interaction | 1 | $1.75\times10^{-4}$ | $1.00\times10^{-11}$ |
| Rotating interaction | 4 | $3.77\times10^{-4}$ | $9.72\times10^{-12}$ |

## F. Stability, coherence and mass

[proved] E acts only in bands with squared frequency at least 7 and has unit norm there. Hence the quadratic site energy bounds $\sqrt7|Q|$ by Cauchy–Schwarz. For the rotating control at fixed $C=P+Q$,
$$
H\ge\sqrt7|Q|+(C-Q)^2/(2I).
$$
For $|C|\le I\sqrt7$ the minimum is attained with $x=p=0,P=C$. Thus an entire low-charge region prefers a bare rotor with no excited harmonics. Above threshold a small circular H excitation of the same sign lowers energy to first order in $|Q|$, since its quartic cost is $O(Q^2)$. The threshold moves with I and the assumed offset. Compact angle and coercive site energy ensure existence of a constrained minimum. No localized particle or spatial stability follows. In the zero-initial-momentum run P takes both signs, so even this conserving angle need not be a monotone clock. The finite positive-momentum runs give no universal phase-locking law or calibrated rest energy.

## G. Spin and source

[proved] In the disconnected gapped comparison the added oscillator is neutral under E. A neutral scalar excitation costs positive energy and cannot double the lowest same-charge level. Equal springs shift both H frequencies together and preserve the opposite signs of their circular creators. For an ordinary periodic scalar rotor the momentum eigenfunctions $e^{in\theta}$ have one state per integer n. With the assumed scalar spatial action a full spatial turn is still the identity, even for odd internal charge. The rotating interaction supplies no independent spinor action. No Phase 360 spin-half result follows.

[interpretation] Replacing the isolated probe Hamiltonian by $H-gA(t)(P+Q)$ in the rotating control leaves the unprobed model unchanged for any g, including zero. No electric flux law or photon normalization is determined. Neither the extra site nor the rotor predicts the fine-structure constant.

## H. Selection and replication

[interpretation] **Retain the integer information hidden by the binary projection and the exact torque-balance mechanism as separate results.** Removing the disconnected block leaves the original observables unchanged. Relabelling the rotor as any auxiliary angle preserves the positive control. A decisive next test is whether the original signed operations supply a dynamical phase that rotates the quartic interaction and responds to the invisible configuration in E. Fitting a lapse or retuning the sixth-order weights would leave this question open.

[interpretation] Run `python -B scripts/phase362.py` from the repository root. Exact tests use the archived integer rows. Modular calculations check the original 602 rate vectors at three disconnected settings. Orbit diagnostics sample 2,001 points over ten unperturbed periods with DOP853 at relative tolerances $10^{-9}$ and $10^{-12}$, absolute tolerances one hundred times smaller. The tighter runs have energy ranges below $5\times10^{-11}$. The normalized cancellation, invisible torque example and fixed-charge bound were follow-up tests.
