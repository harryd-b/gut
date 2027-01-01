# Revised Phase 357 | Does the clock select a handed interaction?

[Registration](phase357-plan.md) · [Exact calculation](../scripts/phase357.py) · [Phase 356](phase356-results.md)

**[interpretation] No handed interaction is forced by choosing the forward clock.** The two chiralities are transported together. A future null direction still admits one mode of each chirality. Unequal site rates can carry two independent reflection-odd quadratic quantities, but the tested real dynamics give equal norm responses for conjugate inputs. Local Lorentz covariance leaves two independent vertex coefficients. No physical law in the tested construction sets one to zero.

## A. What is given

[interpretation] [325](phase325-results.md) separated Clifford orientation from an electric source, [326](phase326-results.md) supplied a fermion extension and [349](phase349-results.md) distinguished a spectral ordering from a time arrow. The new input is the [355](phase355-results.md) silent exchange line and [356](phase356-results.md) Weyl splitting. Adopt one sign B of the candidate event and one forward parameter. Neither a physical event preparation nor the identification of the quadratic clock with the original modular generator is established. A choice of increasing parameter also does not specify a thermodynamic arrow.

[proved] Use the [354 matrices](../data/phase354/generators.csv), $C=2E=U/\sqrt{18}$, $M=-JU>0$, $\chi=-iB$, $\Pi_\pm=(I\pm\chi)/2$. The projectors are orthogonal for M, have complex rank two and are exchanged by complex conjugation. The positive metric is the carrier rest-frame norm. It is not invariant under all boosts. At B take
$$
\gamma_0=C,\qquad \gamma_i=-2P_i,\qquad
\{\gamma_\mu,\gamma_\nu\}=2\,\mathrm{diag}(-1,1,1,1)_{\mu\nu}I .
$$
[proved] These arise from the four displacements of the [354 event model](phase354-results.md), with the time and space signs chosen for the standard vector action of the archived boosts. All anticommute with $\chi$. Rotation and boost matrices commute with it. The labels ± have no measured identification with a particular weak charge.

## B. Following a moving event

[proved] With $g(s)=\exp(sE)$ and A the other negative matrix in the [354 basis](../data/phase354/vector.csv),
$$
Z(s)=gBg^{-1}=B\cos s-A\sin s,\qquad
\Pi_\pm(Z(s))g=g\Pi_\pm(B).
$$
[proved] For the initial unpolarised plus sector, the fraction retained by a fixed plus analyser is $\mathrm{tr}(\Pi_+(B)\Pi_+(Z(s)))/2=\cos^2(s/2)$. The transported analyser reads one exactly. At $s=\pi$ the fixed analyser reports a complete swap. At $2\pi$ the event returns while the spinor acquires a minus sign. Reversing s leaves the fixed fraction unchanged. The [exact samples](../data/phase357/transport.csv) include both signs of a half-angle sine.

[proved] A generator carrying the splitting along any path on $Z^2=-I$ is
$$
\Omega=[\dot\Pi_+,\Pi_+]=-[\dot Z,Z]/4,\qquad [\Omega,Z]=\dot Z.
$$
[proved] This follows by differentiating $Z^2=-I$. One can add any matrix commuting with Z, so the projectors alone do not fix all transport. Along this clock the displayed generator is E. For the connection obtained by projecting the flat derivative separately onto the two subspaces, curvature at B in spatial directions i,j is the restriction of $[[P_i,\Pi_+],[P_j,\Pi_+]]=-[P_i,P_j]$. Both restrictions have rank two and trace of the square −1/2 for all three [spatial pairs](../data/phase357/curvature.csv). The connection has nonzero curvature without suppressing a chirality. This is a geometric transport choice, not a derived weak gauge connection.

## C. Positive frequency, null propagation and helicity

[proved] The two clock frequency projectors $F_\sigma=(I+\sigma iC)/2$ obey
$$
F_\sigma\Pi_\pm F_\sigma=F_\sigma/2,\qquad
\Pi_\pm F_\sigma\Pi_\pm=\Pi_\pm/2 .
$$
[proved] This is an operator identity from anticommutation, independent of the chosen frequency sign. It concerns a fixed event analyser, not a statement that all measured particles are equally populated.

[proved] For a unit spatial vector n write $h=-2i\sum_i n_iL_i$ and $\alpha=C\sum_i n_i\gamma_i$. The quaternion identities give $\alpha=h\chi$ and $\alpha^2=I$. The kernel of $\gamma_0+\sigma\sum_i n_i\gamma_i$ has projector $(I+\sigma\alpha)/2$. It has rank two, one complex line in each chirality, and $h=\sigma\chi$ on that kernel. Spatial reversal changes the relation for a fixed reference n. The [eight checks](../data/phase357/null.csv) use three axes and one oblique unit direction, each with both spatial signs and the same time component. This is an algebraic massless characteristic test. A wave equation and local null propagation were not established in 354.

