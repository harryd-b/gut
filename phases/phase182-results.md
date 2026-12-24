# Phase 182 | How long must the oscillation last?

A finite cosmic lifetime is a weaker requirement than exact stability.
It is still far beyond the directly computed localized modes at
electron scale. The model permits undamped traveling Maxwell waves
and, conditionally, arbitrarily long-lived approximate wave packets
in a very compact fixed geometry. The latter result takes angular
order to infinity. It supplies no electron-scale example.

[Plan](phase182-plan.md) · [Trapping calculation](phase182-trapping.md) ·
[Clocks and photons](phase182-clocks.md)

## Put the clocks in the same units

Use one [cosmic age](https://science.nasa.gov/mission/hubble/science-behind-the-discoveries/hubble-big-bang/)
of about 13.8 billion Julian years as an explicit reference for
"most of the lifetime of the universe". Multiply the cycle target
by the desired fraction of an age. The reference count is
$N=\nu T$ under the hypothesis $h\nu=mc^2$. Rest-energy phase
need not be a physically radiating internal oscillator.

| Benchmark | Time | Phase cycles in that time |
|---|---:|---:|
| Electron phase over cosmic age | 4.35e17 s | 5.38e37 |
| Electron to neutrino and photon, partial lower bound | >6.6e28 yr | >2.57e56 |
| Muon mean life | 2.197e-6 s | 5.61e16 |
| Tau mean life | 2.903e-13 s | 1.25e11 |

Inputs are [NIST electron mass](https://physics.nist.gov/cgi-bin/cuu/Value?mec2mev),
[PDG muon](https://pdg.lbl.gov/2023/tables/rpp2023-sum-leptons.pdf),
[PDG tau](https://pdg.lbl.gov/2025/download/db2024.pdf) and
[Borexino](https://arxiv.org/abs/1509.01223) at 90% confidence
for the particular charge-violating channel. The last bound on
electron decay does not apply to losing excitation energy while
a charged object survives. The winding model includes no neutrino.

Our amplitude is proportional to $\exp(-\gamma t)$. If survival
probability is identified with its squared magnitude, a probability
mean life T corresponds to **twice** the listed cycles per amplitude
e-fold. One amplitude e-fold over one cosmic age is a benchmark,
not negligible change. For required remaining amplitude r the
target is $\nu T/(-\log r)$. These distinctions are explicit in
[targets.csv](../data/phase182/targets.csv).

## How far ordinary trapping gets

These are narrow-width estimates for the same spherical branch with
linear metric constraints, using a separate real-frequency flux method.

| Coupling | Minimum N | Central clock | Frequency at infinity | Cycles per amplitude e-fold |
|---:|---:|---:|---:|---:|
| 0.375 | 0.0251 | 0.0795 | 0.1454 | 3.24e4 |
| 0.400 | 0.00632 | 0.0330 | 0.05951 | 4.53e6 |
| 0.410 | 0.00178 | 0.0149 | 0.02662 | 3.00e8 |
| 0.415 | 0.000408 | 0.00591 | 0.01053 | 3.35e10 |
| 0.417 | 0.0000922 | 0.00234 | 0.004154 | 3.61e12 |
| 0.4178 | 0.0000203 | 0.000909 | 0.001615 | 4.10e14 |

The [coarse](../data/phase182/live_coarse.csv) and
[fine](../data/phase182/live_fine.csv) damping estimates agree
within 7e-8 relative. Both overlap points agree with [169](../data/phase169/fine.csv)
within 1e-5 relative. This tests numerical consistency, not the
accuracy of the physical model. Finite-difference sensitivity at
0.4178 motivated a denser interpolation grid and integrating the
frequency derivative directly. The final independent slope check
agrees to 1e-4. A coarser exploratory step to 0.418 exceeded the
mesh allowance. No critical coupling or horizon has been identified.

The last cycle count is about 1.31e23 times below the electron
phase count over a cosmic age. More fundamentally the two objects
have different physical scales. For one elementary charge the
[169 relations](phase169-results.md) give

$$
\ell/c=t_P\sqrt{\alpha/\kappa},\qquad
M/m_P=\mu\sqrt{\alpha\kappa},\qquad
Mc^2(\ell/c)/\hbar=\alpha\mu .
$$

Here $\mu=M/(|g|f)$ in natural units. Using the
[CODATA Planck time](https://physics.nist.gov/cuu/pdf/JPCRD2018CODATA.pdf)
and [2022 constants](https://physics.nist.gov/cuu/pdf/RevModPhys.97.025002.pdf),
the last row gives 0.0854 Planck masses and an amplitude time of
1.14e-26 s. Its length unit is below the Planck length, making
classical extrapolation especially uncertain. The [scale table](../data/phase182/scales.csv)
illustrates the inconsistency of assigning the numerical cycle
count to an electron.

Calibrating the weak branch to the electron's charge and mass
instead gives coupling 4.34e-44, time unit 2.21e-23 s and radial
amplitude time 2.71e-23 s. The existing radial mode frequency
corresponds to a phase energy about 81.25 times the static rest
energy. The static winding can remain charged when the mode fades.
This benchmark fails to identify the radial oscillation with the
electron's rest-energy phase.

## Can a regular geometry support arbitrary finite persistence?

Conditionally yes for increasingly high angular order in the frozen
linear model. The [optical barrier](../data/phase182/barrier_fine.csv)
already has a well at coupling 0.30. A trial oscillation can be
confined between two shoulders with exponentially small residual
as angular order increases. The [energy estimate](phase182-trapping.md)
then bounds its error during exponentially long finite intervals.
This does not prove divergence of the radial lifetime at fixed order
or a particular number of cycles for order eight.

There is a scale cost. At 0.30 the limiting frequency divided by
$\sqrt{j(j+1)}$ is about 0.444. If one assigns a quantum of energy
$\hbar\omega_{\rm phys}$ to this mode, its ratio to the background
rest energy grows as roughly $34.4\sqrt{j(j+1)}$ for elementary
charge and $\mu=1.7664$. Such a quantum would invalidate a small
perturbation of that background. A long-lived classical wave packet
does not supply a particle spectrum.

## Decision

- The common modular clock change preserves cycles per e-fold.
  Existing modular correlations do not derive the required
  independent suppression of energy exchange.
- An isolated source-free Maxwell wave propagates exactly without
  intrinsic attenuation on the constant-field Minkowski vacuum.
  The leading photon decay vertex also vanishes on shell. There
  is no special infrared stability boundary and no all-orders
  quantum proof here.
- A useful next test is whether the winding's persistent identity
  can carry an observable phase without an oscillating radiating
  source. Compute the conserved collective coordinates, stress
  and current together before identifying any frequency with mass.

## Reproduction

From the repository root with NumPy and SciPy run

~~~powershell
$env:OPENBLAS_NUM_THREADS='1'
$env:OMP_NUM_THREADS='1'
python -B scripts/phase182_targets.py data/phase182
python -B scripts/phase182.py data/phase182 coarse
python -B scripts/phase182.py data/phase182 fine
python -B scripts/phase182_check.py data/phase182
~~~

The first five outputs reproduced byte for byte in a detached
checkout of c450c66. The [check script](../scripts/phase182_check.py)
also checks flat-space photon kinematics and produces the scale table.
