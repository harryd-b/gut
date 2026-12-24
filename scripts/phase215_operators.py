"""Check deck projection and ordered compositions on finite residue spaces only."""
import csv
import sys
from pathlib import Path
import numpy as np
from phase215 import save


def test(D,u,a,b):
    j = np.arange(D)
    z = np.exp(2j*np.pi*j/D)
    clock = z[None,:]*z[:,None]**(-u)
    P = sum(clock**i for i in j)/D
    target = (j[None,:]-u*j[:,None])%D==0
    assert np.max(abs(P-target))<1e-11 and target.sum()==D
    # The paired Fourier transform and opposite twists must preserve
    # the matching tensor. No assertion of a physical modular clock.
    S = np.exp(2j*np.pi*np.outer(j,j)/D)/np.sqrt(D)
    T = np.exp(1j*np.pi*j*j/D)
    S_err = np.max(abs(S @ P @ S.conj().T-P))
    T_err = np.max(abs(T[:,None]*P*T[None,:].conj()-P))
    assert max(S_err,T_err)<1.e-11
    def shift(v,i,k):
        return np.roll(v,(i,k),axis=(0,1))
    def E(v):
        return shift(v,a,a)
    def M(v):
        return shift(v,b,-b)
    # Include all sectors with different amplitudes to avoid accidental
    # invariance under a nontrivial permutation of the sites.
    state = target*(1+j[:,None]+1j*j[None,:])
    state /= np.linalg.norm(state)
    leakage = lambda v: np.linalg.norm((1-P)*v)
    forbidden = leakage(shift(state,1,0))
    leakage_max = max(leakage(E(state)),leakage(M(state)))
    assert abs(forbidden-1)<1.e-11 and leakage_max<1.e-11
    assert np.max(abs(E(M(state))-M(E(state))))<1.e-11
    left = z[:,None]**a
    right = z[None,:]**a
    phase = np.vdot(M(left*state),left*M(state))
    combined = left*right.conj()
    whole = np.vdot(M(combined*state),combined*M(state))
    assert abs(phase+1)<1.e-11 and abs(whole-1)<1.e-11
    return [D,u,S_err,T_err,forbidden,leakage_max,phase.real,whole.real]


if __name__=='__main__':
    out = Path(sys.argv[1])
    with (out/'models.csv').open() as f:
        results = [test(*(int(row[key]) for key in ('D','u','a','b')))
                   for row in csv.DictReader(f)]
    save(out,'operators','D u S_error T_error one_sided_leak paired_leak left_phase combined_phase',results)
    print('Max errors',np.max(np.abs(np.array(results)[:,[2,3,5]]),axis=0))
