from phase274base import root as previous,lowest
import numpy as np
root=previous.parent/'phase275'
root.mkdir(exist_ok=True)
def save(name,header,rows):
    np.savetxt(root/(name+'.csv'),rows,header=header,delimiter=',',comments='',fmt='%.13g')
def read(name,path=root):
    return np.genfromtxt(path/(name+'.csv'),delimiter=',',names=True)
def vacuum(blocks,g):
    H,B=blocks(0,1,g)
    E,v=lowest(H)
    return E,np.array([b@v for b in B])
def probes(A,v,B,L,m):
    q=2*np.pi*m/L
    z=np.exp(1j*q*np.arange(L))/np.sqrt(L)
    F=A.F.reshape(-1,L,3)
    Q=A.Q.reshape(-1,L,2)
    norm=np.sqrt(2+4*np.sin(q/2)**2)
    grad=(Q[:,:,0]-Q[:,:,1])@z/(norm*np.sqrt(2))
    curl=(F[:,:,0]-F[:,:,1]-F[:,:,2]+np.roll(F[:,:,2],-1,axis=1))@z/norm
    out=[]
    for f in [grad,curl,None]:
        u=np.zeros(B[0].shape[1],complex)
        power=0.
        for s,b in enumerate(B):
            if f is None:
                vec=sum(1j*z[j]*(1-2*((s>>j)&1))*v[s^(1<<j)] for j in range(L))
            else:vec=v[s]*f
            power+=np.vdot(vec,vec).real
            u+=b.getH()@vec
        assert abs(np.vdot(u,u).real-power)<1e-9
        out.append(u)
    return out
