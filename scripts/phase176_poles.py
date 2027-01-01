"""Exterior complex scaling and winding counts for the axial dipole."""
from pathlib import Path
import sys
import numpy as np
from phase168_pole import solve
from phase176 import base, profile, potentials, regular, march


def contour(sol,r,angle,length,step,radial=False):
    d = np.exp(1j*angle)
    def background(t, pair):
        z = r+d*t
        f,v = pair
        return d/z*np.array([v,np.sin(2*f)+base.charge(f)*base.qp(f)/z**2-v])
    field = solve(background,(0,length),sol.sol(np.log(r)),1e-11,True)
    t = np.linspace(length,0,round(length/step)+1)
    x = r+d*t
    return x,potentials(x,field(t),radial)


def determinant(sol,k,r,h,ray,free=False,radial=False):
    x,coeff = ray
    assert np.min((k*(x[0]-r)).imag)>0
    u,v = regular(sol,k,r,h,free,radial)
    def wave(z):
        return (np.exp(1j*k*z)*(1+1j/(k*z)))[:,None,None]*np.eye(2)
    if free:
        coeff = tuple(0*c for c in coeff)
    g,j = march(x,k[:,None],coeff,wave(x[0]),wave(x[1]))
    W = g.transpose(0,2,1)@v-j.transpose(0,2,1)@u
    return np.linalg.det(W*(k/(3j))[:,None,None])


def rectangle(left,right,depth,n):
    corners = [left-1j*depth,right-1j*depth,right,left,left-1j*depth]
    return np.concatenate([np.linspace(a,b,n,endpoint=False) for a,b in zip(corners,corners[1:])])


def run(out):
    out.mkdir(exist_ok=True,parents=True)
    sol = profile()
    rows = []
    for r,angle,length,h,step,n in [(2,1.06,64,.004,.016,96),(3,1.19,80,.002,.01,192)]:
        ray = contour(sol,r,angle,length,step)
        for left,right,depth in [(.15,4.,.15),(.85,2.4,.95)]:
            k = rectangle(left,right,depth,n)
            det = determinant(sol,k,r,h,ray)
            free = determinant(sol,k[::12],r,h,ray,True)
            delta = np.angle(np.roll(det,-1)/det)
            count = round(sum(delta)/(2*np.pi))
            row = [r,angle,length,h,step,n,left,right,depth,count,
                   min(abs(det)),max(abs(delta)),max(abs(free-1))]
            rows.append(row)
            print(*row,flush=True)
            assert row[-1] < .001 and row[-2] < np.pi/2
        # Positive control. Substitute the known radial potential and a free spectator.
        radial_ray = contour(sol,r,angle,length,step,True)
        det = determinant(sol,k,r,h,radial_ray,radial=True)
        delta = np.angle(np.roll(det,-1)/det)
        print('radial control',sum(delta)/(2*np.pi),max(abs(delta)))
        assert abs(sum(delta)/(2*np.pi)-1)<1e-7 and max(abs(delta))<np.pi/2
    base.save(out,'counts','radius angle length h step per_edge left right depth count min_abs max_phase free_error',rows)


if __name__ == '__main__':
    run(Path(sys.argv[1]))
