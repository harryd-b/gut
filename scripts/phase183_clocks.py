"""Proper times of static detectors tagged by matter and optical geometry."""
from pathlib import Path
import sys
from scipy.optimize import brentq
from phase182 import advance,parts,np,base
from phase182_targets import alpha,age,electron,h


def run(out,fine):
    tag = 'fine' if fine else 'coarse'
    out.mkdir(exist_ok=True,parents=True)
    source = Path(__file__).resolve().parents[1]/'data'/'phase182'
    data = np.genfromtxt(source/('live_'+tag+'.csv'),names=True,delimiter=',')
    steps = [i/1000 for i in list(range(0,401,25))+list(range(401,411))]
    steps += [i/10000 for i in range(4102,4171,2)]
    steps += [i/100000 for i in range(41705,41781,5)]
    sol = None
    rows = []
    for k in steps:
        sol = advance(k,sol,fine)
        if k not in data['kappa']:
            continue
        row = data[data['kappa']==k][0]
        def optical(y):
            u = sol.sol(y)
            return parts(np.exp(y),u,k)[3]+k*u[1]**2-2
        half = brentq(lambda y:sol.sol(y)[0]-np.pi/2,-4,1)
        outer = brentq(optical,np.log(.85),np.log(2.))
        for label,y in [('center',sol.x[0]),('half',half),('outer',outer),('infinity',None)]:
            x,lapse = np.inf,1.
            if y is not None:
                x = np.exp(y)
                _,_,C,a = sol.sol(y)
                lapse = np.exp(a)*np.sqrt(1-C)
            time = lapse/row['gamma']
            w = row['omega']/lapse
            cycles = time*w/(2*np.pi)
            assert abs(cycles/row['cycles']-1)<1e-12
            if label=='center':
                assert abs(lapse/row['center']-1)<2e-7
            unit = 5.391247e-44*np.sqrt(alpha/k)
            rows.append([k,label,x,lapse,1/lapse,w,time,cycles,time*unit,
                         age*lapse,electron/h/lapse])
            if k==.4178:
                print(*rows[-1])
    base.save(out,'clock_'+tag,'kappa location x lapse stretch omega_local amplitude_time cycles seconds age_local_seconds hypothetical_local_Hz',rows)


if __name__=='__main__':
    run(Path(sys.argv[1]),sys.argv[2]=='fine')
