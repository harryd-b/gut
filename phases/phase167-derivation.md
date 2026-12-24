# Phase 167 | Two-angle search with the electric field eliminated

[Plan](phase167-plan.md). Use the [161 model](phase161-equations.md)
in its dimensionless radius x and energy units |g| f. On a spatial
sphere write theta for polar angle, mu=cos(theta), phi for azimuth,
y=log x, and use the sphere average du=dmu/2 on [-1,1].

    U=(cos F, sin F sin G cos phi, sin F sin G sin phi, sin F cos G).

Both F and G depend on (y,theta). Take F even about the equator,
G-pi/2 odd. The azimuth fixes axial alignment. Reflection removes
translation along that axis and axial symmetry removes transverse
translation. The map tends to the reference F=pi at the origin and
F=0 at infinity, with G=theta there. Angular folds and changes
of sign of F are allowed. The radial-angle comparison of
[166](phase166-shells.md) alone cannot treat general F here.

## Energy and topology

Write s=sin G/sin theta, p(F)=-2 sin^2 F/pi. The dimensionless
charge density per dy du is the target volume pullback

    rho = p(F) s (F_y G_theta - F_theta G_y).

Every finite coefficient vector is homotopic to the reference by
scaling the coefficients to zero with the endpoints fixed. Thus
the total degree is one in the continuum, even for a folded map.
Numerical integration of rho checks that the grid resolves it.

    I2 = integral dy du x [F_y^2 + F_theta^2
                        + sin^2 F (G_y^2 + G_theta^2 + s^2)].

For an additional smooth single-valued azimuthal shift chi(y,theta)
the volume pullback is unchanged, since dF wedge dG wedge dchi
vanishes. The only extra term in I2 is the integral of
x sin^2 F sin^2 G (chi_y^2+chi_theta^2). Scaling chi to zero
lowers its nonzero contribution. This excludes stabilization by
such a free smooth twist. It says nothing about singular phase
charts with vortex winding or general azimuthal dependence.

Use free-space Coulomb boundary conditions. Expand 1/|x-x'| in
Legendre polynomials of the relative direction. Azimuthal averaging
gives P_l(mu) P_l(mu') for the angular factor. With
r_l(y)=integral rho P_l(mu) du and b_l=r_l exp(-y/2),

    IC = sum_l integral dy dy' b_l(y) b_l(y')
                      exp(-(l+1/2)|y-y'|).

Only even l survive. These are ordinary polynomial moments, so
there is no extra factor of 2l+1. For the sphere only l=0 remains,
and integrating the radial kernel by parts recovers integral q^2/x^2 dx.
The energy minimized is (I2+IC)/2. The field responds to every
iterate, including local negative densities. The absolute integral
of rho is a diagnostic only.

## Discretization

Expand the perturbation of F in sqrt(2l+1) P_l for even l starting
at zero and that of G in their theta derivatives divided by
sqrt(l(l+1)) starting at two. Radial functions are Gaussians of
width 0.85 times center spacing. The main centers span [-3,1].
Their fast decay fixes the asymptotic tails. A Cholesky change of
coordinates using the reference radial derivative and positive
weighted amplitude forms improves conditioning. All coefficients
are unrestricted. No penalty for departing from the sphere is added.

| Level | y range | Panels | Latitude nodes | Electric cutoff | Largest field l | Coefficients |
|---|---|---:|---:|---:|---:|---:|
| 0 | -7 to 5 | 240 | 32 | 16 | 4 | 35 |
| 1 | -8 to 6 | 420 | 48 | 24 | 6 | 63 |
| 2 | -9 to 7 | 640 | 64 | 32 | 8 | 99 |
| Check only | -10 to 8 | 1080 | 96 | 48 | unchanged | unchanged |

Each result is reevaluated on the next quadrature grid using the
same functions and coefficient transform. Use Gauss-Legendre in mu
and uniform log-radius step h. For the exponential convolution at a
node split the trapezoidal rule into two half-lines. Adding the two
one-sided Euler-Maclaurin errors for a=l+1/2 gives

    sum - integral = a h^2 b/6 - h^4 (a^3 b+3a b'')/360 + O(h^6).

Subtract these terms using the three-point second difference.
This fixed-l expansion assumes decaying smooth data and an infinite
grid. Finite endpoints and truncation in l are tested by refinement,
not by a rigorous error bound. Torch differentiates the discrete
functional. L-BFGS-B runs without coefficient bounds. The [script](../scripts/phase167.py)
checks an independent centered directional difference at each start.

The shape diagnostic is root mean squared Euclidean chord distance
between unit target vectors at matched points, averaged over du
and the normalized reference weight -F_ref,y dy/pi. It emphasizes
the core and can underweight distant structure. The virial residual
is I2-IC for the whole profile. Interpolation samples straight lines
in the two angles, with no interpretation as time evolution.

## Supplementary test of background dependence

After the main runs the [control](../scripts/phase167_control.py)
replaces the background by the analytic 161 trial with scale 0.6.
It uses 11, 15 and 19 Gaussian centers on [-4,2]. No fitted solution
enters these minimizations, even in the coefficient transform.
The 161 profile is evaluated only afterward for the shape diagnostic.
This changes the fixed tails as well as the interior approximation.
Both searches share the symmetry class, solver and Coulomb formula.
