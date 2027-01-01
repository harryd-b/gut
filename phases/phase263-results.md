# Revised Phase 263 | What would fix the electromagnetic phase?

[Registered tests](phase263-plan.md) | [Previous](phase262-results.md)

**Decision.** The count law fixes the relative probabilities of flux
configurations. It leaves the quantum coherences and the calibration
of charge sectors open. Even fixing the entropy and first modular
gap allows unequal rates for the same flux observable. In a separate
Maxwell control, a specific ratio of two variances supplies the missing
normalization. No measured electromagnetic coupling entered the work.

## A. Independent inputs and units

The inventory covers the active Phase 255-262 model, its proposed
continuum interpretation and the Phase 161 winding check. These
are different models. Parameters from different rows below need
not coexist in a single action. Use hbar=c=1 only where stated.

| Object | Independent decisions or inputs | Consequences |
|---|---|---|
| Geometry | Three spatial dimensions, cubic connectivity, orientation, elementary cycles, boundary and winding sector, cell size ell | Incidence matrix and allowed plaquette support. The embedding in Planck units still needs ell/l_P. |
| Records | Three bits, flux labels -1,0,1, sign degeneracies a each, zero degeneracy 8-2a, local product counting before constraints | Conditional probabilities proportional to [a/(8-2a)]^n. Design a=2 is selected by prior tests, not geometry. |
| Sources | Local Gauss rule, charge integer q, identification of one winding with one flux increment, fixed normalization of its conjugate variable | Integer divergence is preserved. The unit-source identification remains a postulate. |
| Quantum state | Observable algebra, coherences, sector weights, restriction or purification | The complete faithful state fixes modular flow on a specified matrix algebra. Counts alone leave a family of density matrices. |
| Bounded energy | Reversible hopping rule, plaquette energy scale J, electric energy coefficient lambda | H/J=H0+(z/2)n with z=lambda/J. For the chosen rule z is free. More general symmetric edge rates add relative dimensionless weights. |
| Clock | Gibbs preparation if used, T/J, mapping from modular parameter to crossing time | An overall energy unit cancels from energy divided by propagation speed in cell units. A physical lattice speed uses J ell/hbar. |
| Continuum | Coefficients g and gamma in the quadratic flux energy. Charge q in the same fixed convention. Additional derivative terms if present | Speed fixes g gamma. The ratio g/gamma remains. In the Phase 258 control g was assigned z. In the bounded model g(z) is an inferred effective coefficient. |
| Winding core | Unit S3 map, stiffness f in inverse length, canonical charge e, coupling to conserved degree current | Dimensionless inputs include e and f ell. Scale stability determines a radius at those inputs. |
| Entropy | Surface definition, number of Planck areas, saturation, identification of thermal with surface entropy | 1.5 nats is the hypothetical Phase 262 target. It is not a property deduced for a lattice cube. |

The full quantum state is more freedom than one scalar. In a fixed
N-state basis, a Hermitian matrix of prescribed positive diagonal
has N(N-1) real off-diagonal parameters before extra symmetries.
Positivity restricts their range. In contrast, the *restricted*
Metropolis family has only one adjustable Hamiltonian ratio after
the unit of time is chosen. Discrete design and boundary choices
remain. L, d/ell, momentum label, projection lengths, guide, sample
count and thresholds specify numerical probes. The observed variance
v, fitted diffusion coefficient D, response derivative g'(0) and
finite-time slopes are outputs reused as inputs to approximations.
None fixes z. In particular g'(0) is not g.

## B. What geometry fixes

[Reversible parent test](../data/phase263/rates.csv). Let psi_i=sqrt(pi_i)
for the Phase 257 law. For any positive symmetric hopping J_ij on
allowed edges choose rates r_ij=J_ij psi_j/psi_i. Detailed balance
follows by multiplication by pi_i. In the symmetric representation

    H_ij = -J_ij  (i != j),    H_ii = sum_j r_ij.

This annihilates psi. Its quadratic form is the sum over unordered
edges of J_ij psi_i psi_j (x_i/psi_i-x_j/psi_j)^2. Thus stability
against negative energies and the same zero state hold for every
choice. On the 69-state neutral cube the Metropolis and uniform
hopping rules have width/gap 9.767 and 5.786. A common time rescaling
cannot turn one into the other. The prescribed parent has zero
ground energy in each allowed source sector before deformation.
Relative log counts across sectors can still differ.

## C. Derive the generator from the available information

Use the sign convention A(s)=exp(iKs) A exp(-iKs). With a=2,
n=sum F^2 and the fixed Gauss constraint, pi_i=2^(-n_i)/Z.

1. On the commutative record algebra all observables are diagonal.
   Its modular flow is trivial.
