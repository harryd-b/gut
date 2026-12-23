# Phase 150 | Predictions before the fresh run

Retain the [audit](phase150-audit.md), [spectral calculation](phase150-spectrum.md)
and [energy optimization](phase150-energy.md). The admissible model
is the signed current space. No receiver result is attributed to a
physical bridge.

The dev clock uses (centre magnitude, radius)=(0.35,0.10), the fresh
clock (0.42,0.115). Use the same unit-integral Phase 145 log bumps
of half-width 0.05, sender at the left centre and receiver 0.02 to
the right of the right centre. Scale the receiver by its inverse
vacuum standard deviation. For the receiver experiment use unit
sender gain. For the separate gap target scale the input for a
decrement of 1/4. The two plateau shapes coincide as functionals
on N profiles. Track both signs of s, using positive s for the
formal forward comparison. The magnitude of the O step in modular
coordinates is a comparison setting only.

* Predict C |s| tends to 1/(4 sqrt(m2)), and each single-pulse
  E s² to 1/(32 B_0) from the respective integral with no free gain.
  Full endpoint summed energy has twice the leading coefficient.
  Expect geometry-dependent coefficients and larger line coefficient
  for left-only programming than for both windows.
* Predict zero separated and discrete O receiver response. For the
  granted N action predict nonzero receiver response at the shortest
  fresh positive delay, negative sine-effect change there, and zero
  at s=0. Forecast negative plateau shift at positive short delays.
  No general sign theorem for finite commutators is assumed.
* Use spectral cutoffs 64,128,192,256, dual cutoffs 8,16,24,32.
  Use four Gauss panels on each compact pulse. Integrate the scalar
  spectral measure independently by hypergeometric series and Mehler
  quadrature. Test sender and receiver norms and static cross
  covariance against direct line smearing. During development the
  independent integral caught a missing factor of two in the signed
  second moment. The corrected dev value is 3.89171965048.
* Use uniformization grids of 64,128,256 points per unit, inverse FFT
  periods 256 and 320 and integrate the centred primitive over |y|≤40.
  Compare Dirichlet derivative modes 1,4,16,64 to all modes. The
  omitted physical-coordinate measure at the two ends shrinks
  exponentially. Check active shift 0.625 with a fixed line generator
  separately from passive covariance. Use the [plan](phase150-plan.md)
  screens and keep earlier rows. These checks are empirical.
* The controlled comparison is between two pulses at fixed reference
  time, with neither switching work nor a conversion to seconds.
  Apply no speed-limit interpretation without the matched Hamiltonian.
