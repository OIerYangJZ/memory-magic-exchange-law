from collections import Counter, defaultdict
from fractions import Fraction as F
from functools import cmp_to_key, lru_cache
from itertools import product
from math import factorial, isqrt
import json


# (a,b) = a + b sqrt(2); the order of the two embeddings is +,-.
zero, one = (0, 0), (1, 0)


def add(x, y):
    return (x[0]+y[0], x[1]+y[1])


def sub(x, y):
    return (x[0]-y[0], x[1]-y[1])


def scale(c, x):
    return (c*x[0], c*x[1])


def mul(x, y):
    a, b = x
    c, d = y
    return (a*c+2*b*d, a*d+b*c)


def conj(x):
    return (x[0], -x[1])


def norm(x):
    return x[0]**2-2*x[1]**2


def div(x, y):
    return scale(F(1, norm(y)), mul(x, conj(y)))


def square(x):
    return mul(x, x)


def sign(x):
    a, b = x
    if a == 0:
        return (b > 0)-(b < 0)
    if a*b >= 0:
        return (a > 0)-(a < 0)
    n = norm(x)
    return ((a > 0)-(a < 0))*((n > 0)-(n < 0))


def compare(x, y):
    return sign(sub(x, y))


def total(xs):
    result = zero
    for x in xs:
        result = add(result, x)
    return result


