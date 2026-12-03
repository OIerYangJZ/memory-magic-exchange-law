from collections import Counter, defaultdict
from fractions import Fraction as F
from functools import cmp_to_key
from itertools import combinations, product
from math import ceil, isqrt
import json


# (a,b) = a + b sqrt(2).
ZERO, ONE = (0, 0), (1, 0)


def add(x, y):
    return x[0] + y[0], x[1] + y[1]


def sub(x, y):
    return x[0] - y[0], x[1] - y[1]


def scale(x, c):
    return x[0] * c, x[1] * c


def mul(x, y):
    return x[0] * y[0] + 2 * x[1] * y[1], x[0] * y[1] + x[1] * y[0]


def power(x, n):
    v = ONE
    while n:
        if n % 2:
            v = mul(v, x)
        x = mul(x, x)
        n //= 2
    return v


def div(x, y):
    z = mul(x, (y[0], -y[1]))
    norm = y[0]**2 - 2 * y[1]**2
    return F(z[0]) / norm, F(z[1]) / norm


def sgn(x):
    a, b = x
    if b == 0 or a * b >= 0:
        return (a + b > 0) - (a + b < 0)
    comp = a * a - 2 * b * b
    return ((a > 0) - (a < 0)) * ((comp > 0) - (comp < 0))


def norm2(x):
    return x[0]**2 - 2 * x[1]**2


def det(entries):
    a = [row[:] for row in entries]
    value = ONE
    for i in range(len(a)):
        pivot = next((j for j in range(i, len(a)) if a[j][i] != ZERO), None)
        if pivot is None:
            return ZERO
        if i != pivot:
            a[i], a[pivot] = a[pivot], a[i]
            value = scale(value, -1)
        value = mul(value, a[i][i])
        for j in range(i + 1, len(a)):
            if a[j][i] != ZERO:
                ratio = div(a[j][i], a[i][i])
                for k in range(i + 1, len(a)):
                    a[j][k] = sub(a[j][k], mul(ratio, a[i][k]))
    return value


def ordered_pair_lengths(w, r):
    def length2(a, b):
        return (w*w + r*r) * (a*a + 2*b*b), 2 * (w*w - r*r) * a*b

    compare = lambda x, y: sgn(sub(x, y))
    unit_sizes = [length2(*power((1, 1), j)) for j in range(10)]
    bound = scale(min(unit_sizes, key=cmp_to_key(compare)), 2)
    lower = F(141421356237309504880, 10**20)
    upper = lower + F(1, 10**20)
    assert lower**2 < 2 < upper**2
    upper_bound = bound[0] + bound[1] * (upper if bound[1] >= 0 else lower)
    length_limit = F(1 + isqrt(ceil(upper_bound * 1024**2)), 1024)
    limit = int(length_limit * (1 / w + 1 / r) / 2)
    candidates = []
    for a in range(limit + 1):
        for b in range(-limit, limit + 1):
            if a == 0 and b <= 0:
                continue
            z = length2(a, b)
            if compare(z, bound) <= 0:
                candidates.append((z, (a, b)))
    candidates.sort(key=cmp_to_key(lambda x, y: compare(x[0], y[0])))
    first, (a, b) = candidates[0]
    second, (c, d) = next((z, (c, d)) for z, (c, d) in candidates if a*d != b*c)
    return (first, second), ((a, b), (c, d)), limit


