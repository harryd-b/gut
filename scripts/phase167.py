"""Nonlinear unit-degree search for the Phase 161 extension."""
import sys
from pathlib import Path

import numpy as np
import torch
from numpy.polynomial.legendre import Legendre, leggauss
from scipy.integrate import solve_bvp
from scipy.optimize import minimize

import phase161 as base

torch.set_num_threads(1)
torch.set_default_dtype(torch.float64)
pi = np.pi
# left, right, panels, latitude nodes, max even multipole
grids = [(-7, 5, 240, 32, 16), (-8, 6, 420, 48, 24),
         (-9, 7, 640, 64, 32), (-10, 8, 1080, 96, 48)]
starts = ('sphere', 'polar', 'equator', 'four', 'fold', 'layer')


def background():
    z = np.linspace(-14, 11, 1201)
    sol = solve_bvp(base.rhs, base.boundary, z, base.trial(np.exp(z)/.45),
                    tol=1e-9, max_nodes=50000)
    if not sol.success:
        raise RuntimeError(sol.message)
    return sol


def green(y, h, top):
    # Euler-Maclaurin cusp correction through fourth order at each node.
    distance = abs(y[:, None]-y)
    kernels = []
    for ell in range(0, top+1, 2):
        a = ell+.5
        mat = h*np.exp(-a*distance)
        diag = -a*h*h/6 + (a**3*h**4-6*a*h*h)/360
        mat.flat[::len(y)+1] += diag
        for k in (-1, 1):
            mat += np.eye(len(y), k=k)*(3*a*h*h/360)
        kernels.append(mat)
    return torch.from_numpy(np.stack(kernels))


class Space:
    def __init__(self, sol, index, level, transform=None, alternate=False):
        left, right, panels, angles, top = grids[index]
        y, h = np.linspace(left, right, panels+1, retstep=True)
        x = np.exp(y)
        f, fy = sol.sol(y)
        mu, w = leggauss(angles)
        theta = np.arccos(mu)
        self.st = torch.tensor(np.sin(theta))
        self.theta = torch.tensor(theta)
        self.f, self.fy = torch.tensor(f[:, None]), torch.tensor(fy[:, None])
        self.h = h
        self.x = torch.tensor(x[:, None])
        self.w = torch.tensor(w/2)
        self.p = torch.tensor(np.stack([Legendre.basis(i)(mu)*w/2
                                       for i in range(0, top+1, 2)]))
        self.kernel = green(y, h, top)
        self.centers = (np.linspace(-4, 2, 11+4*level) if alternate
                        else np.linspace(-3, 1, 7+2*level))
        self.width = .85*(self.centers[1]-self.centers[0])
        z = (y[:, None]-self.centers)/self.width
        radial = np.exp(-z*z/2)
        deriv = -radial*z/self.width
        self.r = torch.tensor(radial)
        self.dr = torch.tensor(deriv)
        self.m = 2+level
        self.n = len(self.centers)
        modes, dt, scales = [], [], []
        for angular in (False, True):
            for ell in range(2 if angular else 0, 2*self.m+1, 2):
                L = ell*(ell+1)
                poly = Legendre.basis(ell)*np.sqrt(2*ell+1)
                u = poly(mu)
                du = -np.sin(theta)*poly.deriv()(mu)
                if angular:
                    u, du = du/np.sqrt(L), (-L*u-du/np.tan(theta))/np.sqrt(L)
                modes.append(u)
                dt.append(du)
                weight = h*x*(np.sin(f)**2 if angular else 1)
                gram = deriv.T@(weight[:, None]*deriv)
                gram += (L+2)*radial.T@(weight[:, None]*radial)
                scales.append(np.linalg.inv(np.linalg.cholesky(gram).T))
        self.mode = torch.tensor(np.array(modes))
        self.dt = torch.tensor(np.array(dt))
        self.scale = torch.tensor(np.stack(scales)) if transform is None else transform
        self.size = (2*self.m+1)*self.n

    def start(self, name):
        raw = np.zeros((2*self.m+1, self.n))
        def fit(c, width):
            y = np.linspace(-4, 2, 301)
            return np.linalg.lstsq(np.exp(-.5*((y[:, None]-self.centers)/self.width)**2),
                                   np.exp(-.5*((y-c)/width)**2), rcond=None)[0]
        core = fit(-1., .8)
        if name in ('polar', 'equator'):
            raw[1] = (.65 if name == 'polar' else -.65)*core
        elif name == 'four':
            raw[2] = .5*core
        elif name == 'fold':
            # d_theta(sqrt(5) P2)/sqrt(6) = -sqrt(15/8) sin(2 theta)
            raw[self.m+1] = -1.05*core/np.sqrt(15/8)
        elif name == 'layer':
            raw[0] = 2*fit(-.25, .53)-1.8*fit(-1.65, .5)
            raw[1] = .2*core
        elif name != 'sphere':
            raise ValueError(name)
        return np.linalg.solve(self.scale.numpy(), raw[..., None]).ravel()

    def compute(self, vector):
        coeff = torch.bmm(self.scale, vector.view(-1, self.n, 1)).squeeze(-1).T
        def fields(sl):
            a = self.r@coeff[:, sl]
            return a@self.mode[sl], (self.dr@coeff[:, sl])@self.mode[sl], a@self.dt[sl]
        df, dy, ft = fields(slice(0, self.m+1))
        dg, gy, gt = fields(slice(self.m+1, None))
        f, fy, g, gt = self.f+df, self.fy+dy, self.theta+dg, 1+gt
        s2 = torch.sin(f)**2
        ratio = torch.sin(g)/self.st
        local = fy**2+ft**2+s2*(gy**2+gt**2+ratio**2)
        i2 = self.h*torch.sum(self.x[:, 0]*(local@self.w))
        rho = (-2/pi)*s2*ratio*(fy*gt-ft*gy)
        self.density = rho.detach()
        source = (self.p@rho.T)/torch.sqrt(self.x.T)
        field = torch.bmm(self.kernel, source.unsqueeze(2)).squeeze(2)
        terms = self.h*(field*source).sum(dim=1)
        energy = (i2+terms.sum())/2
        with torch.no_grad():
            # Mean squared chord on target, weighted by the reference shell.
            ref, ry = getattr(self, 'reference', (self.f, self.fy))
            delta = df if ref is self.f else f-ref
            chord = 4*torch.sin(delta/2)**2+4*torch.sin(f)*torch.sin(ref)*torch.sin(dg/2)**2
            size = torch.sqrt(torch.clamp(self.h*torch.sum((-ry[:, 0]/pi)*(chord@self.w)), min=0))
            self.stats = [float(a) for a in (self.h*(rho@self.w).sum(),
                          self.h*(rho.abs()@self.w).sum(), terms[1:].sum(), size, i2-terms.sum())]
        return energy

    def evaluate(self, v):
        arg = torch.tensor(v, requires_grad=True)
        energy = self.compute(arg)
        energy.backward()
        return energy.item(), arg.grad.numpy()


