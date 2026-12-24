"""Separate endpoint density, section memory and correlations after a deck turn."""
import csv
from pathlib import Path
import sys
import numpy as np
from phase161 import save


def log_state(M):
    values,U = np.linalg.eigh(M)
    assert min(values)>0
    return (U*np.log(values)) @ U.conj().T


def histories(root,out):
    with (root/'phase216/transport.csv').open() as f:
        records = list(csv.DictReader(f))
    rows = []
    for path in sorted({r['path'] for r in records}):
        selected = [r for r in records if r['path']==path and r['grid']=='64']
        W = int(float(selected[0]['expected']))
        samples = np.array([float(r['integral']) for r in selected])
        assert len(samples)==5 and np.max(abs(samples-W))<2.e-6
        rows.append([path,W,samples.mean(),np.ptp(samples)])
    save(out,'history','path exact section_mean section_spread',rows)
    # Normalized displacement field D_x on a periodic cube. A transverse
    # standing wave at an electric antinode has the same zero divergence.
    rows = []
    for N in (16,32,64):
        L = 4.
        for W,amp in [(0,0),(1,0),(0,1),(1,1),(-1,1)]:
            z = 2*np.pi*np.arange(N)/N
            Dx = np.broadcast_to((W+amp*np.cos(z))/L**2,(N,N,N))
            rho = (np.roll(Dx,-1,axis=0)-Dx)*N/L
            flux = L**2*Dx.mean(axis=(1,2))
            density_cost = 0.
            for i in range(3):
                j = L**2*rho.mean(axis=tuple(k for k in range(3) if k!=i))
                density_cost += L*np.mean(j*j)/6
            norm = L**3*np.mean(Dx**2)
            assert density_cost==0 and np.max(abs(flux-W))<1.e-12
            assert abs(norm-(W*W+amp**2/2)/L)<1.e-12
            rows.append([N,W,amp,density_cost,flux.mean(),norm])
    save(out,'visibility','N flux_label wave_amplitude density_cost flux norm_squared',rows)


def correlations(root,out):
    D = np.diag([.75,.25])
    psi = np.array([np.sqrt(.75),0.,0.,.5])
    product = np.kron(D,D)
    with (root/'phase215/models.csv').open() as f:
        models = list(csv.DictReader(f))
    rows = []
    for model in models:
        d,u,a = [int(model[key]) for key in ('D','u','a')]
        for mix in (0.,.8,.9):
            sigma = mix*np.outer(psi,psi)+(1-mix)*product
            K = -log_state(sigma)
            partial = sigma.reshape(2,2,2,2).transpose(0,3,2,1).reshape(4,4)
            assert (np.linalg.eigvalsh(partial)[0]<0)==bool(mix)
            for W in sorted({-1,0,1,2,3,d}):
                # Two opposite records have sites 0, a and 0, -a.
                phase = np.exp(2j*np.pi*W*a*a/d)
                V = np.kron(np.diag([1.,phase]),np.eye(2))
                rho = V @ sigma @ V.conj().T
                delta = rho-sigma
                T = delta.reshape(2,2,2,2)
                local = max(np.max(abs(np.trace(T,axis1=i,axis2=i+2))) for i in (0,1))
                distance = np.sum(abs(np.linalg.eigvalsh(delta)))/2
                cost = np.trace(delta @ K).real
                relative = np.trace(rho @ (log_state(rho)+K)).real
                predicted = 2*sigma[0,3]*(-K[0,3])*(1-phase.real)
                assert max(local,abs(cost-relative),abs(cost-predicted),
                           np.max(abs(np.diag(delta))))<1.e-10
                if W in (0,d) or not mix:
                    assert max(distance,abs(cost))<1.e-10
                rows.append([d,u,mix,W,local,distance,cost,cost/np.log(3)])
    save(out,'memory','D u mixture W local_error trace_distance modular_cost per_log3',rows)


if __name__=='__main__':
    out = Path(sys.argv[1])
    out.mkdir(exist_ok=True,parents=True)
    root = Path(__file__).resolve().parents[1]/'data'
    histories(root,out)
    correlations(root,out)
