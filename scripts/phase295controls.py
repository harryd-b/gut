"""Follow the narrow pole, compare cuts and change the coordinate clock."""
from phase295spectral import *

def search(args):
    g,h,R=args
    trace=[]
    def objective(p):
        a=outgoing(Dipole(p,g,h,R),.9872-.00001j)
        trace.append(a)
        return a['gamma']*1e6
    res=minimize_scalar(objective,bounds=(23.6,26),method='bounded',options={'xatol':.001})
    for p in (23.6,26):objective(p)
    best=min(trace,key=lambda d:d['gamma'])
    print(args,best['s'],best['gamma'],flush=True)
    return trace,best

if __name__=='__main__':
    cases=[(.1898,.04,60),(.19,.04,60),(.1902,.04,60),(.19,.02,80)]
    with ProcessPoolExecutor(4) as pool:a=list(pool.map(search,cases))
    save('continuation',[v for rows,best in a for v in rows])
    save('least',[best for rows,best in a])
    tests=[]
    for h,R,cut,scale in [(.04,60,.52,1),(.04,60,.32,1),(.04,60,1.2,1),(.04,60,.52,3.7),
                          (.02,80,.52,1),(.01,80,.52,1)]:
        obj=Dipole(target,k,h,R,cut,False,scale)
        a=outgoing(obj,(.98721-.000005j)/scale)
        w=complex(a['w'],-a['gamma'])
        z=obj.match(w)
        a['cutResidual']=np.linalg.svd(z,compute_uv=False)[-1]
        a['cycles']=a['w']/(2*np.pi*a['gamma'])
        a['EMfraction']=a['fluxA']/(a['fluxX']+a['fluxA'])
        a['clockW']=scale*w.real
        a['clockGamma']=-scale*w.imag
        tests.append(a)
    for a in tests[:4]:
        assert abs(a['clockW']-tests[0]['w'])<1e-8 and abs(a['clockGamma']/tests[0]['gamma']-1)<1e-5
    save('controls',tests)
    print(tests[-1])
