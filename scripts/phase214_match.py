"""Free compact gauge control reduced to one periodic transverse polarization."""
from pathlib import Path
import sys
import numpy as np
from phase161 import save

pi = np.pi


def torus(tau,alpha,cut,magnetic=True):
    n = np.arange(-cut,cut+1)[:,None]
    m = n.T if magnetic else 0
    weights = alpha*n*n+m*m/(4*alpha)
    theta = np.exp(-2*pi*tau.imag*weights+2j*pi*tau.real*n*m).sum()
    eta_abs2 = np.exp(-pi*tau.imag/6)*abs(np.prod(1-np.exp(
        2j*pi*tau*np.arange(1,cut+1))))**2
    assert abs(theta.imag)<1.e-11
    return theta.real/eta_abs2


def run(out):
    out.mkdir(exist_ok=True,parents=True)
    waves,cycles,sites = [],[],[]
    for g in (.5,1.,2.):
        alpha = g*g/(4*pi)
        for N in (64,128,256,512):
            h = 2*pi/N
            z = h*np.arange(N)
            # Canonical sites: velocity = g^2 p/h. Derivative on theta
            # is centered for the current bracket, forward for energy.
            phase = np.exp(1j*z)
            dq = (np.roll(phase,1)-np.roll(phase,-1))/(4*np.sqrt(pi)*g)
            dp = g*phase/(2*np.sqrt(pi))
            bracket = 1j*(dq @ dp.conj()-dp @ dq.conj())
            mixed = 1j*(dq @ dp.conj()+dp @ dq.conj())
            mode = np.cos(z)
            omega = np.linalg.norm((np.roll(mode,-1)-mode)/h)/np.linalg.norm(mode)
            electric = .5*h*N*(g*g/(h*N))**2/g**2
            magnetic = .5*h*N/g**2
            assert abs(bracket-np.sinc(2/N))<1.e-12 and abs(mixed)<1.e-12
            if N==512:
                assert max(abs(bracket-1),abs(electric/omega/alpha-1),
                           abs(magnetic/omega*4*alpha-1))<1.e-4
            waves.append([g,N,bracket.real,abs(mixed),omega,electric/omega,magnetic/omega])
        for tau in (.23+.73j,-.31+1.27j):
            for cut in (16,32,64):
                Z = torus(tau,alpha,cut)
                S = torus(-1/tau,alpha,cut)/Z-1
                T = torus(tau+1,alpha,cut)/Z-1
                missing = torus(-1/tau,alpha,cut,False)/torus(tau,alpha,cut,False)-1
                dual = torus(tau,1/(4*alpha),cut)/Z-1
                if cut==64:
                    assert max(abs(S),abs(T),abs(dual))<1.e-12
                cycles.append([g,alpha,tau.real,tau.imag,cut,Z,S,T,dual,missing])
    # Check containment in two equal charge lattices, never infer
    # a fundamental radius from the experimental coupling.
    for R2 in (1.,2.,3.,2*pi):
        for a in (1,2):
            b = R2/(2*a)
            alpha = a*a/R2
            sites.append([R2,a,alpha,b,abs(b-round(b))<1.e-12])
    save(out,'waves','g N bracket mixed omega electric_ratio magnetic_ratio',waves)
    save(out,'cycles','g alpha re_tau im_tau cutoff Z S_error T_error dual_error electric_only_S',cycles)
    save(out,'sites','R_squared electric_site alpha magnetic_site both_integral',sites)


if __name__=='__main__':
    run(Path(sys.argv[1]))
