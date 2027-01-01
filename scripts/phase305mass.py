"""Phase 282 with independently varied Proca mass at fixed 4*pi*f = 1."""
from phase305 import np,save,simpson,solve_bvp,out
from phase282core import solve,charge,qp
from phase288seed import background
from scipy.optimize import brentq,root
s=.2375

def core(m,R,seed):
    lo=5e-5
    def ode(y,z):
        F,u,V,h=z
        r=np.exp(y)
        return np.array([u,np.sin(2*F)-u+qp(F)*(charge(F)+(1-s)*h)/r**2,
                         -(charge(F)+h)/r,-m*m*r**3*V])
    def bc(a,b):
        return [a[1]-a[0]+np.pi,b[1]+2*b[0],a[3]+m*m*lo**3*a[2]/3,
                charge(b[0])+b[3]-R*(1+m*R)*b[2]]
    y=np.linspace(np.log(lo),np.log(R),801)
    sol=solve_bvp(ode,bc,y,seed.sol(y),tol=2e-8,max_nodes=30000)
    assert sol.success
    y=np.linspace(y[0],y[-1],32001)
    F,u,V,h=sol.sol(y)
    r=np.exp(y);q=charge(F)
    # Exact exterior monopole integral for the homogeneous Yukawa tail.
    tailMass=.5*m*R**2*V[-1]**2
    tailElec=R*(1+m*R)*V[-1]**2-tailMass
    integrals=simpson([r*(u*u+2*np.sin(F)**2),q*q/r,(q+h)**2/r,m*m*r**3*V*V],x=y)
    integrals+=[lo*u[0]**2+2*R*F[-1]**2,1/R,tailElec,tailMass]
    parts=integrals*np.array([1,s,1-s,1-s])/(8*np.pi)
    inertia=parts*np.array([2/3,4/3,4/3,2])
    half=np.exp(brentq(lambda z:sol.sol(z)[0]-np.pi/2,y[0],y[-1]))
    assert abs(inertia.sum()/parts.sum()-1)<1e-6
    row=dict(m=m,R=R,half=half,degree=q[-1]-q[0],E=parts.sum(),inertia=inertia.sum(),
        winding=parts[0],EM=parts[1],vector=parts[2],massTerm=parts[3],
        Iwind=inertia[0],IEM=inertia[1],Ivector=inertia[2]+inertia[3],
        virial=parts[0]-parts[1]-parts[2]-3*parts[3])
    return sol,row,parts

def travel(parts,m,v):
    # Determine longitudinal scale a and potential normalisation b by
    # isotropy of the comoving vector operator and its source.
    d=1-v*v
    result=root(lambda z:[d*z[0]**2-1,z[1]-z[0]],[1.,1.],tol=1e-11)
    a,b=result.x
    assert max(abs(result.fun))<1e-9 and abs(d*a*b-1)<1e-9
    W,A,B,H=parts
    E=(W*(2+(1+v*v)*a*a)/3+(A+B)*b*b*(2*(1+v*v)+(d*a)**2)/3+
       H*b*b*(1+v*v))/a
    P=v*(W*2*a*a/3+(A+B)*4*b*b/3+2*H*b*b)/a
    return dict(m=m,v=v,a=a,b=b,E=E,P=P,invariant=(E*E-P*P)/sum(parts)**2,
                action=(E-v*P)/sum(parts),clock=1/a)

def gravity():
    y=np.linspace(np.log(5e-5),np.log(80),32001)
    F,u,V,h,C,l=background(23.75,.19)(y)
    N=1-C;r=np.exp(y);q=charge(F)
    terms=np.array([N*u*u+2*np.sin(F)**2,s*q*q/r**2,
                    (1-s)*((q+h)**2/r**2+(r*V/np.exp(l))**2/N)])
    exterior=np.array([2*r[-1]*F[-1]**2,s/r[-1],0])
    rows=[]
    for name,factor in [('constraint',1),('proper_inside_with_leading_tail',N**(-.5))]:
        E=(simpson(terms*r*factor,x=y)+exterior)/(8*np.pi)
        rows.append(dict(measure=name,winding=E[0],EM=E[1],massive=E[2],total=sum(E)))
    adm=(80*C[-1]/.19+sum(exterior))/(8*np.pi)
    assert abs(adm-rows[0]['total'])<1e-7
    save('gravity',rows)
    print(rows)
    # Rotate two massless vectors to a single sourced Maxwell combination.
    # At s=1 the unused screened potential is a spectator of the metric and F.
    from phase282gravity import step,record
    massless=[]
    for R in [40,80]:
        state=solve(1,5e-5,R,2e-8)
        for gravity in np.arange(1,20)/100:
            state=step(1,gravity,5e-5,R,2e-8,state)
        massless.append(record(1,.19,5e-5,R,state))
    save('masslessGravity',massless)
    print(massless)

def poles():
    rows=[]
    for l,name in [(1,'phase295/poles'),(2,'phase296/controls')]:
        table=np.genfromtxt(out.parent/(name+'.csv'),names=True,delimiter=',',dtype=None,encoding='utf8')
        for t in table:
            if t['s']!=s or t['kappa']!=.19 or t['scale']!=1:continue
            rows.append(dict(l=l,h=t['h'],R=t['R'],isolated=t['isolated'],frequency=t['w'],
                decay=t['gamma'],below=1-t['w'],massiveNorm=t['fractionB' if l==1 else 'BFraction']))
    save('poles',rows)

if __name__=='__main__':
    rows=[];paths=[]
    for R in [40,80]:
        seed=solve(s,5e-5,R,2e-8)
        for m in [1,.75,.5,.25,.125,.0625,.03125,0]:
            seed,row,parts=core(m,R,seed)
            rows.append(row)
            if R==80 and m in [0,1]:
                print(row)
                for v in np.arange(19)/20:
                    a=travel(parts,m,v)
                    dv=.0001
                    plus=travel(parts,m,v+dv);minus=travel(parts,m,v-dv)
                    a['group']=(plus['E']-minus['E'])/(plus['P']-minus['P'])
                    paths.append(a)
    save('masses',rows);save('vectorMotion',paths)
    gravity();poles()
