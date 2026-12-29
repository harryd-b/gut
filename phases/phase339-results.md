# Phase 339 | Does restricted information behave like a slower clock?

[Plan](phase339-plan.md) · [Calculation](../scripts/phase339.py) · [Phase 338](phase338-results.md)

**[interpretation] Restricting a correlated state can change a modular clock. Even a perfect match between rescaled position correlations can conceal different responses to the same impulse.** The rate ratios of the neutral-core preparation do not reproduce its gravitational lapse.

![An entangled clock comparison and the independent gravitational test](../data/phase339/clocks.png)

The first two panels use an entangled control at squeeze 0.6. The third uses the neutral spatial profiles. No squeezing parameter was fitted to gravity.

## A. One preparation, three algebras

Use canonical fluctuations around the aligned angles of 333. Each of the ten factors has a position and conjugate momentum with unit commutator convention. These are local tangent coordinates. They omit global angle periodicity, the vector fields' own canonical pairs and nonlinear shape dynamics.

* Joint includes the ten pairs at radius r and ten more at 2r to represent the surroundings.
* Internal keeps the ten core pairs.
* Visible keeps six core pairs. If U has orthonormal columns spanning the row space of the balanced sign matrix S, they are $U^TQ,U^TP$. The four omitted pairs span the winding kernel.

Since $SUU^T=S$, all linear site angle readouts are retained. The conjugate momenta make this a canonical extension of the earlier readout. The internal and visible states are actual restrictions of the same joint state. Each shell comparison is a separate preparation. There is no global radial evolution in this construction.

## B. A geometry-dependent state without a fitted clock

The means are the profile angles and zero momenta. Recompute the isolated and coupled flat and gravitating profiles from 333. Concatenate their log-radius derivatives at r and 2r into g for each preparation separately. Start with a product Gaussian with covariance $\nu I$, $\nu>1/2$. Apply a shared random displacement of the mean along g with standard deviation w. This models linearised uncertainty in the scale of the profile. The resulting covariance is

$$
V=\operatorname{diag}(X,\nu I),\qquad X=\nu I+w^2gg^T .
$$

This classical mixture of displacements is separable. The entangled example in E is a separate control. Baseline $\nu=1,w=0.25$ are assumptions. Trials also include independent displacements with the same component variances, independent shells, and removal of correlations between visible, hidden and exterior blocks. That last control preserves the entire visible marginal. No mass, lapse or measured coupling enters the covariance.

## C. Compute the three generators

[proved] For each restriction diagonalise its X by an orthogonal transformation on both positions and momenta. For an eigenvalue x write $d=\sqrt{\nu x}$ and $a=\sqrt{x/\nu}$. Rescale the position by $1/\sqrt a$ and momentum by $\sqrt a$ to give covariance $d I$. The oscillator probabilities then form a geometric series with ratio $(d-1/2)/(d+1/2)$. Thus, up to a constant, the negative log state is

$$
K=\frac12\sum_j\omega_j(Q_j^2/a_j+a_jP_j^2),\qquad
\omega_j=2\operatorname{atanh}(1/(2d_j)).
$$

All variables here are centred. The code checks covariance stationarity for every generator and the impulse formula against matrix exponentiation. The calculation does not assume the modular parameter measures proper time.

## D. Compare the same observable

For a visible position $b^TQ$ use its normalised symmetrised autocorrelation. Its cosine weights in the eigenbasis are $x_j b_j^2/(b^TXb)$. The RMS frequency is the square root of the negative second derivative at zero. Embed each b unchanged into the larger systems.

[interpretation] At radius 0.4 in the flat combined state, the projected primary rates are 1.053958 joint, 1.053699 internal and 1.053466 visible. The following [controls](../data/phase339/controls.csv) compare the joint and visible versions of each probe. The last column gives the maximum absolute correlation difference after forcing equal initial curvature over two unperturbed periods.

| Visible probe | Visible / joint rate | Remaining difference |
|---|---:|---:|
| Projected primary | 0.999533 | 0.09138 |
| Projected second factor | 0.999949 | 0.01054 |
| Second direction orthogonalised against primary | 1.000000 | below 1e-12 |

With zero scale uncertainty all rates agree. Removing the cross-block correlations restores equality while preserving the visible state. At width 0.5 the primary ratio falls to 0.995698 and its remaining difference rises to 0.580. The [curves](../data/phase339/correlations.csv) show why a single frequency summary is insufficient.

## E. An exact obstruction and a deceptive clock match

