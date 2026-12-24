# Phase 218 | Can vacuum fluctuations calibrate electric flux?

[Plan](phase218-plan.md) · [Vacuum target](phase217-results.md)

**The normalized current vacuum fixes the frequency dependence of the
fluctuations. Converting them to electric flux units requires knowing
which charge shift represents one physical circuit.** The two
[215 pairings](phase215-results.md) have identical neutral oscillator
correlations and different physical variances. Adding the actual
winding history gives a calculable classical signal in a supplied
wave model. It still leaves the signal relative to vacuum noise free.

## 1. Work from the project currents

Use the oscillator normalization of [117](phase117-ZM1-round1-construction.md)
and [140](phase140-geometry.md). Grant the paired directions and
one transverse realization of [214](phase214-results.md). This is
an assumption about a three-dimensional field. For positive integer k
let $J_k=a_k^++a_{-k}^-$ and $C_k=(J_k+J_{-k})/2$. The vacuum is
annihilated by positive modes and each chiral commutator is
$[a_k,a_{-k}]=k$. Thus the two independent real quadratures each
contribute $k/4$ to $\mathrm{Var}(C_k)=k/2$.

Let $q$ be the charge in **each** direction after one electric shift,
so $J_0=2q$ on that state. The harmonic flux is normalized to one.
Grant the same conversion for all harmonics. For a periodic cube of
side L, a uniform unit displacement is $D_x=1/L^2$. The unit-norm
transverse cosine is $\sqrt{2/L^3}\cos(2\pi k z/L)e_x$.
Projecting the displacement on this cosine gives

$$
D_k=\sqrt{2/L}\,\frac{C_k}{2q},\qquad
\mathrm{Var}(D_k)=\frac{k}{4Lq^2},\qquad
\frac{\omega_k}{8\pi\,\mathrm{Var}(D_k)}=q^2,
\quad \omega_k=2\pi k/L .
$$

The last expression is precisely the electric gap in oscillator units
from Phase 214. The unknown reappears as the square of the assigned
charge. The disk norm in Phase 140 annihilates the constant mode.
It supplies no independent choice of q.

## 2. Independent calculation of the wave variance

[Grid code](../scripts/phase218.py) · [Modes](../data/phase218/modes.csv) ·
[Three probes](../data/phase218/modular.csv)

Use the local canonical control of [217](phase217-results.md) with
coefficient $z_0$ in front of displacement squared. Its uniform
unit flux costs $z_0/(2L)$. Match **only that energy** to the candidate
gap $q^2\,2\pi/L$, giving $z_0=4\pi q^2$. Diagonalize the periodic
difference Laplacian separately, remove the constant and project its
ground covariance onto normalized cosine waves. Independent numerical
methods check the factors of two and volume. They share the flux
assignment, so agreement cannot select a coupling.

| Squared radius 12, L = 4, k = 1 | Pairing 1 | Pairing 7 |
|---|---:|---:|
| Electric sites in each copy | 1 | 2 |
| Current variance | 0.5 | 0.5 |
| Displacement variance from currents | 0.75 | 0.1875 |
| Displacement variance on 512 sites | 0.74999529 | 0.18749882 |
| Conditional gap ratio | 1/12 | 1/3 |

For modes 1 through 3 and lengths 1 and 4, the largest relative
variance error on the final grid was below 0.000057. Both examples
count one circuit as one paired flux. Their local wave speeds and
compact flux period agree. The two electric assignments are distinct
physical proposals, not unit conversions.

### What modular observations distinguish

Use three disjoint zero-mean spatial probes on this polarization,
as a transverse analogue of [184](phase184-modular.md). If $B$ is
the matrix of probe projections on nonzero modes of frequencies
$\Omega$, the reduced coordinate and momentum covariances are

$$
X=\frac{z_0}{2}B^t\Omega^{-1}B,\qquad
Y=\frac{1}{2z_0}B^t\Omega B .
$$

