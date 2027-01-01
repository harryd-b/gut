"""Directional fields on the periodic mesh. Complex numbers encode unit frames."""
import numpy as np
from matplotlib.tri import Triangulation
import phase126_fem as fem
from phase141_solve import system, polygon
from phase141_signal import klein


def turn(w):
    return w.conj()/w


def ray(x, v, s):
    u = np.tanh(s/2)*v
    den = 1+x.conj()*u
    return (x+u)/den, v*turn(den)


def gradient(z, f, ids, edge, c, b, values):
    # rot takes each vertex frame to its common representative.
    rot = np.ones(len(z), complex)
    for k in range(8):
        j = (5*k)%8
        src = np.r_[edge[j+4 if j<4 else j-4,:0:-1], (j+5)%8]
        idx = (j+5)%8
        rot[idx] = rot[j]*turn(c[j]+b[j].conjugate()*z[idx])
        if j<4:
            rot[src[:-1]] = turn(c[j]+b[j].conjugate()*z[src[:-1]])
    assert abs(rot[0]-1)<1e-10
    # Fit the linear term in geodesic normal coordinates over the full star.
    i = np.repeat(f.ravel(),2)
    j = np.stack([np.roll(f,1,1),np.roll(f,-1,1)],axis=2).ravel()
    u = (z[j]-z[i])/(1-z[i].conj()*z[j])
    unit = rot[i]*u/abs(u)
    slope = (values[j]-values[i])/(2*np.arctanh(abs(u)))[:,None]
    def gather(w):
        return np.bincount(ids[i],weights=w)
    a,d,e = gather(unit.real**2),gather(unit.imag**2),gather(unit.real*unit.imag)
    out = []
    for y in slope.T:
        p,q = gather(unit.real*y),gather(unit.imag*y)
        out.append(((d*p-e*q+1j*(a*q-e*p))/(a*d-e*e))[ids]/rot)
    return np.array(out).T.copy()


class Field:
    def __init__(self, name, d, depth, cache, extra):
        vertices,(self.c,_,self.b,_) = polygon(d)
        _,M,_,z,f,ids,_ = system(d,depth)
        edge = fem.mesh(vertices,depth)[2]
        values,g = fem.solve(vertices,depth,return_values=True)
        self.rms = np.sqrt(np.diag(g)/(8*np.pi))
        if extra:
            with np.load(cache/(name+str(depth)+'.npz')) as file:
                self.lam = file['val'][1:4]
                values = np.column_stack((values,file['vec'][ids,:3]))
        self.z,self.f = z,f
        self.grad = gradient(z,f,ids,edge,self.c,self.b,values)
        self.q = klein(z)
        self.locate = Triangulation(self.q.real,self.q.imag,f).get_trifinder()
        self.gamma_inv = (1-abs(z)**2)/(1+abs(z)**2)
        # Compare reconstructed energy to the original FEM Hodge matrix.
        rep = np.unique(ids,return_index=True)[1]
        h = self.grad[rep,:4]
        gram = (h.conj().T @ (np.asarray(M.sum(1))*h)).real
        self.gram_error = np.linalg.norm(gram-g)/np.linalg.norm(g)
        self.seam_check()

    def fold(self, p, v):
        ix = np.arange(len(p))
        for _ in range(40):
            x = p[ix]
            violation = (klein(x)[:,None]*self.b.conj()).real*self.c-abs(self.b)**2
            side = violation.argmax(1)
            mask = violation.max(1)>1e-12
            if not mask.any():
                return p,v
            ix = ix[mask]
            b,c = self.b[side[mask]],self.c[side[mask]]
            den = c-b.conj()*x[mask]
            p[ix] = (c*x[mask]-b)/den
            v[ix] *= turn(den)
        raise ValueError("fold did not terminate")

    def sample(self,p,cols=slice(None)):
        x = klein(p)
        k = self.locate(x.real,x.imag)
        if min(k)<0:
            t = x[k<0]*(1-1e-10)
            k[k<0] = self.locate(t.real,t.imag)
        assert min(k)>=0
        face = self.f[k]
        a,e,g = self.q[face].T
        l,r = e-a,g-a
        det = (l.conj()*r).imag
        v = ((x-a).conj()*r).imag/det
        w = (l.conj()*(x-a)).imag/det
        # Hyperboloid barycentric weights and parallel transport to p.
        weight = np.column_stack((1-v-w,v,w))*self.gamma_inv[face]
        weight /= weight.sum(axis=1)[:,None]
        weight = weight*turn(1-self.z[face]*p.conj()[:,None])
        return np.einsum('ij,ijk->ik',weight,self.grad[face,cols])

    def observe(self,x,v,s,cols=slice(None)):
        p,u = ray(x,v,s)
        p,u = self.fold(p.ravel(),u.ravel())
        assert np.max(abs(abs(u)-1))<1e-10
        return (self.sample(p,cols)*u.conj()[:,None]).real

    def seam_check(self):
        t = np.linspace(-.97,.97,37)
        q = self.q[:8,None]
        x = (q*(1-t)+np.roll(q,-1,axis=0)*(1+t))/2
        p = x/(1+np.sqrt(1-abs(x)**2))
        c,b = self.c[:,None],self.b[:,None]
        den = c-b.conj()*p
        other = (c*p-b)/den
        assert np.max(abs((c*other+b)/(c+b.conj()*other)-p))<1e-11
        assert np.max(abs(turn(den)*turn(c+b.conj()*other)-1))<1e-11
        error = self.sample(p.ravel())*turn(den.ravel())[:,None]-self.sample(other.ravel())
        self.seam = abs(error).max()
        assert self.seam<1e-8, self.seam