@lru_cache(maxsize=8192)
def power(x, d):
    if d == 0:
        return one
    half = power(x, d//2)
    value = square(half)
    return mul(x, value) if d % 2 else value


class RowBasis:
    def __init__(self):
        self.rows = {}
        self.pivots_product = one

    def append(self, row):
        row = list(row)
        for col, other in sorted(self.rows.items()):
            factor = row[col]
            if factor != zero:
                row = [sub(x, mul(factor, y)) for x, y in zip(row, other)]
        col = next((i for i, x in enumerate(row) if x != zero), None)
        if col is None:
            return False
        pivot = row[col]
        self.pivots_product = mul(self.pivots_product, pivot)
        self.rows[col] = [div(x, pivot) for x in row]
        return True


def basis_columns(z, degree):
    powers = []
    for x in z:
        p = [one]
        for _ in range(degree):
            p.append(mul(p[-1], x))
        powers.append(p)
    columns = []
    for alpha in product(range(degree+1), repeat=len(z)):
        if alpha[1] > 1 or sum(alpha) > degree:
            continue
        value = one
        for p, exp in zip(powers, alpha):
            value = mul(value, p[exp])
        columns.append(value)
    return columns


def evaluation(points, d, size):
    basis = RowBasis()
    for z in points:
        basis.append(basis_columns(z, d))
        if len(basis.rows) == size:
            break
    return [len(basis.rows), abs(norm(basis.pivots_product)) if len(basis.rows) == size else None]


def scalars(limit):
    for b in range(-isqrt(limit//2), isqrt(limit//2)+1):
        bound = isqrt(limit-2*b*b)
        for a in range(-bound, bound+1):
            yield a, b


def shell(t):
    unit = 2**(t//2)
    n = (unit, 0) if t % 2 == 0 else (2*unit, unit)
    limit = 4*n[0]
    entries = [(x, x[0]**2+2*x[1]**2, x[0]*x[1]) for x in scalars(limit)]
    pairs = defaultdict(list)
    for x, b1, c1 in entries:
        for y, b2, c2 in entries:
            if b1+b2 <= limit:
                pairs[b1+b2, c1+c2].append((x, y))
    points = []
    for (b, c), lhs in pairs.items():
        rhs = pairs.get((limit-b, 2*n[1]-c), ())
        for x0, x1 in lhs:
            for x2, x3 in rhs:
                if (x1[0]-x3[0]) % 2 or (x2[0]-x3[0]) % 2:
                    continue
                if any((x0[j]-x1[j]-x2[j]+x3[j]) % 2 for j in (0, 1)):
                    continue
                points.append((x0, x1, x2, x3))
    return n, sorted(points)


def shell_counts():
    counts, dets, scale_rows = [], [], []
    for t in (0, 1, 2, 3, 4, 5, 6, 8):
        n, points = shell(t)
        for hopf in (True, False):
            denominator = 1 if hopf else 5
            tube = [0, 0]
            sector = []
            coordinates = []
            for z in points:
                if hopf:
                    tangent = z[3]
                    transverse = add(square(z[1]), square(z[2]))
                else:
                    tangent = add(scale(3, z[1]), scale(4, z[2]))
                    transverse = add(square(sub(scale(4, z[1]), scale(3, z[2]))),
                                     scale(25, square(z[3])))
                threshold = scale(4*denominator**2, n)
                coordinates.append((z, tangent, transverse))
                if compare(scale(16, transverse), threshold) <= 0:
                    tube[0] += 1
                    if compare(scale(64, transverse), threshold) <= 0:
                        tube[1] += 1
                    if sign(tangent) >= 0 and compare(tangent, scale(denominator, z[0])) < 0:
                        sector.append(z)
            maxima = [0, 0]
            for j in range(4):
                for offset, number in Counter(z[j] for z in sector).items():
                    small = compare(square(offset), scale(3, n)) >= 0
                    index = 0 if small else 1
                    maxima[index] = max(maxima[index], number)
            plane = "H" if hopf else "G"
            counts.append([t, plane, len(points), *tube, len(sector), *maxima])
            if t in (4, 6, 8):
                for a, eta in [(F(73, 200), F(1, 400)), (F(3, 8), F(1, 64)),
                               (F(47, 121), F(6, 121)), (F(2, 5), F(1, 12))]:
                    rad, phase = 2*a, a-eta
                    rhs = power(threshold, rad.denominator)
                    tube_size = 0
                    packet = []
                    for z, tangent, transverse in coordinates:
                        lhs = scale(2**(t*rad.numerator), power(transverse, rad.denominator))
                        if compare(lhs, rhs) > 0:
                            continue
                        tube_size += 1
                        if sign(tangent) < 0 or sign(z[0]) <= 0:
                            continue
                        lhs = scale(2**(t*phase.numerator), power(tangent, phase.denominator))
                        edge = power(scale(denominator, z[0]), phase.denominator)
                        if compare(lhs, edge) < 0:
                            packet.append(z)
                    rank = evaluation(packet, 1, 5)[0]
                    scale_rows.append([t, plane, a, eta, tube_size, len(packet), rank-1])
            if t >= 4:
                omitted = 1 if hopf else 3
                section = [z[:omitted]+z[omitted+1:] for z in sector if z[omitted] == zero]
                for dim, sample, full in [(4, sector, 14), (3, section, 9)]:
                    rank1 = evaluation(sample, 1, dim+1)[0]
                    dets.append([t, plane, dim, len(sample), rank1-1,
                                 *evaluation(sample, 2, full)])
    return counts, dets, scale_rows


def quaternion(x, y):
    result = [sub(mul(x[0], y[0]), total(mul(x[i], y[i]) for i in (1, 2, 3)))]
    for i, j, k in [(1, 2, 3), (2, 3, 1), (3, 1, 2)]:
        result.append(add(add(mul(x[0], y[i]), mul(y[0], x[i])),
                          sub(mul(x[j], y[k]), mul(x[k], y[j]))))
    return tuple(result)


def projective_key(z):
    pivot = next(x for x in z if x != zero)
    return tuple(div(x, pivot) for x in z)


def word_counts():
    _, units = shell(0)
    shell_words = {projective_key(z): z for z in units}
    visited = set(shell_words)
    pole = (zero, zero, zero, one)
    parity_caps = [set(), set()]
    generators = []
    for i in (1, 2, 3):
        g = [(2, 1), zero, zero, zero]
        g[i] = (0, 1)
        generators.append(tuple(g))
    records = []
    for t in range(7):
        n = scale(2**(t//2), (2, 1) if t % 2 else one)
        nh = ng = 0
        exact_states = set()
        for z in shell_words.values():
            assert total(map(square, z)) == scale(4, n)
            transverse = add(square(z[1]), square(z[2]))
            if compare(scale(16, transverse), scale(4, n)) <= 0:
                nh += 1
                zbar = (z[0], *[scale(-1, x) for x in z[1:]])
                v = quaternion(quaternion(z, pole), zbar)
                exact_states.add(tuple(div(x, scale(4, n)) for x in v[1:]))
            angular = sub(scale(4, z[1]), scale(3, z[2]))
            transverse = add(square(angular), scale(25, square(z[3])))
            if compare(scale(16, transverse), scale(100, n)) <= 0:
                ng += 1
        parity_caps[t % 2].update(exact_states)
        records.append([t, len(shell_words), nh, ng, len(exact_states),
                        len(parity_caps[t % 2]), 36*2**t])
        if t == 6:
            break
        out = {}
        factor = scale(F(1, 2), (-1, 1) if t % 2 else one)
        for z, g in product(shell_words.values(), generators):
            new = tuple(mul(factor, x) for x in quaternion(g, z))
            assert all(F(c).denominator == 1 for pair in new for c in pair)
            new = tuple((int(x), int(y)) for x, y in new)
            key = projective_key(new)
            if key not in visited:
                out[key] = new
        visited.update(out)
        shell_words = out
    return records


def ceil_sqrt(q):
    q = F(q)
    lower = isqrt(q.numerator//q.denominator)
    return lower if lower*lower == q else lower+1


def inverse2(a):
    if len(a) == 1:
        return [[1/a[0][0]]]
    (b, c), (d, e) = a
    det = b*e-c*d
    return [[e/det, -c/det], [-d/det, b/det]]


def det_small(a):
    return a[0][0] if len(a) == 1 else a[0][0]*a[1][1]-a[0][1]*a[1][0]


def squared_length(z, a, r):
    plus = [total(scale(c, x) for c, x in zip(row, z)) for row in a]
    return add(total(map(square, plus)), scale(r*r, total(square(conj(x)) for x in z)))


def block_minima(a, r):
    a = [list(map(F, row)) for row in a]
    dim = len(a)
    units = [one]
    for _ in range(5):
        units.append(mul(units[-1], (1, 1)))
    units += [div(one, u) for u in units[1:]]
    cutoff = 0
    for j in range(dim):
        choices = []
        for unit in units:
            z = [zero]*dim
            z[j] = unit
            choices.append(scale(2, squared_length(z, a, r)))
        best = min(choices, key=cmp_to_key(compare))
        while compare((cutoff, 0), best) < 0:
            cutoff += 1
    minus_bound = ceil_sqrt(F(cutoff, r*r))
    choices = []
    for row in inverse2(a):
        plus_bound = ceil_sqrt(cutoff*sum(x*x for x in row))
        bound = (plus_bound+minus_bound)//2
        samples = []
        for x in product(range(-bound, bound+1), repeat=2):
            if compare(square(x), (plus_bound**2, 0)) <= 0 and \
                    compare(square(conj(x)), (minus_bound**2, 0)) <= 0:
                samples.append(x)
        choices.append(samples)
    vectors = []
    for z in product(*choices):
        if all(x == zero for x in z):
            continue
        length = squared_length(z, a, r)
        if compare(length, (cutoff, 0)) <= 0:
            vectors.append((length, z))
    vectors.sort(key=lambda v: cmp_to_key(compare)(v[0]))
    real, field = RowBasis(), RowBasis()
    real_min, field_min = [], []
    for length, z in vectors:
        if len(real.rows) < 2*dim and real.append([(x, 0) for pair in z for x in pair]):
            real_min.append(length)
        if len(field.rows) < dim and field.append(z):
            field_min.append(length)
    assert len(real_min) == 2*dim and len(field_min) == dim
    return real_min, field_min, cutoff, len(vectors)


def lattice(name, blocks, r):
    dim = sum(map(len, blocks))
    real, field, cutoffs, numbers = [], [], [], []
    coeff = F(r**dim)
    matrix = [[F(0)]*dim for _ in range(dim)]
    start = 0
    for block in blocks:
        m, k, cutoff, number = block_minima(block, r)
        real.extend(m)
        field.extend(k)
        cutoffs.append(cutoff)
        numbers.append(number)
        coeff *= abs(det_small(block))
        for j, row in enumerate(block):
            matrix[start+j][start:start+len(block)] = row
        start += len(block)
    real.sort(key=cmp_to_key(compare))
    field.sort(key=cmp_to_key(compare))
    basis = RowBasis()
    for j in range(dim):
        for unit in (one, (0, 1)):
            first = [scale(row[j], unit) for row in matrix]
            second = [scale(r, conj(unit)) if i == j else zero for i in range(dim)]
            assert basis.append(first+second)
    det = basis.pivots_product
    if sign(det) < 0:
        det = scale(-1, det)
    expected = (coeff, 0)
    for _ in range(dim):
        expected = mul(expected, (0, 2))
    assert det == expected
    prod = one
    for x in real:
        prod = mul(prod, x)
    ratio = div(prod, square(det))
    assert compare(ratio, ((2*dim)**(2*dim), 0)) <= 0
    assert all(compare(x, real[2*j]) <= 0 for j, x in enumerate(field))
    return [name, r, det, real, field, ratio, cutoffs, numbers]


def lattices():
    r = 4
    B, e = F(1, 4), F(1, 8)
    tangent, transverse = r*B, r*e
    pair = [[3*tangent/5, 4*tangent/5], [-4*transverse/5, 3*transverse/5]]
    return [
        lattice("packet_H", [[[r*B**2]], [[tangent]], [[transverse]], [[transverse]]], r),
        lattice("packet_G", [[[r*B**2]], pair, [[transverse]]], r),
        lattice("ball", [[[r*e**2]], [[transverse]], [[transverse]], [[transverse]]], r),
        lattice("section", [[[F(4, 5)*r*e**2]], [[r*e]], [[r*e]]], r),
    ]


def projected_lattices():
    # The coordinates in the two blocks are (a0,b1) and (a1,b0)
    # for the O-coefficients a0+a1*sqrt(2), b0+b1*sqrt(2).
    data = []
    for name, pairs in [
            ("M", [(1, 1, 3), (2, 1, F(3, 2))]),
            ("M_dual", [(6, -4, 8), (12, -4, 4)])]:
        minima = []
        det = F(1)
        for a, b, c in pairs:
            minor = a*c-b*b
            det *= minor
            cutoff = max(a, c)
            hi = ceil_sqrt(F(cutoff*c, minor))
            hj = ceil_sqrt(F(cutoff*a, minor))
            vectors = []
            for i, j in product(range(-hi, hi+1), range(-hj, hj+1)):
                value = a*i*i+2*b*i*j+c*j*j
                if 0 < value <= cutoff:
                    vectors.append((value, i, j))
            basis = RowBasis()
            for value, i, j in sorted(vectors):
                if basis.append([(i, 0), (j, 0)]):
                    minima.append(value)
            assert len(basis.rows) == 2
        covol = ceil_sqrt(det)
        assert covol*covol == det
        data.append([name, det, covol, sorted(minima)])
    assert data[0][2]*data[1][2] == 8**2
    return data


def valuation(x, p):
    value_in_field = F(x)
    assert value_in_field and value_in_field.denominator == 1
    x = abs(value_in_field.numerator)
    value = 0
    while x % p == 0:
        x //= p
        value += 1
    return value


def segre():
    rows = []
    for p, k, d in product((3, 7), (1, 2), (1, 2, 3, 4)):
        basis = RowBasis()
        powers = list(product(range(d+1), repeat=2))
        for i, j in powers:
            u, v = p**k*i, p**k*j
            assert basis.append([(u**x*v**y, 0) for x, y in powers])
        value = valuation(basis.pivots_product[0], p)
        column_cost = k*d*(d+1)**2
        extra = 2*(d+1)*sum(valuation(factorial(j), p) for j in range(d+1))
        assert value == column_cost+extra
        rows.append([p, k, d, (d+1)**2, column_cost, value])
    return rows


def smooth_lifts(p):
    digits = list(product(range(p), repeat=2))
    counts = Counter()
    for x, y, z in product(digits, repeat=3):
        coords = [add(one, scale(p, a)) for a in (x, y, z)]
        error = sub(total(map(square, coords)), (3, 0))
        if all(a % (p*p) == 0 for a in error):
            counts[(y, z)] += 1
    assert len(counts) == p**4 and set(counts.values()) == {1}
    return [p, p*p, len(counts), max(counts.values())]


def curve(m):
    by_square = defaultdict(list)
    for x in scalars(m*m):
        by_square[square(x)].append(x)
    points = []
    for sq, roots in by_square.items():
        for x, y in product(roots, by_square.get(sub((m*m, 0), sq), ())):
            z = (scale(m, x), scale(m, y), sub(sq, square(y)), scale(2, mul(x, y)))
            assert total(map(square, z)) == (2*m**4, 0)
            points.append(z)
    rank = evaluation(points, 1, 5)[0]-1
    fibres = Counter(z[3] for z in points)
    assert max(fibres.values()) <= 4
    rows = []
    for p, k in product((3, 7), (1, 2)):
        groups = defaultdict(list)
        for z in points:
            if norm(z[2]) % p:
                groups[tuple(c % p**k for x in z for c in x)].append(z)
        valuations = []
        for group in groups.values():
            basis = RowBasis()
            for z in group:
                l, y = z[3], z[0]
                if basis.append([one, y, l, mul(l, y)]) and len(basis.rows) == 4:
                    break
            if len(basis.rows) == 4:
                valuations.append(valuation(norm(basis.pivots_product), p))
        assert all(v >= 2*k*6 for v in valuations)
        rows.append([m, p, k, len(points), rank, len(fibres), max(fibres.values()),
                     len(groups), max(map(len, groups.values()), default=0),
                     min(valuations, default=None)])
    return rows


if __name__ == "__main__":
    counts, determinants, scale_rows = shell_counts()
    result = {
        "tag": "[NUMERICAL]",
        "t,plane,shell,tube_1_4,tube_1_8,sector_1_4,max_small,max_large": counts,
        "t,plane,dim,points,affine_rank,degree2_rank,abs_norm_minor": determinants,
        "t,plane,a,eta,tube,packet,affine_rank": scale_rows,
        "t,minimum_cost_shell,H_words,G_words,H_states,parity_cap,36_times_2_to_t": word_counts(),
        "lattice,R,covol,real_min_sq,K_min_sq,prod_min_sq_over_covol_sq,block_cutoffs,block_counts": lattices(),
        "projected_lattice,trace_Gram_det,covol,real_min_sq": projected_lattices(),
        "p,k,l,rows,Segre_lower,v_p_det": segre(),
        "p,modulus,smooth_lifts,max_per_free_tuple": [smooth_lifts(p) for p in (3, 7)],
        "m,p,k,curve,affine_rank,fibres,max_fibre,good_classes,max_good_class,min_v_p_norm4":
            [row for m in (5, 13, 25, 65) for row in curve(m)],
    }
    print(json.dumps(result, default=str, indent=1))
