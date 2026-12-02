from collections import defaultdict
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from math import atan2, ceil, comb, factorial, isqrt, lcm, pi, sqrt
import json


# (a,b) = a+b sqrt(2).
ZERO = (0, 0)
ONE = (1, 0)


def add(x, y):
    return x[0] + y[0], x[1] + y[1]


def sub(x, y):
    return x[0] - y[0], x[1] - y[1]


def mul(x, y):
    a, b = x
    c, d = y
    return a*c + 2*b*d, a*d + b*c


def scale(n, x):
    return n*x[0], n*x[1]


def conj(x):
    return x[0], -x[1]


def norm(x):
    return x[0]**2 - 2*x[1]**2


def exact_div(x, y):
    a, b = mul(x, conj(y))
    d = norm(y)
    assert d and a % d == b % d == 0
    return a//d, b//d


def sign(x):
    a, b = x
    if not b:
        return (a > 0) - (a < 0)
    if not a or a*b > 0:
        return (b > 0) - (b < 0)
    return (1 if a > 0 else -1) * (1 if a*a > 2*b*b else -1)


def abs_bound(x, bound):
    bound = F(bound)
    v = scale(bound.denominator, x)
    high = (bound.numerator, 0)
    return sign(sub(high, v)) >= 0 and sign(add(high, v)) >= 0


def upper_eighth(x):
    lo, hi = -1, 8*(abs(x[0]) + 2*abs(x[1]))
    while hi-lo > 1:
        m = (hi+lo)//2
        if abs_bound(x, F(m, 8)):
            hi = m
        else:
            lo = m
    return F(hi, 8)


def det(matrix):
    a = [list(row) for row in matrix]
    n, parity, previous = len(a), 1, ONE
    for k in range(n-1):
        pivot = next((i for i in range(k, n) if a[i][k] != ZERO), None)
        if pivot is None:
            return ZERO
        if pivot != k:
            a[k], a[pivot] = a[pivot], a[k]
            parity *= -1
        for i in range(k+1, n):
            for j in range(k+1, n):
                v = sub(mul(a[k][k], a[i][j]), mul(a[i][k], a[k][j]))
                a[i][j] = exact_div(v, previous)
        previous = a[k][k]
    return scale(parity, a[-1][-1])


def monomials(d):
    return [(i, j, k, s)
            for i in range(d+1) for j in range(min(1, d-i)+1)
            for k in range(d-i-j+1) for s in range(d-i-j-k+1)]


def evaluate(point, indices):
    powers = []
    for axis, value in enumerate(point):
        table = [ONE]
        for _ in range(max(idx[axis] for idx in indices)):
            table.append(mul(table[-1], value))
        powers.append(table)
    row = []
    for index in indices:
        v = ONE
        for j, exponent in enumerate(index):
            v = mul(v, powers[j][exponent])
        row.append(v)
    return row


def certificate_rows(rows):
    for p in (97, 193, 241, 337, 401):
        root = next(i for i in range(p) if (i*i-2) % p == 0)
        pivots, chosen = {}, []
        for index, row in enumerate(rows):
            r = [(a + root*b) % p for a, b in row]
            for k in sorted(pivots):
                multiplier = r[k]
                if multiplier:
                    r = [(x-multiplier*y) % p for x, y in zip(r, pivots[k])]
            k = next((j for j, value in enumerate(r) if value), None)
            if k is not None:
                inverse = pow(r[k], -1, p)
                pivots[k] = [value*inverse % p for value in r]
                chosen.append(index)
            if len(chosen) == len(row):
                return chosen
    raise ArithmeticError("rank")


def long_counts():
    out = []
    for d in (2, 3, 4, 5, 8, 12, 20):
        idx = monomials(d)
        a, b, c, v = map(sum, zip(*idx))
        s = a+b+c+v
        assert a == c == v == comb(d+3, 4)+comb(d+2, 4)
        assert b == comb(d+2, 3) and len(idx) == b+comb(d+3, 3)
        critical = F(d-1, 5*(d+2))
        for xi in (critical-F(1, 1000), critical, critical+F(1, 1000)):
            exponent = 2*s-(F(8, 5)-xi)*(2*a+b)-F(16, 5)*a
            assert exponent == b*((d+2)*xi-F(d-1, 5))
            out.append([d, len(idx), a, b, s, str(xi), str(exponent)])
    return out


