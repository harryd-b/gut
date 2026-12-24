# Phase 195 | Can a breathing, rotating winding describe the electron?

[Plan](phase195-plan.md) · [Follow-up](phase195-followup.md) · [Spectra](../data/phase195/states.csv) · [Size bound](../data/phase195/size_bound.csv) · [Zeeman check](../data/phase195/zeeman.csv)

**The literal charged rotor fails both tests in this approximation.** Its
magnetic factor is 27.3% low. Even the most favourable bound over all size
states exceeds the hydrogen radius budget by a factor of 706. The same
calculation reveals a way to separate two questions. The quantum size
distribution barely changes when we remove electromagnetic support.
What carries the charge remains open.

![Size probability densities and magnetic response](../data/phase195/comparison.png)

## What was assumed

Use the [Phase 161 field](phase161-equations.md) and its
[magnetic inertia](phase161-moment.md). The degree-one map
$U=(\cos F,\hat r\sin F)$ has an orientation and a scale $s>0$.
Replace $F(x)$ by $F(x/s)$ in the rest frame. This retains a single
shape and omits translations, radiation, shape changes and recoil.
The target sphere and Maxwell coupling are supplied. No spacetime metric
has been found that derives this field.

In natural units take $\alpha=Q^2/(4\pi)$ from
[rubidium recoil](https://www.nature.com/articles/s41586-020-2964-7),
$\ell=\sqrt{\alpha/(4\pi)}/f$, $x=r/\ell$, $\tau=t/\ell$, $E=M\ell$.
Winding fixes integer multiples of the supplied charge unit for smooth
maps with fixed boundary. Its sign depends on orientation convention and
degree. The stiffness $f$ remains free. The phase frequency $E/\ell$
therefore gives no absolute electron mass. Matching the mass afterwards
would set $\ell=115.02$ fm and $f=0.04134$ MeV.

An orientation has two lifts $a,-a$ in SU(2). For based maps from
$S^3$ to $S^3$, the fundamental group in a fixed degree is
$\pi_4(S^3)=\mathbb Z_2$. A full rotation in odd degree represents the
nontrivial loop (see [Krusch](https://arxiv.org/abs/hep-th/0210310)).
Imposing the odd Finkelstein–Rubinstein sign gives half-integer spin.
The even choice permits spin zero. Winding alone does not choose the sign.
With the full orientation retained, the rotor functions have two indices
and degeneracy $(2j+1)^2$. At $j=1/2$ that leaves four states. Identifying
a single electron doublet requires explaining the body index. We have
not derived electron statistics.

## Size dynamics

The static energy, rotational inertia and dilation inertia are

$$
V=\frac{\alpha}{2}(I_2 s+I_C/s),\qquad
\Lambda=\frac{2\alpha}{3}(Ks^3+Ds/3),\qquad B=\alpha Hs .
$$

Indeed $\partial_s F(x/s)=-(x/s)F'(x/s)/s$. The volume element supplies
$s^3$, leaving one power of $s$ in the kinetic coefficient and
$H=\int dy\,y^2(yF'(y))^2$. Dilation and rotation are orthogonal in
the field metric. A spherical dilation current has no transverse part.
The magnetic term retains only the leading slow response.
[Profile integrals](../data/phase195/profile.csv) give $I_2\simeq I_C\simeq2.35189$,
$K=0.20234$, $D=0.20681$, $H=0.73860$ and unit-scale mean square
charge radius $r_0^2=0.17703$ in units of $\ell^2$.

Assume Laplace–Beltrami quantization on this reduced metric without an
extra curvature term. Set $u=s^{3/2}$ so the kinetic mass is
$m=4\alpha H/9$ and the three orientation coordinates give the measure
$w=\Lambda^{3/2}$. The radial equation is

$$
-\frac{(w\psi')'}{2mw}
+\left[V+\frac{j(j+1)}{2\Lambda}\right]\psi=E\psi .
$$

The real radial ground amplitude with time phase $-E\tau$ gives zero
radial pilot-wave current. Its quantum potential, the derivative term
divided by the amplitude, balances the effective potential up to $E$
where the amplitude is positive. This is an eigenstate identity. It
establishes neither attraction to that state nor a lifetime against modes
excluded from the calculation.

| Ground state | Energy | Mean scale | Electric MR | Magnetic factor |
|---|---:|---:|---:|---:|
| Charged, half spin | 0.297850 | 26.009 | 3.3450 | 1.4555 |
| Charged, spin zero | 0.254398 | 22.206 | 2.4613 | — |
| Neutral, half spin | 0.297547 | 26.006 | — | — |
| Neutral, spin zero | 0.254047 | 22.204 | — | — |
| Charged, half spin, flat radial measure | 0.283266 | 24.733 | 3.0330 | 1.4655 |

The neutral control sets $I_C=D=0$ at fixed reference units and shape.
It removes electric charge altogether. Its finite wavefunction demonstrates
localization within this family only. The neutral profile has not been
re-solved and a point Maxwell charge would have divergent self-energy.

For charged half spin the energy contributions are 0.223539 static,
0.032150 rotational and 0.042161 radial. The first radial level has
$E_1/E_0=1.29356$. There is no particle identification for that level.

## Two tests independent of stiffness

**Magnetic moment.** The circulating winding gives
$\boldsymbol\mu=Q\ell r_0^2s^2\mathbf J/(3\Lambda)$.
Using the ground energy as rest mass gives
$|g|=2Er_0^2\langle s^2/\Lambda\rangle/3$.
The [static response](../data/phase195/classical.csv) was 1.53485,
a coefficient for infinitesimal rotation. Assigning half spin at that
size costs 284.15 in energy against a static 0.01716. Minimizing the
sum moves the size to 19.109 and gives 1.37267. Quantizing the size gives
1.45550 against [Fan et al.](https://arxiv.org/abs/2209.13084)
2.00231930436118. Re-diagonalizing with
$-Q B_z\ell^2 m_j r_0^2s^2/(3\Lambda)$ for opposite spin projections
recovers 1.45550028 at dimensionless field 0.0001. This checks the
calculation using the same assumed current.

**Size.** Define $a=\alpha I_2/2$, $b=\alpha I_C/2$,
$c=3j(j+1)/(4\alpha)$ and $d=D/3$. For the literal elastic charge
distribution $R=\ell r_0\sqrt{\langle s^2\rangle}$. Nonnegative radial
kinetic energy and $\langle1/s\rangle\sqrt{\langle s^2\rangle}\ge1$
imply

$$
MR\ge r_0\min_{z\ge0}\left(az+b+\frac{c}{Kz+d}\right)=1.523895
\quad (j=1/2).
$$

To see this, multiply the effective potential by $s$ and put $z=s^2$.
Its minimum occurs at $z=\max(0,(\sqrt{cK/a}-d)/K)$.
Divide by $s$ before averaging. Numerical minimization gives the same
floor. At the electron mass the floor is 588.47 fm and the calculated
ground radius is 1291.70 fm. [Phase 188](phase188-results.md) generously
assigns the entire 0.833 fm hydrogen size contribution to the electron,
assuming additive low-momentum slopes and unchanged remaining atomic
physics. This is a conditional comparison, not a direct radius measurement.
The inequality holds for any normalized size distribution of finite
energy in this half-spin Hamiltonian with the same profile and current.

## Reliability and decision

Two profile domains and 3,000 to 36,000 radial cells were tested with
regular zero inner flux and an outer Dirichlet wall moved from scale 70
to 92. Energy, RMS radius and applicable magnetic factors agree within
0.1% on the fine grids. The main ground relative residual is
$3.4\times10^{-9}$ and the relative virial discrepancy is
$1.1\times10^{-9}$. Switching to flat measure in $u$ shifts the results
more than mesh refinement does.

The RMS angular diagnostic
$r_0\sqrt{j(j+1)\langle s^2/\Lambda^2\rangle}$ is 1.013 at the
optimised rotor size and 0.779 in the ground state. The radial kinetic
estimate from weighted squared amplitude gradients is 0.309. These
are expansion diagnostics, not measured trajectory speeds. The slow
approximation is uncontrolled. The bound cannot exclude relativistic
completions or more general geometries.

Stop tuning the size distribution. Next test whether the original
symmetries and dynamics permit a conserved electromagnetic current whose
low-momentum slope is independent of the energy profile. Require a
derived coupling, finite energy and the same current for electric and
magnetic tests. If the slope can only be chosen by adding a free
coefficient, the framework has lost predictive power for this observable.

## Reproduce from the repository root

Run with NumPy, SciPy and Matplotlib. The check reads Phase 188 hydrogen data.

~~~text
python scripts/phase195.py data/phase195
python scripts/phase195_check.py data/phase195
python scripts/phase195_plot.py data/phase195
~~~

All six tables and the figure reproduced from a clean Git archive.
