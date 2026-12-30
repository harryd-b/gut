# Phase 365 | Can the nonlinear field conserve a corrected charge?

[Registration](phase365-plan.md) · [Calculation](../scripts/phase365.py) · [Previous phase](phase364-results.md)

**[interpretation] No smooth higher-order correction can turn the Phase 361 circulation into an exact local first integral of the tested twelve-site quartic Hamiltonian.** A single standing wave obstructs the correction at degree four. In fact all 19 independent quadratic rotations fail. The four quadratic combinations that pass this order are energy-like and unchanged by event reversal. The result concerns this finite field model near its vacuum.

## A. A test independent of the correction ansatz

[proved] Keep the [361](phase361-results.md) full model with canonical positions x and momenta y,
$$
H_2=(y^Ty+x^TKx)/2,\quad K=I+L,\qquad H_4=\tfrac14\sum_i x_i^4 .
$$
Here L is the [235 graph Laplacian](../scripts/phase235_core.py). For a time-independent smooth invariant with Taylor terms $Q_j$ of degree j, the linear term vanishes by invertibility of the free flow generator. The equations at degrees two and four are
$$
\{Q_2,H_2\}=0,\qquad \{Q_4,H_2\}=-\{Q_2,H_4\}.
$$
A cubic correction cannot affect this equation. The average of the left side vanishes on any closed free orbit, and also on any torus with uniform initial phases preserved by the free flow. A nonzero average on the right is fatal even if every momentum and interband term in $Q_4$ is allowed. No terms of degree six or higher can change the fourth-degree equation.

## B. A single exact counterexample

[proved] Use the [364](phase364-results.md) notation $E=T+R$, with T rotating the eigenvalue-six plane and R its aligned partner inside the eigenvalue-eight band. Let $Q_2=y^TEx$. In the sorted site order take
$$
v=(3,3,-1,3,1,-3,1,-1,-3,1,-3,-1)^T.
$$
Since $Lv=8v$, the free displacement $v\cos(3t)$ returns after $2\pi/3$. Its nonlinear torque evaluated along that orbit is
$$
-(v^3)^TEv\cos^4(3t)=-16\sqrt3\cos^4(3t).
$$
The mean is $-6\sqrt3$. The integral is $-4\pi\sqrt3$. A single-valued correction must return to its starting value on that same free orbit. This contradiction proves the claim without estimating a long-time drift.

[proved] The same test excludes any nonzero R coefficient in $aT+bR$, including the weights $2T+R$ of the modified 364 potential when applied to the original Hamiltonian. For $u=2h_2+h_1$ from the [352 basis](../data/phase352/basis.csv), use independent phases in the standing waves with displacements $b u$ and $c v$. The [averaged torque coefficients](../data/phase365/torques.csv) of $b^2c^2$ are $16\sqrt3$ for T and $24\sqrt3$ for R. Thus retaining T alone also fails.

## C. All quadratic candidates in the twelve-site model

[proved] Solving the free quadratic bracket gives
$$
Q_2=y^TAx+\tfrac12(y^TBy+x^TKBx),\quad A^T=-A,\quad B^T=B,\quad [A,K]=[B,K]=0.
$$
The multiplicities 1, 3, 2, 6 give 19 skew and 31 symmetric parameters. Momentum reversal separates the two sets of constraints. Within each band l write $x_l=u_l\cos\phi_l+w_l\sin\phi_l$, $y_l=\omega_l(-u_l\sin\phi_l+w_l\cos\phi_l)$. Absorb $\omega_l$ into the unknown symmetric block. With entrywise $s_l=u_l^2+w_l^2$, put $d_l=2\sum_j s_j-s_l$. Direct averaging of the potential derivative gives rows proportional to
$$
\sum_l d_l\cdot[u_l(A_lu_l)+w_l(A_lw_l)],\quad
\sum_l d_l\cdot[u_l(B_lw_l)-w_l(B_lu_l)],
$$
where products outside parentheses are componentwise. The common factor is $3/8$. Using independent phases is a necessary test even for commensurate frequencies because the uniform measure is invariant.

[proved] The [320 exact test rows](../data/phase365/constraints.csv) and [nonzero determinant certificates](../data/phase365/minors.csv) give the following [lower bounds](../data/phase365/ranks.csv). The sampled vectors provide witnesses. Completeness follows from the dimension bounds and explicit surviving solutions.

