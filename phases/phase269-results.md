# Phase 269 | Dynamical matter and electromagnetic propagation

**Mobile endpoints lift the low-momentum electric energy at finite
density. The measured momentum dependence remains close to quadratic.**
One freely moving pair has a contribution bounded by inverse volume.
The same vacuum admits different current responses. There is no
selected electromagnetic coupling or common light cone in these tests.

[Plan](phase269-plan.md) | [Supplement](phase269-supplement.md) |
[Phase 268 bound](phase268-bound.md) | [Numerical data](../data/phase269/)

![Electric effective energies and current activity](../data/phase269/matter.png)

Left shows primary first harmonics, curves fitted to both harmonics
with k below 1.01, and separate zero-momentum measurements (open
squares). Right shows the matter part of the unnormalised first
electric moment estimated by counting moves. All energies and times
use the parent normalization. The model supplies no physical clock.

## A. Dynamic endpoints

On each oriented link take F in {-1,0,1}. With outgoing incidence D,
allow signed site matter q in {-1,0,1} and impose $DF=q+s$ for a fixed
external source s. Periodic simulations use s=0. Define $n=\sum F^2$
and $N=\sum q^2$. The coherent ground amplitudes are proportional
to the square root of $2^{-n}y^N$. The site weight y and link
proposal rate r are independent inputs.

| Arm | y | r per sign | Rule |
|---|---:|---:|---|
|0|0|0|Closed loops, zero winding|
|1|1/8|1|Mobile, pairs allowed|
|2|1/2|1|Mobile, pairs allowed|
|3|1/2|1/4|Same state, slower matter|
|4|Fixed N=2|1|One pair, hopping only|

These are hard-core signed endpoints. After solving Gauss's law each
configuration is specified by F. There is no independent spin,
fermion statistics, chiral matter or derivation of the weights from
a four-manifold. The model tests the minimal local change to Phase 268.

## B. Local dynamics and the flux bound

Retain the unit-rate oriented plaquette proposals. For a link x to z,
add a signed increment h to F, h to q at x and -h to q at z.
Reject overflow. This permits motion, creation and annihilation
with changes in N of 0, +2 and -2. For every allowed move accept
with $\min(1,2^{-\Delta n}y^{\Delta N})$. The fixed pair excludes
number changes. Total charge is conserved exactly. The matter move
changes the spatial sum of one electric component by h, breaking
the termwise flux conservation required in Phase 268.

At positive y and r with s=0 the allowed graph is connected. Orient
occupied edges along their flux. From a positive divergence there is
a directed path to a negative divergence, since the reachable set
has no outgoing edge and cannot have positive total divergence.
Take a shortest such path over all endpoints. Its internal vertices
are neutral. Erase edges in order, transporting and then annihilating
the pair. Repeat until only directed cycles remain. Erase each
simple cycle by creating, moving and annihilating a pair. This
reaches zero, and every step can be reversed. It also removes
winding. This argument makes no mixing-time guarantee.

For row generator M, diagonal amplitude matrix V and ground vector
v, $H=-VMV^{-1}$ is positive semidefinite by detailed balance.
Write $H=H_m+H_p$ for link and square terms. Since $H_p$ conserves
divergence, $H(qv)=D[H_m(Fv)]$ in component notation. This is
continuity on the ground state, up to current sign and the factor i
in real time. Each edge of the enumerated graph also satisfies
$\Delta q=D\Delta F$ individually.

### Why dilution matters

For a transverse Fourier component normalized by the square root
of volume, each accepted matter move on that polarization has
squared increment 1/V. Averaging the three polarizations gives

$$
\langle F_k v,H_m F_k v\rangle =
\frac{\langle \text{accepted matter moves per unit time}\rangle}{6V}.
$$

The factor 6 combines the reversible Dirichlet half and three axes.
For one pair at most twelve directed hops are possible at unit rate,
so this term is at most $2/V$. For the closed-square part the
Phase 266 bound $k^2/2$ still applies. At first momentum on a cubic
torus the combined bound is $O(L^{-2})+O(L^{-3})$. If the static
electric power stays nonzero, a single pair cannot give a finite
fraction of the electric power to a linear branch. At finite charge
density the matter term can remain nonzero. This removes the old
obstruction without requiring a photon.

