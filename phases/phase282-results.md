# Revised Phase 282 | Can a self-consistent resonance select a coupling?

[Registered tests](phase282-plan.md) · [A–C audit](phase282-audit.md) · [Additional tests](phase282-extension.md) · [Tables](../data/phase282/)

**Decision [conditional numerical result].** The proposed selection test fails in a fixed-scale two-field extension. Three distinct long-range coefficients support self-consistent unit windings with positive radial stability estimates, the same vacuum mode frequencies, the same source norm, and the same independent massive scale. Gravitational backreaction still admits multiple couplings. These are different theories with different source overlaps. This is a counterexample to sufficiency of the tested conditions, not an impossibility theorem for a deeper theory.

![Static response, mass comparison and shooting through the turn in the gravitational branch](../data/phase282/selection.png)

The three mixed cases were specified in advance. The grey s=1 case is the one-field source control. The right panel shows exploratory continuation and two direct fixed-gravity solves. No observed coupling, particle mass or speed was used as a fitting target.

## A–C. What remains free

The [dependency audit](phase282-audit.md) separates earlier negative results from new premises. Phase 213 already found a scale similarity in the one-field theory. Here a fixed second pole breaks the similarity for a mixed source. The winding still has to specify **how strongly it excites each normal mode**. The mode frequencies and total squared overlap do not do that.

For a given current the two-vector Green function implies the static unit-source kernel $(s+(1-s)e^{-r})/(4\pi r)$. For extended sources it must be convolved with both densities. The unscreened coefficient is $\alpha_{\rm model}=s/(4\pi)$ in the chosen natural units. The long-distance charge is supplied by the interaction vertex. The calculation tests whether extra dynamical requirements rule out all but one such vertex.

## D. Self-consistent charged core

[Model assumption] Use the unit S³ field U of [161](phase161-equations.md) and its conserved degree current J. Add two canonically normalised vectors, massless A and massive B. In flat signature (+---), with vector field strengths F and H, take

$$
\mathcal L=\frac{f^2}{2}\partial U\cdot\partial U
-\frac14 F^2-\frac14 H^2+\frac{m^2}{2}B_\mu B^\mu
-J^\mu(\sqrt{s}A_\mu+\sqrt{1-s}B_\mu).
$$

Set $m=1$ as the mass unit, $4\pi f/m=1$ as a model choice, and the total squared coupling to one. The source orientation s is a parameter. No assertion identifies B with a known particle. The model fixes a background action and asks for a static nonlinear winding. A persistent time-periodic quantum state has not been constructed.

For the radial map $U=(\cos F,\hat r\sin F)$, F now denotes the profile. Write $q=1-(F-\sin F\cos F)/\pi$, $q_F=-2\sin^2F/\pi$. The massless electric flux is $\sqrt{s}\,q$. Write $B_0=\sqrt{1-s}\,V/(4\pi)$ and $p=-r^2V'=q+h$. With $y=\ln r$ and $u=F_y$, the coupled equations are

$$
F_y=u,\quad u_y=\sin(2F)+q_F(q+(1-s)h)/r^2-u,
\qquad V_y=-p/r,\quad h_y=-r^3 V .
$$

F runs from π to zero and the regular massive potential decays. We integrate the nonlinear equations together. The charge profile is not frozen. The Coulomb field follows from Gauss's law. At the inner radius impose the regular linear profile and $h=-r^3V/3$ to leading order. At the outer radius use $u=-2F$ and $p=r(1+r)V$. The source tail beyond this approximation is controlled by extending the domain.

The energy ratio $M/m=[I_2+sI_C+(1-s)I_Y]/(8\pi)$ uses

