import csv
import sys
from collections import defaultdict
from fractions import Fraction
from math import isqrt
from pathlib import Path

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "research/rate3/numerics"))
from check_midpoints import shells


def mul(u, v):
    a, b = u
    c, d = v
    return a*c + 2*b*d, a*d + b*c


def sub(u, v):
    return u[0] - v[0], u[1] - v[1]


def sign(a, b):
    if not a:
        return (b > 0) - (b < 0)
    if not b or a*b > 0:
        return (a > 0) - (a < 0)
    return (1 if a > 0 else -1) * (1 if a*a > 2*b*b else -1)


def cross(u, v):
    return tuple(sub(mul(u[i-2], v[i-1]), mul(u[i-1], v[i-2]))
                 for i in range(3))


class Span:
    def __init__(self):
        self.rank = 0

    def include(self, v):
        if self.rank == 3 or not any(a or b for a, b in v):
            return
        if self.rank == 0:
            self.line = v
            self.rank = 1
        elif self.rank == 1:
            n = cross(self.line, v)
            if any(a or b for a, b in n):
                self.normal = n
                self.rank = 2
        else:
            products = [mul(u, w) for u, w in zip(self.normal, v)]
            if any(map(sum, zip(*products))):
                self.rank = 3


def shell_quaternions(n):
    # 2w_j=A_j+B_j sqrt(2); sum_j (A_j^2+2B_j^2,2A_jB_j)=4n.
    target_a, target_b = (4*c for c in n)
    coordinates = []
    for b in range(-isqrt(target_a//2), isqrt(target_a//2) + 1):
        bound = isqrt(target_a - 2*b*b)
        coordinates.extend((a, b) for a in range(-bound, bound + 1))
    squares = {v: mul(v, v) for v in coordinates}
    pairs = defaultdict(list)
    for u in coordinates:
        for v in coordinates:
            a = squares[u][0] + squares[v][0]
            if a <= target_a:
                pairs[a, squares[u][1] + squares[v][1]].append((u, v))
    for (a, b), left in pairs.items():
        right = pairs.get((target_a-a, target_b-b), ())
        for u, v in left:
            for s, r in right:
                # (u-v-s+r)/2, (v-r)/sqrt(2), (s-r)/sqrt(2), r in Z[sqrt(2)].
                if (v[0]-r[0]) % 2 or (s[0]-r[0]) % 2:
                    continue
                if (u[0]-v[0]-s[0]+r[0]) % 2 or (u[1]-v[1]-s[1]+r[1]) % 2:
                    continue
                w = (u, v, s, r)
                if next(c for c in w if c != (0, 0)) > (0, 0):
                    yield w


def radii(t, mass):
    j = 1
    while j**5 < 2**(2*t):
        j += 1
    return sorted(set([Fraction(0), Fraction(1, 8*mass), Fraction(1, 2*mass),
                       Fraction(1, mass), Fraction(2, mass), Fraction(1, j),
                       Fraction(1, 4), Fraction(1, 2)]))


def hecke_count(rotations, h, radius):
    norm = sum(v*v for v in h)
    p2 = radius.numerator**2
    q2 = radius.denominator**2
    result = 0
    for k, *entries in rotations:
        # 2(1-x.gx)=2(1-h^T G h/(2^k |h|^2)).
        a = sum(h[i]*h[j]*entries[2*(3*i+j)] for i in range(3) for j in range(3))
        b = sum(h[i]*h[j]*entries[2*(3*i+j)+1] for i in range(3) for j in range(3))
        base = (2**k)*norm
        result += sign((p2-2*q2)*base + 2*q2*a, 2*q2*b) >= 0
    return result


def measure(t, ell, rotations):
    factor = ell * 2**(t//2)
    n = (factor, 0) if t % 2 == 0 else (2*factor, factor)
    mass = n[0]**2 - 2*n[1]**2
    axes = ((0, 0, 1), (1, 1, 1), (1, 2, 3), (1, 2, 5))
    cuts = radii(t, mass)
    p2 = [r.numerator**2 for r in cuts]
    q2 = [r.denominator**2 for r in cuts]
    counts = [[0 for _ in cuts] for _ in axes]
    spans = [[Span() for _ in cuts] for _ in axes]
    axis_norms = [sum(c*c for c in h) for h in axes]
    total = 0
    for scalar, *imag in shell_quaternions(n):
        total += 1
        real_square = mul(scalar, scalar)
        imag_square = (4*n[0]-real_square[0], 4*n[1]-real_square[1])
        for i, (h, h2) in enumerate(zip(axes, axis_norms)):
            projection = tuple(sum(v*u for v, u in zip(h, component))
                               for component in zip(*imag))
            aa, bb = mul(projection, projection)
            a, b = h2*imag_square[0]-aa, h2*imag_square[1]-bb
            for j in range(len(cuts)-1, -1, -1):
                if sign(p2[j]*n[0]*h2 - q2[j]*a, p2[j]*n[1]*h2 - q2[j]*b) < 0:
                    break
                counts[i][j] += 1
                spans[i][j].include(imag)
    assert total == 24*(2**(t+1)-1)*(1 if ell == 1 else ell**2+1)
    for i, h in enumerate(axes):
        for j, r in enumerate(cuts):
            count = counts[i][j]
            rank = spans[i][j].rank
            if 8*r*mass <= 1:
                assert rank <= 1
            if ell == 1 and rotations is not None:
                assert count == hecke_count(rotations, h, r)
            yield (t, ell, n[0], n[1], mass, *h, r.numerator, r.denominator, total, count, rank)


def main():
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow(("t", "ell", "n_a", "n_b", "M", "h1", "h2", "h3", "r_num",
                     "r_den", "total_mod_sign", "near_mod_sign", "imaginary_K_rank"))
    dyadic = shells(4)
    for t in range(7):
        rotations = set.union(*dyadic[t::-2]) if t < len(dyadic) else None
        for ell in (1, 3, 5):
            writer.writerows(measure(t, ell, rotations))


if __name__ == "__main__":
    main()
