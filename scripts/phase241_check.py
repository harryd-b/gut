"""Check flux windows against a unit winding and a single closed plaquette."""
from phase241 import windows, np


def check():
    for L in (6,8,10):
        w,norm=windows(L)
        # One straight current winding in direction 0, intersecting a
        # random transverse cube with probability (b/L)^3.
        line=np.zeros((L,)*4)
        line[:,0,0,0]=1
        power=abs(np.fft.fftn(line,norm='ortho')).ravel()**2
        flux=(w[0]@power).reshape(L,2)
        np.testing.assert_allclose(flux[:,0],(np.arange(1,L+1)/L)**3)
        np.testing.assert_allclose(flux[-1],1)
        # Component 0 of a unit 01 plaquette has opposite unit flux at
        # neighboring sites in direction 1. Each transverse axis accounts
        # for one third of the unit Maxwell calibration by symmetry.
        pair=np.zeros_like(line)
        pair[0,0,0,0]=1
        pair[0,1,0,0]=-1
        power=abs(np.fft.fftn(pair,norm='ortho')).ravel()**2
        np.testing.assert_allclose((w[0]@power).reshape(L,2),norm/(3*L**4),atol=1e-14)
    print("Line and plaquette calibrations passed")


if __name__=='__main__':
    check()
