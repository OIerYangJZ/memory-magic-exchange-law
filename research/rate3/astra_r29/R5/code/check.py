import json
import math
from collections import Counter, defaultdict
from fractions import Fraction as F
from functools import cmp_to_key
from itertools import combinations, permutations, product

import mpmath as mp


def add(x, y):
    return (x[0] + y[0], x[1] + y[1])


def sub(x, y):
    return (x[0] - y[0], x[1] - y[1])


def mul(x, y):
    a, b = x
    c, d = y
    return (a * c + 2 * b * d, a * d + b * c)


def scale(x, s):
    return (s * x[0], s * x[1])


def conj(x):
    return (x[0], -x[1])


def power(x, n):
    r = (1, 0)
    while n:
        if n % 2:
            r = mul(r, x)
        x = mul(x, x)
        n //= 2
    return r


def sign(x):
    a, b = x
    if not b or a * b >= 0:
        c = a if a else b
        return (c > 0) - (c < 0)
    c = a * a - 2 * b * b
    return ((c > 0) - (c < 0)) * (1 if a > 0 else -1)


def compare(x, y):
    return sign(sub(x, y))


def real(x):
    return x[0] + math.sqrt(2) * x[1]


def field_sum(xs):
    a = b = 0
    for x, y in xs:
        a += x
        b += y
    return (a, b)


def determinant(rows):
    n = len(rows)
    result = (0, 0)
    for perm in permutations(range(n)):
        parity = sum(i > j for i, j in combinations(perm, 2)) % 2
        term = (-1 if parity else 1, 0)
        for i, j in enumerate(perm):
            term = mul(term, rows[i][j])
        result = add(result, term)
    return result


def sqrt_fraction(x):
    a, b = math.isqrt(x.numerator), math.isqrt(x.denominator)
    assert F(a * a, b * b) == x
    return F(a, b)


def dot(x, y):
    return sum(a * b for a, b in zip(x, y))


def reduce_rows(rows, dimension):
    rows = [list(map(F, row)) for row in rows]
    rank = 0
    for col in range(dimension):
        pivot = next((i for i in range(rank, len(rows)) if rows[i][col]), None)
        if pivot is None:
            continue
        rows[rank], rows[pivot] = rows[pivot], rows[rank]
        p = rows[rank][col]
        rows[rank] = [a / p for a in rows[rank]]
        for i, row in enumerate(rows):
            if i != rank and row[col]:
                rows[i] = [a - row[col] * b for a, b in zip(row, rows[rank])]
        rank += 1
    return rank, rows


def polytope_vertices(inequalities):
    n = len(inequalities[0]) - 1
    vertices = set()
    for equations in combinations(inequalities, n):
        rank, rows = reduce_rows(equations, n)
        if rank == n:
            x = tuple(row[-1] for row in rows)
            if all(dot(row[:-1], x) <= row[-1] for row in inequalities):
                vertices.add(x)
    return sorted(vertices)


