import csv
import math
from collections import defaultdict
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "data"
Q = 2**35
ZERO = (0, 0)
ONE = (1, 0)
ROOT2 = (0, 1)


def add(x, y):
    return (x[0]+y[0], x[1]+y[1])


def neg(x):
    return (-x[0], -x[1])


def mul(x, y):
    a, b = x
    c, d = y
    return a*c+2*b*d, a*d+b*c


def scale(x, m):
    return x[0]*m, x[1]*m


def sign(x):
    a, b = x
    if a*b >= 0:
        return int(a > 0 or b > 0)-int(a < 0 or b < 0)
    return (1 if a > 0 else -1)*(1 if a*a > 2*b*b else -1)


def child(v, k):
    w = list(v)
    i, j = (k+1) % 3, (k+2) % 3
    w[k], w[i], w[j] = mul(ROOT2, v[k]), add(v[i], neg(v[j])), add(v[j], v[i])
    return tuple(w)


def square_interval(x, y):
    return (0 if x <= 0 <= y else min(x*x, y*y), max(x*x, y*y))


def root_absolute(x):
    return neg(x) if sign(x) < 0 else x


def phase_floors(x, y):
    u, v = x, y
    for _ in range(3):
        u, v = add(mul(u, u), neg(mul(v, v))), scale(mul(u, v), 2)
    den = add(mul(x, x), mul(y, y))
    den = mul(den, den)
    den = mul(den, den)
    def floor_part(part):
        top = scale(part, Q)
        low, high = -Q, Q+1
        while low+1 < high:
            mid = (low+high)//2
            if sign(add(top, neg(scale(den, mid)))) >= 0:
                low = mid
            else:
                high = mid
        return low
    return floor_part(u), floor_part(v), floor_part(neg(v))


def norm(x):
    return abs(x[0]**2-2*x[1]**2)


def gcd_norm(x, y):
    a, b = x
    c, d = y
    return math.gcd(norm(x), norm(y), a*d-b*c, a*c-2*b*d)


def certify(a, b, z, c, d, w):
    v, r = mul(ROOT2, c), mul(ROOT2, d)
    u, s = add(c, neg(d)), add(c, d)
    dots = []
    for _ in range(4):
        dots.extend((add(mul(a, v), mul(b, r)), add(mul(a, u), mul(b, s))))
        v, r = neg(r), v
        u, s = neg(s), u
    top = dots[0]
    for x in dots[1:]:
        if sign(add(x, neg(top))) > 0:
            top = x
    dot = add(top, mul(ROOT2, mul(z, w)))
    a, b = dot
    return (a % 128 != 0 or b % 64 != 0) and sign((8*a, 7*4096-8*b)) >= 0


def positive_bound(points, certify_negative):
    total = retained = 0
    for a,b,z,f,cp,sp in points:
        for c,d,w,g,cq,sq in points:
            if norm(add(w, neg(z))) <= 3 or gcd_norm(f, g) > 50:
                continue
            dot = add(mul(a,c), mul(b,d))
            cross = add(mul(a,d), neg(mul(b,c)))
            if min(2*norm(dot), 2*norm(cross), norm(add(dot,cross)), norm(add(dot,neg(cross)))) <= 3:
                continue
            retained += 16
            hi = Q**2+2*(cp*cq+sp*sq)+8*Q+4
            if hi >= 0:
                total += 16*hi
            elif certify_negative and certify(a, b, z, c, d, w):
                total += 16*hi
    return retained, -((-total)//Q**2)



def run():
    s = 64
    levels = {j: defaultdict(lambda: [0, 0]) for j in range(15)}
    points = {j: [] for j in levels}

    def record(x, y, z, w):
        for j, table in levels.items():
            if sign(add(scale(z, 24), (-j*s, 0))) < 0:
                continue
            if sign(add(scale(z, 24), (-(j+1)*s, 0))) >= 0:
                continue
            g, vpos, vneg = phase_floors(x, y)
            comp = add((4096, 0), neg(mul(z, z)))
            points[j].append((x, y, z, comp, g, vpos))
            if w == 8:
                points[j].append((x, neg(y), z, comp, g, vneg))
            table[z][0] += w*g
            table[z][1] += w

    def deposit(v, h):
        f = mul(ROOT2 if h % 2 else ONE, (2**((12-h)//2), 0))
        a = [root_absolute(mul(q, f)) for q in v]
        for k, z in enumerate(a):
            record(a[(k+1) % 3], a[(k+2) % 3], z, 8)

    record((64, 0), ZERO, ZERO, 4)
    record((0, 32), (0, 32), ZERO, 4)
    record((0, 32), (32, 0), (32, 0), 8)
    def visit(v, axis, h):
        deposit(v, h)
        if h < 12:
            for k in ((axis+1) % 3, (axis+2) % 3):
                visit(child(v, k), k, h+1)
    visit(child((ONE, ONE, ROOT2), 0), 0, 3)
    with (DATA / "g5_sign.csv").open("w") as out:
        wr = csv.writer(out, lineterminator="\n")
        wr.writerow("tag t j Q fibres B Msum sumsq_lo sumsq_hi off_lo off_hi retained_pairs kernel_upper".split())
        for j, table in levels.items():
            M = sum(m for m, _ in table.values())
            B = sum(w for _, w in table.values())
            sq = [square_interval(m, m+w) for m, w in table.values()]
            lo, hi = square_interval(M, M+B)
            lower, upper = sum(x for x, _ in sq), sum(y for _, y in sq)
            numerator, denominator = 2*(lo-upper), Q**2
            left = numerator//denominator
            right = -((-2*(hi-lower))//denominator)
            wr.writerow(["[PROVED]", 12, j, Q, len(table), B, M, lower, upper, left, right, *positive_bound(points[j], j == 11)])


if __name__ == "__main__":
    run()
