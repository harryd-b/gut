"""Passive translation and independent fixed-pulse dual-kernel validation."""
import csv,sys
from pathlib import Path
import numpy as np
from phase150_core import pi,grid,mehler,bump,expit
from phase148_access import transition,ramp,W


def check(c,r,s,n,shift):
    z=1-(np.sinh(r)/np.sinh(c))**2
    theta=np.arccos(1-2*z)
    a,b,d,e=np.exp(np.array([-c-r,-c+r,c-r,c+r])+shift)
    u,q=grid(n,-c-.05+shift,-c+.05+shift)
    x=np.exp(u)
    y=np.log(abs((x-b)*(x-e)*(d-a)/((x-a)*(x-d)*(e-b))))
    yp=1/(x-b)+1/(x-e)-1/(x-a)-1/(x-d)
    f,df=bump(u+c-shift,.05)
    # Integrate the energy functional kernel against the fixed sender.
    w,h=grid(n,0,20)
    phase=np.exp(1j*np.outer(y,w))
    inv=np.exp(-theta*w)/mehler(z,w,n)
    k=h*np.expm1(2j*pi*w*s)
    K=(np.tanh(y/2)*(phase@(k*inv.real))+(phase@(1j*k*inv.imag))).real
    result=q@(f*(-x*yp)*K/np.sqrt(1-(1-z)/np.cosh(y/2)**2))/pi
    line=q@(df*df*np.exp(shift-u))/2
    rot=q@(df*df*np.cosh(u-shift))/2
    # Compare both plateau shapes against the left rise by integration by parts.
    values=[]
    for shape in (1,2):
        t,h=grid(n,-c+r+shift,-r+shift)
        _,dy=transition(t,-c+r+shift,-r+shift,shape)
        values.append(h@(dy*(ramp((t+c-shift)/W)[0]-ramp((t-c-shift)/W)[0])))
    return np.array([result,line,rot,*values])


def run(root,tag,c,r):
    with (root/(tag+'_results.csv')).open() as f:
        rows=list(csv.DictReader(f))
    for n in (64,128,256):
        for row in [rows[1],rows[-4]]:
            s=float(row['time'])
            x=check(c,r,s,n,0)
            y=check(c,r,s,n,.625)
            drift=max(abs(x-y)/np.maximum(1,abs(x)))
            gap=abs(x[0]-float(row['input_response']))
            err=max(abs(x[3:]-1))
            if n==256:
                assert max(gap,err,drift)<1e-8
                np.testing.assert_allclose(x[1:3]*(.25/x[0])**2,
                    [float(row[k]) for k in ('line_fixed','rotation_fixed')],rtol=1e-8)
            yield tag,s,n,gap,drift,err


if __name__=='__main__':
    root=Path(sys.argv[1])
    with (root/'frames.csv').open('w',newline='') as f:
        writer=csv.writer(f,lineterminator='\n')
        writer.writerow('tag time n kernel_error passive_drift plateau_error'.split())
        for args in [('dev',.35,.1),('fresh',.42,.115)]:
            writer.writerows(run(root,*args))
