import math
import random
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product

from shells import ONE, PI, ZERO, add, bounded_coords, div_exact, level, mul, scale, shell, sub, vectors_of_norm
from tables import numerical_table


def dot(x, y):
    result = ZERO
    for a, b in zip(x, y):
        result = add(result, mul(a, b))
    return result


def determinant(rows, quadratic=False):
    matrix = [list(row) for row in rows]
    zero, one = (ZERO, ONE) if quadratic else (0, 1)
    last = one
    sign = 1
    for k in range(len(matrix)-1):
        i = next((i for i in range(k, len(matrix)) if matrix[i][k] != zero), None)
        if i is None:
            return zero
        if k != i:
            matrix[k], matrix[i] = matrix[i], matrix[k]
            sign *= -1
        pivot = matrix[k][k]
        for i in range(k+1, len(matrix)):
            for j in range(k+1, len(matrix)):
                if quadratic:
                    numerator = sub(mul(matrix[i][j], pivot), mul(matrix[i][k], matrix[k][j]))
                    matrix[i][j] = div_exact(numerator, last)
                else:
                    numerator = matrix[i][j]*pivot - matrix[i][k]*matrix[k][j]
                    matrix[i][j], remainder = divmod(numerator, last)
                    assert remainder == 0
            matrix[i][k] = zero
        last = pivot
    return scale(matrix[-1][-1], sign) if quadratic else sign * matrix[-1][-1]


def covolumes():
    inv_pi = (0, Q(1, 2))
    for q in (2, 4, 6, 8):
        a = pow(1+q, -1, 2*q)
        k = (1-(1+q)*a)//(2*q)
        m = (ONE, ZERO, ZERO, (q, 0))
        u = (add(scale(PI, k), scale(inv_pi, a)), ZERO, scale(inv_pi, a), ZERO)
        v = (ZERO, ZERO, scale(inv_pi, -1), scale(inv_pi, -1))

        def gram(x, y):
            correction = scale(mul(dot(x, m), dot(y, m)), Q(1, 1+q*q))
            return sub(dot(x, y), correction)

        det = sub(mul(gram(u, u), gram(v, v)), mul(gram(u, v), gram(u, v)))
        covol_sq = 64 * (det[0]**2-2*det[1]**2)
        expected = Q(2, 1+q*q)**2
        assert covol_sq == expected
        emit("projected_lattice", {"q": q}, normal_height=4, rank_three_height=1+q*q,
             bezout_a=a, bezout_k=k, covolume_squared=covol_sq, predicted_squared=expected)


def leq(x, rational):
    a, b = sub(x, (rational, 0))
    if a == 0 or b == 0 or (a < 0) == (b < 0):
        return a <= 0 and b <= 0
    return a*a <= 2*b*b if a > 0 else a*a >= 2*b*b


def independent(rows):
    return any(determinant([[row[j] for j in columns] for row in rows], quadratic=True) != ZERO
               for columns in combinations(range(4), len(rows)))


def body_ranks():
    candidates = []
    for z in product(bounded_coords(6), repeat=4):
        lengths = dot(z, z)
        if lengths[0] > 6 or not leq((lengths[0], -lengths[1]), 4):
            continue
        if (z[0][0]+z[1][0]) % 2 or (z[0][0]+z[2][0]) % 2:
            continue
        if any(x % 2 for x in add(add(z[0], z[1]), add(z[2], z[3]))):
            continue
        candidates.append((z, lengths))
    witnesses = {}
    for direction in ((1, 2, 0), (1, 2, 3), (1, 3, 5), (2, 3, 7)):
        axis = (0, *direction)
        length_squared = sum(k*k for k in axis)
        eligible = []
        for z, lengths in candidates:
            linear = dot(z, tuple((k, 0) for k in axis))
            along = add(mul(z[0], z[0]), scale(mul(linear, linear), Q(1, length_squared)))
            if leq(along, 4):
                eligible.append((z, sub(lengths, along)))
        for step in range(1, 33):
            psi = Q(step, 32)
            vectors = [z for z, distance in eligible if leq(distance, 4*psi*psi)]
            base = []
            for z in vectors:
                if len(base) < 4 and independent(base + [z]):
                    base.append(z)
            rank = len(base)
            if rank not in witnesses:
                witnesses[rank] = direction, psi, len(vectors)
        if set(witnesses) == {1, 2, 3, 4}:
            break
    assert set(witnesses) == {1, 2, 3, 4}
    for rank, (direction, psi, count) in sorted(witnesses.items()):
        emit("normal_body", {"H": 4, "slope": ":".join(map(str, direction)), "psi": psi},
             K_rank=rank, dual_points=count)


