"""Conditional two-path quantisation, modular reconstruction and detector tests."""
from phase297geometry import np,csv,out,write
from itertools import product
from scipy.linalg import expm
from phase291seed import background,fields

with (out.parent/'phase296'/'controls.csv').open() as f:
    control=next(row for row in csv.DictReader(f) if row['h']=='0.01')
D=float(control['tailD']);k=float(control['kappa']);s=float(control['s'])
G=4*np.pi*k
mass=D/(2*G)
grav=G*mass**2
width=2.
v=.9
I=np.eye(2);X=np.array([[0,1],[1,0]]);Z=np.diag([1,-1]);Y=1j*X@Z
P=(X,Y,Z);K=np.kron
XX=K(X,X);ZZ=K(Z,Z)
one=(I+v*X)/2
start=K(one,one)
Id=K(I,I)
def state(angle,initial=start):
    u=np.exp(.5j*angle*ZZ.diagonal())
    return u[:,None]*initial*u.conj()
def lapse(r):
    *_,N,A,hy=fields(background(s*100,k),np.log(r))
    return A*np.sqrt(N)
def rates(d):
    r=np.hypot(d,width)
    g=grav*(1/d-1/r)
    return dict(gravity=g,vector=(s*(1/d-1/r)+(1-s)*(np.exp(-d)/d-np.exp(-r)/r))/(4*np.pi),
                lapseProxy=mass*(lapse(r)-lapse(d)))
def reduced(r):
    t=r.reshape(2,2,2,2)
    return t.trace(axis1=1,axis2=3),t.trace(axis1=0,axis2=2)
def generator(r):
    w,u=np.linalg.eigh(r)
    assert w.min()>1e-8
    return (u*(-np.log(w)))@u.conj().T
def expval(r,x):
    return np.trace(r@x).real
def diagnostic(r):
    assert np.min(np.linalg.eigvalsh(r))>0 and abs(np.trace(r)-1)<1e-10
    a,b=reduced(r)
    mod=generator(r)
    ca,cb=reduced(mod)
    corr=mod-K(ca/2,I)-K(I,cb/2)+np.trace(mod)*Id/4
    coupling=np.array([[expval(corr,K(x,y))/4 for y in P] for x in P])
    strength=np.linalg.svd(coupling,compute_uv=False)
    vek=np.linalg.eigvalsh(r.reshape(2,2,2,2).transpose(0,3,2,1).reshape(4,4))
    T=np.array([[expval(r,K(x,y)) for y in P] for x in P])
    sv=np.linalg.svd(T,compute_uv=False)
    return dict(localA=expval(a,X),localB=expval(b,X),joint=np.linalg.norm(corr)/2,
          k1=strength[0],k2=strength[1],k3=strength[2],
          localClock=np.ptp(np.linalg.eigvalsh(generator(a))),negativity=-np.minimum(vek,0).sum(),
          optimal=2*np.linalg.norm(sv[:2]),modularDrift=np.linalg.norm(mod@r-r@mod))

def bell(r,saveTo=None,label=''):
    p=np.empty((2,2,2,2))
    for i,a in enumerate((Y,Z)):
        for j,b in enumerate((-(Z+Y)/np.sqrt(2),-(Z-Y)/np.sqrt(2))):
            for m,u in enumerate((1,-1)):
                for n,w in enumerate((1,-1)):
                    p[i,j,m,n]=expval(r,K(I+u*a,I+w*b))/4
                    if saveTo is not None:saveTo.append(dict(case=label,a=i,b=j,A=u,B=w,conditional=p[i,j,m,n],joint=p[i,j,m,n]/4))
    assert np.min(p)>-1e-10 and np.max(abs(p.sum((2,3))-1))<1e-10
    ns=max(abs(np.diff(p.sum(3),axis=1)).max(),abs(np.diff(p.sum(2),axis=0)).max())
    E=np.einsum('ijkl,k,l->ij',p,[1,-1],[1,-1])
    return dict(fixed=abs(E.sum()-2*E[1,1]),signal=ns)
def record(r,**meta):return dict(**meta,**diagnostic(r),**bell(r))

