import csv
import json
import math
import random
from itertools import combinations, permutations, product
from pathlib import Path


ZERO = (0, 0)
ONE = (1, 0)
MONOMIALS = ["x^2", "y^2", "z^2", "xy", "xz", "yz", "x", "y", "z", "1"]
HEIGHTS = (1, 2, 3, 4, 6, 8, 10, 12, 16)
SEED = 280314


def add(u, v):
    return u[0] + v[0], u[1] + v[1]


def sub(u, v):
    return u[0] - v[0], u[1] - v[1]


def mul(u, v):
    a, b = u
    c, d = v
    return a * c + 2 * b * d, a * d + b * c


def exact_quotient(u, v):
    c, d = v
    norm = c * c - 2 * d * d
    p, q = mul(u, (c, -d))
    if p % norm == 0 and q % norm == 0:
        return p // norm, q // norm
    return None


def height(u):
    a, b = u
    k = math.isqrt(2 * b * b)
    return abs(a) + k + (k * k < 2 * b * b)


def elements(bound):
    return [(a, b) for a, b in product(range(-bound, bound + 1), repeat=2)
            if height((a, b)) <= bound]


def weighted_squares(weights, values):
    total = ZERO
    for weight, value in zip(weights, values, strict=True):
        total = add(total, mul(weight, mul(value, value)))
    return total


def expand(weights, rows, level):
    # rows[i] = coefficients of M_i z + c_i, in x,y,z,1 order.
    ij = [(0, 0), (1, 1), (2, 2), (0, 1), (0, 2), (1, 2),
          (0, 3), (1, 3), (2, 3), (3, 3)]
    poly = []
    for i, j in ij:
        value = ZERO
        for weight, row in zip(weights, rows, strict=True):
            value = add(value, mul(weight, mul(row[i], row[j])))
        poly.append(value if i == j else add(value, value))
    poly[-1] = sub(poly[-1], level)
    return poly


def random_pair(rng, planted):
    a = [(rng.randint(2, 6), rng.randint(-1, 1)) for _ in range(3)]
    rows = [[ONE if j == i else ZERO for j in range(3)] for i in range(3)]
    for _ in range(3):
        i, j = rng.sample(range(3), 2)
        sign = (rng.choice((-1, 1)), 0)
        rows[i] = [add(x, mul(sign, y)) for x, y in zip(rows[i], rows[j], strict=True)]
    for row in rows:
        row.append((rng.randint(-2, 2), rng.randint(-1, 1)))
    anchor = [(rng.choice((-2, -1, 1, 2)), rng.randint(-1, 1)) for _ in range(3)]
    f = weighted_squares(a, anchor) if planted else (rng.randint(10, 80), rng.randint(-3, 3))
    while True:
        b = [(rng.randint(-4, 4), rng.randint(-2, 2)) for _ in range(3)]
        g = weighted_squares(b, anchor) if planted else (rng.randint(-40, 40), rng.randint(-4, 4))
        pencil = list(zip(a, b, strict=True)) + [(f, g)]
        if all(mul(x, w) != mul(y, z) for (x, y), (z, w) in combinations(pencil, 2)):
            break
    return expand(a, rows, f), expand(b, rows, g)


def parts(poly, x, y, xx, xy, yy):
    a, b, c, d, e, f, g, h, i, j = poly
    linear = add(i, add(mul(e, x), mul(f, y)))
    constant = add(j, add(mul(g, x), mul(h, y)))
    constant = add(constant, add(mul(a, xx), add(mul(b, yy), mul(d, xy))))
    return c, linear, constant


def evaluate(poly, xyz):
    x, y, z = xyz
    monomials = [mul(x, x), mul(y, y), mul(z, z), mul(x, y), mul(x, z),
                 mul(y, z), x, y, z, ONE]
    value = ZERO
    for coeff, monomial in zip(poly, monomials, strict=True):
        value = add(value, mul(coeff, monomial))
    return value


def pencil_mod17(first, second):
    # det(2G - l*2Q) modulo (17,sqrt(2)-6), in ascending powers of l.
    def matrix(poly):
        a, b, c, d, e, f, g, h, i, j = [(p + 6 * q) % 17 for p, q in poly]
        return [(2 * a, d, e, g), (d, 2 * b, f, h),
                (e, f, 2 * c, i), (g, h, i, 2 * j)]

    first_matrix, second_matrix = matrix(first), matrix(second)
    result = [0] * 5
    for perm in permutations(range(4)):
        inversions = sum(perm[i] > perm[j] for i, j in combinations(range(4), 2))
        term = [(-1) ** inversions]
        for i, j in enumerate(perm):
            constant = second_matrix[i][j]
            linear = -first_matrix[i][j]
            updated = [0] * (len(term) + 1)
            for k, coefficient in enumerate(term):
                updated[k] += coefficient * constant
                updated[k + 1] += coefficient * linear
            term = updated
        result = [(x + y) % 17 for x, y in zip(result, term, strict=True)]
    return result


