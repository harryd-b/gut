# Phase 295 | Does the coupled dipole stop radiating?

[Registered tests](phase295-plan.md) · [Real scan](../data/phase295/scan.csv) · [Matching minima](../data/phase295/minima.csv) · [Real candidates](../data/phase295/candidates.csv) · [Outgoing poles](../data/phase295/poles.csv) · [Controls](../data/phase295/controls.csv)

**Result.** The lowest axial angular sector contains a narrow resonance that is predominantly massive. It leaks into both the electromagnetic and winding fields. No simultaneous radiation zero appeared in the tested band and backgrounds. The least leakage along this branch moves with gravity and does not determine the massless share.

![Boundary amplitudes, decay minima and partition of outgoing flux](../data/phase295/radiation.png)

## A. Dynamical axial dipole

Use the [Phase 282 action](phase282-results.md) and [Phase 294 rotation conventions](phase294-results.md). This is a linear reduction about the spherical, nonrotating branch A. Replace the winding azimuth by $\phi-\theta(t,r)$ and the metric azimuthal differential by $d\phi-\omega dt-\chi dr$. The three dipole orientations are equivalent by spherical symmetry. Define

$$g=\dot\theta-\omega,\quad k_r=\theta'-\chi,\quad E=\omega'-\dot\chi=\dot k_r-g',\qquad f=r\sin F,\quad b=AN.$$

Here f is a radial weight, distinct from the constant sigma-model scale. Write $a=(a_A,a_B)$ for the axial Maxwell and massive dipoles, $c=(\sqrt{s},\sqrt{1-s})$, $P=(c_A q,c_B(q+h))$, $Q=cq'$, $D=r^4/(4\kappa A)$ and $\mu=(0,1)$. A prime denotes radial derivative. With the common factor $1/(12\pi)$ suppressed the quadratic density is

