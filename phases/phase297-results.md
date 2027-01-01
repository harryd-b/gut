# Phase 297 | Can one temporal identity span two cores?

[Plan](phase297-plan.md) · [Matched controls](../data/phase297/controls.csv) · [Distance tests](../data/phase297/distance.csv) · [Detector](../data/phase297/detector.csv)

**Result.** A single extended field can have two separated winding peaks. In a conditional quantum model, path-dependent proper times can prepare an entangled state that survives independent local clock evolution. But identical local clock laws and equally strong joint modular terms can accompany different Bell statistics. Shared temporal structure alone is insufficient to identify entanglement.

![Topology, preparation and detector response](../data/phase297/temporal.png)

**Scope.** The field construction, two-path quantisation and detector are separate levels of modelling. We supply coherent path degrees of freedom, a weak-field interaction Hamiltonian, quantum measurement operators and the Born rule. The calculation does not derive these from the classical spacetime wave or a pilot-wave guidance law. The gravitational interaction test is related to the proposals by [Bose et al.](https://arxiv.org/abs/1707.06050) and [Marletto and Vedral](https://arxiv.org/abs/1707.06036). No claim about the microscopic quantisation of gravity follows here.

## A. Operational definition

For two specified path algebras use a faithful density matrix and $K=-\log\rho$. Remove all constant and single-site terms by orthogonal projection,

$$K_c=K-\tfrac12\mathrm{Tr}_B K\otimes I-\tfrac12 I\otimes\mathrm{Tr}_A K+\tfrac14\mathrm{Tr}(K) I_4,\qquad J=\|K_c\|_{HS}/2.$$

Call the modular evolution joint when J is positive. In this finite model J vanishes precisely for a product state. Local generators commute, so their exponential factorises, and the logarithm of a faithful product gives the converse. This answers a question about a chosen subsystem split. It does not define a universal identity of particles. A shared parameter is always possible, including on products. As in [Phase 148](phase148-results.md), modular flow preserves its own reference state. We need a physical preparation law in addition.

## B. Two spatial cores in one field

With $y=x\sqrt{1+|x|^2}$ use the unit quaternion $u(x)=(|y|^2-1,2y)/(1+|y|^2)$. Multiply a translated copy by an internally rotated inverse copy at the opposite displacement along z. The relative rotation is a quarter turn around z. The tails overlap at every finite separation. The product is one smooth S³ field with degree $+1-1=0$. Choosing opposite cores preserves the neutral parent sector. Two independent unit-positive daughters would require total degree two or compensating winding elsewhere.

Integrate the signed pullback volume over each half-space using cylindrical symmetry and mapped quadrature. The [split table](../data/phase297/split.csv) and [axis samples](../data/phase297/axis.csv) give

| Separation | Left winding | Right winding |
|---:|---:|---:|
| 0 | ≈ 0 | ≈ 0 |
| 1 | 0.302 | −0.302 |
| 4 | 0.99219 | −0.99219 |
| 8 | 0.99988 | −0.99988 |
| 64 | ≈ 1 | ≈ −1 |

Half-space integrals need not be integers. Doubling quadrature order from 48 to 96 with a halved derivative step changes the integrals by less than 0.00001. This is a prescribed continuous family of field configurations. No spontaneous decay, stable two-centre solution or single resonant eigenfrequency has been demonstrated. The changing gradient energy would require a dynamical budget.

## C. Does spatial splitting force a temporal split?

Represent each held core by two transverse paths of spacing $w=2$ in model units. Equal path indices give separation d and unequal indices $r=\sqrt{d^2+w^2}$. Start from the product of two states $(I+vX)/2$ with illustrative visibility $v=0.9$. The path bases are orthogonal by assumption. Their initial coherences are independent. Switch the cross interaction off before readout.

1. Independent proper-time rotations, including a common classical time parameter, preserve the product.
2. A coherent phase conditional on both paths can entangle the same initial state.
3. Isolated local rotations preserve entanglement after preparation even at different clock rates.

Thus separation alone decides none of these. The code treats the paths as effective quantum coordinates of the cores. It does not quantise the continuous family in B. In particular, assigning two path algebras does not prove that the original field naturally supplies those observables.

## D. Metric warping and the joint generator

In the [Phase 296 convention](phase296-results.md), $G=4\pi\kappa=2.38761$ and the exterior coefficient $D=2Gm=0.5971802$ gives $m=0.1250581$. Use $c=\hbar=1$. At leading weak-field order $\tau_{ij}=t(1-Gm/r_{ij})$. With phase $-m\tau_{ij}$ the combination that survives arbitrary local phase changes is

$$\theta=\tfrac12(\phi_{00}+\phi_{11}-\phi_{01}-\phi_{10})=Gm^2t(1/d-1/r).$$

Count the gravitational interaction once. Summing both test-clock energies would double count it. Up to local phases the assumed quantum evolution is $U=\exp(i\theta Z\otimes Z/2)$. In contrast, any phase of the form $a_i+b_j$ gives zero mixed difference. [Clock tests](../data/phase297/clocks.csv) verify both statements. The nonlocal part of the preparation Hamiltonian is proportional to ZZ.

The modular generator reconstructed from the evolving state, up to a scalar, is

$$K(t)=-\operatorname{atanh}(v)\{\cos\theta(XI+IX)-\sin\theta(YZ+ZY)\}.$$

Here juxtaposed letters denote tensor products. Its traceless part is orthogonal to ZZ. The least-squares residual of fitting K by a constant and a rescaled physical interaction is 100%. The physical Hamiltonian changes the state. Its reconstructed modular flow leaves that state fixed. The proposed identification of the two flows therefore fails in this realisation.

## E. A discriminating invariant and a counterexample

The three singular values of $C_{ij}=\mathrm{Tr}(K_c\sigma_i\otimes\sigma_j)/4$ are invariant under independent changes of local basis. For our prepared family they are $(u,u,0)$ where $u=\operatorname{atanh}(v)|\sin\theta|$. Direct partial transposition gives the entanglement negativity

$$\mathcal N=\max\{0,(v^2+2v|\sin\theta|-1)/4\}.$$

This is a calibrated criterion in the family. The [visibility sweep](../data/phase297/phase.csv) checks 964 points. At visibility 0.3 even a rank-two interaction at peak phase has zero negativity. Modular rank alone therefore fails.

At $\theta=\pi/2$ match the prepared state's J with the diagonal classical table $(I_4+\tanh(J)ZZ)/4$. Both marginal states are exactly $I/2$ in both examples, giving identical trivial local modular flows.

| State | J | Singular values | Negativity | Optimised CHSH |
|---|---:|---|---:|---:|
| Product with mixed marginals | 0 | 0, 0, 0 | 0 | 0 |
| Classical matched control | 2.08203 | 2.082, 0, 0 | 0 | 1.93877 |
| Coherently prepared | 2.08203 | 1.472, 1.472, 0 | 0.4025 | 2.54558 |
| After a complete path record | 1.47222 | 1.472, 0, 0 | 0 | 1.80000 |

This is a counterexample to identifying temporal individuality with the strength of the joint modular term. The partial transpose test uses the quantum state. A geometric invariant derived solely from the classical texture remains missing.

## F. Preparation versus persistence

The following holds use gravity alone. The fixed time of 10,000 is an illustrative model choice. The last column is deliberately timed to reach the first maximum, not a prediction of the preparation time.

| d | Phase at fixed time | Negativity | Fixed CHSH | Time to first peak |
|---:|---:|---:|---:|---:|
| 4 | 9.8555 | 0.1404 | 1.063 | 1,594 |
| 8 | 1.3936 | 0.3955 | 2.506 | 11,271 |
| 16 | 0.1802 | 0.0332 | 0.456 | 87,160 |
| 32 | 0.0227 | 0 | 0.058 | 691,230 |
| 64 | 0.00285 | 0 | 0.007 | 5,517,730 |

For fixed width the preparation rate approaches $Gm^2w^2/(2d^3)$. A cubic increase of holding time compensates at large d. Conversely, preparing once at d = 8 and applying only local phases preserves J, negativity and optimised CHSH exactly. The transport control assumes perfect isolation and lossless local evolution. It is not a simulation of propagation or an instantaneous channel between detectors.

**Sensitivity.** At d = 8, replacing point masses with the [resolved mass shells](../data/phase297/shells.csv) gives fixed CHSH 2.493. Use increments of $r(1-N)/D$ from the spherical solver, placing the missing tail at the outer radius. Average the Newton kernel analytically over shell pairs. Vary 256 to 512 shells and radii 40 to 80. Using the one-body lapse directly as a test-clock proxy gives 2.517. Neither calculation solves the two-body Einstein constraints. Timing can matter strongly, especially at d = 4.

For opposite winding charges the additional point-source attraction is $[s+(1-s)e^{-r}]/(4\pi r)$ in magnitude. At d = 8 the vector-only and combined fixed CHSH values are 1.662 and 2.191. The effect cannot be uniquely attributed to gravity in a charged realization. The masses come from isolated equilibria and the test textures are not those exact equilibria.

## G. Bell and signalling tests

Choose independent settings with probability one quarter for each pair, using $A_0=Y,A_1=Z,B_0=-(Z+Y)/\sqrt2,B_1=-(Z-Y)/\sqrt2$. Compute all [outcome probabilities](../data/phase297/settings.csv) by local projectors and the Born rule without discarding trials. The correlations from the evolved state give $S=2\sqrt2\,v|\sin\theta|$ for these settings. The optimised column uses twice the Euclidean norm of the two largest singular values of the Pauli correlation matrix. Remote-setting dependence of local probabilities is at most $2.3\times10^{-16}$ in the main checks. This is a readout test after preparation, not a relativistic causality proof for the interaction.

All [16 deterministic local response tables](../data/phase297/local.csv) have $|S|=2$. Arbitrary shared classical clock histories independent of the settings can mix these tables without exceeding two. The quantum calculation starts without inter-core entanglement and supplies no target correlator. It **does** assume quantum superposition of path configurations, coherent conditional evolution and the quantum probability rule. It therefore supplies no derivation of Bell violation from a local classical pilot wave. See [Bell's theorem](https://plato.stanford.edu/entries/bell-theorem/).

## H. Gravity as a record

Add a third two-level clock in the X-positive state. Use a gap m and distances d and d+2 from the alternatives of A. In the interaction frame the differential redshift gives a symmetric conditional phase $\exp[i\delta Z_A Z_D/4]$ with $\delta=mGmt(1/d-1/(d+2))$. This includes reciprocal phase response of A and the detector in the effective Hamiltonian. B is isolated. Switching, detector mechanics and the nonlinear metric are outside the calculation.

Tracing the detector multiplies inter-path coherence by $\cos(\delta/2)$. At $\delta=\pi$ the detector states are orthogonal, reduced negativity vanishes and J remains 1.47222. At $2\pi$ the entanglement returns up to a local phase. Inverting the full interaction restores the initial three-body density matrix within $4\times10^{-16}$. This is a reversible record, with no mechanism selecting a single outcome.

**Next test.** Derive collective path coordinates, their kinetic form and their interaction from the continuous winding field. Compare them with the assumed ZZ coupling before using Bell statistics as evidence for a geometric origin of shared time.

## Reproduction

From the repository root with Python, NumPy, SciPy and Matplotlib installed, run

~~~powershell
$env:OPENBLAS_NUM_THREADS=1
foreach ($stage in "phase297geometry","phase297","phase297checks") {
    python -B "scripts/$stage.py"
    if ($LASTEXITCODE) {throw $stage}
}
~~~

All tests are internal to the stated models. The scripts use the tracked Phase 296 mass calibration and existing branch A solver.
