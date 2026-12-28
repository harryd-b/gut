# Revised Phase 268 | Can another field supply a linear branch?

**A second degree of freedom can carry a linear excitation and give
the loop probe a measurable signal.** In an explicit extension its
weight falls as the cube of momentum and the electric probe sees
zero. The original flux system still has a quadratic slow vector
mode. Neither a shared light cone nor an electromagnetic mixing
angle is selected.

[Registered tests](phase268-plan.md) | [Replication](phase268-supplement.md) |
[Transfer test](phase268-transfer-plan.md) | [Locality bound](phase268-bound.md) |
[Data](../data/phase268/)

![Flux spectrum, optional label dynamics and projected weight](../data/phase268/fields.png)

Left uses the 48-chain sample, with both guides anchored at L=6.
Centre and right are constructed one-dimensional comparisons. The
right uses a fixed phase angle of pi/4. Parent energy and lattice
spacing are set to one. No experimental coupling entered.

## A. Independent fields and the geometry

Use a field in the QFT sense as the target. An additional observable
or a peak is insufficient. We seek independently excitable data,
transformation and charge laws, and evolution in a common vacuum.
The implementations in the repository supply the following pieces.

| Construction | Content and missing link |
|---|---|
| [Core](../core/CORE-geometry-first-FINAL.md), [120](phase120-EXOTIC-boundary-states.md) | The proposed spatial geometry, exotic fillings and modular time do not specify a simultaneous evolution matrix on the lattice records. A filling label alone has no local wave equation. |
| [113](phase113-NONAB-kill-checks.md), [119](phase119-SU22-channel-spectrum.md) | Nonabelian channel checks assume current data. They supply no independent triplet of propagating link fields in this parent. |
| [157](phase157-harmonics.md), [162](phase162-results.md), [163](phase163-results.md) | Angular transport mixes grades. A product can have its own correlation function. The genus-two ring does not admit the required connected weak doublet action preserving its relation. A clock mapping to physical translations is missing. |
| [157 metric test](phase157-results.md) | Tensor and scalar waves exist with an additional metric action and time. No operator identifies their vacuum with the count vacuum. |
| [263](phase263-results.md) through [267](phase267-results.md) | A common numerical ground state and Hamiltonian are available for bounded link flux. Clocks based on count or probe speed are not independent propagating variables. |

On a connected periodic grid with V sites the real linear divergence
constraint has rank V-1 on 3V links. The kernel has dimension 2V+1.
Fixing the three section fluxes leaves 2V-2. At nonzero momentum
this is two transverse components. The bounded integer support is a
finite subset, so this dimension count is not a count of particles.
Winding and external source locations are conserved by local squares.

The a=2 record multiplicities are 2,4,2 for flux -1,0,1. A bit can
be factored from each, leaving 1,2,1. The count parent keeps only one
amplitude per flux configuration. Promoting this multiplicity to a
physical bit is an additional model choice. The bookkeeping alone
gives no kinetic law, spatial orientation, statistics or coupling.

## B. Rotation, parity and internal labels

Enumerate the complete 69-state neutral open cube. Map vertices by
the 24 proper signed coordinate permutations and reverse each flux
whose edge orientation flips. Check H invariance for every map.
Project with the cubic characters and separately with spatial
inversion P and flux reversal C. Check idempotence, completeness,
commutation and multiplet dimension for u=0,.025,.25 in
$H_0+u n/2$. Every quarter-turn to the fourth power is identity.

| Cubic representation | Code | Copies | States |
|---|---:|---:|---:|
| A1 | 0 | 10 | 10 |
| A2 | 1 | 2 | 2 |
| E | 2 | 9 | 18 |
| T1 | 3 | 7 | 21 |
| T2 | 4 | 6 | 18 |