def lattice_checks():
    rows = []
    hadamard = [(1, 1, 1, 1), (1, -1, 1, -1), (1, 1, -1, -1), (1, -1, -1, 1)]
    for r, e, lam in [(F(2), F(1, 3), F(7, 20)), (F(4), F(1, 9), F(1, 8)), (F(8), F(1, 32), F(1, 24)),
                       (F(4), F(1, 14), F(1, 5))]:
        weights = [r * lam**2, r * lam, r * e, r * e]
        covol = 64 * r**8 * lam**3 * e**2
        dets = []
        for rotated in (False, True):
            basis = [[ZERO for _ in range(8)] for _ in range(8)]
            for i, w in enumerate(weights):
                for j in range(4):
                    z = w * (F(hadamard[i][j], 2) if rotated else int(i == j))
                    basis[i][2*j] = (z, 0)
                    basis[i][2*j + 1] = (0, z)
                basis[4 + i][2*i] = (r, 0)
                basis[4 + i][2*i + 1] = (0, -r)
            d = det(basis)
            assert d[1] == 0 and abs(d[0]) == covol
            dets.append(d[0])
        data = [ordered_pair_lengths(w, r) for w in weights]
        key = cmp_to_key(lambda x, y: sgn(sub(x, y)))
        b2 = sorted([entry for lengths, _, _ in data for entry in lengths], key=key)
        m2 = sorted([lengths[0] for lengths, _, _ in data], key=key)
        prod_b2 = prod_m2 = ONE
        for size in b2:
            prod_b2 = mul(prod_b2, size)
        for j, size in enumerate(m2):
            assert sgn(sub(b2[2*j], size)) >= 0
            prod_m2 = mul(prod_m2, size)
        assert sgn(sub(prod_b2, mul(prod_m2, prod_m2))) >= 0
        assert sgn(sub(((F(6144, 81) * covol)**2, 0), prod_b2)) >= 0
        rows.append([r, e, lam, weights, covol, dets, [d[1] for d in data],
                     [d[2] for d in data], b2, m2])
    return tbl("R e lambda W covol det_Id_H block_vectors enumeration_limits b_squared m_squared", rows)


