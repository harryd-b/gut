"""Two winding samples. No spatial kernel or electromagnetic Hamiltonian."""
from pathlib import Path
from itertools import product
import numpy as np
from scipy.linalg import expm
from scipy.spatial.transform import Rotation
from phase307 import gamma, generator
from phase161 import save

out = Path(__file__).resolve().parents[1]/'data'/'phase316'
I = np.eye(4)
J = np.eye(16)
kron = np.kron
G = gamma[1:]
T = sum(kron(g,g) for g in G)
A = kron(gamma[0],I)
B = kron(I,gamma[0])
axes = np.eye(3)
rot = Rotation.create_group('O').as_matrix()


def dot(v):
    return np.einsum('i,ijk->jk',v,G)


def partial(M):
    z = M.reshape(4,4,4,4)
    return np.trace(z,axis1=1,axis2=3), np.trace(z,axis1=0,axis2=2)


def near(x,y):
    np.testing.assert_allclose(x,y,atol=2e-12,rtol=0)


def twirl(q, u, v, ca=0., cb=0.):
    def local(c,n):
        return (I+q*(c*gamma[0]+np.sqrt(1-c*c)*dot(n)))/4
    rho = sum(kron(local(ca,r@u),local(cb,r@v)) for r in rot)/len(rot)
    a,b = partial(rho)
    near(a,(I+q*ca*gamma[0])/4)
    near(b,(I+q*cb*gamma[0])/4)
    t = q*q*np.sqrt((1-ca**2)*(1-cb**2))*(u@v)/3
    near(rho,kron(a,b)+t*T/16)
    return rho


def inspect(rho, probe=T, s=.5):
    assert np.linalg.eigvalsh(rho).min()>0
    a,b = partial(rho)
    K = generator(rho)
    L = K-kron(generator(a),I)-kron(I,generator(b))
    left,right = partial(L)
    V = L-(kron(left,I)+kron(I,right))/4+np.trace(L)*J/16
    for p in partial(V):
        near(p,0)
    coeff = np.trace(probe@V).real/np.trace(probe@probe).real
    U = expm(1j*s*K)
    Y = U@A@U.conj().T
    comm = np.linalg.norm(Y@B-B@Y)/4
    return [coeff,np.linalg.norm(V)/4,-np.trace(rho@L).real,comm]


def reduction():
    # Finite correlated environment. D is diagonal in the register sectors.
    rng = np.random.default_rng(316)
    H = rng.normal(size=(4,4))+1j*rng.normal(size=(4,4))
    env = H@H.conj().T
    env /= np.trace(env)
    X,Y = G[0],G[1]
    r = kron((I+.5*X)/4,(I+.5*Y)/4)
    Z = np.diag([1.,-1.])
    D0 = kron(kron(X,I),kron(Z,np.eye(2)))+kron(kron(I,Y),kron(np.eye(2),Z))
    rows = []
    for g in (0.,.3,1.):
        D = expm(1j*g*D0)
        full = D@kron(r,env)@D.conj().T
        red = np.trace(full.reshape(16,4,16,4),axis1=1,axis2=3)
        near(red,r)
        rows.append([g,np.linalg.norm(full-kron(r,env)),np.linalg.norm(red-r)])
    save(out,'reduction','g full_change register_change',rows)


def controls():
    rows = []
    q = .5
    for a,b in product((-1,1), repeat=2):
        ra,rb = [(I+e*q*G[2])/4 for e in (a,b)]
        for d in (0.,.2,.4):
            rho = sum(kron(ra+a*h*d*G[0]/4,rb+b*h*d*G[0]/4) for h in (-1,1))/2
            x,y = partial(rho)
            near(x,ra)
            near(y,rb)
            obs = inspect(rho,kron(G[0],G[0]))
            if d==0:
                near(obs,0)
            else:
                assert a*b*obs[0]<0 and obs[-1]>0
            rows.append([a,b,d,*obs])
    save(out,'fixed','degreeA degreeB noise coefficient interaction_rms mutual_info commutator',rows)


