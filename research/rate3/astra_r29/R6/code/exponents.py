from fractions import Fraction as F
from itertools import combinations_with_replacement, product
from math import comb, isqrt
import json


def table(columns, rows):
    return {"columns": columns.split(), "rows": rows}


def encode(value):
    if isinstance(value, F):
        return value.numerator if value.denominator == 1 else str(value)
    raise TypeError(type(value))


def monomial_checks():
    indices = {}
    counts = []
    for d in (2, 3, 4, 6, 8, 10, 12, 20):
        terms = [(h, v, i, j) for v in (0, 1) for h in range(d - v + 1)
                 for i in range(d - v - h + 1) for j in range(d - v - h - i + 1)]
        sums = tuple(map(sum, zip(*terms)))
        i = comb(d + 2, 3)
        l = comb(d + 3, 4) + comb(d + 2, 4)
        assert sums == (l, i, l, l)
        assert 2 * l == (d + 1) * i
        assert len(terms) == comb(d + 3, 3) + comb(d + 2, 3)
        indices[d] = sums
        counts.append([d, len(terms), *sums, sum(sums)])
    tests = [(2, F(8, 5), F(1, 25)), (2, F(5, 3), F(2, 15)),
             (10, F(15, 8), F(2, 3)), (12, F(31, 20), F(1, 20))]
    for d, a in product(indices, (F(19, 12), F(7, 4))):
        threshold = 2 * a - 3 - (a - 1) / (d + 2)
        tests.extend((d, a, threshold + F(k, 8 * (d + 2))) for k in (-1, 0, 1))
    rows = []
    for d, a, xi in tests:
        l, i, _, _ = indices[d]
        threshold = 2 * a - 3 - (a - 1) / (d + 2)
        det_exp = 2 * sum(indices[d]) - (a - xi) * (2 * l + i) - a * 2 * l
        covol_exp = 8 - 5 * a + 3 * xi
        assert det_exp == i * (d + 2) * (xi - threshold)
        assert covol_exp == 4 + (1 - 2 * (a - xi)) + (1 - a + xi) + 2 * (1 - a)
        rows.append([d, a, xi, threshold, covol_exp, det_exp])
    return (table("D H h v y1 y2 S", counts),
            table("D A xi xi_D s log_R_norm_bound", rows))


def width_checks():
    b = F(65, 226)
    widths = [tuple(reversed(x)) for x in combinations_with_replacement(range(13), 4)]
    widths.extend([(64, 64, 49, 49), (128, 128, 98, 98)])
    sl_count = weighted_count = equality = 0
    max_sl = max_quartic = F(0)
    degree_checks = []
    for m in (6, 8, 10, 12, 40):
        slices = global_bounds = 0
        for i, u, v, w in widths:
            total = i + u + v + w
            if not total:
                continue
            sl = w + F(i, 4)
            target = b * total
            root_square = F(49, 64) * u * w
            residual = target - F(i, 4)
            assert residual >= 0
            assert sl <= target or root_square <= residual**2
            if m == 6:
                sl_count += int(sl <= target)
                weighted_count += int(root_square <= residual**2)
                equality += int((sl == target and root_square >= residual**2) or
                                (sl >= target and root_square == residual**2))
                max_sl = max(max_sl, sl / total)
                max_quartic = max(max_quartic, F(u + w, 2 * total))
            t = 2 * u + v + w
            assert 2 * (u + w) <= t <= total
            assert 4 * (u + v)**2 <= m * (t - u)**2
            if 4 * w + u <= t:
                slices += 1
            else:
                assert 3 * w > u + v and 16 * (u + v)**2 <= m * t**2
                global_bounds += 1
        degree_checks.append([m, slices, global_bounds])
    assert max_sl == F(5, 16) and max_quartic == F(1, 4) and equality >= 2
    optimizers = []
    for s in (F(0), F(1, 15), F(3, 25), F(5, 8), F(613, 387)):
        t = [s * F(k, 226) for k in (64, 64, 49, 49)]
        assert sum(t) == s and t[3]**2 == F(49, 64) * t[1] * t[3]
        exponent = t[3] + t[0] / 4
        assert exponent == b * s
        optimizers.append([s, *t, exponent])
    return {
        "S4ga": table("count slicing_le_bs weighted_le_bs equality max_slicing_over_sum max_quartic_over_sum",
                      [[len(widths) - 1, sl_count, weighted_count, equality, max_sl, max_quartic]]),
        "attainment": table("s t1 t2 t3 t4 E", optimizers),
        "higher_degree": table("m slicing global", degree_checks)
    }


