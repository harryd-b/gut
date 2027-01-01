"""Analytic local and extended kernels, plus replay regression."""
from phase239_summary import OUT, np
import csv


def check():
    with (OUT.parent/'phase238'/'results.csv').open() as f:
        ref={(int(r['L']),int(r['mode'])):float(r['invariant_R'])
             for r in csv.DictReader(f) if r['group']=='matched' and r['pairs']=='32'}
    for L in (6,8,10):
        k=4*np.sin(np.pi*np.arange(L)/L)**2
        d=np.minimum(np.arange(L),L-np.arange(L))
        for a in (0.,.125):
            p=2*k+a*k*k
            c=np.fft.ifft(p).real
            np.testing.assert_allclose(c[0],4+6*a)
            np.testing.assert_allclose(c[1],-2-4*a)
            np.testing.assert_allclose(c[2],a,atol=1e-14)
            np.testing.assert_allclose(c[d>=2].sum(),2*a,atol=1e-14)
        with np.load(OUT/f'L{L}_32.npz') as data:
            for n in (1,2):
                np.testing.assert_allclose(data['power'][:,:,n].mean()/k[n],ref[L,n],rtol=1e-10)
    print('Local, extended and Phase 238 spectrum controls passed')


if __name__=='__main__':
    check()
