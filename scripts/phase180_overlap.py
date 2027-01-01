"""Orbital-seven reference projection on the same frozen metric."""
from phase180 import (np,Path,sys,static,solve,prepare,reconstruct,basis,base,
                      CubicSpline,cumulative_simpson)
from phase169 import parts


def run(out):
    rows = []
    nearby = np.loadtxt(out.parent/'phase179/nearby.csv',delimiter=',',skiprows=1)
    def project(fine,k,x,state,X,M,q,W,a,unit):
        n,_,_,b,_ = parts(x,state,.3)
        V = (56/n+b)/q**2
        ref = CubicSpline(x,np.c_[q/x,V])
        def ode(r,u):
            s,p = ref(r)
            return s*np.array([u[1],(p-k*k)*u[0]])
        h,t = solve(ode,(x[0],8),[1.,8/q[0]],2e-11,True)(x)
        norm = np.max(abs(h[x<=2]))
        h,t = h/norm,t/norm
        e = basis(8,1)[:,0]
        K = -a[:,:3,:3]/q[:,None,None]
        X,M = X/np.sqrt(unit),M/np.sqrt(unit)
        direct = h*(M@e)-t*(X@e)
        def mv(A,B):
            return np.einsum('nij,nj->ni',A,B)
        src = (mv(W,X)-V[:,None]*X+mv(K.transpose(0,2,1),M))@e
        f = (h*src+t*(mv(K,X)@e))*q/x
        def integrate(g):
            return cumulative_simpson(g,x=x,initial=0)
        net = direct[0]+integrate(f.real)+1j*integrate(f.imag)
        total = abs(direct[0])+integrate(abs(f))
        error = max(abs(net-direct))/max(abs(direct))
        assert error<1e-4,error
        for r in (2.,6.):
            i = np.argmin(abs(x-r))
            peak = abs(net[:i+1]).argmax()
            rows.append([int(fine),k.real,r,abs(net[i]),total[i],abs(net[i])/total[i],
                         abs(net[peak]),x[peak],error])
            print('overlap',*rows[-1],flush=True)
        if fine:
            base.save(out,'overlap%d'%mode,'x real imag absolute integrated_magnitude',
                      np.column_stack([x,net.real,net.imag,abs(net),total])[::8])
    for fine in (False,True):
        sol = None
        for i in range(25):
            sol = static(i/80,sol,fine)
        setup = prepare(sol,fine)
        for mode,(_,w,g,_) in enumerate(nearby,1):
            reconstruct(sol,w-1j*g,setup,fine,project)
    base.save(out,'cancellation','fine omega radius net total ratio peak at_radius relative_error',rows)


if __name__=='__main__':
    run(Path(sys.argv[1]))
