# Revised Phase 358 | Self-generated twist and the two chiral responses

[Registration](phase358-plan.md) · [Calculation](../scripts/phase358.py) · [357](phase357-results.md)

**[interpretation] The archived aligned core cancels both reflection-odd readings. An added, identical-site sixth-order Hamiltonian produces a transient twist from asymmetric initial data. Neither handedness is suppressed in the matched linear response.** The two experiments answer different questions. The first uses a prior encoded state. The second closes a new classical feedback law on the actual signed carrier.

## A. What is available

[interpretation] [334](phase334-results.md) tested relative twists of a neutral core. [337](phase337-results.md) supplied induced secondary profiles by energy minimisation. [338](phase338-results.md) encoded them in a 48-dimensional density matrix with angle tangents. [339](phase339-results.md) and [340](phase340-results.md) found that restricted modular rates and physical clock or mechanical responses need not agree. [350](phase350-results.md) gives a four-coordinate canonical carrier and nonlinear controls, without an equation converting the induced secondary profiles into a spinor interaction.

[interpretation] We reuse the common ordering of sites and test local modular rates as candidate weights. This is a diagnostic map. It does not identify the four Clifford coordinates inside each 338 block with the 356 spinor, or the radial coordinate with modular time. The Hamiltonians in D are new dimensionless controls. No parameter was fitted to a desired handedness.

## B. A reflection survives the induced harmonics

[proved] Read the [ten balanced seeds](../data/phase329/signs.csv) as columns of S. The induced profile uses seed one, s. For $c=\mathrm{sign}(S^Ts)$ we recover $Sc=4s$. Thus the nine aligned secondaries and the primary give the same site-angle pattern $\theta=(F+3H)s$. The [seed audit](../data/phase358/seeds.csv) finds that only four seeds have that particular factor-four identity. We do not extrapolate the induced solution to the other six.

[proved] For every single balanced seed, at least four of the [357 reversing actions](../data/phase357/parity.csv) preserve the signs exactly. Six such actions preserve seed one. No global sign reversal is needed. If a site vector w is obtained equivariantly from an aligned state, any one of these permutations fixes w. Each [357 quadratic form](../data/phase357/odd.csv) changes sign under the same permutation. Consequently
$$
\ell\cdot k=\ell\cdot p=0
$$
for that reading, even if the twelve rates differ. The argument applies to the aligned branch at every radius. A symmetry-breaking branch or extra orientation mark would require a separate calculation.

## C. Test on the archived state

[proved] At each of the 301 [337 radial samples](../data/phase337/profile.csv) reconstruct the site angles by the small-angle prescription of [338](../scripts/phase338.py). Compare these raw angles to their orthogonal projection onto s. The maximum absolute discrepancy is $1.07\times10^{-8}$ or less. For contrast 1/2 and hopping t, use the same density matrix and local tangent $T_i$ supported at site i. Resolve each tangent separately before forming harmonic sums. With eigenvalues a,b of the density matrix, the squared root-mean-square gap is
$$
w_i^2=\frac{\sum_{a,b}(a+b)|(T_i)_{ab}|^2(\log a-\log b)^2}
{\sum_{a,b}(a+b)|(T_i)_{ab}|^2}.
$$
[proved] Repeated eigenvalues are counted with multiplicity. Conditioning on a single site removes hopping and gives gap $\log 3$ since the tangent exchanges the two local eigenspaces. With hopping, site permutations preserving the angles commute with the density matrix and permute these tangents. The argument in B therefore applies without any assumption about eigenvector ordering.

[interpretation] The [full calculations](../data/phase358/profile.csv) give the following maxima on the raw profile. The spread is the largest within-shell difference. The last column takes the larger absolute quadratic reading.

| Hopping | Maximum rate spread | Maximum absolute twist |
|---:|---:|---:|
| 0 | 2.23 × 10⁻¹⁵ | 2.27 × 10⁻³⁰ |
| 0.025 | 5.61 × 10⁻⁵ | 1.33 × 10⁻¹⁹ |
| 0.06 | 8.08 × 10⁻⁴ | 3.74 × 10⁻¹⁸ |