## D. A reflection preserving forward evolution

[proved] The complex-linear spin lift C commutes with E and rotations, sends K and P to their negatives by conjugation and exchanges $\Pi_\pm$. It preserves M and J. It represents spatial inversion on the local Clifford vectors. C itself does not preserve the integral lattice. The [48 catalogue actions](../data/phase357/parity.csv) give a stronger check. Every action g commutes with C and preserves M and J. Write $gBg^{-1}=\epsilon B$ with sign from [355](../data/phase355/signs.csv). Rotations transform by a proper orthogonal matrix R. Both boosts and spatial displacements transform by $\epsilon R$. Exactly 24 have determinant −1 on the spatial triple. These interchange the chiralities while preserving the clock.

[proved] There are two event conventions to distinguish. Under ordinary conjugation on the five-vector a reversing g sends B to −B, a different event. Extending the event transformation to $Z\mapsto\epsilon gZg^{-1}$ instead fixes B and its forward tangent, preserves the quadratic metric and implements the spatial reflection at B. The overall sign cancels from the induced transformation of the generators. This is an improper isometry extension or a comparison of the two opposite event markings. It is not the original connected five-vector action.

[interpretation] If an oriented B is physically fixed and only ordinary conjugation is allowed, the reversing elements are excluded from that stabiliser. Therefore the catalogue does not prove that physical parity must be conserved. Even in this stricter case C and the coupling tests below show that time orientation alone does not force parity violation.

## E. Three different meanings of temporal warping

### Common lapse and position-dependent lapse

[proved] For a common strictly positive rate N along the clock path replace s by $\int N\,d\tau$. Section B is unchanged as a function of angle. The reparametrisation cannot privilege a projector.

[interpretation] For a separate, supplied Lorentzian control use $ds^2=-N(x)^2dt^2+d\mathbf x^2$, $N>0$, a torsion-free metric spin connection and the classical massless Dirac equation. This extends the [306](phase306-results.md) style of covariant control. The local time component of a covector becomes $p_t/N$. Squaring the principal Clifford symbol gives $-p_t^2/N^2+|\mathbf p|^2$ on both sectors. The spin connection is built from even Clifford products and preserves the local chirality splitting. For a static lapse the locally normalised frequency changes by the same factor on both. This test assumes a metric and minimal coupling. It is not a claim about all propagation amplitudes, parity-asymmetric boundary preparations, torsion, mass terms or quantum anomalies.

### Independently weighted dyads

[proved] Let $D(w)=X^T\mathrm{diag}(w)XJ$ with positive real w. Then $-JD(w)>0$. Whole-quartet weights a,b,c give $D=(a+b+c)U/3$ by [353](phase353-results.md). Permuting 1,2,3 across the quartets leaves 8 marked symmetries and no reversing one, yet every permutation gives the identical $2U$ with all 48 symmetries. The ordering information in the weights has disappeared from this clock. Doubling a single site gives a different drift. The distinct weights 1 through 12 preserve only two catalogue operations and neither reverses B. These perturbations can change the path and are not generally reparametrisations.

[proved] For any real transfer matrix H, including time-ordered products of real weighted flows, $H\overline\psi=\overline{H\psi}$. Hence conjugate incident spinors have identical output norm for the same real positive metric. The [weight controls](../data/phase357/weights.csv) test both sector-averaged gains with the exact real symplectic Cayley map $(I-D/100)^{-1}(I+D/100)$. This map is a diagnostic transfer, not a numerical approximation used for an exclusion. The analytic equality holds for all durations. Complex conjugation can reverse frequency. Thus this argument alone does not settle a fixed-positive-energy scattering comparison. Sections C and F address that issue separately.

## F. What interactions are allowed?

[proved] At B solve $[g,V_\mu]=\sum_\nu R(g)_{\nu\mu}V_\nu$ for all three rotations and three boosts, using the ordinary tangent-vector action R. The 64 complex matrix entries satisfy a system of rank 62. The two independent solutions give the full zero-derivative vector family on this spinor,
$$
V_\mu=\gamma_\mu(g_+\Pi_++g_-\Pi_-).
$$
[proved] This is a local Lorentz classification. It does not derive the source, internal indices, field equation or coupling constants. Spatial inversion exchanges the coefficients for a polar vector source. If that parity is imposed as a symmetry with no additional source transformation, it enforces equality. With an oriented event and only proper Lorentz covariance both coefficients are free. The same family can be transported pointwise on the candidate orbit by transforming the tangent frame and projectors together.

