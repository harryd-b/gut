"""Independent local signs. Matrices use the Phase 270 Gauss basis."""
import numpy as np
from scipy.sparse import eye, coo_matrix, bmat
from scipy.sparse.linalg import cg
from phase270base import Space, cycle, links, P, root as previous
root=previous.parent/'phase271'
root.mkdir(exist_ok=True)

def save(name,header,rows):
    np.savetxt(root/(name+'.csv'),rows,header=header,delimiter=',',comments='',fmt='%.14g')

def parts(A,r=1):
    H=A.matrix(r)
    moves=[]
    for h in range(A.p):
        use=A.h==h
        t=A.ratio[use]
        moves.append(coo_matrix((-np.sqrt(np.minimum(t,1/t)),(A.j[use],A.i[use])),shape=H.shape).tocsr())
    return H,moves

def projected(H,moves,t):
    T=sum(moves)
    return H+(np.cos(t)-1)*(T+T.T)

def curvature(H,moves,v,g):
    direct=-sum(v@(T@v) for T in moves)
    reduction=0.
    M=H+2*g*eye(len(v),format='csr')
    err=0.
    for T in moves:
        a=T@v-T.T@v
        u,info=cg(M,a,rtol=1e-11,atol=1e-14)
        assert info==0
        err=max(err,np.linalg.norm(M@u-a))
        reduction+=a@u
    assert direct>=reduction-1e-10 and err<1e-9
    return direct,reduction,direct-reduction,err

def joint(H,moves,t,g):
    I=eye(H.shape[0],format='csr')
    n=2**len(moves)
    D=projected(H,moves,t)
    blocks=[[None]*n for _ in range(n)]
    for a in range(n):
        blocks[a][a]=D+2*g*a.bit_count()*I
        for j,T in enumerate(moves):
            b=a^(1<<j)
            if b>a:
                # X eigenbasis with an i for each excited spin.
                blocks[b][a]=np.sin(t)*(T-T.T)
                blocks[a][b]=blocks[b][a].T
    return bmat(blocks,format='csr')
