# Phase 244 | Can one clock determine the electromagnetic coupling?

**A common time unit cancels, but the relative interaction strength
remains free.** The strong proposal that a projected charge profile
itself evolves as a canonical pair of line waves fails an equal-time
test. The weaker proposal that the wave and interaction share one
Hamiltonian allows a family of answers. We obtain a way to distinguish
them using a winding centroid acceleration.

## 1. A necessary response test

Phase 210 excludes identical translations of opposite projections.
Give the proposal both propagation directions. On one line take a
canonical field h and momentum pi with Hamiltonian
integral (pi^2 + h'^2)/2. At rest its gradient energy is precisely
the Phase 209 line functional for p=h'. For O_g=integral g p,
integration by parts gives O_g=-integral g' h and hence

    {O_g, dO_g/dt} = integral (g')^2 ds.

This bracket measures the linear response of the rate to a sudden
impulse coupled to O_g, up to the impulse sign. A fixed normalization
of field or clock changes the answer by one common factor. This is
a favorable canonical completion, not a reconstruction of modular flow.

Now use the physical winding density rho and the same projection,
O_g=integral g(n dot x) rho(x) d^3x. Phase 211 gives
delta rho = -partial_i (B_i dot delta U) and J_i=B_i dot U_dot.
With sigma stiffness f^2, canonical momentum f^2 U_dot and
G_ij=partial_i U dot partial_j U, the response is

    {O_g, dO_g/dt} = integral (g')^2 n_i n_j C_ij d^3x,
    C_ij = B_i dot B_j / f^2 = adj(G)_ij / [f^2 (2 pi^2)^2].

Adding any coordinate-only potential, including the Phase 209 energy,
cannot change this equal-time identity. At the constant map the sigma
response vanishes, unlike the line result. In a core both can be tested
without relying on this degenerate vacuum case.

Take g=s up to |s|=a, then linear to zero at |s|=2a and zero outside.
The corners are harmless in the squared derivative norm and can be
smoothed outside the core. For a >= R all winding fits inside the
linear part. The line response is 4a. The sigma response is unchanged
as a grows. The two theories respond differently even to probes which
agree throughout the core.

Averaging directions replaces n_i n_j with delta_ij/3. This identifies
the Phase 243 squared-area invariant exactly in an observable:

    mean response = integral [(tr G)^2-tr(G^2)]/2 d^3x
                    / [3 f^2 (2 pi^2)^2].

It enters a susceptibility without introducing a quartic energy term.
The integrated area scales as 1/R. For a=R the ratio to the line
response therefore scales as 1/(f R)^2.

| R | Round sigma response | Line | Round ratio | Sheared ratio |
|---:|---:|---:|---:|---:|
| 0.5 | 0.474381 | 2 | 0.237191 | 0.434604 |
| 1 | 0.237191 | 4 | 0.059298 | 0.108651 |
| 2 | 0.118595 | 8 | 0.014824 | 0.027163 |
| 4 | 0.059298 | 16 | 0.003706 | 0.006791 |

Use f=1 in model units. Both signs give the same response. The
Phase 211 volume-preserving shear rotates (U1,U2) by 2 U3. At R=1
the density L1 difference is below 8e-9 at 256 nodes. The directional
average rises by 83.2% while the z response stays fixed. Doubling a
halves every ratio. Thus no universal rescaling identifies these
canonical dynamics. This test assumes an independent canonical line
pair. Correlated projections subject to constraints need their own
bracket and are not ruled out.

## 2. A single Hamiltonian still leaves a parameter

In units hbar=c=1, absorb the record charge squared into w and take

    H_w = H_sigma + w P[rho],   w>0,
    P = (1/4) integral rho(x) rho(y)/|x-y| d^3x d^3y.

The wave speed remains one for every w because rho starts at cubic
order in perturbations of the constant map. The same canonical time
and winding continuity hold for each H_w. The static interaction is
w W1 W2/(2d), hence alpha_model = w/2. This is an instantaneous
Hamiltonian test, not a relativistic completion or a derivation of P.

A second control uses a finite wave ladder of spacing 1/d and opposite
unit charges at separation d or 2d. The self energies cancel. Moving
from d to 2d costs w/(4d). For the single faithful Gibbs state of this
Hamiltonian, K=-log sigma=beta H+log Z. Direct matrix commutators with
the separation shift and wave raising operator give

    separation modular rate / wave modular rate = w/4.

The ratio was 1/8, 1/4 and 1/2 for illustrative w=1/2,1,2 at all three
distances and both beta values. A common time conversion cancels. The
states differ with w. This does not claim that a specified full state
on a fixed algebra has several modular generators. Nor is the Gibbs
control the project's half-line vacuum dilation. The test shows why
requiring one generator without deriving its state is insufficient.

## 3. A physical discriminator

Place two disjoint round unit cores at rest on the z axis, distance d
apart. The right core is positive and the left has sign s. Define the
right winding centroid by integrating z rho divided by its winding with
a cutoff in the empty gap. Subtract the initial acceleration of the
isolated right core. Local sigma and self forces cancel. The other
core contributes Phi(x)=s/(2|x-x_left|) to delta P/delta rho.

By the variation above, the change in field acceleration is
-w B_j partial_j Phi / f^2. Continuity then gives

    delta acceleration = -w integral C_zj partial_j Phi d^3x
                       = s w chi / (2 d^2),
    chi = integral C_zz d^3x.

For a round core C is a radial combination of the identity and the
radial projector. The angular average of the external harmonic gradient
equals its center value. In the radial-projector term only the dipole
of Phi survives the integral of cos(theta) partial_r Phi, giving one
third of the center gradient. This proves the second equality. The
code also integrates both angular terms directly at 48 nodes for
d=2,4,8 with 128 and 256 radial nodes and both signs. The numerical
source magnitude cancels the equal magnitude in the centroid denominator.

Thus an independent law for this acceleration in the same wave clock
would give alpha_model = s d^2 delta acceleration / chi. For the unit
round test core chi=0.23719053, independently matching the bracket.
All 36 controls recovered their assigned w/2. This is an inversion
check, not a prediction. These are initial data and winding centroids,
not equilibrated electrons or center-of-mass trajectories.

## Decision

Test whether the existing modular flow of the joint records can
generate the signed second time derivative of a localized centroid
without using P as its Hamiltonian. Require the wave-time calibration
and the 1/d^2 dependence, and compare the extracted coefficient across
sizes and signs. If a state or interaction weight is put in by hand,
the same freedom persists. No measured alpha was used.

Run python -B scripts/phase244.py then python -B scripts/phase244_acceleration.py
with NumPy and SciPy. The CSVs in data/phase244 store the controls.
Project inputs are Phases 149, 161, 207, 209-211, 214, 217 and 243.
