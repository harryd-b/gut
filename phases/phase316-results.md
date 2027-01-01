# Phase 316 | Does a joint modular state supply polarity?

[Plan](phase316-plan.md) · [Code](../scripts/phase316.py) · [Tables](../data/phase316/) · [Phase 315](phase315-results.md)

**[interpretation] A shared unresolved orientation gives a signed modular gap for fixed directional probes.** Sampling the opposite side of one core reverses the same gap. The original dressing gives no such register interaction. The new comparison is conditional on a joint preparation, with no spatial force law or prediction of alpha.

## A. Start from the existing joint state

[proved] In [308](phase308-results.md) diagonalise the commuting register labels $X_i$. Their density is a product, scalar on each joint eigenspace. The dressing D acts within each sector as an environment unitary. Each conditional environment state still has trace one, so tracing all oscillators leaves exactly the original product. Tracing all other sites preserves this result. Thus $-\log\rho_{AB}=K_A\otimes I+I\otimes K_B$ for the reduced registers. This says nothing about eliminating modes from the full generator by simply tracing K.

[interpretation] A [finite environment check](../data/phase316/reduction.csv) replaces the oscillators with two correlated two-level systems as a check of that identity. At dressing strength one the full density changes by 0.214 in Frobenius norm and the register reduction changes by less than $10^{-16}$. The proof above does not require this truncation.

## B. What do the marginals permit?

[proved] Work on one active four-dimensional [307](phase307-results.md) block. Identical independent spectator copies add scalar logarithms. Write $G_i=\Gamma_i$ for the three angular matrices. Fix $r_e=(I+e qG_3)/4$, winding sign $e=\pm1$. Conditional on a common fair sign h, take the product of $(I+e(qG_3+hdG_1))/4$ at each core, then average h. For $q^2+d^2<1$ these are faithful, with original marginals and extra term $e_Ae_Bd^2G_1\otimes G_1/16$. The shared noise and its alignment are choices, not consequences of the action.

[interpretation] At $q=0.5$ the [fixed marginal control](../data/phase316/fixed.csv) gives like-sign modular coefficients 0, −0.048682 and −0.197401 for $d=0,0.2,0.4$. Thus even the original local states do not determine the interaction.

## C. A joint preparation from orientation averaging

[conjecture] Suppose the two compact windings share an unresolved proper target rotation R. At each labelled direction n encode $X=c\Gamma_0+e\sqrt{1-c^2}\,G\cdot Rn$ with $c=\cos F$, and take a conditional product of $(I+qX)/4$. This explicitly changes the local state to $\bar r=(I+qc\Gamma_0)/4$. Independent unresolved rotations give these same new marginals.

[proved] The rotation average of a vector is zero. Its cross moment with another rotated vector is isotropic with trace $n_A\cdot n_B$. The 24 proper cube rotations suffice by axis sign changes and permutations. Hence

$$\rho_{AB}=\bar r_A\otimes\bar r_B+tT/16,\qquad
T=\sum_{i=1}^3G_i\otimes G_i,\quad
t=\frac{q^2}{3}e_Ae_B\sin F_A\sin F_B\,n_A\cdot n_B.$$

Here $F\in[0,\pi]$. The state is separable by construction. Independent rotations set $t=0$. Define $L=-\log\rho_{AB}-K_A\otimes I-I\otimes K_B$. Project out remaining local terms by subtracting both partial traces tensored with identity divided by four and adding $\mathrm{tr}(L)I/16$. The tables give this interaction's root mean square, its projection onto T (or the specified noise direction), and mutual information $-\mathrm{tr}(\rho_{AB}L)$ in nats.

## D. Signed gaps and the Phase 315 cancellation

[proved] On the shell $F_A=F_B=\pi/2$, $L=-\log(I+tT)$. The three summands in T are commuting involutions. Each nonempty product is traceless by the Clifford representation, so all eight sign tuples have multiplicity two. T has levels $\pm3,\pm1$ with multiplicities 2 and 6 per sign respectively. Summing over levels gives

