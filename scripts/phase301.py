"""Translation and residual phase in the Phase 300 loop."""
from phase300 import np,static,fields,rhs,mu,out as prior
import csv,sys
out=prior.parent/'phase301'
out.mkdir(exist_ok=True)

def save(name,rows):
    with (out/(name+'.csv')).open('w',newline='') as f:
        writer=csv.DictWriter(f,fieldnames=rows[0],lineterminator='\n')
        writer.writeheader()
        writer.writerows(rows)

def run(clock,h,cases,moving=False):
    g=0 if clock=='flat' else .05
    live=clock=='live'
    beta=1/g if live else 0
    x=np.arange(-16,16,h)
    n=len(x)
    k=n//2
    dt=h/4
    rest=static(x,h,g)
    F,_,L,_=rest[:,0]
    N=np.exp(L)
    def D(z):
        return (np.roll(z,2,-1)-8*np.roll(z,1,-1)+8*np.roll(z,-1,-1)-np.roll(z,-2,-1))/(12*h)
    T=D(F-x*np.pi/16)+np.pi/16
    B=D(L) if live else L*0
    M=h*np.sum(T*T/N+beta*B*B)
    def project(f,l):
        return -h*((f@(T/N))+beta*(l@B))/M
    def step(y):
        dy=rhs(y,h,g)
        if not live:
            dy[2:]=0
        return dy
    tangent=rest*0
    tangent[0]=T
    tangent[2]=B
    linear=(step(rest+1e-5*tangent)-step(rest-1e-5*tangent))/2e-5
    null=np.linalg.norm(linear)/np.linalg.norm(tangent)
    y=np.repeat(rest,len(cases),axis=1)
    for i,(tag,off,amp,u) in enumerate(cases):
        z=(x-off)%32-16
        profile=np.sin(3*z)*np.cos(np.pi*np.clip(z,-3,3)/6)**4
        if tag=='core':
            win=np.cos(np.pi*np.clip(x,-2,2)/4)**4
            profile=win*(np.sin(4*x)+np.cos(4*x))
            profile-=win*(profile@T)/(win@T)
        y[1,i]=amp*profile-u*T/N
        y[3,i]=-u*B
    rows=[]
    idx=np.arange(len(cases))
    def sample(t):
        f,p,l,w=y
        nu,e,*_=fields(y,h,g)
        Q=project(f-F,l-L)
        V=project(nu*p,w)
        if moving:
            # Translate the state to the equilibrium frame by Fourier interpolation.
            freq=2j*np.pi*np.fft.rfftfreq(n,h)
            spec=np.fft.rfft([f-x*np.pi/16,l,nu*p,w],axis=-1)
            def align(q):
                return np.fft.irfft(spec*np.exp(freq*q[:,None]),axis=-1)
            ramp=x*np.pi/16-F
            for _ in range(4):
                u,r,_,_=align(Q)
                Q+=project(u+ramp+Q[:,None]*np.pi/16,r-L)
            u,r,ft,lt=align(Q)
            d=u+ramp+Q[:,None]*np.pi/16
            assert max(abs(project(d,r-L)))<1e-10
            df=D(d)
            V=project(ft,lt)/(1-project(df,D(r-L)))
            relative=d+1j*(ft+V[:,None]*(T+df))/np.sqrt(10)
        Z=f-F+Q[:,None]*T+1j*(nu*p+V[:,None]*T)/np.sqrt(10)
        if moving:
            Z=relative
        z=Z[:,k]
        dz=(Z[:,k+1]-Z[:,k-1])/(2*h)
        phase=np.imag(z.conj()*dz)/np.maximum(abs(z)**2,1e-30)
        fx=T+D(f-F)
        lx=D(l)
        momentum=-p*fx-beta*w*lx
        stress=nu*(.5*(p*p+fx*fx)-1+np.cos(f))+.5*beta*(w*w+lx*lx-mu**2*l*l)
        zone=slice(k-round(5/h),k+round(5/h)+1)
        def local(a):
            r=a[:,zone]
            return h*(r.sum(1)-.5*(r[:,0]+r[:,-1]))
        force=stress[:,zone.start]-stress[:,zone.stop-1]
        if clock=='frozen':
            force+=local(-D(N)*e)
        energy=h*np.sum(nu*e+beta*.5*(w*w+mu**2*l*l+((np.roll(l,-1,1)-l)/h)**2),axis=1)
        j=np.argmax(f>=np.pi,axis=1)
        assert np.all(np.sum(np.diff((f>=np.pi).astype(int),axis=1)!=0,axis=1)==1)
        X=x[j-1]+h*(np.pi-f[idx,j-1])/(f[idx,j]-f[idx,j-1])
        values=np.column_stack([Q,V,X,abs(z),np.angle(z),phase,phase/M,energy,h*momentum.sum(1),
                                M*V,local(momentum),force])
        assert np.isfinite(values).all()
        for case,v in zip(cases,values):
            rows.append(dict(clock=clock,h=h,case=case[0],offset=case[1],amp=case[2],launch=case[3],
                M=M,null=null,t=t,**dict(zip('Q V crossing amplitude phase gradient prediction energy totalP modeP localP force'.split(),v))))
    for j in range(round(110/dt)):
        if j%round(.125/dt)==0:
            sample(j*dt)
        a=step(y)
        b=step(y+.5*dt*a)
        c=step(y+.5*dt*b)
        y+=dt/6*(a+2*b+2*c+step(y+c*dt))
    sample(110)
    return rows

if __name__=='__main__':
    clock=sys.argv[1]
    cases=[('core',0,.12,0),('half',.5,.06,0)]+[('speed',.5,.12,u) for u in (-.001,0,.001)]
    for h in (.125,.0625,.03125):
        rows=run(clock,h,cases)
        save(clock+str(round(1/h)),rows)
        print(clock,h,rows[-1]['Q'],flush=True)
    offsets=np.linspace(-2,2,33 if clock=='live' else 17)
    paths=[]
    for group in np.array_split(offsets,4 if clock=='live' else 2):
        paths.extend(run(clock,.0625,[('ensemble',v,.12,0) for v in group]))
    save(clock+'-ensemble',[r for r in paths if r['t']%0.5==0])
