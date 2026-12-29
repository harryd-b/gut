# Phase 326 | Can one microscopic model induce both responses?

[Plan](phase326-plan.md) · [Code](../scripts/phase326.py) · [Tables](../data/phase326/) · [Information volume](phase325-results.md)

**[interpretation] A specific fermion extension produces both a signed change of occupation around a texture and a quadratic vacuum response to a connection.** A unit winding can have zero or one extra occupied level. The ratio of the two responses varies even on the unit plateau. The original modular populations do not inherit the filled-band result.

![A level crosses the chemical potential at fixed winding. The right panel varies microscopic inputs at fixed induced unit.](../data/phase326/response.png)

## A. What is added

[proved] A central phase at a site conjugates its density matrix to itself. In a product of the [307](phase307-results.md) local states there is no hopping on which a link phase can act. This implementation gives zero link response. It does not rule out other joint states.

[interpretation] Use the fully active pair of Clifford blocks. Write $G_a=I_2\otimes\Gamma_a$, $T_i=\sigma_i\otimes\Gamma_*$, with the ordered product from 325. These seven matrices anticommute pairwise and square to one. Retain the traceless local generator $-bU_aG_a$ with $b=\operatorname{atanh}q$. Add eight complex fermion orbitals per site, a periodic cubic lattice of unit spacing, conserved number and a unit external link phase. The on-site matrix and forward hopping are

$$
h_{xx}=-bU_a(x)G_a-(3w+s)G_0+A_0(x)I,\qquad
h_{x,x+i}=e^{iA_i(x)}(wG_0-ivT_i)/2 .
$$

Add the adjoint backward hop. Baseline $b=v=w=1$, $s=0$. The Wilson weight w selects a target axis and breaks the equivalence of lattice corners. The shift s is used only for the graph extension. These are choices. The Fock state has different local marginals from the original eight-state encoding. There is no bare Maxwell term, explicit winding source or fitted coupling. A random pure gauge change agrees with site conjugation to $10^{-12}$ in vacuum and texture tests.

## B. Charge measured by a scalar probe

[proved] At chemical potential zero, the derivative of the sum of negative energies under a uniform positive scalar shift counts occupied levels away from a crossing. Subtract the vacuum count $4n^3$. For the Gaussian Fock state proportional to $\exp(-\hat H)$ the corresponding derivative of the free energy uses $\sum_j(1+e^{E_j})^{-1}$. These are distinct preparations. A closed system constrained to fixed number cannot acquire net number by adiabatic evolution alone.

[interpretation] Sample a degree-one continuum hedgehog $(\cos F,\hat x\sin F)$ centred in the box with $F=\pi\,\mathrm{clip}[(1-r/R)/d,0,1]$ and $R=n/2$. At the origin set the vector part to zero. A smaller d widens the central plateau. Full diagonalisation gives the following [texture responses](../data/phase326/textures.csv).

| Sites per axis | Filled excess, d=1 | Filled excess, d=0.55 | Nearest level magnitude, d=0.55 | Modular excess, d=0.55 |
|---:|---:|---:|---:|---:|
| 5 | 0 | 1 | 0.037475 | 0.00025045 |
| 6 | 0 | 1 | 0.152926 | 0.00048398 |
| 7 | 0 | 1 | 0.186606 | 0.00066292 |

At side five [one level](../data/phase326/flow.csv) moves from −0.01142 at d=0.58 to +0.00973 at d=0.61. Its occupation changes while the continuum map retains its degree. These small boxes change physical texture size in lattice units. They do not establish a continuum limit or exclude charge locking for sufficiently smooth, large textures.

## C. Where the sign comes from

[proved] Conjugation by the Clifford matrix of a reflected component preserves that component and negates the other six. Hence reversing one vector component of U gives the negative of a unitary conjugate of h at zero external field. Reversing one kinetic matrix has the same effect. A texture confined to one target plane lacks at least one Clifford direction and has a symmetric spectrum. The finite plane test gives zero excess.

[interpretation] Reversing either winding or kinetic handedness changes +1 to −1 on sides five and six. With Wilson weight zero on the even side-six lattice the excess vanishes. Removing the Wilson term permits a staggered sign on one axis to reverse one kinetic direction without changing the on-site term. Together with spectral reflection this enforces zero asymmetry there. The extension includes handed transport and a number probe. No local law equating the number density with the signed volume has been established.

## D. Independent vacuum calculation

[proved] For constant vacuum, the Bloch vector is $D=(v\sin p_i,-b-s-w\sum_i(1-\cos p_i))$ in the kinetic and $G_0$ directions. Write $E=|D|$, $u=D/E$, and use primes for momentum shifted by k along z. Set $a=\partial_{p_x}D$. Each band has multiplicity four. Tracing the occupied and empty projectors $(1\mp u\cdot\Gamma)/2$ gives the positive magnitude of the scalar susceptibility and the transverse paramagnetic term

