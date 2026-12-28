"""Independent cubic source and pole subtraction. No time-domain data used."""
from phase288pole import find,coeff,rad,k,fields,background,np,diags,splu
from phase290run import folder,groups
from scipy.integrate import cumulative_simpson
from concurrent.futures import ProcessPoolExecutor
import csv

def save(name,rows):
    with (folder/(name+'.csv')).open('w',newline='') as f:
        out=csv.DictWriter(f,fieldnames=rows[0],lineterminator='\n')
        out.writeheader();out.writerows(rows)

def integral(y,h,origin=0):
    v=np.concatenate([np.broadcast_to(origin,(len(y),))[:,None],y],axis=1)
    def part(x):return cumulative_simpson(x,dx=h,axis=1)
    return part(v.real)+1j*part(v.imag)

def derivatives(y,h):
    z=np.concatenate([-y[1:2],np.zeros(1),y,2*y[-1]-y[-2:-4:-1]])
    d=(z[:-4]-8*z[1:-3]+8*z[3:-1]-z[4:])/(12*h)
    dd=(-z[:-4]+16*z[1:-3]-30*z[2:-2]+16*z[3:-1]-z[4:])/(12*h*h)
    d[-2:]=np.gradient(y[-4:],h,edge_order=2)[-2:]
    dd[-2:]=np.gradient(np.gradient(y[-5:],h,edge_order=2),h,edge_order=2)[-2:]
    return d,dd

def calculate(job):
    p,h,R,eta,*options=job
    s=p/100;w=1-s;c=np.sqrt(w)
    r,Y,om=find(p,1,h,R,.318+.068*(p-23.7023)-.0006j,vector=True)
    _,v,pole=find(p,1,h,R,options[0] if options else .953-.018j,vector=True)
    y1=Y/r[:,None]/[1,c]
    y1/=2*y1[np.argmax(abs(y1[:,0])),0]
    b,B,G=coeff(r,p)
    f,g,j=B+G
    wt=np.full(len(r),h);wt[-1]*=.5
    edge=-coeff(r-h/2,p)[0]/h
    diag=-edge.copy();diag[:-1]-=edge[1:]
    side=np.zeros(2*len(r)-1);side[::2]=wt*j
    lower=np.repeat(edge[1:],2)
    def L(o):return np.array([rad.impedance(R,o,m,1) for m in (0,1)])
    def solve(o,src):
        main=diag[:,None]+wt[:,None]*(np.column_stack([f,g])-(o**2/b)[:,None])
        main[-1]-=L(o)
        mat=diags([lower,side,main.ravel(),side,lower],[-2,-1,0,1,2],format='csc')
        return splu(mat,permc_spec='NATURAL').solve(src.ravel()).reshape(-1,2)
    F,u,V,H,N,A,hy=fields(background(p),np.log(r))
    z0=H/r**2;J0=hy/r**3
    q0=rad.charge(F);fr=u/r
    U0=2*np.sin(F)**2+(s*q0*q0+w*(q0+H)**2)/r**2
    T0=r*r*(fr**2+w*J0**2)
    br=A*(1-N-k*U0)/r
    S0=np.sin(2*F)+rad.qp(F)*(q0/r**2+w*z0)
    # Use static equations for both background second derivatives.
    baseF=(A*S0/r**2-br*fr)/b
    baseZ=(A*(q0/r**2+z0)-br*J0)/b
    def source(order,ys):
        # Cauchy coefficient of the positive-frequency residual at fixed radius.
        lam=eta*np.exp(2j*np.pi*np.arange(12)[:,None]/12)
        a=F;z=z0;ar=fr;J=J0;Af=baseF;Az=baseZ
        ft=zt=0
        for n,y in enumerate(ys,1):
            df,dz=y.T
            d1,d2=derivatives(df,h);e1,e2=derivatives(dz,h)
            l=lam**n
            a=a+l*df;z=z+l*dz
            ar=ar+l*d1;J=J+l*(e1+2*dz/r)
            Af=Af+l*(d2+2*d1/r)
            Az=Az+l*(e2+2*e1/r-2*dz/r**2)
            ft=ft-1j*n*om*l*df;zt=zt-1j*n*om*l*dz
        q=rad.charge(a)
        U=2*np.sin(a)**2+(s*q*q+w*(q+r*r*z)**2)/r**2
        S=np.sin(2*a)+rad.qp(a)*(q/r**2+w*z)
        speed=b
        # Velocity squares start at second order. Three passes suffice through cubic.
        for _ in range(3):
            T=r*r*(ar**2+w*J**2+(ft**2+w*zt**2)/speed**2)
            da=integral(k*(T-T0)/r,h)
            lapse=A*np.exp(da-da[:,-1:])
            delta=lapse*(1-k*U)-A*(1-k*U0)
            speed=b+integral(delta,h,(4*delta[:,0]-delta[:,1])/3)/r
        slope=(lapse*(1-k*U)-speed)/r
        RF=-1j*order*om*ft/speed-speed*Af-slope*ar+lapse*S/r**2
        RZ=-1j*order*om*zt/speed-speed*Az-slope*J+lapse*(q/r**2+z)
        def extract(x):return -wt*r*np.mean(x/lam**order,axis=0)
        return np.column_stack([extract(RF),c*extract(RZ)])
    y2=solve(2*om,source(2,[y1]))/r[:,None]/[1,c]
    rhs=source(3,[y1,y2]);o=3*om
    full=solve(o,rhs)
    # Complex symmetric operator. Use transpose without conjugation.
    step=1e-6
    deriv=(L(pole+step)-L(pole-step))/(2*step)
    norm=-2*pole*np.sum((wt/b)[:,None]*v*v)-np.sum(deriv*v[-1]**2)
    residue=v*np.sum(v*rhs)/norm
    rows=[]
    for probe in (8,16,24,32):
        i=round(probe/h)-1
        for shift in (-2,0,2):
            delay=probe+rad.D*np.log(probe)+shift
            total=full[i,0]*np.exp(-1j*o*delay)
            resonant=residue[i,0]*np.exp(-1j*pole*delay)/(o-pole)
            rest=total-resonant
            rows.append(dict(s=s,h=h,R=R,eta=eta,probe=probe,shift=shift,
                             omega=o.real,upper=pole.real,total=abs(total),phase=np.angle(total),
                             drivingDecay=-o.imag,poleDecay=-pole.imag,polePhase=np.angle(resonant),
                             pole=abs(resonant),background=abs(rest),angle=np.angle(resonant/rest),
                             ratio=abs(total)**2/(abs(resonant)**2+abs(rest)**2),
                             core=abs(2*full[round(2/h)-1,1]/(2*c))))
    return rows

if __name__=='__main__':
    jobs=[(p,.005,40,.02) for n,p in groups if n==60]
    jobs+=[(p,h,R,e) for p in (23.7023,23.75,23.8) for h,R,e in
           [(.01,40,.02),(.0025,40,.02),(.005,48,.02),(.005,40,.01)]]
    with ProcessPoolExecutor(4) as pool:
        save('poles',[row for rows in pool.map(calculate,jobs) for row in rows])