[proved] In a finite canonical Gaussian system split the coordinates into visible and discarded pairs. Let the quadratic generator have matrix G and write the equations as $\dot R=JG R$. Exact agreement of the full visible canonical evolution with the marginal modular evolution up to a constant rate requires no discarded operators in the visible equations. Thus $J_v G_{vh}=0$. Invertibility of $J_v$ gives $G_{vh}=0$. Symmetry removes the reverse coupling too. The centred generator separates, so the state factorises across that cut. Taking the marginal then returns precisely the visible term of K up to a constant. For nontrivial flow the rate factor is one.

This statement requires agreement of the entire canonical flow. A single measured signal can rescale exactly. The baseline flat joint generator sends about 1.86% of its visible coefficient derivative norm outside the visible subspace at radius 0.4, using the chosen coordinates and Frobenius norm. This diagnostic is basis-dependent under canonical squeezes.

[proved] To illustrate the distinction, pair each visible oscillator with an exterior partner. Squeeze their positions by a symmetric matrix with diagonal $\cosh a$ and off-diagonal $\sinh a$, and momenta by its inverse. Set the unsqueezed variance to $\nu=1.5/\cosh(2a)$ so the local covariance remains $1.5 I$ for every trial. The local gap is $\log 2$ and the joint gap is $2\operatorname{atanh}(1/(2\nu))$. At matched phase $\phi$ the two normalised position correlations are both $\cos\phi$. For a unit kick to the same visible momentum the position responses are

$$
R_{\rm visible}=\sin\phi,\qquad
R_{\rm joint}=\cosh(2a)\sin\phi .
$$

At a of 0.6, the [rate ratio](../data/phase339/pairs.csv) is 0.496015 and the response gain is 1.810656. The [matched curves](../data/phase339/matched.csv) verify both formulas. Reversing the exterior momentum gives a partial-transpose uncertainty matrix with minimum eigenvalue −0.25048. This certifies entanglement because transposing one factor of a separable mixture preserves positivity. Smaller squeezes also change the rates before that witness becomes negative. The example demonstrates a possible clock reading under a chosen preparation, with no unique prediction for its value.

## F. Gravitational comparison

[interpretation] The [shell scan](../data/phase339/shells.csv) tests the specific identification of visible / joint rate with the static lapse relative to infinity. At radius 0.4 for the combined branch the results are

| Gravity | Metric lapse | Visible / internal | Visible / joint |
|---|---:|---:|---:|
| 0 | 1.000000 | 0.999779 | 0.999533 |
| 0.05 | 0.851647 | 0.999704 | 0.999434 |
| 0.10 | 0.696242 | 0.999595 | 0.999312 |

A discrepancy is present in flat space and the response to gravity is far too small. The exterior shell at 2r is not an asymptotic observer. No law in the construction identifies its joint modular parameter with time at infinity. This is a failed candidate identification, not a general exclusion of emergent gravity.

## G. Withhold the secondary profiles

Prepare the isolated primary on both shells with secondary means and profile derivatives zero. Apply a unit primary momentum impulse. The [response table](../data/phase339/kick.csv) records actual joint components and, separately, the visible response between projected primary and secondary vectors.

* With shared scale uncertainty, the actual secondary response stays below $10^{-12}$. The covariance includes no drive connecting the primary to a secondary.
* With all displacement noise off, the projected cross signal still reaches 1/6 because the projected coordinate vectors have nonzero overlap. The true secondary response is zero.
* In an extra control distribute each shell's primary displacement along $(S^TS/12)e_1$. The actual secondary peak magnitude is 0.244 over the sampled interval. This control explicitly adds correlations. It imports no target H but supplies a mixing rule.

Switching off this mixing tests a preparation choice. The canonical probe has no dynamical Proca field and cannot reproduce the massive-interaction switch of 337. Actual induction under that action remains open.

## H. Consequences and next test

A restricted clock can look slower to a selected observer. A universal change of time units fails the canonical closure test. These results leave the electromagnetic normalisation and alpha undetermined.

[conjecture] Next derive the fluctuation covariance from a specified preparation of the constrained field theory with its longitudinal vector modes. Use a larger outer region and verify convergence as it grows. Test the response to a local primary impulse with the secondary target withheld, repeat with the massive interaction removed, and compare the same local clock against an independently propagated signal. Report the dependence on the state preparation separately from the geometry.

Run **python -B scripts/phase339.py** with the Phase 338 dependencies. The four baseline numerical tables reproduced byte for byte. The paired control also checks analytic formulas against matrix exponentials.