2. On the full matrix algebra the diagonal mixture gives exactly
   K=ln(2) n + ln Z. Coherences |i><j| acquire phase
   s ln(2)(n_i-n_j), but every electric flux operator commutes with K.
   No plaquette transitions or moving flux follow. Dephasing any
   completion preserves the counts and raises entropy by the
   relative entropy to its diagonal. The maximum entropy completion
   is therefore this same mixture, S=2.848016 nats.
3. The coherent square-root state has rank one. On its support K=0.
   The full logarithm is undefined off support. Tracing out eight
   links gives one face with 35 observed configurations and rank 19.
   Its entropy is 1.888143 nats. The compressed flux commutator
   norm is below 6e-14. The leakage norm ||(1-P) F P||_F is 1.700,
   so this compression does not implement the original observable
   on an invariant subspace.

There is a structural reason for the last result. Split links into
two sets. Given the divergence contributed by the first set, the
other must supply its complement. At fixed divergence and product
weights the amplitude factorizes within each compatible block.
Different divergence labels have disjoint support on both sides.
Consequently the reduced state has one supported vector per label.
Diagonal flux observables compressed to that support are diagonal
in those labels. Additional global additive constraints require
including their labels too. This argument concerns the square-root
construction, not arbitrary phases or quantum gauge vacua.

[Algebras](../data/phase263/algebras.csv) | [Face spectrum](../data/phase263/face.csv)

## D. Same probabilities and entropy, different modular dynamics

Construct two positive states directly, without choosing z. Set
K=diag(u)-t J with t>0 on the same permitted square moves. Use
Metropolis hopping magnitudes or unit hopping. The diagonal is
constant within seven classes defined by n and counts of neighbors
at each n. Fix its additive constant and solve for t and the other
six entries to match all 69 probabilities and S=1.5. This is a
deliberate freedom in the completion. Class potentials need not be
local in a larger volume. The construction tests sufficiency of
the data, not membership in the one-parameter Hamiltonian family.

| Quantity | Metropolis edges | Uniform edges |
|---|---:|---:|
| Maximum count probability error | 2.8e-16 | 4.5e-16 |
| Entropy, nats | 1.500000 | 1.500000 |
| Smallest eigenvalue of rho | 4.66e-9 | 3.47e-6 |
| Modular width / first gap | 9.884 | 4.301 |
| RMS rate of one link flux / first gap | .78466 | .48560 |
| Mean loop cosine | .30984 | .32588 |
| Relative residual in parent plus electric fit | .144 | .549 |

The rate is sqrt(Tr rho (i[K,F])^2) divided by the first modular
gap. The expectation of the signed derivative vanishes in equilibrium.
Reconstruct K independently by logging each density matrix. For the
fit subtract scalar traces and minimize the Frobenius residual against
H0 and n/2 with unrestricted real coefficients. Neither example
fits exactly. This does not exclude other completions inside the
restricted family. Within that family a known K with a nonzero parent
coefficient would determine z by the ratio of the two fit coefficients.

For the bounded oriented face shift U use (U+U*)/2 and
B=(U-U*)/(2i). The two states have identical link variance .24 but
different loop response. U is truncated at the link bounds. In fact
the magnitude of the expected commutator with an oriented boundary
flux equals the mean loop cosine here. A unit canonical commutator
cannot simply be imported from the continuum.

There is a second issue for the pair phase. In a direct sum of
charge sectors, rho=direct_sum w_q rho_q gives K_q=-ln rho_q-ln w_q.
The scalar disappears on every sector-preserving observable. It
affects cross-sector matrix elements only if an enlarged algebra
and an operational reference supply them. In a two-block control
varying pair weight .2 to .8 leaves both internal gaps fixed while
a cross-block gap moves from 1.2321 to -1.5404. A single charge
sector cannot fix a relative sector energy from internal flow alone.
This freedom alone does not establish an arbitrary long-range law
for a specified local Hamiltonian.

[States](../data/phase263/completions.csv) | [Fitted diagonals](../data/phase263/diagonal.csv)
| [Loop probes](../data/phase263/loop.csv) | [Sector control](../data/phase263/sectors.csv)

## E. Can causal consistency, area and stability close the system?

### Causal control and area

A finite matrix commutator under modular time is analytic. Vanishing
on an open time interval forces it to vanish identically. Thus a
strict delay followed by transmission cannot be obtained on that
finite algebra alone. This is distinct from an approximate lattice
cone or a continuum limit. See [Phase 249](phase249-results.md).

In the continuum control use transverse canonical A,D and B=curl A,
with energy density (g D^2 + gamma B^2)/2. Hamilton's equations
give A_dot=gD and D_dot=-gamma curl B in the source-free transverse
sector. Thus c^2=g gamma. The retarded wave operator has the same
characteristics for g=Z, gamma=1/Z at every positive Z. The response
normalization changes. This is a causal continuum control, not a
claim that a few Fourier modes by themselves transmit causally.

