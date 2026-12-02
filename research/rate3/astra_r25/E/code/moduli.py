import csv
import math
import os
from pathlib import Path
import sys
import tempfile

sys.dont_write_bytecode = True
for name in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS',
             'VECLIB_MAXIMUM_THREADS','NUMEXPR_NUM_THREADS'):
    os.environ[name] = '1'

import numpy as np
from angular_pole import bump, generator, roots
from pole import box_rows, ideal_classes, latitude_ideal
from fejer import band

HERE = Path(__file__).resolve().parent


def integer_divisors(n):
    for d in range(1,math.isqrt(n)+1):
        if n%d==0:
            yield d
            if d*d!=n:
                yield n//d


def subset(small,big):
    c,d,r = big
    C,D,R = small
    return C%c==0 and (C*D)%(c*d)==0 and (C*(R-r))%(c*d)==0


def ideal_data(limit, modes, ideal_count):
    by_norm, data = {}, {}
    ordered = sorted((c*c*d,(c,d,r)) for c,d,r,_ in ideal_classes(limit))
    for n,I in ordered:
        proper = [K for v in integer_divisors(n) for K in by_norm.get(v,()) if subset(I,K)]
        a,b = generator(I)
        angles = roots(a,b)
        assert len(angles) == 8*ideal_count(a,b)
        coeff = np.cos(8*angles[:,None]*modes).sum(axis=0)/8
        for K in proper:
            coeff -= data[K][2]
        data[I] = n,proper,coeff
        by_norm.setdefault(n,[]).append(I)
    return data


def run(t,data):
    N = 1 << t
    J = 2**(5*t/13)
    M = int(J) if t%13 else (1 << (5*t//13))
    m = 1+M//8
    count = 1+math.floor(M*(1/math.sqrt(3)+1/J))
    D, P = 2**(79*t/208),int(2**(79*t/104))
    width = 2**(-15*t/104)
    x,y = box_rows(t)
    nonzero = (x!=0)|(y!=0)
    a,b = np.r_[x,-x[nonzero]], np.r_[y,-y[nonzero]]
    A, B = N-a*a-2*b*b, -2*a*b
    interior = (A!=0)|(B!=0)
    a,b,A,B = [v[interior] for v in (a,b,A,B)]
    u = (a+math.sqrt(2)*b)/math.sqrt(N)
    bands = np.fromiter((band((int(a0),int(b0)),t,M) for a0,b0 in zip(a,b)),dtype=int)
    cz = 4*(1+(a%2==0).astype(int))
    test = np.array([bump((u-(j+.5)/M)/width)*cz/(width*M) for j in range(count)])
    upper_terms, spectral_terms, exact_terms = {}, {}, {}
    total, upper = np.zeros(count),np.zeros(count)
    single_max = 0.
    pairs = 0
    weights = (2/m)*(1-np.arange(1,m)/m)
    for I,(n,proper,coeff) in data.items():
        if n>P:
            break
        if n<=D:
            continue
        c,d,r = I
        mask = (B%c==0) & ((A-r*B)%(c*d)==0)
        hit = mask & (bands>=0) & (bands<count)
        gamma = np.bincount(bands[hit],weights=cz[hit],minlength=count)
        gamma -= test[:,mask].sum(axis=1)
        single_max = max(single_max,np.max(abs(gamma)))
        upper_terms[I] = (1+len(proper))**2*abs(gamma)
        spectral_terms[I] = gamma[:,None]*coeff[None,:m-1]
        smaller = [K for K in proper if K in spectral_terms]
        family = [*smaller,I]
        upper += sum(upper_terms[K] for K in family)**2
        pairs += len(family)**2
        # T(I) = sum_{lcm(d,e)|I} contribution(d,e).
        joint = sum(spectral_terms[K] for K in family)
        exact_terms[I] = (joint**2) @ weights - sum(exact_terms[K] for K in smaller)
        total += exact_terms[I]
    assert np.all(abs(total) <= upper+1e-5)
    return [(t,D,P,pairs,single_max,j,upper[j],total[j]) for j in range(count)]


def main():
    with tempfile.TemporaryDirectory(dir=HERE) as build:
        build = Path(build)
        os.environ['TMPDIR'] = os.environ['CLANG_MODULE_CACHE_PATH'] = str(build)
        data = ideal_data(int(2**(79*16/104)),np.arange(1,int(2**(80/13))//8+1),
                          latitude_ideal(build))
    with (HERE.parent/'data'/'moduli.csv').open('w',newline='') as f:
        w = csv.writer(f,lineterminator='\n')
        w.writerow(('tag','t','D','P_floor','pairs_with_multiplicity',
                    'max_abs_gamma','j','absolute_upper','signed_sum'))
        for t in range(11,17):
            for row in run(t,data):
                w.writerow(('[NUMERICAL]',*row))


if __name__ == '__main__':
    main()
