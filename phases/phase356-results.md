# Revised Phase 356 | What can transform independently of spacetime?

[Registration](phase356-internal-plan.md) · [Calculation](../scripts/phase356.py) · [Programme](../planning/standard-model-programme.md)

**[interpretation] No Standard Model generation is selected by the tested actions.** The ten generators leave only scalars on the basic real carrier. The doubled oscillator control has genuine twofold multiplicities, but no colour factor. An ordered tensor cube contains exactly three carrier channels, split across different permutation symmetries. The strongest geometric link is that the [355](phase355-results.md) silent exchange gives the two chirality projectors of the Lorentz stabiliser at its candidate event. Neither handedness is physically preferred by this calculation.

## A. Scope and prior results

[interpretation] [157](phase157-harmonics.md) studies angular Fourier bands on the unit tangent bundle. Geodesic transport mixes them. [332](phase332-results.md) tests restrictions on a chosen nonlinear field target. [353](phase353-results.md) finds three frames of a single carrier. None defines ten infinitesimal transformations on the whole original local field space. [148](phase148-results.md) and [149](phase149-results.md) also distinguish formal state manipulations from physically available operations. We cannot count unassigned angular or internal labels as copies of an irreducible spacetime representation.

[interpretation] [352](phase352-results.md) solved the smaller compact rotation-plus-clock problem. [354](phase354-results.md) supplies the ten matrices for this stricter test. [355](phase355-results.md) supplies separately labelled two-system controls, not a derivation of two independent carriers. The three-slot calculation below is a new conditional tensor product test. The spacetime interpretation itself remains conditional on an operational event map and propagation.

## B. Complete spacetime action

[proved] Read the [354 matrices](../data/phase354/generators.csv) for the real four-carrier V and real five-vector. Rebuild the ten-dimensional adjoint action from the [structure constants](../data/phase354/brackets.csv). All 45 unordered brackets agree on all three spaces. The four-carrier matrices are independent and symplectic for J, exhausting $\mathfrak{sp}(4,\mathbb R)$. Use $L_i$ for rotations, K for boosts, E for compact time and P for spatial displacements. At the B origin the Lorentz stabiliser is L plus K. This distinction matters because commuting with the stabiliser is weaker than commuting with the full action.

## C. Higher resonances are representation-dependent

[proved] For commuting classical variables, homogeneous degree n gives $\mathrm{Sym}^n V$ up to the symplectic identification of V with its dual. These powers have scalar endomorphism commutants and no intertwiners between distinct degrees. To see this, fix nonzero v. The infinitesimal transvections $uu^TJ$ with $u^TJv=0$ fix v. On the symmetric algebra each acts as multiplication by u followed by the directional derivative with covector $u^TJ$. Since multiplication is injective, invariants are polynomials in v alone. An intertwiner must send $v^n$ to a multiple of $v^m$. A symplectic rescaling of v forces $m=n$ or zero image. Symplectic transitivity makes the coefficient common and pure powers span by polarisation. This proves the claim at every degree, including degree zero. Preserving multiplication also ties all scalar choices to that on degree one.

[proved] This argument applies to Weyl-ordered polynomial symbols under linear symplectic transformations. Preserving the fixed nonzero canonical commutator leaves only ±1 for a real scalar rescaling of the generating coordinates. General completions and non-polynomial observables need separate domains. In particular three site labels do not imply three copies of a third harmonic.

## D. Endomorphisms and oscillator states

[proved] Solve $[X,g]=0$ for every generator g of each action using exact row vectorisation. For canonical dimensions also require $X^TJ+JX=0$, with the direct sum J on copies. [Full ranks](../data/phase356/centralisers.csv) give

| Real representation | Real endomorphism dimension | Infinitesimal canonical dimension |
|---|---:|---:|
| Four-carrier, rotations only | 4 | 1 |
| Four-carrier, Lorentz stabiliser | 2 | 0 |
| Four-carrier, all ten | 1 | 0 |
| Five-vector, all ten | 1 | — |
| Adjoint, all ten | 1 | — |
| Two independently supplied real copies | 4 | 1 |

[proved] The scalar on one real carrier gives no continuous canonical internal generator. After complexification there is a scalar phase for complex amplitudes, with no prescribed hypercharge. A Hermitian positive metric on the finite noncompact spacetime representation is not presumed.

[proved] For the minimal two-mode oscillator Hilbert space of [350](phase350-results.md), the compact action makes every bounded commuting operator a scalar $c_n$ on occupation n by [352](phase352-results.md). The six extra real quadratic generators complexify to the three creation pairs and three annihilation pairs. This follows by expressing all quadratic Hamiltonians in the oscillator basis, where four number-preserving bilinears already exhaust the compact sector. The pair creators connect n to n+2 for every n. Therefore $c_n=c_{n+2}$. The exact bounded commutant is $\mathbb C\oplus\mathbb C$, supported on even and odd occupations. These are phases of sectors. A phase difference is invisible to the even observable algebra acting alone.

