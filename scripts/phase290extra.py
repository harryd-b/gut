"""Additional resolvent poles and a finite-age turn-on diagnostic."""
from phase290pole import *
def extension():
    jobs=[(p,.005,40,.02,guess) for n,p in groups if n==60
          for guess in (.953-.018j,.985-.002j,.993-.0005j)]
    jobs.extend((p,h,R,.02,guess) for p in (23.75,23.9) for h,R in [(.0025,40),(.005,48)]
                for guess in (.985-.002j,.993-.0005j))
    with ProcessPoolExecutor(4) as pool:
        save('extra',[row for rows in pool.map(calculate,jobs) for row in rows])
if __name__=='__main__':extension()
