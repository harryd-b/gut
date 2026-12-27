"""Independent derivative, thermal state, 3D Gaussian and scale checks."""
from phase258ac import basis,parent,np,zs,csv,out


def save(name,header,rows):
    with (out/(name+'.csv')).open('w',newline='') as stream:
        w=csv.writer(stream,lineterminator='\n')
        w.writerow(header.split())
        w.writerows(rows)


def clocks():
    for a in (1,2):
        for end in (0,1):
            F,pairs=basis(2,0,end)
            n=abs(F).sum(1)
            H0,psi=parent(n,pairs,a)
            H0=H0.toarray()
            E=np.diag(n/2)
            rho=np.diag(psi**2)
            slope=psi@E@psi
            for h in (1e-4,1e-5):
                derivative=(np.linalg.eigvalsh(H0+h*E)[0]-np.linalg.eigvalsh(H0-h*E)[0])/(2*h)
                assert abs(derivative-slope)<1e-7
            for z in zs:
                H=H0+z*E
                defect=np.linalg.norm(H@rho-rho@H)
                assert defect>1e-5
                e,U=np.linalg.eigh(H)
                for T in (.5,1.,2.):
                    prob=np.exp(-(e-e[0])/T)
                    Z=prob.sum()
                    prob/=Z
                    state=(U*prob)@U.T
                    K=(U*(-np.log(prob)))@U.T
                    dK=(e[1]-e[0])/T
                    err=np.linalg.norm(T*K-H-(T*K-H)[0,0]*np.eye(len(e)))
                    assert err<1e-10
                    yield a,end,z,slope,derivative,defect,T,e[1]-e[0],dK,np.linalg.norm(state-rho),err


def fits():
    ladder=np.genfromtxt(out/'ladder.csv',names=True,delimiter=',')
    prism=np.genfromtxt(out/'prism.csv',names=True,delimiter=',')
    for a in (1,2):
        for z in zs:
            p=prism[(prism['L']==4)&(prism['a']==a)&(prism['z']==z)]
            energies=p['relative'][1:4]
            if z>0: assert np.all(np.diff(energies)>0)
            for m in (1,2):
                r=ladder[(ladder['a']==a)&(ladder['z']==z)&(ladder['m']==m)]
                k=r['k'][-3:]
                y=r['gap'][-3:]
                speed=k@y/(k@k)
                linear=np.linalg.norm(y-k*speed)
                c,g=np.polyfit(k*k,y*y,1)
                gapped=np.linalg.norm(y-np.sqrt(g+c*k*k))
                yield a,z,m,linear,gapped,np.sqrt(max(g,0)),r['speed'][-1]/r['speed'][-3],*energies


def bulk(v):
    # L^3 lattice with noncompact canonical pair per transverse mode.
    for gamma in (.5,1.,2.):
        for z in zs:
            A=z/(4*np.pi)
            for L in (8,16,32,64,128,256):
                k=2*np.sin(np.pi/L)
                u=z+gamma*k*k/(4*v*v)
                b=gamma*k*k
                H=np.array([[0.,u],[-b,0.]])
                omega=max(abs(np.linalg.eigvals(H)))
                var=b/(2*omega)
                c=np.sqrt(z*gamma)
                star=2*v*np.sqrt(z/gamma)
                # Subtract the higher derivative term from the reconstructed u.
                recovered=omega/(2*var)-gamma*k*k/(4*v*v)
                np.testing.assert_allclose(recovered,z,atol=1e-12)
                yield gamma,z,L,k,omega,omega/k,c,star,var,A,recovered/(4*np.pi)


def static():
    # 3D periodic Poisson solve with point source and sink. Direct face energy.
    for L in (16,32,64):
        freq=4*np.sin(np.pi*np.arange(L)/L)**2
        denom=freq[:,None,None]+freq[None,:,None]+freq[None,None,:]
        denom[0,0,0]=np.inf
        green=np.fft.ifftn(1/denom).real
        for d in (2,4,8):
            rho=np.zeros_like(green)
            rho[0,0,0]=1
            rho[d,0,0]=-1
            P=np.fft.ifftn(np.fft.fftn(rho)/denom).real
            flux=[P-np.roll(P,-1,i) for i in range(3)]
            assert np.max(abs(sum(f-np.roll(f,1,i) for i,f in enumerate(flux))-rho))<1e-12
            for z in zs:
                pair=z*sum(np.sum(f*f) for f in flux)/2
                connected=pair-z*green[0,0,0]
                np.testing.assert_allclose(connected,-z*green[d,0,0],atol=1e-12)
                yield L,d,z,pair,connected,green[d,0,0],-connected/green[d,0,0]


def scales(v):
    # hbar=c=1. Impose equal long-wave speed, not an absolute energy calibration.
    for factor in (.25,.5,1.,2.,4.):
        z=factor/(2*v)
        gamma=1/z
        kstar=2*v*np.sqrt(z/gamma)
        T=v*z
        for ell in (.5,1.,2.):
            yield factor,ell,z,gamma,kstar,kstar/ell,T,z/(4*np.pi*T),z/(4*np.pi)


if __name__=='__main__':
    prior=np.genfromtxt(out.parent/'phase256'/'extension'/'vacuum_summary.csv',names=True,delimiter=',')
    v=prior[-1]['v']
    save('clock','a end z perturbation finite_diff commutator T gap modular_gap distance identity_error',clocks())
    save('fits','a z mode linear_error gapped_error fitted_gap speed_ratio E1 E2 E3',fits())
    save('bulk','gamma z L k omega phase_speed c crossover variance static_coeff recovered_coeff',bulk(v))
    save('static','L d z energy connected green recovered_z',static())
    save('scales','factor ell_over_lp z gamma kstar_lattice kstar_planck T log_cost_coeff energy_coeff',scales(v))

    # Supplemental shape check: with c=1, gamma=1/z and T=v*z,
    # the Gaussian thermal variance returns to v at both ends.
    raw=np.genfromtxt(out.parent/'phase257'/'chains.csv',names=True,delimiter=',')
    raw=raw[(raw['L']==24)&(raw['a']==2)]
    weights=raw['samples'].reshape(16,2)
    spectra=np.array([np.average(raw['S'+str(m)].reshape(16,2),axis=1,weights=weights) for m in (1,2,3,4)])
    k=2*np.sin(np.pi*np.arange(1,5)/24)
    def shape():
        for star in (.01,.25,.5,1.,2.,4.,16.):
            x=k/star
            r=x/np.sqrt(1+x*x)/np.tanh(x*np.sqrt(1+x*x))
            ratio=spectra[-1]/spectra[0]
            yield star,star/2,*r,r[-1]/r[0],np.mean(ratio),np.std(ratio,ddof=1)/4
    save('shape','kstar T S1_over_v S2_over_v S3_over_v S4_over_v predicted_ratio observed_ratio chain_se',shape())