ORIGIN = (0, 0, 0, 0)
HADAMARD = ((1, 1, 1, 1), (1, -1, 1, -1),
            (1, 1, -1, -1), (1, -1, -1, 1))


def shifted(index, j, amount=1):
    out = list(index)
    out[j] += amount
    return tuple(out)


@lru_cache(None)
def remainder(index, translated):
    if index[1] <= 1:
        return ((index, 1),)
    base = shifted(index, 1, -2)
    terms = [(shifted(base, j, 2), -1) for j in (0, 2, 3)]
    terms.append((shifted(base, 0), -2) if translated else (base, 1))
    result = defaultdict(int)
    for k, coefficient in terms:
        for idx, value in remainder(k, translated):
            result[idx] += coefficient*value
    return tuple((k, value) for k, value in result.items() if value)


def change_matrix(d, translated):
    indices = monomials(d)
    matrix = []
    for index in indices:
        polynomial = {ORIGIN: 1}
        for axis, exponent in enumerate(index):
            constant = HADAMARD[0][axis] if translated else -2*int(axis == 0)
            linear = [HADAMARD[j][axis] if translated else HADAMARD[axis][j]
                      for j in range(4)]
            for _ in range(exponent):
                result = defaultdict(int)
                for k, value in polynomial.items():
                    result[k] += constant*value
                    for j in range(4):
                        result[shifted(k, j)] += linear[j]*value
                polynomial = result
        reduced = defaultdict(int)
        for k, value in polynomial.items():
            for idx, c in remainder(k, translated):
                reduced[idx] += c*value
        matrix.append([reduced[k]*2**(d-sum(index)) for k in indices])
    return matrix


def composition_error(a, b, denominator):
    columns = list(zip(*b))
    return max(abs(sum(x*y for x, y in zip(row, col))-denominator**2*(i == j))
               for i, row in enumerate(a) for j, col in enumerate(columns))


def basis_checks():
    out = []
    for d in (2, 3, 4):
        a, b = change_matrix(d, True), change_matrix(d, False)
        err1 = composition_error(a, b, 2**d)
        err2 = composition_error(b, a, 2**d)
        assert err1 == err2 == 0
        maxima = [str(F(max(abs(v) for row in m for v in row), 2**d)) for m in (a, b)]
        out.append([d, len(a), *maxima, err1, err2])
    return out


