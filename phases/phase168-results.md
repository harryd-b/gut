# Phase 168 | A short-lived radial resonance

[Original test](phase168-plan.md), [supplementary test](phase168-followup.md)
and [methods](phase168-methods.md). Unrefereed numerical result in
the added classical [161](phase161-equations.md) theory. The registered
long-lived mode test failed. The follow-up gives evidence for one
strongly damped outgoing mode near the real-frequency peak.

![Scattering delay and pulse extrema](../data/phase168/resonance.png)

## What fixes the frequency?

The competition between the gradient and electric terms gives the
stationary profile. Their response to a small radial disturbance
then fixes a spatially varying wave potential. Regularity at the
origin and outgoing radiation at infinity select the complex
frequency. No oscillator frequency or damping coefficient was put
into the action. In units of inverse length l=|g|/(4 pi f), the
numerical solution with time dependence exp(-i k t) is

    k = 1.39444 - 0.81581 i.

Its oscillatory part has period 4.506 in units of l with c=1.
The amplitude envelope retains exp(-2 pi gamma/omega)=0.02533
per cycle. A squared envelope retains about 0.000641. These
fractions are independent of the common scale. They refer to the
pole contribution, not the instantaneous total energy in a ball.
The dimensionless quality factor omega/(2 gamma) is about 0.855.
No common long-lived lifetime passed the registered test.

## Three checks

1. **Scattering.** One positive delay peak met the prominence rule
   between 0.02 and 30. All four combinations of grid and matching
   radius put it at 1.40. Peak delay ranged from 1.62628 to 1.62638.
   At the finer resolution and radius 24 the core integral at 1.40
   was 1.454 against 0.859 for unit-amplitude free propagation.
   This is enhanced wave intensity, not a probability. The plot
   shows the first eight frequency units. [Coarse](../data/phase168/scan_200.csv)
   and [fine](../data/phase168/scan_400.csv) scans cover the full band.
2. **Pulses.** Both widths and resolutions gave two positive maxima
   above threshold between 3 and 12, and three between 6 and 18.
   Four were required in each window. Free pulses gave zero.
   [Counts](../data/phase168/fits.csv) retain blank lifetime fields.
   Total discrete energy and the independent flux balance each
   held within 1e-12 of the initial unit energy.
3. **Outgoing solution.** The [16 continuations](../data/phase168/roots.csv)
   near the observed peak agree in complex frequency within 6e-8.
   The scaled mismatch is below 2e-12, its numerical slope exceeds
   0.15 and the free mismatch at those roots exceeds 0.16.
   With frequency and damping fixed, fitting only phase and amplitude
   on times 3 to 6 gives relative waveform errors of 0.33 to 0.37%
   from 6 to 12 and 0.24 to 0.28% from 12 to 18 across both widths
   and grids. This [comparison](../data/phase168/prediction.csv)
   is exploratory. Inspection of the pulses motivated the root search.

## Where does the energy go?

[Core energy fractions](../data/phase168/pulses.csv) on the finer
grid, in the reduced radial wave convention, rounded at times
3, 6 and 12 (energy evaluated half a time step earlier).

| Initial width | Time 3 | Time 6 | Time 12 |
|---|---:|---:|---:|
| 0.8 | 0.00485 | 0.0000770 | 2.03e-9 |
| 1.2 | 0.0240 | 0.000405 | 1.01e-8 |

Both free controls are below 1e-18 by time 6 on the finer grid.
The charged background briefly delays escape. Net flux across x=2
accounts for the lost core energy. This is outward radial field
radiation. Spherical Maxwell motion has no transverse photon mode.
The perturbation fades locally while the charge and the stationary
background remain. This linear calculation cannot prove nonlinear
return to the ground state.

## Physical interpretation and next test

This explains a preferred ringing frequency within the model. The
continuous spectrum of [162](phase162-derivation.md) is compatible
with an outgoing resonance. We found no evidence here for two
long-lived radial excitations. The finite scan cannot count every
pole. A complex wave frequency on an existing object is not itself
the rest energy or decay width of another particle. Neither the
couplings nor a quantum electron interpretation have been derived.

The next test is the first genuine shape deformation, the quadrupole
of [166](phase166-derivation.md). Derive its time-dependent equations
including the transverse Maxwell response. Its centrifugal barrier
could delay radiation, while the additional channel could speed it
up. Use the same outgoing and pulse criteria. The existing static
angular eigenvalues alone cannot decide this.

## Reproduction

Run at repository root with Python, NumPy, SciPy and Matplotlib.

```powershell
$env:OPENBLAS_NUM_THREADS='1'
$env:OMP_NUM_THREADS='1'
python -B scripts/phase168.py data/phase168
python -B scripts/phase168_pole.py data/phase168
python -B scripts/phase168_plot.py data/phase168
```
