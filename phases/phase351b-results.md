# Phase 351 follow-up | What survives geometric cancellation?

[Registration](phase351b-plan.md) · [Prior test](phase351-results.md) · [Reproduction script](../scripts/phase351b.py)

**[interpretation] The original pair construction cannot be used simultaneously, one lift per shortest class.** Full local readings can distinguish a cancelled triple. A regular change of speed preserves that distinction. On the very same vacuum interval there are also composite preparations giving either verdict. The physical choice of preparation remains open.

## A. Two distinct uses of the surface

[interpretation] In [E2](phase105-D12-cross-invariant.md) a lift gives two boundary anchors and a unit plateau. The pairing $\int f\,dg$ is nonzero exactly when the two pairs alternate. Smooth ramps give the same result when their transition regions are disjoint. [E6](phase105-entry6-joint-arena.md) distinguishes those lines from genuine winding implementers. [E7](phase105-entry7-class-crossing.md) instead sums over relative lifts. It permits different choices for different pairs. The following test asks whether that freedom is essential for the [shortest rows](../data/phase125/Amax.npz).

## B. A six-class obstruction

[proved] Ignore orientation and require the alternating-endpoint graph to equal $O\bmod 2$, where $O=XJX^T$ in [351 order](../data/phase351/basis.csv). Even the induced set **0, 1, 3, 8, 10, 11** has no such circular word. Fix the first endpoint at the start. Insert the two copies of each new label in every ordered pair of gaps, allowing a shared gap. A previous label crosses it iff exactly one copy lies between the insertions. Deleting the last pair reverses the construction, proving exhaustiveness. The [complete subset check](../data/phase351b/lifts.csv) finds four distinct rooted words for each five-element deletion and zero for all six. Distinct axes have distinct anchors under the E2 assumptions. No choice of signs repairs a failed alternation test.

[proved] Independent check for all twelve. Thicken the endpoint circle as a disc with twelve untwisted oriented bands joining paired endpoints. Its twelve core loops closed through the disc form a homology basis by retraction to a bouquet. Their binary intersection matrix has rank four by elimination. Capping the boundary kills precisely the boundary radical, so the genus is two. Euler characteristic $1-12=2-4-b$ gives nine boundary circuits. These circuits use 24 band sides altogether. A one-side circuit requires adjacent equal labels, an isolated vertex. A two-side circuit with distinct bands pairs both endpoints in adjacent pairs, giving identical crossings with every other label. A repeat of one band would require both ends to be their own cyclic successors in the boundary permutation (successor after pairing), impossible here. Every row has degree six and all binary rows are distinct. Adjacent crossing twins are also excluded directly by comparing rows away from their two labels, or because a two-side circuit pairs the adjacent ends in opposite orders, so the bands do not cross. Thus at least 27 sides would be needed.

[interpretation] This is an obstruction to a simultaneous lift assignment, independent of the metric or clock. It leaves the signed class sum intact. It does not exclude composite operators, multiple lifts or a larger algebra.

## C. Full local information on the folded carrier

[proved] Consider the original spatial carrier $T^1\Sigma$ of [157](phase157-harmonics.md). Each oriented closed geodesic defines a periodic orbit. Distinct primitive classes among the first three have disjoint orbits there by uniqueness of the geodesic initial-value problem. For an orientation-sensitive reading take the forward orbit measure minus its reverse. A smooth test supported near one forward orbit, away from the five others, separates the signed sum from zero. The same argument works under any smooth strictly positive reweighting of the orbit measures. Even on the base, a one-form supported near an isolated segment can detect the signed curve current. Closed one-forms alone cannot, by $-x_0+x_1+x_2=0$.

[proved] This test retains every angular harmonic. For a smooth test function its circle Fourier series converges uniformly by repeated angular differentiation on the compact bundle. If every angular component paired to zero, its full pairing would vanish, contradicting the local test. Some harmonic therefore detects the difference. This statement does not need a mode cutoff or conservation of each angular label under transport.

[interpretation] The orbit measure itself is stationary under geodesic transport when weighted by its own travel time. Distinguishability alone therefore cannot establish a modular cost. No identification of geodesic distance with modular time has been made.

## D. A genuine modular test with bounded lines

[proved] In the [138 interval convention](phase138-comparison.md) take smooth compact profiles in log coordinate y. Vacuum flow translates $S_s f(y)=f(y-s)$, using modular rapidity s and the sign for positive cost. A common factor $2\pi$ restores the usual parameter magnitude. Test $W(tf)$ against $W(ug)$ by the group commutator. Its scalar phase is $-tu\int S_s f\,dg$ by the Weyl law. Varying t and u around zero removes the phase ambiguity. Differentiating the real pairing gives
$$
B(f,g)=-\int f'g'\,dy,\qquad D(f)=\int |f'|^2dy.
$$
[proved] No density matrix or unbounded logarithm of the interval vacuum is needed. A nonzero compact profile has positive cost and cannot be fixed by all translations. In Fourier language the integrand in frequency is $k^2|\hat f(k)|^2$ with unitary normalisation. The only possible zero is the constant mode, absent for nonzero compact profiles.

[proved] For a transport generator $-v(y)\partial_y$ the corresponding cost is $\int v|f'|^2dy$. Its kernel is unchanged for smooth strictly positive v. A passive coordinate change transforms profiles, measure and generator together and preserves the result. Changing v while holding the profiles fixed is a separate dynamical control. It does not prove that an arbitrary active warp is the modular flow of the same vacuum. Zeros of v on whole transition regions, nonlocal mixing or a different algebra require a new test.

