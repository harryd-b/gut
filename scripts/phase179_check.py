"""Re-match selected frequencies and bracket first ten-cycle crossings."""
from phase179 import base, static, prepare, locate, flat, parts, Path, sys, np


def run(out):
    seed = flat()
    rows = []
    brackets = []
    data = {}
    indices = {0,80,100,110,120}
    for j in seed:
        a = np.loadtxt(out/('order%d.csv'%j),skiprows=1,delimiter=',')
        assert len(a)==121
        data[j]=a
        ix = np.where(a[:,6]>=10)[0][0]
        indices.update([ix-1,ix])
        brackets.append([j,*a[ix-1:ix+1,1],*a[ix-1:ix+1,6]])
    prev = None
    for i in range(121):
        kap = i/400
        if i not in indices and i%5:
            continue
        prev = static(kap,prev,True)
        if i not in indices:
            continue
        for j in seed:
            row = data[j][i]
            lo,hi = brackets[j-2][1:3]
            if i not in (0,80,100,110,120) and kap not in (lo,hi):
                continue
            guess = complex(row[4],-row[5])
            d = prepare(prev,kap,j,guess,True)
            z,err = locate(d,guess)
            cycles = -z.real/(2*np.pi*z.imag)
            rel = abs(z.imag/guess.imag-1)
            print(j,kap,z,cycles,rel,flush=True)
            rows.append([j,kap,z.real,-z.imag,cycles,abs(z.real/guess.real-1),rel,err])
            if i==0:
                assert abs(z/seed[j]-1)<1e-4
            assert (cycles>=10)==(row[6]>=10)
    base.save(out,'checks','j kappa omega gamma cycles relative_frequency_change relative_width_change residual',rows)
    base.save(out,'crossings','j lower upper lower_cycles upper_cycles',brackets)


if __name__=='__main__':
    run(Path(sys.argv[1]))
