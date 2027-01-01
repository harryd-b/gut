# Revised Phase 360 | Spin and charge of a shared resonance

[Registration](phase360-plan.md) · [Calculation](../scripts/phase360.py) · [Previous phase](phase359-results.md)

**[interpretation] The shared two-component oscillator has two ground states at each unit charge. They form a spin-half doublet under the candidate rotations. The original interval theory has one. Even after matching the first gap, the second gap disagrees. A conserved internal charge survives the interaction, but its electric interpretation fails the registered test.**

## A. What the earlier work supplies

[interpretation] The [117 extension](phase117-ZM1-round1-construction.md) adds a bilateral sector shift $U$ with $[q,U]=U$ to the neutral interval construction. We use its unit lattice convention and distinguish the [118 record units](phase118-UNIT1-reconciliation.md) $\sqrt{2\pi}\,q$ from electric flux. The [155](phase155-results.md) ground state has a full-turn sign in the chosen framing. [156–160](phase160-results.md) leave mass calibration, the metric and the identification of orientation with a particle or its conjugate unresolved.

[interpretation] [206](phase206-results.md) measures signed displacement. Phases 207–209 exposed the extra assumptions in a radial field and its energy. Phases 210–213 tested continuous coupling freedom, spin and self-consistency. [214](phase214-results.md) through [216](phase216-results.md) separate a spectral normalization from a Maxwell vertex. The [319](phase319-results.md) benchmark and 320–323 separate winding, rotation and energy cost. [324](phase324-results.md) removes the vertex and loses flux. The signed volume and fermionic extensions of 325–328 do not supply that vertex. [329](phase329-results.md) allows coherent neutral and charged histories under the same local laws.

[proved] The [353](phase353-results.md) quartets read one rank-four carrier. For the [355](phase355-results.md) silent partner $B$, $B^TJ=JB$ makes $JB$ skew, so $-a^TJBa=0$ identically. Taking $b=\pm a$ also gives zero. The [356](phase356-results.md) even and odd sectors have different central rotation signs and cannot mix by a continuous rotation commuting with that action. None of these candidates provides two independent equivalent copies. We add them explicitly below.

## B. A sharp classical energy bound

[proved] Use $Y=XJ$ from the twelve [125](phase125-results.md) rows, $\omega=\sqrt{18}$ and $m=Y^TY/\omega$. The positive metric satisfies $mJm=J$. For Poisson tensor $J\oplus J$ the moment $Q=-a^TJb$ generates $(b,-a)$ with period $2\pi$. Write $u=Ya,v=Yb$, $A=a^Tma,D=b^Tmb,S=a^Tmb,R=A+D$. Exact polynomial expansion gives the shared [359](phase359-results.md) Hamiltonian
$$
H=\omega R/2+\lambda H_4,\qquad
H_4=\tfrac14\sum_i(u_i^2+v_i^2)^2=R^2/2+(A-D)^2/4+S^2.
$$
[proved] Each site norm is invariant. In canonical coordinates $x=\sqrt m\,a,y=\sqrt m\,b$, $|Q|=|x^TJy|\le R/2$. For nonzero charge take $y=\mathrm{sgn}(Q)Jx$ and $|x|^2=|Q|$. All bounds saturate together. For $\lambda\ge0$ the exact minimum is $\omega|Q|+2\lambda Q^2$. The zero-charge minimum is the origin. Conservation and coercivity confine nearby fixed-charge low-energy data near the minimizing set. This finite system has continuous classical charge and no spatial localization test.

## C. Quantum spectrum at every occupation

[proved] Adopt canonical bosonic quantization with $\hbar=1$. Each leg has two modes. The transformed [353 axes](../data/phase353/axes.csv) are skew, complex linear and complex traceless, giving the spin action on the mode index with half-angle generators. Let $\mathbf L$ act on that index and $\mathbf T$ be the Schwinger spin on the leg index. With total occupation $N$,
$$
\widehat R=2(N+2),\quad \widehat A-\widehat D=4T_z,\quad
\widehat S=2T_x,\quad \widehat Q=i\sum_i(a_i^\dagger b_i-b_i^\dagger a_i)=-2T_y.
$$
Here $a_i,b_i$ now denote annihilators. Each site's two linear observables commute, so its fourth power expression is already Weyl ordered. For quadratic $f$ the second-order term in the Weyl product gives $W(f^2)=W(f)^2-\mathrm{tr}[(\Omega\,\mathrm{Hess}\,f)^2]/8$ with $\Omega=J\oplus J$. The corrections for $R,A-D,S$ squared are respectively 4, 4 and 1. Thus
$$
\widehat H=\omega(N+2)+\lambda[2(N+2)^2+4+4\mathbf T^2-\widehat Q^2].
$$

[proved] At $N=n$ the joint highest vectors are
$(a_1^\dagger b_2^\dagger-a_2^\dagger b_1^\dagger)^k(a_1^\dagger)^{n-2k}|0\rangle$
for $0\le k\le\lfloor n/2\rfloor$. The determinant is invariant under both groups. Each vector generates spins $(j,j)$ with $2j=n-2k$. These inequivalent subspaces exhaust the shell since $\sum_k(n-2k+1)^2=\binom{n+3}{3}$. Thus $q=-2j,-2j+2,\ldots,2j$ with multiplicity $2j+1$ per block. **Every state obeys $(-1)^{2j}=(-1)^q$.**