$$\frac{\mathrm{tr}(TL)}{\mathrm{tr}(T^2)}=-\frac{\operatorname{atanh}(3t)+\operatorname{atanh}(t)}4,\qquad
K_{+j}-K_{-j}=-2\operatorname{atanh}(jt),\quad j=1,3.$$

[interpretation] For aligned samples, $q=0.5$ and $e_Ae_B=+1$, the coefficient is −0.084735. Under $\exp(-isK)$ at illustrative $s=0.5$ the [relative phases](../data/phase316/phases.csv) are +0.083527 and +0.255413 radians. Either reversal negates them at fixed channel. These are dynamical comparisons between specified T levels. All the equatorial states commute, so one constant T basis works around a direction loop, including through degeneracy. No geometric phase is forced by this family.

[proved] Conjugation by $\Gamma_0$ on either site flips T and leaves both averaged marginals invariant even away from the equatorial shell. The entire modular spectrum is unchanged. Transporting the probe by the same conjugation restores its original coefficient. For a path of such states, a constant conjugation also conjugates any covariantly constructed closed transport, preserving its eigenvalues. [Sign checks](../data/phase316/signs.csv) include three contrasts and two shell choices. Degree reversal is not identified with the [311](phase311-results.md) defect mirror.

## E. Can we separate degree from direction?

[proved] The two-sample state is unchanged by simultaneously reversing one degree and its sample direction. No measurement of this state alone can distinguish those operations. For an independent check take three labelled orthogonal samples per core on the equatorial shell. Contract the three G vectors with the antisymmetric tensor. Its conditional expectation is the determinant of their means, $e q^3\det R=e q^3$. This witnesses orientation for the specified hedgehog and ordered samples. It is not a degree formula for arbitrary textures.

[proved] More generally, for a conditional product of two whole cores with only a shared rotation, every separately rotation-invariant local observable has constant conditional mean. Its connected correlation with any observable on the other core is therefore zero by averaging the product of the means. This excludes a connected correlation of the two degree witnesses in this preparation. It does not exclude joint observables comparing directions. The [four sign tests](../data/phase316/degree.csv) give individual means $\pm1/8$, pair means $\pm1/64$ and zero connected part.

## F. Does the modular flow spread an operator?

[interpretation] Use $A=\Gamma_0\otimes I$, $B=I\otimes\Gamma_0$. At the reference point the [commutator norm](../data/phase316/flow.csv) $\|[e^{isK}Ae^{-isK},B]\|_F/4$ reaches 0.291052 at $s=0.5$. Averaging the separate conditional evolutions gives less than $10^{-15}$ there. Each conditional generator is local, so that latter commutator vanishes exactly. Taking the logarithm after mixing creates a different modular flow. A physical implementation of that flow is an additional premise.

## G. Spatial controls

[interpretation] The [sampling controls](../data/phase316/sampling.csv) move the centres from 3 to 48 initial radii. Translation does not enter the preparation, so the coefficient stays constant by construction. At 90 degrees it vanishes and at 180 degrees it reverses. Sharing the rotation in half the preparations reduces the aligned coefficient to −0.041837. With independent rotations it is zero. These controls expose the missing spatial law. Two registers contain no exterior propagation region, signal arrival time or transverse mode calculation.

## H. Normalisation and decision

[interpretation] No signed static force or light-crossing phase is defined. The conditional gaps depend on contrast, angular sampling, orientation sharing and the observed channel. Assigning an inverse-distance covariance would supply the missing spatial dependence. The next discriminating calculation would derive correlations between independently rotation-invariant core observables from a spatial joint state and check their retarded response before calibrating a phase. A shared rigid orientation alone cannot produce that connected equal-time signal.

Run `python -B scripts/phase316.py` from the repository root to regenerate all seven tables and execute the assertions.
