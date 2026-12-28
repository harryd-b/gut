from phase287 import *
from concurrent.futures import ProcessPoolExecutor

def sweep(job):
    freq,opts=job
    return test(freq,**opts)

if __name__=='__main__':
    grid=sorted(set(list(range(280,391,2))+[325,329,331,335,337,339,341,343,345,347,349,351,353,355,357,359,375]))
    freq=sorted([i/1000 for i in grid]+[.3335,.33375,.3345])
    jobs=[(f,dict(width=d)) for f in freq for d in (.4,.6)]
    for f in [.32,.332,.3335,.334,.336,.34,.35,.36,.38,.39]:
        jobs.extend((f,opts) for opts in [dict(amp=.0025),dict(amp=.00125),dict(linear=True),
                    dict(dr=.01),dict(dr=.005),dict(R=72),dict(H=7),dict(far=2)])
    with ProcessPoolExecutor(5) as pool:
        rows=[]
        for row in pool.map(sweep,jobs):
            rows.append(row)
            if len(rows)%20==0:save('sweep',rows);print(len(rows),flush=True)
        save('sweep',rows)
        print(len(rows),flush=True)
