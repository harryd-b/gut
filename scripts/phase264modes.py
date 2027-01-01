"""Independent-chain jackknife, with mode/winding checks and oscillator control."""
from phase264 import read,save
import numpy as np

def stats(x):
    return [x[0],x[1:].std()*np.sqrt(15)]

def jack(a):
    return np.vstack([a.mean(0),(a.sum(0)-a)/15])

r=read('chains')
assert r.shape==(1280,16)
est={};rows=[];split=[];contrast=[]
for L in (6,8,12,16,24):
    for w in (0,1):
        for h in (0,1):
            for m in (1,2):
                z=r[(r[:,0]==L)&(r[:,1]==w)&(r[:,5]==h)&(r[:,6]==m)]
                assert np.array_equal(z[:,2],np.repeat(np.arange(16),2))
                half=z[:,7:13].reshape(16,2,6)
                C,C2,D,B,A,cross=jack(half.mean(1)).T
                k=2*np.sin(np.pi*m/L)
                # Ratio to mean canonical bracket. This rescales one expectation only.
                u=np.sqrt(B/D)
                scaled=u/np.abs(C)
                br_sd=np.sqrt(C2-C*C)
                uncertainty=2*np.sqrt(B*D)/(k*abs(C))
                assert np.all(uncertainty>.9)
                vals=[C,br_sd,D,B,A,A/B,u,scaled,cross-C,uncertainty,B-A]
                est[L,w,h,m]=vals
                rows.append([L,w,h,m,k,*sum([stats(x) for x in vals],[])])
                delta=jack(half[:,1]-half[:,0])
                split.append([L,w,h,m,*sum([stats(delta[:,j]) for j in [0,2,3,4]],[])])
        for h in (0,1):
            for m in (1,2):
                for code,key in [(1,(L,w,1-h,m)),(2,(L,w,h,3-m))]:
                    if [w,h,m-1][code]:continue
                    if key not in est:continue
                    first=est[L,w,h,m]
                    second=est[key]
                    line=[]
                    for j in [0,2,3,5,7]:
                        a,b=first[j],second[j]
                        line+=stats(b-a)
                    contrast.append([L,w,h,m,code,*line])
# Wind comparisons require both sectors to be loaded.
for L in (6,8,12,16,24):
    for h in [0,1]:
        for m in [1,2]:
            line=[]
            for j in [0,2,3,5,7]:
                a,b=est[L,0,h,m][j],est[L,1,h,m][j]
                line.extend([b[0]-a[0],np.hypot(stats(a)[1],stats(b)[1])])
            contrast.append([L,0,h,m,0,*line])
def fields(s):
    return ','.join(x+','+x+'_se' for x in s.split())
save('modes','L,wind,twist,m,k,'+fields('C Csd SD ST SL ratio raw calibrated cross_error uncertainty excess'),rows)
save('halves','L,wind,twist,m,'+fields('C SD ST SL'),split)
save('contrasts','L,wind,twist,m,kind,'+fields('C SD ST ratio calibrated'),contrast)
matched=[]
for L in [6,8,12]:
    for w in (0,1):
        first=est[L,w,0,1]
        second=est[2*L,w,0,2]
        line=[]
        for j in [2,3,5,7]:
            a,b=first[j],second[j]
            line.extend([b[0]-a[0],np.hypot(stats(a)[1],stats(b)[1])])
        matched.append([L,2*L,w,*line])
save('matched','L1,L2,wind,'+fields('SD ST ratio calibrated'),matched)

# Supplemental exact short-range identity in this signed product state.
geometry=[]
for (L,w,h,m),vals in est.items():
    z=r[(r[:,0]==L)&(r[:,1]==w)&(r[:,5]==h)&(r[:,6]==m)]
    self_,edge,stack=jack(z[:,13:].reshape(16,2,3).mean(1)).T
    k=2*np.sin(np.pi*m/L)
    predL=self_+4*edge
    predT=predL-edge*k*k
    vals2=[self_,edge,stack,predL,predT,vals[4]-predL,vals[3]-predT]
    geometry.append([L,w,h,m,*sum([stats(x) for x in vals2],[])])
save('geometry','L,wind,twist,m,'+fields('self edge stack predL predT residualL residualT'),geometry)
print('largest standardized residuals')
for rows_,indices in [(rows,[21]),(split,[4,6,8,10]),(geometry,[8,14,16])]:
    print([max(abs(x[j]/x[j+1]) for x in rows_) for j in indices])
print(np.round(np.array(geometry)[-8],7))

# Registered replication of the largest direct-versus-local discrepancy.
r=read('repeat')
r=r[(r[:,5]==1)&(r[:,6]==2)]
assert np.array_equal(r[:,2],np.repeat(np.arange(64),2))
avg=r.reshape(64,2,-1).mean(1)
k=2*np.sin(2*np.pi/16)
res=avg[:,10]-avg[:,13]-(4-k*k)*avg[:,14]
result=[res.mean(),res.std(ddof=1)/8]
save('replication','residual,se', [result])
print('Fresh residual',result)