def weighted_monomials():
    rows = []
    for v, w, z in ((F(1, 16), F(1, 4), F(1, 16)), (F(49, 226), F(64, 226), F(14, 113))):
        assert 4 * z**2 == v * w
        for bound in (2, 8, 32, 128):
            h = isum = jsum = 0
            for i in range(int(bound / v) + 1):
                j = int((bound - v*i) / w)
                h += 4 * (j + 1)
                isum += 4 * i * (j + 1)
                jsum += 2 * j * (j + 1)
            k = (isqrt(8*h + 1) - 1) // 2
            rem = h - k * (k + 1) // 2
            assert 0 <= rem <= k
            e2 = (k-1) * k * (k+1) // 3 + k * rem
            assert e2 == sum(i * (i+1) for i in range(k)) + k * rem
            arch = v*isum + w*jsum + 3*w*h + F(2*h*(h-1).bit_length(), 2**24)
            if bound == 128:
                assert arch < (z + F(1, 64)) * e2
            rows.append([v, w, bound, h, isum, jsum, e2, z, arch / e2])
    return table("v w B H I J E2 sqrt_vw_over_2 finite_arch_over_E2", rows)


def section_checks():
    corners = [(F(3, 2), F(0)), (F(8, 5), F(0)), (F(2), F(2, 3)), (F(2), F(1))]
    ranges = {name: [] for name in ("g_le_A", "g_ge_A", "r_gt_half")}
    for a, xi in corners:
        h = 8 - 5 * a
        p = (h + 3 * xi) / 4
        target = a - xi + p
        assert 0 <= xi <= 2 * a - 3 <= a / 2 and p >= 0
        assert 4 * a - 6 - 3 * xi + 3 * p == (a - 3 * xi) / 4
        assert a + h + 2 * xi - 3 * p == target == a + 3 * h + 8 * xi - 11 * p
        for u in (F(0), xi):
            for g in (F(0), a - u - xi, a - 2 * u):
                packets = max(F(0), a - g - u - xi)
                assert g + packets <= a - 2 * u and 2 * g - a + packets <= a - 4 * u
                y_max = 6 - 4 * a + g + 3 * (u - p)
                n2 = y_max + 2 - a + u - p
                n4 = 4 * y_max - 2 * g
                assert n2 == g + h + 4 * (u - p)
                assert n4 == 2 * g - a + 3 * h + 12 * (u - p)
                ranges["g_le_A"].append((p + packets + n2 - target, p + packets + n4 - target))
            for m in (F(0), u):
                packets = a - xi - u + m
                y_max = 6 - 4 * a + 3 * (u - p)
                n2 = y_max + 2 - a + u - m - p
                n4 = 4 * y_max - 2 * m
                assert packets >= 0 and n2 == h + 4 * (u - p) - m
                assert n4 == -a + 3 * h + 12 * (u - p) - 2 * m
                ranges["r_gt_half"].append((p + packets + n2 - target, p + packets + n4 - target))
        for g in (a, F(2)):
            y_max = 6 - 3 * g - 3 * p
            n2 = y_max + 2 - g - p
            n4 = 4 * y_max - 2 * a
            assert p + n2 == 8 - 4 * g - 3 * p
            assert p + n4 == 24 - 12 * g - 2 * a - 11 * p
            ranges["g_ge_A"].append((p + n2 - target, p + n4 - target))
    out = {}
    for name, pairs in ranges.items():
        r2, r4 = zip(*pairs)
        assert max(r2) <= 0 and max(r4) <= 0
        out[name] = table("vertices_with_multiplicity min_rank2 max_rank2 min_rank4 max_rank4",
                          [[len(pairs), min(r2), max(r2), min(r4), max(r4)]])
    out["domain"] = table("A xi", corners)
    return out


def h_value(c, f, a):
    return min(1 - u + u * f + 2 * max(F(0), c * u - a)
               for u in (F(0), min(F(1), a / c), F(1)))


