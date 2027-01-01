"""Conditional line control. Run dev before fresh. No source fit."""
from pathlib import Path
import csv
import sys
import numpy as np
from scipy.special import roots_legendre
from phase145_detector import line, spectral, Z, TIMES


def settings(tag):
    if tag == 'dev':
        return [(.25,.25),(.25,.5),(.5,.5)], (0,.5,-.5,1,-1), (*TIMES,*[-s for s in TIMES[1:]])
    if tag == 'fresh':
        return [(.375,.75)], (0,.875,-.875), (.625,)
    raise ValueError(tag)


def rows(tag,n):
    pairs,delays,times = settings(tag)
    x,w = roots_legendre(n)
    p = w*np.exp(-1/(1-x*x))/Z
    var = {}
    for a in sorted(set(sum(pairs,()))):
        d = line(a,a,0,n)[0]
        s = next(spectral(a,a,n,[0]))[1]
        assert max(abs(d.imag),abs(s.imag))<1e-10
        var[a] = (d.real,s.real)
    for a,b in pairs:
        for i,j,sign in [(a,b,1),(b,a,-1)]:
            grid = sorted({sign*(t-d) for t in times for d in delays})
            spec = {u:k for u,_,k in spectral(i,j,n,grid)}
            direct = {u:p@(1/np.cosh((u+i*x[:,None]-j*x)/2)**2)@p/(8*np.pi) for u in grid}
            for t in times:
                for d in delays:
                    u = sign*(t-d)
                    yield (a,b,t,d,sign),np.array([var[a],var[b],[direct[u],spec[u]]])


def ratio(x):
    return x[2]/np.sqrt(x[0]*x[1])


def control(tag,folder):
    folder.mkdir(exist_ok=True,parents=True)
    old = {}
    with (folder/(tag+'.csv')).open('w',newline='') as f:
        out = csv.writer(f,lineterminator='\n')
        out.writerow('a b t delay order n va va_spec vb vb_spec cross cross_spec r r_spec error change dr pass'.split())
        for n in (64,128,256,512,1024):
            new = dict(rows(tag,n))
            passed = True
            for k,x in new.items():
                assert (x[:2]>0).all() and (abs(ratio(x))<=1+1e-9).all()
                scale = np.maximum(1,abs(x[:,0]))
                e = abs(x[:,0]-x[:,1])
                err = max(e/scale)
                change = dr = ''
                ok = False
                if old:
                    step = abs(x-old[k]).max(axis=1)
                    change = max(step/scale)
                    # Conservative empirical envelope plus continuous spectral tail.
                    z = e+step+1.55e-12
                    v = x[:,0]
                    assert min((v-z)[:2])>0 and v[2]>z[2]
                    dr = max(abs(ratio(v+s*z*[-1,-1,1])-ratio(v)) for s in (-1,1))
                    ok = err<1e-7 and change<1e-8
                passed &= ok
                out.writerow([*k,n,*x.ravel(),*ratio(x),err,change,dr,int(ok)])
            old = new
            if passed and n>=256:
                break
        assert passed
    for (a,b,t,d,sign),x in new.items():
        np.testing.assert_allclose(x,new[a,b,t,d,-sign],rtol=0,atol=1e-10)
        if tag=='dev':
            assert ratio(x)[0]<=ratio(new[a,b,d,d,sign])[0]+1e-12
    print(tag,n,len(new),'rows with exchange')
    for k,x in new.items():
        if k[-1]==1 and (tag=='fresh' or k[:3]==(.25,.5,0)):
            print(k,x[:,0],ratio(x)[0])


if __name__=='__main__':
    control(sys.argv[1],Path(sys.argv[2]))
