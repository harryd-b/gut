# Revised Phase 361 | A rotation shared by two harmonic bands

[Registration](phase361-plan.md) · [Calculation](../scripts/phase361.py) · [Previous result](phase360-results.md)

**[interpretation] The aligned temporal weights permit an exact conserved rotation across two harmonic bands of the linear field model.** Four of the ten balanced patterns allow this extension. The two bands carry the same circulation at different energies. They do not give the two equal-energy spin states at fixed charge found in 360. The full local quartic also breaks this rotation, even though its restriction to the candidate plane passes.

## A. Historical audit

[interpretation] Three meanings of harmonic must be kept separate.

- [268](phase268-results.md) and [269](phase269-results.md) distinguish propagating fields, normal frequencies and the overlap with a particular probe. A spectral line alone supplies no independent field.
- [319](phase319-results.md) through [322](phase322-results.md) separate particle labels, histories, winding and orientation. [323](phase323-results.md) already gives a dynamical realization of twelve graph modes per real tangent polarization. [324](phase324-results.md) and [325](phase325-results.md) leave a source law free. The fermion controls of [326](phase326-results.md) through [328](phase328-results.md) require extra matter and regulator choices. The ten balanced profiles of [329](phase329-results.md) are field configurations. [337](phase337-results.md) induces secondary amplitudes and [338](phase338-results.md) allows different clocks.
- [348](phase348-results.md) classifies site functions. [349](phase349-results.md) through [352](phase352-results.md) map them to signed quadratic operations and identify a missing joint experiment. [353](phase353-results.md) through [356](phase356-results.md) provide frames, candidate spacetime transformations and a commutant test. [357](phase357-results.md) through [359](phase359-results.md) examine rates and chiral probes. [360](phase360-results.md) adds two canonical spinor carriers. There is no given identification of a scalar tangent polarization with a spinor.

## B. Complete finite decomposition

[proved] Using the [235 graph](../scripts/phase235_core.py), $P_k=\prod_{l\ne k}(L-lI)/(k-l)$ resolves the identity. For signed [125](phase125-results.md) rows in their archived convention, $Y=XJ$, $O=XJX^T$. The [exact ranks](../data/phase361/bands.csv) measure respectively $P_kY$, $P_kOP_k$, the map $v\mapsto X^T\mathrm{diag}(v)Y$ on the band, and the projected ten balanced seeds.

| Band | Eigenvalue | Dimension | Linear | Poisson | Quadratic | Seeds |
|---|---:|---:|---:|---:|---:|---:|
| C | 0 | 1 | 1 | 0 | 1 | 0 |
| W | 4 | 3 | 3 | 2 | 3 | 0 |
| H | 6 | 2 | 1 | 0 | 0 | 0 |
| R | 8 | 6 | 4 | 4 | 6 | 6 |

[proved] Stacking all linear readings has rank four. The H plane has just one linear direction in this signing and no internal Poisson pair. All ten balanced seeds together span R. In particular the linear combination of aligned angles in 338 has no H component. Products or functions of those angles can have different support. The linear ranks depend on the signed readout convention. No signing can raise the total above four. These twelve functions exhaust the finite graph only.

## C. Two senses of circulation

[proved] In a single real tangent branch of 323 let $K=I+L$ and $H_0=(p^Tp+x^TKx)/2$. The unit offset represents $k_{\rm space}^2+m^2=1$ for comparison. Take B with columns the normalized H2, H1 of the [352 basis](../data/phase352/basis.csv), $j(a,b)=(-b,a)$ and $T=BjB^T$. Then $T^2=-P_6$ and $[L,T]=0$. The plane supports $x=B(\cos\omega t,\pm\sin\omega t)^T$, $\omega=\sqrt7$, with $p^TTx=\pm\omega$. These are opposite circulations. A standing wave has zero. The graph has no selected spatial loop direction. On a continuous translation-invariant extension the factors $\exp[i(\pm k_{\rm space}x-\omega t)]$ have independent positive-frequency coefficients for nonzero momentum. Reality fixes their negative-frequency conjugates. Reversing momentum need not reverse the internal circulation.

