# Phase 137 - Is there a carrier-specific energy of creation?

23 December 2026 | Unrefereed | [Registered criteria](phase137-registration.md) |
[Derivation](phase137-spectrum.md) | [Code](../scripts/phase137_creation.py) |
[52 frame comparisons](../data/phase137.csv)

**Decision.** The project gives a common oscillator vacuum and a reversible
neutral dressing. The tested generators supply no carrier-dependent
creation threshold. Even minimizing the mean over conformal frames
leaves profile dependence. No rest mass or pair production rate follows.

## Which question does each quantity answer?

| Quantity | Result for a fixed smooth, nonzero, two-edge neutral probe |
|---|---|
| Total same-axis E4 rate | Zero by charge cancellation |
| Probability of finding the vacuum in the prepared state | exp(-M), strictly between zero and one |
| Rotation weight above the vacuum, averaged | Half the integrated squared profile derivative |
| Lowest rotation weight with nonzero overlap | Zero before vacuum removal, one afterwards |
| Lowest positive line momenta with overlap | Arbitrarily close to zero |
| Physical energy needed to create one charged particle at rest | Not specified by this preparation or these generators |

The connected rotation correlator has a rank-one leading coefficient
matrix across these probes in the common oscillator representation.
They see the same lowest state. Higher modes can carry different
amplitudes. This does not exclude other sectors, or prove that a given
profile models a separately identifiable particle pair.

## What was tested

All numerical examples use smooth models, with no experimental inputs.
On the real line take b(x)=exp(1-1/(1-x^2)) for |x|<1 and zero outside.
Use x=tan(theta/2). Compare the same b on each row with b(exp(L)x)
in an adapted chart. The latter uses the hyperbolic dilation parameter
L as a frame stress test. This is an imposed preparation prescription.
No carrier-to-state map was derived. Rotating either profile multiplies
its Fourier coefficients by phases, leaving all diagonal probabilities
unchanged.

| Regular length | Fixed mean | Dilated mean | Dilated probability of level one |
|---|---:|---:|---:|
| 3.05714 | 1.10419 | 16.107 | 1.055e-3 |
| 10.79002 | 1.10419 | 36,722 | 2.030e-10 |
| 17.04190 | 1.10419 | 19,058,009 | 7.536e-16 |
| 23.16243 | 1.10419 | 8,673,445,668 | 3.638e-21 |

For every shape and word the vacuum probability remains 0.515582.
The double-integral expression for M is unchanged by a common dilation
of x and y. The script uses that identity and checks it by circle FFT
for four moderate shifts. For narrow pulses it integrates on the original
bump coordinate to avoid loss of resolution. The means vary across
frames because the rotation generator is held fixed. The very small
level-one probability warns against interpreting failure to resolve a
line as evidence that the spectrum starts higher.

Independent controls in the script:

* Doubling the excursion quadrupled the mean. Halving both ramp widths
  doubled it. Changing only the separation from pi/2 to pi preserved
  the mean 3.375584 while changing M from 0.995440 to 1.106266.
* A local bump and two modified probes gave connected rotation log
  slopes 1, 2 and 3 to within 3e-8. The latter probes deliberately
  remove Fourier modes. They are outside the simple two-edge test.
* For the line translation the connected log ratio across t and 2t,
  divided by log 2, was 1.999910 at t=100 and 1.999999 at t=1000.
  This tests a power of two in the denominator, not an energy gap of two.

## Follow-up - remove the frame ambiguity

This extra test was prompted by the frame dependence above. Allow all
orientation-preserving Mobius frames on the boundary. For a compact
real-line profile h write A,B,C for the moments of (h')^2 dx with
weights 1,x,x^2. Its rotation mean in the chart y=(x-u)/v, v>0, is

    E(u,v) = [v A + (C - 2uB + u^2 A)/v]/4.

Indeed dtheta/dx = 2v/(v^2+(x-u)^2). This family suffices. Any real
Mobius transformation maps some u+iv in the upper half-plane to i.
After this affine change its remaining factor fixes i and hence acts
by a circle rotation, which preserves the mean. Optimize first in u
and then in v. For a nonzero compact smooth pulse,

    u* = B/A,    v* = sqrt(AC-B^2)/A,    E_min = sqrt(AC-B^2)/2.

The determinant is positive by strict Cauchy-Schwarz. A frame change
does not alter the infimum over the full group. This is a useful
dimensionless invariant of a prepared profile. The orbit of frames
here need not preserve a fixed apparatus interval, so the minimization
is not a derived physical freedom.

For b and b^2, both smooth neutral pulses with identical support and
unit excursion, the minima are 1.025636 and 0.782259 respectively.
The code verifies both extrema and invariance under two displaced
rescalings. Thus even the optimized mean cannot be inferred from edge
charge and support alone. Optimizing over *all* smooth neutral pulses
of fixed excursion Q in an unrestricted proper arc gives infimum
Q^2/pi by the width bound with W tending to 2 pi. This comparison
allows the support to grow and is not available in a fixed region.
Again no carrier length occurs.

## What would change the verdict?

[SEC-1](phase118-SEC1-energy-column.md) allows charged sectors with
rotation floor q^2/2 above the common frame constant. This is independent
of length at fixed q. The neutral operation stays in the vacuum sector.
Nothing selects an asymptotic two-particle subspace, establishes a
noninteracting threshold at twice a rest mass, or projects onto vanishing
spatial momentum. The positive line generator is chiral. [Phase 134](phase134-bridge.md)
explains the missing second translation.

Before proposing another cost functional, require a carrier label
distinguishable by the physical state or a specified observable, with
controlled transformations under allowed local dressing. Test whether
same-charge, same-homology words can be distinguished independently of
chosen profile shapes. Without this link, selecting a new preparation
for each desired mass can insert the answer. The present negative
result concerns the audited operation and generators only. The general
MASS-1 conjecture remains open.

Run with NumPy and SciPy from the repository root

    python -B scripts/phase137_creation.py --out data/phase137.csv
