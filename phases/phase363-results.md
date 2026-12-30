# Phase 363 | Can integer crossings supply the rotating interaction?

[Registration](phase363-plan.md) · [Calculation](../scripts/phase363.py) · [Previous result](phase362-results.md)

**[interpretation] The even path catalogue can resolve all twelve amplitudes under a specified measurement. The compact clock fails to generate the required interaction.** The first full magnitude readout has a natural infinitesimal motion confined to the eigenvalue-eight band. It recovers the singlet action of Phase 352 up to scale and sign. Six symmetries preserve the aligned seed, the integer catalogue and the clock while reversing the required circulation. A signed phase or another orientation-sensitive operation would add physical input.

## A. What would count as success?

[proved] Keep the aligned [361](phase361-results.md) rotation E, $Q=p^TEx$, $K=I+L$ and the [362](phase362-results.md) auxiliary angle and momentum $(\theta,P)$. Since $[E,K]=0$, with kinetic term $P^2/(2I_0)$,
$$
\frac{d}{dt}(P+Q)=-\partial_\theta V-\nabla_x V\cdot Ex.
$$
Along $(\theta+s,e^{sE}x)$ conservation requires V constant. Consequently the initial condition $V(0,x)=\sum_i x_i^4/4$ fixes the interaction **uniquely** within this potential class:
$$
V(\theta,x)=\tfrac14\sum_i[(e^{-\theta E}x)_i]^4 .
$$
[proved] Using $E^3=-E$, expand the matrix into constant and first angular harmonics and multiply four entries at a time. The [exact coefficients](../data/phase363/harmonics.csv) have nonzero support at 0 and both signs of 1, 2 and 3. The fourth harmonic cancels. These are angular frequencies of a required interaction, not seven independent fields.

[interpretation] [350](phase350-results.md) derives a response conditional on a specific crossing operation. [351](phase351-results.md) explains why simultaneous probes in a common state are additional structure. Here we retain the path index before taking any sum. We test what linear combinations of independently varying site amplitudes could be measured if those probes were accessible. No new physical preparation is inferred from rank.

## B. Retain the integer crossings

[proved] Order the twelve shortest [125](../data/phase125/Amax.npz) rows X by binary label. Write W for the 698 even rows divided by two and $C=WJX^T$. Entries of C are $0,\pm1,\pm2$. Without dividing by two all crossings are even. For an entrywise function f the proposed path reading is $f[C]x$. The input x has twelve real scalar entries. Powers below are entrywise, never matrix powers.

| Reading | Rank on the archive | Independent of row and column orientation |
|---|---:|---|
| Signed crossing | 4 | No |
| Square | 10 | Yes |
| Cube | 12 | No |
| Fourth power | 12 | Yes |
| Absolute value | 12 | Yes |
| Indicator of magnitude two | 12 | Yes |

[proved] The [shell tests](../data/phase363/ranks.csv) include all 50 exact zero rows. The square kernel is exactly the H plane, since both [352 basis](../data/phase352/basis.csv) vectors are annihilated and the nullity is two. The 362 witness $(-2,1,1,1,0,0,-1,0,0,0,1,0)$ is invisible to C and has torque $-\sqrt3$. A stronger counterexample for the squared reading is $x=\mathbf1+h_1+2h_2$ with the archived unnormalized H1 and H2. It reads exactly like $\mathbf1$ but has torque $64\sqrt3$ instead of zero. Hence no function of the squared readings alone recovers the torque on all states.

## C. A minimal reconstruction

[proved] Blocks **37, 52, 60 and 83** are exactly the individual groups with full rank in both the absolute and fourth-power tests. These are the same four normalized sixth-order cancellations found in 362. They are repeated patterns in one archive. Block 37 is the first such group. No earlier combination of the orientation-independent magnitudes resolves H because earlier nonzero entries have magnitude one only.

[proved] Within each of the four blocks put $M_{ai}=1$ if $|C_{ai}|=2$, zero otherwise. Every row picks exactly one site and every site occurs $m$ times, with $m=2,2,4,4$ respectively. Thus $M^TM=mI$ and $x=M^T(Mx)/m$. Selecting one [representative](../data/phase363/matching.csv) per site gives a permutation matrix. Twelve scalar linear outputs are necessary and sufficient on an unrestricted twelve-dimensional input. A single binary mask per crossing suffices to define those outputs. A single summed amplitude would lose the site labels.

[interpretation] This restores access to the invisible configuration without adding an independent coordinate. It uses a nonlinear function of individual crossings before aggregation. Applying a function after compression to four coordinates cannot do this.

## D. Advance the compact clock

[proved] For the [357](phase357-results.md) generator $U=X^TXJ$, $U^2=-18I$. Rotate the lifted columns by $e^{tU/\sqrt{18}}$ at fixed shortest frame. Then
$$
C(t)=C\cos t+B\sin t/\sqrt{18},\qquad B=WU^TJX^T.
$$
Simultaneously rotating both sets leaves all symplectic crossings fixed. The one-sided advance is a continuous control on real vectors. Generic rotated vectors are no longer integer catalogue rows.

[proved] To have $\dot A=A G$ for one site generator G, appending the derivative columns to A must preserve rank. For entrywise powers one through four the [rank pairs](../data/phase363/motion.csv) are $(4,4),(10,10),(12,20),(12,23)$. Both full-rank powers fail this necessary test, even allowing a general linear G and nonzero clock rescaling.

