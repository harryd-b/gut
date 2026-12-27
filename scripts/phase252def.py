"""Unit winding, infrared norm, angular constraint rank, coefficient audit."""
from phase252abc import np,pi,save,out,roots_legendre
from phase244 import shapes
from phase207 import rule,core,jac,eye


def winding():
    for sign in (-1,1):
        for shear in (0.,2.):
            Q,_,response,_,_=shapes(128,1.,sign,shear)
            for width in (1.,2.):
                yield sign,shear,width,Q,response.mean(),4*width,response.mean()/(4*width)


def nonlinear():
    r,w=rule(256)
    pts=r[:,None]*eye[2]
    dv=4*pi*w*r*r
    for d in (2.,4.,8.,16.):
        for sign in (-1,1):
            def maps(x):
                A=core(x,eye)
                B=core(x-d*eye[2],sign*eye)
                return np.stack([A,B,A+B-np.array([1.,0,0,0])])
            x=np.concatenate([pts,pts+d*eye[2]])
            U=maps(x)
            np.testing.assert_allclose((U*U).sum(-1),1.,atol=1e-12,rtol=0)
            h=1e-5
            J=np.stack([(maps(x+h*e)-maps(x-h*e))/(2*h) for e in eye],axis=-1)
            rho=-np.linalg.det(np.concatenate([U[...,None],J],axis=-1))/(2*pi*pi)
            weight=np.tile(dv,2)
            q=rho@weight
            E=.5*(J*J).sum((-2,-1))@weight
            cross=E[2]-E[0]-E[1]
            np.testing.assert_allclose(q,[1,sign,1+sign],atol=1e-7,rtol=0)
            assert abs(cross)<1e-8
            for strength in (.5,1.,2.):
                candidate=strength*q[0]*q[1]/(2*d)
                yield d,sign,*q,cross,strength,candidate,d*abs(candidate)


def infrared():
    r,w=rule(256)
    x=r[:,None]*eye[2]
    M=np.concatenate([core(x,eye)[...,None],jac(x,eye,1e-5)],axis=-1)
    shell=-2/pi*np.linalg.det(M)*r*r*w
    Q=shell.sum()
    assert abs(Q-1)<1e-7
    u,v=rule(128)
    for j in range(1,7):
        k=10.**(u-j)
        form=np.sinc(np.outer(k,r)/pi)@shell
        common=np.log(10)*v*form**2/(2*pi)
        single=common.sum()
        pair=common@(2*(1-np.sinc(4*k/pi)))
        yield j,single,pair,Q**2*np.log(10)/(2*pi)


def area():
    # L is a label for resolution, not a derived Planck cutoff.
    for L in (4,8,16,32,64):
        for N in (L+1,2*(L+1),4*(L+1)):
            full=N*(L+1)**2
            rank=sum((2*l+1)*min(N,l) for l in range(L+1))
            assert rank==L*(L+1)*(4*L+5)//6
            retained=sum((j+1)**2 if j<L else (L+1)**2 for j in range(N))
            assert full-rank==retained
            yield L,N,full,rank,rank/full,rank/(L+1)**2


def audit():
    pair=np.genfromtxt(out/'pair.csv',delimiter=',',names=True)
    # Comparison only: central lapse times wave interval, no physical
    # interpretation as two-particle energy. Keep the signed residual.
    for row in pair:
        factor=row['d']/(pi*row['R'])
        assert abs(row['total'])<2e-11
        yield *[row[k] for k in ('order','R','d','center','A','B')],factor*row['correction'],factor*row['total']


if __name__=='__main__':
    save('winding','sign shear width degree sigma line ratio',winding())
    save('cores','d sign qA qB qAB sigma_cross supplied_weight supplied_cross abs_d_cross',nonlinear())
    save('infrared','decade single neutral_d4 single_limit',infrared())
    save('rank','L N variables forbidden fraction per_angular_mode',area())
    save('audit','order R d center A B scaled_correction scaled_total',audit())

    # Neutral current primitive: degree-one moment defect and exterior
    # displacement reconstructed from the actual radial winding shells.
    def neutral():
        r,w=rule(256)
        x=r[:,None]*eye[2]
        M=np.concatenate([core(x,eye)[...,None],jac(x,eye,1e-5)],axis=-1)
        shell=-2/pi*np.linalg.det(M)*r*r*w
        mu,v=roots_legendre(48)
        for d in (2.,4.,8.):
            # positive core at +d/2. Plane integral of cumulative signed
            # profile is minus the line dipole, by integration by parts.
            m0=-d*mu*shell.sum()
            dipole=1.5*(v*mu)@m0
            for z in (d,2*d,4*d):
                def potential(s):
                    return shell@((1/np.sqrt(s*s+r[:,None]**2-2*s*r[:,None]*mu))@v)/2
                g=-(potential(z-d/2)-potential(z+d/2))/np.sqrt(8*pi)
                expected=-d/(np.sqrt(8*pi)*(z*z-d*d/4))
                np.testing.assert_allclose([dipole,g],[-d,expected],rtol=1e-7,atol=0)
                yield d,z,dipole,g,expected
    save('neutral','d z dipole reconstructed_g unit_charge_g',neutral())
