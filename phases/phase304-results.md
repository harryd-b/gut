# Phase 304 | Which part of the excitation moves?

[Plan](phase304-plan.md) · [Run diagnostics](../data/phase304/runs.csv) · [Trajectories](../data/phase304/paths.csv) · [Block velocities](../data/phase304/windows.csv)

**Result.** In the loop, the winding core and the concentration of energy migrate together. The velocity changes substantially over time and the integrated energy current points the other way. This is compatible with a moving concentration and compensating transport elsewhere on the loop. It does not establish a freely translating isolated particle. Separately, coherent external forcing of the original spherical perturbation operators produces a phase-dependent axial Maxwell flux.

![Core and energy diagnostics, spatial phase scan and electromagnetic radiation](../data/phase304/centres.png)

## A. Follow the internal pulse for ten times longer

Use the [Phase 303](phase303-results.md) length-32 winding loop and its mixed core pulse, with clock coupling 0.05, screening mass 0.6, carrier 4 and amplitude 0.12. The initial lapse and angle are at equilibrium. The initial clock momentum is zero. Subtract a multiple of the pulse window to make the angle momentum orthogonal to the equilibrium angle gradient T. This sets both total momentum and projected velocity to zero up to rounding. All lengths and times are model units.

The 440-unit grid-16 regression reproduces the previous endpoint within $10^{-10}$. For time 4400, use spatial step $1/n$ and RK4 time step $1/(2n)$, then halve the time step at n = 32.

| n | Time step | Translation projection at 4400 | Relative energy range |
|---:|---:|---:|---:|
| 16 | 1/32 | −0.039870 | 7.41 × 10⁻⁶ |
| 24 | 1/48 | −0.040289 | 9.50 × 10⁻⁷ |
| 32 | 1/64 | −0.040159 | 4.16 × 10⁻⁷ |
| 32 | 1/128 | −0.040158 | 1.31 × 10⁻⁸ |

For the last run the absolute total momentum drift stays below $4.0\times10^{-8}$. This limits the size of any numerical momentum gain. The maximum motion is still a small fraction of a core width.

## B. Sustained displacement versus beating

Extend two grids to 13,200 as a follow-up. Every one of the thirty 440-unit changes in projected position is negative on each grid. On grid 24 the first window velocity is −1.73 millionths, the fastest is −13.63 millionths and the last is −2.22 millionths. The final projections are −0.09050 and −0.09533 for grids 16 and 24. The 5% endpoint difference and relative energy ranges of $2.18\times10^{-5}$ and $5.44\times10^{-6}$ make the late values less precise. The extended runs resolve a slowdown. They do not exclude a beat longer than this observation, a later reversal or slow numerical drift. The block result concerns average motion, not the instantaneous velocity sign.

## C. Four positions and a transport diagnostic

The refined 4400 run gives the following changes.

| Observable | Change |
|---|---:|
| Phase 301 kinetic translation projection | −0.040158 |
| Unique upward angle crossing at π | −0.042301 |
| Local winding moment | −0.040577 |
| Circular centre of total energy | −0.040135 |
| Time-integrated energy current divided by energy | +0.010565 |

The winding moment uses $(1-\cos f)f_x$ tapered linearly from radius 5 to 6. The circular centre is the argument of $\int e(x)e^{2\pi ix/32}dx$ divided by $2\pi/32$, where e includes the full clock energy. Its normalised first Fourier magnitude stays above 0.98. This makes the position well defined but strongly weighted toward the core. Agreement of several definitions makes oscillation of one field crossing an inadequate explanation.

The continuum energy equation gives $e_t=-J_x$ with $J=-\nu^2 p f_x-w\ell_x/g$. In contrast, the conserved momentum density is $-p f_x-w\ell_x/g$. The local lapse $\nu$ permits these integrals to differ. The circular centre samples the current with a cosine weight relative to its centre, divided by the first moment magnitude. The unweighted current integral tracks circulation, not displacement of an unwrapped centre of mass. On a loop a translating pattern can coexist with a uniform current. These measurements do not identify a rigid boost of all material.

**Additional control.** The original pulse has initial $P\simeq0$ but $\int J/E=+0.000384$. Remove also the projection on $N^2T$ at fixed zero momentum with a windowed two-constraint subtraction and restore the original pulse energy. Here N is equilibrium lapse. The initial current and momentum then vanish within $10^{-14}$. At 4400 the projection is +0.00818 on grid 16 and +0.00781 on grid 24. On grid 24 the winding and energy centres shift +0.00787 and +0.00795. Integrated current is −0.00251. Changing the pulse shape also changes its spectrum. This control demonstrates motion without a net initial current, not that subtracting the current alone reverses the motion.

## D. Identify the interfering components

Launch a windowed $\sin(kx+\theta)$ with the same momentum projection removed, using the original normalisation at 45 degrees. This is a **spatial** mixture of odd and even parts. At time 440 on grid 16 the pure odd pulse gives zero motion to numerical precision and the even pulse gives +0.0000262. The 45 and −45 degree mixtures give −0.000782 and +0.000782. Reflection symmetry predicts this last pair. Reversing the full pulse instead changes the size slightly through the polarity-dependent terms of Phase 303.

