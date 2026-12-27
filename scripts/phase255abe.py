"""Shared Gaussian faces and exact bounded integer charges."""
from pathlib import Path
from itertools import product
import csv
import numpy as np
from phase254de import graph

out=Path(__file__).resolve().parents[1]/'data'/'phase255'
out.mkdir(parents=True,exist_ok=True)


def save(name,header,rows):
    with (out/(name+'.csv')).open('w',newline='') as stream:
        writer=csv.writer(stream,lineterminator='\n')
        writer.writerow(header.split())
        writer.writerows(rows)


def nested():
    D,axis,edge=graph(5)
    D=D.toarray()
    coords=np.indices((5,5,5)).reshape(3,-1).T-2
    radius=np.max(abs(coords),axis=1)
    origin=np.where(radius==0)[0][0]
    q=np.eye(len(D))[origin]
    # Each row sums faces on a closed cube or its positive x side.
    shells=np.array([(radius<=i).astype(float)@D for i in (0,1,2)])
    patch=((shells>0)&(axis==0)).astype(float)
    # Negative x exterior faces are also outward-oriented.
    patch[2,(D.T@(coords[:,0]==-2).astype(float)>0)&edge]=0
    np.testing.assert_array_equal(patch.sum(axis=1),[1,9,25])
    rng=np.random.default_rng(255)
    for variance in (.25,.5,1.,2.):
        S=variance*D@D.T
        response=variance*D.T@np.linalg.inv(S)
        mean=response@q
        draws=rng.normal(size=(D.shape[1],128))*np.sqrt(variance)
        sample=draws+response@(q[:,None]-D@draws)
        defect=np.max(abs(D@sample-q[:,None]))
        shell_error=np.max(abs(shells@sample-1))
        P=variance*(np.eye(D.shape[1])-response@D)
        V=patch@P@patch.T
        np.testing.assert_allclose(patch@mean,1/6,atol=1e-12)
        corr=V/np.sqrt(np.outer(V.diagonal(),V.diagonal()))
        # Integrate out the intermediate patch in precision coordinates.
        K=np.linalg.inv(V)
        keep=[0,2]
        reduced=K[np.ix_(keep,keep)]-np.outer(K[keep,1],K[1,keep])/K[1,1]
        marginal_error=np.max(abs(np.linalg.inv(reduced)-V[np.ix_(keep,keep)]))
        # Eliminate all noncentral potentials with their charges set to zero.
        idx=np.flatnonzero(radius>0)
        eff=S[origin,origin]-S[origin,idx]@np.linalg.solve(S[np.ix_(idx,idx)],S[idx,origin])
        exact=.5*q@np.linalg.solve(S,q)
        assert max(defect,shell_error,marginal_error,abs(exact-.5/eff))<1e-11
        yield variance,defect,shell_error,corr[0,1],corr[1,2],corr[0,2],marginal_error,exact,.5/eff,.5/S[origin,origin]


def cube():
    # Open 2x2x2 cube: 12 internal plus 24 individual external faces.
    # Two square layers, four vertical faces between layers.
    states=np.array(list(product((-1,0,1),repeat=4)))
    internal=states-np.roll(states,1,axis=1)
    for a in (1,2):
        weights=np.array([a,8-2*a,a])
        ext=np.convolve(np.convolve(weights,weights),weights)
        layer_weight=np.prod(weights[states+1],axis=1)
        def layer(charge,sign):
            need=np.array(charge)-internal[:,None,:]-sign*states[None,:,:]
            allowed=np.all(abs(need)<=3,axis=2)
            counts=np.prod(ext[np.clip(need+3,0,6)],axis=2)*allowed
            return (layer_weight@counts).astype(object)
        def count(q):
            return int(sum(layer(q[:4],1)*layer(q[4:],-1)*layer_weight.astype(object)))
        zero=np.zeros(8,dtype=int)
        Z=count(zero)
        left=np.eye(8,dtype=int)[0]
        single=count(left)
        assert count(-left)==single
        for j,r in ((1,1.),(2,np.sqrt(2)),(6,np.sqrt(3))):
            right=np.eye(8,dtype=int)[j]
            assert count(right)==single
            for sign in (-1,1):
                pair=count(left+sign*right)
                assert pair==count(-left-sign*right)
                cost=np.log((single*single)/(pair*Z))
                yield a,36*3,r,sign,Z,single,pair,cost


if __name__=='__main__':
    save('nested','variance cell_error shell_error corr01 corr12 corr02 marginal_error conditioned eliminated forgotten',nested())
    save('integer','multiplicity bits distance sign vacuum single pair cross',cube())
