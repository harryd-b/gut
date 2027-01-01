"""Cross contribution to the initial acceleration of a winding centroid."""
from phase244 import OUT, save, np, rule, eye
from phase207 import core, jac


def run():
    rows=[]
    for n in (128,256):
        r,w=rule(n)
        t,v=rule(48)
        mu=2*t-1
        x=np.outer(r,eye[2])
        h=.01/n
        u=core(x,eye)
        D=jac(x,eye,h)
        M=np.concatenate([u[...,None],D],axis=-1)
        W=(-2/np.pi)*np.sum(r*r*w*np.linalg.det(M))
        D-=u[...,None]*np.sum(D*u[...,None],axis=-2,keepdims=True)
        # Diagonal entries of the cofactor metric in the radial frame.
        sq=(D**2).sum(1)
        tang=sq[:,1]*sq[:,2]/(2*np.pi**2)**2
        radial=sq[:,0]*sq[:,1]/(2*np.pi**2)**2
        dv=4*np.pi*r*r*w
        susceptibility=dv@((2*tang+radial)/3)
        assert abs(susceptibility-.23719054)<1e-5
        for d in (2.,4.,8.):
            rr=r[:,None]
            den=(d*d+rr**2+2*d*rr*mu)**1.5
            z=(d+rr*mu)/den
            normal=(d*mu+rr)/den
            integrand=tang[:,None]*z+(radial-tang)[:,None]*mu*normal
            integral=dv@integrand@v
            np.testing.assert_allclose(integral*d*d,susceptibility,rtol=1e-10)
            for sign in (-1,1):
                for weight in (.5,1.,2.):
                    # Right core positive. Left charge is sign*W.
                    accel=weight*sign*W*integral/(2*W)
                    inferred=sign*accel*d*d/susceptibility
                    assert abs(inferred-weight/2)<1e-10
                    rows.append([n,d,sign,weight,W,susceptibility,accel,inferred])
    save('acceleration.csv','nodes d sign weight degree susceptibility delta_accel inferred_model_alpha',rows)
    print(rows[-6:])


if __name__=='__main__':
    OUT.mkdir(exist_ok=True,parents=True)
    run()
