import csv
import sys
from collections import Counter
from functools import cache
from fractions import Fraction
from math import isqrt

sys.dont_write_bytecode = True
from mixed_fixers import mul, shell_quaternions, sign


def canonical(v):
    if next(c for c in v if c != (0, 0)) < (0, 0):
        return tuple((-a, -b) for a, b in v)
    return v


def product(u, v):
    # u=2w, v=2w'; the returned coordinates are 2ww' up to sign.
    entries = [[mul(a, b) for b in v] for a in u]
    coords = []
    for j in range(4):
        if j == 0:
            terms = [(1, 0, 0), (-1, 1, 1), (-1, 2, 2), (-1, 3, 3)]
        else:
            k, l = j % 3 + 1, (j+1) % 3 + 1
            terms = [(1, 0, j), (1, j, 0), (1, k, l), (-1, l, k)]
        a, b = (sum(s*entries[k][l][i] for s, k, l in terms) for i in (0, 1))
        assert a % 2 == b % 2 == 0
        coords.append((a//2, b//2))
    return canonical(tuple(coords))


@cache
def shell(n):
    return frozenset(shell_quaternions(n))


def representatives(elements):
    available = set(elements)
    units = shell((1, 0))
    reps = []
    while available:
        u = next(iter(available))
        orbit = {product(u, v) for v in units}
        assert len(orbit) == 24 and orbit <= available
        available.difference_update(orbit)
        reps.append(u)
    return reps


def convolve(left_reps, right):
    return Counter(product(u, v) for u in left_reps for v in right)


def dilate(scalar, elements):
    return {canonical(tuple(mul(scalar, c) for c in w)) for w in elements}


def counts(walks, n, targets):
    out = [0]*len(targets)
    for (a, b, c, d), multiplicity in walks.items():
        bd, ac, cd, ab = mul(b, d), mul(a, c), mul(c, d), mul(a, b)
        b2, c2 = mul(b, b), mul(c, c)
        # z_i = (2n) (g_w e_3)_i.
        z = tuple((bd[i]+ac[i], cd[i]-ab[i], 2*n[i]-b2[i]-c2[i]) for i in (0, 1))
        for j, (h, hn, p2, q2) in enumerate(targets):
            delta = [q2*sum(x*y for x, y in zip(row, h)) - (2*q2-p2)*n[i]*hn
                     for i, row in enumerate(z)]
            if sign(*delta) >= 0:
                out[j] += multiplicity
    return out


def measure(t, targets):
    pi = ((3, 1), (3, -1))
    primes = [representatives(shell(p)) for p in pi]
    n = (2**(t//2), 0) if t % 2 == 0 else (2*2**(t//2), 2**(t//2))
    base = shell(n)
    base_reps = representatives(base)
    q = counts(Counter(base), n, targets)
    aq = [0]*len(q)
    aq_maps = []
    aa = [0]*len(q)
    squares = []
    for i, p in enumerate(pi):
        pm = mul(p, n)
        pq = convolve(primes[i], base)
        qp = convolve(base_reps, shell(p))
        assert pq == qp == Counter(shell(pm))
        aq_maps.append(pq)
        aq = [x+y for x, y in zip(aq, counts(pq, pm, targets))]
    for i, p in enumerate(pi):
        for j, r in enumerate(pi):
            pr, prn = mul(p, r), mul(mul(p, r), n)
            walk = convolve(primes[i], aq_maps[j])
            full = shell(prn)
            if i == j:
                scaled_base = dilate(p, base)
                primitive = shell(pr) - dilate(p, shell((1, 0)))
                distance_two = convolve(representatives(primitive), base)
                assert distance_two == Counter(full-scaled_base)
                assert walk == distance_two + Counter({w: 8 for w in scaled_base})
                squares.append(counts(distance_two, prn, targets))
            else:
                independent = convolve(representatives(shell((7, 0))), base)
                assert walk == independent == Counter(full)
                mixed = counts(independent, prn, targets)
            aa = [x+y for x, y in zip(aa, counts(walk, prn, targets))]
    for k, row in enumerate(zip(q, aq, aa, *squares, mixed)):
        qt, _, aa_qt, plus, minus, pm = row
        assert aa_qt == 16*qt + plus + minus + 2*pm
        yield row


def main():
    axes = [(0, 0, 1), (1, 2, 2), (2, 3, 6)]
    radii = [Fraction(0), Fraction(1, 8), Fraction(1, 4), Fraction(1, 2)]
    targets = [(h, isqrt(sum(i*i for i in h)), r.numerator**2, r.denominator**2)
               for h in axes for r in radii]
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow(["t", "h1", "h2", "h3", "r_num", "r_den", "Q", "AQ", "AAQ",
                     "S_plus2_Q", "S_minus2_Q", "H7_Q"])
    for t in range(3):
        for (h, _, p2, q2), row in zip(targets, measure(t, targets)):
            writer.writerow((t, *h, isqrt(p2), isqrt(q2), *row))


if __name__ == "__main__":
    main()
