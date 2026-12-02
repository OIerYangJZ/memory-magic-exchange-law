import csv
import math
import os
import sys

for name in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS','VECLIB_MAXIMUM_THREADS'):
    os.environ[name] = '1'
sys.dont_write_bytecode = True
import numpy as np
from mpmath import iv

S = 1 << 112
SQ2 = math.isqrt(2*S*S)
iv.dps = 150


def cap_weights(t, degree):
    J = iv.mpf(2)**(iv.mpf(4*t)/11)
    c = iv.cos(1/J)
    prev, curr = iv.mpf(1), c
    weights = [None]*(degree+1)
    for j in range(2,degree+1):
        coeff = iv.sqrt((2*j+1)/J**iv.mpf('1.25'))*((1+c)*curr/2)**8
        value = float(coeff.mid)
        assert abs(coeff-iv.mpf(value)) < iv.mpf('1e-14')
        weights[j] = value
        prev, curr = curr, ((2*j+1)*c*curr-(j-1)*prev)/(j+2)
    return weights


def grid_modes(M, count, modes):
    values = np.empty((count+1,len(modes)))
    for i in range(count+1):
        re, im, den = M*M-i*i, 2*M*i, M*M+i*i
        a, b, c = 1, 0, 1
        for j in range(modes[-1]+1):
            if j % modes.step == 0:
                values[i,j//modes.step] = a/c
            a, b, c = a*re-b*im, a*im+b*re, c*den
    return values


def rotation(j):
    orders = list(range(0,j+1,4))
    modes = list(range(0,j+1,2))
    rows = [[] for _ in orders]
    comb = [math.comb(2*j,r) for r in range(2*j+1)]
    for k in modes:
        coef = [1,2*k]
        for n in range(2,j+1):
            coef.append((2*k*coef[-1]+(n-2-2*j)*coef[-2])//n)
        for m,row in zip(orders,rows):
            h = coef[j-m]
            q = ((h*h*comb[j+k]*S*S) // (comb[j+m] << (2*j)))
            row.append((1 if h>=0 else -1)*math.isqrt(q))
    return rows


def radial_coefficients(t,j):
    d = rotation(j)
    n = len(d)
    c = [S]+[SQ2]*(n-1)
    R = [[(d[m][2*k]*c[m]*c[k])//(S*S) for k in range(n)] for m in range(n)]
    v = [(S*(i==0)+2*R[i][0])//3 for i in range(n)]
    prev = [0]*n
    for _ in range(t):
        y = [a if i%2==0 else -a for i,a in enumerate(v)]
        nxt = [(S*y[i]+2*sum(r*a for r,a in zip(row,y)))//SQ2-prev[i]
               for i,row in enumerate(R)]
        prev, v = v, nxt
    # m=4l, k=2h, d^j_{m0}(theta) = sum_k (2-[k=0]) d^j_{mk} d^j_{0k} cos(k theta).
    C = [[((1 if k==0 else 2)*c[i]*v[i]*x*y)/(S**4)
          for k,(x,y) in enumerate(zip(row,d[0]))] for i,row in enumerate(d)]
    return np.asarray(C)


def bracket(t):
    J = 2**(4*t/11)
    d = 2*math.ceil(4*J)
    M = 8*d
    P = grid_modes(M,math.ceil(3*M/5),range(0,d+1,2))
    Q = grid_modes(M,math.ceil(M/2),range(0,d+1,4)).T
    vals = np.zeros((len(P),Q.shape[1]))
    weights = cap_weights(t,d)
    for j in range(2,d+1,2):
        coeff = radial_coefficients(t,j)
        m,k = coeff.shape
        y = np.einsum('ik,mk->im',P[:,:k],coeff,optimize=False)
        y = np.einsum('im,mh->ih',y,Q[:m],optimize=False)
        vals += (weights[j]*y)**2
    idx = np.unravel_index(vals.argmax(),vals.shape)
    peak = vals[idx]
    tail = iv.mpf(t+1)**2*2**16 * iv.mpf(2)**(iv.mpf(4*t)/11*(16-iv.mpf('1.25'))) / (7*d**14)
    assert tail < iv.mpf('0.001')
    err = 0.0001
    lo = max(0,math.sqrt(peak)-err)**2
    hi = ((math.sqrt(peak)+err)/(1-1/64))**2+float(tail.b)+1e-12
    return ['[NUMERICAL]',t,d,M,len(P),Q.shape[1],*map(int,idx),peak,float(tail.b),
            math.floor(lo*10000)/10000,math.ceil(hi*10000)/10000]


if __name__ == '__main__':
    wr = csv.writer(sys.stdout,lineterminator='\n')
    wr.writerow(['tag','t','d','M','n_theta','n_phi','i','k','mesh_max_over_W','tail_over_W',
                 'uniform_lower_over_W','uniform_upper_over_W'])
    for t in (8,12):
        wr.writerow(bracket(t))
        sys.stdout.flush()
