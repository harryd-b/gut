# Follow-up | Where does the angular power go?

Exploratory extension after deriving the [first-band result](phase142-analysis.md).
No change to the original gates. Let P_k here combine the two weights
+k and -k, k>=1. The disk Taylor expansion at each starting point gives

    ||P_k U_s F||^2 / ||F||^2 = a_k (1-q)^2 q^(k-1),
    q = tanh^2(s/2).

The constant a_k is the spatial mean of |h_(k-1)|^2 divided by the
spatial mean of |h_0|^2. The common factors 1/4 from unit velocity
and 1/2 from angular averaging cancel. A change of centred disk frame
only changes the coefficient phase. Assume F nonzero. There is no
angular constant in the expansion. By Parseval in angle, nonnegative
summation over positions and invariance of total norm under transport,

    sum_{k>=1} a_k q^(k-1) = 1/(1-q)^2,   0 <= q < 1.

Uniqueness of power series yields a_k=k. Thus the exact fraction in
each band for an initial harmonic one-form is

    p_k = k (1-q)^2 q^(k-1).

This is a global average, not a local law for each starting point.
It reproduces the [140](phase140-geometry.md) disk pattern via a
different argument. The mean angular index is (1+q)/(1-q)=cosh s.
Power above index K is q^K (1+K(1-q)). Every fixed finite set of
angular bands loses all power at large distance while the full norm
is conserved. Maintaining fixed fractional coverage requires a cutoff
growing on the order of exp(s). At any finite s>0 every positive
index has weight, including composites. No prime selection follows.

This law is for one specific sector and observable. The normalized
band powers discard the phases and the spatial pattern and therefore
cannot identify which nonzero harmonic form supplied the signal.
For an independent check compare reconstructed Fourier power at
distances 1 to 4, using all four forms, on the three control surfaces.
Include the unresolved tail analytically and report the full L1
discrepancy without using it to revise the registered decision.
