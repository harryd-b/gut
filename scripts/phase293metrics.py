"""Live metric sampling on all radial grid points out to r=11."""
from phase291seed import folder,seed,target,np,json,run,ThreadPoolExecutor,names
import gzip,csv
out=folder.parent/'phase293'
def save(name,rows):
    with (out/(name+'.csv')).open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=rows[0],lineterminator='\n')
        w.writeheader();w.writerows(rows)

def launch(job):
    n,i,z,a=job
    run(['node','scripts/phase285.cjs',str(n),str(a),'100','0','1','pump',str(target),str(i),str(z),'0'],check=True)

def read(n,i,z,a):
    file=out/f'{n}_{target}_{np.format_float_positional(a,trim="-")}_{i}_{z}_0.f64.gz'
    data=np.frombuffer(gzip.decompress(file.read_bytes()),dtype='<f8').reshape(2001,-1)
    assert np.isfinite(data).all() and data[-1,0]==100 and min(data[:,2])>.2
    return data[:,4:].reshape(2001,-1,4)[:,:,:2]

def radii(n):
    x=np.arange(1,22*n+1)/n
    r=x+6*(x-np.arctan(x))
    return r[r<11]

if __name__=='__main__':
    if not all((folder/f'seed{n}_{target}.json').exists() for n in (80,120)):seed()
    jobs=[]
    for n in (80,120):
        d=json.loads((folder/f'seed{n}_{target}.json').read_text())
        d['indices']=list(range(1,1+len(radii(n))))
        (out/f'seed{n}_{target}.json').write_text(json.dumps(d))
        jobs.append((n,0,0,0))
        jobs.extend((n,i,z,a*sign) for i in range(4) for z in range(2)
                    for a in [.0001,.00005] if (n==80 and a==.0001) or (i,z) in [(0,0),(3,1)]
                    for sign in (-1,1))
    with ThreadPoolExecutor(8) as pool:list(pool.map(launch,jobs))
