"""Calibrate incident phase at an antinode without a breather."""
import sys
from pathlib import Path
import numpy as np
from phase191 import simulate, save, START, STOP


def run(out):
    rows = []
    for mean in (1.74,1.8,1.86):
        meta,trace = simulate('calibrate',mean=mean,power=1,phase=0.,core=False)
        for row in trace:
            _,t,_,_,angle,amp,drift,_,_,_ = row
            if START-1e-8 <= t <= STOP+1e-8:
                rows.append([mean,t,angle,amp,drift])
    save(out,'carrier','mean t angle amplitude drift',rows)


if __name__ == '__main__':
    run(Path(sys.argv[1]))
