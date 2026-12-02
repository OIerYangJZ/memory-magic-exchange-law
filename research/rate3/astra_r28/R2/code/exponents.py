from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations, product
from math import comb
import json


def indices(d):
    return [(l, i, j, k) for i in range(min(1, d) + 1)
            for j in range(d - i + 1) for k in range(d - i - j + 1)
            for l in range(d - i - j - k + 1)]


def packet_table():
    rows = []
    for d in [2, 3, 4, 6, 10, 14, 20, 32, 48]:
        basis = indices(d)
        l, i, j, k = map(sum, zip(*basis))
        h = comb(d + 3, 3) + comb(d + 2, 3)
        assert len(basis) == h and i == comb(d + 2, 3)
        assert l == j == k == comb(d + 3, 4) + comb(d + 2, 4)
        eta = F(l - i, 10 * (2 * l + i))
        assert eta == F(d - 1, 20 * (d + 2))
        slope = i + 2 * l
        intercept = F(i - l, 10)
        assert intercept + slope * eta == 0
        rows.append([d, h, i, l, i + 3 * l, intercept, slope, eta])
    return rows


zero = (0, 0, 0, 0)
unit = tuple(tuple(int(i == j) for j in range(4)) for i in range(4))
hadamard = ((1, 1, 1, 1), (1, -1, 1, -1),
            (1, 1, -1, -1), (1, -1, -1, 1))


def add_term(poly, mon, coeff):
    result = poly.get(mon, 0) + coeff
    if result:
        poly[mon] = result
    else:
        poly.pop(mon, None)


@lru_cache(None)
def reduced(mon, chart):
    if mon[1] < 2:
        return {mon: 1}
    base = list(mon)
    base[1] -= 2
    result = {}
    shifts = [(unit[0], 2)] if chart else [(zero, 1)]
    shifts.extend((tuple(2 * v for v in unit[j]), -1) for j in (0, 2, 3))
    for shift, weight in shifts:
        exponent = tuple(a + b for a, b in zip(base, shift))
        for key, value in reduced(exponent, chart).items():
            add_term(result, key, weight * value)
    return result


def multiply(f, g, chart):
    out = {}
    for a, ca in f.items():
        for b, cb in g.items():
            mon = tuple(i + j for i, j in zip(a, b))
            for key, value in reduced(mon, chart).items():
                add_term(out, key, ca * cb * value)
    return out


def transition(basis, chart):
    linear = []
    for i, row in enumerate(hadamard):
        if chart:
            coef = [F(-row[0], 2), *(F(v, 2) for v in row[1:])]
            const = F(row[0], 2)
        else:
            sign = -1 if i == 0 else 1
            coef = [F(sign * v, 2) for v in row]
            const = int(i == 0)
        linear.append({zero: const, **dict(zip(unit, coef))})
    matrix = {}
    for mon in basis:
        expanded = {zero: 1}
        for axis, power in enumerate(mon):
            for _ in range(power):
                expanded = multiply(expanded, linear[axis], chart)
        matrix[mon] = expanded
    return matrix


def identity_errors(first, second):
    errors = 0
    for mon, expansion in first.items():
        result = {}
        for key, coef in expansion.items():
            for end, value in second[key].items():
                add_term(result, end, coef * value)
        errors += result != {mon: 1}
    return errors


def basis_table():
    rows = []
    for d in [2, 3, 4]:
        basis = indices(d)
        forward, backward = transition(basis, True), transition(basis, False)
        err1 = identity_errors(forward, backward)
        err2 = identity_errors(backward, forward)
        assert err1 == err2 == 0
        norms = [max(sum(abs(c) for c in col.values()) for col in m.values())
                 for m in (forward, backward)]
        rows.append([d, len(basis), *norms, err1, err2])
    return rows


def e2(n):
    degree, total = 0, 0
    while n > 0:
        count = min(n, degree + 1)
        total += degree * count
        degree += 1
        n -= count
    return total


def surface_table():
    rows = []
    for m, d in product([4, 6, 8], [8, 16, 32]):
        mons = [(i, j, l) for l in range(m) for i in range(d - l + 1)
                for j in range(d - i - l + 1)]
        h = len(mons)
        i, j, l = map(sum, zip(*mons))
        assert h == sum(comb(d - k + 2, 2) for k in range(m))
        assert i == j == sum(comb(d - k + 2, 3) for k in range(m))
        rows.append([m, d, h, i, l, e2(h), F(2 * i, e2(h))])
    return rows


def vertices(constraints, dimension):
    points = set()
    for select in combinations(constraints, dimension):
        rows = [list(map(F, row)) for row in select]
        for i in range(dimension):
            pivot = next((j for j in range(i, dimension) if rows[j][i]), None)
            if pivot is None:
                break
            rows[i], rows[pivot] = rows[pivot], rows[i]
            rows[i] = [v / rows[i][i] for v in rows[i]]
            for j in range(dimension):
                if j != i:
                    factor = rows[j][i]
                    rows[j] = [v - factor * w for v, w in zip(rows[j], rows[i])]
        else:
            point = tuple(row[-1] for row in rows)
            if all(sum(a * x for a, x in zip(rule[:-1], point)) <= rule[-1]
                   for rule in constraints):
                points.add(point)
    return sorted(points)