## C. Collective vacuum and static response

On the 24 cubed torus the primary sample gives the following.
Rates are accepted events per site per parent time.

| Arm | Occupied link fraction | Charged site fraction | Creation | Hopping | Annihilation |
|---|---:|---:|---:|---:|---:|
|0|.39702|0|0|0|0|
|1|.40529|.17160|.04496|.49619|.04495|
|2|.41740|.45573|.31137|.86438|.31137|
|3|.41744|.45570|.07780|.21602|.07780|

The open cube has 69 closed neutral configurations and 37,591 with
mobile matter at zero external charge. The latter graph has 278,064
undirected edges. Every enumerated external sector is connected.
Maximum detailed balance residual is below 1.5e-17, ground residual
below 2e-15 and continuity residual below 2e-16 (sectors.csv).

Add a static positive and negative source at cube graph distances
1,2,3. At distance 3 the opposite induced charge at the positive
source is -.0756 for y=1/8 and -.2737 for y=1/2. Relative log-count
costs at distance 3 fall from .68320 in the closed model to .62272
and .46852 nats. This is local screening of the source. It gives
no bulk screening length. Every external sector still has exactly
zero ground energy because its own square-root state is annihilated.
An information cost cannot be read as an energetic potential here.

## D. Spectrum and validation

The whole single-square spectrum is in square.csv, including states
invisible to the four probes. There are 3, 35 and 24 states for the
closed, pair-creating and fixed-pair cases respectively. Independent
transition-matrix and spectral correlators agree to 1e-12.

For the full open cube basis solve the lowest 12 eigenvalues, grouped
by numerical equality (cubelevels.csv). The last group may be partial.
Also propagate vectors with the full sparse exponential in imaginary
and real time to time 2 (cube.csv), checking real-time inner products.
The first excitation in arm 1 at .550748 couples to charged-site
occupation. Uniform electric flux first appears at 1.222912.
Arms 2 and 3 have identical vacuum amplitudes, yet the first triplet
moves from 1.299629 to .326706. Finite open-cube eigenvalues do not
measure bulk rest masses.

Periodic paths use the Phase 266 exact imaginary-time correspondence,
Poisson proposals including rejections and a quarter-unit sampling
interval. For each size and arm start 16 independent chains, warm up
with 384 times the total proposal rate in attempts, and use two halves
of 2048,2048,1536,1024,640 frames for L=6,8,12,16,24. Average all
within-half origins and three cyclic axes. Runs 0 and 1 are independent
primary and repeat samples. Run 2 repeats all arms and includes the
fixed pair. Run 3 repeats just that pair, initially a unit string.
Discard its uniform mode because winding can mix slowly. Check
bounds, occupation and divergence and verify the Fourier Gauss relation
on every retained frame. Independent whole-chain jackknife errors
exclude common trapping and finite-window bias.

| Block | Indices | Observables |
|---|---|---|
|0|0,1,2,3|Transverse electric flux, aligned loop sine, matter part of HD, square drift divided by k in the HD identity |
|1|4,5|Longitudinal flux and its matter drift |
|2|6|Longitudinal loop sine |
|3|7,8|Charged-site and link occupation densities |
|Separate|9|Signed charge, with power exactly k squared times longitudinal flux power |

HD denotes H acting on the flux observable times v. Strip the common
imaginary phase in current comparisons. With the aligned Phase 268
orientation its local estimator is probe 2 plus k times probe 3.
At zero momentum only flux and matter drift enter the variational
analysis. Probe 3 there is a face drift with zero curl multiplier.
Only present probes enter each block. Solve the generalised
correlation eigenproblem against time zero, order descending at
each time, and retain all ranks in levels.csv. Diagonal log slopes
and correlation matrices are in diagonal.csv and correlations.csv.
NaN denotes absent or unresolved quantities. Positive log endpoints
must exceed three chain errors and survive every leave-out. This is
a probe-resolved periodic calculation, not full many-body diagonalization.

At L=24,m=1 the leading transverse variational energies over 0 to 1
are .0249, .1777, .4438 and .1251 in arms 0 to 3. Longitudinal
flux becomes dynamical with matter, giving .1971, .4538 and .1150
in arms 1 to 3. The longitudinal loop remains fast or unresolved.
The two longitudinal probes have different meanings.

