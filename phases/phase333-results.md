# Phase 333 | Hidden winding, local observables and gravity

[Plan](phase333-plan.md) · [Calculation](../scripts/phase333.py) · [Phase 332](phase332-results.md)

**[interpretation] The neutral one-factor solution moves when the other factors are released.** Nine zero-degree profiles lower its flat mass by 8.46%. Separately, an exactly invisible winding can gravitate, but the pure gradient model lets it shrink at arbitrarily low energy.

We use the smooth product of 332 with equal positive stiffness $f=1/(4\pi)$, no potential, unit vector couplings, a massless mean and unit-mass Proca fields on its orthogonal complement. The direct control replaces only the photon current by the degree current of $X_0$. Masses are dimensionless in the convention of 282. All radial factors use the same spatial hedgehog axis, so all product orders agree. The tests do not require a prescription for ordering noncommuting factors.

## A. Four invisible integers

[proved] With columns numbered from zero, the site degrees are $Sn$. The [four basis rows](../data/phase333/basis.csv) annihilate $S^T$ and their last four columns form an identity matrix. Since rank is seven, any integer solution is uniquely reconstructed from its last four entries. All have $n_0=0$. The first example is $e_2-e_4-e_5+e_7$.

For any based degree-one quaternion map U set $X_a=U^{n_a}$. Each site product is $U^{(Sn)_i}=1$ pointwise. Both photon sources and every massive source vanish. We set free fields to zero. This statement concerns this representative of the winding sector.

## B. Energy at zero readout

[proved] Choose $x=r/R$, $F=\pi(1-3x/2+x^3/2)$ inside the unit interval and zero beyond it. This compact profile is continuously differentiable at its edge. For angles $n_a F$, define $D=\sum_a(n_a x F_x)^2$ and $W=2\sum_a\sin^2(n_a F)$. Flat energy is

$$
M=\frac{R}{8\pi}\int_0^1(D+W)\,dx.
$$

The first basis row gives $M=0.396461R$. Every nonzero kernel winding admits this scaling. Positive gradient energy therefore has infimum zero in these sectors, unattained by a regular nonconstant configuration. A smooth cutoff gives the same scaling. This excludes a minimum along the dilation of these representatives. A dynamical singularity or absence of other local minima does not follow.

## C. Gravity with no site signal

[proved] On momentarily static spherical data in polar areal gauge set $N=1-C$, $g_{tt}=-A^2N$, $y=\ln x$. The constraints of 282 reduce to

$$
C_y=\kappa[(1-C)D+W]-C,\qquad (\ln A)_y=\kappa D.
$$

Regularity sets $C(0)=0$ in x coordinates and vacuum matching gives $A(1)=1$. Thus $M_{\rm ADM}=RC(1)/(8\pi\kappa)$ for positive coupling. The equations contain no R. Gravity retains the same mass scaling.

[interpretation] The [constraint integration](../data/phase333/hidden.csv) checks the surface mass against volume quadrature. Rows for radii 0.25, 1 and 4 use the exact rescaling of one solution per coupling.

| Gravity | Mass per radius | Peak C | Central lapse | Surface lapse |
|---:|---:|---:|---:|---:|
| 0 | 0.39646 | 0 | 1 | 1 |
| 0.01 | 0.37115 | 0.11268 | 0.86239 | 0.95222 |
| 0.025 | 0.33721 | 0.25936 | 0.69066 | 0.88776 |
| 0.05 | 0.28975 | 0.45720 | 0.47701 | 0.79743 |

## D. Local electric visibility

[proved] Add angles $(t,-t,-t)$ to factors $(4,6,10)$ with t vanishing at both ends. The twelve site angles become three copies of $3t$ and nine of $-t$. Every degree remains unchanged. Integrating outwards from the centre with $q(T)=1-(T-\sin(2T)/2)/\pi$ gives

$$
Q_{\rm mean}(r)=\frac{q(3t)+3q(-t)}4-1=-\frac{\sin^3(2t)}{2\pi},\qquad Q_{\rm direct}=0.
$$

In flat space $E_r=Q/(4\pi r^2)$. The mean prescription can therefore produce an internal electric field even with exactly zero exterior field in spherical symmetry. The two current choices give experimentally distinct predictions in principle for probes inside the texture.

## E. Allow the other harmonics to move

[proved] Write $G=S^TS/12$. The charged common column is orthogonal to the others. For a neutral core on column 1, each inactive relative equation instead acquires a term $G_{j1}q'(F)[q(F)+h]/r^2$ in its source, where h is the screened flux correction. All nine coefficients have magnitude 1/3. The photon contributes no first variation at zero background electric field under either prescription.

