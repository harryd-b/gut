# Phase 324 | What fixes the electric current?

[Plan](phase324-plan.md) · [Calculation](../scripts/phase324.py) · [Tables](../data/phase324/)

**[interpretation] Winding gives a signed integer. The electromagnetic action decides whether that integer produces flux.** Even after fixing one unit of flux per winding, local changes to the current can drive the charged energy infimum arbitrarily low across models. Within each fixed member of the family we prove a positive classical floor.

![Enclosed flux and bounds for unit winding at fixed coupling](../data/phase324/flux.png)

## A. Remove the orientation assignment

[proved] Start with the [161](phase161-equations.md) unit map U, one fixed vacuum at spatial infinity and a separate canonical Maxwell field. Delete the source vertex. On a regular one-ended slice with no internal boundaries, integrating the source-free Gauss equation gives zero total flux for every smooth U. This includes nonzero winding and rotating initial data. No test below derives a Maxwell field from the metric. Additional ends, singularities and boundary charges would need separate treatment.

## B. Two conservation laws

[proved] For the round target $S^3$, pull back its oriented volume $\Omega$ normalised to integral one. The three-form $J_W=U^*(W\Omega)$ is closed off shell for any smooth W since target four-forms vanish. Its integral is $B\int W\Omega$ by the degree formula. Two normalised weights differ by an exact three-form on the sphere and therefore give identical totals. Full connected target isometry invariance forces a constant weight. Invariance only under rotations fixing the vacuum allows $W(u_0)$. Restricting the boundary vacuum alone does not require the bulk action to break the larger symmetry.

[proved] Independently the ungauged kinetic term gives $j^\mu=f_0^2(u_1\partial^\mu u_2-u_2\partial^\mu u_1)$ by varying the target azimuth. Its divergence vanishes by the symmetric equations of motion. A static texture and a rotating meridian distinguish these currents. This classification covers volume pullbacks and the selected Noether rotation, without asserting uniqueness among all possible actions.

## C. Which current produces flux?

[proved] Adding $-g\int A\wedge J_W$ gives the canonical Gauss source $gJ_W$. Replacing $J_W$ by $J_W+dP$ changes the action by $-g\int dA\wedge P$ up to a boundary term. This is a local electromagnetic interaction even though the total is conserved and unchanged. Gauging the rotation instead produces mechanical charge I. For the mixed control use precisely the [321](phase321-results.md) completion with spatial A and magnetic field zero on the initial slice. Only there do we use $Q=I+B/6$. We compare source prescriptions at equal map and normal velocity, solving for the required flux each time.

[interpretation] [Gauss integrals](../data/phase324/flux.csv) use the proper shell measure $4\pi r^2dr/\sqrt f$ and angular averages. The entries are fluxes through any sphere outside the matter support in canonical model units.

| Data | B | I | Free | Degree, g=1 | Rotation | Mixed |
|---|---:|---:|---:|---:|---:|---:|
| Rotating meridian | 0 | 1 | 0 | 0 | 1 | 1 |
| Retraced texture | 0 | 1/2 | 0 | 0 | 1/2 | 1/2 |
| Core | 1 | 1/2 | 0 | 1 | 1/2 | 2/3 |
| Reversed map | −1 | 1/2 | 0 | −1 | 1/2 | 1/3 |
| Both reversed | −1 | −1/2 | 0 | −1 | −1/2 | −2/3 |

## D. Zero degree can hide local fields

[proved] The meridian depends on just one spatial coordinate and has zero spatial volume pullback everywhere. For a hedgehog with radial angle F and angular sign s, the integrated density per radius is $-2s\sin^2(F)F'/\pi$. The retraced map takes F from zero to $\pi$ and back on $1<r<2$. The flux for unit degree coupling is −1 at radius 1.5 and zero outside radius 2. A vanishing monopole therefore permits a local electric field. The [323](phase323-results.md) dilute carrier remains electrically charged only in the controls that couple its rotation.

## E. Temporal warping

[proved] The spatial pullback integrates independently of the lapse N and frame rate w. For azimuth $s\phi+\psi(t)$ the normal rate is $(\dot\psi+sw)/N$ on the [318](phase318-results.md) slice, allowing a radius-dependent initial coordinate rate. We hold total mechanical I fixed across backgrounds by choosing the normal rate using the proper inertia. Holding coordinate rates fixed would generally change I. The angular integral tests the monopole only.

[interpretation] Both 1,001 and 2,001 radial nodes reproduce all totals within $10^{-8}$ on flat, static and both rotating backgrounds. The [clock scan](../data/phase324/clocks.csv) estimates the minimum of $N-r|w|$ as 1, 0.083271 and 0.021300 for flat, static and either twist respectively. At spin 1 it reaches −0.27214. This last control disables the energy argument below while preserving the degree identity. The minima are numerical estimates.

