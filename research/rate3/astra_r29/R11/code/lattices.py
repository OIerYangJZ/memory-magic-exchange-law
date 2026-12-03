from functools import cmp_to_key, lru_cache
from fractions import Fraction as F
from itertools import product
from math import atan2, cos, gcd, isqrt, lcm, log2, pi, sin, sqrt
import json


# (a,b) represents a+b sqrt(2).
zero = (0, 0)


def add(x, y):
    return (x[0] + y[0], x[1] + y[1])


def sub(x, y):
    return (x[0] - y[0], x[1] - y[1])


def mul(x, y):
    return (x[0] * y[0] + 2 * x[1] * y[1], x[0] * y[1] + x[1] * y[0])


def sign(x):
    a, b = x
    if a == 0:
        return (b > 0) - (b < 0)
    if b == 0 or (b > 0) == (a > 0):
        return 1 if a > 0 else -1
    return (1 if a > 0 else -1) * (1 if a * a > 2 * b * b else -1)


def ratio3(x, den):
    g = gcd(gcd(*x), den)
    return (x[0] // g, x[1] // g, den // g)


def real3(x):
    return (x[0] + sqrt(2) * x[1]) / x[2]


def extend(basis, vector):
    row = list(vector)
    for p in sorted(basis):
        if row[p] == zero:
            continue
        other = basis[p]
        pivot, factor = other[p], row[p]
        row = [sub(mul(pivot, x), mul(factor, y)) for x, y in zip(row, other)]
        common = gcd(*(a for x in row for a in x))
        if common > 1:
            row = [(a // common, b // common) for a, b in row]
    p = next((i for i, x in enumerate(row) if x != zero), None)
    if p is None:
        return False
    basis[p] = row
    return True


@lru_cache(maxsize=None)
def candidates(dim, K):
    # |z^+||z^-| <= K, max |z^+/-|^2 <= K(1+sqrt(2)).
    bound = isqrt(3 * K)
    coords = [(a, b) for a, b in product(range(-bound, bound + 1), repeat=2)
              if sign((a * a + 2 * b * b - K, abs(2 * a * b) - K)) <= 0]
    result = []
    for z in product(coords, repeat=dim):
        if next((x for x in z if x != zero), zero) <= zero:
            continue
        n0 = sum(a * a + 2 * b * b for a, b in z)
        n1 = sum(2 * a * b for a, b in z)
        if sign((n0 - K, abs(n1) - K)) > 0 or n0 * n0 - 2 * n1 * n1 > K * K:
            continue
        tensor = []
        for i in range(dim):
            for j in range(i, dim):
                a, b = mul(mul(z[i], z[j]), (n0, -n1))
                tensor.append((a, b) if i == j else (2 * a, 2 * b))
        result.append((z, tensor))
    return result


def gram(frame, direction, B, e):
    p, r, norm = frame
    c, s = direction
    q = [c * x + s * y for x, y in zip(p, r)]
    return [[e ** 2 * (i == j) +
             (B ** 2 - e ** 2) * F(p[i] * p[j] + r[i] * r[j], norm ** 2) +
             (B ** 4 - B ** 2) * F(q[i] * q[j], norm ** 2 * (c * c + s * s))
             for j in range(4)] for i in range(4)]


def successive(M, S, K, axes):
    m = len(axes)
    coeff = [S * S * M[i][j] for k, i in enumerate(axes) for j in axes[k:]]
    den = lcm(*(v.denominator for v in coeff))
    weight = [int(v * den) for v in coeff]
    decorated = []
    for vec, tensor in candidates(m, K):
        val = (sum(w * t[0] for w, t in zip(weight, tensor)),
               sum(w * t[1] for w, t in zip(weight, tensor)))
        decorated.append((val, vec))
    decorated.sort(key=cmp_to_key(lambda x, y: sign(sub(x[0], y[0]))))
    basis = {}
    minima = []
    for val, vec in decorated:
        if extend(basis, vec):
            minima.append(ratio3(val, den))
            if len(minima) == m:
                return minima
    raise ArithmeticError(m)


def rational_det(matrix):
    A = [list(map(F, row)) for row in matrix]
    det = 1
    for i in range(len(A)):
        pivot = next((j for j in range(i, len(A)) if A[j][i]), None)
        if pivot is None:
            return F(0)
        if pivot != i:
            A[i], A[pivot] = A[pivot], A[i]
            det *= -1
        det *= A[i][i]
        for j in range(i + 1, len(A)):
            c = A[j][i] / A[i][i]
            for k in range(i + 1, len(A)):
                A[j][k] -= c * A[i][k]
    return det


def covol_squared(M, S, axes):
    # sqrt(2) is extracted from each radical generator before the Gram determinant.
    m = len(axes)
    G = [[S * (M[axes[i % m]][axes[j % m]] +
               (1 if i // m == j // m else -1) * (i % m == j % m))
          for j in range(2 * m)] for i in range(2 * m)]
    area = S ** (2 * m) * rational_det([[M[i][j] for j in axes] for i in axes])
    det = 2 ** m * rational_det(G)
    assert det == 8 ** m * area
    return det, area


frames = {
    "coordinate_hopf": ((1, 0, 0, 0), (0, 0, 0, 1), 1),
    "tilted_hopf": ((3, 4, 0, 0), (0, 0, -4, 3), 5),
    "tilted_plane": ((3, 0, 4, 0), (0, 5, 0, 0), 5),
}


def lattice_tables():
    rows = []
    for j, B, e in ((8, F(1, 4), F(1, 4)), (8, F(1, 2), F(1, 4)),
                    (12, F(1, 2), F(1, 8))):
        S = F(2 ** (j // 2))
        K = max(B, e) / min(B ** 2, e)
        assert K.denominator == 1
        for name, frame in frames.items():
            for direction in ((1, 0), (2, 1), (1, 1), (0, 1)):
                M = gram(frame, direction, B, e)
                reciprocal = gram(frame, direction, 1 / B, 1 / e)
                full, V = (0, 1, 2, 3), (0, 3)
                primal = successive(M, S, int(K), full)
                dual = successive(reciprocal, 1 / S, int(K), full)
                plane = successive(M, S, int(K), V)
                paired = []
                for x, y in zip(primal, reversed(dual)):
                    q = ratio3(mul(x[:2], y[:2]), x[2] * y[2])
                    assert sign(sub(q[:2], (q[2], 0))) >= 0
                    paired.append(q)
                det, area = covol_squared(M, S, full)
                det_dual, _ = covol_squared(reciprocal, 1 / S, full)
                det_v, G2 = covol_squared(M, S, V)
                assert area == (S ** 4 * B ** 3 * e ** 2) ** 2
                assert det * det_dual == 8 ** 8
                if name == "coordinate_hopf" and direction in ((1, 0), (0, 1)):
                    assert [real3(x) for x in primal] == sorted(float((S * h) ** 2)
                                                                for h in (B ** 2, B, e, e))
                rows.append([j, B, e, name, direction, primal, dual, paired,
                             plane, det, det_dual, det_v, G2])
    return {"frames": frames,
            "columns": ["j", "B", "e", "frame", "q_coefficients", "mu_squared",
                        "mu_star_squared", "paired_product_squared",
                        "mu_V_squared", "covol_squared", "dual_covol_squared",
                        "V_covol_squared", "G_V_squared"], "rows": rows}


def euclidean_tables():
    B = e = F(1, 4)
    S = 16
    limit = F(9, 8)
    # L^2/S <= 9/8; |z^+|^2 <= 288, |z^-|^2 <= 9/8.
    coords = [(a, b) for a, b in product(range(-10, 11), range(-7, 8))
              if sign((a * a + 2 * b * b - 288, 2 * a * b)) <= 0
              and sign((8 * (a * a + 2 * b * b) - 9, -16 * a * b)) <= 0]
    eligible = []
    for z in product(coords, repeat=4):
        if next((x for x in z if x != zero), zero) <= zero:
            continue
        sq0 = sum(a * a + 2 * b * b for a, b in z)
        sq1 = sum(2 * a * b for a, b in z)
        if sign((sq0 - 288, sq1)) > 0 or sign((8 * sq0 - 9, -8 * sq1)) > 0:
            continue
        pairs = [mul(z[i], z[j]) for i in range(4) for j in range(i, 4)]
        eligible.append((z, (sq0, -sq1), pairs))
    rows = []
    for name, frame in frames.items():
        M = gram(frame, (2, 1), B, e)
        coeff = [(1 if i == j else 2) * M[i][j] for i in range(4) for j in range(i, 4)]
        den = lcm(8, *(w.denominator for w in coeff))
        weights = [int(w * den) for w in coeff]
        values = []
        for z, neg, pairs in eligible:
            val = tuple(den * neg[k] + sum(w * t[k] for w, t in zip(weights, pairs))
                        for k in range(2))
            if sign(sub(val, (int(den * limit), 0))) <= 0:
                values.append((val, z))
        values.sort(key=cmp_to_key(lambda x, y: sign(sub(x[0], y[0]))))
        kb, rb = {}, {}
        lambdas, real_minima = [], []
        for val, z in values:
            length_squared = ratio3((S * val[0], S * val[1]), den)
            if len(kb) < 4 and extend(kb, z):
                lambdas.append(length_squared)
            if extend(rb, [(c, 0) for x in z for c in x]):
                real_minima.append(length_squared)
            if len(rb) == 8:
                break
        assert len(lambdas) == 4 and len(real_minima) == 8
        product_minima = successive(M, F(S), 4, (0, 1, 2, 3))
        for i, (a, b, c) in enumerate(lambdas):
            lower, upper = real_minima[2 * i], real_minima[2 * i + 1]
            assert sign((c * lower[0] - lower[2] * a, c * lower[1] - lower[2] * b)) >= 0
            assert sign((2 * upper[2] * a - c * upper[0], 2 * upper[2] * b - c * upper[1])) >= 0
            num_sqr = mul((a, b), (a, b))
            prim = product_minima[i]
            for k in (4, 8):
                v = (prim[2] * num_sqr[0] - k * c * c * prim[0],
                     prim[2] * num_sqr[1] - k * c * c * prim[1])
                assert sign(v) >= 0 if k == 4 else sign(v) <= 0
        rows.append([name, len(values), lambdas, real_minima])
    return {"j": 8, "B": B, "e": e, "direction": [2, 1], "L_squared_cutoff": S * limit,
            "columns": ["frame", "rows_mod_sign", "lambda_K_squared", "c_R_squared"],
            "rows": rows}


def exterior_harmonic():
    basis = ((1, 1, 0, 0), (0, 0, 0, 1))
    rows = []
    for name, frame in frames.items():
        for B, e in ((F(1, 4), F(1, 4)), (F(1, 2), F(1, 8))):
            def height_sq(direction):
                M = gram(frame, direction, B, e)
                restricted = [[sum(u[i] * M[i][j] * v[j] for i in range(4) for j in range(4))
                               for v in basis] for u in basis]
                return 16 ** 4 * 2 * rational_det(restricted)
            g0, g90, g45 = (height_sq(q) for q in ((1, 0), (0, 1), (1, 1)))
            cross = 2 * g45 - g0 - g90
            for x, y in ((3, 4), (2, -1), (-1, 5), (4, 3)):
                assert height_sq((x, y)) == (x * x * g0 + y * y * g90 + x * y * cross) / (x * x + y * y)
            rows.append([name, B, e, g0, g90, cross, (g0 + g90) / 2])
    return {"S": 16, "V_basis": basis, "columns": ["frame", "B", "e", "G0_sq", "G90_sq",
                                "sin_cos_coefficient", "mean_G_sq"], "rows": rows}


def phase_samples():
    j, B, e = 16, F(1, 16), F(1, 16)
    S = 2 ** (j // 2)
    lines = {}
    for vec, _ in candidates(2, int(1 / B)):
        x, y = vec
        if x == zero:
            key = None
        else:
            num = mul(y, (x[0], -x[1]))
            den = x[0] ** 2 - 2 * x[1] ** 2
            if den < 0:
                num, den = (-num[0], -num[1]), -den
            key = ratio3(num, den)
        n0 = sum(a * a + 2 * b * b for a, b in vec)
        n1 = sum(2 * a * b for a, b in vec)
        height_squared = n0 * n0 - 2 * n1 * n1
        if key not in lines or height_squared < lines[key][0]:
            lines[key] = (height_squared, atan2(real3((*y, 1)), real3((*x, 1))))
    hist = {}
    K_phase = 96
    for i in range(K_phase):
        theta = (i + 0.5) * 2 * pi / K_phase
        h2 = sorted(S ** 2 * norm * (float(B) ** 4 * cos(theta - angle) ** 2 +
                                     float(B) ** 2 * sin(theta - angle) ** 2)
                    for norm, angle in lines.values())
        whole = sorted([*h2[:2], float(S * e) ** 2, float(S * e) ** 2], reverse=True)
        bin_key = tuple(round(log2(x)) for x in whole)
        hist[bin_key] = hist.get(bin_key, 0) + 1
    return {"j": j, "B": B, "e": e, "S": S, "frame": "coordinate_hopf", "intervals": K_phase,
            "candidate_lines": len(lines), "rows_round_log2_mu_squared__count":
                [[key, hist[key]] for key in sorted(hist)]}


if __name__ == "__main__":
    tables = {"minima": lattice_tables(), "euclidean": euclidean_tables(),
              "exterior": exterior_harmonic(), "phase": phase_samples()}
    print(json.dumps({"[NUMERICAL]": tables}, default=str, indent=1))
