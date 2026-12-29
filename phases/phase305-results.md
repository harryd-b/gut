# Phase 305 | Massive travelling windings and internal clocks

[Plan](phase305-plan.md) · [Travelling profiles](../data/phase305/profiles.csv) · [Dispersion](../data/phase305/dispersion.csv) · [Mass scan](../data/phase305/masses.csv)

**Result.** A unit winding can have positive rest energy and inertia even when both vector fields are massless. Its scale still depends on the specified winding stiffness. The live scalar clock allows steady travelling profiles but fails both relativistic dispersion and the time-dilation test. The Lorentz-covariant flat vector model passes by construction of its action. The original curved system is tested here at rest only.

![Profiles, dispersion, internal rates and mass removal](../data/phase305/mass.png)

## A. Identify the massive harmonics

Re-extract the baseline [poles](../data/phase305/poles.csv) from [Phase 295](phase295-results.md) and [Phase 296](phase296-results.md) at massless share 0.2375 and gravity 0.19. Frequencies use the supplied massive pole as unit and time normalised at infinity. These are archived outgoing solutions, distinct from the newly calculated moving-loop resonances.

| Angular sector | Real frequency | Decay rate | Massive finite-domain norm fraction |
|---|---:|---:|---:|
| Dipole, step 0.02, radius 60 | 0.9872103 | 4.46 × 10⁻⁶ | 0.999414 |
| Quadrupole, step 0.01, radius 140 | 0.9948761 | 1.97 × 10⁻⁹ | 0.99999943 |

These fractions concern linear perturbations on different finite grids. Neither is the fraction of total particle mass. Both modes leak through open channels.

## B. What does closure select?

Regularity at the centre, decay of the closed massive component and outgoing conditions on the other components select complex frequencies. The dipole and quadrupole lie 1.279% and 0.512% below the supplied threshold. The quadrupole's norm peaks far outside the core, at radius 28.64. There is no evidence here that a closed internal orbit sets the absolute rest frequency. Frequency of a perturbation, energy of a static winding and the lowest frequency in the vacuum spectrum are three separate quantities.

## C. Construct travelling profiles without prescribing a boost

Use the [Phase 300](phase300-results.md) Hamiltonian on a long line. In $\xi=x-vt$ write the angle as F, log lapse as L and $N=e^L$. The momenta satisfy $p=-vF'/N$ and $w=-vL'$. The field equations give