## F. Charge reversal

[proved] Reflecting the target azimuth reverses the angular degree. Independent initial velocities can preserve I. The mixed charge then changes from 2/3 to 1/3. Reversing both produces −2/3. In the pure degree model reversing B suffices. This sign operation alone establishes no microscopic antiparticle dynamics.

## G. What is quantised?

[proved] With fixed normalised W, no other sources and fixed nonzero g, flux belongs to $g\mathbb Z$. The rescaled control gives 0.37 per winding with unchanged topology. The argument fixes relative spacings and leaves the physical unit open. Even compact gauge invariance under a large time-circle gauge change of period $2\pi/e_*$ would require $g/e_*$ integral for all B in the pure vertex, since the phase changes by $2\pi gB/e_*$. That conditional check presupposes a fundamental unit and does not determine it. Classical I is continuous. The rotor quantisation of 321 is an additional hypothesis.

## H. A fixed-model bound and a counterexample to universality

[proved] Extend the [166](phase166-derivation.md) argument. Assume only the degree source, positive stiffness $f_0$, normalised nonnegative smooth W, integrable densities and vanishing surface terms. Let $F=\arccos u_0$ be distance from the vacuum. On a stationary slice with $b=\inf(N-|\mathrm{shift}|)>0$, the scalar and Maxwell momentum densities have norm at most their respective normal energies by the quadratic energy inequality. The metric-independent source vertex adds no stress. Thus the fixed-background Killing energy obeys

$$
H_K\ge b\int \tfrac12(f_0^2|DU|^2+|E|^2)dV
\ge b f_0\left|\int E\cdot DF\,dV\right|
=b f_0 |gB|\int_{S^3} F W\Omega .
$$

Here D is the spatial derivative. The distance is Lipschitz with $|DF|\le |DU|$ almost everywhere. The last step uses Gauss and the weighted degree identity. At constant weight, $f_0=1/(4\pi)$ and $|gB|=1$, the flat floor is 1/8. The estimated warped floors are 0.010409 static and 0.002663 for either twist. These are conservative inequalities for test fields, excluding the geometry's supporting stress.

[proved] Fix the same stiffness and coupling. Take integer $p\ge0$ and $W_p$ proportional to $[(1+u_0)/2]^p$, normalised to mean one. Under this weight $T=\sin^2(F/2)$ has beta density with parameters $3/2,p+3/2$, obtained by changing variables in $2\sin^2F\,dF/\pi$. Every finite p has positive mean distance. A shrinking lower bound alone would prove little, so construct unit-degree trial data $F=2\arctan(R/r)$ with zero normal velocity and radial Gauss field. Set $x=r/R$. The enclosed flux is $q_p(x)=\Pr(T\ge1/(1+x^2))$. In flat space direct integration gives

$$
H(R)=3R/8+C_p/R,\qquad
8\pi C_p=\int_0^\infty q_p(x)^2\,dx/x^2
\le \mathbb E\sqrt{T/(1-T)}
\le \sqrt{\frac{3/2}{p+1/2}} .
$$

The first inequality uses $q^2\le q$ and exchanges the positive integrals. The second uses concavity and the beta moment. Minimising over R gives $2\sqrt{3C_p/8}\to0$. On the regular tested geometries the same trials have zero momentum density. The radial, angular and electric energy factors $N\sqrt f$ and $N/\sqrt f$ are bounded, so the upper limit also holds there. Each p changes the action. This sequence is not an allowed decay in any one fixed theory.

| p | Flat lower bound | Flat trial energy | Trial radius R |
|---:|---:|---:|---:|
| 0 | 0.125000 | 0.217932 | 0.290576 |
| 100 | 0.017775 | 0.071452 | 0.095269 |
| 10,000 | 0.001796 | 0.022661 | 0.030215 |
| 1,000,000 | 0.000180 | 0.007166 | 0.009555 |

[interpretation] The [trial calculations](../data/phase324/bounds.csv) agree within relative tolerance $10^{-8}$ at 3,001 and 6,001 log-radius nodes. Charge moves out into the weak tail while the core shrinks. The floor precludes arbitrarily small classical energy at fixed current in the stated positive-energy regime. It proves neither existence of a minimiser nor a quantum particle pole. No electron mass, spin or fine-structure constant has been derived.

[conjecture] The next physical discriminator is whether the microscopic construction treats every target point equivalently before choosing the vacuum. If so, the round volume is selected within this class. Test the symmetry of the actual field-to-state map and its electromagnetic response independently. Even a unique density leaves the vertex strength open.

Run **python -B scripts/phase324.py** from the repository root with NumPy, SciPy and Matplotlib.
