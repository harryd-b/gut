# Phase 274 | What carries the shared excitation?

[Plan](phase274-plan.md) · [Phase 273](phase273-results.md) · [Numerical tables](../data/phase274/)

**Circulation and orientation carry most of the visible signal at the lowest odd level. Longitudinal flux has very little weight there.** On the five-cell ladder at first momentum that level carries 73.26% of the circulation power and 0.00539% of longitudinal power. The static cost of inducing a neutral density also fails a graph Coulomb test.

![Open-strip cost, first-momentum power on a log scale and imaginary-frequency response](../data/phase274/neutral.png)

## A. Continuous neutral probe

Keep the Phase 273 Hamiltonian, link rate 1, matter fugacity 1/2, θ = π/4 and flip rate g = 1 unless varied. The incidence matrix D has one row per oriented link, positive at its start. In the vacuum sector q = DᵀF. The perturbation H(h) = H − h fᵀq uses a zero-sum site vector f. It changes the expectation of charge continuously while every basis configuration retains integer charge. Adding a constant to f has no effect.

This choice measures polarisation of mobile matter. Phase 273 inserted external integer sources and changed the set of allowed configurations. A weak potential is a different physical experiment. It does not establish the derivative of those discrete source-sector energies.

For the normalised ground vector v, form X from columns (Fᵢ − ⟨Fᵢ⟩)v. Compute

$$
\chi_F=2\,\mathrm{Re}\, X^\dagger (H-E_0+vv^\dagger)^{-1}X,\qquad
C=D^\mathsf{T}\chi_F D .
$$

Then −E″(0) = fᵀCf. A constant field is the only null direction of C on the five-rung strip. We checked the response with a direct charge solve and verified the 1,452,720-state vacuum energy against Phase 273. On a separate three-rung strip with potentials at opposite corners the resolvent gives 1.28036082. Symmetric energy differences at h = 0.04, 0.02, 0.01 and 0.005 have absolute errors 1.38×10⁻⁴, 3.46×10⁻⁵, 8.66×10⁻⁶ and 2.17×10⁻⁶. Halving the step reduces the error by approximately four.

## B. Cost at prescribed charge

The local Legendre transform of the ground energy gives a quadratic cost ½ δqᵀKδq with K = C⁺, the inverse restricted to neutral densities. This K is a stiffness matrix, unrelated to the modular generator notation in earlier phases. Its nine nonzero eigenvalues range from 1.442 to 2.904. For a prescribed small density εf, f = e₀ − eⱼ, the table reports fᵀKf before the factor ε²/2. The potential susceptibility fᵀCf is a separate observable. Inverting a single scalar susceptibility would allow all other density directions to relax.

Fit fᵀKf = c + a fᵀGf with G = (DᵀD)⁺ on the four same-leg sites. The graph factor is the effective resistance for this neutral dipole. The unconstrained fit gives c = 4.33388 and **a = −0.31812**. With a ≥ 0 the least-squares optimum is the constant baseline. The negative fitted slope is not a negative excitation energy.

| Pair from the corner | Graph resistance | Susceptibility | Stiffness | Predicted stiffness |
|---|---:|---:|---:|---:|
| Across first rung | 0.73206 | 1.09265 | 3.75555 | 4.10100 |
| One step along leg | 0.73206 | 0.99314 | 4.21579 | 4.10100 |
| Diagonal across first face | 0.92823 | 1.15051 | 3.55524 | 4.03859 |
| Far end of same leg | 2.36364 | 1.12981 | 3.59226 | 3.58196 |
| Far opposite corner | 2.36842 | 1.12874 | 3.59477 | 3.58044 |

The first two resistances agree by symmetry of the unit resistor network at its degree-two corner. Their costs differ by 0.46024. The five held-out opposite-leg sites have RMS error 0.28352 compared with 0.18081 for the training mean. A shared local offset plus graph Coulomb term fails here. Site-dependent local costs and boundary effects remain possible.

## C. Separate flux components

On the open strip, orthonormalise the nine independent columns of D and the four elementary face cycles. Together they span all thirteen links. A cycle changes circulation without changing charge. Write A and B for the diagonal response blocks and Xₗₜ for their cross block. The singular values of A⁻¹ᐟ² Xₗₜ B⁻¹ᐟ² are 0.007707, 0.007094, 0.004535 and 0.002598. The largest normalised static cross-response is below 0.008 on this geometry. Its numerical proximity to any known constant has no predictive significance.