| Bands tested cumulatively | Skew rank | Symmetric rank |
|---|---:|---:|
| All single bands separately | 18 | 27 |
| Add mixed bands 4 and 6 | 19 | 27 |
| All tests | 19 | 27 |

[proved] The four band energies span the remaining kernel. They actually pass degree four. In free complex variables a quartic monomial has frequency mismatch given by a signed sum of four of $1,\sqrt5,\sqrt7,3$. Linear independence of $1,\sqrt5,\sqrt7$ leaves only balanced pairs or three common frequencies against one frequency 3. The latter coefficient vanishes because a constant cubed is orthogonal to the eigenvalue-eight band. Balanced pairs commute with each band energy. For all other monomials the mismatch is nonzero, so dividing the forcing by its free derivative eigenvalue solves the equation. Higher orders are untested for these four combinations. Total energy is exact. Each band energy is even under every graph symmetry and cannot be the leading term of a nonzero event-odd charge.

## D. Why the two-mode test looked better

[proved] In the H-only projection the quartic is radial. Even keeping just the common and H bands gives a closed subsystem, since the functions constant within each of the three quartets form a three-dimensional algebra under pointwise multiplication. The common forcing of an H wave is cubic. At degree four the T torque in that subsystem is linear in the common amplitude times a cubic in H, with no zero frequency. The obstruction returns at degree six.

[proved] Set $z=4h_2+h_1$. Then $z^3=12\mathbf1+13z$. Write $c=\cos\tau$, $d=\cos3\tau$, and use the periodic trial curve
$$
x=\epsilon c z+\epsilon^3\left[\frac{13d}{224}z+
12\left(\frac c8+\frac d{248}\right)\mathbf1\right],\qquad
\dot\tau^2=7+\frac{39}4\epsilon^2,\quad y=\dot x .
$$
Direct substitution gives $\ddot x+Kx+x^3=O(\epsilon^5)$. Along this curve the order-four mean torque vanishes but the [degree-six coefficient](../data/phase365/sixth.csv) is
$$
\left\langle \frac{\sqrt3}{31}(1680c^6+11760c^4)\right\rangle
=\frac{4935\sqrt3}{31}.
$$
For any correction starting at degree four the difference between its derivative along the trial curve and its Hamiltonian derivative is $O(\epsilon^8)$, since its gradient is $O(\epsilon^3)$. Its actual derivative averages to zero by periodicity. The quadratic derivative along the true vector field has the nonzero mean above. Thus no such correction works even in this smaller system. Odd terms can be removed by averaging with simultaneous inversion of x and y. This is a finite-order obstruction, without assuming the trial curve is an exact nonlinear periodic solution.

## E. Compact time and nonuniform warping

[proved] In the [364 paired control](phase364-results.md) add the independent compact oscillator $\nu(q^2+p^2)/2$, with $\nu=1$ or $2\log 3$. The rotating potential $V_0(e^{-qE}x)$ has the same fourth-degree Taylor term as the bare potential. Its first change is degree five. Testing on the free zero-event subspace therefore preserves the entire site obstruction. The event oscillator energy is even. At rate one, degeneracy with the common mode allows two further quadratic mixing terms. With common displacement $\cos t$ at each site, an event coordinate $\cos t$ or $\sin t$ isolates each generator. The two mean derivatives have magnitude $12\langle\cos^4t\rangle=9/2$ in the [chosen normalization](../data/phase365/clock.csv), so both coefficients vanish. At the other rate there is no degeneracy. A free rotor instead has a zero frequency and the linear momentum term of 362. It changes the test.

[proved] Multiplying the entire vector field by a positive common lapse cannot change first integrals. For a stronger check take the frozen aligned rates $W=I+\delta D$, $|\delta|<1$, from 361 with D the first seed sign matrix. Use the same normal amplitudes $f=(K^{1/4}x+iK^{-1/4}y)/\sqrt2$ and generator $K^{1/4}WK^{1/4}$. In real coordinates $\dot x=Wy$, $\dot y=-K^{1/2}WK^{1/2}x$, hence $\ddot x=-(WK^{1/2})^2x$. E commutes with both K and W. Retain the local quartic in x. This combination is a conditional model.

