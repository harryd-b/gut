# Phase 210 | Does the framework fix the electromagnetic coupling?

Planning only. Start from [209](phase209-results.md). Target the
dimensionless long-distance coupling $\alpha(0)$ between two physical
electron units. Distinguish this Thomson limit from a running or bare
parameter as in the [PDG review, section 10](https://pdg.lbl.gov/2013/reviews/rpp2013-rev-standard-model.pdf).
Use no empirical electromagnetic calibration to set a free parameter.

## 1. Define the observable before computing it

Take two disjoint cores of opposite winding. Subtract self energies and
isolate the electric term using sign reversal, separation scaling and
checks for other long-range interactions. Define

$$
\alpha_{\rm static}=\lim_{d\to\infty}
\frac{-d\,V_{+-}^{\rm electric}(d)}{\hbar c}.
$$

For a unit winding mapped to record charge $Q_*$, Phase 209 yields a
cross term $-Q_*^2/(2d)$ in its averaged translation mean when the
line coordinate is physical distance. Write $V=\lambda\hbar c\,P_{\rm cross}$
in this convention. The conditional target is $\lambda Q_*^2/2$.
Absorb any line-coordinate conversion into $\lambda$ exactly once.
Independently normalize energy by a propagating reference quantum at
wave number $k=1/d$ with energy $\hbar c/d$. Establish which mode,
clock and spatial ruler justify that comparison. A change of common
units must leave the ratio invariant.

## 2. Attempt to vary the result first

Trace [117](phase117-ZM1-round1-construction.md) and
[118](phase118-UNIT1-reconciliation.md). Translate both the charge
and the coefficient under $q=Q/\sqrt{2\pi}$. Distinguish the free
charge lattice radius from this fixed conversion. Check whether
degree one must occupy the first lattice site and whether the
[195](phase195-plan.md) fermionic rotation condition actually
constrains the same representation. Audit the older charge and spin
assumptions before using them simultaneously.

Seek two inequivalent assignments with identical adopted geometric,
modular, fusion, conservation and observation constraints and different
dimensionless interaction strengths. Vary the charge embedding and
relative energy normalization separately. Do not count a mere change
of current units or a rescaling of all energies and clocks. If an
ambiguity survives, report it explicitly and identify the missing
physical relation. Do not choose the branch closest to experiment.

## 3. Try to fix the ratio using existing dynamics

Test whether translated half-line modular generators act as physical
translations on a common spatial algebra. Require the same generator
normalization for the projected current and independent reference
wave. Check clock freedom against [186](phase186-results.md), and
check the plane projection assumption against slab composition and
support. An angular average of correlated views need not be a
physical Hamiltonian. Distinguish a sum over independent channels
from repeated observations of one state.

Compare with [161](phase161-equations.md) in rationalized natural units
where a canonical Maxwell field gives $g^2/(4\pi)$. This is a
convention check only. A free $g$ cannot determine the answer.
[208](phase208-results.md) found no independent photon after removal
of that field. A purely static result leaves the radiation and
quantum matching problems open.

## 4. Decision and independent checks

* If there is continuous freedom, exhibit it algebraically and verify
  two cases numerically. If a discrete ambiguity remains, list its
  origin. Either outcome rules out a unique prediction at this stage.
* If unique, freeze the expression, assumptions and theoretical errors
  in a commit before numerical comparison. Verify separation, units,
  smoothing, regulator and clock independence. Compare with a second
  observable only if it is independently derived.
* Establish whether the coefficient already includes vacuum screening
  in the long-distance limit. For a bare or finite-scale result require
  a derived spectrum, matching scale and running before comparing
  with $\alpha(0)$. Do not fit a scale or use a measured coupling as a
  boundary condition. An unexplained mismatch is a failed prediction.
* The experimental target has been seen and [195](phase195-plan.md)
  used recoil alpha as input. Exclude dependent outputs, magnetic
  moment fits and calibrated electron profiles. No search over special
  numbers or combinations of constants. Record all assumptions and
  distinguish conditional results from a physical prediction.
