"""Held-out packet tests from phase190-followup.md."""
import sys
from itertools import product
from pathlib import Path
import numpy as np
from phase190 import simulate, save


def check(out):
    rows = []
    for width,k,eps in product((3.,4.),(1.8,2.2),(.02,.04)):
        summary,trace = simulate(.04,eps,'right',width,k)
        speed = k/np.hypot(k,1)
        predicted = -eps**2*width*np.sqrt(np.pi)/8
        measured = summary[6]
        relative = abs(measured/predicted-1)
        rows.append([width,k,eps,speed,predicted,measured,relative,summary[1],
                     abs(trace[-1][2]-trace[-11][2])])
        print(*rows[-1],flush=True)
    save(out,'prediction','width k eps speed predicted measured relative_error drift late_change',rows)
    assert max(r[6] for r in rows)<.01


if __name__ == '__main__':
    check(Path(sys.argv[1]))
