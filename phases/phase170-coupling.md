# Phase 170 | Can the window geometry make its own weak link?

Supplementary test after comparing the two [spectra](phase170-derivation.md).
The positive control has a privileged end pair. There is a canonical
way to ask whether the same pair structure occurs starting with the
project's fixed gap vector, without fitting a chain.

Write H for the self-adjoint modular frequency generator on that
complex cyclic space and v0 for the normalized gap vector. Let M_j
be the j-th moment of 2 pi w in its spectral probability measure.
All odd moments vanish. The first two steps of orthogonalizing
v0, H v0, H^2 v0 give

    H v0 = b1 v1,                   b1^2 = M2,
    H v1 = b1 v0 + b2 v2,           b2^2 = M4/M2 - M2.

Indeed v1=H v0/b1 and the remainder in the second row is orthogonal
to both earlier vectors. Its norm gives b2. This construction is
unique up to phases, for this vector and tridiagonalization order.
The corresponding ratio for the comparison chain at its endpoint
is b2/b1=e. It is independent of the time calibration in both cases.

For the two-window gap, the Gaussian mixture derived in section 3
of the [proof](phase170-derivation.md) has mixing measure proportional
to T^(-1/2) times its original law. Conditional on T, 2 pi w is a
centered normal variable with variance V=2 pi^2/T. Thus

    M4 = 3 E[V^2] >= 3 E[V]^2 = 3 M2^2,
    b2/b1 = sqrt(M4/M2^2 - 1) >= sqrt(2).

In particular there is no approach to an isolated end pair by varying
the window separation, including limits of admissible cross ratios.
The gap signal can slow while its relative coupling to the next
orthogonal direction stays large. This conclusion does not require
the stronger two-channel completeness argument of Phase 150.

This chain is an exact change of basis in the probe's spectral space.
The sites are not measured positions. The ratio tests the specific
end-pair mechanism, not the strength of every real-space interaction.
It does not rule out bottlenecks farther along a chain, a different
state or different observable. The nonoscillatory return theorem
is a separate statement about this probe at every time.
