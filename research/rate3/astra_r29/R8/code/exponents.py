from fractions import Fraction as F
from itertools import product
from math import comb
import json


def encode(x):
    if isinstance(x, F):
        return x.numerator if x.denominator == 1 else str(x)
    if isinstance(x, (list, tuple)):
        return [encode(v) for v in x]
    if isinstance(x, dict):
        return {k: encode(v) for k, v in x.items()}
    return x


def table(columns, rows):
    return {"columns": columns.split(), "rows": rows}


def columns_and_degrees():
    rows = []
    for dim, degree in product((3, 4), range(2, 10)):
        multi = [v for v in product(range(degree + 1), repeat=dim)
                 if v[1] <= 1 and sum(v) <= degree]
        sums = [sum(t) for t in zip(*multi)]
        total = comb(degree + dim, dim) - comb(degree + dim - 2, dim)
        assert len(multi) == total
        i = comb(degree + dim - 2, dim - 1)
        ell = comb(degree + dim - 1, dim) + comb(degree + dim - 2, dim)
        assert sums == [ell, i] + [ell] * (dim - 2)
        assert ell == (F(degree + 1, 2) if dim == 4 else F(2 * degree + 1, 3)) * i
        rows.append([dim, degree, total, sums, sum(sums)])
    return table("dimension D columns axis_sums total_degree", rows)


def det_exponents():
    cases = [(F(151, 100), F(1, 100)), (F(19, 12), F(1, 12)),
             (F(8, 5), F(1, 25)), (F(8, 5), F(19, 100)),
             (F(7, 4), F(1, 8)), (F(7, 4), F(1, 4)),
             (F(7, 4), F(3, 8)), (F(19, 10), F(7, 10)),
             (F(199, 100), F(97, 100))]
    rows = []
    for a, xi in cases:
        def four(d):
            i = comb(d + 2, 3)
            ell = F(d + 1, 2) * i
            value = 2 * (3 * ell + i) - (a - xi) * (2 * ell + i) - 2 * a * ell
            assert value == i * ((d + 2) * (xi - 2 * a + 3) + a - 1)
            return value

        def three(d):
            i = comb(d + 1, 2)
            ell = F(2 * d + 1, 3) * i
            value = 2 * (2 * ell + i) - (a - xi) * (2 * ell + i) - a * ell
            assert value == (4 - 3 * a + 2 * xi) * ell + (2 - a + xi) * i
            return value

        d4 = next(d for d in range(2, 1000) if four(d) < 0)
        d3 = next(d for d in range(2, 1000) if three(d) < 0)
        rows.append([a, xi, 8 - 5 * a, 8 - 5 * a + 3 * xi, 6 - 4 * a + 3 * xi,
                     four(2), d4, four(d4), d3, three(d3)])
    return table("A xi h s v0 D2_four D4_min exponent4 D3_min exponent3", rows)


def rank_tables():
    records = {}
    for a in sorted({F(i, 16) for i in range(25, 32)} | {F(8, 5)}):
        h = 8 - 5 * a
        xis = {j * (2 * a - 3) / 8 for j in range(1, 8)} | {-h / 3}
        for xi in sorted(xis):
            s = h + 3 * xi
            if not (0 < xi < 2 * a - 3 and s >= 0):
                continue
            target = a + h + 2 * xi
            for regime in (0, 1):
                us = {F(0), xi / 2, xi} if regime == 0 else {F(0)}
                for u in sorted(us):
                    if regime == 0:
                        gs = {j * (a - 2 * u) / 4 for j in range(5)}
                        gs.add(max(0, a - xi - u))
                    else:
                        gs = {a + j * (2 - a) / 4 for j in range(5)}
                    for g in sorted(gs):
                        if regime == 0:
                            B = max(0, a - g - u - xi)
                            assert g + B <= a - 2 * u and 2 * g - a + B <= a - 4 * u
                            top = 6 - 4 * a + g + 3 * u
                            l, w = 1 - a + u, 1 - a
                        else:
                            B, top = 0, 6 - 3 * g
                            l = w = 1 - g
                        if top / 3 < s / 4:
                            continue
                        for j in range(5):
                            p = s / 4 + j * (top / 3 - s / 4) / 4
                            y = top - 3 * p
                            x2 = max(0, p - 1 - l + y)
                            x3 = max(0, 2 * p - 2 - l - w + y)
                            gamma = min(a, g)
                            directions = [0, 2 * y - x2, 3 * y - gamma - x3, 4 * y - 2 * gamma]
                            if regime == 0:
                                bounds = [a + h + 2 * u + (g - a) / 3, a + h + 2 * u,
                                          a + 2 * h + 5 * u - 4 * p, a + 3 * h + 8 * u - 8 * p]
                            else:
                                bounds = [8 - 4 * g, 8 - 4 * g, 16 - a - 8 * g - 4 * p,
                                          24 - 2 * a - 12 * g - 8 * p]
                            for d, (power, bound) in enumerate(zip(directions, bounds), 1):
                                assert power + B + 4 * p <= bound <= target
                                if power < 0:
                                    continue
                                key = ((h > 0) - (h < 0), regime, d)
                                gap = target - power - B - 4 * p
                                sample = [a, xi, g, u, p, y]
                                count, old, arg = records.get(key, (0, gap, sample))
                                records[key] = (count + 1, min(gap, old), sample if gap < old else arg)
    return table("sign_h g_ge_A_branch rank cases min_target_minus_power A_xi_g_u_p_y",
                 [[*key, *value] for key, value in sorted(records.items())])


