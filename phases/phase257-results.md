# Phase 257 | Does the static pair law survive quantization?

[Plan](phase257-plan.md) · [Phase 256](phase256-results.md) ·
[Sampler](../scripts/Phase257.java) · [Analysis](../scripts/phase257abef.py) ·
[Quantum controls](../scripts/phase257cde.py)

**The Phase 256 statistical result survives as a static result only.**
The design with a Coulomb-like log-count cost has an almost flat
nonzero-mode transverse spectrum. A local quantum Hamiltonian that
preserves these probabilities exactly has zero ground energy in every
allowed charge sector. Its flux-weighted mean excitation energy scales
approximately quadratically at small momentum. This does not establish
a photon. A Maxwell Hamiltonian can give both a wave and a static
interaction, but requires a different vacuum and a free parameter.

All calculations use unit lattice spacing and hbar=1. The charge
constraint is imposed. No experimental coupling was used.

## A. Measure the nonzero modes directly

In a periodic L^3 box let D_p(x) be the oriented flux on link p.
For momentum along j average over the six ordered transverse pairs:

    S_m = mean_(p != j) |sum_x D_p(x) exp(2 pi i m x_j/L)|^2 / L^3,
    k_m = 2 sin(pi m/L).

A constant winding flux drops out at nonzero m. The longitudinal
plane totals must be identical on closed configurations, implying
exactly zero longitudinal nonzero modes. This was checked with
integers at every retained sample. The zero-mode column W is the
separate mean squared section flux divided by L, as in Phase 256.

Use the same face multiplicities (a,8-2a,a). The sampling worm chooses
a uniform new tail on closed visits so that small loops can be
updated throughout the box. This refresh preserves the extended
stationary distribution because a closed configuration has the same
weight at every anchor. Each step then uses the Phase 256 reversible
proposal. Rejected steps count. The trace on closed visits samples
the constrained distribution in stationarity. Retain every 512th
closed visit for a=1 and every eighth for a=2. Sampling time has no
physical interpretation.

For each design and size use 16 independent chains, each starting
at zero, warming up for 1/8 of the retained attempt budget. Per chain
48 million or 100 million attempts respectively follow warmup. In
total 9.472 billion production attempts gave 1,820,191 retained
configurations. [Half-chain data](../data/phase257/chains.csv) use
disjoint seed ranges from 256. Errors are standard errors over chain
means. Bootstrap intervals resample chains independently at each L.
They do not cover finite-size bias or unobserved slow mixing.

| L | k1 | S1, a=1 | S1, a=2 | Flux mean energy, a=2 |
|---:|---:|---:|---:|---:|
| 8 | .76537 | .002095 | .59485 +/- .00060 | .21016 |
| 12 | .51764 | .000884 | .59574 +/- .00056 | .09602 |
| 16 | .39018 | .000504 | .59547 +/- .00102 | .05458 |
| 24 | .26105 | .000226 | .59429 +/- .00281 | .02453 |

At L=24 the four a=2 values were .59429, .59280, .59524, .59594.
Its two halves at mode one were .59224 and .59639. The global
value .59689 +/- .00606 is compatible with these nonzero modes.
[All spectra](../data/phase257/spectra.csv) · [Power fits](../data/phase257/powers.csv).

## B. What can be inferred about propagation?

Equal-time probabilities specify no actual dynamics. For the local
parent defined in C, use the normalized spectral first moment of a
transverse Fourier flux O in the ground state psi:

    mean_energy = <O psi, H O psi> / <O psi, O psi>
                = k^2 mean_rate / S_m.

For a reversible local move the numerator is half the equilibrium
mean of rate times squared change of O, summed over moves. Only
plaquettes in the (p,j) plane contribute. A unit flip changes the
normalized mode by magnitude k/sqrt(volume). There are volume
plaquettes and two orientations. The rate includes blocked moves as
zero. Estimate it on twelve randomly chosen squares per sample, both
signs, using a separate random stream. Cubic symmetry relates all
orientations. The thermodynamic ground-state expectation here uses
the formal weighted superposition over all allowed configurations.

| Design | S1 power (95% bootstrap) | Mean energy power (95% bootstrap) |
|---|---:|---:|
| a=1 | 2.064 [2.056, 2.072] | -0.068 [-0.083, -0.052] |
| a=2 | 0.001 [-0.007, 0.009] | 1.997 [1.989, 2.005] |

Omitting L=8 gives (1.992,-.006) and (.004,1.993). The a=2
mean rate is about .214. If these scalings persist, the fraction of
normalized flux spectral weight at energies >= c k for any fixed
c>0 is bounded by mean_energy/(c k), which tends to zero. A linear
photon carrying a fixed fraction of that weight is incompatible
with this limit. No particular dispersion pole was measured.
Degenerate ground states or disconnected sectors can contribute
zero-frequency weight. The first moment alone proves neither a gap
for a=1 nor a propagating quadratic mode for a=2.

## C. A discrete quantum extension

Take one basis vector per bounded link configuration, with internal
multiplicities absorbed into its statistical weight w. This is a
choice of quantum extension, not a derivation of microscopic dynamics.
In each fixed charge sector take amplitudes sqrt(w/Z). For each
unordered pair F,F' differing by a unit oriented elementary plaquette
flip, set r=min(1,w'/w), t=min(1,w/w'). Add this two-state block:

    H_F,F' = [[r, -sqrt(r t)], [-sqrt(r t), t]].