[interpretation] The aligned result is an exact zero by symmetry. Numerical residuals of the same size occur on the projected data. There is no resolved twist in the stored solution. These tests are not a search over all nonlinear core equilibria.

## D. Close the feedback on the signed carrier

[proved] Put $Y=XJ$, $y=Yz$, $r=y^Ty=z^TMz$. To test a uniform local feedback, take the base energy $r/2$ and add $\sum_i y_i^d/d$ for d = 4 or 6. The quadratic baseline has no added term. Hamilton's equation and its derivative on a perturbation are
$$
\dot z=D(1+y^{d-2})z,\qquad
\dot{\delta z}=D(1+(d-1)y^{d-2})\delta z,\qquad
D(w)=X^T\mathrm{diag}(w)XJ.
$$
[proved] Powers are componentwise. The positive weights now follow from the evolving state. The two equations use different weights. Because both odd forms annihilate the constant vector, the tangent twist is $(d-1)^2$ times the drift twist.

[proved] Exact polynomial expansion gives $\sum y_i^4=r^2/6$ and both odd forms vanish on $y^2$. The quartic dynamics reduce to $\dot z=(1+r/6)Uz$. Thus r is constant and the orbit is periodic. At unit r the period is $6/7$ of the quadratic period. An amplitude-dependent clock can shear neighbouring trajectories without generating either twist.

[proved] **Additional invariant count.** For the 48 signed carrier actions, average the traces on symmetric powers. For eigenvalues of g, the coefficient of degree n in $\det(I-tg)^{-1}$ is the required trace. Logarithmic differentiation gives the recurrence $nh_n=\sum_{k=1}^n\mathrm{tr}(g^k)h_{n-k}$. The [exact dimensions](../data/phase358/invariants.csv) at degrees 0,2,4,6,8 are 1,1,1,5,10. Odd degrees vanish because the group contains minus identity. Hence every invariant quartic energy on this one real carrier is radial. Degree six is the first possible direction dependence within this invariant polynomial class. This does not select a unique sixth-order law.

[proved] The registered initial state is $(1,2,3,4)^T/\sqrt{126}$. For the sixth-order control the [initial drift readings](../data/phase358/initial.csv) are exactly
$$
\ell\cdot k=\frac{5}{250047},\qquad \ell\cdot p=\frac{680\sqrt2}{750141}.
$$
[proved] The tangent readings are 25 times these values. In particular this nonlinear law can generate both signs under reflection without prescribing site weights. The preparation already distinguishes a direction. The result is not spontaneous selection from a reflection-symmetric state.

## E. Persistence and recurrence

[proved] Twelve reversing catalogue actions have a two-dimensional fixed plane with nondegenerate restricted symplectic form ([bases](../data/phase358/planes.csv)). Each plane is invariant by equivariance and uniqueness. On it every positive energy contour of these Hamiltonians is a smooth closed curve because the energy increases strictly along every outward ray and grows without bound. The restricted Hamiltonian vector field is nonzero on each such curve. These are exact periodic solutions even at sixth order, and both twists vanish throughout by reflection.

[proved] A separate phase-average identity for the sixth-order term uses $C=U/\sqrt{18}$. With z held on the *unperturbed* orbit, integration gives
$$
\left\langle \sum_i [Y e^{\phi C}z]_i^6\right\rangle_\phi
=\frac5{16}\sum_i\left(y_i^2+[(YCz)_i]^2\right)^3
=\frac5{144}r^3 .
$$
[proved] The last equality is an exact polynomial check. The first averaged correction is radial. It does not establish zero long-time mean twist for the fully nonlinear orbit.

[interpretation] For the registered generic trajectory use $T_0=2\pi/\sqrt{18}$. DOP853 integrates the state, tangent matrix and both signed time integrals. The [runs](../data/phase358/runs.csv) use relative tolerances $10^{-9},10^{-12}$ and absolute tolerances one hundredth as large. Over ten baseline periods the tight sixth-order seed run has maximum sampled energy error $8.14\times10^{-14}$ and final symplectic residual $2.61\times10^{-13}$ or less. Tight and loose estimates of the two ten-period means differ by less than $5\times10^{-14}$ in absolute value for that seed. These are numerical checks, not rigorous error enclosures.

