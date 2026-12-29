# Phase 345 | Does one winding imply a quantum of information?

[Registration](phase345-plan.md) · [Calculation](../scripts/phase345.py) · [Scaling theorem](phase344-results.md)

**[interpretation] The vacuum correlations of the relative angles and the massive fields distinguish members of the charged family. Their entropy rises and then falls. Even specifying an entropy can leave two couplings.** A unit winding fixes neither a bit nor a unit of action on a preferred surface.

## A. Review before calculation

[interpretation] Phase 344 changes the common Maxwell coefficient to $Z=b^{-2}$ with primitive source, $4\pi f=1$, gravity, massive pole and massive vertex fixed. The model Coulomb coefficient is $b^2/(4\pi)$. On the common charged branch, $r=bx$, $M_b=bM_1$ and the metric functions at x are unchanged. These weights apply to matched configurations. They do not rescale every historical construction.

| Prior test | Reading under this deformation |
|---|---|
| [156](phase156-results.md), [195](phase195-results.md), [213](phase213-results.md) | [interpretation] The rotation sign, allowed spin and flux integers survive. The flux-to-photon energy ratio changes as $b^2$. The rotor equation already accepted different couplings. Fixed-spin quantum states need not be scaled copies. |
| [209](phase209-results.md), [217](phase217-results.md), [267](phase267-results.md) | [interpretation] The information functional, existence of a record and conversion to physical energy are separate inputs. No map fixes the coefficient in the marked winding units of 344. |
| [242](phase242-results.md), [243](phase243-results.md) | [interpretation] A charged horizon deficit responds to the supplied charge. Ordinary radial surfaces have no demonstrated horizon entropy law. An inverse-length contribution alone supplies no absolute coefficient. |
| [312](phase312-results.md), [332](phase332-results.md) | [interpretation] Channel irreducibility and a scalar commutant concern the algebra. They give no occupation probabilities or number of bits for a specified subsystem. |
| [340](phase340-results.md), [343](phase343-results.md), [344](phase344-results.md) | [interpretation] The aligned neutral vacuum and the chosen reciprocal preparations miss the deformation. The **charged relative fluctuations** retain both a changing radius and a fixed massive range. This is the new comparison. |

## B. A scale test for action and area

[proved] For the areal radius enclosing charge fraction p let $R_p=b x_p$. In units $\hbar=c=1$ the Planck area is $G=4\pi\kappa$ here. Define $\mathcal A_p=4\pi R_p^2/G$ and $\Phi_p=M_b R_p$, the rest phase for an asymptotic time interval of length $R_p$. The latter is a diagnostic. It assumes neither a periodic orbit nor an actual light travel time inside the curved core. Both quantities scale as $b^2$. Thus $\Phi_p/\mathcal A_p=GM_1/(4\pi x_p)$ cannot fix b. A radial travel integral with both endpoints scaled also acquires a single factor b since the lapse and compactness at x stay fixed.

[interpretation] The [surface comparisons](../data/phase345/area.csv) at gravity 0.10 show the consequences of separately imposing unit area or one radian. Neither threshold is derived.

| Enclosed charge | Planck areas at b = 1 | Phase at b = 1 | b for one Planck area | b for one radian |
|---:|---:|---:|---:|---:|
| 25% | 0.85850 | 0.05016 | 1.07927 | 4.46516 |
| 50% | 1.49478 | 0.06618 | 0.81792 | 3.88711 |
| 75% | 2.36322 | 0.08322 | 0.65050 | 3.46653 |

[interpretation] The half-charge surface is reproducible. Calling its area elementary adds a postulate. For areas of order one these classical solutions offer no independent evidence for the validity of semiclassical gravity.

## C. Quantise the radial fluctuations

