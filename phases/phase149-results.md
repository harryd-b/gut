# Phase 149 | Can waiting defeat the charge distinction?

Unrefereed. [Plan](phase149-plan.md) · [Clock audit](phase149-audit.md) ·
[Conditional proof](phase149-proof.md) · [Response derivation](phase149-response.md)

**Decision.** The observer's operation set is underdetermined. The
vacuum and individual window clocks alone do not select it. Under
the modular flow of the generated window algebra M, the Phase 148
distinction survives. Under the modular flow of the exterior commutant
N, two distinct clock settings suffice for two windows in the ideal
current model. The latter is a conditional mathematical reachability
result. It does not derive a transition mechanism or decay time.

## What changes with the clock?

The target is to move the left integrated reading from 3/8 to 1/8
at fixed total charge and calibration. The extended plateau detector
can see this change. A device confined to a single window does not
automatically have that detector.

| Effective controls available at the reference time | Result |
|---|---|
| M at one instant, or its own modular translates | Plateau protected. Every translated operation is still in M. |
| M at all times of the N clock | Generated algebra equals N by cyclicity and the vacuum-preserving expectation argument. |
| M at any two distinct N times, two windows | The two real current spaces span the missing transfer direction. Even a bounded positive time range suffices. |
| Three windows in the same model | At most three equally spaced settings with nonzero step suffice for the algebraic span. Recheck calibration separately. |
| M at multiples of a nonzero N step | The first two samples suffice for two windows. No evidence identifies this step with the carrier clock. |
| Independent local interval clocks | Their images remain inside the individual algebras. |
| Actual common half-line dilation | Moves the regions themselves. It generally fails fixed exterior neutrality. |
| Registered physical controls | Neither access to the N clock nor a mandatory restriction to M was derived. |

The full-group result is independent of the current spectrum. The
stronger finite result uses the current's half-derivative norm, one
independent gap constant for two windows, and the no-eigenvector
argument in the proof. The latter and the new response formula warrant
independent mathematical review. Failure of that spectral step would
leave the all-time argument and the existence of arbitrarily small
nonexceptional delays intact.

## A finite witness and a limit on its interpretation

The [development](../data/phase149/dev_response.csv) and
[withheld](../data/phase149/fresh_response.csv) tests use a unit-integral
bump in the left window as an intervention. Entries are additive changes
of the plateau mean for unit control amplitude. They are signed
displacements, not probabilities or shares of a positive distribution.

| Window radius | Modular delay | Change |
|---:|---:|---:|
| 0.10 | 0 | 0 within precision |
| 0.10 | +0.25 | −1.22300837 |
| 0.10 | −0.25 | +1.72774547 |
| 0.125 | +0.375 | −1.40677219 |
| 0.125 | −0.375 | +1.13063244 |
| 0.125 | +0.875 | −0.43646579 |
| 0.125 | −0.875 | +0.34207371 |

For example, at radius 0.10 and delay +0.25, scaling by 0.204414
approximately shifts the plateau by −1/4. Probe 0 lies in the exterior
here, so it remains unchanged. This first operation need not reproduce
the final field. The residual lies in the original window space.
A second Weyl factor realizes it in the closed space and can be
scheduled first. Smooth controls approximate the full vector, and
can match finitely many linear detector readings exactly. Their
intermediate profiles need not be monotone or smooth under the flow.
In particular, no constant intermediate E1 law is asserted beyond
its smooth domain. The endpoints have the same rates as in Phase 148.
At the larger radius the old calibration overlaps the windows and
its intermediate preservation has not been established.

The optimized norm cost of the delayed part for a fixed transfer
diverges as the delay tends to zero. This statement concerns the
two-setting protocol. No budget or conversion to seconds is given.
An available modular automorphism, a laboratory Hamiltonian and an
observer able to combine its controls are three separate assumptions.

## The actual carrier sample

In log coordinates the half-line flow moves both centres by −2 pi s.
For a continuous parameter range of duration D the two swept intervals
overlap when 2 pi D > 0.70−2r. At equality the touching-point closure
of [148](phase148-access.md) applies. Future shifts to the left can
eventually cover the original gap. Individual moved probes can then
act inside the original exterior. This fails the same fixed-support
test even if the final product is neutral. Passive transport of both
state and detector changes no pairing.

The O generator [0] gives L=3.057141839 approximately. Actual discrete
half-line shifts by nL leave positive gaps since L exceeds the entire
span 0.70+2r. Compact plateau transitions fit in the unused gaps and
the sampled translates cannot transfer charge between the original
windows. This orbit retains an open gap as required by
[103](phase103-JOIN3c-census-closed.md). The all-real dilation orbit
fills the half-line. Its complementary arc is open. If a separate
circle construction fills the circle up to isolated endpoints, do
not use faithfulness there. Applying the same numeric parameter
−L/(2 pi) to the N clock instead gives +1.57292033 for the development
bump. This difference is precisely why matching scales does not
identify the flows. No motion of the measured base was established.

## Verification

* In the Hilbert–Schmidt representation the first matrix algebra acting
  on the faithful square-root density spans 4 of 16 complex dimensions.
  The product state leaves it invariant. The correlated diagonal
  control gives dimension 8 at each tested nonzero delay. The second
  factor carries only diagonal phases. Thus correlation by itself
  does not explain the all-time theorem.
* Both plateau shapes reproduced the initial and final means for both
  compensators, including inverse and passive-translation checks.
  Under N their difference is an exterior test, so their shift is
  identical exactly. The spectral code computes the common functional.
* A pre-freeze endpoint ansatz failed the zero-time test and was
  discarded as documented in the derivation. After freezing at bedaf4c,
  all 16 final numerical rows passed, including both zero controls and
  14 nonzero responses. Maximum scaled method gap below 3.34e−15,
  last refinement below 1.35e−14, cutoff change below 1.50e−18,
  first-moment disagreement below 3.07e−14. These are consistency
  checks, not certified accuracy or independent experimental data.
* A subsequent [resolvent check](../data/phase149/resolvent.csv)
  directly integrated the off-real solution at spectral parameter i
  using gap orders 64,128,256. Its discrepancy from the weighted
  spectral integral stayed below 3.81e−14. A clean checkout at
  d81d2d5 reproduced all seven CSVs byte for byte in a new directory.

From the repository root with the Phase 148 Python environment

```powershell
$env:OPENBLAS_NUM_THREADS="1"
$env:OMP_NUM_THREADS="1"
python -B scripts/phase149_response.py dev data/phase149
python -B scripts/phase149_response.py fresh data/phase149
python -B scripts/phase149_resolvent.py data/phase149
```

## Next discriminator

Which clock transports a local intervention relative to an independently
retained detector? Specify a reference outside the moving apparatus,
a source-independent switching rule and the resources supplied for
each intervention. Ask whether the model predicts a nonzero change
with a fixed exterior, or only translates the entire experiment.
Do not choose N because it permits transfer, or M because it protects
the charge. The [147 coupling](phase147-results.md) is still missing.
Nothing here identifies a particle species or establishes emergent
four-dimensional locality.
