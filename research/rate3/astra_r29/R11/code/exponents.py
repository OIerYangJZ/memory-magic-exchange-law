from fractions import Fraction as F
from itertools import combinations, product
from math import comb, factorial
import json


def profile(a):
    return (41 - 48 * a) / 58 if a <= F(18, 43) else F(1, 2) - a / 3


def parameters(a, b):
    b0 = 2 * a - F(3, 4)
    T = 2 - 5 * a + 3 * b
    k = F(2, 3) * max(0, b - b0)
    entries = (2 * k, T / 16 + 7 * k / 4, T / 10 + 7 * k / 5,
               T / 9 + 7 * k / 6)
    return T, k, entries


def profiles():
    rows = []
    for a in (F(3, 8), F(41, 106), F(2, 5), F(18, 43), F(7, 16), F(9, 20)):
        b0 = 2 * a - F(3, 4)
        star = (67 * a - 24) / 29
        eta = min(star, a / 3)
        T, k, entries = parameters(a, eta)
        assert star - b0 == 9 * (a - F(1, 4)) / 29
        assert 84 * (k - 3 * T / 28) == 29 * eta - 67 * a + 24
        assert a - eta + T / 4 == profile(a)
        assert max(entries) <= T / 4
        assert (k == 3 * T / 28) == (a <= F(18, 43))
        assert (eta == a / 3) == (a >= F(18, 43))
        rows.append([a, b0, star, eta, T, k, entries, profile(a), a < F(9, 20)])
    a = F(2, 5)
    b = F(3, 40)
    dt = F(1, 1000)
    slopes = [(v2 - v1) / dt - 1 for v1, v2 in
              zip(parameters(a, b)[2], parameters(a, b + dt)[2])]
    assert slopes == [F(1, 3), F(17, 48), F(7, 30), F(1, 9)]
    values = [profile(F(3, 8)) - F(3, 8), F(35, 88) - profile(F(3, 8)),
              F(2, 5) - profile(F(2, 5)), F(106, 41) - F(80, 31),
              F(8, 3) - F(106, 41), F(3, 8) - F(39, 116),
              profile(F(3, 8)) - F(39, 116)]
    assert values == [F(5, 232), F(3, 2552), F(7, 290), F(6, 1271),
                      F(10, 123), F(9, 232), F(14, 232)]
    return {"columns": ["a", "b0", "b_star", "eta_star", "T", "k",
                        "M_entries", "f", "a_in_domain"],
            "rows": rows, "slopes": slopes, "differences": values}


# A linear form stores (coefficient of u, of v, of w, constant).
def lin(a=0, b=0, c=0, d=0):
    return tuple(map(F, (a, b, c, d)))


def plus(x, y):
    return tuple(a + b for a, b in zip(x, y))


def scale(c, x):
    return tuple(c * a for a in x)


def minus(x, y):
    return plus(x, scale(-1, y))


def value(form, point):
    return form[3] + sum(x * y for x, y in zip(form, point))


def det3(M):
    (a, b, c), (d, e, f), (g, h, i) = M
    return a * (e * i - f * h) - b * (d * i - f * g) + c * (d * h - e * g)


def vertices(forms):
    result = set()
    for triple in combinations(forms, 3):
        matrix = [r[:3] for r in triple]
        denom = det3(matrix)
        if not denom:
            continue
        rhs = [-r[3] for r in triple]
        point = tuple(det3([row[:j] + (rhs[i],) + row[j + 1:]
                            for i, row in enumerate(matrix)]) / denom for j in range(3))
        if all(value(f, point) >= 0 for f in forms):
            result.add(point)
    return result