Select four independent oscillator modes at k=.5,1,1.5,2 in these
units. The levels have spacing k for every Z. Their Gibbs entropy is
the sum of x/(exp(x)-1)-ln(1-exp(-x)), x=k/T. The same T=.4392476364
gives the Phase 262 target of 1.5 nats at all five tested Z values
.25,.5,1,2,4. The modular frequencies k/T are identical too.
This illustrates isospectral freedom at fixed clock and entropy.
The separate flux variances change. No equivalence to the cube
probabilities, horizon entropy, or an interacting core Gibbs state
is assumed. The finite list is a diagnostic of the mode spectrum.

### Resonance stability using the actual earlier winding calculation

Rerun the [Phase 161 equations](phase161-equations.md) on both grids.
That model supplied a canonical Maxwell charge e coupled to the
conserved unit degree and a gradient stiffness f. In the convention
of the control e^2=Z for unit winding and c=1. The dimensionless
profile solves the same boundary problem for every e>0 and f>0.
The energy under a dilation is proportional to I2 s + IC/s.
On the fine grid I2 and IC both equal 2.351886156. The virial
mismatch is 5.5e-12 and the lowest transformed radial Hessian
eigenvalue is 1.45907. These are radial static stability tests.
They do not prove nonlinear or quantum stability.

The profile sets the dimensionless constants I=4.703772311 and
x50=.365275495. Rest energy and half-charge radius in natural units are

    M=e f I/2,       R50=e x50/(4 pi f).
    M R50 = (I x50/2) alpha_model = .859086380 alpha_model.

At fixed f, changing e rescales both dimensional outputs. Even if
a geometric condition fixes R50, taking f=e x50/(4 pi R50) preserves
the radius for all e. If f and R50 were both independently determined,
this freedom would be removed. The RMS radius gives another coefficient,
.989566862. The radius definition matters. This is not a derivation
of a particle mass or of an absolute core size.

These tests show why the supplied conditions fail to select a ratio
in the tested constructions. They are not a theorem about every
possible joint quantum theory of geometry and charged matter.

[Core scalings](../data/phase263/cores.csv) | [Radial solutions](../data/phase263/radial/radial.csv)
| [Hessian](../data/phase263/radial/stability.csv)

## F. Which measurement would determine the ratio?

For the stated quadratic control, the connected static energy of
point sources is g q1 q2/(4 pi r) in rationalized units. Multiply
its magnitude by r/c with hbar=1. For equal unit magnitudes,

    alpha_model = g/(4 pi c) = sqrt(g/gamma)/(4 pi).

The phase is unchanged by a common rescaling of the generator.
It scales as q^2 if the source unit changes. Put Z=sqrt(g/gamma).
For one transverse canonical mode in a Gibbs state, with B=kA,
no mixed quadratic term and nu=coth(k c/(2T))/2,

    S_D = k nu/Z,     S_B = k nu Z,
    alpha_model = sqrt(S_B/S_D)/(4 pi).

The two variances must have the same momentum, polarization and
normalization. The static and transverse electric coefficients must
also coincide. No use of an experimentally measured constant is
needed for this identity. In a centered Gaussian with covariance
V of A,D and no mixing, nu=sqrt(det V). The positive modular gap
is kappa=2 atanh(1/(2 nu)) and its quadratic matrix is kappa nu V^-1.
This follows by rescaling to an isotropic oscillator of variance nu.
The code reconstructs each of 20 supplied quadratic generators from
V and checks stationarity and period. The resulting phases are
recoveries of synthetic inputs.

The equal-time flux data do supply a falsification test. On Phase 257
L=24, a=2, S_D(4)/S_D(1)=1.00304 +/- .00521 over 16 chains.
A pure Maxwell vacuum in these same units predicts k4/k1=3.831.
Inverting each mode as a vacuum gives incompatible Z values
.2196, .4366, .6429, .8390. Thus the original count ensemble
cannot simply be declared that vacuum. At nonzero temperature,
fixing S_D(1) allows different modular gaps. Gaps .035 and .060
predict ratios 1.00140 and 1.00410 while implying different Z.
This ratio check alone does not fit the full state. The data are
undeformed statistical samples, not Gibbs measurements of the
deformed model. No physical alpha follows.

[Covariance inversion](../data/phase263/modes.csv) | [Vacuum test](../data/phase263/vacuum.csv)
| [One-mode ambiguity](../data/phase263/one_mode.csv)

## Next discriminating calculation

Measure the oriented plaquette sine, its commutator with transverse
flux, and both covariances in the same state and in several volumes.
Test the canonical normalization and momentum dependence before
equating a bounded loop with B. Compare any inferred ratio against
the independently normalized static pair energy and a common speed.
A state-selection principle is still required if this procedure
returns a different ratio for every supplied deformation.

## Reproduction

Run from the root with NumPy and SciPy. The second script imports the
Phase 161 solver and writes a new copy of its outputs under Phase 263.
The previous phase outputs remain unchanged.

    python -B scripts/phase263bcd.py
    python -B scripts/phase263ef.py