At u=0 the first four levels above the invariant vacuum have
energies 0.985110 (A1, P+, C+), 1.234988 (T1, P+, C-), 1.443273
(A1, P-, C-) and 1.605785 (E, P+, C+). These are finite cube
representations. In particular E is a spatial doublet and T1 a
spatial triplet. They have no derived weak isospin. The implemented
rotations are single-valued. No spinor, chiral matter multiplet,
fermionic exchange law or colour connection was identified. The
cube does not exclude other topological sectors of a larger theory.
See irreps.csv. The finite cube gap is not a bulk rest mass.

## C. Interactions and independent labels

Flux reversal is exact in the neutral parent. An even scalar and
an odd vector have zero linear cross-response, while a scalar with
two odd insertions is allowed. At equal time on the open cube take
D on link 4, N equal to centred occupation. The mixed expectation
of D and N vanishes, while $\langle D^2 N\rangle=0.5888$.
The latter is an allowed correlation, not an independently measured
interaction vertex. Spectral evolution agrees with direct real-time
matrix exponentiation to 1e-11 through time 8. The D,N cross term
stays below 1e-11 (realtime.csv).

As a separate controlled extension, supply three binary signs b
transforming as an axial vector under the cubic group. Define the
loop moment $M=\sum_{ij}F_{ij}(r_i\times r_j)/8$ with coordinates
+/-1 and count each edge once. Choose a conditional law
$P(b|F)\propto\exp(\eta M\cdot b)$ normalized at each F.
This preserves every diagonal flux probability. Build a reversible
parent on 552 states with single-bit flips and square proposals.
The orientation and conditional law are imposed. At flip proposal
rate .25 we obtain the following spectral fractions for one component.

| eta | First energy seen by M or b | Fraction of M power there |
|---:|---:|---:|
|0|0.5000|0|
|0.25|0.4596|0.0429|
|0.50|0.4186|0.1336|
|1|0.3618|0.2992|

At eta=.5 changing the flip rate to one moves the first energy to
1.0669. The equal-time M variance stays 0.286667 throughout. See
labels.csv. Visible statistics permit substantially different dynamics.

## D. Collective spectrum in the actual count vacuum

Use the stationary path identity of [266](phase266-results.md)
on zero-winding a=2 cubes. For each momentum axis a use cyclic
transverse axes p,q. Site fields U and W average incoming and outgoing
flux and squared flux respectively, with N the trace of W. Use the
Phase 264 local sine and cosine estimators. Centre face Fourier phases
in the axial direction. Rotate the transverse sine by -i after stripping
the common imaginary estimator factor, aligning its derivative with D.
Use both momentum signs and three cyclic frames. The table gives
the symmetry blocks of the real, endpoint-symmetrised matrices.

| Block | Indices | Probes |
|---|---|---|
|0|0,1,2|Transverse U_p, aligned ap loop sine, U_p N |
|1|3|Longitudinal loop sine on pq |
|2|4,5,6|N, sum of three loop cosines, 2W_a-W_p-W_q |
|3|7|Transverse difference W_p-W_q |
|4|8|Shear U_p U_q |

The first two blocks are odd under flux reversal. Axial rotations
and reflections distinguish the transverse vector and axial sine.
The last three are even. Interchanging p,q or reflecting one transverse
axis separates the difference and shear from invariant scalars.
The longitudinal anisotropy can mix with scalars at fixed momentum.
These are lattice symmetry channels. Calling the last two tensor-like
does not identify a gravitational wave.

Measure all 45 upper-triangle entries at eight times and two harmonics.
Use 16 primary, 16 independent repeat and 48 additional chains per
size, 512 warmup sweeps and two halves of 4096,4096,2048,1536,1024
frames at spacing .25. Rejections count. Check divergence, winding
and bounds. Delete entire chains for errors. Runs 0,1,2 are retained
separately. Check positive definiteness at zero. In each block solve
$C(t)v=\lambda C(0)v$, order by decreasing eigenvalue at each time
and report $-\log\lambda/t$ plus successive log slopes. Censor
unresolved log endpoints below three errors or nonpositive leave-outs.
Eigenvalue rank can switch. Use independent half-samples for training
and evaluation of the principal direction at time 1 (validation.csv).

