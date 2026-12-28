# Phase 283 | Which harmonics can carry a unit winding?

[Registered tests](phase283-plan.md) · [Phase 282](phase282-results.md) · [Data](../data/phase283/)

**Decision.** The original geometry does not yet predict an electromagnetic coupling. The normalised degree current gives a calculable three-wave continuum. It does not by itself supply the exchange kernel of a photon. In a conditional compact field theory the missing weight is computable from an integer map and two kinetic metrics. The strongest additional control is to require that the selected harmonics contain the source and remain closed under its dynamics. This fixes a minimal response space for a given linear system.

The first two sections complete the available [219 protocol](phase219-plan.md) independently of the unarchived work discussed in [235](phase235-gap.md). Sections C–F test supplementary field structures. The final fixed-lattice examples are exploratory. All results are unrefereed. No observed constants enter.

## A. Start with the actual geometric current

[161](phase161-equations.md) uses the pullback of the unit-volume form on the internal three-sphere. Its integral is the degree. Removing the supplied Maxwell and massive vectors preserves this current but removes the balance that supported the charged core. We make no claim that the test cores remain bound.

The rerun of [219 tree code](../scripts/phase219_tree.py) reproduces opposite degrees ±0.99999932, with zero measured difference in the metric source at the sampled points. The neutral sigma contact amplitude for four canonical waves is the sum of Mandelstam invariants times the corresponding equal-flavour pairings divided by the stiffness squared. The tensor kernel for distinguishable species scales as −su/t in the script conventions. A tensor exchange can be long range without reading winding sign. [Tree checks](../data/phase283/tree.csv).

With one wave of each tangent species the leading winding matrix element, up to orientation and phase, is

$$
J^\mu(p_1,p_2,p_3)=\frac{\epsilon^{\mu\nu\rho\sigma}p_{1\nu}p_{2\rho}p_{3\sigma}}{2\pi^2 f^3}.
$$

The prefactor comes from the volume of the unit sphere S³ and one inverse stiffness per canonical field. The sum momentum contracts to zero by antisymmetry. Three future null momenta with null sum must be collinear, so J vanishes there. With one momentum crossed, the same polynomial gives transverse magnitude $2E^3\sin\theta/(2\pi^2 f^3)$ in the tested scattering geometry. This is a source vertex. It does not create an independent propagator.

