# Phase 196 | Can an extended resonance appear pointlike?

[Plan](phase196-plan.md) · [Follow-up](phase196-followup.md) · [Calculation](../scripts/phase196.py)

**The supplied coupling fails.** A distant probe sees the correct total
charge. At finite resolution the existing interaction exposes the winding.
A modified source can cancel its electric slope, but in the rotating
family that also kills the magnetic dipole. Hydrogen still detects the
extended source in our first-order test.

## What a second resonance measures

Varying the [Phase 161 action](phase161-equations.md) gives
$\partial_\nu F^{\nu\mu}=gJ^\mu$. For two frozen, separated spherical
sources the static Maxwell cross energy in momentum space contains
$g_1g_2 G_1(q)G_2(-q)/q^2$, with translation phases understood.
Here $G$ is the Fourier transform of a unit-normalized rest charge
density, $q$ is spatial momentum and natural units are used.
This follows by solving Poisson's equation and keeping the cross term.
At zero momentum the residues depend only on degrees. At small momentum
the squared radii add, so two identical sources double the slope
relative to one source probed by a point. This argument omits overlap,
polarization and relativistic scattering. The [pilot-wave centre](phase189-results.md)
only supplies a translation phase in this limit.

Within currents pulled back from the target, any smooth three-form is
$h(U)$ times the normalized volume form. It is closed in three dimensions.
Its integrated charge equals degree times the target average of $h$.
Full orientation-preserving target symmetry forces a constant by
transitivity, hence $h=1$ for unit normalization. If only rotations fixing
the vacuum are imposed, any smooth $h(\cos F)$ of average one works.
Choosing such a function changes the action. Conservation alone supplies
no selection rule for it.

## A controlled change of the source

Try $h=1+\lambda\cos F$. The added term integrates to zero on the target.
With $x$ the unit-profile radius and $dQ_0$ the original radial charge,

$$
Q_\lambda(x)=Q_0(x)-\frac{2\lambda}{3\pi}\sin^3 F(x),\qquad
r_\lambda^2=\int x^2 h\,dQ_0=0.17703441+0.06857622\lambda .
$$

Retain the [Phase 195](phase195-results.md) shape and recompute
$I_C=\int Q_\lambda^2 dx/x^2$ and
$D=2\int H_\lambda(x)dQ_\lambda(x)/x$ with
$H_\lambda(x)=\int_0^x t^2dQ_\lambda(t)$. Re-solve the half-spin size
equation. This allows scale relaxation only. A changed action could also
distort the underlying profile.

| [Current](../data/phase196/currents.csv) | Mean scale | MR | Magnetic factor | Extra 2S minus 2P shift in MHz |
|---|---:|---:|---:|---:|
| Original | 26.009 | 3.345 | 1.4555 | 315,280 |
| Most compact one-sign weight in this linear family | 26.013 | 2.619 | 0.8919 | 195,110 |
| Zero slope | 26.018 | 0 | 0 | 4,618 |

The one-sign endpoint is $\lambda=-1$. Cancellation requires
$\lambda=-2.5815714$ and opposite-sign charge of magnitude 0.16956
in units of net charge. Its zero MR means a vanishing signed second
moment. The distribution still has spatial extent. All three Coulomb
energies are finite. The cancellation coefficient was chosen to force
zero slope and has no independent justification.

For each momentum calculate
$G(q)=\langle\int \mathrm{sinc}(q\ell sx)dQ_\lambda\rangle$
with $\mathrm{sinc}(z)=\sin(z)/z$ and the new ground probabilities.
The [zero-slope response](../data/phase196/electric.csv) falls to
0.9262 at $q/M=0.5$ and 0.5591 at $q/M=1$. These are static diagnostics.
Recoil and the relativistic current matter at such momenta.

## Why the hydrogen shift survives

Calibrate each mass separately after solving. Use the same first-order
nonrelativistic hydrogen states and point reference as
[Phase 188](phase188-results.md). For a shell at radius $r=\ell sx$ put
$z=r/a$ with $a$ the reduced-mass Bohr radius. Integrating the potential
difference inside the shell gives

