"""Reproduce the two branches and fixed-gravity controls, coordinate time at infinity."""
from phase282gravity import step,record,solve,charge,qp,np,simpson
from phase282core import root as previous
from scipy.interpolate import PPoly
from scipy.integrate import cumulative_simpson
import csv
root=previous.parent/'phase284'
root.mkdir(exist_ok=True)
k=.19
cases={'A':.25,'B':.25,'C':.5,'D':.75}
def save(name,rows):
    with (root/(name+'.csv')).open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=rows[0],lineterminator='\n')
        w.writeheader();w.writerows(rows)
def read(name):return np.genfromtxt(root/(name+'.csv'),names=True,delimiter=',',dtype=None,encoding='utf8')
def load(label):
    with np.load(root/(label+'.npz')) as z:return PPoly.construct_fast(z['c'],z['x'],axis=1)
def fields(sol,y):
    F,u,V,h,C,a=sol(y)
    r=np.exp(y);A=np.exp(a);N=1-C
    return F,u,V,h,N,A,-r**3*V/(A*N)
def generate():
    lo=5e-5;hi=80.;tol=2e-8
    sol=solve(.25,lo,hi,tol)
    g=.05
    sol=step(.25,g,lo,hi,tol,sol)
    for i in range(80,15,-2):
        sol=step(.25,g,lo,hi,tol,sol,i/100)
        g=sol.p[0]
        if i in (26,16):
            yield ('A' if i==26 else 'B'),step(.25,k,lo,hi,tol,sol)
    for label in ['C','D']:
        s=cases[label]
        sol=solve(s,lo,hi,tol)
        for i in range(1,20):sol=step(s,i/100,lo,hi,tol,sol)
        yield label,sol
if __name__=='__main__':
    twins=np.genfromtxt(previous/'twins.csv',delimiter=',',names=True)[-2:]
    rows=[];far=[]
    for label,sol in generate():
        s=cases[label]
        row=record(s,k,5e-5,80.,sol)
        if label in 'AB':
            old=twins['AB'.index(label)]
            assert max(abs(row[a]-old[a]) for a in ('center','massRatio','half','minN'))<1e-6
        np.savez(root/(label+'.npz'),x=sol.sol.x,c=sol.sol.c)
        y=np.linspace(np.log(5e-5),np.log(80),32001)
        r=np.exp(y)
        F,u,V,h,N,A,hy=fields(load(label),y)
        q=charge(F);density=qp(F)*u
        Q=simpson(density,x=y)
        assert abs(Q-1)<1e-6
        # Integrate the electrostatic potential inward with the leading exterior tail.
        U=1/80+cumulative_simpson((A*q/r)[::-1],x=-y[::-1],initial=0)[::-1]
        for R in [1,2,4,8,16,32,64]:
            val=lambda f:np.interp(np.log(R),y,f)
            far.append(dict(branch=label,r=R,q=val(q),massless=R*s*val(U),massive=R*(1-s)*val(V),
                            inferred=R*val(s*U+(1-s)*V),force=val(A*(q+(1-s)*h))))
        assert abs(far[-1]['inferred']-s)<1e-6
        # A compact time-dependent radial shift F(y-e(t)) yields q_t=-e' q_y.
        # Mixed derivatives on a y,t rectangle give the discrete continuity check.
        qt=charge(load(label)(y[::100,None]-.01*np.sin(np.linspace(0,2*np.pi,81))[None,:])[0])
        continuity=np.max(abs(np.diff(np.diff(qt,axis=0),axis=1)-np.diff(np.diff(qt,axis=1),axis=0)))
        assert continuity<1e-12
        z=dict(branch=label,**row,Q=Q,continuity=continuity,alphaModel=s/(4*np.pi))
        rows.append(z)
        print(label,row['center'],row['massRatio'],far[-1]['inferred'],flush=True)
    save('branches',rows);save('far',far)