Set $c=\mathrm{sign}(G e_1)$. Since $Sc=4Se_1$, angles $F e_1+H(c-e_1)$ read out as $TSe_1$ with $T=F+3H$. The secondary factors have zero degree. Their sign-adjusted sources are each one third of the primary source. The two-profile equations thus solve all eleven collinear equations when satisfied. Equivalently the angles are $Te_1+H(c-4e_1)$, separating a changed visible profile and a kernel displacement.

[interpretation] [Boundary value results](../data/phase333/cores.csv) use continuation from weak mixing to the full equations and then turn on gravity. The radius is where $q(T)=1/2$, before screening.

| Gravity | Restricted mass | Relaxed mass | Peak abs H | Half radius | Central lapse |
|---:|---:|---:|---:|---:|---:|
| 0 | 0.156090 | 0.142878 | 0.16418 | 0.37893 | 1 |
| 0.05 | 0.145976 | 0.135063 | 0.15977 | 0.38380 | 0.83229 |
| 0.10 | 0.135534 | 0.126837 | 0.15626 | 0.38701 | 0.65858 |

The [radial check](../data/phase333/radial.csv) extends [284](phase284-results.md) with collective variables $(\delta F,3\delta H,\delta h/r^2)$ and live metric constraints. The eight remaining relative directions perpendicular to the secondary sign vector have Gram eigenvalues 0, 4/3 and 2 with multiplicities 3, 3 and 2. They have zero linear metric response. The common angle is separate. Around the charged solution the ten relative multiplicities are 4, 3 and 3. Unsourced free massive modes have positive quadratic energy.

For a site angle perturbation the mean prescription contributes curvature $[q'^2+q''\,\mathrm{flux}]/r^2$ before projection. For the charged background the direct prescription removes the photon curvature in relative directions, retaining the massive $q'^2$ contribution. On the relaxed neutral background it removes the common linear photon response. Both controls gave positive lowest quadratic forms in every tested block.

Using fixed endpoints at 0.0005 and 40 or 80 with 600 or 1200 log intervals, the collective minima changed by less than 0.1%. Other blocks showed up to about 2.5% domain sensitivity. Fine-grid collective minima at gravity 0.10 were 1.279 charged and 1.011 neutral in the weighted radial norm. These are curvature diagnostics. Nonradial perturbations, relative axis rotations and dynamical stability remain open.

## F. Does threefold symmetry select a fraction?

[proved] The perturbing site vector is fixed by the order-three permutation of 332. With $t=a x(1-x^2)^2\,25\sqrt5/16$ inside and zero outside, the peak angle a varies continuously while the same symmetry holds. The [17 amplitudes](../data/phase333/flux.csv) span zero to $\pi/4$. The largest enclosed magnitude in this family is $1/(2\pi)$ and the corresponding flat photon energy at unit radius is 0.00344946. This family neither selects a third nor bounds other families. It tests symmetry of the readout, without assuming equilibrium.

## G. Temporal warping

[proved] For the first basis row, integration gives $A(0)=\exp(-3\pi^2\kappa/2)$ in the polar slicing of C. Shrinking R leaves that central lapse fixed while the external compactness at any fixed exterior r falls as $RC(1)/r$. A deep central lapse alone cannot set a mass or size. The hidden data are evolving initial data, so the lapse depends on slicing. The stationary core calculation in E uses time normalised at infinity. Changing the core domain from $[10^{-4},40]$ to $[5\times10^{-5},80]$ changed masses, radii, peak H and metric diagnostics by less than 0.01%.

## H. Can we remove the kernel and predict alpha?

[proved] The vacuum and the configurations in B have identical site outputs and different energies. Quotienting by site equality discards gravitational information. Even the least Euclidean norm lift of $TSe_1$ is $T[e_1/2+(c-e_1)/6]$. At $T=\pi$ the first angle is $\pi/2$, so the hedgehog depends on direction at the origin. Pointwise linear elimination fails the regularity condition.

[interpretation] A photon term with coefficient Z and vertex g still permits $\alpha=g^2/(4\pi Z)$. Changing g with massive couplings fixed preserves the hidden examples and the balanced neutral solution, which have zero photon source. There is no determination of alpha here.

[conjecture] The next decisive test is to rotate secondary quaternion axes independently and compute the lowest angular variations with vector response. A negative mode would overturn the radial stability interpretation.

Run **python -B scripts/phase333.py** from the repository root with NumPy, SciPy, SymPy and the dependencies of Phase 332.
