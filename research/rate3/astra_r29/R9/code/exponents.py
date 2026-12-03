from fractions import Fraction as F
from itertools import combinations
from math import ceil, comb, floor
import json


def pos(x):
    return max(F(0), x)


def indices(n, d):
    if n == 0:
        yield ()
    else:
        for i in range(d + 1):
            for tail in indices(n - 1, d - i):
                yield (i,) + tail


def monomials(n, d):
    rows = [a for a in indices(n, d) if a[1] <= 1]
    return len(rows), tuple(map(sum, zip(*rows)))


def e2(n):
    degree = total = 0
    while n:
        take = min(n, degree + 1)
        total += degree * take
        n -= take
        degree += 1
    return total


def columns():
    rows = []
    for d in range(1, 17):
        h, sums = monomials(4, d)
        ht, sums_t = monomials(3, d)
        i = comb(d + 2, 3)
        l = (d + 1) * i // 2
        it = comb(d + 1, 2)
        lt = (2 * d + 1) * it // 3
        s = sum(j * (j + 1)**2 for j in range(d + 1))
        assert sums == (l, i, l, l) and sums_t == (lt, it, lt)
        assert h == sum((j + 1)**2 for j in range(d + 1))
        assert ht == (d + 1)**2 and 2 * s == (3 * d + 5) * i
        gaps = []
        for generator_degree in range(2, 8):
            levels = range(max(0, d - generator_degree + 1), d + 1)
            n = sum((j + 1)**2 for j in levels)
            gaps.append(e2(n) - sum(j * (j + 1)**2 for j in levels))
        assert min(gaps) >= 0
        rows.append([d, h, l, i, ht, lt, it, s, min(gaps)])
    return rows


def det4(a, b, d):
    i = comb(d + 2, 3)
    l = F((d + 1) * i, 2)
    if b >= 0:
        return (F(3, 2) - 4*a + 2*b)*l + (F(1, 2) - a + b)*i
    return (F(3, 2) - 4*a + b)*l + (F(1, 2) - a)*i


def det3(A, b, d):
    i = comb(d + 1, 2)
    l = F((2*d + 1)*i, 3)
    return (4 - 3*A + 2*b)*l + (2 - A + b)*i


def determinants():
    rows = []
    for a, b, d in [(F(3, 8), F(0), 12), (F(3, 8), -F(1, 52), 12),
                    (F(3, 8), -F(1, 50), 12), (F(37, 100), -F(1, 25), 24),
                    (F(2, 5), F(1, 100), 2), (F(3, 8), F(15, 536), 32),
                    (F(47, 121), F(7, 121), 64), (F(47, 121), F(7, 121), 192)]:
        A = 4*a
        arch = det4(a, b, d)
        delta = b - 2*a + F(3, 4) if b >= 0 else b/2 - 2*a + F(3, 4)
        k = 2*pos(delta)/3
        s = sum(j * (j + 1)**2 for j in range(d + 1))
        if b >= 0:
            assert arch == comb(d + 2, 3) * ((d + 2)*delta + a - F(1, 4))
        ternary = det3(A, 4*b, d) if b >= 0 else None
        rows.append([a, b, d, delta, arch, k*s, arch - k*s, ternary])
    return rows


def solve_linear(rows):
    m = [[F(v) for v in row] for row in rows]
    n = len(m)
    for i in range(n):
        pivot = next((j for j in range(i, n) if m[j][i]), None)
        if pivot is None:
            return None
        m[i], m[pivot] = m[pivot], m[i]
        scale = m[i][i]
        m[i] = [x / scale for x in m[i]]
        for j in range(n):
            if j != i and m[j][i]:
                factor = m[j][i]
                m[j] = [x - factor*y for x, y in zip(m[j], m[i])]
    return tuple(row[-1] for row in m)


