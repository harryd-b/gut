# Phase 246 | Interaction phase over one crossing

[Plan](phase246-plan.md) · [Data](../data/phase246)

**No coupling was determined.** In units c = hbar = 1 the magnitude of
a pre-existing Coulomb energy times d is constant. That cancellation
assumes the interaction. We tested what the existing clocks supply.

For the Phase 148 records compare exp(i t K_product) exp(-i t K_joint).
The argument of the product of diagonal returns 00 and 11 times the
conjugates of 01 and 10 cancels diagonal local phases. The product
control gives zero and the classical table gives t log(5) modulo 2 pi.
For the entangled example at t=1 the smallest return modulus is 0.633
and replacing the ordered product by the exponential of the difference
gives Frobenius error 1.655. A diagonal phase alone misses mixing.

For the Phase 245 probes put A = -G_pq and use the force F that shifts
an isolated even probe by one rms. Completing the quadratic form gives
the connected held phase t F_left F_right (A^-1)_02. Product clocks
give zero. For equal signs, even calibration and the finer quadrature:

| radius | d=2 | 4 | 8 | 16 | 32 | 64 |
|---|---:|---:|---:|---:|---:|---:|
| 0.5 | .178024 | .088769 | .044356 | .022175 | .011089 | .005549 |
| 0.75 | .268366 | .133303 | .066551 | .033264 | .016632 | .008319 |

The odd calibration changes the coefficient slightly. Opposite signs
reverse the phase. Doubling both forces quadruples it. Switching on for
one crossing instead gives an oscillatory response with imperfect
visibility (0.293 at radius 0.5 and d=4). Ordinary massless propagation
with the assigned scalar source gives a held phase 2.67788 for either
radius under even calibration. Its switched phase falls as 1/d because
only the nearer parts of the supports have communicated by that time.

The leading vacuum winding density is a determinant of three gradients
divided by 2 pi^2 f^3. Wick contraction gives six times the determinant
of the cross derivative of the Euclidean propagator before normalization.
Integrating over relative Euclidean time at nonzero d gives
-63/(512 pi^9 f^6 d^11), checked at three quadrature orders. This
separated-point susceptibility is neither the energy of two finite
cores nor a calculation of their joint modular state.

Reproduce with Python, NumPy and SciPy using scripts/phase246_records.py,
scripts/phase246.py and scripts/phase246_winding.py. See Phase 247 for
an intrinsic time comparison.