## E. What happens to the first three plateaux?

[proved] Put six disjoint ramps in cyclic order 012012, reversing the sign of the third plateau. Choose the cut in a gap and subtract constants so all profiles vanish near the cut. For plateau heights V after each jump and jump matrix R, the crossing matrix is $(V-R/2)R^T$ by integrating through each ramp. This equals the original first three by three block. The test vector $a=(-1,1,1)^T$ annihilates this block. Yet its profile derivative has six separate nonzero pieces. For equal ramps normalised to unit derivative cost, [the exact costs](../data/phase351b/ramps.csv) are

| Speed on the six ramps | Individual costs | Signed triple |
|---|---|---:|
| All one | 2, 2, 2 | 6 |
| 1 through 6, smoothly joined in gaps | 5, 7, 9 | 21 |

[proved] For any separated nontrivial ramps, cross derivative terms vanish and the triple cost equals the sum of the individual costs. No common strictly positive speed can make it zero. No sharp-step derivative is taken.

[interpretation] This is an interval preparation matching the triple's pairing. Its anchors have not been identified with three specified deck lifts. The sign of the result holds for any such separated realization. The plateau lines are probes in the vacuum interval, not identifications of the original charged states with inner displacements. Section B prevents extending this simple scheme to all twelve.

## F. Hold the state, algebra and flow fixed

[proved] Even a single interval allows opposed **composite** preparations. Construct disjoint smooth packets, each with a pair q,p satisfying $\int q\,dp=1$ and derivative Gram matrix $kI_2$. Start with $q=\phi',p=\phi$ for a nonzero real smooth compact bump. Their pairing is positive and their derivatives are orthogonal by integration by parts. Rescale their amplitudes to unit pairing and equal derivative norms, then dilate their common support to set any $k>0$. Translation puts finitely many packets on disjoint supports in the same log interval.

[proved] With coefficient matrices Q,T multiplying the q and p packets, crossings are $QT^T-TQ^T$ and cost matrix is $k(QQ^T+TT^T)$. Put $w=\sqrt{18}$ and $P=-O^2/18$. The following are explicitly chosen maps from rows to lines.

- [proved] Use twelve packets, $Q=\sqrt{w/2}P$, $T=-O/\sqrt{2w}$ and $k=w$. Substitution gives O and $G=-O^2$. The signed triple profile vanishes identically.
- [proved] Use one packet per crossing $i<j$, with q on i and $O_{ij}p$ on j, $k=1$. This gives the same O and $G=6I$. The triple costs 18.

[proved] Combining the two disjoint families with amplitudes $\sqrt{1-u},\sqrt u$ keeps all twelve costs at six and preserves signed response covariance because $G=-(1-u)O^2+6uI$. The [interval checks](../data/phase351b/interval.csv) give triple cost $18u$. This extends the [oscillator controls](phase351-results.md) to actual smooth lines in one common interval with its vacuum modular flow. It does not implement a symmetry of the entire net or identify charge-carrying defect profiles.

## G. Which physical rule would suffice?

[proved] A single additive assignment of oriented loops to Weyl symbols, invariant under based homotopy and obeying $f_{\gamma\eta}=f_\gamma+f_\eta$ modulo constants, kills every commutator by cancellation. It therefore factors through the abelianisation, equivalently first integral homology. Central scalar phases in multiplying the lines do not change this argument. For such an assignment the triple is stationary under **every** flow fixing scalars. Conversely, for compact interval symbols and the translation cost, vanishing on all eight null directions implies linear factorisation through X by the kernel criterion.

[interpretation] [106](phase106-synthesis-dictionary.md) supplies same-axis addition and the class pairing. Neither imposes this operator composition law across different axes. The transported cocycle in [104](phase104-JOIN4a-prime-derivation.md) adds a transformed second profile. Dropping that transport would assume precisely the extra identification at issue. A measurement retaining only periods is one sufficient restriction. It discards the local test of C.

[proved] A concrete check uses the composition law $(f,L)(g,M)=(f+S_Lg,L+M)$ modulo scalar phases on one translation line. Reversing the order leaves a difference $(1-S_M)f-(1-S_L)g$. For equal nonzero steps this vanishes for compact profiles exactly when $f=g$, since a compact periodic difference is zero. At unit step take a unit-cost bump of width below one and its translate by two. The four shifted pieces are disjoint, giving cost four. Identical bumps give zero. This uses commuting translations only. Distinct deck axes need their own transport law before applying the test.

## H. Verdict

[interpretation] **Reject automatic informational equivalence for full local readings. Reject the single-lift implementation. Leave physical modular descent unresolved.** A positive time change cannot erase separated local structure in the interval transport model. Even with the interval vacuum fixed, the class-to-operator assignment changes the answer. The next physical question is whether actual composition of differently based defects removes the transported term modulo central phases, or leaves a locally measurable commutator loop. The necessary evidence is an operational rule for preparing that loop and transporting it to a common observer. No weak dynamics, colour action or coupling follows from these controls.

[interpretation] Run `python -B scripts/phase351b.py` from the repository root. Enumeration, packet contractions and ramp weights are exact. No time steps, floating spectra or harmonic truncations enter the tests.