def max_plane(points):
    result = min(2, len(points))
    for x, y, z in combinations(points, 3):
        u = tuple(sub(a, b) for a, b in zip(y, x))
        v = tuple(sub(a, b) for a, b in zip(z, x))
        normal = tuple(sub(mul(u[(i+1)%3], v[(i+2)%3]), mul(u[(i+2)%3], v[(i+1)%3]))
                       for i in range(3))
        if any(t != ZERO for t in normal):
            level_value = dot(normal, x)
            result = max(result, sum(dot(normal, w) == level_value for w in points))
    return result


def curve_counts():
    for norm, c in ((6, 2), (9, 2), (11, 3), (14, 6), (18, 4)):
        surface = list(vectors_of_norm((norm, 0), 3))
        curve = [z for z in surface if mul(z[0], z[1]) == (c, 0)]
        planar = [z for z in surface if mul(z[2], z[2]) == ONE]
        emit("intersection", {"norm": norm, "xy": c}, cube_radius=math.ceil(math.sqrt(norm)),
             sphere_points=len(surface), quartic_points=len(curve), quartic_max_plane=max_plane(curve),
             z_squared_one_points=len(planar), z_squared_one_max_plane=max_plane(planar))


quadratics = [(i, j) for i in range(4) for j in range(i, 4) if (i, j) != (3, 3)]


def qrow(z):
    return (ONE, *z, *(mul(z[i], z[j]) for i, j in quadratics))


def shell_minors():
    points = sorted(shell(ONE))
    clouds = (points, [z for z in points if z[3] == ZERO],
              [z for z in points if add(mul(z[0], z[0]), mul(z[1], z[1])) == (2, 0)])
    for kind, cloud in enumerate(clouds):
        echelon = {}
        selected, dependent = [], []
        for z in cloud:
            row = [(x+6*y) % 17 for x, y in qrow(z)]
            for k in sorted(echelon):
                ratio = row[k]
                row = [(a-ratio*b) % 17 for a, b in zip(row, echelon[k])]
            pivot = next((i for i, x in enumerate(row) if x), None)
            if pivot is None:
                dependent.append(z)
            else:
                inverse = pow(row[pivot], -1, 17)
                echelon[pivot] = [x*inverse % 17 for x in row]
                selected.append(z)
        block = (selected + dependent)[:14]
        assert len(set(block)) == 14
        d = determinant([qrow(z) for z in block], quadratic=True)
        absolute_norm = abs(d[0]*d[0]-2*d[1]*d[1])
        assert (absolute_norm > 0) == (kind == 0)
        emit("shell_minor", {"subset": ("full", "z3=0", "z0^2+z1^2=2")[kind]}, points=len(cloud),
             rank_mod17=len(echelon), determinant_a=d[0], determinant_b=d[1], absolute_norm=absolute_norm)


def stereographic(numerators, denom):
    height = sum(x*x for x in numerators)
    return ((denom**2-height, *(2*denom*x for x in numerators)), denom**2+height)


def rotate(z, denom):
    h = (1, 2, -1, 3)
    inner = sum(x*y for x, y in zip(z, h))
    return tuple(15*x-2*inner*y for x, y in zip(z, h)), 15*denom


def det_on_sphere(points, degree):
    if degree == 2:
        rows = [(d*d, *(d*x for x in z), *(z[i]*z[j] for i, j in quadratics)) for z, d in points]
    else:
        rows = [(d, *z) for z, d in points]
    return Q(determinant(rows), math.prod(d**degree for _, d in points))


def log2_floor(x):
    e = x.numerator.bit_length()-x.denominator.bit_length()
    return e if x >= Q(2)**e else e-1


