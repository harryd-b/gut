# Phase 165 | Can the charged resonance carry a definite mass?

[Protocol](phase165-plan.md) and [derivation](phase165-derivation.md).
Conditional and unrefereed. No particle masses were fitted.

**The charged primary fails a finite-energy test if its line
translation is one physical null momentum and the entire state is
massive with a positive lower bound.** A different preparation at
identical charge passes the energy test for every imposed mass.
This separates an obstruction to one state from the unsolved choice
of dynamics for the sector.

## Where the energy and momentum would come from

| Candidate | Test | Outcome |
|---|---|---|
| [164](phase164-results.md) finite detector | Unitary continuous boost scaling | No nonzero finite dimensional null translation |
| Two-window modular spectrum | Positive energy or boost | Signed, unbounded below. A boost realization allows arbitrary mass |
| [156](phase156-derivation.md) translation and its conformal partner | Commutation and opposite scaling | Correct scaling, nonzero commutator |
| [134](phase134-bridge.md) inverse completion | Positive energy on the charged primary | Infinite mean for every positive input mass |
| Same completion, modified packet | Finite energy and invariant mass | Works for every input mass, selecting none |
| Added opposite copy | Commuting translations | Continuous invariant in 1+1, no sharp mass eigenstate |
| [161](phase161-results.md) classical charged solution | Boosted energy and momentum | Consistent under the added action, scale still free |

## Why the original charged state fails

Let x=E+p along one axis. A particle can approach x=0 at large
negative momentum even if massive. The critical quantity is how
much probability the state places there. For a lower mass bound m0,
the other null momentum must be at least m0^2/x. The original
primary has probability density 2 exp(-2x), nonzero at zero.
Its average inverse x is infinite. This rules out a finite mean
energy for that state under the stated identification, even allowing
further degrees of freedom and nonzero transverse momentum.

| Lower integration cutoff | Truncated inverse moment |
|---:|---:|
| 0.01 | 6.7094 |
| 0.0001 | 15.8804 |
| 0.000001 | 25.0903 |
| 0.00000001 | 34.3006 |

[Integration](../data/phase165/cutoffs.csv) agrees with the exact
exponential integral. The separate [matrix check](../data/phase165/algebra.csv)
at depths 32, 64 and 128 reproduces twice the harmonic sum within
1e-12. The conformal commutator on the primary has norm one at all
three depths. Neither problem disappears with resolution.

## A change of preparation at the same charge

Subtract the first normalized descendant from the primary and
normalize. Their amplitudes cancel at x=0. This removes the divergence
without changing charge. Using the additional rule y=m^2/x gives

| Assumed mass | Mean energy of the packet | Recovered invariant E^2-p^2 |
|---:|---:|---:|
| 0.5 | 0.875 | 0.25 |
| 1 | 1.250 | 1 |
| 2 | 2.750 | 4 |

All values are dimensionless. The [same packet](../data/phase165/packets.csv)
and boost law were used in each case. Only the added opposite
translation changed. The largest shell residual was below 1.5e-11.
This is a check on a construction that contains the answer as input.
An infinite mean does not make the original vector nonnormalizable
and does not establish that the electron is massless.

## Does pairing the directions solve it?

For two independent copies the [product primary](../data/phase165/doubled.csv)
has mean mass squared 0.25 and variance 0.1875. Its nonzero mean
cannot be read as one particle's mass squared. Even correlated
normalizable states cannot concentrate on a single mass hyperbola
with these translation operators. A change in dynamics could supply
a discrete component in the invariant spectrum. Merely changing
the state in this tensor product cannot.

## Where the classical model succeeds

Using both radial solutions from 161 and seven velocities from
-0.99 to 0.99, the [boosted stress check](../data/phase165/classical.csv)
gives E^2-p^2=M^2 to within 1e-11 in units of (|g| f)^2.
The finer profile yields M/(|g| f)=2.351886156. The calculation
uses Lorentz covariance and the previously computed stress balance.
It checks consistency, without independently deriving Lorentz symmetry
or quantizing the object. The target constraint, Maxwell field,
coupling and stiffness remain assumptions.

## Next discriminating question

Can an already derived interaction change the *joint translation
spectrum* while preserving the conserved charge? Require a specific
operator on a common state space before diagonalizing anything.
Test whether its invariant has a normalizable internal bound state
or stable threshold at nonzero mass as cutoffs are removed. A bound
state may move freely in its overall momentum. Keep its mass scale
and the existence of such a state as separate questions. If only
the added 161 action provides the required dynamics, label the test
as an extension and check its unrestricted stability first.

## Reproduction

From the repository root with Python, NumPy and SciPy run the
[checks](../scripts/phase165.py).

```powershell
$env:OPENBLAS_NUM_THREADS='1'
$env:OMP_NUM_THREADS='1'
python -B scripts/phase165.py data/phase165
```
