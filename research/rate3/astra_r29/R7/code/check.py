from collections import Counter
from fractions import Fraction as F
from functools import cmp_to_key
from itertools import product
from math import ceil, comb, floor, isqrt, lcm, prod
import json


def table(columns, rows):
    return {"columns": columns.split(), "rows": rows}


def h(d):
    return sum((a + 1) ** 2 for a in range(d + 1))


def energy(n, dim):
    value = degree = 0
    while n:
        take = min(n, comb(degree + dim - 1, dim - 1))
        value += take * degree
        n -= take
        degree += 1
    return value


def filtered_basis(d):
    return [(l, i, j, k) for i in range(2) for l in range(d - i + 1)
            for j in range(d - i - l + 1) for k in range(d - i - l - j + 1)]


def counts():
    bases, blocks, projections = [], [], []
    for d in (1, 2, 3, 4, 6, 10, 20):
        mon = filtered_basis(d)
        L, I, J, K = map(sum, zip(*mon))
        S = L + I + J + K
        assert len(mon) == h(d)
        assert I == comb(d + 2, 3) and 2 * L == (d + 1) * I and L == J == K
        assert S == sum(r * (r + 1) ** 2 for r in range(d + 1))
        bases.append([d, len(mon), I, L, S, energy(h(d), 3), F(d - 1, 20 * (d + 2))])
        for j in (1, 2, 3, 5):
            n = h(d) - h(d - j)
            target = sum(a * (a + 1) ** 2 for a in range(max(0, d - j + 1), d + 1))
            E = energy(n, 2)
            if j >= 2:
                assert E >= d * n >= target
            blocks.append([d, j, n, E, target, E - target])
        for m in (4, 6):
            cols = [(i, j, l) for l in range(min(d + 1, m))
                    for i in range(d - l + 1) for j in range(d - l - i + 1)]
            sums = list(map(sum, zip(*cols)))
            assert sums[0] == sums[1] == sum(comb(d - l + 2, 3) for l in range(min(d + 1, m)))
            projections.append([d, m, len(cols), *sums, energy(len(cols), 2)])
    return (table("d h I L S E3 eta_d", bases),
            table("r j n E2 layer_sum E2_minus_layer_sum", blocks),
            table("d m n sum_i sum_j sum_l E2", projections))


def exponents():
    b0, end = F(1, 20), F(28, 335)
    model, meshes, prefix = [], [], []
    for eta in (b0, F(1, 12), end, F(1, 10), F(2, 15)):
        delta = eta - b0
        k = F(2, 3) * delta
        X = (14 * k + 3 * eta) / 9
        u, v = (3 * eta - X) / 2, X / 2
        A, B = 2 * k, 7 * k / 4 + 9 * eta / 32
        assert X == 2 * k + (u - k) / 4 and u >= v >= k
        assert X - 3 * eta / 4 == (67 * eta - 112 * b0) / 108
        model.append([eta, k, u, v, X, A, B, 3 * eta / 4 - max(A, B)])
    for eta in (F(1, 18), F(1, 13), F(1, 12), end):
        step = F(1, 100000)
        a0 = b0 - step
        L = ceil((eta - a0) / step)
        max_discard = max_d = 0
        prev = a0
        for l in range(1, L + 1):
            a = a0 + F(l, L) * (eta - a0)
            delta = a - b0
            k = F(2, 3) * max(delta, 0) + step
            z = max(2 * k, 7 * k / 4 + 9 * eta / 32) + step
            d = max(1, 1 + floor((2 * delta + 3 * b0 - 5 * k / 2) / (3 * k / 2 - delta)))
            assert k * (3 * d + 5) / 2 > (d + 2) * delta + 3 * b0
            max_d = max(d, max_d)
            max_discard = max(max_discard, eta - prev + z)
            prev = a
        assert (max_discard < 3 * eta / 4) == (eta < end)
        meshes.append([eta, step, L, max_d, max_discard, 3 * eta / 4 - max_discard])
    for d, k in product((2, 6, 16), (F(0), F(1, 40), F(1, 10))):
        threshold = F(d - 1, 20 * (d + 2)) + F(3 * d + 5, 4 * (d + 2)) * k
        sup = b0 + 3 * k / 4
        assert sup - threshold == (3 * b0 + k / 4) / (d + 2)
        prefix.append([d, k, threshold, sup, F(1, 80) - 5 * k / 16])
    tau = end / 4
    v, beta = F(2, 5) - tau, F(5, 2) * (1 + tau)
    assert (v, beta) == (F(127, 335), F(171, 67))
    return (table("eta k0 u v X branch1 branch2 gap", model),
            table("eta mesh levels d_uniform max_discard gap", meshes),
            table("D kappa threshold supremum saving_upper", prefix),
            table("eta_star tau cap beta", [[end, tau, v, beta]]))


