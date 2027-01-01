# Phase 147D | Conditional control frozen before B−20 and probe 2

[Audit](phase147-audit.md). Detector indices start at zero. Set Q=1
and hold the dilation step fixed within each pair. The positive rise in
log coordinate u has three smooth unit steps centred at 0, −0.35 and
+0.35 with respective weights

    1/2, 1/4 − k/8, 1/4 + k/8,     −1 ≤ k ≤ 1.

Each step is the logistic of 2z/(1−z²) for |z|<1 with constant
continuations 0 and 1, where z=(u−centre)/0.075. All weights remain
positive. Total rise, support windows and anchors agree. The local
control subtracts a unit step at 1.6. For the charged version remove
that step and compensate outside the positive arc. All probes vanish
before the local fall. The constant plateau has zero derivative.
Both versions therefore have the same predictions for the tested means.

Use [145](phase145-results.md) unit-integral probes and one fixed
gain of 1. No calibration. Probe 0 sees only the central step and
probe 1 favours the right. Development gave M0=1.62205259 and
M1=0.37496283+0.18624134 k. At probe 2 (−0.375,0.75) predict

    M2 = A + B k,   A = D0/2 + (D_left+D_right)/4,
    B = (D_right−D_left)/8 < 0,

where D is the integral of each fixed step derivative against probe 2.
The left support lies closer to the peak. Thus the ordering reverses
for k=±1. A fixed source reversal negates every reading. Switching off
gives zero. These controls are engineered, with no free parameter
estimated from the fresh data.

For each field choose k=tanh(F) as an explicit bounded trial encoding.
Use the Phase 145 basis and normalization, including (H_i+D_j)/sqrt(2).
Fix the marked disk point 0.13+0.07i and unit direction exp(0.4i)
for all shapes. These settings are supplied, not inferred. Predict
M2−A has opposite sign to F whenever resolved. Velocity reversal
takes k to −k at the same charge. This differs from polarity reversal.
Uniform frames give the same mean A for every field by oddness, with
extra variance B² E[k²]. The odd part alone cancels. An alternative
constant k=0 passes the charge and first-probe tests. The trial rule
has no privileged status, no concatenation law and no intrinsic choice
of marked frame. The response on B−20 tests this assumed encoding.

Use orders 64,128,256 or higher. Compare marked contrasts to the
symmetric profile and report changes at depths 5,6,7. Use area grids
512 and 2048 and direction grids 32 and 64 for frame variance.
Use the largest last refinement change per quantity plus 1e−9 for
integration, with the registered tenfold and absolute screens. Report
the noise of one independent on/off difference as sqrt(2V+extra),
where V is the smeared vacuum variance. For fixed profiles extra=0.
For N independent pairs divide by sqrt(N). No apparatus noise or
physical time scale is supplied.
