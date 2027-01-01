# Phase 159 | Can a spacetime wave carry a protected internal orientation?

[Plan](phase159-plan.md) · [Main calculation](../scripts/phase159.py)
· [Exact evolution example](phase159-event.md)

**A measurable polarization orientation exists. Its linking does not
protect an electron in the tested theory.** The conditional unit texture
passes the rotation parity test missed by a literal spatial normal in
[158](phase158-topology.md). The physical amplitudes can nevertheless
pass through zero at finite energy. An explicit vacuum tensor wave
changes its two-channel linking while conserving all Fourier powers.

## One metric, two complex amplitudes

Start with the tensor family of [157](phase157-results.md) at a
common propagation direction z. Use positive-frequency amplitudes
with a common phase reference. Let e₊ and e× be orthonormal transverse
linear polarizations and E=(e₊+i e×)/√2. Write the analytic tensor
u E+v E*. For intensity I=|u|²+|v|²>0 form the unit vector

    n₁+i n₂ = 2u* v/I,    n₃ = (|u|²−|v|²)/I.

This Stokes construction removes common phase and intensity. The
circular imbalance n₃ is invariant under proper rotations of the
transverse basis. The complex transverse pair needs a reference.
For example (u,v)=(1,0) and (1,1)/√2 give n₃=1 and 0, distinguishable
by a coherent tidal detector. Co-rotating the physical detector and
the wave leaves their contraction unchanged. The relative angle of
a wave and a specified detector can be measured. A new arbitrary
frame choice cannot change a physical prediction.

