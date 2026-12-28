"""Bracketed real boundary candidates and independent complex four-field pencil."""
from phase296 import *
from scipy.linalg import eig_banded
import sys

def prod(a,x):
    d=len(a)//2
    y=a[d]*x
    for j in range(1,d+1):
        y[j:]+=a[d+j,:-j]*x[:-j]
        y[:-j]+=a[d-j,j:]*x[j:]
    return y

def real(obj):
    a=obj.linear()
    U=obj.U[-1];m=obj.mass
    def vals(load):
        d=a[9:].copy();d[0,-1]+=load/m[-1]
        return eig_banded(d,lower=True,eigvals_only=True,select='v',select_range=(-.01,.997**2),check_finite=False)
    lo=vals(0);hi=vals(np.sqrt(U))
    assert len(hi)>0 and (len(hi)==len(lo) or lo[len(hi)]>.995**2)
    rows=[]
    for i,(l,h) in enumerate(zip(lo,hi)):
        if l>.995**2:break
        assert l>0 and h>=l-1e-10
        if i+1<len(lo):assert h<lo[i+1]+1e-9
        E=(h+l)/2
        u=np.random.default_rng(i).standard_normal(len(m))
        for it in range(24):
            mat=a.copy()
            mat[9]-=E
            mat[9,-1]+=np.sqrt(U-E)/m[-1]
            v=solve_banded((9,9),mat,u,check_finite=False)
            v/=np.linalg.norm(v)
            res=prod(mat,v)
            err=np.linalg.norm(res)
            if err<1e-10:break
            E+=v@res/(1+v[-1]**2/(2*m[-1]*np.sqrt(U-E)))
            E=np.clip(E,l-1e-12,h+1e-12)
            u=v
        assert err<1e-8 and l-1e-9<=E<=h+1e-9,(i,l,h,E,err)
        if E<.05**2:continue
        w=np.sqrt(E)
        y=v.copy();y[1::4]=(obj.F@v)[1::4]/w
        y/=np.linalg.norm(y)
        y/=np.sqrt(m)
        mat=obj.system(w).real
        check=np.linalg.norm(prod(mat,y))
        assert check<1e-7,(i,check)
        G,Y,A,B=y[-4:]
        rows.append(dict(**obj.meta,index=i,w=w,lo=np.sqrt(l),hi=np.sqrt(h),G=G,Y=Y,A=A,B=B,
                         traceNorm=np.linalg.norm(y[-4:-1]),massiveFraction=(y[3::4]**2)@m[3::4],
                         error=err,originalError=check))
    return rows

def outgoing(obj,guess,vector=False):
    w=complex(guess)
    m=obj.mass
    y=np.zeros(len(m),complex)
    y[3::4]=obj.r**3*np.exp(-obj.r/10)
    for it in range(22):
        mat=obj.system(w)
        u=solve_banded((7,7),mat,m*y,check_finite=False)
        u/=np.sqrt(abs(u)**2@m)
        res=prod(mat,u)
        err=np.linalg.norm(res)
        z=obj.load(w)
        cu=prod(obj.C,u)
        if err<1e-11 and it>=3:break
        w+=u@res/(2*w*((u*u)@m)-u@cu+(-w/z)@(u[-4:]**2))
        y=u
    assert err<1e-8 and 0<w.real*obj.meta['scale']<1 and w.imag<1e-11,(w,err)
    flux=z.imag*abs(u[-4:])**2
    balance=sum(flux)+(2*w.real-np.vdot(u,cu).real)*w.imag
    u*=np.exp(-1j*np.angle(u[np.argmax(abs(u))]))
    row=dict(**obj.meta,w=w.real,gamma=-w.imag,fluxError=balance,error=err,centralLapse=obj.center)
    for j,key in enumerate('GYAB'):
        row[key+'Flux']=flux[j];row[key+'Real']=u[-4+j].real;row[key+'Imag']=u[-4+j].imag
        row[key+'Fraction']=abs(u[j::4])**2@m[j::4]
    return (row,u) if vector else row

def run(args):
    o=Quad(*args)
    cand=real(o)
    best=max(cand,key=lambda r:r['massiveFraction'])
    pole=outgoing(o,best['w']-1e-8j)
    print(args,len(cand),best['w'],best['traceNorm'],pole['w'],pole['gamma'],pole['BFraction'],flush=True)
    survey=[o.measure(w) for w in np.r_[np.arange(.05,.992,.02),.995,1.05,1.3,1.6,pole['w']]]
    return cand,pole,survey

if __name__=='__main__':
    args=[(p,g) for p in (23.6,target,24,25,26) for g in (.1898,.19,.1902)]
    args.extend([(target,k,.08,100,True),(target,k,.04,100),(target,k,.08,80),(target,k,.08,140)])
    if 'test' in sys.argv:
        for j in [args[4],args[15]]:
            cand,p,s=run(j)
            print(p,sorted(cand,key=lambda r:r['traceNorm'])[:1])
    else:
        with ProcessPoolExecutor(6) as pool:a=list(pool.map(run,args))
        save('candidates',[r for rows,p,s in a for r in rows])
        save('poles',[p for rows,p,s in a])
        save('survey',[v for rows,p,s in a for v in s])