[proved] For unit incident rest-frame norm and the same time-component source, $V_0^\dagger M V_0=M(|g_+|^2\Pi_++|g_-|^2\Pi_-)$. For opposite momenta on the two future null lines the speed magnitude is the same in the massless control, so the incident norm can be fixed to equal unit flux. The [vertex diagnostics](../data/phase357/vertices.csv) are algebraic strengths, not cross sections. For the contrast
$$
\mathcal A=\frac{|g_+|^2-|g_-|^2}{|g_+|^2+|g_-|^2}
$$
[proved] the tests give 0 for (1,1), +1 for (1,0), −1 for (0,1), and ±3/5 for (2,1) and (1,2). Opposite relative sign (1,−1) also gives zero contrast. This diagnostic is insensitive to relative phase and does not exhaust parity tests. If the vertex itself must be a real map in this real carrier basis, conjugation requires $g_-=\overline{g_+}$ and the strengths agree. A complex charged field need not obey that extra condition. No physical charge-conjugation operator, antiparticle assignment or statistics has been derived.

## G. Does the geometry offer a reflection-odd source?

[proved] Additional classification after registration. Project scalar polynomials of the twelve real site weights onto the [355 sign character](../data/phase355/signs.csv) by averaging the permutation actions weighted by that sign. Its rank is the trace, obtained by counting fixed monomials with repetitions. The [multiplicities](../data/phase357/orientation.csv) in degrees 0 through 4 are 0, 0, 2, 13 and 50. Thus there is no linear source of this type. At quadratic order write
$$
D=\ell\cdot L+eE+k\cdot K+p\cdot P .
$$
[proved] The two independent forms $\ell\cdot k$ and $\ell\cdot p$ have the required character because $\ell$ transforms axially and k,p transform as polar vectors. The [coefficient matrices](../data/phase357/odd.csv) verify the transformation under every archived action. Both forms are even under reversal of the whole drift. They vanish on a pure lapse, and are rotational scalars in the chosen rest frame. This catalogue test does not make both Lorentz scalars.

[proved] Define $S=D^2-I\,\mathrm{tr}(D^2)/4$. Its B and A components in the [354 basis](../data/phase354/vector.csv) are respectively $\ell\cdot k/2$ and $-\ell\cdot p/2$, verified coefficient by coefficient. The [distinct-weight example](../data/phase357/twists.csv) gives $\ell\cdot k=11$ and $\ell\cdot p=39\sqrt2$. This gives orientation information, but cannot select a negative-norm event through S. Indeed $D=JH$ with $H=-JD>0$, so D is similar to the real skew matrix $H^{1/2}JH^{1/2}$. Its squared eigenvalues are $-\omega_1^2,-\omega_2^2$ each twice. Thus
$$
\mathrm{tr}(S^2)/4=(\omega_1^2-\omega_2^2)^2/4\ge0 .
$$
[interpretation] An interaction proportional to one of these odd forms times chirality could be proposed as extra physics. The data supply neither such a term nor its magnitude or a mechanism suppressing only one sector. Choosing the weights to prefer a sign would be circular.

## H. Decision

[established (others')] The Standard Model weak doublets of quarks and leptons are left-handed in the particle convention. See [Tong, Electroweak Interactions](https://davidtong.org/pdfs/teaching/standard-model/standardmodel5.pdf). This is a statement about interaction representations, not a geometric convention for naming spinors.

[interpretation] **Reject forward-time selection and scalar lapse alone as explanations of a one-sided weak vertex in the tested models.** The splitting is covariant, both chiralities survive the future null test, and the same geometry permits opposite couplings. Nonuniform twisting can carry orientation information without yielding a coupling. No measurable handedness preference, local weak gauge theory, anomaly-free generation or coupling value follows here. The real-transfer and scalar-lapse conclusions do not exclude additional dynamics or a prepared asymmetric state.

[conjecture] The next independent test would be to derive the response of an existing local matter observable to a dynamically generated twist, then compare mirrored sources at equal incident flux. Require the frame, source, preparation and vertex to come from the same model. A hand-added chiral coefficient would repeat the controls.

[interpretation] Run `python -B scripts/phase357.py` from the repository root. Exact algebraic tests use the archived integer catalogue and radical matrices. The field model is an analytic control. No operator truncation or numerical threshold enters the verdict.
