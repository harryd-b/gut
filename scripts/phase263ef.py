"""Continuum controls and conditional state inversion. All charges are unit winding."""
from pathlib import Path
import numpy as np
from scipy.optimize import brentq
from scipy.linalg import expm
from phase161 import run

root=Path(__file__).resolve().parents[1]/'data'/'phase263'
root.mkdir(parents=True,exist_ok=True)

def save(name,head,rows):
    np.savetxt(root/(name+'.csv'),rows,delimiter=',',header=head,fmt='%.12g',comments='')

def load(name):
    return np.loadtxt(root/(name+'.csv'),delimiter=',',skiprows=1)

# Rerun the original model and compare the physically relevant columns.
run(root/'radial')
for name in ['radial','stability','dilation']:
    np.testing.assert_allclose(load('radial/'+name),load('../phase161/'+name),rtol=1e-6,atol=1e-9)
I,x50,xrms,I2,IC=load('radial/radial')[-1,2:7]
assert abs(I2-IC)<1e-8 and load('radial/stability')[:,2].min()>0

# Treat six Planck areas / 4 as an assigned entropy, not a derived horizon.
def entropy(kappa):
    return kappa/np.expm1(kappa)-np.log(-np.expm1(-kappa))

k=np.array([.5,1.,1.5,2.])
T=brentq(lambda t:entropy(k/t).sum()-1.5,.01,10)
assert abs(entropy(k/T).sum()-1.5)<1e-11
osc=[]; cores=[]
for Z in [.25,.5,1.,2.,4.]:
    # g_e = Z, gamma=1/Z in c=1 units. Canonical field charge is sqrt(Z).
    charge=np.sqrt(Z)
    f=1.
    ell=charge/(4*np.pi*f)
    mass=charge*f*I/2
    R=ell*x50
    # Second family with R50 fixed to one length unit.
    f_fixed=charge*x50/(4*np.pi)
    M_fixed=charge*f_fixed*I/2
    phase=Z/(4*np.pi)
    np.testing.assert_allclose([2*mass*R/(I*x50),2*M_fixed/(I*x50)],phase)
    cores.append([Z,charge,f,ell,R,mass,mass*R,f_fixed,M_fixed,phase])
    for q in k:
        # (A,D) canonical pair, B=q A, positive generator of modular flow.
        K=np.diag([q*q/Z,Z])/T
        J=np.array([[0,1],[-1,0]])
        W=J@K
        nu=.5/np.tanh(q/(2*T))
        V=nu*np.diag([Z/q,q/Z])
        freq=np.max(np.abs(np.linalg.eigvals(W)))
        kappa=2*np.arctanh(.5/np.sqrt(np.linalg.det(V)))
        reconstructed=kappa*np.sqrt(np.linalg.det(V))*np.linalg.inv(V)
        assert np.linalg.norm(K-reconstructed)<1e-11
        assert np.linalg.norm(W@V+V@W.T)<1e-11
        assert np.linalg.norm(expm(W*(2*np.pi*T/q))-np.eye(2))<1e-10
        SD,SB=V[1,1],q*q*V[0,0]
        phase_rec=np.sqrt(SB/SD)/(4*np.pi)
        assert abs(phase_rec-phase)<1e-12
        osc.append([Z,q,T,freq,entropy(q/T),SD,SB,phase_rec,np.linalg.norm(K-reconstructed)])
save('modes','Z,k,T,mod_gap,S,SD,SB,phase_from_covariance,K_error',osc)
save('cores','Z,canonical_charge,f,ell,R50,mass,mass_R50,f_at_R50_one,mass_at_R50_one,phase_input',cores)

# A single electric measurement admits all positive modular gaps.
# Match the actual L=24 first-mode mean. None of these inputs are thermal data.
a=load('../phase257/chains')
a=a[(a[:,0]==24)&(a[:,1]==2)]
assert np.array_equal(a[:,2],np.repeat(np.arange(16),2))
weights=a[:,7].reshape(16,2)
S=(a[:,10:14].reshape(16,2,4)*weights[:,:,None]).sum(1)/weights.sum(1)[:,None]
ratio=S[:,3]/S[:,0]
r=ratio.mean()
se=ratio.std(ddof=1)/4
mom=2*np.sin(np.pi*np.arange(1,5)/24)
rows=[]
for gap in [.035,.06,.085,.125,.5,1,2,4,8]:
    Z=mom[0]/(2*S[:,0].mean()*np.tanh(gap/2))
    SD=mom/(2*Z*np.tanh(gap*mom/(2*mom[0])))
    assert abs(SD[0]-S[:,0].mean())<1e-12
    rows.append([gap,Z,*SD,SD[-1]/SD[0],r,se])
save('one_mode','assumed_gap,Z,S1,S2,S3,S4,ratio,observed,se',rows)
vac=mom/(2*S.mean(0))
save('vacuum','m,k,mean_D,implied_Z_at_zero_T',np.column_stack([np.arange(1,5),mom,S.mean(0),vac]))
print('I x50/2, I xrms/2, T',I*x50/2,I*xrms/2,T)
print('vac',vac,'ratio',r,se)