$$
\int_0^1 t(1-t)e^{-zt}\left[(2-zt)^2/8-(zt)^2/24\right]dt=e^{-z}/12 .
$$

Thus the shift in MHz equals $0.1954844\langle\int r^2e^{-r/a}dQ_\lambda\rangle$
with distances in fm. The exponential gives less weight to the negative
outer charge. The residual is about 34,046 times the entire 0.13564 MHz
hydrogen size budget even after cancelling $\int r^2dQ_\lambda$.
This comparison holds other atomic physics fixed and omits higher
orders in the perturbation. It rules out claiming success from the
slope alone. It does not exclude every engineered signed density.

## A general obstacle for rigid rotation

The same convected spherical current gives
$g_{\rm rot}=2E\langle A^2/\Lambda\rangle/3$ where $A^2=s^2r_\lambda^2$,
$E=M\ell$ and $\Lambda$ is dimensionless inertia. Exact cancellation at
every scale eliminates the dipole for any such profile.
For one-sign charge take $A$ real and define the angular diagnostic
$v^2=j(j+1)\langle A^2/\Lambda^2\rangle$. Cauchy–Schwarz gives

$$
|g_{\rm rot}|\le\frac{2MR}{3\sqrt{j(j+1)}}v .
$$

Even generously allowing $v=1$, the Phase 188 radius budget and half
spin give [at most 0.001661](../data/phase196/rotation.csv), compared with
[2.002319 for the electron](https://arxiv.org/abs/2209.13084).
Matching it would require $v\approx1206$ or greater, far outside slow
rotation. This diagnostic is not a measured velocity. The inequality
assumes a common rigid rotation and the additive radius interpretation.
The [previous calculation](phase195-results.md) was already marginal
for slow rotation.

## Two limits on the conclusion

* **Higher derivatives.** With metric $(+---)$ the conserved replacement
  $J^\mu\to(1+b\Box)J^\mu$ multiplies the frozen static transform by
  $1+bq^2$. The radius squared shifts by $-6b$ while the magnetic dipole,
  linear in momentum in the spatial current, is unchanged at fixed state.
  It also leaves a free on-shell photon vertex unchanged. This demonstrates
  independent slope freedom beyond convection. The interaction with a second
  source acquires a short-range term since the added $q^2$ cancels the
  photon propagator. No value of $b$ follows from the original coupling.
  We have not solved the backreaction of this modified theory.
* **Finite energy.** For any spherical static density, Fourier transforming
  the Coulomb energy gives $E_C=(\alpha/\pi)\int_0^\infty |G(q)|^2dq$.
  The same lower bound on mean energy follows for an averaged transform
  by positivity of variance. If $E_C\le M$ and $|G-1|\le\epsilon<1$
  throughout a band from zero to $K$, then
  $K/M\le\pi/[\alpha(1-\epsilon)^2]$. Even signed sources cannot look
  exactly pointlike at all momenta. The [one-percent ceiling](../data/phase196/band.csv)
  is about 224 MeV at electron mass. This is a loose budget ceiling,
  not a predicted threshold or a bound on renormalized QFT vertices.

## Decision and checks

The next useful test is whether the existing orientation dynamics
generate a divergence-free magnetization current with zero charge
density in the rest frame. Derive it by varying the action before
reducing to the rotor, then check whether its coefficient is fixed.
An arbitrary extra dipole coupling would merely supply the missing
observable. Even a successful magnetic mechanism would still need
an independent explanation of the electric response.

Run `python -B scripts/phase196.py data/phase196` from the repository root.
The script checks the unmodified Phase 195 result, charge normalization,
two magnetic inertia integrals and the hydrogen identity by quadrature.
Two profile domains (40 and 80), 6,000 and 12,000 size cells and doubled
transform sampling agree within relative tolerance $10^{-5}$ plus
absolute $2\times10^{-6}$. A clean Git archive reproduced every data row
in all four tables after normalizing line endings.
