# Phase 364 | Can event orientation supply the missing phase?

[Registration](phase364-plan.md) · [Calculation](../scripts/phase364.py) · [Previous test](phase363-results.md)

**[interpretation] The event correlations supply a canonical pair with the right sign. Their compact clock makes that pair oscillate. A momentum reversing under event reversal cannot be both nonzero and conserved on this clock alone.** A separate construction using two harmonic planes achieves exact exchange with no thirteenth coordinate, at the price of changing the interaction and the conserved generator. Neither result derives electric charge.

## A. Which orientation reverses?

[proved] Use the [354](phase354-results.md) matrices A, B and $C=X_{\rm sites}^TX_{\rm sites}J/\sqrt{18}$. Here $AB=C$, $[C/2,A]=B$ and $[C/2,B]=-A$. All [48 actions](../data/phase364/actions.csv) preserve C. On both A and B the action is the same sign $\sigma$. Exactly 24 have negative sign, including six of the twelve preserving the aligned seed. On the [355](phase355-results.md) projection $Z=cA+dB$, reversal therefore gives $(c,d)\mapsto(-c,-d)$. It commutes with the clock.

[interpretation] Along the negative circle this is a half-period shift. The order of events along the orbit is preserved. A choice of increasing modular parameter leaves the sign of the [363](phase363-results.md) circulation generator E unresolved. A reference state remains stationary under its own joint modular flow. The moving example here uses the sum of the two marginal generators from 355.

## B. A global clock obstruction

[proved] On any nonzero event circle let $\phi=\arg(c+id)$. An angle $\theta$ suitable for the 363 potential must transform to $-\theta$ modulo $2\pi$. A continuous lift on the parameter line must satisfy $\theta(\phi+\pi)=-\theta(\phi)+2\pi n$ with constant integer n. Applying this twice gives zero winding. A smooth lift after subtraction of $\pi n$ has only odd Fourier indices. It can move back and forth. It cannot count cycles monotonically. A nonzero differentiable local reading is possible away from turning points.

[proved] More decisively, any scalar P built only from the event moments and conserved along the free compact clock is constant around each such circle. If P is odd it must equal its own negative half a turn later. Thus P vanishes, also at the fixed point. This rules out a nontrivial odd conserved momentum on the event moment space, independently of coordinates. The argument applies to positive speed changes along the same circles. Other degrees of freedom need a separate test.

## C. The bracket of the event measurements

[proved] In the paired canonical realization of 355 use columns a,b and Poisson tensor $\Omega=J\oplus J$. For centered moments let $W=\langle ab^T\rangle$ and $Z=[-(W-W^T)J/2]_0$ with trace removed. Project $c=-\mathrm{tr}(ZA)/4$ and $d=-\mathrm{tr}(ZB)/4$. These are expectations of $b^TJAa/4$ and $b^TJBa/4$. Define
$$
X=2c,\quad Y=-2d,\qquad
h=\tfrac14\langle a^T(-JC)a+b^T(-JC)b\rangle .
$$
For quadratics with Hessians M,N the bracket Hessian is $M\Omega N-N\Omega M$. Direct matrix multiplication gives
$$
\{X,Y\}=h,\qquad \{X,h\}=Y,\qquad \{Y,h\}=-X.
$$
This is the induced bracket of second moments. It does not assert a constant operator commutator for X,Y. The quantity $k^2=h^2-X^2-Y^2$ commutes with all three. On the positive sheets $h>0,k>0$, set
$$
q=X\sqrt{\frac{2}{h+k}},\qquad p=Y\sqrt{\frac{2}{h+k}}.
$$
Exact differentiation gives $\{q,p\}=1$ and $h=k+(q^2+p^2)/2$. Both q and p reverse sign. At $X=Y=0$ the chart is smooth for $k>0$, unlike the polar angle.

[proved] For the [archived states](../data/phase364/states.csv) with marginal covariance $-CJ$ and cross block $tBJ$, $h=2$, $k=2\sqrt{1-t^2}$. The strong and exchanged states have $q=0$, $p=\mp1.1637219122$. The quarter-turn state has $q=1.1637219122$, $p=0$. The weak separable state already has nonzero p. The bracket therefore does not require entanglement in this example.