The coefficients depend only on the four links. Each block is
positive, preserves every divergence, and annihilates the stated
amplitudes. Overall rate is set to one. The ground energy is exactly
zero separately for every feasible external source configuration.
No assumption of connectivity or uniqueness is needed for this fact.

[Exact diagonalization](../data/phase257/cube.csv) enumerated all
3^12 link assignments of the open cube skeleton, with no external
links. This differs from the grounded 255 cube and periodic 256 box.
For one positive source and one negative source, a=2:

| Separation | States | log(Z_vac/Z_pair) | E0 | First positive gap |
|---|---:|---:|---:|---:|
| Vacuum | 69 | 0 | 0 | .98511 |
| 1 | 54 | .47000 | 0 | 1.05500 |
| sqrt(2) | 50 | .61003 | 0 | 1.16823 |
| sqrt(3) | 48 | .68320 | 0 | 1.34297 |

Both designs had one zero eigenvalue per tested block, with absolute
ground errors below 8e-15. The connected one-link spectral sum and
first moment agree with direct matrix products. The cube supports
no claim about thermodynamic gaps. The difference between sector
counts and sector energies is exact for this parent at every size.

## D. A single generator for propagation and interaction

Consider a separate [local Gaussian family](../data/phase257/gaussian.csv)
with Gauss constraint div D = rho and canonical transverse pair A,D:

    H = 1/2 integral [z D^2 + gamma (curl D)^2/(4v^2)
                      + gamma (curl A)^2].
    u(k)=z+gamma k^2/(4v^2), b(k)=gamma k^2,
    omega=sqrt(u b), S_D=b/(2 omega).

At z=0 the ground variance is exactly v and omega=gamma k^2/(2v).
The curl-free static flux costs zero. This is a continuum comparison,
not a fitted effective Hamiltonian. Adding z>0 makes the long-wave
speed sqrt(z gamma), the static unit coefficient z/(4 pi), and the
infrared vacuum variance linear in k. Choosing gamma=1/z holds speed
at one for every z. The new term supplies the static energy and
changes the ground state. Neither property follows from counting.

For the pure Maxwell control remove the curl D term and use gamma=1/z.
The same H now gives omega=k and a physical Coulomb energy from its
longitudinal part. This shows compatibility given an independent
electric coefficient and a chosen flux unit. It does not calibrate
the conversion from the log-count cost of the discrete model.

## E. Does zero-point inversion work?

For the pure Maxwell control, z=k/(2 S_D). Solve the quantum oscillator
in the D coordinate by finite differences on [-9,9]. On the 1600
interval grid the relative error of z and of gap/k was below .000122
over three z values, both larger sizes and all four modes. See
[oscillator controls](../data/phase257/oscillator.csv).

Apply the same inversion as a test to a=2. The last column uses the
Phase 256 statistical coefficient only under the registered unit
energy and charge identification.

| L | Inferred z/(4 pi), m=1 | m=2 | Phase 256 pair cost coefficient |
|---|---:|---:|---:|
| 16 | .02607 | .05108 | .13461 |
| 24 | .01748 | .03474 | .13579 |

The inferred z ratio m=2 over m=1 was 1.959 +/- .006 and
1.988 +/- .012. The a=1 ratios were .526 and .507. Both fail
the 10 percent criterion. The [inversion table](../data/phase257/inversion.csv)
uses ratios averaged over chains and coefficients from pooled means.

Additional [thermal diagnostic](../data/phase257/thermal.csv).
Thermal oscillator occupations give S_D=k coth(k/(2T))/(2z).
At k much smaller than T this tends to T/z, and the thermal cost
coefficient of static sources is z/(4 pi T). Setting z=T/v therefore
reproduces the flat limit and statistical coefficient together. At
k=1 the predicted S_D/v is 1.00520 for T=4 and 1.00033 for T=16,
while the physical coefficients differ fourfold. These controls use
the prior L=24 value v=.58958. They establish a possible low-momentum
explanation, not a temperature measurement or exact thermal equivalence.

## F. Selection and decision

Both designs are cubic symmetric, charge reversal invariant, locally
constrained and have eight states per link. Only a=2 of these two
passes the earlier static pair test. Imposing the observed flat
spectrum would select it among those examples, but geometry alone
permits both. Neither passes the simple Maxwell vacuum identification.
Even with fixed amplitudes the positive plaquette blocks can be
multiplied by arbitrary positive, symmetry-preserving local weights
without changing the ground vector. Geometry and static statistics
therefore leave dynamical freedom. No physical alpha is predicted.

The next discriminating test is to add a local electric energy to the
bounded quantum parent, calculate source-sector energy differences and
measure the changed transverse spectrum independently. Test whether a
linear long-wave regime and a stable static coefficient appear together.
Keep the new coefficient explicit and check for confinement.

## Reproduction

Compile scripts/Phase257.java into a scratch class directory with JDK 11
and run java -cp <directory> Phase257 at the repository root. The sampler
uses up to 16 threads. With chains.csv present, run python -B
scripts/phase257cde.py and python -B scripts/phase257abef.py with
NumPy and SciPy. The analysis reads the Phase 256 extension vacuum
summary and coefficients. CSV fields m are axial mode indices. Mode
ratios use lattice momentum rather than continuous wave number.
