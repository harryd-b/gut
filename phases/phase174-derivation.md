# Phase 174 | The four-wave amplitude

Use the [Phase 161 action](phase161-equations.md), signature (+---),
canonical vacuum coordinates $\pi^a=fU^a$ for the three tangent directions
and $c=g/(2\pi^2 f^3)$. We isolate the one-loop term proportional to
$c^2$ in four-wave scattering. Other sigma interactions are present.
The minimal winding vertex has three waves and one photon. Each of
its three gradients can act on any of the three waves, cancelling the
factor 1/6 in the volume form. Up to an overall phase the vertex is

$$
c\,\epsilon_{abe}\,\epsilon(p_1,p_2,k,\varepsilon).
$$

Here the last epsilon is a four-vector determinant, k is the third
wave momentum and $\varepsilon$ the photon polarization. Replacing
the polarization by the photon momentum gives zero by momentum
conservation. Two such vertices leave one internal photon and one
internal wave at one loop with four external waves. Higher valence
vertices would require more loops. The squared winding current starts
at six waves and cannot supply a four-wave tree counterterm.

## From the local logarithm

At four fields with zero background photon the only weight-six term
of [173](phase173-derivation.md) is the square of the curl of the mixing.
The mixed square times background curvature needs at least six fields.
In physical units define
$T_{\mu j,e}=\epsilon_{\mu jkl}\epsilon_{eab}
\partial_k\pi^a\partial_l\pi^b/2$.
The Euclidean action contains

$$
-\frac{c^2}{384\pi^2}\log(\Lambda/\mu)
\int d^4x\,(\partial_i T_{\mu j,e}-\partial_j T_{\mu i,e})^2.
$$

Take all four momenta incoming and null. Set
$s=(p_1+p_2)^2$, $t=(p_1+p_3)^2$, $u=(p_1+p_4)^2$, so $s+t+u=0$.
For the 12 and 34 pairing write
$D_s=\sum_e\epsilon_{abe}\epsilon_{c'de}$ for external labels
$(a,b,c',d)$. Obtain $D_t,D_u$ by the ordered pairings 13,24 and
14,23 respectively.

Strip off the internal factors. In Euclidean momentum space each pair
supplies $-\epsilon_{\mu jkl}p_k p'_l$ transverse to its total momentum.
The contraction of the two pair tensors is $(t^2-u^2)/2$ by the epsilon
identity, with Euclidean external energies continued to $i p^0$.
The curls multiply it by $2(-s)$ and the two possible assignments to
the squared term give another factor two. Thus the contraction is
$2s^2(t-u)$. Reverse the Euclidean action sign to obtain the amplitude
and divide by two to express the log in squared scales. The coefficient
of $\log\Lambda^2$ is $c^2/(384\pi^2)$ times

$$
P_s+P_t+P_u =
D_s s^2(t-u)+D_t t^2(s-u)+D_u u^2(s-t).
$$

## From real intermediate states

Use $S=1+iT$ with relativistic normalization and the
[unitarity relation](https://people.phys.ethz.ch/~nbeisert/lectures/QFT1-19HS-Notes.pdf#page=169).
In the pair rest frame let n and m be the incoming and outgoing
first-wave directions and r the intermediate photon direction.
The vertex magnitude apart from polarization and internal orientation
is $c s^{3/2}/4$ multiplying the projection of $\mathbf n\times\mathbf r$
on the polarization. Summing the two transverse polarizations gives
the angular factor

$$
(\mathbf n\times\mathbf r)\cdot(\mathbf m\times\mathbf r)
=\mathbf n\cdot\mathbf m-(\mathbf n\cdot\mathbf r)(\mathbf m\cdot\mathbf r).
$$

Its average is $2\cos\theta/3$. The two massless particles are distinct.
Integrating the energy delta function in the invariant two-body measure
leaves $d\Omega/(32\pi^2)$. Consequently

$$
2\,\mathrm{Im}\,\mathcal M_s
= D_s\frac{c^2s^3}{16}\frac{1}{8\pi}\frac23\cos\theta
=\frac{c^2 P_s}{192\pi}.
$$

Here $s\cos\theta=t-u$. A massless two-propagator bubble has only
one channel scale. Its logarithm $\log[\mu^2/(-s-i0)]$ has imaginary
part $+\pi$ for positive s. Thus the discontinuity fixes the same
coefficient as the local calculation. Continue the polynomial into
the other pairings by crossing. Up to analytic terms the answer is

$$
\mathcal M_{\rm logs}=\frac{c^2}{384\pi^2}
\sum_{x=s,t,u}P_x\log\frac{\mu^2}{-x-i0}.
$$

A local amplitude must run with the opposite derivative in $\log\mu^2$.
Its finite value is undetermined. A nonzero discontinuity cannot be
cancelled by a local polynomial. A nonzero sum of the P's excludes
removing the entire local divergence by the free equations of motion
at this order. The absolute correction to a specified cross section
also depends on other amplitudes and their interference.

## A physical check within the benchmark

For distinct incoming modes 1 and 2, the differential production rate
for mode 3 and a photon at angle $\chi$ to the beam follows directly
from the squared tree vertex and flux $2s$.

$$
\frac{d\sigma}{d\Omega}=\frac{c^2 s^2}{1024\pi^2}\sin^2\chi,
\qquad \sigma=\frac{c^2s^2}{384\pi}.
$$

It satisfies $s\sigma=\mathrm{Im}\,\mathcal M_{12\to12}(0)$ for this
contribution. This is the leading channel in the assumed action.
The loop tests its consistency. The photon production angle differs
from the elastic scattering angle. No identification of the three
vacuum waves with observed particle species has been made.
