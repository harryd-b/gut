"""Independent follow-up to the frozen L=4 calibration."""
from pathlib import Path
import numpy as np
root=Path(__file__).resolve().parents[1]/'data'/'phase261'
def load(name):
    return np.loadtxt(root/(name+'.csv'),delimiter=',',skiprows=1)

def shape(L,d):
    k=4*np.sin(np.pi*np.arange(L)/L)**2
    lap=k[:,None,None]+k[None,:,None]+k
    lap[0,0,0]=np.inf
    g=np.fft.ifftn(1/lap).real[:,0,0]
    return np.array([g[1]-g[d]+(d*d-1)/(2*L**3),d-1])

def jack(x):
    return np.vstack([x.sum(0),x.sum(0)-x])

def se(x):
    return np.sqrt(15)*np.std(x[1:])

def slope(r,L,d):
    s=r[(r[:,0]==L)&(r[:,3]==d)]
    assert np.array_equal(s[:,1],np.arange(16))
    mass,total=jack(s[:,4:]).T
    return total/(2*mass)

old=load('../phase260/static')
a=load('static')
a[:,4:]+=old[:,4:]
cal=slope(a,4,2)-slope(a,4,1)
assert abs(cal[0]-.036848680002)<1e-12
fresh=load('fresh')
rows=[]
for L in [6,8,10,12]:
    d=L//2
    obs=slope(fresh,L,d)-slope(fresh,L,1)
    row=[L,d,obs[0],se(obs)]
    for ratio in shape(L,d)/shape(4,2):
        pred=cal*ratio
        row.extend([pred[0],obs[0]-pred[0],np.hypot(se(obs),se(pred))])
    rows.append(row)
np.savetxt(root/'test.csv',rows,delimiter=',',fmt='%.11g',comments='',
           header='L,d,estimate,se,predC,resC,seC,predL,resL,seL')
print(np.round(rows,6))
print('RMS',np.mean(np.array(rows)[:,[5,8]]**2,axis=0)**.5)
repeat=load('repeat')
assert np.array_equal(repeat[::6,1],np.arange(64))
def block(r):
    vals=[]
    for d in [1,6]:
        x=r[(r[:,0]==12)&(r[:,3]==d)]
        mass,total=jack(x[:,4:]).T
        vals.append(total/(2*mass))
    v=vals[1]-vals[0]
    return [len(x),v[0],np.sqrt(len(x)-1)*np.std(v[1:])]
batches=[block(r) for r in np.split(repeat,4)]
batches.extend([block(repeat),block(np.vstack([fresh[fresh[:,0]==12],repeat]))])
np.savetxt(root/'replication.csv',batches,delimiter=',',fmt='%.11g',comments='',header='chains,derivative,se')
print('L12',np.round(batches,6))
