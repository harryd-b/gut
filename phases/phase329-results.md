# Phase 329 | One coherent profile, different electric flux

[Plan](phase329-plan.md) · [Calculation](../scripts/phase329.py) · [Tables](../data/phase329/) · [Prior two-map model](phase328-results.md)

**[interpretation] Identical local couplings can support a charged common pattern and a neutral balanced pattern.** In the neutral case the long-range contributions cancel. Whether the components keep that configuration depends on how they interact. Ordinary difference locking gives a saddle even when every tested radial variation costs energy.

![Neutral to charged mass ratios and the sign of the relative rotation curvature](../data/phase329/families.png)

## A. One field on the internal graph

[interpretation] Use the connected twelve-site graph from [235](../scripts/phase235_core.py) with adjacency A and Laplacian $L=6I-A$. The field $U(x,i)=(u_i,\mathbf v_i)$ takes values in the unit three-sphere at each site with the same vacuum. Its kinetic energy is the site average in [282 units](phase282-results.md). A coherent configuration has one radial profile,

$$
U_i=(\cos F,\sin F\,O_i\hat x),\qquad F(0)=\pi,\quad F(\infty)=0,\quad O_i\in O(3).
$$

The main test uses $O_i=\sigma_i I$ with $\sigma_i=\pm1$. This is one common spatial profile in a field with twelve internal components. Finite locking permits the components to separate. We have not derived these degrees of freedom from the spacetime metric.

For ordinary locking add $\tau\sum_{\langle ij\rangle}|U_i-U_j|^2/12$ inside the same gradient energy bracket, each edge counted once. The control replaces the squared difference by $(u_i-u_j)^2+|\mathbf v_i\times\mathbf v_j|^2$. This second law favours a common axis while permitting either direction. It changes the vacuum spectrum and was selected as a diagnostic after identifying the instability.

## B. Admissible single harmonics

[proved] For the vector components to occupy one eigenspace each matrix entry must obey $LO=\lambda O$. For signs this means that every site has exactly $\lambda/2$ opposite neighbours. [Enumerating](../data/phase329/signs.csv) all 2,048 sign assignments with the first sign positive gives one common pattern and ten balanced patterns at eigenvalue eight. Global reversal restores their partners. The count keeps labelled sites and does not divide by graph automorphisms.

For arbitrary orthogonal frames the eigenvalues four and six are impossible for a single harmonic. The exact spectral projector at four has rows 0, 3, 4 summing to zero, and at six rows 0, 1, 2 sum to zero (zero-based indexing). Each would require three orthogonal matrices to sum to zero. On multiplying by the transpose of the first we would have $I+B=-C$, implying $B+B^T=-I$. Every real orthogonal matrix of odd size has a real eigenvalue $\pm1$, a contradiction. Eigenvalue zero requires identical frames. At eight the exact condition is $\sum_{j\sim i} O_j=-2O_i$.

[interpretation] For an explicit subset, assign each diagonal entry an independent sign eigenvector, fixing the first frame to identity. Of 1,331 [ordered triples](../data/phase329/frames.csv), 1,001 occupy one eigenspace. These are labelled frame choices, not a count of physical species. No exhaustive parametrisation of non-diagonal frames or multi-harmonic maps is claimed.

## C. Currents and conserved labels

[proved] Each component has the normalised degree current of [324](phase324-results.md) with conserved integral $B_i=\det O_i$ on this ansatz. These integers cannot change along smooth histories with the fixed boundary. Define $e=(1,\ldots,1)/\sqrt{12}$ and $P=I-ee^T$. Give the canonical vector multiplet the mass-squared matrix P and identical vertices $gJ_i/\sqrt{12}$. There is one massless common vector and eleven unit-mass relative vectors. This projector is the complement of the graph zero mode. The choice of equal massive poles is an assumption. With $g=1$ the massless flux and the squared relative source strength are

$$
m=\frac1{12}\sum_i B_i,\qquad \frac{\|PB\|^2}{12}=1-m^2 .
$$

No component is labelled electrically neutral in advance. The uniform pattern gives unit flux. Six positive and six negative windings give zero flux while still sourcing massive fields. This is a cancellation mechanism conditional on the specified vector dynamics.

## D. Why one-third flux does not yet give a particle

[proved] In the diagonal single-harmonic enumeration the total signed degrees are −4, 0, 4 and 12 with multiplicities 108, 664, 216 and 13. Reversing all degrees reverses the flux. A common radial variation sees the projected share $s=m^2$. Independent variations of site i see a vector force proportional to

$$
q'(F)[q(F)+(1-mB_i)h]/r^2 ,
$$

where q is the enclosed unit degree and h the screened-flux correction of 282. The coefficient left after subtracting the common radial equation is $m^2-mB_i$. Its root mean square is $|m|\sqrt{1-m^2}$. The one-third patterns therefore fail the equal-profile equations whenever $q'h$ is nonzero. The [projected solve](../data/phase329/projection.csv) finds a peak root mean square residual of 0.06942 at gravity 0.10 and unit locking mass squared. The zero and unit patterns pass this particular condition. A fractional total is a possible source label. A stationary fractional solution would require a new calculation with unequal profiles.

## E. Self-consistent temporal warping