$$
I_2=\int(r^2 F'^2+2\sin^2 F)\,dr,\quad
I_C=\int q^2/r^2\,dr,\quad
I_Y=\int(p^2/r^2+r^2 V^2)\,dr=\int V\,dq .
$$

The energy counts each field once. R is the radius enclosing half the winding. The field-energy equality held within 7.4 × 10⁻¹¹. The two outer radii were 40 and 80. The one-field control reproduced the [161 radial solution](../data/phase161/radial.csv).

| Massless share s | Model long-range coefficient | R in inverse mass units | Core mass / massive pole | Radial lower-form estimate |
|---:|---:|---:|---:|---:|
| 0.25 | 0.019894 | 0.355286 | 0.163882 | 0.68748 |
| 0.50 | 0.039789 | 0.358545 | 0.171658 | 1.00458 |
| 0.75 | 0.059683 | 0.361874 | 0.179416 | 1.25871 |
| 1.00 | 0.079577 | 0.365275 | 0.187157 | 1.45907 |

[Core solutions](../data/phase282/cores.csv) · [Sampled profiles](../data/phase282/profiles.csv). The profiles change by much less than the coupling. The canonical electric flux changes with s while the integer degree remains one.

## E. Stability and binding checks

**Radial test [numerical].** For a compactly supported profile perturbation η the second variation, up to a positive factor, contains a positive massive-field response quadratic in $\delta q=q_F\eta$. Dropping it leaves the lower form $\int(r^2\eta'^2+W\eta^2)dr$ with

$$
W=2\cos(2F)+[s q_F^2+q_{FF}(q+(1-s)h)]/r^2 .
$$

Indeed the remaining massive second-order term comes from integrating $V\,d(q_{FF}\eta^2)$ by parts. With $\psi=\sqrt r\,\eta$ the test operator is $-\partial_y^2+1/4+W$ with Dirichlet cutoffs. The two fine-domain meshes differed by less than 5 × 10⁻⁶ in the lowest estimate. These are finite-grid estimates of a static lower form, not certified infinite-domain eigenvalues or oscillation frequencies.

**Dilation check.** Recompute the massive field under dilation. Its Fourier denominator gains the squared scale. Differentiating gives $I_2=sI_C+(1-s)(I_Y+2\int r^2V^2dr)$. Maximum relative virial discrepancy was 4.63 × 10⁻¹⁰.

**Nonspherical check [conditional derivation].** Apply the volume-preserving map $x\mapsto e^{tD}x$ for symmetric traceless D. By rotational averaging the gradient energy gains a coefficient $2/3$ at order $t^2\operatorname{tr}D^2$. The field kernel coefficient at momentum k is $-2z/3+8z^2/15$, where $z=k^2/(k^2+m_i^2)$. This uses the angular averages of $n^TD^2n$ and $(n^TDn)^2$, respectively $\operatorname{tr}D^2/3$ and $2\operatorname{tr}D^2/15$. The kernel coefficient is at least −5/24. Virial balance thus makes the total quadratic coefficient positive. These strains cover a restricted class of deformations.

**Separated fragments.** Discard the positive massive energy and apply the [166 degree bound](phase166-results.md) with massless charge $\sqrt{s}$. A genuine split of net degree one into separated nonzero integer degrees requires total absolute degree at least three. The mass floor is $3\sqrt{s}/8$ in these units. All sampled cores lie below it. Neutral radiation, other unit solutions and quantum decay remain open.

## F. Two observables, one undetermined input

Stationarity removes the profile derivative from the mass derivative along a smooth branch. Hence

$$
\frac{d(M/m)}{ds}=\frac{I_C-I_Y}{8\pi}>0.
$$

The Coulomb inverse exceeds the massive inverse on the same nonzero source by their Fourier kernels. Fresh solves displaced by 0.001 agreed with the derivative within 6 × 10⁻¹⁰. [Checks](../data/phase282/selection.csv). The mass ratio is a second conditional observable. It could calibrate s given the other assumptions, but using it as data would consume a prediction. No identification with a measured particle mass ratio is justified.

The [oscillator calculation](../data/phase282/modular.csv) holds the free state and its modular gaps fixed. At unit momentum and inverse temperature the three integrated responses are 0.625, 0.750 and 0.875. The current matrix elements distinguish the theories. The nonlinear solutions show that regularity and the tested stability requirements do not restore uniqueness.

## G. Three-dimensional computational architecture

[FFT implementation](../scripts/phase282space.py) · [16 grid tests](../data/phase282/space.csv). Use three periodic spatial axes, spacing a, nearest-neighbour Laplacian and the symbols $4\sum_i\sin^2(k_i a/2)/a^2+m_i^2$. A real FFT applies both inverse operators in $O(N\log N)$ time for N sites. Remove only the massless zero mode. A single core then includes a uniform compensating charge for the massless solve. Use a sheared density minus its displaced copy for an exactly neutral test.

The largest run used 128³ sites. We checked the lattice equations in real space, equality of gradient-plus-mass and source energies, reciprocity, and recovery of both weights from two Fourier components followed by prediction of the rest. Maximum relative equation error was 4.49 × 10⁻¹⁴. The response reconstruction tests the code, not the physical origin of the weights. A unit-determinant shear of 0.45 raised the estimated energy by 0.00499–0.00510 in every run, combining analytic continuum gradient scaling with periodic field energies. This is a finite-volume diagnostic.

The implementation solves the static fields of arbitrary supplied densities. For a fully dynamical calculation, evolve U on the unit sphere, monitor integer degree and discrete continuity, retain transverse vector data and the massive longitudinal degree, and propagate constraints alongside an independently refined outer boundary. Benchmark against the radial profiles and the affine test before interpreting relaxation or a lifetime. No unrestricted 3D nonlinear minimisation or time evolution was performed.

## H. Gravity and the strongest objections

[Supplement](phase282-extension.md) · [Fixed gravity](../data/phase282/gravity.csv) · [Continuation](../data/phase282/turn.csv) · [Two direct roots](../data/phase282/twins.csv)

We extended [169](phase169-equations.md) with $N=1-C$, $A=e^a$ and $\kappa=4\pi G f^2$. Define $U_0=2\sin^2 F+[s q^2+(1-s)p^2]/r^2$ and $P=(1-s)(rV/A)^2/N$. The massive potential equations become $V_y=-Ap/r$ and $h_y=-r^3 V/(AN)$. The Einstein equations give

$$
C_y=\kappa(Nu^2+U_0+P)-C,\quad a_y=\kappa(u^2+P/N).
$$

Replace the flat u equation by $u_y=[\sin(2F)+q_F(q+(1-s)h)/r^2]/N-[1+(C-\kappa U_0)/N]u$. Time is normalised at infinity. The mass term enters both constraints and cancels in the logarithmic derivative of AN. The s=1 control reproduced Phase 169. The mass integral agreed with the asymptotic extraction within 5.4 × 10⁻¹⁰ on the fixed runs.

At κ=0.05 all three mixed cases are regular. At κ=0.20 the s=0.50 and 0.75 solutions give central clock rates 0.32675 and 0.39941. The s=0.25 solve failed on both domains. We then used the inner lapse as a continuation parameter and solved for κ. The sampled branch turns near κ=0.19270. This explains the numerical difficulty locally. It cannot exclude disconnected branches.

**Exploratory result.** Starting on opposite sides of the turn and reinstating the very same fixed κ=0.19 and s=0.25 gives two static roots on both grids.

| Central clock / infinity | Half-charge radius | Mass ratio | Minimum N |
|---:|---:|---:|---:|
| 0.251953 | 0.355745 | 0.125644 | 0.255000 |
| 0.157454 | 0.338701 | 0.125731 | 0.187440 |

The masses differ by about 0.070%. Neither root has established dynamical stability. A lapse ratio is a metric observable, not a derivation of the thermal time hypothesis. A fold can restrict existence without selecting a unique electromagnetic coupling.

**What could overturn the conclusion?** A geometric derivation could forbid the added vector or fix its overlap with the winding current. A new quantisation or anomaly constraint could relate the source to the mode basis. Full fluctuation stability could exclude some branches. None follows from these calculations. The decisive missing input is a rule selecting the charged operator in the physical spectrum.

**Next experiment.** Test that rule in the original geometric construction. Derive a candidate normalised current from its algebra and a unit winding, then compute its current correlator and the massless residue independently of any static interaction calibration. Test uniqueness under allowed changes of operator and state. If only a relative spectrum is available, report non-identifiability. Separately test the two gravity roots with the constrained perturbation operator before calling either a particle.

### Reproduce

From the repository root with NumPy, SciPy and Matplotlib, run

~~~powershell
$env:OPENBLAS_NUM_THREADS=1
foreach ($stage in "core","space","gravity","turn","checks","plot") {
    python -B "scripts/phase282$stage.py"
    if ($LASTEXITCODE) { throw $stage }
}
~~~

Gravity prints the unresolved fixed-κ case. The turn script checks two mesh choices and both roots separately. All conclusions above are internal analytical or computational results and remain unrefereed.