def squarefree_quartic(poly):
    if poly[4] == 0:
        return False
    a = list(poly)
    b = [(k * a[k]) % 17 for k in range(1, 5)]
    while b:
        while len(a) >= len(b):
            shift = len(a) - len(b)
            scale = a[-1] * pow(b[-1], -1, 17)
            for i, coefficient in enumerate(b):
                a[i + shift] = (a[i + shift] - scale * coefficient) % 17
            while a and a[-1] == 0:
                a.pop()
        a, b = b, a
    return len(a) == 1


def dense_pair(rng, through_anchor):
    anchor = ((1, 1), (2, 0), (1, -1))
    while True:
        first = [(rng.randint(12, 18), rng.randint(-1, 1)) for _ in range(3)]
        first += [(rng.randint(-2, 2), rng.randint(-1, 1)) for _ in range(6)]
        first.append(ZERO)
        first[-1] = sub(ZERO, evaluate(first, anchor))
        second = [(rng.randint(-3, 3), rng.randint(-2, 2)) for _ in range(10)]
        if through_anchor:
            second[-1] = ZERO
            second[-1] = sub(ZERO, evaluate(second, anchor))
        if squarefree_quartic(pencil_mod17(first, second)):
            return first, second


def solve(first, second, bound):
    vals = elements(bound)
    squares = {u: mul(u, u) for u in vals}
    a, d = first[2], second[2]
    reduced = [sub(mul(d, p), mul(a, q)) for p, q in zip(first, second, strict=True)]
    assert a != ZERO and reduced[2] == ZERO
    found = set()
    for x in vals:
        for y in vals:
            xy = mul(x, y)
            _, b, c = parts(reduced, x, y, squares[x], xy, squares[y])
            if b == ZERO:
                if c != ZERO:
                    continue
                candidates = vals
            else:
                z = exact_quotient(sub(ZERO, c), b)
                if z not in squares:
                    continue
                candidates = (z,)
            _, linear, constant = parts(first, x, y, squares[x], xy, squares[y])
            for z in candidates:
                if add(constant, add(mul(linear, z), mul(a, squares[z]))) == ZERO:
                    assert evaluate(second, (x, y, z)) == ZERO
                    found.add((x, y, z))
    return found


def main():
    rng = random.Random(SEED)
    cases = []
    for index in range(6):
        family = "planted" if index < 4 else "unconditioned"
        first, second = random_pair(rng, index < 4)
        cases.append((f"Q{index + 1}", family, first, second))
    sphere = [ONE, ONE, ONE, ZERO, ZERO, ZERO, ZERO, ZERO, ZERO, (-25, 0)]
    planes = [(-1, 0), ZERO, ONE, ZERO, ZERO, ZERO, ZERO, ZERO, ZERO, ZERO]
    cases.append(("Q7", "z=+x,z=-x", sphere, planes))
    for name, anchored in [("Q8", False), ("Q9", True)]:
        first, second = dense_pair(rng, anchored)
        family = "dense-fixed-point" if anchored else "dense-free-second"
        cases.append((name, family, first, second))
    destination = Path(__file__).resolve().parents[1] / "data"
    records = []
    with (destination / "curve_counts.csv").open("w", newline="") as output:
        writer = csv.writer(output, lineterminator="\n")
        writer.writerow(["tag", "id", "H", "count", "off_planes", "sqrt_H",
                         "count_over_sqrt_H", "off_planes_over_sqrt_H"])
        for name, family, first, second in cases:
            record = dict(tag="[NUMERICAL]", id=name, family=family, Q=first, G=second)
            if name in ("Q8", "Q9"):
                record["pencil_mod17"] = pencil_mod17(first, second)
            records.append(record)
            found = solve(first, second, max(HEIGHTS))
            brute = {pt for pt in product(elements(3), repeat=3)
                     if evaluate(first, pt) == ZERO and evaluate(second, pt) == ZERO}
            assert brute == {pt for pt in found if max(map(height, pt)) <= 3}
            for H in HEIGHTS:
                in_box = [pt for pt in found if max(map(height, pt)) <= H]
                off = sum(family != "z=+x,z=-x" or z not in (x, sub(ZERO, x))
                          for x, y, z in in_box)
                root = math.sqrt(H)
                writer.writerow(["[NUMERICAL]", name, H, len(in_box), off, f"{root:.9f}",
                                 f"{len(in_box) / root:.9f}", f"{off / root:.9f}"])
    with (destination / "curve_pairs.json").open("w") as output:
        json.dump(dict(seed=SEED, basis=["1", "sqrt(2)"], monomials=MONOMIALS,
                       pairs=records), output, separators=(",", ":"))
        output.write("\n")


if __name__ == "__main__":
    main()
