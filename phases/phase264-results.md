# Phase 264 | Which loop, which frequency?

[Plan](phase264-plan.md) | [Supplement](phase264-supplement.md) | [Phase 263](phase263-results.md)

**The elementary loop sine fails the magnetic-field test in the
coherent count state.** Much of its low-momentum power is longitudinal.
The earlier winding core has a reproducible scattering feature that
relates radius to a physical frequency in that model. It does not
supply an independent rest energy or a modular time calibration.
No value of the electromagnetic coupling is inferred.

![First-mode flux loop powers and radial delay](../data/phase264/diagnostics.png)

Left panel uses the first harmonic in each periodic zero-winding
volume. Error bars are one chain-based standard error. The right
panel uses the separate Phase 161 continuum core.

## A. A bounded loop operator

Use the Phase 258 flux basis F_e in {-1,0,1}. For an oriented square
p let s_p have two positive and two negative entries in the periodic
coordinate convention. Equivalently use the oriented cycle in the
open prism basis. Its incidence divergence is zero. U_p adds s_p
if all links stay in bounds and annihilates the state otherwise.
Its adjoint reverses the orientation. Define

    B_p=(U_p-U_p*)/(2i),     C_p=(U_p+U_p*)/2.

B is a candidate magnetic observable. The operator products U*U and
UU* are projectors onto forward and reverse admissibility. In the
neutral open cube each face permits 34 of 69 forward moves. For one
consistent ordering of six outward shifts the formal flux increments
sum to zero. The actual product returns only 7 of 69 neutral and 4
of 54 charged basis vectors because intermediate moves can be blocked.
The counts can depend on ordering. This differs from exact cancellation
of unitary link phases. [Algebra](../data/phase264/algebra.csv) and
[closed surface](../data/phase264/closure.csv).

## B. What the commutator measures

With D_e diagonal in flux, [D_e,U_p]=s_pe U_p. Hence

    [D_e,B_p]=-i s_pe C_p.

Check all edges of all faces in both cube sectors by direct matrices.
The maximum error is zero. A finite matrix commutator has zero trace,
so a nonzero scalar canonical bracket cannot hold on the entire space.
For a matched Fourier pair the derivative supplies k=2 sin(pi m/L)
up to a phase. The remaining factor is the spatial average of C for
the corresponding orientation. In the positive zero-winding state
its mean goes from .35375 at L=6 to .35267 at L=24. Its state
standard deviation goes from .02137 to .00268. Independently
recover the mean from the electric-loop cross moment. The largest
discrepancy is 1.71 chain errors over 40 cells (rounded up).

Dividing by the mean bracket calibrates one expectation. It cannot
turn a longitudinal contribution into a curl. We report diagnostic
ratios Zraw=sqrt(ST/SD) and Zcal=Zraw/abs(mean C) before division
by 4 pi. Neither is identified as the physical impedance.

## C. Same-state measurements

The state is the undeformed coherent parent psi(F) proportional to
2^(-n/2), n=sum F_e^2. The diagonal sampling distribution is psi^2.
Let t=s_p dot F. For admissible forward and reverse shifts the
amplitude ratios are r_plus=2^(-2-t) and r_minus=2^(-2+t), with
zero for a blocked shift. Then

    (B_p psi)/psi = i (r_plus-r_minus)/2
    (C_p psi)/psi =   (r_plus+r_minus)/2.

Use the squared modulus of the Fourier sum of the first ratio to
compute the norm of the mode acting on the state, including cross
terms. Direct matrix action checks both ratios in both open cube
sectors. Average the two transverse components over three momentum
axes. SL uses the plaquette normal parallel to the momentum.
A true lattice curl has SL=0 for these axial modes.

Use 16 chains per size and winding, 512 warm-up sweeps and six sweeps
between measurements. Each sweep has 6 L^3 oriented proposals.
Counts per chain are 1024,1024,512,512,256 for increasing L.
Check link bounds, total occupation, zero divergence and winding.
Delete one whole chain per jackknife replicate. Sign and mode
comparisons use paired samples. Independent sectors and sizes use
quadrature errors. The largest split-half difference over the four
primary moments was 2.61 errors (rounded up). Trapping common to
all runs cannot be ruled out. Results concern the sampled components.