Active rotation by θ sends E to exp(−2iθ)E, so n₁+i n₂ acquires
exp(4iθ). The script checks this directly at 257 angles, including
co-rotating the probe. Compare the [spin-four transformation in
Romano and Cornish, Appendix A](https://arxiv.org/abs/1608.06889).
This is a bilinear of two helicities. It does not add a spin-four
particle, a spinor or an independent internal gauge group.

## The conditional rotation result

For a fixed reference axis and a based Stokes texture with north-pole
boundary, axial rotation acts on the argument and turns the target by
wθ. In the [158 convention](phase158-topology.md) the [Krusch–Speight
full-turn test](https://arxiv.org/abs/hep-th/0503067) is
H(H−w) modulo two at Hopf number H. The sign of w does not affect parity.

| Interpretation at H=1 | w | 360° class | 720° class |
|---|---:|---:|---:|
| Internal target held fixed | 0 | 1 | 0 |
| Physical spatial normal | 1 | 0 | 0 |
| Scalar versus tensor relative phase, formal comparison | 2 | 1 | 0 |
| Tensor polarization | 4 | 1 | 0 |

[All loop controls](../data/phase159/loops.csv) include reversed and
even H. Class one permits a sign in a chosen double-cover quantization.
The normalized map restriction would have to survive to claim this
for physical waves. Only the axial action was used. A fixed z basis
does not identify the transverse planes of all propagation directions.
The degree is not a spin eigenvalue and no doublet was derived.

## The missing protection

Take the unit Hopf lift (u,v) of Phase 158 and amplitudes proportional
to exp(−r²/2+i k₀z) [(1−t)(u,v)+t(1,0)]. Here t parametrizes a path
of initial data, not elapsed time. The normalized orientation tends
to the north pole. The physical intensity tends to zero, so that
orientation boundary is a choice rather than a vacuum requirement.
The pair vanishes at the origin at t=1/2. Its derivatives stay finite.

After positive rescaling and removal of the common carrier phase,
the four real lift coordinates are

    (r²+2t−1, −2(1−t)z, 2(1−t)x, 2(1−t)y).

Let f=atan2(2(1−t)r,r²+2t−1). The degree in the Phase 158 convention
is −(2/π) ∫ sin²(f) f′ dr. At infinity f=0 and at zero it goes from
π to 0 across the event. [Quadrature](../data/phase159/unwind.csv)
confirms H=1 through t=0.499 and H=0 from 0.501. There is no degree
at the crossing. More generally, if independent third amplitudes
are admitted and only common phase removed, π₃(CP²)=0 by the
S¹→S⁵→CP² exact sequence. Even a nonzero triplet need not protect
the two-component Hopf number. This comparison does not imply actual
conversion between tensor and massive scalar waves.

## Enforcing the gravitational constraints

A localized fixed-basis envelope need not be transverse. In each
nonzero Fourier mode let P=1−k̂ k̂ᵀ. Use the tensor
P T P−P tr(P T P)/2 and remove k=0. Evolve each retained component
at ω=|k|. These complex amplitudes specify real fields by adding the
conjugate negative-frequency part. The periodic box is a regulator.
The discrete Nyquist modes use the signed FFT convention.

| Carrier | Initial squared norm removed | At crossing | Final |
|---|---:|---:|---:|
| π | 19.917% | 14.374% | 9.359% |
| 2π | 6.643% | 4.159% | 2.485% |

The [two grids](../data/phase159/wave.csv) agree in loss fraction to
better than 6e−8. Trace and longitudinal checks passed. The projected
path is linear before normalization. Energy and wave action are
positive quadratics with [minima](../data/phase159/minima.csv)
above zero. Thus either can be held fixed separately by a smooth
overall rescaling. No projected Hopf number was assumed. The separate
[exact wave test](phase159-event.md) goes further and preserves both
simultaneously as well as each helicity power.

In the unconstrained-amplitude linear tensor theory the axial rotation
loop itself contracts even at fixed finite energy. At each momentum
radius and helicity the amplitudes form an angular Hilbert space.
For a smooth packet supported away from the polar axes choose the
usual spherical polarization frame, equivariant under axial rotation.
An axial turn translates the azimuthal argument. At each radius and
helicity with nonzero angular norm choose an axisymmetric smooth
reference profile of the same norm, with phase aligned to give
nonnegative real overlap with the original packet. This overlap
is the same for every angle of rotation. Interpolate linearly to
the reference and normalize on that shell. The norm cannot vanish,
and the end loop is constant. Zero shells stay zero. Measurable phase
choices suffice in the finite-energy topology. This free contraction
also proves triviality in the based fundamental group. It preserves
radial power per helicity and hence energy and action. It need not
preserve pointwise intensity, total momentum, angular momentum or
a stronger smooth topology. An independent constraint enforcing
nonzero local amplitude was not found.

## Energy, charge and the electron

The quadratic TT action contains (∂t h)²−|∇h|² up to a common
normalization. A scalar curvature square does not add a linear
tensor stiffness since the tensor has R¹=0. At this order no
positive competing four-gradient term of the Phase 158 type occurs.
For a free solution in three-space h_L(x,t)=L⁻¹ h(x/L,t/L),
wave action ∫|k| |ĥ|² d³k is unchanged and energy scales as 1/L.
This is a spatial dilation in the infinite-space theory, not a
continuous symmetry of a fixed periodic box. A packet with waves
in several directions can have timelike total four-momentum. Its
invariant energy also scales down with spreading. No preferred
rest scale, stationary localized minimum or electron inertia results.
The analysis does not exclude nonlinear trapping beyond this branch.

Helicity powers are conserved in free propagation. No coupling of
these powers to an electromagnetic potential follows. For smooth
normalized fields the pulled-back area form is exact wherever
a global lift exists, giving zero net flux on closed surfaces.
The event shows why the normalized linking current cannot be
conserved throughout the physical wave space. An ordinary smooth
source-free Maxwell field on a ball has zero net electric flux too.
There is no derived electric source or absolute charge, no protected
spin doublet, and no magnetic splitting or g prediction. None of the
[156](phase156-plan.md) missing electron observables can be calibrated
by the arbitrary carrier or box size.

## Decision and reproduction

A proposed repair must derive a reason why polarization zeros cost
infinite energy, leave the physical state space, or carry a compensating
conserved quantity. Merely normalizing a wave discards these zeros.
The next sharp test for the project is whether its existing charge
sector supplies a conservation law through such a zero, with a
measurable current. This is open.

Run from repository root with NumPy and SciPy.

```powershell
$env:OPENBLAS_NUM_THREADS='1'
$env:OMP_NUM_THREADS='1'
python -B scripts/phase159.py data/phase159
python -B scripts/phase159_event.py data/phase159
```

All six CSVs reproduced byte for byte from a fresh checkout of
33c5618. The event calculation was supplementary. Its detector
limitation and initial sampling failure are documented in the
[derivation](phase159-event.md).
