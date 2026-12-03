from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations, product
from math import isqrt
import json

from lattices import add, extend, frames, mul, sign, sub, zero


def scale(k, x):
    return (k * x[0], k * x[1])


def exact_quotient(x, y):
    numerator = mul(x, (y[0], -y[1]))
    denom = y[0] ** 2 - 2 * y[1] ** 2
    q = tuple(divmod(c, denom) for c in numerator)
    assert q[0][1] == q[1][1] == 0
    return q[0][0], q[1][0]


def qsum(terms):
    a = b = 0
    for x, y in terms:
        a += x
        b += y
    return (a, b)


def quat(x, y):
    real = sub(mul(x[0], y[0]), qsum(mul(x[i], y[i]) for i in range(1, 4)))
    imag = []
    for i, j, k in ((1, 2, 3), (2, 3, 1), (3, 1, 2)):
        imag.append(add(add(mul(x[0], y[i]), mul(y[0], x[i])),
                        sub(mul(x[j], y[k]), mul(x[k], y[j]))))
    return (real, *imag)


def conjugate(z):
    return (z[0], *(scale(-1, x) for x in z[1:]))


def representative(z):
    return z if next(sign(x) for x in z if x != zero) > 0 else tuple(scale(-1, x) for x in z)


def doubled_order(z):
    return ((z[1][0] - z[3][0]) % 2 == (z[2][0] - z[3][0]) % 2 == 0 and
            all((z[0][i] - z[1][i] - z[2][i] + z[3][i]) % 2 == 0 for i in range(2)))


