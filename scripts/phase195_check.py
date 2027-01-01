"""Bounds and independent weak-field response for the size rotor."""
from pathlib import Path
import sys
import numpy as np
from scipy.linalg import eigh_tridiagonal
from scipy.optimize import minimize_scalar
from phase195 import alpha,root,model

# Comparison stage only. No target entered the spectral calculation.
g_e = 2*1.00115965218059
compton = 386.1592674


def run(out):
    def read(name):
        return np.genfromtxt(out/(name+'.csv'),names=True,delimiter=',')
    states = read('states')
    ref = states[(states['em']==1)&(states['measure']==1)&
                 (states['j']==.5)&(states['cells']==36000)]
    E = ref[0]['energy']
    I2,IC,r2,K,D,H,g = np.loadtxt(out/'profile.csv',skiprows=1,delimiter=',')[-1]
    a,b,c,d = alpha*I2/2,alpha*IC/2,3*.75/(4*alpha),D/3
    def product(s):
        return np.sqrt(r2)*(a*s*s+b+c/(K*s*s+d))
    s2 = max(0.,(np.sqrt(c*K/a)-d)/K)
    bound = product(np.sqrt(s2))
    opt = minimize_scalar(product,bounds=(0,100),method='bounded')
    assert opt.success and abs(opt.fun-bound)<1e-10
    assert min(states['MR'][(states['em']==1)&(states['j']==.5)])>=bound
    R = np.genfromtxt(root/'phase188/hydrogen.csv',names=True,delimiter=',')['H_fm'].item()
    rows = []
    for case,mr in [('hydrogen_budget',R/compton),('classical',alpha*(I2+IC)*np.sqrt(r2)/2),
                    ('half_spin_floor',bound),('ground',ref[0]['MR'])]:
        rows.append([case,mr,mr*compton,mr*compton/R])
    model.save(out,'size_bound','case MR radius_if_electron_fm hydrogen_radius_ratio',rows)

    # Rebuild the operator including -b_z m r²/(3L) before diagonalization.
    n = 6000
    du = 70**1.5/n
    u = du*np.arange(n+1)
    s = (u[:-1]+du/2)**(2/3)
    inertia = lambda x: (2*alpha/3)*x*(K*x**2+d)
    L = inertia(s)
    weight = L**1.5
    faces = inertia(u**(2/3))**1.5*9/(8*alpha*H*du**2)
    faces[-1] *= 2
    diag = (faces[1:]+faces[:-1])/weight+a*s+b/s+.375/L
    off = -faces[1:-1]/np.sqrt(weight[1:]*weight[:-1])
    def energy(B,m):
        shift = -B*m*r2*s*s/(3*L)
        return eigh_tridiagonal(diag+shift,off,eigvals_only=True,
                                select='i',select_range=(0,0),tol=1e-13)[0]
    rows = []
    for field in (1e-3,1e-4,1e-5):
        lo,hi = energy(field,.5),energy(field,-.5)
        gyro = 2*energy(0,0)*(hi-lo)/field
        rows.append([field,lo,hi,gyro,abs(gyro/ref[0]['g']-1)])
    assert rows[-1][-1]<1e-5
    model.save(out,'zeeman','field aligned opposed g relative_error',rows)
    print('g, fractional shortfall, size floor, scale, radial ratio',
          ref[0]['g'],1-ref[0]['g']/g_e,bound,np.sqrt(s2),ref[1]['energy']/E)
    print('ell (fm), stiffness (MeV) after mass calibration',
          E*compton, .51099895069*np.sqrt(alpha/(4*np.pi))/E)


if __name__=='__main__':
    run(Path(sys.argv[1]))