def root_and_height(c, f):
    def height(a):
        points = {0, 1, min(1, a / c)}
        by_vertices = min(1 - u + u * f + 2 * max(0, c * u - a) for u in points)
        closed = min(1 - (1 - f) * min(1, a / c), f + 2 * max(0, c - a))
        assert by_vertices == closed
        return closed
    ell = f if f >= c else min(c / (1 + c - f), (f + 2 * c) / 3)
    assert height(ell) == ell
    return ell, height


def scalar_checks():
    rates = []
    for b in (F(0), F(1, 4), F(65, 226), F(1, 3)):
        P, q = (3 - b) / 4, 1 - b
        s = P / (1 + q)
        assert P - q * s == s and F(8, 3) - 1 / s == 4 * b / (3 * (3 - b))
        def logm(n, L):
            return max(0, n - 2 * L, P * n - q * L)
        nchecks = 0
        for n in range(1, 17):
            for L in [F(j, 4) for j in range(21)] + [n * s]:
                for j in range(n + 1):
                    assert logm(n, L) <= n - j + logm(j, L)
                    nchecks += 1
                for L2 in (F(0), L / 2, L + F(1, 4), L + 3):
                    assert logm(n, L) <= logm(n, L2) + 2 * max(0, L2 - L)
                    nchecks += 1
                assert logm(n, n * s) == n * s
        for c in (F(i, 160) for i in range(1, 80)):
            f = 1 - (5 - b) * c / 3 if c <= F(3, 8) else P - q * c
            assert logm(1, c) <= f
            for eta in (F(0), (2 * c - F(3, 4)) / 2, 2 * c - F(3, 4)):
                if c <= F(3, 8):
                    continue
                sp = 2 - 5 * c + 3 * eta
                density = P - (1 + q) * c + eta
                assert density - b * sp == (1 - 3 * b) * (eta - 2 * c + F(3, 4))
                assert 1 - 3 * c + eta <= density <= b * sp
        rates.append([b, s, 1 / s, nchecks])
    criteria = []
    for s in (F(17, 50), F(3, 8), F(2, 5), F(1, 2), F(3, 4), F(9, 10)):
        tested = improved = 0
        for c in sorted({F(i, 32) for i in range(1, 32)} | {s}):
            threshold = s if c <= s else 1 + c - c / s
            fs = {F(j, 32) for j in range(33)} | {threshold, c, 1 - 2 * c}
            for f in sorted(x for x in fs if 0 <= x <= 1):
                ell, H = root_and_height(c, f)
                assert (ell < s) == (H(s) < s) == (f < threshold)
                tested += 1
                improved += int(ell < s)
        criteria.append([s, tested, improved])
    return {"fixed_points": table("b sigma reciprocal split_cover_tests", rates),
            "thresholds": table("s cases ell_below_s", criteria)}


def window_checks():
    rows = []
    for d in (2, 3, 4, 8, 32, 128):
        i, ell = comb(d + 2, 3), F(d + 1, 2) * comb(d + 2, 3)
        lower = (18 * ell + 6 * i) / (4 * ell + i)
        assert lower == F(9 * d + 15, 2 * d + 3) > F(9, 2)
        rows.append([d, lower, lower - F(9, 2)])
    crossings = []
    for a in (F(i, 32) for i in range(1, 16)):
        k = max(F(9, 8) - 2 * a, F(3, 4) - a)
        Fs = F(3, 8) if a <= F(3, 8) else 1 - 5 * a / 3
        assert k >= Fs and (k == Fs) == (a == F(3, 8))
        crossings.append([a, k, Fs, k - Fs])
    v = F(49, 64)
    b = (F(1, 4) + v) / (2 * (1 + v))
    assert b == F(65, 226) and 7 * (1 - v) < 4 * F(7, 8)
    mtests = 0
    for u in range(9):
        for v3 in range(u + 1):
            for w in range(v3 + 1):
                T = 2 * u + v3 + w
                for m in range(6, 41, 2):
                    assert 4 * (u + v3)**2 <= m * (T - u)**2
                    if 4 * w + u > T:
                        assert 16 * (u + v3)**2 <= m * T**2
                    mtests += 1
    c, eta = F(41, 100), F(1, 100)
    overlaps = [-3 * c + j * (3 * c - 1) for j in range(1, 6)]
    assert max(overlaps) == F(-2, 25) == 4 * (2 - 5 * c + 3 * eta)
    return {"finite_degree": table("D lower gap", rows), "crossing": table("a k Fs gap", crossings),
            "five_points": table("c eta s expectation_power overlap_powers",
                                 [[c, eta, 4 * (2 - 5 * c + 3 * eta), 5 - 12 * c, overlaps]]),
            "off_hyperplane": table("v sqrt_v b S4al_width_tests", [[v, F(7, 8), b, mtests]])}


if __name__ == "__main__":
    result = {"monomials": columns_and_degrees(), "determinants": det_exponents(),
              "ranks": rank_tables(), **scalar_checks(), **window_checks()}
    print(json.dumps({"[NUMERICAL]": encode(result)}, indent=1))