[interpretation] This result needs ordered cross moments in the two-system model. A single column paired with itself has symmetric W, and the compact delayed-copy test of 355 also gives no negative-plane projection. The rank-four linear crossing model of 363 does not supply independent access to these two legs.

## D. A canonical pair still feels a restoring force

[proved] Combine the event sheet with independent site positions x and momenta y as a diagnostic product space. Write $Q=y^TEx$, $K=I+L$ and $V_0(x)=\sum x_i^4/4$. Test the required potential directly with $\theta=q$ in dimensionless units. For
$$
H=\nu h+\tfrac12(y^Ty+x^TKx)+V_0(e^{-qE}x)
$$
the exact equations give
$$
\dot q=\nu p,\qquad \dot p=-\nu q-\dot Q,\qquad
\boxed{\frac{d}{dt}(p+Q)=-\nu q}.
$$
The interaction transfers circulation with the correct sign. The compact clock contributes a second torque. With $\nu=2\log 3$ the uncoupled generator gives the marginal rate of 355. Replacing $\nu h$ by $\nu p^2/2$ restores conservation exactly by removing the restoring term. This changes the Hamiltonian. Identifying q modulo a turn also requires care because $q^2$ is not periodic.

[proved] More generally, if the coupling vanishes with the site excitation and the zero field is invariant, conservation of an additive $P+Q$ at zero field requires P conserved by the event dynamics alone. Section B then rules out any nonzero odd P depending only on those moments. This argument leaves open mixed conserved quantities and clocks with extra information.

## E. A relative angle already in the twelve harmonics

[proved] Set $U=(h_2/\|h_2\|,h_1/\|h_1\|)$ from the [352 basis](../data/phase352/basis.csv), $V=\mathrm{diag}(s)U$ for the aligned seed and j the positive plane quarter-turn. Put $T=UjU^T$, $R=VjV^T$. The two planes are orthogonal with Laplacian eigenvalues 6 and 8. The aligned operations act on both by the same two-dimensional matrix of determinant $\sigma$. In complex coordinates $a=U^Tx,b=V^Tx$ (each real pair identified with one complex number), define
$$
\theta=\arg(a\bar b),\qquad F=(T-R)/2,\qquad P=y^TFx .
$$
For $ab\ne0$, $\theta$ and P reverse sign under the required transformations. With $E=T+R$, $\{\theta,P\}=1$, $\{\theta,Q\}=0$ and $\{Q,P\}=0$. Both momenta commute with the quadratic field Hamiltonian. Opposite initial rotations are possible and no particular drift rate is forced. The angle is undefined if either plane is empty, including the original H-only launch.

[proved] Unlike an independent rotor, P also moves x. Under $Q+P$, x rotates by $E+F$ while $\theta$ advances at unit rate. Therefore using only $e^{-\theta E}x$ leaves a derivative along F. At $\theta=0$ on $x=\mathbf1+(uI+v\,\mathrm{diag}(s))(2h_2+h_1)$ the [potential derivative](../data/phase364/relative.csv) is zero for $(u,v)=(1,1)$ but $96\sqrt3$ for $(1,2)$ and $-192\sqrt3$ for $(2,1)$. Equal amplitudes would give a false pass.

## F. Can a field-only interaction close the balance?

[proved] Replacing E inside the potential by $E+F$ cancels the derivative locally. A $2\pi$ change of angle then reverses both projected planes while leaving the others unchanged. For the [branch example](../data/phase364/cuts.csv) $x=\mathbf1+2h_2+\mathrm{diag}(s)2h_2$, two choices of the same angle give potentials 315 and 123. A single-valued interaction fails.

