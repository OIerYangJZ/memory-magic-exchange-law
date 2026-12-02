from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import comb, isqrt, log
import json


class Field:
    def __init__(self, p, degree):
        self.p = p
        self.q = q = p**degree
        if degree == 2:
            assert pow(2, (p - 1) // 2, p) == p - 1
        self.add = [[(a % p + b % p) % p + p * ((a // p + b // p) % p)
                     for b in range(q)] for a in range(q)]
        self.neg = [(-a % p) + p * (-(a // p) % p) for a in range(q)]
        self.mul = [[(a % p * (b % p) + 2 * (a // p) * (b // p)) % p
                     + p * ((a % p * (b // p) + a // p * (b % p)) % p)
                     for b in range(q)] for a in range(q)]
        self.sq = [self.mul[a][a] for a in range(q)]

    def sub(self, a, b):
        return self.add[a][self.neg[b]]


def finite_counts(p, degree):
    k = Field(p, degree)
    q = k.q
    add, mul, sub = k.add, k.mul, k.sub
    squares = Counter(k.sq)
    c10, c15 = 10 % p, 15 % p
    left, right, three, sum_pair = Counter(), Counter(), Counter(), Counter()
    for x, nx in squares.items():
        three[x, mul[2][x]] += nx
        for y, ny in squares.items():
            n = nx * ny
            left[add[x][y], y] += n
            right[add[x][y], add[mul[2][x]][mul[3][y]]] += n
            sum_pair[add[x][y]] += n

    def intersection(t1, t2, right_counts):
        return sum(n * left[sub(t1, a), sub(t2, b)]
                   for (a, b), n in right_counts.items())

    quartic = intersection(c10, c15, right)
    infinity = (intersection(0, 0, right) - 1) // (q - 1)
    quartic_curve = intersection(sub(c10, 1), sub(c15, 3), three)
    curve_inf = (intersection(0, 0, three) - 1) // (q - 1)
    fibres = Counter()
    for y, ny in squares.items():
        for w, nw in squares.items():
            z = mul[pow(2, -1, p)][sub(sub(c15, y), mul[3][w])]
            x = sub(sub(sub(c10, y), z), w)
            fibres[squares[x] * squares[z]] += ny * nw
    assert max(fibres) <= 4 and sum(j * n for j, n in fibres.items()) == quartic
    char_sum = 0
    for lam in (0, 1, 2, 3, 3 * pow(2, -1, p) % p):
        coeff = [(10 * lam - 15) % p, *[(i - lam) % p for i in range(4)]]
        assert coeff.count(0) == 1
        det = 1
        for value in coeff:
            if value:
                det = mul[det][value]
        char_sum += 1 if det in squares else -1
    proj = quartic + infinity
    assert proj == q*q + q + 1 + q * char_sum
    sextic = sextic_curve = 0
    conic_slices = []
    for y in range(q):
        y2 = k.sq[y]
        remain = sub(sub(c10, y2), k.sq[mul[y][y2]])
        sextic += sum_pair[remain]
        sextic_curve += squares[sub(remain, 1)]
        conic_slices.append(sum_pair[sub(sub(c10, y2), k.sq[y2])])
    basepoints = squares[sub(0, 1)]
    sextic_inf = (sum(n * sum_pair[k.neg[x]] for x, n in squares.items()) - 1) // (q - 1)
    assert sextic_inf == q + 1
    return [p, degree, q, quartic, proj, char_sum, quartic_curve,
            quartic_curve + curve_inf, sextic, sextic + sextic_inf,
            sextic_curve, basepoints, [fibres[j] for j in (0, 1, 2, 4)],
            sum(conic_slices), max(conic_slices)]


def elements(bound):
    return [(a, b) for a in range(-bound, bound + 1) for b in range(-bound, bound + 1)
            if 2 * b*b <= (bound - abs(a))**2]


def times(x, y):
    a, b = x
    c, d = y
    return a*c + 2*b*d, a*d + b*c


def integral_counts(bounds):
    choices = [elements(limit) for limit in bounds]
    sq = {x: times(x, x) for x in choices[0]}
    cubes = {x: times(x, sq[x]) for x in choices[0]}
    shell = quartic = quartic_curve = sextic = sextic_curve = 0
    conic_slices = Counter()
    for row in product(*choices):
        a, b = zip(*(sq[x] for x in row))
        if sum(a) != 10 or sum(b) != 0:
            continue
        shell += 1
        if sum(i * x for i, x in enumerate(a)) == 15 and sum(i * x for i, x in enumerate(b)) == 0:
            quartic += 1
            quartic_curve += row[3] == (1, 0)
        if row[0] == cubes[row[1]]:
            sextic += 1
            sextic_curve += row[3] == (1, 0)
        if row[0] == sq[row[3]]:
            conic_slices[row[3]] += 1
    return [bounds, shell, quartic, quartic_curve, sextic, sextic_curve,
            sum(conic_slices.values()), max(conic_slices.values(), default=0)]


def prime(p):
    return p >= 2 and all(p % d for d in range(2, isqrt(p) + 1))


def mersum(limit):
    ideals = []
    for p in range(2, limit + 1):
        if not prime(p):
            continue
        if p == 2:
            ideals.append(2)
        elif p % 8 in (1, 7):
            ideals.extend((p, p))
        elif p*p <= limit:
            ideals.append(p*p)
    value = sum(log(q) / q for q in ideals)
    return [limit, len(ideals), round(value, 8), round(value - log(limit), 8)]


def stepanov(m):
    def h(n):
        return comb(n + 2, 2) - comb(n - m + 2, 2)
    rho = F(1, 8)
    a = 8*m + 1
    length = int((1 - rho) * m * a)
    assert h(a) > length and F(m*a, length) <= 1 / (1 - 2*rho)
    b = m
    while h(a) * h(b) <= length * h(a + b + m*length):
        b += 1
    p = max(m*b, length, m) + 1
    while p % 8 not in (1, 7) or not prime(p):
        p += 1
    counts = Counter(pow(x, m, p) for x in range(p))
    n = sum(k * counts[(1 - r) % p] for r, k in counts.items())
    budget = F(m * (p*a + b), length)
    assert n <= budget
    return [m, a, b, length, p, h(a)*h(b), length*h(a + b + m*length), n, str(budget)]


if __name__ == "__main__":
    fields = [(7, 1), (17, 1), (23, 1), (31, 1), (41, 1), (47, 1), (73, 1),
              (11, 2), (13, 2)]
    bounds = [(4, 4, 4, 4), (4, 3, 3, 2), (3, 3, 2, 2), (3, 2, 2, 2), (2, 2, 2, 2)]
    result = {
        "p,f,q,S4_aff,S4_proj,pencil_sign_sum,C4_aff,C4_proj,S6_aff,S6_proj,C6_aff,infty_basepoints,fibres_0_1_2_4,S4b_aff,S4b_max_slice":
            [finite_counts(p, d) for p, d in fields],
        "H,sphere_10,S4,C4,S6,C6,S4b,S4b_max_slice": [integral_counts(h) for h in bounds],
        "X,prime_ideals,sum_logq_over_q,difference_logX":
            [mersum(x) for x in [32, 128, 512, 2048, 8192]],
        "m,A,B,L,p,unknowns,equations_bound,Fermat_affine_points,order_bound":
            [stepanov(m) for m in [2, 4, 6]]
    }
    print(json.dumps({"[NUMERICAL]": result}, indent=2))
