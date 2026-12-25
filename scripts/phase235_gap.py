"""Run with python -B scripts/phase235_gap.py. NumPy and SciPy."""
import csv
from pathlib import Path
from scipy.optimize import brentq
from phase235_core import Core, N, np, pi

OUT=Path(__file__).resolve().parents[1]/'data'/'phase235'


def save(name,header,rows):
    OUT.mkdir(exist_ok=True,parents=True)
    with (OUT/name).open('w',newline='') as stream:
        writer=csv.writer(stream,lineterminator='\n')
        writer.writerow(header.split())
        writer.writerows(rows)


def threshold(n,R,ell,Z,M):
    c=Core(n,R,ell,Z,M)
    def residual(m):
        return m-c.relax(m)[1][2]
    m=brentq(residual,.75/np.sqrt(Z),2.1/np.sqrt(Z),xtol=3e-6)
    F,values=c.relax(m)
    assert abs(values[2]-m)<1e-5
    assert residual(.98*m)<0<residual(1.02*m)
    cutoff=m*4*pi*np.sqrt(Z/3)
    print(n,R,ell,Z,M,m,values[:3],cutoff,flush=True)
    return [n,R,ell,Z,M,m,*values,cutoff,cutoff*values[1]]


def run():
    config=[(240,8,4,1,1),(480,8,4,1,1),(960,8,4,1,1),
            (480,2,4,1,1),(480,4,4,1,1),(480,16,4,1,1),
            (480,8,0,1,1),(480,8,6,1,1),(480,8,4,.5,1),
            (480,8,4,2,1),(480,8,4,1,.5),(480,8,4,1,2)]
    rows=[threshold(*case) for case in config]
    assert abs(rows[1][5]-rows[2][5])<.001
    assert abs(rows[1][5]-rows[7][5])<.001
    assert abs(rows[1][5]-rows[5][5])<.005
    header='energy half_radius mu capacitance gradient graph electric mass_term'
    save('thresholds.csv','cells outer ell Z M gap '+header+' loop_cutoff cutoff_radius',rows)
    core=Core(480,8)
    scan=[]
    for gap in (0,np.sqrt(3)/(4*pi),1,1.25,rows[1][5],1.3,1.5,2.,3.):
        F,values=core.relax(gap)
        scan.append([gap,*values,gap-values[2]])
    save('scan.csv','gap '+header+' margin',scan)


if __name__=='__main__':
    run()

