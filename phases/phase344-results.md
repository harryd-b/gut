# Phase 344 | Can stability select the electric coupling?

[Registered tests](phase344-plan.md) · [Calculation](../scripts/phase344.py) · [Programme review](../reviews/through340/programme-review.md)

**[interpretation] If a common charged solution has no negative radial direction at one positive coupling, decreasing the coupling preserves that property on the scaled branch.** This extends [213](phase213-results.md) and [333](phase333-results.md) while keeping the massive pole fixed. A universal symmetry preserving all dimensionless observations fails.

## A. Scope and prior results

[interpretation] Phase 213 scaled the one-field equations. [282](phase282-results.md) showed why a fixed massive pole obstructs that argument for mixed sources. Phase 333 already recognised the freedom of the neutral background and tested charged perturbations at unit coupling. [341](phase341-results.md) classified kinetic alternatives. The outstanding question here is whether the unscaled massive sector can destabilise the rescaled charged branch selectively.

[interpretation] Use the mean-current, equal-stiffness product model of 333 with the same eleven quaternion factors, ordered site maps, unit massive complement, asymptotically flat gravity, no external length boundary and no potential. Use natural units and $4\pi f=1$. The original dictionary does not supply this entire action. The information construction of [209](phase209-results.md), bounded flux models and the [343](phase343-results.md) joint preparations have no demonstrated identification as a single microscopic dynamics. A theorem about all possible completions would require such a bridge.

## B. A physical deformation

[proved] Write $P=uu^T$ for the common projector with $u_i=1/\sqrt{12}$. In the site-vector convention of 341 use
$$
K_b=I-P+b^{-2}P,\qquad M^2=I-P,\qquad b>0.
$$
Keep the marked unit vertex, mean current and complement normalisation of 333. The eigenvalues of K are positive. The common propagator residue between unit sources is $u^TK_b^{-1}u=b^2$. The orthogonal kinetic and mass eigenvalues stay one. Electric and magnetic terms share K, leaving the principal wave cone unchanged. In a canonical photon basis the vertex is b. Thus $\alpha_{\rm model}=b^2/(4\pi)$ in these conventions. Rewriting the field and transforming its vertex together cannot change that ratio.

[proved] The kinetic change commutes with every site permutation. No sign column, winding, orientation rule or current conservation equation changes. The integer source equals the flux of electric displacement. Electric field flux for unit winding instead scales by $b^2$. This uses the same fixed normalisation of the source for every b. The rank-one change is dense in site labels and local in spacetime. If graph-edge-only kinetic terms and fixed full neutral kinetics are both required, [341 C](phase341-results.md) excludes this deformation since P has nonedge entries. Those extra restrictions are not assumed here.

## C. Which clocks remain exactly unchanged?

[proved] In the aligned neutral family of 333 the site angles are $\pm(F+3H)$ with equal multiplicity. Opposite hedgehogs have opposite volume currents, including for time-dependent radial angles. The mean source vanishes identically throughout this family. With zero free photon field the entire restricted action, lapse, constrained three-channel Hessian and kinetic weights of [340](phase340-results.md) are therefore independent of b. So are its packet states and the [343 correlations](phase343-results.md) for identical choices of joint preparation. Neither the existence nor the choice of that preparation follows from b.

[proved] At that neutral background the extra common-angle perturbation adds a nonnegative photon square proportional to $b^2$. Its zero-photon part is the direct common control of 333, with positive gradient and vacuum angular terms. The ten balanced angles have zero first mean variation because the derivative of enclosed charge is even and each column sums to zero. This statement concerns the aligned radial sector.

[proved] Zero total charge alone does not ensure invariance. The compact angles on factors 4, 6, 10 from 333 give enclosed mean $-\sin^3(2t)/(2\pi)$ and zero net winding. At fixed geometry the interior electric field scales by $b^2$. The [controls](../data/phase344/controls.csv) test both cancellations. The neutral collective packet deliberately misses this observable.

## D. A charged solution with gravity and a fixed massive spectrum

