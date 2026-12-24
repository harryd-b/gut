# Phase 213 | Can resonance feedback select the fine-structure constant?

[Plan](phase213-plan.md) · [Phase 210 normalization](phase210-results.md)

**Classical self-consistency leaves a continuous family of couplings.**
This holds even when the resonance sources both its electric field
and its spacetime geometry. Quantum phases distinguish family members.
The charge and spin quantization tests below still allow multiple values.
No measured coupling, particle masses or fitted clocks entered the tests.

## 1. An exact similarity between theories

Use the [161 action](phase161-equations.md) with canonical Maxwell
normalization and the [169 Einstein term](phase169-equations.md).
Set $\hbar=c=1$, $\alpha_{\rm model}=g^2/(4\pi)$, and hold $G$ and
$f$ fixed. Work with smooth, isolated asymptotically flat data, zero
cosmological constant, no prescribed length, and a globally defined
potential. In Cartesian spacetime coordinates, for any $b>0$ take

$$
g_b=bg,\qquad U_b(X)=U(X/b),\quad
A_{b,\mu}(X)=A_\mu(X/b),\quad
h_{b,\mu\nu}(X)=h_{\mu\nu}(X/b).
$$

Here $h$ is the metric. These are values of components in a fixed
asymptotic frame. Each derivative brings $1/b$. Thus the winding
current scales as $b^{-3}$ and the electromagnetic field strength
as $b^{-1}$. The Maxwell divergence and its source $g_b J_b$ both
scale as $b^{-2}$. The sigma kinetic density, Maxwell density,
source coupling and Einstein curvature density all scale as $b^{-2}$.
The four-volume brings $b^4$. On corresponding regions with matched
boundary data,

$$
S_{bg}[U_b,A_b,h_b]=b^2 S_g[U,A,h].
$$

Because this is an invertible mapping of variations, stationary
histories map to stationary histories. This includes time dependence,
non-spherical geometries and backreaction. The winding is unchanged,
while the canonical electric flux is multiplied by $b$. Regularity,
localization, stability signs and dimensionless damping per cycle
are preserved. Eigenfrequencies scale as $1/b$. ADM mass scales as
$b$ by the asymptotic metric coefficient. The proof applies at nonzero
coupling and does not connect to the singular zero-size limit.

This is a change of theory. Holding the coupling fixed and resizing
only the core fails the equations. In particular, with
$\ell=g/(4\pi f)$ for positive $g$ and $\kappa=4\pi Gf^2$,

$$
M=g f\,\mathcal M(\kappa),\qquad
\frac{M}{E_{\rm wave}(k=1/\ell)}
=M\ell=\alpha_{\rm model}\mathcal M(\kappa).
$$

Here the wave reference is a freely propagating massless quantum
at infinity. The profile and clock ratios can agree while this
dimensionless ratio changes. Selecting an isolated allowed value
of $\kappa$ would still leave $g$ free. An independently imposed
physical radius, angular momentum in units of $\hbar$, magnetic
flux sector, extra scale or higher-derivative action requires its
own test. Observed dimensions cannot be silently used to set $g$.

## 2. Direct check in physical coordinates

[Solver](../scripts/phase213.py) · [Solutions](../data/phase213/scaling.csv) ·
[Residuals](../data/phase213/checks.csv)

Solve for $F,dF/d\log r,m,\log A$ on the same physical log-radius
mesh for all three positive trial couplings at $f=1$. The solver
uses local electric field $E=gq/(4\pi r^2)$ and $m'=4\pi r^2\rho$,
including the flat case. Each coupling starts from the same trial
radius and continues in gravity only. Compare afterward with the
independent compactness formulation of [169](../scripts/phase169.py).
Two domain and resolution choices give 18 solves. The fine interval
is $-14\le\log r\le7$ and the shared comparison range is
$-7\le\log(r/\ell)\le6$. Include leading exterior energy tails.

| Trial g at κ = 0.2 | Half-charge radius | Mass | Peak compactness | Central clock | Mℓ |
|---:|---:|---:|---:|---:|---:|
| 0.5 | 0.0164053 | 0.978154 | 0.658485 | 0.452626 | 0.038920 |
| 1 | 0.0328107 | 1.956309 | 0.658485 | 0.452626 | 0.155678 |
| 2 | 0.0656213 | 3.912618 | 0.658485 | 0.452626 | 0.622712 |

Across all nine fine runs the largest sampled scaled profile discrepancy
was below $10^{-11}$, relative mass and half-radius differences below
$2\times10^{-12}$ and central clock differences below $2.1\times10^{-10}$.
These estimate agreement of the two numerical formulations. They do
not measure physical uncertainty. Doubling $g$ with fixed profile and
metric multiplies the electric term in the profile equation by four.
The peak change in its dimensionless source was 5.66 to 7.16 across
the three backgrounds. A change of size is essential.

