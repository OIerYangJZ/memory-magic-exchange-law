import csv
import itertools
import math
import sys
from collections import Counter
from fractions import Fraction as F
from pathlib import Path

sys.dont_write_bytecode = True
from g5_sign import ONE, ROOT2, ZERO, add, child, mul, neg, scale

DEGREE = 64
PRECISION = 80
DATA = Path(__file__).resolve().parents[1] / 'data'


def orbits(t):
    def expand(v, h):
        power = scale(ROOT2 if (t-h) % 2 else ONE, 2**((t-h)//2))
        v = [mul(power, x) for x in v]
        return sorted({tuple(neg(q) if sg else q for q, sg in zip(w, signs))
                       for w in itertools.permutations(v)
                       for signs in itertools.product(range(2), repeat=3)})

    base = (ONE, ONE, ROOT2)
    for h, v in enumerate(((ONE, ZERO, ZERO), (ONE, ONE, ZERO), base)):
        yield expand(v, h)
    level = [(child(base, 0), 0)]
    for h in range(3, t+1):
        for v, axis in level:
            yield expand(v, h)
        level = [(child(v, k), k) for v, axis in level for k in range(3) if k != axis]


def gram(t):
    n = 2**t
    groups = list(orbits(t))
    points = [point for orbit in groups for point in orbit]
    assert len(points) == len(set(points)) == 6*(2*n-1)
    sums = Counter()
    for orbit in groups:
        p = orbit[0]
        for v in points:
            a, b = add(add(mul(p[0], v[0]), mul(p[1], v[1])), mul(p[2], v[2]))
            sums[abs(a), abs(b)] += len(orbit)
    moments = [0]*(DEGREE//2+1)
    for val, multiplicity in sums.items():
        sq = mul(val, val)
        power = ONE
        for i in range(len(moments)):
            moments[i] += multiplicity*power[0]
            power = mul(power, sq)
    moments = [F(v, 36*n**(2*i)) for i, v in enumerate(moments)]
    for j in range(2, DEGREE+1, 2):
        result = sum((-1)**(j//2-i)*math.comb(j, j//2-i)*math.comb(j+2*i, j)*moments[i]
                     for i in range(j//2+1)) / 2**j
        assert result >= 0
        yield j, result


def cap_interval(t):
    den = 2**PRECISION
    lo, hi = 0, den
    while hi-lo > 1:
        mid = (lo+hi)//2
        if mid**11*2**(4*t) <= den**11:
            lo = mid
        else:
            hi = mid
    a0, a1 = F(lo, den), F(hi, den)

    def cosine(a, m):
        return sum((-1)**k*a**(2*k)/math.factorial(2*k) for k in range(m+1))

    return cosine(a1, 13), cosine(a0, 14), a0


def linearization(j, ell):
    def coefficient(n, i):
        return F((-1)**(n//2-i)*math.comb(n, n//2-i)*math.comb(n+2*i, n), 2**n)

    return sum(F(2*ell+1, 2*(a+b+c)+1)*coefficient(j, a)*coefficient(j, b)*coefficient(ell, c)
               for a in range(j//2+1) for b in range(j//2+1) for c in range(ell//2+1))


def sqrt_upper(g):
    if not g:
        return F(0)
    den = 2**20
    return F(1+math.isqrt(g.numerator*den**2//g.denominator), den)


def certificate(t):
    lower, upper, radius_lower = cap_interval(t)
    den = 2**PRECISION
    c = F((den*lower).__floor__(), den)
    err = upper-c
    p = [F(1), c]
    for j in range(1, DEGREE+1):
        p.append(((2*j+1)*c*p[-1]-j*p[-2])/(j+1))
    scale_up = 2**50
    numerator = 0
    grams = dict(gram(t))
    q = 2**(t+1)-1
    deleted = F(q, 3)
    for j, gj in grams.items():
        b = (p[j-1]-p[j+1])/((2*j+1)*(1-c))
        bound = min(F(1), abs(b)+j*j*err/2)
        projection = F(7, 12) if j == 4 else F(1)
        numerator += math.ceil(scale_up*(2*j+1)*projection*gj*bound**16)
        if j <= 6:
            lower_mass = F(q, 2*j+1)-sum(linearization(j, ell)*sqrt_upper(grams[ell])
                                          for ell in range(2, 2*j+1, 2))
            lower_b = max(0, abs(b)-j*j*err/2)
            deleted += (2*j+1)*lower_b**16*max(0, lower_mass)/3
    n = 2**t
    tail = F((t+1)**2*n, 7*DEGREE**14)*(2/radius_lower)**16
    return F(numerator, scale_up), tail, deleted


def run():
    with (DATA / 'uniform.csv').open('w') as out:
        write = csv.writer(out, lineterminator='\n').writerow
        write(['tag', 't', 'degree', 'denominator', 'S_low_upper_num',
               'S_tail_upper_num', 'folded_lower_num', 'Rstar_centered_upper_num'])
        for t in range(3, 10):
            a, tail, deleted = certificate(t)
            den = 3*2**30
            au, tu = math.ceil(a*den), math.ceil(tail*den)
            diag = math.floor(den*deleted)
            write(['[PROVED]', t, DEGREE, den, au, tu, diag, au+tu-diag])
            out.flush()


if __name__ == '__main__':
    run()
