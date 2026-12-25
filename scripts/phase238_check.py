"""Cross-check vectorized count, rejection logic and helicity normalization."""
from phase238 import Box, B, T, DEVICE, norm, geometry
from phase237 import currents, validate


def check():
    validate()
    L=6
    box=Box(L)
    _,_,shifts=geometry(L)
    T.manual_seed(238)
    x=norm(T.randn(B,L**4,4,device=DEVICE))
    j,ok=box.current(x)
    ref,_=currents(x,shifts)
    assert T.equal(j,ref[...,:2].mean(3))
    assert not ok.any()
    aligned=T.full_like(x,.5)
    assert box.current(aligned)[1].all()
    assert (box.scale(aligned,2)[:,2]==2*L**2).all()
    y,accepted=box.update(aligned,.1)
    assert not accepted.any() and T.equal(y,aligned)
    print("counts, stiffness and rejection passed")


if __name__=='__main__':
    check()
