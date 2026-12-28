"""Launch from inside the core and compare with a longer loop."""
from phase300 import np,static,rhs,fields,save,mu

def launch(L,h,g):
    x=np.arange(-L/2,L/2,h)
    dt=h/4
    y=np.repeat(static(x,h,g),4,axis=1)
    window=np.cos(np.pi*np.clip(x,-2,2)/4)**4
    odd=window*np.sin(4*x)
    even=window*np.cos(4*x)
    weight=np.gradient(y[0,0],h)
    even-=window*(even@weight)/(window@weight)
    y[1,1:]=.12*np.array([odd,odd+even,odd-even])
    data=[]
    for i in range(round(46/dt)+1):
        if i%round(.25/dt)==0:
            f,p,l,w=y
            nu,e,*_=fields(y,h,g)
            E=nu*e+(w*w+mu**2*l*l+((np.roll(l,-1,axis=1)-l)/h)**2)/(2*(g or 1))
            j=np.argmax(f>=np.pi,axis=1)
            assert np.all(np.sum(np.diff((f>=np.pi).astype(int),axis=1)!=0,axis=1)==1)
            m=np.arange(len(j))
            pos=x[j-1]+h*(np.pi-f[m,j-1])/(f[m,j]-f[m,j-1])
            # Localised topological moment, tapered to exclude distant packets.
            density=(1-np.cos(f))*np.gradient(f,h,axis=1)*np.clip(6-abs(x),0,1)
            moment=(density@x)/density.sum(1)
            data.append(np.array([pos,moment,nu[:,len(x)//2],h*E.sum(1),p[:,len(x)//2+round(8/h)]]))
        if i==round(46/dt):
            break
        a=rhs(y,h,g)
        b=rhs(y+dt*a/2,h,g)
        c=rhs(y+dt*b/2,h,g)
        y+=dt/6*(a+2*b+2*c+rhs(y+dt*c,h,g))
    arr=np.array(data)
    assert np.max(abs(arr[:,3]/arr[0,3]-1))<1e-5
    return arr-arr[:,:,:1]

if __name__=='__main__':
    rows=[]
    for h,g in [(.125,.05),(.0625,.05),(.0625,0),(.03125,.05),(.03125,0)]:
        a,b=[launch(L,h,g) for L in (32,80)]
        for i in range(1,4):
            for j,(s,r) in enumerate(zip(a[:,:,i],b[:,:,i])):
                rows.append(dict(h=h,g=g,mode=i,t=j*.25,loop=s[0],long=r[0],
                    dx=s[0]-r[0],moment=s[1]-r[1],clock=s[2]-r[2],probe=s[4]))
        print(h,g,np.max(abs((a-b)[:,0,2].reshape(-1)[120:])),flush=True)
        save('return',rows)