def run(out):
    out.mkdir(exist_ok=True, parents=True)
    sol = background()
    data, checks, paths = [], [], []
    for level in range(3):
        space = Space(sol, level, level)
        verify = Space(sol, level+1, level, space.scale)
        for name in starts:
            v = space.start(name)
            initial, grad = space.evaluate(v)
            stats = space.stats
            direction = np.random.default_rng(167).normal(size=v.size)
            direction /= np.linalg.norm(direction)
            e = 1e-5
            fd = (space.evaluate(v+e*direction)[0]-space.evaluate(v-e*direction)[0])/(2*e)
            assert abs(fd-grad@direction) < 1e-6*(1+abs(fd))
            ref, _ = verify.evaluate(v)
            checks.append([level, name, initial, *stats, ref, *verify.stats, fd, grad@direction])
            res = minimize(space.evaluate, v, jac=True, method='L-BFGS-B',
                           options=dict(maxiter=400, gtol=1e-9, ftol=1e-14, maxls=40))
            fine, g = verify.evaluate(res.x)
            row = [level, name, int(res.success), res.nit, res.fun, max(abs(res.jac)),
                   fine, max(abs(g)), *verify.stats]
            data.append(row)
            print(*row, flush=True)
            for fraction in np.linspace(0, 1, 11):
                val, _ = verify.evaluate(fraction*res.x)
                paths.append([level, name, fraction, val, verify.stats[0], verify.stats[3]])
        base.save(out, 'minima', 'level seed success iterations energy grad fine fine_grad Q absQ multipole chord virial', data)
        base.save(out, 'starts', 'level seed energy Q absQ multipole chord virial fine fine_Q fine_absQ fine_multipole fine_chord fine_virial fd ad', checks)
        base.save(out, 'paths', 'level seed fraction energy Q chord', paths)
        del space, verify


if __name__ == '__main__':
    run(Path(sys.argv[1]))
