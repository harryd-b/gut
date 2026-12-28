"""Static tests on neutral densities and a graph Hodge decomposition."""
from phase274base import root,save,strip
import numpy as np

def read(name):
    return np.loadtxt(root/(name+'.csv'),delimiter=',',skiprows=1)
chi,C,K=map(read,['flux','density','stiffness'])
links,P=strip()
I=np.eye(10)
D=np.array([I[i]-I[j] for i,j in links])
L=D.T@D
G=np.linalg.pinv(L)
U=np.linalg.qr(D[:,:-1])[0]
W=np.linalg.qr(P.T)[0]
Q=np.column_stack([U,W])
np.testing.assert_allclose(Q.T@Q,np.eye(13),atol=1e-10)
np.testing.assert_allclose(C,D.T@chi@D,atol=1e-9)
np.testing.assert_allclose(C@K,I-.1,atol=1e-9)
def invsqrt(M):
    d,V=np.linalg.eigh(M)
    assert min(d)>0
    return (V/d**.5)@V.T
A=U.T@chi@U
B=W.T@chi@W
X=U.T@chi@W
rho=np.linalg.svd(invsqrt(A)@X@invsqrt(B),compute_uv=False)
print('cross',rho,'gradient',np.linalg.eigvalsh(A),'cycle',np.linalg.eigvalsh(B))
assert max(rho)<1
save('mixing','index,canonicalCorrelation',list(enumerate(rho)))
def pair(M):
    return np.diag(M)[0]+np.diag(M)[1:]-2*M[0,1:]
r=pair(G)
cost=pair(K)
train=np.arange(1,10)%2==0
a,c=np.polyfit(r[train],cost[train],1)
pred=a*r+c
print('fit',a,c)
def rms(x):return np.mean(x*x)**.5
for m in [train,~train]:
    print('RMS',rms((cost-pred)[m]),rms(cost[m]-cost[train].mean()),rms(cost[m]-pred[m])/rms(cost[m]))
# Compare all site pairs and inspect the local term after subtracting aG.
R=K-a*G
rows=[]
for i in range(10):
    for j in range(i+1,10):
        f=I[i]-I[j]
        rows.append([i,j,f@C@f,f@G@f,f@K@f,c+a*f@G@f,f@R@f-c])
save('pairs','start,end,susceptibility,resistance,cost,prediction,error',rows)
print(np.array(rows[:9]).round(6))
print('other pairs RMS',rms(np.array(rows[9:])[:,-1]))
print('K eig',np.linalg.eigvalsh(K))
print('off diagonal residual',np.linalg.norm(K-(a*G+c/2*(I-.1)))/np.linalg.norm(K))
print('k',np.round(K[0],5))
# Additional control eliminating arbitrary site-diagonal energies.
from itertools import combinations
mixed=[]
for i,j,k,l in combinations(range(10),4):
    for a,b,d,e in [(i,j,k,l),(i,k,j,l),(i,l,j,k)]:
        f=I[a]-I[b];h=I[d]-I[e]
        mixed.append([a,b,d,e,f@G@h,f@K@h])
save('dipoles','i,j,k,l,green,stiffness',mixed)
x,y=np.asarray(mixed)[:,4:].T
s=x@y/(x@x)
print('disjoint',len(x),s,rms(y-s*x)/rms(y),sum(abs(x)<1e-10),max(abs(y[abs(x)<1e-10])))
print('example',mixed[np.argmax(abs(y)*(abs(x)<1e-10))])