def outer_lp(k):
    # Rows are a.u + b.v + c.w + d.X <= rhs, with T=1 and t1=u.
    base = [(-1, 1, 0, 0, 0), (0, -1, 1, 0, 0), (0, 0, -1, 0, 0),
            (2, 1, 1, 0, 1), (0, 0, 0, -1, 0), (0, -1, -1, 1, 0)]
    optimum = None
    for active in range(4):
        rows = list(base)
        for i in range(3):
            sign = -1 if i < active else 1
            row = [0, 0, 0, 0, sign*k]
            row[i] = sign
            rows.append(tuple(row))
        for weights in [(F(1, 4), 0, 0), (0, F(1, 2), 0), (0, 1, 1)]:
            clipped = [value if i < active else 0 for i, value in enumerate(weights)]
            rows.append(tuple(-x for x in clipped) + (1, (2-sum(clipped))*k))
        for binding in combinations(rows, 4):
            point = solve_linear(binding)
            if point is None or (optimum is not None and point[3] <= optimum[3]):
                continue
            if all(sum(a*x for a, x in zip(row[:4], point)) <= row[4] for row in rows):
                optimum = point
    return optimum


def widths():
    threshold = F(5, 56)
    rows = []
    for k in [F(0), F(1, 24), F(1, 13), F(1, 12), threshold - F(1, 560), threshold,
              threshold + F(1, 560), F(1, 8), F(1, 5), F(1, 4), F(1, 3)]:
        u, v, w, value = outer_lp(k)
        if k <= F(1, 13):
            assert value == (1+17*k)/10
        elif k <= F(1, 4):
            assert value == (1+14*k)/9
        else:
            assert value == F(1, 2)
        assert (value < F(1, 4)) == (k < threshold)
        d = min(pos(u-k)/4, pos(v-k)/2, pos(v-k)+pos(w-k))
        assert value == min(v+w, 2*k+d)
        rows.append([k, u, v, w, d, value])
    return rows


c0, fixed = F(2337, 6400), F(47, 121)


def window(a):
    if a <= F(51, 140):
        return F(0)
    other = 7*a - F(51, 20) if a <= F(3, 8) else a
    return min(other, (149*a-54)/67)


def profiles(c, hopf):
    if c <= c0:
        return 1 - F(3794, 2337)*c
    if c <= (F(27, 41) if hopf else F(30, 53)):
        return (47-54*c)/67
    if hopf:
        return pos(1-c)/2
    return F(1, 2)-9*c/20 if c <= 1 else pos(6-4*c)/40


def ell(c, f):
    return f if f >= c else min(c/(1+c-f), (f+2*c)/3)


def profile_rows():
    points = [F(1, 4), F(51, 140), F(73, 200), c0, F(3, 8), fixed,
              F(2, 5), F(41, 97), F(1, 2), F(30, 53), F(27, 41),
              F(3, 4), F(1), F(3, 2)]
    for c in sorted(set(points + [F(j, 240) for j in range(1, 361)])):
        a, b = c, window(c)
        A, xi = 4*c, 4*b
        T = 2-5*a+3*b
        direct_h = a-b+pos(T)/4
        trim = min(xi, (3*A-4)/2)
        direct_l = (A-trim+pos(6-4*A+3*trim)/10)/4
        fh, fg = profiles(c, True), profiles(c, False)
        if c >= c0:
            assert direct_h == fh and max(direct_h, direct_l) == fg
        if F(51, 140) < c < c0:
            assert direct_h == F(91, 80)-2*c and direct_l <= direct_h and fh <= direct_h
        assert min(ell(c, fh), ell(c, fg)) >= fixed
        if c in points:
            yield [c, b, T, fh, fg, ell(c, fh), ell(c, fg)]
    assert profiles(fixed, True) == profiles(fixed, False) == fixed


def nesting():
    rows = []
    for a in [F(51, 140), F(73, 200), c0, F(3, 8), fixed, F(2, 5)]:
        for eta in [F(0), window(a)/2, window(a)]:
            T = 2-5*a+3*eta
            q = T/4
            k = F(2, 3)*pos(eta-2*a+F(3, 4))
            loss = max(2*k, 7*k/4+3*T/32)
            seed = eta+3*(F(3, 8)-a)+min(F(1, 80), 3*T/32) if a <= F(3, 8) else None
            if eta < window(a) and T > 0:
                assert loss < q and (seed is None or seed < q)
            rows.append([a, eta, T, q, k, q-loss, None if seed is None else q-seed])
    return rows


def uniform_degree(a, b, k):
    delta = (b if b >= 0 else b/2)-2*a+F(3, 4)
    constant = 2*delta+a-F(1, 4) if b >= 0 else delta+F(1, 2)-a
    slope_gap = 3*k/2-delta
    assert slope_gap > 0
    d = max(1, 1+floor((constant-5*k/2)/slope_gap))
    assert k*(3*d+5)/2 > delta*d+constant
    if d > 1:
        assert k*(3*d+2)/2 <= delta*(d-1)+constant
    return d