def shell(j):
    m, n = (4 << (j // 2), 0) if j % 2 == 0 else (8 << (j // 2), 4 << (j // 2))
    coords = [(a, b) for a in range(-isqrt(m), isqrt(m) + 1)
              for b in range(-isqrt(m // 2), isqrt(m // 2) + 1) if a * a + 2 * b * b <= m]
    pairs = defaultdict(list)
    for x, y in product(coords, repeat=2):
        h = add(mul(x, x), mul(y, y))
        if h[0] <= m:
            pairs[h].append((x, y))
    rows = []
    for h, first in pairs.items():
        for pair1, pair2 in product(first, pairs.get(sub((m, n), h), ())):
            z = pair1 + pair2
            if doubled_order(z):
                rows.append(z)
    return (m, n), sorted(rows)


def exact_words(j, cliffords):
    rotations = [((1, 0), *[(-1, 1) if k == axis else zero for k in range(3)])
                 for axis in range(3)]
    products = [(((1, 0), zero, zero, zero), -1)]
    for _ in range(j):
        products = [(quat(z, v), axis) for z, last in products
                    for axis, v in enumerate(rotations) if axis != last]
    denom = (1, 0)
    for _ in range(j // 2):
        denom = mul(denom, (-2, 2))
    words = set()
    for z, _ in products:
        for c in cliffords:
            w = tuple(exact_quotient(x, denom) for x in quat(z, c))
            assert doubled_order(w)
            words.add(representative(w))
    assert len(words) == 36 * 2 ** j
    return sorted(words)


def projection(z, frame, target):
    p, r, n = frame
    X, Y = (qsum(scale(a, b) for a, b in zip(v, z)) for v in (p, r))
    total = scale(n * n, target)
    perp = sub(total, add(mul(X, X), mul(Y, Y)))
    return X, Y, perp, total


def cell(x, y, K):
    sx, sy = sign(x), sign(y)
    assert (sx, sy) != (0, 0)
    cmp = sign(sub(mul(x, x), mul(y, y)))
    if sy == 0:
        octant = 0 if sx > 0 else 4
    elif sx == 0:
        octant = 2 if sy > 0 else 6
    elif sx > 0 and sy > 0:
        octant = 0 if cmp > 0 else 1
    elif sx < 0 and sy > 0:
        octant = 2 if cmp < 0 else 3
    elif sx < 0 and sy < 0:
        octant = 4 if cmp > 0 else 5
    else:
        octant = 6 if cmp < 0 else 7
    return octant * K // 8


def cutoff(perp, total, aperture_squared):
    return sign(sub(scale(aperture_squared.denominator, perp),
                    scale(aperture_squared.numerator, total))) <= 0


def weak(bins):
    count = [len(x) for x in bins]
    levels = [2 ** s * sum(m >= 2 ** s for m in count)
              for s in range(max(count, default=0).bit_length())]
    numerator = max(levels, default=0)
    assert numerator <= sum(count) <= len(levels) * numerator
    return [count, sum(count), sum(m ** 4 for m in count), levels,
            F(numerator, len(count))]


def eval_columns(z, degree):
    row = [(1, 0), *z]
    if degree == 2:
        row.extend(mul(z[i], z[k]) for i in range(4) for k in range(i, 4) if (i, k) != (1, 1))
    return row


def norm_of_det(rows):
    mat = [list(r) for r in rows]
    prev = (1, 0)
    for i in range(len(mat) - 1):
        k = next((k for k in range(i, len(mat)) if mat[k][i] != zero), None)
        if k is None:
            return 0
        if k != i:
            mat[i], mat[k] = mat[k], mat[i]
        for k in range(i + 1, len(mat)):
            for l in range(i + 1, len(mat)):
                mat[k][l] = exact_quotient(sub(mul(mat[i][i], mat[k][l]),
                                                mul(mat[k][i], mat[i][l])), prev)
        prev = mat[i][i]
    a, b = mat[-1][-1]
    return abs(a * a - 2 * b * b)


def rank_and_norm(points, degree):
    h = 5 if degree == 1 else 14
    basis = {}
    rows = []
    for z in points:
        row = eval_columns(z, degree)
        if extend(basis, row):
            rows.append(row)
        if len(rows) == h:
            return len(rows), norm_of_det(rows)
    return len(rows), 0


def point_tables():
    _, units = shell(0)
    cliffords = {representative(z) for z in units}
    axes = [(zero, *((1, 0) if i == j else zero for i in range(3))) for j in range(3)]
    axes4 = {tuple(scale(k, x) for x in a) for k in (-4, 4) for a in axes}
    assert len(cliffords) == 24
    for z in cliffords:
        assert all(quat(quat(z, v), conjugate(z)) in axes4 for v in axes)
    first = [((1, 0), *[(-1, 1) if i == t else zero for i in range(3)]) for t in range(3)]
    words1 = {representative(quat(z, c)) for z in first for c in cliffords}
    circle1 = sum(z[1] == z[2] == zero for z in words1)
    assert len(words1) == 72 and circle1 == 4
    x, y = (quat(quat(z, axes[2]), conjugate(z)) for z in first[:2])
    radius = qsum(mul(t, t) for t in first[0])
    assert scale(2, qsum(mul(a, b) for a, b in zip(x, y))) == mul(radius, radius)
    summaries = []
    masses = []
    minors = []
    fibres = []
    for j in (4, 8):
        target, points = shell(j)
        words = exact_words(j, cliffords)
        assert set(words).issubset(set(points))
        E = F(1, 2 ** (3 * j // 4))
        K = 2 ** ((39 * j + 115) // 116)
        assert K in (4, 8)
        orbit_lifts = {}
        all_states = {}
        for samples, orbit in ((words, orbit_lifts), (points, all_states)):
            for z in samples:
                state = quat(quat(z, axes[2]), conjugate(z))
                orbit.setdefault(state, representative(z))
        summaries.append([j, target, len(points), len(words), len(orbit_lifts), len(all_states)])
        minors.append([j, "full", -1, len(points), *rank_and_norm(points, 1),
                       *rank_and_norm(points, 2)])
        for name, frame in frames.items():
            spec = [("shell", points, E), ("coset", words, E * (1 - E / 4))]
            if name == "coordinate_hopf":
                spec += [("word_orbit_cap", orbit_lifts.values(), E / 4),
                         ("shell_orbit_cap", all_states.values(), E / 4)]
            for sample, rows, threshold in spec:
                bins = [[] for _ in range(K)]
                for z in rows:
                    x, y, perp, total = projection(z, frame, target)
                    if cutoff(perp, total, threshold):
                        bins[cell(x, y, K)].append(z)
                masses.append([j, name, sample, K, E, *weak(bins)])
                if sample != "shell":
                    continue
                assert [len(b) for b in bins[:K // 2]] == [len(b) for b in bins[K // 2:]]
                for k, packet in enumerate(bins):
                    minors.append([j, name, k, len(packet), *rank_and_norm(packet, 1),
                                   *rank_and_norm(packet, 2)])
                    sections, planes, classes = Counter(), Counter(), Counter()
                    for z in packet:
                        residue = tuple(a % 3 for x in z for a in x)
                        for i in range(4):
                            sections[(i, z[i])] += 1
                        for i, l in combinations(range(4), 2):
                            key = (i, l, z[i], z[l])
                            planes[key] += 1
                            classes[(key, residue)] += 1
                    fibres.append([j, name, k, len(packet), max(sections.values(), default=0),
                                   max(planes.values(), default=0), max(classes.values(), default=0)])
    return {"j1_columns": ["K_floor", "words", "zero_distance_H_words", "state_dot",
                           "A_cap_lower", "A_coset_lower", "14_over_232"],
            "j1": [1, len(words1), circle1, F(1, 2), 2, 4, F(14, 232)],
            "shell_columns": ["j", "4n", "signed", "words", "word_orbit", "shell_orbit"],
            "shell_rows": summaries,
            "mass_columns": ["j", "frame", "sample", "K", "e_squared", "m_J", "mass",
                             "fourth_moment", "2^s_times_count", "max_2^s_P"],
            "mass_rows": masses,
            "minor_columns": ["j", "frame", "J", "rows", "rank_D1", "norm_D1",
                              "rank_D2", "norm_D2"], "minor_rows": minors,
            "fibre_columns": ["j", "frame", "J", "rows", "max_coordinate_section",
                              "max_coordinate_plane", "max_plane_one_mod_3_class"],
            "fibre_rows": fibres}


if __name__ == "__main__":
    print(json.dumps({"[NUMERICAL]": point_tables()}, default=str, indent=1))
