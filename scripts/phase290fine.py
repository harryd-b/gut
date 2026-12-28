"""Finer scan of the cubic response near the dip, including comparison points."""
from phase290pole import calculate,ProcessPoolExecutor,save
if __name__=='__main__':
    jobs=[(p,.0025,40,.02) for p in (23.6,23.73,23.735,23.74,23.745,23.755,23.76,23.765,23.77,23.9)]
    with ProcessPoolExecutor(4) as pool:
        save('fine',[row for rows in pool.map(calculate,jobs) for row in rows])
