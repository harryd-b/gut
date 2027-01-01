# Phase 194 | Check state reversal with finite records

The exact detector calculation in ff2fd9e shows a large offset from
cross-correlated meters. Check whether the sign-odd contrast is measurable
before taking either limit. Use one million independent synthetic records
per sign, width 0.5 and delay 0.05, with a fixed seed of 194. This choice
trades larger disturbance for precision and is not a weak-limit claim.

Sample the initial Gaussian variables and transform them by the pointer
coupling and the free or rotating evolution. Regress the observed
displacement divided by time on both final positions with an intercept.
For free states also fit against the first final position alone. Compare
plain, matched-noise and cross-correlated instruments. Report half the
difference of signed slopes and its standard error. Require deviations
from the exact finite predictions below five standard errors. Compare
the contrast to the ideal zero-delay reference separately.
