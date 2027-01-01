"""Static winding states and input controls for the variational integrator."""
from phase300 import np,static,out as prior
from pathlib import Path
import subprocess,json,sys,io,csv
out=prior.parent/'phase303'
out.mkdir(exist_ok=True)
def save(name,rows):
    with (out/(name+'.csv')).open('w',newline='') as f:
        writer=csv.DictWriter(f,fieldnames=rows[0],lineterminator='\n')
        writer.writeheader()
        writer.writerows(rows)

def evolve(tag,n,end):
    g=0 if tag=='flat' else .05
    length=24 if tag=='short' else 32
    x=np.arange(-length/2,length/2,1/n)
    F,_,L,_=static(x,1/n,g)[:,0]
    def D(z):
        return n*(np.roll(z,2)-8*np.roll(z,1)+8*np.roll(z,-1)-np.roll(z,-2))/12
    T=D(F-x*2*np.pi/length)+2*np.pi/length
    B=D(L)
    M=np.sum(T*T/np.exp(L)+B*B/(g or 1))/n
    z=(x-(-.5 if tag=='mirror' else .5))%length-length/2
    pulse=np.sin(3*z)*np.cos(np.pi*np.clip(z/3,-1,1)/2)**4
    if tag=='core':
        win=np.cos(np.pi*np.clip(x,-2,2)/4)**4
        pulse=win*(np.sin(4*x)+np.cos(4*x))
        pulse-=win*(pulse@T)/(win@T)
    data=dict(F=F.tolist(),L=L.tolist(),T=T.tolist(),B=B.tolist(),profile=(.12*pulse).tolist(),
              n=n,g=g,M=M,end=end,amps=[1,-1,.5,-.5],reverse=tag=='reverse')
    proc=subprocess.run(['node',str(Path(__file__).with_suffix('.cjs'))],input=json.dumps(data),
                        text=True,stdout=subprocess.PIPE,check=True)
    a=np.loadtxt(io.StringIO(proc.stdout),delimiter=',')
    assert a.shape==(16*end+1,22)
    np.save(out/(tag+str(n)+'.npy'),a)
    print(tag,n,a[-1,6],flush=True)

if __name__=='__main__':
    for job in sys.argv[1:] or ['main','short','flat','core','mirror','reverse','fine']:
        for n in ([64] if job=='fine' else [16] if job in ('mirror','reverse') else
                  [16,32,48] if job in ('main','short') else [16,32]):
            evolve('main' if job=='fine' else job,n,110 if job in ('mirror','reverse','fine') else 440)
