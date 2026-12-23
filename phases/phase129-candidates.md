# Phase 129 — Which physical quantity could carry E7?

23 December 2026 · Unrefereed · [Criteria](phase129-registration.md)

Use Kᵢⱼ = I([cᵢ],[cⱼ]) in integral units. Raw E7 is QᵢQⱼKᵢⱼ. Distinguish charge rescaling from reversing a path. A candidate needs a physical assignment of paths to classes and a reason to see the signed sum rather than one crossing. No assignment to observed elementary particles was found.

| Candidate | What passes or fails |
|---|---|
| Scattering | A cross section cannot equal signed K because it is nonnegative. A complex amplitude can carry a sign, but [scattering kinematics](https://pdg.lbl.gov/2010/reviews/rpp2010-rev-kinematics.pdf) and states matter. No scattering operator, asymptotic state identification or proof of invariance under path deformation is supplied. A topological contribution remains possible. |
| Berry phase | A geometric phase is a holonomy. A contractible loop enclosing nonzero Berry curvature can have a nontrivial phase even though its homology vanishes. For a fixed source, a flat Abelian connection gives a character of homology. The extra requirement that the source itself labels the intersection-dual character remains. |
| Aharonov–Bohm | A winding n around inaccessible flux Φ gives exp(i qΦn/ℏ) in the chosen orientation. It provides reversal, additivity and a tunable scale. On a punctured plane this is winding about a source, not the intrinsic intersection pairing of two closed surface cycles. A fixed flux character alone cannot supply four independent genus-two probe directions. See [Tong on flux and phases](https://www.damtp.cam.ac.uk/user/tong/qhe/three.pdf). |
| Mixing | A three-by-three antisymmetric matrix has determinant zero, unlike a unitary mixing matrix. Mixing indexes two bases and entries also depend on phase convention. Neither the [CKM matrix](https://pdg.lbl.gov/2019/download/db2018r.pdf) nor its squared moduli can be directly equated to K. This says nothing about a future derived nonlinear map. |
| Gauge charges and loop operators | Ordinary scalar charge products are symmetric. A projective loop algebra can give exactly the required alternating commutator. [Gelca and Uribe](https://arxiv.org/pdf/1006.3252), especially the surface Heisenberg group on p. 12, use the integral homology intersection form. This is a mathematical precedent. It does not derive such a representation for the project's carriers. |

## A conditional bridge from inside the project

[Phase 105 E6](phase105-entry6-joint-arena.md) supplies one-parameter implementer lines for selected lifted axes. With commutator order chosen to give positive sign, a local commutator is exp(i ts QᵢQⱼ ε) with ε the local signed crossing. Reversing the convention conjugates all entries. [E7](phase105-entry7-class-crossing.md) sums over crossing double cosets. Multiplying the scalar commutators once per such coset gives

    Fᵢⱼ(t,s) = exp(i ts QᵢQⱼ Kᵢⱼ).

This uses centrality and the finite crossing sum. The mixed derivative of its argument at zero recovers the raw real value without a global phase lift. A constant measurement at one setting generally cannot. At Qᵢ = √(2π) qᵢ with integer qᵢ and t = s = 1, every reading is one. This is a particular unit/charge choice, not an assertion that all charges in the project are integral in these units.

Operational gap: the lines live in the chosen representation. No procedure generates exactly one representative of every crossing coset without already knowing the geometry. Multiplying precomputed crossings would re-encode the answer. Nor has a continuously tunable physical coupling or a coherent reference been derived. The winding-history phase of phase 119 depends on the difference of winding labels; it is not automatically this signed class sum.

## What can actually be tested next?

Given coherent access to two unitary operations U and V with UV = F VU, interfering the branches VU and UV returns ancilla expectations X = Re F and Y = Im F in that convention. A common global phase alone is unobservable; control of relative order is an extra resource. [The experimental authors](https://arxiv.org/pdf/2104.01180) demonstrate related braiding-phase measurements with an auxiliary qubit in a toric-code experiment. Their experiment does not measure our genus-two table. A finite-dimensional clock and shift model below tests the readout logic with the desired algebra explicitly supplied.
