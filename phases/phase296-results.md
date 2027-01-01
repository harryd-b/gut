# Phase 296 | Does the axial quadrupole stop radiating?

[Plan](phase296-plan.md) · [Real candidates](../data/phase296/candidates.csv) · [Channel amplitudes](../data/phase296/survey.csv) · [Poles](../data/phase296/poles.csv) · [Refined coupling scan](../data/phase296/fine.csv)

**Result.** In this linear model a very narrow massive-vector resonance radiates predominantly through the metric. Its radial density peaks near 28.6, far outside the stable light ring at 0.483. Coupling to the inner region strongly affects the leakage. No tested pair of gravity and massless share cancels all three outgoing channels.

![Quadrupole profile, channel current and refined grid](../data/phase296/quadrupole.png)

## A. Odd angular degree two

Use the [Phase 282 action](phase282-results.md) on the static branch A with $b=AN$, $\nu^2=Ab$ and optical coordinate $dx=dr/b$. All frequencies are in units of the asymptotic massive pole. Below, a prime denotes an x derivative. Use a divergence-free vector harmonic S on the unit two-sphere and suppress its common squared norm. Write $L=\ell(\ell+1)=6$, $\lambda=L-2=4$. Fix the odd angular tensor perturbation to zero. The angular metric shifts are $-\omega S\,dt-\chi S\,dx$. The hedgehog is displaced along the area-preserving flow $-\theta S$. The two axial covariant vector perturbations have coefficients $-a_i/(4\pi)$.

The integrated squared symmetrised derivative of S is $\lambda/2$ times its norm, by integration by parts on the unit sphere. The antisymmetric derivative gives the vector potential factor L. In the winding action the angular gradient Hessian subtracts the target sphere Ricci term from the rough Laplacian, giving $\lambda$. The angular shear of the metric adds a shift term proportional to $\lambda$ that vanishes for rigid dipole rotations. This is the degree of freedom missing from the [Phase 295 dipole](phase295-results.md).

Set $f=r\sin F$, $c=(\sqrt{s},\sqrt{1-s})$, $P=(c_A q,c_B(q+h))$, $Q=cq'$, $d=r^4/(4\kappa Ab)$, $J=\lambda r^2/(4\kappa)$, $E=\omega'-\dot\chi$. The symbols f and J are local weights. The quadratic density in $(t,x)$, up to a common positive constant and boundary terms, is

