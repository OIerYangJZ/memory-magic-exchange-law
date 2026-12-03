from dataclasses import dataclass
from fractions import Fraction as F
from functools import cmp_to_key
from itertools import product
from math import ceil, isqrt, prod
import json


def field_sign(a, b):
    if b == 0:
        return (a > 0) - (a < 0)
    if b < 0:
        return -field_sign(-a, -b)
    if a >= 0:
        return 1
    return (2 * b * b > a * a) - (2 * b * b < a * a)


@dataclass(frozen=True)
class K:
    a: F = F(0)
    b: F = F(0)

    def __add__(self, other):
        return K(self.a + other.a, self.b + other.b)

    def __sub__(self, other):
        return K(self.a - other.a, self.b - other.b)

    def __mul__(self, other):
        return K(self.a * other.a + 2 * self.b * other.b, self.a * other.b + self.b * other.a)

    def __truediv__(self, other):
        norm = other.a**2 - 2 * other.b**2
        return self * K(F(other.a, norm), F(-other.b, norm))

    def sign(self):
        return field_sign(self.a, self.b)


def inner(x, y):
    return sum((a * b for a, b in zip(x, y)), K())


def vector(values):
    return [v if isinstance(v, K) else K(F(v)) for v in values]


def scale(c, x):
    return [c * v for v in x]


def combine(a, x, b, y):
    return [a * u + b * v for u, v in zip(x, y)]


def project(x, m):
    return combine(K(1), x, (K() - inner(m, x)) / inner(m, m), m)


def trace_gram(basis):
    generators = basis + [scale(K(0, 1), v) for v in basis]
    return [[F(2 * inner(x, y).a) for y in generators] for x in generators]


def determinant(mat):
    a = [list(map(F, row)) for row in mat]
    d = F(1)
    for i in range(len(a)):
        j = next((j for j in range(i, len(a)) if a[j][i]), None)
        if j is None:
            return F(0)
        if i != j:
            a[i], a[j] = a[j], a[i]
            d = -d
        pivot = a[i][i]
        d *= pivot
        for j in range(i + 1, len(a)):
            t = a[j][i] / pivot
            for k in range(i + 1, len(a)):
                a[j][k] -= t * a[i][k]
    return d


def minor(a, j):
    return [[item for k, item in enumerate(row) if k != j] for i, row in enumerate(a) if i != j]


def independent(vectors):
    gram = [[sum(u * v for u, v in zip(x, y)) for y in vectors] for x in vectors]
    return bool(determinant(gram))


