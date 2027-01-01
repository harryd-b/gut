# Phase 285 | Two nonlinear outcomes near the unstable core

[Plan](phase285-plan.md) · [Radial mode](phase284-results.md) · [All 23 runs](../data/phase285/summary.csv) · [Cycles](../data/phase285/cycles.csv)

At the same winding and couplings, moving out along B's unstable direction produced damped oscillations around A. Moving in produced strong contraction and central redshift. The calculation establishes neither a final stationary state nor a horizon.

![Clocks and energy flow](../data/phase285/evolution.png)

## A. Initial data

Use the Phase 284 two-vector reduction, $s=1/4,\ w=3/4,\ \kappa=.19$. Recompute the lowest radial direction at growth rate .345076316 on 3600 log intervals. Set $\max|\delta F|=1$ and orient it to expand the half-winding radius. Add amplitudes $\pm .001$ and $\pm .00025$ to B with momenta zero. Roundoff aside, the opposite kicks have the same quadratic energy change. The sign labels refer to initial displacement, not velocity.

## B. Evolution and checks

Use $f=F-\pi,\ z=h/r^2,\ b=AN,\ p=f_t/b,\ v=z_t/b,\ q=(-f+\sin(2f)/2)/\pi$. With $J=z_r+2z/r$ the spherical equations are

$$
p_t=b(f_{rr}+2f_r/r)+b_r f_r-A[\sin(2f)+q_F(q/r^2+wz)]/r^2,
$$
$$
v_t=b(z_{rr}+2z_r/r-2z/r^2)+b_r J-A(q/r^2+z).
$$

At every RK4 stage solve

$$
T=r^2[f_r^2+p^2+w(J^2+v^2)],\quad
U=2\sin^2 f+[s q^2+w(q+r^2z)^2]/r^2,
$$
$$
(\log A)_r=\kappa T/r,\quad (rb)_r=A(1-\kappa U),\quad b_r=A(1-N-\kappa U)/r .
$$

Set $A(R)=1$ and impose regularity at zero. The equivalent mass constraint is $(AX)_r=A(T+U)$ with $X=r(1-N)/\kappa$. Compare $X(0\text{ time},r)-X(t,r)$ at a grid point just inside 4 with the time integral of outward flux $-2bNr^2(f_r p+wJv)$. Total mass proxy is $X(R)+s/R$ in units of $8\pi$ times the Phase 284 mass ratio. Fixed exterior data enforce total winding. Enclosed winding at the probe independently stayed within $2\times10^{-8}$ of unity on the accepted runs.

Use fourth-order centred spatial stencils with odd centre parity on $r=x+6(x-\arctan x)$, uniform step $1/n$ in x. For zoom runs sample uniformly in $x+.35[\tanh((x-.36)/.044)+\tanh(.36/.044)]$. Fixed outer walls at about 75 (zoom 70) and 243 (long runs) give round-trip times from the probe exceeding the recorded intervals for core-generated light signals. Long runs extend F beyond 80 by inverse square and hold h at its tail value. At n=160 changing the box and time step gives matching early growth and almost identical first oscillations. This test cannot exclude every boundary or constraint effect.

**Rejected endpoints.** The initial cumulative Simpson implementation of the mass constraint lost accuracy during contraction, including on the zoom grid. Nine inward endpoints are flagged in the summary. Their apparent early crossings are unreliable. The replacement uses local cubic quadrature for the lapse and rb and checks the mass constraint separately. For the accepted inward runs the largest absolute discrepancy in $1-N$ fell from .00103 to .000162 to .0000324 as n increased. At n=240 maximum fractional total mass drift was $4.3\times10^{-8}$ and the largest probe budget mismatch was $1.37\times10^{-7}$ in X. This change followed the failed trials.

## C. Early growth

Fit the field displacement near B's half-charge radius divided by its initial value to $\cosh(\gamma t)$ over $0\le t\le5$. The n=240 rates were **.344827 outward and .345431 inward** against .345076 from the linear equations. Both agree within 0.11%. The predicted delay from quartering the seed is $\log(4)/\gamma=4.017$ in the exponential regime. The inward threshold shifted by 4.006 at n=160.

Standard runs subtract B's discrete static acceleration to prevent an artificial seed. Without subtraction, unperturbed B drifted by .00000442 in sampled F by t=15 at n=160. The outward rate without subtraction was .344812 and the central clock at t=110 differed from the corrected run by .0000026. The accepted inward calculations use unsubtracted equations.

## D. Inward outcome

| n | First sampled N minimum below .01, time | Radius of minimum | Central clock at stop |
|---:|---:|---:|---:|
| 100 | 24.4750 | .49128 | .00001685 |
| 160 | 24.4875 | .49260 | .00001720 |
| 240 | 24.4896 | .49260 | .00001725 |

The half-charge radius shrank from about .3387 to .32046. The clock became extremely slow relative to infinity. The stopping threshold is a numerical choice. A trapped surface, singularity or eventual bounce remains unresolved in this slicing.

## E. Outward outcome

At n=160 the first complete peak-to-peak cycle and the last complete cycle before t=400 give

| Quantity | First | Last |
|---|---:|---:|
| Central clock range | .17247–.29693 | .21506–.28035 |
| Period | 23.70 | 17.40 |
| RMS profile distance to A | .06069 | .02804 |

The distance uses $\int_0^{r_*}r^2[(F-F_A)^2+w(z-z_A)^2]dr$ under a square root and then RMS over each cycle. A's clock is .25195. At n=100 the final cycle distance was .02807. The quarter seed also oscillated through t=110. These are finite-amplitude periods.

By t=400 the net loss inside $r_*=3.973$ was .00158040 in X, independently integrated flux .00158033. This is **71.8% of the static B–A mass gap** using $8\pi(M_B-M_A)$, not a fraction of total mass. The n=100 result was .00157880. Maximum relative total mass drift on the finer long run was $2.08\times10^{-7}$. Some flux reverses. Energy leaving this radius need not escape to infinity. The winding remains concentrated and oscillations persist.

## F. Implications and reproduction

B separates two observed behaviours on this one line through initial-data space. The radial model favours motion toward A on one side. There is no universal attractor proof. Both runs keep the supplied massless share and unit winding. No fine-structure constant has been derived. A direct next test is to resolve the two terms in the flux at several radii and compare the evolving oscillation frequency and harmonics with the massive propagation threshold. This would identify which degrees of freedom carry away energy. Spherical symmetry excludes transverse electromagnetic radiation.

Run from repository root with Node, Python, NumPy, SciPy and Matplotlib installed.

~~~powershell
$env:OPENBLAS_NUM_THREADS=1
python -B scripts/phase285run.py
~~~

For existing data run only scripts/phase285check.py. CSV names encode n, amplitude, raw flag (1 disables residual subtraction), steps per $1/n$ in time and grid variant. The suffix zoomalt selects the revised inward calculation. Seed JSON is regenerated locally.