def section_exponents():
    rows = []
    for eta in (F(1, 20), F(1, 12), F(28, 335), F(13, 100)):
        a = F(2, 5)
        best = {2: None, 4: None}
        for i, j in product(range(13), repeat=2):
            xi = eta * i / 12
            z = eta * (F(3, 4) + F(j, 48))
            gmin = max(F(0), F(1, 10) - 3 * (xi - z))
            gmax = a - 2 * xi
            if gmin > gmax:
                continue
            for g in {gmin, gmax, max(gmin, min(gmax, a - xi - eta))}:
                b = max(F(0), a - g - xi - eta)
                for rank, value in ((2, g + 4 * (xi - z) + b + z),
                                    (4, 2 * g - a + 12 * (xi - z) + b + z)):
                    assert value <= a - eta / 4
                    if best[rank] is None or value > best[rank][0]:
                        best[rank] = (value, xi, z, g)
        for rank in (2, 4):
            rows.append([eta, rank, *best[rank], a - eta / 4])
    return table("eta rank max_exponent xi z g target", rows)


def det_int(rows):
    n = len(rows)
    a = [row[:] for row in rows]
    sign, pivot_old = 1, 1
    for col in range(n - 1):
        pivot_row = next((i for i in range(col, n) if a[i][col]), None)
        if pivot_row is None:
            return 0
        if pivot_row != col:
            a[col], a[pivot_row] = a[pivot_row], a[col]
            sign *= -1
        pivot = a[col][col]
        for i in range(col + 1, n):
            left = a[i][col]
            for j in range(col + 1, n):
                a[i][j], rem = divmod(pivot * a[i][j] - left * a[col][j], pivot_old)
                assert rem == 0
            a[i][col] = 0
        pivot_old = pivot
    return sign * a[-1][-1]


def det_rational(rows):
    den = [lcm(*(x.denominator for x in row)) for row in rows]
    return F(det_int([[int(x * d) for x in row] for row, d in zip(rows, den)]), prod(den))