| L | Vector E at t=1 | Longitudinal | Even scalar block | Difference | Shear | Vector exponent |
|---:|---:|---:|---:|---:|---:|---:|
|6|.35034|3.781|1.750|2.721|2.407|1.993 +/- .008|
|8|.20510|3.758|1.630|2.578|2.230|2.004 +/- .010|
|12|.09439|3.798|1.552|2.508|2.135|1.989 +/- .017|
|16|.05270|3.801|1.526|2.472|2.110|2.024 +/- .021|
|24|.02325|3.776|1.497|2.480|2.066|2.066 +/- .042|

Table uses run 2, first momentum and leading direction in each block.
The exponent uses both harmonics and $k=2\sin(\pi m/L)$. At L=24
the primary and repeat vector exponents were 2.081 +/- .060 and
2.003 +/- .049. Run 2 gives 2.022 +/- .068 at time 16. At matched
momentum L=12,m=1 and L=24,m=2 energies are .09439 +/- .00087
and .09561 +/- .00136. The leading vector at L=24 retains .977 of
its power at time 1 in both training and validation halves.

At L=24 the scalar block's successive slopes fall to 1.00, .55 and
.35 over 1-2, 2-4 and 4-8. No stable gap or linear particle can
be assigned. The longitudinal branch is unresolved by time 2 there.
A two-mode control forms $Q_\pm=D_p(k_1)^2\pm D_q(k_1)^2$ at the
second harmonic, using complex amplitudes. At L=24,t=1 the normalized
plus correlation is .95404 +/- .00090. Squaring the normalized
first electric correlation predicts .95457, paired difference
-.00053 +/- .00106. At time 8 the difference is -.00424 +/- .00697.
The equal-time-normalized cross signal with local density at time 1
is only .00449 +/- .00242. The constructed composite illustrates
a slow even signal. It does not explain the entire local scalar spectrum.

Two primary L=24,m=2 variances differed from Phase 266 by 4.50 and
4.07 combined errors. The fresh 48-chain comparison gives .63 and .22.
All six initial split comparisons above four errors fall below 1.06
in the added sample. Thousands of comparisons are correlated.
Statistical errors omit trapping and finite-window bias. Phase 266
has no third run at 8 and 16, so checks.csv uses its primary there.
See chains.csv, repeat.csv, extra.csv, correlations.csv, diagonal.csv,
energies.csv, powers.csv, overlap.csv and composite.csv. Extra columns
are defined only at m=2.

## E. Can another mode propagate linearly?

On a separate line of even length L take one bit per link and impose
half filling. For neighbouring unequal bits use off-diagonal amplitude
-1 to exchange them. With a diagonal equal to the number of unlike
bonds the uniform state is annihilated. Acting on the first density
Fourier wave gives the discrete Laplacian energy $k^2$.

Remove that diagonal and the same off-diagonal moves have a different
ground state. In ordered occupied positions the determinant of plane
waves with momenta $2\pi(j-(N-1)/2)/L$, $j=0,\ldots,N-1$, $N=L/2$,
is the ground vector. A move onto an occupied site gives a repeated
row and zero. Moving a row through the periodic cut supplies
$(-1)^{N-1}$, cancelled by the twist of the momenta. Hence the energies
add as $-2\cos q$ and filling the lowest levels minimizes the sum.
The normalized first density harmonic of signs +/-1 moves the highest
occupied momentum up one step. All other promotions are blocked.
Its energy is $4\sin(\pi/L)=2k$ and its power is $4/L$.
Direct diagonalization verifies both rules for L=4,6,8,10,12,14
and the determinant overlaps (rings.csv). Multiplying all exchanges
by a common scale in the exchange-only model gives speeds 1,2,4
for scales .5,1,2. Equal flux marginals permit all three.

