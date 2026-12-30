# Revised Phase 366 | What the interval clock resolves on actual octagon lifts

[Registration](phase366-plan.md) · [Calculation](../scripts/phase366.py) · [Modular review](../reviews/through365/modular-origin.md) · [Data](../data/phase366/)

**[interpretation] The interval clock distinguishes more than the four homology coordinates. Its delayed commutator measures exactly how many independent compact profiles were prepared. That count can be twelve or thirteen even though the same translation has a continuous frequency spectrum.** The count alone cannot identify particle species. The physical preparation remains undetermined.

## A. Recover the anchors

[numerical] Re-run [Phase 125](../scripts/phase125_generate.py) for the regular octagon with length cutoff 3.06 and search factor one. The 72 oriented elements all have half trace $1+\sqrt2$ within $10^{-10}$. For the disk map $(az+b)/(\bar b z+\bar a)$ solve the fixed point equation. The repeller and attractor are

$$
z_\mp=(i\,\mathrm{Im}\,a\mp\sqrt{(\mathrm{Re}\,a)^2-1})/\bar b .
$$

Check the derivative direction, both fixed points, inverse endpoints and the exact signed integer readings against [the archive](../data/phase125/Amax.npz), sorted as in 351b. The largest fixed point residual is $2.92\,10^{-14}$. Retaining one orientation gives [36 axes](../data/phase366/anchors.csv) with multiplicities $(6,6,2,1,2,6,1,2,6,2,1,1)$. Their 72 distinct endpoints have minimum circular separation 0.0437 radians. These counts apply to the finite search window. The full deck orbit is infinite.

## B. Prepare the lines

[definition] Put the cut at the centre of the first largest angular gap (ties within $10^{-9}$). In angles measured from the cut remove a fraction 0.5 or 0.8 of that gap symmetrically. Write h for the removed half width. On the remaining interval use

$$
y=\log\frac{\sin((\theta-h)/2)}{\sin((2\pi-h-\theta)/2)},\qquad S_s f(y)=f(y-s).
$$

This uses [351b](phase351b-results.md) rapidity with the usual factor of $2\pi$ absorbed. The two intervals are distinct observer choices. The reference is the interval vacuum, the lines are probes and no new state is inferred from the surface.

[definition] At each repeller put a positive jump and at its attractor a negative jump. Integrate from zero at the left. This subtracts the constant value at the cut for wrapping plateaux. Replace each jump by a derivative $b_\epsilon(x)=b(x/\epsilon)/\epsilon$ with $b$ proportional to $\exp[-1/(1-x^2)]$ inside $|x|<1$, zero outside and normalized to unit integral. Use a tenth of the minimum y separation as $\epsilon$. Choose first or last lift by increasing $|b_{\rm disk}|$ rounded to eight decimals with principal repeller angle breaking ties, or sum every retained lift for each reading. All are controls. The geometry fixes the endpoints of a specified lift and leaves these preparation choices open. [138](phase138-comparison.md) would recover the derivative given the full charged functional, which the catalogue does not contain.

## C. Can one observer reproduce the class pairing?

[numerical] Enumerate the Cartesian product of choices. For jump weights W at positions $y_a$, the simultaneous crossing is $C_{ij}=\frac12\sum_{ab}W_{ia}W_{jb}\operatorname{sgn}(y_b-y_a)$ by disjoint ramps and the zero row sums. After ordering the angles the calculation uses integer jumps and half integers. Both charts give the same order.

| Preparation | Mismatches among 66 pairs with $O=XJX^T$ | Rank of C |
|---|---:|---:|
| First | 9 | 12 |
| Last | 17 | 10 |
| Sum in window | 30 | 12 |
| Class pairing itself | 0 | 4 |

[numerical] [All 20,736 assignments](../data/phase366/assignments.csv) have only omissions, with no wrong signs or extra crossings. Every one of the 36 target edges is available individually. The best 48 preparations miss five edges each and give 24 distinct masks. The [best-set hit counts](../data/phase366/coverage.csv) on desired edges range from 24 to 48. Even averaging these optimizers and rescaling globally fails. This finite optimum is distinct from the unrestricted [351b impossibility proof](phase351b-results.md). The sum in the table counts arbitrary combinations of lifts, whereas [E7](phase105-entry7-class-crossing.md) counts relative crossing classes once.

## D. Recover spatial overlap from time

[proved] For real smooth compact profiles let $F_{ij}(s)=\int f_i(y-s) f'_j(y)\,dy$. Integrating over positive rapidity gives a primitive of $f_i$ inside the integral. Integration by parts gives

$$
\boxed{-\int_0^\infty F_{ij}(s)\,ds=\int f_i(y) f_j(y)\,dy=G_{ij}.}
$$

Compact support justifies interchange and kills the boundary term. Equivalently $F$ is the derivative of the lagged overlap. The full two-sided integral vanishes. The one-sided integral is symmetric and positive semidefinite after sign reversal. Its kernel is exactly the linear relations among the profiles. This test needs a calibrated rapidity for absolute values. A common constant change of units preserves rank.

[proved] For separated ramps the sharp step Gram loses exactly $\epsilon WW^T\int B(1-B)$ on smoothing, where $B$ is the cumulative unit bump. Indeed the linear correction integrates to zero by symmetry and the quadratic correction is local to each jump. Thus off-diagonal overlaps between disjoint endpoint sets are independent of this symmetric smoothing. Meanwhile $-F'(0)=WW^T\int b^2/\epsilon$. Halving the width doubles the initial cost at unchanged anchors and crossings.

