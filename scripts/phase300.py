"""One winding on a loop with a reciprocal scalar clock. Model units."""
from pathlib import Path
import csv
import numpy as np
from scipy.sparse import diags, bmat
from phase291dynamic import raw, folder, json, radii

out=folder.parent/'phase300'
out.mkdir(exist_ok=True)
def save(name,rows):
    with (out/(name+'.csv')).open('w',newline='') as f:
        writer=csv.DictWriter(f,fieldnames=rows[0],lineterminator='\n')
        writer.writeheader()
        writer.writerows(rows)

def radial():
    rows=[]
    for n in (80,120):
        seed=json.loads((folder/f'seed{n}_23.75.json').read_text())
        x=np.array(seed['grid'])
        r=x+6*(x-np.arctan(x))
        ids=np.array(seed['indices'])-1
        f=np.array(seed['F'])
        j=np.where(f<=-np.pi/2)[0][0]
        for sign in (-1,1):
            data=raw(n,0,0,sign*.0001)
            for row in data:
                # The archive has sparse radial taps. Interpolate only the perturbation.
                a,b=f[j-1:j+1]+np.interp(r[j-1:j+1],r[ids],row[6::4])
                half=r[j-1]+(r[j]-r[j-1])*(-np.pi/2-a)/(b-a)
                assert a>=-np.pi/2>=b and row[2]>0
                rows.append(dict(n=n,sign=sign,t=row[0],mass=row[1],Nmin=row[2],clock=row[3],
                                 half=half,tail=row[6+4*radii.index(8)]))
    save('radial',rows)

mu=.6
def fields(y,h,g):
    f,p,l,w=y
    nu=np.exp(l)
    grad=np.diff(f,axis=-1,append=f[:,:1]+2*np.pi)/h
    prev=np.roll(grad,1,axis=1)
    stress=(nu+np.roll(nu,-1,axis=1))*grad/2
    energy=.5*p*p+1-np.cos(f)+.25*(grad**2+prev**2)
    acc=(stress-np.roll(stress,1,axis=1))/h-nu*np.sin(f)
    lap=(np.roll(l,1,axis=1)+np.roll(l,-1,axis=1)-2*l)/h**2
    return nu,energy,acc,lap-mu**2*l-g*nu*energy

def rhs(y,h,g):
    nu,e,a,b=fields(y,h,g)
    return np.array([nu*y[1],a,y[3],b])

def static(x,h,g):
    from scipy.sparse.linalg import spsolve
    n=len(x)
    y=np.zeros((4,1,n))
    y[0,0]=4*np.arctan(np.exp(x))
    # Newton solve with a pinned crossing to remove the translation zero mode.
    from scipy.optimize._numdiff import approx_derivative
    pattern=diags([np.ones(n-abs(i)) for i in (1-n,-1,0,1,n-1)],(1-n,-1,0,1,n-1))
    pattern=bmat([[pattern,pattern],[pattern,pattern]],format='csr')
    def residual(z):
        y[::2,0]=z.reshape(2,n)
        a,b=fields(y,h,g)[2:]
        a[0,n//2]=z[n//2]-np.pi
        return np.r_[a[0],b[0]]
    z=y[::2,0].flatten()
    for _ in range(10):
        r=residual(z)
        if max(abs(r))<1e-10:
            break
        z-=spsolve(approx_derivative(residual,z,sparsity=pattern),r)
    assert np.max(abs(rhs(y,h,g)))<1e-9
    return y

def evolve(length,centres,h,g,amp):
    x=np.arange(-length/2,length/2,h)
    dt=h/4
    y=np.repeat(static(x,h,g),len(centres)+1,axis=1)
    z=(x-centres[:,None]+length/2)%length-length/2
    y[1,1:]=amp*np.sin(3*z)*np.cos(np.pi*np.clip(z,-3,3)/6)**4
    data=[]
    for i in range(round(26/dt)+1):
        if i%round(.25/dt)==0:
            f,p,l,w=y
            nu,e,*_=fields(y,h,g)
            E=nu*e+(w*w+mu**2*l*l+((np.roll(l,-1,axis=1)-l)/h)**2)/(2*(g or 1))
            j=np.argmax(f>=np.pi,axis=1)
            assert np.all(np.sum(np.diff((f>=np.pi).astype(int),axis=1)!=0,axis=1)==1)
            m=np.arange(len(j))
            pos=x[j-1]+h*(np.pi-f[m,j-1])/(f[m,j]-f[m,j-1])
            k=len(x)//2
            # Fixed local detector of the physical field time derivative.
            signal=(nu*p)[:,k]
            degree=np.sum(np.angle(np.exp(1j*np.diff(f,axis=1,append=f[:,:1]))),axis=1)/(2*np.pi)
            data.append(np.array([pos,signal,h*E.sum(1),nu[:,k],degree,nu.max(1)]))
        if i==round(26/dt):
            break
        a=rhs(y,h,g)
        b=rhs(y+dt*a/2,h,g)
        c=rhs(y+dt*b/2,h,g)
        y+=dt/6*(a+2*b+2*c+rhs(y+dt*c,h,g))
    arr=np.array(data)
    assert np.isfinite(arr).all()
    return arr

def experiment(h,g,amp,offsets):
    loop=evolve(32,16+offsets,h,g,amp)
    line=evolve(80,np.r_[16+offsets,-16+offsets],h,g,amp)
    t=np.arange(len(loop))*.25
    def changes(data):
        return data[:,:,1:]-data[:,:,:1]
    obs=changes(loop)
    left,right=np.split(changes(line),2,axis=2)
    rows=[]
    for i,dx in enumerate(offsets):
        v,a,b=[s[:,1,i] for s in (obs,left,right)]
        X,A,B=[s[:,0,i] for s in (obs,left,right)]
        den=a@a+b@b
        summary=dict(h=h,g=g,amp=amp,offset=dx,overlap=2*(a@b)/den,
            intensity=v@v/den,residual=np.linalg.norm(v-a-b)/np.sqrt(den),
            shift=X[-1],sumShift=A[-1]+B[-1],peak=max(abs(X)),
            extra=max(abs(X-A-B)),clockRange=np.ptp(loop[:,3,i+1]),
            early=max(abs(v[t<=9]))/max(abs(v)),signal=v@v*.25)
        rows.append(summary)
        if dx in (0,.5,1):
            for j,T in enumerate(t):
                traces.append(dict(h=h,g=g,amp=amp,offset=dx,t=T,position=X[j],additive=A[j]+B[j],
                             field=v[j],first=a[j],second=b[j],clock=loop[j,3,i+1]))
    for L,arr in [(32,loop),(80,line)]:
        check=dict(h=h,g=g,amp=amp,L=L,drift=np.max(abs(arr[:,2]/arr[0,2]-1)),
            winding=np.max(abs(arr[:,4]-1)),maxSpeed=arr[:,5].max(),coreClock=arr[0,3,0],
            staticMotion=max(abs(arr[:,0,0])))
        print(check,flush=True)
        checks.append(check)
    return rows

if __name__=='__main__':
    radial()
    traces,checks,rows=[],[],[]
    for h,g,amp,n in [(.125,.05,.12,33),(.0625,.05,.12,65),(.0625,0,.12,33),
                      (.0625,.05,.06,17),(.03125,.05,.12,9)]:
        rows.extend(experiment(h,g,amp,np.linspace(-2,2,n)))
        save('checks',checks)
        save('scan',rows)
        save('traces',traces)
