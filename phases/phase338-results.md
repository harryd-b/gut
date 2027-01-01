# Phase 338 | Can the neutral geometry determine its own clock?

[Plan](phase338-plan.md) · [Calculation](../scripts/phase338.py) · [Phase 337](phase337-results.md)

**[interpretation] The Phase 332 state loses information needed to distinguish different masses. The geometry also permits more than one modular spectrum.** A modular response exists, but this encoding supplies neither an intrinsic mass clock nor the induction mechanism observed in static minimisation.

![Mass and modular ratios, and the factor response at fixed state distance](../data/phase338/modular.png)

## A. Encode the geometry and test what survives

Use the [Phase 337 profiles](../data/phase337/profile.csv) for the combined flat core. Reconstruct the small secondary angles from the projected radial vectors by arcsine with the sign convention of 334. This models their aligned radial part. Recompute the isolated profile and the curved branches with the 333 boundary conditions. Work at each radius separately along one spatial direction. No correlations between radial shells are supplied.

Let S contain the ten balanced columns, f the factor angles and $\theta=S f$. For $X(\theta)=\cos\theta\,\Gamma_0+\sin\theta\,\Gamma_1$ use the [332](phase332-results.md) state on the twelve-site direct sum,

$$
\rho=\frac{I+q\bigoplus_i X(\theta_i)+t A\otimes I_4}{48}.
$$

Here A is the site adjacency. The baseline uses contrast 0.5 and hopping 0 or 0.025. All sampled states are positive definite and trace one. Conditioning on a site removes the hopping term. This is a chosen map from classical profiles to states. No energy has been exponentiated to define it.

[proved] S has rank six. For the exact aligned 333 branch, let $c=\mathrm{sign}(S^TS e_1)$. Since $Sc=4Se_1$, the two profiles

$$
f=Fe_1+H(c-e_1),\qquad f'=(F+3H)e_1
$$

give identical site products at every point. The second has all nine secondary angles zero. It is a comparison configuration, distinct from the stationary isolated solution used for the clock test.

The vector energies agree. The flat mass difference from product stiffness with $T=F+3H$ is

