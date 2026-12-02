import csv
import math
import os
import signal
from decimal import Decimal, localcontext
from fractions import Fraction
from pathlib import Path

for name in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','VECLIB_MAXIMUM_THREADS',
             'MKL_NUM_THREADS','BLIS_NUM_THREADS'):
    os.environ[name] = '1'
import numpy as np

S = 1 << 72
DATA = Path(__file__).resolve().parents[1] / 'data'
ZERO = (0, 0)
ONE = (S, S)


def idivceil(a, b):
    return -((-a)//b)


def add(a, b):
    return a[0]+b[0], a[1]+b[1]


def negate(a):
    return -a[1], -a[0]


def times(a, b):
    p = [v*w for v in a for w in b]
    return min(p)//S, idivceil(max(p), S)


def scale(a, n):
    p, q = a[0]*n, a[1]*n
    return min(p,q), max(p,q)


def fixed(fr):
    return fr.numerator*S//fr.denominator, idivceil(fr.numerator*S,fr.denominator)


def divide(a, b):
    assert b[0] > 0
    q = [Fraction(v,w) for v in a for w in b]
    return fixed(min(q))[0], fixed(max(q))[1]


def norm(v):
    lo = sum(0 if l<=0<=h else min(l*l,h*h) for l,h in v)
    hi = sum(max(l*l,h*h) for l,h in v)
    return math.isqrt(lo), 1+math.isqrt(hi)


def fifth_root(n):
    lo, hi = 0, S+1
    while hi-lo>1:
        mid = (lo+hi)//2
        if mid**5 <= n:
            lo = mid
        else:
            hi = mid
    return lo


def embedding(p, tau):
    raw = [fixed(Fraction(float(v))) for v in p]
    length = norm(raw)
    x = [divide(a,length) for a in raw]
    e0 = fifth_root(S**5 >> (2*tau))
    e = e0,e0+1
    r = math.isqrt(2*S*S)
    sqrt2 = r,r+1
    cross = [[ZERO,x[2],negate(x[1])], [negate(x[2]),ZERO,x[0]],
             [x[1],negate(x[0]),ZERO]]
    eye = [[ONE if i==j else ZERO for j in range(3)] for i in range(3)]
    rows = []
    # B(m,n) = (ea, a times x, a'), a=m+sqrt(2)n.
    for i in range(3):
        row = [times(e,v) for v in eye[i]]
        rows.append(row + [times(sqrt2,v) for v in row])
    for row in cross:
        rows.append(row + [times(sqrt2,v) for v in row])
    for row in eye:
        rows.append(row + [negate(times(sqrt2,v)) for v in row])
    assert 1024*sum(h-l for row in rows for l,h in row) <= e0
    return rows


def objective(bounds, z):
    vals = []
    for row in bounds:
        lo, hi = 0, 0
        for a, k in zip(row,z):
            u, v = scale(a, k)
            lo += u
            hi += v
        vals.append((lo,hi))
    return times(add(norm(vals[:3]),norm(vals[3:6])),norm(vals[6:]))


def lll(integer_matrix):
    basis = np.asarray(integer_matrix, dtype=np.float64)/S
    transform = np.eye(6,dtype=object)
    k = 1
    while k<6:
        r = np.linalg.qr(basis@transform.astype(np.float64),mode='r')
        for j in reversed(range(k)):
            q = int(np.rint(r[j,k]/r[j,j]))
            if q:
                transform[:,k] -= q*transform[:,j]
                r[:,k] -= q*r[:,j]
        if r[k,k]**2 >= .75*r[k-1,k-1]**2 - r[k-1,k]**2:
            k += 1
        else:
            transform[:,[k-1,k]] = transform[:,[k,k-1]]
            k = max(1,k-1)
    return transform


def vectors(gram, radius2):
    # z^T G z = sum_i d_i (z_i + sum_{j>i} L_{ji}z_j)^2.
    L = [[Fraction(j==k) for k in range(6)] for j in range(6)]
    ds = []
    for i in range(6):
        d = Fraction(gram[i,i])-sum(L[i][k]**2*ds[k] for k in range(i))
        assert d>0
        ds.append(d)
        for j in range(i+1,6):
            L[j][i] = (gram[j,i]-sum(L[i][k]*L[j][k]*ds[k] for k in range(i)))/d
    z = [0]*6

    def walk(i, remaining, positive):
        if i<0:
            if positive:
                yield z.copy()
            return
        offset = sum((L[j][i]*z[j] for j in range(i+1,6)), Fraction(0))
        p,q = offset.numerator,offset.denominator
        rad = remaining*q*q/ds[i]
        h = math.isqrt(rad.numerator//rad.denominator)
        low, high = idivceil(-h-p,q), (h-p)//q
        for v in range(low if positive else max(0,low), high+1):
            z[i] = v
            yield from walk(i-1, remaining-ds[i]*(v+offset)**2, positive or v!=0)

    yield from walk(5, Fraction(radius2), False)


def minimum(p, tau):
    intervals = embedding(p, tau)
    W = np.array([[(l+h)//2 for l,h in row] for row in intervals], dtype=object)
    U = lll(W)
    A = W@U
    upper, witness = min((objective(intervals,z)[1], z) for z in U.T.tolist())
    bound = upper
    lower = upper
    total = 0
    for v in vectors(A.T@A, 3*bound*S):
        z = (U@v).tolist()
        lo, hi = objective(intervals,z)
        lower = min(lower,lo)
        if hi < upper:
            upper, witness = hi,z
        total += 1
    assert total and 0 < lower <= upper and upper-lower <= (1<<24)
    return lower, upper, witness, total


def main():
    signal.alarm(3500)
    with (DATA/'cap_ranks.csv').open() as infile, (DATA/'rich_caps.csv').open('w',newline='') as f:
        reader = csv.DictReader(infile)
        fields = list(reader.fieldnames)
        writer = csv.writer(f,lineterminator='\n')
        writer.writerow(fields + ['D_lo_times_2p72','D_hi_times_2p72','D','D_over_N_neg_one_fifth',
                                  'm0','m1','m2','n0','n1','n2','n_enum_mod_sign'])
        for row in reader:
            if int(row['rank']) > 3:
                continue
            p = [row[k] for k in ('x','y','z')]
            tau = int(row['tau'])
            lo, hi, z, n = minimum(p,tau)
            with localcontext() as ctx:
                ctx.prec = 32
                d = Decimal(lo+hi)/(2*S)
                ratio = d * Decimal(2)**(Decimal(tau)/5)
                writer.writerow([row[k] for k in fields]+[lo,hi,format(d,'.15g'),
                                format(ratio,'.15g'),*z,n])


if __name__ == '__main__':
    main()