def canonical_state(d, v):
    while d and all(a % 2 == 0 for a, _ in v):
        v = tuple((b, a // 2) for a, b in v)
        d -= 1
    return d, tuple(v)


def turn(state, i, eps):
    d, v = state
    j, k = (i + 1) % 3, (i + 2) % 3
    out = list(v)
    out[i] = (2 * v[i][1], v[i][0])
    out[j] = sub(v[j], scale(v[k], eps))
    out[k] = add(scale(v[j], eps), v[k])
    return canonical_state(d + 1, out)


def states_by_depth(last):
    states = {(0, tuple((eps * int(l == i), 0) for l in range(3)))
              for i, eps in product(range(3), (-1, 1))}
    result = [states]
    for _ in range(last):
        states = {turn(v, i, eps) for v in states for i, eps in product(range(3), (-1, 1))}
        result.append(states)
    return result


def shell(t):
    base = 2**(t // 2)
    a, b = (4 * base, 0) if t % 2 == 0 else (8 * base, 4 * base)
    scalars = [(i, j) for i in range(-isqrt(a), isqrt(a) + 1)
               for j in range(-isqrt((a-i*i)//2), isqrt((a-i*i)//2) + 1)]
    pairs = defaultdict(list)
    for x, y in product(scalars, repeat=2):
        k, l = add(mul(x, x), mul(y, y))
        if k <= a:
            pairs[k, l].append((x, y))
    rows = []
    for (k, l), left in pairs.items():
        for (s, x), (y, z) in product(left, pairs.get((a-k, b-l), ())):
            if (x[0] - z[0]) % 2 or (y[0] - z[0]) % 2:
                continue
            if any((s[i] - x[i] - y[i] + z[i]) % 2 for i in range(2)):
                continue
            rows.append((s, x, y, z))
    return (a, b), rows


def hopf(v, denominator):
    s, x, y, z = v
    nums = (scale(add(mul(x, z), mul(s, y)), 2),
            scale(sub(mul(y, z), mul(s, x)), 2),
            sub(add(mul(s, s), mul(z, z)), add(mul(x, x), mul(y, y))))
    d = norm2(denominator)
    assert d > 0 and d & (d - 1) == 0
    conjugate = denominator[0], -denominator[1]
    return canonical_state(2 * (d.bit_length() - 1), tuple(mul(v, conjugate) for v in nums))


def integer_denominator(state):
    d, coords = state
    scale_up = (0, 1) if d % 2 else ONE
    return 2**((d+1)//2), tuple(mul(x, scale_up) for x in coords)


def in_cap(state, center, a, t):
    den, v = integer_denominator(state)
    x, y, z, d = center
    den *= d
    dot = add(add(scale(v[0], x), scale(v[1], y)), scale(v[2], z))
    sqdist_num = scale(sub((den, 0), dot), 2)
    assert sgn(sqdist_num) >= 0
    p, q = a.numerator, a.denominator
    return sgn(sub((den**q, 0), scale(power(sqdist_num, q), 2**(2*p*t)))) >= 0


def phase_bin(s, z, m):
    for quadrant, (u, v) in enumerate(((s, z), (z, scale(s, -1)),
                                       (scale(s, -1), scale(z, -1)), (scale(z, -1), s))):
        if sgn(u) > 0 and sgn(v) >= 0:
            break
    else:
        raise ValueError((s, z))
    second = int(sgn(sub(v, u)) >= 0)
    if second:
        u, v = add(u, v), sub(v, u)
    lo, hi = 0, m
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if sgn(sub(scale(v, m), scale(u, mid))) >= 0:
            lo = mid
        else:
            hi = mid
    return (2 * quadrant + second) * m + lo


def dyadic_ceil(exponent):
    m = 1
    while m**exponent.denominator < 2**exponent.numerator:
        m += 1
    return m


def shell_checks(states):
    shell_rows, caps, packets, dets = [], [], [], []
    centers = [(0, 0, 1, 1), (2, 1, 2, 3), (0, 3, 4, 5)]
    for t, group in enumerate(states):
        den, rows = shell(t)
        fibres = defaultdict(list)
        for v in rows:
            fibres[hopf(v, den)].append(v)
        assert group == fibres.keys()
        sizes = list(map(len, fibres.values()))
        assert min(sizes) == max(sizes) == 8
        assert len(group) == 6 * (2**(t+1) - 1)
        shell_rows.append([t, *den, len(rows), len(group), min(sizes), max(sizes)])
        for a, c in product((F(3, 8), F(2, 5), F(4, 9)), centers):
            point_count = sum(in_cap(v, c, a, t) for v in group)
            caps.append([t, a, *c, point_count, 8 * point_count])
        for a, xi in ((F(5, 3), F(2, 15)), (F(15, 8), F(2, 3))):
            m = dyadic_ceil((a - xi) * t / 4)
            counts = defaultdict(lambda: [Counter(), Counter()])
            inside = [v for key, vs in fibres.items() if in_cap(key, centers[0], a / 4, t) for v in vs]
            for s, x, y, z in inside:
                sector = phase_bin(s, z, m)
                large = int(sgn(sub(scale(mul(s, s), 4), scale(den, 3))) < 0)
                counts[sector][large][s] += 1
            chosen = [sum(max(c[i].values(), default=0) for c in counts.values()) for i in (0, 1)]
            max_packet = max(sum(sum(k.values()) for k in c) for c in counts.values())
            packets.append([t, a, xi, 8*m, len(counts), len(inside), max_packet, *chosen])
        if t in (0, 2, 4):
            determinants = evaluation_minor(rows)
            dets.append([t, *determinants])
    return {"shells": tbl("t den_A den_B signed states min_fibre max_fibre", shell_rows),
            "caps": tbl("t a x y z denominator states signed", caps),
            "packets": tbl("t A xi sectors occupied signed max_packet sum_small_max sum_large_max", packets),
            "full_shell_minors": tbl("t rank determinant norm", dets)}


def evaluation_minor(rows):
    exps = sorted((i, j, k, l) for i, j, k, l in product(range(3), range(2), range(3), range(3))
                  if i + j + k + l <= 2)
    basis, selected = [], []
    for z in rows:
        row = []
        for exponent in exps:
            v = ONE
            for x, n in zip(z, exponent):
                v = mul(v, power(x, n))
            row.append(v)
        reduced = row[:]
        for col, existing in basis:
            if reduced[col] != ZERO:
                ratio = reduced[col]
                reduced = [sub(x, mul(ratio, y)) for x, y in zip(reduced, existing)]
        pivot = next((j for j, x in enumerate(reduced) if x != ZERO), None)
        if pivot is not None:
            basis.append((pivot, [div(x, reduced[pivot]) for x in reduced]))
            selected.append(row)
            if len(basis) == len(exps):
                break
    assert len(basis) == len(exps) == 14
    d = det(selected)
    assert d != ZERO and all(F(x).denominator == 1 for x in d)
    return len(basis), d, norm2(d)


def full_rank_packet():
    r, e, lam = F(2), F(1, 3), F(7, 20)
    den, shell_rows = shell(4)
    z0 = ((4, 0), ZERO, ZERO, ZERO)
    rows = []
    for s, x, y, z in shell_rows:
        if sgn(s) <= 0 or sgn(sub(scale(mul(s, s), lam**2), mul(z, z))) < 0:
            continue
        if sgn(sub(scale(den, e**2), scale(add(mul(x, x), mul(y, y)), 4))) < 0:
            continue
        assert mul(x, x) == mul(y, y)
        rows.append((s, x, y, z))
    differences = [[sub(x, base) for x, base in zip(row, z0)] for row in rows if row != z0]
    minor = next(value for subrows in combinations(differences, 4) if (value := det(subrows)) != ZERO)
    weights = (r*lam**2, r*lam, r*e, r*e)
    bounds = []
    key = cmp_to_key(lambda x, y: sgn(sub(x, y)))
    for i, w in zip((0, 3, 1, 2), weights):
        sizes, vectors, _ = ordered_pair_lengths(w, r)
        entries = [mul(vectors[0], row[i]) for row in differences]
        both = [u for x in entries for u in (x, (x[0], -x[1]))]
        maximum = max([scale(x, sgn(x)) for x in both], key=key)
        assert sgn(sub(scale(sizes[0], 16), mul(maximum, maximum))) >= 0
        bounds.append(maximum)
    determinant_factor = r**340 * lam**120 * e**100
    assert len(rows) == 9 and determinant_factor < 1
    return tbl("t R e lambda points affine_rank minor norm_minor widths_max determinant_factor_D4",
               [[4, r, e, lam, len(rows), 4, minor, norm2(minor), bounds, determinant_factor]])


def dot(u, v):
    return add(add(mul(u[0], v[0]), mul(u[1], v[1])), mul(u[2], v[2]))


def cross(u, v):
    return tuple(sub(mul(u[(i+1) % 3], v[(i+2) % 3]), mul(u[(i+2) % 3], v[(i+1) % 3]))
                 for i in range(3))


def max_cap(states, r2):
    h, H = (1 - r2 / 2).as_integer_ratio()
    points = [integer_denominator(s) for s in sorted(states)]
    D = max(den for den, _ in points)
    v = [tuple(scale(x, D // den) for x in coords) for den, coords in points]
    B = D**2
    neighbors = [{i: (B, 0)} for i in range(len(v))]
    eligible = []
    for i, j in combinations(range(len(v)), 2):
        z = dot(v[i], v[j])
        plus = sub(scale(add((B, 0), z), H**2), (2 * h*h * B, 0))
        if sgn(plus) >= 0:
            neighbors[i][j] = neighbors[j][i] = z
            eligible.append((i, j, z, plus))
    maximum, witness = 1, [-1, -1, 0]
    for i, j, z, plus in eligible:
        common = neighbors[i].keys() & neighbors[j].keys()
        if len(common) <= maximum:
            continue
        axis = cross(v[i], v[j])
        minus = sub((B, 0), z)
        assert sgn(minus) > 0
        npos = nneg = 0
        for k in common:
            a = scale(sub(add(neighbors[i][k], neighbors[j][k]), add((B, 0), z)), h * D)
            b = dot(v[k], axis)
            sa, sb = sgn(a), sgn(b) if plus != ZERO else 0
            if sb == 0:
                npos += sa >= 0
                nneg += sa >= 0
            elif sa == 0:
                npos += sb > 0
                nneg += sb < 0
            else:
                cmp = sgn(sub(mul(mul(a, a), minus), mul(mul(b, b), plus)))
                npos += sa > 0 if sa == sb else sa*cmp >= 0
                nneg += sa > 0 if sa == -sb else sa*cmp >= 0
        assert min(npos, nneg) >= 2
        if max(npos, nneg) > maximum:
            maximum = max(npos, nneg)
            witness = [i, j, 1 if npos >= nneg else -1]
    return [len(eligible), maximum, *witness]


def sagitta_checks():
    rows = []
    for radius, offset, r in [(5, 3, 4), (13, 12, 5)]:
        assert radius**2 == offset**2 + r**2
        for far in (0, 1):
            params = [(F(1, 8), F(0)), (F(0), F(1, 64)), (F(1, 4), F(1, 32)),
                      (-F(1, 2), F(1, 16))]
            if far:
                params.append((F(2), F(1, 4)))
            ds = []
            for t, u in params:
                a = t*t + u*u
                d = [r * x / (1 + a) for x in (-2*a, 2*t, 2*u)]
                assert 2*r*d[0] == -sum(x*x for x in d)
                ds.append(d)
            max_d2 = max(sum(x*x for x in d) for d in ds)
            max_w2 = max(sum((v[i]*w[j] - v[j]*w[i])**2 for i, j in combinations(range(3), 2))
                         for v, w in combinations(ds, 2))
            det3 = lambda x, y, z: sum(x[i]*(y[(i+1)%3]*z[(i+2)%3] - y[(i+2)%3]*z[(i+1)%3])
                                       for i in range(3))
            max_det = max(abs(det3(*triple)) for triple in combinations(ds, 3))
            assert 4*r*r*max_det**2 <= 9*max_d2**2*max_w2 and int(max_d2 > r*r) == far
            rows.append([radius, offset, r, far, max_d2, max_w2, max_det])
    return tbl("R offset r diameter_from_base_gt_r max_d2 max_wedge2 max_abs_det", rows)


def normal_body_checks():
    scalars = [(a, b) for a in range(-2, 3) for b in range(-1, 2)
               if sgn((2 - abs(a), -abs(b))) >= 0]
    result = []
    for swap, thin in product((0, 1), (F(1, 8), F(1), F(2))):
        body = set()
        for v in product(scalars, repeat=4):
            a, b, c, d = v
            if (a[0] + b[0]) % 2 or (a[0] + c[0]) % 2:
                continue
            if any(sum(x[i] for x in v) % 2 for i in range(2)):
                continue
            long = add(mul(a, a), mul(d, d))
            short = add(mul(b, b), mul(c, c))
            conjugate_sum = add(long, short)
            if swap:
                long, short = short, long
            if (sgn(sub((4, 0), long)) >= 0 and sgn(sub((thin**2, 0), short)) >= 0 and
                    sgn(sub((4, 0), (conjugate_sum[0], -conjugate_sum[1]))) >= 0):
                body.add(v)
        basis = []
        for a, b, c, d in sorted(body):
            assert (scale(d, -1), c, scale(b, -1), a) in body
            row = [a, b, c, d]
            for j, reduced in basis:
                coef = row[j]
                row = [sub(x, mul(coef, y)) for x, y in zip(row, reduced)]
            j = next((i for i, x in enumerate(row) if x != ZERO), None)
            if j is not None:
                basis.append((j, [div(x, row[j]) for x in row]))
        assert len(basis) in (2, 4)
        result.append([swap, 2, thin, 2, len(body), len(basis)])
    return tbl("thin_core wide_radius thin_radius conjugate_radius points K_rank", result)


def tbl(columns, rows):
    return {"columns": columns.split(), "rows": rows}


def encode(x):
    if isinstance(x, F):
        return x.numerator if x.denominator == 1 else str(x)
    raise TypeError(type(x))


def main():
    states = states_by_depth(8)
    results = {"lattices": lattice_checks(), **shell_checks(states),
               "full_rank_packet": full_rank_packet(), "sagitta": sagitta_checks(),
               "normal_bodies": normal_body_checks()}
    radii = [(1, F(3, 5)), (2, F(1, 3)), (3, F(1, 6)), (4, F(1, 8)), (5, F(1, 16)), (6, F(1, 32))]
    results["max_caps"] = tbl("t r_squared eligible_pairs C i j sign",
                              [[t, r, *max_cap(states[t], r)] for t, r in radii])
    c = F(1, 2)
    results["controls"] = tbl("t c two_I rho", [[t, c, 2**(t//2), 1 + 3*c*2**(t//2)/(t+3)]
                                              for t in (8, 16, 32, 64, 128, 256)])
    print(json.dumps({"[NUMERICAL]": results}, default=encode, indent=1))


if __name__ == "__main__":
    main()