Periodic measurements use the leg-odd sector and its graph gradient, elementary circulation and orientation Z. In particular, a rung link alone contains both gradient and cycle components. Use phase exp(iqj)/√L, q = 2πm/L, k = 2 sin(q/2). Divide the top-minus-bottom charge wave by √[2(2 + k²)] and the summed plaquette flux wave by √(2 + k²). These give unit orthogonal link vectors. The leg-even and global winding sectors are outside this comparison.

## D. Static versus dynamical response

Let X(q) collect the three probe vectors in the odd-odd symmetry block and M(q) be that block's Hamiltonian minus the uniform even-even reference energy. We computed the matrix

$$
\chi(q,i\omega)=X(q)^\dagger[M(q)-i\omega]^{-1}X(q)
+\left(X(-q)^\dagger[M(-q)+i\omega]^{-1}X(-q)\right)^\mathsf{T}.
$$

In the rephased spin basis the Hamiltonian and flux operators are real, while Z is imaginary. Complex conjugation relates opposite momenta with an extra minus sign for Z. The static flux–Z terms cancel even when one excitation has matrix elements for both operators. Independent ±q solves at three and four cells reproduce the zero-frequency matrix within 10⁻⁸. At nonzero imaginary frequency this cancellation need not persist.

| Imaginary frequency, four cells, m = 1 | Absolute gradient–Z response | Absolute circulation–Z response |
|---:|---:|---:|
| 0 | <10⁻¹⁰ | <10⁻¹⁰ |
| 0.5 | 0.000106 | 0.10027 |
| 1 | 0.000118 | 0.12838 |
| 2 | 0.000054 | 0.08299 |

These are imaginary-frequency samples. A real-time resonance frequency cannot be read from their maximum. The saved pole matrix separately records the lowest transition's outer product.

## E. Size and rate tests

At g = 1 and first momentum the lowest odd level gives the following fractions of each probe's own total power. The fractions are separately normalised.

| Cells | Gap | Longitudinal | Circulation | Orientation |
|---:|---:|---:|---:|---:|
| 3 | 1.48232 | 0.000486% | 48.49% | 45.92% |
| 4 | 1.33248 | 0.001494% | 64.43% | 30.48% |
| 5 | 1.21791 | 0.005392% | 73.26% | 22.24% |

At m = 0 the gap is 0.91772, 0.91421 and 0.91272 respectively. Circulation carries about 88% of its own power there. The longitudinal overlap is numerically negligible. This resolves a puzzle from Phase 273, where the uniform rung probe missed the level. No gap closure was observed. The small longitudinal share at first momentum increases with size, so extrapolation to zero is unwarranted.

At four cells and m = 1, changing g from 0.5 to 1 to 1.5 moves the circulation share from 10.58% to 64.43% to 85.72% and orientation from 88.27% to 30.48% to 9.13%. At three cells, θ = 0 and g = 1, the first-momentum lowest mode costs 2 and carries essentially all orientation power with negligible flux. The mixing depends on the imposed phase and flip dynamics.

## F. Implications for the coupling

The finite system supports a mainly circulating mixed excitation. Its weak link to longitudinal density is relevant to identifying which observables can measure it. No symmetry established here sets the flux–orientation strength, induces a universal Coulomb coefficient or converts the model clock into a physical light-crossing time. There is no prediction for α.

As an additional static control, take neutral dipoles f and h supported on four distinct sites. The mixed energy fᵀKh cancels arbitrary diagonal site costs. We compared all 630 disjoint pairings with fᵀGh, using one orientation per dipole. A least-squares fit through zero gives a coefficient of −0.18432 and a residual RMS of 94.89% of the original RMS. These are dependent contrasts of one matrix. Site-specific diagonal terms alone cannot rescue a common graph Coulomb interaction.

A discriminating next calculation would locate the levels that carry the missing longitudinal power. Compare their spectral weights and gaps with those of the circulating mode at matched momenta.

## Reproduction

Run from the repository root with NumPy, SciPy, Matplotlib and the Phase 272 reference tables. The strip and five-cell block solves require substantial memory.

~~~powershell
$env:OPENBLAS_NUM_THREADS=1
python -B scripts/phase274strip.py
python -B scripts/phase274check.py
python -B scripts/phase274modes.py
python -B scripts/phase274frequency.py
python -B scripts/phase274plot.py
~~~

The three operator indices in matrix.csv and frequency.csv are 0 gradient, 1 circulation, 2 orientation. In matrix.csv forward is twice the positive-momentum resolvent at zero frequency, static includes both momentum directions, and pole is the lowest transition before energy division. In modes.csv step is θ in units of π/4. All energies are in model units. Solves used residual checks, not an extrapolation to infinite volume.
