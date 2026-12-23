"""Phase 148 conditional operations. Run dev before fresh."""
from pathlib import Path
import numpy as np
from scipy.special import roots_legendre
import csv,sys
from phase147_means import CENTRES,W,PROBES,ramp
from phase145_detector import bump,line

C= CENTRES
P=PROBES+[(-.32,.045)]


def grid(n,edges):
    x,w=roots_legendre(n)
    e=np.unique(edges)
    d=np.diff(e)[:,None]/2
    return (e[:-1,None]+d*(1+x)).ravel(),(d*w).ravel()


def transition(u,l,r,shape):
    z=(2*u-l-r)/(r-l)
    if shape==2:
        t=np.clip(z,-1,1)
        z=z+.35*t*(1-t*t)
        factor=1+.35*(1-3*t*t)
    else:
        factor=1
    y,dy=ramp(z)
    return y,dy*factor*2*W/(r-l)


def variance(x,w,p,dp,l,r):
    # Polarized line integral of Phase 145 with exterior tails.
    v=0.
    for i in range(0,len(x),96):
        sl=slice(i,i+96)
        z=2*np.sinh((x[sl,None]-x)/2)
        q=np.divide(p[sl,None]-p,z,out=np.zeros_like(z),where=z!=0)
        q[np.arange(len(q)),i+np.arange(len(q))]=dp[sl]
        v+=w[sl]@(q*q)@w
    return (v+2*w@(p*p*(1+1/np.expm1(x-l)+1/np.expm1(r-x))))/(4*np.pi)


def calc(n,fresh):
    ks=[-.625,.375] if fresh else [-1,-.5,0,.5,1]
    probes=P if fresh else P[:3]
    edges=[t for c,a in probes for t in (c-a,c+a)]
    x,w=grid(n,np.r_[C-W,C+W,edges,.36-W,.36+W])
    h,q=ramp((x[:,None]-C)/W)
    G=(h[:,2]-h[:,1])/8
    dg=(q[:,2]-q[:,1])/8
    u,d=grid(n,np.r_[-.7,.7,C[1:3]-W,C[1:3]+W])
    gh,gq=ramp((u[:,None]-C[1:3])/W)
    vg=variance(u,d,(gh[:,1]-gh[:,0])/8,(gq[:,1]-gq[:,0])/8,-.7,.7)
    p,dp=(np.array(a) for a in zip(*(bump(x-c,r) for c,r in probes)))
    V=np.array([line(a,a,0,n)[0].real for c,a in probes])
    initial=np.array([.5,.375,.125,-1])
    m0=p@(w*(q@initial))
    slope=-dp@(w*G)
    assert abs(slope[0])<1e-10
    assert np.max(abs(w@q-1))<1e-10
    assert slope[1]>0 and slope[2]<0
    if fresh:
        assert slope[3]<0
    for k in ks:
        b=initial+(k+1)*np.array([0,-1/8,1/8,0])
        density=q@b
        direct=p@(w*density)
        pred=m0+(k+1)*slope
        inv=direct-(k+1)*slope
        assert np.max(abs(inv-m0))<1e-8
        translated=np.array([w@(density*bump((x+.625)-(c+.625),a)[0]) for c,a in probes])
        assert max(abs(translated-direct))<1e-10
        assert max(abs(p@(w*(-density))+direct))<1e-10 and not (p@(0*w)).any()
        for i,m in enumerate(direct):
            yield ('mean',k,i),m,pred[i],V[i],m0[i],slope[i],direct[0]-m0[0]
        parts=(w@q)*b
        yield ('charge',k,0),sum(parts[:3]),1.,parts[1],parts[0],parts[2],sum(parts)
        yield ('rate',k,0),sum(parts[:3])**2/(2*np.pi),1/(2*np.pi),sum(parts)**2/(2*np.pi),vg,(k+1)**2*vg,0.
        for label,metric in [('rotation',np.cosh(x)),('translation',np.exp(-x))]:
            measure=w*metric/2
            val=measure@density**2
            affine=q@initial+(k+1)*dg
            yield (label,k,0),val,measure@affine**2,measure@((k+1)*dg)**2,measure@(density+q[:,3])**2,0.,0.
    # Shift only the right ramp, a compact neutral dressing.
    hs,qs=ramp((x-.36)/W)
    delta=.125*p@(w*(qs-q[:,2]))
    check=-.125*dp@(w*(hs-h[:,2]))
    assert abs(delta[0])<1e-12 and delta[1]>0
    for i,m in enumerate(delta):
        yield ('interior',-1,i),m,check[i],V[i],0.,0.,0.
    for r in ([.14,.19] if fresh else [.10]):
        for shape in (1,2):
            if r<.175:
                # left plateau with smooth transitions in the unused regions
                e=[-.75,-.65,-.35-r,-.35+r,-r,.1]
                u,d=grid(n,np.r_[e,C[:3]-W,C[:3]+W])
                l,dl=transition(u,e[1],e[2],shape)
                z,dz=transition(u,e[3],e[4],shape)
                y,dy=l-z,dl-dz
                hv,qv=ramp((u[:,None]-C[:3])/W)
                noise=variance(u,d,y,dy,e[0],C[2]+W)
                for k in ks:
                    b=np.array([.5,.25-k/8,.25+k/8])
                    value=d@(y*(qv@b))
                    assert abs(value-b[1])<1e-9
                    yield ('plateau'+str(shape),k,r),value,-d@(dy*(hv@b)),noise,b[1],np.exp(-noise/2),0.
            else:
                edges=[-.35+r,-r,r,.35-r]
                u,d=grid(n,np.r_[edges,C-W,C+W,-.25,.25])
                hv,_=ramp((u[:,None]-C)/W)
                g=(hv[:,2]-hv[:,1])/8
                der=bump(u,.25)[1]
                a,_=transition(u,-r,-.35+r,shape)
                b,_=transition(u,.35-r,r,shape)
                pieces=np.array([g*(1-a),g*(a-b),g*b])
                for i,cut in enumerate([a,b]):
                    t=cut*(1-cut)
                    corr=t*(d@(der*pieces[i]))/(d@(der*t))
                    pieces[i]-=corr
                    pieces[i+1]+=corr
                err=max(abs(pieces@(d*der)))
                assert err<1e-10
                yield ('chain'+str(shape),0,r),max(abs(pieces.sum(axis=0)-g)),0.,err,max(abs(g)),0.,0.


def run(tag,out):
    assert tag in ['dev','fresh']
    out.mkdir(exist_ok=True,parents=True)
    old={}
    with (out/(tag+'.csv')).open('w',newline='') as f:
        writer=csv.writer(f,lineterminator='\n')
        writer.writerow('kind k setting n direct predicted aux1 aux2 aux3 aux4 gap step passed'.split())
        for n in (64,128,256,512,1024):
            new={}
            for key,*raw in calc(n,tag=='fresh'):
                assert key not in new
                new[key]=np.asarray(raw)
            passed=True
            for key,a in new.items():
                gap=abs(a[0]-a[1])/max(1,abs(a[0]))
                step=max(abs(a-old[key])/np.maximum(1,abs(a))) if old else None
                ok=step is not None and step<1e-8 and gap<1e-7
                passed &= ok
                writer.writerow([*key,n,*a,gap,step,int(ok)])
            print(tag,n,len(new),passed,flush=True)
            if n>=256 and passed:
                return
            old=new
        raise RuntimeError('unresolved')


if __name__=='__main__':
    run(sys.argv[1],Path(sys.argv[2]))