[proved] At level n the compact rotations have spin $n/2$ by the two-mode raising and lowering ladder. A $2\pi$ rotation acts by $(-1)^n$. These statements describe representations. They do not prove fermionic exchange statistics, locality or a measured particle mass.

## E. Where repeated representations actually occur

### Two separately labelled oscillators

[established (others')] Orthogonal copy rotations paired with symplectic oscillator actions belong to the standard theory of [oscillator dual pairs](https://arxiv.org/abs/2006.07102). The following direct lowest-state test specialises to the two copies used here.

[proved] Work on a tensor product of two two-mode Fock spaces with the same positive-energy action on both legs. This is the diagonal spacetime action, not the opposite-sign modular action on a purification. In polynomial creation coordinates take $u=(a+ib)/\sqrt2$ and $v=(a-ib)/\sqrt2$ for the two leg variables a,b. The collective lowering equations are
$$
\partial_{u_1}\partial_{v_1}f=\partial_{u_2}\partial_{v_2}f=
(\partial_{u_1}\partial_{v_2}+\partial_{u_2}\partial_{v_1})f=0 .
$$
[proved] The first two leave pure u, pure v, and mixed monomials in either $(u_1,v_2)$ or $(u_2,v_1)$. The two mixed derivatives can cancel only when both outputs are constants. This adds just $u_1v_2-u_2v_1$ at degree two. Thus the lowest spaces are

| Degree | Spin | Multiplicity |
|---|---|---:|
| 0 | 0 | 1 |
| Every n ≥ 1 | n/2 | 2 |
| Extra at 2 | 0 | 1 |

[proved] The [sparse checks](../data/phase356/lowest.csv) verify joint kernel dimensions through degree 12 without truncating raising operators. For the all-degree argument, in each finite degree the orthogonal complement of the joint lowering kernel is the sum of images of the pair creators from two degrees below. Induction therefore generates every state. Moving lowerings past raisings by the Lie brackets shows that inner products of descendants are determined by those of the lowest compact representation. Distinct orthogonal lowest modules stay orthogonal, and any nonzero invariant closed subspace contains a lowest compact type by the discrete energy decomposition. Each generated module from an irreducible lowest type is consequently irreducible. The two copies at fixed n are equivalent, explicitly interchanged up to phases by swapping legs. Different n have different lowest energy. The degree-two scalar is distinct from the spin-one type.

[proved] The bounded joint commutant is consequently two scalar blocks and a bounded product of $M_2(\mathbb C)$ blocks, one for each n ≥ 1. This gives independent abstract unitary doublet rotations. It cannot carry a nonzero continuous $\mathfrak{su}(3)$ action commuting with spacetime. Each block map to $\mathfrak u(2)$ or $\mathfrak u(1)$ must vanish by simplicity and dimension. A single exchange parity reduces the doublet to one line, and requiring transformations to commute with exchange reduces its unitary action to two phases.

[interpretation] The degenerate copies arise because the second leg was supplied. Neither the geometry nor the [355 joint covariance](../data/phase355/states.csv) specifies a universal choice of weak action across these levels. Unequal or opposite clock actions are different representations.

### Three tensor slots

[proved] Additional stress test. On $V^{\otimes3}$ contract two entries with J and retain the other. The three cyclic maps are independent and collectively surjective onto three copies of V. The complete system for a four-by-64 intertwiner has rank 253 out of 256 unknowns. Thus these are all carrier-valued linear channels. Using the three permutation sectors gives the [exact split](../data/phase356/slots.csv).

| Slot symmetry | Real dimension | Carrier multiplicity |
|---|---:|---:|
| All ordered slots | 64 | 3 |
| Fully symmetric | 20 | 0 |
| Fully alternating | 4 | 1 |
| Remaining mixed symmetry | 40 | 2 |

[proved] Ordering supplies real copy space of dimension three, with a sign line and a two-dimensional permutation representation. Mixing all three fails to preserve that permutation decomposition. In particular ordinary cubic polynomials of one carrier kill every alternating contraction. Three slots, three sites and three copies of a complex matter multiplet are different inputs.

## F. Product-group tests

[proved] With m independent real copies the full commutant is $M_m(\mathbb R)$ by blocks. Preserving the direct sum symplectic form restricts it to $\mathfrak{so}(m)$. For two copies this gives one generator, even though the full bounded oscillator commutant is larger. The [355](phase355-results.md) example with skew cross block $BJ/4$ is invariant under proper copy rotations, while swapping legs changes the sign. This is state information, not a derivation of a weak gauge field.

[proved] A separately complexified ordered triple multiplicity allows a choice of $\mathfrak u(3)$ on its carrier channels after granting a Hermitian copy metric and disregarding exchange symmetry. The traceless colour action then has only scalar complex commutant on those three indices. An independent weak doublet on the same multiplet needs additional degeneracy. No colour times weak doublet is supplied by the single carrier or the two-leg oscillator.

[proved] Positive control only. On a supplied complex $3\otimes2$ copy index, the code checks eight traceless anti-Hermitian colour matrices, three weak ones and a scalar phase. Their combined rank is twelve. All cross-factor and spacetime brackets vanish. This supplies one possible representation of the algebra. It gives no reason for the extra index, other representations, charge ratios, anomaly cancellation or local gauge dynamics.

## G. The silent exchange and handedness

[proved] For the B recovered from silent partners in [355](phase355-results.md) and the [354 basis](../data/phase354/generators.csv) at the B origin,
$$
K_i=-L_i B,\quad [B,L_i]=[B,K_i]=0,\quad
\{B,E\}=\{B,P_i\}=0,\qquad B^2=-I.
$$
[proved] On the complexified four-carrier the projectors
$$
\Pi_\pm=(I\mp iB)/2
$$
have rank two and are complex conjugate. On these subspaces boosts act by $\mp iL_i$, the opposite Lorentz Weyl representations. The sign of B swaps their names. B itself acts diagonally by phases, not as the anti-linear operation exchanging the two. The extra four generators exchange the two subspaces at fixed origin. A fixed projector therefore cannot act as a chiral selector commuting with all ten.

[proved] There is a covariant alternative. For the [354 unit negative orbit](phase354-results.md), $Z^2=-I$ and $Z\mapsto gZg^{-1}$. Then $\Pi_\pm(Z)=(I\mp iZ)/2$ obey $\Pi_\pm(gZg^{-1})=g\Pi_\pm(Z)g^{-1}$. This gives a point-dependent splitting conditional on that event space. It does not construct local spinor fields, their equation, a connection, an orientation or chiral couplings. In particular the other chirality cannot simply be counted as an extra physical mirror particle.

[proved] The original [mirror tests](phase356-plan.md) give two independent obstructions in the shared canonical model. All [64 assignments](../data/phase356/partners.csv) of one member per silent pair to a first side have 14 to 22 noncommuting cross pairs out of 36. A nonzero central field commutator also gives noncommuting even quadratic probes by the [350 identity](phase350-results.md) or by differentiating even Weyl pulses on the oscillator domain. Thus no such split yields commuting algebras.

[proved] In the [350 centred Gaussian](phase350-results.md) each silent pair has zero crossing and zero symmetric cross covariance. The joint Weyl characteristic function factorises. The connected correlations of matching centred sine or cosine pulses vanish exactly, including either sign for the partner. Each nonconstant pulse has positive variance at nonzero amplitude. For a genuine standard modular mirror its centred self-adjoint correlation would be $\|\Delta^{1/4}a\Omega\|^2>0$ by the [registered Tomita argument](phase356-plan.md). The specified identification fails in this state. This does not invalidate the [146 vacuum interval mirror](phase146-results.md) or rule out a separately justified enlarged system. The older mirror-only programme has not been run in full.

## H. Matter comparison and decision

[established (others')] For comparison use one minimal generation of left-handed Weyl fields with charge $Q=T_3+Y$, no right-handed neutrino, and the conventional product-group tests on spin backgrounds. See [Tong on electroweak matter and anomalies](https://davidtong.org/pdfs/teaching/standard-model/standardmodel5.pdf) and the [SU(2) global anomaly review and extension](https://arxiv.org/abs/1810.00844).

| Target | Colour | Weak | Y | Programme result |
|---|---|---|---:|---|
| Q | 3 | 2 | 1/6 | No derived joint sixfold index |
| conjugate up | anti-3 | 1 | −2/3 | No selected antitriplet or charge |
| conjugate down | anti-3 | 1 | 1/3 | No selected antitriplet or charge |
| L | 1 | 2 | −1/2 | Conditional doublet freedom, no field assignment |
| conjugate electron | 1 | 1 | 1 | No selected singlet charge |

[proved] The [target-only arithmetic](../data/phase356/benchmark.csv) gives 15 internal Weyl components. With common fundamental indices removed, the cubic colour, colour-squared hypercharge, weak-squared hypercharge, hypercharge-cubed and gravitational hypercharge sums are zero. The cubic weak trace vanishes by pseudoreality, and the four weak doublets have even parity. These checks validate the comparison table only. The programme has no assigned chiral spectrum for these anomaly tests. No statement about all possible global quotients, additional mirror masses or spin-statistics follows.

[interpretation] **Reject a derived generation in the investigated representations.** Retain the conditional Weyl splitting and the distinction between slot multiplicity and field harmonics. A larger algebra of physical resonances remains unclassified because the full action and accessible operations are absent. The positive controls are not predictions. The fine-structure constant remains undetermined.

[conjecture] Before postulating more copies, test whether an independently defined family of local observations over the candidate event orbit transports the projectors consistently and couples the two Lorentz sectors differently. A covariant projector alone cannot supply chiral matter. Demonstrate the physical operation and the missing internal index separately.

[interpretation] Run `python -B scripts/phase356.py` from the repository root. Exact arithmetic uses the archived [125](phase125-results.md) integer catalogue with its original enumeration limits. No fit to measured charges or coupling values enters the commutant calculations.