def minima_gram(G):
    cutoff = max(G[j][j] for j in range(len(G)))
    det = determinant(G)
    bounds = []
    for j in range(len(G)):
        square = cutoff * determinant(minor(G, j)) / det
        bounds.append(isqrt(square.numerator // square.denominator))
    candidates = []
    for v in product(*(range(-b, b + 1) for b in bounds)):
        if next((x for x in v if x), 0) <= 0:
            continue
        norm = sum(G[i][j] * x * y for i, x in enumerate(v) for j, y in enumerate(v))
        if norm <= cutoff:
            candidates.append((norm, v))
    basis, minima = [], []
    for length, row in sorted(candidates):
        if independent(basis + [row]):
            basis.append(row)
            minima.append(length)
        if len(basis) == len(G):
            break
    assert len(basis) == len(G)
    return minima


def exact_sqrt(q):
    result = F(isqrt(q.numerator), isqrt(q.denominator))
    assert result**2 == q
    return result


def height(v):
    length = inner(v, v)
    return exact_sqrt(F(length.a**2 - 2 * length.b**2))


def projected_lattices():
    s = K(0, F(1, 2))
    o = [vector([1, 0, 0, 0]), vector([s, s, 0, 0]), vector([s, 0, s, 0]),
         vector([F(1, 2)] * 4)]
    order_cov = exact_sqrt(determinant(trace_gram(o)))
    assert order_cov == 4
    n = vector([0, K(0, 1), K(0, -1), 0])
    normals = [vector([0, 0, 0, 1]), vector([1, 1, 0, 0]), vector([1, 1, 1, 1])]
    cases = [
        (normals[0], n, 1, [vector([s, 0, 0, 0]), project(o[3], normals[0])]),
        (normals[1], vector([0, 0, K(0, 1), K(0, -1)]), 2,
         [project(o[0], normals[1]), project(o[3], normals[1])]),
        (normals[2], n, 4, [project(o[0], normals[2]),
         project(combine(K(1), o[1], K(1), o[2]), normals[2])]),
    ]
    rows = []
    for m, n, index, generators in cases:
        assert inner(m, n) == K()
        assert all(inner(v, n) == inner(v, m) == K() for v in generators)
        pairings = [inner(v, n) for v in o]
        assert all(F(x.a).denominator == F(x.b).denominator == 1 for x in pairings)
        assert any(abs(x.a**2 - 2 * x.b**2) == 1 for x in pairings)
        x, y = generators
        a, b, c = inner(x, x), inner(x, y), inner(y, y)
        d = a * c - b * b
        dual = [combine(c / d, x, (K() - b) / d, y), combine((K() - b) / d, x, a / d, y)]
        assert [[inner(u, v) for u in dual] for v in generators] == [[K(1), K()], [K(), K(1)]]
        G, Gdual = trace_gram(generators), trace_gram(dual)
        cov, dual_cov = exact_sqrt(determinant(G)), exact_sqrt(determinant(Gdual))
        assert cov == order_cov * index * height(n) / (8 * height(m))
        assert dual_cov * cov == 64
        rows.append([[v.a for v in m], [v.b for v in n], index, height(m), height(n),
                     G, cov, dual_cov, minima_gram(G), minima_gram(Gdual)])
    unprojected = [o[0], combine(K(1), o[1], K(1), o[2])]
    return {"order_covolume": order_cov, "unprojected_covolume_m_0001":
            exact_sqrt(determinant(trace_gram(unprojected))),
            "columns": ["m", "n_over_sqrt2", "ideal_index", "h_m", "h_n", "trace_Gram",
                        "covol_M", "covol_dual", "mu_squared", "dual_mu_squared"], "rows": rows}


def two_dimensional_block(w, R):
    W, D = w.numerator, w.denominator
    def numerator(a, b):
        return ((W * W + (D * R)**2) * (a * a + 2 * b * b),
                2 * a * b * (W * W - (D * R)**2))
    def compare(t, u):
        return field_sign(t[0] - u[0], t[1] - u[1])
    units = [(1, 0)]
    for _ in range(15):
        a, b = units[-1]
        units.append((a + 2 * b, a + b))
    a, b = min(units, key=cmp_to_key(lambda t, u: compare(numerator(*t), numerator(*u))))
    cutoff = 1
    while any(compare(numerator(*v), (D * D * cutoff, 0)) > 0 for v in ((a, b), (2 * b, a))):
        cutoff *= 2
    # |a|, |b| <= sqrt(cutoff) (1/w + 1/R)/2.
    bound = ceil((isqrt(cutoff) + 1) * (1 / w + F(1, R)) / 2)
    candidates = []
    for a in range(-bound, bound + 1):
        for b in range(0, bound + 1):
            if b == 0 and a <= 0:
                continue
            t = numerator(a, b)
            if compare(t, (D * D * cutoff, 0)) <= 0:
                candidates.append((t, (a, b)))
    candidates.sort(key=cmp_to_key(lambda t, u: compare(t[0], u[0])))
    first = candidates[0]
    a, b = first[1]
    second = next(x for x in candidates if a * x[1][1] != b * x[1][0])
    return [(K(F(t[0], D * D), F(t[1], D * D)), v) for t, v in (first, second)]


def anisotropic_lattices():
    R, e, lam = 16, F(1, 128), F(1, 64)
    rows = []
    for diag in ([R * lam**2, R * lam, R * e, R * e],
                 [F(4, 5) * R * lam**2, R * lam, R * e]):
        values = []
        for j, w in enumerate(diag):
            values.extend((length, [j, *v]) for length, v in two_dimensional_block(w, R))
        values.sort(key=cmp_to_key(lambda t, u: (t[0] - u[0]).sign()))
        cov_squared = 8**len(diag) * prod(R * w for w in diag)**2
        rows.append([diag, R, cov_squared, [[t.a, t.b] for t, _ in values], [v for _, v in values]])
    return {"columns": ["plus_diagonal", "minus_scale", "covol_squared",
                        "mu_squared_a_plus_bsqrt2", "block_a_b"], "rows": rows}


def normal_sectors():
    # Pi = span((1,0,0,0),(0,1,2,3)); |P_Pi v|^2 = v_0^2 + (v_1+2v_2+3v_3)^2/14.
    choices = [(a, b, a * a + 2 * b * b) for a in range(-3, 4) for b in range(-2, 3)
               if a * a + 2 * b * b <= 11]
    radii = [F(1, 8), F(1, 4), F(1, 3), F(1, 2), F(2, 3), F(3, 4), F(1), F(3, 2), F(2)]
    regions = [(Y, w) for Y in (F(2), F(5, 2), F(3)) for w in radii]
    points = {k: [] for k in regions}
    for v in product(choices, repeat=4):
        t = sum(x[2] for x in v)
        if t == 0 or t > 11:
            continue
        a, b = [x[0] for x in v], [x[1] for x in v]
        if (a[0] + a[1]) % 2 or (a[0] + a[2]) % 2 or sum(a) % 2 or sum(b) % 2:
            continue
        cross = 2 * sum(x * y for x, y in zip(a, b))
        if field_sign(t - 9, -cross) > 0:
            continue
        A, B = sum(j * a[j] for j in range(1, 4)), sum(j * b[j] for j in range(1, 4))
        par = (14 * v[0][2] + A * A + 2 * B * B, 28 * a[0] * b[0] + 2 * A * B)
        per = (14 * t - par[0], 14 * cross - par[1])
        for Y, w in regions:
            if field_sign(t - Y * Y, -cross) > 0 or field_sign(par[0] - 14 * Y * Y, par[1]) > 0:
                continue
            if field_sign(per[0] - 14 * w * w, per[1]) <= 0:
                points[Y, w].append([K(x, y) for x, y in zip(a, b)])
    rows = []
    for (Y, w), vectors in points.items():
        pivots, directions = {}, set()
        for vector in vectors:
            first = next(x for x in vector if x != K())
            directions.add(tuple(x / first for x in vector))
            row = vector
            for j in sorted(pivots):
                row = [v - row[j] * t for v, t in zip(row, pivots[j])]
            j = next((j for j, x in enumerate(row) if x != K()), None)
            if j is not None:
                pivots[j] = [x / row[j] for x in row]
        rows.append([Y, w, len(vectors), len(directions), len(pivots)])
    assert {x[-1] for x in rows} >= {1, 2, 3, 4}
    return {"columns": ["Y", "transverse", "nonzero_points", "K_directions", "K_rank"], "rows": rows}


def encode(x):
    if isinstance(x, F):
        return x.numerator if x.denominator == 1 else str(x)
    if isinstance(x, (list, tuple)):
        return [encode(v) for v in x]
    if isinstance(x, dict):
        return {k: encode(v) for k, v in x.items()}
    return x


if __name__ == "__main__":
    data = {"[NUMERICAL]": {"projected": projected_lattices(), "scaled": anisotropic_lattices(),
                            "normal_sectors": normal_sectors()}}
    print(json.dumps(encode(data), indent=1))
