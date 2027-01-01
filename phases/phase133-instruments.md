# Phase 133B - An arbitrary-order detector in the marked current algebra

23 December 2026 | Conditional derivation | [Premise audit](phase133-audit.md)

## An alternative to adding a finite clock

Use the smooth current representation of [Phase 131](phase131-results.md).
For a marked source word w let f_w be the sum of generator plateaus with
signed multiplicities and let g be the plateau for b. Then S(f_w,g)=K.
With V=W(g) choose the sign of U_w=W(-theta f_w) so that

    U_w V U_w* = exp(i theta K) V.

The state is transformed by U_w*. No integer K needs to be supplied to a
lookup table once the marked assignment is given. But implementing that
assignment on the incoming carrier remains an assumption.

Take theta = 2 pi/N for any N >= 2. In a fixed oscillator charge sector
V has the whole unit circle as spectrum. Indeed conjugation by W(-t f_a)
rotates it by any real t since S(f_a,g)=1, and conjugation leaves the
nonempty spectrum invariant. Thus every nonempty open arc has nonzero
spectral projection (otherwise its interior misses the spectrum).

Partition the circle into N equal half-open arcs B_r centred at theta r.
Let P_r be the spectral projection of V on B_r. These bounded projections
belong to the von Neumann algebra containing V. Choose a normal state rho
supported in the interior of B_0, for instance a normalized vector in the
corresponding nonzero spectral subspace. The same preparation and detector
work for every word at that calibration. Functional calculus gives

    U_w P_r U_w* = P_(r-K mod N).
    sigma_w = U_w* rho U_w
    M_r(sigma_w) = P_r sigma_w P_r
    Pr(r | w) = 1 if r = K mod N and 0 otherwise.

For the nonzero outcome the conditional state is sigma_w. Equal K fixes
the record but need not fix that state. A common smaller initial arc
works for the finite list of tested N. There is no claim about a common
preparation at arbitrarily fine resolution. This construction assumes
access to spectral preparation, the source-dependent controlled action
and an ideal projection instrument. It gives no laboratory cost or
finite-energy guarantee for the preparation or the update.

## Order four and information loss

With N=4 label the four sectors by r. For parity p set R_p=P_p+P_(p+2).

* Full readout and discard the fine label gives the unnormalized state
  P_p sigma P_p + P_(p+2) sigma P_(p+2).
* Direct coarse projection gives R_p sigma R_p. Both traces equal the
  same parity probability. Divide by that probability if positive.
  For an equal superposition in bins 0 and 2 only the second operation
  retains the off-diagonal entry 1/2. On the prepared definite-bin inputs
  the states coincide, so this coherence control is essential.
* Measuring V squared with the image arcs gives exactly the coarse
  projections. Doubling the coupling instead rotates the prepared
  state by twice the angle. The two occupied bins are then 0 and 2.
  This also reads parity but changes the interaction and can change
  the output state. Its resource cost must be accounted for separately.

The full protocol resolves +1 versus -1. Parity cannot. All three meet
a parity-only task on the specified inputs. On a uniform ensemble of
four definite residues the full record has two bits of Shannon entropy
and parity one. This is a statement about the chosen records. It does
not compute a physical reset cost, or equate bits to the E1 rate.

## Covariance, conservation and a sharper obstruction

All these smooth periodic Weyl operators and their spectral projections
act inside each charge sector. A neutral pointer could store distinct
outcomes of identical charge. Algebraically the coupling sum of P_r
tensored with pointer shifts by r is unitary by orthogonality and
commutes with total charge. This exhibits a charge-balanced dilation
given such a pointer. Its physical availability does not follow.

Transporting all operators, preparations and the instrument by the same
modular automorphism preserves the outcome law, since products and
spectral projections are preserved and the state transforms by pullback
with the inverse. The identity works for every N. Transporting the state
alone with a fixed detector is a different requirement.

Suppose instead the same finite commutative algebra of sharp pointer
effects must be invariant under a strongly continuous real modular flow.
Its minimal projections can only be permuted. The orbit of each is
continuous and takes values in a finite discrete set, hence is constant.
Such a flow cannot by itself advance any nontrivial finite pointer,
even at prime order. This does not rule out an external interaction, a
moving detector, discrete sampling, or a larger invariant noncommutative
algebra. It is consistent with the distinct smooth-label obstruction
in [Phase 131](phase131-flow.md).

## Infinite-order comparison

For theta = 2 pi sqrt(2) the phases are distinct for distinct integers
K. The same conjugation gives a statistical readout if Tr(rho V) is
nonzero, ensured by support in a narrow arc about 1. Use two settings
with effects (1 +/- Re V)/2 or (1 +/- Im V)/2. For effect E the
probability is Tr(E sigma_w) and a possible update is sqrt(E) sigma_w
sqrt(E) divided by that probability. The means give the rotated baseline.
The code uses ideal unit-visibility binary probabilities as a separate
benchmark. Distinct laws need not have disjoint support. This is no
single-use determination of an arbitrary integer.

**Scope.** The arbitrary-order construction satisfies the algebraic
charge and moving-covariance tests while leaving the source and its
assigned E1 rate fixed across choices of readout. It does not satisfy
a derived physical indivisibility criterion. In particular its Weyl
coupling can be halved. It shows why a proof from these algebraic
conditions alone cannot select primes.
