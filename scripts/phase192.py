"""Prescribed incident amplitudes with mirrored and isolated controls."""
import sys
from pathlib import Path
import numpy as np
from phase191 import simulate, START, STOP, save

levels = (.08,.04,.02)
ratios = (.5,.06)
omega = 1.8


def cases():
    yield 'free',0.,0.,True,.1
    for A in levels:
        yield f'balanced_{A}',A,A,True,.1
        for B in (A,A*.5,A*.06):
            # Reuse an identical single-beam experiment across comparisons.
            for d in (1,-1):
                yield f'single_{B}_{d}',B if d==1 else 0.,B if d==-1 else 0.,True,.1
        for ratio in ratios:
            for d in (1,-1):
                a,b = (A,A*ratio) if d==1 else (A*ratio,A)
                for core in (True,False):
                    name = 'core' if core else 'incident'
                    yield f'{name}_{A}_{ratio}_{d}',a,b,core,.1
        yield f'fine_{A}',A,A*.5,True,.05


def run(out):
    out.mkdir(exist_ok=True,parents=True)
    records,signals,fields = [],[],[]
    seen = set()
    for name,a,b,core,h in cases():
        if name in seen:
            continue
        seen.add(name)

        def sample(t,x,q,p):
            if START-1e-8 <= t <= STOP+1e-8:
                z = q+1j*p/omega
                dx = (z[:-4]-8*z[1:-3]+8*z[3:-1]-z[4:])/(12*h)
                ix = np.abs(x[2:-2]) <= 1.00001
                y = z[2:-2][ix]
                fields.append([name,t,*(abs(y)**2),*((y.conj()*dx[ix]).imag)])

        setup,rows = simulate(name,h=h,phase=0.,amplitudes=(a,b),core=core,
                              observe=None if core else sample)
        records.append([name,a,b,int(core),h,*setup[-2:]])
        if core:
            signals.extend([row[:7] for row in rows])
    save(out,'runs','name right left core h energy drift',records)
    save(out,'trace','name t centroid position angle strength drift',signals)
    cols = ' '.join(f'{c}{i}' for c in ('I','J') for i in range(21))
    save(out,'incident','name t '+cols,fields)
    assert max(r[-1] for r in records)<1e-4


if __name__ == '__main__':
    run(Path(sys.argv[1]))
