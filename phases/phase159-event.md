# Phase 159 | Linking can change during free tensor evolution

Supplementary calculation after the [registered interpolation](phase159-plan.md).
[Code](../scripts/phase159_event.py) · [Windings](../data/phase159/event.csv)
· [Constraints](../data/phase159/events_check.csv)

## An exact physical evolution in the linear theory

A path between configurations need not solve a wave equation. Test
that distinction in the massless tensor branch of [157](phase157-results.md).
Use a flat periodic cube of side 2π and dimensionless time with c=1.
Use positive-frequency complex amplitudes, taking real parts for the
physical metric. Every term has phase exp(i k·x−i|k|t). An arbitrary
common small multiplier keeps this a linear perturbation.

Let E be the analytic tidal tensor R_0i0j. A fixed detector system
reads F=(E_xx−E_yy)/2 and G=E_xy. The phases here require both
quadratures. They describe two components with respect to a reference
axis, not an observer-independent map for arbitrary wave directions.
Write d=√10. Choose

    F = exp(3iz−idt) (sin x+i sin y)
    G = exp(3iz) [(3+i)exp(−3it)
        − ((1+i)cos x+cos y) exp(−idt) − exp(iz−4it)].

These are six Fourier components with momenta (0,0,3), (0,0,4),
(±1,0,3), (0,±1,3). To construct them as a metric wave, project
the plus and cross basis tensors onto the plane transverse to each
momentum and remove the transverse trace. Invert the two by two
detector response there. It is nonsingular at all these directions.
For each reconstructed tidal coefficient E_k put h_k=2E_k/|k|².
Thus each metric term is transverse, traceless and solves the vacuum
linear equations. Its physical polarizations evolve with a common
phase for each k, so both helicity populations are constant. The
positive-frequency energy sum Σ |k|² ||h_k||² stays at 11.608648815
in the chosen amplitude units. No transfer or external source occurs.

## Counting the integer without resolving a knot on a voxel grid

Where the pair is nonzero let Z=(F,G)/||(F,G)||. This defines a
map from the three-torus to S³. Composing with the Hopf map gives
the polarization direction. Its pulled-back area form is exact
because this lift is global. The integral of the normalized Hopf
three-form is the degree of Z by pullback. This is the zero-primary-class
case on the torus. It uses no identification of the torus with S³.

For a regular target (0,exp(iγ)), F=0 restricts x and y independently
to 0 or π. The transverse Jacobian has sign cos x cos y. Hence
degree is the sum of the four z windings with signs +,−,−,+.
A constant unitary switch from linear to circular channels preserves
the degree. Write G=exp(3iz)[C−exp(iz−4it)] on each line. Each
winding is three plus one if |C|<1, three if |C|>1. At equality the
pair has a zero. The carrier threes cancel in the signed sum.

At time zero the only zero is x=y=z=0 modulo the periods. On the
00 line C(0)=1 and d|C|/dt at zero is 3−√10<0. The other three
centres are strictly outside the unit circle. Thus there is an exact
jump from zero to one for sufficiently small negative and positive
times. The field stays smooth. Only the division by amplitude fails.

| Time | Four windings in order 00, 0π, π0, ππ | Degree |
|---:|---|---:|
| −0.01 | 3, 3, 3, 3 | 0 |
| −0.001 | 3, 3, 3, 3 | 0 |
| 0 | Undefined, 3, 3, 3 | Undefined |
| 0.001 | 4, 3, 3, 3 | 1 |
| 0.01 | 4, 3, 3, 3 | 1 |

A direct 128-point phase sum initially missed the near-zero winding
at t=0.001. Removing the known carrier before sampling resolves it.
The 128, 512 and 16384 point results then match the analytic count.
At 16384 the direct sum with the carrier also agrees.

## A stronger zero and a limitation

The initial check that every component of E vanishes failed for the
six waves. A component outside the two detector channels has magnitude
6/19 at the event. Keep this failure. It illustrates the danger of
treating a detector pattern as a fundamental field.

As an additional control add four terms to F only,

    c exp(3iz−i√13 t) (sin 2x+i sin 2y),    c=−11/19.

For the x-directed offsets of size n, transversality and trace give
E_xz/F=−6n/(18+n²) for the positive offset, with opposite sign
for the negative one. The y pair has the corresponding reversed
sign. The ratio of the first and second factors fixes c. These
extra terms cancel the remaining components at the origin. At t=0,
Re G after removing exp(3iz) is 3−cos x−cos y−cos z, so the common
zero is unique. The real Jacobian of (Re F,Im F,Re G,Im G) in
(x,y,z,t) has determinant

    (1+2c)² (3−√10) ≈ −0.00404570344.

It is a simple zero and therefore changes degree by one locally
with the same orientation as the six-wave crossing. The four-line
count belongs only to the six-wave case. No claim is made that the
metric, its derivatives or the full Riemann tensor all vanish.
The ten-wave calculation concerns the entire electric tidal tensor.

These examples disprove general conservation of this two-channel
winding under the linear wave evolution. They are periodic rather
than isolated particle solutions. They neither rule out additional
nonlinear constraints nor establish an electron production event.