def piecewise_maxima():
    u, v, w = lin(1), lin(b=1), lin(c=1)
    d = lin(d=F(1, 4))
    order = [lin(-2, -1, -1, 1), minus(u, v), minus(v, w), w]
    rows = []
    for k in (F(0), F(1, 16), F(3, 28), F(1, 8), F(1, 4)):
        bounds = (2 * k, F(1, 16) + 7 * k / 4, F(1, 10) + 7 * k / 5,
                  F(1, 9) + 7 * k / 6)
        for kind, coord, cap, depth in (("H", v, w, k), ("L", u, v, k),
                                       ("S", u, plus(v, w), 3 * k / 4)):
            candidates = {}
            for v_low, slope_on, cap_first in product((False, True), repeat=3):
                diff = minus(coord, lin(d=depth))
                det = lin(d=2 * depth)
                if slope_on:
                    det = plus(det, scale(F(1, 4), diff))
                branch = [minus(d, v) if v_low else minus(v, d),
                          diff if slope_on else scale(-1, diff),
                          minus(det, cap) if cap_first else minus(cap, det)]
                delta = minus(v if v_low else d, w)
                objective = minus(cap if cap_first else det, delta)
                for point in vertices(order + branch):
                    candidates[point] = value(objective, point)
            maximum = max(candidates.values())
            witness = min(x for x, y in candidates.items() if y == maximum)
            assert maximum <= max(bounds)
            rows.append([k, kind, len(candidates), maximum, max(bounds),
                         (1 - sum(witness), *witness)])
    return {"columns": ["k_over_T", "type", "vertices", "max_E_minus_delta_over_T",
                        "M_over_T", "witness_t1_u_v_w_over_T"], "rows": rows}


def energy(n):
    left = n
    deg = 0
    total = 0
    while left:
        count = min(left, deg + 1)
        total += deg * count
        left -= count
        deg += 1
    return total


def merge_degrees():
    rows = []
    for a, b, h in ((F(2, 5), F(1, 20), F(1, 512)),
                    (F(2, 5), F(9, 100), F(1, 512)),
                    (F(41, 106), F(3, 53), F(1, 256))):
        T, k, _ = parameters(a, b)
        assert T > 0
        for kind, allowed, depth in (("H,L", (1,), k + h),
                                     ("S", (2, 3, 4), 3 * k / 4 + h)):
            dp = []
            for D in range(1025):
                options = []
                for s in allowed:
                    n = sum((q + 1) ** 2 for q in range(max(0, D - s + 1), D + 1))
                    local = D * n if s == 1 else energy(n)
                    options.append(local + (dp[D - s] if D >= s else 0))
                dp.append(min(options))
                I = comb(D + 2, 3)
                arch = I * ((D + 2) * b - (2 * D + 3) * a + F(3 * D + 5, 4))
                if depth * dp[D] > arch:
                    rows.append([a, b, h, kind, depth, D, arch, dp[D], depth * dp[D] - arch])
                    break
            else:
                raise ArithmeticError((a, b, kind))
    return {"columns": ["a", "b", "h", "type", "kappa", "first_D",
                        "arch", "min_block_sum", "lower_minus_arch"], "rows": rows}