def mesh(left, right, h):
    if left == right:
        return [left]
    length = ceil((right-left)/h)
    return [left+(right-left)*F(i, length) for i in range(length+1)]


def level_certificate(a, eta, h):
    b0 = 2*a-F(3, 4)
    T = 2-5*a+3*eta
    u_bound = 3*T/8
    if a <= F(3, 8):
        rmax = F(3, 8)+h
        seed = uniform_degree(rmax, F(0), F(0))
        levels = mesh(a, F(3, 8), h)+[rmax]
        bseed = F(0)
    else:
        bseed = min(eta, b0-h)
        seed = uniform_degree(a, bseed, F(0))
        levels = []
    maxima, degrees = [], []
    for r, child in zip(levels, levels[1:]):
        k = F(2, 3)*pos(F(3, 4)-2*r)
        Z = min(max(2*k, (7*k+u_bound)/4),
                max(2*k, (2-5*r+17*k)/10))
        maxima.append(eta+3*(child-a)+Z+4*h)
        degrees.append(uniform_degree(r, F(0), k+h))
    intervals = mesh(bseed, eta, h)
    for child, b in zip(intervals, intervals[1:]):
        k = F(2, 3)*pos(b-b0)
        Z = max(2*k, (7*k+u_bound)/4)
        maxima.append(eta-child+Z+4*h)
        degrees.append(uniform_degree(a, b, k+h))
    gap = T/4-max(maxima)
    assert gap > 0
    return [a, eta, h, seed, max(0, len(levels)-1), len(intervals)-1,
            max(degrees), max(maxima), gap]


def sections():
    records = []
    for A in [F(7, 5), F(3, 2), F(8, 5), F(164, 97), F(2), F(120, 53),
              F(108, 41), F(3), F(4), F(5)]:
        h = 8-5*A
        counts = [0, 0, 0]
        gaps = [None, None, None]

        def check(i, gap):
            assert gap >= 0
            counts[i] += 1
            gaps[i] = gap if gaps[i] is None else min(gaps[i], gap)

        for xi in [F(0), A/5, A/2, 4*A/5]:
            P = pos(h+3*xi)/4
            for p in [P, P+F(1, 20)]:
                for j in range(9):
                    u = xi*j/8
                    for i in range(9):
                        g = A*i/8
                        if g <= A-2*u:
                            B = pos(A-g-u-xi)
                            check(0, A-xi+4*P - max(
                                B+F(4, 3)*(6-4*A+g+3*u),
                                B+g+h+4*u, B+g+2*h+7*u-4*p,
                                B+2*g-A+3*h+12*u-8*p))
                        m = u*i/8
                        if m >= pos(2*u-A):
                            W = pos(A-xi-u+m)
                            check(2, A-xi+P - max(h-3*p+W+4*u-m,
                                                   3*h-A-11*p+W+12*u-2*m))
                if A <= 2:
                    for j in range(9):
                        g = A+(2-A)*j/8
                        check(1, A-xi+4*P-max(8-4*g, 16-A-8*g-4*p,
                                               24-2*A-12*g-8*p))
        records.append([A, *counts, *gaps])
    return records


if __name__ == "__main__":
    tables = {
        "tag": "[NUMERICAL]",
        "D,h4,L4,I4,h3,L3,I3,S_D,min_E2_minus_block": columns(),
        "a,b,D,delta,U4,kS_D,gap,U3_at_4b": determinants(),
        "k,u,v,w,D_k,M_1": widths(),
        "c,eta_star,T,f_H,f_G,ell_H,ell_G": list(profile_rows()),
        "a,eta,T,T_over_4,k,outer_margin,spherical_margin": nesting(),
        "a,eta,h,D_seed,spherical_steps,phase_steps,D_rich,max_charge,margin": [
            level_certificate(a, eta, h) for a, eta, h in [
                (F(73, 200), F(1, 500), F(1, 20000)),
                (F(3, 8), F(1, 40), F(1, 16000)),
                (fixed, F(6, 121), F(1, 8000)),
                (F(2, 5), F(1, 12), F(1, 100000)),
            ]
        ],
        "A,n_small,n_deep,n_Hopf,min_small_gap,min_deep_gap,min_Hopf_gap": sections(),
    }
    print(json.dumps(tables, default=str, indent=1))
