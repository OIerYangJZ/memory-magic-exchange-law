from collections import Counter, defaultdict
from functools import cache
from itertools import product
from math import isqrt

from tables import numerical_table


ZERO = (0, 0)
ONE = (1, 0)
PI = (0, 1)
EPS = (1, 1)
IDENTITY = ((2, 0), ZERO, ZERO, ZERO)


def add(x, y):
    return x[0] + y[0], x[1] + y[1]


def neg(x):
    return -x[0], -x[1]


def sub(x, y):
    return x[0] - y[0], x[1] - y[1]


def mul(x, y):
    a, b = x
    c, d = y
    return a*c + 2*b*d, a*d + b*c


def div_exact(x, y):
    c, d = y
    denominator = c*c - 2*d*d
    a, b = mul(x, (c, -d))
    first, rem_a = divmod(a, denominator)
    second, rem_b = divmod(b, denominator)
    if rem_a or rem_b:
        raise ArithmeticError((x, y))
    return first, second


def scale(x, integer):
    return integer*x[0], integer*x[1]


def conjugate(z):
    return (z[0], *(neg(x) for x in z[1:]))


def hamilton(z, w):
    a, b, c, d = z
    e, f, g, h = w
    return (sub(sub(sub(mul(a, e), mul(b, f)), mul(c, g)), mul(d, h)),
            sub(add(add(mul(a, f), mul(b, e)), mul(c, h)), mul(d, g)),
            add(add(sub(mul(a, g), mul(b, h)), mul(c, e)), mul(d, f)),
            add(sub(add(mul(a, h), mul(b, g)), mul(c, f)), mul(d, e)))


def times(z, w):
    # z = 2u, w = 2v; the returned coordinates are 2uv.
    return tuple(div_exact(x, (2, 0)) for x in hamilton(z, w))


def in_order(z):
    a, b, c, d = z
    return ((b[0]-d[0]) % 2 == 0 and (c[0]-d[0]) % 2 == 0
            and all(x % 2 == 0 for x in add(sub(sub(a, b), c), d)))


def divisible(z, divisor):
    try:
        return in_order(tuple(div_exact(x, divisor) for x in z))
    except ArithmeticError:
        return False


