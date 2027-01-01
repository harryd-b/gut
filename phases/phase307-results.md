# Phase 307 | What does the winding state determine about time?

[Plan](phase307-plan.md) · [Calculation](../scripts/phase307.py) · [Tables](../data/phase307/) · [Phase 306](phase306-results.md)

**Conditional result.** For the two-level modular spectrum of the Phase 306 encoding, the static force susceptibility equals the neighbour information metric C. The induced inertia is C divided by the squared modular gap. This fixes a ratio before any gravity calibration. Inferring a universal causal speed or an electromagnetic charge still requires a law coupling sites and sectors.

![Direct step response and dispersion at q = 0.5](../data/phase307/modular.png)

## A. Local modular generator

Use the [Phase 306](../scripts/phase306controls.py) Clifford matrices with anticommutator $2\delta_{ij}I$. For a unit four-vector U on the winding target, let $X=\Gamma_U$ in each active block and $\Gamma_0$ in a spectator. With two equally weighted blocks, active fraction $p=1/2$ or 1, and $0<q<1$,

$$
\rho_U=(I+qX)/8,\quad K_U=-\log\rho_U=
\log(8/\sqrt{1-q^2})I-bX,\quad b=\operatorname{atanh}q,\quad \Delta=2b.
$$

This is an encoding at one point of a winding texture. A product over sites has a sum of commuting site generators. Its modular flow preserves each site's operator support and cannot transport a disturbance. The local family supplies no unique correlated many-site state.

For a perpendicular unit vector e set $Y=\Gamma_e$ on active blocks and zero elsewhere. With the positive Heisenberg sign,

$$
Y(\tau)=Y\cos(\Delta\tau)-iXY\sin(\Delta\tau),\qquad
\langle Y(\tau)Y\rangle=p[\cos(\Delta\tau)-iq\sin(\Delta\tau)].
$$

The bivector $-iXY$ is trace-orthogonal to the four Clifford vectors. At a quarter period the tangent has left their span. The reference density itself stays stationary. Updating the generator to the evolving state's own negative logarithm would give zero commutator at every instant.

## B. Driven temporal response

Add a specific operation. Rotate the reference orientation by an externally prescribed angle $\theta(\tau)$ in the U,e plane and evolve the initially unrotated density with that reference generator. This distinguishes the drive from the evolving state. At zero angle the force $-\partial_\theta K$ is $bY$. Its explicit derivative contributes $-C$ in expectation, where $C=pqb$.

The retarded commutator $i\langle[bY(\tau),bY]\rangle$ for positive time is $2pqb^2\sin(\Delta\tau)$. Integrating against $e^{iz\tau}$ in the upper half plane gives

$$
\chi(z)=\frac{C\Delta^2}{\Delta^2-z^2},\qquad
\frac{\delta\langle F\rangle}{\theta}=\chi(z)-C
=\frac{Cz^2}{\Delta^2-z^2}.
$$

The static torque cancels. At low frequency the reaction is $-I_{\rm ind}\ddot\theta$ with $I_{\rm ind}=C/\Delta^2$. There is no damping in this calculation. A sudden finite step of angle h instead yields $-C\sin(h)\cos(\Delta\tau)$ by rotating the initial state into the new basis. Direct evolution at h = 0.15 and q = 0.5 agrees at all 241 times to within $10^{-10}$.

## C. Spatial distinguishability

Taking the trace of $\rho_U(K_V-K_U)$ gives exactly

$$
D(\rho_U\Vert\rho_V)=C(1-U\cdot V)=\tfrac12 C|U-V|^2 .
$$

An assigned energy J times this cost per positive spatial link gives spring coefficient JC for small angular differences. J converts information into modular energy. Comparing neighbours alone supplies no force law.

## D. What cancels

Independently diagonalise K. For positive gaps d between levels m and n, use $w=(\rho_m-\rho_n)|F_{mn}|^2$. The spectral sums $\sum 2w/d$ and $\sum 2w/d^3$ give the static susceptibility and induced inertia. Only one nonzero gap contributes here. Multiple gaps would generally spoil the simple ratio.

| q = 0.5 | Entropy in nats | Link C | Induced inertia | $\sqrt{C/I_{\rm ind}}$ |
|---|---:|---:|---:|---:|
| One active block | 1.948630 | 0.137327 | 0.113780 | 1.098612 |
| Both active | 1.948630 | 0.274653 | 0.227560 | 1.098612 |

Across five contrasts, two participations and 32 random frames per pair, the largest tested absolute residual was $2.29\times10^{-13}$ rounded up. Participation cancels from the ratio. Contrast survives through $\Delta$. The low-frequency expansion requires $|z|\ll\Delta$ and loses its range as q tends to zero.

## E. Can internal symmetry forbid preferred time?

