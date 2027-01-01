# Phase 284 | Warped winding response and radial instability

[Plan](phase284-plan.md) · [Background](phase282-results.md) · [Mode criterion](phase283-results.md) · [Data](../data/phase284/)

The slower central clock on B accompanies a 32.6% larger static dipole response. B also has a growing radial mode. Both roots give the same leading electric potential. Three different input shares pass the radial energy screen, so that screen cannot determine the fine-structure constant.

![Branch turn, radial energy and potential](../data/phase284/branches.png)

## A. Current and backgrounds

Use the Phase 282 two-vector model in units $4\pi f=m=1$, with $\kappa=0.19$, massless share $s$ and massive share $w=1-s$. The canonical source amplitudes are supplied as $(\sqrt s,\sqrt w)$. Write

$$
ds^2=-A^2Ndt^2+dr^2/N+r^2d\Omega^2,\quad
b=AN,\quad y=\log r,\quad u=F_y,\quad q=(\pi-F+\tfrac12\sin 2F)/\pi .
$$

The local clock relative to infinity is $A\sqrt N$. The radial coordinate light speed is $b$. Identifying either with a modular generator would require a separate derivation.

| Root | s | Central clock | Mass / m | Minimum N |
|---|---:|---:|---:|---:|
| A | .25 | .251953 | .125644 | .255000 |
| B | .25 | .157454 | .125731 | .187440 |
| C | .50 | .365244 | .136676 | .318380 |
| D | .75 | .428030 | .147114 | .349410 |

A and B reproduced the Phase 282 half-charge radius, central clock, mass and minimum N within $10^{-6}$. C and D continue from weak gravity. B is only 0.070% heavier than A.

Dualising the pulled-back unit-normalised three-sphere volume form gives, after removing the angular measure,

$$
Ar^2(J^t,J^r,J^\phi)=\frac{1}{4\pi}(q_r,-q_t,\Omega q_r).
$$

The first two entries describe radial motion. Mixed derivatives cancel identically and winding integrated to unity within $10^{-11}$. The discrete mixed-difference check tests the identity alone. The last entry follows by replacing the azimuth by $\phi-\Omega t$ on a static profile. Direct minors checked the sign and amplitude. Pure breathing produces no transverse monopole. We prescribe the infinitesimal rotation per unit asymptotic time and repeat with a radial taper $g=1/(1+r^2)$ in place of $g=1$. This probes linear response with the metric held fixed. A spinning solution would require backreaction including frame dragging.

## B. Transverse modes

The rotation sources the axial dipole with azimuthal number zero. For the one-form component $d(r,t)\sin^2\theta$, angular integration yields kinetic factor $8\pi/3$ and source factor $2/3$. In log radius the kinetic weight and spatial operator for vector mass $\mu=0,1$ are

$$
M=r/b,\qquad L_\mu=-\partial_y[(b/r)\partial_y]+A(2/r+\mu^2 r).
$$

Diagonalise $M^{-1/2}L_\mu M^{-1/2}$ with Dirichlet walls. For share $p=s,w$ respectively the normalised source is $j_\mu=\sqrt p\,gq_y/\sqrt{6\pi M}$, with quadrature included in discrete overlaps. At imaginary frequency $\zeta$,

$$
\chi(\zeta)=\sum_{\mu,n}\frac{|\langle j_\mu,v_{\mu n}\rangle|^2}{\omega_{\mu n}^2+\zeta^2}.
$$

All radial dipole modes enter. Zero overlaps drop out, giving the source-accessible response of this linear problem. This does not imply closure of the full interacting theory. A finite-wall gap cannot establish a photon mass.

## C. Holding the source fixed

At outer radius 40 with 900 intervals, independently substitute the lapse and N, reconstructing A as lapse divided by $\sqrt N$. Each row retains its own winding profile.

| Root | Flat | Lapse alone | Spatial geometry alone | Own metric | Other root's metric |
|---|---:|---:|---:|---:|---:|
| A | .003706 | .011348 | .003193 | .010079 | .012711 |
| B | .003609 | .015069 | .003031 | .013361 | .010321 |

The ordering reverses in flat space. The lapse enhances the response and spatial geometry partially offsets it. These substitutions diagnose sensitivities and generally violate the background equations.

## D. Response and convergence

| Root | Static | At 0.5 | At 1 | Massive fraction at zero |
|---|---:|---:|---:|---:|
| A | .01007858 | .00915794 | .00725140 | 74.008% |
| B | .01336033 | .01144421 | .00806482 | 74.156% |
| C | .00830854 | .00773107 | .00646788 | 48.439% |
| D | .00780921 | .00729921 | .00618612 | 23.730% |

The taper gives .007773 and .010620 on A and B. The amplitude depends on the probe. The unweighted massive norm fraction equals w by construction because the kinetic weights coincide. Susceptibility weights the poles differently.