[proved] Use the common charged background of 344, including the live radial metric constraint. In log radius the kinetic weight is $r^3dy/(AN)$ in the conventions of 340, with $N=1-C$. Diagonalising the positive mass-normalised stiffness gives oscillators with frequencies ω. A Gaussian proportional to $\exp(-\omega Q^2/2)$ solves each ground-state equation, with variances $1/(2\omega)$ and $\omega/2$. Their product is 1/4 at every b. Acting with the raising operator $(\omega Q-iP)/\sqrt{2\omega}$ increases energy by ω by the canonical commutator. Both vacuum and one-quantum states exist throughout the positive family.

[proved] In matched coordinates the common stiffness scales as b and inertia as $b^3$. Hence $\omega_b=\omega_1/b$. The phase-space area divided by $2\pi$ on the classical oscillator ellipse is $E/\omega$ by its semiaxes. Selecting a level adjusts the oscillation energy. Identifying that excitation with the full ADM mass is a separate equality.

[interpretation] In the [clock check](../data/phase345/clocks.csv), at gravity 0.10 the lowest common $b\omega$ changes from 0.11065 to 0.05573 as the scaled outer wall doubles. It is unsuitable as an intrinsic whole-particle clock. This calculation covers quadratic radial fluctuations with fixed endpoints. It excludes angular waves, nonlinear quantisation of the background and quantum backreaction.

## D. Where scale sensitivity enters the quantum state

