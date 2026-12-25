"""Supplementary connectivity test on ordered runs, with independent seeds."""
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
from phase237 import np,T,OUT,DEVICE,BATCH,CASES,norm,geometry,sweep,currents,csv


def components(field,L):
    # A positive link at x runs from dual cube x-e_mu into cube x.
    loc,axis=np.nonzero(field)
    if not len(loc):
        return [0]*6
    step=L**(3-axis)
    start=loc-step+L*step*((loc//step)%L==0)
    vertices,idx=np.unique(np.r_[start,loc],return_inverse=True)
    s,t=idx.reshape(2,-1)
    val=field[loc,axis]
    adjacency=coo_matrix((np.ones(len(s)),(s,t)),shape=(len(vertices),)*2)
    n,labels=connected_components(adjacency,directed=False)
    divergence=np.bincount(t,val,len(vertices))-np.bincount(s,val,len(vertices))
    closed=np.bincount(labels,abs(divergence),n)==0
    size=np.bincount(labels[s],abs(val),n)
    net=np.bincount(4*labels[s]+axis,val,4*n).reshape(n,4)
    assert not (net[closed]%L).any()
    local=closed&(net==0).all(1)
    return [int(z) for z in (sum(size),sum(size[closed]),closed.sum(),local.sum(),
                               (local&(size==4)).sum(),(closed&~local).sum())]


def run():
    OUT.mkdir(exist_ok=True,parents=True)
    rows=[]
    for case in (1,2,3,4):
        L,beta=CASES[case]
        T.manual_seed(33700+case)
        near,halves,shifts=geometry(L)
        u=norm(T.randn(BATCH,L**4,4,device=DEVICE))
        for _ in range(300):
            sweep(u,halves,beta)
        for i in range(48):
            for _ in range(7):
                sweep(u,halves,beta)
            # Haar-distributed pole for each measurement, using a Householder reflection.
            v=norm(T.randn(BATCH,1,4,device=DEVICE))
            v[:,:,0]-=1
            v=norm(v)
            rot=u-2*(u*v).sum(-1,keepdim=True)*v
            j,_=currents(rot,shifts)
            data=j[:,:,:,:2].cpu().numpy().astype(int)
            for chain,sample in enumerate(data):
                for pole in (0,1):
                    rows.append([case,chain,i,pole,*components(sample[:,:,pole],L)])
        print(case,np.sum([r[4:] for r in rows if r[0]==case],axis=0),flush=True)
    with (OUT/'clusters.csv').open('w',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow('case chain sample pole links closed_links closed_components zero_net four_link wrapping'.split())
        w.writerows(rows)


if __name__=='__main__':
    run()
