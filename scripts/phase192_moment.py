"""Continuum first moment budget with an independently measured exterior."""
import sys
from pathlib import Path
import numpy as np
from phase191 import simulate, save


def run(out):
    rows,summary = [],[]
    for h,ratio in ((.1,.5),(.1,.06),(.05,.5)):
        moments = {}
        for label,core,amps in [('both',True,(.08,.08*ratio)),
                                ('incident',False,(.08,.08*ratio)),
                                ('free',True,(0.,0.))]:
            def record(t,x,q,p):
                # The outer two grid layers are clamped to vacuum.
                dx = (q[:-4]-8*q[1:-3]+8*q[3:-1]-q[4:])/(12*h)
                xx = x[2:-2]
                density = .5*(dx**2+p[2:-2]**2)+2*np.sin(q[2:-2]/2)**2
                P = -h*dx@p[2:-2]
                M = h*xx@density
                for cut in (16,20,24):
                    outside = abs(xx)>cut
                    ext = h*xx[outside]@density[outside]
                    E = h*density[outside].sum()
                    moments[label,round(t),cut] = np.array([M,P,ext,E])
                    rows.append([h,ratio,label,t,cut,M,P,ext,E])
            _,trace = simulate(label,h=h,phase=0.,amplitudes=amps,core=core,snapshot=record)
            if label=='both':
                observed = trace[-1][3]
        for cut in (16,20,24):
            def diff(t):
                return moments['both',t,cut]-moments['incident',t,cut]-moments['free',t,cut]
            before,after = diff(0),diff(192)
            expected = before[0]+192*before[1]
            predicted = (expected-after[2])/12.8
            error = abs(predicted/observed-1)
            ref = moments['incident',192,cut]
            summary.append([h,ratio,cut,expected,after[0]-expected,after[2],ref[0]-ref[2],
                            predicted,observed,error])
            print(h,ratio,cut,predicted,observed,error,flush=True)
    save(out,'moments','h ratio case t cut M P exterior_M exterior_E',rows)
    save(out,'budget','h ratio cut initial_budget drift excess_exterior incident_inside predicted observed relative_error',summary)


if __name__ == '__main__':
    run(Path(sys.argv[1]))
