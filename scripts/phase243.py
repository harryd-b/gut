"""Neutral S3 derivative invariants and the Phase 209 information kernel."""
import csv
from pathlib import Path
from phase207 import core, eye, rule, np

OUT=Path(__file__).resolve().parents[1]/'data'/'phase243'


def save(name,header,rows):
    with (OUT/name).open('w',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow(header.split())
        w.writerows(rows)


def tensor_checks():
    rng=np.random.default_rng(243)
    rows=[]
    for rank in (1,2,3):
        for i in range(32):
            v=rng.normal(size=(4,rank))@rng.normal(size=(rank,3))
            gram=v@v.T
            t=np.trace(gram)
            s=np.trace(gram@gram)
            X=t*eye-v.T@v
            curv=0.
            for a in v:
                for b in v:
                    F=np.outer(a,b)-np.outer(b,a)
                    curv+=np.trace(F@F)
            direct=np.trace(X@X)/2+curv/12
            reduced=(t*t+2*s)/3
            np.testing.assert_allclose(direct,reduced,rtol=2e-13)
            rows.append([rank,i,t*t,s,direct,reduced])
    mat=np.array(rows)[:,2:4]
    assert np.linalg.matrix_rank(mat)==2
    np.testing.assert_allclose(np.linalg.lstsq(mat,np.array(rows)[:,4],rcond=None)[0],
                               [1/3,2/3],atol=1e-12)
    save('tensor.csv','rank sample trace_squared trace_of_square direct reduced',rows)


def texture(n,R,warp,sign):
    r,w=rule(n)
    r,w=r*R,w*R
    x=np.outer(r,[.36,.48,.8])
    h=R*1e-4*256/n
    def u(y):
        z=y/R
        factor=1+warp*np.maximum(0,1-(z*z).sum(1)/.75**2)
        return core(z*factor[:,None],sign*eye)
    grad=np.stack([(u(x+h*d)-u(x-h*d))/(2*h) for d in eye],axis=-1)
    g=grad.transpose(0,2,1)@grad
    t=np.trace(g,axis1=1,axis2=2)
    s=(g*g).sum((1,2))
    volume=4*np.pi*r*r*w
    dq=-volume*np.linalg.det(np.concatenate([u(x)[...,None],grad],axis=2))/(2*np.pi**2)
    assert abs(dq.sum()-sign)<3e-6
    A=volume@(t*t)
    B=volume@s
    # Shell theorem for the angular average of 1/|x-y|. Diagonal quadrature
    # converges more slowly than local densities due to the derivative kink.
    info=dq@(1/np.maximum.outer(r,r))@dq/4
    return np.array([dq.sum(),volume@t/2,A,B,(A-B)/2,(A+2*B)/3,info]),dq


def cores():
    rows=[]
    pairs=[]
    for n in (256,512,1024):
        r,w=rule(n)
        for warp in (0.,.35):
            base,q=texture(n,1.,warp,1)
            for sign in (-1,1):
                for R in (.5,1.,2.,4.):
                    v,dq=texture(n,R,warp,sign)
                    np.testing.assert_allclose(v[2:]*R,base[2:],rtol=1e-9)
                    np.testing.assert_allclose(v[1]/R,base[1],rtol=1e-9)
                    rows.append([n,warp,sign,R,*v])
                # Unit cores, disjoint supports. Average potential from the
                # first spherical core over each shell of the second.
                v,dq=texture(n,1.,warp,sign)
                for d in (2,4,8,16):
                    distance=np.sqrt(d*d+r[:,None]**2+2*d*r[:,None]*(2*r-1))
                    assert distance.min()>.75
                    cross=q.sum()*(dq@(1/distance)@w)/2
                    assert abs(2*d*cross-sign)<6e-6
                    pairs.append([n,warp,sign,d,cross,2*d*cross])
    save('cores.csv','nodes warp sign R degree E2_over_f2 A B area_square heat_density_integral P',rows)
    save('pairs.csv','nodes warp relative_sign d delta_P twice_d_delta_P',pairs)
    print([x for x in rows if x[0]==512 and x[2:4]==[1,1.]])


def lattice():
    # Unit-speed great circle wave. Two equally normalized gradient stencils.
    rows=[]
    for h in (.2,.1,.05,.025):
        for stride in (1,2):
            val=2*np.sin(stride*h/2)**2/(stride*h)**2
            c=(val-.5)/h**2
            assert abs(c+stride**2/24)<.001
            rows.append([h,stride,val,c])
    save('stencil.csv','spacing stride density scaled_correction',rows)


if __name__=='__main__':
    OUT.mkdir(exist_ok=True,parents=True)
    tensor_checks()
    cores()
    lattice()
