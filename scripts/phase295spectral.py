"""Independent candidate count and outgoing poles without an interior cut."""
from phase295 import *
from scipy.linalg import eig_banded
from scipy.optimize import brentq

def spectrum(obj):
    # All-open traces zero implies the same Robin problem with the imaginary loads removed.
    # Bound the closed-channel load between zero and sqrt(U_B) for every nonnegative lambda.
    a=obj.band.copy()
    a[5,-3]-=obj.shift
    m=obj.mass
    A=a[5:].copy()
    for j in range(6):
        A[j,:len(m)-j]/=np.sqrt(m[j:]*m[:len(m)-j])
    def vals(z):
        d=A.copy()
        d[0,-1]+=z/m[-1]
        return eig_banded(d,lower=True,eigvals_only=True,select='v',select_range=(-.01,.995**2),check_finite=False)
    upper=np.sqrt(obj.U[-1])
    lo=vals(0);hi=vals(upper)
    rows=[]
    for i,(l,h) in enumerate(zip(lo,hi)):
        if l>.99**2:break
        assert l>0 and h>=l-1e-10
        # The real symmetric rank-one family has interlacing branches.
        if i+1<len(lo):assert h<lo[i+1]+1e-10
        def system(E):
            mat=a.copy()
            mat[5]-=E*m
            mat[5,-1]+=np.sqrt(obj.U[-1]-E)
            return mat
        # Shifted inverse iteration for the bracketed nonlinear eigenvector.
        E=(h+l)/2
        u=np.random.default_rng(i).standard_normal(len(m))
        for it in range(20):
            y=solve_banded((5,5),system(E),m*u,check_finite=False)
            y/=np.sqrt((y*y)@m)
            # Residual from direct band multiplication.
            mat=system(E)
            res=mat[5]*y
            for j in range(1,6):
                res[j:]+=mat[5+j,:-j]*y[:-j]
                res[:-j]+=mat[5-j,j:]*y[j:]
            err=np.linalg.norm(res)
            if err<1e-9:break
            E+=y@res/(1+y[-1]**2/(2*np.sqrt(obj.U[-1]-E)))
            E=np.clip(E,l-1e-12,h+1e-12)
            u=y
        assert err<1e-8 and l-1e-9<=E<=h+1e-9,(i,l,h,E,err)
        if E<.05**2:continue
        X,A0,B=y[-3:]
        rows.append(dict(**obj.meta,index=i,w=np.sqrt(E),lo=np.sqrt(l),hi=np.sqrt(h),
                         traceX=X**2,traceA=A0**2,traceNorm=np.hypot(X,A0),closedTrace=B**2,
                         massiveFraction=(y[2::3]**2)@m[2::3],error=err))
    assert min(len(lo),len(hi))>0 and (len(hi)==len(lo) or lo[len(hi)]>.99**2)
    return rows

def outgoing(obj,guess):
    # Nonlinear inverse iteration. Transpose, not Hermitian, for the complex symmetric pencil.
    w=complex(guess)
    m=obj.mass
    y=np.zeros(len(m),complex)
    y[2::3]=np.exp(-((np.arange(obj.n)*obj.dx/obj.meta['scale']-14)/9)**2)
    for it in range(18):
        z=1j*np.sqrt(w*w-obj.U+0j)
        z[2]=-np.sqrt(obj.U[2]-w*w+0j)
        dz=-w/z
        z[0]+=obj.shift
        mat=obj.band.astype(complex)
        mat[5]-=w*w*m
        mat[5,-3:]-=z
        u=solve_banded((5,5),mat,m*y,check_finite=False)
        u/=np.sqrt(abs(u)**2@m)
        res=mat[5]*u
        for j in range(1,6):
            res[j:]+=mat[5+j,:-j]*u[:-j]
            res[:-j]+=mat[5-j,j:]*u[j:]
        err=np.linalg.norm(res)
        if err<1e-10:break
        w+=u@res/(2*w*((u*u)@m)+dz@(u[-3:]**2))
        y=u
    assert err<1e-8 and 0<w.real<1 and w.imag<1e-10,(w,err)
    flux=z.imag*abs(u[-3:])**2
    assert abs(sum(flux)+2*w.real*w.imag)<1e-9
    return dict(**obj.meta,w=w.real,gamma=-w.imag,fluxX=flux[0],fluxA=flux[1],reactiveB=flux[2],
                fractionB=(abs(u[2::3])**2)@m[2::3],error=err)

def check(args):
    obj=Dipole(*args)
    cand=spectrum(obj)
    pole=outgoing(obj,.9872-.0001j)
    best=min(cand,key=lambda y:y['traceNorm'])
    print(args,len(cand),best['w'],best['traceNorm'],pole['w'],pole['gamma'],flush=True)
    return cand,pole

if __name__=='__main__':
    args=[(p,k) for p in (23.6,23.7023,target,24,25,26)]+[(target,g) for g in (.1898,.1902)]+[(target,k,.04,60,.52,True)]
    args.extend([(target,k,.02,60),(target,k,.04,40),(target,k,.04,80)])
    if 'test' in sys.argv:
        for j in [args[2],args[8]]:check(j)
    else:
        with ProcessPoolExecutor(5) as pool:a=list(pool.map(check,args))
        save('candidates',[r for rows,pole in a for r in rows])
        save('poles',[pole for rows,pole in a])