This is a one-dimensional supplied sector with a changed label vacuum.
It leaves the observed flux law intact but does not preserve a uniform
microscopic distribution over all eight records. Its linear excitation
does not imply a common three-dimensional causal cone.

### Does the loop see it?

Dress the product Hamiltonian and its eigenstates by the diagonal
unitary $W=\exp(i\theta\sum_x F_p(x)Z_x)$ for a row of parallel
links, keeping the probes fixed. Z is the binary sign. Every diagonal
probability is preserved. On a ribbon joining x and x+1 the loop
changes the phase by $\theta(Z_x-Z_{x+1})$. Projecting its sine
onto the flux ground state gives, up to orientation,

$$
-\langle C\rangle\sin\theta\cos\theta (Z_x-Z_{x+1}).
$$

On a uniform periodic row the first-mode weight divided by the squared
mean loop cosine is therefore
$\sin^2\theta\cos^2\theta\,k^2(4/L)$, of order $k^3$.
At pi/4 it falls from .5000 at L=4 to .01415 at L=14.
Electric flux commutes with W and has zero overlap with this hidden
excitation. On an open four-layer flux prism times a periodic four-bit
ring (289,638 product states), direct ribbon matrix elements at pi/4
are .14958, .14620, .14958. They agree with the local expression to
1e-11. The open test checks local projection, not periodic homogeneity.
See transfer.csv and ribbon.csv. Unitary dressing redistributes
probe weights without changing the product spectrum.

The [locality bound](phase268-bound.md) proves a more general
restriction. If every bounded finite-range term conserves total electric
flux and the static electric power retains a positive plateau, the
fraction of electric weight above any fixed positive speed times
momentum vanishes at long wavelength. This remains true with additional
degrees of freedom. It does not forbid other fields from carrying waves.

## F. Source overlap and electromagnetic mixing

External charges are fixed sectors. A closed loop preserves divergence,
so it has no matrix element between vacuum and a different source
sector. On the open cube the unit pair changes mean edge flux from 0
to .6 and occupation from 2.88 to 3.61333 at zero deformation
(sources.csv). Neither static change supplies a dynamical matter current.

Two separate controls delimit mixing. For a positive frequency-squared
matrix with visible diagonal $D^2k^4$, hidden diagonal $k^2$ and
off-diagonal $rDk^3$, stability requires $|r|\le1$. The upper linear
branch has visible weight at most $D^2 k^2$ by the visible diagonal
spectral sum. The table in stability.csv tests D=.35 and
includes an unstable r=1.1 control. In a separate family rotate
$\mathrm{diag}(c^2k^2,1+k^2)$ through angle theta. Keeping the source
along the first coordinate gives light-mode weight $\cos^2\theta$
at identical frequencies. The angle and speed were supplied
(mixing.csv). No preferred weak mixing angle, independent chiral
currents, charge normalization or fine-structure constant emerges.

**Next discriminating calculation.** Introduce mobile opposite
endpoints that can exchange flux with the links under an exact local
Gauss constraint. Compare the conserved total current, static electric
power and symmetry-resolved response to the closed-loop control.
Check explicitly which hypotheses of the bound change. This would test
a route around the obstruction without assuming a linear photon.

## Reproduction

From the repository root with Java 11+, Python, NumPy, SciPy and
Matplotlib. Reuses the Phase 258 basis, Phase 260/264 sampler and
Phase 266 correlation tables.

~~~powershell
$env:OPENBLAS_NUM_THREADS=1
javac -d $env:TEMP scripts/Phase260.java scripts/Phase264.java scripts/Phase268.java
java -cp $env:TEMP Phase268
java -cp $env:TEMP Phase268 repeat
java -cp $env:TEMP Phase268 extra
python -B scripts/phase268.py
python -B scripts/phase268cube.py
python -B scripts/phase268labels.py
python -B scripts/phase268plot.py
~~~