def rank_tables():
    a = F(8, 5)
    table = []
    for regime in ("B=0", "B=a-g-u-xi", "g>=a"):
        # x=(xi,u,g,p); each row is (c,d) for c.x <= d.
        rows = [(-1, 0, 0, 0, 0), (1, 0, 0, 0, F(1, 5)),
                (0, -1, 0, 0, 0), (-1, 1, 0, 0, 0), (3, 0, 0, -4, 0)]
        if regime == "g>=a":
            rows += [(0, 1, 0, 0, 0), (0, 0, -1, 0, -a),
                     (0, 0, 1, 0, 2), (0, 0, 1, 1, 2)]
        else:
            rows += [(0, 0, -1, 0, 0), (0, 2, 1, 0, a),
                     (0, -3, -1, 3, -F(2, 5))]
            rows += [(-1, -1, -1, 0, -a) if regime == "B=0" else (1, 1, 1, 0, a)]
        for fixed in (None, F(0), F(1, 10), F(1, 5)):
            constraints = rows if fixed is None else rows + [
                (1, 0, 0, 0, fixed), (-1, 0, 0, 0, -fixed)]
            vertices = polytope_vertices(constraints)
            slacks = [[] for _ in range(4)]
            for xi, u, g, p in vertices:
                if regime == "g>=a":
                    bounds = (0, 8-4*g-4*p, 16-a-8*g-8*p, 24-2*a-12*g-12*p)
                    B, target = 0, a
                    ell = s0 = 1-g
                    y = 3+3*ell-3*p
                else:
                    bounds = (0, g+4*u-4*p, g+7*u-8*p, 2*g-a+12*u-12*p)
                    B, target = max(0, a-g-u-xi), a+2*xi
                    ell, s0 = 1-a+u, 1-a
                    y = 3+3*ell+s0-(1-g)-3*p
                x2 = p-1-ell+y
                x3 = 2*p-2-ell-s0+y
                gamma = min(a, g)
                assert (0, 2*y-x2, 3*y-gamma-x3, 4*y-2*gamma) == bounds
                for values, bound in zip(slacks, bounds):
                    values.append(bound+B+4*p-target)
            maxima = [max(x) for x in slacks]
            assert max(maxima) <= 0
            table.append([regime, fixed, len(vertices), *maxima])
    return table


def powers_table():
    a = F(8, 5)
    result = []
    for d in (2, 3, 4, 5, 8, 12, 20):
        monomials = [(i, j, k, l) for j in (0, 1) for i in range(d-j+1)
                     for k in range(d-i-j+1) for l in range(d-i-j-k+1)]
        A, B, C, E = map(sum, zip(*monomials))
        S = 3*A+B
        assert A == C == E and B == math.comb(d+2, 3) and 2*A == (d+1)*B
        assert len(monomials) == B + math.comb(d+3, 3)
        window = F(d-1, 5*(d+2))
        exponents = []
        for xi in (window/2, window, (window+F(1, 5))/2):
            v = 2*S-(a-xi)*(2*A+B)-2*a*A
            assert v == B*((d+2)*xi-F(d-1, 5))
            exponents.append(v)
        result.append([d, len(monomials), A, B, S, window, *exponents])
    return result


def chart_minors():
    prime = 1009
    rows = []
    def echelon(v, pivots):
        v = v[:]
        for p, w in sorted(pivots.items()):
            c = v[p]
            v = [(a-c*b) % prime for a, b in zip(v, w)]
        p = next((j for j, a in enumerate(v) if a), None)
        if p is None:
            return None
        v0 = v[p]
        inv = pow(v0, -1, prime)
        pivots[p] = [a*inv % prime for a in v]
        return p, v0
    for degree in (2, 3):
        exponents = [(i, j, k, l) for j in (0, 1) for i in range(degree-j+1)
                     for k in range(degree-i-j+1) for l in range(degree-i-j-k+1)]
        def evaluate(point):
            return [math.prod(pow(x, i, prime) for x, i in zip(point, g)) % prime for g in exponents]
        pivots, selected, indices = {}, [], []
        for ix, v in enumerate(product(range(-3, 4), repeat=3)):
            n = sum(a*a for a in v)
            inv = pow(1+n, -1, prime)
            q = tuple(a*inv % prime for a in (1-n, *[2*x for x in v]))
            if echelon(evaluate(q), pivots) is not None:
                selected.append(q)
                indices.append(ix)
            if len(selected) == len(exponents):
                break
        assert len(selected) == len(exponents)
        # Plane basis (3,4,0,0)/5, (0,0,5,12)/13.
        d5, d13 = pow(5, -1, prime), pow(13, -1, prime)
        chart = [((3*a+4*b)*d5-1, (5*c+12*d)*d13, (-4*a+3*b)*d5, (-12*c+5*d)*d13)
                 for a, b, c, d in selected]
        dets = []
        for points in (selected, chart):
            pivots, order, det = {}, [], 1
            for q in points:
                p, val = echelon(evaluate(q), pivots)
                det = det*val % prime
                order.append(p)
            s = sum(i > j for i, j in combinations(order, 2))
            dets.append((-1)**(s % 2)*det % prime)
        assert all(dets)
        rows.append([prime, degree, len(selected), indices[-1], *dets])
    return rows


