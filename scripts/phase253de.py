"""Quantized compact control and relative entropy of projected winding."""
import numpy as np
from scipy.linalg import eigh_tridiagonal
from scipy.interpolate import CubicSpline
from phase253abc import pi,save,shell,rule


def quantum():
    # Four oriented compact links on one square. One integer circulation.
    for z in (.25,.5,1.,2.):
        for N in (12,24,48):
            m=np.arange(-N,N+1)
            def sector(q):
                links=np.tile(m[:,None],(1,4))
                links[:,0]+=q
                assert np.all(links-np.roll(links,1,axis=1)==[q,-q,0,0])
                assert np.max(abs(np.exp(2j*pi*links)-1))<1e-12
                diag=.5*z*(links**2).sum(axis=1)+1/z
                off=np.full(len(m)-1,-.5/z)
                E,U=eigh_tridiagonal(diag,off,select='i',select_range=(0,1))
                return E[0],E[1]-E[0],max(abs(U[[0,-1],0]))
            a,g,e=sector(0)
            b,_,h=sector(1)
            c,_,_=sector(-1)
            assert abs(b-c)<1e-10 and b>a
            # Corresponding free continuum control in the same flux convention.
            k=1.7
            H=np.array([[0,z],[-k*k/z,0]])
            cov=np.diag([z/(2*k),k/(2*z)])
            np.testing.assert_allclose(H@cov+cov@H.T,0,atol=1e-13)
            assert abs(np.linalg.det(cov)-.25)<1e-13
            yield z,N,b-a,g,(b-a)/g,max(h,e),np.sqrt(np.linalg.det(H))/k,z/(4*pi)


def entropy():
    for N in (96,192):
        # Project a radial shell into a uniform line segment [-r,r].
        y=np.linspace(0,.75,4097)
        density=shell(y[1:])/(2*y[1:])
        primitive=CubicSpline(y,np.r_[0,density]).antiderivative()
        def j(s): return primitive(.75)-primitive(np.minimum(abs(s),.75))
        # Independent E|X+Y| from uniform segment pairs of half-widths a>=b.
        u,v=rule(2*N)
        M=u[:,None]
        small=M*u
        mean=2*np.sum((v*shell(u))[:,None]*M*shell(small)*v*(M/2+small**2/(6*M)))
        # Delta = d times direction cosine. Use symmetry in delta and s.
        x,w=rule(N)
        delta=1.5*x[:,None]
        span=.75-delta/2
        s=span*x
        joint=j(s+delta/2)*j(s-delta/2)
        wt=2*1.5*w[:,None]*span*w*joint
        mass=wt.sum()
        center=(wt*s).sum()
        assert abs(mass-.5)<1e-7 and abs(center-mean/4)<2e-7,(mass,center,mean)
        for b in (.5,1.,2.):
            for d in (4.,8.,16.,32.):
                assert d>1.5*b
                for sign in (-1,1):
                    for Q in (1.,2.):
                        coeff=2*pi*sign*Q**2/d
                        for cut in (0.,d,2*d):
                            # Difference from the two isolated relative entropies.
                            minus=coeff*np.sum(wt*(np.maximum(cut-b*s,0)+np.maximum(cut+b*s,0))/2)
                            plus=coeff*np.sum(wt*(np.maximum(b*s-cut,0)+np.maximum(-b*s-cut,0))/2)
                            connected=minus+plus
                            target=pi*sign*Q**2/d*(b*mean/2 if cut==0 else cut)
                            assert abs(connected-target)<2e-6
                            assert abs(minus-plus-pi*sign*Q**2*cut/d)<2e-6
                            # Hypothetical sphere radius d, Planck length set to 1.
                            yield N,b,d,sign,Q,cut,minus,plus,connected,target,connected/(pi*d*d)


if __name__=='__main__':
    save('quantum','z cutoff pair_cost gap ratio edge speed alpha_input',quantum())
    save('entropy','order scale d sign Q cut minus plus sum analytic ratio_if_d_in_Planck_units',entropy())