def stopping_and_controls():
    stopping = []
    for a in (F(3, 8), F(41, 106), F(2, 5)):
        b0, star = 2 * a - F(3, 4), (67 * a - 24) / 29
        knots = sorted({F(0), b0, star, a, *[a * i / 32 for i in range(33)]})
        for caps in product((False, True), repeat=2):
            best = None
            for eta in knots:
                charge = a - eta + parameters(a, eta)[0] / 4
                for b in knots:
                    if b0 <= b <= eta:
                        T, k, _ = parameters(a, b)
                        q = T / 4
                        G = 2 * k + max(F(0), q - k) / 4
                        if caps[0]:
                            G = min(G, 2 * q)
                        if caps[1]:
                            G = min(G, q)
                        charge = max(charge, a - b + G)
                best = charge if best is None else min(best, charge)
            assert best == profile(a)
            stopping.append([a, list(map(int, caps)), len(knots), best])
    controls = []
    for j in (8, 16, 32, 64, 128, 256):
        pole = 2 ** (j // 2)
        rho = 1 + F(3 * pole, 2 * (j + 3))
        comparisons = [m ** f.denominator > 2 ** (j * f.numerator)
                       for f in (F(23, 58), F(41, 106)) for m in (pole, rho)]
        controls.append([j, pole, rho, comparisons])
    return {"stopping_columns": ["a", "caps_2q_q", "mesh_size", "minimum_charge"],
            "stopping": stopping, "pole_columns": ["j", "M_2I", "M_rho_c_half",
                                                  "above_f_in_a_then_measure_order"],
            "poles": controls}


def section_bounds():
    rows = []
    for A in (F(1), F(3, 2), F(82, 53), F(8, 5), F(72, 43), F(7, 4), F(19, 10)):
        for xi in sorted({F(0), A / 12, A / 6, A / 4, 7 * A / 24}):
            h = 8 - 5 * A
            P = (h + 3 * xi) / 4
            if P < 0:
                continue
            target = A + h + 2 * xi
            maxima = [None] * 4
            count = 0
            for u in sorted({F(0), xi / 2, xi}):
                gs = {(A - 2 * u) * k / 12 for k in range(13)}
                if u == 0:
                    gs.update(A + (2 - A) * k / 12 for k in range(1, 13))
                for g in gs:
                    if g <= A:
                        upper = min(6 - 4 * A + 3 * u + g, 6 - 3 * g)
                        L0, S0 = 1 - A + u, 1 - A
                        D = max(F(0), A - xi - g - u)
                    else:
                        upper, L0, S0, D = 6 - 3 * g, 1 - g, 1 - g, F(0)
                    if upper / 3 < P:
                        continue
                    for t in range(5):
                        p = P + (upper / 3 - P) * t / 4
                        y = upper - 3 * p
                        x2 = max(F(0), p - 1 - L0 + y)
                        x3 = max(F(0), 2 * p - 2 - L0 - S0 + y)
                        gamma = min(A, g)
                        directions = [0, 2 * y - x2, 3 * y - gamma - x3, 4 * y - 2 * gamma]
                        for rank, bound in enumerate(directions):
                            loss = bound + D + 4 * p - target
                            assert loss <= 0
                            if maxima[rank] is None or loss > maxima[rank]:
                                maxima[rank] = loss
                        count += 1
            rows.append([A, xi, P, count, maxima])
    terminal = []
    for m in (4, 6, 8, 10):
        count = slicing = second = 0
        for u in range(25):
            for v in range(u + 1):
                for w in range(v + 1):
                    t1 = 24 - u - v - w
                    if t1 < u:
                        continue
                    T = 2 * u + v + w
                    count += 1
                    if m == 4:
                        assert 2 * (u + w) <= T
                    elif 4 * w + u <= T:
                        slicing += 1
                    else:
                        assert 16 * (u + v) ** 2 <= m * T * T
                        assert 4 * (u + v) ** 2 <= m * (T - u) ** 2
                        second += 1
        terminal.append([m, count, slicing, second])
    return {"moment_columns": ["A", "xi", "P", "cases", "max_cost_minus_target_ranks_1_to_4"],
            "moments": rows, "terminal_columns": ["m", "widths", "first_branch", "second_branch"],
            "terminal": terminal}


def monomials():
    rows = []
    for D in (1, 2, 3, 4, 6, 10, 16, 24):
        indices = [(i, j, k, l) for i in range(D + 1) for j in range(min(1, D - i) + 1)
                   for k in range(D - i - j + 1) for l in range(D - i - j - k + 1)]
        sums = tuple(map(sum, zip(*indices)))
        I = comb(D + 2, 3)
        L = (D + 1) * I // 2
        assert sums == (L, I, L, L)
        assert len(indices) == sum((r + 1) ** 2 for r in range(D + 1))
        plane_mons = list(product(range(D + 1), range(4)))
        Il, Iy = map(sum, zip(*plane_mons))
        M = comb(len(plane_mons), 2)
        assert Il == 2 * D * (D + 1) and Iy == 6 * (D + 1)
        arch = []
        for a, b in ((F(2, 5), F(1, 40)), (F(41, 106), F(3, 106)),
                     (F(3, 8), F(9, 232)), (F(18, 43), F(6, 43))):
            exponent = F(sum(sums), 2) + (b - a) * (2 * L + I) - 2 * a * L
            assert exponent == I * ((D + 2) * b - (2 * D + 3) * a + F(3 * D + 5, 4))
            arch.append([a, b, exponent])
        rows.append([D, len(indices), sums, Il, Iy, M, F(Il, M), F(Iy, M), arch])
    blocks = []
    for r in (0, 1, 3, 8, 24, 96):
        for s in (1, 2, 3, 4, 5):
            degrees = range(max(0, r - s + 1), r + 1)
            n = sum((q + 1) ** 2 for q in degrees)
            base = sum(q * (q + 1) ** 2 for q in degrees)
            E = r * (r + 1) ** 2 if s == 1 else energy(n)
            err = F(E) - (1 if s == 1 else F(4, 3)) * base
            blocks.append([r, s, n, base, E, err, err / (r + 1) ** 2])
    return {"columns": ["D", "H_D", "index_sums", "curve_I", "curve_J", "curve_M",
                        "I_over_M", "J_over_M", "arch_a_b_exponent"],
            "rows": rows, "blocks_columns": ["r", "s", "n", "sum_q_times_q_plus_one_sq",
                                            "valuation_over_ell", "residual", "scaled_residual"],
            "blocks": blocks}


def determinant(rows):
    M = [list(row) for row in rows]
    previous = 1
    sign = 1
    for i in range(len(M) - 1):
        pivot = next((j for j in range(i, len(M)) if M[j][i]), None)
        if pivot is None:
            return 0
        if pivot != i:
            M[i], M[pivot] = M[pivot], M[i]
            sign *= -1
        for j in range(i + 1, len(M)):
            for k in range(i + 1, len(M)):
                num = M[i][i] * M[j][k] - M[j][i] * M[i][k]
                M[j][k], rem = divmod(num, previous)
                assert rem == 0
        previous = M[i][i]
    return sign * M[-1][-1]


def valuation(n, p):
    assert n != 0
    k = 0
    while n % p == 0:
        k += 1
        n //= p
    return k


def local_determinants():
    rows = []
    for p, power in ((3, 1), (7, 1), (7, 2)):
        for kind in ("linear", "nonlinear"):
            for r in (1, 2, 3):
                if kind == "linear":
                    exps = list(product(range(r + 1), repeat=2))
                else:
                    count = r * r + (r + 1) ** 2
                    exps = [(i, deg - i) for deg in range(2 * r + 2)
                            for i in range(deg + 1)][:count]
                points = [(p ** power * i, p ** power * j) for i, j in exps]
                E = sum(i + j for i, j in exps)
                assert E == (r * (r + 1) ** 2 if kind == "linear" else energy(len(exps)))
                if kind == "nonlinear":
                    # x^2+t^2+u^2+t^4=1, z_4=t^2, x=1 mod p.
                    modulus = p ** (power * E + 2 * len(exps))
                    for t, u in points:
                        target = 1 - t * t - u * u - t ** 4
                        x = 1
                        for _ in range((power * E + 2 * len(exps)).bit_length()):
                            x = (x - (x * x - target) * pow(2 * x, -1, modulus)) % modulus
                        assert (x * x - target) % modulus == 0
                        assert (x - 1) % (p ** power) == 0
                det = determinant([[t ** i * u ** j for i, j in exps] for t, u in points])
                coeff = 1
                for i, j in exps:
                    coeff *= factorial(i) * factorial(j)
                assert abs(det) == p ** (power * E) * coeff
                rows.append([kind, p, power, r, len(exps), power * E,
                             valuation(det, p), 2 * valuation(det, p), len(str(abs(det)))])
    return {"columns": ["type", "p", "ell", "r", "n", "ell_E", "v_p_det",
                        "v_p_norm", "det_decimal_digits"], "rows": rows}


if __name__ == "__main__":
    tables = {"profiles": profiles(), "discard_vertices": piecewise_maxima(),
              "monomials": monomials(), "local_determinants": local_determinants(),
              "rich_degree": merge_degrees(), "obstruction": stopping_and_controls(),
              "sections": section_bounds()}
    print(json.dumps({"[NUMERICAL]": tables}, default=str, indent=1))