## 3. What charge quantization fixes

Write the compact connection as $B=gA$ and its curvature as $H=dB$.
The source term becomes $-B_\mu J_W^\mu$ and the field term becomes
$-H^2/(4g^2)$. Integer winding makes the phase of a unit source
invariant under a change of holonomy by $2\pi$. That statement puts
no restriction on the positive field coefficient. Under the classical
similarity the integrated compact connection around a corresponding
loop scales by $b^2$, so this is not generally a quantum symmetry.
It need not preserve a prescribed nontrivial compact bundle either.

Likewise the [118 charge conversion](phase118-UNIT1-reconciliation.md)
and [210 twist audit](phase210-results.md) can be kept fixed. Even
granting one winding equals one primitive record charge $Q_*$ and an
odd rotation sign, the matching condition is still
$\lambda Q_*^2/2=g^2/(4\pi)$. The rescaling at fixed $Q_*$ changes
$\lambda$ by $b^2$ without changing the lattice.

## 4. A direct dimensionless test for a quantum selection principle

[Quantum checks](../scripts/phase213_quantum.py) · [Flux](../data/phase213/flux.csv) ·
[Half-spin](../data/phase213/rotor.csv)

As a separate control put a free compact gauge field on a periodic
spatial cube of side $L$ with zero magnetic flux, no net charge and
no theta term. Let $\theta=L B_1$ be a uniform holonomy of period
$2\pi$. The kinetic Lagrangian is $L\dot\theta^2/(2g^2)$ by direct
spatial integration. Periodic wavefunctions give momentum $n$ integer.
Energies above the vacuum and their ratio are

$$
E_n=\frac{g^2 n^2}{2L},\qquad E_\gamma=\frac{2\pi}{L},
\qquad \frac{E_{n=1}}{E_\gamma}=\alpha_{\rm model}.
$$

The photon is the first nonzero transverse momentum mode. The numerator
is a global electric flux excitation, not a single net charge on a
closed space. A periodic finite-difference diagonalization for 64, 128
and 256 angular points, two box lengths and flux numbers 1 and 2
reproduces the expected ratios within 0.0003 relative error on the
last grid. The same allowed integers coexist with different ratios.
The field coefficient is an input here. This identity defines a precise
independent quantity to seek in the original observation algebra.

For a second check rederive the uncalibrated shape integrals and use
the [195 size and orientation equation](phase195-results.md) at
$j=1/2$ without importing that phase's empirical coupling. The radial
potential is $\alpha_{\rm model}(I_2s+I_C/s)/2+3/(8\Lambda)$ with
$\Lambda=2\alpha_{\rm model}(Ks^3+Ds/3)/3$. For any positive
coupling this potential diverges at both ends. The spin condition
changes the eigenproblem while leaving its coupling as a parameter.

| Trial g | Ground energy in inverse ℓ | First gap in inverse ℓ | Mean scale |
|---:|---:|---:|---:|
| 0.5 | 0.49265 | 0.14420 | 15.756 |
| 1 | 0.99350 | 0.28678 | 7.886 |
| 2 | 2.05283 | 0.56074 | 3.963 |

Last-grid and enlarged-wall comparisons differ by less than
$2\times10^{-9}$ relatively. This is a reduced slow-rotation model
with fixed shape and assumed quantization. Convergence does not
establish its validity for fast motion or a full quantum soliton.

## Decision for the fine-structure programme

There is no coupling eigenvalue from classical closure in this action.
The phase $e^{iS}$ is sensitive to the overall factor, but quantum
mechanics does not require an arbitrary history to have unit phase.
Neither integer flux nor the tested spin condition supplies a unique
energy ratio. The [173 logarithms](phase173-results.md) also need
finite matching. We have no prediction of the screened low-energy
coupling and made no comparison to its numerical value.

The next decisive test is whether the project supplies a **single
physical generator** for a compact flux sector and a propagating
transverse mode, with their relative normalization fixed. Check the
zero-mode lattice against the oscillator algebra, including allowed
independent changes of sector energy. A boundary charge sector and a
bulk electric flux sector need an explicit mapping. A chiral oscillator
also needs a demonstrated transverse realization, especially given
the [208 mode count](phase208-results.md). If either mapping or the
relative coefficient is free, this route cannot predict the ratio.

## Reproduction

Run with NumPy and SciPy.

~~~text
python -B scripts/phase213.py data/phase213
python -B scripts/phase213_quantum.py data/phase213
~~~
