# Phase 146D | Conditional predictions before fresh settings

Use [the audit](phase146-audit.md) and [mirror analysis](phase146-partner.md)
unchanged. No geometric instrument was derived. All numbers test the
assumed line model. No free gains, clock fitting or changes of polarity.

For the fresh half-widths a=0.375, b=0.75 use the registered unit bumps
and their real Fourier transforms A,B. With m=rho_C/(8 pi) predict

    V_a = integral A(w)^2 exp(pi w) m(w) dw
    V_b = integral B(w)^2 exp(−pi w) m(w) dw
    K = integral A(w) B(w) cos(w (0.625−delta)) m(w) dw
    r = K / sqrt(V_a V_b)

Both variances stay fixed. Predict r(+0.875) > r(0) > r(−0.875) > 0
because absolute separations are 0.25, 0.625, 1.5. Exchanging records
preserves each result. A deterministic local coherent source changes
none of these centred predictions. The matched mirror at aligned origins
uses delta=0. Other delays test the strictly weaker readout assumptions.

Compare with direct quadrature of the line kernels, using the [145
method](phase145-results.md). The optional time grid in the spectral
routine leaves its defaults unchanged. At each order add the absolute
method gap, larger last change and 1.55e−12 continuous tail allowance
for each constituent. Use opposite interval endpoints of numerator
and variances for the ratio envelope. Apply the registered distinction
threshold to pairs, summing both envelopes. This is a refinement
diagnostic, not a rigorous bound on quadrature error.