| L | First k | SD | ST | SL | SL/ST | Zcal |
|---|---:|---:|---:|---:|---:|---:|
|6|1.000|.5991|.07694|.02427|.315|1.013|
|8|.765|.5927|.05479|.02421|.442|.861|
|12|.518|.5918|.03820|.02447|.641|.720|
|16|.390|.6024|.03228|.02408|.746|.656|
|24|.261|.6091|.02792|.02394|.858|.607|

At L=24, m=1, SL/ST=.858 +/- .012. This is a per-component
ratio, not a fraction of all power. Zcal rises by .1044 +/- .0059
at m=2 on the same lattice. Matching m=1 at L=12 to m=2 at L=24
gives a much smaller Zcal difference of -.0088 +/- .0032.
The momentum dependence prevents a plateau claim.

[Mode estimates](../data/phase264/modes.csv) | [Halves](../data/phase264/halves.csv)
| [Matched momenta](../data/phase264/matched.csv) | [Contrasts](../data/phase264/contrasts.csv).
Contrast codes 0,1,2 denote winding, sign and harmonic respectively.
The uncertainty column in modes is the dimensionless ratio
2 sqrt(SD ST)/(k abs(mean C)). Columns ending in _se are sampling errors.

### Why the longitudinal contribution remains

In this particular product-amplitude state the sine ratio depends
only on the four links. Conditional on all other links, sum over
configurations on one face. Each forward term psi(F) psi(F+s)
cancels the reverse term. Thus a disjoint loop has zero correlation
with it, even with Gauss constraints and fixed winding. The same
holds for the factorized sign in D. Parallel plaquettes can share
links only at the four in-plane nearest neighbors. If A is the mean
self moment and b the mean signed shared-edge correlation, the
orientation-averaged spectra obey exactly

    SL=A+4b,       ST=A+4b-b k^2.

At L=24, zero winding, A=.233460 and b=-.052315. The implied constant
is .024201. The two spectra differ by a term quadratic in k. A
constant contribution to low-k power does not establish a magnetic sector.
Even subtracting SL by hand leaves a k-dependent ratio for flat SD.
The identity is specific to these amplitudes and local shifts.

[Local check](../data/phase264/geometry.csv). The largest discrepancy
between a direct ST and the local identity was -.002813 +/- .000948
at L=16, zero winding, sign change, m=2. A pre-specified follow-up
with 64 fresh chains gave -.000016 +/- .000532. This is 0.03 errors
from zero. Both results are retained. The original columns reproduced
exactly when the local diagnostics were added.
[Repeat](../data/phase264/replication.csv).

Correction during Phase 265. The original implementation counted
the last local self, edge and stack sample twice in each half.
The corrected discrepancy is 2.97 standard errors (previously 3.94).
All first 13 columns of both sample files reproduced exactly,
including direct ST, SL and cross measurements. The original
supplement records the reason for choosing the repeat cell.

## D. Does winding select quantum phases?

On each torus start empty or with one closed x string wrapping the
volume. Every plaquette preserves that flux. Within either sector
multiply the amplitudes by (-1)^(n/2), well defined since L is even.
In the charged open check use (-1)^((n-d)/2). This local diagonal
unitary preserves all flux distributions, Gauss constraints, winding
and the spectrum of the conjugated parent. It multiplies both ratios
by (-1)^t. The probe U is held fixed. Transforming it too would be
a basis change. A specified Hamiltonian with a prescribed hopping
sign could select a state, but winding alone does not.

At L=24, m=1 the unit-winding positive state has mean C=.35263.
The signed state has .01083 with exactly the same SD. The zero-winding
values are .35267 and .01076. For the two faithful Phase 263 neutral
states with equal diagonal and entropy, the face mean cosines are
.30984 and .32588. In the incoherent mixture the bracket mean vanishes
although the local sine variance is positive. See [cube](../data/phase264/cube.csv),
states 0 diagonal, 1 positive, 2 signed, 3 and 4 the two completions.

