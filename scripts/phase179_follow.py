"""Resolve neighbouring poles and repeat late order-eight continuation."""
from phase179 import static,prepare,locate,base,Path,sys,np


def run(out):
    data = np.loadtxt(out/'order8.csv',skiprows=1,delimiter=',')
    sol = None
    rows = []
    for i in range(161):
        if i%8==0:
            sol = static(i/800,sol,True)
    k = complex(data[80,4],-data[80,5])
    prev = None
    for i in range(161,241):
        kap = i/800
        sol = static(kap,sol,True)
        guess = k+(k-prev if prev is not None else -.02)
        prev = k
        k,err = locate(prepare(sol,kap,8,guess,True),guess)
        assert abs(k-guess)<.05
        change = abs(k-complex(data[i//2,4],-data[i//2,5])) if i%2==0 else ''
        rows.append([kap,k.real,-k.imag,abs(k-guess),change])
    print('maximum frequency-plane displacement',max(r[-1] for r in rows if r[-1]!=''),flush=True)
    base.save(out,'follow','kappa omega gamma step_error coarse_difference',rows)
    peaks = np.loadtxt(out/'real.csv',skiprows=1,delimiter=',')
    nearby = []
    for _,_,w,delay,_ in peaks[(peaks[:,0]==8)&(peaks[:,1]==0)]:
        guess = w-2j/delay
        z,_ = locate(prepare(sol,.3,8,guess,True),guess)
        assert abs(z.real-w)<.01
        nearby.append([w,z.real,-z.imag,-z.real/(2*np.pi*z.imag)])
    print(nearby)
    base.save(out,'nearby','delay_peak omega gamma cycles',nearby)


if __name__=='__main__':
    run(Path(sys.argv[1]))