Multiplying $z_0$ by b scales X by b and Y by its reciprocal. The
eigenvalues of XY, the modular frequencies and normalized correlations
are unchanged. The full modular generator transforms by conjugation
with $\mathrm{diag}(\sqrt b\,I,I/\sqrt b)$. Its **calibrated**
matrix elements do change. This local canonical rescaling cannot
relabel globally quantized flux while keeping its unit fixed.

The three modular frequencies at 512 sites were 3.53181, 2.81312
and 2.69402 in both examples. The first position response to momentum
at L = 4 changed from 0.48918 to 1.95673. All conjugation errors were
below $10^{-9}$. Absolute displacement noise or a calibrated impulse
would distinguish the models. The modular spectrum alone cannot.

## 3. Transport the same winding at different speeds

[Transport code](../scripts/phase218_pump.py) · [Source integrals](../data/phase218/pump.csv) ·
[Conditional responses](../data/phase218/response.csv)

Use the [216 quaternion pair](phase216-results.md) in the same cube
of side 4. Translate the positive core by
$d(t)=L[u-\sin(2\pi u)/(2\pi)]$, $u=t/T$. Both endpoints are at rest.
The largest speed is $2L/T<1$. For the actual signed matter current
compute the dimensionless source projection

$$
F_k(T)=\frac1L\left|\int_0^T dt\int d^3x\, J^x(t,\mathbf x)
\cos(2\pi k z/L)e^{i\omega_k t}\right|.
$$

The time derivative differentiates the moving factor only. Integrate
on its support, retaining the stationary factor in spatial derivatives
during creation and annihilation. The azimuthal average of the cosine
gives the Bessel function of order zero. There is no adjustable coupling
in this integral. The zero mode is the absolute transported winding.

| Duration T | Zero mode | First mode | Second mode | Third mode |
|---:|---:|---:|---:|---:|
| 10 | 1.00000008 | 0.145919 | 0.059577 | 0.018140 |
| 12 | 1.00000008 | 0.115499 | 0.005203 | 0.001127 |
| 16 | 1.00000008 | 0.054185 | 0.012259 | 0.000164 |

The 48 to 80 node change of 0.0001064 exceeded the initial numerical
tolerance. Refining to 112 reduced the largest absolute change to
0.00000236. These are prescribed motions and projected sources. They
are not solutions for free pair formation or measured radiation.

Under the additional canonical wave equations
$\dot A_k=z_0 D_k$, $\dot D_k=-\omega_k^2 A_k/z_0-J_k^{\rm source}$
the magnitude of the outgoing displacement oscillation is
$S_k=\sqrt{2/L}\,F_k$ for zero initial mean. Thus for nonzero response

$$
\alpha_{\rm model}=\frac{k}{8F_k^2}\,
\frac{S_k^2}{\mathrm{Var}(D_k)} .
$$

This eliminates probe gain if signal and noise use the same linear
detector. It does not remove the need for a prediction of their ratio.
The response table substitutes each candidate variance explicitly.
It checks the normalization and recovers the assigned input by design.

## 4. Where the inference stops

In the original zero-mode protocol the [216 deck operation](phase216-results.md)
commutes with the nonzero current oscillators. It gives no displacement
of those modes by itself. [208](phase208-results.md) found no independent
helicity-one pair about the constant metric and map vacuum once Maxwell
was removed. Neither an arbitrary coherent oscillator dressing nor
identifying a scalar resonance with a transverse photon is justified
by the winding count.

The missing datum is the matrix element coupling the **physically
identified unit transport** to a normalized transverse oscillator.
Any further test should compute the excitation of that oscillator
directly from an independently derived transport operator. A useful
discriminator is the coherent occupation above vacuum
$S_k^2/[4\,\mathrm{Var}(D_k)]$ for the controlled mode. It must
scale as $2\alpha_{\rm model}F_k^2/k$ across protocols. A free
multiplicative dressing or inserting q into the operator would
merely reproduce the assigned gap. No low-energy electromagnetic
constant has been predicted or fitted here.

## Reproduction

Run from the repository root with Python, NumPy and SciPy.

~~~text
python -B scripts/phase218.py data/phase218
python -B scripts/phase218_pump.py data/phase218
~~~