[proved] In each coupled Gram block of 344, $g=4/3$ or 2 with three copies each, use the mass-normalised longitudinal coordinate $z=\delta h/(m r^2)$ in flux conventions where the vector square is $(m r z+v\sqrt g\,q'\eta/r)^2$. Here v is the massive vertex and m its pole mass. The derivative term is $N(z_y+2z)^2$ after absorbing m into the longitudinal coordinate. At $r=bx$ the square becomes
$$
\left[(mb)xz+(v/b)\sqrt g\,q'\eta/x\right]^2.
$$
The mean curvature $g b^2 q q''/r^2$ is unchanged. The two independent combinations explain the controls. Changing m to $1/b$ alone leaves $v/b$ varying. Also taking $v=b$ restores the dimensionless operator. Only the main test keeps $m=v=1$.

[proved] In mass-normalised coordinates let V contain the normal modes and U their rows on the angle subsystem. For the ground state, $X=U\,\mathrm{diag}(1/\omega)U^T/2$ and $P=U\,\mathrm{diag}(\omega)U^T/2$. With $X=LL^T$, the squared symplectic eigenvalues are the eigenvalues of $L^TPL$. Indeed applying $L^{-1}$ to positions and $L^T$ to momenta whitens X. A common orthogonal rotation diagonalises the other covariance. Reciprocal rescaling then equalises each pair to ν.

[proved] The geometric number law of [343 D](phase343-results.md) gives mean occupation $t=\nu-1/2$. Summing its entropy and taking the logarithm of its probability ratio gives
$$
S=\sum_j [(1+t_j)\ln(1+t_j)-t_j\ln t_j]/\ln 2,\qquad
\Delta_j=\ln(1+1/t_j).
$$
Sum the six coupled radial blocks. The common angle, four kernel angles and five unsourced longitudinal modes are independent pure factors with zero contribution. The full quadratic vacuum is pure. S is the entanglement entropy across the angle versus longitudinal field partition. It does not count horizon states, erased bits or entropy of the complete particle.

## E. One-bit test

[interpretation] The [fixed-pole results](../data/phase345/entropy.csv) use 200 cells over $0.005\le x\le40$. The gap is the smallest finite modular gap at gravity 0.10. These are model outputs without fitting an observed coupling.

| b | Bits at gravity 0.05 | Bits at gravity 0.10 | Gap |
|---:|---:|---:|---:|
| 0.25 | 0.01918 | 0.02148 | 8.6463 |
| 0.50 | 0.04968 | 0.05560 | 7.4615 |
| 0.80 | 0.08097 | 0.09015 | 6.8042 |
| 1.00 | 0.09580 | 0.10623 | 6.5691 |
| 1.25 | 0.10818 | 0.11932 | 6.3961 |
| 2.00 | 0.11961 | 0.13001 | 6.2499 |
| 4.00 | 0.09737 | 0.10280 | 6.5418 |

[interpretation] No sampled value reaches one bit and no sampled interval brackets it. This rejects the claim that unit degree automatically implies one bit in this partition. It does not exclude an unsampled solution or bound the continuum maximum.

[proved] On a finite matched grid the positive form at b = 4 ensures positivity down to b = 1 by the rescaled derivative argument of 344 E, which also applies to the midpoint differences. The exact finite-matrix entropy is continuous there because matrix square roots and inverses are continuous on positive matrices and $t\ln t$ extends continuously to zero.

[interpretation] **Exploratory nonuniqueness check.** After seeing the turnover we chose 0.11 bits solely as an example lying between the endpoint readings and the middle reading. At both gravities and all four grids there is a bracket in (1, 2) and another in (2, 4). The same entropy therefore occurs for distinct model couplings on these discretisations within numerical accuracy. This does not imply equality of the full reduced states.

## F. Adversarial controls

[interpretation] The [block checks](../data/phase345/blocks.csv) use the positive 344 forms at unit b and require positive normal frequencies in every solved block. Across both gravities at b = 0.25, 1, 2 and 4 the largest entropy changes in bits are 0.000934 from 100 to 200 cells, 0.000262 from 200 to 400 cells and 0.00000134 on extending the outer wall to 80 at 215 cells. Dropping occupations below $10^{-10}$ discards at most $6(400-1)$ times the single-mode entropy at that threshold, under 0.000009 bits. These checks do not prove a continuum limit.

[proved] For a second computation partition the Gaussian precision $V\,\mathrm{diag}(\omega)V^T$ into diagonal blocks A and D and off-diagonal B. Block inversion gives $X=(A-BD^{-1}B^T)^{-1}/2$ and $P=A/2$. Whiten B with the two Cholesky factors. Each singular value s gives $\nu=1/(2\sqrt{1-s^2})$ by substitution.

[interpretation] The two calculations agreed within $6\times10^{-15}$ in ν on the main scan. Removing the off-diagonal coupling at b = 1 gave less than $10^{-7}$ bits per tested block. At gravity 0.10 the matched control stayed at 0.10623 bits. Scaling only the pole changed S from 0.23943 to 0.01451 across the sweep.

[interpretation] A 45-degree canonical mixing of the two channels changes which subsystem is retained. At gravity 0.10 and b = 1 this yields 26.09 bits on the main grid and 55.59 on the extended grid. This partition mixes different free fields even far outside the core and includes exterior contributions. It is a warning against treating an arbitrary subsystem entropy as intrinsic. The original split is motivated by field species.

## G. What would actually fix the scale?

[proved] For a law $Y(b)=Y(1)b^p$ with nonzero exponent and coefficient, prescribing a target of matching sign fixes b algebraically. Dividing two quantities of equal weight removes b. The action-to-area ratio fails this test. Quantising a normal mode fixes its excitation label.

[interpretation] The relative fluctuations with a fixed massive reference supply a scale-sensitive information measurement. Their total entropy alone is not injective on the tested finite-grid family.

[interpretation] A Planck area, a radian, a cycle, a spin sign and one bit are distinct inputs. No reviewed operation equates them on an ordinary charged resonance. No equation identifies the entropy in D with a charge-resolved gravitational state count. We therefore assign no physical value to b or α.

## H. Decision

[interpretation] Retain the **shape of the reduced spectrum** as a possible discriminator. Retire a universal one-bit reading of the winding in this model and an action-per-area selection rule on matched surfaces. The result is conditional on the charged background, radial Gaussian vacuum, asymptotic time and physical split specified above.

[conjecture] A useful future test would require an independently selected observable in the parent algebra that fixes the angle-to-vector covariance or spectral weights in the same source units. Resolving two branches by adding more measured outputs would be parameter inference. A prediction requires a reason for their values before solving for the coupling.

Run **python -B scripts/phase345.py** from the repository root with the Phase 344 dependencies. The calculation regenerates the four CSV tables.
