"""Quantum tests on the Phase 344 radial family, fixed hbar=c=4 pi f=1."""
import numpy as np
from pathlib import Path
from scipy.linalg import eig_banded, cholesky, eigvalsh, solve_triangular, svdvals
from scipy.optimize import brentq
from phase344 import charged, solve, step, save, charge, qp, mean_curvature, margin

out = Path(__file__).resolve().parents[1]/'data'/'phase345'
out.mkdir(exist_ok=True)
scales = [.25,.5,.8,1.,1.25,2.,4.]


def modes(sol,k,b,g,n,R,m=1.,vertex=1.,off=False):
    # x=r/b. Mass-normalised longitudinal coordinate delta h/(m r^2).
    y,dy=np.linspace(np.log(.005),np.log(R),n+1,retstep=True)
    mid=(y[1:]+y[:-1])/2
    r=b*np.exp(mid)
    F,u,C,a=sol.sol(mid)
    N=1-C
    dim=2 if g>0 else 1
    eye=np.eye(2*dim)
    B,D=(eye[:dim]+eye[dim:])/2,(eye[dim:]-eye[:dim])/dy
    if dim==2:
        D[1]+=2*B[1]
    T=N[:,None,None]*(D.T@D)
    v=2+mean_curvature(F,b,g)/r**2
    if g<0:
        v+=2*np.cos(2*F)-2+(b*qp(F)/r)**2
        T-=(2*k*N*u*u)[:,None,None]*(np.outer(B[0],D[0])+np.outer(D[0],B[0]))
    if dim==2:
        W=np.outer(vertex*np.sqrt(g)*qp(F)/r,B[0])+np.outer(m*r,B[1])
        T+=W[:,:,None]*W[:,None,:]
    T+=v[:,None,None]*np.outer(B[0],B[0])
    if off:
        T*=np.tile(np.eye(dim),(2,2))
    T*=(np.exp(a)*r*dy)[:,None,None]
    band=np.zeros((dim*2,dim*(n+1)))
    for i in range(dim*2):
        for j in range(i+1):
            band[i-j,j:j+n*dim:dim]+=T[:,i,j]
    band=band[:,dim:-dim].copy()
    C,a=sol.sol(y[1:-1])[-2:]
    M=np.repeat((b*np.exp(y[1:-1]))**3*dy/(np.exp(a)*(1-C)),dim)
    for i in range(2*dim):
        band[i,len(M)-i:]=0
        band[i,:len(M)-i]/=np.sqrt(M[i:]*M[:len(M)-i])
    val,V=eig_banded(band,lower=True)
    assert min(val)>0
    return np.sqrt(val),V


def ent(w,V,angle=0.,check=False):
    U=np.cos(angle)*V[::2]+np.sin(angle)*V[1::2]
    X=(U/w)@U.T/2
    P=(U*w)@U.T/2
    L=cholesky(X,lower=True)
    nu=np.sqrt(eigvalsh(L.T@P@L))
    assert min(nu)>.5-1e-8
    err=0.
    if check:
        # Schur complement of the full wavefunction precision.
        B=-np.sin(angle)*V[::2]+np.cos(angle)*V[1::2]
        R=cholesky((B*w)@B.T,lower=True)
        J=solve_triangular(cholesky(2*P,lower=True),(U*w)@B.T,lower=True)
        d=svdvals(solve_triangular(R,J.T,lower=True))
        err=max(abs(.5/np.sqrt(1-d*d)-nu[::-1]))
        assert err<1e-8
    t=nu[nu>.5+1e-10]-.5
    bits=np.sum((1+t)*np.log1p(t)-t*np.log(t))/np.log(2)
    gap=np.log1p(1/t.max()) if len(t) else np.inf
    return bits,gap,err


def run():
    base=solve(1.,2e-5,150.,1e-7)
    areas,rows,checks,clocks=[],[],[],[]
    for k in (.05,.1):
        base=step(1.,k,2e-5,150.,1e-7,base)
        sol,info=charged(k,1.,lambda y:base.sol(y)[[0,1,4,5]])
        G=4*np.pi*k
        for frac in (.25,.5,.75):
            x=np.exp(brentq(lambda y:charge(sol.sol(y)[0])-frac,-9,4))
            for b in scales:
                area=4*np.pi*(x*b)**2/G
                phase=info[5]*x*b*b
                areas.append([k,frac,b,x*b,area,phase,phase/area,b*b/area,
                              b/np.sqrt(area),b/np.sqrt(phase)])
        for n,R in [(100,40),(200,40),(215,80),(400,40)]:
            for g in (-1,0,4/3,2):
                assert margin(sol,k,1.,g,R,n)>0
            for b in scales:
                full=n==200
                if not full and b not in (.25,1.,2.,4.):
                    continue
                wc,_=modes(sol,k,b,-1,n,R)
                w0,_=modes(sol,k,b,0,n,R)
                clocks.append([k,n,R,b,wc[0],b*wc[0],b*w0[0],info[5]*b/wc[0]])
                for kind,m,v in [('fixed',1.,1.),('pole_only',1/b,1.),('matched',1/b,b)]:
                    if kind!='fixed' and not full:
                        continue
                    total=rotated=0.
                    gap=np.inf
                    for g in (4/3,2.):
                        w,V=modes(sol,k,b,g,n,R,m,v)
                        bits,d,err=ent(w,V,check=full and kind=='fixed')
                        alt=ent(w,V,np.pi/4)[0]
                        total+=3*bits
                        rotated+=3*alt
                        gap=min(gap,d)
                        checks.append([k,n,R,b,kind,g,w[0],bits,d,alt,err])
                        if full and kind=='fixed' and b==1.:
                            assert ent(*modes(sol,k,b,g,n,R,off=True))[0]<1e-7
                    rows.append([k,n,R,b,kind,total,gap,rotated])
                    if full and kind=='fixed':
                        print(k,b,total,gap,rotated,flush=True)
        assert np.ptp([r[5] for r in rows if r[0]==k and r[4]=='matched'])<1e-6
        assert np.ptp([r[5] for r in clocks if r[0]==k and r[1]==200])<1e-6
        for n in (100,200,215,400):
            curve={r[3]:r[5] for r in rows if r[0]==k and r[1]==n and r[4]=='fixed'}
            assert max(curve[1.],curve[4.])<.11<curve[2.]
    save(out,'area','k fraction b radius area_planck phase phase_per_area b2_per_area b_unit_area b_unit_phase',areas)
    save(out,'entropy','k cells outer b control bits gap rotated_bits',rows)
    save(out,'blocks','k cells outer b control gram omega bits gap rotated_bits schur_error',checks)
    save(out,'clocks','k cells outer b omega scaled_omega scaled_null mass_over_omega',clocks)


if __name__=='__main__':
    run()
