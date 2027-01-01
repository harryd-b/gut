# Phase 306 | Geometry, internal clocks and relativistic motion

[Plan](phase306-plan.md) · [Cross-model comparison](../data/phase306/comparison.csv) · [Einstein checks](../data/phase306/einstein.csv) · [Information controls](../data/phase306/information.csv)

**Result.** Treating space and time covariantly restores the joint dispersion, contraction and clock tests in a replacement loop action. The existing Einstein solution gives the same asymptotic relations in a moving chart. Both constructions already contain Lorentz symmetry. A common light cone alone does not enforce the result, and the tested information data do not determine the winding stiffness.

![Comparison of clocks, dispersion, lengths and null rays](../data/phase306/geometry.png)

## A. Two distinct geometric calculations

1. Use the actual [Phase 282](phase282-results.md) Einstein–winding–Maxwell–Proca branch at share 0.2375 and $\kappa=0.19$, with signature $-+++$. In rest coordinates $(T,X,Y,Z)$ the spherical metric is $-\nu^2 dT^2+dR^2/N+R^2d\Omega^2$, $\nu=A\sqrt N$. The mass from the interior solution with leading tail at radius 80 is 0.12505812. Take $4\pi f=1$, hence $G=4\pi\kappa$.
2. Change the [Phase 305](phase305-results.md) loop matter metric from $-e^{2L}dt^2+dx^2$ to $e^{2L}(-dt^2+dx^2)$. Keep a canonical log-lapse field. The revised Lagrangian is
$$
\mathcal L=\tfrac12(F_t^2-F_x^2)-e^{2L}(1-\cos F)
+\frac{L_t^2-L_x^2-\mu^2L^2}{2g}.
$$
Here $g=0.05,\mu=0.6$. The conformal factor cancels from the angular kinetic terms in two spacetime dimensions. This is a new scalar theory with a different resting solution. It is not a reduction of the Einstein constraints. The scalar L is a dynamical field on a flat reference spacetime.

## B. Moving geometry and gravitational constraints

Seek $T=a t+b z$, $Z=d(z-vt)$, $X=x,Y=y$. Requiring orthonormal asymptotic coordinates gives
$$
a^2-d^2v^2=1,\quad ab+d^2v=0,\quad d^2-b^2=1 .
$$
The positive branch is $a=d=\gamma,\ b=-\gamma v$. This is precisely where asymptotic Lorentz invariance enters. With Jacobian J, use $g=J^Tg_{\rm rest}J$ and the same transformation on the stress tensor. The winding scalar components are composed with the map and the vector one-forms pull back by J. All field dependence is through the rest coordinates. This is a translating description of an existing solution, with no freely radiating or accelerating centre.

Compute the spatial metric $h_{ij}=g_{ij}$, lapse $\alpha=(-g^{00})^{-1/2}$ and shift $\beta^i=h^{ij}g_{0j}$. With $K_{ij}=-\alpha\Gamma^0_{ij}$ the constraints are
$$
{}^{(3)}R+K^2-K_{ij}K^{ij}=16\pi G\,T_{nn},\qquad
D_j(K^j{}_i-\delta^j_iK)=-8\pi G\,T_{ni}.
$$
Test the equivalent normal projections of the four-dimensional Einstein residual. Differentiate the metric and connection with fourth-order Cartesian differences at 18 off-centre points per speed. Build the matter source separately from the radial profiles. In units $\kappa/R^2$ the orthonormal entries of $8\pi GT$ are
$$
(\rho,p_r,p_\perp)=(U+W+E+H,\ U-W-E+H,\ -U+E+H),
$$
where $U=Nu^2,\ W=2\sin^2F,\ E=[s q^2+(1-s)(q+h)^2]/R^2,\ H=(1-s)(RV/A)^2/N$ in the repository radial conventions.

At step 0.001 the largest tensor mismatch over speeds 0, 0.5 and 0.9 is below $2.7\times10^{-5}$ relative to the source component norm. Normal and mixed projections are below $1.6\times10^{-6}$ with that same denominator. Errors rise again at very small steps as differentiation amplifies interpolation and rounding errors. These are pointwise checks of a transformed solution, not an independent time-dependent Einstein evolution.

## C. Characteristics and a counterexample