$$
S(k)=4\left\langle\frac{1-u\cdot u'}{E+E'}\right\rangle,\qquad
P(k)=4\left\langle\frac{(1+u\cdot u')a^2-2(u\cdot a)(u'\cdot a)}{E+E'}\right\rangle .
$$

The brackets denote a normalised Brillouin-zone integral. The scalar ground energy curvature is $-S$. The link curvature is $D_c-P(k)$ with contact term $D_c=-4\langle u\cdot\partial_{p_x}^2D\rangle$. Integration of a periodic derivative gives $D_c=P(0)$ in the bulk. On a finite torus a constant link can carry holonomy. Keep the actual contact term in the [finite difference test](../data/phase326/finite.csv). At side four and step 0.003 the link curvature is −0.05374668 versus −0.05374764 analytically. The scalar magnitude is 0.02259054 versus 0.02259053. The negative small-box curvature does not persist in the bulk calculation.

[interpretation] Divide S and $P(0)-P(k)$ by $4\sin^2(k/2)$. The [bulk grids](../data/phase326/bulk.csv) use 32 and 48 points per axis and momenta 0.2, 0.1 and 0.05, cancelling the leading quadratic error with the last two. The extrapolated electric and magnetic coefficients are 0.01546609 and 0.02125096. The independent small-frequency interband coefficient $\langle[a^2-(u\cdot a)^2]/E^3\rangle$ agrees with the electric limit within relative tolerance $2\times10^{-5}$. The grids agree within relative tolerance $10^{-4}$ plus $10^{-8}$ absolute. Promoting this probe to a field with only these quadratic terms would give speed $\sqrt{Z_B/Z_E}=1.17219$ in lattice units. This is a linear response calculation without a demonstrated dynamical photon.

## E. Modular populations and temporal warping

[proved] At modular inverse temperature one the vacuum number susceptibility is $8\langle f(E)[1-f(E)]\rangle>0$, where $f(E)=1/(1+e^E)$. Numerically it is 0.200938 per site. The static scalar response therefore has a constant term. A pure long-range Coulomb coefficient cannot be inferred for this preparation from the filled-band slope.

A positive lapse applied as $h\mapsto\sqrt N h\sqrt N$ preserves the positive and negative counts by invertible congruence. It can change the gap and modular populations. The [clock test](../data/phase326/clocks.csv) uses the [318](phase318-results.md) lapse. On side five the nearest magnitude falls from 0.037475 to 0.008319 and the modular excess changes from 0.00025045 to about −0.00000078. Both spin controls retain one extra filled level with nearest magnitude 0.008308.

[interpretation] The spin control adds the symmetrised orbital term from $w_{\rm frame}(x p_y-y p_x)$ using centred differences and a one-cell taper at the seam. It omits the spin connection and spatial metric deformation. This is a test of occupation under prescribed clocks, not a covariant gravity calculation. Bulk response coefficients are flat-space quantities.

## F. Twelve harmonics

[proved] Couple identical textures through the [235 graph](../scripts/phase235_core.py) with the added term $-L\otimes G_0/2$. Its eigenvalues give shifts s of 0, 2, 3 and 4 with multiplicities 1, 3, 2 and 6. For $s>b$, the translation-invariant kinetic plus Wilson and shift operator has gap at least s. The texture perturbation has norm b. Interpolating from zero texture term to either texture or vacuum cannot move an eigenvalue across zero. Thus all eleven relative modes contribute zero excess but still contribute vacuum polarisation. The side-six direct s=2 test confirms this. Without the graph term twelve identical independent copies multiply both the excess and the field curvature by twelve.

## G. Conditional ratio

[interpretation] For the filled-band control let g be the side-six excess in probe units. Combine it with the flat bulk $Z_E$ to form $g^2/(4\pi Z_E)$, the static Coulomb coefficient **if** the probe becomes dynamical with no other quadratic terms. It combines a finite texture and an infinite-volume vacuum estimate. No identification with a measured fine-structure constant is made.

| [Model](../data/phase326/ratios.csv) | g | Electric coefficient | Magnetic coefficient | Coulomb coefficient |
|---|---:|---:|---:|---:|
| Baseline wide core | 1 | 0.015466 | 0.021251 | 5.1453 |
| Linear profile | 0 | 0.015466 | 0.021251 | 0 |
| Wilson weight 0.6 | 1 | 0.028123 | 0.024338 | 2.8297 |
| Hopping 0.5 | 1 | 0.004835 | 0.004595 | 16.4598 |
| Contrast b=1.5 | 1 | 0.009045 | 0.012738 | 8.7977 |
| Twelve independent copies | 12 | 0.185593 | 0.255012 | 61.7435 |
| Twelve graph modes | 1 | 0.034603 | 0.049272 | 2.2997 |

## H. Decision

[proved] Multiplying the probe unit by three multiplies g by three and both curvatures by nine. The ratio is unchanged. Varying the microscopic transport at fixed local generator changes the ratio. Even dividing by the inferred propagation speed to express it in field-speed units leaves different values.

[interpretation] **The selection test fails.** No experimental comparison was made. The calculation distinguishes three separate issues. A microscopic law must select the occupation state, explain which textures remain on a charged branch, and fix the vacuum polarisation. None follows from the local volume alone.

[conjecture] Next hold the texture fixed while increasing the box, then widen it at fixed lattice spacing. Track the level crossing, spatial excess density and energy with the vacuum energy subtracted. Test whether a self-consistent energy minimum lies on the charged side before interpreting a level count as a particle.

Run **python -B scripts/phase326.py** from the repository root with NumPy, SciPy and Matplotlib. A single BLAS thread suffices. The largest dense spectrum uses 2,744 orbitals.
