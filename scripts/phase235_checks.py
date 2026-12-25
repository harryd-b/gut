"""Independent endpoint, derivative and fixed-charge transfer controls."""
from phase235_core import Core,N,pi,np
from phase235_gap import save


def run():
    rows=[]
    for n in (480,960):
        # Decoupled, electrically inert unit maps. Only one map winds.
        _,v=Core(n,8,M=0,neutral=True).relax(0)
        rows.append(['phase161',n,2*v[0],4*pi*v[1],v[2]])
        assert abs(2*v[0]-4.703772311)<.0004
        assert abs(4*pi*v[1]-.365275495)<.0001
    _,v=Core(480,2).relax(0)
    np.testing.assert_allclose(v[:3],[2.35629421,.02892567,1.27326024],atol=2e-6)
    rows.append(['phase234',480,*v[:3]])
    save('controls.csv','reference cells energy_in_reference_units radius_in_reference_units mu',rows)
    core=Core(480,8)
    rows=[]
    for m in (1,1.25,1.3,1.5):
        F,v=core.relax(m)
        E,r,mu,cap=v[:4]
        # Check the derivative of the reoptimized energy, not just fixed shape.
        h=1e-6
        plus=core.relax(m,1+h,F)[1][0]
        minus=core.relax(m,1-h,F)[1][0]
        derivative=(plus-minus)/(2*h)
        assert abs(derivative-mu)<2e-4,(m,mu,derivative)
        test=F.copy()
        test[1:-1]*=.95
        direction=np.sin(test)
        num=(core.energy(test+h*direction,m)[0]-core.energy(test-h*direction,m)[0])/(2*h)
        assert abs(num-(core.energy(test,m)[1]*direction[1:-1]).sum())<1e-7
        for delta in (1e-6,1e-7):
            shift=core.energy(F,m,1-delta)[0]-E
            assert abs(shift+mu*delta-delta**2/(2*cap))<1e-11
            relaxed=core.relax(m,1-delta,F)[1][0]-E
            R=1000.
            freq=np.hypot(m,pi/R)
            a2=delta/(freq*N*2*pi*R**3)
            # sin(g)/g >= 1-a^2/6 for this shell. Upper bound on
            # spatial gradient + gap + angular momentum in field space.
            shell=.5*freq*delta*(1+(1-a2/6)**-2)
            coulomb=delta*(1-delta)/(4*pi*R)+delta**2/(8*pi*R)
            upper=relaxed+shell+coulomb
            lower=relaxed+m*delta
            assert upper<0 if m<1.28 else lower>0
            rows.append([m,mu,derivative,delta,R,relaxed,lower,upper])
    save('transfer.csv','gap mu derivative delta R core_change lower upper',rows)
    print(rows)


if __name__=='__main__':
    run()

