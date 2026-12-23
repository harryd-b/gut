# Phase 150 | A conditional minimum delay without an energy budget

Post-freeze extension. This bound applies only to the two-setting
endpoint protocol of [149](phase149-proof.md). It uses the proposed
[spectrum](phase150-spectrum.md). No positivity law for signed current
profiles has been derived. Here the imposed condition is that the
prepared rise has nonnegative derivative throughout each window at
the intermediate reference-time stage. Require the initial and target
rises to be monotone as well.

Let T be the final minus initial profile, with ell(T)=−q. Write
T=g+U_s f for the earlier and delayed compact-window controls or
their form limits. Functions g and f have zero individual component
integrals of their derivatives. Then

    ell(U_(−s) g) = ell(U_(−s) T),
    |ell(U_(−s) T)| ≥ q − |s| sqrt(m2) ||T||.

The second inequality is Cauchy–Schwarz and the generator-domain
bound on v. It is independent of the pulse bandwidth.

For g the corresponding upper bound uses the derivative of the
profile, viewed as redistribution of positive mass. With b_s as in
[150C](phase150-energy.md), the range of its primitive on either
window is at most

    D = 2 integral_0^infty [4 |Re(1/F)| + (4/sqrt(z)−2)|Im(1/F)|] dw.

Indeed on any y segment integrate the Fourier factor once by parts.
For tanh(y/2)/d(y) the sum of endpoint magnitudes and total variation
is at most 4 by monotonicity. For 1/d(y) the corresponding bound is
4/sqrt(z)−2. Divide by w and use |exp(2 pi i w s)−1| ≤ 2 pi w |s|.
In window j the derivative of g is the difference of two nonnegative
densities of identical mass Q_j. Thus |b_s(g)| ≤ D sum Q_j. No
pointwise upper bound on the densities is needed. This persists for
finite monotone limits by integration against the bounded primitive.

For a conservative analytic estimate write h=theta/2 and
p=1−(2/pi) asin(sin(theta/4)/sin(theta/2)).
The real Mehler integral has weight cos(t/2) divided by
pi sqrt(sin²(theta/2)−sin²(t/2)), of total mass one. Its upper
half in t carries mass p. Thus |F| ≥ Re F ≥ p cosh(hw).
Since tanh(pi w)/(pi w) ≤ 1 and sech(hw) ≤ 2 exp(−hw),

    D ≤ (2+4/sqrt(z)) pi/(p h),
    m2 ≤ 32 pi²/(p² h³).

For the symmetric endpoints centred at ±c move the two outer ramps
of [147](phase147-freeze.md) with the centres. Keep half-width W=0.075.
Then |T|≤q, its line support length is at most 2 sinh(c+W),
and integral |T'| dx=2q. The dimensionless logistic step slope
is at most 4: with t=|z_step|, u=2t/(1−t²), use
1/(1−t²)≤1+u/2 and (1+u/2)² exp(−u)≤1.
Consequently sup |T'| ≤ 4 q exp(c+W)/W. The current norm obeys
||T||² ≤ ||T||_L2 ||T'||_L2 /2 by Plancherel.

Combining, a necessary condition is

    |s| ≥ q / (D sum Q_j + sqrt(m2) ||T||).

Use the conservative upper estimates for the denominator. The two
outer windows have total initial mass 1/2. This excludes arbitrarily
fast exact transfer **in this restricted family** even allowing
unbounded energy. It does not show existence at the bound, cover
unrestricted multi-setting schedules, or establish that a physical
state must stay monotone. A classical positive profile imposed in
the interaction picture is extra input. No decay lifetime follows.
