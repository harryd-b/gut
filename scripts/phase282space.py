"""Two static vector response operators on periodic cubic grids, hbar=c=1."""
from phase282core import *
from math import pi
from scipy.fft import rfftn,irfftn
from scipy.interpolate import PchipInterpolator

class Box:
    def __init__(self,n,L):
        self.a=L/n
        self.n=n
        b=(2*np.sin(np.pi*np.fft.fftfreq(n))/self.a)**2
        self.k2=b[:,None,None]+b[None,:,None]+b[None,None,:n//2+1]
    def field(self,rho,m):
        den=self.k2+m*m
        if not m:den[0,0,0]=np.inf
        return irfftn(rfftn(rho)/den,s=rho.shape)
    def dot(self,a,b):return np.sum(a*b)*self.a**3
    def check(self,rho,m,V):
        target=rho if m else rho-rho.mean()
        applied=m*m*V
        square=m*m*self.dot(V,V)
        for ax in range(3):
            grad=(np.roll(V,-1,axis=ax)-V)/self.a
            applied=applied+(np.roll(grad,1,axis=ax)-grad)/self.a
            square+=self.dot(grad,grad)
        residual=np.max(abs(applied-target))/np.max(abs(target))
        energy=self.dot(rho,V)
        assert residual<1e-9 and abs(energy-square)<1e-9
        return energy/2,residual

def scan(s,profiles):
    p=profiles[profiles['s']==s]
    r=p['r']
    interp=PchipInterpolator(r,p['logDensity']/(4*pi*r**3))
    for L,n in [(8,48),(8,80),(8,128),(12,120)]:
        box=Box(n,L)
        axis=(np.arange(n)-n//2)*box.a
        X,Y,Z=axis[:,None,None],axis[None,:,None],axis[None,None,:]
        def density(radius):
            rho=interp(np.clip(radius,r[0],r[-1]))
            return rho/(rho.sum()*box.a**3)
        base=density(np.sqrt(X*X+Y*Y+Z*Z))
        # Unit determinant shear and a shifted charge-reversed copy.
        shear=density(np.sqrt((X+.45*Y)**2+Y**2+Z**2))
        other=np.roll(shear,n//4,axis=2)
        rho=shear-other
        assert abs(rho.sum()*box.a**3)<1e-12
        z=dict(s=s,L=L,n=n,spacing=box.a)
        fields=[]
        for m in [0,1]:
            V=box.field(rho,m)
            E,err=box.check(rho,m,V)
            U=box.field(shear,m)
            W=box.field(other,m)
            rec=abs(box.dot(shear,W)-box.dot(other,U))
            assert rec<1e-11
            z.update({f'pair{m}':E,f'residual{m}':err,f'reciprocity{m}':rec})
            for key,source in [('radial',base),('shear',shear)]:
                pot=box.field(source,m)
                z[key+str(m)]=box.check(source,m,pot)[0]
            fields.append(V)
        full=s*fields[0]+(1-s)*fields[1]
        z['pairEnergy']=box.dot(rho,full)/2
        # Infer residues from two modes. Test against the rest of the response.
        R=rfftn(rho);T=rfftn(full)
        pts=[(0,0,1),(1,1,2)]
        k=np.array([box.k2[t] for t in pts])
        coeff=np.linalg.solve(np.column_stack([1/k,1/(k+1)]),np.array([(T[t]/R[t]).real for t in pts]))
        z.update(massless=coeff[0],massive=coeff[1])
        assert max(abs(coeff-[s,1-s]))<1e-9
        k=box.k2.copy();k[0,0,0]=np.inf
        pred=R*(coeff[0]/k+coeff[1]/(1+k))
        z['predictionError']=np.linalg.norm(T-pred)/np.linalg.norm(T)
        assert z['predictionError']<1e-9
        # A spherical density has isotropic integrated gradient tensor.
        # Shear x -> x+.45y multiplies the gradient contribution by 1+.45^2/3.
        grad=next(t['gradient'] for t in records if t['s']==s and t['outer']==80)/(8*pi)
        z['shearChange']=grad*.45**2/3+s*(z['shear0']-z['radial0'])+(1-s)*(z['shear1']-z['radial1'])
        yield z
if __name__=='__main__':
    records=np.genfromtxt(root/'cores.csv',names=True,delimiter=',')
    profiles=np.genfromtxt(root/'profiles.csv',names=True,delimiter=',')
    rows=[]
    for s in [.25,.5,.75,1.]:
        rows.extend(scan(s,profiles))
        print(s,[round(z['shearChange'],7) for z in rows[-4:]],flush=True)
    save('space',rows)