def level(t):
    return scale((2, 1) if t % 2 else ONE, 2**(t//2))


def bounded_coords(constant):
    return [(a, b) for a in range(-isqrt(constant), isqrt(constant)+1)
            for b in range(-isqrt(constant//2), isqrt(constant//2)+1)
            if a*a+2*b*b <= constant]


def vectors_of_norm(norm, dimension):
    coords = bounded_coords(norm[0])
    values = {x: mul(x, x) for x in coords}
    pairs = defaultdict(list)
    for x, y in product(coords, repeat=2):
        key = add(values[x], values[y])
        if key[0] <= norm[0]:
            pairs[key].append((x, y))
    if dimension == 3:
        for x in coords:
            for y, z in pairs.get(sub(norm, values[x]), ()):
                yield x, y, z
    elif dimension == 4:
        for total, first in pairs.items():
            for x, y in product(first, pairs.get(sub(norm, total), ())):
                yield (*x, *y)
    else:
        raise ValueError(dimension)


@cache
def shell(norm):
    return frozenset(z for z in vectors_of_norm(scale(norm, 4), 4) if in_order(z))


@cache
def representatives(norm):
    remainder = set(shell(norm))
    units = shell(ONE)
    result = []
    while remainder:
        z = next(iter(remainder))
        orbit = {times(z, unit) for unit in units}
        assert len(orbit) == 48 and orbit <= remainder
        remainder.difference_update(orbit)
        result.append(z)
    return result


def matrix_add(a, b):
    return tuple(x ^ y for x, y in zip(a, b))


def matrix_mul(a, b):
    return tuple((a[2*i]*b[j]) ^ (a[2*i+1]*b[2+j]) for i in range(2) for j in range(2))


def adj(a):
    return a[3], a[1], a[2], a[0]


def matrix_rank(a):
    return 2 if (a[0]*a[3]) ^ (a[1]*a[2]) else int(any(a))


def order_coordinates(z):
    a, b, c, d = z
    return (div_exact(add(sub(sub(a, b), c), d), (2, 0)),
            div_exact(sub(b, d), PI), div_exact(sub(c, d), PI), d)


def residue(z):
    ans = (0, 0, 0, 0)
    for coefficient, image in zip(order_coordinates(z), images):
        if coefficient[0] % 2:
            ans = matrix_add(ans, image)
    return ans


def check_quotient():
    lifts = []
    for mask in product(range(2), repeat=4):
        lifts.append(tuple(tuple(sum(k*base[i][j] for k, base in zip(mask, basis))
                                 for j in range(2)) for i in range(4)))
    assert len({residue(w) for w in lifts}) == 16
    for z, w in product(lifts, repeat=2):
        assert residue(times(z, w)) == matrix_mul(residue(z), residue(w))
    v = tuple(add(x, y) for x, y in zip(IDENTITY, basis[1]))
    splitters = [v, times(basis[3], v), times(basis[3], times(basis[3], v))]
    assert all(u in shell(level(1)) for u in splitters)
    frequencies = Counter()
    for z in lifts:
        a = residue(z)
        assert residue(conjugate(z)) == adj(a)
        k = sum(not any(matrix_mul(adj(residue(u)), a)) for u in splitters)
        frequencies[matrix_rank(a), k] += 1
    assert frequencies == {(0, 3): 1, (1, 1): 9, (2, 0): 6}
    for (rank, choices), count in sorted(frequencies.items()):
        emit("F2", {"rank": rank}, admissible_divisors=choices, matrices=count,
             algebra_products=len(lifts)**2)


def factorisations():
    for t, h, m in ((2, 0, ONE), (2, 2, ONE), (3, 2, ONE), (4, 2, ONE),
                    (5, 4, ONE), (3, 2, (3, 1)), (4, 2, (3, 0)), (2, 2, (9, 0))):
        target = shell(mul(level(t), m))
        rhs = shell(mul(level(t-h), m))
        histogram = Counter(times(u, v) for u in representatives(level(h)) for v in rhs)
        assert histogram.keys() == target
        emit("cut", {"t": t, "h": h, "m0": m[0], "m1": m[1]}, target=len(target),
             distinct_products=len(histogram), min_unit_orbits=min(histogram.values()),
             max_unit_orbits=max(histogram.values()))
    for t in range(2):
        for m, primes in (((3, 1), [(3, 1)]), ((3, 0), [(3, 0)]),
                          ((9, 0), [(3, 0)]), ((9, 3), [(3, 0), (3, 1)])):
            left = [v for v in shell(m) if not any(divisible(v, p) for p in primes)]
            target = {v for v in shell(mul(level(t), m)) if not any(divisible(v, p) for p in primes)}
            histogram = Counter(times(u, v) for u in representatives(level(t)) for v in left)
            assert histogram.keys() == target and set(histogram.values()) == {1}
            emit("mixed", {"t": t, "m0": m[0], "m1": m[1]}, primitive_odd_shell=len(left),
                 primitive_mixed_shell=len(target), distinct_products=len(histogram),
                 min_factorizations=48*min(histogram.values()), max_factorizations=48*max(histogram.values()))


def odd_square():
    for p in ((3, 0), (3, 1)):
        products = Counter(times(u, v) for u in representatives(p) for v in shell(p))
        target = shell(mul(p, p))
        q = abs(p[0]**2-2*p[1]**2)
        for z in target:
            assert products[z] == (q+1 if divisible(z, p) else 1)
        assert products.keys() == target
        emit("odd_square", {"p0": p[0], "p1": p[1]}, prime_norm=q, square_shell=len(target),
             distinct_products=len(products), min_orbits=min(products.values()), max_orbits=max(products.values()),
             backtrack_endpoints=sum(v == q+1 for v in products.values()))


basis = (IDENTITY, (PI, PI, ZERO, ZERO), (PI, ZERO, PI, ZERO), (ONE, ONE, ONE, ONE))
matrix_a, matrix_b = (1, 1, 0, 1), (1, 0, 1, 1)
images = ((1, 0, 0, 1), matrix_a, matrix_b, matrix_mul(matrix_a, matrix_b))


if __name__ == "__main__":
    emit = numerical_table()
    check_quotient()
    factorisations()
    odd_square()
