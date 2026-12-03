from collections import Counter, defaultdict
from itertools import permutations, product
from math import isqrt
import json

from lattices import K, field_sign


def add(x, y):
    return (x[0] + y[0], x[1] + y[1])


def times(k, x):
    return (k * x[0], k * x[1])


def square(x):
    a, b = x
    return (a * a + 2 * b * b, 2 * a * b)


def octant(X, Y, cmp_squared):
    xsign, ysign = field_sign(*X), field_sign(*Y)
    if ysign == 0:
        return 0 if xsign > 0 else 4
    if xsign == 0:
        return 2 if ysign > 0 else 6
    if xsign > 0 and ysign > 0:
        return 0 if cmp_squared > 0 else 1
    if xsign < 0 and ysign > 0:
        return 2 if cmp_squared < 0 else 3
    if xsign < 0 and ysign < 0:
        return 4 if cmp_squared > 0 else 5
    return 6 if cmp_squared < 0 else 7


def full_shell(real, radical):
    # z = 2w, sum_i (a_i+b_i sqrt(2))^2 = real + radical sqrt(2).
    coords = [(a, b) for a in range(-isqrt(real), isqrt(real) + 1)
              for b in range(-isqrt(real // 2), isqrt(real // 2) + 1)
              if a * a + 2 * b * b <= real]
    pairs = defaultdict(list)
    for x, y in product(coords, repeat=2):
        val = add(square(x), square(y))
        if val[0] <= real:
            pairs[val].append((x, y))
    for (u, v), first in pairs.items():
        for (x, y), (z, w) in product(first, pairs.get((real - u, radical - v), ())):
            if (y[0] - w[0]) % 2 or (z[0] - w[0]) % 2:
                continue
            if any((x[i] - y[i] - z[i] + w[i]) % 2 for i in (0, 1)):
                continue
            yield x, y, z, w


def tube_shells():
    rows = []
    for t in range(9):
        real, radical = (4 << (t // 2), 0) if t % 2 == 0 else (8 << (t // 2), 4 << (t // 2))
        bins = {(frame, scale): [0] * 8 for frame, scale in product(range(2), (16, 64))}
        sections = {key: Counter() for key in bins}
        total = 0
        for z in full_shell(real, radical):
            total += 1
            for frame in range(2):
                if frame == 0:
                    X, Y = z[0], z[3]
                    residual = add(square(z[1]), square(z[2]))
                    den, sx, sy = 1, 1, 1
                else:
                    X, Y = add(z[0], z[2]), add(times(2, z[1]), z[3])
                    U, V = add(z[0], times(-1, z[2])), add(z[1], times(-2, z[3]))
                    residual = add(times(5, square(U)), times(2, square(V)))
                    den, sx, sy = 10, 5, 2
                cmp_xy = field_sign(*add(times(sx, square(X)), times(-sy, square(Y))))
                for scale in (16, 64):
                    if field_sign(*add(times(scale, residual), times(-den, (real, radical)))) > 0:
                        continue
                    assert X != (0, 0) or Y != (0, 0)
                    cell = octant(X, Y, cmp_xy)
                    key = (frame, scale)
                    bins[key][cell] += 1
                    for j in range(4):
                        small = int(field_sign(*add(times(4, square(z[j])), times(-3, (real, radical)))) >= 0)
                        sections[key][cell, small, j, z[j]] += 1
        for (frame, scale), counts in bins.items():
            maxima = [[0] * 8 for _ in range(2)]
            for (cell, small, _, _), size in sections[frame, scale].items():
                maxima[small][cell] = max(maxima[small][cell], size)
            assert counts[:4] == counts[4:]
            rows.append([t, real, radical, total, frame, scale, counts, sum(counts),
                         sum(n**4 for n in counts), [sum(row) for row in maxima],
                         [sum(n**4 for n in row) for row in maxima]])
    return {"columns": ["t", "4n_real", "4n_radical", "signed_shell", "plane", "inverse_aperture_squared",
                        "octants", "tube", "fourth_moment", "max_section_sum_large_small",
                        "max_section_fourth_large_small"], "rows": rows}


def next_rotation(mat, axis):
    # (sqrt(2))^(n+1) W A_axis in the Pauli representation.
    j, k = (axis + 1) % 3, (axis + 2) % 3
    result = []
    for row in mat:
        new = list(row)
        a, b = row[axis]
        new[axis] = (2 * b, a)
        new[j] = add(row[j], row[k])
        new[k] = add(times(-1, row[j]), row[k])
        result.append(tuple(new))
    return tuple(result)


def pauli_counts():
    cliffords = []
    for pi in permutations(range(3)):
        inversions = sum(pi[i] > pi[j] for i in range(3) for j in range(i + 1, 3))
        for signs in product((-1, 1), repeat=3):
            if signs[0] * signs[1] * signs[2] == (-1)**inversions:
                cliffords.append((pi, signs))
    units = [(tuple(tuple((int(i == j), 0) for j in range(3)) for i in range(3)), -1, -1)]
    rows = []
    for n in range(10):
        with_cliffords = set()
        for mat, first, last in units:
            if n:
                residue = [[v[0] % 2 for v in row] for row in mat]
                assert residue == [[int(i != first and j != last) for j in range(3)] for i in range(3)]
            for pi, signs in cliffords:
                with_cliffords.add(tuple(c * signs[j] for row in mat for j in range(3) for c in row[pi[j]]))
        distinct = len({mat for mat, _, _ in units})
        assert distinct == len(units)
        assert len(with_cliffords) == (24 if n == 0 else 36 * 2**n)
        rows.append([n, distinct, len(with_cliffords)])
        if n < 9:
            units = [(next_rotation(mat, a), first if n else a, a)
                     for mat, first, last in units for a in range(3) if a != last]
    return {"columns": ["n", "alternating_products", "products_with_terminal_Clifford"], "rows": rows}


def minor_rank(points, dim, degree):
    indices = [i for i in product(range(degree + 1), repeat=dim)
               if sum(i) <= degree and i[1] <= 1]
    pivots = {}
    det = K(1)
    for point in points:
        powers = [[K(1), K(*x), K(*square(x))] for x in point]
        row = []
        for index in indices:
            value = K(1)
            for j, exponent in enumerate(index):
                value = value * powers[j][exponent]
            row.append(value)
        for position in sorted(pivots):
            factor = row[position]
            if factor != K():
                row = [x - factor * y for x, y in zip(row, pivots[position])]
        position = next((j for j, v in enumerate(row) if v != K()), None)
        if position is not None:
            pivot = row[position]
            det = det * pivot
            pivots[position] = [v / pivot for v in row]
        if len(pivots) == len(indices):
            break
    norm = abs(det.a**2 - 2 * det.b**2) if len(pivots) == len(indices) else 0
    assert int(norm) == norm
    return len(pivots), int(norm)


def minors():
    rows = []
    for t in (2, 4, 6):
        real = 4 << (t // 2)
        points = list(full_shell(real, 0))
        for dim, window in product((3, 4), (0, 1)):
            subset = []
            for z in points:
                if dim == 3 and z[1] != (0, 0):
                    continue
                if window:
                    transverse = add(square(z[1]), square(z[2]))
                    if field_sign(*add(times(16, transverse), (-real, 0))) > 0:
                        continue
                    cmp_xy = field_sign(*add(square(z[0]), times(-1, square(z[3]))))
                    if octant(z[0], z[3], cmp_xy) != 0:
                        continue
                subset.append(z if dim == 4 else (z[0], z[2], z[3]))
            affine = minor_rank(subset, dim, 1)[0] - 1
            rank, norm = minor_rank(subset, dim, 2)
            rows.append([t, dim, window, len(subset), affine, rank, norm])
    return {"columns": ["t", "dim", "window", "points", "affine_rank", "evaluation_rank_D2",
                        "absolute_norm_of_first_full_minor"], "rows": rows}


if __name__ == "__main__":
    print(json.dumps({"[NUMERICAL]": {"SO3": pauli_counts(), "order": tube_shells(),
                                     "minors": minors()}}, indent=1))