def exchange_tables():
    a = F(2, 5)
    out = []
    for c in (F(195, 226), F(3, 4)):
        tau = (1-c)/20
        b = a-tau
        beta = 1+(1-b)/a
        assert beta == F(5, 2)*(1+tau)
        margin = beta*(a-tau/3)-1
        assert margin == tau*(1-5*tau)/6
        rounding = []
        for t in range(513):
            n = int(t/(beta*a))
            loss = t-(1-b)*n-t/beta
            assert 0 <= n <= t and 0 <= loss < 1-b
            rounding.append(loss)
        out.append([c, tau, b, beta, margin, max(rounding)])
    v = F(49, 64)
    optimum = (F(1, 4)+v)/(2*(1+v))
    assert optimum == F(65, 226)
    return out


def width_table():
    widths = [(t, u, v, s) for t in range(1, 17) for u in range(t+1)
              for v in range(u+1) for s in range(v+1)]
    widths.append((64, 64, 49, 49))
    weighted, global_bound, equality = 0, 0, 0
    for t, u, v, s in widths:
        total = t+u+v+s
        a = F(65, 226)*total-F(t, 4)
        assert a >= 0
        if s > a:
            assert F(49, 64)*u*s <= a*a
            weighted += 1
        if s >= a and F(49, 64)*u*s >= a*a:
            equality += 1
        T = 2*u+v+s
        assert 2*(u+s) <= T and T <= total and 4*(u+v)**2 <= 6*(T-u)**2
        if 4*s+u > T:
            assert 16*(u+v)**2 <= 6*T*T
            global_bound += 1
    return [[len(widths), weighted, equality, global_bound, F(65, 226), F(195, 226)]]


def embed_covol(basis):
    cols = list(basis) + [[mul(x, (0, 1)) for x in col] for col in basis]
    gram = [[(2*sum(mul(x, y)[0] for x, y in zip(v, w)), 0) for w in cols] for v in cols]
    return sqrt_fraction(F(determinant(gram)[0]))


def projection_tables():
    tables = []
    o, k = (0, 0), (1, 0)
    inv_s = (0, F(1, 2))
    for family in (1, 2):
        for l in (1, 3, 5):
            h = 1+l*l
            if family == 1:
                basis = [[inv_s, o, o, o], [(F(l, 2), 0), (F(1, 2), 0), (F(l, 2), 0), o]]
                hm, hn = 1, 2*h
            else:
                basis = [[o, scale(inv_s, -F(l, h)), scale(inv_s, F(1, h)), inv_s],
                         [o, o, o, k]]
                hm, hn = h, 4
            G = [[field_sum(mul(x, y) for x, y in zip(v, w)) for w in basis] for v in basis]
            det = determinant(G)
            inv = scale(conj(det), F(1)/mul(det, conj(det))[0])
            adj = [[G[1][1], scale(G[0][1], -1)], [scale(G[1][0], -1), G[0][0]]]
            dual = [[mul(inv, field_sum(mul(v[i], c) for v, c in zip(basis, row)))
                     for i in range(4)] for row in adj]
            vol, dualvol = embed_covol(basis), embed_covol(dual)
            assert vol*dualvol == 64
            tables.append([family, l, hm, hn, vol, dualvol, vol*hm/hn, vol*dualvol])
    return tables