def signs():
    rows = []
    for q in (.2,.5,.8):
        for ca,cb in [(0.,0.),(.3,-.6)]:
            ref = twirl(q,axes[0],axes[0],ca,cb)
            for a,b in product((-1,1),repeat=2):
                U = (A if a<0 else J)@(B if b<0 else J)
                rho = twirl(q,a*axes[0],b*axes[0],ca,cb)
                near(rho,U@ref@U)
                near(np.linalg.eigvalsh(rho),np.linalg.eigvalsh(ref))
                near(inspect(rho,U@T@U),inspect(ref))
                obs = inspect(rho)
                if ca==cb==0:
                    t = a*b*q*q/3
                    near(obs[0],-(np.arctanh(3*t)+np.arctanh(t))/4)
                rows.append([q,ca,cb,a,b,*obs,inspect(rho,U@T@U)[0]])
    save(out,'signs','q cosA cosB degreeA degreeB coefficient interaction_rms mutual_info commutator moved_coefficient',rows)


def geometry():
    rows = []
    for r in (3,6,12,24,48):
        for angle in (0,60,90,120,180):
            z = np.deg2rad(angle)
            # Translating either compact core keeps its internal sample fixed.
            rho = twirl(.5,axes[0],np.array([np.cos(z),np.sin(z),0]))
            a,b = partial(rho)
            for share in (0,.5,1):
                obs = inspect(share*rho+(1-share)*kron(a,b))
                if angle==90 or share==0:
                    near(obs,0)
                rows.append([r,angle,share,*obs])
    save(out,'sampling','separation angle shared_fraction coefficient interaction_rms mutual_info commutator',rows)
    full = [v[3] for v in rows if v[1]==0 and v[2]==1]
    near(full,full[0])
    # Three labelled orthogonal samples of each core share one proper rotation.
    witness = []
    for a,b in product((-1,1),repeat=2):
        values = []
        for r in rot:
            # Epsilon contraction of the three gamma expectations.
            def chi(e):
                states = [(I+.5*e*dot(r@n))/4 for n in axes]
                return np.linalg.det([[np.trace(s@g).real for g in G] for s in states])
            values.append([chi(a),chi(b)])
        x,y = np.array(values).T
        near(x,a/8)
        near(y,b/8)
        cov = np.mean(x*y)-x.mean()*y.mean()
        near(cov,0)
        witness.append([a,b,x.mean(),y.mean(),np.mean(x*y),cov])
    save(out,'degree','degreeA degreeB chiA chiB pair connected',witness)


def flow():
    rho = twirl(.5,axes[0],axes[0])
    rows = []
    for s in (0,.01,.1,.5,1.,2.):
        avg = np.zeros_like(T)
        for r in rot:
            local = (I+.5*dot(r@axes[0]))/4
            U = expm(1j*s*generator(kron(local,local)))
            avg += U@A@U.conj().T/len(rot)
        conditional = np.linalg.norm(avg@B-B@avg)/4
        near(conditional,0)
        spread = inspect(rho,s=s)[-1]
        if s>0:
            assert spread>1e-4
        rows.append([s,spread,conditional])
    save(out,'flow','modular_time mixed_generator conditional_average',rows)


def phases():
    rows = []
    w,E = np.linalg.eigh(T)
    for sign in (-1,1):
        # Equatorial path with changing relative direction, fixed T basis.
        path = [twirl(.5,axes[0],sign*np.array([np.cos(z),np.sin(z),0]))
                for z in np.arange(32)*2*np.pi/32]
        for r in path:
            near(r@T,T@r)
        K = generator(path[0])
        H = E.conj().T@K@E
        near(H,np.diag(np.diag(H)))
        for j in (1,3):
            levels = np.diag(H).real
            gap = levels[np.argmin(abs(w-j))]-levels[np.argmin(abs(w+j))]
            near(gap,-2*np.arctanh(j*sign/12))
            rows.append([sign,j,gap,-.5*gap])
    save(out,'phases','degree_product fixed_channel gap phase_at_half',rows)


if __name__=='__main__':
    out.mkdir(exist_ok=True,parents=True)
    reduction()
    controls()
    signs()
    geometry()
    flow()
    phases()