**A correction to the Phase 282 target.** A strictly Lorentz-covariant observable four-vector and a potential defined up to gauge transformations obey different transformation rules. In a Lorentz-invariant vacuum take $k=(1,0,0,1)$ and ordinary massless helicity states. The null rotations fixing k act trivially on these states. Their common invariant subspace in the four-vector representation is the line spanned by k. Rotations around k give that line helicity zero. Thus a physical vacuum-to-one-photon four-vector matrix element with helicity ±1 vanishes. The antisymmetric tensors $k\wedge(e_x\pm i e_y)$ do pass. [Explicit generator ranks](../data/phase283/little.csv) and [Weinberg's representation analysis](https://doi.org/10.1103/PhysRev.134.B882).

This is conditional on the vacuum, representation and operator hypotheses. It is not a ban on emergent photons, nonlocal probes or response in a medium. It explains why one cannot read an exchange residue directly from a one-photon peak of the local degree current. A field-strength correlator with the correct tensor structure or a response between specified conserved external sources is a different observable.

## B. Normalise the continuum before looking for a pole

Let $S=P^2>0$, $c_f=1/(2\pi^2 f^3)$, and x,y,z be the three pair invariants divided by S. They are nonnegative and sum to one. The Gram determinant gives $-J^2=c_f^2 S^3 xyz/4$. For one particle of each distinct flavour, no extra factorial is required. With one factor $d^3p/[(2\pi)^3 2E]$ per particle and the usual four-momentum delta including $(2\pi)^4$, the angularly integrated three-body measure is $S\,dx\,dy/(128\pi^3)$. This follows by composing two integrated two-body measures $(1-x)/(8\pi)$ and $1/(8\pi)$ with $S\,dx/(2\pi)$ and distributing y uniformly over $[0,1-x]$.

Averaging directions in the rest frame divides the spatial trace by three. Integrating xyz on the triangle gives 1/120. Thus in this phase-space convention

$$
\int d\Phi_3\,J^\mu J^{\nu *}
=(P^\mu P^\nu-S\eta^{\mu\nu})\frac{c_f^2 S^3}{184320\pi^3}.
$$

[Quadrature](../data/phase283/cut.csv) evaluated the determinant rather than inserting xyz, averaged three mutually orthogonal normals and tested a boosted tensor. At f=1, S=1 each spatial diagonal is $4.4907454451\times10^{-10}$. Nine tests at three energies and three quadrature orders had maximum normalised tensor error below $6.3\times10^{-15}$. These are checks of a leading term only.

The scalar weight goes to zero as S³. This contribution has no isolated massless atom. A nondynamical unit probe can still acquire a local term proportional to its field strength squared. Adding any finite coefficient to that term changes the transverse polynomial in the probe response, leaves the cut unchanged, preserves current conservation and does not change integrated winding. Dispersion data from this low-energy continuum therefore do not fix that coefficient. Promoting the probe to a field makes its kinetic coefficient physical. Its finite normalisation needs independent matching. No extrapolation of the low-energy cut through the ultraviolet is used.

## C. What the compact shift algebra supplies

The [215 construction](phase215-results.md) has even D and pairing $u^2=1\bmod 2D$. The primitive paired jumps have sizes $a=D/\gcd(D,u-1)$ and $b=D/\gcd(D,u+1)$. The [enumeration](../data/phase283/shifts.csv) checks every admissible pairing through D=128. The mixed reading is $ab/D=1/2$ while electric and magnetic gaps are $a^2/D,b^2/D$. At D=12, u=1 and 7 give electric gaps 1/12 and 1/3. The combined jumps reconstruct the one-sided genuine windings. A single primitive electric jump is not itself that one-sided winding. Neither identification with a spatial degree follows from the mixed reading. This confirms the earlier control and supplies no new coupling.

## D. A conditional formula for any number of harmonics

[Derivation in an added quadratic model] Choose n compact connections in a specified integral basis, with symmetric positive kinetic matrix K. Take n−1 periodic phases entering as $d\theta-BA$ with positive metric H and full-row-rank integer matrix B. Let the unit winding source couple via integral covector q. Here K is a kinetic metric, not a modular Hamiltonian. For conserved probes in the quadratic theory define $M=B^T H B$ and the static exchange response

$$
\chi_q(k)=q^T(k^2K+M)^{-1}q.
$$

There is one unbroken direction, the primitive integer vector v with $Bv=0$. Define d as the positive greatest common divisor of maximal minors of B. The vector of signed maximal minors is ±dv. The n−1 positive squared masses are the nonzero eigenvalues of $K^{-1/2}MK^{-1/2}$. Then

$$
\boxed{R_0=\lim_{k\to0} k^2\chi_q(k)
=\frac{(q^Tv)^2}{v^TKv}
=\frac{(q^Tv)^2d^2\det H}{\det K\prod_{a>0}m_a^2}.}
$$

The normalised massless direction gives the first equality after the limit. For the second, the minors give $\operatorname{adj}M=d^2\det H\,vv^T$. Compare the linear coefficient of t in $\det(M+tK)$, first as $\operatorname{tr}(\operatorname{adj}M\,K)$ and then as $\det K\prod m_a^2$. The full short-distance strength is $q^T K^{-1}q$. Its massless fraction is $R_0/(q^TK^{-1}q)$. In canonical three-dimensional Coulomb conventions with light speed and action unit one, the model coefficient is $R_0/(4\pi)$.

This replaces a free angle with a conditional normalisation rule. It assumes the field content, marked current, phase lattice and both metrics. For primitive unbroken charge and connected kernel, the determinant ratio and masses would suffice. The original framework has not supplied those data. For more than one massless direction the single-vector formula does not apply.

## E. Tests that try to remove the freedom

**Continuous ambiguity survives integer charge.** Take $B=(0,1)$, $q=(1,0)$, $H=1$ and $K^{-1}$ with diagonal ones and off-diagonal c, $|c|<1$. The unit charge, discrete index one, massive squared frequency one and total strength one remain unchanged. The massless coefficient is $1-c^2$. All Phase 282 shares are realised. Varying c changes the physical kinetic metric. An integral basis change with all data transformed leaves the answer invariant.

**The discrete index matters.** With K the identity and H=1/50, the rows (7,1) and (5,5) both give massive squared frequency one and unit unbroken charge for q=(1,0). Their indices are 1 and 5, with residues 1/50 and 1/2. Their global discrete sectors differ. A requirement of connected kernel excludes the second example.

**Restrictive control.** With K the identity, the same source, primitive B and unit unbroken charge, B must be $(a,\pm1)$. Thus $R_0=1/(1+a^2)$. Of the mixed shares 1/4, 1/2, 3/4 only 1/2 survives. This does not select 1/2 among all a. Maintaining the same massive gap across this control requires changing H. [Examples](../data/phase283/compact.csv).

## F. Source-specific response and checks

We evaluated the compact prediction without fitting a static potential. The generalized eigenvectors are K-normalised. For each oscillator of frequency $\omega_a=\sqrt{k^2+m_a^2}$ and overlap $q^Tu_a$, integrate its thermal coordinate correlator at inverse temperature one. The result is $\sum_a(q^Tu_a)^2/\omega_a^2$. The massless term uses the determinant prediction. The remaining contributions use the massive eigenvectors. Compare against direct inversion and numerical integration. This is the transverse oscillator control of Phase 282, distinct from the winding-current continuum of B.

[120 deterministic trials](../data/phase283/higher.csv) in dimensions two through six also tested integral changes of basis for both connection and phase variables. Maximum relative error in the original bases across momenta 0.25, 1, 2 and 8 was $2.78\times10^{-10}$ or less. All transformed cases passed the $10^{-8}$ screen. The two-mode controls recovered the earlier susceptibilities at three temperatures and three momenta. Reconstructing supplied weights is a consistency check only.

## Exploratory test | Which plane is physically available?

Grant a compatible positive metric on an integral symplectic space, a stronger assumption than a signed intersection form alone. On a marked two-plane with unit pairing, let K be the restricted metric. The squared fraction of a unit vector's compatible complex rotation that projects back into that plane is $1/\det K$. In an orthonormal basis the restricted antisymmetric form has magnitude $1/\sqrt{\det K}$, which proves the identity. It is independent of which unit direction in the plane was chosen. In the special two-mode normalisation with H=1, unit squared gap, index and charge, this equals the residue. The [four-dimensional controls](../data/phase283/plane.csv) keep full determinant one and the same marked crossing while varying the restricted determinant. A compatible metric alone is not a demonstrated period metric for the project's physical surface.

**Fixed ambient example.** In eight real dimensions take the identity metric, four standard skew blocks, source $q=(-2,0,0,0,0,1,0,0)^T$ and locking row $b=(4,0,0,0,-1,-1,0,0)$ with H=1/2. The explicit integer columns in [the script](../scripts/phase283plane.py) span two planes of unit crossing. In both, the restricted source is (1,0), the locking row is (0,1), and the two squared pole masses are 0 and 1. Their Gram matrices are

$$
\begin{pmatrix}2&1\\1&1\end{pmatrix},\qquad
\begin{pmatrix}50&35\\35&25\end{pmatrix}.
$$

Their residues are 1/2 and 1/50. Their unequal determinants preclude an integral basis equivalence. **Neither projection is dynamically faithful.** The source component outside each plane has norm 2. Using the full mass matrix $b^Tb/2$, the two truncations miss the ambient response by as much as 77.7% and 93.1% respectively on the tested momenta. This is a failed attempt at two equally faithful reductions, not two predictions of one fixed full theory.

**A constructive selection rule.** In kinetic-normalised variables let $L=K^{-1/2}MK^{-1/2}$ and $j=K^{-1/2}q$. The smallest invariant subspace containing the source is the span of $j,Lj,\ldots,L^{n-1}j$. Every invariant subspace containing j contains these vectors, and the characteristic polynomial closes the span. For symmetric L its orthogonal complement is decoupled. Restricting to this span preserves the entire scalar resolvent for positive $k^2$. Degenerate modes orthogonal to the projected source are invisible.

In the example the span is exactly that of q and $b^T$. The full response is $0.5/k^2+4.5/(k^2+9)$. The [closed-plane test](../data/phase283/closure.csv) reproduced it to relative error below $9\times10^{-13}$. The first naive plane had the correct massless weight by coincidence but missed the massive response. The closed plane preserves the scalar response, not necessarily every global sector. Its restricted locking index is nine even though the ambient row is primitive. The ambient system has seven massless vectors, of which only one combination is seen by this source.

## Decision and next falsification test

The remaining target is a **marked source and its dynamics**. Frequencies, winding number and mixed intersections are insufficient. If the geometry supplies the source-normalised operator independently, the invariant-span construction removes the need to choose a harmonic plane by hand.

Next, apply this construction to the actual mobile Hamiltonian of 271–276. Derive a conserved link current from charge continuity, test the freedom to add divergence-free circulation, and compare its transverse spectral moments across sizes. Keep the finite-box gap distinct from a massless pole. A current autocorrelation without the contact term and a physical source coupling cannot be substituted for an exchange propagator. No measured fine-structure constant was used or predicted.

### Reproduce

From the repository root with Python, NumPy and SciPy, run

~~~powershell
$env:OPENBLAS_NUM_THREADS=1
foreach ($stage in "current","compact","plane") {
    python -B "scripts/phase283$stage.py"
    if ($LASTEXITCODE) { throw $stage }
}
~~~