[numerical] In the first interval with first lifts, $F_{01}(0)=1$ and $F_{01}(0.25)=0$. At 0.25 a pair with zero class crossing has become visible. The [lag samples](../data/phase366/delays.csv) omit unresolved ramp overlaps except at zero. The [integrated overlap](../data/phase366/integrals.csv) has $G_{01}=-0.00342458$ at both widths. The first diagonal cost changes from 18,200.90 to 36,401.79. Its magnitude depends on the arbitrary resolution.

[numerical] [Independent check](../data/phase366/checks.csv). Integrate each pair of jumps in delay by averaging the positive part of their separation over the two ramp distributions. Compare with spatial integration of step levels and the local smoothing correction. The largest absolute discrepancy over both intervals, three choices and two widths is below $1.2\,10^{-15}$.

## E. What becomes of zero?

[proved] Use the ordinary translation representation on the profile space $L^2(dy)$ and $\hat f(k)=\int e^{-iky} f(y)\,dy$. These are probe spectra, without a claim that the physical vacuum norm equals this norm. For each preparation,

$$
\hat f_i(k)=\hat b(\epsilon k)\frac{\sum_a W_{ia}e^{-iky_a}}{ik},
\quad A_i=\hat f_i(0)=-\sum_a W_{ia}y_a,\quad
\hat F_{ij}(k)=ik\,\overline{\hat f_i(k)}\hat f_j(k).
$$

The zero-frequency overlap density is $AA^T/(2\pi)$ in the inverse Fourier convention, of rank one when A is nonzero. The commutator spectrum vanishes at zero. A finite density there gives no discrete zero line. A translation eigenfunction would have constant modulus and hence must vanish in $L^2(\mathbb R)$. A global constant profile is invisible modulo constants. The [117 winding extension](phase117-ZM1-round1-construction.md) requires separate variables. Neither the binary zero of [362](phase362-results.md) nor a normalized sum of the twelve supplies such a variable.

## F. How many modes?

[proved] Each row has at least one transition region disjoint from all other rows. Differentiating a putative dependence there forces that row's coefficient to vanish. Consequently G has rank twelve in all three preparations, ruling out any factorization of these complete histories through four linear readings. This result is independent of the width while transitions remain separated. It does not impose rank twelve on every possible composite preparation.

[numerical] [Adding a thirteenth reading](../data/phase366/extra.csv) leaves rank twelve for the constant class or common direction. A second lift of label zero (the first sorted shortest row, distinct from binary zero) raises it to thirteen by the same support argument. It has exactly the same homology as the first lift. The common area changes from 0.38861 to 0.75015 between observers. [Frequency samples](../data/phase366/spectrum.csv) include the previous model bands, with nonzero power outside the signed carrier. Those rates were probes of the spectrum only.

[proved] At each frequency the overlap matrix is an outer product of rank at most one. Integrating over a continuum of changing directions gives the full rank above. No finite list of normalizable frequencies is selected. As a positive control, identifying $y$ with $y+L$ gives normalized eigenfunctions $e^{2\pi iny/L}/\sqrt L$ including a constant. This periodic identification introduces L and recurrence. Compact interval probes instead separate permanently under sufficiently large translation. No such identification follows from the closed base paths alone.

## G. Temporal warping and interactions

[proved] For active transport generated by $-v(y)\partial_y$ use travel coordinate $u=\int_0^y dx/v(x)$. For smooth strictly positive speed with both ends at infinite travel time, the same proof gives

$$
-\int_0^\infty F^v_{ij}(s)\,ds=\int f_i f_j\,dy/v,\qquad
-(F^v_{ij})'(0)=\int v f'_i f'_j\,dy .
$$

These weight plateau occupancy and transition gradients reciprocally. The rank survives. A passive change transforms the clock and profiles together and leaves the original measurements unchanged. For example $v=1+\alpha\tanh y$ gives $u=(y-\alpha\log(\cosh y+\alpha\sinh y))/(1-\alpha^2)$. At $\alpha=0,+0.6,-0.6$ the first pair of endpoints of label 0 in the first interval has [travel widths](../data/phase366/warps.csv) 0.11139, 0.10508, 0.11861. Direct quadrature agrees with the formula within $10^{-10}$. These active speeds are hypotheses. No change of the vacuum modular action is inferred.

[proved] In the linear current algebra $[\Phi(S_s f_i),\Phi(f_j)]=iF_{ij}(s)I$ in the chosen convention. Commuting this result with a third linear field gives zero, equivalently the Weyl group commutator is central. Delayed responses therefore do not establish nonlinear feedback, regardless of the imposed transport speed. Composite interactions and state-dependent backreaction require additional dynamics.

## H. Verdict

**[interpretation] Retain the interval clock and delayed overlap test. Reject the inference from twelve resolved profiles to twelve discrete frequencies in this realization.** The extra lift demonstrates how spatial information can survive homological cancellation. A new independent profile need not represent a new field. Neither a distinguished thirteenth oscillator nor a coupling constant has been derived.

[interpretation] The next physical discriminator is whether the original deck identifications force an observable return after transport. A candidate must specify how a transported local observable is compared with the initial one on a common algebra, preserve its pairings and explain any recurrence scale. Simply rolling the rapidity line into a circle assumes the effect. Compare with the non-returning vacuum control and the transported composition law in 351b before introducing another field potential.

Run `python -B scripts/phase366.py` from the repository root with NumPy and SciPy. Floating point geometry and quadrature support the examples. The integral identity, support arguments and spectral statements do not depend on numerical frequency resolution.