## E. Is the apparent propagation linear?

Measure $E_{01}=\ln[C_D(0)/C_D(1)]$ using transverse electric flux.
Fit the nonzero momenta of the first two harmonics below 1.01,
$k=2\sin(\pi m/L)$, with equal weights. Hold back the uniform sample
as a separate observable. It shares paths with the fitted points.
The table in fits.csv also uses a .8 cut and intervals 0 to 2 and 0 to 4.
Use a joint deleted index across independent sizes, keeping paired
harmonics together.

| Arm | Offset g | D in g + D k² | Direct uniform E01 at L=24 | RMS linear | RMS g + D k² |
|---|---:|---:|---:|---:|---:|
|0|-.0010 +/- .0011|.3532 +/- .0025|Fixed zero flux|.05157|.00235|
|1|.1592 +/- .0029|.3500 +/- .0054|.1615 +/- .0039|.02211|.00344|
|2|.4232 +/- .0021|.3510 +/- .0028|.4345 +/- .0082|.10921|.00263|
|3|.1051 +/- .0024|.3491 +/- .0049|.1080 +/- .0039|.01944|.00407|

The repeat offsets are .00024, .16322, .42242 and .10373.
The independent three-parameter fit $E^2=G^2+B k^2+A k^4$ yields
G=.164, .421 and .091 for arms 1 to 3. A positive B can occur
simply by squaring the offset curve, which gives B=2gD. Reporting
sqrt(B) as the speed would therefore be misleading. The primary
0 to 4 offsets remain .158, .431 and .106. These are finite-time
scales. A weaker low-energy branch outside resolution remains possible.

With y=1/8 the apparent two-harmonic exponent moves from 1.56 at
L=6 through 1.071 +/- .022 at L=12 to .545 +/- .042 at L=24.
A local exponent near one is expected near $Dk^2=g$ even with a
nonzero intercept. For one pair, L=24 gives 1.978 +/- .105 and
1.899 +/- .091. The activity moment falls from .005330 at L=6
to .000084 at 24. See powers.csv, uniform.csv and moments.csv.
An activity moment divided by the equal-time variance is a spectral
mean, not an exact log slope.

### Replication

All initial half-chain discrepancies above three errors fell below
.88 in run 2. Initial current-activity discrepancies above three
fell below 1.44. The new sample had a 4.80-error longitudinal-loop
split on the closed L=16 second harmonic and a 3.47-error electric
discrepancy against the matched L=8 first harmonic. A targeted
48-chain follow-up gave a 1.04-error split and electric energies
.20490 +/- .00116 versus .20618 +/- .00189. Other isolated three-error
splits are visible in splits.csv. Comparisons are numerous and
correlated. See matched.csv, check.csv and followup.csv.

## F. Does the vacuum fix an electromagnetic coupling?

No. In arms 2 and 3 the link part of H scales by exactly four while
the plaquette part and the entire vacuum remain fixed. This is a
relative kinetic parameter, not a rescaling of the clock. The
first-moment matter term changes from .24785 to .06194 at L=24,
and the fitted offset changes by approximately four. Gauss's law
fixes one unit of endpoint transfer but leaves this rate free.
No independently calibrated Coulomb energy, universal light cone
or fine-structure constant follows. No experimental value was used.

A useful next test would replace the reversible endpoint dynamics
with an independently motivated coherent matter Hamiltonian. Require
a ground-state electric structure factor, a transverse dispersion
and a static source potential measured in that same vacuum. Separate
virtual charge fluctuations from a finite density of inexpensive
mobile endpoints. A change of global clock alone preserves the
observed momentum dependence.

## Reproduction

From the repository root with a JDK, Python, NumPy, SciPy and Matplotlib.
Run the four samples and targeted check before the analyses.

~~~powershell
$env:OPENBLAS_NUM_THREADS=1
javac -d $env:TEMP scripts/Phase260.java scripts/Phase269.java
java -cp $env:TEMP Phase269
java -cp $env:TEMP Phase269 repeat
java -cp $env:TEMP Phase269 extra
java -cp $env:TEMP Phase269 pair
java -cp $env:TEMP Phase269 check
python -B scripts/phase269square.py
python -B scripts/phase269cube.py
python -B scripts/phase269.py
python -B scripts/phase269compare.py
~~~
