"""Common compact radial drive of the 295/296 massive channels."""
from phase304 import np,save
from phase295 import Dipole
from phase296 import Quad,solve_banded
from scipy.integrate import simpson

def response(h,R):
    d=Dipole(h=h,R=R)
    q=Quad(h=h,R=R)
    assert d.n==q.n and abs(d.dx-q.dx)<1e-8
    # Unit integrated optical force, identical radial pattern in each normalised harmonic.
    shape=np.exp(-.5*((q.r-.52)/.1)**2)
    shape/=shape.sum()
    rd=np.zeros(3*d.n);rd[2::3]=shape
    rq=np.zeros(4*q.n);rq[3::4]=shape
    def solve(w):
        z=1j*np.sqrt(w*w-d.U+0j)
        z[0]+=d.shift
        mat=d.band.astype(complex)
        mat[5]-=d.mass*w*w
        mat[5,-3:]-=z
        u=solve_banded((5,5),mat,rd,overwrite_ab=True,check_finite=False)
        v=solve_banded((7,7),q.system(w),rq,overwrite_ab=True,check_finite=False)
        flux1=z.imag@abs(u[-3:])**2
        flux2=q.load(w).imag@abs(v[-4:])**2
        err=max(abs(flux1-(rd@u).imag)/flux1,abs(flux2-(rq@v).imag)/flux2)
        assert err<1e-7
        # Power-normalised outgoing Maxwell coefficients at the same finite radius.
        return u[-2]*np.sqrt(w*z.imag[1]),v[-2]*np.sqrt(w*q.load(w).imag[2]),w*(flux1+flux2),err
    freq=np.linspace(.36,.84,121)
    raw=np.array([solve(w) for w in freq])
    A,B,total,err=raw.T
    for w,a,b in zip(freq,A,B):
        spectrum.append(dict(h=h,R=R,w=w,Ar=a.real,Ai=a.imag,Br=b.real,Bi=b.imag))
    for stride in (1,2):
        for width in (.04,.08):
            window=np.exp(-.5*((freq-.60)/width)**2)
            integrate=lambda value:simpson((window*value)[::stride],x=freq[::stride])
            E1=integrate(abs(A)**2)
            E2=integrate(abs(B)**2)
            cross=integrate(A.conj()*B)
            for phase in (0,.5,1,1.5):
                momentum=2/np.sqrt(5)*(np.exp(1j*np.pi*phase)*cross).real
                r=momentum/(E1+E2)
                assert abs(r)<=1/np.sqrt(5)+1e-12
                rows.append(dict(h=h,R=R,stride=stride,width=width,phasePi=phase,E1=E1,E2=E2,
                    fractionEM=(E1+E2)/integrate(total.real),Pz=momentum,ratio=r,
                    compensating=-r,maxRatio=2*abs(cross)/(np.sqrt(5)*(E1+E2)),
                    phaseLag=np.angle(cross),fluxError=max(err.real)))
    print(rows[-4],flush=True)

if __name__=='__main__':
    rows=[];spectrum=[]
    for h,R in [(.04,60),(.02,60),(.02,40),(.02,80),(.01,80)]:
        response(h,R)
        save('flux',rows);save('spectra',spectrum)