$$
[(N-v^2/N)F']'=N\sin F,\qquad
(1-v^2)L''=\mu^2 L+gN\left[1-\cos F+\tfrac12(1+v^2/N^2)F'^2\right].
$$

Solve on 0–40 with $F(0)=\pi$, $L'(0)=0$, $F(40)=2\pi$, $L(40)=0$. Reflect to complete one winding. The travelling ansatz selects v and supplies momentum. The width and lapse follow from the boundary problem. No velocity was generated from a stationary preparation.

At $g=0.05,\mu=0.6$ the speed continuation reaches 0.5 and fails at the next trial 0.55. Using central lapse as an independent [continuation parameter](../data/phase305/turn.csv) resolves a fold. The highest sampled speed is 0.54792 near central lapse 0.655. Beyond it momentum continues to increase while speed decreases. This is a branch observation, not a universal limiting speed or proof of stability.

**Independent check.** Initialise the unforced nonlinear time evolution with the profiles on a length-64 loop. At target speed 0.5 the [measured crossing](../data/phase305/free.csv) reaches 5.999879 at time 12 against prediction 6. The maximum log-lapse error is 0.0000193. Halving grid spacing from 1/32 to 1/64 reduces both errors by about four. This validates finite-time propagation.

## D. Energy and dispersion

Compute the Hamiltonian and momentum directly,

$$
E=\int\left[N(1-\cos F)+\tfrac12(N+v^2/N)F'^2+
\frac{(1+v^2)L'^2+\mu^2L^2}{2g}\right]d\xi,\quad
P=v\int(F'^2/N+L'^2/g)d\xi .
$$

Omit the clock terms at zero coupling. In these classical models the group-speed analogue is $dE/dP$. Centred differences of independent solves at $v\pm0.0001$ reproduce v within $10^{-6}$ on the original scan, as expected from stationarity of $E-vP$.

| Live speed | E | P | $(E^2-P^2)/E(0)^2$ |
|---:|---:|---:|---:|
| 0 | 7.32189 | 0 | 1 |
| 0.2 | 7.53979 | 2.13085 | 0.97571 |
| 0.4 | 8.45702 | 5.09619 | 0.84965 |
| 0.5 | 9.82349 | 8.08671 | 0.58023 |

The flat sine-Gordon control gives unity to within $10^{-7}$. In the live model momentum even exceeds energy near the fold. The scalar-clock action uses a preferred coordinate time, with different propagation structures for its two fields. Correct group speed alone cannot establish Lorentz invariance.

**Independent three-dimensional comparison.** In flat [Phase 282](phase282-results.md) take a comoving hedgehog in coordinates $(x,y,a(z-vt))$, with unknown longitudinal scale a. For currents advected with the winding, try potentials proportional to $(1,0,0,v)bV$ for each radial electric solution. In Lorenz gauge the longitudinal second derivative in the vector operator carries $1-v^2$, and the degree density carries the Jacobian a. Isotropy and matching the source require $(1-v^2)a^2=1$ and $b=a$. The winding equation then has the same spatial operator and source because $(1-v^2)ab=1$. This recovers the Lorentz-contracted family inside a symmetry-restricted ansatz. The covariant action already supplies this symmetry.

With rest winding energy W, electric gradient energies A and B, and temporal Proca mass energy H, angular integration gives

$$
aE=\tfrac W3[2+(1+v^2)a^2]+\tfrac{(A+B)b^2}3[2(1+v^2)+(1-v^2)^2a^2]+Hb^2(1+v^2),
$$
$$
aP=v[2Wa^2/3+4(A+B)b^2/3+2Hb^2].
$$

The [stress calculation](../data/phase305/vectorMotion.csv) for masses one and zero gives the relativistic invariant and group velocity to within $10^{-6}$ through speed 0.9. This provides a control, not a derivation of relativity from temporal warping.

## E. Is there a clock attached to the travelling field?

A steadily translating profile has no intrinsic ticking at its centre. Look for an oscillatory perturbation instead. The lowest nonzero positive frequencies in the sampled [periodic spectra](../data/phase305/modes.csv) approach the clock continuum edge $\mu\sqrt{1-v^2}$ as the box grows. At rest the lowest goes from 0.60474 to 0.60151 when the length doubles, and the kinetic displacement fraction inside five falls from 13.7% to 2.7%. No isolated subthreshold oscillator was identified in this scan.

**Outgoing test.** Search separately for a leaking [resonance](../data/phase305/resonance.csv). Linearise the comoving equations with time factor $e^{-i\omega t}$. For angle and lapse perturbations u and z, canonical variables j and h and background $p=-vF'/N$, propagate u, z and fluxes

$$
A=N(u'+F'z)+vj,\qquad C=z'+vh,\qquad
j=(-i\omega u-vu')/N-pz,\quad h=-i\omega z-vz'.
$$

The two flux derivatives are $A'=-i\omega j+N(u\cos F+z\sin F)$ and $C'=-i\omega h+\mu^2 z+gN(\epsilon z+pj+F'u'+u\sin F)$, where $\epsilon=p^2/2+F'^2/2+1-\cos F$. Use midpoint transfer and match the left and right two-dimensional solution spaces at the origin. On the right impose $A=-\sqrt{1-v^2-\omega^2}\,u$ and $C=i\sqrt{\omega^2-\mu^2(1-v^2)}\,z$, reversing signs on the left. Track one pole in speed increments of 0.01. The phase along the centre is the real part of this comoving frequency times coordinate time. The imaginary part measures leakage.

## F. Test time dilation

| Speed | Tracked frequency | Frequency ratio | Local matter clock ratio | Action rate ratio | Relativistic ratio |
|---:|---:|---:|---:|---:|---:|
| 0 | 0.93333 | 1 | 1 | 1 | 1 |
| 0.2 | 0.90017 | 0.9645 | 0.9600 | 0.9716 | 0.9798 |
| 0.4 | 0.77899 | 0.8346 | 0.8174 | 0.8766 | 0.9165 |
| 0.5 | 0.66939 | 0.7172 | 0.6618 | 0.7894 | 0.8660 |

The local ratio uses $\sqrt{N_v(0)^2-v^2}/N_0(0)$ for the angular sector's effective metric. The action ratio is $(E-vP)/E(0)$, a classical diagnostic. No identification of this action with a quantum phase was assumed. The tracked pole has decay rates 0.00727 at rest and 0.00242 at speed 0.5. Refining transfer spacing from 1/64 to 1/128 changes its real frequency there by 0.000034.

An independent [time-domain perturbation](../data/phase305/timeseries.csv) of the linearised moving-frame operator uses an odd local momentum pulse and the same odd detector, spacing 0.05, step 0.025 and length 220. The [single-frequency scan](../data/phase305/ring.csv) found a dominant frequency near **0.837** at speed 0.5. Following this discrepancy revealed an [additional outgoing pole](../data/phase305/additional.csv) at 0.83676. Using the fixed pole frequencies and decays, fitting only quadratures and an affine trend over times 30–130, the [two-mode residual](../data/phase305/joint.csv) is 8.97% versus 20.35% for the upper pole alone and 96.07% for the tracked pole alone. At 0.4 the corresponding two-mode residual is 5.38%. The second search was exploratory. Comparing whichever spectral peak is largest at each speed would mix distinct modes.

## G. Which sectors supply inertia?

The flat three-dimensional rest virial identity is $W=A+B+3H$. From the stress calculation the low-speed inertia contributions are $2W/3,4A/3,4B/3+2H$. Their sum equals the rest energy. At the baseline share and unit vector mass they are

| Sector | Energy | Contribution to inertia |
|---|---:|---:|
| Winding | 0.090919 | 0.060613 |
| Massless vector | 0.022875 | 0.030501 |
| Massive vector | 0.049698 | 0.072380 |
| Total | 0.163493 | 0.163493 |

In the separate live loop the two inertia terms at rest are 9.85224 for the angle and 0.33354 for the clock. Their sum differs from the rest energy 7.32189. The one-dimensional and three-dimensional units are unrelated.

For the original spherical branch the [Einstein mass constraint](../data/phase305/gravity.csv) gives 0.125058, with winding, Maxwell and massive terms 0.053579, 0.024284 and 0.047195. Integrating the same matter on proper spatial volume gives about 0.19377 including a leading exterior tail. The difference of about −0.06871 is a binding diagnostic on this slice. It is not a uniquely separable gravitational inertia. A non-spherical moving solution would be needed for a direct gravitational translation measurement. The spherical calculation cannot supply that split.

## H. Remove the vector mass

Keep $4\pi f=1$ as an independent stiffness unit and total squared current coupling one. Replace $h_y=-r^3 V$ by $h_y=-m^2r^3 V$ in the flat radial problem. Match $q+h=R(1+mR)V$ at the outer boundary and integrate the analytic exterior monopole tail. The [mass scan](../data/phase305/masses.csv) uses radii 40 and 80, with rest energies agreeing within $10^{-7}$.

| Proca mass | Flat rest energy | Half-winding radius |
|---:|---:|---:|
| 1 | 0.163493 | 0.355125 |
| 0.5 | 0.173840 | 0.361875 |
| 0.125 | 0.183490 | 0.365044 |
| 0 | 0.187157 | 0.365275 |

At zero mass rotate the two vectors into the single sourced Maxwell combination and a decoupled spectator. This reproduces the earlier one-field control. With gravity 0.19 the [massless-vector control](../data/phase305/masslessGravity.csv) gives 0.157209 and radius 0.409508. The screened spectator in the reused spherical solver has zero coupling and no stress contribution. Neither result requires an explicit vector mass.

The mechanism is the competition between gradient energy proportional to size and electric energy inversely proportional to size. The unit winding has a nonzero classical rest energy even though the vacuum admits arbitrarily soft waves. Restoring units, the flat massless-vector answer scales as $0.187157(4\pi f)$ at the chosen coupling. Removing the supplied stiffness as well eliminates that balance. No absolute scale or vacuum mass gap has been derived.

For comparison, removing both loop potentials makes the static log-lapse equation $\ell''=g e^\ell F'^2/2$. Integrating around a periodic loop contradicts nonzero winding at positive g. Without that clock coupling a uniform twist costs $2\pi^2/L$ and spreads to zero energy as the length grows. The two models have different stabilising mechanisms.

**Next discriminator.** Test the massive gravitational perturbation on a moving, constraint-consistent background using a common asymptotic time coordinate. Track the same mode continuously and compare its clock rate with total energy and momentum. Keep stiffness, vector mass and units independent.

## Reproduction

From the repository root with the archived Phase 295/296 tables, Phase 284 background and Python with NumPy, SciPy and Matplotlib, run

~~~powershell
$env:OPENBLAS_NUM_THREADS=1
python -B scripts/phase305.py
python -B scripts/phase305motion.py
python -B scripts/phase305mass.py
python -B scripts/phase305pole.py
python -B scripts/phase305ring.py
python -B scripts/phase305check.py
~~~
