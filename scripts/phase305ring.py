"""Independent time-domain ringing in the moving frame."""
from phase305 import solve,spectrum,np,save
from scipy.optimize import least_squares

def ring(sol,v):
    # Background outside the BVP is its limiting vacuum.
    def extended(x):
        return sol.sol(np.minimum(x,40))
    extended.sol=extended
    A,x=spectrum(extended,v,.05,110,.05,operator=True)
    n=len(x)
    y=np.zeros(4*n)
    probe=x*np.exp(-x*x/2)
    y[n:2*n]=probe
    dt=.025
    trace=[]
    for i in range(6001):
        if i%4==0:
            trace.append((i*dt,y[:n]@probe/(probe@probe)))
        a=A@y
        b=A@(y+.5*dt*a)
        c=A@(y+.5*dt*b)
        y+=dt/6*(a+2*b+2*c+A@(y+dt*c))
    t,z=np.array(trace).T
    for start in [30,60]:
        mask=t>=start
        u=t[mask]-start
        r=z[mask]
        def residual(params):
            w,g=params
            B=np.column_stack([np.sin(w*u),np.cos(w*u)])*np.exp(-g*u[:,None])
            B=np.column_stack([B,np.ones(len(u)),u])
            return B@np.linalg.lstsq(B,r,rcond=None)[0]-r
        grid=np.arange(.55,1.05,.005)
        w=min(grid,key=lambda f:np.linalg.norm(residual([f,0])))
        result=least_squares(residual,[w,0.005])
        row=dict(v=v,start=start,w=result.x[0],decay=result.x[1],
                 error=np.linalg.norm(result.fun)/np.linalg.norm(r))
        print(row,flush=True)
        rows.append(row)
    traces.extend(dict(v=v,t=T,amplitude=z0) for T,z0 in trace[::2])

if __name__=='__main__':
    rows=[];traces=[];sol=None
    for i in range(11):
        sol=solve(i/20,.05,sol)
        if i in (0,4,8,10):
            ring(sol,i/20)
    save('ring',rows);save('timeseries',traces)
