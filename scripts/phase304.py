"""Independent centre diagnostics for the Phase 303 core pulse."""
from phase303 import np,static,json,io,Path,subprocess,csv,sys,out as prior
from functools import lru_cache
out=prior.parent/'phase304'
out.mkdir(exist_ok=True)
def save(name,rows):
    with (out/(name+'.csv')).open('w',newline='') as stream:
        writer=csv.DictWriter(stream,fieldnames=rows[0],lineterminator='\n')
        writer.writeheader()
        writer.writerows(rows)

@lru_cache(None)
def state(n,g):
    x=np.arange(-16,16,1/n)
    F,_,L,_=static(x,1/n,g)[:,0]
    D=lambda z:n*(np.roll(z,2)-8*np.roll(z,1)+8*np.roll(z,-1)-np.roll(z,-2))/12
    T=D(F-x*np.pi/16)+np.pi/16
    B=D(L)
    M=np.sum(T*T/np.exp(L)+B*B/(g or 1))/n
    return x,F,L,T,B,M

def run(name,n,end,g=.05,k=4,angle=1,steps=2):
    x,F,L,T,B,M=state(n,g)
    win=np.cos(np.pi*np.clip(x,-2,2)/4)**4
    a=angle*np.pi/4
    pulse=np.sqrt(2)*win*(np.cos(a)*np.sin(k*x)+np.sin(a)*np.cos(k*x))
    pulse-=win*(pulse@T)/(win@T)
    if name.startswith('balanced'):
        # Remove the independent net energy current at launch, retaining pulse energy.
        N=np.exp(L)
        J=T*N**2
        correction=win*(J-T*(win*J@T)/(win*T@T))
        norm=pulse**2@N
        pulse-=correction*(pulse@J)/(correction@J)
        pulse*=np.sqrt(norm/(pulse**2@N))
        assert abs(pulse@J)+abs(pulse@T)<1e-10
    data=dict(F=F.tolist(),L=L.tolist(),T=T.tolist(),B=B.tolist(),x=x.tolist(),
              p=(.12*pulse).tolist(),n=n,g=g,M=M,end=end,steps=steps)
    proc=subprocess.run(['node',str(Path(__file__).with_suffix('.cjs'))],input=json.dumps(data),
                        text=True,stdout=subprocess.PIPE,check=True)
    arr=np.loadtxt(io.StringIO(proc.stdout),delimiter=',')
    assert arr.shape==(8*end+1,12)
    np.save(out/(name+'.npy'),arr)
    print(name,arr[-1,1],arr[-1,4],np.ptp(arr[:,8]),flush=True)

if __name__=='__main__':
    for job in sys.argv[1:] or ['16','24','32','angles','controls','tight','extend','balanced']:
        if job.isdigit():
            run('long'+job,int(job),4400)
        elif job=='angles':
            for i in range(8):
                run('angle'+str(i),16,440,angle=i)
        elif job=='controls':
            for k in (2,3,5,6):
                run('k'+str(k),16,440,k=k)
            for i in (0,25,75):
                run('g'+str(i),16,440,g=i/1000)
            run('repeat',16,440,steps=4)
        elif job=='tight':
            run('tight',32,4400,steps=4)
        elif job=='extend':
            run('extended',16,13200)
            run('extended24',24,13200)
        elif job=='balanced':
            for n in (16,24):
                run('balanced'+str(n),n,4400)
