"""Exhaustive first-block budgets, including failed and singular estimates."""
from itertools import combinations
from phase126_test import recon, errors, reference, Path, np
import sys


def signature(data):
    return sorted(min(tuple(r),tuple(-r)) for r in data["readings"][:12])


if __name__ == "__main__":
    root = Path(sys.argv[1])/"geo126long"
    bolza = dict(np.load(root/"O.npz"))
    for path in sorted(root.glob("*.npz")):
        print(path.stem,"same first 12 vectors",signature(np.load(path))==signature(bolza))
    for sides,data in [(8,bolza),(10,dict(np.load(Path(__file__).resolve().parents[1]/"data/phase125/Bmax.npz")))]:
        g = reference(sides)
        inverse = np.linalg.inv(np.linalg.cholesky(g))
        first = data["readings"][data["blocks"]==0]
        print("polygon, rows, subsets, successes (moment, direction), median relative, median logRMS")
        for n in range(4,len(first)+1):
            a = []
            for ids in combinations(range(len(first)),n):
                matrices = recon(data["omega"],first[list(ids)])
                a.append([errors(m,g,inverse) for m in matrices[:2]])
            x = np.array(a)
            print(sides,n,len(x),(x[:,:,0]<=.05).sum(axis=0),
                  np.median(x[:,:,0],axis=0),np.median(x[:,:,1],axis=0))