$$
dE^2+J(\omega^2-\chi^2)+f^2[(\dot\theta-\omega)^2-(\theta'-\chi)^2-\lambda\nu^2\theta^2/r^2]
+2a\cdot[Q(\dot\theta-\omega)-PE]
+\sum_i[\dot a_i^2-a_i'^2-\nu^2(L/r^2+\mu_i^2)a_i^2].
$$

Here $\mu_A=0,\mu_B=1$. The degree current has angular velocity $\dot\theta S$ and its density has no first-order change because the displacement is divergence free. The background electric and Proca mass terms combine as in Phase 295. This is one parity sector, with all azimuthal orientations equivalent on the spherical background.

## B. Eliminate the constraints and keep reciprocal couplings

Introduce $H=dE-P\cdot a$. The shift equations after integration by parts give

$$
M=J+f^2,\qquad M\omega=f^2\dot\theta+H'+Q\cdot a,\qquad
M\chi=f^2\theta'+\dot H.
$$

Put $\rho=f^2/M$, $W=f\sqrt{1-\rho}$, $G=H/\sqrt M$, $Y=W\theta$. The reduced kinetic density is the sum of canonical velocity squares plus a term linear in the winding velocity,

$$
2\dot Y\,[\rho'\sqrt M G+(1-\rho)Q\cdot a]/W.
$$

The $\rho'$ term follows by integrating the difference $2\rho(\dot H\theta'-H'\dot\theta)$. The spatial stiffness is the sum

$$
\frac{|(\sqrt M G)'+Q\cdot a|^2}{M}
+\frac{|\sqrt M G+P\cdot a|^2}{d}
+W^2|(Y/W)'|^2
+\frac{\lambda\nu^2 M}{r^2 J}|Y|^2
+\sum_i[|a_i'|^2+\nu^2(L/r^2+\mu_i^2)|a_i|^2].
$$

Two consistency checks constrain the signs and normalisation.

- Setting $\lambda=0$ **before** normalising Y removes its independent kinetic term. Deleting the redundant block gives exactly the Phase 295 bulk dipole stiffness on identical grids.
- In vacuum $M=J$, $b=N=1-D/r$. Expanding the G derivative square gives $(N/r)^2-(N/r)'$. Adding $\lambda N/r^2$ yields the odd gravitational potential $N(6/r^2-3D/r^3)$. The implementation checks this identity at 300 radii.

## C. Outgoing flux

Use $e^{-i\Omega t}$ and rotate the harmonic winding amplitude by $-i$ to obtain the real symmetric pencil $K+\Omega C-\Omega^2 M_d$ before exterior loads. $M_d$ is the lumped grid mass, distinct from M. C links Y to the other three components with equal transpose entries. Amplitudes in the tables use this phase convention.

Discretise derivative squares on optical links, use midpoint potentials and diagonal quadrature for the velocity coupling. Set the regular fields to zero at radius 0.0001. Continue the nonlinear equilibrium boundary-value solve for radii beyond 80. At R use local outgoing wavenumbers $\sqrt{\Omega^2-\nu^2(L/R^2+\mu_i^2)}$ and the real momentum offsets from the G and Y derivative squares. Use a negative real logarithmic derivative on the closed massive component. These are finite-radius approximations.

Below frequency one, gravity, winding and Maxwell propagate. The massive channel is evanescent at infinity. For real frequency the outgoing current is the sum of positive wavenumbers times squared outgoing amplitudes. A zero needs every open amplitude to vanish. Above one all four are open. At the sampled above-threshold frequencies 1.05, 1.3 and 1.6 there is no closed channel to carry a nonzero solution with all exterior values and momenta zero.

For a cut near 0.52, form inverse cut Green matrix D and transfer T to the exterior. Across 1,007 evaluations the maximum norm of $(D^\dagger-D)/(2i)-T^\dagger\operatorname{diag}(\mathrm{Im}\,z)T$ was below $6.0\times10^{-13}$ for exterior loads z. The survey uses the least-force unit cut vector. Its forced amplitudes differ from the free outgoing pole.

At the finest baseline pole ($s=0.2375,\kappa=0.19$, optical step 0.01, R = 140),

$$\Omega\simeq0.99487606-i\,1.9722\times10^{-9}.$$

| Open channel | Fraction of outgoing current |
|---|---:|
| Gravitational | 98.334% |
| Electromagnetic | 1.615% |
| Winding | 0.051% |

The closed vector contributes a small reactive correction in the complex-frequency balance. The open fractions use only the three positive currents. The amplitude e-folding time corresponds to about **80.3 million oscillations**, inferred from the pole. This is a linear-model estimate, without a time integration over that lifetime.

## D. Search for simultaneous cancellation

A non-radiating solution must solve the real problem with the imaginary open loads removed and must have zero open boundary values. Eliminate the frequency-linear term for this auxiliary search. In mass-normalised coordinates let Z contain G,A,B and let $K_Y=LL^T$ be the Cholesky factorisation of the winding block (L here denotes a matrix). If the off-diagonal coupling is $\Omega C_{YZ}$, substitute $Y=(Ly+C_{YZ}Z)/\Omega$. The stiffness becomes the Z stiffness plus the square $|Ly+C_{YZ}Z|^2$ with ordinary spectral parameter $\Omega^2$. The closed-channel exterior term remains a decreasing rank-one load. At fixed trial frequency its ordered eigenvalues are bracketed by the zero and maximum closed loads. Refine each crossing, reconstruct Y and test the original pencil.

The 19 runs include 15 coupled parameter points, three additional mesh or exterior cases and one deliberately disconnected control. In the band 0.05–0.995 they yield 1,789 auxiliary candidates including repeats. At the baseline search grid there are 93. The largest original-equation residual is below $4.7\times10^{-9}$. The smallest combined open trace norm among coupled cases is $8.47\times10^{-5}$ with unit discrete kinetic norm. Trace size depends on the exterior. These auxiliary states are not a count of physical resonances.

Removing the massive entries of P and Q while retaining the background produces a control with open norm below $5\times10^{-18}$ and damping consistent with zero. Independently solve the original complex four-field pencil near the most massive auxiliary candidate. The signed flux balance includes the term $-\langle C\rangle$ in the derivative of the pencil. Its maximum absolute mismatch across the 19 cases is below $7.5\times10^{-16}$. No coupled real zero was found on the sampled backgrounds.

## E. Joint selection and location of the mode

The refined 15-point grid at optical step 0.02 and R = 140 gives the following amplitude decay rates in units of $10^{-9}$.

| Share | κ = 0.1898 | κ = 0.1900 | κ = 0.1902 |
|---:|---:|---:|---:|
| 0.2360 | 1.9598 | 1.9599 | 1.9591 |
| 0.2375 | 1.9709 | 1.9717 | 1.9717 |
| 0.2400 | 1.9887 | 1.9904 | 1.9914 |
| 0.2500 | 2.0525 | 2.0566 | 2.0604 |
| 0.2600 | 2.1090 | 2.1146 | 2.1200 |

Loss increases with share at every sampled gravity. The smallest value is on the grid boundary. The small differences across gravity at low share are comparable to numerical sensitivity. Neither a preferred gravity nor a unique share follows. The model still supplies $\alpha_{\rm model}=s/(4\pi)$ through its source. No observed alpha was used.

**Exploratory localisation check.** The [radial profile](../data/phase296/profile.csv) peaks at radius 28.64 in squared massive amplitude per unit radius. The median canonical norm radius is 31.95. Only 0.63% of the finite-domain canonical squared norm lies inside radius 10. These are profile diagnostics, not normalised global probabilities. In the far field the leading massive potential is $1-D/r+6/r^2$ with $D\simeq0.59718$. Its lowest radial solution proportional to $r^3e^{-Dr/6}$ estimates frequency $\sqrt{1-(D/6)^2}=0.99503$ and peak $18/D=30.14$. This explains the approximate scale without using the light-ring period. The tail estimate drops curvature corrections and all mode mixing.

To separate binding from leakage, smoothly retain only the off-diagonal B couplings inside or outside selected radii using complementary tanh windows of width parameter 0.1 times the radius. Keep the equilibrium and diagonal terms fixed. Retaining the inner couplings through radius 6 gives 101.6% of the original decay rate and changes the real frequency by $7.1\times10^{-12}$. Retaining only the outer couplings gives about 0.0063% of the decay rate. These artificial [window tests](../data/phase296/windows.csv) interfere coherently and their powers need not add. They support an exterior bound profile leaking through its small inner overlap.

## F. Stability, warping and limits

- The velocity-linear term cancels from the conserved bulk energy. The remaining canonical kinetic and stiffness squares are nonnegative on a regular static background. This excludes a negative-energy growth mechanism in the conservative linear odd sector with vanishing boundary terms. It does not establish nonlinear or polar stability.
- The full equilibrium lapse and optical distance enter throughout. The local frequency at the stable ring is about 2.803 versus 0.99488 at infinity. The local damping scales by the same reciprocal lapse. Rescaling coordinate time by 3.7 restores the complex pole after unit conversion to better than one part per million in damping. These are stationary metric clocks. Time-dependent pumping and the identification with modular time remain separate questions.
- In the [controls](../data/phase296/controls.csv), halving the optical spacing from 0.02 to 0.01 at R = 140 changes damping by about 0.0245%. Moving R from 140 to 180 at spacing 0.02 changes it by about 0.0067%. Refining the full parameter grid changes damping by at most 0.53%. These checks concern the tracked pole and cannot certify every possible mode.
- This is an internal linear model calculation. The grid leaves gaps in parameter space and does not resolve the entire threshold spectrum. Finite boundary conditions, higher angular degrees, the opposite parity and nonlinear backreaction remain limitations.

**Next discriminating test.** Search for modes with substantial support inside the light-ring region. Compare their response to changes of the core at fixed exterior mass with the distant massive mode as a control. This would test whether the resonance contains independent information about the source overlap.

## Reproduction

From the repository root with the Phase 295 dependencies installed, run

~~~powershell
$env:OPENBLAS_NUM_THREADS=1
foreach ($stage in "search","controls","check") {
    python -B "scripts/phase296$stage.py"
    if ($LASTEXITCODE) {throw $stage}
}
~~~

The search and control scripts import the operator in scripts/phase296.py. The check stage generates the figure and the window diagnostics.