For the given minimally coupled action, in harmonic metric gauge, Maxwell wave gauge and with the Proca divergence condition, physical high-frequency fronts use $g^{ab}k_a k_b=0$. The mass terms are lower order. The winding degree-current interaction is antisymmetric in derivative indices, so second derivatives in its variation cancel. The shared cone follows from the chosen principal terms. Massive group velocities need not equal front speeds.

At the leading axial half-winding surface the [two radial coordinate speeds](../data/phase306/gravity.csv) are $-\beta^z\pm\alpha/\sqrt{h_{zz}}$. At v = 0.9 these are 0.85204 and 0.93298. Both point forward in coordinates while bracketing the moving centre. There is no inference of a trapped surface from their signs in this chart.

The new loop has the common principal operator $\partial_t^2-\partial_x^2$. To test sufficiency, add $\eta L F_t$ to its action. This supplies a preferred time direction through a first-derivative coupling while leaving the static solution and principal cone unchanged. For steady profiles it adds $-\eta v L'$ and $+g\eta v F'$ to the respective right sides in D. The energy density retains its form and momentum acquires $-\eta\int LF'dx$. Subtract the static canonical offset before comparing momentum. At $\eta=1,v=0.5$ the [control](../data/phase306/cone.csv) gives a squared invariant ratio of 0.97205. Even the energy alone exceeds the relativistic value by 1.28%. This is a deliberate counterexample, not a proposed physical interaction.

## D. What contracts?

In the spherical solution choose the physical level set $F=\pi/2$ and measure the axial separation of its intersections at fixed moving-chart time. Its coordinate length ratio is $1/d$. Its proper distance ratio on that slice is
$$
\frac{\int_0^{R_{1/2}}\sqrt{N^{-1}-v^2\nu^2}\,dR}
{\int_0^{R_{1/2}}N^{-1/2}\,dR}.
$$
At 0.8 the ratios are 0.60000 and 0.98324. The second uses a different simultaneity slice through a strongly curved interior. Neither is an optical image of the object.

In the conformal loop solve two comoving equations independently at each speed with $D=1-v^2$,
$$
D F''=e^{2L}\sin F,\qquad
D L''=\mu^2 L+2g e^{2L}(1-\cos F).
$$
Use reflection at the central crossing and vacuum data at 40. The solver continues from the previous profile without rescaling its width. Analytically, rescaling the comoving distance by $1/\sqrt D$ removes D from both equations. The inverse central slope therefore contracts by $\sqrt D$. The central lapse stays at 0.83418. The [computed widths](../data/phase306/conformal.csv) reproduce this through v = 0.8.

## E. Compare the same internal oscillation

For a fixed rest-frame material point, $dT/dt=a+bv$. Thus both the real frequency and decay rate of a transported gravitational mode scale by $a+bv$. This is the phase at fixed rest position, not a Doppler measurement at a stationary detector. [Transporting the archived poles](../data/phase306/clocks.csv) gives 0.592326 and 0.596926 at 0.8 for the dipole and quadrupole. Their cycles per amplitude e-fold are unchanged. This follows analytically from the transformed rest pole. The static central redshift was already included in the original frequency convention.

The loop provides a separate numerical [outgoing pole calculation](../data/phase306/resonance.csv). Linearise D's equations in the moving frame. With perturbations u and z, use the potential Hessian
$$
\begin{pmatrix}
e^{2L}\cos F & 2e^{2L}\sin F\\
2g e^{2L}\sin F & \mu^2+4g e^{2L}(1-\cos F)
\end{pmatrix}.
$$
For each component y use flux $D y'-i\omega v y$ at frequency $\exp(-i\omega t)$. At the right boundary impose decaying angle load $-\sqrt{D-\omega^2}$ and outgoing clock load $i\sqrt{\omega^2-D\mu^2}$, reversing signs at the left. Match inward-propagated subspaces at zero. Track the same leaking pole by speed continuation in steps of 0.01, without supplying a dilation factor to the root search. Its rest frequency is 0.987561 and decay 0.003567. The changed action means this is not the identical Phase 305 mode.

## F. Joint clocks and dispersion

