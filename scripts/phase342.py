"""Shared triplets, factor-resolved controls and modular visibility."""
from itertools import combinations
from pathlib import Path
import numpy as np
from sympy import Matrix
from scipy.linalg import block_diag
from phase332 import patterns, A, gamma
from phase333 import neutral, save

out = Path(__file__).resolve().parents[1]/'data'/'phase342'
out.mkdir(exist_ok=True)
S = patterns().astype(int)


def tangent():
    gram = S.T@S
    assert np.linalg.matrix_rank(S)==7
    pairs = []
    for a,b in combinations(range(11),2):
        assert np.all(abs(S[:,a]*S[:,b])==1)
        pairs.append([a,b,int(S[0,a]*S[0,b]),int(gram[a,b]),int(gram[a,b]!=0)])
    save(out,'pairs','a b site0 summed detected',pairs)
    print('nonzero pairs',sum(r[-1] for r in pairs))
    ker = np.array([list(x) for x in Matrix(S).nullspace()],int)
    assert np.array_equal(ker[:,7:],np.eye(4)) and not (S@ker.T).any()
    # D diag(d) ker^T = 0 for each scalar entry of a descending rotation.
    constraints = np.vstack([S*v for v in ker])
    assert Matrix(constraints.tolist()).rank()==9
    assert not constraints[:,0].any() and not constraints[:,1:].sum(1).any()
    rows = []
    for j in range(11):
        v = ker[np.argmax(abs(ker[:,j]))].copy()
        initial = S@v
        v[j] *= -1  # pi rotation transverse to a fixed test vector
        rows.append([j,int(initial@initial),int((S@v)@(S@v))])
    assert rows[0][-1]==0 and all(r[-1]>0 for r in rows[1:])
    save(out,'kernel','factor initial_squared turned_squared',rows)


def state(U,t):
    np.testing.assert_allclose((U**2).sum(1),1,atol=1e-13)
    X = np.einsum('ia,ajk->ijk',U,gamma)
    rho = (np.eye(48)+.5*block_diag(*X)+t*np.kron(A,np.eye(4)))/48
    eig = np.linalg.eigvalsh(rho)
    assert eig.min()>0 and abs(eig.sum()-1)<1e-12
    return -np.log(eig)


def word(F,H,u,v):
    # All nine signed secondary angles commute among themselves.
    x,y = S[:,1]*F,S[:,1]*3*H
    c,s = np.cos(x),np.sin(x)
    d,h = np.cos(y),np.sin(y)
    return np.column_stack([c*d-s*h*(u@v),np.outer(s*d,u)+np.outer(c*h,v)+
                            np.outer(s*h,np.cross(u,v))])


def records():
    # Factor-conditioned 48-dimensional blocks, equal classical weights.
    # Rotate only factor 2 by pi/2 while keeping factor 1 fixed.
    x,y,z = np.eye(3)
    rows = []
    for t in (0.,.025):
        for j in range(11):
            f = (.35 if j==1 else .23 if j==2 else 0.)*S[:,j]
            def record(axis):
                return state(np.column_stack([np.cos(f),np.outer(np.sin(f),axis)]),t)
            err = max(abs(record(x)-record(y if j==2 else x)))
            assert err<1e-12
            rows.append([t,j,err])
    save(out,'records','hopping factor spectral_error',rows)


def shells():
    rows = []
    x,y,z = np.eye(3)
    for k,sol in neutral(5e-5,80,5e-8):
        for r in (.2,.4,.8,1.6):
            F,_,H,_,_,_,C,a = sol.sol(np.log(r))
            N = np.exp(a)*np.sqrt(1-C)
            assert N>0
            aligned,turned = word(F,H,x,x),word(F,H,x,y)
            delta = turned[0,0]-aligned[0,0]
            np.testing.assert_allclose(delta,np.sin(F)*np.sin(3*H),atol=1e-14)
            np.testing.assert_allclose(word(F,0,x,x),word(F,0,x,y))
            for t in (0.,.025):
                ref = state(aligned,t)
                test = state(turned,t)
                both = state(word(F,H,y,z),t)
                err = max(abs(test-both))
                assert err<1e-12
                shift = max(abs(test-ref))
                if not t:
                    assert shift<1e-12
                # trace of fourth power of 48 rho - I, using tr(G_u G_v)=4 u.v
                moment = lambda w: np.sum((48*np.exp(-w)-1)**4)
                predicted = 8*.5**2*t**2*np.sum(A*(turned@turned.T-aligned@aligned.T))
                assert abs(moment(test)-moment(ref)-predicted)<1e-11
                rows.append([k,r,N,F,H,t,delta,shift,err,predicted,N*shift])
                if r==.4:
                    print(rows[-1])
    save(out,'shells','gravity radius lapse F H hopping scalar_change max_log_shift common_error fourth_change scaled_shift',rows)


if __name__=='__main__':
    tangent()
    records()
    shells()
