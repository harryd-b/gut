"""Refine three different extrema. Recheck signs and width of the peak."""
from functools import lru_cache
from scipy.optimize import minimize_scalar
from phase181 import np,Path,sys,base,static,background,measure,HEADER


def run(out,fine):
    tag = 'fine' if fine else 'coarse'
    a = np.loadtxt(out/(tag+'.csv'),delimiter=',',skiprows=1)
    origin = background(.30,fine)

    @lru_cache(None)
    def sample(c):
        guess = np.interp(c,a[:,0],a[:,1])-1j*np.interp(c,a[:,0],a[:,2])
        return measure(static(c,origin,fine),c,guess,fine)

    rows = []
    for name,col,sign in [('sigma',7,1),('power',8,1),('cycles',3,-1)]:
        i = np.argmin(sign*a[:,col])
        assert 0<i<len(a)-1
        res = minimize_scalar(lambda c:sign*sample(c)[col],method='bounded',
                              bounds=(a[i-1,0],a[i+1,0]),options={'xatol':2e-8})
        assert res.success
        point = sample(res.x)
        print(name,*point[:9],flush=True)
        for offset in ([-.001,-.0001,0,.0001,.001] if name!='cycles' else [0]):
            row = sample(res.x+offset)
            assert sign*(row[col]-point[col])>=0
            rows.append([name,offset,*row])
    base.save(out,'extrema_'+tag,'criterion offset '+HEADER,rows)


if __name__=='__main__':
    run(Path(sys.argv[1]),sys.argv[2]=='fine')
