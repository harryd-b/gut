# Phase 169 | What a distant observer sees

[Registered tests](phase169-plan.md) and [equations](phase169-equations.md).
Conditional, unrefereed classical calculation. Strong gravitational
backreaction changes the outgoing resonance by far more than a
uniform slowing of time. The mechanism works in a very compact
model. Ordinary electron gravity is much too weak in this theory.

![Clock comparison and resonance width](../data/phase169/clock.png)

## Three effects separated

1. **Redshift.** For the most compact regular solution sampled,
   central proper time advances by 0.03304 units per unit of time
   at infinity. Applying that factor uniformly to the flat waveform
   would stretch both its period and decay time by 30.27. The
   amplitude retained per cycle would stay at 2.53%.
2. **Radiation trapping.** The curved static solution changes the
   wave potential. At kappa=0.40 the live radial equation has three
   crossings of the squared real frequency. An allowed inner region
   lies behind an outer barrier with peak about 111 times omega^2.
   The full pole gives a period 23.43 times longer and an amplitude
   e-fold time about 390 million times longer than in flat space,
   holding the length unit fixed. The oscillation survives about
   4.53 million cycles per e-fold in linear theory.
3. **The vibration's own clock perturbation.** Holding the curved
   metric fixed during the oscillation still gives dramatic trapping.
   At 0.40 the [frozen calculation](../data/phase169/frozen.csv)
   gives gamma about 1.44e-10. Including the Einstein constraints
   gives 2.09e-9, about 14.5 times faster damping. The frozen case
   is a diagnostic. This evidence favors trapping by the background.
   It does not demonstrate self-amplifying suppression by the vibration.

As a supplementary [response check](../scripts/phase169_response.py)
we perturbed F by plus and minus epsilon exp(-2 log(x/0.5)^2) on
a momentarily static slice. The perturbed constraint integrals use
a(infinity)=0 and (x A C)_y=kappa x A (V^2+U). At 0.40 the linear
central log clock change per unit perturbation is -0.05391. At 0.325
it is +0.04428. The [finite differences](../data/phase169/response.csv)
at epsilon 1e-4 and 5e-5 confirm the response and compactness variation.
The diagnostic is a shape perturbation, not a periodic drive.

## How gravity changes the same radial branch

Here kappa=4 pi G f^2 is a control parameter. The frequency omega
and amplitude decay rate gamma use the time of an asymptotic observer
in units l=|g|/(4 pi f). A cycle count is omega/(2 pi gamma).
The time ratio is gamma_flat/gamma. Comparing different f at fixed
G also changes l, so only the cycles column is independent of time
calibration. Energy in a pure damped mode falls at twice the amplitude
rate. None of these figures is a particle lifetime in seconds.

| kappa | Central clock | omega | gamma | Cycles per e-fold | Time ratio |
|---:|---:|---:|---:|---:|---:|
| 0 | 1 | 1.39444 | 0.81581 | 0.272 | 1 |
| 0.10 | 0.70838 | 1.11552 | 0.31750 | 0.559 | 2.57 |
| 0.175 | 0.51343 | 0.86677 | 0.10994 | 1.25 | 7.42 |
| 0.25 | 0.33694 | 0.60611 | 0.016875 | 5.72 | 48.3 |
| 0.30 | 0.22875 | 0.42323 | 0.001509 | 44.6 | 541 |
| 0.35 | 0.12758 | 0.23584 | 2.102e-5 | 1,786 | 38,814 |
| 0.375 | 0.07951 | 0.14544 | 7.140e-7 | 32,420 | 1.14e6 |
| 0.40 | 0.03304 | 0.05951 | 2.090e-9 | 4.53e6 | 3.90e8 |

The [background](../data/phase169/branch.csv) remains regular at the
sampled points through 0.40, where minimum N is about 0.00632.
Continuation to 0.425 exhausted the mesh allowance. This supplies
no horizon detection or proof of a limiting stable state. The
regular static perturbation showed no nodes on the checked domains.
A definitive stability result would require continuum control and
nonradial and nonlinear tests. The 166 flat energy inequalities
are not assumed to bound gravitational mass.

[Initial](../data/phase169/live.csv) and [refined](../data/phase169/fine.csv)
root calculations agree within 5e-8 relative in both components.
The [real scan](../data/phase169/real.csv) at 0.40 gives normalized
responses 0.50029 and 0.49962 one predicted half width either side
of the peak. This validates the width numerically in frequency
space. We did not evolve millions of cycles in real time.
The sweep follows one local root and cannot rule out mode exchange,
additional poles, late-time tails or competing decay channels.

## Is this available at electron scale?

For an explicit scale audit set g equal to one elementary charge
in rationalized natural units, g^2/(4 pi)=alpha. Write mu=M/(|g| f)
and m_P=1/sqrt(G), the unreduced Planck mass. Then exactly

    (M/m_P)^2 = alpha kappa mu^2.

Using [CODATA 2022](https://physics.nist.gov/cuu/pdf/RevModPhys.97.025002.pdf)
values alpha=0.0072973525643, m_e=9.1093837139e-31 kg and
m_P=2.176434e-8 kg, the weak branch mu=2.351886 gives
kappa about 4.34e-44 for the electron. At 0.40 the computed
mu=1.58001 instead implies M about 0.0854 Planck masses.
The discrepancy excludes an ordinary-gravity explanation for
electron-scale persistence on this tested branch. The comparison
is made after the scan and is not a frequency fit.

## Can modular flow supply the same suppression?

[135](phase135-clock.md) does not identify geodesic transport with
the modular generator. [149](phase149-results.md) leaves the physical
clock algebra open. [164](phase164-derivation.md) shows why
conjugating a scalar spatial operator while fixing its base cannot
supply the required metric change. No audited rule maps the state
to the spatially varying A,N or the outgoing barrier. A universal
change of clock units cannot change cycles per e-fold.

The next selection test is to keep one coupling and one background
fixed and ask whether it supports several distinct trapped modes.
Separate points in this table represent different gravitational
strengths. They cannot be assigned to different particles in a
single theory. Any proposed modular counterpart must independently
explain the spatial barrier and its strength at the physical scale.

## Reproduction

Use Python, NumPy, SciPy and Matplotlib from the repository root.

```powershell
$env:OPENBLAS_NUM_THREADS='1'
$env:OMP_NUM_THREADS='1'
python -B scripts/phase169.py data/phase169
python -B scripts/phase169_pole.py data/phase169 live
python -B scripts/phase169_pole.py data/phase169 fine
python -B scripts/phase169_pole.py data/phase169 frozen
python -B scripts/phase169_check.py data/phase169
python -B scripts/phase169_response.py data/phase169
python -B scripts/phase169_plot.py data/phase169
```