At carriers 2, 3, 4, 5 and 6, the corresponding projections in millionths are −1962, −1996, −782, −97 and +9. The runs hold the input scale fixed, not injected energy. Carrier 6 does not have a robust direction across centre definitions. These are transient responses to finite packets. They do not identify a single resonant eigenmode.

## E. Derive a phase-sensitive launch law

Differentiate the exact Phase 302 projected momentum identity at launch, when only p is perturbed. The only surviving term is $\int p(Np)_x dx$. By periodicity,

$$
M\ddot Q(0)=\tfrac12\int N_x p^2\,dx .
$$

Since $N_x$ is odd, the squared odd and even parts integrate to zero separately. For $p=p_o\cos\theta+p_e\sin\theta$ this leaves $\frac12\sin(2\theta)\int N_x p_o p_e\,dx$. The sine curve in the figure is scaled for visual comparison at 440. The exact formula is for the initial acceleration only.

On the grid-64 equilibrium the reference acceleration is $-2.048\times10^{-6}$. Expanding p through Fourier index 80 reproduces this overlap to better than one part per million. The largest [individual sine/cosine terms](../data/phase304/harmonics.csv) include indices (19,21), (20,22) and (22,20), the last with opposite sign. These are spatial Fourier indices, not the spherical multipoles below. At g = 0, 0.025, 0.05 and 0.075 the 440-unit displacements in millionths are +29, −1094, −782 and −69. The dependence is nonmonotone and changes the resting profile too.

## F. Coherently drive the spherical sectors

Use the [Phase 295 dipole](phase295-results.md) and [Phase 296 quadrupole](phase296-results.md) banded operators at share 0.2375 and gravity 0.19. Use unit-normalised axisymmetric vector harmonics in the Phase 303 orientation. Give each canonical massive-vector channel the same external Gaussian force in radius, centred at 0.52 with width 0.1 and normalised to unit sum on the common optical grid. There is no direct Maxwell forcing. Solve both loaded systems at 121 frequencies from 0.36 to 0.84. The time convention is $e^{-i\omega t}$. The quadrupole basis rotation concerns winding only.

Use a Gaussian spectral **power** envelope centred at 0.60, widths 0.04 and 0.08, truncated to that band. This deliberately avoids the near-threshold narrow poles. These are forced linear perturbations on the self-gravitating background, not a spontaneous continuation of the loop pulse.

## G. Radiated momentum and compensation

The [complex outgoing Maxwell amplitudes](../data/phase304/spectra.csv) A and B include the factor $\sqrt{\omega k_{\rm out}}$ for each radial power. For spectral weight W define $C=\int W A^* B\,d\omega$ and $E_{\rm EM}=\int W(|A|^2+|B|^2)d\omega$. With quadrupole drive phase δ relative to the dipole, the Phase 303 angular integral gives the far-zone estimate

$$
\frac{P_z^{\rm EM}}{E_{\rm EM}}
=\frac{2\operatorname{Re}(e^{i\delta}C)}{\sqrt5 E_{\rm EM}} .
$$

At radius 80 and optical step 0.01 the [flux scan](../data/phase304/flux.csv) gives these ratios in units with c = 1.

| Drive phase | Width 0.04 | Width 0.08 |
|---|---:|---:|
| 0° | +0.00045 | +0.00133 |
| 90° | −0.03072 | −0.03452 |
| 180° | −0.00045 | −0.00133 |
| 270° | +0.03072 | +0.03452 |

The two responses acquire a relative lag close to a quarter cycle. For width 0.08 at 90 degrees the rest of a closed combined system must carry **+0.03452 per unit outgoing Maxwell energy** to balance that channel. Maxwell accounts for about 23% of the computed outgoing energy, so this is +0.00794 per unit summed outgoing energy. These are momentum balances. The drive can supply momentum and other fields can radiate it. The calculation does not determine the isolated core's recoil velocity.

At width 0.08 the maximum ratio over phase changes from 0.034537 to 0.034544 as radius increases from 40 to 80 at step 0.02. Halving that step at 80 gives 0.034545. Halving the frequency count by taking every other point changes that result by less than $10^{-7}$. Relative work–flux mismatch is below $10^{-7}$ in both sectors. The weak zero-phase projection is sensitive to the finite-radius phase, even changing sign for width 0.04. Only the large phase-dependent effect is well resolved. Absolute energies have a suppressed common convention.

## H. Assessment

A prepared excitation can redistribute energy and sustain a moving concentration over the measured interval with no imposed translation velocity. Phase mixing supplies a calculable launch acceleration. No constant asymptotic velocity or spontaneous choice of direction was established. The initial pulse itself supplies spatial asymmetry. The circular geometry and the distinction between energy current and momentum prevent a claim of isolated propulsion. The spherical test establishes coherent directional radiation for specified sources only.

**Next discriminator.** Use a common freely evolving initial perturbation in both spherical sectors, match the radiative momentum of every open channel and evolve the compensating polar dipole subject to the gravitational constraints. Separately compare the loop with growing circumference at fixed physical times before any return, to distinguish a travelling core from periodic recirculation.

## Reproduction

From the repository root with Node.js, NumPy, SciPy and Matplotlib installed, run

~~~powershell
$env:OPENBLAS_NUM_THREADS=1
python -B scripts/phase304.py
python -B scripts/phase304flux.py
python -B scripts/phase304check.py
~~~

Raw loop arrays are regenerated locally. The tables and figure are tracked.