A wrapped flux line is not the degree of the Phase 161 map. A fixed
degree can supply a source label under the additional Gauss assignment.
The same diagonal rephasing commutes with any specified divergence,
as the unit-pair cube illustrates. No microscopic map from the
continuous core into all lattice coherences has been derived.

## E. Can a radial clock fix the radius?

The [Phase 161](phase161-equations.md) static log-radius Hessian
tests stability. For a time-dependent spherical perturbation eta,
the sigma kinetic weight is x^2 dx, x=r/ell. The spherical electric
field is fixed by enclosed charge and has no independent radiating
monopole polarization. With u=x eta, dimensionless frequency s=omega ell/c,

    -u'' + W(x) u/x^2 = s^2 u,
    W=2 cos(2F) + (q_F^2+q q_FF)/x^2.

Use the same stationary profile and regular inner solution u ~ x^2.
Dirichlet outer radii 10 to 160 and steps .02,.01,.005 show the
lowest frequency falling from .44735 to .02808. Its product with
the box radius approaches the free l=1 root 4.493409. Its norm
fraction inside x=1 falls from .000687 to 6.2e-10. This mode is
set by the boundary. [Box spectra](../data/phase264/radial.csv).

The supplementary real-frequency calculation matches the regular
solution to the free l=1 Riccati-Bessel pair. Scan s=.01 to 8
in steps .01. The dimensionless delay 2 d(delta)/ds peaks near
s=1.40, height 1.626, on all three steps in radius and four matching
radii. The free control has phase error below 3.5e-6 radians on the
fine grid. An independent adaptive integration using the outgoing
Wronskian, with frequency spacing .001 around the peak, agrees.
This broad feature establishes a model-dependent scale. It does
not establish an isolated pole, a bound excitation or a modular gap.

Since x50=.365275495, a physical measurement of that feature in
this specific model would imply

    omega_delay R50 / c approximately .5114.

A modular gap kappa would give omega=kappa T/hbar only for an
independently justified Gibbs clock with T in energy units. The
calibration is missing. Even granting ell=1, taking f=e/(4 pi)
preserves every dimensionless radial frequency and R50 when e
changes. The rest mass e f I/2 then changes as e^2. The temporal
scale does not fix the overall normalization of the action.

[Delay scan](../data/phase264/scattering.csv) | [Convergence](../data/phase264/features.csv)
| [Independent solver](../data/phase264/adaptive.csv) | [Scale family](../data/phase264/scale.csv)

## F. Decision on the coupling

In the canonical control the mode variances are SD=k nu/Z and
ST=k nu Z with zero longitudinal power. At 100 combinations of
input Z, momentum and temperature the covariance formula and the
Phase 161 mass-radius formula agree within 1e-13 when both receive
the same coupling. This [positive control](../data/phase264/positive.csv)
checks normalization only. In the actual tests the elementary sine
is not a transverse field and the radial product is not independently
known. There is no physical coupling estimate from this phase.

The next discriminating test is to resolve the transverse loop and
electric spectral weights at the same low-energy pole. Test whether
the longitudinal weight decays faster in imaginary time without
subtracting it by hand. Require a common dispersion, a calibrated
commutator and agreement with the charged-sector response before
interpreting the ratio.

## Reproduction

From the repository root with Java 11, Python, NumPy, SciPy and Matplotlib.
Raw data are chains.csv and repeat.csv under data/phase264. The Python
checks also read the Phase 263 state tables and the Phase 161 solver.

    javac -d $env:TEMP scripts/Phase260.java scripts/Phase264.java
    java -cp $env:TEMP Phase264
    java -cp $env:TEMP Phase264 repeat
    python -B scripts/phase264.py
    python -B scripts/phase264modes.py
    python -B scripts/phase264ef.py
    python -B scripts/phase264plot.py
