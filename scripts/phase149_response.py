"""Two-window current, finite-clock checks and controls."""
from pathlib import Path
import numpy as np
from scipy.special import ellipk
import csv,sys
from phase148_access import grid,transition,C,W,ramp,bump
from phase126_shapes import polygon,shapes
from phase134_mass import length

pi=np.pi


def response(r,s,c,width,n,cut,method):
    a,b,d,e=np.exp([-.35-r,-.35+r,.35-r,.35+r])
    B,P=d-a,e-b
    z=1-(b-a)*(e-d)/(B*P)
    theta=np.arccos(1-2*z)
    u,q=grid(n,[c-width,c+width])
    x=np.exp(u)
    R=np.abs((x-b)*(x-e)/((x-a)*(x-d)))*B/P
    weight=q*x*bump(u-c,width)[0]
    left=weight*B/((x-a)*(x-d))
    right=weight*P/((x-b)*(x-e))
    assert np.all((x>a)&(x<b))
    w,t=grid(n,np.arange(0,cut+1,2))
    if method==0:
        m=np.ones_like(w,dtype=complex)
        total=m.copy()
        for j in range(1,4001):
            ratio=z*(j-1-1j*w)*(j+1j*w)/j**2
            m=m*ratio
            total+=m
            if j>cut and max(abs(ratio))<1 and max(abs(m/total))/(1-max(abs(ratio)))<1e-14:
                break
        else:
            raise ValueError('series')
        mat=np.exp(1j*np.outer(w,np.log(R)))
        v=(mat@left/total+mat@right/total.conj())*t
        # Integral against tanh(pi w) is the compressed Hilbert-transform moment.
        moment=-np.imag(v@np.tanh(pi*w))/pi
        exact=weight@(1/np.sqrt(abs((x-a)*(x-b)*(x-d)*(x-e))))*np.sqrt(B*P)/(2*ellipk(z))
        return -1/pi*np.real(np.exp(2j*pi*np.outer(s,w))@v),moment,exact
    # Mehler integral, followed by cosine inversion in the opposite order.
    y,h=grid(n,[0,1])
    phi=theta*(1-y*y)
    den=np.sqrt(np.sin(theta*(1-y*y/2))*np.sin(theta*y*y/2))
    total=np.cos(np.outer(.5+1j*w,phi))@(2*theta*y*h/(pi*den))
    return np.array([-1/pi*np.real((left@mat)@(t/total)+(right@mat)@(t/total.conj()))
                     for time in s for mat in [np.exp(1j*np.outer(np.log(R)+2*pi*time,w))]])


def controls(out,tag,r,s,n):
    # Standard form of M4: act by left multiplication on Hilbert-Schmidt matrices.
    I=np.eye(2)
    a=np.kron(np.array([[0,1],[0,0]]),I)
    with (out/(tag+'_matrices.csv')).open('w',newline='') as f:
        writer=csv.writer(f,lineterminator='\n')
        writer.writerow('state time cyclic_dimension spread generated_dimension'.split())
        for label,h in [('product',[9,3,3,1]),('correlated',[10,2,2,2])]:
            prob=np.array(h)/16
            basis=np.array([np.kron(e,I) for e in np.eye(4).reshape(4,2,2)])
            dim=np.linalg.matrix_rank((basis@np.diag(np.sqrt(prob))).reshape(4,16))
            assert dim==4
            for time in s:
                u=np.diag(prob**(1j*time))
                y=u@a@u.conj().T
                spread=np.linalg.norm(y-np.kron(y.reshape(2,2,2,2).trace(axis1=1,axis2=3)/2,I))
                target=0 if label=='product' else np.sqrt(2)*abs(np.sin(time*np.log(5)/2))
                assert abs(target-spread)<1e-12
                # Products with the first factor recover its matrices times the conditional phase.
                mats=list(basis)+[b@y@c for b in basis for c in basis]
                rank=np.linalg.matrix_rank(np.array(mats).reshape(-1,16),tol=1e-10)
                assert rank==(4 if target<1e-10 else 8)
                writer.writerow([label,time,dim,spread,rank])
    with (out/(tag+'_plateau.csv')).open('w',newline='') as f:
        writer=csv.writer(f,lineterminator='\n')
        writer.writerow('shape k fall mean pairing shifted inverse'.split())
        for shape in (1,2):
            edges=[-.65,-.35-r,-.35+r,-r]
            x,q=grid(n,np.r_[edges,C-W,C+W])
            h,d=ramp((x[:,None]-C)/W)
            def plateau(x,offset):
                l,dl=transition(x,edges[0]+offset,edges[1]+offset,shape)
                z,dz=transition(x,edges[2]+offset,edges[3]+offset,shape)
                return l-z,dl-dz
            p,dp=plateau(x,0.)
            moved=plateau(x+.625,.625)[0]
            transfer=-q@(dp*(h[:,2]-h[:,1])/4)
            assert abs(transfer+.25)<1e-10
            for k in (-1,1):
                for fall in (0,-1):
                    b=np.array([.5,.25-k/8,.25+k/8,fall])
                    m=q@(p*(d@b))
                    pair=-q@(dp*(h@b))
                    shift=q@(moved*(d@b))
                    inv=m-k*transfer
                    assert max(abs(m-b[1]),abs(pair-m),abs(shift-m),abs(inv-(.25+k/8)))<1e-10
                    writer.writerow([shape,k,fall,m,pair,shift,inv])


def run(tag,out):
    assert tag in ('dev','fresh')
    out.mkdir(exist_ok=True,parents=True)
    geom=polygon(dict(shapes())['O'])[1]
    L=length([0],geom[0],geom[2])
    assert abs(L-3.057141839)<1e-8
    times=[.25,.5,1] if tag=='dev' else [.375,.875]
    s=np.array([0]+[v for t in times+[L/(2*pi)] for v in (t,-t)])
    r,c,width=(.10,-.35,.05) if tag=='dev' else (.125,-.32,.045)
    controls(out,tag,r,s,256)
    with (out/(tag+'_response.csv')).open('w',newline='') as file:
        writer=csv.writer(file,lineterminator='\n')
        writer.writerow('radius centre width time n cut response mehler gap refine tail moment exact passed'.split())
        old={}
        for n in (64,128,256,512):
            passed=True
            prev=None
            for cut in (8,16,24):
                y,m,e=response(r,s,c,width,n,cut,0)
                v=response(r,s,c,width,n,cut,1)
                a=np.column_stack([y,v])
                for i,t in enumerate(s):
                    scale=max(1,abs(y[i]))
                    gap=abs(y[i]-v[i])/scale
                    change=max(abs(a[i]-old[cut][i]))/scale if cut in old else None
                    tail=max(abs(a[i]-prev[i]))/scale if prev is not None else None
                    ok=(change is not None and tail is not None and max(tail,change)<1e-8
                        and max(gap,abs(m-e))<1e-7 and abs(y[0])<1e-8)
                    writer.writerow([r,c,width,t,n,cut,y[i],v[i],gap,change,tail,m,e,int(ok)])
                    if cut==24:
                        passed &= ok
                old[cut]=a
                prev=a
            print(tag,n,passed,y,'moment',m,e,flush=True)
            if passed and n>=256:
                return
        raise RuntimeError('unresolved')


if __name__=='__main__':
    run(sys.argv[1],Path(sys.argv[2]))
