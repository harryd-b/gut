"""Independent linearised and full evolutions of the Phase 300 loop."""
from phase300 import static,rhs,mu,np,out as prior
import csv,sys
out=prior.parent/'phase302'
out.mkdir(exist_ok=True)
groups={'main':(32,.05,['reference','half','quarter','negative','mirror','null','core']),
        'waves':(32,.05,['k2','k5','narrow','wide','cosine'])}
for name,length,g in [('flat',32,0),('weak',32,.025),('strong',32,.075),
                      ('short',24,.05),('long',40,.05)]:
    groups[name]=(length,g,[name])

def save(name,rows):
    with (out/(name+'.csv')).open('w',newline='') as stream:
        writer=csv.DictWriter(stream,fieldnames=rows[0],lineterminator='\n')
        writer.writeheader()
        writer.writerows(rows)

def evolve(group,n):
    length,g,cases=groups[group]
    beta=1/g if g else 0
    h=1/n
    x=np.arange(-length/2,length/2,h)
    rest=static(x,h,g)
    F,_,L,_=rest[:,0]
    N=np.exp(L)
    k=len(x)//2
    def D(z):
        return (np.roll(z,2,-1)-8*np.roll(z,1,-1)+8*np.roll(z,-1,-1)-np.roll(z,-2,-1))/(12*h)
    T=D(F-x*2*np.pi/length)+2*np.pi/length
    B=D(L)
    M=h*np.sum(T*T/N+beta*B*B)
    def project(f,l):
        return -h*(f@(T/N)+beta*(l@B))/M
    y=np.repeat(rest,len(cases),axis=1)
    for i,case in enumerate(cases):
        off={'null':0,'mirror':-.5}.get(case,.5)
        z=(x-off)%length-length/2
        width={'narrow':2,'wide':4}.get(case,3)
        carrier={'k2':2,'k5':5}.get(case,3)
        wave=np.cos if case=='cosine' else np.sin
        profile=wave(carrier*z)*np.cos(np.pi*np.clip(z/width,-1,1)/2)**4
        if case=='core':
            win=np.cos(np.pi*np.clip(x,-2,2)/4)**4
            profile=win*(np.sin(4*x)+np.cos(4*x))
            profile-=win*(profile@T)/(win@T)
        y[1,i]=profile*{'half':.06,'quarter':.03,'negative':-.12}.get(case,.12)
    # First variation of the same edge Hamiltonian, without nonlinear feedback.
    sin,cos=np.sin(F),np.cos(F)
    grad=np.diff(F,append=F[0]+2*np.pi)/h
    edge=(N+np.roll(N,-1))/2
    e0=1-cos+.25*(grad**2+np.roll(grad,1)**2)
    def linear(a):
        u,p,v,w=a
        dn=N*v
        du=(np.roll(u,-1,1)-u)/h
        flux=edge*du+.5*(dn+np.roll(dn,-1,1))*grad
        dp=(flux-np.roll(flux,1,1))/h-N*cos*u-dn*sin
        de=sin*u+.5*(grad*du+np.roll(grad*du,1,1))
        dw=(np.roll(v,-1,1)+np.roll(v,1,1)-2*v)/h**2-mu**2*v-g*(dn*e0+N*de)
        return np.array([N*p,dp,w,dw])
    a=y-rest
    rng=np.random.default_rng(302)
    test=rng.normal(size=rest.shape)
    fd=(rhs(rest+1e-5*test,h,g)-rhs(rest-1e-5*test,h,g))/2e-5
    assert np.linalg.norm(fd-linear(test))<1e-8*np.linalg.norm(fd)
    initial=project(N*y[1],y[3])
    def local(u,ut,v,w):
        r=u+project(u,v)[:,None]*T
        rt=ut+project(ut,w)[:,None]*T
        Z=r+1j*rt/np.sqrt(10)
        z=Z[:,k]
        return abs(z),(z.conj()*(Z[:,k+1]-Z[:,k-1])).imag/(2*h*M)
    def sample(t):
        f,p,l,w=y
        u,j,v,b=a
        field=h*(j*D(u)).sum(1)/M
        clock=h*beta*(b*D(v)).sum(1)/M
        metric=-h*(T*j*v).sum(1)/M
        vel=project(np.exp(l)*p,w)
        amp,current=local(f-F,np.exp(l)*p,l-L,w)
        amp1,current1=local(u,N*j,v,b)
        total=-h*((p*(T+D(f-F))).sum(1)+beta*(w*(B+D(l-L))).sum(1))
        values=np.column_stack([project(f-F,l-L),vel-initial,field,clock,metric,amp,current,
                                amp1,current1,total-M*initial,initial])
        assert np.isfinite(values).all()
        for case,row in zip(cases,values):
            rows.append(dict(case=case,n=n,length=length,g=g,M=M,t=t,**dict(zip(
                'position recoil field clock metric amplitude current amp1 current1 drift launch'.split(),row))))
    dt=h/4
    def advance(fun,y):
        a=fun(y)
        b=fun(y+.5*dt*a)
        c=fun(y+.5*dt*b)
        y+=dt/6*(a+2*b+2*c+fun(y+dt*c))
    def nonlinear(y):
        return rhs(y,h,g)
    rows=[]
    for i in range(440*n):
        if i%(n//2)==0:
            sample(i*dt)
        advance(linear,a)
        advance(nonlinear,y)
    sample(110)
    save(group+str(n),rows)
    print(group,n,flush=True)

if __name__=='__main__':
    for group in sys.argv[1:] or groups:
        for n in ([8,16,32] if group=='main' else [16,32]):
            evolve(group,n)
    if len(sys.argv)==1 or 'main' in sys.argv:
        groups['verify']=(32,.05,['reference','negative'])
        evolve('verify',64)
