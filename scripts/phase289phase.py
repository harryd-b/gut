"""Phase-cycled superposition test and held-out transfer curves."""
from phase289check import *
from phase289extra import extra

def cycle(y):
    z=np.fft.fft(np.stack(y),axis=0)/4
    return z[1,:,5]/modes(60,center)[3][0],z[3,:,10]

def concentration(z):
    return abs(np.mean(np.exp(1j*np.angle(z))))

def align(b):
    ref=cycle([read(60,center,.005,i) for i in range(8)])
    cases=[]
    for j in phases:
        mix=cycle([read(60,center,.005,i,b,(3*i+j)%8) for i in range(8)])
        fast=cycle([read(60,center,0,0,b,(3*i+j)%8) for i in range(8)])
        cases.append((mix,fast))
    for span in (30,60):
        for mid in range(span//2,201-span//2,5):
            def phasor(z):
                return avg(z*np.exp(-3j*np.angle(ref[0])),mid-span/2,mid+span/2)
            signal=phasor(ref[1])
            combined=[];null=[];errors=[];slow=[];fastamps=[]
            for j,(mix,fast) in zip(phases,cases):
                actual=phasor(mix[1])
                predicted=signal+phasor(fast[1])
                fastamps.append(abs(phasor(fast[1])))
                errors.append(abs(actual-predicted)/(abs(signal)+fastamps[-1]))
                def relative(u):
                    return avg(u/ref[0],mid-span/2,mid+span/2)
                slow.append(abs(relative(mix[0]-ref[0]-fast[0])))
                combined.append(actual*np.exp(-3j*np.angle(relative(mix[0]))))
                null.append(predicted*np.exp(-3j*np.angle(relative(ref[0]+fast[0]))))
                paths.append(dict(b=b,span=span,t=mid,offset=j,phase=np.angle(combined[-1]),
                                  passive=np.angle(null[-1]),response=abs(actual),expected=abs(predicted)))
            yield dict(b=b,span=span,t=mid,signal=abs(signal),fast=np.mean(fastamps),
                       alignment=concentration(combined),passive=concentration(null),
                       error=np.median(errors),slow=np.median(slow))

def predict():
    d=np.genfromtxt(folder/'transfer.csv',names=True,delimiter=',').view(np.recarray)
    d=np.sort(d[(d.n==60)&(d.a==.005)],order='s').view(np.recarray)
    train=np.array([round(p*100,5) in shares for p in d.s])
    assert sum(train)==5 and len(d)==10
    target=d.measured*np.exp(1j*d.phase)
    k=d.kernelReal+1j*d.kernelImag
    rows=[dict(s=p,training=int(tr),actual=abs(y),phase=np.angle(y)) for p,tr,y in zip(d.s,train,target)]
    for label,predictor in [('smooth',d.detuning),('pole',k)]:
        M=np.column_stack([np.ones(len(d)),predictor])
        out=M@np.linalg.lstsq(M[train],target[train],rcond=None)[0]
        print(label,'held-out relative error',np.linalg.norm((target-out)[~train])/np.linalg.norm(target[~train]))
        for row,y in zip(rows,out):
            row[label]=abs(y);row[label+'Phase']=np.angle(y)
    save('prediction',rows)

if __name__=='__main__':
    predict()
    paths=[]
    records=[row for b in (5e-7,.0001) for row in align(b)]
    save('alignment',records);save('paths',paths)
    for b in (5e-7,.0001):
        for span in (30,60):
            data=[a for a in records if a['b']==b and a['span']==span]
            print(b,span,'median residuals',*[np.median([a[k] for a in data]) for k in ('error','slow')])
            for a in data:
                if a['t'] in [30,90,150,170]:
                    print(*[round(a[k],4) for k in ('t','alignment','passive','error')])
    allruns={x['run']:x for x in csv.DictReader((folder/'budgets.csv').open())}
    allruns.update(budgets)
    assert len(allruns)==208,len(allruns)
    save('budgets',list(allruns.values()))