[proved] Excite only the uniform factor at degree one. All sites coincide. The complement source vanishes and relative first variations cancel in the mean, so this is a stationary embedding of the common solution. With $y=\ln r$, $N=1-C$, lapse $A\sqrt N$, $u_F=F_y$ and $q(F)=1-(F-\sin F\cos F)/\pi$, the charged equations are
$$
U=2\sin^2F+b^2q^2/r^2,\quad C_y=\kappa(Nu_F^2+U)-C,\quad
(\ln A)_y=\kappa u_F^2,
$$
$$
(u_F)_y=[\sin(2F)+b^2qq'/r^2]/N-[1+(C-\kappa U)/N]u_F .
$$
Here primes on q are angle derivatives. Substitution of $r=bx$ removes b. The scaled profile has identical degree, compactness and central lapse, with mass and half radius multiplied by b. The temporal warping at a fixed absolute radius generally changes. The massive pole stays at one because its background field is zero.

[interpretation] Independent boundary solves used the scaled solution as an initial guess on a fixed physical interval from 0.00005 to 100. The [charged table](../data/phase344/charged.csv) records the residuals, degree, tail-corrected mass and electric flux in unit-source conventions. At gravity 0.10 the results are

| b | Relative residue | Central lapse | Half radius | Mass |
|---:|---:|---:|---:|---:|
| 0.80 | 0.6400 | 0.708383 | 0.309300 | 0.136945 |
| 1.00 | 1.0000 | 0.708383 | 0.386624 | 0.171182 |
| 1.25 | 1.5625 | 0.708383 | 0.483281 | 0.213977 |

## E. Why the extra radial harmonics cannot isolate a coupling

[proved] On the common branch the relative angles have zero linear stress and zero linear mean charge. They decouple from the common metric perturbation. Diagonalise the balanced Gram matrix $S_{\rm bal}^TS_{\rm bal}/12$. Exact elimination gives eigenvalues $0,4/3,2$ of multiplicity 4, 3, 3. Let η denote a normalised relative perturbation of eigenvalue g and $z=\delta h/r^2$ its associated longitudinal massive flux variable. For g zero omit z. In the convention of 333 the quadratic energy divided by a common positive constant is
$$
H_g=\int A\,dr\left[N\eta_y^2+
\left(2+\frac{g b^2qq''}{r^2}\right)\eta^2+
N(z_y+2z)^2+
\left(rz+\frac{\sqrt g\,q'\eta}{r}\right)^2\right].
$$
The last two terms are omitted for g zero. To obtain the electric terms expand the site charges around F. The mean linear variation vanishes and its second-order term is $g q''\eta^2/2$, since the mean squared site perturbation is $g\eta^2$. The orthogonal linear response has amplitude $\sqrt g\,q'\eta$ and adds to the massive flux before squaring.

[proved] **Monotonicity test.** Put $r=bx$, $z=b^{-2}w$, transport η unchanged and use log derivatives in x. Then
$$
H_g/b=\int A\,dx\left[N\eta_y^2+(2+gqq''/x^2)\eta^2+
b^{-4}N(w_y+2w)^2+
(xw+\sqrt g\,q'\eta/x)^2\right].
$$
Only a nonnegative derivative term changes. At smaller b the form can only increase for every transported perturbation, including after minimising over w. The common block scales by b alone by D and the metric constraint terms scale identically. Unsourced massive modes have positive free energy. Regularity and decay are preserved by the bijective rescaling on the infinite radial domain. Thus the absence of a negative radial direction at one b implies the same for every smaller positive b. This does not require the massive pole to rescale. The reverse implication is not assumed.

[proved] A sufficient check in both directions drops both massive squares and tests the remaining scalar form at g equal to 2. At g zero it is positive by inspection. Linearity in g interpolates between these endpoints. Positivity of this lower form suffices at every b on a matched scaled domain. This is a sign argument, not a bound on a physical frequency.

[interpretation] The [radial checks](../data/phase344/stability.csv) use the midpoint discretisation of 340 and bisection on positive definiteness by banded Cholesky. The denominator is the positive gradient and vacuum form, retaining the uncoupled massive terms where present. The common block uses angular coefficient $2\cos(2F)+b^2(q'^2+qq'')/r^2$ and live constraint term $-4\kappa N u_F^2\eta\eta_y$. At gravity 0.10, outer radius 80 and 646 cells the minimum ratios are

| b | Common | Kernel | g = 4/3 | g = 2 | Scalar lower form |
|---:|---:|---:|---:|---:|---:|
| 0.80 | 0.3910 | 1 | 0.7982 | 0.7069 | 0.4872 |
| 1.00 | 0.3910 | 1 | 0.7627 | 0.6551 | 0.4872 |
| 1.25 | 0.3910 | 1 | 0.7302 | 0.6073 | 0.4872 |

[interpretation] Maximum absolute changes across all five diagnostics and both gravity values were below 0.000222 on refining 300 to 600 cells and 0.0000038 when extending the outer radius from 40 to 80 at 646 cells. The inner endpoint is 0.005. The [site-level finite differences](../data/phase344/curvature.csv) test the corrected mean curvature including g before projection, with error below $10^{-7}$. Omitting g in an initial calculation incorrectly assigned electric curvature to kernel modes. All reported tables use the corrected expression. The numerical sign checks establish neither continuum positivity nor angular, nonlinear or quantum stability.

## F. Information and modular flow

[proved] For the finite state encoding of 342, fixed site fields and hopping give identical matrices and hence identical modular evolution. Unitary evolution preserves the spectrum of a density matrix by conjugation for every b. These facts do not imply equal joint states for the charged theory.

[proved] In a free transverse mode with Hamiltonian $P_A^2/(2Z)+Z\omega^2 A^2/2$, take $Z=b^{-2}$. The canonical variables $\sqrt Z A,P_A/\sqrt Z$ give the same oscillator for every Z. At fixed geometric occupation ratio $e^{-\Delta}$ the symplectic eigenvalue $\nu=\frac12\coth(\Delta/2)$ and modular gap Δ agree, while $\langle A^2\rangle=\nu/(Z\omega)$ and $\langle P_A^2\rangle=\nu Z\omega$. Thus a variance measured in the marked source convention breaks the degeneracy. This is a single free-mode control. No equivalence of interacting quantum theories or microscopic erasure laws has been established.

## G. Where the freedom ends

[proved] At fixed G and $\hbar=c=1$, the half-radius area in Planck units scales as $b^2$ on the charged branch. This surface is not a horizon. The [242 horizon calculation](phase242-results.md) has large-mass entropy deficit $2\pi\alpha_{\rm model}$ for a unit source in its conventions. Holding the area law fixed permits different deficits. Supplying an independently fixed deficit would instead determine the coefficient. Likewise the common-sector action on matched histories scales by $b^2$ by 213. Quantum phases at fixed ℏ generally distinguish these theories. The far Coulomb phase in one asymptotic crossing is proportional to the same residue and is not an independent calibration.

[interpretation] Universal equivalence fails already at the dimensionless ratio of charged half radius to massive Compton wavelength. A specified value of that ratio on a given gravity branch fixes b by D. A prescribed source-normalised field fluctuation or a microscopic unit-winding state count with a verified horizon map would provide other possible tests. No such input is derived by this calculation. No compact bundle, ultraviolet quantisation rule or independent charge lattice beyond the marked winding is assumed.

## H. Decision

[interpretation] The current laws underdetermine the coupling in this product model. The same neutral clock, shared orientation, integer winding, gravitational equations and radial stability requirement admit a continuous change of electric strength. Exact equality of all physical observations is excluded. The family changes relative sizes, charged phases and calibrated field fluctuations. This is a family of physically distinguishable theories. It is not a programme-wide impossibility theorem.

[conjecture] The remaining question is whether the original observation rule assigns an absolute cost to exciting the common mode relative to a massive mode. To reopen this route, exhibit a parent operation that changes along the family and has an independently predicted value. Another computation of a quantity constant along it cannot select b.

Run **python -B scripts/phase344.py** from the repository root with the Phase 343 dependencies and SymPy.