$$D E^2+f^2g^2/b-b f^2 k_r^2+2a\cdot(Qg-PE)
+\sum_i[\dot a_i^2/b-b(a_i')^2-A(2/r^2+\mu_i^2)a_i^2].$$

The winding current has angular velocity $\dot\theta$. The electric background cross terms contain $\omega a_i'-\chi\dot a_i$. Integrating them by parts and including the temporal Proca mass term gives the displayed $-PE$ coupling. Setting time derivatives of the shift to zero and taking rigid rotation recovers the stationary form.

Introduce $H=DE-P\cdot a$. Replace the E terms by $2H(\dot k_r-g')-(H+P\cdot a)^2/D$. Integrating by parts gives $g=-b(H'+Q\cdot a)/f^2$ and $k_r=-\dot H/(bf^2)$. In optical distance $dx=dr/b$, define $X=H/f$ and $Y=(X,a_A,a_B)$. The reduced kinetic density is $|\dot Y|^2$. The stiffness density is

$$\mathcal V=\left|\frac{(fX)_x+bQ\cdot a}{f}\right|^2+
 \frac bD|fX+P\cdot a|^2+
 \sum_i\left[|(a_i)_x|^2+Ab(2/r^2+\mu_i^2)|a_i|^2\right].$$

These squares define the coupled eigenproblem $\mathcal K Y=\Omega^2Y$ by variation of the integrated stiffness. They include reciprocal dipole gravity without an independent gravitational radiation channel. They apply to the dynamical sector with regular centre and no imposed boundary rotation. The static collective rotation and its boundary angular momentum require separate treatment.

## B. Open channels and the test for cancellation

At large radius the winding weight falls as $1/r$ and the leading X derivative square gives a free asymptotic channel after integration by parts. The Maxwell field is also massless. For $0<\Omega<1$ both can radiate while the massive vector has an evanescent tail. Above one all three propagate. There is no independent tensor wave at angular degree one in this reduction. Higher degrees and polar modes are outside this calculation.

For a real frequency use outward loads with imaginary parts $k_i>0$ on propagating components and real negative logarithmic derivative on the closed component. The outgoing current is $\sum_i k_i|Y_i(R)|^2$. The channel powers add. Cancellation must occur **within each open amplitude**. A regular real homogeneous mode with no incoming wave must have all open amplitudes zero. Above threshold in the truncated model this also sets every outer momentum to zero and leaves only the trivial solution. Static and threshold cases are excluded.

## C. Match all three components

Use a uniform optical grid from radius 0.0001 to R with vanishing canonical values at the inner cutoff. Use differences of $fX$ on links, midpoint squares for the couplings and lumped kinetic weights. The outer load uses the local centrifugal and mass terms for the vectors and $i\Omega+f_x/f$ for X in its natural momentum. The outermost mixing and asymptotic corrections are approximated. Test R explicitly.

At a cut near 0.52 form the three-by-three inverse of the cut Green matrix M and the transfer T from cut values to exterior amplitudes. For any cut displacement v the required applied force is $Mv$. Without driving it must vanish. With K the diagonal matrix of open wavenumbers, verify

$$ (M^\dagger-M)/(2i)=T^\dagger K T.$$

Across 2,088 real evaluations the largest flux defect is $1.86\times10^{-12}$ and the largest transpose-symmetry error is $2.30\times10^{-12}$. The scan uses 0.005 spacing from 0.05 to 0.94 and 0.001 from 0.941 through 0.99, plus 1.05, 1.30 and 1.60. Each background includes a local refinement of the smallest singular value. The power columns in minima.csv index outgoing channel then unit cut component in X,A,B order.

At the baseline real minimum $\Omega=0.9872082$ the unit least-force vector still requires force norm 0.26346. The complex winding and Maxwell amplitudes are approximately $-0.0841+0.1167i$ and $0.2737+0.4084i$. For this cut and normalisation the [interference calculation](../data/phase295/interference.csv) gives coherent powers 1.26 and 1.96 times their respective sums of independent input powers. This particular forced response enhances both. Those ratios depend on the input basis and differ from the outgoing pole's flux partition.

## D. Independent search and positive control

To detect a mode even if it has a node at the cut, remove only the imaginary outgoing loads. Any non-radiating solution must solve this real auxiliary problem **and** have zero open boundary values. The remaining massive load adds a positive rank-one term $\sqrt{U_B(R)-\lambda}$ with $\lambda=\Omega^2$. Bracket each ordered eigenvalue using zero and $\sqrt{U_B(R)}$ loads. The ordered eigenvalues decrease or stay fixed with increasing $\lambda$ while the target increases. Check interlacing and solve each bracket by shifted inverse iteration. Use unit discrete kinetic norm.

At baseline spacing 0.04 and R = 60 there are 38 real candidates in the band. The smallest combined open boundary norm is 0.00557 near 0.987203. Across all coupled cases including exterior and grid controls the smallest is 0.00369. Candidate counts depend on the exterior radius. These auxiliary states are not 38 physical resonances.

For a positive control keep the equilibrium fixed and set the massive components of P and Q to zero. This artificial change isolates a bound massive dipole embedded in the open spectrum. The test recovers $\Omega=0.987176$ with open norm below $10^{-16}$ and damping consistent with zero. This demonstrates sensitivity to a true zero of the discrete problem. It is not a physical solution of the coupled model.

A separate complex outgoing solve on the full grid gives the finest baseline result at spacing 0.01 and R = 80,

$$\Omega\simeq0.98721056-i\,4.4566\times10^{-6}.$$

At this pole the massive component accounts for 99.92% of the finite-domain canonical squared norm. The outgoing current divides approximately **91.9% Maxwell and 8.1% winding**. The closed channel has a small reactive boundary correction at complex frequency. The amplitude falls by a factor e in about 35,255 oscillations, inferred from the pole. These are oscillations of a dipole, not revolutions of a geometric ray. The complex frequency was computed with the outgoing sheet convention $e^{-i\Omega t}$.

## E. Does a preferred share survive?

An exploratory bounded search tracks this pole over $0.236\le s\le0.260$. The optimisation seed and interval target this branch only. [Evaluation history](../data/phase295/continuation.csv) · [Minima](../data/phase295/least.csv)

| Gravity | Share at least damping | Minimum amplitude decay rate |
|---:|---:|---:|
| 0.1898 | 0.24008 | 4.371 × 10⁻⁶ |
| 0.1900 | 0.24250 | 4.446 × 10⁻⁶ |
| 0.1902 | 0.24491 | 4.522 × 10⁻⁶ |

The middle case moves from 0.242495 to 0.242503 on changing spacing and radius together from (0.04,60) to (0.02,80). The gravity dependence is much larger. At baseline gravity the decay improvement relative to $s=0.2375$ is about 0.2%. A shallow minimum of positive loss is not a cancellation condition. No measured alpha entered. The relation $\alpha_{\rm model}=s/(4\pi)$ remains dependent on the supplied vertex.

## F. Checks and limits

- The squared stiffness and positive kinetic form exclude negative squared frequencies for the conservative finite-energy axial problem with vanishing boundary terms. Outgoing flux permits decay. This gives no stability claim for other sectors or nonlinear evolution.
- Two complex-pole methods agree on damping to within $2\times10^{-7}$ relatively on the eight coupled scan backgrounds at identical discretisation. At the independently solved pole the cut matching residuals at radii 0.32, 0.52 and 1.20 are below $1.3\times10^{-5}$. Moving the cut does not change the global eigenproblem.
- At spacing 0.04, moving R from 40 to 80 changes baseline damping by less than 0.1%. At R = 80 halving spacing from 0.02 to 0.01 changes it by less than 0.008%. The outer loads approximate an infinite exterior. Accuracy of the least-leakage branch does not certify every frequency.
- Under $t'=3.7t$ the test scales the optical grid, loads and frequencies consistently. The restored frequency and damping agree to better than one part in a million. This checks metric clock normalisation and does not derive modular time.
- The real candidate check is for the finite discretisation at sampled backgrounds. A zero between parameter samples, near the excluded threshold, in another angular sector or in a changed theory remains possible.

**Next discriminating test.** At degree two the metric can carry an independent outgoing gravitational wave. Derive the axial quadrupole system with its constraint and evaluate each outgoing flux before any optimisation over the share. A further radiation channel adds a condition for exact cancellation.

## Reproduction

From the repository root with the Phase 294 Python dependencies installed, run

~~~powershell
$env:OPENBLAS_NUM_THREADS=1
foreach ($stage in "phase295","phase295spectral","phase295controls","phase295check") {
    python -B "scripts/$stage.py"
    if ($LASTEXITCODE) {throw $stage}
}
~~~

The analytic reduction and numerical tests are internal to this model and have not undergone independent peer review.
