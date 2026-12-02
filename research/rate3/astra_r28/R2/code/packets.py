from collections import Counter
from decimal import Decimal, localcontext
from fractions import Fraction as F
from itertools import combinations, product
from math import atan2, ceil, factorial, floor, pi, sqrt
import json


ZERO = (0, 0)
ONE = (1, 0)
MON = [(l, i, j, k) for i in range(2) for j in range(3-i)
       for k in range(3-i-j) for l in range(3-i-j-k)]


def plus(x, y):
    return x[0] + y[0], x[1] + y[1]


def minus(x, y):
    return x[0] - y[0], x[1] - y[1]


def times(x, y):
    return x[0]*y[0] + 2*x[1]*y[1], x[0]*y[1] + x[1]*y[0]


def neg(x):
    return -x[0], -x[1]


def divide(x, y):
    den = y[0]**2 - 2*y[1]**2
    r, s = times(x, (y[0], -y[1]))
    assert r % den == 0 and s % den == 0
    return r // den, s // den


def reduce_matrix(rows):
    a = [list(row) for row in rows]
    rank, sign, previous = 0, 1, ONE
    if not rows:
        return 0, ZERO
    for col in range(len(a[0])):
        pivot = next((i for i in range(rank, len(a)) if a[i][col] != ZERO), None)
        if pivot is None:
            continue
        if pivot != rank:
            a[rank], a[pivot] = a[pivot], a[rank]
            sign *= -1
        current = a[rank][col]
        for i in range(rank + 1, len(a)):
            for j in range(col + 1, len(a[i])):
                diff = minus(times(current, a[i][j]), times(a[i][col], a[rank][j]))
                a[i][j] = divide(diff, previous)
            a[i][col] = ZERO
        rank += 1
        previous = current
        if rank == len(a):
            break
    det = previous if rank == len(a) == len(a[0]) else ZERO
    return rank, det if sign > 0 else neg(det)


def sign(x):
    a, b = x
    if b == 0:
        return (a > 0) - (a < 0)
    if a == 0 or (a > 0) == (b > 0):
        return 1 if b > 0 else -1
    return (1 if a > 0 else -1) if a*a > 2*b*b else (1 if b > 0 else -1)


def leq(x, rational):
    n, d = rational.numerator, rational.denominator
    return sign((d*x[0] - n, d*x[1])) <= 0


def abs_leq(x, rational):
    return leq(x, rational) and leq(neg(x), rational)


def cliffords():
    rows = set()
    for axis, s in product(range(4), (-1, 1)):
        row = [ZERO] * 4
        row[axis] = (2*s, 0)
        rows.add(tuple(row))
    for signs in product((-1, 1), repeat=4):
        rows.add(tuple((s, 0) for s in signs))
    for i, j in combinations(range(4), 2):
        for si, sj in product((-1, 1), repeat=2):
            row = [ZERO] * 4
            row[i], row[j] = (0, si), (0, sj)
            rows.add(tuple(row))
    return rows