$$
M[f']-M[f]=\frac1{8\pi}\int dr\,
\left[r^2(T_r^2-F_r^2-9H_r^2)+2(\sin^2 T-\sin^2 F-9\sin^2 H)\right].
$$

[interpretation] [Numerical quadrature](../data/phase338/alias.csv) on the 333 domain gives +0.01396375. The masses are about 0.156842 and 0.142878. Both states have identical K for the same q,t. This disproves recovery of the mass functional from these site data on the whole configuration space. It does not compare two stationary solutions.

## B. Modular generators and an independent ambiguity

Compute $K=V\,\mathrm{diag}(-\log p_m)V^\dagger$ from the eigenpairs of each state. Check stationarity and [off-site matrix elements](../data/phase338/generators.csv). At zero hopping every local transverse tangent has gap $2\operatorname{atanh}q$ by [307](phase307-results.md). Orientation changes the eigenvectors but leaves this gap fixed.

[proved] Even fixing every local Clifford-vector expectation leaves a freedom. In one four-dimensional block set $C=i\Gamma_2\Gamma_3$ and $\rho_h=(I+qX+hC)/4$. C commutes with X and the angular tangent and is trace-orthogonal to every Clifford vector. For $|h|+q<1$ these are faithful states with identical vector data. In the two C sectors the gaps are

$$
\Delta_\pm=2\operatorname{atanh}\left(\frac{q}{1\pm h}\right).
$$

At fixed $q=0.5$, changing h from 0 to 0.4 changes the [tangent RMS gap](../data/phase338/hidden.csv) from 1.09861 to 1.45458. A preparation rule fixing the remaining observables would remove this particular freedom. The classical vectors alone do not supply one.

## C. Which frequencies does each angle see?

For angle a use $B_a=\bigoplus_i S_{ia}X'(\theta_i)$. In the modular eigenbasis the symmetrised correlation has weights

$$
w^a_{mn}=(p_m+p_n)|(V^\dagger B_a V)_{mn}|^2/2,\qquad
\omega_{mn}=|\log p_m-\log p_n|.
$$

The weights sum to one since $B_a^2=I$. Define $\Omega_a=(\sum w^a_{mn}\omega_{mn}^2)^{1/2}$ including any zero-frequency weight. This measures short-time correlation curvature. It is a candidate diagnostic, not a proven proper frequency. [Positive spectral lines](../data/phase338/lines.csv) at radius 0.4 merge gaps rounded to ten decimals and omit lines with all weights below $10^{-11}$.

## D. Common scale and harmonic test

At t zero the only positive frequency is $\log 3$ for q of 0.5 even when the secondary fields are absent. The common scale is built into the chosen contrast. The ten tangents span only six directions.

At hopping 0.025 the combined profile at radius 0.4 has 124 positive lines above mean weight $10^{-6}$. The exact aligned 333 control gives 88. Small splittings change counts substantially. For each trial, assign the strongest line an integer from 1 to 12, derive the candidate fundamental and assign each other retained line its nearest harmonic in that range. The lowest relative weighted RMS residual is 2.78% for the projected 337 profile and 2.78% for the aligned control. This bounded test finds no exact low-order ladder. It excludes neither other constructions nor approximate higher-order fits. See [shell diagnostics](../data/phase338/shells.csv).

## E. Independent comparison with mass

Use the primary RMS at radius 0.4 and its arithmetic mean on 31 equally spaced log radii from 0.1 to 2. The mass comparator comes separately from [333](../data/phase333/cores.csv). With q of 0.5 and hopping 0.025 the [ratios](../data/phase338/comparison.csv) are

| Gravity | Combined / isolated mass | Single shell RMS ratio | Mean RMS ratio | Mean lapse-weighted ratio |
|---:|---:|---:|---:|---:|
| 0 | 0.915360 | 0.999655 | 0.999732 | 0.999732 |
| 0.05 | 0.925241 | 0.999672 | 0.999753 | 1.015864 |
| 0.10 | 0.935834 | 0.999654 | 0.999771 | 1.036441 |

Flat mean ratios across the five contrast and hopping choices range from 0.998606 to 1. A shared conversion factor cancels from these ratios. The proposed mass identification fails this test. The restricted isolated core is a comparison preparation with a nonzero normal force.

## F. Does temporal warping synchronise the modes?

[interpretation] Assume provisionally a universal conversion from modular parameter to local proper time. Then a static observer at infinity assigns rate $A_{\rm lapse}\sqrt{1-C}\,\Omega_a$. At gravity 0.10 the combined [coefficient of variation](../data/phase338/clocks.csv) across radii and factors rises from 0.201% to 12.03%. Dividing by the lapse instead gives 11.04%. At one radius multiplying every factor by the same lapse leaves relative rates exactly unchanged. No independent factor lapses were derived. These are geometric comparisons on a recomputed background, without a modular derivation of the metric or an evolution law coupling shells.

## G. Does the reference flow regenerate the secondary fields?

[proved] Evolve the isolated preparation $\sigma$ at radius 0.4 by $U=\exp(-iK_\rho s)$ using the coupled reference state. Since U commutes with the reference,

$$
\|U\sigma U^\dagger-\rho\|_2=\|\sigma-\rho\|_2
$$

for the Hilbert–Schmidt norm. This holds for every modular time. A nontrivial signal in one observable can coexist with exactly constant full-state distance. With the isolated reference the isolated state stays fixed.

To see an individual secondary, extend the encoding to ten separate four-dimensional blocks with angles f, equal weights and zero hopping. For secondary angle H initially zero and with reference value H, its vector expectation divided by the target is $\cos H[1-\cos(s\log 3)]$. It reaches about 1.978, then returns to zero after one period. The generator already contains H. Removing the primary block would leave this secondary oscillation unchanged, so the signal cannot demonstrate induction by the primary.

The [trajectory](../data/phase338/flow.csv) and [return checks](../data/phase338/return.csv) verify the distance identity to $10^{-11}$ through two baseline periods. Hopping can spoil periodic return while preserving the same distance. Local relaxation in a larger system with unobserved degrees of freedom remains possible.

## H. Implications for interaction strength

This neutral one-core encoding has no independently derived two-charge state, photon normalisation or causal clock. Changing the photon vertex leaves the exactly balanced background photon source zero. The data do not determine alpha. The two obstructions in A and B run in opposite directions. The readout can discard physically costly geometry, and a fixed visible geometry can admit multiple modular generators.

[conjecture] Next build a state preparation that records individual factors and their conjugate momenta and couples a core region to its exterior. Prepare the exterior independently of the desired final H. Test whether a primary perturbation changes a secondary observable when the secondary target is withheld, compare with the massive interaction removed, and account for outgoing energy. Only a reduced core should be tested for relaxation under closed unitary evolution.

Run **python -B scripts/phase338.py** from the repository root with NumPy 2, SciPy, Matplotlib and the previous phase dependencies.
