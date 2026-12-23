# Follow-up | A controlled local phase difference

This construction was prompted by the sign ties in the numerical
screen. It uses a deliberately prepared smooth gradient outside the
low triplet. It is an existence example on a finite distance window.

Choose a nonzero harmonic form and a point where its centred Taylor
coefficients h_0,h_1,h_2 are all nonzero. Such points exist. For
each index the spatial mean of its squared modulus is positive by
the [142 power calculation](phase142-angular.md). In analytic local
frames the squared moduli are real analytic, since the centred disk
changes are fractional linear and the form is analytic. Each
nonvanishing set is therefore open and dense. Rotating the form
through its Hodge dual multiplies all positive coefficients by a
common phase. Choose this initial form so the argument of B_11 is
not a multiple of pi/2. This is free real cohomology, with the same
periods used for both subsequent preparations.

Take a polar ball about this marked point within its injectivity
radius. In a closed annulus strictly inside it set the potential

    f(s,theta) = 2 Re[ i t h_1 r(s)^2 exp(2i theta) / 4 ],
    r(s)=tanh(s/2),    0 < t < 1.

Multiply by a smooth cutoff equal to one on the annulus and supported
away from the centre and outer boundary. Extend by zero. Along the
rays df(v) is the radial derivative. Since (r^2)'=r(1-r^2), the
only affected positive coefficient for alpha +/- df on this annulus
is c_2, multiplied by 1 +/- i t. All local angular magnitudes at the
chosen point match. All global band powers match at every distance
by the [general result](phase143-analysis.md). Periods coincide.

The quartic product differs in phase by 4 arctan(t) in magnitude,
independent of s in the annulus. It survives overall sign. A reflection
with possible overall sign would require the sum of the two cubic
B_11 arguments to be zero modulo pi, excluded by construction.
Thus even with those identifications the angular profiles at this
point are distinct. Their separation angle is continuously tunable
across examples. Varying t also changes the common total norm.

If desired add a second potential on a disjoint patch outside the
ball to both signed gradient contributions, taking alpha +/- d(f+g).
The fourth-moment witness of the analysis gives a nonzero cubic
coefficient in the amplitude of g, so one may avoid the finitely
many amplitudes making the fourth moments equal. This preserves
the annular test and precludes a global isometry and sign relating
the two fields. The fourth moment can still reflect amplitudes
elsewhere. This construction establishes neither local power
matching everywhere nor perpetual phase stability, dynamics that
select these preparations, or a physical particle label.
