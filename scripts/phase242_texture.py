"""Spatial winding and energy scaling. No electromagnetic term."""
from phase207 import core, eye, rule, np
from phase242 import OUT, write


def measure(n,scale,sign):
    r,w=rule(n)
    r,w=scale*r,scale*w
    x=np.outer(r,[.36,.48,.8])
    h=scale*1.e-4*256/n
    def field(y):
        return core(y/scale,sign*eye)
    grad=np.stack([(field(x+h*d)-field(x-h*d))/(2*h) for d in eye],axis=-1)
    four=np.concatenate([field(x)[...,None],grad],axis=-1)
    degree=(-2/np.pi*np.linalg.det(four)*r*r*w).sum()
    energy=2*np.pi*(r*r*w*(grad**2).sum((1,2))).sum()
    return degree,energy


if __name__=='__main__':
    OUT.mkdir(exist_ok=True,parents=True)
    rows=[]
    for n in (128,256,512):
        base=measure(n,1,1)[1]
        for sign in (-1,1):
            for scale in (.25,.5,1.,2.,4.):
                charge,E=measure(n,scale,sign)
                assert abs(charge-sign)<2e-6
                assert abs(E/base-scale)<1e-10
                rows.append([n,sign,scale,charge,E,E/base,scale*E/base])
    write('texture.csv','nodes sign size degree energy_over_f2 energy_ratio action_ratio',rows)
    print(rows[-5:])