def real_columns():
    rows = []
    for d in (1, 2, 3):
        cols = filtered_basis(d)
        samples = [(x, y, z) for y in range(d + 1) for z in range(d - y + 1)
                   for x in range(2 * (d - y - z) + 1)]
        leading = det_int([[2 ** (l + i + j + k) * x ** (2 * l + i) * y ** j * z ** k
                            for l, i, j, k in cols] for x, y, z in samples])
        assert leading
        for t in (60, 120):
            e, B = F(1, 2 ** (2 * t // 5)), F(1, 2 ** (19 * t // 60))
            matrix = []
            for x, y, z in samples:
                rho = (B * x) ** 2 + e * e * (y * y + z * z)
                factor = 2 / (1 + rho)
                scaled = [factor * rho / (B * B), factor * x, factor * y, factor * z]
                matrix.append([prod(w ** power for w, power in zip(scaled, col)) for col in cols])
            ratio = det_rational(matrix) / leading
            assert abs(ratio - 1) < F(1, 1000)
            I = comb(d + 2, 3)
            arch = I * ((d + 2) * F(1, 12) - F(d - 1, 20))
            local = F(1, 45) * sum(r * (r + 1) ** 2 for r in range(d + 1))
            assert arch - local == I * (F(1, 90) + F(3, 20))
            rows.append([d, t, arch, local, arch - local, floor(2 ** 60 * ratio)])
    return table("d t two_place_exponent local_exponent excess floor_2pow60_ratio", rows)


def valuation(n, p):
    assert n
    result = 0
    while n % p == 0:
        result += 1
        n //= p
    return result


def matrix_checks():
    flags, triangles, prefixes = [], [], []
    for d in (1, 2, 3, 4):
        cols = filtered_basis(d)
        indices = [(r, i, j) for r in range(d + 1) for i in range(r + 1) for j in range(r + 1)]
        real_rows = []
        for a in range(d + 1):
            r = d - a
            for z in range(r + 1):
                for x in range(2 * (r - z) + 1):
                    real_rows.append([x ** (2 * l + i) * a ** j * z ** k for l, i, j, k in cols])
        limit = det_int(real_rows)
        assert limit
        for k in (1, 2):
            p = 7
            rows = []
            for a in range(d + 1):
                r = d - a
                for i, j in product(range(r + 1), repeat=2):
                    U, V = 1 + p ** k * i, 2 + p ** k * j
                    D = U * V + a * a
                    rows.append([a ** (d - s) * U ** max(b - c, 0) * V ** max(c - b, 0)
                                 * D ** min(b, c) for s, b, c in indices])
            order = valuation(det_int(rows), p)
            expected = k * sum(r * (r + 1) ** 2 for r in range(d + 1))
            assert order == expected
            flags.append([d, len(rows), p, k, order, expected, abs(limit)])
    for n, k in product((5, 9, 13, 25), (1, 2)):
        p = 11
        inds = [(i, s - i) for s in range(n) for i in range(s + 1)][:n]
        rows = [[(p ** k * u) ** i * (p ** k * v) ** j for i, j in inds] for u, v in inds]
        order = valuation(det_int(rows), p)
        assert order == k * energy(n, 2)
        triangles.append([n, p, k, energy(n, 2), order])
    for d in (1, 2, 3):
        cols = [(r, i, j) for r in range(d + 1) for i in range(r + 1) for j in range(r + 1)]
        samples = [(1 + 2 * s, x, y) for x, y in product(range(d + 1), repeat=2)
                   for s in range(d - max(x, y) + 1)]
        def normalized(H):
            return det_int([[s ** (d + r - 2 * min(i, j)) * x ** max(i - j, 0)
                             * y ** max(j - i, 0) * (s * s * x * y + H) ** min(i, j)
                             for r, i, j in cols] for s, x, y in samples])
        limit = 2 * valuation(normalized(0), 2)
        for k, t in ((2, 16), (4, 32), (10, 64)):
            order = 2 * valuation(normalized(2 ** ((t - k) // 2)), 2)
            lower = k * sum(j for r, i, j in cols)
            assert order == limit
            prefixes.append([d, k, t, lower, lower + order, limit])
    return (table("d h p k v_det kS abs_real_limit_det", flags),
            table("n p k E2 v_det", triangles),
            table("D k t kS_over_2 v_pi v_pi_normalized_limit", prefixes))


def sign(x):
    return (x > 0) - (x < 0)


def surd_sign(a, b):
    if not a or not b or sign(a) == sign(b):
        return sign(a) or sign(b)
    return sign(a) * sign(a * a - 2 * b * b)


def compare(x, y):
    return surd_sign(x[0] - y[0], x[1] - y[1])


def mul(x, y):
    a, b = x
    c, d = y
    return a * c + 2 * b * d, a * d + b * c


def rank_q(rows):
    if not rows:
        return 0
    a = [list(map(F, row)) for row in rows]
    rank = 0
    for col in range(len(a[0])):
        i = next((i for i in range(rank, len(a)) if a[i][col]), None)
        if i is None:
            continue
        a[rank], a[i] = a[i], a[rank]
        for j in range(rank + 1, len(a)):
            ratio = a[j][col] / a[rank][col]
            a[j] = [u - ratio * v for u, v in zip(a[j], a[rank])]
        rank += 1
    return rank


def interpolation():
    rows = []
    for kind in (1, 2):
        cols = [(i, j, k, l) for i, j, k, l in product(range(kind + 1), repeat=4)
                if i + j + k + l <= kind and not (i and j)]
        samples = []
        for u, v in product(range(11), range(5)):
            y = 3 if kind == 1 else u * u
            samples.append((u, v, u * v + y * y, y))
        matrix = [[prod(a ** b for a, b in zip(pt, col)) for col in cols] for pt in samples]
        g = [int(col == (0, 0, 0, 1)) - (3 * int(col == (0, 0, 0, 0)) if kind == 1
             else int(col == (2, 0, 0, 0))) for col in cols]
        assert all(sum(a * b for a, b in zip(row, g)) == 0 for row in matrix)
        independent = []
        for row in matrix:
            if rank_q(independent + [row]) > len(independent):
                independent.append(row)
        assert len(independent) == h(kind) - 1
        minors = [(-1) ** j * det_int([row[:j] + row[j + 1:] for row in independent])
                  for j in range(len(cols))]
        j = cols.index((0, 0, 0, 1))
        assert minors[j] and minors == [minors[j] * b for b in g]
        rows.append([kind, len(samples), len(cols), len(independent), abs(minors[j]), cols, g])
    return table("j points columns rank abs_free_minor monomials_B_C_D_Y primitive_kernel", rows)


def prime_choice():
    d = 3
    scale = [2, 3, 5, 1]
    indices = [(l, i, j) for l in range(d + 1) for i in range(d - l + 1)
               for j in range(d - l + 1)]
    lookup = {idx: pos for pos, idx in enumerate(indices)}
    change, poly, diagonal = [], [1], 1
    for l in range(d + 1):
        disc = det_int([[-2 * l * l, 0, 0, 1], [0, 0, -1, 0], [0, -1, 0, 0], [1, 0, 0, 0]])
        assert disc == 1
        for i, j in product(range(d - l + 1), repeat=2):
            row = [0] * len(indices)
            for degree, coeff in enumerate(poly):
                row[lookup[degree, i, j]] = coeff
            change.append(row)
        diagonal *= poly[-1] ** (d - l + 1) ** 2
        enlarged = [0] * (len(poly) + 1)
        for degree, coeff in enumerate(poly):
            enlarged[degree] -= scale[l] * l * coeff
            enlarged[degree + 1] += scale[l] * coeff
        poly = enlarged
    det = det_int(change)
    assert det == diagonal
    exclusions = 2 * det ** 2 * prod(scale) ** 2
    norms = [4 * (a * a - 2 * b * b) if a or b else 1 for a, b in product(range(7), repeat=2)]
    rows = []
    for p in (2, 3, 5, 7):
        good = sum(n % p != 0 for n in norms)
        rows.append([d, det, p, int(exclusions % p == 0), len(norms), good])
    assert rows[-1][-3:] == [0, 49, 37]
    return table("d basis_det p excluded_common points good_minor_norm", rows)


def scalar_candidates(X, Y):
    bound = ceil((X + Y) / 2)
    for b in range(-bound, bound + 1):
        root = isqrt(2 * b * b)
        base = root if b >= 0 else -root - 1
        for a in range(base - ceil(Y), base + ceil(Y) + 2):
            if min(surd_sign(X - a, -b), surd_sign(X + a, b),
                   surd_sign(Y - a, b), surd_sign(Y + a, -b)) >= 0:
                yield (a, b)


def block_minima(gram, min_width, R):
    dim = len(gram)
    scale = lcm(*(x.denominator for row in gram for x in row))
    metric = [[int(x * scale) for x in row] for row in gram]
    radius = 2
    while True:
        scalars = list(scalar_candidates(radius / min_width, F(radius, R)))
        vectors = []
        for v in product(scalars, repeat=dim):
            if not any(a or b for a, b in v):
                continue
            A = B = 0
            for i, j in product(range(dim), repeat=2):
                c, d = mul(v[i], v[j])
                other = scale * R * R if i == j else 0
                A += (metric[i][j] + other) * c
                B += (metric[i][j] - other) * d
            if surd_sign(A - radius * radius * scale, B) <= 0:
                vectors.append(((A, B), v))
        vectors.sort(key=cmp_to_key(lambda p, q: compare(p[0], q[0])))
        real, over_k, rbasis, kbasis = [], [], [], []
        for (a, b), v in vectors:
            row = [c for pair in v for c in pair]
            if len(real) < 2 * dim and rank_q(rbasis + [row]) > len(real):
                rbasis.append(row)
                real.append((F(a, scale), F(b, scale)))
            if not kbasis or (dim == 2 and len(kbasis) == 1 and
                              mul(kbasis[0][0], v[1]) != mul(kbasis[0][1], v[0])):
                kbasis.append(v)
                over_k.append((F(a, scale), F(b, scale)))
            if len(real) == 2 * dim and len(over_k) == dim:
                return real, over_k
        radius *= 2


def lattices():
    rows = []
    for eta, c, s in ((F(1, 10), F(1), F(0)), (F(1, 5), F(1), F(0)),
                      (F(1, 5), F(3, 5), F(4, 5))):
        t, R = 20, 32
        e = F(1, 2 ** 8)
        B = e * 2 ** int(t * eta)
        w = [R * B * B, R * B, R * e, R * e]
        rot = [[c, s, 0, 0], [-s, c, 0, 0], [0, 0, c, s], [0, 0, -s, c]]
        embed = [[w[i] * rot[i][j % 4] for j in range(8)] for i in range(4)]
        embed += [[F(R if j == i else -R if j == i + 4 else 0) for j in range(8)] for i in range(4)]
        # Columns 4,...,7 have a common factor sqrt(2).
        covol = 4 * abs(det_rational(embed))
        assert covol == 64 * 2 ** int(3 * eta * t)
        blocks = [([[u * u]], u) for u in w]
        if s:
            off = (w[0] ** 2 - w[1] ** 2) * c * s
            gram = [[w[0] ** 2 * c * c + w[1] ** 2 * s * s, off],
                    [off, w[0] ** 2 * s * s + w[1] ** 2 * c * c]]
            blocks = [(gram, min(w[:2])), *blocks[2:]]
        real, over_k = [], []
        for gram, min_width in blocks:
            br, bk = block_minima(gram, min_width, R)
            real.extend(br)
            over_k.extend(bk)
        real.sort(key=cmp_to_key(compare))
        over_k.sort(key=cmp_to_key(compare))
        assert all(compare(x, real[2 * i]) <= 0 for i, x in enumerate(over_k))
        rows.append([t, eta, c, s, covol, real, over_k])
    return table("t eta q_scalar q_k covol real_min_sq_A_B K_min_sq_A_B", rows)


def residue_counts(p, k):
    m = p ** k
    # a+m*b represents a+b*sqrt(2) modulo p^k O.
    def minus(x, y):
        return (x % m - y % m) % m + m * ((x // m - y // m) % m)
    squares = Counter((a * a + 2 * b * b) % m + m * (2 * a * b % m)
                      for a, b in product(range(m), repeat=2))
    pairs = Counter()
    for x, nx in squares.items():
        for y, ny in squares.items():
            z = (x % m + y % m) % m + m * ((x // m + y // m) % m)
            pairs[z] += nx * ny
    plane = sum(n * pairs[minus(1, x)] for x, n in squares.items())
    shell = sum(n * pairs[minus(1, x)] for x, n in pairs.items())
    nonlinear = 0
    for x, n in squares.items():
        a, b = x % m, x // m
        xx = (a * a + 2 * b * b) % m + m * (2 * a * b % m)
        nonlinear += n * pairs[minus(minus(1, x), xx)]
    return shell, plane, nonlinear


def residues():
    rows = []
    for p in (3, 7):
        prev = None
        for k in (1, 2):
            current = residue_counts(p, k)
            if prev:
                assert current == tuple(n * p ** j for n, j in zip(prev, (6, 4, 4)))
            rows.append([p, k, *current])
            prev = current
    return table("p k sphere plane_section quartic_section", rows)


def prefix_lines():
    rows = []
    for k in range(1, 7):
        ma, mb = 2 ** ((k + 1) // 2), 2 ** (k // 2)
        ring = list(product(range(ma), range(mb)))
        units = [x for x in ring if x[0] % 2]
        def scaled(unit, x):
            a, b = mul(unit, x)
            return a % ma, b % mb
        remaining = {(x, y) for x in ring for y in ring if x[0] % 2 or y[0] % 2}
        primitive = len(remaining)
        lines = 0
        while remaining:
            x, y = next(iter(remaining))
            orbit = {(scaled(unit, x), scaled(unit, y)) for unit in units}
            assert len(orbit) == len(units) and orbit <= remaining
            remaining -= orbit
            lines += 1
        assert lines == 3 * 2 ** (k - 1)
        rows.append([k, len(ring), len(units), primitive, lines])
    return table("k ring_size units primitive lines", rows)


def rotated(point, axis, orientation):
    # The old and new denominators are 2^t and 2^(t+1).
    i, j = (axis + 1) % 3, (axis + 2) % 3
    a, b = point[i]
    c, d = point[j]
    out = list(point)
    out[axis] = tuple(2 * x for x in point[axis])
    out[i] = (2 * (b - orientation * d), a - orientation * c)
    out[j] = (2 * (orientation * b + d), orientation * a + c)
    return tuple(out)


def in_cap(point, center, t):
    normal, den = center[:3], center[3]
    A, B = (sum(n * coord[i] for n, coord in zip(normal, point)) for i in (0, 1))
    length = (2 * (den * 2 ** t - A), -2 * B)
    square = mul(length, length)
    fifth = mul(mul(square, square), length)
    return surd_sign(den ** 5 * 2 ** t - fifth[0], -fifth[1]) >= 0


def caps():
    points = {tuple((s if i == a else 0, 0) for i in range(3)) for a in range(3) for s in (-1, 1)}
    centers = ((0, 0, 1, 1), (3, 0, 4, 5), (2, 2, 1, 3))
    rows = []
    for t in range(9):
        assert len(points) == 12 * 2 ** t - 6
        rows.append([t, len(points), *(sum(in_cap(point, center, t) for point in points)
                                      for center in centers)])
        if t < 8:
            points = {rotated(point, a, s) for point in points for a in range(3) for s in (-1, 1)}
    return table("t orbit pole cap_304_over_5 cap_221_over_3", rows)


def pole_controls():
    rows = []
    for t in (8, 16, 24, 40):
        N = 2 ** t
        q0, q1 = 1, 2
        for _ in range(2, t + 1):
            q0, q1 = q1, 2 * q1 - 2 * q0
        assert q1 == isqrt(N)
        c = F(1, 2)
        binf = F(isqrt(N) * (t + 3), 2)
        tilt = 1 + c * 3 * (N // 2) / binf
        assert tilt == 1 + 3 * c * isqrt(N) / (t + 3)
        cells = 2 ** ceil(F(2 * t, 5))
        rows.append([t, c, q1, tilt, cells, F(q1 ** 4, cells ** 3), tilt ** 4 / cells ** 3])
    return table("t c scalar tilted M scalar_fourth_lower tilted_fourth_lower", rows)


def rational(x):
    if isinstance(x, F):
        return x.numerator if x.denominator == 1 else str(x)
    raise TypeError(type(x))


if __name__ == "__main__":
    bases, blocks, projections = counts()
    model, meshes, thresholds, rate = exponents()
    flags, smooth, local_prefix = matrix_checks()
    print(json.dumps(dict(bases=bases, blocks=blocks, projections=projections,
                          model=model, meshes=meshes, prefix_thresholds=thresholds, rate=rate,
                          section_exponents=section_exponents(), real_columns=real_columns(),
                          interpolation=interpolation(), prime_choice=prime_choice(),
                          flags=flags, smooth=smooth, local_prefix=local_prefix, prefix_lines=prefix_lines(),
                          lattices=lattices(), residues=residues(), caps=caps(), pole=pole_controls()),
                     default=rational, indent=1))
