# Phase 168 | Supplementary outgoing test

After inspecting the [registered](phase168-plan.md) scan and pulses,
the delay peaks near 1.40. Positive maxima number only two and three
in the two windows. The long-lived gate fails. Alternating extrema
are about 2.25 apart and shrink by roughly a factor of six over
each half cycle. This motivates a separate short-lived pole test.
Do not change the original windows, threshold or verdict.

With time convention exp(-i k t), seek a complex k near 1.4-0.8i
by matching the regular solution to a purely outgoing one. Continue
the background ODE along rays z=R+t exp(i angle), starting at
R=2 and 3. Use angles 0.85 and 1.1 radians and ray lengths 20 and
40. Require Im(k exp(i angle))>0, consistent roots within 0.001
and vanishing incoming coefficient. Vary integration tolerance.
Check the free outgoing mismatch at the same k, and check that the
Wronskian has a nonzero slope. This is a local search only.

Use the root from the shortest ray at R=2 and angle 0.85 to predict
the pulse shape. Estimate just two real quadrature coefficients on
times 3 through 6. Check relative L2 errors on disjoint times 6 to
12 and 12 to 18 for both pulses and resolutions. Report any tail
mismatch. This comparison is exploratory because the pulse histories
motivated the test. No second long-lived mode or particle lifetime
will be inferred.
