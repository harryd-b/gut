"""Compare the first two intrinsic couplings with the inserted chain link."""
from pathlib import Path
import sys
import csv
import numpy as np
from phase150_core import panels, mehler
from phase161 import save


def run(out):
    with (out/'windows.csv').open() as stream:
        shapes = {r['shape']: float(r['z']) for r in csv.DictReader(stream)}
    rows = []
    for label, z in shapes.items():
        theta = np.arccos(1-2*z)
        previous = None
        for n in (96, 192):
            w, weights = panels(n, int(np.ceil(26/theta)), 1)
            freq = 2*np.pi*w
            measure = weights*np.tanh(np.pi*w)/w
            measure *= (np.exp(-theta*w)/abs(mehler(z, w, n)))**2
            measure /= measure.sum()
            m2, m4 = measure@freq**2, measure@freq**4
            b1 = np.sqrt(m2)
            b2 = np.sqrt(m4/m2-m2)
            assert b2/b1 >= np.sqrt(2.)
            if previous is not None:
                assert abs(b2/b1-previous) < 1.e-8
            previous = b2/b1
            rows.append([label, n, z, m2, m4, b1, b2, b2/b1])
        print(label, m2, m4, b2/b1)
    save(out, 'link', 'shape order z M2 M4 first second ratio', rows)


if __name__ == '__main__':
    run(Path(sys.argv[1]))