[proved] **Additional all-angle test.** The full fourth-power array nevertheless has rank twelve at every real t. For $\cos t\ne0$, remove the common scalar and set $s=\tan t/\sqrt{18}$. Two [twelve-row minors](../data/phase363/minors.csv) of $(C+sB)^{\circ4}$ have greatest common divisor proportional to
$$
(18s^2+1)^8(36s^2+1)(23328s^6-1944s^4+324s^2+1).
$$
It has zero real roots by exact polynomial root counting. Each determinant has degree at most 48, recovered from 49 exact integer evaluations and checked at another point. At $\cos t=0$ the fourth power of B has rank twelve directly. A time-dependent left inverse therefore exists given the phase. This result makes no claim about noise sensitivity or the physical availability of that inverse.

## E. Does a calibrated interaction balance the torque?

[proved] For block 37 choose the lowest-degree even polynomial interpolating the mask, $f(a)=(a^4-a^2)/12$. Decode $R(t)=M^Tf[C(t)]/m$ using the initial matching. Thus $R(0)=I$. In all four matched groups $F=\sqrt{18}\,\dot R(0)$ is the same integer matrix. It obeys
$$
F^T=-F,\qquad F^2=-8P_8,\qquad F P_8=F.
$$
Here $P_l$ is the graph projector for eigenvalue l. E has rank four and rotates H and its aligned partner. F has rank six, acts entirely in the eigenvalue-eight band and $[E,F]$ has rank four. No change of speed or direction identifies them.

[proved] **Historical identification.** Writing $D(v)=X^T\mathrm{diag}(v)XJ$, direct substitution on all twelve coordinate vectors yields
$$
[U,D(v)]=-3D(Fv).
$$
Thus the induced infinitesimal rotation on the six is precisely the [352 singlet action](phase352-results.md) with a different scale and orientation. It adds no new commuting generator.

[proved] The finite decoded map is not an orthogonal flow. With $u=\cos^2t$, its H restriction is $u(3u-2)I_H$. It vanishes at $u=0,2/3$. For reproducibility, the [scalar projector coefficients](../data/phase363/bands.csv) give the terms $\sum_l a_l(u)P_l$. The remaining terms are $u(1-u)Z+\sqrt2\cos t\sin t(3-2u)F/6$, where Z is four times the even-part residual at $u=1/2$, $Z^2=P_8$ and $ZF=-FZ$. At a quarter turn even the raw block-37 fourth-power array has rank ten. The full archive in D avoids this loss.

[proved] For $V=\sum_i(R(t)x)_i^4/4$ the required initial residual is $(x^3)^T(\dot R+E)x$. The [exact tests](../data/phase363/defect.csv) give $\sqrt3$ for the 362 witness and $-64\sqrt3$ for the squared-reading counterexample under either clock direction. The latter is unchanged at any speed because F kills both C-band and H-band inputs. Using $\dot R=-E$ passes as constructed. In fact for any smooth even scalar interpolant with the same mask values, the initial derivative is proportional to F. At magnitude two the crossing derivative vanishes, at zero the interpolant derivative vanishes, and at magnitude one only a single slope is free. Adding $a^2(a^2-1)(a^2-4)/36$ to f even makes that slope zero. The static data do not determine the velocity.

## F. Why an unmarked clock cannot choose the orientation

[proved] Of the [357 actions](../data/phase357/parity.csv), twelve preserve the aligned first seed exactly. Each is symplectic, commutes with U and preserves the lifted multiset up to row signs within each length group. All twelve preserve F. [Six preserve E and six reverse it](../data/phase363/symmetry.csv), exactly according to the event sign. For any one reversing permutation g, an unmarked scalar-clock prescription using these invariant inputs must satisfy $V(t,gx)=V(t,x)$. But the required interaction satisfies $V(t,gx)=V(-t,x)$. Its nonzero first derivative in E contradicts simultaneous invariance.

[interpretation] This rules out a wider class than the polynomial example, including arbitrary equivariant processing with the same scalar clock. A phase that reverses under g would remove the contradiction. A selected sign of the [355 event line](phase355-results.md) would also distinguish the reversing operations. Neither choice follows from simply advancing U. This is a relative orientation requirement and does not by itself construct the interaction.

## G. Is there a dynamical phase?

[proved] Stacking X and W into a column-four matrix A leaves rank four. Since X spans, $AJA^T$ has rank four as well. In the closed linear realization the added readings are functions of the same four coordinates. No independent conjugate pair is obtained by this extension. In a larger algebra the kernel might couple to new variables, as in 351. Even perfect reconstruction of x in D uses the twelve-mode field model as input.

[interpretation] Given the phase one can left-invert the moving readings and explicitly apply $e^{-\theta E}$ to x. That procedure supplies the very interaction under test. Neither a momentum responding to the torque nor a calibrated external electric current follows. There is no new prediction for mass, spin multiplicity or the fine-structure constant.

## H. Decision and replication

**[interpretation] Retain full site observability in the proposed magnitude experiment. Reject a derivation of the 362 rotating potential from the unmarked compact clock.** The sharper missing ingredient is a dynamical phase with the event orientation character. A focused next test would ask whether an existing pair of observables with that transformation law has a nonzero canonical bracket and the required torque response on the same state. Additional static ranks cannot settle this.

[interpretation] Run `python -B scripts/phase363.py` from the repository root. Tests use integer, rational and radical arithmetic on archived rows. The all-angle minors, finite band decomposition, interpolation freedom and exact identification with 352 were follow-ups to the registered tests. No continuous trajectory or measurement has been inferred from the original geodesic list alone.