def next_shell(shell, t):
    a, b = ((2, 1), (0, 1)) if t % 2 == 0 else ((0, 1), (2, -1))
    following = set()
    for row in shell:
        r, x, y, z = row
        vector = [times(a, c) for c in row]
        for rotated in [(neg(x), r, neg(z), y), (neg(y), z, r, neg(x)), (neg(z), neg(y), x, r)]:
            new = []
            for value, transverse in zip(vector, rotated):
                v, w = plus(value, times(b, transverse))
                assert v % 2 == w % 2 == 0
                new.append((v // 2, w // 2))
            following.add(tuple(new))
    return following


def evaluate(row, chart_radius=None):
    r, y, z, x = row
    if chart_radius is not None:
        r = minus((chart_radius, 0), r)
    powers = [[ONE, val, times(val, val)] for val in (r, x, y, z)]
    result = []
    for mon in MON:
        value = ONE
        for col, power in zip(powers, mon):
            value = times(value, col[power])
        result.append(value)
    return result


def independent_rows(candidates):
    p = 1009
    root = next(y for y in range(p) if y*y % p == 2)
    pivots = {}
    chosen = []
    for row in candidates:
        vec = [(a + b*root) % p for a, b in evaluate(row)]
        for i in range(len(MON)):
            if not vec[i]:
                continue
            if i not in pivots:
                inv = pow(vec[i], -1, p)
                pivots[i] = [v*inv % p for v in vec]
                chosen.append(row)
                break
            scale = vec[i]
            vec = [(v-scale*w) % p for v, w in zip(vec, pivots[i])]
        if len(chosen) == len(MON):
            return chosen
    return chosen


def archimedean(shell, t, b, e):
    radius = 2 * 2**(t // 4)
    candidates = []
    for row in sorted(shell):
        r, y, z, x = row
        u = minus((radius, 0), r)
        if (leq(u, radius*b*b) and abs_leq(x, radius*b)
                and abs_leq(y, radius*e) and abs_leq(z, radius*e)):
            candidates.append(row)
    selected = independent_rows(candidates)
    rank = len(selected)
    if rank < len(MON):
        rank, _ = reduce_matrix([evaluate(row) for row in candidates])
        if rank == len(MON):
            raise ArithmeticError("modular pivot selection")
        return [t, str(b), str(e), len(candidates), rank, None, None, None, None]
    rank, delta = reduce_matrix([evaluate(row) for row in selected])
    _, chart = reduce_matrix([evaluate(row, radius) for row in selected])
    h = len(MON)
    degree_sum = sum(map(sum, MON))
    l, i, j, k = map(sum, zip(*MON))
    assert chart == (delta if l % 2 == 0 else neg(delta))
    upper2 = h**(h//2) * radius**degree_sum
    upper1 = upper2 * b**(i + 2*l) * e**(j+k)
    norm = delta[0]**2 - 2*delta[1]**2
    assert norm and abs_leq(delta, upper1) and abs_leq((delta[0], -delta[1]), upper2)
    assert abs(norm) <= upper1*upper2
    return [t, str(b), str(e), len(candidates), rank, delta, norm, str(upper1), str(upper2)]


def checked_shell(shell, t):
    n = 2**(t // 2)
    target = (4*n, 0) if t % 2 == 0 else (8*n, 4*n)
    assert len(shell) == 8 * (12*2**t - 6)
    for row in shell:
        squares = [times(v, v) for v in row]
        assert tuple(map(sum, zip(*squares))) == target
    return sqrt(target[0] + sqrt(2)*target[1])


def phase_cells(shell, t, radius, centre):
    n = 2**t
    e = n**(-2/5)
    x, y, z = [u / sqrt(sum(v*v for v in centre)) for u in centre]
    c = sqrt(2*(1+z))
    g = (c/2, -y/c, x/c, 0)
    gk = (0, g[2], -g[1], g[0])
    common = 1
    while common**3 < n:
        common += 1
    fine = ceil(2*pi/(common*e))
    groups = max(1, fine // ceil(n**(1/100)))
    masses = Counter()
    packets = {}
    for row in shell:
        q = tuple((a + sqrt(2)*b) / radius for a, b in row)
        first = sum(a*b for a, b in zip(q, g))
        second = sum(a*b for a, b in zip(q, gk))
        if 4 * (1 - first*first - second*second) > e*e + 1e-13:
            continue
        theta = (atan2(second, first) - 0.137) % (2*pi)
        cell = min(common*fine - 1, floor(theta * common*fine / (2*pi)))
        i, f = divmod(cell, fine)
        masses[i, f] += 1
        packets.setdefault((i, f*groups // fine), []).append(row)
    chosen = []
    ranks = []
    totals = Counter()
    for (i, _), rows in packets.items():
        totals[i] += len(rows)
        chosen.append(max(max(Counter(coords).values()) for coords in zip(*rows)))
        rank, _ = reduce_matrix([evaluate(row) for row in rows])
        ranks.append(rank)
    mass = sum(totals.values())
    assert mass % 8 == 0
    return [t, centre, len(shell), common, fine, groups, mass//8, mass,
            sum(a**4 for a in masses.values()), sum(a*a for a in totals.values()),
            max(map(len, packets.values()), default=0), max(ranks, default=0),
            sum(chosen), sum(x*x for x in chosen)]


def lift_square(value, root, p, precision):
    mod = p
    assert (value-root*root) % p == 0
    for _ in range(1, precision):
        digit = ((value - root*root) // mod) * pow(2*root, -1, p) % p
        root += digit * mod
        mod *= p
    assert (root*root - value) % mod == 0
    return root


def local_determinants(dimension):
    p = 7
    if dimension == 2:
        grid = [(i, j) for i in range(3) for j in range(3-i)]
        degree_sum = 8
    else:
        grid = [(i, 0) for i in range(4)]
        degree_sum = 6
    result = []
    for k in (1, 2, 3):
        target = degree_sum * k
        precision = target + 8
        free, mixed = [], []
        for i, j in grid:
            z, w = 2 + p**k * i, 1 + p**k * j
            y2 = 15 - 2*z*z - 3*w*w
            y = lift_square(y2, 2, p, precision)
            x = lift_square(10 - y2 - z*z - w*w, 1, p, precision)
            if dimension == 2:
                free_columns, mixed_columns = (1, z, w, z*z, z*w, w*w), (1, z, w, x, y, z*w)
            else:
                free_columns, mixed_columns = (1, z, z*z, z**3), (1, z, x, y)
            free.append([(v, 0) for v in free_columns])
            mixed.append([(v, 0) for v in mixed_columns])
        valuations = []
        for rows in (free, mixed):
            _, det = reduce_matrix(rows)
            val = 0
            while val < precision and det[0] % p**(val+1) == 0:
                val += 1
            valuations.append(val)
        assert valuations[0] == target and valuations[1] >= target
        result.append([p, k, precision, target, *valuations])
    return result


def decimal_determinant(rows):
    det = Decimal(1)
    for j in range(len(rows)):
        pivot = max(range(j, len(rows)), key=lambda i: abs(rows[i][j]))
        if j != pivot:
            rows[j], rows[pivot] = rows[pivot], rows[j]
            det = -det
        det *= rows[j][j]
        for i in range(j + 1, len(rows)):
            ratio = rows[i][j] / rows[j][j]
            for c in range(j + 1, len(rows)):
                rows[i][c] -= ratio * rows[j][c]
    return det


def real_limits():
    output = []
    with localcontext() as ctx:
        ctx.prec = 100
        two = Decimal(2)
        for d in (2, 3):
            columns = [(i, j, k, l) for i in (0, 1) for j in range(d-i+1)
                       for k in range(d-i-j+1) for l in range(d-i-j-k+1)]
            grid = [(i+2*l, j, k) for i, j, k, l in columns]
            scale = Decimal(4*d)
            limit = Decimal(1)
            for (i, j, k, l), (s, _, _) in zip(columns, grid):
                limit *= factorial(s)*factorial(j)*factorial(k) / (two**l * scale**(s+j+k))
            for t in (8, 16, 40, 80, 160, 320, 640):
                b = two**(-3*Decimal(t)/8)
                e = two**(-2*Decimal(t)/5)
                rows = []
                for s, j0, k0 in grid:
                    x, y, z = s/scale, j0/scale, k0/scale
                    transverse = y*y + z*z
                    u = (x*x + (e/b)**2 * transverse) / (1 + (1-b*b*x*x-e*e*transverse).sqrt())
                    row = []
                    for i, j, k, l in columns:
                        value = Decimal(1)
                        for coord, power in ((x, i), (y, j), (z, k), (u, l)):
                            if power:
                                value *= coord**power
                        row.append(value)
                    rows.append(row)
                ratio = decimal_determinant(rows) / limit
                assert ratio != 0
                output.append([d, t, format(limit, ".12E"), format(ratio, ".16f")])
    return output


if __name__ == "__main__":
    shell = cliffords()
    phases, arch = [], []
    for t in range(9):
        radius = checked_shell(shell, t)
        if t == 1:
            midpoint = (0, -sqrt(2-sqrt(2)), sqrt(2+sqrt(2)))
            witness = phase_cells(shell, t, radius, midpoint)
            assert witness[6] >= 2 and witness[9] >= 128
            phases.append(witness)
        if t in (2, 4, 6, 8):
            for centre in [(0, 0, 1), (1, 1, 1), (1, 2, 3)]:
                phases.append(phase_cells(shell, t, radius, centre))
        if t in (4, 8):
            for b, e in [(F(1, 2), F(1, 4)), (F(1, 2), F(1, 2)), (F(3, 4), F(1, 2))]:
                arch.append(archimedean(shell, t, b, e))
        if t < 8:
            shell = next_shell(shell, t)
    result = {
        "t,axis,signed_shell,I,F_per_I,J_per_I,states,signed_mass,F_fourth,I_second,max_J,max_K_rank,chosen_H_sum,chosen_H_second":
            phases,
        "t,B,e,rows,rank,delta_0_1,norm_delta,first_Hadamard_bound,second_Hadamard_bound": arch,
        "p,k,precision,kE2,v_free,v_mixed": local_determinants(2),
        "p,k,precision,kE1,v_free,v_mixed": local_determinants(1),
        "d,t,real_limit_det,scaled_det_over_limit": real_limits()
    }
    print(json.dumps({"[NUMERICAL]": result}, indent=2))
