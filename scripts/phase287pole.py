"""Locate poles of the linear outgoing resolvent, independently of harmonic production."""
from phase287 import *
from scipy.optimize import root as solve
def pole(h,R,channel,seed):
    def projected(s,detail=False):
        freq=complex(*s)
        obj=Problem(freq,h,R,1,1,.4)
        src=np.zeros((len(obj.r),2))
        src[:,channel]=obj.weight*obj.r**2*np.exp(-obj.r/(1 if channel else .25))
        v=obj.lu[1].solve(src.ravel()).reshape(-1,2)
        val=np.sum(v*src)
        if detail:return np.linalg.norm(src)/np.linalg.norm(v),abs(val)
        return [float((1/val).real),float((1/val).imag)]
    p=solve(projected,seed,tol=1e-10)
    norm,gain=projected(p.x,True)
    print(h,R,channel,p.x,norm,gain,flush=True)
    assert norm<1e-7 and p.x[1]<0
    return dict(dr=h,R=R,channel=channel,omega=p.x[0],imag=p.x[1],drive=p.x[0]/3,
                decay=-1/p.x[1],relativeSource=norm,gain=gain)
if __name__=='__main__':
    rows=[]
    for h,R,ch in [(.02,48,1),(.01,48,1),(.005,48,1),(.0025,48,1),(.005,32,1),(.005,72,1),(.005,48,0)]:
        rows.append(pole(h,R,ch,[.925,-.008]))
    save('pole',rows)