def component_table():
    region = [(1, 0, 1), (-1, 0, 0), (0, -1, 0), (-1, 1, 0)]
    c = F(49, 120)
    assert 6 * c**2 >= 1
    rows = []
    for name, extra in [
        ("quartic", []), ("packet_slice", [(-1, 3, 1)]),
        ("packet_global", [(1, -3, -1)]),
        ("C_slice", [(-16, 44, 17)]), ("C_local", [(16, -44, -17)])]:
        values = []
        for v, s in vertices(region + extra, 2):
            total = 2 + v + s
            if name == "quartic":
                gap = (1 + s) / 2 - total / 4
            elif name == "packet_slice":
                gap = s + F(1, 4) - total / 4
            elif name == "packet_global":
                gap = max(c * (1 + v), c * (1 + v) / 2 + F(1, 4)) - total / 4
            elif name == "C_slice":
                gap = s + F(1, 4) - 4 * total / 15
            else:
                gap = F(1, 4) + 7 * c * (1 + v) / 8 - 4 * total / 15
            values.append((gap, v, s))
        worst = max(values)
        assert worst[0] <= 0
        rows.append([name, len(values), *worst])
    return rows


def section_table():
    rows = []
    a = F(2, 5)
    for eta, p in product([F(1, 64), F(1, 25), F(1, 20), F(1, 16)], [1, 2]):
        f = p * eta / (4 * (4 - p))
        target = a - eta + 3 * p * eta / 4
        best = {2: [], 4: []}
        for short in [True, False]:
            h0, hw = (0, 1) if short else (eta, 0)
            for positive in [True, False]:
                rules = [(-1, 0, 0, 0), (1, 2, 0, a), (0, -1, 0, 0),
                         (0, -1, 1, f), (0, 0, -1, -3 * eta / 4),
                         (-1, -3 * hw, 3, 3 * h0 - F(1, 10))]
                rules.append((0, 1, 0, eta) if short else (0, -1, 0, -eta))
                rules.append((1, 1, 0, a - eta) if positive
                             else (-1, -1, 0, eta - a))
                for g, w, z in vertices(rules, 3):
                    h = min(w, eta)
                    phase_cost = max(0, a - g - w - eta) + p * z
                    best[2].append(phase_cost + g + 4 * (h - z))
                    best[4].append(phase_cost + 2 * g - a + 12 * (h - z))
        assert a + (p - 1) * eta - (4 - p) * f == target
        assert all(max(values) <= target for values in best.values())
        rows.append([eta, p, f, target, max(best[2]), max(best[4])])
    return rows


def ceiling_table():
    rows = []
    for t in [240, 480]:
        n = 1 << (31 * t // 80)
        cells = 1 << (2 * t // 5)
        common = 1 << (t // 3)
        for eta in [F(0), F(1, 80), F(1, 40), F(3, 80), F(1, 20)]:
            width = 1 << int(t * eta)
            largest = (n * width + cells - 1) // cells
            assert largest**4 <= width**3
            rows.append([t, eta, n, cells, largest, common, n * n // common])
    return rows


def arithmetic():
    a = F(2, 5)
    tau = F(1, 80)
    cap = a - tau
    squares = 2 * cap - F(1, 3)
    rate = (1 + (1 - cap) / a)
    assert (cap, squares, rate) == (F(31, 80), F(53, 120), F(81, 32))
    return {"cap": cap, "squares": squares, "D06_margin": F(67, 150) - squares,
            "fixed_degree_C_squares": 2 * a - F(1, 3) - F(2, 5) / 20,
            "M_squared_per_I": 2 * (1 - 2 * a) - F(1, 3), "rate": rate,
            "rate_margin": rate - F(300, 119), "early_depth_gap": 1 / rate - cap,
            "boundary_grid_exponent": rate - (1 - cap) / a}


if __name__ == "__main__":
    result = {
        "d,h,I,L,ordinary_degree_sum,intercept,slope,eta_d": packet_table(),
        "d,h,forward_1norm,inverse_1norm,errors_BA,errors_AB": basis_table(),
        "m,D,h,i_sum,l_sum,E2,two_i_over_E2": surface_table(),
        "branch,vertices,max_excess,v,s": component_table(),
        "eta,p,f,target,max_rank2,max_rank4": section_table(),
        "t,eta,masses,critical_cells,max_packet,common_cells,common_square_sum": ceiling_table(),
        "arithmetic": arithmetic()
    }
    print(json.dumps({"[NUMERICAL]": result}, default=str, indent=2))