def ell(c, f):
    return f if f >= c else min(c / (1 + c - f), (f + 2 * c) / 3)


def profile_checks():
    hs = []
    for c in [F(i, 12) for i in range(1, 12)]:
        diagonal = []
        for f in [F(i, 12) for i in range(13)]:
            l = ell(c, f)
            assert h_value(c, f, l) == l
            for a in [F(i, 24) for i in range(25)]:
                h = h_value(c, f, a)
                assert h == min(1 - (1 - f) * min(F(1), a / c), f + 2 * max(F(0), c - a))
                assert (h > a) == (a < l) and (h < a) == (a > l)
            diagonal.append(l)
        hs.append([c, *diagonal])
    families = [[(F(1, 4), F(1, 8)), (F(2, 5), F(31, 80)), (F(5, 6), F(1, 2))],
                [(F(11, 28), F(11, 28))], [(F(1, 64), F(0)), (F(1, 2), F(1))]]
    for items in families:
        l = min(ell(c, f) for c, f in items)
        grid = [l] + [F(k, 120) for k in range(121)]
        assert max(min(a, min(h_value(c, f, a) for c, f in items)) for a in grid) == l
    profiles = []
    comparisons = []
    arrays = []
    endpoint = []
    for b in (F(65, 226), F(1, 4)):
        p, q = (3 - b) / 4, 1 - b
        s = p / (1 + q)
        g = lambda a: p - q * a
        assert g(s) == s and F(3, 8) < s < F(2, 5)
        saving = F(2, 5) - g(F(2, 5))
        old = F(5, 2) * (1 + saving)
        profiles.append([b, s, 4 * s, 8 * s - 3, 2 * s - F(3, 4), 1 / s, saving, old, 1 / s - old])
        for k in (4, 8, 16, 32, 64, 128):
            n = k*k - 4
            remainder = k - 2
            aperture = int(s*n + remainder / (1 + q))
            assert p*n - q*aperture + remainder >= aperture
            endpoint.append([b, n, aperture, remainder, aperture - s*n])
        for a in [F(1, 3), F(3, 8), s, F(2, 5), F(17, 40), F(1, 2)]:
            profile = 1 - (5 - b) * a / 3 if a < F(3, 8) else g(a)
            baseline = (1 - 3 * a / 2 if a <= F(2, 5) else
                        F(2, 5) - min(4 * a - F(8, 5), F(1, 10)) / 11)
            assert baseline > profile >= g(a)
            comparisons.append([b, a, profile, baseline, baseline - profile])
        models = (0, 1) if b == F(65, 226) else (0,)
        for augmented in models:
            def log_m(n, l):
                m = max(F(0), n - 2 * l, p * n - q * l)
                return min(m, max(F(31, 80) * n, n - F(49, 32) * l)) if augmented else m

            crossing = F(32, 81) if augmented else s
            count = 0
            for n in range(13):
                assert log_m(n, F(0)) == n
                if augmented:
                    assert log_m(n, F(2, 5) * n) <= F(31, 80) * n
                for l in [F(k, 4) for k in range(49)]:
                    for j in range(n + 1):
                        assert log_m(j, l) <= log_m(n, l) <= n - j + log_m(j, l)
                        count += 1
                    assert log_m(n, l + F(1, 4)) <= log_m(n, l) <= log_m(n, l + F(1, 4)) + F(1, 2)
                aperture = int(n * crossing)
                assert log_m(n, aperture) >= aperture
            arrays.append([b, augmented, crossing, 1 / crossing, count])
    return {"H_diagonal": table("c " + " ".join("f_" + str(i) + "_over_12" for i in range(13)), hs),
            "fixed_points": table("b a A xi eta rate saving old_rate difference", profiles),
            "profile": table("b a F beta_split gap", comparisons),
            "arrays": table("b augmented diagonal rate depth_checks", arrays),
            "endpoint": table("b n L u_n L_minus_s_n", endpoint)}


def main():
    counts, dets = monomial_checks()
    results = {"monomials": counts, "determinants": dets, "weighted_monomials": weighted_monomials(),
               "widths": width_checks(), "sections": section_checks(), "profiles": profile_checks()}
    print(json.dumps({"[NUMERICAL]": results}, default=encode, indent=1))


if __name__ == "__main__":
    main()
