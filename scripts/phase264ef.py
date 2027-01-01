"""Classical radial wave operator, plus modular clock and Maxwell controls."""
import numpy as np
from scipy.integrate import solve_bvp
from scipy.linalg import eigh_tridiagonal
from scipy.optimize import brentq
from phase161 import rhs,boundary,trial,charge,qp
from phase264 import read,save

_,_,I,x50,_,_,_,*_=read('../phase263/radial/radial')[-1]
size=read('../phase263/radial/trial').reshape(-1)[2]
y=np.linspace(np.log(5e-5),np.log(160),701)
sol=solve_bvp(rhs,boundary,y,trial(np.exp(y)/size),tol=1e-8,max_nodes=50000)
assert sol.success
assert abs(np.exp(brentq(lambda y:sol.sol(y)[0]-np.pi/2,y[0],y[-1]))-x50)<1e-6
free=brentq(lambda u:np.sin(u)-u*np.cos(u),4,5)
rows=[]
for R in [10,20,40,80,160]:
    for dx in [.02,.01,.005]:
        x=np.arange(1,round(R/dx))*dx
        t=sol.sol(np.log(x))[0]
        W=2*np.cos(2*t)+(qp(t)**2-2*charge(t)*np.sin(2*t)/np.pi)/x**2
        # u=x eta, not the static log-radius Hessian from Phase 161.
        w2,V=eigh_tridiagonal(2/dx**2+W/x**2,np.full(len(t)-1,-1/dx**2),
                              select='i',select_range=(0,2))
        assert w2[0]>0
        for m,w in enumerate(np.sqrt(w2)):
            rows.append([R,dx,m+1,w,w*R,free,w*x50,np.sum(V[x<=1,m]**2)])
save('radial','outer,dx,m,omega_ell,omega_outer,free_root1,omega_R50,core_fraction',rows)
print(np.array(rows)[6::9])
# A known geometric scale and a calibrated time do not determine the action amplitude.
# Fix ell=1 and therefore f=e/(4pi); all linearized classical spectra are the same.
spectrum=rows
rows=[]
for e in [.5,1,2]:
    f=e/(4*np.pi)
    R50=e*x50/(4*np.pi*f)
    mass=e*f*I/2
    for T in [.5,1,2]:
        omega=next(a[3] for a in spectrum if a[0]==40 and a[1]==.01 and a[2]==1)
        rows.append([e,f,R50,T,omega,omega/T,mass,mass*R50,e**2/(4*np.pi)])
save('scale','charge,f,R50,T,omega_box,assumed_modular_gap,M,M_R50,phase_input',rows)

# Canonical continuum controls: two transverse polarizations, zero longitudinal.
controls=[]
for Z in [.25,.5,1.,2.,4.]:
    for L in [6,8,12,16,24]:
        for m in [1,2]:
            k=2*np.sin(np.pi*m/L)
            for T in [0,.5]:
                nu=.5 if T==0 else .5/np.tanh(k/(2*T))
                D=k*nu/Z
                B=k*nu*Z
                field=np.sqrt(B/D)/(4*np.pi)
                e=np.sqrt(Z)
                f=.7
                core=(e*f*I/2)*(x50*e/(4*np.pi*f))/(I*x50/2)
                assert abs(field-core)<1e-13
                controls.append([Z,L,m,T,k,D,B,0.,field,core])
save('positive','Z_input,L,m,T,k,SD,ST,SL,field,core',controls)

# Supplemental scattering test. Match u to a*jhat_1 + b*yhat_1 using
# value and derivative at each radius. The scattering phase is atan2(-b,a).
def scatter(dx,free_field=False):
    k=np.arange(1,801)*.01
    out=[]
    x=np.arange(1,round(80/dx)+4)*dx
    t=sol.sol(np.log(x))[0]
    W=2*np.cos(2*t)+(qp(t)**2-2*charge(t)*np.sin(2*t)/np.pi)/x**2
    potential=(2 if free_field else W)/x**2
    # Regular solution u=x^2(1+c*x^2+...) at the origin.
    c=(potential[0]-2/dx**2-k*k)/10
    u0=dx**2*(1+c*dx**2)
    u1=4*dx**2*(1+c*4*dx**2)
    def coeff(j):
        return (potential[j]-k*k)*(dx**2/12)
    z0,z1=coeff(0),coeff(1)
    history=[u0,u1]
    matches={round(R/dx)+1:R for R in [10,20,40,80]}
    for j in range(2,len(x)):
        z2=coeff(j)
        u2=(2*(1+5*z1)*u1-(1-z0)*u0)/(1-z2)
        history=(history+[u2])[-5:]
        if j in matches:
            R=matches[j]
            u=history[2]
            du=(history[0]-8*history[1]+8*history[3]-history[4])/(12*dx*k)
            y=R*k
            sn,cs=np.sin(y),np.cos(y)
            b1=sn/y-cs
            b2=-cs/y-sn
            a=u*(-cs-b2/y)-du*b2
            b=du*b1-u*(sn-b1/y)
            phase=np.unwrap(np.arctan2(-b,a))
            delay=2*np.gradient(phase,k)
            out.append((R,k,phase,delay))
        z0,z1=z1,z2
        u0,u1=u1,u2
    return out

feature=[];scan=[]
for dx in [.02,.01,.005]:
    for R,k,phase,delay in scatter(dx):
        peak=delay.argmax()
        feature.append([dx,R,k[peak],delay[peak],phase.max(),k[phase.argmax()]])
        if dx==.005 and R==80:scan=np.column_stack([k,phase,delay])
print(np.round(feature,6))
control=max(np.max(abs(p)) for _,_,p,_ in scatter(.005,True))
print('free phase defect',control)
assert control<1e-4
save('features','dx,R,k_max_delay,max_delay,max_phase,k_max_phase',feature)
save('scattering','omega_ell,phase,delay',scan)

# Check the broad delay maximum with a separate adaptive ODE solve at R=40.
from scipy.integrate import solve_ivp
k=np.linspace(1.37,1.43,61)
def wave(x,y):
    a,b=np.split(y,2)
    F=sol.sol(np.log(x))[0]
    W=2*np.cos(2*F)+(qp(F)**2-2*charge(F)*np.sin(2*F)/np.pi)/x**2
    return np.r_[b,(W/x**2-k*k)*a]
s=1e-4
check=solve_ivp(wave,(s,40),np.r_[np.full(len(k),s*s),np.full(len(k),2*s)],
                method='DOP853',rtol=1e-11,atol=1e-13)
assert check.success
a,b=np.split(check.y[:,-1],2)
# For an outgoing l=1 wave u=(1+i/y) exp(i y), Wronskian phase
# differs from the free solution by the scattering phase.
y=40*k
H=(1+1j/y)*np.exp(1j*y)
dH=1j*(H-np.exp(1j*y)/y**2)
# For free regular jhat_1 the dimensionless Wronskian is -i.
phase=-np.unwrap(np.angle(1j*(a*dH-b*H/k)))
delay=2*np.gradient(phase,k)
peak=delay.argmax()
assert np.max(abs(phase[::10]-scan[136:143,1]))<1e-5
assert 0<peak<len(k)-1 and abs(k[peak]-feature[-1][2])<.01
save('adaptive','omega_ell,phase,delay',np.column_stack([k,phase,delay]))
print('adaptive peak, delay, product',k[peak],delay[peak],k[peak]*x50)
