# Phase 299 | Does a core's own wave select its velocity?

[Registered plan](phase299-plan.md) · [Projection](../data/phase299/projection.csv) · [Trajectories](../data/phase299/paths.csv) · [Checks](../data/phase299/checks.csv)

**Result.** Motion sources a wave, the wave returns mechanical forces and mirrors change those forces. In this channel, even substantial temporal warping leaves the final velocity spread almost exactly at its free value. The field interferes. The ensemble experiences only a minute redistribution.

![Field interference, phase-gradient test and transported density](../data/phase299/feedback.png)

## A. Moving source

Use the [Phase 298](phase298-results.md) relaxed pair with centre $C$, separation $d$, speeds $u,v$ respectively and tabulated inertias $A,M$ and energy $U$. Freeze the intrinsic profiles. This is a neutral pair, not a single protected particle. Translation alone has no azimuthal current. Relative motion contributes $vJ_\phi$ with $J_\phi=V\cdot(a_z\times a_\rho)/(2\pi^2)$ using the same frame and separation tangent as before.

Retain the physical azimuthal vector potential $e(\rho)q(z,t)$ with $e=J_1(K\rho)/(\sqrt{\pi}R|J_0(KR)|)$, $K=0.4$, and $KR$ the first positive zero of $J_1$. Its transverse squared norm is one. The guide and this choice of mode are assumptions. For $x=z-C$ use

$$
g(x,d)=\sqrt{0.2375}\,w(x)\int_0^R 2\pi\rho\,e(\rho)J_\phi(\rho,x,d)\,d\rho .
$$

The raised cosine window falls from one at $|x|=5$ to zero at 6. This preserves azimuthal current conservation and defines a sharp outer support for the propagation test. The peak coupling at $d=8$ is $3.18\times10^{-6}$. The 64 versus 100 point radial quadratures agree to relative RMS below $10^{-7}$ at three separations. This checks integration only. The mode truncation and window are larger sources of model uncertainty.

## B. Retarded field

Start at $d=8,v=0$ with $q=p=0$. No driving wave or incoming radiation is specified. The evolution is

$$
q_t=bp,\qquad p_t=(b q_z)_z-\nu^2K^2q/b+vg .
$$

For $b=\nu=1$ the independent retarded kernel is $\tfrac12\Theta(\tau-|x|)J_0(K\sqrt{\tau^2-x^2})$. Integrating the recorded source of the negative 0.04 launch against this kernel gives $6.77190\times10^{-8}$ at $z=8,t=30$ versus $6.77091\times10^{-8}$ by evolution. Relative discrepancy falls from 0.234% to 0.015% as grid spacing falls from 0.2 to 0.05. This tests the propagator with the same source history.

## C. Temporal warping

Prescribe $ds^2=-\nu^2dt^2+(\nu/b)^2dz^2+d\rho^2+\rho^2d\phi^2$ in the guide. Evaluate the Phase 291 branch A functions at $r=\sqrt{1+z^2}$ with $\nu=A_{\rm metric}\sqrt N$ and $b=A_{\rm metric}N$. The minimum axial characteristic speed is 0.459. This changes both travel times and the transverse frequency term. The background stays fixed and the collective mechanics retains the flat coefficients. This isolates propagation through a warped clock. It does not solve the two-core metric or derive a modular clock.

## D. Reciprocal force

Use the interaction $v\int gq\,dz$ in the Lagrangian. Match the slow response by setting $m=M-\langle g,(-\partial_z^2+K^2)^{-1}g\rangle$ with the flat infinite-line kernel $\exp(-K|x|)/(2K)$. The subtraction is $9.76\times10^{-12}$ against $M=0.08296$ at separation eight. This is a matching prescription because the original free-space Green function and the guide have different transverse spectra. Write $F=\int(\partial_Cg)q\,dz$. Then

