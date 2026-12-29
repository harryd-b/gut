"""Free time evolution and independent continuation parameter."""
from phase305 import solve,EP,solve_bvp,save,np,mu
from phase300 import rhs,fields

def check(sol,v,g,n):
    h=1/n
    x=np.arange(-32,32,h)
    f,r,l,b=sol.sol(abs(x))
    f=np.where(x<0,2*np.pi-f,f)
    b*=np.sign(x)
    y=np.array([f,-v*r/np.exp(l),l,-v*b])[:,None,:]
    rows=[]
    dt=h/2
    for i in range(24*n+1):
        if i%n==0:
            t=dt*i
            f,p,l,w=y[:,0]
            N,e,*_=fields(y,h,g)
            E=h*(N*e+(w*w+.36*l*l+((np.roll(l,-1)-l)/h)**2)/(2*(g or 1))).sum()
            loc=np.interp(np.pi,f,x)
            ref,_,clock,_=sol.sol(abs(x-v*t))
            ref=np.where(x<v*t,2*np.pi-ref,ref)
            rows.append(dict(n=n,g=g,v=v,t=t,x=loc,error=loc-v*t,shape=max(abs(f-ref)),
                     clock=max(abs(l-clock)),energy=E))
        if i==24*n:break
        fun=lambda z:rhs(z,h,g)
        a=fun(y);b=fun(y+dt*a/2);c=fun(y+dt*b/2)
        y+=dt/6*(a+2*b+2*c+fun(y+dt*c))
    return rows

def turn(old):
    rows=[]
    guess=.5
    for center in np.arange(.735,.599,-.005):
        def ode(x,y,param):
            v=param[0]
            f,r,l,b=y
            N=np.exp(l)
            return np.array([r,(N*np.sin(f)-(N+v*v/N)*b*r)/(N-v*v/N),b,
                (.36*l+.05*N*(1-np.cos(f)+.5*(1+v*v/N**2)*r*r))/(1-v*v)])
        def bc(a,b,param):
            return [a[0]-np.pi,a[3],b[0]-2*np.pi,b[2],a[2]-np.log(center)]
        x=np.linspace(0,40,501)
        sol=solve_bvp(ode,bc,x,old.sol(x),p=[guess],tol=3e-8,max_nodes=12000)
        if not sol.success or sol.p[0]>=center:
            print('stop',center,sol.message);break
        guess=sol.p[0];old=sol
        rows.append(EP(old,guess,.05))
        if center-guess<.02:break
    print(max(rows,key=lambda a:a['v']),rows[-1])
    save('turn',rows)

if __name__=='__main__':
    rows=[]
    for g in (0,.05):
        sol=None
        for i in range(11):
            v=i/20
            sol=solve(v,g,sol)
            if i in (4,8,10):
                for n in (32,64):
                    run=check(sol,v,g,n)
                    rows.extend(run)
                    print(run[-1],flush=True)
    save('free',rows)
    turn(sol)
