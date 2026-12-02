import csv
import math
import os
from pathlib import Path
import sys

sys.dont_write_bytecode = True
for name in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS',
             'VECLIB_MAXIMUM_THREADS','NUMEXPR_NUM_THREADS'):
    os.environ[name] = '1'
import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parents[1]/'research'/'rate3'/'astra_r22'/'code'))
from spectral import move


def sqrt2_sign(a,b):
    if not b:
        return (a>0)-(a<0)
    if b < 0:
        return -sqrt2_sign(-a,-b)
    return 1 if a >= 0 or 2*b*b > a*a else -1


def band(z,t,M):
    a,b = z
    near = round(M*(a+math.sqrt(2)*b)/2**(t/2))
    s = 1 << (t//2)
    return near - (sqrt2_sign(M*a-(0 if t%2 else near*s),
                              M*b-(near*s if t%2 else 0)) < 0)


def is_square(a,b,n):
    root = math.isqrt(n)
    if root*root != n:
        return False
    for k in (a+root,a-root):
        if k<0 or k%2:
            continue
        c = math.isqrt(k//2)
        if 2*c*c != k:
            continue
        rest = a-c*c
        if rest<0 or rest%2:
            continue
        d = math.isqrt(rest//2)
        if c*c+2*d*d == a and 2*c*d == abs(b):
            return True
    return False


def reduce_band(rows, N, m, Y):
    lat = list(rows)
    B = sum(len(rows[z]) for z in lat)
    freq = np.arange(1,m)
    weights = (2/m)*(1-freq/m)
    modes = np.zeros((len(lat),m-1))
    norms = []
    for i,(a,b) in enumerate(lat):
        phi = np.array(rows[a,b])
        modes[i] = np.sum(np.cos(8*phi[:,None]*freq),axis=0)
        assert np.max(abs(np.sum(np.sin(8*phi[:,None]*freq),axis=0)),initial=0) < 1e-8
        A,C = N-a*a-2*b*b,-2*a*b
        norms.append((A,C,A*A-2*C*C))
    centered = (modes*weights) @ modes.T
    V = np.dot(weights,modes.sum(axis=0)**2)
    assert abs(V-centered.sum()) < 1e-6
    U = 0.
    small = common = 0
    for i,(a,b,n) in enumerate(norms):
        for j in range(i+1):
            c,d,nj = norms[j]
            factor = 1 if i==j else 2
            pairs = factor*len(rows[lat[i]])*len(rows[lat[j]])
            if is_square(a*c+2*b*d,a*d+b*c,n*nj):
                small += pairs
            elif math.gcd(n,nj,a*d-b*c,a*c-2*b*d) >= Y:
                common += pairs
            else:
                U += factor*centered[i,j]
    assert abs(V-U) <= small+common+1e-6
    return B,len(lat),small,common,V,U


def main():
    points = {tuple((sgn*(j==i),0) for j in range(3))
              for sgn in (-1,1) for i in range(3)}
    with (HERE.parent/'data'/'fejer.csv').open('w',newline='') as out:
        w = csv.writer(out,lineterminator='\n')
        w.writerow(('tag','t','j','B','levels','small_squareclass_pairs',
                    'additional_large_gcd_pairs','V','U','U_over_N_10_13'))
        for t in range(15):
            N = 1 << t
            assert len(points) == 12*N-6
            if t>=11:
                J = 2**(5*t/13)
                M = math.floor(J) if t%13 else (1 << (5*t//13))
                m = 1+M//8
                groups = [{} for j in range(math.floor(M*(1/math.sqrt(3)+1/J))+1)]
                bands = {}
                for x,y,z in points:
                    if z not in bands:
                        bands[z] = band(z,t,M)
                    j = bands[z]
                    if 0<=j<len(groups):
                        phi = math.atan2(y[0]+math.sqrt(2)*y[1], x[0]+math.sqrt(2)*x[1])
                        groups[j].setdefault(z,[]).append(phi)
                for j,rows in enumerate(groups):
                    B,n,small,common,V,U = reduce_band(rows,N,m,2**(49*t/104))
                    w.writerow(('[NUMERICAL]',t,j,B,n,small,common,V,U,U/2**(10*t/13)))
            if t<14:
                points = ({tuple((2*b,a) for a,b in p) for p in points}
                          | {move(p,i) for p in points for i in range(3)})


if __name__ == '__main__':
    main()