def ceil_sqrt(x):
    k = math.isqrt(x.numerator//x.denominator)
    return k + (k*k < x)


def dyadic_upper(x):
    b = F(1)
    while compare(x, (b, 0)) > 0:
        b *= 2
    while compare(x, (b/2, 0)) <= 0:
        b /= 2
    return b


def block_minima(widths, other, slope):
    # U=(1,l;-l,1)/sqrt(1+l^2) on a coordinate pair.
    size = len(widths)
    def energy(v):
        x = [v[j:j+2] for j in range(0, 2*size, 2)]
        if size == 1:
            first = scale(power(x[0], 2), widths[0]**2)
        else:
            y, z = add(x[0], scale(x[1], slope)), sub(x[1], scale(x[0], slope))
            first = scale(add(scale(power(y, 2), widths[0]**2),
                              scale(power(z, 2), widths[1]**2)), F(1, 1+slope**2))
        return add(first, scale(conj(field_sum(power(y, 2) for y in x)), other**2))
    basis = [tuple(int(i == j) for j in range(2*size)) for i in range(2*size)]
    gram = [[scale(sub(sub(energy(tuple(a+b for a, b in zip(v, w))), energy(v)), energy(w)),
                   F(1, 2)) for w in basis] for v in basis]
    det = determinant(gram)
    assert not det[1]
    covol_squared = F(det[0])
    if size == 1:
        bound = min((dyadic_upper(scale(energy(power((1, 1), j)), 2)) for j in range(10)))
    else:
        bound = 2*(max(widths)**2+other**2)
    plus = ceil_sqrt(bound/min(widths)**2)
    minus = ceil_sqrt(bound/other**2)
    lim = (plus+minus)//2
    scalars = []
    for b in range(-lim, lim+1):
        center = (1 if b >= 0 else -1)*math.isqrt(2*b*b)
        for a in range(max(-lim, center-minus-1), min(lim, center+minus+1)+1):
            if compare(power((a, b), 2), (plus**2, 0)) <= 0 and compare(
                    power((a, -b), 2), (minus**2, 0)) <= 0:
                scalars.append((a, b))
    candidates = []
    for xs in product(scalars, repeat=size):
        v = sum(xs, ())
        if v <= (0,)*(2*size):
            continue
        d = energy(v)
        if compare(d, (bound, 0)) <= 0:
            candidates.append((d, v))
    candidates.sort(key=cmp_to_key(lambda x, y: compare(x[0], y[0])))
    rvec, kvals, rvals, kvec = [], [], [], []
    for d, v in candidates:
        if reduce_rows(rvec+[v], 2*size)[0] > len(rvec):
            rvec.append(v)
            rvals.append(d)
        if not kvec or (len(kvec) == 1 and size == 2 and
                        mul(v[:2], kvec[0][2:]) != mul(v[2:], kvec[0][:2])):
            kvec.append(v)
            kvals.append(d)
        if len(rvec) == 2*size:
            break
    assert len(kvals) == size and len(rvals) == 2*size
    return rvals, kvals, covol_squared


def minima_tables():
    table = []
    for name, r, lam, e in (("axes", F(32), F(1, 256), F(1, 256)),
                            ("axes", F(32), F(1, 128), F(1, 256)),
                            ("tilted", F(2), F(1, 2), F(1, 4))):
        widths = (r*lam**2, r*lam, r*e, r*e)
        blocks = ([(w,) for w in widths] if name == "axes" else
                  [(widths[0], widths[2]), (widths[1], widths[3])])
        real_vals, k_vals, squared_vol = [], [], F(1)
        for i, ws in enumerate(blocks):
            rv, kv, v = block_minima(ws, r, i+2)
            real_vals.extend(rv)
            k_vals.extend(kv)
            squared_vol *= v
        vol = sqrt_fraction(squared_vol)
        real_vals.sort(key=cmp_to_key(compare))
        k_vals.sort(key=cmp_to_key(compare))
        assert all(compare(x, y) <= 0 for x, y in zip(k_vals, real_vals[::2]))
        assert vol == 64*r**8*lam**3*e**2
        rprod = kprod = (1, 0)
        for x in real_vals:
            rprod = mul(rprod, x)
        for x in k_vals:
            kprod = mul(kprod, x)
        assert compare(power(kprod, 2), rprod) <= 0
        ratio = scale(rprod, 1/vol**2)
        assert compare(ratio, (1, 0)) >= 0 and compare(ratio, (76**2, 0)) <= 0
        table.append([name, r, lam, e, vol, real_vals, k_vals, dyadic_upper(ratio)])
    return table


def norm_parameter(t):
    h = 2**(t//2)
    return (2*h, h) if t % 2 else (h, 0)


def opposite(z):
    return tuple(scale(x, -1) for x in z)


def projective(z):
    return max(z, opposite(z))


def full_shell(t):
    target = scale(norm_parameter(t), 4)
    lim = math.isqrt(target[0])
    coords = [(a, b) for a in range(-lim, lim+1) for b in range(-lim, lim+1)
              if a*a+2*b*b <= target[0]]
    pairs = defaultdict(list)
    for x, y in product(coords, repeat=2):
        f = add(power(x, 2), power(y, 2))
        if f[0] <= target[0]:
            pairs[f].append((x, y))
    points = set()
    for f, xs in pairs.items():
        for (x, y), (z, w) in product(xs, pairs.get(sub(target, f), ())):
            if (y[0]-w[0]) % 2 or (z[0]-w[0]) % 2:
                continue
            if any((a-b-c+d) % 2 for a, b, c, d in zip(x, y, z, w)):
                continue
            points.add((x, y, z, w))
    return points


def cliffords():
    unit = [(j,) for j in range(4)]
    pairs = list(combinations(range(4), 2))
    points = {}
    for support in unit+pairs+[tuple(range(4))]:
        entry = {1: (2, 0), 2: (0, 1), 4: (1, 0)}[len(support)]
        for signs in product((-1, 1), repeat=len(support)):
            z = [(0, 0)]*4
            for j, s in zip(support, signs):
                z[j] = scale(entry, s)
            points[projective(tuple(z))] = 0
    return points


def normal_body_table():
    p, v = (1, 2, 3, 4), (1, 1, -1, 0)
    table = []
    for bound in (F(1, 8), F(3, 8), F(1, 2), F(15, 16)):
        vectors = []
        for z in sorted(cliffords()):
            x = field_sum(scale(a, b) for a, b in zip(z, p))
            y = field_sum(scale(a, b) for a, b in zip(z, v))
            width = sub(sub((4, 0), scale(power(x, 2), F(1, 30))), scale(power(y, 2), F(1, 3)))
            if compare(width, (bound, 0)) <= 0:
                vectors.append(z)
        rows = []
        for z in vectors:
            rows.extend((sum(z, ()), sum((mul((0, 1), x) for x in z), ())))
        rank = reduce_rows(rows, 8)[0]
        assert rank % 2 == 0
        table.append([4, bound, len(vectors), rank//2])
    assert [row[-1] for row in table] == [1, 2, 3, 4]
    return table


def prepend(z, axis, depth):
    # (i,j,k)q in signed 1-based indices of (q0,q1,q2,q3).
    indices = ((-2, 1, -4, 3), (-3, 4, 1, -2), (-4, -3, 2, 1))[axis-1]
    result = []
    for x, j in zip(z, indices):
        y = mul((0, 1 if j > 0 else -1), z[abs(j)-1])
        a = add(mul((2, 1), x), y)
        if depth % 2:
            a = mul((-1, 1), a)
        assert not any(v % 2 for v in a)
        result.append((a[0]//2, a[1]//2))
    return projective(tuple(result))


def transverse(z, plane):
    if plane == 0:
        return add(power(z[1], 2), power(z[2], 2)), 1
    v = sub(z[1], scale(z[0], 2))
    w = sub(z[3], scale(z[2], 3))
    return add(scale(power(v, 2), 2), power(w, 2)), 10


def in_chord_tube(z, t, plane):
    # eps=1/4; eps^2(1-eps^2/4)=63/1024.
    h, d = transverse(z, plane)
    return compare(scale(h, 1024), scale(norm_parameter(t), 4*d*63)) <= 0


def phase(z, plane):
    a, b, c, d = map(real, z)
    if plane == 0:
        return math.atan2(d, a)
    return math.atan2((c+3*d)/math.sqrt(10), (a+2*b)/math.sqrt(5))


def critical_chord_bounds(t, bits=64):
    # x=N^(-4/5), threshold = x-x^2/4.
    base = 2**bits
    lo, hi = 0, base+1
    while hi-lo > 1:
        mid = (lo+hi)//2
        if mid**5*2**(4*t) <= base**5:
            lo = mid
        else:
            hi = mid
    if lo**5*2**(4*t) == base**5:
        hi = lo
    return tuple(x-x*x/4 for x in (F(lo, base), F(hi, base)))


def critical_chord(z, nt, plane, bounds):
    h, d = transverse(z, plane)
    lo, hi = bounds
    if compare(scale(h, lo.denominator), scale(nt, 4*d*lo.numerator)) <= 0:
        return True
    assert compare(scale(h, hi.denominator), scale(nt, 4*d*hi.numerator)) > 0
    return False


def checked_cells(z, plane, sizes):
    theta = phase(z, plane)/(2*math.pi)
    indices = tuple(math.floor(theta*b+1/7) % b for b in sizes)
    with mp.workdps(60):
        a, b, c, d = [x+mp.sqrt(2)*y for x, y in z]
        x, y = (a, d) if plane == 0 else ((a+2*b)/mp.sqrt(5), (c+3*d)/mp.sqrt(10))
        theta_mp = mp.atan2(y, x)/(2*mp.pi)
        positions = [theta_mp*k+mp.mpf(1)/7 for k in sizes]
        assert indices == tuple(int(mp.floor(v)) % k for v, k in zip(positions, sizes))
        gap = min(float(abs(v-mp.nint(v))) for v in positions)
    return indices, gap


def shell_tables():
    layers, tubes, splits = [], [], []
    words, inherited = cliffords(), [set(), set()]
    for t in range(7):
        shell = full_shell(t)
        new = {q for z in words for q in (z, opposite(z))}
        parity = t % 2
        old = {tuple(mul((0, 1), x) for x in z) for z in inherited[parity]}
        assert not (old & new) and shell == (new | old)
        inherited[parity] = shell
        assert len(words) == (36*2**t if t else 24)
        layers.append([t, len(words), len(old), len(shell)])
        nt = norm_parameter(t)
        r = math.sqrt(real(nt))
        fine = math.ceil(2*math.pi*r**(8/5))
        coarse = math.ceil(2*math.pi*r**(7/5))
        with mp.workdps(60):
            r_mp = mp.sqrt(nt[0]+mp.sqrt(2)*nt[1])
            assert (fine, coarse) == tuple(int(mp.ceil(2*mp.pi*r_mp**(mp.mpf(j)/5))) for j in (8, 7))
        bounds = critical_chord_bounds(t)
        for plane in (range(2) if t else ()):
            hist = Counter()
            sections = defaultdict(Counter)
            chord = sum(in_chord_tube(z, t, plane) for z in words)
            critical = sum(critical_chord(z, nt, plane, bounds) for z in words)
            count = at_epsilon = 0
            min_gap = 1
            for z in shell:
                h, den = transverse(z, plane)
                if compare(scale(power(h, 5), 2**(4*t)), scale(power(nt, 5), (4*den)**5)) <= 0:
                    at_epsilon += 1
                # (h/(4*d*n_t))^5 <= n_t^(-8).
                if compare(mul(power(h, 5), power(nt, 3)), ((4*den)**5, 0)) > 0:
                    continue
                (j, k), gap = checked_cells(z, plane, (fine, coarse))
                min_gap = min(min_gap, gap)
                hist[j] += 1
                sections[k][sub(z[1], z[2])] += 1
                count += 1
            section_sizes = [max(c.values()) for c in sections.values()]
            assert 2*critical <= at_epsilon
            tubes.append([t, plane, chord, count, fine, len(hist), max(hist.values(), default=0),
                          sum(v**4 for v in hist.values()), coarse,
                          [sum(v**k for v in section_sizes) for k in range(1, 5)],
                          critical, at_epsilon, min_gap])
        if t == 6:
            break
        grown = {}
        sums = [[0]*3 for _ in range(2)]
        for z, first in words.items():
            for axis in (1, 2, 3):
                w = prepend(z, axis, t)
                for plane in (0, 1):
                    sums[plane][axis-1] += in_chord_tube(w, t+1, plane)
                if axis != first:
                    assert w not in grown
                    grown[w] = axis
        for plane, axis_counts in enumerate(sums):
            left = sum(in_chord_tube(z, t+1, plane) for z in grown)
            assert left <= sum(axis_counts)
            splits.append([1, t, plane, left, *axis_counts])
        words = grown
    return layers, tubes, splits


def round_table():
    r, q = 4, 8
    result = []
    for i in range(r-1):
        contexts = defaultdict(Counter)
        for shares in product(range(q), repeat=r):
            if sum(shares) % q < q-1:
                contexts[shares[:i]+shares[i+1:]][shares[i]] += 1
        sizes = [len(c) for c in contexts.values()]
        for z, c in contexts.items():
            assert set(c) == {(x-sum(z)) % q for x in range(q-1)} and set(c.values()) == {1}
        result.append([r, i+1, q, len(contexts), min(sizes), max(sizes)])
    return result


def table(columns, rows):
    return {"columns": columns.split(), "rows": rows}


def main():
    layer, tube, split = shell_tables()
    data = {
        "monomials": table("D h A B S xi_D E(xi_D/2) E(xi_D) E((xi_D+1/5)/2)", powers_table()),
        "chart": table("prime D h last_row_index ordinary_det chart_det", chart_minors()),
        "fine_determinant": table("a v_coeff_radial v_coeff_tangent v_coeff_perp v_coeff_perp2 R_power v_power boxes_v holder_v",
                                  [[F(8, 5), -2, -1, -2, -2, 8-5*F(8, 5), -2-1-2-2, 1+2+2, 3*(1+2+2)]]),
        "sections": table("regime xi vertices max_slack_1 max_slack_2 max_slack_3 max_slack_4", rank_tables()),
        "widths": table("tuples weighted_needed ga_equal al_global_needed ga_ratio ga_coefficient", width_table()),
        "exchange": table("theta tau b beta beta*(a-tau/3)-1 max_rounding_0_to_512", exchange_tables()),
        "projected_lattices": table("family l h_m h_n covol_M covol_Mdual covol_M*h_m/h_n product", projection_tables()),
        "normal_body": table("H_squared perpendicular_squared nonzero_mod_sign K_rank", normal_body_table()),
        "successive_minima": table("frame R lambda e covol squared_real_minima squared_K_minima dyadic_upper_squared_minima_product_over_covol_squared", minima_tables()),
        "shells": table("t exact_projective inherited_signed shell_signed", layer),
        "tubes": table("t plane chord_exact_projective critical_signed fine_cells occupied max_cell fourth_moment coarse_cells section_moments critical_chord_projective transverse_N_radius_signed min_bin_edge_gap", tube),
        "depth_split": table("u n plane exact_in_C Tx_preimages Ty_preimages Tz_preimages", split),
        "rounds": table("r i Q contexts min_support max_support", round_table())
    }
    raw_tables = []
    for name, values in data.items():
        rows = ",\n    ".join(json.dumps(row, default=str) for row in values["rows"])
        columns = json.dumps(values["columns"])
        raw_tables.append(f'  "{name}": {{"columns": {columns}, "rows": [\n    {rows}\n  ]}}')
    print('{"[NUMERICAL]": {\n' + ",\n".join(raw_tables) + "\n}}")


if __name__ == "__main__":
    main()