def scaled_minors():
    triples = random.Random(724).sample(list(product(range(-2, 3), repeat=3)), 14)
    for h in (1, 2, 3):
        longitudinal, transverse = Q(2)**(-39*h), Q(2)**(-40*h)
        points = [stereographic((x*2**h, y, z), 2**(40*h)) for x, y, z in triples]
        det = det_on_sphere(points, 2)
        rotated = det_on_sphere([rotate(*p) for p in points], 2)
        ratio = abs(rotated)/(longitudinal**16*transverse**12)
        assert abs(det) == abs(rotated) and 0 < ratio <= math.factorial(14)*100**22
        emit("quadric_scaled", {"h": h}, rows=14, log2_lambda=-39*h, log2_e=-40*h,
             floor_log2_det=log2_floor(abs(det)), floor_log2_normalized=log2_floor(ratio),
             rotation_sign=1 if det == rotated else -1)
    for h in (1, 2, 4):
        longitudinal, transverse = Q(2)**(-11*h), Q(2)**(-12*h)
        d = 2**(12*h)
        y = 2**(2*h)//4
        nodes = ((0, y, 0), (2**h, y, 0), (-2**h, y, 0), (0, y+1, 0), (0, y, 1))
        points = [rotate(*stereographic(node, d)) for node in nodes]
        det = abs(det_on_sphere(points, 1))
        ratio = det/(longitudinal**3*transverse**2)
        assert 0 < ratio < 1024
        emit("affine_scaled", {"h": h}, rows=5, log2_lambda=-11*h, log2_rho=-12*h,
             floor_log2_det=log2_floor(det), floor_log2_normalized=log2_floor(ratio))


def euclidean_dot(x, y):
    return sum(a*b for a, b in zip(x, y))


def tube_counts():
    directions = [((1, 0, 0, 0), (0, 0, 0, 1)),
                  (tuple(x/15 for x in rotate((1, 0, 0, 0), 1)[0]),
                   tuple(x/15 for x in rotate((0, 1, 0, 0), 1)[0])),
                  ((0.5, math.sqrt(3)/2, 0, 0), (0, 0, 1/math.sqrt(6), math.sqrt(5/6)))]
    for t in (4, 6, 8, 10):
        n = level(t)
        points = shell(n)
        radius = math.sqrt(n[0] + math.sqrt(2)*n[1])
        e = radius**(-8/5)
        bins = math.ceil(math.tau/e)
        for kind, (x, y) in enumerate(directions):
            counts = Counter()
            for z in points:
                q = tuple((a+b*math.sqrt(2))/(2*radius) for a, b in z)
                x0, y0 = euclidean_dot(x, q), euclidean_dot(y, q)
                if 2*(1-math.hypot(x0, y0)) <= e**2:
                    phase = (math.atan2(y0, x0) - 0.03125) % math.tau
                    counts[math.floor(bins*phase/math.tau) % bins] += 1
            emit("tube", {"t": t, "plane": ("1k", "householder", "irrational")[kind]},
                 full_shell=len(points), cells=bins, occupied=len(counts), tube_points=sum(counts.values()),
                 maximum_cell=max(counts.values(), default=0), fourth_moment=sum(v**4 for v in counts.values()))


def mesh():
    step = 1/32
    for m in (2, 6, 15):
        radius = m*step
        chosen = set()
        max_ratio = 0
        for i, j in product(range(-9*m, 9*m+1), repeat=2):
            beta = complex(i, j)*step/9
            if abs(beta) > radius:
                continue
            b = complex(round(beta.real/step), round(beta.imag/step))*step
            chosen.add(b)
            u = math.sqrt(1+abs(beta)**2)
            v = math.sqrt(1+abs(b)**2)
            distance = math.sqrt((1/u-1/v)**2 + abs(beta/u-b/v)**2)
            max_ratio = max(max_ratio, distance/step)
        assert max_ratio <= math.sqrt(2)
        emit("mesh", {"disk_radius_in_steps": m}, used_circles=len(chosen), mesh_size=step,
             max_distance_in_steps=max_ratio, proved_upper_in_steps=math.sqrt(2))


if __name__ == "__main__":
    emit = numerical_table()
    covolumes()
    body_ranks()
    curve_counts()
    shell_minors()
    scaled_minors()
    tube_counts()
    mesh()
