"""Compare two projection conventions using independent adaptive profiles."""
import csv
import phase180 as mode
from phase180 import np,sys,Path,basis,solve,CubicSpline,base,cumulative_simpson
from phase169 import parts
from phase181 import background,SEED


def project(fine,k,x,state,X,M,q,W,a,unit):
    n,_,_,b,_ = parts(x,state,mode.K)
    e = basis(8,1)[:,0]
    C = -a[:,:3,:3]/q[:,None,None]
    def mv(A,z):
        return np.einsum('nij,nj->ni',A,z)
    def integral(z):
        return cumulative_simpson(z*q/x,x=x,initial=0)
    for weight in (1,0):
        V = (56/n+weight*b)/q**2
        ref = CubicSpline(x,np.column_stack([q/x,V]))
        def ode(r,u):
            s,p = ref(r)
            return s*np.array([u[1],(p-k*k)*u[0]])
        h,t = solve(ode,(x[0],8),[1.,8/q[0]],2e-11,True)(x)
        H = h*(M@e)-t*(X@e)
        src = (mv(W,X)-V[:,None]*X+mv(C.transpose(0,2,1),M))@e
        f = h*src+t*(mv(C,X)@e)
        check = H[0]+integral(f.real)+1j*integral(f.imag)
        err = max(abs(H-check))/max(abs(H))
        ratio = abs(H)/(abs(H[0])+integral(abs(f)))
        assert err<1e-6
        yield [mode.K,k.real,-k.imag,weight,ratio[np.argmin(abs(x-2))],ratio[-1],err]


def run(out):
    with (out/'extrema_fine.csv').open() as f:
        cases = [(float(r['kappa']),complex(float(r['omega']),-float(r['gamma'])))
                 for r in csv.DictReader(f) if r['criterion']!='cycles' and float(r['offset'])==0]
    rows = []
    original = mode.K
    try:
        for c,k in [(.30,SEED),*cases]:
            mode.K = c
            sol = background(c,True)
            row,_ = mode.reconstruct(sol,k,mode.prepare(sol,True),True,
                                     lambda *args:rows.extend(project(*args)))
            assert abs(row[2]/(-k.imag)-1)<1e-4
    finally:
        mode.K = original
    base.save(out,'references','kappa omega gamma include_b ratio2 ratio8 error',rows)


if __name__=='__main__':
    run(Path(sys.argv[1]))