def controls():
    a=.5*np.pi
    ent=state(a)
    dephase=(ent+K(Z,I)@ent@K(Z,I))/2
    # Match marginal states and the HS interaction norm using a diagonal classical table.
    norm=diagnostic(ent)['joint']
    classical=(Id+np.tanh(norm)*ZZ)/4
    cases={'independent':Id/4,'classical':classical,'prepared':ent,'pathRecord':dephase,
           'initial':start,'fixedTime':state(10000*rates(8)['gravity'])}
    joint=[];table=[]
    for name,r in cases.items():
        joint.append(record(r,case=name))
        bell(r,table,name)
    assert max(np.linalg.norm(x-I/2) for r in list(cases.values())[:4] for x in reduced(r))<1e-12
    assert abs(diagnostic(classical)['joint']-norm)<1e-12
    write('controls',joint);write('settings',table)
    # Direct test of local basis invariance and non-identifiability of the clock.
    U=K(expm(.73j*Z),expm(.42j*Y))
    for name,r in cases.items():
        m=diagnostic(r);n=diagnostic(U@r@U.conj().T)
        for key in ('negativity','joint','optimal','k1','k2','k3'):assert abs(m[key]-n[key])<1e-11
    return joint

def time_scan():
    rows=[];scans=[]
    for d in [4,8,16,32,64]:
        info=rates(d);g=info['gravity']
        times={'fixed':10000.,'cubic':10000*(d/8)**3,'firstPeak':np.pi/(2*g)}
        for kind,t in times.items():
            for case,rate in [('gravity',g),('vector',info['vector']),('both',g+info['vector']),('lapseProxy',info['lapseProxy']),('meanClock',0)]:
                r=state(rate*t)
                rows.append(record(r,d=d,kind=kind,t=t,model=case,rate=rate,angle=t*rate))
                if case=='gravity':
                    assert abs(rows[-1]['fixed']-2*np.sqrt(2)*v*abs(np.sin(rate*t)))<1e-10
                    assert abs(rows[-1]['joint']-np.sqrt(2)*np.arctanh(v)*abs(np.sin(rate*t)))<1e-10
        # After switching off cross coupling, let each clock run independently.
        u=K(expm(-.5j*Z*lapse(d)*19),expm(-.5j*Z*lapse(np.hypot(d,width))*37))
        r=state(10000*rates(8)['gravity'])
        transported=record(u@r@u.conj().T,d=d,kind='transport',t=10000.,model='localOnly',rate=0,angle=0)
        for key in ('optimal','negativity','joint'):assert abs(transported[key]-diagnostic(r)[key])<1e-10
        rows.append(transported)
    for visibility in (.3,.5,.7,.9):
        x=(I+visibility*X)/2
        for a in np.linspace(0,2*np.pi,241):
            scans.append(record(state(a,K(x,x)),visibility=visibility,angle=a))
            m=scans[-1]
            assert abs(m['negativity']-max(0.,(visibility**2+2*visibility*abs(np.sin(a))-1)/4))<1e-11
            assert abs(m['k2']-np.arctanh(visibility)*abs(np.sin(a)))<1e-11
    write('distance',rows);write('phase',scans)
    assert max(q['signal'] for q in rows+scans)<1e-12
    return rows

def apparatus():
    # Detector energy gap mass. A's conditional gravitational field changes detector time.
    r=state(np.pi/2);probe=(I+X)/2
    initial=K(r,probe)
    rows=[]
    for d in [4,8,16]:
        tau=G*mass*(1/d-1/(d+width))
        for fraction in np.linspace(0,2,81):
            t=fraction*np.pi/(mass*tau)
            delay=tau*t
            unit=expm(.25j*delay*mass*K(K(Z,I),Z))
            full=unit@initial@unit.conj().T
            red=full.reshape(4,2,4,2).trace(axis1=1,axis2=3)
            z=K(Z,I);eta=np.cos(mass*delay/2)
            predicted=(1+eta)*r/2+(1-eta)*z@r@z/2
            recovery=np.linalg.norm(unit.conj().T@full@unit-initial)
            assert np.linalg.norm(red-predicted)<1e-12 and recovery<1e-12
            rows.append(record(red,d=d,t=t,delay=delay,fraction=fraction,overlap=eta,
                               recovery=recovery,energyDrift=abs(expval(full-initial,K(K(Z,I),Z)))))
    write('detector',rows)
    return rows

if __name__=='__main__':
    print('G, mass, Gm²',G,mass,grav)
    print(controls()[:4])
    r=time_scan()
    for b in r:
        if b['kind']=='fixed' and b['model']=='gravity':print(b)
    print('detector',apparatus()[40])
    local=[dict(A0=a,A1=b,B0=c,B1=d,S=a*(c+d)+b*(c-d)) for a,b,c,d in product([1,-1],repeat=4)]
    assert max(abs(z['S']) for z in local)==2
    write('local',local)
