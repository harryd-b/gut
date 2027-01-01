# Phase 160 | Does the signed wave action survive gravity?

[Protocol](phase160-plan.md) · [Code](../scripts/phase160.py) ·
[Six kinematic tests](../data/phase160/scattering.csv)

## Scope of the test

The positive-frequency TT oscillators admit opposite phase rotations
in the free theory. If the associated additive number difference were
an ordinary unbroken electric charge, its asymptotic one-particle
values would obey the corresponding scattering selection rule.
This is the obstruction studied in
[No U(1) 'electric-magnetic' duality in Einstein gravity](https://arxiv.org/abs/2312.02351).
We reproduce a finite-momentum example. Gravitational duality and
Maxwell electric charge are distinct notions. The test asks whether
one can identify their putative generators.

Use asymptotically flat perturbative vacuum gravity. This is separate
from the periodic box used for the [159 event](phase159-event.md).
It also tests the Einstein subsector of the positive-a R+aR² model
of [157](phase157-results.md). On the regular branch the Einstein-frame
scalar can consistently be set to its zero minimum. The scalar kinetic
and potential vertices with gravitons each contain at least two scalar
legs. With no external scalar, including such vertices requires a closed
scalar cycle. There is no extra scalar contribution to cancel a pure
tensor tree amplitude. This reasoning does not cover unspecified
quantum completions or additional external charges.

## Why five waves suffice

Take two incoming positive-helicity gravitons and three outgoing
positive-helicity gravitons. In the all-outgoing convention the
incoming helicities reverse, so the amplitude is (--+++). With
D=+1 on each positive-helicity quantum, conservation would require
2=3. More generally, if its charge were any fixed q₊, this process
would force q₊=0. The helicity-reflected process forces q₋=0.
There is no requirement that helicity number itself be conserved
by ordinary gravity. Angular momentum is a different generator.

These tests use finite noncollinear momenta. Two incoming energies
are one each with directions ±(sin θ,0,cos θ). The outgoing spatial
vectors close an equilateral triangle or a right triangle proportional
to (3,0,0), (0,4,0), (−3,−4,0). Rescale their lengths to sum to two.
Use minus signs on incoming four-vectors. In signature (+---), put
s_ij=2 p_i·p_j. All cases passed the null and closure checks.

## Independent formulas

With negative-helicity labels 1,2 define the stripped Yang-Mills
partial A(order)=⟨12⟩⁴ divided by the cyclic product of angle brackets.
We compute the absolute value of

    s12 s34 A(12345) A(21435) + s13 s24 A(13245) A(31425).

This is the [five-point KLT relation, Bern Eq. 11](https://arxiv.org/pdf/gr-qc/0206071)
up to a common phase and gravitational coupling. The Yang-Mills
partials are a computational identity, not additional physical fields.
For the [Hodges determinant](https://arxiv.org/abs/1204.1930) use
Φ_ij=[ij]/⟨ij⟩ off diagonal. Fix its diagonal by Φ f=0 with
f_i=⟨i x⟩⟨i y⟩ for generic reference spinors. Delete a common triple
i,j,k of rows and columns. Multiply the remaining determinant by
⟨12⟩⁸/(⟨ij⟩⟨jk⟩⟨ki⟩)². Bracket sign conventions can affect the overall
phase. The two calculations share momenta and spinors. Compare
magnitudes over all 10 principal deletions and 120 KLT orderings per
case, retaining the original negative-helicity labels.

| Tilt in radians | Equilateral | 3:4:5 |
|---:|---:|---:|
| 0 | 108.0000 | 115.2000 |
| 0.31 | 110.5725 | 117.1796 |
| 0.73 | 121.5092 | 125.7008 |

Maximum relative discrepancy was below 2.7e−14. These are stripped
matrix elements in the specified momentum units, not probabilities,
rates or measured couplings. A single nonzero example violates the
proposed exact selection rule. This is an analytical model test,
not an experimental observation.

The current part of the [Weinberg–Witten theorem](https://doi.org/10.1016/0370-2693(80)90212-9)
also obstructs nonzero charge of a massless helicity-two particle
under a Lorentz-covariant conserved four-current with well-defined
physical matrix elements. This does not forbid a free helicity
generator built from polarization amplitudes, and does not settle
the charge of a massive nonperturbative defect. Neither argument
rules out a separate charge that vanishes on all free tensor waves.