From inner radius .001, test (outer radius, intervals) = (20,450), (20,900), (40,900), (40,1800). Maximum relative change across successive own-metric runs was below 0.010% against the 1% criterion. Parseval and direct tridiagonal solves agreed with the spectral sums within $2.5\times10^{-13}$ relative. See [weights](../data/phase284/spectrum.csv) and [responses](../data/phase284/response.csv).

## E. Constrained radial test

Let $C=1-N$, $a=\log A$, and $q+h$ be the massive displacement with $h_y=-r^3 V/b$. On time-symmetric data put

$$
T=u^2+w h_y^2/r^4,\quad U=2\sin^2 F+[s q^2+w(q+h)^2]/r^2,\quad
X=rC/\kappa,\quad X_y=r(T+U)-\kappa TX,\quad a_y=\kappa T .
$$

Perturb F and h by $\epsilon(\eta,\xi)$ with $\xi=r^2 z/\sqrt w$ and zero endpoint variations. Define $P=u\eta+w h_y\xi/r^4$ and $D=u\eta_y+w h_y\xi_y/r^4$. The static equations give $\delta C=2\kappa NP$. Integrating the constraint with factor A gives the quadratic coefficient of X at infinity,

$$
Q=\int rA\,dy\left[
N(\eta_y^2+w\xi_y^2/r^4)+2\cos(2F)\eta^2
+\frac{[q_F^2+q_{FF}(q+w h)]\eta^2+2wq_F\eta\xi+w\xi^2}{r^2}
-4\kappa NPD\right].
$$

Dropping the last term freezes the metric. Normalise by $\int rA(\eta^2+z^2)dy=1$. These numbers measure energy curvature in that norm.

| Root | Frozen minimum | Constrained minimum | Nonlinear mass check |
|---|---:|---:|---:|
| A | 1.154940 | +.262067 | +.262042 |
| B | 1.052802 | −.264715 | −.264750 |
| C | 1.152784 | +.789687 | +.789669 |
| D | 1.122709 | +.993307 | +.993288 |

Linear elements in y from radius .0005 used (20,600), (20,1200), (40,1200), (40,2400). B stayed between −.26472 and −.26423 with positive second eigenvalue (+1.5611 on the finest grid). Reintegrating the nonlinear constraint at amplitudes $\pm0.00025$ gave changes of $-1.65638\times10^{-8}$ and $-1.65300\times10^{-8}$ on B. The finite-domain mass check omits a common positive exterior factor. Positive minima only cover the tested sector.

### Exploratory checks beyond the plan

At $s=.25$ the branch turns at central lapse .20113033 and $\kappa=.19270121$. The energy zero moved from .20109227 to .20112077 to .20112789 on 900, 1800 and 3600 intervals. The remaining separation is $2.43\times10^{-6}$ in lapse. This supports coincidence within numerical resolution.

For growth as $e^{\gamma t}$, the spherical kinetic terms are $r^2 F_t^2/b+w h_t^2/(b r^2)$ per dr after eliminating the longitudinal vector constraints. Find a zero of the lowest direction of

$$
Q+\gamma^2\int (r^3/b)(\eta^2+z^2)\,dy .
$$

The kinetic weight relative to the energy norm is $r^2/(A^2N)$. This corrects an initial exploratory use of $r^2/N^2$. The corrected variational estimate is .3450652 at radius 60 with 3600 intervals. A separate linearised boundary-value solve varies the fluxes $rb u$ and $b h_y/r^3$ with $\delta a_y=2\kappa D$, $\delta\log b=\delta a-2\kappa P$ and zero outer lapse variation in a. It gives **.34507632** at radii 20, 40 and 60 with maximum RMS residual below $10^{-6}$. The e-folding time is about **2.90** in asymptotic model units. Neither the lifetime nor the nonlinear outcome follows from this calculation.

## F. Implications for the coupling

With a unit test source the scaled potential is

$$
4\pi r\Phi=r\left[s\int_r^\infty A(x)q(x)\frac{dx}{x^2}+wV(r)\right].
$$

| Radius | A | B |
|---|---:|---:|
| 1 | .399349 | .379089 |
| 8 | .250073 | .250063 |
| 64 | .250000003 | .250000003 |

The leading exterior integral beyond 80 uses the unit-charge tail. Gauss's law already fixes the limiting coefficient because winding is one and the massive field decays. C and D give .500000006 and .750000010 at 64. This is a consistency check. **The model still takes $\alpha_{\rm model}=s/(4\pi)$ as input.** A, C and D all pass the radial screen at the same gravity strength. No observed constant entered the calculation.

For Phase 285, evolve B in both signs of its unstable mode with the constraints enforced. Track winding, outward energy flux, minimum N and approach to A. Test the early exponential rate before interpreting late-time behaviour. Separately, a prediction of the coupling requires an independent restriction on the massless projection.

## Reproduction from the repository root

~~~powershell
$env:OPENBLAS_NUM_THREADS=1
foreach ($stage in "base","modes","stability","fold","check","linear","plot") {
    python -B "scripts/phase284$stage.py"
    if ($LASTEXITCODE) {throw $stage}
}
~~~