| Speed | Phase 305 frequency ratio | New loop ratio | Transported Einstein ratio | Relativistic ratio |
|---:|---:|---:|---:|---:|
| 0.2 | 0.9645 | 0.979796 | 0.979796 | 0.979796 |
| 0.4 | 0.8346 | 0.916515 | 0.916515 | 0.916515 |
| 0.5 | 0.7172 | 0.866026 | 0.866025 | 0.866025 |
| 0.8 | Outside tracked branch | 0.6000005 | 0.600000 | 0.600000 |

For the conformal loop integrate the Hamiltonian and $P=v\int(F'^2+L'^2/g)d\xi$. The rest energy is 7.36267. At 0.8, E = 12.27112 and P = 9.81690. The normalised invariant $(E^2-P^2)/E_0^2$ differs from one by less than $10^{-9}$. Maximum absolute frequency-ratio discrepancy over the nine sampled speeds decreases from $7.38\times10^{-6}$ to $1.84\times10^{-6}$ to $4.55\times10^{-7}$ at 64, 128 and 256 points per unit distance. The finest decay-ratio discrepancy is $2.56\times10^{-5}$.

For the gravitational calculation use the [surface integrals](../data/phase306/shells.csv)
$$
E=\frac1{16\pi G}\oint(\partial_j h_{ij}-\partial_i h_{jj})n^i dS,\quad
P_z=\frac1{8\pi G}\oint(K_{zj}-Kh_{zj})n^j dS
$$
in the limit at infinity. Use rest exterior $N=1-2GM/R+\kappa s/R^2$, $A=1$ with M fixed from the interior, neglecting faster tails. Extrapolate a cubic in inverse extraction radius using six radii from 100 to 3200 and 48 or 96 angular nodes. At 0.9 the surface estimates give E = 0.286903 and P = 0.258213. The largest normalised invariant error is below $10^{-7}$. This checks transformation of the charges using the asymptotic metric. It does not independently predict the rest mass.

## G. Does information determine the stiffness?

Test a specific bridge to the degree-one $S^3$ target. Choose four anticommuting Hermitian matrices with square one, and for unit four-vector U set $\rho_U=(I+qU^a\Gamma_a)/4$ with $0<q<1$. Here q denotes state contrast, unrelated to the radial charge. Diagonalising $U\cdot\Gamma$ gives
$$
D(\rho_U\|\rho_V)=q\,\mathrm{atanh}(q)(1-U\cdot V).
$$
This gives the round target metric to quadratic order. To infer a stiffness, additionally assume one unit-weight relative entropy per positive Euclidean lattice link, spacing a, and a four-dimensional continuum action. Then $f^2a^2=q\,\mathrm{atanh}(q)$ for the fully responsive state. Converting information cost to action is an assumption.

Compare equal-weight direct sums of two such blocks. Either both respond to U or only one responds while the other stays fixed. The states have identical dimension, eigenvalues, entropy and the same encoded winding in the active block. The second family halves the metric coefficient. At q = 0.5 both have entropy 1.94863 nats, yet $f^2a^2$ is 0.27465 versus 0.13733. Matrix evaluations at 32 orientation pairs per case verify the formula within $10^{-12}$.

Even setting $a^2=\ell_P^2=G$ in natural units, the selected $\kappa=4\pi Gf^2=0.19$ can be matched with q = 0.12265 or 0.17302 depending on the active blocks. These are inverse calibrations. Planck area or a common entropy count does not specify which degrees of freedom respond, their contrast or the link weight. Nothing here determines the electromagnetic coupling.

## H. Assessment

The moving Einstein geometry is a coordinate construction. The alternative loop is an interacting Lorentz-invariant field theory. Both pass the joint test. The preferred-time control shows why matching a static core and a common light cone alone is insufficient. Neither successful construction derives Lorentz symmetry from the earlier information dynamics. No general stability claim or microscopic stiffness prediction follows.

**Next discriminator.** Starting from the programme's actual state and allowed operations, compute the temporal and spatial response coefficients and test whether a symmetry forbids preferred-time terms. Predict a dimensionless stiffness before using the gravity branch to calibrate it.

## Reproduction

From the repository root with the archived Phase 284 background, Phase 305 outputs and NumPy, SciPy and Matplotlib installed, run

~~~powershell
$env:OPENBLAS_NUM_THREADS=1
python -B scripts/phase306.py
python -B scripts/phase306loop.py
python -B scripts/phase306controls.py
python -B scripts/phase306check.py
~~~
