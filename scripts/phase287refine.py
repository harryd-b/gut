"""Exploratory refinement after the initial sweep."""
from phase287 import *
from concurrent.futures import ProcessPoolExecutor
def one(args):
    f,h,d=args
    return test(f,dr=h,width=d)
if __name__=='__main__':
    jobs=[]
    for d in (.4,.6):
        for h in (.01,.005):
            for f in [.304,.306,.307,.3075,.308,.3085,.309,.3095,.310,.311,.312,.314,
                      .3335,.334,.336,.34,.35,.354,.356,.357,.358,.36,.365,.37,.372,.374,.376,.38,.39]:
                jobs.append((f,h,d))
        for f in [.308,.3085,.309,.3095,.3335,.34,.35,.357,.36,.374,.39]:
            jobs.append((f,.0025,d))
    with ProcessPoolExecutor(5) as pool:
        rows=[]
        for row in pool.map(one,jobs):
            rows.append(row)
            if len(rows)%20==0:save('refine',rows);print(len(rows),flush=True)
        save('refine',rows)
