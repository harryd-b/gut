# Phase 173 | Coupled fluctuation determinant

Use the [Phase 161 action](phase161-equations.md) in flat space with
unit target sphere, in units with c and hbar equal to one. Choose
Euclidean interaction $i g\int A_\mu J_\mu$ and orientation
$\epsilon_{0123}=+1$. Initially in physical coordinates let $P_\mu$
be the tangent derivative of U in an oriented orthonormal frame. Then

$$
J_\mu=-\frac{1}{12\pi^2}\epsilon_{\mu\nu\rho\sigma}
\epsilon_{abc}P_\nu^a P_\rho^b P_\sigma^c,\qquad
T_{\mu\nu,a}=\frac12\epsilon_{\mu\nu\rho\sigma}
\epsilon_{abc}P_\rho^b P_\sigma^c .
$$

Vary U along a target geodesic of initial velocity $\xi/f$.
The parallel volume form and $D_\nu P_\rho=D_\rho P_\nu$ give
$D_\nu T_{\mu\nu}=0$ and

$$
\delta J_\mu=-\partial_\nu(T_{\mu\nu,a}\xi^a)/(2\pi^2 f),\qquad
\delta T_{\mu\nu,a}=\epsilon_{\mu\nu\rho\sigma}
\epsilon_{abc}(D_\rho\xi)^b P_\sigma^c/f .
$$

The electrostatic saddle has $A_0=-i\Phi$, $-\Delta\Phi=gJ_0$.
Use $\ell=g/(4\pi f)$ for positive g, and henceforth take derivatives
in units of $1/\ell$ so P and T are dimensionless. Write
$E_i=\partial_i(\Phi/f)$, $\beta=g/(2\pi^2 f\ell)=2/\pi$.
For the decreasing radial profile at $x=r/\ell$,
$q=1-(F-\sin F\cos F)/\pi$ and $E_i=-q n_i/x^2$.

## Second variation

Keep all three tangent fields and four photon components a in Feynman
gauge. The Abelian ghost determinant is field independent. Longitudinal
mixing vanishes by antisymmetry of T. Integration by parts gives the
mixed quadratic term $i\beta(\partial_i a_\mu) T_{\mu i,a}\xi^a$,
with repeated spacetime indices running over all four directions.
The second variation at fixed background photon gives
$\xi^t H_j D_j\xi/2$. In the ordered tangent and photon basis set

$$
(K_i)_{a,3+\mu}=i\beta T_{\mu i,a},\qquad
(H_j)_{ab}=\beta\epsilon_{0ijk}E_i\epsilon_{abc}P_k^c .
$$

Here the block offset uses zero-based indices. Complete by antisymmetric
transpose with other entries zero. The imaginary mixing requires ordinary
transpose throughout the quadratic form. With $M=K+H$, $D_i M_i=0$
by symmetry of the second derivatives and curl-free E. The dimensionless
Hessian is $-D^2+V+M_i D_i$. The sphere Jacobi potential and curvature
in the tangent block are

$$
V=\sum_i P_iP_i^t-|P|^2 I,\qquad R_{ij}=P_iP_j^t-P_jP_i^t .
$$

Both vanish in the photon block. D includes the target connection.
For a radial variation $\eta e_F$, angular derivatives have components
$\eta\cos F/x$ along each corresponding angular direction. The sigma
operator gives angular potential $2\cos(2F)/x^2$. H contributes
$-2\beta q\sin F\cos F/x^4=q q_{FF}/x^4$. Eliminating the temporal
photon by radial Gauss law adds $q_F^2/x^4$ since the mixing is imaginary
and $q_F=-\beta\sin^2 F$. This recovers the reduced electric potential.
The determinant below retains the photon.

## Bulk logarithm

Complete the square with $\nabla=D-M/2$. For $-\nabla^2+W$ one has

$$
W=V+\tfrac14 M_i M_i,\quad
\Omega_{ij}=R_{ij}-\tfrac12(D_i M_j-D_j M_i)+\tfrac14[M_i,M_j].
$$

Using [Vassilevich, Eq. 4.28](https://arxiv.org/pdf/hep-th/0306138)
on flat space, the coefficient of $\log(\Lambda/\mu)$ in the energy
in units of $1/\ell$ is

$$
C=-\frac{1}{16\pi^2}\int d^3x\,\mathrm{tr}
\left(\tfrac12 W^2+\tfrac1{12}\sum_{i,j}\Omega_{ij}\Omega_{ij}\right).
$$

The ordered sum includes time. The sign follows from the negative
proper-time integral for half the log determinant, with lower cutoff
$\Lambda^{-2}$. The trace Laplacian integrates to zero for smooth
profiles with the stated falloff. Vacuum constants cancel. This local
calculation excludes power divergences and finite spectral contributions.

At a point with spatial axis 1 radial, set $u=F'$, $t=\sin F/x$.
The spatial P matrix is diagonal with entries $(u,t,t)$. For each
angular direction A the nonzero covariant derivatives are
$D_1P_1^1=u'$, $D_1P_A^A=D_AP_1^A=(u\cos F-t)/x$ and
$D_AP_A^1=(u-t\cos F)/x$ using matching spatial and tangent labels.
For $e=-q/x^2$ the spatial field gradient has entries $(e',e/x,e/x)$.

Under $F(x/s)$, P scales with inverse power one, K with two and H
with three after solving Gauss law again. Sort $(W,\Omega)$ by weight.

| Weight | W | Curvature |
|---|---|---|
| 2 | V | R |
| 3 | 0 | $-\mathrm{curl}_D K/2$ |
| 4 | $K_i K_i/4$ | $[K_i,K_j]/4-\mathrm{curl}_D H/2$ |
| 5 | $\{K_i,H_i\}/4$ | $([K_i,H_j]+[H_i,K_j])/4$ |
| 6 | $H_i H_i/4$ | $[H_i,H_j]/4$ |

Odd weights are off diagonal, so odd total weights drop out of the
trace. Spatial integration subtracts three from each total weight.
The inverse cube comes from the 3 by 3 product and both 2 by 4 products.

## A zero-density counterexample

Take $U=(\sqrt{1-\delta^2|v|^2},\delta v_1,\delta v_2,0)$
with smooth compactly supported v and independent gradients somewhere.
For sufficiently small positive $\delta$ the image lies in a two-sphere.
The determinant giving winding density vanishes everywhere and E vanishes.
Yet T starts at order $\delta^2$. At weight six the 2 by 4 terms
start at order $\delta^6$, while the 3 by 3 density before the overall
negative prefactor is

$$
\frac{\beta^2}{24}\sum_{\mu,i,j,a}
(D_i T_{\mu j,a}-D_j T_{\mu i,a})^2 .
$$

The leading ordinary curl cannot vanish identically. Each leading
spatial vector indexed by j is divergence free, and a curl-free one
would be harmonic and compactly supported, hence zero. Some
$T_{0j}$ is nonzero by the gradient assumption. Thus the integrated
coefficient is strictly negative at sufficiently small amplitude,
even with zero winding density. The script checks the local example
$v=(x_1+x_1^2/2,x_2)$ near the origin with a smooth cutoff away from it.
This distinguishes off-shell functionals even modulo surface terms.
Terms proportional to equations of motion remain to be tested.