[proved] The least allowed $n=|q|$ forces $j=|q|/2$ and simultaneously minimizes both increasing terms for $\lambda\ge0$. Subtracting the vacuum gives
$$
\Delta E(q)=\omega|q|+\lambda(2q^2+10|q|),\qquad d(q)=|q|+1.
$$
The two signs have identical gaps. These are oscillator energies in the assumed clock.

## D. What creates one unit?

[proved] For $\sigma=\pm1$, $c^\dagger_{\sigma i}=(a_i^\dagger-i\sigma b_i^\dagger)/\sqrt2$ obeys $[Q,c^\dagger_{\sigma i}]=\sigma c^\dagger_{\sigma i}$. The pair transforms as a spinor. On aligned positive-charge states a positive creation costs $\omega+\lambda(4q+12)$. Its squared repeat on vacuum has norm squared 2. These are bosonic creators. A unitary scalar shift is impossible here since any unit shift reverses the central rotation sign, whereas a scalar preserves it.

[proved] Copy rotation commutes with the diagonal ten linear canonical generators because the two legs transform identically. The Hamiltonian commutes with compact rotations and the number clock. For the other six generators use complex pair creation and annihilation. A diagonal pair creator raises $N$ by two, hence its free commutator is $2\omega$ times itself. For example $\sum_{\ell=a,b}(\ell_1^\dagger)^2=2c^\dagger_{+1}c^\dagger_{-1}$ raises the aligned spin by one at fixed charge. The quartic gap then depends on $n,j$. The same linear dynamical closure fails for this interacting clock. No deformed boost law was assumed.

## E. A held-out sector comparison

[proved] Compare vacuum-subtracted [floors](../data/phase360/floors.csv) with the interval $q^2/2+N_{\rm int}$, whose oscillator vacuum is unique at each charge. Normalize only by the first gap.

| Absolute charge | Interval ratio | Free ratio | Shared ratio, $\lambda=1$ | Shared ground spin | Shared count |
|---|---:|---:|---:|---:|---:|
| 0 | 0 | 0 | 0 | 0 | 1 |
| 1 | 1 | 1 | 1 | 1/2 | 2 |
| 2 | 4 | 2 | 2.246265 | 1 | 3 |

[proved] Equality at two would require $2\omega+28\lambda=4(\omega+12\lambda)$, hence $\lambda=-\omega/10$, unbounded below. This rules out a charge-preserving equivalence of these ground sectors with one clock rescaling. It does not exclude different effective regimes or a larger theory. The interval shift costs $q+1/2$ between successive floors, and its spatial spin action is unspecified.

[interpretation] Supplying the profile $s q[p(y-h)-p(y)]$ to the old decoder returns $sq$ for all [90 controls](../data/phase360/assigned.csv), including $s=-1,2$. This tests the decoder only. Imposing equal charges on a tensor product and acting by $U\otimes c^\dagger_{+i}$ preserves that constraint, but introduces the identification and leaves two energy contributions unexplained.

## F. Transport and the detector

[proved] As an additional control, couple two sites $(a,b),(p,r)$ by $\kappa(\|a-p\|_m^2+\|b-r\|_m^2)/2$. Rotate the second pair by angle $\theta$ with the B convention. Direct Poisson differentiation gives
$$
\dot Q_1=-\dot Q_2=\left.\partial_\theta H_{\rm link}\right|_0
=\kappa(b^Tmp-a^Tmr).
$$
A twist therefore reads a signed transfer once the link exists. The isolated model supplies neither this spatial link nor $\kappa$.

[proved] With a prescribed temporal probe $H-A(t)gQ$, a charged creator acquires the relative Heisenberg factor $\exp[-i\sigma g\int A\,dt]$. The energy slope is $-gq$. A separately imposed rationalized Gauss law gives flux $gq$ and unit strength $g^2/(4\pi)$. The [source controls](../data/phase360/source.csv) vary $g=0,1/2,1,2$ at fixed isolated spectrum. Zero coupling retains the doublet and loses the signal. This is a response calculation with an assigned vertex.

## G. Adversarial checks

[proved] Reflecting the second leg reverses $Q$ while preserving the shared Hamiltonian. Reversing the interval lattice independently preserves its energies. A relative sign therefore needs a joint operation. Primitive period fixes the integer convention, leaving the flux normalization free. Separate nonlinear leg energies already fail conservation in 359. Conversely adding $\eta Q^2$ for $\eta>0$ preserves the rotation and vanishes on one active classical leg while moving every charged floor by $\eta q^2$. Thus the symmetry alone cannot select the gaps. The mismatch in E is specific to the registered family.

## H. Decision and reproduction

[interpretation] **Retain the conditional spin and charge relation. Reject identification with the original interval dynamics or a measured electron.** The extra carrier, shared interaction, quantization and spatial interpretation need independent justification. Exchange statistics, physical mass, electric flux and the fine-structure constant remain open. The next discriminating calculation would derive a link from actual overlapping observations and compare its twist derivative with the interval readout on the same histories, without assigning a profile proportional to charge.

[proved] Run `python -B scripts/phase360.py` from the repository root. The [matrix checks](../data/phase360/oscillator.csv) build the site operators directly at total cutoffs 8 and 10, retaining input shells through 4 and 6 respectively and checking all output rows. Four spare levels cover the quartic products. Diagnostic tags $0.113Q+0.017\mathbf L^2$ split the commuting labels for eigenvalue checks only. The largest recorded residual was below $2.6\times10^{-13}$. The all-level result follows from C independently of these finite tests.