[proved] One can instead choose $P_H=y^TTx$ with the same unit bracket and integer rotation weights $G=E+T=2T+R$. This removes the branch ambiguity. At a vanishing partner amplitude the angle still has no limit. With H displacement $2h_2$ and common offset, approach along partner phases giving $\theta=0,\pi/2$. The limiting energies are 81 and 33. At vanishing H amplitude the corresponding partner-only example uses the seed offset and $\theta=0,\pi$, giving the same unequal limits. No continuous extension of this angle-only prescription exists there.

[proved] **Exploratory smooth control.** Take $w=a\bar b/\lambda$ for an arbitrary positive reference scale. Keep the perpendicular displacement $x_\perp$ unchanged and replace the two complex projections by
$$
a'=\bar w^2a,\qquad b'=\bar w b,\qquad
x'=x_\perp+Ua'+Vb'
$$
where U,V convert complex numbers back to real pairs. Under G the weights of $a,b,w$ are 2,1,1. Thus $x'$ is invariant. The positive potential $V_0(x')$ is polynomial and globally preserves $Q+P_H=2Q_H+Q_R$ with $Q_R=y^TRx$. It also respects the aligned reflections, which conjugate w. With $\lambda=\|2h_2+h_1\|^2$, the [aligned example](../data/phase364/smooth.csv) gives $\dot Q=256\sqrt3$ and $\dot P_H=-256\sqrt3$. All quantities here use the same twelve positions and momenta.

[interpretation] This construction demonstrates possible exchange without a thirteenth coordinate. It counts H twice and introduces a new scale and interaction. At $w=1$ the potential value agrees with the original. At half the reference displacement it changes from 43 to approximately 3.81, and for the H-only example from 83 to 3. The quadratic energy still confines the modes. This construction cannot be presented as a derivation of the original quartic or of an independent reservoir.

## G. Adversarial checks and numerical evolution

[proved] At $q=0$ the [two previous witnesses](../data/phase364/witnesses.csv) have site torques $-\sqrt3,64\sqrt3$. The moving interaction cancels both instantaneously. A finite-time test is necessary because the clock force initially vanishes. Use the [361](phase361-results.md) circular launch, $x=U_1,y=\sqrt7 U_2$, keeping all twelve modes. The [36 integrations](../data/phase364/orbits.csv) cover three event starts, two rates, three Hamiltonians and two tolerances. The table gives maximum absolute changes from initial values at $\nu=1$ and $q=p=0$ initially.

| Dynamics | Change in Q | Change in p + Q |
|---|---:|---:|
| Original quartic and independent compact clock | $4.89\times10^{-5}$ | $4.89\times10^{-5}$ |
| Moving quartic and compact clock | $4.89\times10^{-5}$ | $3.41\times10^{-5}$ |
| Moving quartic and free coordinate | $4.89\times10^{-5}$ | $5.68\times10^{-12}$ |

[proved] At the strong and exchanged starts the moving compact model gives maximum changes in $p+Q$ above 2.32 at both rates. The code integrates $\dot I=q$ separately. For the moving compact model the residual $\Delta(p+Q)+\nu I$ stays below $1.1\times10^{-11}$ on the tighter runs. This history integral checks the equation, not an instantaneous conserved momentum. Free controls conserve the sum to the same tolerance. Energy ranges stay below $4.4\times10^{-11}$ on the tighter runs.

## H. Decision and replication

**[interpretation] Event orientation supplies the required parity and a canonical bracket in the paired moment model. The inherited clock fails the additive conservation test.** The relative harmonic route supplies an alternative, with different charges and dynamics. The most useful next discriminator is whether the original field action admits any smooth correction to Q that cancels the leading quartic torque near the vacuum. A resonance in that equation could obstruct conservation even before considering an auxiliary clock.

[interpretation] Run `python -B scripts/phase364.py` from the repository root. Exact checks use SymPy. DOP853 samples 2,001 points over ten unperturbed H periods, with relative tolerances $10^{-9},10^{-12}$ and absolute tolerances one hundred times smaller. The two tolerances agree within the script's absolute and relative comparison bounds. The branch examples, smooth polynomial control and zero-field extension of the obstruction were exploratory. No physical charge unit, spin assignment, electromagnetic coupling or mass is inferred.
