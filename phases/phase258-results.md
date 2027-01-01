# Phase 258 | Does electric energy connect the clock to the force?

[Registration](phase258-plan.md) · [Phase 257](phase257-results.md)

**Adding electric energy lifts the zero pair energy.** The bounded
prisms show a roughly linear rise in energy with distance over just
three lattice steps. The ladder spectrum favors a gap. Neither result
establishes the phase of the bounded model in bulk three dimensions.
A separate noncompact 3D control supports both linear waves and a
Coulomb energy. Its clock and static cost leave a free scale.

## A. Bounded electric deformation

Keep the two Phase 257 weights and their Hermitian plaquette generator
H0. Work in the effective link basis F_e in {-1,0,1}. Set

    H(z) = H0 + z sum_e F_e^2 / 2,   z in {0,.05,.25,1,4}.

The diagonal term cannot change divergence and every plaquette move
is a closed cycle. Build open 2 x 2 x L prisms with L=2,3,4. Generate
every allowed state one square layer at a time: its internal four links
and the incoming flux fix the outgoing links by Gauss's law. Reject
overflow and enforce zero flow outside. Check every state and loop
against the incidence matrix. The largest neutral block has 48,273
states on 28 links. No isolated net charge is allowed.

[Prism code](../scripts/phase258ac.py) · [Sector energies](../data/phase258/prism.csv).
At zero the positive weighted vector is annihilated by H0 in each
case. At positive z sparse diagonalization starts from this vector
and continues from the preceding lowest state. The largest eigenvector
residual was 3.71e-11. The real nonpositive off-diagonal elements
permit a nonnegative ground vector, with nonzero overlap with the
strictly positive starting vector. On the cube the zero-field energy
derivative equals the original mean of sum F_e^2/2. A symmetric
step of 1e-5 independently verified it within 2.3e-10 in both
designs and both vacuum and adjacent-pair sectors.

## B. Propagation versus a gap

[Periodic ladder code](../scripts/phase258b.py) · [Spectrum](../data/phase258/ladder.csv)
· [Fits](../data/phase258/fits.csv).

To resolve longer wavelengths we also used periodic two-leg ladders
of lengths 4,6,8,10,12. At zero net longitudinal flux the top links
h_i determine the lower links -h_i and rungs h_(i-1)-h_i. Enforce
the same link bounds everywhere. One plaquette move changes one h_i.
This is a narrow strip, not a periodic 3D box. At length 12 there
are 39,203 allowed states. Decompose translation orbits into exact
momentum sectors. For the two lowest nonzero mode indices, apply the
Fourier-transformed rung flux to the ground state. Report the lowest
resolved line with squared normalized overlap above 1e-7 among the
five lowest eigenstates (all states for small blocks). The reported
line carries at least 97% of the response in every case. The largest
excitation eigenvector residual is below 4e-14. Energies use the
unperturbed plaquette rate as the unit.

| Design 2, first mode | L=4 | L=8 | L=12 |
|---|---:|---:|---:|
| z=0 | 1.086 | .758 | .686 |
| z=.05 | 1.162 | .847 | .779 |
| z=.25 | 1.510 | 1.242 | 1.187 |
| z=1 | 2.999 | 2.829 | 2.793 |
| z=4 | 9.064 | 8.994 | 8.978 |

At z=.25, omega/k rises 41% from L=8 to 12 for the first mode.
Fitting omega^2 = gap^2 + b k^2 on L=8,10,12 gives gap 1.137
versus 1.094 from the second mode. This two-parameter diagnostic
on three points favors a gap over the through-origin linear fit.
The widths remain fixed. Neither this extrapolation nor the prism
first moments prove an infinite-volume gap. The prism observable is
a transverse side difference weighted by a longitudinal cosine. Its
first moment is not a resolved dispersion pole.

## C. Source energy in the same Hamiltonian

Insert +1 on one end corner and -1 along the same edge line, subtract
the vacuum energy on that prism at that z. These are complete neutral
sector energy differences including source self energies. Changes
with distance are the available interaction diagnostic.

| Design 2, L=4 | d=1 | d=2 | d=3 |
|---|---:|---:|---:|
| z=0 | 0 | 0 | 0 |
| z=.05 | .01807 | .03324 | .04814 |
| z=.25 | .12247 | .24086 | .35045 |
| z=1 | .58410 | 1.19618 | 1.80254 |
| z=4 | 2.17938 | 4.37260 | 6.56427 |

Both designs increase monotonically at every positive weight tested
on this geometry. At z=.05 an adjacent pair in the middle costs
.01674 versus .01807 at the end in design 2. Boundary effects matter.
At z=4 the two successive increments are 2.193 and 2.192. A pure
constant minus 1/d would give a second increment one third of the
first. These numbers resemble a string on this strip, not proof
of confinement in 3D.

At fixed finite volume a path must connect the charges, so sum F_e^2
is at least d, attained by a shortest unit path. Positivity of H0 and
the trial path give E_pair = z d/2 + O(1) at large z, while the
empty-link trial bounds the vacuum by O(1). The constants can depend
on volume. This limit cannot be interchanged with the bulk limit.

## D. Can the original statistical state calibrate the clock?

[Clock controls](../data/phase258/clock.csv) · [Code for D-F](../scripts/phase258def.py).

