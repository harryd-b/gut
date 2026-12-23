# Could the matter state trigger the step?

Unrefereed consequence of the [readout model](phase139-observer.md).
This tests a stronger requirement than recovery of an average.

## Exact transport with an input record

Suppose one fixed physical operation uses one of two unknown matter
states rho_g, rho_h and otherwise identical resources. A uniformly
distributed classical input Z is independently recorded. Demand that
the output Y equal g(Z) or h(Z) respectively with probability one.
The maps are distinct. Their coincidence set has at most two points
by the quadratic fixed-point equation for inverse(h) times g.

Consider the event Y=g(Z). Its probabilities are 1 and 0. This is
a test between two hypotheses after data collection. The apparatus
need not know the true hypothesis. Pulling the event back through
the fixed operation, averaging over the same ancillary preparation,
gives an effect A on the original matter algebra with

    rho_g(A)=1,   rho_h(A)=0,   0 <= A <= 1.

This argument only needs a classical joint output law. Equivalently,
use successively finer angular bins around the graph. The probability
difference tends to one, forcing the supremum over input effects to
be one. For the exact effect, the spectral projection at eigenvalue
one supports the first normal state and annihilates the second.
Thus **perfectly distinguishable inputs are necessary**. This holds
even if the operation consumes the matter state. Conversely, allowing
arbitrary controls, orthogonal labels could be read and used to switch
maps. That construction would assume the association we want to derive.

## Application and limits

On the identified interval of Phase 138 an identical pair immediately
fails. More generally, for faithful interval states, rho_h(A)=0 forces
A=0. For coherent states obtained from a faithful vacuum restriction
by automorphisms, faithfulness follows by pulling a positive operator
back through the automorphism. This is a statement about a fixed
interval algebra. Restricting the available operations further by
charge conservation cannot restore exact switching there.

For matter vectors psi and chi in the same Hilbert space, a useful
finite-resolution test follows by diagonalizing their projector
difference on their span. Its trace is zero and its squared trace
norm divided by four is 1-|<psi,chi>|^2 (the two eigenvalues are
opposites). Therefore any event has probability gap at most
sqrt(1-|<psi,chi>|^2). With equal priors the mean error probability
is at least (1-sqrt(1-|<psi,chi>|^2))/2. For overlapping vectors the
bound remains positive for every finite copy count n, replacing the
overlap by its nth power. A common fixed operation cannot beat it.

There is no inference here from local faithfulness to faithfulness
on B(H_net). A globally embedded preparation might include orthogonal
geometric data, a correlated environment, or an external dynamics
that varies with the carrier. Those possibilities change the inputs.
The argument also does not prohibit reproducing just the overlapping
one-step marginals, approximate transport or statistical discrimination
from independent trials.

## Next test on the actual coupled preparation

Specify two normal states on the same accessible algebra *before*
transport, including any correlations. For a fixed input event
resolution, compare the supremum input probability gap to the required
output gap. Even without paired records, the latter is at least
|g(0)-h(0)|/2. Project the measured direction onto the unit vector
parallel to the mean difference and rescale from [-1,1] to [0,1]
to obtain this effect. A violation rules out that preparation. Passing
the inequality supplies no dynamics. If an orthogonal register is
invoked, trace its origin to a framework construction independent of
the desired label.
