# Phase 148 | Predictions before the fresh run

Retain the [access classes and proof](phase148-access.md) and
[clock controls](phase148-clock.md). No surface coupling is fitted.

At k=−0.625 and +0.375 the left plateau should read 0.328125 and
0.203125, respectively, including for radius 0.14. The corresponding
right readings are 0.171875 and 0.296875. Keep M0 fixed, M1 increasing
and M2 decreasing. The new unit bump at −0.32 with half-width 0.045
sees only the left rise. Predict the ratio of its two signals is
21/13, and the shifted-right-step control gives zero change there.
Predict charged E1 per unit L equal to 1/(2 pi), compensated E1 zero
and relative norm proportional to (k+1)².

Use the logistic step of [147](phase147-freeze.md) on each transition
after mapping endpoints to −1 and 1. For the second shape replace z
inside by z+0.35z(1−z²). Plateau transitions run from −0.65 to the
left edge of the left window and from its right edge to the central
window's left edge. At radius 0.19 use both shapes in the overlaps
to partition G and correct each local calibration by a multiple of
cut times (1−cut). Predict vanishing reconstruction and individual
calibration residuals. The correction need not preserve monotonicity
at each intermediate sequential stage.

Use [145](phase145-results.md) noise normalization and the registered
refinement thresholds. Use the larger of final method gap or refinement
change in absolute units plus 1e−10 per quantity as empirical error.
Keep all orders. Exact support, continuity and membership arguments
take precedence over finite quadrature.