[proved] A common positive lapse changes the phase to $\omega\int N(t)\,dt$. A delayed observation of an autonomous four-coordinate trajectory has the form $(z,\Phi_\tau z)$ with differential rank four. Any collection of Fourier coefficients determined smoothly by those initial data also has rank at most four. The quartic clock of 358 gives only a shifted fundamental for the linear reading. Higher temporal harmonics from a nonlinear orbit cannot alone supply the eight independent real coordinates of 360. An independent delay history would change the phase space.

## D. Warp experiment and an unexpected surviving symmetry

[interpretation] For each of the 1,806 [358 profiles](../data/phase358/profile.csv) freeze one radius, set $W=\mathrm{diag}(w_i/\bar w)$, and evolve complex normal amplitudes by $i\dot f=Gf$, $G=K^{1/4}WK^{1/4}$. This positive symmetric choice reduces to the free frequencies at uniform rate. It is an added map from modular gaps to dynamics. Radius is not time. Start at $B(1,i)^T/\sqrt2$ and evolve for $2\pi/\sqrt7$. The [records](../data/phase361/rates.csv) include all four band powers, the commutator norm and the phase difference between eigenfrequencies five and six.

| Aligned hopping | Maximum relative spread | Maximum R power fraction | Maximum absolute phase splitting, rad |
|---|---:|---:|---:|
| 0 | $1.22\,10^{-15}$ | $3.54\,10^{-29}$ | $9.50\,10^{-15}$ |
| 0.025 | $5.07\,10^{-5}$ | $2.71\,10^{-8}$ | $1.06\,10^{-14}$ |
| 0.06 | $7.08\,10^{-4}$ | $5.29\,10^{-6}$ | $1.38\,10^{-14}$ |

[proved] **Follow-up after observing transfer without splitting.** Write $D=\mathrm{diag}(s)$ for balanced seed one. In the aligned two-rate case $W=I+\epsilon D$. Direct calculation gives $DB\subset R$ in the sense of column spaces. Define
$$
E=T+DTD.
$$
It rotates H and its orthogonal partner DB together, vanishes on their complement and commutes with both L and D. Thus $f^\dagger iEf$ is conserved even for time-varying contrast in this family. On $(B,DB)$ the generator is
$$
G=\begin{pmatrix}\sqrt7&\epsilon\sqrt{3\sqrt7}\\
\epsilon\sqrt{3\sqrt7}&3\end{pmatrix}\otimes I_2.
$$
Each frequency is exactly doubled. The two frequencies differ by $\sqrt{(3-\sqrt7)^2+12\sqrt7\,\epsilon^2}$. The H-only measurement misses what DB receives. This identity holds for any two-rate weights of this form. On the aligned samples the largest extended commutator norm is below $6\times10^{-15}$. On the unprojected archived data it reaches $7.16\times10^{-10}$ or less, with phase splitting below $6.80\times10^{-10}$ rad. Near equality on those data is not an exact symmetry proof.

## E. Which patterns and interactions preserve it?

[proved] [Exact seed tests](../data/phase361/extensions.csv) give seeds **1, 2, 7, 9**, precisely the four with the earlier alignment identity in 358. For each of the other six, any real skew extension F satisfying $FB=Bj$ and commuting with L and D would force $B^TDLDB$ to commute with j by compression. Its commutator has rank two. This excludes every such extension for the whole contrast family, including zero contrast. The ten seed row signatures are distinct, so a single matrix commuting with all ten D is diagonal and a real skew one must vanish. The seed-one E also fails on the original signed Poisson structure, with $\mathrm{rank}[E,O]=6$.