| Window | Mean rotation–boost | Mean rotation–displacement | Endpoint distance from initial z |
|---|---:|---:|---:|
| 1 baseline period | 5.484 × 10⁻⁷ | 5.875 × 10⁻⁵ | 0.136 |
| 10 baseline periods | −1.338 × 10⁻⁷ | 3.192 × 10⁻⁵ | 0.667 |

[interpretation] Both signs occur for both quantities in the [sampled history](../data/phase358/history.csv). The [ranges](../data/phase358/ranges.csv) reach roughly ±0.000080 and −0.00156 to +0.00173. Neither window closes the orbit. These data establish a transient signal, not a persistent orientation or an asymptotic mean.

## F. Matched chiral response

[proved] Use the candidate event B, the rest norm M and [357 future null projectors](phase357-results.md) at the marked origin. Set $n=(2,-3,6)/7$, $N_\pm=(I+C\gamma(n))\Pi_\pm/2$. These rank-one projectors are conjugate because $C\gamma(n)$ is real. Both have unit incident norm and the same spatial direction and future characteristic. For a tangent transfer H define
$$
G_\pm(H)=\mathrm{tr}\big[M^{-1}N_\pm^\dagger H^\dagger M H N_\pm\big].
$$
[proved] For any real H the two traces are conjugates and each is real and nonnegative. They are therefore equal. This includes time-ordered linearisation about a nonlinear trajectory, even one with nonzero twist. The result also applies to $H-I$ and the instantaneous interaction part of the linearisation. A real time-dependent change of frame applied consistently cannot break that equality.

[interpretation] At ten baseline periods the sixth-order transfer gives $G_+=G_-=3.254584$ and $G_\pm(H-I)=5.855357$. The latter includes free evolution. Neither sector disappears. These are dimensionless gains of complexified perturbations at a fixed analyser, not measured weak transition rates. The future-null convention comes from the conditional local Clifford model. The real carrier equations have no independent spatial propagation law or incident particle flux calibration.

## G. Adversarial checks

[proved] The first reversing action in [357](../data/phase357/parity.csv) maps the registered initial state to an equal-energy mirror and its direction to the transformed n. It reverses the two quadratic readings, preserves M and conjugates the tangent transfer. Hence the pair of preparations gives equal gains and opposite twist. An invariant initial condition remains invariant for this deterministic smooth flow. A reflection-symmetric ensemble has zero mean for either odd reading whenever the expectation exists.

[interpretation] The measured reflected trajectory and tangent maps pass the numerical covariance tests. Applying a deliberately supplied $\Pi_+$ filter instead gives gains 1 and 0, with $\Pi_-$ reversing them. This positive control confirms the diagnostic can detect a one-sided interaction. It introduces a complex operator which the tested real transfer does not generate. The archived profile test and the added feedback test cannot be combined into an empirically calibrated vertex.

## H. Decision

[interpretation] **Reject this route to a one-sided weak response.** The old core retains a reflection. The new sixth-order model demonstrates self-generated, direction-sensitive rates, but the equal-response identity holds for any real linearisation with these paired inputs and real norm. Going to higher powers alone cannot change it. Other complex interactions, inequivalent internal representations or a different physical detector lie outside this conclusion.

[conjecture] The remaining question is whether an existing physically justified complex matter operator distinguishes the two sectors at fixed positive energy. First test the anti-linear symmetry of the proposed preparation, vertex and detector together. If it exchanges the two inputs and leaves the full reading invariant, the same equality argument ends that route without another nonlinear scan.

[interpretation] Reproduce with `python -B scripts/phase358.py` from the repository root using NumPy, SciPy and SymPy. The recorded run used one OpenBLAS thread. Profile computations use double precision. The polynomial and group checks use the archived integer catalogue with its [125 limitations](phase125-results.md).