$$
A\dot u=v(F-A'u),\qquad
m\dot v=\tfrac12 A'u^2-\tfrac12 m'v^2-U'-uF-\int gq_t\,dz .
$$

The terms involving $\partial_d g$ cancel. The free comparison removes both the coupling and subtraction. At rest initially, the flat separation at time 30 changes by $-1.98\times10^{-11}$ with distant walls and $-2.62\times10^{-11}$ with walls at 9. Their difference isolates the mirror effect without relying on the absolute matching offset. The corresponding warped changes are $-1.61\times10^{-12}$ and $-6.47\times10^{-12}$.

## E. Is velocity selected?

Five launches used $u=0,\pm0.02,\pm0.04$. At time 30 the extreme speeds are $\pm0.04020562$. The spread grows by 0.514%, as in free motion. The change in the spread ratio attributable to feedback is below $3\times10^{-12}$ on the finest grid. The reflected launches have equal local phase by symmetry, measured at their respective centres, and opposite velocities. Equal phase alone cannot select speed here. They are at different positions with different gradients.

For a separate diagnostic take $Z=q+iq_t/K$ and compare $\operatorname{Im}(Z_z/Z)/A$ to $u$ in unit action conventions. For the positive 0.04 launch with walls at 9 this gives −0.0400 flat and −0.0208 warped. Both signs disagree with the actual velocity. The warped estimate changes from −0.0193 on the previous grid. This quadrature is a chosen diagnostic of a real multimode signal. There is no derivation identifying its phase with a Hamilton–Jacobi action. These runs cannot exclude longer-time attraction or other phase laws.

## F. Reflections

For the centred stationary launch compare each [field](../data/phase299/waves.csv) with the distant-wall solution $a$ and call the difference $r$. This includes changes in the source due to feedback. At time 30 the signed cross term $2\int ar/\int a^2$ over $|z|\le6$ is

| Wall distance | Flat | Warped | Grid |
|---|---:|---:|---:|
| 9 | −5.230% | −1.605% | 0.05 |
| 11 | −1.578% | −1.196% | 0.10 |

These are contributions to squared mode amplitude, distinct from energy or particle probabilities. The plot uses the common 0.10 field grid.

## G. Transport without amplitude weighting

Each independent trial starts at rest with its own empty field. Transport uniform initial centres on $[-2,2]$ and calculate cell density from initial length divided by final length. Integrating small displacements separately avoids subtracting two nearly equal trajectories. All [maps](../data/phase299/density.csv) remain ordered. No coherent superposition between trials, postselection or detector rule enters this test.

With walls at 9, peak-to-peak density variation changes from 4.47 to 4.63 parts in ten trillion flat and from 8.33 to 8.74 warped on going from 32 to 64 cells and halving the field spacing. At 64 cells the corresponding variations with walls at 11 are 0.92 and 3.72, and with distant walls 0.038 and 3.36 in the same units. The warped background itself breaks translation symmetry. The main effect is smooth edge compression. Tiny alternating ripples comparable to the flat distant numerical control give no evidence for resolved fringes. The sampled interval and duration limit this conclusion.

## H. Conservation and causality

The mechanical energy plus $\frac12\int[b(p^2+q_z^2)+\nu^2K^2q^2/b]\,dz$ is conserved because the mechanical power is $-v\int gq_t\,dz$ and the field gains its opposite. At spacing 0.05 the negative 0.04 launch has absolute total drift below $7\times10^{-16}$ at recorded times. The independent integrated power agrees with wave energy to within $8\times10^{-12}$ of final wave energy. In the flat distant run the momentum $Au-\int p q_z\,dz$ drifts by at most $7.81\times10^{-17}$ against final field momentum $-1.14\times10^{-14}$. Mirrors and a fixed inhomogeneous metric can absorb momentum.

Centred spatial differences and RK4 with time step half the spacing give small numerical precursors. At $z=8$ the initial support ends two units away. For the flat distant run through time 1.5 the largest precursor relative to peak falls from $1.25\times10^{-11}$ to $4.57\times10^{-18}$. The wave equation has finite characteristic speed. The rigid coordinates and remaining instantaneous near-zone terms prevent a full causal or no-signalling conclusion.

**Next test.** Retain the axial dipole current and its radial partner with the Maxwell constraint enforced. They couple directly to relative charge transport even for weak profile overlap. Repeat the same spread and density tests before inferring anything about the complete electromagnetic field, gravity, collapse or Bell correlations.

## Reproduction

Use the committed Phase 298 relaxed table and existing branch solver. From the repository root with NumPy, SciPy and Matplotlib installed run

~~~powershell
$env:OPENBLAS_NUM_THREADS=1
python -B scripts/phase299tests.py
python -B scripts/phase299plot.py
~~~