[proved] Test a local potential $V_d=\sum_i x_i^d/d$. On $x=B(a,b)^T$, $V_4=(a^2+b^2)^2/32$. But every component of $(I-P_6)\nabla V_4$ equals
$$
\sqrt6\,a(a^2-3b^2)/144 .
$$
This drives the common harmonic. After adding a common displacement $c\mathbf1$, the angular torque becomes $\sqrt6\,bc(3a^2-b^2)/4$. E gives the same torque there. Even on the larger four-dimensional plane $(B,DB)$ the quartic is rotation invariant when projected, and the cubic force outside it lies in the span of $\mathbf1,s$. At sixth order the H-only torque is already $ab(a^2-3b^2)(3a^2-b^2)/288$. See [polynomial checks](../data/phase361/local.csv).

[proved] More generally, invariance of the full local quartic under a linear orthogonal site rotation F requires $\sum_i x_i^3(Fx)_i=0$ identically. Each coefficient of $x_i^3x_j$ for distinct indices is $F_{ij}$, forcing F to vanish. This does not exclude other interactions or nonlinear conserved quantities.

## F. Spin and the charge test

[proved] Quantizing the scalar four-mode block gives one positive and one negative circular creator per frequency. At fixed unit charge the lower level has one state. Its partner of opposite circulation has the opposite charge. The higher band adds a different energy. Even though the block has eight real phase-space coordinates, a spin rotation commuting with energy and charge cannot act as a doublet on a one-dimensional level.

[proved] As a positive control attach an independent spin-half index to each circular creator. Then every creation flips both charge parity and the full-turn sign, recovering $(-1)^{2j}=(-1)^q$ on their Fock space. Neutral scalar spectators preserve this relation. A single neutral spin-half excitation in the remaining modes violates it at $q=0$, and the scalar charged branch itself violates it at $q=1$. The parity rule therefore requires an assignment of spin and charge across all modes. The added index is the missing assumption.

## G. Energy and interaction strength

[proved] [Direct integrations](../data/phase361/orbits.csv) start from $x=B_1,p=\sqrt7 B_2$ and sample 2,001 times over ten free periods. Use $H_0+V_d$ for degrees four and six, with either the full force or its H projection. Values are maximum absolute changes from the initial circulation and maximum position norm outside H, at relative tolerance $10^{-12}$.

| Dynamics | Outside H | Circulation change |
|---|---:|---:|
| Free, full | $3.69\,10^{-15}$ | $9.18\,10^{-12}$ |
| Quartic, projected | $3.44\,10^{-15}$ | $9.39\,10^{-12}$ |
| Quartic, full | 0.0021063 | 0.00004893 |
| Sixth, projected | $2.36\,10^{-15}$ | 0.00021861 |
| Sixth, full | 0.0004030 | 0.00021821 |

[interpretation] The common mode mediates a real change in the model's circulation. The full quartic energy range was below $4.2\times10^{-11}$. Changing graph stiffness to $\kappa$ gives squared frequencies $k_{\rm space}^2+m^2+\kappa l$ for eigenvalue l. Even the ratio of H and R gaps depends on inputs. A collective potential proportional to $(x^Tx)^2$ preserves E for arbitrary coefficient. Its local counterpart breaks E. Neither the interaction law nor its strength follows from degeneracy. Coupling an external probe to $g f^\dagger iEf$ leaves g free including zero. No calibrated mass, electric flux or fine-structure constant follows.

## H. Decision and reproducibility

[interpretation] **Retain a conditional shared harmonic circulation. Reject the proposed derivation of the Phase 360 spin doublet from these harmonics alone.** The field extension supports an exact linear symmetry for the aligned warp. The original signed observations, full local interaction and same-charge spin multiplicity each fail a separate test. The next physical test is to compute the actual fluctuation dynamics around the induced core from its field action, including the common mode, and ask whether its interaction conserves E. A projection onto H would conceal the failure found here.

[interpretation] Run `python -B scripts/phase361.py` from the repository root with the archived inputs. Exact checks use SymPy. The phase experiment uses symmetric diagonalization. DOP853 runs at relative tolerances $10^{-9},10^{-12}$ and absolute tolerances one hundred times smaller agree on both orbit diagnostics within $10^{-7}$. The extended-generator and obstruction tests were exploratory additions after the registered phase experiment.
