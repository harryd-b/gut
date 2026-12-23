# Phase 135B - A local clock cannot enforce strict MASS-1 ordering

23 December 2026 | Proposed proof, unrefereed | [Clock assumptions](phase135-clock.md)

Fix a closed oriented hyperbolic surface of curvature -1 and a common
continuous strictly positive time density r on its unit tangent bundle.
Write R(c) for the arclength average of r on a directed closed orbit.
At fixed nonzero charge the proposed gap D/T is a positive constant
divided by R(c). If the gap is strictly monotone in length, so is R
with the opposite sense. Compactness bounds R above and away from zero.
Hence a monotone length law has one limiting value along all sequences
in its domain whose lengths tend to infinity. It suffices to order the
actual length set, without interpolating it.

We prove two obstructions. The first uses different homology classes.
The second keeps the homology class fixed but requires reversal symmetry
of periods. Neither assumes a uniform distribution of long geodesics.

## A long block follows a short orbit

Use the standard unit tangent model Gamma backslash PSL(2,R) with right
flow A_s = diag(exp(s/2),exp(-s/2)). Work in a frame diagonalizing a
primitive hyperbolic element x to A_L. Write y as a determinant-one
matrix with entries a,b,c,d in row order. Choose y with algebraic
intersection one with x. They have distinct fixed endpoints. Indeed,
sharing just one would give a triangular y and conjugation by powers
of x would yield a convergent sequence of distinct group elements,
contradicting discreteness. Sharing both would put them in the same
cyclic axis stabilizer, contradicting the intersection. Thus bc is
nonzero. Also a is nonzero since otherwise the trace of x^n y tends to
zero, impossible for these nontrivial elements of a torsion-free
cocompact surface group.

Here is the estimate used twice below. Suppose the top row of a sequence
of matrices divided by its leading scale tends to (u,v) with u nonzero,
and the divided bottom row is O(exp(-nL)). The expanding eigenvalue
of the divided matrix tends to u and the other to zero. By the second
row equation the expanding eigenvector can be taken as (1,O(exp(-nL))).
Normalize the contracting eigenvector to give a frame F_n of determinant
one, with bounded upper right entry and bottom right tending to one.
Overall signs of the matrices are immaterial in PSL. Then

    A_(-s) F_n A_s - I

has off-diagonal entries O(exp(-s)) and O(exp(s-nL)), and diagonal
entries O(exp(-nL)). At times R <= s <= nL-R the orbit of F_n thus
lies uniformly close to the orbit of x at time s, with error tending
to zero as the margin R grows. This descends to the compact quotient.
Equivalently take margins sqrt(n) and let n tend to infinity. Uniform
continuity of r makes the integral error on that block o(n). Its average
therefore tends to R(x), since the reference orbit is periodic.

## Test 1. Ordering across all primitive classes

Take z_n = x^n y. Its intersection with x has absolute value one, so
it cannot be a proper power. After dividing by exp(nL/2) its top row
is (a,b) and its bottom row is exp(-nL)(c,d). The trace formula
2 acosh(|tr|/2) gives length nL + O(1). The block above accounts for
all but o(n) of that length. Hence R(z_n) tends to R(x).

Take x first equal to the generator a of Phase 134, then to its second
word a^2 b a^-1 b^-1 (generator letters here, not matrix entries).
Both have homology [a], pair to one with y=b, and have different
lengths. The two sequences would force the same limiting value to
equal both R values. This contradicts strict ordering. This test needs
the words z_n to be admitted at the same charge. It imposes no reversal
symmetry on r.

## Test 2. Even inside the single family [a]

Suppose only the primitive class labels with homology [a] are retained,
and periods agree on x and its reverse. It suffices to require this
last equality for the two reference orbits, even if the reversed words
are not counted as new physical carriers. Consider

    w_n = x^n y x^(1-n) y^-1.

The homology is exactly [x]=[a], so w_n is primitive. Put lambda=exp(L/2).
Its first row is

    (ad lambda - bc lambda^(2n-1), ab (lambda^(2n-1)-lambda)).

The bottom row is bounded. Divide by lambda^(2n-1). Since bc is
nonzero the same estimate applies and the length is (2n-1)L + O(1).
There is a forward block of length nL-o(n). Cyclically rotate the
word to x^(-(n-1)) y^-1 x^n y and use x^-1 as reference. The same
multiplication with first exponent n-1 and opposite exponent n gives
a reversed block of length (n-1)L-o(n). Explicitly, for exponents
p and -q the unscaled top row in that frame is

    (ad lambda^(p-q) - bc lambda^(p+q), ab (lambda^(p+q)-lambda^(p-q)))

with the entries now those of y^-1 in the reversed frame. The bottom
row divided by lambda^(p+q) is O(lambda^(-2p)). The reversed block is
on the same directed periodic orbit because cyclic rotation is conjugacy.

There is no double counting. The directed lifts of x and its reverse
are disjoint compact periodic orbits in the unit tangent bundle. A
coincidence would mean an element of Gamma reverses the axis, an
order-two elliptic element in PSL(2,R), excluded here. For large n
the two blocks lie in disjoint neighbourhoods, and each is shorter
than the primitive period. Together they leave only o(n) uncovered.
Consequently

    lim R(w_n) = (R(x)+R(reverse x))/2.

Under the stated symmetry this is R(x). The two choices of x again
force equality at different lengths. This proves the fixed-family
obstruction. The direction-sensitive clock in the [results](phase135-results.md)
illustrates why deleting the symmetry hypothesis from this test
would be incorrect.

## Scope

These arguments exclude a strictly length-ordered gap derived from
the specified decrement per circuit and one positive continuous local
time rule on the indicated orbit families. They do not exclude a
different decrement, a selected sparse population, a clock with extra
memory or state variables, or MASS-1 as a separate assignment. The
[Phase 106 kill conditions](phase106-MASS1-conjecture.md) require more
than failure of one prospective derivation.