There are two distinct state choices. In the coherent quantum parent
the original amplitude vector is pure, not a faithful density on
the full matrix algebra. For a classical mixture diagonal in link
configurations, set rho=diag(w/Z) in a fixed sector. On the cube the
Frobenius norm of [H(z),rho] ranges from .135 to .502. The added
diagonal energy commutes with rho, so no z repairs the mismatch.
This mixture cannot be a Gibbs state of that H at any temperature.
This does not exclude other states sharing some of its observables.

Preparing a new Gibbs state exp(-H/T)/Z gives K=-log rho=H/T+constant.
The physical gap equals T times the modular gap. Reconstructing H
modulo a constant agrees within 3e-13 for T=.5,1,2. This is an
identity when the temperature is supplied. An independently observed
modular and physical frequency could calibrate it. Neither the
classical sampling steps nor the static charge counts do so.

## E. Bulk control and the Planck hypothesis

Keep the Phase 257 noncompact Gaussian Hamiltonian, independent of
the bounded calculations. For lattice momentum k=2 sin(pi/L) and
v=.5895756573 from the Phase 256 extension, the transverse quadratic
coefficients and equations are

    u = z + gamma k^2/(4 v^2),      b = gamma k^2,
    A_dot = u D,                  D_dot = -b A,
    omega^2 = z gamma k^2 + gamma^2 k^4/(4 v^2).

For z>0 the small-k speed is c=sqrt(z gamma). The two terms are
equal at k_star=2v sqrt(z/gamma). At z=0 the mode remains quadratic.
[Bulk modes](../data/phase258/bulk.csv) were obtained from the two
eigenvalues of the generator on L=8 to 256 grids. At L=256 all 12
positive parameter combinations agree with linear phase speed within
0.87%. For gamma=1,z=.05 the phase speed falls from .6865 at L=8
to .2246 at 256, approaching .2236. This is an exact linear system
on a lattice with unbounded fields, not a measurement on a 256-cubed
bounded quantum system.

For a neutral source and sink the minimizing D is longitudinal and
curl-free. The [periodic 3D solve](../data/phase258/static.csv) uses
the inverse discrete Laplacian with constant mode removed. The face
energy relative to the vacuum is z[G(0)-G(d)]. Subtracting the constant
self term leaves -z G(d), asymptotically -z/(4 pi d) in infinite
volume. Checks at L=16,32,64 recover the assigned coefficient. The
same z is recovered independently within this model from the zero-point
variance S=b/(2 omega) using z=omega/(2S)-gamma k^2/(4v^2).

If one lattice step has length ell, the dimensional crossover momentum
is k_star/ell in units hbar=1. Identifying ell with the Planck length
sets a unit but leaves the dimensionless k_star free. The lattice
momentum is bounded by 2 along an axis and 2 sqrt(3) overall. Formal
crossovers above a cutoff cannot be observed on that lattice. These
expressions describe a momentum scale, not a wavelength of one step.

## F. Does combining both descriptions select a coupling?

In units c=1 and for unit lattice charge, the Gaussian control gives

    gamma=1/z,   v=T/z (thermal infrared matching),
    k_star=2 v z=2T,   alpha_model=z/(4 pi)=k_star/(8 pi v).

The temperature here is dimensionless in the energy unit hbar c/ell.
All equalities are conditional. The thermal identification equates
the infrared static *cost* z/(4 pi T) with 1/(4 pi v). It does not
identify energy with log probability.

| k_star | T | z/(4 pi T) | z/(4 pi) |
|---:|---:|---:|---:|
| .25 | .125 | .13497 | .01687 |
| .5 | .25 | .13497 | .03374 |
| 1 | .5 | .13497 | .06749 |
| 2 | 1 | .13497 | .13497 |
| 4 | 2 | .13497 | .26995 |

[Scale controls](../data/phase258/scales.csv). The table holds speed
and infrared cost fixed. It does not assert agreement at finite k.

Additional [finite-momentum test](../data/phase258/shape.csv). The
thermal oscillator variance is b coth(omega/(2T))/(2 omega).
Substituting the above matches, with x=k/k_star, gives

    S(k)/v = x coth(x sqrt(1+x^2))/sqrt(1+x^2).

This tends to one at both ends and dips in between. On Phase 257's
L=24 design 2 the chain-mean ratio S4/S1 was 1.0030 +/- .0052.
The k_star=1 hypothesis predicts .8301. It fails this shape test
under the stated mapping. Examples .01 and 16 predict 1.0007 and
.9976. Both are nearly flat on these modes for different reasons.
This is a diagnostic using the earlier undeformed data, not a fit
of the deformed bounded Hamiltonian. No unique scale or physical
fine-structure constant follows.

## Decision

The next discriminating measurement is the unequal-time transverse
correlator in a growing, fully three-dimensional bounded volume.
Compare its lowest energies with potential differences from the
same generator, especially at weak z where the narrow geometries are
least conclusive. Keep the common normalization independently testable.

Run python -B scripts/phase258ac.py, python -B scripts/phase258b.py
and python -B scripts/phase258def.py from the repository root with
NumPy and SciPy. Set OPENBLAS_NUM_THREADS=1. The last script reads
the first two outputs, the Phase 256 extension vacuum summary and
Phase 257 chains. The sparse solver can give roundoff differences.
