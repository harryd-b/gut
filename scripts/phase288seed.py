from phase284base import load,fields,step,record,k,previous,np,csv,charge,qp
from types import SimpleNamespace
from functools import lru_cache
import json
folder=previous.parent/'phase288'
folder.mkdir(exist_ok=True)
def write(name,rows):
    with (folder/(name+'.csv')).open('w',newline='') as f:
        out=csv.DictWriter(f,fieldnames=rows[0],lineterminator='\n')
        out.writeheader();out.writerows(rows)

@lru_cache(None)
def background(percent,strength=k):
    obj=SimpleNamespace(sol=load('A'))
    s=percent/100
    if percent!=25 or strength!=k:
        for u in np.linspace(0,1,6)[1:]:
            obj=step(.25+(s-.25)*u,k+(strength-k)*u,5e-5,80,2e-8,obj)
    return obj.sol

if __name__=='__main__':
    for percent in (23.7023,25,24,26):
        for n in ([80,120] if percent==25 else [80]):
            x=np.arange(1,26*n+1)/n
            r=x+6*(x-np.arctan(x))
            F,u,V,h,N,A,hy=fields(background(percent),np.log(np.minimum(r,80)))
            F*=np.minimum(1,80/r)**2
            f=F-np.pi;z=h/r**2
            pulse=r/2*np.exp(.5*(1-(r/2)**2))
            (folder/f'seed{n}_{percent}.json').write_text(json.dumps([pulse.tolist(),[],f.tolist(),z.tolist(),f.tolist(),z.tolist(),x.tolist()]))
