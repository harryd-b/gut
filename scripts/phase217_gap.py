"""An integer memory and a transverse oscillator with one modular generator."""
import csv
import sys
from fractions import Fraction
from pathlib import Path
import numpy as np
from scipy.linalg import expm
from scipy.special import logsumexp
from phase161 import save


def shifted_cost(beta,c,W,n):
    # Truncated trace only. Evaluate translated weights on the full
    # integer line, with no wraparound or reflecting boundary.
    j = np.arange(-n,n+1,dtype=float)
    k = beta*c*j*j
    logZ = logsumexp(-k)
    logp = -beta*c*(j-W)**2-logZ
    p = np.exp(logp)
    return p.sum(),p @ (logp+k+logZ)


def wave_cost(beta,n):
    # Displacement of unit modulus adds one quantum on average.
    a = np.diag(np.sqrt(np.arange(1,n)),1)
    D = expm(a.T-a)
    k = beta*np.arange(n)
    p = np.exp(-k-logsumexp(-k))
    # Unitary displacement leaves entropy unchanged.
    return k @ ((D**2) @ p-p)


def run(out):
    out.mkdir(exist_ok=True,parents=True)
    with (Path(__file__).resolve().parents[1]/'data/phase215/models.csv').open() as f:
        models = [r for r in csv.DictReader(f) if int(r['D'])==12 and int(r['u']) in (1,7)]
    assert len(models)==2
    rows,local = [],[]
    for model in models:
        c = float(Fraction(model['E']))
        for beta in (np.log(3.),2*np.log(3.)):
            for N in (16,32,64):
                wave = wave_cost(beta,N)
                for W in (-1,0,1,2,3):
                    mass,delta = shifted_cost(beta,c,W,N)
                    ratio = delta/wave
                    rows.append([model['u'],c,beta,N,W,mass,wave,delta,ratio,c*W**2])
                    if N==64:
                        assert max(abs(mass-1),abs(wave-beta),abs(ratio-c*W**2))<1e-9
        # Local canonical control with H = (z D^2 + B^2/z)/2.
        z = 4*np.pi*c
        for L in (1.,4.):
            for N in (64,128,256,512):
                v = np.cos(2*np.pi*np.arange(N)/N)
                k2 = np.sum((np.roll(v,-1)-v)**2)*(N/L)**2/(v@v)
                eig = np.linalg.eigvals([[0,z],[-k2/z,0]])
                gap = max(eig.imag)
                floor = .5*z*L**3*(1/L**2)**2
                local.append([model['u'],z,L,N,gap,floor,floor/gap])
                if N==512:
                    assert abs(floor/gap/c-1)<1e-5
    # The continuum dispersion removes the common lattice error.
    assert max(abs(row[5]/(2*np.pi/row[2])-row[1]/(4*np.pi)) for row in local)<1e-12
    save(out,'integer','u cost beta cutoff W probability wave shifted ratio target',rows)
    save(out,'local','u stiffness L grid wave_gap flux_floor ratio',local)


if __name__=='__main__':
    run(Path(sys.argv[1]))