@lru_cache(None)
def norm_pairs(m):
    elements = [(a, b) for b in range(-isqrt(m//2), isqrt(m//2)+1)
                for a in range(-isqrt(m-2*b*b), isqrt(m-2*b*b)+1)]
    blocks = defaultdict(list)
    for x in elements:
        xx = mul(x, x)
        for y in elements:
            v = add(xx, mul(y, y))
            if v[0] <= m:
                blocks[v].append((x, y))
    return blocks


def shell(m):
    blocks = norm_pairs(m)
    return [left+right for v, lefts in blocks.items() for left in lefts
            for right in blocks.get(sub((m, 0), v), [])]


def long_det_checks():
    out = []
    for m in (9, 16):
        radius = isqrt(m)
        points = sorted(shell(m), key=lambda pt: (-(pt[0][0]+sqrt(2)*pt[0][1]), pt))
        idx = monomials(2)
        rows = [evaluate(pt, idx) for pt in points]
        chosen = certificate_rows(rows)
        delta = det([rows[i] for i in chosen])
        assert delta != ZERO
        translated = [(sub(points[i][0], (radius, 0)), *points[i][1:]) for i in chosen]
        assert det([evaluate(pt, idx) for pt in translated]) == delta
        widths = [max(upper_eighth(pt[j]) for pt in translated) for j in range(4)]
        sums = list(map(sum, zip(*idx)))
        first = F(factorial(len(idx)))
        for w, s in zip(widths, sums):
            first *= w**s
        second = factorial(len(idx))*radius**sum(sums)
        assert abs_bound(delta, first) and abs_bound(conj(delta), second)
        assert abs(norm(delta)) <= first*second
        planar = [row for row, pt in zip(rows, points) if pt[3] == ZERO]
        assert len(planar) >= len(idx) and det(planar[:len(idx)]) == ZERO
        out.append([m, len(points), len(idx), *map(str, widths), *delta, norm(delta),
                    str(first), second, len(planar), *det(planar[:len(idx)])])
    return out


def dot(row, column):
    v = ZERO
    for a, b in zip(row, column):
        v = add(v, mul(a, b))
    return v


def integral_change_check():
    u = [[(2, 1), ONE, ZERO, ONE], [ZERO, (1, -1), ONE, ZERO],
         [ZERO, ZERO, (3, 1), ONE], [ZERO, ZERO, ZERO, (2, 0)]]
    center = [(1, 1), (0, 2), (-1, 0), (2, -1)]
    d = det(u)
    adj = []
    for i in range(4):
        row = []
        for j in range(4):
            minor = [[u[k][l] for l in range(4) if l != i] for k in range(4) if k != j]
            row.append(scale((-1)**(i+j), det(minor)))
        adj.append(row)
    for matrix, other in ((adj, u), (u, adj)):
        for i, row in enumerate(matrix):
            for j, col in enumerate(zip(*other)):
                assert dot(row, col) == (d if i == j else ZERO)
    points, cut_points = shell(9), 0
    for pt in points:
        x = [dot(row, tuple(sub(a, b) for a, b in zip(pt, center))) for row in u]
        h = [add(mul(d, c), dot(row, x)) for c, row in zip(center, adj)]
        assert h == [mul(d, z) for z in pt]
        d2 = mul(d, d)
        assert dot(h, h) == scale(9, d2)
        original = sub(pt[0], mul(mul(pt[2], pt[2]), pt[2]))
        cleared = sub(mul(d2, h[0]), mul(mul(h[2], h[2]), h[2]))
        assert cleared == mul(mul(d, d2), original)
        cut_points += int(cleared == ZERO)
    return [[*d, norm(d), len(points), cut_points]]


def critical_shell_checks():
    out = []
    for t in (2, 4, 6, 8):
        m = 2**(t//2)
        points = shell(m)
        radius = sqrt(m)
        count_j = ceil(2*pi*radius**float(F(8, 5)-F(1, 25)))
        packets = defaultdict(list)
        for pt in points:
            transverse = scale(4, dot(pt[2:], pt[2:]))
            square = mul(transverse, transverse)
            fifth = mul(transverse, mul(square, square))
            if sign(sub((m**5, 0), scale(2**(4*t), fifth))) >= 0:
                radial, tangent = [a+b*sqrt(2) for a, b in pt[:2]]
                angle = atan2(tangent, radial) % (2*pi)
                packets[int(angle/(2*pi)*count_j) % count_j].append(pt)
        sizes = [len(group) for group in packets.values()]
        h = len(monomials(2))
        assert max(sizes) < h
        out.append([t, m, count_j, len(points), sum(sizes), len(sizes), max(sizes),
                    sum(comb(size, h) for size in sizes)])
    return out


def local_weight(h):
    q = (isqrt(8*h+1)-1)//2
    s = h-q*(q+1)//2
    return (q-1)*q*(q+1)//3+q*s


def circle_sequence(p, k):
    parameters = [scale(p*i, (1, 1)) for i in range(k+1)]
    squares = [mul(t, t) for t in parameters]
    den = [add(ONE, u) for u in squares]
    common = lcm(*(abs(norm(d)) for d in den))
    pairs = [(exact_div(scale(common, sub(ONE, u)), d),
              exact_div(scale(2*common, t), d)) for t, u, d in zip(parameters, squares, den)]
    assert all(add(mul(x, x), mul(y, y)) == (common**2, 0) for x, y in pairs)
    assert all((x[0]-common) % p == x[1] % p == y[0] % p == y[1] % p == 0
               for x, y in pairs)
    return common, pairs


def val(n, p):
    assert n
    v = 0
    while n % p == 0:
        v += 1
        n //= p
    return v


def local_det_checks():
    out = []
    for p in (3, 7):
        common, circle = circle_sequence(p, 3)
        grid = [a+b for a in circle for b in circle]
        triangular = [(0, i, 0, j) for i in range(3) for j in range(3-i)]
        four_bases = [(y, i, z, j) for y, z in product(range(2), repeat=2)
                      for i in range(2) for j in range(2-i)]
        for family, idx in enumerate((triangular, four_bases)):
            if family == 0:
                sample = [circle[i]+circle[j] for i in range(3) for j in range(3-i)]
                rows = [evaluate(pt, idx) for pt in sample]
            else:
                all_rows = [evaluate(pt, idx) for pt in grid]
                rows = [all_rows[i] for i in certificate_rows(all_rows)]
            h, total_degree = len(idx), sum(map(sum, idx))
            delta = det(rows)
            assert delta != ZERO
            mh = local_weight(h)
            assert all(a % p**mh == 0 for a in delta)
            arch = factorial(h)*common**total_degree
            assert abs_bound(delta, arch) and abs_bound(conj(delta), arch)
            vn = val(norm(delta), p)
            assert vn >= 2*mh and (family != 0 or vn == 2*mh)
            out.append([p, family, common, h, total_degree, mh, *delta, norm(delta), vn, arch])
    return out


def triangle_checks():
    out = []
    for vi, wi, den in ((1, 1, 1), (1, 3, 4), (49, 64, 226)):
        v, w = F(vi, den), F(wi, den)
        for n in (2, 5, 12):
            indices = [(i, j) for i in range(n*den//vi+1)
                       for j in range((n*den-vi*i)//wi+1)]
            h = 4*len(indices)
            si, sj = (4*sum(col) for col in zip(*indices))
            assert 2*n*n/(v*w) <= h <= 2*(n+v+w)**2/(v*w)
            for s, weight in ((si, v), (sj, w)):
                assert F(2*n**3, 3)/(v*w*weight) <= s+F(h, 2)
                assert s+F(h, 2) <= 2*(n+v+w)**3/(3*v*w*weight)
            out.append([str(v), str(w), n, h, si, sj, local_weight(h)])
    return out


def unweighted_checks():
    out = []
    for n in (2, 3, 4, 8, 12, 20):
        pairs = [(i, j) for d in (0, 1, 1, 2)
                 for i in range(n-d+1) for j in range(n-d-i+1)]
        h = len(pairs)
        si, sj = map(sum, zip(*pairs))
        assert h == 2*n*n+2*n+1 and 3*si == 3*sj == 2*n**3+n
        assert 3*local_weight(h) == 8*n**3+6*n*n+4*n
        out.append([n, h, si, sj, local_weight(h)])
    return out


def finite_weighted_margins():
    log2_r = 16000
    v, w, slack = F(1, 16), F(1, 4), F(1, 100)
    t4, t2 = v-slack, w-slack
    z = F(1, 16)+slack
    assert (2*(z-slack))**2 == v*w and 2*(t2+t4) <= F(3, 5)
    out, margins = [], []
    for n in (1, 2, 4, 8, 16, 32):
        h = si = sj = 0
        for j in range(4*n+1):
            length = 16*n-4*j+1
            h += 4*length
            si += 4*comb(length, 2)
            sj += 4*j*length
        mh = local_weight(h)
        log_factorials = F(2*h*(h-1).bit_length(), log2_r)
        upper = t4*si+t2*sj+3*t2*h+log_factorials
        margin = z*mh-upper
        margins.append(margin)
        out.append([n, h, si, sj, mh, str(upper), str(z*mh), str(margin)])
    assert margins[0] < 0 < margins[-1]
    return out


def geometric_counts():
    out = []
    for a, b in ((1, 1), (2, 2), (5, 5), (9, 9), (17, 17), (5, 10), (10, 17)):
        xy, zw = norm_pairs(a)[(a, 0)], norm_pairs(b)[(b, 0)]
        for c in (0, 1):
            points = [left+right for left in xy for right in zw]
            curve = [pt for pt in points if pt[3] == add(pt[0], (c, 0))]
            sliced = [pt for pt in points if pt[3] == ZERO]
            fibres = defaultdict(int)
            for pt in points:
                fibres[pt[1], pt[3]] += 1
            max_fibre = max(fibres.values())
            assert max_fibre <= 4
            non_k_curve = [pt for pt in points if mul(pt[3], pt[3]) == scale(3, mul(pt[0], pt[0]))]
            assert all(pt[0] == pt[3] == ZERO for pt in non_k_curve)
            assert len(non_k_curve) <= 4
            nonrational = sum(any(n for _, n in pt) for pt in curve)
            out.append([a, b, c, len(xy), len(zw), len(points), len(sliced),
                        len(curve), nonrational, max_fibre, len(non_k_curve)])
    return out


def jacobian_counts():
    out = []
    for m in (4, 9, 16):
        surface = quartic_singular = quartic_minor = 0
        sextic = sextic_minor = linear = exceptional = 0
        for x1, x2, x3, x4 in shell(m):
            sq3 = mul(x3, x3)
            if add(mul(x1, x1), mul(x2, x2)) == sq3:
                surface += 1
                quartic_minor += int(mul(x1, x3) == ZERO)
                quartic_singular += int(x1 == x2 == x3 == ZERO)
            if x1 == mul(x3, sq3):
                sextic += 1
                minor = add(scale(6, mul(x1, sq3)), scale(2, x3))
                assert (minor == ZERO) == (x3 == ZERO)
                sextic_minor += int(minor == ZERO)
            if x4 == ONE:
                exceptional += 1
            elif x1 == mul(x4, x2):
                linear += 1
        assert quartic_singular == 2 and quartic_minor >= quartic_singular
        out.append([m, surface, quartic_singular, quartic_minor,
                    sextic, sextic_minor, linear, exceptional])
    return out


def curve_arch_checks():
    out = []
    unit = ONE
    for k in (1, 2, 3):
        unit = mul(unit, (3, -2))
        samples = [add((2, 0), scale(i, unit)) for i in range(5)]
        idx = [(i, j) for j in range(2) for i in range(3-j)]
        delta = det([evaluate((mul(t, t), t), idx) for t in samples])
        vandermonde = ONE
        for i, t in enumerate(samples):
            for previous in samples[:i]:
                vandermonde = mul(vandermonde, sub(t, previous))
        assert delta == scale(-1, vandermonde) and norm(delta) == 288**2
        out.append([k, *unit, *delta, norm(delta)])
    return out


def residue_counts():
    out = []
    for p in (3, 5, 7, 17):
        elements = list(product(range(p), repeat=2))
        squares = [(a % p, b % p) for a, b in (mul(x, x) for x in elements)]
        fibres = [sum((a+c-1) % p == (b+d) % p == 0 for c, d in squares)
                  for a, b in squares]
        split = any((x*x-2) % p == 0 for x in range(p))
        total = sum(fibres)**2
        assert total <= (16 if split else 4)*p**4
        out.append([p, int(split), sum(fibres), total, max(fibres)**2, p**4])
    return out


def width_checks():
    out = []
    for total in (24, 48, 113, 226):
        count = rational_eigendirections = combined_excess = 0
        largest_slice = 0
        equality = []
        for t4 in range(total//4+1):
            for t3 in range(t4, (total-t4)//3+1):
                for t2 in range(t3, (total-t4-t3)//2+1):
                    t1 = total-t2-t3-t4
                    count += 1
                    x, y = t2, t4
                    if x+y and 49*(x-y)**2 == 16*x*y:
                        rational_eigendirections += 1
                    largest_slice = max(largest_slice, 4*t4+t1)
                    # min(E_sl,E_w) <= (65/226) total.
                    slice_cmp = 226*(4*t4+t1)-260*total
                    rhs = 8*65*total-2*226*t1
                    assert rhs >= 0
                    weighted_cmp = (7*226)**2*t2*t4-rhs**2
                    combined_excess += int(slice_cmp > 0 and weighted_cmp > 0)
                    if min(slice_cmp, weighted_cmp) == 0 and max(slice_cmp, weighted_cmp) >= 0:
                        equality.append([t1, t2, t3, t4])
                    # 8*t1-2*total+28 sqrt(t2*t4) <= sqrt(53)*total.
                    r = 8*t1-2*total
                    lhs = 53*total**2-r*r-784*t2*t4
                    assert r >= 0 and lhs >= 0 and lhs*lhs >= (56*r)**2*t2*t4
        assert not combined_excess and 4*largest_slice <= 5*total
        out.append([total, count, str(F(largest_slice, 4*total)), rational_eigendirections,
                    combined_excess, equality])
    return out


def section_checks():
    out = []
    a = F(8, 5)
    for xi in (F(1, 100), F(1, 20), F(1, 10), F(1, 5)):
        residuals = [[], [], [], []]
        for i in range(9):
            u = xi*i/8
            for j in range(17):
                g = (a-2*u)*j/16
                b = max(0, a-g-u-xi)
                for k in range(9):
                    p = xi*F(12+k, 16)
                    values = [g+b-(a-2*u), 2*g-a+b-(a-4*u),
                              p+g+4*(u-p)+b-(a-xi/4),
                              p+2*g-a+12*(u-p)+b-(a-xi/4)]
                    for column, v in zip(residuals, values):
                        column.append(v)
        worst = list(map(max, residuals))
        assert max(worst) <= 0
        out.append([str(xi), len(residuals[0]), *map(str, worst)])
    return out


def curve_indices():
    out = []
    for d in (2, 4, 6):
        for n in (8, 24, 64):
            idx = [(i, j) for j in range(d) for i in range(n-j+1)]
            h, s = len(idx), sum(map(sum, idx))
            assert h == sum(n-j+1 for j in range(d))
            assert s == sum(comb(n-j+1, 2)+j*(n-j+1) for j in range(d))
            out.append([d, n, h, s, str(F(2*s, comb(h, 2))), str(F(2, d))])
    return out


def arithmetic():
    kappa = (F(3, 16), F(3, 32))
    combined, slicing = F(195, 226), F(15, 16)
    tau_surf = ((1-kappa[0])/20, -kappa[1]/20)
    tau = (1-combined)/20
    beta = F(5, 2)*(1+tau)
    assert tau_surf == (F(13, 320), F(-3, 640))
    assert tau == F(31, 4520) and beta-F(5, 2) == F(31, 1808)
    assert (1-slicing)/80 == F(1, 1280) and (1-slicing)/20 == F(1, 320)
    assert F(1, 4)+F(49, 64) == F(65, 226)*2*(1+F(49, 64))
    assert beta-F(5, 2)+F(5, 2)*(F(2, 5)-tau) == 1
    return [*map(str, kappa), *map(str, tau_surf), str(tau), str(beta),
            str(beta-F(5, 2)), 1682**2-53*231**2]


def depth_checks():
    tau = F(31, 4520)
    beta = F(5, 2)*(1+tau)
    rows = []
    for t in (8, 31, 64, 143, 1000):
        log2_j = t/beta
        u = (5*log2_j)//2
        exponent = t-u+(F(2, 5)-tau)*u
        assert F(2*u, 5) <= log2_j and 0 <= exponent-log2_j < F(3, 5)+tau
        rows.append([t, u, str(log2_j), str(exponent), str(exponent-log2_j)])
    return rows


def table(columns, rows):
    return {"columns": columns.split(), "rows": rows}


if __name__ == "__main__":
    checks = {
        "long": table("D h A B S xi norm_exponent", long_counts()),
        "basis": table("D h max_forward max_inverse error_FI error_IF", basis_checks()),
        "archimedean": table("m shell h dr ds du dv det_a det_b norm Bplus Bminus plane det0_a det0_b",
                             long_det_checks()),
        "integral_change": table("det_a det_b norm shell cubic_cut", integral_change_check()),
        "critical_shell": table("t m J shell cap occupied max_rows h_minors", critical_shell_checks()),
        "triangles": table("v w n H I J M", triangle_checks()),
        "unweighted": table("n H I J M", unweighted_checks()),
        "finite_weighted": table("n H I J M arch_upper divisibility_lower margin",
                                 finite_weighted_margins()),
        "local": table("p family radius H total_degree M det_a det_b norm vp_norm arch_bound",
                       local_det_checks()),
        "curve_columns": table("d n h A exponent limit", curve_indices()),
        "curve_arch": table("k unit_a unit_b det_a det_b norm", curve_arch_checks()),
        "circle_product": table("A B c circle1 circle2 surface slice_x4_0 curve_x4_x1plusc "
                                "nonrational_curve max_fibre nonK_curve", geometric_counts()),
        "mod_p": table("p split circle surface max_fibre p4", residue_counts()),
        "jacobian": table("m quartic quartic_singular quartic_minor0 sextic sextic_minor0 linear_slices x4_eq1",
                          jacobian_counts()),
        "widths": table("sum partitions max_Esl_over_sum rational_eigendirections violations equality",
                        width_checks()),
        "sections": table("xi samples max_g max_2g max_rank2 max_rank4", section_checks()),
        "constants": table("kappa_0 kappa_sqrt53 tau_surf_0 tau_surf_sqrt53 tau_comb beta beta_minus_5_2 margin",
                           [arithmetic()]),
        "depth": table("t u log2_J log2_upper floor_cost", depth_checks()),
    }
    blocks = []
    for name, block in checks.items():
        rows = ",\n".join("      "+json.dumps(row) for row in block["rows"])
        blocks.append("    "+json.dumps(name)+": {\n"
                      '      "columns": '+json.dumps(block["columns"])+",\n"
                      '      "rows": [\n'+rows+"\n      ]\n    }")
    print('{\n  "[NUMERICAL]": {\n'+",\n".join(blocks)+"\n  }\n}")