[proved] For the sign eigenvectors ordinary locking contributes $\mu^2\sin^2F$ with $\mu^2=\tau\lambda$. Axis locking vanishes for the aligned and antipodal backgrounds. For $m=0,\pm1$ the shared equations are consistent site by site. In the [Einstein solver](../scripts/phase282gravity.py) this adds $\mu^2r^2\sin^2F$ to the radial energy bracket and $\mu^2r^2\sin F\cos F$ to the profile force. The outer log derivative uses the decaying flat dipole limit $rF'/F=-2-(\mu r)^2/(1+\mu r)$. The massive scalar tail is negligible at the tested cutoffs.

[interpretation] We solve for the lapse, radial metric, map and vector field together, with the time coordinate normalised at infinity. The [core table](../data/phase329/cores.csv) includes both gravity strengths, outer radii 40 and 80 and the [294](phase294-results.md) first-order common rotation with vector feedback. The central clock is the local proper rate per unit asymptotic time. For gravity 0.10 the fine results are

| Pattern and locking | Mass | Half-degree radius | Central clock | Inertia |
|---|---:|---:|---:|---:|
| Common, either law | 0.17118 | 0.38662 | 0.70838 | 0.01543 |
| Balanced, axis | 0.13553 | 0.35876 | 0.62106 | 0.01259 |
| Balanced, difference, τ=1/32 | 0.13632 | 0.35425 | 0.61410 | 0.01146 |
| Balanced, difference, τ=1/8 | 0.13818 | 0.34485 | 0.59907 | 0.01026 |

The common rotation leaves the locking energy unchanged. These inertias are zero-rate slopes. The solutions do not impose finite quantum spin. Mass and clock results agree within relative tolerance 0.0002 across domains. The axis-neutral branch reproduces the earlier pure massive-vector control.

## F. Full rotation and half-integer spin

[proved] Apply the [319](phase319-results.md) winding rotation rule to the product of twelve map spaces. With identical odd signs on every factor the full turn gives $(-1)^{\sum B_i}=+1$ for every sign pattern here. The trivial choice also gives +1. A hard restriction to a single map with fixed frames permits its own odd sign for unit degree, but that sign does not come from restricting the identical factor signs. A different choice of quantisation or additional constraints would require justification. Neither collective rotation inertia nor a charge sign supplies a fermion exchange law.

## G. Stability beyond the shared radius

[interpretation] The [radial check](../scripts/phase284stability.py) includes the constrained metric response for the common profile, adding $\mu^2r^2\cos(2F)$ to the Hessian potential. For zero-mean radial perturbations in each component's own frame the linear metric source cancels. A conservative quadratic comparison allows every perturbed flux to screen as a massive vector, enlarging the variation space. The base force retains the actual background share. For ordinary locking the extra matrix in the radial potential is

$$
\tau r^2 [\sin^2F\,L+\cos^2F\,D L D-\lambda\sin^2F\,I],\qquad D=\mathrm{diag}(\sigma).
$$

Dropping both positive matrices leaves the lower comparison used in the code. For axis locking the background minimises every edge, so its contribution may be dropped. The common and comparison estimates remain positive at 1,000 and 2,400 radial cells. These are finite-grid radial tests.

**[proved] Ordinary difference locking destabilises the balanced sign solutions.** Rotate the negative sites rigidly by angle θ relative to the positives. The degree currents, vector fields and individual gradient energies are unchanged. Each of the 24 opposing edges lowers its squared separation on angular averaging by $4(1-\cos\theta)\sin^2 F/3$. The metric has zero first-order source along this variation. The constrained mass curvature uses the static lapse weight. Write $I_p=\int A r^2 \sin^p F\,dr/(8\pi)$ in the metric $ds^2=-A^2Ndt^2+dr^2/N+r^2d\Omega^2$. The curvature is $-\mu^2 I_2/3$. More generally the signed edge Hessian per rotation axis is proportional to $DLD-8I$, giving six negative directions per axis. Even for a non-diagonal eigenvalue-eight frame, rotating a single site lowers the ordinary locking cost because its six neighbours sum to minus twice its own frame.

For the axis control the same relative turn costs positive curvature $8\tau I_4/3$. Relative rigid rotations have a positive graph Laplacian form apart from the common rotation. The [independent angular quadrature](../data/phase329/families.csv) checks both formulas by finite differences at 0.001 radians. At gravity 0.10 the neutral-to-charged mass ratios are 0.792 for axis locking and 0.796 and 0.807 for the two difference saddles. At gravity 0.05 the axis ratio becomes 0.815. No universal mass ratio follows. Relative translations, general nonspherical perturbations and nonlinear stability remain open.

## H. Electromagnetic normalisation

[proved] For a canonical common vector the unit-pattern coefficient is $g^2/(4\pi)$, or $g^2/(4\pi Z)$ with kinetic coefficient Z. On the common branch the relative fields and both locking terms vanish. Changing positive g scales radius and mass by g at fixed gravitational strength, by substitution of $r/g$ in the massless core equations. The dimensionless clock profile in rescaled coordinates is unchanged. The [dilation controls](../data/phase329/couplings.csv) vary g without altering the internal patterns. Nothing here selects the observed fine-structure constant.

[interpretation] The model explains cancellation from a shared source law, conditional on a common massless vector. It leaves the locking law, the absolute charge unit and the rotation sign unresolved. In particular the product space admits individual degree sectors outside the coherent family.

[conjecture] Next allow relative displacements of the positive and negative windings. A neutral object that survives orientation tests may still split. Compute the constrained interaction energy as the two centres separate, keeping the same microscopic law and tracking the induced electric multipoles.

Run **python -B scripts/phase329.py** from the repository root with NumPy, SciPy, Matplotlib and the archived Phase 328 cores.
