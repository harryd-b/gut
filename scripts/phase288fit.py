"""Estimate poles from pulses without reading any frequency predictions."""
from phase288seed import folder,write,np
from numpy.lib.stride_tricks import sliding_window_view

def pencil(t,y,rank):
    hankel=sliding_window_view(y,len(y)//3)
    _,_,V=np.linalg.svd(hankel,full_matrices=False)
    A=V[:rank].T
    roots=np.linalg.eigvals(np.linalg.lstsq(A[:-1],A[1:],rcond=None)[0])
    ex=np.log(roots.astype(complex))/(t[1]-t[0])
    ex=ex[(ex.real<.001)&(ex.real>-.5)]
    basis=np.exp(np.outer(t-t[0],ex))
    a=np.linalg.lstsq(basis,y,rcond=None)[0]
    rms=np.linalg.norm(y-basis@a)/np.linalg.norm(y)
    return sorted([(abs(v)*2,z.imag,-z.real,rms,np.angle(v)) for v,z in zip(a,ex) if z.imag>.01],reverse=True)

if __name__=='__main__':
    rows=[];checks=[]
    for f in sorted(folder.glob('*pulse*.csv')):
        d=np.genfromtxt(f,names=True,delimiter=',').view(np.recarray)
        drift=max(abs(d.mass/d.mass[0]-1))
        assert drift<1e-5 and d.t[-1]==300
        checks.append(dict(run=f.stem,drift=drift,degree=max(abs(d.degree-1)),minN=min(d.minN)))
        for key in ('Z2','Z4','Z1','F1','Z8'):
            for start,end,rank in [(30,270,24),(20,230,20),(50,290,28),(30,270,32)]:
                idx=np.where((d.t>=start)&(d.t<=end))[0][::8]
                results=pencil(d.t[idx],d[key][idx],rank)
                if start==30 and rank==24 and key in ('Z2','Z4'):
                    print(f.stem,key,np.round(results[:5],7),flush=True)
                for i,(amp,omega,gamma,rms,phase) in enumerate(results):
                    rows.append(dict(run=f.stem,field=key,start=start,end=end,rank=rank,order=i+1,
                                     amp=amp,omega=omega,gamma=gamma,rms=rms,phase=phase))
    write('ringdown',rows);write('budgets',checks)