[proved] For the aligned model use $a=2h_2+h_1$ and $w=(-2,1,1,-1,3,0,2,-3,-3,-1,3,0)^T$. Split each vector by $(I\pm D)/2$. In these two bases the matrices of K are respectively
$$
\begin{pmatrix}8&-1\\-1&8\end{pmatrix},\qquad
\begin{pmatrix}8&-3\\-1&6\end{pmatrix}.
$$
Their positive square roots have nonzero off-diagonals since each equals $(K+\sqrt{\det K}I)/\sqrt{\mathrm{tr}K+2\sqrt{\det K}}$ on its plane. Choose displacement eigenvectors of $WK^{1/2}$ with coefficients $(r_+,r_-)$ in the a plane and $(s_+,s_-)$ in the w plane. All components are nonzero. E kills the w plane. The mixed torque after independent phase averaging is proportional to the [exact overlap](../data/phase365/warp.csv)
$$
-8\sqrt3\,r_+^2s_+^2+24\sqrt3\,r_-^2s_-^2 .
$$
For $\delta\ne0$ the two a-plane eigenvectors have distinct squared component ratios. Indeed equal absolute ratios for the two distinct slopes would require equal diagonal entries, whereas multiplication by W scales equal positive diagonals differently. At least one choice therefore gives nonzero torque for any w-plane eigenvector. At zero contrast B applies. This excludes the proposed E for all fixed positive aligned two-rate choices. It does not classify all other generators for nonuniform clocks or cover time-dependent feedback.

## F. Remove the oscillation and measure what remains

[proved] On the R-band projection let $u=P_8x$, $w=P_8y/3$, $f(\phi)=-(u\cos\phi+w\sin\phi)^3\cdot E(u\cos\phi+w\sin\phi)$. An explicit correction is
$$
Q_4=\tfrac13\langle(\sin2\phi+\tfrac12\sin4\phi) f(\phi)\rangle .
$$
Under free evolution the phase shifts at speed 3. Integration by parts gives $\dot Q_4=\langle f\rangle-f(0)$ since only frequencies 0, 2 and 4 occur. Sixteen uniform samples integrate this polynomial exactly in exact arithmetic. This correction removes the oscillatory part on that band. The numerical integration retains the full nonlinear twelve-mode equations.

[interpretation] For launch $(x,y)=(\epsilon v,0)$ the [one-cycle tests](../data/phase365/cycles.csv) compare charge changes divided by $\epsilon^4$ to the straight line $-6\sqrt3\,t$. End values tend to $-4\pi\sqrt3\approx-21.76559$. The last columns measure maximum deviations from the line at 501 common times.

| Amplitude | Raw end | Corrected end | Raw deviation | Corrected deviation |
|---:|---:|---:|---:|---:|
| 0.1 | -21.5840 | -21.4026 | 2.5150 | 0.3630 |
| 0.025 | -21.7546 | -21.7432 | 2.3853 | 0.02235 |
| 0.00625 | -21.7649 | -21.7642 | 2.3771 | 0.00140 |

[interpretation] Halving amplitude reduces the corrected deviation by about four. It exposes the nonzero mean. This finite-time check does not imply unbounded secular growth at fixed amplitude.

## G. Adversarial scope

[proved] An aligned reversing operation changes the sign of the witness torque. Averaging mirror preparations would hide the failure. A single orbit suffices to refute a universal charge. Replacing K by $m^2I+\kappa L$ with positive offset and stiffness leaves the same standing vector and mean torque, changing its period to $2\pi/\sqrt{m^2+8\kappa}$. In contrast, a collective potential proportional to $(x^Tx)^2$ gives zero torque identically by skew symmetry. The projected H model, the collective potential and the changed field weights of 364 are separate dynamics.

## H. Decision and replication

**[interpretation] Close the smooth quadratic-leading circulation proposal for this local quartic.** Any surviving event-odd invariant near this vacuum must lack a nonzero quadratic leading term in the unwarped field model. The analysis does not exclude higher-leading charges, nonlocal functionals, topology away from the vacuum or an independently derived different action. No electric coupling is determined. A useful next test would derive the quartic tensor of the earlier coupled field action before assigning it the local site form. Its averaged torque on the standing wave is an immediate discriminator.

[interpretation] Run `python -B scripts/phase365.py` from the repository root. The exact constraints use seed 365 for integer vectors with an overflow bound and arbitrary-precision rank and minor tests. DOP853 uses relative tolerances $10^{-10},10^{-12}$ and absolute tolerances one hundred times smaller times the launch amplitude. Relative energy ranges were below $8\times10^{-12}$ in the tighter runs. The all-contrast proof extends the registered clock tests. The conclusions are conditional on the explicit Hamiltonians above.