For perpendicular orthogonal tangents Y and H, the mixed retarded commutator vanishes by the Clifford traces, also checked numerically. The stabiliser SO(3) of one orientation has no invariant tangent vector or antisymmetric two-tensor. This excludes a single-field invariant local gyroscopic curvature depending only on U.

But adding $\epsilon|\partial_\tau U|^4$ to a quadratic action preserves internal O(4), spatial rotations and time reversal. It leaves every static texture and the linearisation around it unchanged. Along a great circle of angular speed v the kinetic Hessian increases by $12\epsilon v^2$ while the spatial coefficient stays fixed. Positive epsilon therefore permits a preferred clock even with positive kinetic curvature. The internal symmetry alone cannot enforce boosts.

## F. Transport and the light cone

Realise B's linear kernel with one internal coordinate y per site, $I=I_{\rm ind}$, and allow additional bare orientation inertia rI. In one spatial direction take

$$
L=\tfrac12\sum_i[I\dot y_i^2+rI\dot\theta_i^2-C(y_i-\theta_i)^2-JC(\theta_{i+1}-\theta_i)^2].
$$

Eliminating y with retarded conditions gives precisely B's force $C(y-\theta)$. This is an illustrative completion. For $x=4J\sin^2(k/2)$ and $u=\omega^2/\Delta^2$ the determinant gives

$$
(x-ru)(1-u)-u=0,\qquad
v_{\rm long}=\frac{a}{t_0}\Delta\sqrt{J/(1+r)} .
$$

Here a is site spacing and $t_0$ is physical time per modular unit. For positive r and J the kinetic matrix is positive and the potential is a sum of squares. At zero wave number the modes have u equal to 0 and $(1+r)/r$. Numerical generalised eigenvalues at k = 0.0001 and 0.001 reproduce the low slopes within 0.1%.

| J | r | Speed in sites per modular unit at q = 0.5 |
|---:|---:|---:|
| 1 | 0 | 1.098612 |
| 1 | 1 | 0.776836 |
| 4 | 1 | 1.553672 |
| 1 | 3 | 0.549306 |

Two copies with r = 1 and different J can coexist under a common clock with a speed ratio of two. A shared temporal warp $d\tau=N(t)dt/t_0$ multiplies both coordinate speeds by N and leaves that ratio unchanged. This tests a common reparametrisation only. Spatially varying lapse and dynamical gravitational feedback remain open.

For r = 0 the inferred-only branch has $u=x/(1+x)$. The orientation constraint is elliptic. For J = 1 a unit y impulse on a 64-site ring gives an immediate orientation of 0.00002956 ten sites away. Thus even an accurately linear low branch can coexist with instantaneous tails. The positive-r lattice tests establish stable dispersion, with no proof of a strict relativistic front.

## G. Area and participation

Even granting saturation $A/G=4S$ in natural units, both q = 0.5 encodings have $A/G=7.794518$. They give different stiffness at the same area. One Planck area under this prescription would allow only 0.25 nats, below even the limiting entropy $\log 4$ of these eight-dimensional states. Identifying a local site with a horizon patch is an extra hypothesis. A response measurement can reveal p given q. Entropy alone cannot.

## H. Charge and massive winding

Hold the local encoding and proposed link law fixed. In the [Phase 282](phase282-results.md) canonical vector sector choose the unit source $(\sqrt{s},\sqrt{1-s})$ in the massless and massive basis. Its squared projection onto the massless pole is s. The local state contains no operator identifying that direction. Re-solving the independent static core problem gives the following fine-grid results.

| s | Winding degree | Rest energy in Phase 282 units of $4\pi f$ | $\alpha_{\rm model}=s/(4\pi)$ |
|---:|---:|---:|---:|
| 0.2375 | 1.000000 | 0.163493 | 0.018900 |
| 0.50 | 1.000000 | 0.171658 | 0.039789 |
| 0.75 | 1.000000 | 0.179416 | 0.059683 |
| 1 | 1.000000 | 0.187157 | 0.079577 |

Doubling the outer radius and halving the inner cutoff changed energies and half radii by less than 0.01%. The final row has a massive winding with only the massless vector sourced. These are different interaction laws and different profiles. The core solves check compatibility with unit winding, without deriving the continuum core action from the modular lattice. No measured alpha or gravity branch value entered the calculation.

**Next test.** Specify a correlated joint state and a conserved current operator from the same microscopic rules. Compute the momentum-dependent modular response and the current's massless pole residue independently. Vary correlations at fixed site marginals to see whether either quantity is protected.

## Reproduction

From the repository root with NumPy, SciPy and Matplotlib installed, run the following with assertions enabled.

~~~powershell
$env:OPENBLAS_NUM_THREADS=1
python -B scripts/phase307.py
~~~

The script uses the Phase 282 solver and regenerates response, step, dispersion, impulse and core CSVs plus the figure in data/phase307.
