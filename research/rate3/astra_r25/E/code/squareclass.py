import csv
import math
import os
from pathlib import Path
import sys
import tempfile

sys.dont_write_bytecode = True
for name in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'MKL_NUM_THREADS',
             'VECLIB_MAXIMUM_THREADS', 'NUMEXPR_NUM_THREADS'):
    os.environ[name] = '1'

import numpy as np
from pole import latitude_ideal
from fejer import band

HERE = Path(__file__).resolve().parent


def squares_on_ellipse(norm, coeff):
    top = math.isqrt(norm // coeff)
    for start in range(0, top + 1, 65536):
        y = np.arange(start, min(top + 1, start + 65536), dtype=np.int64)
        rem = norm - coeff*y*y
        x = np.sqrt(rem).astype(np.int64)
        x += ((x+1)*(x+1) <= rem)
        x -= (x*x > rem)
        exact = (x*x == rem)
        yield from zip(x[exact].tolist(), y[exact].tolist())


def level_sets(D, last):
    levels = [set() for t in range(last+1)]
    for odd in range(1, D+1, 2):
        if D % odd:
            continue
        for i in range(last+1):
            q = odd << i
            for r, l in squares_on_ellipse(q, D):
                if math.gcd(r,l) != 1:
                    continue
                g = math.gcd(r,D)
                for t in range(i,last+1):
                    norm, rem = divmod((1 << t) * g*g,q)
                    if rem:
                        continue
                    for kg, j in squares_on_ellipse(norm,2*D):
                        if kg % g:
                            continue
                        k = kg // g
                        a, b = k*r, (D*l//g)*j
                        for u in {a,-a}:
                            for v in {b,-b}:
                                levels[t].add((u,v))
    return levels


def main():
    with tempfile.TemporaryDirectory(dir=HERE) as build, (HERE.parent / 'data' /
            'squareclass.csv').open('w',newline='') as out:
        os.environ['TMPDIR'] = build
        ideal = latitude_ideal(Path(build))
        w = csv.writer(out,lineterminator='\n')
        w.writerow(('tag','t','D','nonpolar_levels','represented_levels','states',
                    'max_states_in_mesh_band','level_bound'))
        for D in (1,15):
            for t, levels in enumerate(level_sets(D,40)):
                if t < 2:
                    continue
                S = 1 << (t//2)
                sa, sb = (0,S) if t%2 else (S,0)
                levels -= {(sa,sb),(-sa,-sb)}
                if t <= 12:
                    bound = math.isqrt(1 << t)
                    pairs = [(x,y) for x in range(-bound,bound+1)
                                 for y in range(-bound,bound+1)
                                 if x*x+2*y*y <= (1 << t)]
                    dy = {(D*(c*c+2*d*d),2*D*c*d) for c,d in pairs}
                    brute = {(a,b) for a,b in pairs
                             if ((1 << t)-a*a-2*b*b,-2*a*b) in dy}
                    assert levels == brute - {(sa,sb),(-sa,-sb)}
                M = int(2**(5*t/13)) if t%13 else (1 << (5*t//13))
                jlast = math.floor(M*(1/math.sqrt(3)+2**(-5*t/13)))
                counts = {}
                represented = states = 0
                for a,b in levels:
                    m = (4 if a % 2 else 8)*ideal(sa-a,sb-b)*ideal(sa+a,sb+b)
                    states += m
                    represented += int(m != 0)
                    j = band((a,b),t,M)
                    if 0 <= j <= jlast:
                        counts[j] = counts.get(j,0) + m
                assert len(levels) <= 12*(2*t+1)
                w.writerow(('[NUMERICAL]',t,D,len(levels),represented,states,
                            max(counts.values(), default=0),12*(2*t+1)))


if __name__ == '__main__':
    main()
