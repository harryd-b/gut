"""Post hoc volume control at the finest run's bare coupling."""
from phase238 import Box, OUT, np

if __name__=='__main__':
    for L in (6,8):
        seed=23830+L
        a,m=Box(L).run(1.2,seed,48,64,32)
        np.savez_compressed(OUT/f'splitfixed{L}.npz',obs=a,modes=m,beta=1.2,seed=seed)
